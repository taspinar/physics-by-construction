# Review round 1 (M2, MIN2): Q-c evaluable wide predictions; b per setting type (replay.pkl, cmp.pkl, rows2.pkl)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, collections as C, numpy as np, math
from scipy.stats import ncx2, chi2
from scipy.optimize import brentq
rows=pickle.load(open("replay.pkl","rb")); cmp=pickle.load(open("cmp.pkl","rb"))
def rho_u(s,tau=1e-7):
    _,sv,vt=np.linalg.svd(s["jfit"],full_matrices=False); keep=sv<tau*sv[0]
    if not keep.any(): return 0.0
    A=(s["j"]/s["se"][:,None])@vt[keep].T/sv[keep]; return math.sqrt(max(np.linalg.eigvalsh(A@A.T).max(),0))
for s,d in zip(rows,cmp): d["ru"]=rho_u(s); d["rmax"]=float(np.max(np.abs(s["r"]/s["se"]))); d["ep"]=d["ex"]<=d["limit"]
for b in (2.4,10):
    ev=[d for d in cmp if d["ru"]<=b and d["rho"]>b]
    print(f"replay Q-c b={b}: evaluable with total rho>b {len(ev)}, exact pass {sum(d['ep'] for d in ev)}, pass with rmax>6 {sum(d['ep'] and d['rmax']>6 for d in ev)}, of them weak {sum(d['srel']<1e-7 for d in ev)}, runs {dict(C.Counter(d['sess'][0] for d in ev))}")
rows2=pickle.load(open("rows2.pkl","rb"))
print("limits (limit, d_w): count", sorted(C.Counter((round(r["limit"],3),len(r["r_over_se"])) for r in rows2).items()))
def bfor(L,d,delta=10,power=0.5):
    f=lambda rho: ncx2.sf(L,d,delta**2/(1+rho**2))-power
    return brentq(f,0,1e3) if f(0)>0 else float('nan')
for L,d in sorted({(r["limit"],len(r["r_over_se"])) for r in rows2}):
    m=round(math.log(chi2.sf(L,d)) and math.log(1-0.05)/math.log(1-chi2.sf(L,d)),2)
    print(f"d_w={d} limit={L:.3f} alpha_setting={chi2.sf(L,d):.2e} (m if alpha=0.05: {m}); b for delta*=10,power .5: {bfor(L,d):.3f}; delta*=6 power .5: {bfor(L,d,6):.3f}; delta*=10 power .8: {bfor(L,d,10,.8):.3f}")
for d in (2,8,60):
  for m in (4,8,16):
    L=chi2.ppf((1-0.05)**(1/m),d); print(f"hypothetical d_w={d} m={m} limit {L:.2f}: b(10,.5)={bfor(L,d):.3f}")
