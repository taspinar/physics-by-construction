"""The transfer exercise of the System Discovery Lab (F148 part 2b;
registration 13): the thermal bench, its split, the thermal members, a
session, the calibration's order, and the CI subset's comparison, on small
cases. The registered scenarios (TH-a and TH-b, noise seeds 1 to 40, with
the registered calibration) are the supervisor's runs; these tests use
uncalibrated thresholds (T_seq) where a session runs, and compute no
registered result.
"""

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest
import yaml

from pbc.agents.messages import ToolCall
from pbc.products.discovery_lab import calibrate, recorded, rule, transfer
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.family import (
    MEMBERS,
    member,
    nested,
    ordered_time_constants,
)

sys.path.insert(0, str(Path(__file__).parents[1]))
from support.discovery_records import write_records


def run_of(key: str) -> rg.Run:
    return next(r for r in rg.thermal_runs() if r.key == key)


def seq(run: rg.Run) -> rule.Thresholds:
    """Uncalibrated thresholds (T_seq): a stand-in, never registered."""
    return rule.Thresholds(run.scenario.looks)


# -- the registered scenarios --


def test_the_thermal_scenarios_are_registration_13s():
    a, b = rg.thermal_runs()
    assert (a.key, a.truth.kind, b.key, b.truth.kind) == (
        "TH-a",
        "bare",
        "TH-b",
        "sheathed",
    )
    sc = a.scenario
    assert sc.candidates == ("Th1", "Th2", "Th-res")
    assert sc.budget == 16 and sc.looks == 13
    assert len(sc.development) == 13 and len(sc.structural) == 25
    assert [s.frequency_hz for s in sc.opening] == pytest.approx(
        [600.0, 1090.3, 1981.2, 3600.0], abs=0.05
    )
    assert len(sc.s1) == 12 and sc.s1[0].frequency_hz == 600.0
    assert [s.frequency_hz for s in sc.withheld[:3]] == [120.0, 240.0, 7200.0]
    assert [s.waveform for s in sc.withheld[3:]] == [rg.AIR_STEP, rg.HOT_START]
    assert [s.waveform for s in b.scenario.withheld[3:]] == [rg.AIR_STEP]
    assert len(transfer.STEP_TIMES) == 60
    assert transfer.STEP_TIMES[0] == 30.0 and transfer.STEP_TIMES[-1] == 1800.0
    assert a.seeds == tuple(range(1, 41))


def test_the_thermal_members_and_their_nesting():
    assert len(MEMBERS) == 11  # the electrical family is unchanged
    assert [p.name for p in member("Th1").parameters] == ["tau"]
    assert [(p.low, p.high) for p in member("Th2").parameters] == [
        (10.0, 3000.0),
        (10.0, 3000.0),
    ]
    w0 = member("Th-res").parameters[0]
    assert (w0.low, w0.high) == pytest.approx((2 * math.pi / 7200, 2 * math.pi / 60))
    assert nested("Th2", "Th1") == ("Th1", "Th2")
    assert nested("Th1", "Th-res") is None
    assert rule.calibrated_pair("Th1", "Th2")
    # The responses at a period (the setting holds P): H = 1 / (1 + j w tau).
    s = rg.Setting(0, 600.0, rg.THERMAL_AIR_AMPLITUDE_K)
    nodes, port = (rg.THERMAL_NODE,), rg.THERMAL_PORT
    tau = 324.0
    o = member("Th1").predict([math.log(tau)], [s], nodes, port)[0]
    h = 1.0 / (1.0 + 1j * (2 * math.pi / 600.0) * tau)
    assert o == pytest.approx([math.log(abs(h)), np.angle(h)])
    u = [math.log(739.0), math.log(71.0)]
    swapped = member("Th2").predict(u[::-1], [s], nodes, port)
    assert member("Th2").predict(u, [s], nodes, port) == pytest.approx(swapped)
    assert ordered_time_constants(u[::-1]) == tuple(u)


def test_the_thermal_sigma_model_is_registration_1_5s():
    s = rg.Setting(0, 600.0, rg.THERMAL_AIR_AMPLITUDE_K)
    sigma = rule.sigma_model(rg.THERMAL_PORT, [s], np.array([[math.log(0.5), 0.0]]))
    expected = 0.05 * math.sqrt(2.0 / 180.0) / (5.0 * 0.5)
    assert sigma[0] == pytest.approx([expected, expected])


def test_the_reading_of_an_oscillation_has_the_sigma_models_size():
    bench = transfer.ThermalBench("bare", seed=3)
    s = rg.Setting(0, 600.0, rg.THERMAL_AIR_AMPLITUDE_K)
    m = bench.measure(s)
    assert len(transfer.read_times(600.0)) == 180
    model = rule.sigma_model(rg.THERMAL_PORT, [s], np.array([m.values]))[0]
    assert np.array(m.ses) == pytest.approx(model, rel=0.3)
    assert bench.simulated_s == 6 * 600.0
    # The bare sphere is close to first order near its tau of about 324 s.
    h = 1.0 / (1.0 + 1j * (2 * math.pi / 600.0) * 324.0)
    assert m.values[0] == pytest.approx(math.log(abs(h)), abs=0.05)


def test_the_step_and_the_hot_start_of_th1_are_its_closed_form():
    th1 = member("Th1")
    u = [math.log(300.0)]
    t = np.array(transfer.STEP_TIMES)
    step = rg.Setting(0, 1800.0, 10.0, rg.AIR_STEP)
    hot = rg.Setting(0, 1800.0, rg.HOT_START_C, rg.HOT_START)
    expected = 20.0 + 10.0 * (1.0 - np.exp(-t / 300.0))
    assert transfer.transient_observables(th1, u, step) == pytest.approx(expected)
    cooled = 600.0 - 580.0 * (1.0 - np.exp(-t / 300.0))
    assert transfer.transient_observables(th1, u, hot) == pytest.approx(cooled)


# -- criterion 2 on the thermal bench --


def test_thermal_split_is_enforced_by_the_allowlist():
    run = run_of("TH-a")
    bench = transfer.ThermalBench("bare", seed=1)
    development = transfer.ThermalDevelopmentBench(
        bench, transfer.ThermalSplit(run.scenario)
    )
    tools, arguments = transfer.thermal_tools(development, run.scenario.budget)
    for w in run.scenario.withheld[:3]:  # 120, 240, 7200 s
        result = tools.dispatch(ToolCall("w", transfer.TOOL, arguments(w)))
        assert not result.ok
    # The tool names a period only: the step and the hot start cannot be
    # asked for.
    assert [p.name for p in tools.tools[0].parameters] == ["period_s"]
    assert bench.simulated_s == 0.0 and development.measurements == []
    # The development bench refuses a withheld setting before simulating.
    with pytest.raises(transfer.Refused):
        development.measure(run.scenario.withheld[0])
    with pytest.raises(transfer.Refused):
        development.measure(run.scenario.withheld[3])
    assert bench.simulated_s == 0.0
    ok = tools.dispatch(ToolCall("d", transfer.TOOL, {"period_s": 600.0}))
    assert ok.ok and bench.simulated_s == 3600.0


def test_a_thermal_session_freezes_before_the_evaluators_bench_exists(monkeypatch):
    run = run_of("TH-b")
    built = []
    original = transfer.ThermalBench.__init__

    def spy(self, kind, seed):
        built.append(seed)
        original(self, kind, seed)

    monkeypatch.setattr(transfer.ThermalBench, "__init__", spy)
    at_freeze = []

    def on_freeze(ledger):
        at_freeze.append(list(built))
        assert ledger.frozen

    result = transfer.run_session(run, 2, seq(run), on_freeze=on_freeze)
    assert at_freeze == [[2]]
    assert built == [2, rg.EVALUATOR_SEED_OFFSET + 2]
    assert result.probed_withheld == 0 and result.refused_calls == 0
    assert all(never for _, never in result.never_probed)
    assert result.outcome in rule.OUTCOMES
    m = len(run.scenario.withheld)
    assert all(len(f.assessments) == m for f in result.frozen)
    assert result.simulated_hours > 0


# -- the calibration's order --


def test_the_thermal_calibrations_follow_the_recorded_designs(tmp_path):
    root = write_records(tmp_path)
    plan = transfer.calibrations()
    assert [(c.run, c.a, c.b) for c in plan] == [
        ("TH-a", "Th2", "Th1"),
        ("TH-a", "Th1", "Th2"),
        ("TH-a", "Th-res", "Th1"),
        ("TH-a", "Th1", "Th-res"),
        ("TH-a", "Th-res", "Th2"),
        ("TH-a", "Th2", "Th-res"),
    ]  # TH-b repeats TH-a's design and draws nothing
    earlier = [
        *calibrate.plan(calibrate.part1_runs()),
        *recorded.calibrations(root),
    ]
    ordered = calibrate.sequence([*earlier, *plan])
    points = calibrate.null_points(ordered)
    th2 = [p for c, p in zip(ordered, points, strict=True) if c.b == "Th2"]
    assert th2 and all(u[0] >= u[1] for ps in th2 for u in ps)
    assert all(c.ses is None for c in plan)
    assert plan[0].scenario.looks == 13


def test_a_thermal_data_set_uses_the_sigma_model():
    c = transfer.calibrations()[0]
    u = np.array([math.log(300.0)])
    readings = calibrate.dataset(c, u, 901)
    assert len(readings) == rg.THERMAL_N
    settings = list(c.settings)
    o = member("Th1").predict(u, settings, c.scenario.nodes, c.scenario.port)
    sigma = rule.sigma_model(c.scenario.port, settings, o)
    assert [r.ses for r in readings] == [tuple(e) for e in sigma]


# -- the results file, the CI subset, the report --


@pytest.fixture(scope="module")
def small_results(tmp_path_factory) -> tuple[Path, dict, dict, str]:
    """Seed 1 of TH-a and TH-b with a stand-in calibration (q = 0, so T =
    T_seq): the form of the results file, not a registered result."""
    directory = tmp_path_factory.mktemp("thermal")
    calibration = {
        "registration": rg.DIGEST,
        "calibrations": [{"key": c.key, "q": 0.0} for c in transfer.calibrations()],
    }
    path = directory / transfer.CALIBRATION_FILE
    path.write_text(json.dumps(calibration))
    found = transfer.run(directory / transfer.FILE, path, seeds=[1], log=lambda _: None)
    return directory, found, calibration, calibrate.digest(path)


def test_the_results_file_counts_every_withheld_setting(small_results):
    _, found, _, _ = small_results
    assert [e["key"] for e in found["entries"]] == ["TH-a", "TH-b"]
    for entry in found["entries"]:
        run = run_of(entry["key"])
        settings = entry["counts"]["withheld_settings"]
        assert list(settings) == [
            transfer.setting_label(w) for w in run.scenario.withheld
        ]
        assert all(sum(t.values()) == 1 for t in settings.values())
        per = entry["counts"]["withheld_settings_per_candidate"]
        assert list(per) == list(run.scenario.candidates)
        assert all(
            list(by) == list(settings)
            and all(sum(t.values()) == 1 for t in by.values())
            for by in per.values()
        )
        assert sum(entry["counts"]["outcomes"].values()) == 1
        assert any("Th-res" in line for line in entry["where"])
    assert found["statements"] == list(transfer.STATEMENTS)


def test_the_withheld_counts_are_given_per_frozen_candidate_beside_the_aggregate():
    # The owner's decision of 2026-12-06: the aggregated count (failed when
    # any frozen candidate failed) and beside it the count per candidate.
    run = run_of("TH-a")
    first, second = (transfer.setting_label(w) for w in run.scenario.withheld[:2])

    def frozen(candidate, a, b):
        return {
            "candidate": candidate,
            "settings": [
                {"setting": first, "outcome": a},
                {"setting": second, "outcome": b},
            ],
        }

    base = {"outcome": "x", "decided": None, "label": None, "tie_group": None,
            "withheld_category": None, "withheld_probed": 0,
            "simulated_hours": 1.0}  # fmt: skip
    sessions = [
        base | {"frozen": [frozen("Th1", rule.PASSED, rule.FAILED),
                           frozen("Th2", rule.FAILED, rule.FAILED)]},
        base | {"frozen": [frozen("Th1", rule.PASSED, rule.NOT_EVALUABLE)]},
    ]  # fmt: skip
    tally = transfer.counts(run, sessions)
    aggregate = tally["withheld_settings"]
    assert aggregate[first] == {"passed": 1, "failed": 1, "not evaluable": 0}
    per = tally["withheld_settings_per_candidate"]
    assert per["Th1"][first] == {
        "passed": 2, "failed": 0, "not evaluable": 0, "not frozen": 0
    }  # fmt: skip
    assert per["Th1"][second] == {
        "passed": 0, "failed": 1, "not evaluable": 1, "not frozen": 0
    }  # fmt: skip
    assert per["Th2"][first] == {
        "passed": 0, "failed": 1, "not evaluable": 0, "not frozen": 1
    }  # fmt: skip
    assert per["Th-res"][first]["not frozen"] == 2
    lines = transfer.where(run, tally)
    assert any(f"{first}, for Th1 where frozen: passed in 2" in x for x in lines)
    assert any(f"{first}, for Th2 where frozen:" in x and "of 1 sessions" in x
               for x in lines)  # fmt: skip
    assert not any("for Th-res where frozen" in x for x in lines)


def test_the_ci_subset_recomputes_and_reports_a_deviation(small_results):
    _, found, calibration, digest = small_results
    assert transfer.ci_subset(found, calibration, digest, seeds=(1,)) == []
    tampered = json.loads(json.dumps(found))
    tampered["entries"][1]["sessions"][0]["readings"] += 1
    deviations = transfer.ci_subset(tampered, calibration, digest, seeds=(1,))
    assert [(d[0], d[1], d[2]) for d in deviations] == [("TH-b", 1, "readings")]


def test_the_ci_subset_compares_outcome_level_fields_only(small_results):
    # Review M2: a last-bit difference of a float (a fitted parameter, a p,
    # a limit, chi^2, a period, the simulated hours) is a reported value,
    # never a deviation; a withheld setting's outcome is compared.
    _, found, calibration, digest = small_results
    tampered = json.loads(json.dumps(found))
    session = tampered["entries"][0]["sessions"][0]
    session["simulated_hours"] += 1e-6
    session["periods_s"] = [p * (1 + 1e-15) for p in session["periods_s"]]
    for f in session["final_fits"].values():
        f["chi2"] += 1e-6
        f["p"] = None if f["p"] is None else f["p"] * (1 + 1e-15)
    for f in session["frozen"]:
        f["parameters"] = {k: v * (1 + 1e-15) for k, v in f["parameters"].items()}
        for a in f["settings"]:
            a["limit"] = None if a["limit"] is None else a["limit"] * (1 + 1e-15)
    assert transfer.ci_subset(tampered, calibration, digest, seeds=(1,)) == []
    frozen = session["frozen"][0]
    frozen["settings"][0]["outcome"] = "tampered"
    deviations = transfer.ci_subset(tampered, calibration, digest, seeds=(1,))
    assert [(d[0], d[1], d[2]) for d in deviations] == [("TH-a", 1, "frozen")]


def test_the_thermal_report_and_its_figure(small_results):
    directory, _, _, _ = small_results
    path = transfer.report(directory)
    text = path.read_text()
    assert "## TH-a (the bare sphere)" in text and "## TH-b" in text
    assert transfer.ALT_FIGURE in text
    figure = (directory / transfer.FIGURE).read_bytes()
    transfer.report(directory)
    assert (directory / transfer.FIGURE).read_bytes() == figure


# -- the registered locations of parts 2a and 2b (ADR 022, 2026-12-06) --


def test_the_commands_write_to_the_parts_locations_with_a_checked_manifest(
    tmp_path, monkeypatch
):
    """The default ``--results`` of the commands of parts 2a and 2b are
    ``results/registered-2a/`` and ``results/registered-2b/``; after a file
    is written, the manifest there names it with its SHA-256 in the form the
    committed-artifact check admits, and the reports go to the reader's
    ``results/``."""
    from support import lesson_checks

    from pbc.products.discovery_lab import __main__ as cli
    from pbc.products.discovery_lab import manifest

    defaults = {}
    seen = {}

    def capture(*args, **kwargs):
        seen["args"] = args
        raise SystemExit(0)

    for argv in (
        ["recorded-calibrate", "--method", "SS"],
        ["recorded", "--method", "MS5"],
        ["recorded-report"],
        ["thermal-calibrate"],
        ["thermal"],
        ["thermal-report"],
    ):
        monkeypatch.setattr(cli.recorded, "run_calibration", capture)
        monkeypatch.setattr(cli.recorded, "run", capture)
        monkeypatch.setattr(cli.recorded, "report", capture)
        monkeypatch.setattr(cli.transfer, "run_calibration", capture)
        monkeypatch.setattr(cli.transfer, "run", capture)
        monkeypatch.setattr(cli.transfer, "report", capture)
        with pytest.raises(SystemExit):
            cli.main(argv)
        defaults[argv[0]] = Path(seen["args"][0])
    assert defaults["recorded-calibrate"].parent == cli.REGISTERED_2A
    assert defaults["recorded"].parent == cli.REGISTERED_2A
    assert defaults["recorded-report"] == cli.REGISTERED_2A
    assert defaults["thermal-calibrate"].parent == cli.REGISTERED_2B
    assert defaults["thermal"].parent == cli.REGISTERED_2B
    assert defaults["thermal-report"] == cli.REGISTERED_2B
    monkeypatch.undo()

    # A file written by a command, and the manifest the command writes.
    location = tmp_path / "products/discovery-lab/results/registered-2b"

    def calibrate_stub(path, *args, **kwargs):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('{"calibrations": []}\n')

    monkeypatch.setattr(cli.transfer, "run_calibration", calibrate_stub)
    assert cli.main(["thermal-calibrate", "--results", str(location)]) == 0
    data = yaml.safe_load((location / manifest.NAME).read_text())
    named = data["files"][transfer.CALIBRATION_FILE]
    content = (location / transfer.CALIBRATION_FILE).read_bytes()
    assert named["sha256"] == hashlib.sha256(content).hexdigest()
    assert data["registration"] == rg.DIGEST
    assert data["provenance"][-1]["command"].endswith("thermal-calibrate")
    relative = Path("products/discovery-lab/results/registered-2b") / manifest.NAME
    problems, names, _ = lesson_checks._manifest_problems(tmp_path, relative)
    assert problems == [] and names == {transfer.CALIBRATION_FILE: named["sha256"]}

    # Another directory is the reader's: no manifest.
    other = tmp_path / "mine"
    assert cli.main(["thermal-calibrate", "--results", str(other)]) == 0
    assert not (other / manifest.NAME).exists()
    with pytest.raises(ValueError):
        manifest.update(other, "thermal-calibrate", 0.0)


def test_the_thermal_report_goes_to_the_readers_directory(small_results, tmp_path):
    directory, _, _, _ = small_results
    out = tmp_path / "out"
    path = transfer.report(directory, out=out)
    assert path == out / transfer.REPORT and (out / transfer.FIGURE).is_file()
