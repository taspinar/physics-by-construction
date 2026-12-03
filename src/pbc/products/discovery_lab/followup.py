"""The follow-up of F148 (Issue #647): multi-start least squares against the
registered fit, under its own registration
(``products/discovery-lab/registration-647.md``, digest
``FOLLOWUP_647_DIGEST``). Post hoc: the method was conceived after the
results of seeds 1 to 40 were seen.

The fit itself is ``identify.fit`` with ``method=MS5`` (``identify.
multi_start`` keeps every refinement); the registered fit SS stays the
default everywhere. This module holds what the registration adds around it,
and decides nothing that ``rule`` decides:

- ``minima``: the different minima and the different points in one flat
  valley of one MS5 fit (F.7, the owner's choice 6b), with the chi^2 levels
  anchored to each level's lowest end and never chained (``levels``);
- ``primary``: the primary outcome's exact one-sided paired sign test at
  seed level (F.6, through ``rule.sign_test``), with the counts, the effect
  size and its seed-level bootstrap interval, and the share of discordant
  seeds favouring MS5 with its exact interval;
- ``s1_measurements`` and ``replay``: the S1 session that fixed readings
  form, the rule applied look by look on given fits (F.7), and
  ``outside_per_seed``, which counts each distinct set of S1 readings once;
- ``divergence_class``: the classes (a), (b), and (c) of F.9 (iii) from the
  D values of the designs on two environments.

Nothing here is a registered computation; step 5 of the plan runs them.
"""

import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.stats import binomtest

from pbc.agents.messages import ToolCall
from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.evaluate import read_capture
from pbc.products.discovery_lab.family import Member
from pbc.products.discovery_lab.identify import Fit, MultiStart, Reading
from pbc.products.discovery_lab.registration import (
    BOOTSTRAP_RESAMPLES,
    BOOTSTRAP_SEED,
    DIVERGENCE_TOLERANCE,
    FOLLOWUP_LEVEL,
    INTERVAL_CONFIDENCE,
    MISSED_MINIMUM,
    OPENING_SETTINGS,
    SAME_LEVEL_DISTANCE,
    TIE_TOLERANCE,
    Private,
    Run,
    Scenario,
)
from pbc.products.discovery_lab.select import Strategy
from pbc.products.discovery_lab.space import (
    TOOL,
    DevelopmentBench,
    Split,
    development_tools,
)

NOT_DEFINED = "not defined, no discordant seed"
NOT_SUPPORTED = "not supported at the registered level"
HYPOTHESIS = (
    "MS5 reduces the 'outside the family' outcomes where F4 is the truth"
    " (exact one-sided paired sign test at seed level over the 21 F4-truth"
    " runs; supported iff p <= 0.05)."
)

# -- F.7: different minima and one flat valley -------------------------------------


def _within(value: float, anchor: float) -> bool:
    return value - anchor <= TIE_TOLERANCE * max(1.0, anchor)


def levels(chi2s: Sequence[float]) -> list[tuple[int, ...]]:
    """The chi^2 levels of the finite ends (F.7): the first level holds the
    ends within 1e-9 max(1, chi^2_min) of chi^2_min; of the ends not yet
    grouped, the smallest, c, anchors the next level, which holds the ends
    within 1e-9 max(1, c) of c; and so on. Each level lists its ends'
    indices in the order given; never chained."""
    left = [i for i, c in enumerate(chi2s) if math.isfinite(c)]
    found = []
    while left:
        anchor = min(chi2s[i] for i in left)
        level = tuple(i for i in left if _within(chi2s[i], anchor))
        found.append(level)
        left = [i for i in left if i not in level]
    return found


@dataclass(frozen=True)
class OtherPoint:
    """An end at the winner's level whose parameters lie farther than 1e-3
    (Euclidean, in the fitted coordinates) from the winner's, with the
    context of F.7 (never counted): the distance scaled by the box widths
    and the Mahalanobis distance under the winner's unscaled covariance
    (nan when not finite)."""

    start: int  # its index among the starts
    euclidean: float
    box_scaled: float
    mahalanobis: float


@dataclass(frozen=True)
class Minima:
    """The per-fit report of F.7 for one MS5 fit."""

    member: str
    chi2_ss: float
    chi2_ms5: float
    rank: int  # of the winning start among the starts, 1 the best grid point
    starts: int
    tie_decided: bool
    levels: int  # more than one: the starts end in different minima
    same_level_points: int  # ends at the winner's level, another point
    others: tuple[OtherPoint, ...]

    @property
    def difference(self) -> float:
        """chi^2_SS - chi^2_MS5."""
        return self.chi2_ss - self.chi2_ms5

    @property
    def missed(self) -> bool:
        """SS missed a lower minimum: chi^2_SS - chi^2_MS5 > 1e-6 max(1,
        chi^2_MS5) (F.7)."""
        if not math.isfinite(self.chi2_ms5):
            return False
        if not math.isfinite(self.chi2_ss):
            return True
        return self.difference > MISSED_MINIMUM * max(1.0, self.chi2_ms5)

    def record(self) -> dict[str, Any]:
        return {
            "member": self.member,
            "chi2_ss": self.chi2_ss,
            "chi2_ms5": self.chi2_ms5,
            "difference": self.difference,
            "missed": self.missed,
            "rank": self.rank,
            "starts": self.starts,
            "tie_decided": self.tie_decided,
            "levels": self.levels,
            "same_level_points": self.same_level_points,
            "others": [
                {
                    "start": o.start,
                    "euclidean": o.euclidean,
                    "box_scaled": o.box_scaled,
                    "mahalanobis": o.mahalanobis
                    if math.isfinite(o.mahalanobis)
                    else None,
                }
                for o in self.others
            ],
        }


def minima(found: MultiStart, member: Member) -> Minima:
    """F.7's report of one MS5 fit of ``member``: the chi^2 levels of its
    ends, the ends at the winner's level at another point (the Euclidean
    distance in the fitted coordinates above 1e-3), each with its box-scaled
    and Mahalanobis distances as context, the winning start's rank, whether
    the tie rule decided, and chi^2_SS against chi^2_MS5."""
    chi2s = [f.chi2 for f in found.refinements]
    grouped = levels(chi2s)
    won = found.fit
    others = []
    if grouped and found.winner in grouped[0]:
        u = np.array(won.u, dtype=float)
        low, high = (np.asarray(x, dtype=float) for x in member.box)
        information = np.array(won.information, dtype=float)
        for i in grouped[0]:
            if i == found.winner:
                continue
            du = np.array(found.refinements[i].u, dtype=float) - u
            euclidean = float(np.linalg.norm(du))
            if euclidean <= SAME_LEVEL_DISTANCE:
                continue
            d2 = float(du @ information @ du) if information.size else math.nan
            others.append(
                OtherPoint(
                    i,
                    euclidean,
                    float(np.linalg.norm(du / (high - low))),
                    math.sqrt(d2) if math.isfinite(d2) and d2 >= 0 else math.nan,
                )
            )
    return Minima(
        member=won.member,
        chi2_ss=found.ss.chi2,
        chi2_ms5=won.chi2,
        rank=found.winner + 1,
        starts=len(found.starts),
        tie_decided=found.tie_decided,
        levels=len(grouped),
        same_level_points=len(others),
        others=tuple(others),
    )


# -- F.6: the primary test -------------------------------------------------------------


def bootstrap_interval(d: Sequence[float]) -> tuple[float, float]:
    """F.6: the 95 % percentile bootstrap interval of the mean of ``d`` (the
    values D_s in ascending order of the seed), the seeds resampled with
    replacement as units: rng = default_rng(647); the single call
    idx = rng.integers(0, len(d), size=(10000, len(d))); the means
    d[idx].mean(axis=1); numpy's quantile at 0.025 and 0.975 by its default
    method "linear"."""
    values = np.asarray(d, dtype=float)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    idx = rng.integers(0, len(values), size=(BOOTSTRAP_RESAMPLES, len(values)))
    means = values[idx].mean(axis=1)
    tail = (1.0 - INTERVAL_CONFIDENCE) / 2.0
    low, high = np.quantile(means, [tail, 1.0 - tail])
    return float(low), float(high)


def primary(
    x: Mapping[int, int], y: Mapping[int, int], label: str = "confirmatory"
) -> dict[str, Any]:
    """F.6 on the per-seed counts of "outside the family" among the 21
    F4-truth runs: ``x`` under SS, ``y`` under MS5, keyed by the noise
    seed. n_plus the seeds with y < x (MS5 better), n_minus with y > x,
    n_0 equal; p by ``rule.sign_test``; supported iff p <= 0.05. With the
    totals, the effect size (the mean over the seeds of x - y) and its
    bootstrap interval, and the share n_plus / (n_plus + n_minus) with its
    exact (Clopper-Pearson) interval, "not defined" without a discordant
    seed."""
    if set(x) != set(y):
        raise ValueError("the two methods must cover the same seeds")
    seeds = sorted(x)
    if not seeds:
        raise ValueError("no seed")
    d = [x[s] - y[s] for s in seeds]
    n_plus = sum(1 for v in d if v > 0)
    n_minus = sum(1 for v in d if v < 0)
    n_0 = len(d) - n_plus - n_minus
    p = rule.sign_test(n_plus, n_minus)
    supported = bool(p <= FOLLOWUP_LEVEL)
    discordant = n_plus + n_minus
    if discordant:
        ci = binomtest(n_plus, discordant).proportion_ci(
            confidence_level=INTERVAL_CONFIDENCE, method="exact"
        )
        share: Any = n_plus / discordant
        share_interval: Any = [float(ci.low), float(ci.high)]
    else:
        share = share_interval = NOT_DEFINED
    low, high = bootstrap_interval(d)
    return {
        "label": label,
        "hypothesis": HYPOTHESIS,
        "seeds": seeds,
        "n_plus": n_plus,
        "n_minus": n_minus,
        "n_0": n_0,
        "total_ss": sum(x[s] for s in seeds),
        "total_ms5": sum(y[s] for s in seeds),
        "p": p,
        "level": FOLLOWUP_LEVEL,
        "supported": supported,
        "verdict": "supported" if supported else NOT_SUPPORTED,
        "harmful": n_minus > n_plus,
        "effect": float(np.mean(d)),
        "effect_interval": [low, high],
        "share": share,
        "share_interval": share_interval,
    }


# -- F.7: the S1 session on fixed readings ---------------------------------------


def s1_measurements(scenario: Scenario, private: Private) -> list[Reading | None]:
    """The readings of the S1 session without stopping (the opening and
    S1's fixed sequence, N readings, which do not depend on the fits), one
    per measured setting, None where a capture gave no reading; measured on
    the development bench as ``session.run_session`` measures them."""
    from pbc.products.discovery_lab.session import _reading, instruments

    bench = DevelopmentBench(
        instruments(scenario, private, private.seed), Split(scenario)
    )
    tools, arguments = development_tools(bench, scenario.budget)
    chooser = Strategy("S1", scenario, private.seed)
    measured = []
    found: list[Reading | None] = []
    for call_number in range(scenario.budget):
        setting = chooser.next(measured, None)
        call = ToolCall(f"call-{call_number + 1}", TOOL, arguments(setting))
        if not tools.dispatch(call).ok:
            continue
        measured.append(setting)
        m = read_capture(bench.captures[-1][1], setting, scenario.port)
        found.append(_reading(m))
    return found


def looks(measurements: Sequence[Reading | None]) -> list[tuple[int, list[Reading]]]:
    """The looks the measurements form: (the number of measured settings,
    the readings at that look), from the opening's last on."""
    found = []
    readings: list[Reading] = []
    for n, r in enumerate(measurements, start=1):
        if r is not None:
            readings.append(r)
        if n >= OPENING_SETTINGS:
            found.append((n, list(readings)))
    return found


def replay(
    scenario: Scenario,
    measurements: Sequence[Reading | None],
    fits: Callable[[int, Sequence[Reading]], Mapping[str, Fit]],
    thresholds: rule.Thresholds,
) -> rule.Decision:
    """The S1 session these measurements form, the rule applied look by look
    as ``session.run_session`` applies it under S1, stopping at the first
    outcome. ``fits(n, readings)`` gives every candidate's fit at the look
    after n measured settings (computed once by the caller, under SS or
    MS5)."""
    decision = None
    for number, (n, readings) in enumerate(looks(measurements), start=1):
        found = fits(n, readings)
        acceptance = {
            c: rule.accept(found[c], readings, scenario.looks)
            for c in scenario.candidates
        }
        decision = rule.decide(
            scenario, found, acceptance, readings, thresholds, number, adaptive=False
        )
        if decision.outcome is not None:
            return decision
    raise ValueError("the measurements end before the rule's last look")


def outside_per_seed(
    outcomes: Iterable[tuple[Run, int, str]],
) -> dict[int, int]:
    """F.7's per-seed counts of "outside the family" on the same data:
    ``outcomes`` holds (run, noise seed, terminal outcome of its S1 session
    on fixed readings); each distinct set of S1 readings (the scenario, the
    truth, and the seed) counts once, so comparison (b)'s three strategy
    runs at one coupling count once (15 sets per seed among the 21
    F4-truth runs). Two runs of one set must have the same outcome."""
    seen: dict[tuple[Any, ...], str] = {}
    for run, seed, outcome in outcomes:
        key = (run.scenario, run.truth, seed)
        if key in seen and seen[key] != outcome:
            raise ValueError(f"one set of S1 readings with two outcomes: {run.key}")
        seen[key] = outcome
    counts: dict[int, int] = {}
    for (_, _, seed), outcome in seen.items():
        counts[seed] = counts.get(seed, 0) + int(outcome == rule.OUTSIDE)
    return counts


def distinct_sets(runs: Iterable[Run]) -> int:
    """The number of distinct sets of S1 readings per seed among ``runs``."""
    return len({(r.scenario, r.truth) for r in runs})


# -- F.9 (iii): the classes of an adaptive-choice divergence ---------------------


def _differs(first: float, second: float) -> bool:
    """|first - second| > 1e-6 max(1, D), D the smaller value; equal
    values (also equal infinities) never differ, a non-finite against
    another value always does."""
    if first == second:
        return False
    if not (math.isfinite(first) and math.isfinite(second)):
        return True
    return abs(first - second) > DIVERGENCE_TOLERANCE * max(1.0, min(first, second))


def divergence_class(recording: Mapping[str, float], other: Mapping[str, float]) -> str:
    """F.9 (iii), descriptive: "a" (a different minimum) when some design's
    D differs between the two environments under the registered
    minimisation by more than 1e-6 max(1, D), D the smaller of the two
    values; "b" (a near tie) when none does but, on either environment, its
    two largest D differ by at most 1e-6 max(1, D), D the smaller of the
    two; otherwise "c". ``recording`` and ``other`` map each design to its
    D on that environment."""
    if set(recording) != set(other):
        raise ValueError("the two environments must cover the same designs")
    if any(_differs(recording[k], other[k]) for k in recording):
        return "a"
    for values in (recording, other):
        top = sorted(values.values(), reverse=True)[:2]
        if len(top) == 2 and not _differs(top[0], top[1]):
            return "b"
    return "c"
