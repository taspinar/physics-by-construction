# Step 1: replay of three registered runs recording the score inputs. Run from the repository root: python replay3.py WORK/replay.pkl 'control C2e S3' 'control C3 k=0.00136233 S3' 'comparison (b) 0.5 T S1'
# Issue 648; read-only; brought in from the session scratch directories unchanged except for this header and input paths.
"""Read-only replay: records the inputs of every withheld score (no repo writes)."""
import gzip, hashlib, json, pickle, sys
from pathlib import Path
import numpy as np
from pbc.products.discovery_lab import controls, identify, rule, session
from pbc.products.discovery_lab.calibrate import thresholds
from pbc.products.discovery_lab.registration import STRATEGIES, Private, comparison_runs
REG = Path("products/discovery-lab/results/registered")
STORE = {}; PENDING = {}; SC = []
_ls = identify.least_squares; _fit = identify.fit; _score = rule.score
def least_squares(*a, **k):
    s = _ls(*a, **k); PENDING.update(jac=np.array(s.jac, float), active=[int(x) for x in s.active_mask]); return s
def fit(member, readings, nodes, port, strict=False):
    PENDING.clear(); f = _fit(member, readings, nodes, port, strict)
    STORE[f.information] = dict(PENDING, member=member.name); return f
def score(label, measured, predicted, jacobian, information, se, m, wrap_odd):
    res = _score(label, measured, predicted, jacobian, information, se, m, wrap_odd)
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd: r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    key = tuple(tuple(float(v) for v in row) for row in np.asarray(information))
    kept = STORE.get(key, {})
    SC.append(dict(label=label, r=r, j=np.asarray(jacobian, float), info=np.asarray(information, float), se=np.asarray(se, float), limit=res.limit, d2=res.d2, passed=res.passed, jfit=kept.get("jac"), active=kept.get("active"), member=kept.get("member")))
    return res
identify.least_squares = least_squares; identify.fit = fit; session.fit = fit; rule.score = score
out = sys.argv[1]; only = sys.argv[2:]
cb = (REG / "calibration.json").read_bytes(); cal = json.loads(cb); dg = hashlib.sha256(cb).hexdigest()
reg = json.loads((REG / "comparison.json").read_text()); ks = {float(m): v["k"] for m, v in reg["couplings"].items()}
jobs = [("control", r, "S1" if r.key == "C5" else "S3") for r in controls.all_runs()]
jobs += [("comparison", r, s) for r in comparison_runs(ks) for s in STRATEGIES]
allrows = []
for kind, r, strat in jobs:
    name = f"{kind} {r.key} {strat}"
    if not any(o == name for o in only): continue
    th = thresholds(r.scenario, cal)
    for seed in r.seeds:
        STORE.clear(); SC.clear()
        res = controls.session_of(r, seed, th, dg) if kind == "control" else session.run_session(r.scenario, Private(r.truth, seed), strat, th, dg)
        for s in SC: s["sess"] = (name, seed)
        allrows += list(SC)
    print(name, len(allrows), flush=True)
pickle.dump(allrows, open(out, "wb"))
