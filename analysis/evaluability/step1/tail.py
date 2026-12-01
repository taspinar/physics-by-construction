# Review round 1 (MIN1): rows2.pkl: the tail of the Jacobian gap by bound (fact A3)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, collections as C, numpy as np
rows=pickle.load(open("rows2.pkl","rb"))
def q(v,ps=(10,50,75,90,99,100)):
    v=np.array(v); return " ".join(f"p{p}={np.percentile(v,p):.2g}" for p in ps)+f" n={len(v)}"
W=[r for r in rows if r["weak"]]
print("weak all", q([r["jac_fd_gap"] for r in W]))
for ab in (True,False):
    G=[r for r in W if r["atbound"]==ab]
    print("weak atbound",ab, q([r["jac_fd_gap"] for r in G]))
R=[r for r in rows if not r["weak"] and r.get("jac_fd_gap") is not None]
for ab in (True,False):
    G=[r for r in R if r["atbound"]==ab]
    if G: print("regular atbound",ab, q([r["jac_fd_gap"] for r in G]))
big=[r for r in W if r["jac_fd_gap"]>1e-4]
print("weak gap>1e-4:",len(big),"atbound",sum(r["atbound"] for r in big), "members",C.Counter(r["member"] for r in big))
print(" of them rho>10",sum(r["rho"]>10 for r in big),"flips",sum(r["passed"]!=r["exact_pass"] for r in big))
fl=[r for r in rows if r["passed"]!=r["exact_pass"]]
print("flips gap", q([r["jac_fd_gap"] for r in fl]))
# weak by fit J vs central among gap>1e-4 and <=1e-4
for name,G in (("gap<=1e-4",[r for r in W if r["jac_fd_gap"]<=1e-4]),("gap>1e-4",big)):
    rat=[max(r["srel_f"]/r["srel_c"],r["srel_c"]/r["srel_f"]) for r in G]
    print(name,"srel ratio",q(rat),"weak by fit J too",sum(r["srel_f"]<1e-7 for r in G))
# which active param in big
print("active patterns big",C.Counter(tuple(r["active"]) for r in big).most_common(5))
print("active patterns small-gap weak",C.Counter(tuple(r["active"]) for r in W if r["jac_fd_gap"]<=1e-4).most_common(5))
# sizes for norm bounds
print("Jacobian shapes",C.Counter(tuple(np.shape(r["sv_fit_jacobian"])) for r in W))
print("n readings",C.Counter(r.get("n") for r in W).most_common(3), [k for k in rows[0].keys()][:60])
