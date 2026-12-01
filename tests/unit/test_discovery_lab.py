"""The System Discovery Lab (F148, part 1): the registration and its one
source of truth, the split and the freeze (criterion 2), the
underdetermined case (criterion 3), the rule's outcomes, the export and its
view, and the scripted placeholder's replay. The registered CI subset is in
``test_discovery_lab_results.py``."""

import gc
import hashlib
import json
import math
import re
import types
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from pbc.agents.messages import ToolCall
from pbc.agents.tools import ToolRejected
from pbc.evidence.records import ContractError, digest_value
from pbc.instruments import SQUARE
from pbc.instruments.conformance import CallLog
from pbc.products.discovery_lab import (
    agent,
    calibrate,
    identify,
    report,
    rule,
    select,
    session,
    space,
)
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.family import MEMBERS, f5a_to_f5b, member
from pbc.products.discovery_lab.identify import Reading
from pbc.products.discovery_lab.view import fmt, render

ROOT = Path(__file__).parents[2]
PRODUCT = ROOT / "products/discovery-lab"
PLAN = ROOT / ".agents/plans/642-system-discovery-lab.md"


def run_of(key: str) -> rg.Run:
    return {r.key: r for r in (rg.u1(), *rg.controls())}[key]


def seq(run: rg.Run) -> rule.Thresholds:
    """The analytic thresholds alone (no calibration): enough for the
    properties tested here; the registered thresholds are the results
    files'."""
    return rule.Thresholds(run.scenario.looks)


# -- the registration ----------------------------------------------------------


def test_registration_copy_matches_the_digest():
    copied = (PRODUCT / "registration.md").read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.DIGEST
    if PLAN.is_file():  # the plan's text between the markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- registration:begin -->\n")
        end = lines.index("<!-- registration:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied


def test_addendum_14_copy_matches_its_digest():
    copied = (ROOT / rg.ADDENDUM_14_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.ADDENDUM_14_DIGEST
    assert rg.ADDENDUM_14_DIGEST != rg.DIGEST
    if PLAN.is_file():  # the plan's text between its own markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- addendum-14:begin -->\n")
        end = lines.index("<!-- addendum-14:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        # outside the registration's markers, which it leaves as frozen
        assert begin > lines.index("<!-- registration:end -->\n")


def test_addendum_5_copy_matches_its_digest():
    copied = (ROOT / rg.ADDENDUM_5_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.ADDENDUM_5_DIGEST
    assert rg.ADDENDUM_5_DIGEST not in (rg.DIGEST, rg.ADDENDUM_14_DIGEST)
    text = copied.decode()
    assert rg.DIGEST in text and rg.ADDENDUM_14_DIGEST in text
    if PLAN.is_file():  # the plan's text between its own markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- addendum-5:begin -->\n")
        end = lines.index("<!-- addendum-5:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        # outside the registration's markers and addendum 14's
        assert begin > lines.index("<!-- addendum-14:end -->\n")
        assert begin > lines.index("<!-- registration:end -->\n")


TEXT_OF_CONSTANTS = {
    "alpha = 0.0027": rg.ALPHA == 0.0027,
    "p >= 0.001": rg.P_ACCEPT == 0.001,
    "within 3 standard deviations": rg.AUTOCORRELATION_SIGMAS == 3,
    "at least 8 settings": rg.AUTOCORRELATION_SETTINGS == 8,
    "5 log-spaced values per parameter": rg.START_POINTS == 5,
    "at most\n625 combinations": rg.MAX_STARTS == 625,
    "ftol = xtol = gtol = 1e-12": rg.STRICT_TOLERANCE == 1e-12,
    "default_rng(7)": rg.CALIBRATION_SEED == 7,
    "simulate 1,000 data sets": rg.CALIBRATION_DATASETS == 1000,
    "noise\nseeds 900001 + 1000(j - 1)": rg.CALIBRATION_NOISE_SEED == 900001,
    "empirical 0.99 quantile": rg.CALIBRATION_QUANTILE == 0.99,
    "Delta_struct(A, B) <\n1e-6 T(A, B)": rg.STRUCTURAL_FRACTION == 1e-6,
    "N 2^j (j = 1 to 10)": tuple(range(1, 11)) == rg.EXTRAPOLATION_POWERS,
    "m = 2, 4, 8": rg.DESIGN_SPREADS == (2, 4, 8),
    "noise seed 1000000 + the session's noise seed": rg.EVALUATOR_SEED_OFFSET
    == 1_000_000,
    "seed 500000 + the noise seed": rg.RANDOM_SEED_OFFSET == 500_000,
    "8 periods, 64 samples per period, 513 samples": rg.CAPTURE_SAMPLES == 513,
    "sigma_v = 0.002 V": rg.SIGMA_V == 0.002,
    "N = 24, L = 21": rg.LINEAR_N == 24 and rg.transfer(("F2",)).looks == 21,
    "N = 14, L = 11": rg.LED_N == 14 and rg.led(("F6",)).looks == 11,
    "G_dev 25 log-spaced\nfrequencies from 1 to 80 kHz": len(rg.G_DEV_FREQUENCIES)
    == 25,
    "G 41 log-spaced frequencies from 1 to 200 kHz": len(rg.G_FREQUENCIES) == 41,
    "opening 1, 4.309, 18.566, 80 kHz": [
        round(f / 1e3, 3) for f in rg.OPENING_FREQUENCIES
    ]
    == [1.0, 4.309, 18.566, 80.0],
    "6 log-spaced\nfrequencies from 90 to 200 kHz": len(rg.WITHHELD_SINE_FREQUENCIES)
    == 6,
    "square waves at 5\nkHz and 12.5 kHz": rg.WITHHELD_SQUARE_FREQUENCIES
    == (5000.0, 12500.0),
    "opening 0.2, 1.0, 1.4, 1.6 V": rg.LED_OPENING == (0.2, 1.0, 1.4, 1.6),
    "1.6, 1.5, 1.4, 1.2, 1.0, 0.5, 0.2, 1.6, 1.5, 1.4 V": rg.LED_S1
    == (1.6, 1.5, 1.4, 1.2, 1.0, 0.5, 0.2, 1.6, 1.5, 1.4),
    "1.7, 1.8, 1.9, 2.0 V": rg.LED_WITHHELD == (1.7, 1.8, 1.9, 2.0),
    "at least 38 of 40": rg.CORRECT_AT_LEAST == 38,
    "at most 1 of 40": rg.WRONG_AT_MOST == 1,
    "176 to 198": rg.COVERAGE_RANGE == (176, 198),
    "seeds 1001 to 1200": tuple(range(1001, 1201)) == rg.COVERAGE_SEEDS,
    "12 log-spaced values from 0.001 to 0.03": len(rg.C3_COUPLINGS) == 12,
    "probability 0.99": rg.C3_POWER == 0.99,
    "0.5, 1.5, and 4\ntimes T(F4,\nF2)": rg.COMPARISON_MULTIPLES == (0.5, 1.5, 4.0),
    "relative\ntolerance of 1e-3": rg.BISECTION_TOLERANCE == 1e-3,
    "p <= 0.05": rg.SIGN_TEST_LEVEL == 0.05,
    "first 200 data\nsets": rg.CI_CALIBRATION_DATASETS == 200,
    "R_s (100 ohm": rg.SERIES_RESISTANCE_OHM == 100.0,
    "`live_envelope(100 ohm)`": rg.ENVELOPE_SERIES_OHM == 100.0,
}


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def test_registration_constants_match_the_text():
    text = _flat((PRODUCT / "registration.md").read_text(encoding="utf-8"))
    for phrase, holds in TEXT_OF_CONSTANTS.items():
        assert (
            _flat(phrase) in text or _flat(phrase).replace("R_s (100", "100") in text
        ), phrase
        assert holds, phrase
    # The boxes of registration 2.
    boxes = {
        "F0": [(10, 1e6)], "F1": [(0.796e-6, 159e-6)], "F2": [(1e3, 200e3), (0.5, 10)],
        "F2dp": [(0, 300), (0.1e-3, 1e-3), (1e-9, 100e-9)],
        "F3": [(0.1e-3, 1e-3), (1e-9, 100e-9)],
        "F4": [(1e3, 200e3), (1e3, 200e3), (0.5, 10), (0.0003, 0.3)],
        "F5a": [(470, 10e3), (470, 10e3), (1e-9, 100e-9)],
        "F5b": [(940, 20e3), (492.1, 222.8e3), (2.015e-12, 91.22e-9)],
        "F6": [(1, 4), (math.log(1e-22), math.log(1e-12))],
        "F6'": [(1, 4), (math.log(1e-22), math.log(1e-12)), (0, 50)],
    }  # fmt: skip
    for name, expected in boxes.items():
        found = [x for p in member(name).parameters for x in (p.low, p.high)]
        assert found == pytest.approx(
            [x for pair in expected for x in pair], rel=1e-12
        ), name
    assert set(MEMBERS) == {
        "F0",
        "F1",
        "F2",
        "F2'",
        "F2dp",
        "F3",
        "F4",
        "F5a",
        "F5b",
        "F6",
        "F6'",
    }
    assert rg.calibration_scale(21) == pytest.approx(2.210, abs=5e-4)


def test_structural_measure_is_zero_only_for_equivalent_members():
    """F5a and F5b give Delta_struct < 1e-9 T at the U1 truth and at three
    corners of F5a's box; every non-equivalent pair of a registered
    scenario gives Delta_struct > 1e-3 T at the scenario's truth. (At the
    corners with R2 = 10 kohm the image's Rb, 492.09 ohm, lies just below
    F5b's box, written to four figures; at (10 kohm, 470 ohm, 100 nF) and
    (10 kohm, 10 kohm, 100 nF) the minimisation from the start grid ends in
    a local minimum: the plan's "Discoveries".)"""
    scenario = rg.u1().scenario
    t = rule.Thresholds(scenario.looks)
    a, b = member("F5a"), member("F5b")
    for x in (
        (1e3, 4.7e3, 10e-9),
        (470.0, 470.0, 1e-9),
        (470.0, 470.0, 100e-9),
        (10e3, 10e3, 1e-9),
    ):
        s = rule.delta_struct(
            rule.Model(a, tuple(a.fitted(x))),
            rule.Model(b, tuple(b.fitted(f5a_to_f5b(*x)))),
            scenario,
        )
        assert s.value < 1e-9 * t("F5a", "F5b"), x
    truths = {
        "F2dp": (20.0, 1e-3, 10e-9), "F3": (1e-3, 10e-9), "F5a": (1e3, 4.7e3, 10e-9),
    }  # fmt: skip
    for first, second in (("F2dp", "F3"), ("F2dp", "F5a"), ("F3", "F5a")):
        s = rule.delta_struct(
            rule.Model(member(first), tuple(member(first).fitted(truths[first]))),
            rule.Model(member(second), tuple(member(second).fitted(truths[second]))),
            scenario,
        )
        assert s.value > 1e-3 * t(first, second), (first, second)
    c4 = run_of("C4").scenario
    f2, f2p = member("F2"), member("F2'")
    w0 = 2 * math.pi * 50.33e3
    s = rule.delta_struct(
        rule.Model(f2, tuple(f2.fitted((50.33e3, 2.635)))),
        rule.Model(f2p, tuple(f2p.fitted((w0, 1 / 2.635)))),
        c4,
    )
    assert s.value < 1e-9 * rule.Thresholds(c4.looks)("F2", "F2'")


# -- the split (criterion 2) -----------------------------------------------------


def _bench(run: rg.Run, seed: int = 1):
    sc = run.scenario
    instruments = session.instruments(sc, rg.Private(run.truth, seed), seed)
    return space.DevelopmentBench(instruments, space.Split(sc))


def test_withheld_settings_are_refused_by_the_tools():
    for key in ("C2a", "C1", "C2e"):
        run = run_of(key)
        bench = _bench(run)
        tools, arguments = space.development_tools(bench, run.scenario.budget)
        for w in run.scenario.withheld:
            args = arguments(w)
            if w.waveform == SQUARE:
                args = args | {"waveform": "square"}  # the tool has no such argument
            result = tools.dispatch(ToolCall("x", space.TOOL, args))
            assert not result.ok, (key, w)
        assert bench.captures == []  # nothing ran
        with pytest.raises(ToolRejected):
            tools.tool(space.TOOL).validate(arguments(run.scenario.withheld[0]))


def test_development_bench_refuses_a_withheld_setting_before_the_instrument():
    run = run_of("C2a")
    sc = run.scenario
    logs = []

    def logged(driver):
        logs.append(CallLog(driver))
        return logs[-1]

    built = session.instruments(sc, rg.Private(run.truth, 1), 1, wrap_driver=logged)
    bench = space.DevelopmentBench(built, space.Split(sc))
    for w in sc.withheld:
        with pytest.raises(space.Refused):
            bench.measure(w)
    assert all(log.device_calls() == [] for log in logs)
    bench.measure(sc.opening[0])
    assert logs[0].device_calls()[0][0] == "set_output"


@pytest.mark.parametrize("strategy", [select.S1, select.S2, select.S3])
def test_no_route_reaches_a_withheld_setting(strategy):
    for key in ("U1", "C1", "C7b"):
        run = run_of(key)
        result = session.run_session(
            run.scenario, rg.Private(run.truth, 3), strategy, seq(run)
        )
        assert result.probed_withheld == 0, key
        assert result.refused_calls == 0, key
        assert all(space.Split(run.scenario).admits(s) for s, _ in (
            (space.setting_of_call(c, run.scenario), r) for c, r in result.trace
        )), key  # fmt: skip


def test_the_placeholder_replay_reaches_no_withheld_setting_and_matches_its_fixture():
    fixture = PRODUCT / "fixtures" / agent.FIXTURE
    data = json.loads(fixture.read_text())
    assert data["label"] == agent.LABEL and "not a model run" in data["label"]
    calibration = _results("calibration.json")
    result = agent.replay(fixture, calibration)
    assert result.probed_withheld == 0
    assert result.strategy == "scripted placeholder"
    assert result.outcome == data["outcome"]


def test_a_tampered_placeholder_fixture_is_refused(tmp_path):
    fixture = PRODUCT / "fixtures" / agent.FIXTURE
    data = json.loads(fixture.read_text())
    data["calls"][0]["result"]["ln_gain"] += 1e-3
    path = tmp_path / "f.json"
    path.write_text(json.dumps(data))
    with pytest.raises(agent.ReplayMismatch):
        agent.replay(path, _results("calibration.json"))


def test_freeze_precedes_every_withheld_measurement(tmp_path):
    """The frozen candidates are in the ledger before the evaluator's bench
    exists, and every withheld capture comes after."""
    run = run_of("U1")
    events = []
    original = session.instruments

    def watched(scenario, private, seed):
        events.append(("bench", seed))
        return original(scenario, private, seed)

    def frozen(ledger):
        events.append(("frozen", tuple(f.candidate for f in ledger.frozen)))

    session.instruments = watched
    try:
        result = session.run_session(
            run.scenario,
            rg.Private(run.truth, 1),
            "S3",
            seq(run),
            out_dir=tmp_path,
            on_freeze=frozen,
        )
    finally:
        session.instruments = original
    assert events[0] == ("bench", 1)
    assert events[1][0] == "frozen" and set(events[1][1]) == set(result.tie_group)
    assert events[2] == ("bench", rg.EVALUATOR_SEED_OFFSET + 1)
    ledger = result.ledger
    assert ledger is not None and [f.candidate for f in ledger.finals] == [
        f.candidate for f in ledger.frozen
    ]
    segments = [segment for segment, _, _ in result.captures]
    assert segments == ["development"] * result.readings + ["withheld"] * len(
        run.scenario.withheld
    )
    recorded = report.run_data(result, run.scenario, "calibration")["segments"]
    assert [s["configuration"]["seed"] for s in recorded] == [
        seed for event, seed in (events[0], events[2]) if event == "bench"
    ]


def _reachable(*roots):
    """Every object reachable from ``roots`` through instance state, the
    containers, the cells and defaults of closures, and bound methods; not
    through modules, classes, or a function's globals (the registration
    module holds the scenarios' truths as constants)."""
    seen: dict[int, object] = {}
    stack = list(roots)
    while stack:
        obj = stack.pop()
        if id(obj) in seen or isinstance(obj, (type, types.ModuleType)):
            continue
        seen[id(obj)] = obj
        if isinstance(obj, types.FunctionType):
            stack += [c.cell_contents for c in obj.__closure__ or ()]
            stack += list(obj.__defaults__ or ())
            stack += list((obj.__kwdefaults__ or {}).values())
        elif isinstance(obj, types.MethodType):
            stack += [obj.__self__, obj.__func__]
        else:
            stack += gc.get_referents(obj)
    return seen.values()


@pytest.mark.parametrize("key", ["C2a", "C1", "C2e"])
def test_the_built_bench_and_the_tools_hold_no_private_part(key):
    run = run_of(key)
    sc = run.scenario
    private = rg.Private(run.truth, 5)
    bench = space.DevelopmentBench(session.instruments(sc, private, 5), space.Split(sc))
    allowlist, arguments = space.development_tools(bench, sc.budget)
    held = list(_reachable(bench, allowlist, arguments))
    assert any(isinstance(o, space.DevelopmentBench) for o in held)  # the walk ran
    leaked = [o for o in held if isinstance(o, (rg.Private, rg.Truth))]
    assert leaked == []


def test_a_changed_candidate_after_the_final_evaluation_is_a_new_cycle(tmp_path):
    run = run_of("C2a")
    result = session.run_session(
        run.scenario, rg.Private(run.truth, 1), "S3", seq(run), out_dir=tmp_path
    )
    ledger = result.ledger
    assert ledger is not None
    frozen = ledger.frozen[0]
    with pytest.raises(ContractError):
        ledger.freeze(frozen.candidate, "2", frozen.artifacts)
    from pbc.evidence.records import Attempt

    with pytest.raises(ContractError, match="new cycle"):
        ledger.add_attempt(
            Attempt("again", frozen.candidate, ledger.cycle, "completed")
        )
    ledger.new_cycle("the candidate changed after its final evaluation")
    ledger.add_attempt(Attempt("again", frozen.candidate, ledger.cycle, "completed"))
    assert ledger.cycle == 2


# -- one source of truth ------------------------------------------------------------


def test_every_route_decides_through_rule(monkeypatch, tmp_path):
    calls = {"decide": 0, "score": 0}
    decide, score = rule.decide, rule.score

    def spy_decide(*a, **k):
        calls["decide"] += 1
        return decide(*a, **k)

    def spy_score(*a, **k):
        calls["score"] += 1
        return score(*a, **k)

    monkeypatch.setattr(rule, "decide", spy_decide)
    monkeypatch.setattr(rule, "score", spy_score)
    run = run_of("C2a")
    for strategy in (select.S1, select.S2, select.S3):
        before = dict(calls)
        session.run_session(run.scenario, rg.Private(run.truth, 1), strategy, seq(run))
        assert (
            calls["decide"] > before["decide"] and calls["score"] > before["score"]
        ), strategy
    before = dict(calls)
    agent.replay(PRODUCT / "fixtures" / agent.FIXTURE, _results("calibration.json"))
    assert calls["decide"] > before["decide"] and calls["score"] > before["score"]
    # The controls and the comparison run sessions, so they decide through
    # rule as well; their classification reads only the session's outcome.
    from pbc.products.discovery_lab import compare, controls

    assert "decide" not in vars(controls) and "decide" not in vars(compare)


def test_the_four_outcomes_only():
    assert rule.OUTCOMES == (
        "decided",
        "not distinguishable by the allowed measurements",
        "inconclusive within the budget",
        "outside the family",
    )


# -- the cases ----------------------------------------------------------------------


def test_the_underdetermined_case_ends_not_distinguishable_with_its_evidence():
    """U1, seed 1: the tie group holds F5a and F5b, with both fits, their
    chi^2, and Delta_struct to rounding; never a forced choice."""
    run = run_of("U1")
    result = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", seq(run))
    assert result.outcome == rule.NOT_DISTINGUISHABLE
    assert {"F5a", "F5b"} <= set(result.tie_group) and result.decided is None
    last = result.looks[-1]
    assert last["fits"]["F5a"]["chi2"] == pytest.approx(
        last["fits"]["F5b"]["chi2"], rel=1e-6
    )
    rival = next(b for b in last["structural"] if b in ("F5a", "F5b"))
    assert (
        last["structural"][rival]["delta_struct"] < last["structural"][rival]["limit"]
    )
    assert [f.candidate for f in result.frozen] == list(result.tie_group)


def test_the_second_node_decides_between_the_equivalent_networks():
    run = run_of("C1")
    result = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", seq(run))
    assert (result.outcome, result.decided) == (rule.DECIDED, "F5a")


def test_a_nested_pair_with_the_smaller_member_true_is_not_decided():
    run = run_of("C7b")
    result = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", seq(run))
    assert result.outcome == rule.INCONCLUSIVE
    assert result.label == "F6 suffices for the data; F6' is not excluded"
    assert result.readings == run.scenario.budget


def _alone_look(
    n_used: int, adaptive: bool = True, recorded: bool = False, top_accepted=True
) -> rule.Decision:
    """A constructed look of the case of the addendum to registration 5:
    candidates F1, F2, F4; F2 is rejected by 5.1 against F4, and F4 by 5.2
    against F1, so R holds F1 alone, and 5.3 is not met for F1 because F2,
    in contention, is not rejected against F1."""
    sc = rg.transfer(("F1", "F2", "F4"))
    chi2 = {"F1": 990.0, "F4": 1040.0, "F2": 1080.0}
    fits = {
        c: identify.Fit(
            c, (0.0,) * member(c).k, x, 1000, member(c).k, True, (), (), (), ""
        )
        for c, x in chi2.items()
    }
    acceptance = {
        c: rule.Acceptance(c != "F1" or top_accepted, True, (), True) for c in fits
    }
    readings = [Reading(sc.development[0], (0.0, 0.0), (1.0, 1.0))] * n_used
    th = rule.Thresholds(sc.looks)
    # the constructed chi^2 meet the thresholds as the case needs
    assert chi2["F2"] - chi2["F4"] >= th("F4", "F2")
    assert chi2["F4"] - chi2["F1"] >= th("F1", "F4")
    assert all(fits[c].p >= rule.contention_level(sc.looks) for c in fits)
    return rule.decide(sc, fits, acceptance, readings, th, 1, adaptive, recorded)


def test_the_top_alone_without_5_3_measures_on():
    """Addendum to registration 5: not "not distinguishable" with a tie
    group of one; the session continues (S3: S1's next setting not yet
    measured; S1 and S2: their next setting)."""
    d = _alone_look(10)
    assert d.remaining == ("F1",) and d.top == "F1"
    assert d.rejected.keys() == {"F2", "F4"}
    assert d.outcome is None and d.decided is None and d.tie_group == ()
    assert d.next_rule == "s1-unmeasured" and d.next_setting is None
    assert rule.ALONE in d.notes
    assert "5.3 not met: F2 is not rejected against F1" in d.notes
    assert _alone_look(10, adaptive=False).next_rule == "strategy"


def test_the_top_alone_without_5_3_is_inconclusive_at_the_end_of_the_budget():
    d = _alone_look(rg.LINEAR_N)
    assert d.n_left == 0
    assert d.outcome == rule.INCONCLUSIVE and d.decided is None
    assert d.tie_group == ("F1",) and d.top == "F1"
    # no rival in R: no n of 5.6, no "beyond 1024 N", no label of 5.6
    assert d.rival is None and d.extrapolation == "" and d.label == ""
    assert rule.ALONE in d.notes


def test_the_top_alone_without_5_3_is_inconclusive_at_once_when_recorded():
    d = _alone_look(10, recorded=True)
    assert d.n_left > 0
    assert d.outcome == rule.INCONCLUSIVE and d.tie_group == ("F1",)


def test_one_candidate_in_r_not_accepted_stays_with_5_7():
    d = _alone_look(10, top_accepted=False)
    assert rule.ALONE not in d.notes and d.next_rule == "s1-unmeasured"
    assert _alone_look(rg.LINEAR_N, top_accepted=False).outcome == rule.OUTSIDE


def test_out_of_family_is_reported_with_the_best_member_not_accepted():
    run = run_of("C6b")
    result = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", seq(run))
    assert result.outcome == rule.OUTSIDE
    assert [f.label for f in result.frozen] == [
        "not accepted (the best member, outside the family)"
    ]


def test_acceptance_needs_p_and_the_residual_check_from_eight_settings():
    run = run_of("C2a")
    sc = run.scenario
    f2 = member("F2")
    u = f2.fitted((50.33e3, 2.635))
    settings = list(sc.development)
    o = f2.predict(u, settings, sc.nodes, sc.port)
    # a slow ripple in the first observable: correlated residuals
    ripple = 0.05 * np.sin(np.arange(len(settings)) * 2 * np.pi / 10)
    readings = [
        Reading(s, (float(v[0] + d), float(v[1])), (0.005, 0.005))
        for s, v, d in zip(settings, o, ripple, strict=True)
    ]
    from pbc.products.discovery_lab.identify import fit

    f = fit(f2, readings, sc.nodes, sc.port)
    a = rule.accept(f, readings, sc.looks)
    assert a.autocorrelation_assessed
    assert any("autocorrelation" in r for r in a.reasons)
    a = rule.accept(f, readings[:7], sc.looks)
    assert not a.autocorrelation_assessed


def test_the_thresholds_follow_registration_4():
    t = rule.Thresholds(21, {("F2", "F1"): 10.0, ("F1", "F2"): -5.0})
    assert t("F2", "F1") == pytest.approx(10.0 * rg.calibration_scale(21))
    assert t("F1", "F2") == pytest.approx(rule.t_seq("F1", "F2", 21))
    assert rule.t_seq("F2", "F4", 21) == pytest.approx(17.92, abs=0.01)
    assert rule.t_seq("F1", "F2", 21) == pytest.approx(14.66, abs=0.01)
    assert not rule.calibrated_pair("F6", "F6'") and rule.calibrated_pair("F2", "F4")


def test_the_comparison_statistics():
    assert rule.sign_test(10, 0) == pytest.approx(0.5**10)
    assert rule.sign_test(0, 0) == 1.0
    low, high = rule.wilson(38, 40)
    assert low < 0.95 < high
    assert rule.cost(12, False, 24) == 12
    assert rule.cost(None, False, 24) == 25 and rule.cost(None, True, 24) == 26
    lam = rule.lambda_up(17.92, 0.99)
    from scipy.stats import ncx2

    assert ncx2.sf(17.92, 2, lam) == pytest.approx(0.99, abs=1e-6)


def test_the_calibration_plan_follows_the_registered_order():
    plan = calibrate.plan(calibrate.part1_runs())
    assert [(c.a, c.b) for c in plan[:2]] == [("F3", "F2dp"), ("F2dp", "F3")]
    assert len({c.key for c in plan}) == len(plan)
    assert not any({c.a, c.b} == {"F6", "F6'"} for c in plan)
    # The comparison's scenarios add no calibration.
    every = calibrate.plan(
        (
            *calibrate.part1_runs(),
            *rg.comparison_runs({0.5: 0.002, 1.5: 0.003, 4.0: 0.004}),
        )
    )
    assert [c.key for c in every] == [c.key for c in plan]
    first = calibrate.null_points(plan)
    again = calibrate.null_points(plan)
    assert all(
        np.array_equal(x, y)
        for p, q in zip(first, again, strict=True)
        for x, y in zip(p, q, strict=True)
    )
    for c, points in zip(plan, first, strict=True):
        low, high = member(c.b).box
        assert all(np.all(low <= u) and np.all(u <= high) for u in points)


def test_the_random_strategy_is_drawn_before_any_reading():
    sc = run_of("C1").scenario
    a, b = select.random_plan(sc, 7), select.random_plan(sc, 7)
    assert a == b and a[:4] == sc.opening and len(a) == sc.budget
    assert all(space.Split(sc).admits(s) for s in a)
    assert {s.node for s in a[4:]} == {0, 1}


# -- the export and its view ---------------------------------------------------------


def _results(name: str) -> dict:
    path = PRODUCT / "results" / "registered" / name
    return json.loads(path.read_text(encoding="utf-8"))


def _resolve(data, path: str):
    for part in path.split("."):
        data = data[int(part)] if isinstance(data, list) else data[part]
    return data


def test_the_view_shows_only_numbers_of_the_export(tmp_path):
    run = run_of("C1")
    result = session.run_session(
        run.scenario, rg.Private(run.truth, 2), "S3", seq(run), out_dir=tmp_path
    )
    paths = report.export(tmp_path, result, run.scenario, "test")
    data = json.loads(paths["run"].read_text())
    page = paths["view"].read_text()
    assert "<script" not in page
    cells = re.findall(r'data-source="([^"]+)">([^<]*)<', page)
    assert len(cells) > 50
    for source, shown in cells:
        assert shown == fmt(_resolve(data, source)), source
    assert render(data) == page
    raw = paths["raw"].read_text().splitlines()
    assert raw[0].startswith("record,segment") and len(raw) == 1 + 513 * len(
        result.captures
    )
    evidence = json.loads((tmp_path / "evidence.json").read_text())
    assert evidence["finals"] and evidence["frozen"]
    assert data["segments"][0]["mode"] == "simulated"
    assert "fig-candidates.svg" in paths["report"].read_text()


def test_the_examples_name_registered_runs():
    known = {r.key for r in (rg.u1(), *rg.controls())}
    examples = sorted((PRODUCT / "examples").glob("*.toml"))
    assert examples
    import tomllib

    for path in examples:
        spec = tomllib.loads(path.read_text())["session"]
        assert spec["run"] in known or spec["run"].startswith("comparison "), path.name
        assert spec["strategy"] in ("S1", "S2", "S3")


def test_the_configuration_digest_names_the_registration():
    run = run_of("C2a")
    record = session.run_record(run.scenario, "S3", 1, seq(run), "calibration")
    assert record.configuration != digest_value({})
    assert record.protocol_version == rg.VERSION


class _ProbeOffOnce:
    """A driver whose first capture has the source probe off the
    generator: the quality gate must refuse it."""

    def __init__(self, driver):
        self.driver = driver
        self.mode = driver.mode
        self.waveforms = getattr(driver, "waveforms", ("sine",))
        self.first = True

    def identity(self):
        return self.driver.identity()

    def set_output(self, *args, **kwargs):
        self.driver.set_output(*args, **kwargs)

    def output_off(self):
        self.driver.output_off()

    def capture(self, rate, samples):
        c = self.driver.capture(rate, samples)
        if self.first:
            self.first = False
            channels = dict(c.channels, source=np.zeros(samples))
            return replace(c, channels=channels)
        return c


def test_an_invalid_capture_is_detected_recorded_and_never_fitted(monkeypatch):
    original = session.instruments

    def wrapped(scenario, private, seed, wrap_driver=None):
        return original(scenario, private, seed, wrap_driver=_ProbeOffOnce)

    monkeypatch.setattr(session, "instruments", wrapped)
    run = run_of("C2a")
    result = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", seq(run))
    _, first_result = result.trace[0]
    assert first_result.ok and first_result.content == {"valid": 0.0}
    assert len(result.readings_list) == result.readings - 1
    assert result.readings_list[0].setting == run.scenario.opening[1]


def test_the_withheld_score_is_the_registered_d2_and_stable():
    """d^2 = r' (J C J' + diag(SE^2))^-1 r, C the inverse of the fit's
    information; also when C is many orders above the SEs (a frozen
    candidate's unidentified direction), where forming the sum fails."""
    rng = np.random.default_rng(0)
    j = rng.normal(size=(6, 3))
    info = rng.normal(size=(3, 3))
    info = info @ info.T + np.eye(3)
    se = rng.uniform(0.1, 1.0, 6)
    r = rng.normal(size=6)
    s = rule.score("x", r, np.zeros(6), j, info, se, 8, wrap_odd=False)
    sigma = j @ np.linalg.inv(info) @ j.T + np.diag(se**2)
    assert s.d2 == pytest.approx(r @ np.linalg.solve(sigma, r), rel=1e-10)
    # One direction with a variance of 1e20: the residual along J's first
    # column is explained away, the rest is scored against the SEs.
    j = np.zeros((2, 1))
    j[0, 0] = 1.0
    s = rule.score("y", np.array([5.0, 0.003]), np.zeros(2), j, np.array([[1e-20]]),
                   np.array([0.002, 0.002]), 8, wrap_odd=False)  # fmt: skip
    assert s.d2 == pytest.approx((0.003 / 0.002) ** 2, rel=1e-6)


def test_the_underdetermined_report_gives_the_map_and_the_deciding_measurement(
    tmp_path,
):
    run = run_of("U1")
    result = session.run_session(
        run.scenario, rg.Private(run.truth, 1), "S3", seq(run), out_dir=tmp_path
    )
    text = report.export(tmp_path, result, run.scenario, "test")["report"].read_text()
    assert "Ra = R1 + R2" in text and "internal node" in text
    assert "not shown to be equal" in text
