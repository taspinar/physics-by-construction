"""The precisions of step 3b (Issue 648; read-only, a supplementary analysis).

After the owner's approval of the proposal for the bounds (Issue 648, comment
7320338046), computes on every replayed score of part 1:

1. the sensitivity of the classification, both flags, and the N-i session
   counts to a factor 3 around the approved tau = max(1e-6, a(J)): both
   parts scaled together (c = 1/3, 3), the lower limit alone, and a(J)
   alone; class changes against the approved rule. Sensitivity only: it
   chooses nothing.
2. the convergence check of the Jacobian (a(J) against the Richardson
   central difference at relative step 1e-5, R5, checked against the
   central difference at 1e-6, C6): how far the two references differ, at
   which fits, and the effect of each candidate rule for the case where
   they differ.
3. the second flag "unresolved parameter direction" (n_u >= 1 at an
   otherwise evaluable setting) against rho_g > 0, and the cases where the
   two could differ.
4. check (iv) of C-1 (one step of iterative refinement by the same Cholesky
   factor) near d2 = 0: the change of d2 measured against max(|d2|, S) for
   several absolute scales S; which scores each marks, against the 271
   marked by the purely relative form.

    python analysis/evaluability/study3.py REPLAY.jsonl.gz C1.csv.gz > OUT.txt

b = b(10 SE, power 0.8) per setting (bounds.py); the fit's own Jacobian in
the registered fitted coordinates is classified. Numbers of part 1
illustrate only; nothing here is chosen by the pass rates it gives.
"""

import collections as C
import csv
import gzip
import sys

import numpy as np
import scipy.linalg as sl

from bounds import bound
from common import lam_max, sessions


def spec(a):
    return float(np.linalg.norm(a, 2))


def floor(s, a_all, tau):
    """rho_g, rho_f, n_u for singular values s and a_all = J_w V / SE."""
    unres = s < tau * s[0]
    rho_g = lam_max(a_all[:, unres] / (tau * s[0]))
    rho_f = lam_max(a_all / np.where(unres, tau * s[0], s))
    return rho_g, rho_f, int(unres.sum())


def pct(v, ps=(0, 10, 50, 90, 100)):
    v = np.asarray(v, float)
    if not len(v):
        return "n=0"
    return " ".join(f"p{p}={np.percentile(v, p):.2g}" for p in ps) + f" n={len(v)}"


def c1_chol(sc):
    """d2 by C-1 (Cholesky), its refinement change, r'Wr; None on failure."""
    r = np.array(sc["r"], float)
    w = 1.0 / np.array(sc["se"], float) ** 2
    j = np.array(sc["j"], float)
    b = j.T @ (w * r)
    inner = np.array(sc["info"], float) + j.T @ (w[:, None] * j)
    rwr = float(r @ (w * r))
    try:
        f = sl.cho_factor(inner, lower=True)
    except np.linalg.LinAlgError:
        return None, None, rwr
    c = sl.cho_solve(f, b)
    c2 = c + sl.cho_solve(f, b - inner @ c)
    return rwr - float(b @ c), abs(float(b @ (c2 - c))), rwr


def category(outcomes):
    if "failed" in outcomes:
        return "failed"
    held = sum(o in ("not evaluable", "not computable") for o in outcomes)
    if held == len(outcomes):
        return "wholly"
    return "partly" if held else "passed"


# tau variants: name -> function of (a5, a6, conv) -> tau
VARIANTS = {
    "approved max(1e-6, a)": lambda a5, a6, cv: max(1e-6, a5),
    "c=1/3: max(1e-6/3, a/3)": lambda a5, a6, cv: max(1e-6 / 3, a5 / 3),
    "c=3: max(3e-6, 3a)": lambda a5, a6, cv: max(3e-6, 3 * a5),
    "limit/3: max(1e-6/3, a)": lambda a5, a6, cv: max(1e-6 / 3, a5),
    "limit*3: max(3e-6, a)": lambda a5, a6, cv: max(3e-6, a5),
    "a/3: max(1e-6, a/3)": lambda a5, a6, cv: max(1e-6, a5 / 3),
    "a*3: max(1e-6, 3a)": lambda a5, a6, cv: max(1e-6, 3 * a5),
    "K-1: max(1e-6, a5, a6)": lambda a5, a6, cv: max(1e-6, a5, a6),
    "K-2: max(1e-6, a5 + conv)": lambda a5, a6, cv: max(1e-6, a5 + cv),
}
BASE = "approved max(1e-6, a)"


def main() -> int:
    replay, c1path = sys.argv[1], sys.argv[2]
    with gzip.open(c1path, "rt", encoding="utf-8") as h:
        exact = [((row["run"], int(row["seed"]), row["label"]), float(row["d2_exact"])) for row in csv.DictReader(h)]
    print("# Step 3b precisions (Issue 648); part 1 numbers illustrate only, nothing is chosen by them")
    fitrows, rows = [], []
    for s in sessions(replay):
        fits = []
        for f in s["fits"]:
            jf = np.array(f["jac"], float)
            r5 = np.array(f["rich5"], float)
            c6 = np.array(f["central6"], float)
            a5 = spec(jf - r5) / spec(r5)
            a6 = spec(jf - c6) / spec(c6)
            conv = spec(r5 - c6) / spec(c6)
            _, sv, vt = np.linalg.svd(jf, full_matrices=False)
            interior = "1" not in "".join(map(str, f["active"]))
            fitrows.append(dict(run=s["run"], seed=s["seed"], member=f["member"], a5=a5, a6=a6, conv=conv,
                                s_rel=float(sv[-1] / sv[0]), interior=interior, nscores=0))
            fits.append((sv, vt, len(fitrows) - 1))
        for sc in s["scores"]:
            d2, dref, rwr = c1_chol(sc)
            assert exact[len(rows)][0] == (s["run"], s["seed"], sc["label"])
            row = dict(key=(s["run"], s["seed"]), limit=sc["limit"], d_w=sc["d_w"], d2=d2, dref=dref,
                       rwr=rwr, fit=None, exact=exact[len(rows)][1])
            if sc["fit"] is not None:
                sv, vt, fi = fits[sc["fit"]]
                fr = fitrows[fi]
                fr["nscores"] += 1
                a_all = (np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]) @ vt.T
                b80 = bound(sc["d_w"], sc["m"], 10.0, 0.8)
                row |= dict(fit=fi, b80=b80, member=fr["member"],
                            q={k: floor(sv, a_all, fn(fr["a5"], fr["a6"], fr["conv"])) for k, fn in VARIANTS.items()})
            rows.append(row)
    n = len(rows)
    print(f"scores {n}, frozen fits {len(fitrows)}, sessions {len({r['key'] for r in rows})}")

    def classify(variant, marked=frozenset()):
        """Per score: (outcome, low-power flag, unresolved-direction flag)."""
        out = []
        for i, r in enumerate(rows):
            if r["d2"] is None or not np.isfinite(r["d2"]) or r["d2"] < 0 or i in marked:
                verdict = "not computable"
            else:
                verdict = "passed" if r["d2"] <= r["limit"] else "failed"
            if r["fit"] is None:
                out.append((verdict, False, False))
                continue
            rho_g, rho_f, n_u = r["q"][variant]
            if rho_g > r["b80"]:
                out.append(("not evaluable", False, False))
            else:
                out.append((verdict, rho_f > r["b80"], n_u >= 1))
        return out

    def sessions_of(cls):
        by = C.defaultdict(list)
        for r, c in zip(rows, cls):
            by[r["key"]].append(c)
        cat = C.Counter(category([c[0] for c in v]) for v in by.values())
        lp = sum(any(c[1] for c in v) for v in by.values())
        ud = sum(any(c[2] for c in v) for v in by.values())
        return by, cat, lp, ud

    # ---------------------------------------------------------------- (4) check (iv) near zero
    print("\n## 4. Check (iv) near d2 = 0: |delta d2| / max(|d2|, S) > 1e-6, one refinement step by the same Cholesky factor")
    rel = lambda r, s: (r["dref"] / max(abs(r["d2"]), s)) if r["d2"] is not None else np.inf
    scales = {
        "S = 0 (purely relative, step 3a)": lambda r: 1e-300,
        "S = 1": lambda r: 1.0,
        "S = d_w": lambda r: float(r["d_w"]),
        "S = r'Wr": lambda r: r["rwr"],
        "S = the limit": lambda r: float(r["limit"]),
    }
    base_cls = classify(BASE)
    marks = {}
    for name, fn in scales.items():
        m = {i for i, r in enumerate(rows) if rel(r, fn(r)) > 1e-6}
        marks[name] = m
        ne = sum(base_cls[i][0] == "not evaluable" for i in m)
        ev_gap = max((abs(r["d2"] - r["exact"]) / max(abs(r["exact"]), 1e-300)
                      for i, r in enumerate(rows) if i not in m and base_cls[i][0] != "not evaluable"), default=0.0)
        print(f"  {name}: marks {len(m)} (not evaluable under the approved rule {ne}); "
              f"against the 271 of S = 0: in both {len(m & marks[next(iter(scales))])}; "
              f"largest exact relative gap among the unmarked evaluable {ev_gap:.2g}")
    for i in sorted(marks["S = 0 (purely relative, step 3a)"] - marks["S = d_w"]):
        r = rows[i]
        print(f"    marked by S = 0 only: d2 {r['d2']:.3g}, exact {r['exact']:.3g}, |delta d2| {r['dref']:.3g}, limit {r['limit']:.4g}, outcome {base_cls[i][0]}")
    small = [r for r in rows if r["d2"] is not None and abs(r["d2"]) < 1.0]
    print(f"  scores with |d2| < 1: {len(small)}; smallest |d2| {min(abs(r['d2']) for r in rows if r['d2'] is not None):.3g}; "
          f"d2 < 1e-3: {sum(abs(r['d2']) < 1e-3 for r in small)}; negative d2: {sum(r['d2'] < 0 for r in small)}")
    print(f"  r'Wr / max(d2, d_w) at evaluable scores: {pct([r['rwr'] / max(abs(r['d2']), r['d_w']) for r, c in zip(rows, base_cls) if c[0] != 'not evaluable'])}")
    print(f"  r'Wr / max(d2, d_w) at not-evaluable scores: {pct([r['rwr'] / max(abs(r['d2']), r['d_w']) for r, c in zip(rows, base_cls) if c[0] == 'not evaluable'])}")
    chosen = marks["S = d_w"]

    # ---------------------------------------------------------------- (1) tau sensitivity
    print("\n## 1. Sensitivity to a factor 3 around the approved tau (check (iv) with S = d_w)")
    print("| tau | not evaluable | low-power flag | unresolved-direction flag | NE differs vs approved | low-power differs | unresolved-direction differs | N-i passed / partly / wholly / failed | sessions with low-power / unresolved-direction | sessions whose N-i category differs |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    ref = classify(BASE, chosen)
    rby, _, _, _ = sessions_of(ref)
    rcat = {k: category([c[0] for c in v]) for k, v in rby.items()}
    results = {}
    for name in VARIANTS:
        cl = classify(name, chosen)
        by, cat, lp, ud = sessions_of(cl)
        results[name] = cl
        diff = [sum((a[0] == "not evaluable") != (b[0] == "not evaluable") for a, b in zip(cl, ref)),
                sum(a[1] != b[1] for a, b in zip(cl, ref)), sum(a[2] != b[2] for a, b in zip(cl, ref))]
        sd = sum(category([c[0] for c in v]) != rcat[k] for k, v in by.items())
        print(f"| {name} | {sum(c[0] == 'not evaluable' for c in cl)} | {sum(c[1] for c in cl)} | {sum(c[2] for c in cl)} | "
              f"{diff[0]} | {diff[1]} | {diff[2]} | {cat['passed']} / {cat['partly']} / {cat['wholly']} / {cat['failed']} | {lp} / {ud} | {sd} |")
    for name in VARIANTS:
        moves = C.Counter((a[0], b[0]) for a, b in zip(ref, results[name]) if a[0] != b[0])
        if moves:
            print(f"  {name}: outcome moves (approved -> variant) {dict(moves)}")
    fx = lambda name: {rows[i]["member"] for i, (a, b) in enumerate(zip(ref, results[name])) if a[0] != b[0]}
    print(f"  members whose outcome changes under c=1/3 or c=3: {sorted(fx('c=1/3: max(1e-6/3, a/3)') | fx('c=3: max(3e-6, 3a)'))}")

    # ---------------------------------------------------------------- (2) convergence check
    print("\n## 2. The convergence check: a = gap(J_fit, R5), a6 = gap(J_fit, C6), conv = gap(R5, C6) (spectral, relative)")
    F = [f for f in fitrows if f["nscores"]]
    print(f"  frozen fits with withheld scores: {len(F)} (of {len(fitrows)})")
    nc = [f for f in fitrows if f["conv"] > 0.5 * f["a5"]]
    print(f"  conv > a/2 (step 3a's count): {len(nc)} fits {dict(C.Counter(f['member'] for f in nc))}; with withheld scores {sum(f['nscores'] > 0 for f in nc)}")
    print(f"    conv / a there: {pct([f['conv'] / f['a5'] for f in nc])}")
    print(f"    conv there: {pct([f['conv'] for f in nc])}")
    print(f"    a6 / a5 there: {pct([f['a6'] / f['a5'] for f in nc])}")
    print(f"    interior {sum(f['interior'] for f in nc)}, s_rel < 1e-7 {sum(f['s_rel'] < 1e-7 for f in nc)}")
    for lab, thr in (("conv > a", lambda f: f["conv"] > f["a5"]),
                     ("conv > 1e-6", lambda f: f["conv"] > 1e-6),
                     ("conv > tau (= max(1e-6, a))", lambda f: f["conv"] > max(1e-6, f["a5"])),
                     ("conv > tau/2", lambda f: f["conv"] > 0.5 * max(1e-6, f["a5"])),
                     ("conv > max(1e-6, a5, a6)", lambda f: f["conv"] > max(1e-6, f["a5"], f["a6"]))):
        sel = [f for f in fitrows if thr(f)]
        print(f"  {lab}: {len(sel)} fits {dict(C.Counter(f['member'] for f in sel))}, {sum(f['nscores'] for f in sel)} withheld scores, "
              f"in {len({(f['run'], f['seed']) for f in sel if f['nscores']})} sessions; conv there {pct([f['conv'] for f in sel])}")
    bins = (0, 0.1, 0.5, 1, 3, 10, 100, np.inf)
    t1 = [f["conv"] / max(1e-6, f["a5"], f["a6"]) for f in fitrows]
    print("  conv / tau(K-1) over all fits: " + ", ".join(
        f"[{lo:g}, {hi:g}): {sum(lo <= x < hi for x in t1)}" for lo, hi in zip(bins, bins[1:])))
    print(f"  tau K-1 / approved over all fits: {pct([max(1e-6, f['a5'], f['a6']) / max(1e-6, f['a5']) for f in fitrows])}")
    print(f"  tau K-2 / approved over all fits: {pct([max(1e-6, f['a5'] + f['conv']) / max(1e-6, f['a5']) for f in fitrows])}")
    # option K-3: the setting 'not evaluable: Jacobian accuracy not established' when conv > tau of K-1
    for lab, thr in (("K-3 (K-1, plus not converged when conv > tau)", lambda f: f["conv"] > max(1e-6, f["a5"], f["a6"])),
                     ("K-3 at 2 tau (sensitivity, chosen: tau)", lambda f: f["conv"] > 2 * max(1e-6, f["a5"], f["a6"]))):
        bad = {i for i, f in enumerate(fitrows) if thr(f)}
        cl = [("not evaluable", False, False) if r["fit"] in bad and c[0] != "not evaluable" else c
              for r, c in zip(rows, results["K-1: max(1e-6, a5, a6)"])]
        moved = sum(r["fit"] in bad and c[0] != "not evaluable" for r, c in zip(rows, results["K-1: max(1e-6, a5, a6)"]))
        by, cat, lp, ud = sessions_of(cl)
        k1 = results["K-1: max(1e-6, a5, a6)"]
        sel = [(r, c) for r, c in zip(rows, k1) if r["fit"] in bad]
        print(f"  {lab}: of its {len(bad)} fits, s_rel > 10 conv (no singular value near any tau up to 10 conv): "
              f"{sum(fitrows[i]['s_rel'] > 10 * fitrows[i]['conv'] for i in bad)}; conv > 2 tau: {sum(fitrows[i]['conv'] > 2 * max(1e-6, fitrows[i]['a5'], fitrows[i]['a6']) for i in bad)}")
        print(f"  {lab}: its {len(sel)} settings under K-1: {dict(C.Counter(c[0] for r, c in sel))}; "
              f"of the fits, s_rel < 1e-7: {sum(fitrows[i]['s_rel'] < 1e-7 for i in bad)}, interior: {sum(fitrows[i]['interior'] for i in bad)}")
        print(f"  {lab}: settings marked not converged {moved}; N-i {cat['passed']} / {cat['partly']} / {cat['wholly']} / {cat['failed']}")
        sess = {(r["key"]) for r in rows if r["fit"] in bad}
        print(f"  {lab}: fits {len(bad)} {dict(C.Counter(fitrows[i]['member'] for i in sorted(bad)))}; settings {len(sel)} in {len(sess)} sessions; "
              f"sessions with low-power / unresolved-direction flag {lp} / {ud}")

    # ---------------------------------------------------------------- (3) flag 2
    print("\n## 3. Flag 2 'unresolved parameter direction' (n_u >= 1) against rho_g > 0, approved tau")
    ev = [(r, c) for r, c in zip(rows, ref) if r["fit"] is not None and c[0] != "not evaluable"]
    nu = sum(r["q"][BASE][2] >= 1 for r, c in ev)
    rg = sum(r["q"][BASE][0] > 0 for r, c in ev)
    both_ne = sum((r["q"][BASE][2] >= 1) != (r["q"][BASE][0] > 0) for r, c in ev)
    print(f"  evaluable scores with a fit: {len(ev)}; n_u >= 1: {nu}; rho_g > 0: {rg}; differ: {both_ne}")
    allf = [r for r in rows if r["fit"] is not None]
    print(f"  over all scores with a fit: n_u >= 1 {sum(r['q'][BASE][2] >= 1 for r in allf)}, rho_g > 0 {sum(r['q'][BASE][0] > 0 for r in allf)}")
    rg_small = [r["q"][BASE][0] / r["b80"] for r, c in ev if r["q"][BASE][2] >= 1]
    print(f"  rho_g / b where n_u >= 1 at evaluable scores: {pct(rg_small)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
