# Step 1: flattens the archived score study into rows.pkl (cwd = work dir). Usage: python load.py ARCHIVE/mac/score.jsonl.gz
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
import gzip, json, pickle, sys
A=sys.argv[1]  # the archived mac/score.jsonl.gz (tag f148-part1-platform-analysis-v1.1)
rows=[]
with gzip.open(A,"rt") as h:
    for line in h:
        s=json.loads(line)
        for i,sc in enumerate(s["scores"]):
            sc=dict(sc); sc.pop("pred_var_exact_central",None)
            for d in sc.get("directions",[]): d.pop("v",None)
            sc["sess"]=(s["kind"],s["key"],s["strategy"],s["seed"]); sc["sess_passed"]=s["summary"]["withheld_passed"]
            rows.append(sc)
pickle.dump(rows,open("rows.pkl","wb"))
print(len(rows)); print(sorted(rows[0].keys()))
