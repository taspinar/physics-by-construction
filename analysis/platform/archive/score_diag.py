"""Read-only study of the withheld score of F148 part 1 (Issue 642).

Replays every registered session with the unchanged code and, for every
withheld score, records the registered number beside alternatives computed
from the same inputs, exact rational references, the singular values of the
fit's Jacobian (as the optimiser left it and by central differences), and
the influence of the weak directions on the withheld prediction.

    python score_diag.py OUT.jsonl.gz [--only SUBSTRING ...]
Run from a checkout of the feature branch; writes only OUT.
"""

import gzip
import hashlib
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

from pbc.products.discovery_lab import controls, identify, rule, session
from pbc.products.discovery_lab.calibrate import thresholds
from pbc.products.discovery_lab.family import member as member_of
from pbc.products.discovery_lab.registration import (
    STRATEGIES,
    Private,
    comparison_runs,
)

REGISTERED = Path("products/discovery-lab/results/registered")
STORE: dict = {}
SCORES: list = []
PENDING: dict = {}

_fit = identify.fit
_least_squares = identify.least_squares
_score = rule.score


def least_squares(*args, **kwargs):
    solution = _least_squares(*args, **kwargs)
    PENDING.update(
        residual=args[0],
        jac=np.array(solution.jac, float),
        active=[int(a) for a in solution.active_mask],
        status=int(solution.status),
    )
    return solution


def fit(member, readings, nodes, port, strict=False):
    PENDING.clear()
    found = _fit(member, readings, nodes, port, strict)
    STORE[found.information] = dict(PENDING, member=member, u=np.array(found.u), chi2=found.chi2, n=len(readings))
    return found


def central_jacobian(residual, u, low, high):
    """Central differences with one Richardson step; a one-sided step at a
    bound."""
    def one(h):
        columns = []
        for k in range(len(u)):
            step = h * max(1.0, abs(u[k]))
            up, down = u.copy(), u.copy()
            up[k] = min(u[k] + step, high[k])
            down[k] = max(u[k] - step, low[k])
            columns.append((residual(up) - residual(down)) / (up[k] - down[k]))
        return np.array(columns).T
    a, b = one(2e-4), one(1e-4)
    return (4.0 * b - a) / 3.0


def frac_matrix(a):
    return [[Fraction(float(v)) for v in row] for row in np.atleast_2d(a)]


def frac_solve(a, b):
    """Solve a x = b exactly (a square list of Fractions, b a list of columns
    as a matrix); raises ZeroDivisionError when singular."""
    n = len(a)
    m = [row[:] + rhs[:] for row, rhs in zip(a, b)]
    for i in range(n):
        pivot = max(range(i, n), key=lambda r: abs(m[r][i]))
        if m[pivot][i] == 0:
            raise ZeroDivisionError
        m[i], m[pivot] = m[pivot], m[i]
        inv = 1 / m[i][i]
        m[i] = [v * inv for v in m[i]]
        for r in range(n):
            if r != i and m[r][i] != 0:
                factor = m[r][i]
                m[r] = [x - factor * y for x, y in zip(m[r], m[i])]
    return [row[n:] for row in m]


def mat(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(col) for col in zip(*a)]


def exact_d2(info_f, j_f, se, r):
    """r' (J C J' + M)^-1 r with C = info^-1, in exact rationals; also the
    exact prediction variances diag(J C J')."""
    try:
        c_jt = frac_solve(info_f, transpose(j_f))  # C J'
    except ZeroDivisionError:
        return None, None
    sigma = mat(j_f, c_jt)
    pred_var = [float(sigma[i][i]) for i in range(len(sigma))]
    for i, s in enumerate(se):
        sigma[i][i] += Fraction(float(s)) ** 2
    r_f = [[Fraction(float(v))] for v in r]
    try:
        x = frac_solve(sigma, r_f)
    except ZeroDivisionError:
        return None, pred_var
    return float(sum(a[0] * b[0] for a, b in zip(r_f, x))), pred_var


def svd_d2(j_fit, j_pred, weight, r, tolerance=None):
    """Woodbury in the singular basis of the fit's Jacobian, each direction
    scaled so the inner matrix has unit diagonal; with ``tolerance`` the
    singular values below tolerance * largest are set to zero (an
    unconstrained direction: infinite variance)."""
    _, s, vt = np.linalg.svd(j_fit, full_matrices=False)
    s2 = s**2
    if tolerance is not None:
        s2 = np.where(s < tolerance * s[0], 0.0, s2)
    a = j_pred @ vt.T
    inner = np.diag(s2) + a.T @ (weight[:, None] * a)
    b = a.T @ (weight * r)
    scale = np.sqrt(np.diag(inner))
    scale = np.where(scale > 0, scale, 1.0)
    solved = np.linalg.lstsq(inner / np.outer(scale, scale), b / scale, rcond=None)[0]
    return float(r @ (weight * r) - (b / scale) @ solved)


def score(label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd):
    result = _score(label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd)
    key = tuple(tuple(float(v) for v in row) for row in np.asarray(information))
    kept = STORE.get(key)
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd:
        r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    j = np.asarray(jacobian, float)
    se = np.asarray(measurement_se, float)
    weight = 1.0 / se**2
    info = np.asarray(information, float)
    row = {
        "label": label,
        "limit": result.limit,
        "d2_registered_code": result.d2,
        "passed": bool(result.passed),
        "cond_info": float(np.linalg.cond(info)),
        "rank_info": int(np.linalg.matrix_rank(info)),
        "k": int(info.shape[0]),
        "r_over_se": [float(v) for v in r / se],
    }
    for name, inverse in (("inv", np.linalg.inv), ("pinv", np.linalg.pinv)):
        try:
            sigma = j @ inverse(info) @ j.T + np.diag(se**2)
            row[f"d2_direct_{name}"] = float(r @ np.linalg.solve(sigma, r))
        except np.linalg.LinAlgError:
            row[f"d2_direct_{name}"] = None
    j_f = frac_matrix(j)
    row["d2_exact_from_information"], row["pred_var_exact_info"] = exact_d2(frac_matrix(info), j_f, se, r)
    row["se2"] = [float(v) for v in se**2]
    if kept is not None:
        jf = kept["jac"]
        mem = kept["member"]
        low, high = (np.asarray(x, float) for x in mem.box)
        u = kept["u"]
        row |= {"member": mem.name, "u": [float(v) for v in u], "active": kept["active"], "fit_rows": int(jf.shape[0]), "fit_chi2": kept["chi2"], "fit_readings": kept["n"]}
        jf_f = frac_matrix(jf)
        info_exact = mat(transpose(jf_f), jf_f)
        row["d2_exact_from_jacobian"], row["pred_var_exact_jac"] = exact_d2(info_exact, j_f, se, r)
        row["info_rounding"] = float(np.max(np.abs(np.array([[float(v) for v in rw] for rw in info_exact]) - info)) / np.max(np.abs(info)))
        _, s, vt = np.linalg.svd(jf, full_matrices=False)
        row["sv_fit_jacobian"] = [float(v) for v in s]
        row["d2_svd"] = svd_d2(jf, j, weight, r)
        for tol in (1e-10, 1e-7, 1e-5):
            row[f"d2_svd_trunc_{tol:.0e}"] = svd_d2(jf, j, weight, r, tol)
        jc = central_jacobian(kept["residual"], u, low, high)
        _, sc, vct = np.linalg.svd(jc, full_matrices=False)
        row["sv_central_jacobian"] = [float(v) for v in sc]
        row["jac_fd_gap"] = float(np.max(np.abs(jc - jf)) / np.max(np.abs(jc)))
        row["d2_central_svd"] = svd_d2(jc, j, weight, r)
        row["d2_central_svd_trunc_1e-7"] = svd_d2(jc, j, weight, r, 1e-7)
        jc_f = frac_matrix(jc)
        row["d2_exact_from_central"], row["pred_var_exact_central"] = exact_d2(mat(transpose(jc_f), jc_f), j_f, se, r)
        # influence of each singular direction of the central Jacobian on the
        # withheld prediction: the change in SE units per unit step, and the
        # room the box leaves along it
        influence = []
        for i in range(len(sc)):
            v = vct[i]
            per_unit = float(np.linalg.norm((j @ v) / se))
            with np.errstate(divide="ignore", invalid="ignore"):
                room_up = np.where(v > 0, (high - u) / v, np.where(v < 0, (low - u) / v, np.inf))
                room_down = np.where(v > 0, (u - low) / v, np.where(v < 0, (u - high) / v, np.inf))
            extent = float(np.min(room_up) + np.min(room_down))
            influence.append({"s_rel": float(sc[i] / sc[0]), "per_unit": per_unit, "box_extent": extent, "v": [float(x) for x in v]})
        row["directions"] = influence
    SCORES.append(row)
    return result


identify.least_squares = least_squares
identify.fit = fit
session.fit = fit
if hasattr(rule, "fit"):
    rule.fit = fit
rule.score = score


def main() -> int:
    out = Path(sys.argv[1])
    only = sys.argv[3:] if len(sys.argv) > 2 and sys.argv[2] == "--only" else None
    cal_bytes = (REGISTERED / "calibration.json").read_bytes()
    cal = json.loads(cal_bytes)
    digest = hashlib.sha256(cal_bytes).hexdigest()
    registered = json.loads((REGISTERED / "comparison.json").read_text())
    ks = {float(m): v["k"] for m, v in registered["couplings"].items()}
    jobs = [("control", r, "S1" if r.key == "C5" else "S3") for r in controls.all_runs()]
    jobs += [("comparison", r, s) for r in comparison_runs(ks) for s in STRATEGIES]
    started = time.perf_counter()
    with gzip.open(out, "wt", encoding="utf-8") as handle:
        for kind, r, strategy in jobs:
            if only is not None and not any(o in f"{kind} {r.key} {strategy}" for o in only):
                continue
            th = thresholds(r.scenario, cal)
            for seed in r.seeds:
                STORE.clear()
                SCORES.clear()
                if kind == "control":
                    result = controls.session_of(r, seed, th, digest)
                else:
                    result = session.run_session(r.scenario, Private(r.truth, seed), strategy, th, digest)
                summary = result.summary()
                frozen = [
                    {"candidate": f.candidate, "label": f.label, "n_scores": len(f.scores), "passed": f.passed}
                    for f in result.frozen
                ]
                handle.write(json.dumps({"kind": kind, "key": r.key, "strategy": strategy, "seed": seed, "truth": r.truth_name, "summary": summary, "frozen": frozen, "scores": list(SCORES)}, default=str) + "\n")
            handle.flush()
            print(f"{kind} {r.key} {strategy}: {time.perf_counter() - started:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
