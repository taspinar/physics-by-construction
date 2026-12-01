# Step 1: rows2.pkl: session counts of section D under the illustrated rules
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, collections as C
rows=pickle.load(open("rows2.pkl","rb"))
crit={"A: weak & rho>10":lambda r:r["weak"] and r["rho"]>10,
      "B: weak & rho>1":lambda r:r["weak"] and r["rho"]>1,
      "C: rho>10 (any)":lambda r:r["rho"]>10,
      "D: weak":lambda r:r["weak"]}
sess=C.defaultdict(list)
for r in rows: sess[r["sess"]].append(r)
for name,f in crit.items():
    per=C.defaultdict(C.Counter); tot=C.Counter()
    for k,sc in sess.items():
        run=k[1]+" "+k[2]
        ev=[s for s in sc if not f(s)]
        ne=len(sc)-len(ev)
        if any(not s["exact_pass"] for s in ev): cat="failed"
        elif ne==0: cat="passed"
        elif ev: cat="passed on evaluable, some n.e."
        else: cat="no evaluable setting"
        per[run][cat]+=1; tot[cat]+=1
        per[run]["code passed"]+=all(s["passed"] for s in sc)
    print("==",name,dict(tot))
    for run,c in per.items():
        if c["passed"]+c["code passed"]!=2*c["code passed"] or c["passed on evaluable, some n.e."] or c["no evaluable setting"]:
            print(f"  {run}: registered passed {c['code passed']}; passed {c['passed']}, passed-on-evaluable {c['passed on evaluable, some n.e.']}, failed {c['failed']}, none evaluable {c['no evaluable setting']}")
