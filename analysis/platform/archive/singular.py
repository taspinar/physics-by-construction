"""The three singularity questions, from one diagnostic file.
Usage: singular.py DIAG.jsonl.gz"""

import gzip
import json
import sys

fits = fit_raise = fit_rank = 0
scores = score_raise = score_rank = 0
worst_cond = 0.0
cond_bins = {1e8: 0, 1e12: 0, 1e15: 0}
flip_inv = flip_pinv = 0
gap_inv = gap_pinv = 0.0
abs_inv = abs_pinv = 0.0
sessions = 0
session_flip = 0
worst = []
with gzip.open(sys.argv[1], "rt") as handle:
    for line in handle:
        r = json.loads(line)
        sessions += 1
        for f in r["fits"]:
            fits += 1
            info = f["information"]
            fit_raise += info["inv_raises"]
            fit_rank += info["rank"] is not None and info["rank"] < info["size"]
        flipped = False
        for s in r["scores"]:
            scores += 1
            info = s["information"]
            score_raise += info["inv_raises"]
            score_rank += info["rank"] is not None and info["rank"] < info["size"]
            c = info["cond"] or float("inf")
            worst_cond = max(worst_cond, c)
            for limit in cond_bins:
                cond_bins[limit] += c > limit
            for name in ("inv", "pinv"):
                d = s[f"d2_direct_{name}"]
                if d is None:
                    continue
                gap = abs(d - s["d2"]) / max(abs(d), abs(s["d2"]), 1e-300)
                flip = (d <= s["limit"]) != s["passed"]
                if name == "inv":
                    gap_inv = max(gap_inv, gap)
                    abs_inv = max(abs_inv, abs(d - s["d2"]))
                    flip_inv += flip
                else:
                    gap_pinv = max(gap_pinv, gap)
                    abs_pinv = max(abs_pinv, abs(d - s["d2"]))
                    flip_pinv += flip
                if flip:
                    flipped = True
                    worst.append((r["key"], r["strategy"], r["seed"], s["label"], name, s["d2"], d, s["limit"], c))
        session_flip += flipped
print(f"sessions {sessions}; fits {fits}; scores {scores}")
print(f"fits whose information matrix raises on inversion (pinv fallback fires): {fit_raise}")
print(f"fits numerically rank deficient (matrix_rank < size): {fit_rank}")
print(f"scored candidates whose information matrix raises on inversion: {score_raise}")
print(f"scored candidates numerically rank deficient: {score_rank}")
print(f"largest condition number among scored candidates: {worst_cond:.3g}")
print("scores with condition number above:", {f"{k:.0e}": v for k, v in cond_bins.items()})
print(f"Woodbury vs direct inv: largest relative gap {gap_inv:.3g}, absolute {abs_inv:.3g}, pass/fail flips {flip_inv}")
print(f"Woodbury vs direct pinv: largest relative gap {gap_pinv:.3g}, absolute {abs_pinv:.3g}, pass/fail flips {flip_pinv}")
print(f"sessions with any flip: {session_flip}")
for w in worst[:40]:
    print("  flip:", w)
