# Review round 2 (M1): Q-g at several tau and the low-power flag. Usage: python m1c.py WORK ARCHIVE/mac/score.jsonl.gz
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
"""M1 of review-02, part 3: the resolution-floor rule at several tau, and the low-power flag (read-only)."""
import gzip, json, math, pickle, sys, collections as C
import numpy as np
OLD = sys.argv[1]; ARCH = sys.argv[2]
rows = pickle.load(open(f"{OLD}/replay.pkl", "rb")); cmp = pickle.load(open(f"{OLD}/cmp.pkl", "rb"))
want = {"control C2e S3", "control C3 k=0.00136233 S3", "comparison (b) 0.5 T S1"}
arch = {}
with gzip.open(ARCH, "rt") as h:
    for line in h:
        s = json.loads(line); nm = f"{s['kind']} {s['key']} {s['strategy']}"
        if nm in want: arch[(nm, s["seed"])] = s["scores"]
byS = C.defaultdict(list)
for s, d in zip(rows, cmp): byS[s["sess"]].append((s, d))
def lam(M): return math.sqrt(max(np.linalg.eigvalsh(M @ M.T).max(), 0.0)) if M.shape[1] else 0.0
res = []
for key, lst in byS.items():
    for (s, d), a in zip(lst, arch[key]):
        jw = s["j"] / s["se"][:, None]
        _, sf, vtf = np.linalg.svd(s["jfit"], full_matrices=False)
        sc = np.array(a["sv_central_jacobian"]); vtc = np.array([x["v"] for x in a["directions"]])
        r = dict(ex=d["ex"] <= d["limit"], gap=a["jac_fd_gap"])
        for tag, tau in (("7", 1e-7), ("5", 1e-5), ("gap", None)):
            t = a["jac_fd_gap"] if tau is None else tau
            for est, sv, vt in (("f", sf, vtf), ("c", sc, vtc)):
                k = sv < t * sv[0]
                r[f"fl{tag}{est}"] = lam(jw @ vt[k].T / (t * sv[0]))
                sv2 = np.where(k, t * sv[0], sv)  # floor the unresolved singular values; keep the resolved ones
                r[f"tot{tag}{est}"] = lam(jw @ vt.T / sv2)
        res.append(r)
for tag in ("7", "5", "gap"):
    for b in (1, 2.4, 10):
        f = sum(x[f"fl{tag}f"] > b for x in res); c = sum(x[f"fl{tag}c"] > b for x in res)
        ch = sum((x[f"fl{tag}f"] > b) != (x[f"fl{tag}c"] > b) for x in res)
        ev = [x for x in res if x[f"fl{tag}f"] <= b and x[f"fl{tag}c"] <= b]
        fg = sum((x[f"tot{tag}f"] > b) != (x[f"tot{tag}c"] > b) for x in ev); nfg = sum(x[f"tot{tag}f"] > b for x in ev)
        print(f"tau {tag} b={b}: floor NE fit {f} central {c} change {ch}; among evaluable, low-power flag (floored total rho > b) fit {nfg}, flag changes {fg}")
