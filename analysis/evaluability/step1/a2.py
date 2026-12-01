# Step 1: rows.pkl -> rows2.pkl (weak by the central Jacobian, rho, box influence); facts B(a)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, math, collections as C
rows=pickle.load(open("rows.pkl","rb"))
def sr(s): return s[-1]/s[0]
def freq(r): return r["label"].split(" at")[0]
for r in rows:
    r["srel_f"]=sr(r["sv_fit_jacobian"]); r["srel_c"]=sr(r["sv_central_jacobian"])
    r["rho"]=max(math.sqrt(max(p,0)/s) for p,s in zip(r["pred_var_exact_jac"],r["se2"]))
    r["rho_info"]=max(math.sqrt(max(p,0)/s) for p,s in zip(r["pred_var_exact_info"],r["se2"]))
    e=r["d2_exact_from_jacobian"]; r["ex"]=e; r["exact_pass"]=e<=r["limit"]
    r["atbound"]=any(r["active"])
    ds=r["directions"]
    r["infl_weak"]=max([d["per_unit"]*min(d["box_extent"],1e3) for d in ds if d["s_rel"]<1e-7] or [0])
    r["infl_any"]=max([d["per_unit"]*min(d["box_extent"],1e3) for d in ds[1:]] or [0])
    r["rmax"]=max(abs(x) for x in r["r_over_se"])
    r["weak"]=r["srel_c"]<1e-7
W=[r for r in rows if r["weak"]]; R=[r for r in rows if not r["weak"]]
print("weak",len(W),C.Counter(r["member"] for r in W),"sessions",len({r["sess"] for r in W}))
print("rho>10 weak",sum(r["rho"]>10 for r in W),"regular",sum(r["rho"]>10 for r in R))
reg10=[r for r in R if r["rho"]>10]
print("regular rho>10 by member",C.Counter(r["member"] for r in reg10))
print("regular rho>10 by run",C.Counter(r["sess"][1] for r in reg10))
print("regular rho>10 by label",C.Counter(freq(r) for r in reg10))
print("regular rho>10 exact pass",C.Counter(r["exact_pass"] for r in reg10),"code pass",C.Counter(r["passed"] for r in reg10), "rmax>6",sum(r["rmax"]>6 for r in reg10))
print("regular rho>10 srel_c range",min(r["srel_c"] for r in reg10),max(r["srel_c"] for r in reg10))
print("regular rho quantiles",sorted(r["rho"] for r in reg10)[::max(1,len(reg10)//10)])
pickle.dump(rows,open("rows2.pkl","wb"))
