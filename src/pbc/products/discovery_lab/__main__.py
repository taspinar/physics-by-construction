"""The command line of the System Discovery Lab.

    python -m pbc.products.discovery_lab calibrate [--results DIR]
    python -m pbc.products.discovery_lab controls [--results DIR] [--only KEY ...]
    python -m pbc.products.discovery_lab compare [--results DIR]
    python -m pbc.products.discovery_lab discover EXAMPLE.toml --out DIR
    python -m pbc.products.discovery_lab placeholder [--fixture PATH]
    python -m pbc.products.discovery_lab replay [--fixture PATH] [--out DIR]
    python -m pbc.products.discovery_lab view DIR
    python -m pbc.products.discovery_lab followup PART [--results DIR]
        [--out DIR --runner RUNNER --attempt N]

The registered order: ``calibrate`` first (every run that uses a threshold
reads its file and records its digest), then ``controls`` and ``compare``.
They write to ``products/discovery-lab/results/``, the reader's directory,
never committed; the registered results as computed are committed in
``results/registered/`` beside their manifest, and ``discover``,
``placeholder``, and ``replay`` read the registered calibration there unless
``--results`` names another directory.
Everything runs on the simulated benches; no device, model, key, or
network is used.

``followup`` runs one part of the follow-up of Issue #647 in the order of
its registration's F.10 (``followup_runs``); its files go to
``results/followup-647/`` with their own manifest.
"""

import argparse
import json
import sys
import tomllib
from pathlib import Path

from pbc.products.discovery_lab import (
    agent,
    calibrate,
    compare,
    controls,
    followup_runs,
    report,
    view,
)
from pbc.products.discovery_lab.registration import Private, comparison_runs, u1
from pbc.products.discovery_lab.registration import controls as control_runs
from pbc.products.discovery_lab.session import run_session

PRODUCT = Path("products/discovery-lab")
RESULTS = PRODUCT / "results"
REGISTERED = RESULTS / "registered"
FIXTURE = PRODUCT / "fixtures" / agent.FIXTURE


def _calibration(results: Path) -> tuple[dict, str]:
    path = results / calibrate.FILE
    if not path.is_file():
        raise SystemExit(f"no calibration at {path}: run the command calibrate first")
    return json.loads(path.read_text(encoding="utf-8")), calibrate.digest(path)


def runs_by_key(results: Path) -> dict:
    found = {r.key: r for r in (u1(), *control_runs())}
    path = results / compare.FILE
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        if "couplings" in data:
            ks = {float(m): v["k"] for m, v in data["couplings"].items()}
            found |= {f"comparison {r.key}": r for r in comparison_runs(ks)}
    return found


def discover(example: Path, out: Path, results: Path) -> int:
    spec = tomllib.loads(example.read_text(encoding="utf-8"))["session"]
    runs = runs_by_key(results)
    if spec["run"] not in runs:
        raise SystemExit(
            f"unknown run {spec['run']!r}; known: {', '.join(sorted(runs))}"
        )
    run = runs[spec["run"]]
    data, digest = _calibration(results)
    th = calibrate.thresholds(run.scenario, data)
    result = run_session(
        run.scenario,
        Private(run.truth, int(spec["seed"])),
        spec.get("strategy", "S3"),
        th,
        digest,
        out_dir=out,
    )
    report.export(out, result, run.scenario, digest)
    print(
        f"{run.key}, seed {result.seed}: {result.outcome}"
        + (f" ({result.decided})" if result.decided else "")
        + f"; export in {out}"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m pbc.products.discovery_lab")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("calibrate", "controls", "compare", "discover"):
        p = sub.add_parser(name)
        default = REGISTERED if name == "discover" else RESULTS
        p.add_argument("--results", type=Path, default=default)
        if name == "controls":
            p.add_argument("--only", nargs="*", default=None)
        if name == "discover":
            p.add_argument("example", type=Path)
            p.add_argument("--out", type=Path, required=True)
    p = sub.add_parser("placeholder")
    p.add_argument("--fixture", type=Path, default=FIXTURE)
    p.add_argument("--results", type=Path, default=REGISTERED)
    p = sub.add_parser("replay")
    p.add_argument("--fixture", type=Path, default=FIXTURE)
    p.add_argument("--results", type=Path, default=REGISTERED)
    p.add_argument("--out", type=Path, default=None)
    p = sub.add_parser("view")
    p.add_argument("directory", type=Path)
    followup_runs.add_arguments(sub.add_parser("followup"))
    args = parser.parse_args(argv)

    if args.command == "calibrate":
        calibrate.run(args.results / calibrate.FILE)
    elif args.command == "controls":
        data, digest = _calibration(args.results)
        controls.run(args.results / controls.FILE, data, digest, keys=args.only)
    elif args.command == "compare":
        data, digest = _calibration(args.results)
        compare.run(args.results / compare.FILE, data, digest)
    elif args.command == "discover":
        return discover(args.example, args.out, args.results)
    elif args.command == "placeholder":
        data, _ = _calibration(args.results)
        agent.record(args.fixture, data)
        print(f"the scripted placeholder's trace is in {args.fixture}")
    elif args.command == "replay":
        data, digest = _calibration(args.results)
        result = agent.replay(args.fixture, data)
        print(f"replayed {len(result.trace)} calls ({agent.LABEL}): {result.outcome}")
        if args.out is not None:
            report.export(args.out, result, agent.RUN().scenario, digest)
    elif args.command == "followup":
        return followup_runs.run_from(args)
    elif args.command == "view":
        data = json.loads((args.directory / "run.json").read_text(encoding="utf-8"))
        view.write_view(args.directory / "view.html", data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
