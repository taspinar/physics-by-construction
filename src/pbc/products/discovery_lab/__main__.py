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
    python -m pbc.products.discovery_lab recorded-calibrate --method SS|MS5
        [--results DIR]
    python -m pbc.products.discovery_lab recorded --method SS|MS5 [--results DIR]
    python -m pbc.products.discovery_lab recorded-report [--results DIR]
    python -m pbc.products.discovery_lab thermal-calibrate [--results DIR]
    python -m pbc.products.discovery_lab thermal [--results DIR] [--only KEY ...]
    python -m pbc.products.discovery_lab thermal-report [--results DIR]
    python -m pbc.products.discovery_lab blind-configurations --registration N
    python -m pbc.products.discovery_lab blind-lot --registration N --note PATH
    python -m pbc.products.discovery_lab blind-session --registration N
        --out DIR --note-sha256 HASH [--box-connected] [--results DIR]
    python -m pbc.products.discovery_lab blind-reveal --registration N
        --session DIR --note PATH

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

Parts 2a and 2b (registrations 12 and 13, the addendum to registration 12):
``recorded-calibrate`` computes the calibration of the recorded designs
under SS (the primary's) or MS5 (its own), continuing the generator after
part 1's; ``recorded`` runs the recorded track under one method with that
method's calibration; ``recorded-report`` writes the report of the four
combinations from both results files. ``thermal-calibrate`` computes the
thermal calibration (SS), continuing the generator after the recorded
designs'; ``thermal`` runs TH-a and TH-b; ``thermal-report`` writes their
report and figure. Each calibration comes before every run that uses it.
The commands of part 2a write to ``results/registered-2a/`` and those of
part 2b to ``results/registered-2b/`` by default (ADR 022 decision 8 as
amended on 2026-12-06), each bringing the ``manifest.yaml`` there up to
date after every file (``manifest``); ``--results`` names another
directory, whose files are the reader's and get no manifest. The reports
and figures are regenerated from the results files into the reader's
``results/`` (``--out``), never beside them. The published records are read
only.

The live blind run of Issue #644 (``blind``; its registration
``products/discovery-lab/registration-644.md``): ``blind-configurations``
prints the registered configurations with their current bounds;
``blind-lot`` draws the lot and writes the sealed note outside any
repository, printing only its SHA-256 (the owner alone runs it);
``blind-session`` runs both blind scenarios on the Analog Discovery 3,
imported lazily here and nowhere else, with the interlock that the box is
connected as registered (the owner or the supervisor runs it, never an
implementer); ``blind-reveal`` writes the comparison with the truth after
both final evaluations are recorded. Each takes the registration it runs
under, ``--registration 644`` or ``--registration 699`` (the second run,
series RLC boxes only: ``blind_rlc``, its registration
``products/discovery-lab/registration-699.md``); there is no default, so
that no lot is drawn under a registration nobody chose.
"""

import argparse
import json
import sys
import time
import tomllib
from pathlib import Path

from pbc.products.discovery_lab import (
    agent,
    blind,
    blind_rlc,
    calibrate,
    compare,
    controls,
    followup_runs,
    manifest,
    recorded,
    report,
    transfer,
    view,
)
from pbc.products.discovery_lab.registration import (
    METHODS,
    Private,
    comparison_runs,
    u1,
)
from pbc.products.discovery_lab.registration import controls as control_runs
from pbc.products.discovery_lab.session import run_session

PRODUCT = Path("products/discovery-lab")
RESULTS = PRODUCT / "results"
REGISTERED = RESULTS / "registered"
REGISTERED_2A = RESULTS / "registered-2a"
REGISTERED_2B = RESULTS / "registered-2b"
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


def blind_main(args: argparse.Namespace) -> int:
    """The commands of the live blind runs, under the registration of Issue
    #644 or of Issue #699 (``--registration``)."""
    second = args.registration == blind_rlc.ISSUE
    if args.command == "blind-configurations":
        shown = blind_rlc.CONFIGURATIONS if second else blind.CONFIGURATIONS
        keys = {c.key for c in shown}
        for c in shown:
            extra = (
                f"; f0 {c.f0_hz / 1e3:.2f} kHz, Q_nom {c.q_nominal:.2f}"
                if c.kind == blind.SERIES_RLC
                else ""
            )
            print(f"{c.key} ({c.kind}): {c.description}{extra}")
        for b in blind.bounds():
            if b["configuration"] not in keys:
                continue
            print(
                f"  {b['configuration']} {b['scenario']}: bound"
                f" {b['bound_a'] * 1e3:.2f} mA (largest amplitude"
                f" {b['largest_amplitude_v']:g} V), simulated"
                f" {b['simulated_largest_current_a'] * 1e3:.2f} mA, response at"
                f" OUT {b['simulated_largest_response_v']:.2f} V"
            )
        return 0
    if args.command == "blind-lot":
        try:
            note = blind_rlc.draw() if second else blind.draw()
            digest = blind.write_note(args.note, note)
        except (ValueError, OSError) as reason:
            print(f"no lot drawn: {reason}", file=sys.stderr)
            return 1
        print(digest)
        return 0
    if args.command == "blind-reveal":
        try:
            found = (blind_rlc.reveal if second else blind.reveal)(
                args.session, args.note
            )
        except (ValueError, OSError) as reason:
            print(f"no reveal: {reason}", file=sys.stderr)
            return 1
        if second:
            j = found["judgement"]
            print(
                f"the box: {found['truth']['configuration']}; the result:"
                f" {j['result']}; blind-amplitude: {j['amplitude']['judged']};"
                f" written to {args.session / blind.REVEAL_FILE}"
            )
            return 0
        c = found["comparison"]
        print(
            f"the box: {found['truth']['configuration']} ({found['truth']['type']});"
            f" the type named: {c['type_named']}; the blind result:"
            f" {c['blind_result']}; written to {args.session / blind.REVEAL_FILE}"
        )
        return 0
    # blind-session: the live adapter, imported here only.
    from pbc.instruments import Refused
    from pbc.instruments.analog_discovery import AnalogDiscovery3

    calibration = args.results / calibrate.FILE
    try:  # the operator's inputs, before the device is opened
        blind.check(args.out, args.note_sha256, calibration)
    except (ValueError, OSError) as reason:
        print(f"no session: {reason}", file=sys.stderr)
        return 1
    print(f"under the registration of Issue #{args.registration}")
    print(f"{blind.INTERLOCK}: {blind.CONFIRMATION}")
    try:
        driver = AnalogDiscovery3()
    except Refused as reason:
        print(f"no live device: {reason}", file=sys.stderr)
        return 1
    try:
        session = (blind_rlc.run if second else blind.run)(
            driver,
            args.out,
            args.note_sha256,
            args.box_connected,
            calibration,
        )
    except (Refused, ValueError, OSError) as reason:
        print(f"the attempt ended: {reason}; see {args.out}", file=sys.stderr)
        return 1
    finally:
        driver.close()  # switches W1 off; a lost device counts as closed
    for s in session["scenarios"]:
        print(
            f"{s['scenario']}: {s['outcome']}"
            + (f" ({s['decided']})" if s["decided"] else "")
            + f"; withheld: {s['withheld_category']}"
        )
    print(f"the export is in {args.out}; no reveal before the outcomes are posted")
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
    for name in ("recorded-calibrate", "recorded"):
        p = sub.add_parser(name)
        p.add_argument("--method", choices=METHODS, required=True)
        p.add_argument("--results", type=Path, default=REGISTERED_2A)
    for name in ("recorded-report", "thermal-calibrate", "thermal", "thermal-report"):
        p = sub.add_parser(name)
        default = REGISTERED_2A if name == "recorded-report" else REGISTERED_2B
        p.add_argument("--results", type=Path, default=default)
        if name == "thermal":
            p.add_argument("--only", nargs="*", default=None)
        if name.endswith("-report"):
            p.add_argument("--out", type=Path, default=RESULTS)
    blind_commands = {}
    for name in ("configurations", "lot", "session", "reveal"):
        p = blind_commands[name] = sub.add_parser(f"blind-{name}")
        p.add_argument(
            "--registration",
            type=int,
            choices=(blind.ISSUE, blind_rlc.ISSUE),
            required=True,
            help="the Issue whose registration the run runs under",
        )
    p = blind_commands["lot"]
    p.add_argument("--note", type=Path, required=True)
    p = blind_commands["session"]
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--note-sha256", required=True)
    p.add_argument("--box-connected", action="store_true")
    p.add_argument("--results", type=Path, default=REGISTERED)
    p = blind_commands["reveal"]
    p.add_argument("--session", type=Path, required=True)
    p.add_argument("--note", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command.startswith("blind-"):
        return blind_main(args)
    started = time.perf_counter()

    def registered(command: str, produced: dict[str, str]) -> None:
        """The manifest of a part's registered location, after its files."""
        if args.results.name in manifest.LOCATIONS:
            seconds = time.perf_counter() - started
            manifest.update(args.results, command, seconds, produced)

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
    elif args.command == "recorded-calibrate":
        name = recorded.CALIBRATION_FILES[args.method]
        recorded.run_calibration(args.results / name, args.method)
        registered(
            f"recorded-calibrate --method {args.method}",
            {name: f"the calibration of the recorded designs under {args.method}"},
        )
    elif args.command == "recorded":
        name = recorded.FILES[args.method]
        recorded.run(
            args.results / name,
            args.results / recorded.CALIBRATION_FILES[args.method],
            args.method,
            out_dir=args.results / f"recorded-{args.method.lower()}-ledgers",
        )
        registered(
            f"recorded --method {args.method}",
            {name: f"the recorded track under {args.method}, one look per record"},
        )
    elif args.command == "recorded-report":
        path = recorded.report(args.results, out=args.out)
        print(f"the report is in {path}")
    elif args.command == "thermal-calibrate":
        transfer.run_calibration(args.results / transfer.CALIBRATION_FILE)
        registered(
            "thermal-calibrate",
            {transfer.CALIBRATION_FILE: "the thermal calibration (SS)"},
        )
    elif args.command == "thermal":
        transfer.run(
            args.results / transfer.FILE,
            args.results / transfer.CALIBRATION_FILE,
            keys=args.only,
        )
        registered(
            "thermal" + (f" --only {' '.join(args.only)}" if args.only else ""),
            {transfer.FILE: "TH-a and TH-b over the noise seeds 1 to 40"},
        )
    elif args.command == "thermal-report":
        print(f"the report is in {transfer.report(args.results, out=args.out)}")
    elif args.command == "view":
        data = json.loads((args.directory / "run.json").read_text(encoding="utf-8"))
        view.write_view(args.directory / "view.html", data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
