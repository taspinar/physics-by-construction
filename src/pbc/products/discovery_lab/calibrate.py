"""The calibration of the thresholds (registration 4.2).

For every ordered pair (A, B), B the null member tested for rejection
against A, of every calibrated pair, per (ordered pair, port, design), the
design being the S1 design of the scenario: three null points of B drawn
uniformly in its fitted coordinates within its box, from one generator
``numpy.random.default_rng(7)`` that serves all calibrations in the
registered order; at each null point 1,000 data sets from the sigma model
(noise seeds 900001 + 1000 (j - 1) onwards); A and B fitted to each;
Delta = chi^2_B - chi^2_A; q_j its empirical 0.99 quantile (numpy's
default, linear interpolation); q = max_j q_j.

The order (registration 4.2): the scenarios in the order in which they
first appear in registrations 9 to 13, read as the registered runs that
carry a candidate list (U1 in registration 9; the controls of 10 in their
order; the comparison's scenarios of 11; later the recorded and thermal
ones of 12 and 13), since the scenarios of registration 9 that carry no
candidate list have no pairs; within a run its pairs in candidate-list
order, and of each pair the ordered pair whose null member is listed
earlier first. A calibration with the same (ordered pair, port, design) as
an earlier one is not repeated and draws nothing.

``run`` writes ``calibration.json`` after every calibration, so an
interrupted run resumes: the draws are replayed in order (they are cheap),
and a calibration already in the file is not computed again.

``method`` names the fit of every A and B: SS, the registered fit and the
default, or MS5, whose own calibration (the follow-up's registration, F.3)
is the same procedure with every fit by MS5, written to its own file.

Parts 2a and 2b continue the same generator (``run_continued``): the draws
of every earlier calibration are replayed in the registered order, and only
the new ones are computed. A recorded design (registration 12) is the
record's development settings, and its null data sets take the record's
SEs instead of the sigma model (registration 4.2, "recorded: the record's
SEs"), with L = 1; Th2's two draws of ln tau are ordered so that the larger
is tau_a.
"""

import json
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from pbc.evidence.records import digest_bytes
from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.family import member
from pbc.products.discovery_lab.identify import Reading, fit
from pbc.products.discovery_lab.registration import (
    CALIBRATION_DATASETS,
    CALIBRATION_NOISE_SEED,
    CALIBRATION_NULL_POINTS,
    CALIBRATION_QUANTILE,
    CALIBRATION_SEED,
    CI_CALIBRATION_DATASETS,
    DIGEST,
    FOLLOWUP_647_DIGEST,
    SS,
    Run,
    Scenario,
    Setting,
    controls,
    u1,
)

FILE = "calibration.json"
KEPT_DELTAS = CI_CALIBRATION_DATASETS  # of null point 1, kept for the CI subset
CI_PAIR = ("F2", "F1")  # (A, B): F1 the null member, at the transfer design


@dataclass(frozen=True)
class Calibration:
    """One calibration to compute: the ordered pair (A, B), the run whose
    design it uses, and its key. ``design`` and ``ses`` are a recorded
    design (registration 12): the record's development settings and their
    SEs; without them the design is the scenario's S1 design and the SEs
    are the sigma model's."""

    a: str
    b: str
    run: str
    scenario: Scenario
    design: tuple[Setting, ...] | None = None
    ses: tuple[tuple[float, float], ...] | None = None

    @property
    def settings(self) -> tuple[Setting, ...]:
        return self.scenario.s1_design if self.design is None else self.design

    @property
    def key(self) -> str:
        """(ordered pair, port, design), and for a recorded design also
        its record: each record has its own calibration, simulated with its
        own SEs, even where two records share their settings (the owner's
        decision of 2026-12-06 on registration 12, R3's two runs). A
        calibration without recorded SEs keeps the key of registration 4.2,
        so part 1's and the follow-up's keys and draws are unchanged."""
        sc = self.scenario
        design = rule.design_key(sc.port, sc.nodes, self.settings)
        key = f"{self.a}|{self.b}|{sc.port}|{design}"
        return key if self.ses is None else f"{key}|{self.run}"


def ordered_pairs(candidates: Sequence[str]) -> Iterable[tuple[str, str]]:
    """The calibrated ordered pairs of a candidate list: pairs in
    candidate-list order, of each the one whose null member is listed
    earlier first."""
    for i, first in enumerate(candidates):
        for second in candidates[i + 1 :]:
            if rule.calibrated_pair(first, second):
                yield (second, first)  # null member: first, listed earlier
                yield (first, second)


def part1_runs() -> tuple[Run, ...]:
    """The runs of registrations 9 and 10 in their order. The comparison's
    scenarios of registration 11 repeat pairs, ports, and designs of these
    (a test holds it), so they add no calibration."""
    return (u1(), *controls())


def plan(runs: Sequence[Run]) -> list[Calibration]:
    """The calibrations of ``runs`` in the registered order, repeats left
    out."""
    seen: set[str] = set()
    found = []
    for r in runs:
        for a, b in ordered_pairs(r.scenario.candidates):
            c = Calibration(a, b, r.key, r.scenario)
            if c.key not in seen:
                seen.add(c.key)
                found.append(c)
    return found


def recorded_plan(
    key: str,
    scenario: Scenario,
    design: Sequence[Setting],
    ses: Sequence[tuple[float, float]],
) -> list[Calibration]:
    """The calibrations of one recorded scenario (registration 12) at its
    recorded design, in candidate-list order, before repeats are left
    out (``sequence``)."""
    return [
        Calibration(a, b, key, scenario, tuple(design), tuple(map(tuple, ses)))
        for a, b in ordered_pairs(scenario.candidates)
    ]


def sequence(calibrations: Sequence[Calibration]) -> list[Calibration]:
    """``calibrations`` in their order with every repeat of an earlier
    (ordered pair, port, design) left out: a repeat is not computed and
    draws nothing (registration 4.2)."""
    seen: set[str] = set()
    found = []
    for c in calibrations:
        if c.key not in seen:
            seen.add(c.key)
            found.append(c)
    return found


def null_points(calibrations: Sequence[Calibration]) -> list[list[np.ndarray]]:
    """The three null points of each calibration, drawn in order from
    default_rng(7): per calibration, per null point, per parameter in the
    order of registration 2, uniformly in the fitted coordinates."""
    rng = np.random.default_rng(CALIBRATION_SEED)
    found = []
    for c in calibrations:
        b = member(c.b)
        low, high = b.box
        points = []
        for _ in range(CALIBRATION_NULL_POINTS):
            point = [rng.uniform(lo, hi) for lo, hi in zip(low, high, strict=True)]
            if c.b == "Th2":  # two draws of ln tau, the larger taken as tau_a
                point = sorted(point, reverse=True)
            points.append(np.array(point))
        found.append(points)
    return found


def dataset(c: Calibration, u: np.ndarray, seed: int) -> list[Reading]:
    """One null data set: B's noise-free observables at the design plus
    Gaussian noise from the sigma model, from default_rng(seed)."""
    sc = c.scenario
    design = list(c.settings)
    o = member(c.b).predict(u, design, sc.nodes, sc.port)
    if c.ses is None:
        sigma = rule.sigma_model(sc.port, design, o)
    else:  # a recorded design: the record's SEs
        sigma = np.array(c.ses, dtype=float)
    noise = np.random.default_rng(seed).normal(size=o.shape) * sigma
    values = o + noise
    return [
        Reading(s, (float(v[0]), float(v[1])), (float(e[0]), float(e[1])))
        for s, v, e in zip(design, values, sigma, strict=True)
    ]


def delta(c: Calibration, readings: Sequence[Reading], method: str = SS) -> float:
    sc = c.scenario
    fa = fit(member(c.a), readings, sc.nodes, sc.port, method=method)
    fb = fit(member(c.b), readings, sc.nodes, sc.port, method=method)
    return fb.chi2 - fa.chi2


def deltas(
    c: Calibration,
    u: np.ndarray,
    j: int,
    count: int = CALIBRATION_DATASETS,
    method: str = SS,
) -> list[float]:
    """Delta over the first ``count`` data sets of null point j (1-based)."""
    first = CALIBRATION_NOISE_SEED + 1000 * (j - 1)
    return [delta(c, dataset(c, u, first + d), method) for d in range(count)]


def compute(
    c: Calibration, points: Sequence[np.ndarray], method: str = SS
) -> dict[str, Any]:
    started = time.perf_counter()
    quantiles, kept = [], []
    for j, u in enumerate(points, start=1):
        values = deltas(c, u, j, method=method)
        quantiles.append(float(np.quantile(values, CALIBRATION_QUANTILE)))
        if j == 1:
            kept = [round(v, 9) for v in values[:KEPT_DELTAS]]
    q = max(quantiles)
    looks = c.scenario.looks
    b = member(c.b)
    extra = (
        {}
        if c.ses is None
        else {"design_kind": "recorded", "ses": [list(e) for e in c.ses]}
    )
    return extra | {
        "key": c.key,
        "a": c.a,
        "b": c.b,
        "null_member": c.b,
        "port": c.scenario.port,
        "design_of": c.run,
        "design": [list(s.key()) for s in c.settings],
        "looks": looks,
        "null_points": [dict(zip(b.names, b.natural(u), strict=True)) for u in points],
        "null_points_fitted": [list(map(float, u)) for u in points],
        "q_j": quantiles,
        "q": q,
        "t_seq": rule.t_seq(c.a, c.b, looks),
        "t_cal": rule.t_cal(q, c.a, c.b, looks),
        "threshold": max(rule.t_seq(c.a, c.b, looks), rule.t_cal(q, c.a, c.b, looks)),
        "deltas_null_point_1_first_200": kept,
        "seconds": round(time.perf_counter() - started, 1),
    }


def load(path: Path, method: str = SS) -> dict[str, Any]:
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("method", SS) != method:
            raise ValueError(
                f"{path} is a calibration by {data.get('method', SS)}, not {method}"
            )
        return data
    if method != SS:
        return {
            "registration": DIGEST,
            "followup": FOLLOWUP_647_DIGEST,
            "method": method,
            "calibrations": [],
        }
    return {"registration": DIGEST, "calibrations": []}


def write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def run(
    path: Path, runs: Sequence[Run] | None = None, log=print, method: str = SS
) -> dict[str, Any]:
    """Compute every calibration of ``runs`` (the part-1 runs by default)
    not yet in ``path``, in the registered order, writing after each, every
    fit by ``method``."""
    from pbc.products.discovery_lab.session import _code_identity

    calibrations = plan(part1_runs() if runs is None else runs)
    points = null_points(calibrations)
    data = load(path, method)
    done = {e["key"] for e in data["calibrations"]}
    data["code"] = _code_identity()
    for c, p in zip(calibrations, points, strict=True):
        if c.key in done:
            continue
        log(
            f"calibrating {c.a} against null {c.b} at the {c.scenario.port}"
            f" design of {c.run}"
        )
        entry = compute(c, p, method)
        data["calibrations"].append(entry)
        log(
            f"  q_j = {entry['q_j']}, T = {entry['threshold']:.4g}"
            f" ({entry['seconds']} s)"
        )
        write(path, data)
    return data


def run_continued(
    path: Path,
    earlier: Sequence[Calibration],
    new: Sequence[Calibration],
    log=print,
    method: str = SS,
    header: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Compute the calibrations of ``new`` not yet in ``path``, continuing
    the one generator of registration 4.2 after ``earlier``: the null points
    of every calibration of ``earlier`` and ``new`` are drawn in that order
    (a repeat of an earlier key draws nothing), and only those of ``new``
    that are not repeats are computed, every fit by ``method``, the file
    written after each; ``header`` adds fields to the file (the digests a
    part records)."""
    from pbc.products.discovery_lab.session import _code_identity

    ordered = sequence([*earlier, *new])
    first_new = {c.key for c in sequence(earlier)}
    points = null_points(ordered)
    data = load(path, method) | dict(header or {})
    done = {e["key"] for e in data["calibrations"]}
    data["code"] = _code_identity()
    for c, p in zip(ordered, points, strict=True):
        if c.key in first_new or c.key in done:
            continue
        log(
            f"calibrating {c.a} against null {c.b} at the {c.scenario.port}"
            f" design of {c.run}"
        )
        entry = compute(c, p, method)
        data["calibrations"].append(entry)
        log(
            f"  q_j = {entry['q_j']}, T = {entry['threshold']:.4g}"
            f" ({entry['seconds']} s)"
        )
        write(path, data)
    return data


def thresholds(
    scenario: Scenario,
    data: dict[str, Any],
    design: Sequence[Setting] | None = None,
    record: str | None = None,
) -> rule.Thresholds:
    """T(A, B) of ``scenario`` from the calibration file: the q of every
    calibrated ordered pair of its candidates at its port and S1 design, or
    at the recorded ``design`` of ``record`` (registration 12; each record
    its own calibration), with the scenario's L."""
    if (design is None) != (record is None):
        raise ValueError("a recorded design needs its record, and only it")
    by_key = {e["key"]: e["q"] for e in data["calibrations"]}
    calibrated = {}
    for a, b in ordered_pairs(scenario.candidates):
        if design is None:
            key = Calibration(a, b, "", scenario).key
        else:  # the key of a recorded design: its SEs do not enter it
            key = Calibration(a, b, record, scenario, tuple(design), ()).key
        if key not in by_key:
            raise KeyError(f"no calibration of {a} against null {b} at this design")
        calibrated[(a, b)] = by_key[key]
    return rule.Thresholds(scenario.looks, calibrated)


def digest(path: Path) -> str:
    return digest_bytes(path.read_bytes())


def method_of(data: dict[str, Any]) -> str:
    """The fitting method of a calibration file: SS unless it names MS5."""
    return str(data.get("method", SS))


def ci_subset(data: dict[str, Any]) -> tuple[list[float], list[float]]:
    """Registration 14: the calibration of F1 against F2 at the transfer
    design (the ordered pair with null member F1) on its first 200 data
    sets of its first null point, recomputed, with the file's values."""
    from pbc.products.discovery_lab.registration import transfer

    a, b = CI_PAIR
    c = Calibration(a, b, "C2a", transfer(("F1", "F2")))
    entry = next(e for e in data["calibrations"] if e["key"] == c.key)
    u = np.array(entry["null_points_fitted"][0])
    recomputed = deltas(c, u, 1, KEPT_DELTAS, method_of(data))
    return recomputed, entry["deltas_null_point_1_first_200"]
