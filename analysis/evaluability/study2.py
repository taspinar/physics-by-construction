"""Supplementary tables of step 3a (Issue 648): the reference of the per-fit
tau, the reliability indicator of C-1, the unresolved singular values below
the floor, and the proposed rule with the chosen tau reference and flag.

    python analysis/evaluability/study2.py REPLAY.jsonl.gz C1.csv.gz > OUT.txt

Reads the replay and c1.py's output; numbers of part 1 illustrate only.
"""

import collections as C
import csv
import gzip
import math
import sys

import numpy as np

from bounds import bound
from common import lam_max, sessions

REFS = ("rich3", "rich4", "rich5", "central6")


def spec(a):
    return float(np.linalg.norm(a, 2))


def floor_quantities(jac, jw, tau):
    _, s, vt = np.linalg.svd(jac, full_matrices=False)
    unres = s < tau * s[0]
    a = jw @ vt.T
    rho_g = lam_max(a[:, unres] / (tau * s[0]))
    rho_f = lam_max(a / np.where(unres, tau * s[0], s))
    below = [float(x / (tau * s[0])) for x in s[unres]]
    return rho_g, rho_f, int(unres.sum()), below


def pct(v, ps=(0, 10, 50, 90, 99, 100)):
    v = np.array(v)
    return " ".join(f"p{p}={np.percentile(v, p):.2g}" for p in ps) + f" n={len(v)}" if len(v) else "n=0"


def main() -> int:
    replay, c1path = sys.argv[1], sys.argv[2]
    print("# Supplementary tables of step 3a (Issue 648); part 1 numbers illustrate only")
    fitrows, scorerows = [], []
    for s in sessions(replay):
        taus = []
        for f in s["fits"]:
            J = {k: np.array(f[k if k != "fit" else "jac"], float) for k in ("fit", *REFS)}
            t = {r: spec(J["fit"] - J[r]) / spec(J[r]) for r in REFS}
            conv = spec(J["rich5"] - J["central6"]) / spec(J["central6"])
            sv = np.linalg.svd(J["fit"], compute_uv=False)
            weak = sv[-1] / sv[0] < 1e-7
            fitrows.append(dict(member=f["member"], weak=weak, bound="1" in "".join(map(str, f["active"])), conv=conv, **{f"t_{r}": v for r, v in t.items()}))
            taus.append((J["fit"], t, conv, f["member"]))
        for sc in s["scores"]:
            jw = np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]
            jfit, t, conv, member = taus[sc["fit"]]
            b80 = bound(sc["d_w"], sc["m"], 10.0, 0.8)
            row = dict(run=s["run"], seed=s["seed"], label=sc["label"], member=member, b80=b80, conv=conv,
                       limit=sc["limit"])
            for r in REFS:
                row[r] = floor_quantities(jfit, jw, t[r])
            r_ = np.array(sc["r"], float); w_ = 1.0 / np.array(sc["se"], float) ** 2
            j_ = np.array(sc["j"], float); b_ = j_.T @ (w_ * r_)
            inner_ = np.array(sc["info"], float) + j_.T @ (w_[:, None] * j_)
            c_ = np.linalg.solve(inner_, b_)
            c2_ = c_ + np.linalg.solve(inner_, b_ - inner_ @ c_)
            d2_ = float(r_ @ (w_ * r_) - b_ @ c_)
            row["refine"] = abs(float(b_ @ (c2_ - c_))) / max(abs(d2_), 1e-300)
            row["fixed1e-6"] = floor_quantities(jfit, jw, 1e-6)
            row["fixed1e-7"] = floor_quantities(jfit, jw, 1e-7)
            # tau with the chosen reference and a factor 3 of margin
            row["rich5x3"] = floor_quantities(jfit, jw, 3.0 * t["rich5"])
            scorerows.append(row)

    print("\n## The accuracy of the fit's Jacobian against each reference (spectral, relative), F4 fits")
    for grp in ((True, True), (True, False), (False, True), (False, False)):
        G = [r for r in fitrows if r["member"] == "F4" and (r["weak"], r["bound"]) == grp]
        name = f"F4, {'weak' if grp[0] else 'regular'}, {'at a bound' if grp[1] else 'interior'}"
        print(f"\n{name} (n {len(G)}):")
        for r in REFS:
            print(f"  gap(fit, {r}): {pct([x[f't_{r}'] for x in G])}")
        print(f"  convergence of the reference, gap(rich5, central6): {pct([x['conv'] for x in G])}")
    O = [r for r in fitrows if r["member"] != "F4"]
    print(f"\nother members (n {len(O)}): gap(fit, rich5) {pct([x['t_rich5'] for x in O])}; conv {pct([x['conv'] for x in O])}")
    A = fitrows
    print(f"\nall fits: gap(fit, rich5) {pct([x['t_rich5'] for x in A])}")
    print(f"fits whose reference is not converged (gap(rich5, central6) > 0.5 gap(fit, rich5)): {sum(x['conv'] > 0.5 * x['t_rich5'] for x in A)} ({dict(C.Counter(x['member'] for x in A if x['conv'] > 0.5 * x['t_rich5']))})")

    print("\n## Q-g, the low-power flag, and flag-2 candidates with tau from each reference (the fit's Jacobian classified; b = b(10 SE, 0.8))")
    keys = (*REFS, "rich5x3", "fixed1e-6", "fixed1e-7")
    print("| tau from | NE (Q-g) | low-power flag | A(0.01) | A(0.001) | any unresolved |")
    print("|---|---|---|---|---|---|")
    cls = {}
    for k in keys:
        ne = [r[k][0] > r["b80"] for r in scorerows]
        f1 = [(not n) and r[k][1] > r["b80"] for n, r in zip(ne, scorerows)]
        a2 = [(not n) and r[k][0] > 0.01 * r["b80"] for n, r in zip(ne, scorerows)]
        a3 = [(not n) and r[k][0] > 0.001 * r["b80"] for n, r in zip(ne, scorerows)]
        d = [(not n) and r[k][2] > 0 for n, r in zip(ne, scorerows)]
        cls[k] = (ne, f1, a2, a3, d)
        print(f"| {k} | {sum(ne)} | {sum(f1)} | {sum(a2)} | {sum(a3)} | {sum(d)} |")
    print("\nscores whose class or flag differs between two tau references:")
    names = ("NE", "low power", "A(0.01)", "A(0.001)", "any unresolved")
    for a, b in (("rich5", "central6"), ("rich5", "rich4"), ("rich5", "rich3"), ("rich4", "central6"), ("rich5", "rich5x3"), ("fixed1e-6", "fixed1e-7")):
        print(f"  {a} vs {b}: " + ", ".join(f"{n} {sum(x != y for x, y in zip(cls[a][i], cls[b][i]))}" for i, n in enumerate(names)))

    print("\n## Q-g and the low-power flag classifying each of the six Jacobian estimates, fixed tau against per-fit tau")
    ests = ("fit", "rich3", "rich4", "rich5", "central6", "backward8")
    res = {}
    for s in sessions(replay):
        Js = [{e: np.array(f[e if e != "fit" else "jac"], float) for e in ests} for f in s["fits"]]
        for sc in s["scores"]:
            jw = np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]
            J = Js[sc["fit"]]
            b80 = bound(sc["d_w"], sc["m"], 10.0, 0.8)
            for e in ests:
                ref = J["central6"] if e == "rich5" else J["rich5"]
                for tag, tau in (("1e-6", 1e-6), ("1e-5", 1e-5), ("own", spec(J[e] - ref) / spec(ref)), ("max", max(1e-6, spec(J[e] - ref) / spec(ref)))):
                    g, fl, _, _ = floor_quantities(J[e], jw, tau)
                    res.setdefault((e, tag), []).append((g > b80, g <= b80 < fl))
    print("| tau | " + " | ".join(f"NE {e}" for e in ests) + " | NE differs: any two / fit vs backward8 / rich5 vs central6 | low-power flag differs: any two |")
    print("|---|" + "---|" * len(ests) + "---|---|")
    for tag in ("1e-6", "1e-5", "own", "max"):
        n = len(res[("fit", tag)])
        anyne = sum(len({res[(e, tag)][i][0] for e in ests}) > 1 for i in range(n))
        fb = sum(res[("fit", tag)][i][0] != res[("backward8", tag)][i][0] for i in range(n))
        rc = sum(res[("rich5", tag)][i][0] != res[("central6", tag)][i][0] for i in range(n))
        anyf = sum(len({res[(e, tag)][i][1] for e in ests}) > 1 for i in range(n))
        print(f"| {tag} | " + " | ".join(str(sum(x[0] for x in res[(e, tag)])) for e in ests) + f" | {anyne} / {fb} / {rc} | {anyf} |")

    print("\n## How far below the floor the unresolved singular values lie (tau from rich5): s / (tau s_max)")
    below = [x for r in scorerows for x in r["rich5"][3]]
    print(f"  per unresolved direction and score: {pct(below)}")
    ratio = [r["rich5"][0] / r["b80"] for r, n in zip(scorerows, cls["rich5"][0]) if not n and r["rich5"][2] > 0]
    print(f"  rho_g / b at evaluable scores with an unresolved direction: {pct(ratio)}")

    print("\n## The reliability indicator of C-1 (eps cond(inner) r'Wr / d2) against the exact reference")
    with gzip.open(c1path, "rt") as h:
        c1 = list(csv.DictReader(h))
    assert len(c1) == len(scorerows)
    for thr in (1e0, 1e3, 1e6, 1e9):
        over = [(c, r) for c, r in zip(c1, scorerows) if float(c["indicator"]) >= thr]
        under = [c for c in c1 if float(c["indicator"]) < thr]
        gap = max(abs(float(c["d2_c1_lu"]) - float(c["d2_exact"])) / max(abs(float(c["d2_exact"])), 1e-300) for c in under)
        ne_over = sum(r["rich5"][0] > r["b80"] for c, r in over)
        print(f"  indicator >= {thr:g}: {len(over)} scores, of them not evaluable under Q-g (tau rich5) {ne_over}; largest C-1 gap below it {gap:.2g}")
    print("  the refinement check |b'(c_refined - c)| / d2 (one step of iterative refinement), against the C-1 gap:")
    for thr in (1e-12, 1e-9, 1e-6, 1e-3):
        over = [(c, r) for c, r in zip(c1, scorerows) if r["refine"] >= thr]
        under = [c for c, r in zip(c1, scorerows) if r["refine"] < thr]
        gap = max(abs(float(c["d2_c1_lu"]) - float(c["d2_exact"])) / max(abs(float(c["d2_exact"])), 1e-300) for c in under)
        print(f"    check >= {thr:g}: {len(over)} scores, of them not evaluable under Q-g (tau rich5) {sum(r['rich5'][0] > r['b80'] for c, r in over)}; largest C-1 gap below it {gap:.2g}")
    lc = [abs(float(c["d2_c1_lu"]) - float(c["d2_c1_chol"])) / max(abs(float(c["d2_c1_lu"])), 1e-300) for c in c1]
    for thr in (1e-9, 1e-6):
        over = [(c, r) for c, r, x in zip(c1, scorerows, lc) if x >= thr]
        under = [c for c, x in zip(c1, lc) if x < thr]
        gap = max(abs(float(c["d2_c1_lu"]) - float(c["d2_exact"])) / max(abs(float(c["d2_exact"])), 1e-300) for c in under)
        print(f"    LU and Cholesky differ by >= {thr:g}: {len(over)} scores, of them not evaluable {sum(r['rich5'][0] > r['b80'] for c, r in over)}; largest C-1 gap below it {gap:.2g}")
    neg = [c for c in c1 if c["problem_lu"]]
    for c in neg:
        print(f"  problem: {c['run']} seed {c['seed']} {c['label']}: lu {c['d2_c1_lu']} chol {c['d2_c1_chol']} exact {c['d2_exact']} rho {float(c['rho_total']):.3g} indicator {float(c['indicator']):.3g}")
    big = [(c, r) for c, r in zip(c1, scorerows)
           if abs(float(c["d2_c1_lu"]) - float(c["d2_exact"])) > 1e-6 * abs(float(c["d2_exact"]))]
    print(f"  scores with a C-1 gap > 1e-6: {len(big)}; not evaluable under Q-g (tau rich5): {sum(r['rich5'][0] > r['b80'] for c, r in big)}; smallest rho_g/b {min(r['rich5'][0] / r['b80'] for c, r in big):.3g}")

    print("\n## A physical anchor for delta*: the shift of the withheld prediction, in measurement SEs, from a 1 % change of one fitted parameter")
    print("(the fitted coordinates are logarithms, so 0.01 J_w[:, k] / SE is a 1 % change of parameter k; largest over k and the observables; frozen fits of the true-family member)")
    anchor = C.defaultdict(list)
    from common import kind_of
    for s in sessions(replay):
        for sc in s["scores"]:
            f = s["fits"][sc["fit"]]
            jw = np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]
            anchor[(kind_of(sc["label"]), f["member"])].append(float(np.max(np.abs(0.01 * jw))))
    for (k, mem), v in sorted(anchor.items()):
        if len(v) >= 40:
            print(f"  {k}, {mem}: {pct(v, (10, 50, 90))}")

    print("\n## The proposed rule on part 1 (illustration only): the fit's Jacobian, the fitted coordinates, tau = gap(fit, rich5), b = b(10 SE, 0.8), flag 2 = D (any unresolved direction); C-1 for the evaluable settings")
    by = C.defaultdict(list)
    for c, r, ne, f1, f2 in zip(c1, scorerows, cls["rich5"][0], cls["rich5"][1], cls["rich5"][4]):
        by[(r["run"], r["seed"])].append((c, r, ne, f1, f2))
    print(f"scores: not evaluable {sum(cls['rich5'][0])}, low-power flag {sum(cls['rich5'][1])}, flag 2 {sum(cls['rich5'][4])}, both flags {sum(a and b for a, b in zip(cls['rich5'][1], cls['rich5'][4]))}")
    print(f"not evaluable by member: {dict(C.Counter(r['member'] for r, n in zip(scorerows, cls['rich5'][0]) if n))}")
    cats, flags, per_run = C.Counter(), C.Counter(), C.defaultdict(C.Counter)
    for (run, seed), L in by.items():
        ev = [(c, f1, f2) for c, r, ne, f1, f2 in L if not ne]
        fail = any(float(c["d2_c1_lu"]) > float(c["limit"]) for c, _, _ in ev)
        nne = len(L) - len(ev)
        cat = "failed" if fail else "passed" if nne == 0 else "partly not evaluable" if ev else "wholly not evaluable"
        cats[cat] += 1
        per_run[run][cat] += 1
        per_run[run]["registered passed"] += all(float(c["d2_registered"]) <= float(c["limit"]) for c, *_ in L)
        flags[f"{cat}, with a low-power flag"] += any(f1 for _, f1, _ in ev)
        flags[f"{cat}, with an unresolved-width flag"] += any(f2 for _, _, f2 in ev)
    print(f"sessions {sum(cats.values())}: {dict(cats)}")
    for k, v in sorted(flags.items()):
        print(f"  {k}: {v}")
    print("runs with a not-evaluable category:")
    for run, c in per_run.items():
        if c["partly not evaluable"] or c["wholly not evaluable"]:
            print(f"  {run}: {dict(c)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
