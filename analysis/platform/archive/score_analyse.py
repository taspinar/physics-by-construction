import gzip, json, sys, math
from collections import Counter, defaultdict
rows=[json.loads(l) for l in gzip.open(sys.argv[1],"rt")]
N=0; C=Counter(); byrun=defaultdict(Counter); sess=Counter(); sessrun=defaultdict(Counter)
smin_fit=[]; smin_c=[]; gaps=defaultdict(list); ex=[]
def rel(a,b):
    if a is None or b is None: return float("inf")
    return abs(a-b)/max(abs(a),abs(b),1e-300)
for r in rows:
    i=0; changed={}; unreliable=False; weak_any=False
    for f in r["frozen"]:
        sc=r["scores"][i:i+f["n_scores"]]; i+=f["n_scores"]
        passes=defaultdict(lambda: True)
        for s in sc:
            N+=1
            if "sv_central_jacobian" not in s: C["no jacobian kept"]+=1; continue
            sv=s["sv_central_jacobian"]; sf=s["sv_fit_jacobian"]
            rc=sv[-1]/sv[0]; rf=sf[-1]/sf[0]
            weak = rc<1e-7
            C[f"member {s['member']}"]+=1
            if weak: C[f"weak {s['member']}"]+=1; weak_any=True
            band = "s_rel>=1e-4" if rc>=1e-4 else "1e-7..1e-4" if rc>=1e-7 else "1e-10..1e-7" if rc>=1e-10 else "1e-13..1e-10" if rc>=1e-13 else "<1e-13"
            C["central "+band]+=1
            bandf = "s_rel>=1e-4" if rf>=1e-4 else "1e-7..1e-4" if rf>=1e-7 else "1e-10..1e-7" if rf>=1e-10 else "1e-13..1e-10" if rf>=1e-13 else "<1e-13"
            C["fitjac "+bandf]+=1
            if any(s["active"]): C["a parameter at a bound"]+=1
            if weak and any(s["active"]): C["weak and at a bound"]+=1
            e=s["d2_exact_from_jacobian"]; ei=s["d2_exact_from_information"]; ec=s["d2_exact_from_central"]
            lim=s["limit"]
            if e is None: C["exact None"]+=1; continue
            key = "weak" if weak else "regular"
            gaps[key+" code vs exact"].append(rel(s["d2_registered_code"],e))
            gaps[key+" inv vs exact"].append(rel(s["d2_direct_inv"],e) if s["d2_direct_inv"] is not None else float("inf"))
            gaps[key+" pinv vs exact"].append(rel(s["d2_direct_pinv"],e))
            gaps[key+" exact(info) vs exact(J)"].append(rel(ei,e) if ei is not None else float("inf"))
            gaps[key+" exact(central J) vs exact(J)"].append(rel(ec,e) if ec is not None else float("inf"))
            gaps[key+" svd vs exact"].append(rel(s["d2_svd"],e))
            for name,val in (("code",s["d2_registered_code"]),("inv",s["d2_direct_inv"]),("pinv",s["d2_direct_pinv"]),("svd",s["d2_svd"]),("svd_trunc",s["d2_svd_trunc_1e-07"]),("exact_central",ec)):
                if val is None: continue
                if (val<=lim)!=(e<=lim): C[f"{key}: {name} pass/fail differs from exact"]+=1
                if name=="inv" and val<0: C[f"{key}: direct inv negative"]+=1
            if (ec is not None) and ((ec<=lim)!=(e<=lim)): pass
            # influence of weak directions
            ratio=max(math.sqrt(max(v,0)/m) for v,m in zip(s["pred_var_exact_jac"],s["se2"]))
            if weak:
                infl=max(d["per_unit"]*min(d["box_extent"],1e3) for d in s["directions"] if d["s_rel"]<1e-7)
                C["weak: direction moves prediction >=1 SE within box" if infl>=1 else "weak: direction moves prediction <1 SE within box"]+=1
                C["weak: prediction SD > 10 x measurement SE" if ratio>10 else "weak: prediction SD <= 10 x SE"]+=1
                rr=max(abs(x) for x in s["r_over_se"])
                if ratio>10:
                    C["weak&uninformative: exact pass" if e<=lim else "weak&uninformative: exact fail"]+=1
                    C["weak&uninformative: code pass" if s["passed"] else "weak&uninformative: code fail"]+=1
                    if rr>6: C["weak&uninformative: |r|/SE > 6 (measurement far from prediction)"]+=1
                    if rr>6 and e<=lim: C["weak&uninformative: |r|/SE > 6 yet exact formula passes"]+=1
                    unreliable=True
                byrun[r["key"]+" "+r["strategy"]]["weak scores"]+=1
            else:
                if ratio>10: C["regular: prediction SD > 10 x SE"]+=1
            if (s["passed"])!=(e<=lim):
                byrun[r["key"]+" "+r["strategy"]]["score flips code vs exact"]+=1
            passes["code"]&=s["passed"]; passes["exact"]&=(e<=lim); passes["inv"]&=(s["d2_direct_inv"] is not None and s["d2_direct_inv"]<=lim)
            passes["pinv"]&=(s["d2_direct_pinv"] is not None and s["d2_direct_pinv"]<=lim)
        for k in ("code","exact","inv","pinv"):
            changed.setdefault(k,True); changed[k]&=passes[k] if sc else False
    if not r["frozen"]: continue
    sess["sessions with frozen candidates"]+=1
    run=r["key"]+" "+r["strategy"]
    if weak_any: sess["sessions with a weak-direction score"]+=1; sessrun[run]["weak"]+=1
    if unreliable: sess["sessions with an uninformative score"]+=1; sessrun[run]["uninformative"]+=1
    for k in ("exact","inv","pinv"):
        if changed[k]!=changed["code"]:
            sess[f"session withheld_passed: code vs {k} differs"]+=1; sessrun[run][f"vs {k}"]+=1
            if k=="exact": sess[f"  code {changed['code']} -> exact {changed[k]}"]+=1
    sessrun[run]["n"]+=1
    if changed["code"]!=r["summary"]["withheld_passed"]: sess["BUG mismatch with summary"]+=1
print("sessions",len(rows),"scores",N)
for k in sorted(C): print(f"  {k}: {C[k]}")
print("gaps (median, 90%, max) relative to the exact registered formula:")
for k,v in sorted(gaps.items()):
    v=sorted(v); print(f"  {k}: n={len(v)} median {v[len(v)//2]:.2g} p90 {v[int(len(v)*.9)]:.2g} max {v[-1]:.2g}")
for k in sorted(sess): print(f"  {k}: {sess[k]}")
print("per run (sessions): weak / uninformative / withheld differs vs exact / vs inv / vs pinv / n")
for k,v in sessrun.items():
    if v["weak"] or v["vs exact"]: print(f"  {k}: {v['weak']} / {v['uninformative']} / {v['vs exact']} / {v['vs inv']} / {v['vs pinv']} / {v['n']}")
