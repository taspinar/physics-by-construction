"""The recorded track of the System Discovery Lab (F148 part 2a;
registration 12 and its addendum), on synthetic records.

Every test here runs on records written by the simulator in the published
formats at the registered paths under a temporary root
(``tests/support/discovery_records.py``), never on R1 to R3: the registered
results of the recorded track are computed once by the supervisor from the
committed code (the Issue's instructions for parts 2a and 2b). Only the
structure of the published files (their columns and record ids, no
response value) and the byte copy of the addendum to registration 12 are
read from the repository.
"""

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

from pbc.products.discovery_lab import calibrate, recorded, rule
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.family import member
from pbc.products.discovery_lab.identify import fit, with_accuracy

sys.path.insert(0, str(Path(__file__).parents[1]))
from support.discovery_records import F0_HZ, Q, write_records

REPO = Path(__file__).parents[2]


@pytest.fixture(scope="module")
def root(tmp_path_factory) -> Path:
    return write_records(tmp_path_factory.mktemp("records"))


@pytest.fixture(scope="module")
def unit_calibration(root) -> dict:
    """q = 0 for every recorded pair: T = T_seq (a stand-in, never a
    registered threshold)."""
    return {
        "calibrations": [{"key": c.key, "q": 0.0} for c in recorded.calibrations(root)]
    }


def by_key(key: str) -> recorded.Record:
    return next(r for r in recorded.records() if r.key == key)


# -- the registered records and split --


def test_the_records_are_registration_12s():
    keys = [r.key for r in recorded.records()]
    assert keys == ["R1", "R2", "R3 run 1", "R3 run 2"]
    assert by_key("R1").directory == "data/samples/ad3-rlc-pilot/capacitor"
    assert by_key("R2").development == tuple(f"m{i:03d}" for i in range(1, 32))
    assert by_key("R2").ringdown == tuple(f"m{i:03d}" for i in range(32, 37))
    led = by_key("R3 run 2")
    assert led.development == (
        "m001",
        "m002",
        "m003",
        "m004",
        "m005",
        "m006",
        "m007",
        "m012",
    )
    assert led.withheld == ("m008", "m009", "m010", "m011", "m013")
    assert by_key("R1").candidates == by_key("R2").candidates == ("F1", "F2", "F4")
    assert led.candidates == ("F0", "F6", "F6'")


def test_the_published_files_have_the_formats_the_readers_take():
    """Structure only: the columns and the record ids of the published
    files, never a response value."""
    pilot = REPO / rg.R1_DIRECTORY / "raw.csv"
    with pilot.open(encoding="utf-8") as handle:
        header = next(csv.reader(handle))
    assert tuple(header) == (
        "point",
        "frequency_hz",
        "amplitude_v",
        "t_s",
        "source_v",
        "response_v",
    )
    for directory in (rg.R2_DIRECTORY, *rg.R3_DIRECTORIES):
        with (REPO / directory / "raw.csv").open(encoding="utf-8") as handle:
            reader = csv.reader(handle)
            header = next(reader)
            ids = {row[0] for row in reader}
        assert "record" in header and "asked_rate_hz" in header
        expected = (
            set(rg.R2_DEVELOPMENT)
            if directory == rg.R2_DIRECTORY
            else set(rg.R3_DEVELOPMENT + rg.R3_WITHHELD)
        )
        assert ids == expected  # R2's ring-down raw is not in the repository
    with (REPO / rg.R2_DIRECTORY / "measurements.csv").open(encoding="utf-8") as h:
        reader = csv.DictReader(h)
        assert {"f0_hz", "f0_se", "q", "q_se", "valid"} <= set(reader.fieldnames)
        ringdown = [r["record"] for r in reader if r["protocol"] == "transient"]
    assert tuple(ringdown) == rg.R2_RINGDOWN
    run = json.loads((REPO / rg.R2_DIRECTORY / "run.json").read_text())
    for key in (
        "series_resistance_ohm",
        "square_hz",
        "amplitude_v",
        "transient_rate_hz",
    ):
        assert key in run["plan"]
    assert recorded.series_resistance(REPO / rg.R1_DIRECTORY) == 100.0


def _settings_columns(path: Path, key: str, columns: tuple[str, ...]):
    """Each record's (or point's) values of the settings ``columns`` of a
    published raw.csv; no response column is kept."""
    found: dict[str, set[tuple[float, ...]]] = {}
    with path.open(encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        at = [header.index(c) for c in columns]
        k = header.index(key)
        for row in reader:
            found.setdefault(row[k], set()).add(tuple(float(row[i]) for i in at))
    return found


def test_the_published_files_give_the_registered_splits():
    """Review S1: the settings columns only (frequency_hz, amplitude_v) of
    the published R1 and R3 files, never a response value, against
    registration 12's splits."""
    points = _settings_columns(
        REPO / rg.R1_DIRECTORY / "raw.csv", "point", ("frequency_hz",)
    )
    assert all(len(v) == 1 for v in points.values())
    frequencies = sorted(next(iter(v))[0] for v in points.values())
    below = [f for f in frequencies if f < rg.R1_SPLIT_HZ]
    above = [f for f in frequencies if f >= rg.R1_SPLIT_HZ]
    assert len(below) == rg.R1_DEVELOPMENT_COUNT
    assert len(above) == rg.R1_WITHHELD_COUNT
    assert [round(f / 1e3, 1) for f in above] == [79.5, 108.1, 147.1, 200.0]
    withheld = dict(zip(rg.R3_WITHHELD, (1.7, 1.8, 1.9, 2.0, 1.95), strict=True))
    for directory in rg.R3_DIRECTORIES:
        records = _settings_columns(
            REPO / directory / "raw.csv", "record", ("amplitude_v",)
        )
        amplitude = {r: [a for (a,) in v] for r, v in records.items()}
        assert all(len(v) == 1 for v in amplitude.values())
        for r, a in withheld.items():
            assert amplitude[r][0] == pytest.approx(a)
        development = [amplitude[r][0] for r in rg.R3_DEVELOPMENT]
        assert max(development) <= 1.6 + 1e-9
        assert min(development) == pytest.approx(0.2)
        assert amplitude["m012"][0] == pytest.approx(0.35)


def test_r1_is_split_at_60_khz(root):
    development, withheld = by_key("R1").split(root)
    assert len(development) == rg.R1_DEVELOPMENT_COUNT
    assert len(withheld) == rg.R1_WITHHELD_COUNT
    settings = by_key("R1").withheld_settings(root)
    assert all(s.frequency_hz > rg.R1_SPLIT_HZ for s in settings)


# -- criterion 2: the candidate's sample --


@pytest.mark.parametrize("key", ["R1", "R2", "R3 run 1"])
def test_recorded_candidate_sample_holds_only_whitelisted_development_fields(root, key):
    record = by_key(key)
    sample = record.candidate_sample(root)
    development, withheld = record.split(root)
    assert sample.records == tuple(development)
    assert sample.keys() == set(recorded.WHITELIST)
    assert {c.record for c in sample.captures} == set(development)
    assert not set(withheld) & {c.record for c in sample.captures}
    assert not set(record.ringdown) & {c.record for c in sample.captures}
    assert sample.files == ("raw.csv",)
    assert all(
        set(c.capture.channels) == {"source", "response"} for c in sample.captures
    )
    # The digest covers the header and the development rows of raw.csv only.
    lines = (record.path(root) / "raw.csv").read_text().splitlines(keepends=True)
    column = 0
    kept = [lines[0]] + [
        line for line in lines[1:] if line.split(",")[column] in set(development)
    ]
    assert sample.digest == hashlib.sha256("".join(kept).encode()).hexdigest()
    # Nothing of the run record but the declared series resistance.
    text = json.dumps([dict(c.fields) for c in sample.captures])
    for word in ("evaluation", "check", "candidate_answer", "held_out", "transient"):
        assert word not in text
    assert "development rows only" in sample.sample.declaration.provenance


def test_the_withheld_records_are_read_only_after_the_freeze(
    root, unit_calibration, tmp_path, monkeypatch
):
    seen = []
    original = recorded.Record.withheld_measurements

    def spy(self, at=recorded.REPOSITORY):
        out = tmp_path / "ledgers" / "primary"
        frozen = sorted(p.name for p in out.glob("candidate-*.json"))
        seen.append(frozen)
        return original(self, at)

    monkeypatch.setattr(recorded.Record, "withheld_measurements", spy)
    entry = recorded.run_record(
        by_key("R1"), unit_calibration, "test", rg.SS, tmp_path / "ledgers", root
    )
    assert seen and seen[0], "the withheld records were read before any freeze"
    names = {f"candidate-{f['candidate']}.json" for f in entry["primary"]["frozen"]}
    assert set(seen[0]) == names
    evidence = json.loads(
        (tmp_path / "ledgers" / "primary" / "evidence.json").read_text()
    )
    assert "frozen" in json.dumps(evidence)


# -- the analyses --


@pytest.mark.parametrize("key", ["R1", "R3 run 1"])
def test_both_analyses_end_with_their_registered_outcomes(
    root, unit_calibration, tmp_path, key
):
    entry = recorded.run_record(
        by_key(key), unit_calibration, "test", rg.SS, tmp_path, root
    )
    primary, secondary = entry["primary"], entry["secondary"]
    assert primary["outcome"] in rule.OUTCOMES
    assert secondary["outcome"] in rule.SECONDARY_OUTCOMES
    assert primary["outcome_of_record"] and not secondary["outcome_of_record"]
    assert secondary["label"] == rg.SECONDARY_LABEL
    assert entry["birge"]["factor"] == pytest.approx(rule.widening(entry["birge"]["B"]))
    best = min(entry["fits"], key=lambda c: entry["fits"][c]["chi2"])
    assert entry["birge"]["best"] == best
    look = secondary["look"]
    assert all(f["reasons"] == [rule.NOT_APPLIED] for f in look["fits"].values())
    # Registration 12: the secondary calls no candidate "accepted", in its
    # look, its ledger, or its fit entries (review M1, MIN3).
    assert all(f["accepted"] is None for f in look["fits"].values())
    ledger = json.loads((tmp_path / "secondary/development.json").read_text())
    assert all(f["accepted"] is None for f in ledger["look"]["fits"].values())
    assert set(secondary["fits"]) == set(entry["candidates"])
    for c, f in secondary["fits"].items():
        assert f["acceptance"]["accepted"] is None
        assert f["acceptance"]["reasons"] == [rule.NOT_APPLIED]
        assert set(f["parameters"]) == set(entry["fits"][c]["parameters"])
    assert all(
        isinstance(f["accepted"], bool) for f in primary["look"]["fits"].values()
    )
    for analysis in (primary, secondary):
        m = len(entry["withheld"])
        for f in analysis["frozen"]:
            assert len(f["assessments"]) == m
            assert all(
                a["outcome"]
                in (rule.PASSED, rule.FAILED, rule.NOT_EVALUABLE, rule.NOT_COMPUTABLE)
                for a in f["assessments"]
            )


def test_an_ms5_result_is_labelled_and_never_the_outcome_of_record(
    root, unit_calibration, tmp_path
):
    entry = recorded.run_record(
        by_key("R3 run 1"), unit_calibration, "test", rg.MS5, tmp_path, root
    )
    for name in ("primary", "secondary"):
        assert entry[name]["label"].startswith(rg.MS5_LABEL)
        assert not entry[name]["outcome_of_record"]


def test_the_secondary_widens_the_fits_by_one_common_factor(root):
    record = by_key("R1")
    readings, _ = recorded.development(record.candidate_sample(root), record.port)
    found = fit(member("F2"), readings, record.nodes, record.port)
    scaled = rule.widened(found, 2.0)
    assert scaled.chi2 == pytest.approx(found.chi2 / 4.0)
    assert scaled.u == found.u
    assert np.array(scaled.covariance) == pytest.approx(
        4.0 * np.array(found.covariance)
    )
    again = fit(
        member("F2"), rule.widened_readings(readings, 2.0), record.nodes, record.port
    )
    assert again.chi2 == pytest.approx(scaled.chi2, rel=1e-6)
    assert np.array(again.u) == pytest.approx(np.array(found.u), rel=1e-6)
    assert rule.widening(0.9) == 1.0 and rule.widening(4.0) == 2.0


def test_the_ring_down_record_is_never_scaled(root, monkeypatch):
    record = by_key("R2")
    readings, _ = recorded.development(record.candidate_sample(root), record.port)
    found = with_accuracy(
        rule.widened(fit(member("F2"), readings, record.nodes, record.port), 3.0),
        member("F2"),
        rule.widened_readings(readings, 3.0),
        record.nodes,
        record.port,
    )
    m = record.withheld_measurements(root)[0]
    seen = {}
    original = rule.assess

    def spy(label, measured, predicted, jacobian, fit_, se, m_count, wrap_odd):
        seen["se"] = np.array(se)
        return original(
            label, measured, predicted, jacobian, fit_, se, m_count, wrap_odd
        )

    monkeypatch.setattr(rule, "assess", spy)
    transient = recorded.transient_settings(record.path(root))
    recorded.assess_withheld(record, member("F2"), found, m, 1, 3.0, transient)
    assert seen["se"] == pytest.approx(np.array(m.ses))


def test_r1s_withheld_ses_are_scaled_by_the_factor(root, monkeypatch):
    record = by_key("R1")
    readings, _ = recorded.development(record.candidate_sample(root), record.port)
    found = with_accuracy(
        fit(member("F2"), readings, record.nodes, record.port),
        member("F2"),
        readings,
        record.nodes,
        record.port,
    )
    m = record.withheld_measurements(root)[0]
    seen = {}
    original = rule.assess

    def spy(label, measured, predicted, jacobian, fit_, se, m_count, wrap_odd):
        seen["se"] = np.array(se)
        return original(
            label, measured, predicted, jacobian, fit_, se, m_count, wrap_odd
        )

    monkeypatch.setattr(rule, "assess", spy)
    recorded.assess_withheld(record, member("F2"), found, m, 4, 2.0, None)
    assert seen["se"] == pytest.approx(2.0 * np.array(m.ses))


# -- R2's ring-down -------------------------------------------------------------------


def test_the_ring_down_of_f2_is_its_f0_and_q(root):
    record = by_key("R2")
    transient = recorded.transient_settings(record.path(root))
    assert transient.samples == 15_001
    setting = recorded.ringdown_setting(record.path(root))
    f2 = member("F2")
    u = f2.fitted((F0_HZ, Q))
    found = recorded.ringdown_observables(f2, u, setting, record.nodes, transient)
    assert found == pytest.approx([F0_HZ, Q], rel=1e-6)
    # The finite-difference Jacobian in ln f0 and ln Q is diag(f0, Q).
    from pbc.products.discovery_lab.evaluate import predict

    p = predict(
        f2, u, np.eye(2), setting, record.nodes, record.port,
        observe=recorded._ringdown_observe(transient), wrap_odd=False,
    )  # fmt: skip
    assert np.array(p.jacobian) == pytest.approx(
        np.diag([F0_HZ, Q]), rel=1e-4, abs=1e-3 * Q
    )


def test_a_candidate_without_a_ring_down_fails_with_the_reason(root):
    record = by_key("R2")
    readings, _ = recorded.development(record.candidate_sample(root), record.port)
    f1 = member("F1")
    found = with_accuracy(
        fit(f1, readings, record.nodes, record.port),
        f1,
        readings,
        record.nodes,
        record.port,
    )
    m = record.withheld_measurements(root)[0]
    transient = recorded.transient_settings(record.path(root))
    a = recorded.assess_withheld(record, f1, found, m, 1, 1.0, transient)
    assert a.outcome == rule.FAILED and a.reason == rule.NO_OSCILLATION
    assert math.isnan(a.d2) and not a.low_power


def test_the_ring_down_measurement_is_combined_from_measurements_csv(root):
    path = by_key("R2").path(root)
    m = recorded.ringdown_measurement(path, rg.R2_RINGDOWN)
    assert m.setting.waveform == rg.SQUARE
    assert m.values[0] == pytest.approx(F0_HZ, rel=5e-3)
    assert m.ses[0] >= F0_HZ * 1e-3 / math.sqrt(5) * 0.999
    assert rg.DERIVED_LABEL in m.note
    none = recorded.ringdown_measurement(path, ("m999",))
    assert none.values is None


def test_an_unavailable_withheld_measurement_is_not_evaluable(root):
    record = by_key("R2")
    readings, _ = recorded.development(record.candidate_sample(root), record.port)
    f2 = member("F2")
    found = with_accuracy(
        fit(f2, readings, record.nodes, record.port),
        f2,
        readings,
        record.nodes,
        record.port,
    )
    m = recorded.ringdown_measurement(record.path(root), ("m999",))
    a = recorded.assess_withheld(record, f2, found, m, 1, 1.0, None)
    assert a.outcome == rule.NOT_EVALUABLE and a.reason == rule.UNAVAILABLE


# -- the calibration of the recorded designs --


def test_the_recorded_calibrations_continue_the_generator(root):
    earlier = calibrate.plan(calibrate.part1_runs())
    new = recorded.calibrations(root)
    ordered = calibrate.sequence([*earlier, *new])
    points = calibrate.null_points(ordered)
    # Part 1's draws are unchanged by what follows them.
    assert all(
        np.allclose(a, b)
        for p, q in zip(
            points[: len(earlier)], calibrate.null_points(earlier), strict=True
        )
        for a, b in zip(p, q, strict=True)
    )
    # Pairs in candidate order, of each the null member listed earlier first.
    r1 = [(c.a, c.b) for c in new if c.run == "R1"]
    assert r1 == [
        ("F2", "F1"),
        ("F1", "F2"),
        ("F4", "F1"),
        ("F1", "F4"),
        ("F4", "F2"),
        ("F2", "F4"),
    ]
    led = [(c.a, c.b) for c in new if c.run == "R3 run 1"]
    assert led == [
        ("F6", "F0"),
        ("F0", "F6"),
        ("F6'", "F0"),
        ("F0", "F6'"),
    ]  # F6 within F6' uncalibrated
    # Each record has its own calibrations, R3's second run too (the
    # owner's decision of 2026-12-06): none is left out as a repeat, and
    # run 2's are simulated with its own SEs.
    assert ordered[len(earlier) :] == new
    run1 = [c for c in new if c.run == "R3 run 1"]
    run2 = [c for c in new if c.run == "R3 run 2"]
    assert [(c.a, c.b) for c in run2] == led
    assert {c.key for c in run1}.isdisjoint(c.key for c in run2)
    assert [c.ses for c in run2] == [
        tuple(tuple(r.ses) for r in recorded.design_of(by_key("R3 run 2"), root)[1])
    ] * len(run2)
    assert len(points) == len(ordered)


def test_part_1s_and_the_followups_calibration_keys_are_unchanged():
    """A calibration without recorded SEs keeps the key of registration
    4.2: the keys of part 1's plan are exactly those of the registered
    calibration file and of the follow-up's MS5 calibration, so their
    draws and results are those committed (the owner's decision of
    2026-12-06, R3's two runs)."""
    keys = [c.key for c in calibrate.plan(calibrate.part1_runs())]
    results = REPO / "products/discovery-lab/results"
    for name in ("registered/calibration.json", "followup-647/calibration-ms5.json"):
        data = json.loads((results / name).read_text())
        assert [e["key"] for e in data["calibrations"]] == keys, name
    # And part 1's thresholds read from them as before.
    run = calibrate.part1_runs()[0]
    data = json.loads((results / "registered/calibration.json").read_text())
    assert calibrate.thresholds(run.scenario, data).calibrated


def test_a_recorded_data_set_takes_the_records_ses(root):
    c = recorded.calibrations(root)[0]
    assert c.ses is not None and c.design is not None
    u = member(c.b).fitted(member(c.b).natural(np.mean(member(c.b).box, axis=0)))
    a = calibrate.dataset(c, u, 901)
    b = calibrate.dataset(c, u, 901)
    assert [r.ses for r in a] == [tuple(e) for e in c.ses]
    assert [r.values for r in a] == [r.values for r in b]
    assert c.scenario.looks == rg.RECORDED_LOOKS == 1


def test_the_thresholds_of_a_recorded_scenario_have_one_look(root, unit_calibration):
    record = by_key("R1")
    scenario, _ = recorded.design_of(record, root)
    th = calibrate.thresholds(
        scenario, unit_calibration, scenario.development, record.key
    )
    assert th.looks == 1
    assert th("F2", "F1") == pytest.approx(rg.chi2_quantile(1 - rg.ALPHA, 1))


# -- the report --


def test_ms5s_limits_are_item_4_as_written():
    text = recorded.ms5_limits()
    assert text.startswith("4. MS5's limits, reported beside its results.")
    for letter in ("(a)", "(b)", "(c)", "(d)", "(e)"):
        assert letter in text
    copied = (REPO / rg.ADDENDUM_12_FILE).read_text()
    assert text in copied
    assert hashlib.sha256(copied.encode()).hexdigest() == rg.ADDENDUM_12_DIGEST


def test_the_report_presents_the_four_combinations_and_the_like_pairs(
    root, unit_calibration, tmp_path
):
    record = by_key("R1")
    ss_entry = recorded.run_record(
        record, unit_calibration, "a", rg.SS, tmp_path / "ss", root
    )
    ms5_entry = recorded.run_record(
        record, unit_calibration, "b", rg.MS5, tmp_path / "ms5", root
    )
    ss = {
        "calibration": "a",
        "seconds": 1.0,
        "statements": list(recorded.STATEMENTS),
        "records": [ss_entry],
    }
    ms5 = {
        "calibration": "b",
        "seconds": 2.0,
        "ms5_limits": recorded.ms5_limits(root),
        "records": [ms5_entry],
    }
    path = tmp_path / "report.md"
    recorded.write_report(path, ss, ms5)
    text = path.read_text()
    for name, _, _, label in recorded.COMBINATIONS:
        assert f"| {name} {label} |" in text
    for x, y, what in recorded.PAIRS:
        assert f"- {x} against {y}, {what}:" in text
    assert "## MS5's limits (addendum to registration 12, item 4)" in text
    # The owner's decision 3a: the disclosure, stated as a limitation.
    assert "## Limitation: values displayed before the one look" in text
    assert recorded.DISCLOSURE in text
    assert "No fit, chi^2, statistic, figure, or outcome was computed" in text
    assert recorded.ms5_limits(root) in text
    assert "outcome of" in text and "record" in text


def test_the_figure_of_the_withheld_records_is_drawn(root, unit_calibration, tmp_path):
    from pbc.products.discovery_lab.report import draw_withheld

    entry = recorded.run_record(
        by_key("R3 run 1"), unit_calibration, "a", rg.SS, tmp_path, root
    )
    path = tmp_path / "fig.svg"
    draw_withheld(path, entry["primary"])
    first = path.read_bytes()
    draw_withheld(path, entry["primary"])
    assert path.read_bytes() == first and b"<svg" in first


# -- the input digest --


def test_the_declaration_names_what_the_recorded_track_reads():
    import tomllib

    declared = tomllib.loads(
        (REPO / "src/pbc/products/discovery_lab/digest-inputs.toml").read_text()
    )["modules"]["recorded.py"]["reads"]
    assert declared == [
        rg.R1_DIRECTORY,
        rg.R2_DIRECTORY,
        *rg.R3_DIRECTORIES,
        rg.ADDENDUM_12_FILE,
    ]
    assert [r.directory for r in recorded.records()] == [
        rg.R1_DIRECTORY,
        rg.R2_DIRECTORY,
        *rg.R3_DIRECTORIES,
    ]


# -- registration 12's secondary, at a constructed look --


ZERO = ((0.0, 0.0), (0.0, 0.0))


def _look(chi2: dict[str, float], secondary: bool) -> rule.Decision:
    """A constructed look of the recorded transfer port (F1, F2, F4, one
    look, no reading left), the chi^2 given; the fits' parameters are not
    used where 5.4 is not reached."""
    from pbc.products.discovery_lab import identify
    from pbc.products.discovery_lab.identify import Reading

    sc = recorded.RecordedScenario(
        "constructed", rg.TRANSFER, ("out",), ("F1", "F2", "F4"),
        rg.transfer(("F1",)).development[:15], rg.transfer(("F1",)).structural,
        (), (), (), 15, (1e3, 6e4), "frequency", record="constructed",
    )  # fmt: skip
    fits = {
        c: identify.Fit(
            c, (0.0,) * member(c).k, x, 30, member(c).k, True, (), (), ZERO, ""
        )
        for c, x in chi2.items()
    }
    readings = [Reading(s, (0.0, 0.0), (1.0, 1.0)) for s in sc.development]
    acceptance = (
        rule.not_applied(sc.candidates)
        if secondary
        else {c: rule.accept(fits[c], readings, 1) for c in fits}
    )
    th = rule.Thresholds(1)
    return rule.decide(
        sc, fits, acceptance, readings, th, 1, False, recorded=True, secondary=secondary
    )


def test_the_secondary_ignores_goodness_of_fit_and_decides_by_51_to_54_only():
    # F1 fits best and F2, F4 exceed its chi^2 by twice T: both analyses
    # reject them against F1 by 5.2 and decide F1. Within T of F1, the
    # secondary does not decide by 5.3 and stops at 5.4 (never at 5.5 to
    # 5.7, whose outcomes it does not have).
    t = rule.t_seq("F1", "F2", 1)
    chi2 = {"F1": 30.0, "F2": 30.0 + 2 * t, "F4": 30.0 + 2 * t - 1e-3}
    primary = _look(chi2, secondary=False)
    assert primary.outcome == rule.DECIDED and primary.decided == "F1"
    secondary = _look(chi2, secondary=True)
    assert secondary.outcome == rule.DECIDED and secondary.decided == "F1"
    close = {"F1": 30.0, "F2": 30.0 + 0.5 * t, "F4": 30.0 + 0.5 * t - 1e-3}
    found = _look(close, secondary=True)
    assert found.outcome in (rule.SECONDARY_INCONCLUSIVE, rule.NOT_DISTINGUISHABLE)
    assert found.outcome not in (rule.INCONCLUSIVE, rule.OUTSIDE)


def test_the_secondary_never_ends_outside_the_family():
    chi2 = {"F1": 1e6, "F2": 1e6 + 1.0, "F4": 1e6 + 0.5}
    assert _look(chi2, secondary=False).outcome == rule.OUTSIDE
    found = _look(chi2, secondary=True)
    assert found.outcome in rule.SECONDARY_OUTCOMES
