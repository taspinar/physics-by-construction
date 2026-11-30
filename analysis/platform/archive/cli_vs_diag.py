import sys,json,gzip
KEYS=("outcome","decided","tie_group","label","readings","withheld_passed")
d={}
for l in gzip.open(sys.argv[1],"rt"):
    r=json.loads(l); d[(r["kind"],r["key"],r["strategy"],r["seed"])]=r["summary"]
n=diff=0; where=[]
c=json.load(open(sys.argv[2]+"/controls.json"))
for e in c["entries"]:
    for s in e.get("sessions",[]):
        n+=1; x=d[("control",e["key"],"S3",s["seed"])]
        if any(x[k]!=s[k] for k in KEYS): diff+=1; where.append((e["key"],s["seed"]))
c=json.load(open(sys.argv[2]+"/comparison.json"))
for e in c["entries"]:
    for s in e["sessions"]:
        n+=1; x=d[("comparison",e["key"],e["strategy"],s["seed"])]
        if any(x[k]!=s[k] for k in KEYS): diff+=1; where.append((e["key"],e["strategy"],s["seed"]))
print("compared",n,"differing",diff,where[:30])
