# Step 1: first pass over rows.pkl (weak by the fit's Jacobian); writes rows2.pkl, overwritten by a2.py
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, math, collections as C
rows=pickle.load(open("rows.pkl","rb"))
def srel(r,key="sv_fit_jacobian"):
    s=r.get(key); return s[-1]/s[0] if s else None
def rho(r): return max(math.sqrt(p/s) for p,s in zip(r["pred_var_exact_info"],r["se2"]))
def freq(r): return r["label"].split(" at")[0]
for r in rows:
    r["srel"]=srel(r); r["srel_c"]=srel(r,"sv_central_jacobian"); r["rho"]=rho(r)
    r["exact_pass"]=r["d2_exact_from_information"]<=r["limit"]
    r["code_pass"]=r["passed"]
    r["atbound"]=any(r.get("active") or [])
    ds=r.get("directions",[])
    r["box_infl_weak"]=max([d["per_unit"]*d["box_extent"] for d in ds if d["s_rel"]<1e-7] or [0])
    r["box_infl_all"]=max([d["per_unit"]*d["box_extent"] for d in ds[1:]] or [0])
    r["rmax"]=max(abs(x) for x in r["r_over_se"])
weak=[r for r in rows if r["srel"] is not None and r["srel"]<1e-7]
print("n",len(rows),"weak",len(weak),"members",C.Counter(r["member"] for r in weak))
print("srel range weak",min(r["srel"] for r in weak),max(r["srel"] for r in weak))
print("nonweak min srel",min(r["srel"] for r in rows if r["srel"] and r["srel"]>=1e-7))
print("srel None",sum(r["srel"] is None for r in rows))
reg=[r for r in rows if r not in weak]
print("max rel diff code vs exact regular", max(abs(r["d2_registered_code"]-r["d2_exact_from_information"])/max(abs(r["d2_exact_from_information"]),1e-300) for r in reg))
print("flips regular", sum(r["code_pass"]!=r["exact_pass"] for r in reg))
print("flips weak", C.Counter((r["code_pass"],r["exact_pass"]) for r in weak if r["code_pass"]!=r["exact_pass"]))
# rho distribution
for b in (1,2,3,5,10,30,100,1e3,1e4):
    print("rho>",b, "all",sum(r["rho"]>b for r in rows),"weak",sum(r["rho"]>b for r in weak),"regular",sum(r["rho"]>b for r in reg))
print("rho max regular",max(r["rho"] for r in reg))
print("by freq rho>10",C.Counter(freq(r) for r in rows if r["rho"]>10))
print("by freq weak",C.Counter(freq(r) for r in weak))
pickle.dump(rows,open("rows2.pkl","wb"))
