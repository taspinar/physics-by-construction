"""Read-only platform diagnostic of the registered sessions of F148 part 1.

Replays every registered session (U1, the controls, the comparison) with the
unchanged product code, the registered calibration and the registered
couplings, and records per session: the readings, every fit (start-grid
index, optimiser status, parameters, chi^2, conditioning of the information
matrix, whether its plain inverse raises), every look, every withheld score
(the Woodbury d^2 of the code beside the direct forms with inv and pinv),
and the summary. Writes one gzip JSON-lines file; nothing in the repository.

    python analysis/platform/diag.py OUT.jsonl.gz [--only SUBSTRING ...]
"""

import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

from pbc.products.discovery_lab import compare, controls, identify, rule, session
from pbc.products.discovery_lab.calibrate import thresholds
from pbc.products.discovery_lab.registration import (
    STRATEGIES,
    Private,
    comparison_runs,
)

REGISTERED = Path("products/discovery-lab/results/registered")
LOG: dict = {}

_fit = identify.fit
_best_start = identify._best_start
_least_squares = identify.least_squares
_score = rule.score


def best_start(rows):
    index = _best_start(rows)
    LOG["start"] = index
    return index


def least_squares(*args, **kwargs):
    solution = _least_squares(*args, **kwargs)
    LOG["ls"] = {
        "status": int(solution.status),
        "nfev": int(solution.nfev),
        "njev": None if solution.njev is None else int(solution.njev),
        "cost": float(solution.cost),
        "optimality": float(solution.optimality),
        "active": [int(a) for a in solution.active_mask],
        "x0": [float(v) for v in args[1]],
    }
    return solution


def _matrix_facts(information: np.ndarray) -> dict:
    info = np.asarray(information, float)
    try:
        np.linalg.inv(info)
        raises = False
    except np.linalg.LinAlgError:
        raises = True
    finite = bool(np.all(np.isfinite(info)))
    return {
        "inv_raises": raises,
        "cond": float(np.linalg.cond(info)) if finite else None,
        "rank": int(np.linalg.matrix_rank(info)) if finite else None,
        "size": int(info.shape[0]),
    }


def fit(member, readings, nodes, port, strict=False):
    LOG.pop("start", None)
    LOG.pop("ls", None)
    found = _fit(member, readings, nodes, port, strict)
    LOG["fits"].append(
        {
            "member": found.member,
            "readings": len(readings),
            "strict": bool(strict),
            "start": LOG.get("start"),
            "ls": LOG.get("ls"),
            "u": list(found.u),
            "chi2": found.chi2,
            "converged": bool(found.converged),
            "information": _matrix_facts(np.array(found.information)),
        }
    )
    return found


def score(label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd):
    result = _score(
        label, measured, predicted, jacobian, information, measurement_se, m, wrap_odd
    )
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd:
        r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    j = np.asarray(jacobian, float)
    big_m = np.diag(np.asarray(measurement_se, float) ** 2)
    info = np.asarray(information, float)
    direct = {}
    for name, inverse in (("inv", np.linalg.inv), ("pinv", np.linalg.pinv)):
        try:
            sigma = j @ inverse(info) @ j.T + big_m
            direct[name] = float(r @ np.linalg.solve(sigma, r))
        except np.linalg.LinAlgError:
            direct[name] = None
    LOG["scores"].append(
        {
            "label": label,
            "d2": result.d2,
            "limit": result.limit,
            "passed": bool(result.passed),
            "d2_direct_inv": direct["inv"],
            "d2_direct_pinv": direct["pinv"],
            "information": _matrix_facts(info),
            "measured": [float(v) for v in np.asarray(measured, float)],
            "predicted": [float(v) for v in np.asarray(predicted, float)],
        }
    )
    return result


identify._best_start = best_start
identify.least_squares = least_squares
identify.fit = fit
session.fit = fit
if hasattr(rule, "fit"):
    rule.fit = fit
rule.score = score


def record(kind, run, strategy, seed, result) -> dict:
    return {
        "kind": kind,
        "key": run.key,
        "strategy": strategy,
        "seed": seed,
        "summary": result.summary(),
        "settings": [repr(r.setting) for r in result.readings_list],
        "values": [list(r.values) for r in result.readings_list],
        "ses": [list(r.ses) for r in result.readings_list],
        "looks": result.looks,
        "fits": LOG["fits"],
        "scores": LOG["scores"],
    }


def main() -> int:
    out = Path(sys.argv[1])
    only = sys.argv[3:] if len(sys.argv) > 2 and sys.argv[2] == "--only" else None
    cal_bytes = (REGISTERED / "calibration.json").read_bytes()
    cal = json.loads(cal_bytes)
    digest = hashlib.sha256(cal_bytes).hexdigest()
    registered = json.loads((REGISTERED / "comparison.json").read_text())
    ks = {float(m): v["k"] for m, v in registered["couplings"].items()}
    jobs = []
    for r in controls.all_runs():
        jobs.append(("control", r, "S1" if r.key == "C5" else "S3"))
    for r in comparison_runs(ks):
        for s in STRATEGIES:
            jobs.append(("comparison", r, s))
    started = time.perf_counter()
    count = 0
    with gzip.open(out, "wt", encoding="utf-8") as handle:
        for kind, r, strategy in jobs:
            if only is not None and not any(o in f"{kind} {r.key} {strategy}" for o in only):
                continue
            th = thresholds(r.scenario, cal)
            for seed in r.seeds:
                LOG.clear()
                LOG.update(fits=[], scores=[])
                if kind == "control":
                    result = controls.session_of(r, seed, th, digest)
                else:
                    result = session.run_session(
                        r.scenario, Private(r.truth, seed), strategy, th, digest
                    )
                handle.write(
                    json.dumps(record(kind, r, strategy, seed, result), default=str)
                    + "\n"
                )
                count += 1
            handle.flush()
            print(
                f"{kind} {r.key} {strategy}: {len(r.seeds)} sessions,"
                f" {time.perf_counter() - started:.0f} s",
                flush=True,
            )
    print(f"{count} sessions in {time.perf_counter() - started:.0f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
