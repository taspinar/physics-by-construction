"""The compact output for the comparison across processor environments
(Issue 648, step 3a; read-only).

From a replay file (replay.py) and the classification of it (classify.py),
writes one row per withheld score with the proposed classification and both
flags at the provisional reference (the fit's own Jacobian, the fitted
coordinates, tau per fit = the larger of 1e-6 and the spectral gap between the fit's Jacobian and
the Richardson central difference at relative step 1e-5, b = b(10 SE,
power 0.8) per setting; flag 2 = the fit has a direction below the
resolution floor, at an evaluable setting), with the C-1 d^2 and the registered d^2.

    python analysis/evaluability/compact.py REPLAY.jsonl.gz CLASSIFY_DIR OUT.csv.gz

The rows of two environments are compared by (run, seed, index); a session
that took another course on another platform has other scores, which the
comparison reports as such.
"""

import csv
import gzip
import sys

import numpy as np

from common import scores

FIELDS = ["run", "seed", "index", "label", "member", "limit", "d2_registered", "d2_c1",
          "s_rel", "tau", "n_u", "rho_g", "rho_f", "qf", "b80",
          "outcome", "flag_low_power", "flag_unresolved_width"]


def main() -> int:
    replay, cls_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    with gzip.open(f"{cls_dir}/classify.csv.gz", "rt", encoding="utf-8") as h:
        cls = list(csv.DictReader(h))
    with gzip.open(out, "wt", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, FIELDS)
        w.writeheader()
        for row, (s, sc, fit) in zip(cls, scores(replay), strict=True):
            assert (row["run"], int(row["seed"]), row["label"]) == (s["run"], s["seed"], sc["label"])
            r = np.array(sc["r"], float)
            j = np.array(sc["j"], float)
            se = np.array(sc["se"], float)
            wgt = 1.0 / se**2
            b = j.T @ (wgt * r)
            inner = np.array(sc["info"], float) + j.T @ (wgt[:, None] * j)
            try:
                d2 = float(r @ (wgt * r) - b @ np.linalg.solve(inner, b))
            except np.linalg.LinAlgError:
                d2 = None
            out_row = {"run": row["run"], "seed": row["seed"], "index": row["index"], "label": row["label"],
                       "member": row["member"], "limit": row["limit"], "d2_registered": row["d2_registered"],
                       "d2_c1": repr(d2), "b80": row["b80"]}
            b80 = float(row["b80"])
            computable = d2 is not None and np.isfinite(d2) and d2 >= 0.0
            verdict = ("passed" if d2 <= float(row["limit"]) else "failed") if computable else "not computable"
            if fit is None:
                out_row["outcome"] = verdict
            else:
                g = lambda q: row[f"{q}|fit|native|prop"]
                ref = float(np.linalg.norm(np.array(fit["rich5"]), 2))
                out_row |= {"s_rel": g("s_rel"), "n_u": g("n_u"), "rho_g": g("rho_g"), "rho_f": g("rho_f"), "qf": g("qf"),
                            "tau": repr(max(1e-6, float(np.linalg.norm(np.array(fit["jac"]) - np.array(fit["rich5"]), 2) / ref)))}
                rho_g, rho_f, qf = float(g("rho_g")), float(g("rho_f")), float(g("qf"))
                if rho_g > b80:
                    out_row["outcome"] = "not evaluable"
                else:
                    out_row["outcome"] = verdict
                    out_row["flag_low_power"] = int(rho_f > b80)
                    out_row["flag_unresolved_width"] = int(int(g("n_u")) > 0)
            w.writerow(out_row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
