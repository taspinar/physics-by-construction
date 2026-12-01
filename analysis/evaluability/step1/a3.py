# Step 1: rows2.pkl: flips, rules, input sensitivity (facts A2, A3, tables of B(e) part 1)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, math, collections as C
rows=pickle.load(open("rows2.pkl","rb"))
def freq(r): return r["label"].split(" at")[0]
def rel(a,b): return abs(a-b)/max(abs(a),abs(b),1e-300)
flip=[r for r in rows if r["passed"]!=r["exact_pass"]]
print("flip scores",len(flip),C.Counter((r["passed"],r["exact_pass"]) for r in flip),"sessions",len({r["sess"] for r in flip}),C.Counter(freq(r) for r in flip))
print("flip rho quantiles",[round(x,1) for x in sorted(r["rho"] for r in flip)[::25]], "min",min(r["rho"] for r in flip))
print("flip weak",sum(r["weak"] for r in flip),"atbound",sum(r["atbound"] for r in flip),"infl_weak>=1",sum(r["infl_weak"]>=1 for r in flip))
crit={
 "cond s_rel(central)<1e-7": lambda r:r["weak"],
 "cond s_rel(fit J)<1e-7": lambda r:r["srel_f"]<1e-7,
 "param at bound": lambda r:r["atbound"],
 "weak dir moves pred >=1 SE in box": lambda r:r["infl_weak"]>=1,
}
for b in (1,2,3,10,30,100): crit[f"rho>{b}"]=(lambda b: lambda r:r["rho"]>b)(b)
crit["weak & rho>10"]=lambda r:r["weak"] and r["rho"]>10
crit["weak & rho>1"]=lambda r:r["weak"] and r["rho"]>1
for b in (1,3,10):
  crit[f"weak & infl>= {b}"]=(lambda b: lambda r:r["weak"] and r["infl_weak"]>=b)(b)
print()
for name,f in crit.items():
    ne=[r for r in rows if f(r)]; ev=[r for r in rows if not f(r)]
    fl_ev=[r for r in ev if r["passed"]!=r["exact_pass"]]
    mx=max(rel(r["d2_registered_code"],r["ex"]) for r in ev)
    print(f"{name}: not evaluable {len(ne)} scores, {len({r['sess'] for r in ne})} sessions; members {dict(C.Counter(r['member'] for r in ne))}; flips left among evaluable {len(fl_ev)}; max rel code-exact among evaluable {mx:.2g}; exact pass among NE {sum(r['exact_pass'] for r in ne)}; code pass among NE {sum(r['passed'] for r in ne)}")
W=[r for r in rows if r["weak"]]
print()
print("weak: rho<=1",sum(r["rho"]<=1 for r in W),"rho 1-10",sum(1<r["rho"]<=10 for r in W),">10",sum(r["rho"]>10 for r in W))
print("weak by label rho>10",C.Counter(freq(r) for r in W if r["rho"]>10))
print("weak by label rho<=1",C.Counter(freq(r) for r in W if r["rho"]<=1))
print("weak at bound",sum(r["atbound"] for r in W),"regular at bound",sum(r["atbound"] for r in rows if not r["weak"]))
# input sensitivity
for a,b in (("ex","d2_exact_from_information"),("ex","d2_exact_from_central")):
    for grp,G in (("weak",W),("weak rho>10",[r for r in W if r["rho"]>10]),("weak rho<=10",[r for r in W if r["rho"]<=10]),("regular",[r for r in rows if not r["weak"]])):
        g=sorted(rel(r[a],r[b]) for r in G if r[b] is not None)
        pf=sum((r[a]<=r["limit"])!=(r[b]<=r["limit"]) for r in G if r[b] is not None)
        print(f"{a} vs {b} [{grp}] n={len(g)} median {g[len(g)//2]:.2g} p90 {g[int(.9*len(g))]:.2g} max {g[-1]:.2g} passflips {pf}")
ratio=sorted(r["srel_f"]/r["srel_c"] for r in W)
print("weak srel fit/central ratio quantiles",[f"{x:.2g}" for x in ratio[::300]],f"{ratio[-1]:.2g}")
print("weak jac_fd_gap quantiles",[f"{x:.2g}" for x in sorted(r["jac_fd_gap"] for r in W)[::300]])
print("regular jac_fd_gap quantiles",[f"{x:.2g}" for x in sorted(r["jac_fd_gap"] for r in rows if not r["weak"])[::1500]])
