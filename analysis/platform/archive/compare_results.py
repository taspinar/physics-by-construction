"""Compare a results directory (calibration, controls, comparison) with the
registered one. Usage: compare_results.py REGISTERED_DIR OTHER_DIR"""

import json
import sys
from pathlib import Path

KEYS = ("outcome", "decided", "tie_group", "label", "readings", "withheld_passed")
ref, other = Path(sys.argv[1]), Path(sys.argv[2])


def load(d, name):
    return json.loads((d / name).read_text())


# calibration
ca, cb = load(ref, "calibration.json"), load(other, "calibration.json")
if ca == cb:
    print("calibration: identical content")
else:
    print("calibration: differs")
    for ea, eb in zip(ca["calibrations"], cb["calibrations"]):
        diffs = []
        for k in ea:
            if k in ("seconds",) or ea[k] == eb.get(k):
                continue
            va, vb = ea[k], eb.get(k)
            if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
                diffs.append(f"{k}: {va:.9g} -> {vb:.9g} ({(vb - va) / abs(va) * 100 if va else 0:+.3g} %)")
            else:
                diffs.append(f"{k}: differs")
        if diffs:
            print(f"  {ea['key']}: " + "; ".join(diffs)[:600])

# controls
ta, tb = load(ref, "controls.json"), load(other, "controls.json")
total = same = 0
print("controls (registered -> other):")
for ea in ta["entries"]:
    eb = next(e for e in tb["entries"] if e["key"] == ea["key"])
    if "sessions" in ea:
        d = 0
        for sa in ea["sessions"]:
            sb = next(s for s in eb["sessions"] if s["seed"] == sa["seed"])
            total += 1
            eq = all(sa[k] == sb[k] for k in KEYS) and sa["class"] == sb["class"]
            same += eq
            d += not eq
        print(
            f"  {ea['key']}: passed {ea.get('passed')} -> {eb.get('passed')};"
            f" counts {ea.get('counts')} -> {eb.get('counts')};"
            f" withheld_passed {sum(s['withheld_passed'] for s in ea['sessions'])} ->"
            f" {sum(s['withheld_passed'] for s in eb['sessions'])};"
            f" differing sessions {d}/{len(ea['sessions'])}"
        )
    else:
        d = sum(
            1
            for pa in ea["per_trial"]
            if pa["covered"] != next(p for p in eb["per_trial"] if p["seed"] == pa["seed"])["covered"]
        )
        total += len(ea["per_trial"])
        same += len(ea["per_trial"]) - d
        print(
            f"  {ea['key']}: passed {ea.get('passed')} -> {eb.get('passed')};"
            f" covered {ea.get('covered')} -> {eb.get('covered')}; differing trials {d}/{len(ea['per_trial'])}"
        )

# comparison
pa, pb = load(ref, "comparison.json"), load(other, "comparison.json")
print("couplings:")
for m in pa["couplings"]:
    print(f"  {m}: {pa['couplings'][m]['k']!r} -> {pb['couplings'].get(m, {}).get('k')!r}")
print("comparison (registered -> other):")
for ea in pa["entries"]:
    eb = next(e for e in pb["entries"] if (e["key"], e["strategy"]) == (ea["key"], ea["strategy"]))
    d = 0
    for sa in ea["sessions"]:
        sb = next(s for s in eb["sessions"] if s["seed"] == sa["seed"])
        total += 1
        eq = all(sa.get(k) == sb.get(k) for k in (*KEYS, "category", "cost"))
        same += eq
        d += not eq
    ra = {c: v["count"] for c, v in ea["rates"].items()}
    rb = {c: v["count"] for c, v in eb["rates"].items()}
    print(
        f"  {ea['key']} {ea['strategy']}: {ra} -> {rb}; median readings"
        f" {ea.get('median_readings')} -> {eb.get('median_readings')}; differing sessions {d}/{len(ea['sessions'])}"
    )
print(f"sessions identical: {same} of {total} ({100 * same / total:.1f} %)")
ha, hb = pa.get("hypothesis"), pb.get("hypothesis")
for name, h in (("registered", ha), ("other", hb)):
    print(f"hypothesis {name}: n_plus {h['n_plus']}, n_minus {h['n_minus']}, ties {h['ties']}, p {h['p']:.4g}, supported {h['supported']}")
