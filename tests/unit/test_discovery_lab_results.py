"""The registered CI subset of the System Discovery Lab (registration 14):
CI recomputes, and compares with the committed results files, the
calibration of F1 against F2 at the transfer design (the ordered pair with
the null member F1) on its first 200 data sets of its first null point, and
the noise seeds 1 and 2 of every control (C5: its first two seeds, 1001
and 1002) and of the comparison; and the noise seeds 1 and 2 of the
thermal scenarios of part 2b (registration 13), against the committed
files in ``results/registered-2b/``, comparing the outcome-level fields
of ``transfer.ci_fields``.

The temporary addendum to registration 14 (``registration-addendum-14.md``,
its own digest): a run whose registered candidates include F4 is recomputed
and compared in the same way, but every deviation is reported as a
``RegisteredDeviationWarning`` (pytest's warnings summary, the CI log)
instead of failing; its sessions must still end with a registered outcome.
Every other run, the calibration subset, and the null points stay strict.

The addendum to registration 5 (``registration-addendum-5.md``, its own
digest) changes the decision only where R holds the accepted top alone and
5.3 is not met; each recomputed session is checked to meet that case at no
look (strictly, or reported for a run with F4, as above).

The results files were computed by the product's commands in the
registered order (calibration first); these tests never write them.
"""

import json
import warnings
from pathlib import Path

import numpy as np
import pytest

from pbc.products.discovery_lab import calibrate, compare, controls, rule, transfer
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.session import run_session

RESULTS = Path(__file__).parents[2] / "products/discovery-lab/results/registered"
RESULTS_2B = RESULTS.with_name("registered-2b")


def _load(name: str) -> dict:
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


CALIBRATION = _load(calibrate.FILE)
CONTROLS = _load(controls.FILE)
COMPARISON = _load(compare.FILE)
DIGEST = calibrate.digest(RESULTS / calibrate.FILE)


class RegisteredDeviationWarning(UserWarning):
    """A recomputed value of a run with F4 among its registered candidates
    that differs from the committed results file (addendum 14, item 3):
    reported, not failed."""


def reported_only(run: rg.Run) -> bool:
    """Addendum 14: by the registered scenario's candidates, never by an
    observed outcome."""
    return rg.ADDENDUM_14_CANDIDATE in run.scenario.candidates


def compare_session(
    run: rg.Run, strategy: str, seed: int, fields: dict[str, tuple]
) -> list[tuple]:
    """Compare each field's (stored, recomputed) pair: strictly (an
    assertion) for a run without F4, as registration 14 registered; for a
    run with F4, report every deviation (run, strategy, seed, field, stored,
    recomputed) as a warning and return them."""
    deviations = [
        (run.key, strategy, seed, name, stored, again)
        for name, (stored, again) in fields.items()
        if stored != again
    ]
    if not reported_only(run):
        assert not deviations, deviations
        return []
    for key, strat, sd, name, stored, again in deviations:
        warnings.warn(
            RegisteredDeviationWarning(
                f"addendum 14: {key} {strat} seed {sd}: {name} stored"
                f" {stored!r}, recomputed {again!r}"
            ),
            stacklevel=2,
        )
    return deviations


def alone(result) -> bool:
    """Whether the case of the addendum to registration 5 (R holds the
    accepted top alone, 5.3 not met) arises at any look of the session; it
    arises at none of the registered CI subset, so the addendum changes no
    session of it."""
    return any(rule.ALONE in look["notes"] for look in result.looks)


def test_the_results_files_name_the_registration_and_the_calibration():
    for data in (CALIBRATION, CONTROLS, COMPARISON):
        assert data["registration"] == rg.DIGEST
    assert CONTROLS["calibration"] == DIGEST
    assert COMPARISON["calibration"] == DIGEST
    planned = [c.key for c in calibrate.plan(calibrate.part1_runs())]
    assert [e["key"] for e in CALIBRATION["calibrations"]] == planned
    keys = [e["key"] for e in CONTROLS["entries"]]
    assert keys == [r.key for r in controls.all_runs()]


def test_the_calibration_subset_is_recomputed():
    recomputed, kept = calibrate.ci_subset(CALIBRATION)
    assert len(kept) == rg.CI_CALIBRATION_DATASETS
    assert np.round(recomputed, 9) == pytest.approx(kept, rel=1e-7, abs=1e-6)


def test_the_null_points_are_the_registered_draws():
    planned = calibrate.plan(calibrate.part1_runs())
    for _, points, entry in zip(
        planned,
        calibrate.null_points(planned),
        CALIBRATION["calibrations"],
        strict=True,
    ):
        assert np.array(entry["null_points_fitted"]) == pytest.approx(np.array(points))
        assert entry["q"] == max(entry["q_j"])


def _control_session(run: rg.Run, seed: int):
    th = calibrate.thresholds(run.scenario, CALIBRATION)
    result = controls.session_of(run, seed, th, DIGEST)
    return result


@pytest.mark.parametrize("run", controls.all_runs(), ids=lambda r: r.key)
def test_seeds_1_and_2_of_every_control_are_recomputed(run):
    entry = next(e for e in CONTROLS["entries"] if e["key"] == run.key)
    seeds = run.seeds[:2]
    for seed in seeds:
        result = _control_session(run, seed)
        if run.key == "C5":
            again = controls.coverage(run, [result])["per_trial"][0]
            stored = next(t for t in entry["per_trial"] if t["seed"] == seed)
            assert again["covered"] == stored["covered"]
            continue
        stored = next(s for s in entry["sessions"] if s["seed"] == seed)
        summary = result.summary()
        fields = {
            key: (stored[key], summary[key])
            for key in (
                "outcome",
                "decided",
                "tie_group",
                "label",
                "readings",
                "withheld_passed",
            )
        }
        fields["class"] = (stored["class"], controls.classify(run, result))
        fields["addendum 5 case"] = (False, alone(result))
        compare_session(run, "S3", seed, fields)
        assert result.outcome in rule.OUTCOMES


def _comparison_runs() -> list[tuple[rg.Run, str]]:
    ks = {float(m): v["k"] for m, v in COMPARISON["couplings"].items()}
    return [(r, s) for r in rg.comparison_runs(ks) for s in rg.STRATEGIES]


@pytest.mark.parametrize(
    "run,strategy", _comparison_runs(), ids=lambda x: getattr(x, "key", x)
)
def test_seeds_1_and_2_of_the_comparison_are_recomputed(run, strategy):
    entry = next(
        e
        for e in COMPARISON["entries"]
        if (e["key"], e["strategy"]) == (run.key, strategy)
    )
    th = calibrate.thresholds(run.scenario, CALIBRATION)
    for seed in rg.CI_SEEDS:
        result = run_session(
            run.scenario, rg.Private(run.truth, seed), strategy, th, DIGEST
        )
        stored = next(s for s in entry["sessions"] if s["seed"] == seed)
        fields = {
            "outcome": (stored["outcome"], result.outcome),
            "readings": (stored["readings"], result.readings),
            "category": (stored["category"], compare.category(run, result)),
            "cost": (stored["cost"], compare.run_cost(run, result)),
            "addendum 5 case": (False, alone(result)),
        }
        compare_session(run, strategy, seed, fields)
        assert result.outcome in rule.OUTCOMES


def test_the_couplings_meet_their_targets():
    for multiple, entry in COMPARISON["couplings"].items():
        assert entry["bracketed"], multiple
        assert entry["D_truth"] == pytest.approx(entry["target"], rel=5e-3)


def test_the_hypothesis_is_computed_from_the_paired_costs():
    h = COMPARISON["hypothesis"]
    by = {(e["key"], e["strategy"]): e for e in COMPARISON["entries"]}
    s1 = [s["cost"] for s in by[("(b) 1.5 T", "S1")]["sessions"]]
    s3 = [s["cost"] for s in by[("(b) 1.5 T", "S3")]["sessions"]]
    again = compare.hypothesis(s1, s3)
    assert again == h
    assert h["n_plus"] + h["n_minus"] + h["ties"] == 40


# -- addendum 14: which runs are reported, and that the others still fail --------


def test_the_reported_runs_are_exactly_the_registered_runs_with_f4():
    runs = [*controls.all_runs(), *(r for r, _ in _comparison_runs())]
    reported = {r.key for r in runs if reported_only(r)}
    with_f4 = {r.key for r in runs if "F4" in r.scenario.candidates}
    assert reported == with_f4
    # as registered: every C3 coupling, C7a, and the three runs of (b)
    c3 = {r.key for r in controls.all_runs() if r.key.startswith("C3 ")}
    assert len(c3) == 12
    assert reported == c3 | {"C7a", "(b) 0.5 T", "(b) 1.5 T", "(b) 4 T"}


def test_a_deviation_in_a_run_without_f4_still_fails(monkeypatch):
    run = next(r for r in controls.all_runs() if r.key == "C2a")
    assert not reported_only(run)
    entry = next(e for e in CONTROLS["entries"] if e["key"] == run.key)
    stored = next(s for s in entry["sessions"] if s["seed"] == run.seeds[0])
    monkeypatch.setitem(stored, "readings", stored["readings"] + 1)
    with pytest.raises(AssertionError):
        test_seeds_1_and_2_of_every_control_are_recomputed(run)


def test_a_deviation_in_a_run_with_f4_is_reported_not_failed():
    run = next(r for r in controls.all_runs() if r.key == "C7a")
    assert reported_only(run)
    with pytest.warns(RegisteredDeviationWarning, match="C7a S3 seed 1: readings"):
        found = compare_session(run, "S3", 1, {"readings": (10, 11)})
    assert found == [("C7a", "S3", 1, "readings", 10, 11)]


# -- part 2b: the thermal scenarios (registrations 13 and 14) -------------------


def test_seeds_1_and_2_of_the_thermal_scenarios_are_recomputed():
    path = RESULTS_2B / transfer.CALIBRATION_FILE
    data = json.loads(path.read_text(encoding="utf-8"))
    results = json.loads((RESULTS_2B / transfer.FILE).read_text(encoding="utf-8"))
    assert results["registration"] == rg.DIGEST
    assert results["calibration"] == calibrate.digest(path)
    assert transfer.ci_subset(results, data, results["calibration"]) == []
