# Step 1: rows2.pkl: limits, power table of B(a), rho against the box-limited shift
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, collections as C
from scipy.stats import ncx2, chi2
rows=pickle.load(open("rows2.pkl","rb"))
print("limits",C.Counter((round(r["limit"],4),len(r["r_over_se"])) for r in rows))
L=max(r["limit"] for r in rows if len(r["r_over_se"])==2)
print("alpha per setting", chi2.sf(L,2))
print("power of a 2-dof setting (limit %.3f) to a shift of delta SE in one observable, prediction SD rho SE on it"%L)
print("rho  " + "  ".join(f"d={d}" for d in (3,6,10,20)))
for rho in (0,0.5,1,2,3,5,10,30,100):
    print(rho, "  ".join(f"{ncx2.sf(L,2,d*d/(1+rho*rho)):.3f}" for d in (3,6,10,20)))
# weak & rho>10 : ratio linear rho vs box influence
W=[r for r in rows if r["weak"] and r["rho"]>10]
import math
q=sorted(r["rho"]/max(r["infl_weak"],1e-300) for r in W)
print("weak rho>10: rho / box-limited shift quantiles",[f"{x:.2g}" for x in q[::70]], f"{q[-1]:.2g}")
print("weak rho>10 infl_weak<1:",sum(r["infl_weak"]<1 for r in W))
