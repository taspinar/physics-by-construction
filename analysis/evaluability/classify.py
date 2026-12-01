"""The evaluability classification and both flags on every replayed score
(Issue 648, step 3a; read-only, a supplementary analysis).

For every withheld score of a replay file (replay.py) and every combination
of a Jacobian estimate E of the frozen fit, a parametrisation P, and a
resolution tau, computes from the float inputs:

- s_rel: smallest over largest singular value of J_E in P;
- n_u: the number of unresolved directions (s < tau s_max);
- rho_u: Q-c, sqrt of the largest eigenvalue of
  M^-1/2 J_w V_u diag(1/s_u^2) V_u' J_w' M^-1/2;
- rho_g: Q-g, the same with every unresolved s replaced by tau s_max
  (the resolution floor);
- rho_f: the low-power flag's width, the total linearised width with the
  unresolved singular values at the floor and the resolved ones as estimated;
- qf: Q-f, the largest over the unresolved directions of the prediction's
  shift in SEs across the box along the direction (linear).

Estimates E: "fit" (the optimiser's own Jacobian at the frozen fit, the one
the product would store), and the finite differences of replay.py
(rich3, rich4, rich5, central6, backward8). Parametrisations P: "native"
(the fitted coordinates: the logarithm of each positive parameter), "box"
(each fitted coordinate scaled to its box width), "lin" (z = exp(u): the
physical scale; a diagonal reparametrisation, so the exact d^2 and the total
Sigma_pred are unchanged and only the split into resolved and unresolved
directions can change). tau: "t7" (fixed 1e-7), "gap" (per fit: the spectral
norm of J_E - J_X over that of J_X in P, X = rich5, or central6 when E
is rich5), "prop10" (ten times "prop").

Per fit it also records the accuracy estimates between pairs of estimates
(spectral and entrywise), for the reliability of tau.

    python analysis/evaluability/classify.py REPLAY.jsonl.gz OUT_DIR

Writes OUT_DIR/classify.csv.gz (one row per score) and OUT_DIR/fits.csv.gz
(one row per frozen fit). The bounds b are computed per setting from d_w and
the registered m (bounds.py) and written beside each score for the
provisional reference delta* = 10 SE at power 0.5 and 0.8.
"""

import csv
import gzip
import math
import sys
import time
from pathlib import Path

import numpy as np

from bounds import bound
from common import kind_of, lam_max, rho_total, sessions

ESTIMATES = ("fit", "rich3", "rich4", "rich5", "central6", "backward8")
# (E, P, tau) combinations computed for every score
COMBOS = [(e, "native", t) for e in ESTIMATES for t in ("t7", "prop")]
COMBOS += [("fit", "native", "prop10"), ("rich4", "native", "prop10")]
COMBOS += [(e, p, t) for e in ("fit", "rich4") for p in ("box", "lin") for t in ("t7", "prop")]
QUANTITIES = ("s_rel", "n_u", "rho_u", "rho_g", "rho_f", "qf")


def spectral(a):
    return float(np.linalg.norm(a, 2))


def scale_of(p, u, low, high):
    """The column scale D (J_P = J_native D) and the coordinates and box in P."""
    if p == "native":
        return np.ones_like(u), u, low, high
    if p == "box":
        w = high - low
        return w, (u - low) / w, np.zeros_like(u), np.ones_like(u)
    if p == "lin":
        return np.exp(-u), np.exp(u), np.exp(low), np.exp(high)
    raise ValueError(p)


def box_shift(jw, v, x, low, high):
    """|J_w v / SE| times the length of the box along v through x (linear)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        up = np.where(v > 0, (high - x) / v, np.where(v < 0, (low - x) / v, np.inf))
        dn = np.where(v > 0, (x - low) / v, np.where(v < 0, (x - high) / v, np.inf))
    extent = float(np.min(up) + np.min(dn))
    return float(np.linalg.norm(jw @ v)) * extent


def quantities(jac, jw, tau, x, low, high):
    _, s, vt = np.linalg.svd(jac, full_matrices=False)
    unres = s < tau * s[0]
    a_all = jw @ vt.T
    rho_u = lam_max(a_all[:, unres] / s[unres])
    rho_g = lam_max(a_all[:, unres] / (tau * s[0]))
    floored = np.where(unres, tau * s[0], s)
    rho_f = lam_max(a_all / floored)
    qf = max((box_shift(jw, vt[i], x, low, high) for i in np.nonzero(unres)[0]), default=0.0)
    return {
        "s_rel": float(s[-1] / s[0]),
        "n_u": int(unres.sum()),
        "rho_u": rho_u,
        "rho_g": rho_g,
        "rho_f": rho_f,
        "qf": qf,
    }


def main() -> int:
    src, out_dir = sys.argv[1], Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    score_fields = ["run", "seed", "index", "label", "kind", "member", "fit", "d_w", "m", "limit",
                    "d2_registered", "passed", "rho_total", "b50", "b80"]
    score_fields += [f"{q}|{e}|{p}|{t}" for e, p, t in COMBOS for q in QUANTITIES]
    fit_fields = ["run", "seed", "fit", "member", "k", "rows", "active", "status",
                  "s_rel_fit", "gap_entry_fit_rich4"]
    pairs = [("fit", "rich3"), ("fit", "rich4"), ("fit", "rich5"), ("fit", "central6"),
             ("fit", "backward8"), ("rich4", "rich3"), ("rich4", "rich5"), ("rich5", "rich3"),
             ("central6", "rich4"), ("backward8", "rich4")]
    fit_fields += [f"gap|{a}|{b}" for a, b in pairs]
    n = 0
    with gzip.open(out_dir / "classify.csv.gz", "wt", encoding="utf-8", newline="") as hs, \
         gzip.open(out_dir / "fits.csv.gz", "wt", encoding="utf-8", newline="") as hf:
        ws = csv.DictWriter(hs, score_fields)
        wf = csv.DictWriter(hf, fit_fields)
        ws.writeheader()
        wf.writeheader()
        for sess in sessions(src):
            fits = []
            for i, f in enumerate(sess["fits"]):
                jacs = {e: np.array(f[e if e != "fit" else "jac"], float) for e in ESTIMATES}
                u = np.array(f["u"], float)
                low = np.array(f["low"], float)
                high = np.array(f["high"], float)
                row = {"run": sess["run"], "seed": sess["seed"], "fit": i, "member": f["member"],
                       "k": len(u), "rows": jacs["fit"].shape[0], "active": "".join(map(str, f["active"])),
                       "status": f["status"]}
                sv = np.linalg.svd(jacs["fit"], compute_uv=False)
                row["s_rel_fit"] = repr(float(sv[-1] / sv[0]))
                row["gap_entry_fit_rich4"] = repr(float(np.max(np.abs(jacs["rich4"] - jacs["fit"])) / np.max(np.abs(jacs["rich4"]))))
                for a, b in pairs:
                    row[f"gap|{a}|{b}"] = repr(spectral(jacs[a] - jacs[b]) / spectral(jacs[b]))
                wf.writerow(row)
                fits.append((jacs, u, low, high))
            for idx, sc in enumerate(sess["scores"]):
                n += 1
                jw_native = np.array(sc["j"], float) / np.array(sc["se"], float)[:, None]
                row = {"run": sess["run"], "seed": sess["seed"], "index": idx, "label": sc["label"],
                       "kind": kind_of(sc["label"]), "fit": sc["fit"], "d_w": sc["d_w"], "m": sc["m"],
                       "limit": repr(sc["limit"]), "d2_registered": repr(sc["d2_registered"]),
                       "passed": int(sc["passed"]),
                       "rho_total": repr(rho_total(sc["j"], sc["info"], sc["se"])),
                       "b50": repr(bound(sc["d_w"], sc["m"], 10.0, 0.5)),
                       "b80": repr(bound(sc["d_w"], sc["m"], 10.0, 0.8))}
                if sc["fit"] is not None:
                    jacs, u, low, high = fits[sc["fit"]]
                    row["member"] = sess["fits"][sc["fit"]]["member"]
                    for e, p, t in COMBOS:
                        d, x, lo, hi = scale_of(p, u, low, high)
                        jac = jacs[e] * d
                        if t == "t7":
                            tau = 1e-7
                        else:
                            ref = "central6" if e == "rich5" else "rich5"
                            jr = jacs[ref] * d
                            tau = max(1e-6, spectral(jac - jr) / spectral(jr))
                            if t == "prop10":
                                tau *= 10.0
                        qs = quantities(jac, jw_native * d, tau, x, lo, hi)
                        for q, v in qs.items():
                            row[f"{q}|{e}|{p}|{t}"] = repr(v) if isinstance(v, float) else v
                ws.writerow(row)
            if n and sess["seed"] == 1:
                print(f"{sess['run']}: {n} scores, {time.perf_counter() - started:.0f} s", flush=True)
    print(f"done: {n} scores, {time.perf_counter() - started:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
