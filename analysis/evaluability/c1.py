"""C-1 against the exact reference on every replayed withheld score (Issue 648).

For every score of a replay file: d^2 of registration 8.2 computed exactly in
rational arithmetic from the float inputs (the stored information as C^-1,
J_w, the SEs, r), the registered code (Woodbury with ``lstsq``, recomputed
and checked bit for bit against the registered d^2 of the replay), and C-1:
the same Woodbury form with an ordinary solve, by LU (``np.linalg.solve``)
and by Cholesky (``scipy.linalg.cho_factor``). Records the deviations, the
pass/fail of each, numerical problems (non-finite, negative, a failed solve,
a failed Cholesky = loss of positive definiteness in floating point), and
two candidate reliability indicators known before the comparison.

    python analysis/evaluability/c1.py REPLAY.jsonl.gz OUT.csv.gz

Writes only OUT. A supplementary analysis; replaces no registered result.
"""

import csv
import gzip
import math
import sys
import time
from fractions import Fraction

import numpy as np
import scipy.linalg

from common import kind_of, rho_total, scores

EPS = np.finfo(float).eps


def fm(a):
    return [[Fraction(float(v)) for v in row] for row in np.atleast_2d(a)]


def solve(a, b):
    n = len(a)
    m = [row[:] + rhs[:] for row, rhs in zip(a, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda q: abs(m[q][i]))
        if m[p][i] == 0:
            raise ZeroDivisionError
        m[i], m[p] = m[p], m[i]
        inv = 1 / m[i][i]
        m[i] = [v * inv for v in m[i]]
        for q in range(n):
            if q != i and m[q][i] != 0:
                f = m[q][i]
                m[q] = [x - f * y for x, y in zip(m[q], m[i])]
    return [row[n:] for row in m]


def exact_d2(info, j, se, r):
    """r' (J info^-1 J' + diag(se^2))^-1 r in exact rationals on the float
    inputs; None when info or the sum is exactly singular."""
    jf = fm(j)
    try:
        cjt = solve(fm(info), [list(c) for c in zip(*jf)])
    except ZeroDivisionError:
        return None
    sigma = [[sum(x * y for x, y in zip(row, col)) for col in zip(*cjt)] for row in jf]
    for i, s in enumerate(se):
        sigma[i][i] += Fraction(float(s)) ** 2
    rf = [[Fraction(float(v))] for v in r]
    try:
        x = solve(sigma, rf)
    except ZeroDivisionError:
        return None
    return float(sum(a[0] * b[0] for a, b in zip(rf, x)))


def woodbury_parts(r, j, info, se):
    w = 1.0 / se**2
    b = j.T @ (w * r)
    inner = info + j.T @ (w[:, None] * j)
    return float(r @ (w * r)), b, inner


def code(r, j, info, se):
    q, b, inner = woodbury_parts(r, j, info, se)
    c, *_ = np.linalg.lstsq(inner, b, rcond=None)
    return float(q - b @ c)


def c1_lu(r, j, info, se):
    q, b, inner = woodbury_parts(r, j, info, se)
    try:
        c = np.linalg.solve(inner, b)
    except np.linalg.LinAlgError as e:
        return None, f"solve failed: {e}"
    return float(q - b @ c), ""


def c1_chol(r, j, info, se):
    q, b, inner = woodbury_parts(r, j, info, se)
    try:
        factor = scipy.linalg.cho_factor(inner, lower=True, check_finite=True)
    except np.linalg.LinAlgError as e:
        return None, f"cholesky failed: {e}"
    c = scipy.linalg.cho_solve(factor, b)
    return float(q - b @ c), ""


def problems(value, note):
    if value is None:
        return note or "no value"
    if not math.isfinite(value):
        return "non-finite"
    if value < 0:
        return "negative"
    return ""


def main() -> int:
    src, out = sys.argv[1], sys.argv[2]
    started = time.perf_counter()
    fields = [
        "run", "seed", "label", "kind", "member", "d_w", "m", "limit", "s_rel_fit",
        "rho_total", "cond_inner", "cancel", "indicator",
        "d2_registered", "d2_code", "d2_exact", "d2_c1_lu", "d2_c1_chol",
        "problem_lu", "problem_chol",
    ]
    with gzip.open(out, "wt", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fields)
        writer.writeheader()
        for n, (s, sc, fit) in enumerate(scores(src), 1):
            r = np.array(sc["r"], float)
            j = np.array(sc["j"], float)
            se = np.array(sc["se"], float)
            info = np.array(sc["info"], float)
            q, b, inner = woodbury_parts(r, j, info, se)
            lu, note_lu = c1_lu(r, j, info, se)
            ch, note_ch = c1_chol(r, j, info, se)
            cond = float(np.linalg.cond(inner))
            # cancellation: how much larger the two terms are than d^2
            cancel = q / abs(lu) if lu not in (None, 0.0) and math.isfinite(lu) else math.inf
            srel = None
            if fit is not None:
                sv = np.linalg.svd(np.array(fit["jac"], float), compute_uv=False)
                srel = float(sv[-1] / sv[0])
            writer.writerow(
                {
                    "run": s["run"], "seed": s["seed"], "label": sc["label"],
                    "kind": kind_of(sc["label"]), "member": fit["member"] if fit else "",
                    "d_w": sc["d_w"], "m": sc["m"], "limit": repr(sc["limit"]),
                    "s_rel_fit": repr(srel) if srel is not None else "",
                    "rho_total": repr(rho_total(j, info, se)),
                    "cond_inner": repr(cond), "cancel": repr(cancel),
                    "indicator": repr(float(EPS * cond * cancel)),
                    "d2_registered": repr(sc["d2_registered"]), "d2_code": repr(code(r, j, info, se)),
                    "d2_exact": repr(exact_d2(info, j, se, r)),
                    "d2_c1_lu": repr(lu), "d2_c1_chol": repr(ch),
                    "problem_lu": problems(lu, note_lu), "problem_chol": problems(ch, note_ch),
                }
            )
            if n % 1000 == 0:
                print(f"{n} scores: {time.perf_counter() - started:.0f} s", flush=True)
    print(f"done: {time.perf_counter() - started:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
