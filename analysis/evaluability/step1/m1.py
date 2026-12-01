# Review round 2 (M1): Q-c and Q-f with the fit's and the central Jacobian. Usage: python m1.py WORK ARCHIVE/mac/score.jsonl.gz
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
"""M1 of review-02: Q-c classification with the fit's and the central Jacobian (read-only)."""
import gzip, json, math, pickle, sys, collections as C
import numpy as np
from pbc.products.discovery_lab import family
OLD = sys.argv[1]  # step-1 scratchpad (replay.pkl, cmp.pkl)
ARCH = sys.argv[2]  # archived mac/score.jsonl.gz
rows = pickle.load(open(f"{OLD}/replay.pkl", "rb")); cmp = pickle.load(open(f"{OLD}/cmp.pkl", "rb"))
NAMES = {("control", "C2e", "S3"): "control C2e S3", ("control", "C3 k=0.00136233", "S3"): "control C3 k=0.00136233 S3",
         ("comparison", "(b) 0.5 T", "S1"): "comparison (b) 0.5 T S1"}
arch = C.defaultdict(list)
with gzip.open(ARCH, "rt") as h:
    for line in h:
        s = json.loads(line)
        nm = f"{s['kind']} {s['key']} {s['strategy']}"
        if nm in NAMES.values():
            arch[(nm, s["seed"])] = s["scores"]
byS = C.defaultdict(list)
for s, d in zip(rows, cmp): byS[s["sess"]].append((s, d))
missing = [k for k in byS if k not in arch]
print("sessions replay", len(byS), "matched", len(byS) - len(missing), "missing", missing[:3])
pu_gap = 0.0; out = []
for key, lst in byS.items():
    A = arch[key]; assert len(A) == len(lst), (key, len(A), len(lst))
    for (s, d), a in zip(lst, A):
        assert a["label"] == s["label"] and abs(a["d2_registered_code"] - s["d2"]) <= 1e-12 * max(1, abs(s["d2"]))
        jw = s["j"] / s["se"][:, None]
        # fit Jacobian
        _, sf, vtf = np.linalg.svd(s["jfit"], full_matrices=False)
        # central Jacobian, from the archive's singular values and vectors
        sc = np.array(a["sv_central_jacobian"]); vtc = np.array([x["v"] for x in a["directions"]])
        for x, v in zip(a["directions"], vtc):
            pu_gap = max(pu_gap, abs(np.linalg.norm(jw @ v) - x["per_unit"]) / max(x["per_unit"], 1e-300))
        mem = family.member(a["member"]); low, high = (np.asarray(z, float) for z in mem.box); u = np.array(a["u"])
        def rho_u(sv, vt, tau):
            k = sv < tau * sv[0]
            if not k.any(): return 0.0
            M = jw @ vt[k].T / sv[k]; return math.sqrt(max(np.linalg.eigvalsh(M @ M.T).max(), 0.0))
        def box(sv, vt, tau):  # box-limited influence of the unresolved directions (Q-f), largest over them
            best = 0.0
            for i in np.nonzero(sv < tau * sv[0])[0]:
                v = vt[i]
                with np.errstate(divide="ignore", invalid="ignore"):
                    up = np.where(v > 0, (high - u) / v, np.where(v < 0, (low - u) / v, np.inf))
                    dn = np.where(v > 0, (u - low) / v, np.where(v < 0, (u - high) / v, np.inf))
                ext = min(float(np.min(up) + np.min(dn)), 1e3)
                best = max(best, float(np.linalg.norm(jw @ v)) * ext)
            return best
        r = dict(sess=key, label=s["label"], member=a["member"], ex=d["ex"], limit=d["limit"], code=d["code"],
                 srel_f=sf[-1] / sf[0], srel_c=sc[-1] / sc[0], smin_ratio=(sf[-1] / sf[0]) / (sc[-1] / sc[0]))
        for tau in (1e-7, 1e-5):
            r[f"ruf{tau:.0e}"] = rho_u(sf, vtf, tau); r[f"ruc{tau:.0e}"] = rho_u(sc, vtc, tau)
            r[f"bxf{tau:.0e}"] = box(sf, vtf, tau); r[f"bxc{tau:.0e}"] = box(sc, vtc, tau)
        out.append(r)
print("scores", len(out), "per_unit recomputed vs archive, max rel", f"{pu_gap:.1e}")
pickle.dump(out, open("m1.pkl", "wb"))
def report(tag, f, c, bounds):
    print(f"\n{tag}")
    for b in bounds:
        nf = [x for x in out if x[f] > b]; nc = [x for x in out if x[c] > b]
        f_only = [x for x in out if x[f] > b and not x[c] > b]; c_only = [x for x in out if x[c] > b and not x[f] > b]
        both = [x for x in out if x[f] > b and x[c] > b]
        ch = f_only + c_only
        exp = sum(x["ex"] <= x["limit"] for x in ch)
        sess_f = {x["sess"] for x in nf}; sess_c = {x["sess"] for x in nc}
        print(f" b={b}: NE fit {len(nf)} ({len(sess_f)} sess), NE central {len(nc)} ({len(sess_c)} sess), both {len(both)}, change class {len(ch)} (fit-only {len(f_only)}, central-only {len(c_only)}; of them exact pass {exp}); sessions whose set of NE settings differs {len({x['sess'] for x in ch})}")
for tau in ("1e-07", "1e-05"):
    report(f"Q-c rho_u, tau {tau}", f"ruf{tau}", f"ruc{tau}", (1, 2.4, 10, 100))
    report(f"Q-f box-limited influence of the unresolved directions, tau {tau}", f"bxf{tau}", f"bxc{tau}", (1, 2.4, 10))
# ratio of rho_u
rat = sorted(x["ruf1e-07"] / x["ruc1e-07"] for x in out if x["ruf1e-07"] > 0 and x["ruc1e-07"] > 0)
q = lambda L, p: L[int(p * (len(L) - 1))]
print("\nrho_u fit/central (both unresolved at 1e-7): n", len(rat), "quantiles 0,.1,.5,.9,1:", [f"{q(rat,p):.3g}" for p in (0, .1, .5, .9, 1)])
lr = sorted(abs(math.log10(v)) for v in rat); print(" |log10 ratio| median", f"{q(lr,.5):.2f}", "p90", f"{q(lr,.9):.2f}", "max", f"{lr[-1]:.2f}")
print("unresolved at 1e-7 by fit only", sum(x["srel_f"] < 1e-7 <= x["srel_c"] for x in out), "by central only", sum(x["srel_c"] < 1e-7 <= x["srel_f"] for x in out), "both", sum(x["srel_c"] < 1e-7 and x["srel_f"] < 1e-7 for x in out))
for b in (1, 2.4, 10):
    near = [x for x in out if x["ruf1e-07"] > 0 and b / 81 < x["ruf1e-07"] < b * 81]
    print(f" b={b}: scores with fit rho_u within a factor 81 of b: {len(near)}")
fl = [x for x in out if (x["code"] <= x["limit"]) != (x["ex"] <= x["limit"])]
print("flips", len(fl), "min rho_u fit", f"{min(x['ruf1e-07'] for x in fl):.2g}", "min rho_u central", f"{min(x['ruc1e-07'] for x in fl):.2g}", "min box fit", f"{min(x['bxf1e-07'] for x in fl):.3g}", "min box central", f"{min(x['bxc1e-07'] for x in fl):.3g}")
