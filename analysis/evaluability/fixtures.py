"""Regression fixtures for the implementation of the addendum to
registration 8.2 (Issue 648, step 5; read-only, a supplementary analysis).

Picks a small set of replayed withheld scores of part 1 (each kind of
outcome of the approved rule, K-3 included) and writes, for each, the float
inputs the product's scoring sees (r, J_w, the SEs, the fit's information,
the fit's own Jacobian, a5, a6, conv), the exact d^2 of registration 8.2 as
a fraction computed in rationals on those inputs, and the outcome and both
flags the archive's own code (study3.py's definitions: Cholesky, one
refinement step, check (iv) with the scale max(|d2|, d_w); the floor with
tau = max(1e-6, a5, a6); K-3 before Q-g) gives. The product's tests compare
``rule.assess`` with these values; nothing here uses the product's new code.

    python analysis/evaluability/fixtures.py mac/replay.jsonl.gz OUT.json

OUT is committed as the product's test data
(tests/support/data/discovery-lab-withheld-648.json on the feature branch
of Issue 648). Part 1
illustration only: no fixture replaces a registered result.
"""

import json
import sys
from fractions import Fraction

import numpy as np

from bounds import bound
from c1 import fm, solve
from common import sessions
from study3 import c1_chol, floor, spec


def exact_fraction(info, j, se, r):
    """r' (J info^-1 J' + diag(se^2))^-1 r in rationals on the float inputs."""
    jf = fm(j)
    cjt = solve(fm(info), [list(c) for c in zip(*jf)])
    sigma = [[sum(x * y for x, y in zip(row, col)) for col in zip(*cjt)] for row in jf]
    for i, s in enumerate(se):
        sigma[i][i] += Fraction(float(s)) ** 2
    rf = [[Fraction(float(v))] for v in r]
    x = solve(sigma, rf)
    return sum(a[0] * b[0] for a, b in zip(rf, x))


def expected(sc, fit):
    """The approved rule (K-3) by the archive's definitions."""
    jf = np.array(fit["jac"], float)
    r5 = np.array(fit["rich5"], float)
    c6 = np.array(fit["central6"], float)
    a5 = spec(jf - r5) / spec(r5)
    a6 = spec(jf - c6) / spec(c6)
    conv = spec(r5 - c6) / spec(c6)
    tau = max(1e-6, a5, a6)
    _, sv, vt = np.linalg.svd(jf, full_matrices=False)
    a_all = (np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]) @ vt.T
    rho_g, rho_f, n_u = floor(sv, a_all, tau)
    b = bound(sc["d_w"], sc["m"], 10.0, 0.8)
    d2, dref, _ = c1_chol(sc)
    if conv > tau:
        outcome, reason = "not evaluable", "Jacobian accuracy not established (references not converged)"
    elif rho_g > b:
        outcome, reason = "not evaluable", "unresolved width above the bound"
    elif d2 is None:
        outcome, reason = "not computable", "not positive definite"
    elif not np.isfinite(d2):
        outcome, reason = "not computable", "non-finite"
    elif d2 < 0:
        outcome, reason = "not computable", "negative"
    elif dref > 1e-6 * max(abs(d2), sc["d_w"]):
        outcome, reason = "not computable", "numerically unreliable"
    else:
        outcome, reason = ("passed" if d2 <= sc["limit"] else "failed"), None
    evaluable = outcome in ("passed", "failed")
    return dict(a5=a5, a6=a6, conv=conv, tau=tau, n_u=n_u, rho_g=rho_g, rho_f=rho_f, bound=b,
                d2_c1=d2, refinement=dref, outcome=outcome, reason=reason,
                low_power=bool(evaluable and rho_f > b), unresolved_direction=bool(evaluable and n_u >= 1))


# name -> predicate over (session, score, fit record, expected)
CASES = {
    "regular passed (sine)": lambda s, sc, e: e["n_u"] == 0 and sc["d_w"] == 2 and e["outcome"] == "passed"
    and not sc["label"].startswith("led") and s["run"].startswith("control C1 "),
    "regular failed": lambda s, sc, e: e["n_u"] == 0 and e["outcome"] == "failed",
    "regular passed (square, d_w 6)": lambda s, sc, e: e["n_u"] == 0 and sc["d_w"] == 6 and e["outcome"] == "passed",
    "regular passed with the low-power flag": lambda s, sc, e: e["n_u"] == 0 and e["low_power"] and e["outcome"] == "passed",
    "weak evaluable, passed, unresolved direction": lambda s, sc, e: e["unresolved_direction"] and e["outcome"] == "passed"
    and e["rho_g"] > 1e-3 * e["bound"],
    "not evaluable: unresolved width, a flip of part 1": lambda s, sc, e: e["reason"] == "unresolved width above the bound"
    and not sc["passed"] and sc["label"].startswith("sine 200000"),
    "not evaluable: unresolved width, C-1 negative": lambda s, sc, e: e["reason"] == "unresolved width above the bound"
    and e["d2_c1"] is not None and e["d2_c1"] < 0,
    "not evaluable: unresolved width, C-1 unreliable": lambda s, sc, e: e["reason"] == "unresolved width above the bound"
    and e["d2_c1"] is not None and e["d2_c1"] >= 0 and e["refinement"] > 1e-6 * max(abs(e["d2_c1"]), sc["d_w"]),
    "not evaluable: references not converged, failed otherwise": lambda s, sc, e: e["reason"]
    == "Jacobian accuracy not established (references not converged)" and e["rho_g"] <= e["bound"]
    and e["d2_c1"] is not None and e["d2_c1"] > sc["limit"],
    "not evaluable: references not converged, passed otherwise": lambda s, sc, e: e["reason"]
    == "Jacobian accuracy not established (references not converged)" and e["rho_g"] <= e["bound"]
    and e["d2_c1"] is not None and 0 <= e["d2_c1"] <= sc["limit"],
}


def main() -> int:
    src, out = sys.argv[1], sys.argv[2]
    found = {}
    for s in sessions(src):
        if len(found) == len(CASES):
            break
        for sc in s["scores"]:
            if sc["fit"] is None:
                continue
            fit = s["fits"][sc["fit"]]
            e = expected(sc, fit)
            for name, pred in CASES.items():
                if name not in found and pred(s, sc, e):
                    exact = exact_fraction(sc["info"], sc["j"], sc["se"], sc["r"])
                    found[name] = {
                        "case": name, "run": s["run"], "seed": s["seed"], "label": sc["label"],
                        "member": fit["member"], "m": sc["m"], "d_w": sc["d_w"], "limit": sc["limit"],
                        "d2_registered": sc["d2_registered"], "passed_registered": sc["passed"],
                        "r": sc["r"], "jacobian": sc["j"], "se": sc["se"], "information": sc["info"],
                        "fit_jacobian": fit["jac"],
                        "d2_exact": f"{exact.numerator}/{exact.denominator}",
                        "expected": e,
                    }
    missing = [n for n in CASES if n not in found]
    if missing:
        print(f"not found: {missing}", file=sys.stderr)
        return 1
    data = {
        "note": "Regression fixtures of Issue 648 (the addendum to registration 8.2): replayed "
        "withheld scores of F148 part 1 (post hoc, illustration only; no registered result is "
        "replaced). Written by analysis/evaluability/fixtures.py on the branch "
        "analysis/648-evaluability from mac/replay.jsonl.gz. d2_exact is registration 8.2's d^2 "
        "in exact rationals on the float inputs; 'expected' is the approved rule by the archive's "
        "own code.",
        "cases": [found[n] for n in CASES],
    }
    with open(out, "w", encoding="utf-8") as h:
        json.dump(data, h, indent=1, allow_nan=False)
        h.write("\n")
    for n in CASES:
        e = found[n]["expected"]
        print(f"{n}: {found[n]['run']} seed {found[n]['seed']} {found[n]['label']} {found[n]['member']}: "
              f"{e['outcome']} ({e['reason']}), conv {e['conv']:.2g}, tau {e['tau']:.2g}, rho_g {e['rho_g']:.3g}, "
              f"b {e['bound']:.3f}, d2 {e['d2_c1']:.6g}, exact {float(Fraction(found[n]['d2_exact'])):.6g}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
