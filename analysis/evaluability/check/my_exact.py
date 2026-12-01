"""Independent exact check of d^2 (registration 8.2) on a stratified sample.

d^2 = r' (J C J' + diag(se^2))^-1 r with C = info^-1, in exact rationals on
the float inputs, by two algebraically equivalent routes (direct, Woodbury);
compared with c1.py's d2_exact, d2_c1_lu, d2_c1_chol.
"""
import csv, gzip, json, math, random, sys
from fractions import Fraction as Fr

replay, c1path = sys.argv[1], sys.argv[2]
PER = int(sys.argv[3]) if len(sys.argv) > 3 else 40


def F(x):
    return Fr(float(x))


def inv(a):
    """Exact inverse by Gauss-Jordan with first-nonzero pivot."""
    n = len(a)
    m = [list(row) + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(a)]
    for c in range(n):
        p = next(r for r in range(c, n) if m[r][c] != 0)
        m[c], m[p] = m[p], m[c]
        piv = m[c][c]
        m[c] = [v / piv for v in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                fct = m[r][c]
                m[r] = [x - fct * y for x, y in zip(m[r], m[c])]
    return [row[n:] for row in m]


def mm(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def tr(a):
    return [list(c) for c in zip(*a)]


def direct(r, j, se, info):
    C = inv(info)
    S = mm(mm(j, C), tr(j))
    for i in range(len(S)):
        S[i][i] += se[i] * se[i]
    Si = inv(S)
    x = mm(Si, [[v] for v in r])
    return sum(a * b[0] for a, b in zip(r, x))


def woodbury(r, j, se, info):
    w = [1 / (s * s) for s in se]
    q = sum(wi * ri * ri for wi, ri in zip(w, r))
    jt = tr(j)
    b = [sum(jt[k][i] * w[i] * r[i] for i in range(len(r))) for k in range(len(jt))]
    inner = [[info[k][l] + sum(jt[k][i] * w[i] * jt[l][i] for i in range(len(r))) for l in range(len(jt))] for k in range(len(jt))]
    c = mm(inv(inner), [[v] for v in b])
    return q - sum(bi * ci[0] for bi, ci in zip(b, c))


def cls(s, rho):
    if s >= 1e-7:
        return "regular<=10" if rho <= 10 else "regular>10"
    if rho <= 1: return "weak<=1"
    if rho <= 10: return "weak1-10"
    if rho <= 1e3: return "weak10-1e3"
    return "weak>1e3"


with gzip.open(c1path, "rt") as h:
    c1 = list(csv.DictReader(h))
recs = []
with gzip.open(replay, "rt") as h:
    for line in h:
        s = json.loads(line)
        for sc in s["scores"]:
            recs.append((s["run"], s["seed"], sc))
assert len(recs) == len(c1)
groups = {}
for i, (row, (run, seed, sc)) in enumerate(zip(c1, recs)):
    assert row["run"] == run and int(row["seed"]) == seed and row["label"] == sc["label"]
    if row["s_rel_fit"] == "":
        continue
    groups.setdefault(cls(float(row["s_rel_fit"]), float(row["rho_total"])), []).append(i)
rng = random.Random(648)
sample = []
for g, idx in sorted(groups.items()):
    sample += [(g, i) for i in rng.sample(idx, min(PER, len(idx)))]
# include the negative case
neg = [i for i, r in enumerate(c1) if r["problem_lu"] or r["problem_chol"]]
sample += [("problem", i) for i in neg]
# a few of the largest C-1 gaps
print("groups", {g: len(v) for g, v in groups.items()}, "problems", neg)
out = {}
for g, i in sample:
    run, seed, sc = recs[i]
    r = [F(v) for v in sc["r"]]; j = [[F(v) for v in row] for row in sc["j"]]
    se = [F(v) for v in sc["se"]]; info = [[F(v) for v in row] for row in sc["info"]]
    d = direct(r, j, se, info)
    wb = woodbury(r, j, se, info)
    row = c1[i]
    ex = float(row["d2_exact"]) if row["d2_exact"] != "None" else math.nan
    lu, ch = float(row["d2_c1_lu"]), float(row["d2_c1_chol"])
    lim = float(row["limit"])
    rel = lambda a, b: abs(a - b) / max(abs(b), 1e-300)
    o = out.setdefault(g, dict(n=0, same_dw=0, ex_eq=0, max_rel_ex=0.0, max_rel_lu=0.0, max_abs_lu=0.0, max_rel_ch=0.0, flips_lu=0, flips_ch=0, flips_reg=0, max_rel_reg=0.0))
    o["n"] += 1
    o["same_dw"] += d == wb
    df = float(d)
    o["ex_eq"] += df == ex
    o["max_rel_ex"] = max(o["max_rel_ex"], rel(ex, df))
    o["max_rel_lu"] = max(o["max_rel_lu"], rel(lu, df))
    o["max_abs_lu"] = max(o["max_abs_lu"], abs(lu - df))
    o["max_rel_ch"] = max(o["max_rel_ch"], rel(ch, df))
    o["max_rel_reg"] = max(o["max_rel_reg"], rel(float(row["d2_registered"]), df))
    o["flips_lu"] += (lu <= lim) != (df <= lim)
    o["flips_ch"] += (ch <= lim) != (df <= lim)
    o["flips_reg"] += (float(row["d2_registered"]) <= lim) != (df <= lim)
    if g == "problem":
        print("problem case", run, seed, sc["label"], "mine", df, "c1 exact", ex, "lu", lu, "chol", ch, "rho", row["rho_total"])
for g, o in out.items():
    print(g, {k: (f"{v:.2g}" if isinstance(v, float) else v) for k, v in o.items()})
print("total sampled", sum(o["n"] for o in out.values()))
