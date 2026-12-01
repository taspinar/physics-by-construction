"""The tables of the proposal for the bounds (Issue 648, step 3a).

Reads the outputs of replay.py, c1.py, and classify.py and prints every
number the plan's section "Proposal for the bounds (step 3a)" quotes.
Numbers of part 1 illustrate; no bound is chosen by them.

    python analysis/evaluability/study.py REPLAY.jsonl.gz C1.csv.gz CLASSIFY_DIR > OUT.txt
"""

import collections as C
import csv
import gzip
import math
import statistics
import sys

import numpy as np

from common import kind_of, sessions

THREE = ("control C2e S3", "control C3 k=0.00136233 S3", "comparison (b) 0.5 T S1")


def rows(path):
    with gzip.open(path, "rt", encoding="utf-8") as h:
        yield from csv.DictReader(h)


def f(x):
    return math.nan if x in ("", "None") else float(x)


def q(values, ps=(0, 10, 50, 90, 99, 100)):
    v = np.array([x for x in values if math.isfinite(x)])
    if len(v) == 0:
        return "n=0"
    return " ".join(f"p{p}={np.percentile(v, p):.2g}" for p in ps) + f" n={len(v)}"


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def section(title):
    print(f"\n## {title}\n")


def c1_tables(path):
    section("C-1 against the exact reference, every replayed score")
    R = list(rows(path))
    n = len(R)
    same = sum(r["d2_code"] == r["d2_registered"] for r in R)
    print(f"scores {n}; registered d2 recomputed bit for bit: {same}")
    noex = [r for r in R if r["d2_exact"] == "None"]
    print(f"exact reference not computable (exactly singular information or sum): {len(noex)}")

    def cls(r):
        s = f(r["s_rel_fit"])
        rho = f(r["rho_total"])
        if math.isnan(s):
            return "no fit record"
        if s >= 1e-7:
            return "regular, rho <= 10" if rho <= 10 else "regular, rho > 10"
        if rho <= 1:
            return "weak, rho <= 1"
        if rho <= 10:
            return "weak, 1 < rho <= 10"
        if rho <= 1e3:
            return "weak, 10 < rho <= 1e3"
        return "weak, rho > 1e3"

    groups = C.defaultdict(list)
    for r in R:
        if r["d2_exact"] != "None":
            groups[cls(r)].append(r)
            groups["all"].append(r)
    order = ["regular, rho <= 10", "regular, rho > 10", "weak, rho <= 1", "weak, 1 < rho <= 10",
             "weak, 10 < rho <= 1e3", "weak, rho > 1e3", "no fit record", "all"]
    print("| class | n | method | largest relative gap | median relative gap | largest absolute gap | pass/fail flips | problems |")
    print("|---|---|---|---|---|---|---|---|")
    for g in order:
        G = groups.get(g, [])
        if not G:
            continue
        for meth, prob in (("d2_code", None), ("d2_c1_lu", "problem_lu"), ("d2_c1_chol", "problem_chol")):
            ok = [r for r in G if r[meth] != "None" and math.isfinite(f(r[meth]))]
            rl = [rel(f(r[meth]), f(r["d2_exact"])) for r in ok]
            ab = [abs(f(r[meth]) - f(r["d2_exact"])) for r in ok]
            flips = sum((f(r[meth]) <= f(r["limit"])) != (f(r["d2_exact"]) <= f(r["limit"])) for r in ok)
            probs = C.Counter(r[prob] for r in G if prob and r[prob]) if prob else C.Counter()
            print(f"| {g} | {len(G)} | {meth[3:]} | {max(rl):.2g} | {statistics.median(rl):.2g} | {max(ab):.2g} | {flips} | {dict(probs) or 'none'} |")
    print("\nby setting type (C-1 LU):")
    for k in ("sine", "square", "led"):
        G = [r for r in groups["all"] if r["kind"] == k]
        rl = [rel(f(r["d2_c1_lu"]), f(r["d2_exact"])) for r in G if r["d2_c1_lu"] != "None"]
        print(f"  {k}: n {len(G)}, largest relative gap {max(rl, default=math.nan):.2g}")
    print("\nThe reliability indicator eps * cond(inner) * (r'Wr / d2), known before the comparison, against the gap of C-1 (LU):")
    for lo, hi in ((0, 1e-10), (1e-10, 1e-8), (1e-8, 1e-6), (1e-6, 1e-4), (1e-4, 1e-2), (1e-2, math.inf)):
        G = [r for r in groups["all"] if lo <= f(r["indicator"]) < hi and r["d2_c1_lu"] != "None"]
        if G:
            rl = [rel(f(r["d2_c1_lu"]), f(r["d2_exact"])) for r in G]
            ratio = max(x / max(f(r["indicator"]), 1e-300) for x, r in zip(rl, G))
            print(f"  indicator in [{lo:g}, {hi:g}): n {len(G)}, largest gap {max(rl):.2g}, median {statistics.median(rl):.2g}, largest gap/indicator {ratio:.2g}")
    over = [r for r in groups["all"] if f(r["indicator"]) >= 1e-6]
    print(f"  scores with indicator >= 1e-6: {len(over)}; their largest total rho {q([f(r['rho_total']) for r in over])}")
    big = [r for r in groups["all"] if r["d2_c1_lu"] != "None" and rel(f(r["d2_c1_lu"]), f(r["d2_exact"])) > 1e-6]
    print(f"  scores with a C-1 gap > 1e-6: {len(big)}; smallest total rho among them {min([f(r['rho_total']) for r in big], default=math.nan):.3g}; smallest indicator {min([f(r['indicator']) for r in big], default=math.nan):.3g}")
    return R


def se_tables(replay):
    section("The measurement SE in physical units (the withheld readings of part 1)")
    names = {"sine": ["ln|H| (relative amplitude)", "phase (rad)"],
             "square": ["ln|H1|", "phase 1 (rad)", "ln|H3|", "phase 3 (rad)", "ln|H5|", "phase 5 (rad)"],
             "led": ["observable 1 (G1)", "observable 2 (h3)"]}
    acc = C.defaultdict(list)
    for s in sessions(replay):
        for sc in s["scores"]:
            k = kind_of(sc["label"])
            for i, v in enumerate(sc["se"]):
                acc[(k, i)].append(v)
    print("| setting type | observable | SE p10 | median | p90 | 10 SE at the median |")
    print("|---|---|---|---|---|---|")
    for (k, i), v in sorted(acc.items()):
        med = float(np.median(v))
        name = names[k][i]
        if "rad" in name:
            ten = f"{10 * med:.2g} rad = {math.degrees(10 * med):.2g} deg"
        elif name.startswith("ln"):
            ten = f"{10 * med:.2g} in ln = {100 * (math.exp(10 * med) - 1):.2g} % amplitude"
        else:
            ten = f"{10 * med:.2g}"
        print(f"| {k} | {name} | {np.percentile(v, 10):.2g} | {med:.2g} | {np.percentile(v, 90):.2g} | {ten} |")


def tau_tables(path):
    section("The per-fit estimate of tau (spectral norm), every frozen fit")
    F = list(rows(path))
    print(f"frozen fits {len(F)}; members {dict(C.Counter(r['member'] for r in F))}")

    def grp(r):
        weak = f(r["s_rel_fit"]) < 1e-7
        at = "1" in r["active"]
        return f"{r['member'] if r['member'] == 'F4' else 'other'}, {'weak' if weak else 'regular'}, {'at a bound' if at else 'interior'}"

    G = C.defaultdict(list)
    for r in F:
        G[grp(r)].append(r)
    print("| fits | n | tau = gap(fit, rich4): p10 / median / p90 / max | spectral over entrywise: median, max | gap(fit, rich5) / gap(fit, rich4): p10 / median / p90 | gap(fit, rich3) / gap(fit, rich4) | gap(rich4, rich5) / gap(fit, rich4): median, max |")
    print("|---|---|---|---|---|---|---|")
    for g in sorted(G):
        L = G[g]
        t = [f(r["gap|fit|rich4"]) for r in L]
        se = [f(r["gap|fit|rich4"]) / max(f(r["gap_entry_fit_rich4"]), 1e-300) for r in L]
        r5 = [f(r["gap|fit|rich5"]) / f(r["gap|fit|rich4"]) for r in L]
        r3 = [f(r["gap|fit|rich3"]) / f(r["gap|fit|rich4"]) for r in L]
        rr = [f(r["gap|rich4|rich5"]) / f(r["gap|fit|rich4"]) for r in L]
        pc = lambda v, p: f"{np.percentile(v, p):.2g}"
        print(f"| {g} | {len(L)} | {pc(t,10)} / {pc(t,50)} / {pc(t,90)} / {max(t):.2g} | {pc(se,50)}, {max(se):.2g} | {pc(r5,10)} / {pc(r5,50)} / {pc(r5,90)} | {pc(r3,10)} / {pc(r3,50)} / {pc(r3,90)} | {pc(rr,50)}, {max(rr):.2g} |")
    print("\nthe other estimates against rich4 (spectral, relative), all fits:")
    for col in ("gap|central6|rich4", "gap|backward8|rich4", "gap|fit|backward8"):
        print(f"  {col}: {q([f(r[col]) for r in F])}")
    return F


def classify_tables(cls_dir):
    S = [r for r in rows(f"{cls_dir}/classify.csv.gz") if r["fit"] != ""]
    print(f"\nscores with a fit record: {len(S)}")

    def val(r, qn, e="fit", p="native", t="prop"):
        return f(r[f"{qn}|{e}|{p}|{t}"])

    def ne(r, e="fit", p="native", t="prop", bcol="b80"):
        return val(r, "rho_g", e, p, t) > f(r[bcol])

    # 0. the replay's 145, reproduced on the three runs
    section("Check: the assessment's replay numbers from the full replay (three runs, tau 1e-7, b 2.4)")
    T = [r for r in S if r["run"] in THREE]
    print(f"scores of the three runs: {len(T)}")
    print(f"Q-c (fit) > 2.4: {sum(val(r,'rho_u',t='t7') > 2.4 for r in T)}; Q-c (rich4) > 2.4: {sum(val(r,'rho_u','rich4',t='t7') > 2.4 for r in T)}; "
          f"Q-g (fit) > 2.4: {sum(val(r,'rho_g',t='t7') > 2.4 for r in T)}; "
          f"rho_g <= 2.4 < rho_u (fit): {sum(val(r,'rho_g',t='t7') <= 2.4 < val(r,'rho_u',t='t7') for r in T)}")

    # 1. reproducibility across estimates
    section("Reproducibility across Jacobian estimates (native parametrisation; b = b(10 SE, 0.8) per setting)")
    ests = ("fit", "rich3", "rich4", "rich5", "central6", "backward8")
    print("| rule | tau | " + " | ".join(f"NE {e}" for e in ests) + " | scores whose class differs between any two estimates |")
    print("|---|---|" + "---|" * len(ests) + "---|")
    rules = {
        "Q-c: rho_u > b": lambda r, e, t: val(r, "rho_u", e, t=t) > f(r["b80"]),
        "Q-g: rho_g > b": lambda r, e, t: val(r, "rho_g", e, t=t) > f(r["b80"]),
        "flag 1 (low power): rho_f > b, Q-g evaluable": lambda r, e, t: val(r, "rho_g", e, t=t) <= f(r["b80"]) < val(r, "rho_f", e, t=t),
        "Q-f: qf > 1 SE": lambda r, e, t: val(r, "qf", e, t=t) > 1.0,
    }
    for name, rule in rules.items():
        for t in ("t7", "prop"):
            per = {e: [rule(r, e, t) for r in S] for e in ests}
            diff = sum(len({per[e][i] for e in ests}) > 1 for i in range(len(S)))
            print(f"| {name} | {t} | " + " | ".join(str(sum(per[e])) for e in ests) + f" | {diff} |")
    for name, rule in rules.items():
        per = {e: [rule(r, e, "prop") for r in S] for e in ("fit", "rich4", "rich5")}
        d = sum(per["fit"][i] != per["rich4"][i] for i in range(len(S)))
        print(f"  {name}, tau per fit: fit vs rich4 differ {d}; rich4 vs rich5 differ {sum(per['rich4'][i] != per['rich5'][i] for i in range(len(S)))}")
    # Q-g with tau = 10 gap
    for e in ("fit", "rich4"):
        print(f"  Q-g, tau = 10 x tau, {e}: NE {sum(val(r,'rho_g',e,t='prop10') > f(r['b80']) for r in S)} (tau as proposed: {sum(val(r,'rho_g',e,t='prop') > f(r['b80']) for r in S)})")
    rat = [val(r, "rho_g") / val(r, "rho_g", "rich4") for r in S if val(r, "rho_g") > 0 and val(r, "rho_g", "rich4") > 0]
    print(f"  rho_g fit / rho_g rich4 (tau per fit, both > 0): {q(rat)}")
    ru = [val(r, "rho_u") / val(r, "rho_u", "rich4") for r in S if val(r, "rho_u") > 0 and val(r, "rho_u", "rich4") > 0]
    print(f"  rho_u fit / rho_u rich4 (tau per fit, both > 0): {q(ru)}")
    nu = C.Counter((int(r["n_u|fit|native|prop"]), int(r["n_u|rich4|native|prop"])) for r in S)
    print(f"  unresolved directions (fit, rich4), tau per fit: {dict(nu)}")

    # 2. parametrisation
    section("Influence of the parametrisation (fit and rich4; b = b(10 SE, 0.8))")
    print("| estimate | tau | rule | native | box-scaled | linear (exp u) | class differs native vs box | native vs linear |")
    print("|---|---|---|---|---|---|---|---|")
    for e in ("fit", "rich4"):
        for t in ("t7", "prop"):
            for name, qn, test in (("Q-g", "rho_g", lambda r, p: val(r, "rho_g", e, p, t) > f(r["b80"])),
                                   ("flag 1", "rho_f", lambda r, p: val(r, "rho_g", e, p, t) <= f(r["b80"]) < val(r, "rho_f", e, p, t)),
                                   ("unresolved at all", "n_u", lambda r, p: val(r, "n_u", e, p, t) > 0)):
                c = {p: [test(r, p) for r in S] for p in ("native", "box", "lin")}
                print(f"| {e} | {t} | {name} | {sum(c['native'])} | {sum(c['box'])} | {sum(c['lin'])} | "
                      f"{sum(a != b for a, b in zip(c['native'], c['box']))} | {sum(a != b for a, b in zip(c['native'], c['lin']))} |")

    # 3. the second flag
    section("The second flag, 'unresolved width above the floor', candidates (Q-g evaluable; fit, native, tau per fit, b = b(10 SE, 0.8))")
    ev = [r for r in S if not ne(r)]
    targets = {
        "T_fit: rho_u(fit) > b": lambda r: val(r, "rho_u") > f(r["b80"]),
        "T_rich4: rho_u(rich4) > b": lambda r: val(r, "rho_u", "rich4") > f(r["b80"]),
        "T_any: rho_u > b by any estimate": lambda r: any(val(r, "rho_u", e) > f(r["b80"]) for e in ests),
        "T_all: rho_u > b by every estimate": lambda r: all(val(r, "rho_u", e) > f(r["b80"]) for e in ests),
    }
    for name, t in targets.items():
        print(f"{name}: {sum(t(r) for r in ev)} of {len(ev)} evaluable scores")
    cands = {
        "A(0.1): rho_g > 0.1 b": lambda r, e="fit": val(r, "rho_g", e) > 0.1 * f(r["b80"]),
        "A(0.01): rho_g > 0.01 b": lambda r, e="fit": val(r, "rho_g", e) > 0.01 * f(r["b80"]),
        "A(0.001): rho_g > 0.001 b": lambda r, e="fit": val(r, "rho_g", e) > 0.001 * f(r["b80"]),
        "B: qf > 1 SE": lambda r, e="fit": val(r, "qf", e) > 1.0,
        "D: any unresolved direction": lambda r, e="fit": val(r, "n_u", e) > 0,
        "A(0.1) or B": lambda r, e="fit": val(r, "rho_g", e) > 0.1 * f(r["b80"]) or val(r, "qf", e) > 1.0,
    }
    print("\n| candidate | flagged | finds T_fit | misses T_fit | finds T_rich4 | misses T_rich4 | finds T_any | misses T_any | flagged outside T_any | differs fit vs rich4 | differs across the six estimates |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for name, c in cands.items():
        fl = [c(r) for r in ev]
        line = [name, str(sum(fl))]
        for t in ("T_fit: rho_u(fit) > b", "T_rich4: rho_u(rich4) > b", "T_any: rho_u > b by any estimate"):
            tt = [targets[t](r) for r in ev]
            line += [str(sum(a and b for a, b in zip(fl, tt))), str(sum(b and not a for a, b in zip(fl, tt)))]
        tany = [targets["T_any: rho_u > b by any estimate"](r) for r in ev]
        line.append(str(sum(a and not b for a, b in zip(fl, tany))))
        line.append(str(sum(c(r, "fit") != c(r, "rich4") for r in ev)))
        line.append(str(sum(len({c(r, e) for e in ests}) > 1 for r in ev)))
        print("| " + " | ".join(line) + " |")
    # on the three runs at the assessment's definitions (tau 1e-7, b 2.4)
    T145 = [r for r in S if r["run"] in THREE and val(r, "rho_g", t="t7") <= 2.4 < val(r, "rho_u", t="t7")]
    print(f"\nthe 145 of the assessment (three runs, tau 1e-7, b 2.4): {len(T145)}")
    for name, c in (("A(0.1) at tau 1e-7", lambda r: val(r, "rho_g", t="t7") > 0.24),
                    ("A(0.01) at tau 1e-7", lambda r: val(r, "rho_g", t="t7") > 0.024),
                    ("B at tau 1e-7", lambda r: val(r, "qf", t="t7") > 1.0),
                    ("D at tau 1e-7", lambda r: val(r, "n_u", t="t7") > 0)):
        print(f"  {name}: finds {sum(c(r) for r in T145)}, misses {sum(not c(r) for r in T145)}")
    print("\nwhy A misses: T_fit scores among the evaluable by rho_g / b (fit, tau per fit):")
    tf = [val(r, "rho_g") / f(r["b80"]) for r in ev if targets["T_fit: rho_u(fit) > b"](r)]
    print(f"  {q(tf)}")

    # 4. the proposed rule on part 1, illustration only, with the N-i counting
    section("The proposed rule on part 1 (illustration only; fit, native, tau per fit, b = b(10 SE, 0.8); flag 2 = D)")
    allS = list(rows(f"{cls_dir}/classify.csv.gz"))
    by = C.defaultdict(list)
    nscore = C.Counter()
    for r in allS:
        by[(r["run"], int(r["seed"]))].append(r)
        if r["fit"] != "" and ne(r):
            nscore["not evaluable"] += 1
            continue
        nscore["evaluable"] += 1
        if r["fit"] != "":
            nscore["flag 1 (low power)"] += val(r, "rho_f") > f(r["b80"])
            nscore["flag 2 (unresolved width)"] += val(r, "n_u") > 0
            nscore["both flags"] += (val(r, "rho_f") > f(r["b80"])) and val(r, "n_u") > 0
    print(f"scores {len(allS)}: {dict(nscore)}")
    ne_runs = C.Counter(r["run"] for r in S if ne(r))
    print(f"not evaluable by run: {dict(ne_runs)}")
    print(f"not evaluable by member: {dict(C.Counter(r['member'] for r in S if ne(r)))}")
    return S, by


def counting(cls_dir, c1rows):
    """N-i on part 1 with the evaluable settings scored by C-1 (LU)."""
    section("N-i on part 1 (illustration only; evaluable settings scored by C-1; failure first; flag 2 = D)")
    allS = list(rows(f"{cls_dir}/classify.csv.gz"))
    assert len(allS) == len(c1rows)
    by = C.defaultdict(list)
    for r, c in zip(allS, c1rows):
        assert (r["run"], r["seed"], r["label"]) == (c["run"], c["seed"], c["label"])
        by[(r["run"], int(r["seed"]))].append((r, c))
    cats = C.Counter()
    flags = C.Counter()
    per_run = C.defaultdict(C.Counter)
    for (run, seed), L in by.items():
        ev_fail = ev_pass = nev = f1 = f2 = 0
        for r, c in L:
            val = lambda qn: f(r[f"{qn}|fit|native|prop"])
            if r["fit"] != "" and val("rho_g") > f(r["b80"]):
                nev += 1
                continue
            if f(c["d2_c1_lu"]) <= f(c["limit"]):
                ev_pass += 1
            else:
                ev_fail += 1
            if r["fit"] != "":
                f1 += val("rho_f") > f(r["b80"])
                f2 += val("n_u") > 0
        if ev_fail:
            cat = "failed"
        elif nev == 0:
            cat = "passed"
        elif ev_pass:
            cat = "partly not evaluable"
        else:
            cat = "wholly not evaluable"
        cats[cat] += 1
        per_run[run][cat] += 1
        per_run[run]["registered passed"] += all(f(c["d2_registered"]) <= f(c["limit"]) for _, c in L)
        for name, on in (("low-power flag", f1), ("unresolved-width flag", f2)):
            flags[f"sessions with the {name}"] += on > 0
            flags[f"{cat} sessions with the {name}"] += on > 0
    print(f"sessions {sum(cats.values())}: {dict(cats)}")
    for k, v in sorted(flags.items()):
        print(f"  {k}: {v}")
    print("runs with a not-evaluable category:")
    for run, c in per_run.items():
        if c["partly not evaluable"] or c["wholly not evaluable"]:
            print(f"  {run}: {dict(c)}")


def main() -> int:
    replay, c1path, cls_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    print("# Tables of the proposal for the bounds (Issue 648, step 3a); part 1 numbers illustrate only")
    c1rows = c1_tables(c1path)
    se_tables(replay)
    tau_tables(f"{cls_dir}/fits.csv.gz")
    classify_tables(cls_dir)
    counting(cls_dir, c1rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
