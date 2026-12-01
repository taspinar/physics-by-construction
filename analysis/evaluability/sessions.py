"""Session-level comparison of two compact outputs (Issue 648, step 3a;
read-only): the N-i category of each session (failure first) in both, and,
for matched rows whose C-1 d2 differs by more than 1e-6 relative, their
outcomes.

    python analysis/evaluability/sessions.py REF.csv.gz OTHER.csv.gz
"""

import csv
import gzip
import sys
from collections import Counter, defaultdict


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as h:
        return list(csv.DictReader(h))


def category(rows):
    outcomes = [r["outcome"] for r in rows]
    if "failed" in outcomes:
        return "failed"
    held = sum(o in ("not evaluable", "not computable") for o in outcomes)
    if held == len(outcomes):
        return "wholly not evaluable"
    return "partly not evaluable" if held else "passed"


def sessions(rows):
    by = defaultdict(list)
    for r in rows:
        by[(r["run"], r["seed"])].append(r)
    return {k: category(v) for k, v in by.items()}, by


def main() -> int:
    ref, oth = load(sys.argv[1]), load(sys.argv[2])
    (cr, br), (co, bo) = sessions(ref), sessions(oth)
    print("reference:", dict(Counter(cr.values())))
    print("other:    ", dict(Counter(co.values())))
    moves = Counter((cr[k], co[k]) for k in cr if k in co and cr[k] != co[k])
    print(f"sessions whose category differs: {sum(moves.values())} of {len(cr)}")
    for (a, b), n in sorted(moves.items(), key=lambda kv: -kv[1]):
        print(f"    {a} -> {b}: {n}")
    for flag in ("flag_low_power", "flag_unresolved_width"):
        fr = {k for k, v in br.items() if any(r[flag] == "1" for r in v)}
        fo = {k for k, v in bo.items() if any(r[flag] == "1" for r in v)}
        print(f"sessions with {flag}: reference {len(fr)}, other {len(fo)}, in one only {len(fr ^ fo)}")
    key = lambda r: (r["run"], r["seed"], r["index"], r["label"])
    other = {key(r): r for r in oth}
    big = Counter()
    for r in ref:
        o = other.get(key(r))
        if o is None or r["member"] != o["member"] or "None" in (r["d2_c1"], o["d2_c1"]):
            continue
        a, b = float(r["d2_c1"]), float(o["d2_c1"])
        scale = max(abs(a), abs(b))
        if scale and abs(a - b) / scale > 1e-6:
            big[(r["outcome"], o["outcome"])] += 1
    print("matched rows with a C-1 d2 gap above 1e-6, by (reference outcome, other outcome):")
    for k, n in sorted(big.items(), key=lambda kv: -kv[1]):
        print(f"    {k}: {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
