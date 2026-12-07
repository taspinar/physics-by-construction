"""The command line of the Scientific Agent Testbench (F151).

    uv run --locked python -m pbc.products.testbench tasks
    uv run --locked python -m pbc.products.testbench evaluate --out testbench-run
    uv run --locked python -m pbc.products.testbench compare <run a> <run b> --out <dir>
    uv run --locked python -m pbc.products.testbench report <run>
    uv run --locked python -m pbc.products.testbench placeholders
    uv run --locked python -m pbc.products.testbench freeze \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/fixtures/live-metering.json

``evaluate`` replays the committed traces (default: the scripted
placeholders under ``products/testbench/fixtures/``), computes the
baselines, and writes the export. ``record`` is the live recording, for the
owner or the supervisor only, with a key: the provider client is imported
lazily, here and nowhere else; the build, the checks, and CI never run it.
``record`` and ``freeze`` take the live evaluation's own file,
``products/testbench/examples/evaluation-live.toml``, with ``--metering``
equal to its ``[evaluation]`` metering, not the default placeholder file,
whose traces they would refuse to overwrite (products/testbench/README.md,
"The live evaluation").
"""

import argparse
import sys
from pathlib import Path

from pbc.products.testbench.tasks import DEVELOPMENT, EXAMPLES, SEALED, UNITS

EVALUATION = EXAMPLES / "evaluation.toml"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m pbc.products.testbench")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("tasks", help="the task set")
    e = commands.add_parser("evaluate", help="evaluate a candidate from its traces")
    e.add_argument("--evaluation", type=Path, default=EVALUATION)
    e.add_argument("--tasks", nargs="+", choices=sorted(UNITS), metavar="UNIT")
    e.add_argument(
        "--no-earlier",
        action="store_true",
        help="leave out the lessons' earlier recorded runs",
    )
    e.add_argument("--out", type=Path, required=True)
    c = commands.add_parser("compare", help="the regression report of two evaluations")
    c.add_argument("a", type=Path)
    c.add_argument("b", type=Path)
    c.add_argument("--out", type=Path, required=True)
    r = commands.add_parser("report", help="the report again from an export")
    r.add_argument("evaluation_dir", type=Path)
    p = commands.add_parser("placeholders", help="write the scripted placeholder")
    p.add_argument("--evaluation", type=Path, default=EVALUATION)
    p.add_argument("--out", type=Path)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument(
        "--defect",
        action="store_true",
        help="version 2, with the deliberate defect on T6",
    )
    live = commands.add_parser(
        "record", help="the live recording (the owner or the supervisor only)"
    )
    live.add_argument("--evaluation", type=Path, default=EVALUATION)
    live.add_argument("--provider", required=True)
    live.add_argument("--split", choices=(DEVELOPMENT, SEALED), required=True)
    live.add_argument("--tasks", nargs="+", choices=sorted(UNITS), metavar="UNIT")
    live.add_argument(
        "--price-in", type=float, required=True, help="EUR per million input tokens"
    )
    live.add_argument(
        "--price-out", type=float, required=True, help="EUR per million output tokens"
    )
    live.add_argument(
        "--spend-ledger",
        type=Path,
        required=True,
        help="the recorder's spend ledger, outside the repository",
    )
    live.add_argument("--metering", type=Path, required=True)
    live.add_argument(
        "--frozen-digest",
        help="for the sealed split: the digest recorded under 'freeze' in --metering",
    )
    f = commands.add_parser(
        "freeze",
        help="record the freeze after the development runs (the owner or the"
        " supervisor only)",
    )
    f.add_argument("--evaluation", type=Path, default=EVALUATION)
    f.add_argument("--metering", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    arguments = _parser().parse_args(argv)
    if arguments.command == "tasks":
        for unit in UNITS.values():
            print(
                f"{unit.task} {unit.id} ({unit.kind}): {unit.title}\n"
                f"  tools: {', '.join(unit.tools)}; budget {unit.budget()},"
                f" at most {unit.max_steps()} model messages\n"
                f"  withheld: {unit.withheld}\n  sealed: {unit.sealed_note}"
            )
        return 0
    from pbc.products.testbench import evaluate, regression, report

    if arguments.command == "evaluate":
        config = evaluate.load_config(arguments.evaluation)
        data = evaluate.evaluate(
            config,
            arguments.out,
            earlier=not arguments.no_earlier,
            units=arguments.tasks,
        )
        print(f"Wrote {arguments.out}/report.md and report.html")
        if data["placeholder"]:
            print(report.PLACEHOLDER_BANNER)
        return 0
    if arguments.command == "compare":
        try:
            found = regression.compare(
                regression.load(arguments.a), regression.load(arguments.b)
            )
        except regression.Incomparable as error:
            print(f"not comparable: {error}", file=sys.stderr)
            return 2
        regression.write(found, arguments.out)
        print(regression.text(found))
        return 1 if found.regressions else 0
    if arguments.command == "report":
        import json

        data = json.loads((arguments.evaluation_dir / "run.json").read_text())
        report.write_report(data, arguments.evaluation_dir)
        return 0
    if arguments.command == "placeholders":
        from pbc.products.testbench import record

        config = evaluate.load_config(arguments.evaluation)
        written = record.write_placeholders(
            config, arguments.out, seed=arguments.seed, defect=arguments.defect
        )
        print(f"Wrote {len(written)} placeholder traces")
        return 0
    if arguments.command == "freeze":
        from pbc.products.testbench import record

        try:
            frozen = record.freeze(
                evaluate.load_config(arguments.evaluation), metering=arguments.metering
            )
        except record.RecordingRefused as error:
            print(f"refused: {error}", file=sys.stderr)
            return 2
        print(f"Frozen: {frozen['candidate']} (recorded in {arguments.metering})")
        return 0
    return _record(arguments)


def _record(arguments) -> int:
    from pbc.agents.providers import load_client
    from pbc.products.physics_lab.agent_campaign import Prices
    from pbc.products.testbench import evaluate, record

    try:
        client = load_client(arguments.provider)
    except (ValueError, ModuleNotFoundError, RuntimeError) as error:
        print(f"no client for {arguments.provider!r}: {error}", file=sys.stderr)
        return 2
    config = evaluate.load_config(arguments.evaluation)
    try:
        done = record.record_live(
            client,
            config,
            split=arguments.split,
            prices=Prices(arguments.price_in, arguments.price_out),
            spend_ledger=arguments.spend_ledger,
            metering=arguments.metering,
            units=arguments.tasks,
            frozen_digest=arguments.frozen_digest,
            on_run=lambda name, entry: print(name, entry),
        )
    except record.RecordingRefused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2
    print(f"{len(done)} runs recorded or stopped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
