# Review round 1 (S1): Q-c computed on the replay (replay.pkl, cmp.pkl)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, collections as C, numpy as np, math
rows=pickle.load(open("replay.pkl","rb")); cmp=pickle.load(open("cmp.pkl","rb"))
assert len(rows)==len(cmp)
print("jfit None",sum(s["jfit"] is None for s in rows), "jfit vs info max rel", max(np.max(np.abs(s["jfit"].T@s["jfit"]-s["info"]))/np.max(np.abs(s["info"])) for s in rows if s["jfit"] is not None))
def rho_u(s,tau):
    _,sv,vt=np.linalg.svd(s["jfit"],full_matrices=False)
    keep=sv<tau*sv[0]
    if not keep.any(): return 0.0
    A=(s["j"]/s["se"][:,None])@vt[keep].T/sv[keep]
    return math.sqrt(max(np.linalg.eigvalsh(A@A.T).max(),0))
for s,d in zip(rows,cmp): 
    d["ru7"]=rho_u(s,1e-7); d["ru5"]=rho_u(s,1e-5); d["ru4"]=rho_u(s,1e-4); d["ab"]=any(s["active"])
W=[d for d in cmp if d["srel"]<1e-7]; R=[d for d in cmp if d["srel"]>=1e-7]
print("n",len(cmp),"weak(fit J)",len(W),"regular",len(R))
rat=sorted(d["rho"]/d["ru7"] for d in W if d["ru7"]>0)
print("weak: total rho / unresolved rho (tau 1e-7) quantiles",[f"{rat[int(p*(len(rat)-1))]:.4g}" for p in (0,.1,.5,.9,1)])
for b in (1,2.4,3,10,100):
    qc=[d for d in cmp if d["ru7"]>b]; st=[d for d in cmp if d["srel"]<1e-7 and d["rho"]>b]; ra=[d for d in cmp if d["rho"]>b]
    both=len([d for d in qc if d in st])
    print(f"b={b}: Q-c (unresolved share, tau 1e-7) {len(qc)} [sess {len({d['sess'] for d in qc})}]; stand-in weak&rho>b {len(st)}; overlap {both}; rho>b any {len(ra)}; Q-c tau1e-5 {sum(d['ru5']>b for d in cmp)}; tau1e-4 {sum(d['ru4']>b for d in cmp)}; flips (code vs exact) left evaluable under Q-c {sum((d['code']<=d['limit'])!=(d['ex']<=d['limit']) for d in cmp if d['ru7']<=b)}")
print("regular rho>10 in replay",sum(d["rho"]>10 for d in R), C.Counter(d["sess"][0] for d in R if d["rho"]>10))
print("runs",C.Counter(d["sess"][0] for d in cmp))
# flips' ru7
fl=[d for d in cmp if (d['code']<=d['limit'])!=(d['ex']<=d['limit'])]
print("flips",len(fl),"min ru7",min(d["ru7"] for d in fl))
