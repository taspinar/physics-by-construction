"""Compare two diagnostic files session by session; classify the first
divergence. Usage: compare_diag.py REF.jsonl.gz OTHER.jsonl.gz [--list]"""

import gzip
import json
import sys
from collections import Counter, defaultdict

KEYS = ("outcome", "decided", "tie_group", "label", "readings", "withheld_passed")
REL = 1e-6


def load(path):
    rows = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            r = json.loads(line)
            rows[(r["kind"], r["key"], r["strategy"], r["seed"])] = r
    return rows


def rel(a, b):
    if a is None or b is None:
        return 0.0 if a == b else float("inf")
    scale = max(abs(a), abs(b), 1e-300)
    return abs(a - b) / scale


def frozen_view(summary):
    return [
        (f["candidate"], f["label"], f["withheld_passed"], tuple(f["failed_settings"]))
        for f in summary["frozen"]
    ]


def same_summary(a, b):
    sa, sb = a["summary"], b["summary"]
    return all(sa[k] == sb[k] for k in KEYS) and frozen_view(sa) == frozen_view(sb)


def data_gap(a, b):
    """Largest relative difference of the readings taken at the same settings
    before the settings first differ."""
    worst = 0.0
    for sa, sb, va, vb in zip(a["settings"], b["settings"], a["values"], b["values"]):
        if sa != sb:
            break
        worst = max(worst, *(rel(x, y) for x, y in zip(va, vb)))
    return worst


def look_view(look):
    return (
        look["readings"],
        tuple(sorted((c, f["accepted"], f["in_contention"]) for c, f in look["fits"].items())),
        json.dumps(look["rejected"], sort_keys=True, default=str),
        tuple(look["remaining"]),
        look["top"],
        look["rival"],
        look["outcome"],
        look["decided"],
    )


def first_divergence(a, b):
    """The class of the first discrete divergence in the development phase,
    else in the withheld scores."""
    # walk the fits in order; the readings count orders them in time
    for i, (fa, fb) in enumerate(zip(a["fits"], b["fits"])):
        n = fa["readings"]
        if (fa["member"], fa["readings"]) != (fb["member"], fb["readings"]):
            return "structure", f"fit {i}"
        # a setting chosen before this fit differs: adaptive choice (the
        # earlier fits and looks agreed, or we would have returned)
        if a["settings"][:n] != b["settings"][:n]:
            k = next(j for j in range(n) if a["settings"][j] != b["settings"][j])
            return "adaptive choice", f"reading {k + 1}"
        if fa["start"] != fb["start"]:
            return "optimisation: start-grid point", f"{fa['member']} at {n} readings: {fa['start']} vs {fb['start']}"
        gap = max(rel(fa["chi2"], fb["chi2"]), *(rel(x, y) for x, y in zip(fa["u"], fb["u"])))
        if gap > REL:
            return (
                "optimisation: refinement",
                f"{fa['member']} at {n} readings: chi2 {fa['chi2']:.6g} vs {fb['chi2']:.6g},"
                f" nfev {fa['ls']['nfev']} vs {fb['ls']['nfev']},"
                f" status {fa['ls']['status']} vs {fb['ls']['status']}",
            )
        # the looks made with n readings
        la = [x for x in a["looks"] if x["readings"] == n]
        lb = [x for x in b["looks"] if x["readings"] == n]
        last_of_n = i + 1 == len(a["fits"]) or a["fits"][i + 1]["readings"] != n
        if last_of_n and la and lb and look_view(la[0]) != look_view(lb[0]):
            d_a, d_b = la[0].get("D"), lb[0].get("D")
            return "decision rule at equal fits", f"look at {n} readings: D {d_a and d_a['value']} vs {d_b and d_b['value']}, threshold {la[0]['threshold']} vs {lb[0]['threshold']}"
    if len(a["fits"]) != len(b["fits"]) or a["settings"] != b["settings"]:
        n = min(len(a["settings"]), len(b["settings"]))
        if a["settings"][:n] != b["settings"][:n]:
            k = next(j for j in range(n) if a["settings"][j] != b["settings"][j])
            return "adaptive choice", f"reading {k + 1}"
        return "structure", "lengths"
    for sa, sb in zip(a["scores"], b["scores"]):
        if sa["passed"] != sb["passed"]:
            return (
                "withheld score",
                f"{sa['label']}: d2 {sa['d2']:.6g} vs {sb['d2']:.6g}, limit {sa['limit']:.6g},"
                f" cond {sa['information']['cond']:.3g} vs {sb['information']['cond']:.3g},"
                f" measured gap {max(rel(x, y) for x, y in zip(sa['measured'], sb['measured'])):.2g},"
                f" predicted gap {max(rel(x, y) for x, y in zip(sa['predicted'], sb['predicted'])):.2g}",
            )
    return "none found", ""


def main():
    ref, other = load(sys.argv[1]), load(sys.argv[2])
    listing = "--list" in sys.argv
    keys = sorted(set(ref) & set(other), key=str)
    print(f"sessions: ref {len(ref)}, other {len(other)}, common {len(keys)}")
    same = [k for k in keys if same_summary(ref[k], other[k])]
    print(f"identical summaries: {len(same)} of {len(keys)} ({100 * len(same) / len(keys):.1f} %)")
    bit = sum(
        1
        for k in keys
        if ref[k]["values"] == other[k]["values"] and ref[k]["settings"] == other[k]["settings"]
    )
    print(f"bit-identical readings: {bit} of {len(keys)}")
    gaps = [data_gap(ref[k], other[k]) for k in keys]
    print(f"largest relative difference of a reading at equal settings: {max(gaps):.3g}")
    fields = Counter()
    classes = Counter()
    by_run = defaultdict(lambda: [0, 0])
    for k in keys:
        by_run[(k[0], k[1], k[2])][1] += 1
        if k in same:
            continue
        by_run[(k[0], k[1], k[2])][0] += 1
        sa, sb = ref[k]["summary"], other[k]["summary"]
        for f in KEYS:
            if sa[f] != sb[f]:
                fields[f] += 1
        if frozen_view(sa) != frozen_view(sb):
            fields["frozen detail"] += 1
        cls, detail = first_divergence(ref[k], other[k])
        classes[cls] += 1
        if listing:
            print(
                f"  {k[1]} {k[2]} seed {k[3]}: {sa['outcome']}/{sa['decided']}/{sa['readings']}/"
                f"{sa['withheld_passed']} -> {sb['outcome']}/{sb['decided']}/{sb['readings']}/"
                f"{sb['withheld_passed']} | {cls}: {detail}"
            )
    print("differing fields:", dict(fields))
    print("first divergence:", dict(classes))
    print("differing sessions per run (differing/total):")
    for run, (d, n) in by_run.items():
        if d:
            print(f"  {run[1]} {run[2]}: {d}/{n}")


if __name__ == "__main__":
    main()
