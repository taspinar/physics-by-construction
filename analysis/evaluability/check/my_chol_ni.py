import collections as C, csv, gzip, json, sys
import numpy as np, scipy.linalg as sl
D = sys.argv[1]
sess = [json.loads(l) for l in gzip.open(f"{D}/mac/replay.jsonl.gz", "rt")]
cmp_ = list(csv.DictReader(gzip.open(f"{D}/mac/compact.csv.gz", "rt")))
c1 = list(csv.DictReader(gzip.open(f"{D}/mac/c1.csv.gz", "rt")))
recs = [sc for s in sess for sc in s["scores"]]
nc = set(); flips = 0
for i, sc in enumerate(recs):
    r = np.array(sc["r"]); w = 1 / np.array(sc["se"]) ** 2; j = np.array(sc["j"])
    b = j.T @ (w * r); inner = np.array(sc["info"]) + j.T @ (w[:, None] * j)
    f = sl.cho_factor(inner, lower=True); c = sl.cho_solve(f, b); c2 = c + sl.cho_solve(f, b - inner @ c)
    d2 = float(r @ (w * r) - b @ c)
    if abs(float(b @ (c2 - c))) / max(abs(d2), 1e-300) >= 1e-9 and cmp_[i]["outcome"] != "not evaluable":
        nc.add(i)
    if cmp_[i]["outcome"] != "not evaluable":
        flips += (d2 <= sc["limit"]) != (float(c1[i]["d2_exact"]) <= sc["limit"])
by = C.defaultdict(list)
for i, r in enumerate(cmp_): by[(r["run"], r["seed"])].append(i)
def cat(L):
    ev = [i for i in L if cmp_[i]["outcome"] != "not evaluable" and i not in nc]
    if any(cmp_[i]["outcome"] == "failed" for i in ev): return "failed"
    return "passed" if len(ev) == len(L) else ("partly" if ev else "wholly")
print("Cholesky (iv) at 1e-9: evaluable marked", len(nc), dict(C.Counter(cat(L) for L in by.values())), "Cholesky pass/fail flips vs exact at evaluable:", flips)
