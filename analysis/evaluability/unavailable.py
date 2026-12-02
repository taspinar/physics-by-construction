"""Does an unavailable withheld measurement occur in part 1? (Issue 648,
review round 8, M1; the owner's decision of 2026-12-02; read-only, a
supplementary analysis.)

Part 1's registered route skipped a withheld measurement with no values or
no SEs (a missing or rejected capture), so such a setting would show as a
frozen candidate with fewer scores than the registered m of its scenario.
For every replayed session with withheld scores, compares each frozen
candidate's number of scores with the registered m (the number of withheld
settings of the registered scenario). Prints the counts per run and the
mismatches; an empty list means the case does not occur.

Usage, from this directory: python unavailable.py mac/replay.jsonl.gz
"""

import collections
import gzip
import json
import sys
from pathlib import Path

from pbc.products.discovery_lab import compare, controls

ROOT = Path(__file__).resolve().parents[2]


def registered_m() -> dict[tuple[str, str], int]:
    m = {("control", r.key): len(r.scenario.withheld) for r in controls.all_runs()}
    data = json.loads(
        (ROOT / "products/discovery-lab/results/registered/comparison.json").read_text()
    )
    ks = {float(k): v["k"] for k, v in data["couplings"].items()}
    m.update(
        {("comparison", r.key): len(r.scenario.withheld) for r in compare.comparison_runs(ks)}
    )
    return m


def main(path: str) -> None:
    by = collections.defaultdict(collections.Counter)
    sessions = with_scores = frozen_without_scores = 0
    for line in gzip.open(path, "rt"):
        r = json.loads(line)
        sessions += 1
        frozen = r.get("frozen") or []
        if frozen and not any(f["n_scores"] for f in frozen):
            frozen_without_scores += 1
        if not any(f["n_scores"] for f in frozen):
            continue
        with_scores += 1
        for f in frozen:
            by[(r["kind"], r["key"])][f["n_scores"]] += 1
    m = registered_m()
    print(f"sessions {sessions}; with withheld scores {with_scores}")
    print(f"sessions with frozen candidates but no score {frozen_without_scores}")
    print(f"frozen candidates checked {sum(sum(c.values()) for c in by.values())}")
    print("run: registered m; scores per frozen candidate -> candidates")
    for k, c in sorted(by.items()):
        print(f"{k[0]} {k[1]}: m {m[k]}; {dict(sorted(c.items()))}")
    mismatch = sorted(k for k, c in by.items() if set(c) != {m[k]})
    print(f"runs with a frozen candidate scored on fewer or more than m: {mismatch}")


if __name__ == "__main__":
    main(sys.argv[1])
