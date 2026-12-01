"""Compares two compact outputs (compact.py) of the proposed classification
(Issue 648, step 3a; read-only).

    python analysis/evaluability/compare.py REF.csv.gz OTHER.csv.gz

Rows are matched by (run, seed, index, label). A session whose adaptive
course differs between the two environments has other withheld scores or
another frozen fit; those rows are counted apart ("only in one", or matched
with another fitted member), never dropped silently.
"""

import csv
import gzip
import sys
from collections import Counter


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as h:
        return {(r["run"], r["seed"], r["index"], r["label"]): r for r in csv.DictReader(h)}


def rel(a, b):
    a, b = float(a), float(b)
    scale = max(abs(a), abs(b))
    return 0.0 if scale == 0.0 else abs(a - b) / scale


def main() -> int:
    ref, oth = load(sys.argv[1]), load(sys.argv[2])
    common = [k for k in ref if k in oth]
    print(f"rows: reference {len(ref)}, other {len(oth)}, matched {len(common)}, "
          f"only in reference {len(ref) - len(common)}, only in other {len(oth) - len(common)}")
    identical = sum(ref[k] == oth[k] for k in common)
    print(f"matched rows identical in every field (as text): {identical}")
    member = [k for k in common if ref[k]["member"] != oth[k]["member"]]
    print(f"matched rows with another fitted member: {len(member)}")
    same = [k for k in common if ref[k]["member"] == oth[k]["member"]]
    for field in ("outcome", "flag_low_power", "flag_unresolved_width", "n_u"):
        diff = [k for k in same if ref[k][field] != oth[k][field]]
        print(f"{field}: differs in {len(diff)} of {len(same)} matched rows of the same member")
        moves = Counter((ref[k][field] or "-", oth[k][field] or "-") for k in diff)
        for (a, b), n in sorted(moves.items(), key=lambda kv: -kv[1]):
            print(f"    {a} -> {b}: {n}")
        runs = Counter(k[0] for k in diff)
        for run, n in sorted(runs.items(), key=lambda kv: -kv[1])[:8]:
            print(f"    in {run}: {n}")
    for field in ("d2_registered", "d2_c1", "tau", "s_rel", "rho_g", "rho_f"):
        gaps = []
        for k in same:
            a, b = ref[k][field], oth[k][field]
            if a in ("", "None") or b in ("", "None"):
                continue
            gaps.append(rel(a, b))
        gaps.sort()
        if gaps:
            n = len(gaps)
            print(f"{field}: relative gap over {n} rows: equal {sum(g == 0.0 for g in gaps)}, "
                  f"median {gaps[n // 2]:.2e}, 99th pct {gaps[int(0.99 * (n - 1))]:.2e}, largest {gaps[-1]:.2e}, "
                  f"above 1e-6: {sum(g > 1e-6 for g in gaps)}")
    for name, table in (("reference", ref), ("other", oth)):
        tally = Counter(r["outcome"] for r in table.values())
        low = sum(r["flag_low_power"] == "1" for r in table.values())
        width = sum(r["flag_unresolved_width"] == "1" for r in table.values())
        print(f"{name}: " + ", ".join(f"{k} {v}" for k, v in sorted(tally.items()))
              + f"; low-power flag {low}, unresolved-width flag {width}")
    sessions_ref = {(k[0], k[1]) for k in ref}
    touched = {(k[0], k[1]) for k in list(ref) + list(oth) if k not in ref or k not in oth} | {(k[0], k[1]) for k in member}
    print(f"sessions: {len(sessions_ref)} in the reference; {len(touched)} with unmatched rows or another member")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
