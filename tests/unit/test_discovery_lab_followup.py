"""The follow-up of F148 (Issue #647), step 4: its registration's copy and
digest, part 1's files unchanged, the registered fit SS as the default on
every route, the multi-start fit MS5 (F.1) on constructed cases, the
different-minima report (F.7, the owner's choice 6b), the primary test's
report (F.6), the S1 session on fixed readings (F.7), and the classes of
F.9 (iii). Nothing here is a registered computation: every case is the
test's own.
"""

import hashlib
import json
import math
import types
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pytest
from scipy.stats import beta

from pbc.evidence.records import digest_value
from pbc.products.discovery_lab import (
    calibrate,
    compare,
    controls,
    followup,
    identify,
    rule,
    session,
)
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.family import member
from pbc.products.discovery_lab.identify import Fit, MultiStart, Reading

ROOT = Path(__file__).parents[2]
PLAN = ROOT / ".agents/plans/647-multi-start.md"
REGISTERED = ROOT / "products/discovery-lab/results/registered"

# The SHA-256 of part 1's eight files when the follow-up's registration was
# frozen (the plan of Issue #647, "Checked before writing"; criterion 2).
PART_1 = {
    "products/discovery-lab/registration.md": (
        "06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0"
    ),
    "products/discovery-lab/registration-addendum-14.md": (
        "fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660"
    ),
    "products/discovery-lab/registration-addendum-5.md": (
        "47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d"
    ),
    "products/discovery-lab/registration-addendum-8-2.md": (
        "ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786"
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
    "products/discovery-lab/results/registered/manifest.yaml": (
        "8fd88cc27036f4cc1f042e159c90256f2efbba978f32ea9a172dcb3f4c622eb3"
    ),
}


def registered(name: str):
    return json.loads((REGISTERED / name).read_text())


# -- the registration, and part 1 unchanged --------------------------------------------


def test_the_followups_copy_matches_its_digest_and_the_frozen_plan():
    copied = (ROOT / rg.FOLLOWUP_647_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.FOLLOWUP_647_DIGEST
    earlier = (
        rg.DIGEST,
        rg.ADDENDUM_14_DIGEST,
        rg.ADDENDUM_5_DIGEST,
        rg.ADDENDUM_8_2_DIGEST,
    )
    assert rg.FOLLOWUP_647_DIGEST not in earlier
    text = copied.decode()
    assert all(d in text for d in earlier)
    assert "[O-" not in text and "placeholder" not in text
    for value in (
        "1e-9\nmax(1, chi^2_min)",
        "rng.integers(0, 40, size=(10000, 40))",
        "default_rng(647)",
        "41 to 80",
        "1201 to\n1400",
        "1e-6 max(1, D)",
    ):
        assert value in text, value
    if PLAN.is_file():  # the plan's text between its own markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- registration-647:begin -->\n")
        end = lines.index("<!-- registration-647:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        assert rg.FOLLOWUP_647_DIGEST in "".join(lines[end:])


def test_part_1s_eight_files_are_unchanged():
    for path, digest in PART_1.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    assert PART_1["products/discovery-lab/registration.md"] == rg.DIGEST
    manifest = (REGISTERED / "manifest.yaml").read_text()
    for name in ("calibration.json", "controls.json", "comparison.json"):
        assert PART_1[f"products/discovery-lab/results/registered/{name}"] in manifest


def test_the_followups_values_are_the_constants():
    assert rg.METHODS == ("SS", "MS5") and rg.MULTI_STARTS == 5
    assert rg.TIE_TOLERANCE == 1e-9 and rg.SAME_LEVEL_DISTANCE == 1e-3
    assert rg.MISSED_MINIMUM == 1e-6 and rg.DIVERGENCE_TOLERANCE == 1e-6
    assert tuple(range(41, 81)) == rg.FOLLOWUP_SEEDS
    assert tuple(range(1201, 1401)) == rg.FOLLOWUP_COVERAGE_SEEDS
    assert not set(rg.FOLLOWUP_SEEDS) & set(rg.CONTROL_SEEDS)
    assert not set(rg.FOLLOWUP_COVERAGE_SEEDS) & set(rg.COVERAGE_SEEDS)
    assert rg.FOLLOWUP_LEVEL == 0.05 and rg.BOOTSTRAP_SEED == 647
    assert rg.BOOTSTRAP_RESAMPLES == 10_000 and rg.INTERVAL_CONFIDENCE == 0.95


# -- constructed members ---------------------------------------------------------------


class Toy:
    """A member whose weighted residuals at each of its settings are
    ``residual(u)`` (two observables, measured as 0 with SE 1, at the
    amplitude port, so nothing is wrapped). ``grid`` replaces the start
    grid's predictions (for a non-finite grid with finite refinements)."""

    def __init__(self, low, high, residual, grid=None, name="toy"):
        self.name = name
        self.box = (np.array(low, float), np.array(high, float))
        self.k = len(low)
        self._residual = residual
        self._grid = grid

    def starts(self) -> np.ndarray:
        axes = [
            np.linspace(lo, hi, rg.START_POINTS)
            for lo, hi in zip(*self.box, strict=True)
        ]
        return np.array(np.meshgrid(*axes, indexing="ij")).reshape(self.k, -1).T

    def predict(self, u, settings, nodes, port):
        return np.array([self._residual(np.asarray(u, float)) for _ in settings])

    def predict_many(self, starts, settings, nodes, port):
        if self._grid is not None:
            return self._grid(starts, settings)
        return np.array([self.predict(u, settings, nodes, port) for u in starts])


READINGS = [
    Reading(rg.Setting(0, 0.0, a), (0.0, 0.0), (1.0, 1.0)) for a in (1.0, 2.0, 3.0, 4.0)
]
PORT = rg.AMPLITUDE_PORT


def two_wells(eps=0.01) -> Toy:
    """chi^2 = 4 ((u^2 - 1)^2 + eps (u + 1)^2): the lower minimum near
    u = -1, the higher near u = +1. On the box [-2.5, 2] the best grid
    point is 0.875 (to the higher minimum); the second, -1.375, leads to
    the lower."""
    return Toy([-2.5], [2.0], lambda u: [u[0] ** 2 - 1, math.sqrt(eps) * (u[0] + 1)])


def fit_of(toy, method=rg.SS, strict=False) -> Fit:
    return identify.fit(toy, READINGS, ("n",), PORT, strict=strict, method=method)


def same_fit(a: Fit, b: Fit) -> bool:
    """Equal in every field, a nan chi^2 equal to a nan chi^2."""
    nan = math.isnan(a.chi2) and math.isnan(b.chi2)
    return (nan or a.chi2 == b.chi2) and (
        a.u,
        a.converged,
        a.covariance,
        a.jacobian,
        a.information,
        a.message,
    ) == (b.u, b.converged, b.covariance, b.jacobian, b.information, b.message)


# -- SS, the default -------------------------------------------------------------------


def test_ss_is_the_default_and_ms5_only_by_name():
    toy = two_wells()
    ss = fit_of(toy)
    assert same_fit(ss, fit_of(toy, rg.SS))
    assert same_fit(ss, identify.multi_start(toy, READINGS, ("n",), PORT).ss)
    assert not same_fit(ss, fit_of(toy, rg.MS5))
    with pytest.raises(ValueError, match="unknown fitting method"):
        fit_of(toy, "MS3")


def test_a_registered_member_fits_the_same_by_default_and_under_ss():
    c = calibrate.Calibration("F2", "F1", "C2a", rg.transfer(("F1", "F2")))
    readings = calibrate.dataset(c, np.array(member("F1").box).mean(axis=0), 900_001)
    sc = c.scenario
    for name in ("F1", "F2"):
        default = identify.fit(member(name), readings, sc.nodes, sc.port)
        found = identify.multi_start(member(name), readings, sc.nodes, sc.port)
        assert same_fit(default, found.ss)
        assert same_fit(
            default,
            identify.fit(member(name), readings, sc.nodes, sc.port, method=rg.SS),
        )
    assert calibrate.delta(c, readings) == calibrate.delta(c, readings, rg.SS)


def test_ss_routes_keep_part_1s_configuration_and_summary():
    run = next(r for r in rg.controls() if r.key == "C2a")
    th = rule.Thresholds(run.scenario.looks)
    record = session.run_record(run.scenario, "S3", 1, th, "x")
    assert (
        record.configuration
        == session.run_record(run.scenario, "S3", 1, th, "x", rg.SS).configuration
    )
    assert record.configuration == digest_value(
        {
            "registration": rg.DIGEST,
            "scenario": asdict(run.scenario),
            "strategy": "S3",
            "thresholds": {},
            "calibration": "x",
        }
    )
    assert (
        session.run_record(run.scenario, "S3", 1, th, "x", rg.MS5).configuration
        != record.configuration
    )


def test_a_session_under_ms5_says_so_and_keeps_the_registered_minimisation(
    monkeypatch,
):
    def refuse(*args, **kwargs):
        raise AssertionError("a multi-start minimisation in a session")

    monkeypatch.setattr(identify, "minimum_misfit_multi_start", refuse)
    assert rule.misfit.__defaults__[-1] is identify.minimum_misfit
    assert rule.discriminability.__defaults__[-1] is identify.minimum_misfit
    run = next(r for r in rg.controls() if r.key == "C2a")
    th = rule.Thresholds(run.scenario.looks)
    ss = session.run_session(run.scenario, rg.Private(run.truth, 1), "S3", th)
    ms5 = session.run_session(
        run.scenario, rg.Private(run.truth, 1), "S3", th, method=rg.MS5
    )
    assert "method" not in ss.summary() and ss.method == rg.SS
    assert ms5.summary()["method"] == rg.MS5
    assert ms5.ledger.record.configuration != ss.ledger.record.configuration


def test_an_ms5_calibration_file_is_its_own(tmp_path):
    fresh = calibrate.load(tmp_path / "none.json", rg.MS5)
    assert fresh["method"] == rg.MS5
    assert fresh["followup"] == rg.FOLLOWUP_647_DIGEST
    assert calibrate.load(tmp_path / "none.json") == {
        "registration": rg.DIGEST,
        "calibrations": [],
    }
    assert calibrate.method_of(registered("calibration.json")) == rg.SS
    with pytest.raises(ValueError, match="calibration by SS, not MS5"):
        calibrate.load(REGISTERED / "calibration.json", rg.MS5)
    path = tmp_path / "ms5.json"
    calibrate.write(path, fresh)
    with pytest.raises(ValueError, match="calibration by MS5, not SS"):
        calibrate.load(path)


# -- MS5 on constructed cases ----------------------------------------------------------


def test_ms5_finds_the_lower_minimum_that_ss_misses():
    toy = two_wells()
    found = identify.multi_start(toy, READINGS, ("n",), PORT)
    starts = toy.starts()
    assert starts[found.starts[0]][0] == 0.875  # SS's start, to the higher well
    assert starts[found.starts[1]][0] == -1.375
    assert found.ss.u[0] > 0 and found.fit.u[0] < 0
    assert found.fit.chi2 < found.ss.chi2 - 0.1
    assert found.winner == 1 and not found.tie_decided
    # the winning refinement's own Jacobian, covariance, and convergence
    won = found.refinements[found.winner]
    assert found.fit is won
    assert found.fit.jacobian != found.ss.jacobian
    assert same_fit(fit_of(toy, rg.MS5), found.fit)
    report = followup.minima(found, toy)
    assert report.missed and report.rank == 2 and report.levels >= 2


def test_the_order_of_the_starts():
    sums = np.sqrt(np.array([3.0, 1.0, np.inf, 1.0, 2.0, 0.5, np.nan]))
    rows = sums[:, None]
    assert identify.start_order(rows) == [5, 1, 3, 4, 0]
    assert identify.start_order(rows, 3) == [5, 1, 3]
    assert identify.start_order(rows)[0] == identify._best_start(rows)
    assert identify.start_order(np.array([[np.nan], [np.inf]])) == [0]
    assert identify._best_start(np.array([[np.nan], [np.inf]])) == 0


def test_fewer_than_five_finite_grid_points_are_all_refined():
    def residual(u):  # finite only for u < -1
        return [u[0] + 2.0, 0.0] if u[0] < -1 else [math.nan, math.nan]

    toy = Toy([-3.0], [1.0], residual)  # grid -3, -2, -1, 0, 1
    found = identify.multi_start(toy, READINGS, ("n",), PORT)
    assert found.starts == (1, 0)  # -2 (exact) before -3
    assert len(found.refinements) == 2


def test_no_finite_grid_point_refines_sss_start_alone():
    def nan_grid(starts, settings):
        return np.full((len(starts), len(settings), 2), np.nan)

    toy = Toy([-2.5], [2.0], two_wells()._residual, grid=nan_grid)
    found = identify.multi_start(toy, READINGS, ("n",), PORT)
    assert found.starts == (0,)
    assert same_fit(found.fit, fit_of(toy))
    assert found.fit.u[0] < 0  # from the first grid point, -2.5


def nan_refinement(monkeypatch, refuse_first=True, refuse_all=False):
    """Make the refinement from every start (or the first start only)
    end with non-finite residuals."""
    real = identify.least_squares
    first = {}

    def patched(residual, start, **kwargs):
        solution = real(residual, start, **kwargs)
        first.setdefault("start", tuple(start))
        if refuse_all or (refuse_first and tuple(start) == first["start"]):
            solution.fun = np.full_like(solution.fun, np.nan)
        return solution

    monkeypatch.setattr(identify, "least_squares", patched)


def test_a_non_finite_refinement_never_wins_while_another_is_finite(monkeypatch):
    toy = Toy([-2.5], [2.0], lambda u: [u[0] ** 2 - 1, 0.0])
    nan_refinement(monkeypatch)
    found = identify.multi_start(toy, READINGS, ("n",), PORT)
    assert math.isnan(found.refinements[0].chi2)
    assert found.winner != 0 and math.isfinite(found.fit.chi2)
    assert found.fit.converged


def test_no_finite_refinement_returns_the_first_unconverged_as_ss(monkeypatch):
    toy = two_wells()
    nan_refinement(monkeypatch, refuse_all=True)
    found = identify.multi_start(toy, READINGS, ("n",), PORT)
    ss = fit_of(toy)
    assert found.winner == 0 and not found.tie_decided
    assert not found.fit.converged and not ss.converged
    assert same_fit(found.fit, ss)
    assert same_fit(fit_of(toy, rg.MS5), ss)


def test_a_one_parameter_member_uses_its_whole_grid():
    c = calibrate.Calibration("F2", "F1", "C2a", rg.transfer(("F1", "F2")))
    readings = calibrate.dataset(c, np.array(member("F1").box).mean(axis=0), 900_002)
    sc = c.scenario
    one = identify.multi_start(member("F1"), readings, sc.nodes, sc.port)
    assert sorted(one.starts) == list(range(5))
    two = identify.multi_start(member("F2"), readings, sc.nodes, sc.port)
    assert len(two.starts) == 5 and len(member("F2").starts()) == 25


# -- F.1's tie rule --------------------------------------------------------------------


def test_the_tie_rule_takes_the_earliest_start_within_the_tolerance():
    assert identify.winner([1.0 + 5e-10, 1.0, 1.0 + 2e-9]) == (0, True)
    assert identify.winner([1.0 + 2e-9, 1.0]) == (1, False)  # outside: exact
    assert identify.winner([1000.0 + 5e-7, 1000.0]) == (0, True)  # 1e-9 x 1000
    assert identify.winner([1000.0 + 2e-6, 1000.0]) == (1, False)
    assert identify.winner([0.5e-9, 0.0]) == (0, True)  # max(1, chi^2) at 0
    assert identify.winner([2.0, 2.0]) == (0, False)  # exact equality: earlier


def test_the_tie_is_anchored_to_the_lowest_and_never_chained():
    # three ends spaced just under the tolerance apart: only the two within
    # 1e-9 of chi^2_min are tied, so the earliest of those wins
    values = [1.0 + 1.6e-9, 1.0 + 0.8e-9, 1.0]
    assert identify.winner(values) == (1, True)
    assert followup.levels(values) == [(1, 2), (0,)]
    assert followup.levels([1.0, 1.0 + 0.8e-9, 1.0 + 1.6e-9, 1.0 + 2.4e-9]) == [
        (0, 1),
        (2, 3),
    ]


def test_a_non_finite_chi2_is_never_the_winner_unless_all_are():
    assert identify.winner([math.nan, math.inf, 2.0, 1.0]) == (3, False)
    assert identify.winner([math.nan, math.inf]) == (0, False)
    assert followup.levels([math.nan, 3.0, math.inf]) == [(1,)]


# -- F.7: different minima and the flat valley -----------------------------------------


def end(u, chi2, jacobian=((1.0, 0.0), (0.0, 1.0))) -> Fit:
    j = np.array(jacobian, float)
    return Fit(
        member="valley",
        u=tuple(u),
        chi2=chi2,
        n=4,
        k=2,
        converged=True,
        covariance=(),
        information=tuple(map(tuple, j.T @ j)),
        autocorrelation=(),
        message="",
        jacobian=tuple(map(tuple, j)),
    )


def test_a_straight_valley_is_counted_by_the_euclidean_distance():
    # residuals (u1 + u2 - 2) / 0.01 and 1e-6 (u1 - 1): a valley along
    # u1 + u2 = 2; the plan's check in O-6
    j = ((100.0, 100.0), (1e-6, 0.0))
    toy = Toy([0.0, 0.0], [2.0, 2.0], lambda u: [0.0, 0.0], name="valley")
    refinements = (
        end((1.4, 0.6), 1.0, j),  # SS's start, at the winner's level
        end((1.0, 1.0), 1.0 - 1e-12, j),  # the lowest
        end((1.00001, 0.99999), 1.0, j),  # the same point, under 1e-3
        end((0.5, 0.5), 5.0, j),  # another level
    )
    found = MultiStart(refinements[1], (0, 1, 2, 3), refinements, 1, False)
    report = followup.minima(found, toy)
    assert report.levels == 2  # different minima: two levels
    assert report.same_level_points == 1  # (1.4, 0.6) only
    other = report.others[0]
    assert other.start == 0
    assert other.euclidean == pytest.approx(math.hypot(0.4, 0.4))
    assert other.box_scaled == pytest.approx(math.hypot(0.2, 0.2))
    assert other.mahalanobis < 1e-5  # near 0 along the valley: context only
    assert report.rank == 2 and report.difference == pytest.approx(1e-12)
    assert not report.missed  # 1e-12 is no lower minimum
    record = report.record()
    assert record["same_level_points"] == 1 and record["levels"] == 2


# -- F.6: the primary test -------------------------------------------------------------


def table(pairs):
    seeds = range(41, 41 + len(pairs))
    return (
        {s: x for s, (x, _) in zip(seeds, pairs, strict=True)},
        {s: y for s, (_, y) in zip(seeds, pairs, strict=True)},
    )


def independent_bootstrap(d):
    """F.6's definition computed apart: the same draws, the means by hand,
    the linear quantile by its formula."""
    idx = np.random.default_rng(647).integers(0, len(d), size=(10_000, len(d)))
    means = sorted(sum(d[i] for i in row) / len(d) for row in idx)

    def quantile(q):
        h = (len(means) - 1) * q
        low = math.floor(h)
        return means[low] + (h - low) * (
            means[min(low + 1, len(means) - 1)] - means[low]
        )

    return quantile(0.025), quantile(0.975)


def test_the_primary_test_and_its_report():
    pairs = [(3, 1)] * 10 + [(1, 2)] * 2 + [(2, 2)] * 28
    x, y = table(pairs)
    found = followup.primary(x, y)
    assert (found["n_plus"], found["n_minus"], found["n_0"]) == (10, 2, 28)
    assert found["p"] == rule.sign_test(10, 2) == pytest.approx(79 / 4096)
    assert found["supported"] and found["verdict"] == "supported"
    assert (found["total_ss"], found["total_ms5"]) == (88, 70)
    d = [a - b for a, b in pairs]
    assert found["effect"] == pytest.approx(np.mean(d)) == pytest.approx(18 / 40)
    low, high = independent_bootstrap(d)
    assert found["effect_interval"] == [pytest.approx(low), pytest.approx(high)]
    assert found["share"] == 10 / 12
    assert found["share_interval"] == [
        pytest.approx(beta.ppf(0.025, 10, 3)),
        pytest.approx(beta.ppf(0.975, 11, 2)),
    ]
    assert not found["harmful"]


def test_the_bootstrap_is_fixed_by_the_registration():
    d = [1, 0, 0, 2, -1] * 8
    assert followup.bootstrap_interval(d) == followup.bootstrap_interval(d)
    low, high = independent_bootstrap(d)
    assert followup.bootstrap_interval(d) == (pytest.approx(low), pytest.approx(high))


def test_no_discordant_seed_gives_p_one_and_no_share():
    x, y = table([(2, 2)] * 40)
    found = followup.primary(x, y)
    assert found["p"] == 1.0 and not found["supported"]
    assert found["share"] == found["share_interval"] == followup.NOT_DEFINED
    assert found["verdict"] == followup.NOT_SUPPORTED
    assert found["effect_interval"] == [0.0, 0.0]


def test_a_harmful_effect_is_reported_and_seeds_must_pair():
    x, y = table([(1, 3)] * 5 + [(2, 1)] * 2 + [(0, 0)] * 33)
    found = followup.primary(x, y, "exploratory")
    assert found["harmful"] and not found["supported"]
    assert found["label"] == "exploratory" and found["effect"] < 0
    with pytest.raises(ValueError, match="same seeds"):
        followup.primary({1: 0}, {2: 0})


# -- F.7: the S1 session on fixed readings ---------------------------------------------


@pytest.mark.parametrize("method", [rg.SS, rg.MS5])
def test_the_replayed_s1_outcome_equals_an_s1_session(method):
    run = next(r for r in rg.controls() if r.key == "C2a")
    sc, private = run.scenario, rg.Private(run.truth, 3)
    th = rule.Thresholds(sc.looks)
    direct = session.run_session(sc, private, "S1", th, method=method)
    measurements = followup.s1_measurements(sc, private)
    unstopped = session.run_session(sc, private, "S1", th, stop=False)
    assert [m for m in measurements if m is not None] == unstopped.readings_list
    calls = []

    def fits(n, readings):
        calls.append(n)
        return {
            c: identify.fit(member(c), readings, sc.nodes, sc.port, method=method)
            for c in sc.candidates
        }

    decision = followup.replay(sc, measurements, fits, th)
    assert calls[0] == rg.OPENING_SETTINGS
    assert (decision.outcome, decision.decided, decision.tie_group, decision.label) == (
        direct.outcome,
        direct.decided,
        direct.tie_group,
        direct.label,
    )
    assert decision.readings == direct.readings
    assert decision.look == len(direct.looks)


def test_the_same_data_counts_take_each_set_of_s1_readings_once():
    c3 = [r for r in rg.controls() if r.key.startswith("C3")]
    ks = {
        float(m): v["k"] for m, v in registered("comparison.json")["couplings"].items()
    }
    b = [r for r in rg.comparison_runs(ks) if r.key.startswith("(b)")]
    f4_truth = c3 + b * 3  # (b) under S1, S2, and S3
    assert len(f4_truth) == 21 and followup.distinct_sets(f4_truth) == 15
    outcomes = [(r, 41, rule.OUTSIDE) for r in b * 3]
    outcomes += [(r, 41, rule.DECIDED) for r in c3[1:]] + [(c3[0], 41, rule.OUTSIDE)]
    outcomes += [(r, 42, rule.DECIDED) for r in f4_truth]
    assert followup.outside_per_seed(outcomes) == {41: 4, 42: 0}
    with pytest.raises(ValueError, match="two outcomes"):
        followup.outside_per_seed([(b[0], 41, rule.OUTSIDE), (b[0], 41, rule.DECIDED)])


# -- O-11 and O-8: part 1's T for C3's bands, part 1's couplings for (b) ---------------


def test_c3s_bands_come_from_part_1s_t_and_the_sessions_t_is_beside_them():
    run = next(r for r in rg.controls() if r.key.startswith("C3"))
    part1 = calibrate.thresholds(run.scenario, registered("calibration.json"))
    own = rule.Thresholds(part1.looks, {k: 3 * v for k, v in part1.calibrated.items()})
    sessions = [
        types.SimpleNamespace(
            outcome=rule.DECIDED,
            decided="F4",
            label="",
            seed=s,
            tie_group=(),
            probed_withheld=0,
            summary=dict,
        )
        for s in rg.CONTROL_SEEDS
    ]
    plain = controls.evaluate_control(run, sessions, part1)
    banded = controls.evaluate_control(run, sessions, own, part1)
    assert "bands_under_the_sessions_T" not in plain
    for key in ("T(F4,F2)", "lambda_up", "band", "passed", "criterion"):
        assert banded[key] == plain[key], key
    beside = banded["bands_under_the_sessions_T"]
    assert beside["T(F4,F2)"] == own("F4", "F2") != banded["T(F4,F2)"]
    assert banded["thresholds"]["F4|F2"] == own("F4", "F2")


def test_the_comparison_keeps_part_1s_couplings_and_reports_its_own(
    monkeypatch, tmp_path
):
    fixed = registered("comparison.json")["couplings"]
    own = {m: {"k": 0.001 * (i + 1)} for i, m in enumerate(rg.COMPARISON_MULTIPLES)}
    monkeypatch.setattr(compare, "couplings", lambda calibration: own)

    def refuse(*args, **kwargs):
        raise AssertionError("a session without a seed")

    monkeypatch.setattr(compare, "run_session", refuse)
    data = compare.run(
        tmp_path / "c.json",
        registered("calibration.json") | {"method": rg.MS5},  # MS5's own (F.3)
        "digest",
        seeds=[],
        log=lambda *a: None,
        method=rg.MS5,
        fixed_couplings=fixed,
    )
    assert data["couplings"] == fixed
    assert data["own_couplings"] == {str(m): v for m, v in own.items()}
    assert data["method"] == rg.MS5 and data["followup"] == rg.FOLLOWUP_647_DIGEST


# -- F.9 (iii): the classes of an adaptive-choice divergence ---------------------------


def test_the_divergence_classes_at_their_thresholds():
    c = followup.divergence_class
    # at D = 0 the threshold is 1e-6 (max(1, D))
    assert c({"x": 0.0, "y": 5.0}, {"x": 0.9e-6, "y": 5.0}) == "c"
    assert c({"x": 0.0, "y": 5.0}, {"x": 1.1e-6, "y": 5.0}) == "a"
    # relative above 1: 1e-6 of the smaller value
    assert c({"x": 1000.0, "y": 1.0}, {"x": 1000.0 + 0.9e-3, "y": 1.0}) == "c"
    assert c({"x": 1000.0, "y": 1.0}, {"x": 1000.0 + 1.1e-3, "y": 1.0}) == "a"
    # a near tie of the two largest D on either environment
    assert (
        c(
            {"x": 10.0, "y": 10.0 + 5e-6, "z": 1.0},
            {"x": 10.0, "y": 10.0 + 5e-6, "z": 1.0},
        )
        == "b"
    )
    assert c({"x": 10.0, "y": 10.0 + 2e-5}, {"x": 10.0, "y": 10.0 + 2e-5}) == "c"
    assert c({"x": math.inf, "y": 1.0}, {"x": 3.0, "y": 1.0}) == "a"
    with pytest.raises(ValueError, match="same designs"):
        c({"x": 1.0}, {"y": 1.0})


def test_the_five_start_minimisation_is_at_most_the_registered_one():
    sc = rg.transfer(("F2", "F4"), "transfer-f4")
    f2 = member("F2")
    u = np.array(f2.box).mean(axis=0)
    settings = list(sc.development[:6])
    model = rule.Model(f2, tuple(u))
    target = rule._target(model, settings, np.ones(len(settings)), sc)
    registered_value, _ = identify.minimum_misfit(
        member("F4"), target, sc.nodes, sc.port
    )
    five, _ = identify.minimum_misfit_multi_start(
        member("F4"), target, sc.nodes, sc.port
    )
    assert five <= registered_value * (1 + 1e-9) + 1e-12
    one, _ = identify.minimum_misfit_multi_start(
        member("F4"), target, sc.nodes, sc.port, count=1
    )
    assert one == registered_value
