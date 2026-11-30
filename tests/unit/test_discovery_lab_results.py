"""The registered CI subset of the System Discovery Lab (registration 14):
CI recomputes, and compares with the committed results files, the
calibration of F1 against F2 at the transfer design (the ordered pair with
the null member F1) on its first 200 data sets of its first null point, and
the noise seeds 1 and 2 of every control (C5: its first two seeds, 1001
and 1002) and of the comparison. The thermal scenarios are part 2b's.

The results files were computed by the product's commands in the
registered order (calibration first); these tests never write them.
"""

import json
from pathlib import Path

import numpy as np
import pytest

from pbc.products.discovery_lab import calibrate, compare, controls
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.session import run_session

RESULTS = Path(__file__).parents[2] / "products/discovery-lab/results/registered"


def _load(name: str) -> dict:
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


CALIBRATION = _load(calibrate.FILE)
CONTROLS = _load(controls.FILE)
COMPARISON = _load(compare.FILE)
DIGEST = calibrate.digest(RESULTS / calibrate.FILE)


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
        for key in ("outcome", "decided", "tie_group", "label", "readings"):
            assert summary[key] == stored[key], (run.key, seed, key)
        assert summary["withheld_passed"] == stored["withheld_passed"]
        assert controls.classify(run, result) == stored["class"]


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
        assert (
            result.outcome == stored["outcome"]
            and result.readings == stored["readings"]
        )
        assert compare.category(run, result) == stored["category"]
        assert compare.run_cost(run, result) == stored["cost"]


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
