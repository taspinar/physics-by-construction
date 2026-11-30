import sys,collections,json
sys.path.insert(0,sys.argv[3]); import compare_diag as c
a,b=c.load(sys.argv[1]),c.load(sys.argv[2])
DEV=("outcome","decided","tie_group","label","readings")
t=collections.Counter(); first=collections.Counter(); six={}
for k in a:
    if c.same_summary(a[k],b[k]): continue
    sa,sb=a[k]["summary"],b[k]["summary"]
    dev=any(sa[f]!=sb[f] for f in DEV); out=sa["outcome"]!=sb["outcome"] or sa["decided"]!=sb["decided"]
    kind="terminal outcome or identification differs" if out else "same outcome, different number of readings/tie group" if dev else "development identical, only withheld score differs"
    t[kind]+=1
    cls,detail=c.first_divergence(a[k],b[k])
    # is the first diverging fit an F4 fit, and by how much do the data differ
    first[(kind,cls,detail.split(" at ")[0] if cls.startswith("optim") else "")]+=1
    if k[3] in (1,2) and (k[1].startswith(("C3 k=0.00136","C3 k=0.00639","C3 k=0.0161","C3 k=0.0220","C7a")) or (k[1]=="(b) 0.5 T" and k[2]=="S3")):
        six[k]=(kind,cls,detail, f"{sa['outcome']}/{sa['decided']}/{sa['readings']}/{sa['withheld_passed']} -> {sb['outcome']}/{sb['decided']}/{sb['readings']}/{sb['withheld_passed']}")
for k,v in t.items(): print(v,k)
for k,v in sorted(first.items(),key=str): print("  ",v,k)
for k,v in sorted(six.items(),key=str): print(k[1],k[2],"seed",k[3],"|",v[3],"|",v[0],"|",v[1],"|",v[2][:230])
# outcome transition table
tr=collections.Counter()
for k in a:
    sa,sb=a[k]["summary"],b[k]["summary"]
    if (sa["outcome"],sa["decided"])!=(sb["outcome"],sb["decided"]): tr[(sa["outcome"],sa["decided"],"->",sb["outcome"],sb["decided"])]+=1
for k,v in tr.items(): print(v,k)
dr=[b[k]["summary"]["readings"]-a[k]["summary"]["readings"] for k in a if a[k]["summary"]["readings"]!=b[k]["summary"]["readings"]]
print("readings differ in",len(dr),"sessions; other minus ref: min",min(dr),"max",max(dr),"mean",sum(dr)/len(dr))
