"""Extra checks of plan numbers that the archive's outputs do not print."""
import collections as C, csv, gzip, json, sys
import numpy as np

D = sys.argv[1]  # archive dir
spec = lambda a: float(np.linalg.norm(a, 2))
sess = [json.loads(l) for l in gzip.open(f"{D}/mac/replay.jsonl.gz", "rt")]
c1 = list(csv.DictReader(gzip.open(f"{D}/mac/c1.csv.gz", "rt")))
cmp_ = list(csv.DictReader(gzip.open(f"{D}/mac/compact.csv.gz", "rt")))
cls = list(csv.DictReader(gzip.open(f"{D}/mac/classify/classify.csv.gz", "rt")))

# 1. a(J) > 1e-6 by member; F4 k; m per kind
aj, mem, ks = [], [], C.Counter()
mk = C.Counter()
for s in sess:
    for f in s["fits"]:
        J, R = np.array(f["jac"]), np.array(f["rich5"])
        aj.append(spec(J - R) / spec(R)); mem.append(f["member"]); ks[(f["member"], len(f["u"]))] += 1
    for sc in s["scores"]:
        lab = sc["label"]
        mk[(lab.split()[0], s["key"] if s["key"] == "C1" else "", sc["d_w"], sc["m"])] += 1
aj = np.array(aj)
print("a(J)>1e-6:", int((aj > 1e-6).sum()), dict(C.Counter(m for m, a in zip(mem, aj) if a > 1e-6)))
print("a(J) median, p90:", np.median(aj), np.percentile(aj, 90))
print("members, k:", dict(ks))
print("(type, C1?, d_w, m):", dict(mk))

# 2. max-tau Q-g across the five estimates without rich3
ests5 = ("fit", "rich4", "rich5", "central6", "backward8")
# recompute like study2 'max'
res = C.defaultdict(list)
for s in sess:
    Js = [{e: np.array(f[e if e != "fit" else "jac"], float) for e in ("fit", "rich3") + ests5[1:]} for f in s["fits"]]
    for sc, row in zip(s["scores"], [None] * len(s["scores"])):
        jw = np.array(sc["j"]) / np.array(sc["se"])[:, None]
        J = Js[sc["fit"]]
        from bounds import bound
        b80 = bound(sc["d_w"], sc["m"], 10.0, 0.8)
        for e in ests5:
            ref = J["central6"] if e == "rich5" else J["rich5"]
            tau = max(1e-6, spec(J[e] - ref) / spec(ref))
            _, sv, vt = np.linalg.svd(J[e], full_matrices=False)
            un = sv < tau * sv[0]
            a = (jw @ vt.T)[:, un] / (tau * sv[0])
            g = np.sqrt(max(np.linalg.eigvalsh(a @ a.T).max(), 0)) if un.any() else 0.0
            res[e].append(g > b80)
n = len(res["fit"])
print("max tau, NE per estimate (5):", {e: sum(res[e]) for e in ests5},
      "differs among five:", sum(len({res[e][i] for e in ests5}) > 1 for i in range(n)))

# 3. C-1 reliability under the PROPOSED tau (compact outcome)
assert len(c1) == len(cmp_) == len(cls)
recs = [(s, sc) for s in sess for sc in s["scores"]]
ref_ = []
for (s, sc) in recs:
    r = np.array(sc["r"]); w = 1 / np.array(sc["se"]) ** 2; j = np.array(sc["j"])
    b = j.T @ (w * r); inner = np.array(sc["info"]) + j.T @ (w[:, None] * j)
    c = np.linalg.solve(inner, b); c2 = c + np.linalg.solve(inner, b - inner @ c)
    d2 = float(r @ (w * r) - b @ c)
    ref_.append(abs(float(b @ (c2 - c))) / max(abs(d2), 1e-300))
gap = [abs(float(c["d2_c1_lu"]) - float(c["d2_exact"])) / max(abs(float(c["d2_exact"])), 1e-300) for c in c1]
ne = [r["outcome"] == "not evaluable" for r in cmp_]
rg_b = [float(r["rho_g"]) / float(r["b80"]) for r in cmp_]
big = [i for i, g in enumerate(gap) if g > 1e-6]
print("gap>1e-6:", len(big), "NE under proposed tau:", sum(ne[i] for i in big), "min rho_g/b:", min(rg_b[i] for i in big))
for thr in (1e-9, 1e-6):
    mk_ = [i for i, x in enumerate(ref_) if x >= thr]
    ev = [i for i in mk_ if not ne[i]]
    print(f"refine>={thr}: marked {len(mk_)}, NE {len(mk_) - len(ev)}, evaluable {len(ev)}, max exact gap among marked-evaluable {max([gap[i] for i in ev], default=0):.2g}, max gap among unmarked {max(g for g, x in zip(gap, ref_) if x < thr):.2g}")
    if thr == 1e-9:
        ev9 = ev
ind = [float(c["indicator"]) for c in c1]
for thr in (1.0, 1e6):
    mk_ = [i for i, x in enumerate(ind) if x >= thr]
    print(f"cond bound>={thr:g}: marked {len(mk_)}, NE {sum(ne[i] for i in mk_)}, max gap among marked {max(gap[i] for i in mk_):.2g}, max gap among unmarked {max(g for g, x in zip(gap, ind) if x < thr):.2g}")
lc = [abs(float(c["d2_c1_lu"]) - float(c["d2_c1_chol"])) / max(abs(float(c["d2_c1_lu"])), 1e-300) for c in c1]
mk_ = [i for i, x in enumerate(lc) if x >= 1e-6]
print("LU vs chol >=1e-6:", len(mk_), "NE", sum(ne[i] for i in mk_))
# Cholesky-based refinement check (the proposal says Cholesky)
import scipy.linalg as sl
refc = []
for (s, sc) in recs:
    r = np.array(sc["r"]); w = 1 / np.array(sc["se"]) ** 2; j = np.array(sc["j"])
    b = j.T @ (w * r); inner = np.array(sc["info"]) + j.T @ (w[:, None] * j)
    fct = sl.cho_factor(inner, lower=True); c = sl.cho_solve(fct, b); c2 = c + sl.cho_solve(fct, b - inner @ c)
    d2 = float(r @ (w * r) - b @ c)
    refc.append(abs(float(b @ (c2 - c))) / max(abs(d2), 1e-300))
for thr in (1e-9, 1e-6):
    m2 = [i for i, x in enumerate(refc) if x >= thr]
    ev = [i for i in m2 if not ne[i]]
    print(f"Cholesky refine>={thr}: marked {len(m2)}, NE {len(m2)-len(ev)}, evaluable {len(ev)}, max gap marked-evaluable {max([gap[i] for i in ev], default=0):.2g}, max gap unmarked {max(g for g, x in zip(gap, refc) if x < thr):.2g}")

# 4. effect of (iv) at 1e-9 (LU refine) on N-i
by = C.defaultdict(list)
for i, r in enumerate(cmp_):
    by[(r["run"], r["seed"])].append(i)
def cat(L, nc=set()):
    ev = [i for i in L if cmp_[i]["outcome"] != "not evaluable" and i not in nc]
    if any(cmp_[i]["outcome"] == "failed" for i in ev):
        return "failed"
    if len(ev) == len(L):
        return "passed"
    return "partly" if ev else "wholly"
base = C.Counter(cat(L) for L in by.values())
withnc = C.Counter(cat(L, set(ev9)) for L in by.values())
print("N-i proposed:", dict(base), "with (iv) at 1e-9 as not computable:", dict(withnc))
print("outcomes of the evaluable marked:", C.Counter(cmp_[i]["outcome"] for i in ev9), "runs:", C.Counter(cmp_[i]["run"] for i in ev9))

# 5. registered passed sessions
print("registered passed sessions (withheld_passed, of those with scores):", sum(s["withheld_passed"] for s in sess if s["scores"]), "all-d2<=limit:", sum(all(sc["passed"] for sc in s["scores"]) for s in sess if s["scores"]))

# 6. info vs J'J
dev = []
for s in sess:
    for sc in s["scores"][:1]:
        f = s["fits"][sc["fit"]]; J = np.array(f["jac"]); I = np.array(sc["info"])
        dev.append(np.max(np.abs(J.T @ J - I)) / np.max(np.abs(I)))
print("info vs J'J relative max gap:", np.percentile(dev, [50, 100]))

# 7. flag D: n_u>0 vs rho_g>0 at evaluable
d_n = sum(1 for r in cmp_ if r["outcome"] != "not evaluable" and r["n_u"] not in ("", None) and int(r["n_u"]) > 0)
d_g = sum(1 for r in cmp_ if r["outcome"] != "not evaluable" and r["rho_g"] not in ("", None) and float(r["rho_g"]) > 0)
print("flag D as n_u>0:", d_n, "as rho_g>0:", d_g)
