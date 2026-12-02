"""The addendum to registration 8.2 (Issue #648): its text and digest, part
1's registered files byte-identical, the amended withheld evaluation
(``rule.assess``) against exact rational references, its order (the
convergence check, Q-g, C-1's "not computable" checks), both flags, the
bound b per setting, U-b, the counting N-i, and the session route, with the
registered scoring of part 1 still the default.

The fixtures (``tests/support/data/discovery-lab-withheld-648.json``) are
replayed withheld scores of part 1, written by
``analysis/evaluability/fixtures.py`` on the branch analysis/648-evaluability:
each score's float inputs, the exact d^2 of 8.2 as a fraction, and the
outcome and flags the archive's own code gives. They illustrate; no
registered result is replaced.
"""

import hashlib
import json
import math
import types
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

import numpy as np
import pytest

from pbc.instruments import SQUARE
from pbc.products.discovery_lab import (
    calibrate,
    compare,
    controls,
    report,
    rule,
    session,
)
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.identify import Fit

ROOT = Path(__file__).parents[2]
PLAN = ROOT / ".agents/plans/642-system-discovery-lab.md"
REGISTERED = ROOT / "products/discovery-lab/results/registered"
FIXTURES = json.loads(
    (ROOT / "tests/support/data/discovery-lab-withheld-648.json").read_text()
)["cases"]

# The SHA-256 of part 1's registered inputs and results when the addendum
# was written (Issue #648's plan); the addendum changes none of them.
UNCHANGED = {
    "products/discovery-lab/registration.md": (
        "06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0"
    ),
    "products/discovery-lab/registration-addendum-14.md": (
        "fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660"
    ),
    "products/discovery-lab/registration-addendum-5.md": (
        "47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d"
    ),
    "products/discovery-lab/results/registered/calibration.json": (
        "15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799"
    ),
    "products/discovery-lab/results/registered/controls.json": (
        "20722a172929e1a2d7a0466d54de8a75a3fb0b5f46f340465cdd1ddfe5ebdb12"
    ),
    "products/discovery-lab/results/registered/comparison.json": (
        "1d30c6115047fc00ff8de78c12c74df89aca43c2ce62d9d6616c1c6bfc6cd04f"
    ),
}


def refuse_least_squares(patch: pytest.MonkeyPatch) -> None:
    """Replace the least-squares solves by a function that raises."""

    def refuse(*args, **kwargs):
        raise AssertionError("a least-squares solve in the amended evaluation")

    patch.setattr(np.linalg, "lstsq", refuse)
    patch.setattr("scipy.linalg.lstsq", refuse)


@pytest.fixture(autouse=True)
def no_truncating_solve(monkeypatch):
    """Every test here runs with the least-squares solves refused, so a
    silent fallback to them cannot pass."""
    refuse_least_squares(monkeypatch)


def fit_of(jacobian, information=None, a5=0.0, a6=0.0, conv=0.0) -> Fit:
    j = np.asarray(jacobian, float)
    info = j.T @ j if information is None else np.asarray(information, float)
    return Fit(
        member="X",
        u=tuple(0.0 for _ in range(j.shape[1])),
        chi2=0.0,
        n=j.shape[0],
        k=j.shape[1],
        converged=True,
        covariance=(),
        information=tuple(map(tuple, info)),
        autocorrelation=(),
        message="",
        jacobian=tuple(map(tuple, j)),
        a5=a5,
        a6=a6,
        conv=conv,
    )


def fixture_fit(case) -> Fit:
    e = case["expected"]
    return fit_of(
        case["fit_jacobian"], case["information"], e["a5"], e["a6"], e["conv"]
    )


def assess_case(case, found=None) -> rule.Assessment:
    return rule.assess(
        case["label"],
        np.array(case["r"]),
        np.zeros(len(case["r"])),
        np.array(case["jacobian"]),
        fixture_fit(case) if found is None else found,
        np.array(case["se"]),
        case["m"],
        wrap_odd=False,  # r is stored wrapped
    )


def case(name: str):
    return next(c for c in FIXTURES if c["case"] == name)


def exact(c) -> Fraction:
    return Fraction(c["d2_exact"])


# -- the addendum's text, and part 1 unchanged -------------------------------------


def test_addendum_8_2_copy_matches_its_digest():
    copied = (ROOT / rg.ADDENDUM_8_2_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.ADDENDUM_8_2_DIGEST
    earlier = (rg.DIGEST, rg.ADDENDUM_14_DIGEST, rg.ADDENDUM_5_DIGEST)
    assert rg.ADDENDUM_8_2_DIGEST not in earlier
    text = copied.decode()
    assert all(d in text for d in earlier)
    for value in ("delta* = 10", "P = 0.8", "max(1e-6, a5", "1e-6 max(|d^2|, d_w)"):
        assert value in text
    if PLAN.is_file():  # the plan's text between its own markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- addendum-8-2:begin -->\n")
        end = lines.index("<!-- addendum-8-2:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        for marker in ("registration", "addendum-14", "addendum-5"):
            assert begin > lines.index(f"<!-- {marker}:end -->\n")


def test_the_registration_the_earlier_addenda_and_part_1_results_are_unchanged():
    for path, digest in UNCHANGED.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    assert UNCHANGED["products/discovery-lab/registration.md"] == rg.DIGEST
    manifest = (REGISTERED / "manifest.yaml").read_text()
    for name in ("calibration.json", "controls.json", "comparison.json"):
        assert (
            UNCHANGED[f"products/discovery-lab/results/registered/{name}"] in manifest
        )


def test_the_addendums_values_are_the_constants():
    assert rg.EVALUABILITY_DELTA == 10.0 and rg.EVALUABILITY_POWER == 0.8
    assert rg.RESOLUTION_LOWER_LIMIT == 1e-6 and rg.REFINEMENT_BOUND == 1e-6
    assert rg.REFERENCE_STEP == 1e-5 and rg.CHECK_STEP == 1e-6


# -- the bound b, U-a and U-b -------------------------------------------------


# (d_w, m) -> b at delta* = 10 SE, P = 0.8: the archive's mac/bounds.txt and
# the addendum's item 4 (part 1; part 2a R1, R2, R3; part 2b illustrative).
BOUNDS = {
    (2, 4): 1.96,
    (2, 8): 1.87,
    (6, 8): 1.58,
    (2, 14): 1.80,
    (6, 14): 1.52,
    (2, 1): 2.19,
    (2, 5): 1.93,
    (60, 4): 0.86,
    (60, 5): 0.84,
}


@pytest.mark.parametrize("dof,m", sorted(BOUNDS))
def test_the_bound_per_setting_is_the_archives(dof, m):
    b = rule.power_bound(dof, m)
    assert b is not None and round(b, 2) == BOUNDS[(dof, m)]
    # at rho = b the setting has power P against delta*
    limit = rg.chi2_quantile(rg.withheld_level(m), dof)
    from scipy.stats import ncx2

    assert ncx2.sf(limit, dof, 100.0 / (1.0 + b * b)) == pytest.approx(0.8, abs=1e-9)


def test_every_registered_setting_type_of_part_1_has_a_bound():
    """U-a: every (d_w, m) of part 1's scenarios reaches the power."""
    comparison = json.loads((REGISTERED / compare.FILE).read_text())
    ks = {float(m): v["k"] for m, v in comparison["couplings"].items()}
    runs = [*controls.all_runs(), *rg.comparison_runs(ks)]
    types_ = set()
    for r in runs:
        m = len(r.scenario.withheld)
        for w in r.scenario.withheld:
            types_.add((6 if w.waveform == SQUARE else 2, m))
    assert types_ <= set(BOUNDS)
    assert all(rule.power_bound(dof, m) is not None for dof, m in types_)


def test_unreachable_power_reads_b_zero_and_flags_low_power_by_design(monkeypatch):
    """U-b: where delta*^2 <= lambda, b := 0, a setting with any width along
    an unresolved direction is not evaluable, and every evaluable setting
    carries the low-power flag."""
    monkeypatch.setattr(rule, "EVALUABILITY_DELTA", 1.0)
    assert rule.power_bound(2, 8) is None
    regular = assess_case(case("regular passed (sine)"))
    assert regular.outcome == rule.PASSED and regular.bound == 0.0
    assert not regular.power_reachable and regular.low_power
    weak = assess_case(case("weak evaluable, passed, unresolved direction"))
    assert weak.outcome == rule.NOT_EVALUABLE and weak.reason == rule.UNRESOLVED_WIDTH


# -- the replayed scores against the exact references ------------------------------


@pytest.mark.parametrize("c", FIXTURES, ids=lambda c: c["case"])
def test_the_replayed_scores_get_the_archives_outcome(c):
    a = assess_case(c)
    e = c["expected"]
    assert (a.outcome, a.reason) == (e["outcome"], e["reason"])
    assert (a.low_power, a.unresolved_direction) == (
        e["low_power"],
        e["unresolved_direction"],
    )
    assert a.n_unresolved == e["n_u"] and a.tau == pytest.approx(e["tau"], rel=1e-12)
    assert a.bound == pytest.approx(e["bound"], rel=1e-9)
    if a.evaluable:
        # C-1 equals the registered formula computed exactly, with the same
        # pass or fail
        d2 = exact(c)
        assert abs(Fraction(a.d2) - d2) <= Fraction(1, 10**7) * d2
        assert a.passed == (d2 <= Fraction(c["limit"]))


# The not-evaluable fixtures against their exact references (Issue #655).
# AGREES: C-1 agrees with the exact d^2 to the tolerance of the evaluable
# settings above (observed on macOS arm64: relative 3.5e-10 and 6e-17).
# DEVIATES: agreement is not expected and the deviation is recorded: the
# unresolved width makes the inner matrix so ill-conditioned that C-1's own
# checks (Q-g bypassed) call d^2 not computable, with the reason given.
# Observed on macOS arm64: d^2 0.70609 against an exact 0.70290 (relative
# +0.45 %) for the flip of part 1, which the fixture "C-1 unreliable" repeats
# (the same score); d^2 -9.3e-10 against an exact 1.3e-12 for the negative.
# The bounds leave room for another platform's rounding: a relative
# deviation of at most 5 %, and for the negative an absolute one below the
# rule's refinement tolerance 1e-6 dof, so only its sign is wrong.
AGREEMENT = Fraction(1, 10**7)
AGREES = "agrees"
DEVIATES = "deviates"
NOT_EVALUABLE_REFERENCES = {
    # case: (agreement, C-1's reason with Q-g bypassed, exact d^2 <= limit)
    "not evaluable: unresolved width, a flip of part 1": (
        DEVIATES,
        rule.UNRELIABLE,
        True,
    ),
    "not evaluable: unresolved width, C-1 negative": (DEVIATES, rule.NEGATIVE, True),
    "not evaluable: unresolved width, C-1 unreliable": (
        DEVIATES,
        rule.UNRELIABLE,
        True,
    ),
    "not evaluable: references not converged, failed otherwise": (
        AGREES,
        None,
        False,
    ),
    "not evaluable: references not converged, passed otherwise": (
        AGREES,
        None,
        True,
    ),
}


def test_every_not_evaluable_fixture_has_an_exact_reference_record():
    names = {
        c["case"] for c in FIXTURES if c["expected"]["outcome"] == rule.NOT_EVALUABLE
    }
    assert names == set(NOT_EVALUABLE_REFERENCES) and len(names) == 5


@pytest.mark.parametrize(
    "name", sorted(NOT_EVALUABLE_REFERENCES), ids=lambda name: name
)
def test_a_not_evaluable_fixture_against_its_exact_reference(name, monkeypatch):
    agreement, c1_reason, within_limit = NOT_EVALUABLE_REFERENCES[name]
    c = case(name)
    d2 = exact(c)
    assert (d2 <= Fraction(c["limit"])) == within_limit
    a = assess_case(c)
    # never passed or failed, whatever the exact d^2 would give
    assert a.outcome == rule.NOT_EVALUABLE == c["expected"]["outcome"]
    assert not a.evaluable and not a.passed
    assert not a.low_power and not a.unresolved_direction
    assert a.limit == pytest.approx(c["limit"], rel=1e-12)
    deviation = Fraction(a.d2) - d2
    if agreement == AGREES:
        assert abs(deviation) <= AGREEMENT * d2
    elif c1_reason == rule.NEGATIVE:
        assert a.d2 < 0 < d2
        assert abs(deviation) <= Fraction(1, 10**6) * a.dof
    else:
        assert AGREEMENT * d2 < abs(deviation) <= Fraction(5, 100) * d2
    # where it deviates, C-1's own checks also refuse the score
    bypass_q_g(monkeypatch)
    alone = assess_case(c)
    if c1_reason is None:
        assert (alone.outcome, alone.reason) == (a.outcome, a.reason)
    else:
        assert (alone.outcome, alone.reason) == (rule.NOT_COMPUTABLE, c1_reason)
    assert Fraction(alone.d2) == Fraction(a.d2)  # the diagnostics are the same


def test_c1_differs_from_the_registered_code_only_where_it_truncated():
    """The flip of part 1: the registered code (lstsq) failed it; the exact
    formula passes; the amended rule calls it not evaluable."""
    c = case("not evaluable: unresolved width, a flip of part 1")
    assert not c["passed_registered"] and exact(c) <= Fraction(c["limit"])
    assert assess_case(c).outcome == rule.NOT_EVALUABLE


def bypass_q_g(monkeypatch):
    """Q-g bypassed (b infinite), to reach C-1's checks on a fixture that
    Q-g makes not evaluable."""
    monkeypatch.setattr(rule, "power_bound", lambda dof, m: math.inf)


def test_a_negative_d2_is_not_computable(monkeypatch):
    bypass_q_g(monkeypatch)
    c = case("not evaluable: unresolved width, C-1 negative")
    a = assess_case(c)
    assert exact(c) > 0 and a.d2 < 0
    assert (a.outcome, a.reason) == (rule.NOT_COMPUTABLE, rule.NEGATIVE)
    assert not a.low_power and not a.unresolved_direction


def test_an_unreliable_solve_is_not_computable(monkeypatch):
    bypass_q_g(monkeypatch)
    a = assess_case(case("not evaluable: unresolved width, C-1 unreliable"))
    assert (a.outcome, a.reason) == (rule.NOT_COMPUTABLE, rule.UNRELIABLE)
    assert a.refinement > 1e-6 * max(abs(a.d2), a.dof)


def test_an_inner_matrix_not_positive_definite_is_not_computable():
    found = fit_of(np.eye(2), information=-1e6 * np.eye(2))
    a = rule.assess(
        "x", np.ones(2), np.zeros(2), np.eye(2), found, np.ones(2), 8, False
    )
    assert (a.outcome, a.reason) == (rule.NOT_COMPUTABLE, rule.NOT_POSITIVE_DEFINITE)
    assert math.isnan(a.d2)


def test_a_non_finite_input_is_not_computable():
    found = fit_of(np.eye(2))
    a = rule.assess(
        "x",
        np.array([np.nan, 0.0]),
        np.zeros(2),
        np.eye(2),
        found,
        np.ones(2),
        8,
        False,
    )
    assert (a.outcome, a.reason) == (rule.NOT_COMPUTABLE, rule.NON_FINITE)


# -- check (iv) near zero (the plan's 11.5) -------------------------------------------


def regular(r, se=(0.01, 0.01)):
    """A regular fit, prediction Jacobian, and residual r at d_w = 2."""
    found = fit_of([[3.0, 0.0], [0.0, 2.0], [1.0, 1.0]])
    j = np.array([[0.5, 0.1], [0.2, 0.3]])
    return rule.assess(
        "x", np.asarray(r, float), np.zeros(2), j, found, np.array(se), 8, False
    )


def test_d2_exactly_zero_passes_without_a_division():
    a = regular([0.0, 0.0])
    assert a.d2 == 0.0 and a.refinement == 0.0
    assert (a.outcome, a.reason) == (rule.PASSED, None)


def test_a_tiny_d2_is_scored_not_marked():
    a = regular([1e-8, -2e-8])
    assert 0 < a.d2 < 1e-9
    assert (a.outcome, a.reason) == (rule.PASSED, None)


@pytest.mark.parametrize("scale", [0.5, 3.0])  # d^2 below and above d_w = 2
@pytest.mark.parametrize("side", [-1, +1])
def test_the_refinement_bound_at_its_edge(monkeypatch, scale, side):
    probe = regular([0.01, 0.0])
    r = np.array([0.01, 0.0]) * math.sqrt(scale * 2 / probe.d2)
    d2 = regular(r).d2
    assert d2 == pytest.approx(scale * 2, rel=1e-9)
    edge = 1e-6 * max(abs(d2), 2)
    monkeypatch.setattr(rule, "_refinement", lambda *args: edge * (1 + side * 1e-9))
    a = regular(r)
    expected = (
        (rule.NOT_COMPUTABLE, rule.UNRELIABLE) if side > 0 else (rule.PASSED, None)
    )
    assert (a.outcome, a.reason) == expected


# -- the convergence check (K-3) and its precedence ---------------------------


def weak_fit(conv, a5=0.0, a6=0.0):
    """A fit with one unresolved direction (s_2 / s_1 = 1e-9)."""
    return fit_of(np.diag([1.0, 1e-9]), a5=a5, a6=a6, conv=conv)


def test_tau_is_the_largest_of_the_lower_limit_and_both_gaps():
    assert rule.resolution(weak_fit(0.0)).tau == 1e-6
    assert rule.resolution(weak_fit(0.0, a5=3e-6, a6=2e-6)).tau == 3e-6
    assert rule.resolution(weak_fit(0.0, a5=2e-6, a6=5e-6)).tau == 5e-6


@pytest.mark.parametrize("a5,a6", [(0.0, 0.0), (3e-6, 1e-7), (1e-7, 4e-4)])
def test_the_convergence_check_at_its_edge(a5, a6):
    tau = max(1e-6, a5, a6)
    assert rule.resolution(weak_fit(tau, a5, a6)).converged
    assert not rule.resolution(weak_fit(math.nextafter(tau, 1.0), a5, a6)).converged


def test_a_fit_not_converged_makes_every_setting_not_evaluable_before_q_g():
    j = np.array([[0.0, 1.0], [1.0, 0.0]])  # one row along the weak direction
    for conv, reason in ((1e-3, rule.NOT_CONVERGED), (1e-7, rule.UNRESOLVED_WIDTH)):
        a = rule.assess(
            "x", np.zeros(2), np.zeros(2), j, weak_fit(conv), np.ones(2), 8, False
        )
        assert (a.outcome, a.reason) == (rule.NOT_EVALUABLE, reason)
        assert a.rho_g > a.bound  # Q-g alone would also mark it
    # a setting with no width along the weak direction is evaluable when
    # converged, and not evaluable by the check when not
    j = np.array([[1.0, 0.0], [0.5, 0.0]])
    a = rule.assess(
        "x", np.zeros(2), np.zeros(2), j, weak_fit(1e-7), np.ones(2), 8, False
    )
    assert a.outcome == rule.PASSED and a.rho_g == 0.0
    a = rule.assess(
        "x", np.zeros(2), np.zeros(2), j, weak_fit(1e-3), np.ones(2), 8, False
    )
    assert (a.outcome, a.reason) == (rule.NOT_EVALUABLE, rule.NOT_CONVERGED)
    assert a.d2 == 0.0  # the diagnostics are kept


def test_the_convergence_check_can_hide_a_failure_and_names_it():
    """The fixture of part 1 that fails by its d^2 on a fit whose references
    are not converged: not evaluable, with the reason; its d^2 is kept."""
    c = case("not evaluable: references not converged, failed otherwise")
    a = assess_case(c)
    assert (a.outcome, a.reason) == (rule.NOT_EVALUABLE, rule.NOT_CONVERGED)
    assert a.d2 > a.limit and a.rho_g <= a.bound
    assert not a.low_power and not a.unresolved_direction
    converged = replace(fixture_fit(c), conv=0.0)
    assert assess_case(c, converged).outcome == rule.FAILED


def test_the_resolution_needs_the_jacobians_accuracy():
    with pytest.raises(ValueError, match="with_accuracy"):
        rule.resolution(fit_of(np.eye(2), a5=math.nan))


# -- flag 2: an unresolved parameter direction, not rho_g > 0 -------------------------


def test_the_unresolved_direction_flag_is_n_u_not_rho_g():
    j = np.array([[1.0, 0.0], [0.5, 0.0]])  # no component along the weak direction
    a = rule.assess(
        "x", np.zeros(2), np.zeros(2), j, weak_fit(0.0), np.ones(2), 8, False
    )
    assert a.outcome == rule.PASSED and a.rho_g == 0.0 and a.n_unresolved == 1
    assert a.unresolved_direction
    regular_ = assess_case(case("regular passed (sine)"))
    assert regular_.n_unresolved == 0 and not regular_.unresolved_direction


def test_flags_are_set_at_evaluable_settings_only():
    for c in FIXTURES:
        a = assess_case(c)
        if not a.evaluable:
            assert not a.low_power and not a.unresolved_direction


# -- the counting N-i ------------------------------------------------------------------


P, F, NE, NC = rule.PASSED, rule.FAILED, rule.NOT_EVALUABLE, rule.NOT_COMPUTABLE


@pytest.mark.parametrize(
    "outcomes,category",
    [
        ([P, P], P),
        ([P, F], F),
        ([NE, F], F),  # failure first: a not-converged fit beside a failure
        ([NE, NE, F, P], F),
        ([P, NE], rule.PARTLY),
        ([P, NC], rule.PARTLY),
        ([NE, NC], rule.WHOLLY),
        ([NE], rule.WHOLLY),
        ([], F),  # no scored setting is not a pass, as in 8.2
    ],
)
def test_the_session_category_is_failure_first(outcomes, category):
    assert rule.withheld_category(outcomes) == category


def test_an_unknown_outcome_is_refused():
    with pytest.raises(ValueError):
        rule.withheld_category([P, "unknown"])


def test_the_counting_reports_categories_reasons_and_flags_apart():
    by_name = {c["case"]: assess_case(c) for c in FIXTURES}

    def result(*names):
        frozen = [types.SimpleNamespace(assessments=[by_name[n] for n in names])]
        category = rule.withheld_category([by_name[n].outcome for n in names])
        return types.SimpleNamespace(frozen=frozen, withheld_category=category)

    results = [
        result("regular passed (sine)", "regular passed with the low-power flag"),
        result(
            "weak evaluable, passed, unresolved direction",
            "not evaluable: unresolved width, a flip of part 1",
        ),
        result("not evaluable: references not converged, failed otherwise"),
        result(
            "regular failed",
            "not evaluable: references not converged, passed otherwise",
        ),
    ]
    counted = compare.withheld_counting(results)
    cats = {c: v["count"] for c, v in counted["categories"].items()}
    assert cats == {P: 1, rule.PARTLY: 1, rule.WHOLLY: 1, F: 1}
    assert counted["sessions"] == 4
    assert counted["reasons"] == {rule.NOT_CONVERGED: 2, rule.UNRESOLVED_WIDTH: 1}
    assert counted["settings"] == {P: 3, F: 1, NE: 3, NC: 0}
    assert counted["flags"]["low power"] == {"settings": 1, "sessions": 1}
    assert counted["flags"]["unresolved parameter direction"] == {
        "settings": 1,
        "sessions": 1,
    }


# -- the session route; part 1's registered scoring stays the default ---------


CALIBRATION = json.loads((REGISTERED / calibrate.FILE).read_text())


def c1_session(**kwargs):
    run = next(r for r in controls.all_runs() if r.key == "C1")
    th = calibrate.thresholds(run.scenario, CALIBRATION)
    return session.run_session(
        run.scenario, rg.Private(run.truth, 1), "S3", th, "", **kwargs
    )


def test_an_amended_session_assesses_every_withheld_setting(monkeypatch):
    """C1 seed 1 (no F4; reproducible across the platforms examined): the
    frozen fit's accuracy and two settings equal the replayed fixtures. The
    capture reader's own sine fits use a least-squares solve, so it is
    refused only within each withheld assessment."""
    monkeypatch.undo()
    assess = rule.assess

    def guarded(*args, **kwargs):
        with pytest.MonkeyPatch.context() as inner:
            refuse_least_squares(inner)
            return assess(*args, **kwargs)

    monkeypatch.setattr(rule, "assess", guarded)
    result = c1_session(evaluability=True)
    (frozen,) = result.frozen
    assert not frozen.scores and len(frozen.assessments) == 14
    fixtures = {c["label"]: c for c in FIXTURES if c["run"] == "control C1 S3"}
    assert len(fixtures) == 2
    e = next(iter(fixtures.values()))["expected"]
    # a5 and a6 are differences at the rounding level (about 5e-8 here) and
    # differ between platforms (4.5e-8 on macOS arm64, 5.3e-8 on Linux
    # x86-64 for a5); what the rule uses is that both stay below the lower
    # limit 1e-6 of tau, here and in the replayed fixture.
    assert 0.0 < frozen.fit.a5 < 1e-6 and 0.0 < e["a5"] < 1e-6
    assert 0.0 < frozen.fit.a6 < 1e-6 and 0.0 < e["a6"] < 1e-6
    assert all(a.tau == 1e-6 for a in frozen.assessments)
    assert frozen.fit.conv < 1e-8 and e["conv"] < 1e-8  # both far below tau
    for a in frozen.assessments:
        if a.setting in fixtures:
            c = fixtures[a.setting]
            assert (a.outcome, a.low_power) == (
                c["expected"]["outcome"],
                c["expected"]["low_power"],
            )
            assert a.d2 == pytest.approx(float(exact(c)), rel=1e-7)
    assert result.withheld_category == P and result.withheld_passed
    summary = result.summary()
    assert summary["withheld_category"] == P
    assert {s["outcome"] for s in summary["frozen"][0]["settings"]} == {P}
    evaluations = [e.evaluation for e in result.ledger.finals]
    assert all(e.evaluator == session.EVALUATOR_AMENDED for e in evaluations)


def test_part_1_keeps_the_registered_score_by_default(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the amended evaluation on part 1's route")

    monkeypatch.undo()  # the registered score's own lstsq must run here
    monkeypatch.setattr(session, "with_accuracy", refuse)
    monkeypatch.setattr(rule, "assess", refuse)
    result = c1_session()
    (frozen,) = result.frozen
    assert len(frozen.scores) == 14 and not frozen.assessments
    assert result.withheld_category is None and not result.amended
    summary = result.summary()
    assert "withheld_category" not in summary
    assert set(summary["frozen"][0]) == {
        "candidate",
        "label",
        "withheld_passed",
        "failed_settings",
    }
    evaluations = [e.evaluation for e in result.ledger.finals]
    assert all(e.evaluator == session.EVALUATOR for e in evaluations)


# -- the export of an amended session (review 07, M1) ------------------------------

DIAGNOSTICS = {"a5", "a6", "conv", "tau", "n_unresolved", "rho_g", "rho_f", "d2"}


def _strict(text: str):
    def refuse(constant):
        raise AssertionError(f"{constant} in the export")

    return json.loads(text, parse_constant=refuse)


def test_an_amended_export_keeps_the_categories_and_every_assessment(
    monkeypatch, tmp_path
):
    """The export of an amended session carries the session's and the
    candidate's category and every setting's assessment with the
    diagnostics of the addendum's item 5; a partly not-evaluable candidate
    is not shown as a plain withheld failure. Part 1's export keeps its
    shape."""
    monkeypatch.undo()  # the capture reader's sine fits use a least-squares solve
    run = next(r for r in controls.all_runs() if r.key == "C1")
    result = c1_session(evaluability=True)
    (frozen,) = result.frozen
    frozen.assessments[0] = replace(
        frozen.assessments[0],
        outcome=rule.NOT_EVALUABLE,
        reason=rule.UNRESOLVED_WIDTH,
        d2=math.nan,
        rho_g=math.inf,
        low_power=False,
        unresolved_direction=False,
    )
    assert result.withheld_category == rule.PARTLY and not frozen.passed
    paths = report.export(tmp_path / "amended", result, run.scenario, "test")
    data = _strict(paths["run"].read_text())
    assert data["withheld_category"] == rule.PARTLY
    (entry,) = data["frozen"]
    assert entry["withheld_category"] == rule.PARTLY and entry["scores"] == []
    assessments = entry["assessments"]
    assert [a["setting"] for a in assessments] == [
        a.setting for a in frozen.assessments
    ]
    for a in assessments:
        assert DIAGNOSTICS | {"refinement", "bound", "outcome", "reason"} <= set(a)
    first = assessments[0]
    assert (first["outcome"], first["reason"]) == (
        rule.NOT_EVALUABLE,
        rule.UNRESOLVED_WIDTH,
    )
    assert first["d2"] is None and first["rho_g"] is None
    assert {a["outcome"] for a in assessments[1:]} == {P}
    assert all(isinstance(a["d2"], float) for a in assessments[1:])
    text = paths["report"].read_text()
    assert text.count(f"**{rule.PARTLY}**") == 2
    assert rule.UNRESOLVED_WIDTH in text and "not computed" in text
    assert paths["withheld"].read_text().startswith("<?xml")

    part_1 = c1_session()
    paths = report.export(tmp_path / "part-1", part_1, run.scenario, "test")
    data = _strict(paths["run"].read_text())
    assert "withheld_category" not in data
    (entry,) = data["frozen"]
    assert "assessments" not in entry and "withheld_category" not in entry
    assert len(entry["scores"]) == 14
    assert "addendum to registration 8.2" not in paths["report"].read_text()


# -- an unavailable withheld measurement (review 08, M1; the owner's decision
# of 2026-12-02) ---------------------------------------------------------------


def unavailable_session(indices, **kwargs):
    """C1 seed 1 with the withheld captures at ``indices`` (in the
    registered order) read as unavailable: no values and no SEs, as the
    capture reader returns a rejected capture. Development readings are
    untouched: the reader is wrapped only after the candidates are frozen."""
    read = session.read_capture
    state = {"frozen": False, "next": 0}

    def reader(capture, setting, port):
        m = read(capture, setting, port)
        if not state["frozen"]:
            return m
        k = state["next"]
        state["next"] += 1
        if k in indices:
            return replace(m, values=None, ses=None, note="rejected (test)")
        return m

    def frozen(ledger):
        state["frozen"] = True

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(session, "read_capture", reader)
        result = c1_session(on_freeze=frozen, **kwargs)
    assert state["next"] == 14
    return result


def test_one_unavailable_measurement_with_the_others_passed(monkeypatch):
    monkeypatch.undo()  # the capture reader's sine fits use a least-squares solve
    result = unavailable_session({3}, evaluability=True)
    (frozen,) = result.frozen
    assert len(frozen.assessments) == 14  # every registered setting, none skipped
    held = frozen.assessments[3]
    assert (held.outcome, held.reason) == (rule.NOT_EVALUABLE, rule.UNAVAILABLE)
    assert math.isnan(held.d2) and not held.low_power
    assert not held.unresolved_direction
    assert held.dof >= 2
    assert {a.outcome for i, a in enumerate(frozen.assessments) if i != 3} == {P}
    assert result.withheld_category == rule.PARTLY and not result.withheld_passed
    assert not frozen.passed
    (final,) = result.ledger.finals
    assert final.evaluation.correct is None
    assert held.setting not in final.evaluation.metrics
    assert final.evaluation.resources == {"withheld settings": 14}


def test_every_measurement_unavailable_is_wholly_not_evaluable(monkeypatch):
    monkeypatch.undo()
    result = unavailable_session(set(range(14)), evaluability=True)
    (frozen,) = result.frozen
    assert len(frozen.assessments) == 14
    assert {(a.outcome, a.reason) for a in frozen.assessments} == {
        (rule.NOT_EVALUABLE, rule.UNAVAILABLE)
    }
    assert result.withheld_category == rule.WHOLLY and not result.withheld_passed
    counted = compare.withheld_counting([result])
    assert counted["categories"][rule.WHOLLY]["count"] == 1
    assert counted["reasons"] == {rule.UNAVAILABLE: 14}
    assert counted["unavailable"] == {"settings": 14, "sessions": 1}


def test_an_unavailable_measurement_beside_a_failed_setting_fails_and_is_reported(
    monkeypatch,
):
    monkeypatch.undo()
    result = unavailable_session({0}, evaluability=True)
    (frozen,) = result.frozen
    frozen.assessments[5] = replace(frozen.assessments[5], outcome=F)
    assert result.withheld_category == F  # failure first
    counted = compare.withheld_counting([result])
    assert counted["categories"][F]["count"] == 1
    assert counted["settings"][F] == 1 and counted["settings"][NE] == 1
    # Reported apart, also in a failed session.
    assert counted["reasons"] == {rule.UNAVAILABLE: 1}
    assert counted["unavailable"] == {"settings": 1, "sessions": 1}
    summary = result.summary()
    assert summary["withheld_category"] == F
    settings = summary["frozen"][0]["settings"]
    assert (settings[0]["outcome"], settings[0]["reason"]) == (
        rule.NOT_EVALUABLE,
        rule.UNAVAILABLE,
    )


def test_an_unavailable_measurement_is_exported_and_reported(monkeypatch, tmp_path):
    monkeypatch.undo()
    run = next(r for r in controls.all_runs() if r.key == "C1")
    result = unavailable_session({3}, evaluability=True)
    paths = report.export(tmp_path / "amended", result, run.scenario, "test")
    data = _strict(paths["run"].read_text())
    assert data["withheld_category"] == rule.PARTLY
    (entry,) = data["frozen"]
    assessments = entry["assessments"]
    assert len(assessments) == 14
    held = assessments[3]
    assert (held["outcome"], held["reason"]) == (rule.NOT_EVALUABLE, rule.UNAVAILABLE)
    assert held["d2"] is None and held["rho_g"] is None
    assert DIAGNOSTICS | {"refinement", "bound"} <= set(held)
    text = paths["report"].read_text()
    assert rule.UNAVAILABLE in text and f"**{rule.PARTLY}**" in text


def test_part_1_still_skips_an_unavailable_measurement_as_registered(monkeypatch):
    monkeypatch.undo()
    monkeypatch.setattr(rule, "assess", lambda *a, **k: pytest.fail("amended"))
    result = unavailable_session({3})
    (frozen,) = result.frozen
    assert len(frozen.scores) == 13 and not frozen.assessments
    assert result.withheld_category is None and frozen.passed
