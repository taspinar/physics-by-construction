"""Independent check of plan 648 section 11.3 (K-3) and 11.5 (check iv, S = d_w).

Own code; definitions taken from the plan text. Q-g (rho_g) written from
the plan's verbal definition; b from the noncentral chi2 power definition.
"""
import collections as C
import gzip
import json
import math
import sys

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import brentq
from scipy.stats import chi2, ncx2

replay = sys.argv[1]
ALPHA = 0.0027
_bcache = {}


def my_b(d_w, m, delta=10.0, power=0.8):
    k = (d_w, m)
    if k not in _bcache:
        lim = chi2.isf(1 - (1 - ALPHA) ** (1 / m), d_w)
        lam = brentq(lambda x: ncx2.sf(lim, d_w, x) - power, 1e-9, 1e4, xtol=1e-13)
        _bcache[k] = (math.sqrt(delta**2 / lam - 1) if delta**2 > lam else float("nan"), lim)
    return _bcache[k]


def norm2(a):
    return np.linalg.svd(a, compute_uv=False)[0]


fits_all = []   # per fit: dict
scores = []     # per score: dict
for s in (json.loads(l) for l in gzip.open(replay, "rt")):
    key = (s["run"], s["seed"])
    base = len(fits_all)
    for f in s["fits"]:
        J = np.array(f["jac"]); R5 = np.array(f["rich5"]); C6 = np.array(f["central6"])
        a5 = norm2(J - R5) / norm2(R5)
        a6 = norm2(J - C6) / norm2(C6)
        conv = norm2(R5 - C6) / norm2(C6)
        U, sv, Vt = np.linalg.svd(J, full_matrices=False)
        fits_all.append(dict(key=key, member=f["member"], a5=a5, a6=a6, conv=conv, sv=sv, V=Vt.T))
    for sc in s["scores"]:
        r = np.array(sc["r"]); se = np.array(sc["se"]); Jw = np.array(sc["j"]); info = np.array(sc["info"])
        # d2 independent: full form r' (diag(se^2) + Jw info^-1 Jw')^-1 r in long double-ish via lstsq
        try:
            Cp = np.linalg.inv(info)
            M = np.diag(se**2) + Jw @ Cp @ Jw.T
            d2_full = float(r @ np.linalg.solve(M, r))
        except np.linalg.LinAlgError:
            d2_full = float("nan")
        # check (iv): Cholesky of inner matrix, one refinement step
        w = 1 / se**2
        bvec = Jw.T @ (w * r)
        A = info + Jw.T @ (w[:, None] * Jw)
        rwr = float(r @ (w * r))
        try:
            L = np.linalg.cholesky(A)
            sol = lambda y: solve_triangular(L.T, solve_triangular(L, y, lower=True), lower=False)
            c = sol(bvec)
            c2 = c + sol(bvec - A @ c)
            d2c = rwr - float(bvec @ c)
            dd = abs(float(bvec @ (c2 - c)))
        except np.linalg.LinAlgError:
            d2c, dd = None, math.inf
        b80, lim = my_b(sc["d_w"], sc["m"])
        scores.append(dict(key=key, fit=None if sc["fit"] is None else base + sc["fit"], d_w=sc["d_w"], m=sc["m"],
                           limit=sc["limit"], mylimit=lim, b=b80, d2c=d2c, dd=dd, d2_full=d2_full,
                           A=(Jw / se[:, None])))

print("scores", len(scores), "fits", len(fits_all), "sessions", len({x["key"] for x in scores}))
print("scores without fit", sum(x["fit"] is None for x in scores), "; b nan", sum(math.isnan(x["b"]) for x in scores))
print("max |limit - mylimit| rel", max(abs(x["limit"] - x["mylimit"]) / x["limit"] for x in scores))
print("limits by (d_w,m):", sorted({(x["d_w"], x["m"], round(x["limit"], 2)) for x in scores}))
for dw in (2, 6, 60):
    print(" limit d_w", dw, [round(chi2.isf(1 - (1 - ALPHA) ** (1 / m), dw), 2) for m in (1, 4, 5, 8, 14)])


def rho_g(x, tau):
    f = fits_all[x["fit"]]
    fl = tau * f["sv"][0]
    unres = f["sv"] < fl
    if not unres.any():
        return 0.0, 0
    return norm2(x["A"] @ f["V"][:, unres]) / fl, int(unres.sum())


def classify(taufn, marked, notconv=frozenset()):
    out = []
    for i, x in enumerate(scores):
        if x["fit"] is not None and x["fit"] in notconv:
            out.append(("NE-conv", 0)); continue
        f = fits_all[x["fit"]] if x["fit"] is not None else None
        if f is not None:
            rg, nu = rho_g(x, taufn(f))
            if rg > x["b"]:
                out.append(("NE", nu)); continue
        else:
            nu = 0
        d2 = x["d2c"]
        if d2 is None or not np.isfinite(d2) or d2 < 0 or i in marked:
            out.append(("NC", nu))
        else:
            out.append(("passed" if d2 <= x["limit"] else "failed", nu))
    return out


def ni(out):
    by = C.defaultdict(list)
    for x, o in zip(scores, out):
        by[x["key"]].append(o[0])
    cat = C.Counter()
    for v in by.values():
        if "failed" in v:
            cat["failed"] += 1
        elif all(o in ("NE", "NC", "NE-conv") for o in v):
            cat["wholly"] += 1
        elif any(o in ("NE", "NC", "NE-conv") for o in v):
            cat["partly"] += 1
        else:
            cat["passed"] += 1
    return f"{cat['passed']} / {cat['partly']} / {cat['wholly']} / {cat['failed']}"


# (b) check (iv), S = d_w and S = 0
marked_dw = {i for i, x in enumerate(scores) if x["dd"] > 1e-6 * max(abs(x["d2c"]) if x["d2c"] is not None else 0, x["d_w"])}
marked_0 = {i for i, x in enumerate(scores) if x["d2c"] is None or x["dd"] > 1e-6 * abs(x["d2c"])}
print("Cholesky failures", sum(x["d2c"] is None for x in scores), "; negative d2c", sum(x["d2c"] is not None and x["d2c"] < 0 for x in scores))
approved = lambda f: max(1e-6, f["a5"])
k1 = lambda f: max(1e-6, f["a5"], f["a6"])
base = classify(approved, marked_dw)
print("approved: NE", sum(o[0] == "NE" for o in base), "NC", sum(o[0] == "NC" for o in base),
      "flag unresolved (evaluable incl NC)", sum(o[0] != "NE" and o[1] >= 1 for o in base),
      "flag unresolved (computable only)", sum(o[0] in ("passed", "failed") and o[1] >= 1 for o in base), "N-i", ni(base))
print("check (iv) S=d_w marks", len(marked_dw), "of them NE", sum(base[i][0] == "NE" for i in marked_dw))
print("check (iv) S=0 marks", len(marked_0), "of them NE", sum(base[i][0] == "NE" for i in marked_0), "; S=0 only", len(marked_0 - marked_dw), "; d_w only", len(marked_dw - marked_0))
# d2 agreement with the independent full form at evaluable computable scores
gaps = [0 if math.isnan(x["d2_full"]) else abs(x["d2c"] - x["d2_full"]) / max(abs(x["d2_full"]), x["d_w"]) for x, o in zip(scores, base) if o[0] in ("passed", "failed")]
print("evaluable computable: max |d2_chol - d2_full| / max(|d2|, d_w)", max(gaps))
print("verdict differences chol vs full at evaluable:", sum((x["d2c"] <= x["limit"]) != (x["d2_full"] <= x["limit"]) for x, o in zip(scores, base) if o[0] in ("passed", "failed")))

# (a) K-3
nc = {i for i, f in enumerate(fits_all) if f["conv"] > k1(f)}
nc2 = {i for i, f in enumerate(fits_all) if f["conv"] > 2 * k1(f)}
aff = [x for x in scores if x["fit"] in nc]
print("K-3 fits", len(nc), dict(C.Counter(fits_all[i]["member"] for i in nc)), "settings", len(aff), "sessions", len({x["key"] for x in aff}))
print("K-3 at 2 tau fits", len(nc2))
kk1 = classify(k1, marked_dw)
print("K-1: NE", sum(o[0] == "NE" for o in kk1), "N-i", ni(kk1), "; K-3 settings under K-1", dict(C.Counter(kk1[i][0] for i, x in enumerate(scores) if x["fit"] in nc)))
k3 = classify(k1, marked_dw, nc)
print("K-3: N-i", ni(k3))
# check 11.2 base claims of a(J) median and 'a < 1e-6 at most fits'
a5s = np.array([f["a5"] for f in fits_all])
print("a5 median", np.median(a5s), "fraction a5 < 1e-6", np.mean(a5s < 1e-6))
s_rel = {i: fits_all[i]["sv"][-1] / fits_all[i]["sv"][0] for i in nc}
print("K-3 fits with s_rel <= 10 conv", sum(s_rel[i] <= 10 * fits_all[i]["conv"] for i in nc), "; s_rel < 1e-7", sum(s_rel[i] < 1e-7 for i in nc),
      "; both", sum(s_rel[i] < 1e-7 and s_rel[i] <= 10 * fits_all[i]["conv"] for i in nc))
for i in sorted(marked_0 - marked_dw):
    x = scores[i]
    print("S=0 only:", x["key"], "d2c %.3g dd %.3g ratio %.3g" % (x["d2c"], x["dd"], x["dd"] / abs(x["d2c"])), base[i][0])
V = {"c=1/3": lambda f: max(1e-6/3, f["a5"]/3), "c=3": lambda f: max(3e-6, 3*f["a5"]), "L/3": lambda f: max(1e-6/3, f["a5"]),
     "3L": lambda f: max(3e-6, f["a5"]), "a/3": lambda f: max(1e-6, f["a5"]/3), "3a": lambda f: max(1e-6, 3*f["a5"]), "K-1": k1,
     "K-2": lambda f: max(1e-6, f["a5"] + f["conv"])}
for n, fn in V.items():
    o = classify(fn, marked_dw)
    by = C.defaultdict(list); byb = C.defaultdict(list)
    for x, a, b0 in zip(scores, o, base):
        by[x["key"]].append(a[0]); byb[x["key"]].append(b0[0])
    def cat(v):
        if "failed" in v: return "f"
        h = sum(t in ("NE", "NC") for t in v)
        return "w" if h == len(v) else ("p" if h else "ok")
    print(n, "NE", sum(a[0] == "NE" for a in o), "flagU", sum(a[0] != "NE" and a[1] >= 1 for a in o),
          "NEdiff", sum((a[0] == "NE") != (b0[0] == "NE") for a, b0 in zip(o, base)), "N-i", ni(o),
          "sess changed", sum(cat(by[k]) != cat(byb[k]) for k in by),
          "moves", dict(C.Counter((b0[0], a[0]) for a, b0 in zip(o, base) if a[0] != b0[0])))
