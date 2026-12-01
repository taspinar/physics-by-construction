"""Read-only replay of every registered session of F148 part 1 (Issue 648).

Runs the registered sessions with the unchanged code of this checkout and,
for every withheld score, records its float inputs (the residual r, the
withheld prediction's Jacobian J_w, the measurement SEs, the fit's stored
information, the limit, d_w, m), the registered d^2 and outcome, and, once
per frozen fit, the fit's Jacobian as the optimiser returned it, its active
set, the fitted parameters, the box, and five further finite-difference
estimates of the same Jacobian at the frozen fit (for the reproducibility of
the classification against the Jacobian estimate).

    python analysis/evaluability/replay.py OUT.jsonl.gz [--only SUBSTRING ...]

Run from the repository root of a checkout of main at 2a3bf07 or later (the
product's code unchanged since); writes only OUT. Nothing it computes is a
registered result or replaces one.
"""

import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

from pbc.products.discovery_lab import controls, identify, rule, session
from pbc.products.discovery_lab.calibrate import thresholds
from pbc.products.discovery_lab.registration import (
    STRATEGIES,
    Private,
    comparison_runs,
)

REGISTERED = Path("products/discovery-lab/results/registered")
STORE: dict = {}
PENDING: dict = {}
SCORES: list = []
FITS: list = []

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
        nfev=int(solution.nfev),
    )
    return solution


def fit(member, readings, nodes, port, strict=False):
    PENDING.clear()
    found = _fit(member, readings, nodes, port, strict)
    STORE[found.information] = dict(PENDING, member=member, u=np.array(found.u, float))
    return found


def difference_jacobian(residual, u, low, high, h, scheme):
    """Finite differences at u with relative step h (times max(1, |u_k|));
    at a bound the step that would leave the box is cut to the bound, as in
    the archived study. scheme: 'central', 'richardson' (central at 2h and h,
    one Richardson step), 'forward', 'backward'."""

    def central(step_h):
        cols = []
        for k in range(len(u)):
            step = step_h * max(1.0, abs(u[k]))
            up, down = u.copy(), u.copy()
            up[k] = min(u[k] + step, high[k])
            down[k] = max(u[k] - step, low[k])
            cols.append((residual(up) - residual(down)) / (up[k] - down[k]))
        return np.array(cols).T

    def one_sided(step_h, sign):
        base = residual(u)
        cols = []
        for k in range(len(u)):
            step = step_h * max(1.0, abs(u[k]))
            moved = u.copy()
            target = u[k] + sign * step
            if target > high[k] or target < low[k]:
                target = u[k] - sign * step  # the other side at a bound
            moved[k] = target
            cols.append((residual(moved) - base) / (moved[k] - u[k]))
        return np.array(cols).T

    if scheme == "central":
        return central(h)
    if scheme == "richardson":
        return (4.0 * central(h) - central(2.0 * h)) / 3.0
    if scheme == "forward":
        return one_sided(h, +1.0)
    if scheme == "backward":
        return one_sided(h, -1.0)
    raise ValueError(scheme)


# name: (relative step, scheme). "rich4" is the archived study's estimate.
ESTIMATES = {
    "rich3": (1e-3, "richardson"),
    "rich4": (1e-4, "richardson"),
    "rich5": (1e-5, "richardson"),
    "central6": (1e-6, "central"),
    "backward8": (1.49e-8, "backward"),
}


def as_list(a):
    return np.asarray(a, float).tolist()


def score(label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd):
    result = _score(label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd)
    key = tuple(tuple(float(v) for v in row) for row in np.asarray(information))
    kept = STORE.get(key)
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd:
        r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    fit_index = None
    if kept is not None:
        if "index" not in kept:
            mem = kept["member"]
            low, high = (np.asarray(x, float) for x in mem.box)
            u = kept["u"]
            record = {
                "member": mem.name,
                "u": as_list(u),
                "low": as_list(low),
                "high": as_list(high),
                "active": kept["active"],
                "status": kept["status"],
                "nfev": kept["nfev"],
                "jac": as_list(kept["jac"]),
            }
            for name, (h, scheme) in ESTIMATES.items():
                record[name] = as_list(difference_jacobian(kept["residual"], u, low, high, h, scheme))
            kept["index"] = len(FITS)
            FITS.append(record)
        fit_index = kept["index"]
    SCORES.append(
        {
            "label": label,
            "fit": fit_index,
            "m": int(m),
            "d_w": int(len(r)),
            "limit": float(result.limit),
            "d2_registered": float(result.d2),
            "passed": bool(result.passed),
            "r": as_list(r),
            "j": as_list(jacobian),
            "se": as_list(measurement_se),
            "info": as_list(information),
        }
    )
    return result


identify.least_squares = least_squares
identify.fit = fit
session.fit = fit
rule.score = score


def main() -> int:
    out = Path(sys.argv[1])
    only = sys.argv[3:] if len(sys.argv) > 2 and sys.argv[2] == "--only" else None
    cal_bytes = (REGISTERED / "calibration.json").read_bytes()
    cal = json.loads(cal_bytes)
    digest = hashlib.sha256(cal_bytes).hexdigest()
    registered = json.loads((REGISTERED / "comparison.json").read_text())
    ks = {float(mult): v["k"] for mult, v in registered["couplings"].items()}
    jobs = [("control", r, "S1" if r.key == "C5" else "S3") for r in controls.all_runs()]
    jobs += [("comparison", r, s) for r in comparison_runs(ks) for s in STRATEGIES]
    started = time.perf_counter()
    with gzip.open(out, "wt", encoding="utf-8") as handle:
        for kind, r, strategy in jobs:
            name = f"{kind} {r.key} {strategy}"
            if only is not None and not any(o in name for o in only):
                continue
            th = thresholds(r.scenario, cal)
            for seed in r.seeds:
                STORE.clear()
                SCORES.clear()
                FITS.clear()
                if kind == "control":
                    result = controls.session_of(r, seed, th, digest)
                else:
                    result = session.run_session(r.scenario, Private(r.truth, seed), strategy, th, digest)
                summary = result.summary()
                handle.write(
                    json.dumps(
                        {
                            "run": name,
                            "kind": kind,
                            "key": r.key,
                            "strategy": strategy,
                            "seed": seed,
                            "withheld_passed": summary.get("withheld_passed"),
                            "frozen": [
                                {"candidate": f.candidate, "n_scores": len(f.scores), "passed": f.passed}
                                for f in result.frozen
                            ],
                            "fits": list(FITS),
                            "scores": list(SCORES),
                        }
                    )
                    + "\n"
                )
            handle.flush()
            print(f"{name}: {time.perf_counter() - started:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
