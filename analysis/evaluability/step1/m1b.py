# Review round 2 (M1): unresolved subspaces and the floor rule Q-g. Usage: python m1b.py WORK ARCHIVE/mac/score.jsonl.gz
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
"""M1 of review-02, part 2: direction agreement and a resolution-floor rule (read-only)."""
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
nunres = C.Counter(); cosmin = 1.0; res = []
TAU = 1e-7
for key, lst in byS.items():
    for (s, d), a in zip(lst, arch[key]):
        jw = s["j"] / s["se"][:, None]
        _, sf, vtf = np.linalg.svd(s["jfit"], full_matrices=False)
        sc = np.array(a["sv_central_jacobian"]); vtc = np.array([x["v"] for x in a["directions"]])
        kf = sf < TAU * sf[0]; kc = sc < TAU * sc[0]
        if not kf.any(): continue
        nunres[(int(kf.sum()), int(kc.sum()))] += 1
        # principal angle between the unresolved subspaces
        cs = np.linalg.svd(vtf[kf] @ vtc[kc].T, compute_uv=False)
        cosmin = min(cosmin, cs.min())
        def floor(sv, vt, k):  # rho_u with every unresolved singular value set to the resolution tau*s_max
            M = jw @ vt[k].T / (TAU * sv[0]); return math.sqrt(max(np.linalg.eigvalsh(M @ M.T).max(), 0))
        res.append((floor(sf, vtf, kf), floor(sc, vtc, kc), d["ex"] <= d["limit"], (d["code"] <= d["limit"]) != (d["ex"] <= d["limit"])))
print("unresolved dims (fit, central)", dict(nunres), "smallest cosine of principal angles", f"{cosmin:.12f}")
for b in (1, 2.4, 10):
    f = sum(x[0] > b for x in res); c = sum(x[1] > b for x in res); ch = sum((x[0] > b) != (x[1] > b) for x in res)
    print(f"floor rule b={b}: NE fit {f}, central {c}, change class {ch}")
r = sorted(x[0] / x[1] for x in res); print("floor fit/central ratio min/max", f"{r[0]:.6f} {r[-1]:.6f}")
fl = [x for x in res if x[3]]
print("flips", len(fl), "min floor fit/central", f"{min(x[0] for x in fl):.3g} {min(x[1] for x in fl):.3g}", "; floor NE at 2.4 exact pass", sum(x[2] for x in res if x[0] > 2.4))
