# Step 1: replay.pkl -> cmp.pkl: exact rational reference and alternatives (fact A1)
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import pickle, math, collections as C
from fractions import Fraction as F
import numpy as np
rows=pickle.load(open("replay.pkl","rb"))
def fm(a): return [[F(float(v)) for v in row] for row in np.atleast_2d(a)]
def T(a): return [list(c) for c in zip(*a)]
def mm(a,b): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def solve(a,b):
    n=len(a); m=[r[:]+s[:] for r,s in zip(a,b)]
    for i in range(n):
        p=max(range(i,n),key=lambda q:abs(m[q][i]));
        if m[p][i]==0: raise ZeroDivisionError
        m[i],m[p]=m[p],m[i]; inv=1/m[i][i]; m[i]=[v*inv for v in m[i]]
        for q in range(n):
            if q!=i and m[q][i]!=0:
                f=m[q][i]; m[q]=[x-f*y for x,y in zip(m[q],m[i])]
    return [r[n:] for r in m]
def exact(info_f, j, se, r):
    jf=fm(j); cjt=solve(info_f,T(jf)); sp=mm(jf,cjt)
    spf=np.array([[float(v) for v in row] for row in sp])
    for i,s in enumerate(se): sp[i][i]+=F(float(s))**2
    rf=[[F(float(v))] for v in r]; x=solve(sp,rf)
    return float(sum(a[0]*b[0] for a,b in zip(rf,x))), spf
def code(r,j,info,se):
    w=1/se**2; b=j.T@(w*r); inner=info+j.T@(w[:,None]*j)
    c,*_=np.linalg.lstsq(inner,b,rcond=None); return float(r@(w*r)-b@c)
def wood_solve(r,j,info,se):
    w=1/se**2; b=j.T@(w*r); inner=info+j.T@(w[:,None]*j)
    return float(r@(w*r)-b@np.linalg.solve(inner,b))
def direct(r,j,info,se):
  try:
    cjt=np.linalg.solve(info,j.T); S=j@cjt+np.diag(se**2); return float(r@np.linalg.solve(S,r))
  except np.linalg.LinAlgError: return None
def svdJ(r,j,jfit,se):
    _,s,vt=np.linalg.svd(jfit,full_matrices=False); A=(j/se[:,None])@vt.T/s
    rt=r/se; S=np.eye(len(r))+A@A.T; return float(rt@np.linalg.solve(S,rt))
out=[]
for k,s in enumerate(rows):
    r,j,info,se=s["r"],s["j"],s["info"],s["se"]
    ex,sp=exact(fm(info),j,se,r)
    exJ=None
    if s["jfit"] is not None:
        jf=fm(s["jfit"]); exJ,_=exact(mm(T(jf),jf),j,se,r)
    Ms=np.diag(1/se); lam=np.linalg.eigvalsh(Ms@sp@Ms); rho=math.sqrt(max(lam.max(),0))
    rho_diag=max(math.sqrt(max(sp[i,i],0))/se[i] for i in range(len(se)))
    sv=np.linalg.svd(s["jfit"],compute_uv=False) if s["jfit"] is not None else None
    d=dict(sess=s["sess"],label=s["label"],member=s["member"],limit=s["limit"],ex=ex,exJ=exJ,rho=rho,rho_diag=rho_diag,
           srel=(sv[-1]/sv[0]) if sv is not None else None, code=code(r,j,info,se), reg=s["d2"],
           wood_solve=wood_solve(r,j,info,se), direct=direct(r,j,info,se),
           svdJ=svdJ(r,j,s["jfit"],se) if s["jfit"] is not None else None)
    out.append(d)
pickle.dump(out,open("cmp.pkl","wb"))
def rel(a,b): return abs(a-b)/max(abs(a),abs(b),1e-300)
print("n",len(out),"members",C.Counter(d["member"] for d in out))
print("replay equals registered code d2 (max rel)",max(rel(d["code"],d["reg"]) for d in out))
groups={"regular (s_rel>=1e-7)":lambda d:d["srel"] is not None and d["srel"]>=1e-7,
        "weak rho<=1":lambda d:d["srel"] is not None and d["srel"]<1e-7 and d["rho"]<=1,
        "weak 1<rho<=10":lambda d:d["srel"] is not None and d["srel"]<1e-7 and 1<d["rho"]<=10,
        "weak 10<rho<=1e3":lambda d:d["srel"] is not None and d["srel"]<1e-7 and 10<d["rho"]<=1e3,
        "weak rho>1e3":lambda d:d["srel"] is not None and d["srel"]<1e-7 and d["rho"]>1e3,
        "regular rho>10":lambda d:d["srel"] is not None and d["srel"]>=1e-7 and d["rho"]>10}
for g,f in groups.items():
    G=[d for d in out if f(d)]
    if not G: print(g,"none"); continue
    line=[f"{g}: n={len(G)}"]
    for m in ("code","wood_solve","direct","svdJ","exJ"):
        v=[rel(d[m],d["ex"]) for d in G if d[m] is not None]
        flips=sum((d[m]<=d["limit"])!=(d["ex"]<=d["limit"]) for d in G if d[m] is not None)
        neg=sum(d[m]<0 for d in G if d[m] is not None)
        line.append(f"{m}: none {sum(d[m] is None for d in G)} max {max(v):.1e} flips {flips} neg {neg}")
    print("\n   ".join(line))
