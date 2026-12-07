"""The fits (registration 2 and 3) and the minimum misfit between two members.

Each candidate is fitted to the development readings in its identifiable
parameters, from the best point of its registered start grid, refined by
``scipy.optimize.least_squares`` within its box; and the minimum of a
weighted misfit between two members, which ``rule`` uses for Delta_struct
and D(n) (registration 6).

A reading is one capture's real observables with their capture SEs. The
residual of a phase is wrapped into (-pi, pi]. The covariance of a fit is
the inverse of J'J at the minimum, in the fitted coordinates, unscaled.

A fit keeps the optimiser's own Jacobian J of its weighted residuals. For a
frozen candidate under the addendum to registration 8.2, ``with_accuracy``
adds the accuracy of J against two finite-difference references at the
frozen parameters (a5, a6) and the references' disagreement (conv); part
1's registered computation does not use them.
"""

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2 as chi2_law

from pbc.data.inverse import residual_autocorrelation
from pbc.products.discovery_lab.family import Member
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    CHECK_STEP,
    METHODS,
    MS5,
    MULTI_STARTS,
    REFERENCE_STEP,
    SS,
    STRICT_TOLERANCE,
    TIE_TOLERANCE,
    Setting,
)


@dataclass(frozen=True)
class Reading:
    """One development reading: its setting, its two real observables, and
    their capture SEs (registration 1)."""

    setting: Setting
    values: tuple[float, float]
    ses: tuple[float, float]


def wrap(x: np.ndarray) -> np.ndarray:
    """Into (-pi, pi]."""
    return np.pi - np.mod(np.pi - np.asarray(x, dtype=float), 2.0 * np.pi)


def differences(predicted: np.ndarray, measured: np.ndarray, port: str) -> np.ndarray:
    """predicted - measured, the second observable wrapped at a sine port."""
    d = np.asarray(predicted, dtype=float) - np.asarray(measured, dtype=float)
    if port != AMPLITUDE_PORT:
        d = d.copy()
        d[..., 1] = wrap(d[..., 1])
    return d


@dataclass(frozen=True)
class Fit:
    """A candidate fitted to the readings."""

    member: str
    u: tuple[float, ...]  # fitted coordinates
    chi2: float
    n: int  # real observables
    k: int  # identifiable parameters
    converged: bool
    covariance: tuple[tuple[float, ...], ...]  # of u, unscaled
    information: tuple[tuple[float, ...], ...]  # J'J at the minimum
    autocorrelation: tuple[tuple[float, float], ...]  # (rho, z) per observable
    message: str
    # The optimiser's Jacobian of the weighted residuals at the minimum, in
    # the fitted coordinates (J'J is ``information``).
    jacobian: tuple[tuple[float, ...], ...] = ()
    # Addendum to registration 8.2, item 3 (``with_accuracy``; nan until
    # computed): the spectral gaps ||J - R5|| / ||R5||, ||J - C6|| / ||C6||,
    # and ||R5 - C6|| / ||C6||.
    a5: float = math.nan
    a6: float = math.nan
    conv: float = math.nan

    @property
    def dof(self) -> int:
        return self.n - self.k

    @property
    def p(self) -> float:
        return float(chi2_law.sf(self.chi2, self.dof)) if self.dof > 0 else float("nan")

    @property
    def aicc(self) -> float:
        n, k = self.n, self.k
        return self.chi2 + 2 * k + 2 * k * (k + 1) / (n - k - 1)


def ordered(readings: Sequence[Reading]) -> list[int]:
    """The order of registration 3: by node, then frequency, period, or
    amplitude; repeats in measurement order."""
    return sorted(
        range(len(readings)),
        key=lambda i: (
            readings[i].setting.node,
            readings[i].setting.frequency_hz,
            readings[i].setting.amplitude_v,
            i,
        ),
    )


def _start_sums(objective_rows: np.ndarray) -> np.ndarray:
    """The sum of squares of each start's rows, a non-finite sum as inf."""
    total = np.sum(objective_rows**2, axis=tuple(range(1, objective_rows.ndim)))
    return np.where(np.isfinite(total), total, np.inf)


def _best_start(objective_rows: np.ndarray) -> int:
    """The index of the smallest finite sum of squares (first on a tie)."""
    return int(np.argmin(_start_sums(objective_rows)))


def start_order(objective_rows: np.ndarray, count: int = MULTI_STARTS) -> list[int]:
    """The starts of MS5 (registration of the follow-up, F.1): the indices
    of the ``count`` grid points with the smallest finite sums of squares,
    in ascending order of the sum, the earlier grid point on equal sums;
    all of them when fewer are finite, and the first grid point alone (SS's
    start) when none is. The first index is ``_best_start``'s."""
    sums = _start_sums(objective_rows)
    finite = np.flatnonzero(np.isfinite(sums))
    if finite.size == 0:
        return [0]
    order = finite[np.argsort(sums[finite], kind="stable")]
    return [int(i) for i in order[:count]]


def winner(chi2s: Sequence[float]) -> tuple[int, bool]:
    """F.1's choice among refinements given in the order of their starts:
    the index of the fit, and whether the tie rule decided (a winner other
    than the strictly smallest chi^2, the earlier on exact equality). A
    refinement is tied iff chi^2 - chi^2_min <= 1e-9 max(1, chi^2_min),
    chi^2_min the smallest finite chi^2, never chained; the earliest tied
    refinement wins. When no chi^2 is finite, the first (0, False)."""
    values = [float(c) for c in chi2s]
    finite = [i for i, c in enumerate(values) if math.isfinite(c)]
    if not finite:
        return 0, False
    lowest = min(values[i] for i in finite)
    exact = next(i for i in finite if values[i] == lowest)
    bound = TIE_TOLERANCE * max(1.0, lowest)
    chosen = next(i for i in finite if values[i] - lowest <= bound)
    return chosen, chosen != exact


@dataclass(frozen=True)
class _Problem:
    """A member's weighted-residual problem on fixed readings."""

    starts: np.ndarray
    rows: np.ndarray  # the start grid's weighted residuals
    residual: Callable[[np.ndarray], np.ndarray]


def _problem(
    member: Member, readings: Sequence[Reading], nodes: Sequence[str], port: str
) -> _Problem:
    settings = [r.setting for r in readings]
    measured = np.array([r.values for r in readings], dtype=float)
    ses = np.array([r.ses for r in readings], dtype=float)
    starts = member.starts()
    grid = member.predict_many(starts, settings, nodes, port)

    def residual(u: np.ndarray) -> np.ndarray:
        predicted = member.predict(u, settings, nodes, port)
        return (differences(predicted, measured, port) / ses).ravel()

    rows = differences(grid, measured[None], port) / ses[None]
    return _Problem(starts, rows, residual)


def _refine(
    member: Member,
    readings: Sequence[Reading],
    residual: Callable[[np.ndarray], np.ndarray],
    start: np.ndarray,
    strict: bool,
) -> Fit:
    """One refinement by ``least_squares`` from ``start`` within the box."""
    low, high = member.box
    tolerances = (
        {"ftol": STRICT_TOLERANCE, "xtol": STRICT_TOLERANCE, "gtol": STRICT_TOLERANCE}
        if strict
        else {}
    )
    solution = least_squares(residual, start, bounds=(low, high), **tolerances)
    r = solution.fun
    jac = solution.jac
    try:
        covariance = np.linalg.inv(jac.T @ jac)
    except np.linalg.LinAlgError:
        covariance = np.linalg.pinv(jac.T @ jac)
    order = ordered(readings)
    by_observable = r.reshape(len(readings), 2)[order]
    autocorrelation = tuple(
        residual_autocorrelation(by_observable[:, j]) for j in range(2)
    )
    return Fit(
        member=member.name,
        u=tuple(float(x) for x in solution.x),
        chi2=float(r @ r),
        n=2 * len(readings),
        k=member.k,
        converged=bool(solution.success) and np.all(np.isfinite(r)),
        covariance=tuple(tuple(float(v) for v in row) for row in covariance),
        information=tuple(tuple(float(v) for v in row) for row in jac.T @ jac),
        autocorrelation=tuple((float(a), float(b)) for a, b in autocorrelation),
        message=str(solution.message),
        jacobian=tuple(tuple(float(v) for v in row) for row in jac),
    )


def fit(
    member: Member,
    readings: Sequence[Reading],
    nodes: Sequence[str],
    port: str,
    strict: bool = False,
    method: str = SS,
) -> Fit:
    """Fit ``member`` to ``readings``; ``strict`` uses the tolerances of
    registration 6. ``method`` is SS, the registered fit and the default,
    or MS5, the multi-start fit of the follow-up's registration
    (``multi_start``)."""
    if method == MS5:
        return multi_start(member, readings, nodes, port, strict).fit
    if method != SS:
        raise ValueError(f"unknown fitting method {method!r}; known: {METHODS}")
    problem = _problem(member, readings, nodes, port)
    best = problem.starts[_best_start(problem.rows)]
    return _refine(member, readings, problem.residual, best, strict)


def start_index(
    member: Member, readings: Sequence[Reading], nodes: Sequence[str], port: str
) -> int:
    """The grid index of SS's start (the best point of the start grid, the
    first on a tie), as ``fit`` chooses it; a record only (the follow-up's
    per-fit records), the fit is not repeated."""
    return _best_start(_problem(member, readings, nodes, port).rows)


@dataclass(frozen=True)
class MultiStart:
    """MS5's fit with every refinement it chose among (F.1): ``starts``
    are the grid indices in the order of F.1, ``refinements`` the fit from
    each; ``refinements[0]`` is SS's fit."""

    fit: Fit
    starts: tuple[int, ...]
    refinements: tuple[Fit, ...]
    winner: int  # the index of the winning refinement in ``refinements``
    tie_decided: bool

    @property
    def ss(self) -> Fit:
        return self.refinements[0]


def multi_start(
    member: Member,
    readings: Sequence[Reading],
    nodes: Sequence[str],
    port: str,
    strict: bool = False,
    count: int = MULTI_STARTS,
) -> MultiStart:
    """MS5 (the follow-up's registration, F.1): the ``count`` best points of
    the registered start grid by the sum of squares, each refined by the
    same call as SS, and the fit by ``winner``. When no refinement has a
    finite chi^2 the fit is the first start's refinement, with converged
    False."""
    problem = _problem(member, readings, nodes, port)
    starts = start_order(problem.rows, count)
    refinements = tuple(
        _refine(member, readings, problem.residual, problem.starts[i], strict)
        for i in starts
    )
    chosen, tie = winner([f.chi2 for f in refinements])
    found = refinements[chosen]
    if not any(math.isfinite(f.chi2) for f in refinements):
        found = replace(found, converged=False)
    return MultiStart(found, tuple(starts), refinements, chosen, tie)


def difference_jacobian(
    residual: Callable[[np.ndarray], np.ndarray],
    u: np.ndarray,
    low: np.ndarray,
    high: np.ndarray,
    h: float,
    richardson: bool,
) -> np.ndarray:
    """The Jacobian of ``residual`` at ``u`` by central differences at the
    relative step h (h max(1, |u_k|) per coordinate; a step that would leave
    the box is cut at its bound); with ``richardson``, one Richardson step
    from the central differences at 2h and h, (4 D(h) - D(2h)) / 3
    (addendum to registration 8.2, item 3)."""
    u = np.asarray(u, dtype=float)

    def central(step_h: float) -> np.ndarray:
        cols = []
        for k in range(len(u)):
            step = step_h * max(1.0, abs(u[k]))
            up, down = u.copy(), u.copy()
            up[k] = min(u[k] + step, high[k])
            down[k] = max(u[k] - step, low[k])
            cols.append((residual(up) - residual(down)) / (up[k] - down[k]))
        return np.array(cols).T

    if richardson:
        return (4.0 * central(h) - central(2.0 * h)) / 3.0
    return central(h)


def _spectral_gap(a: np.ndarray, reference: np.ndarray) -> float:
    return float(np.linalg.norm(a - reference, 2) / np.linalg.norm(reference, 2))


def with_accuracy(
    found: Fit,
    member: Member,
    readings: Sequence[Reading],
    nodes: Sequence[str],
    port: str,
) -> Fit:
    """``found`` with a5, a6, and conv (addendum to registration 8.2, item
    3): the fit's Jacobian J against R5, the Richardson central difference at
    relative step 1e-5, and C6, the central difference at 1e-6, of the same
    weighted residuals at the frozen parameters, in the spectral norm."""
    settings = [r.setting for r in readings]
    measured = np.array([r.values for r in readings], dtype=float)
    ses = np.array([r.ses for r in readings], dtype=float)

    def residual(u: np.ndarray) -> np.ndarray:
        predicted = member.predict(u, settings, nodes, port)
        return (differences(predicted, measured, port) / ses).ravel()

    low, high = (np.asarray(x, dtype=float) for x in member.box)
    u = np.array(found.u, dtype=float)
    jac = np.array(found.jacobian, dtype=float)
    r5 = difference_jacobian(residual, u, low, high, REFERENCE_STEP, richardson=True)
    c6 = difference_jacobian(residual, u, low, high, CHECK_STEP, richardson=False)
    return replace(
        found,
        a5=_spectral_gap(jac, r5),
        a6=_spectral_gap(jac, c6),
        conv=_spectral_gap(r5, c6),
    )


@dataclass(frozen=True)
class Target:
    """What a misfit is measured against: a member's noise-free
    observables at settings with counts, and the sigma model's SEs at that
    member's fit (registration 6.1)."""

    settings: tuple[Setting, ...]
    observables: np.ndarray  # (settings, 2)
    sigma: np.ndarray  # (settings, 2)
    counts: np.ndarray  # (settings,)


def minimum_misfit(
    other: Member,
    target: Target,
    nodes: Sequence[str],
    port: str,
    grid_predictions: np.ndarray | None = None,
) -> tuple[float, tuple[float, ...]]:
    """min over ``other``'s box of sum_x n_x |o_M(x) - o_B(x)|^2 / sigma^2,
    from the best point of ``other``'s start grid, by ``least_squares``
    with the tolerances of registration 6.2. ``grid_predictions`` may hold
    ``other``'s predictions at the start grid for these settings."""
    settings = list(target.settings)
    weight = np.sqrt(target.counts)[:, None] / target.sigma
    starts = other.starts()
    if grid_predictions is None:
        grid_predictions = other.predict_many(starts, settings, nodes, port)
    rows = differences(grid_predictions, target.observables[None], port) * weight[None]
    best = starts[_best_start(rows)]

    def residual(u: np.ndarray) -> np.ndarray:
        predicted = other.predict(u, settings, nodes, port)
        return (differences(predicted, target.observables, port) * weight).ravel()

    low, high = other.box
    solution = least_squares(
        residual,
        best,
        bounds=(low, high),
        ftol=STRICT_TOLERANCE,
        xtol=STRICT_TOLERANCE,
        gtol=STRICT_TOLERANCE,
    )
    value = float(solution.fun @ solution.fun)
    return (value if math.isfinite(value) else math.inf), tuple(map(float, solution.x))


def minimum_misfit_multi_start(
    other: Member,
    target: Target,
    nodes: Sequence[str],
    port: str,
    grid_predictions: np.ndarray | None = None,
    count: int = MULTI_STARTS,
) -> tuple[float, tuple[float, ...]]:
    """``minimum_misfit`` with F.1's rule (the follow-up's registration,
    F.9 (iii), a diagnostic only): the ``count`` best points of ``other``'s
    start grid, each refined by the same call, the smallest value by
    ``winner``. The registered minimisation of registration 6 stays
    ``minimum_misfit`` under both methods (F.1)."""
    settings = list(target.settings)
    weight = np.sqrt(target.counts)[:, None] / target.sigma
    starts = other.starts()
    if grid_predictions is None:
        grid_predictions = other.predict_many(starts, settings, nodes, port)
    rows = differences(grid_predictions, target.observables[None], port) * weight[None]

    def residual(u: np.ndarray) -> np.ndarray:
        predicted = other.predict(u, settings, nodes, port)
        return (differences(predicted, target.observables, port) * weight).ravel()

    low, high = other.box
    ends = []
    for i in start_order(rows, count):
        solution = least_squares(
            residual,
            starts[i],
            bounds=(low, high),
            ftol=STRICT_TOLERANCE,
            xtol=STRICT_TOLERANCE,
            gtol=STRICT_TOLERANCE,
        )
        value = float(solution.fun @ solution.fun)
        value = value if math.isfinite(value) else math.inf
        ends.append((value, tuple(map(float, solution.x))))
    chosen, _ = winner([v for v, _ in ends])
    return ends[chosen]
