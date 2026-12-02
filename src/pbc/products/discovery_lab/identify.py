"""The fits (registration 2 and 3): each candidate fitted to the development
readings in its identifiable parameters, from the best point of its
registered start grid, refined by ``scipy.optimize.least_squares`` within
its box; and the minimum of a weighted misfit between two members, which
``rule`` uses for Delta_struct and D(n) (registration 6).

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
    REFERENCE_STEP,
    STRICT_TOLERANCE,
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


def _best_start(objective_rows: np.ndarray) -> int:
    """The index of the smallest finite sum of squares (first on a tie)."""
    total = np.sum(objective_rows**2, axis=tuple(range(1, objective_rows.ndim)))
    total = np.where(np.isfinite(total), total, np.inf)
    return int(np.argmin(total))


def fit(
    member: Member,
    readings: Sequence[Reading],
    nodes: Sequence[str],
    port: str,
    strict: bool = False,
) -> Fit:
    """Fit ``member`` to ``readings``; ``strict`` uses the tolerances of
    registration 6."""
    settings = [r.setting for r in readings]
    measured = np.array([r.values for r in readings], dtype=float)
    ses = np.array([r.ses for r in readings], dtype=float)
    starts = member.starts()
    grid = member.predict_many(starts, settings, nodes, port)
    best = starts[_best_start(differences(grid, measured[None], port) / ses[None])]

    def residual(u: np.ndarray) -> np.ndarray:
        predicted = member.predict(u, settings, nodes, port)
        return (differences(predicted, measured, port) / ses).ravel()

    low, high = member.box
    tolerances = (
        {"ftol": STRICT_TOLERANCE, "xtol": STRICT_TOLERANCE, "gtol": STRICT_TOLERANCE}
        if strict
        else {}
    )
    solution = least_squares(residual, best, bounds=(low, high), **tolerances)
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
