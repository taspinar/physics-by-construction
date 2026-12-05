"""The report of an evaluation: ``report.md`` and ``report.html`` with the
figures, written from ``run.json`` alone (F151; the plan's "The report and
the export", "Skills").

The first table is per task: the candidate's score with its median and
range over the repeats, its pass rate with the exact interval where the
family has a pass rule, the two comparisons beside it (baseline A, and
baseline B or, on the lab tasks, the additional reference run), the cost,
the failures, and the execution modes. **No line, row, heading, or figure
combines the scores of different tasks** (the owner's decision of
2026-12-04); sums of cost and counts of runs and failures are bookkeeping
and may be totalled. ``check_report`` is the structural check a test runs
on every report.

The HTML file is static and self-contained: no server, no script; the
figures are SVG inside it, each with its alt text and its table beside it.
Every status is a word, never a colour alone.
"""

import base64
import hashlib
import html
import io
import math
import re
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np
from matplotlib.figure import Figure

from pbc.authoring import FIGURE_COLOURS

FIGURES = (
    "fig-per-task",
    "fig-cost-against-correctness",
    "fig-sample-efficiency",
    "fig-failures",
)
PER_TASK_ID = "per-task"
PER_TASK_COLUMNS = (
    "Task",
    "Unit",
    "Kind",
    "Score",
    "Candidate: median [range], repeats",
    "Pass rate [95% interval]",
    "Baseline A",
    "Second comparison",
    "Cost",
    "Failures",
    "Modes",
)
# The columns every per-task row fills: the comparison, the interval, the
# cost, and the failures.
REQUIRED_COLUMNS = (
    "Candidate: median [range], repeats",
    "Pass rate [95% interval]",
    "Baseline A",
    "Second comparison",
    "Cost",
    "Failures",
)
# Words that would announce a score combined over tasks.
COMBINED = re.compile(
    r"\b(overall|composite|aggregate|combined score|average score|mean score"
    r"|total score|leaderboard rank)\b",
    re.IGNORECASE,
)

PLACEHOLDER_BANNER = (
    "Placeholder: the traces of this evaluation were written by a scripted"
    " policy, not a model. No model has been evaluated; the numbers show the"
    " evaluator working, not a candidate's ability."
)
LIMITS = (
    "An educational evaluation instrument for agents on a small public task"
    " set, not a benchmark of record and not a leaderboard. One candidate, few"
    " repeats, wide intervals. Public tasks may be known to a model. No test"
    " of a difference between the candidate and a baseline is made. Every"
    " score is per task; none is combined over tasks."
)


def fmt(value: Any) -> str:
    """A number in three significant digits; a dash for none."""
    if value is None:
        return "n/a"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, int):
        return str(value)
    if not math.isfinite(value):
        return "n/a"
    return f"{value:.3g}"


def _score(s: dict[str, Any]) -> str:
    if not s or s.get("n", 0) == 0:
        return "no score"
    if s["n"] == 1:
        return f"{fmt(s['median'])}, 1 run"
    return f"{fmt(s['median'])} [{fmt(s['low'])}, {fmt(s['high'])}], {s['n']} runs"


def _rate(r: dict[str, Any] | None) -> str:
    if r is None:
        return "no pass rule"
    if r["n"] == 0:
        return "no run decided"
    low, high = r["interval"]
    return f"{r['passes']} of {r['n']} [{fmt(low)}, {fmt(high)}]"


def _baseline(b: dict[str, Any] | None) -> str:
    if b is None:
        return "none"
    text = f"{b['name']}: {_score(b['score'])}"
    if b.get("rate") is not None:
        text += f"; passes {_rate(b['rate'])}"
    return text


def _cost(c: dict[str, Any]) -> str:
    text = f"{c['model_calls']} model calls, {c['tool_calls']} tool calls"
    if c.get("metered_runs"):
        text += (
            f"; {c['tokens_in']} tokens in, {c['tokens_out']} out,"
            f" EUR {fmt(c['cost_eur'])} ({c['metered_runs']} of {c['runs']} runs"
            " metered)"
        )
    else:
        text += "; tokens and EUR not recorded"
    return text


def _failures(f: dict[str, int]) -> str:
    if not f:
        return "none"
    return "; ".join(f"{k}: {v}" for k, v in sorted(f.items()))


def per_task_rows(data: dict[str, Any]) -> list[list[str]]:
    """The rows of the per-task table, one per unit, from ``run.json``."""
    rows = []
    for u in data["units"]:
        if "reference" in u["baselines"]:
            second = (
                u["baseline_b_label"]
                + ": "
                + _score(u["baselines"]["reference"]["score"])
            )
            rate = u["baselines"]["reference"].get("rate")
            if rate is not None:
                second += f"; passes {_rate(rate)}"
        else:
            second = _baseline(u["baselines"].get("B"))
        rows.append(
            [
                u["task"],
                u["unit"],
                u["kind"],
                u["score_name"]
                + (" (lower is better)" if u["lower_is_better"] else ""),
                _score(u["score"]),
                _rate(u["rate"]),
                _baseline(u["baselines"].get("A")),
                second,
                _cost(u["cost"]),
                _failures(u["failures"]),
                ", ".join(u["modes"]) or "none",
            ]
        )
    return rows


def _freeze(freeze: dict[str, Any] | None) -> str:
    if not freeze:
        return "not checked"
    return "; ".join([freeze["binding"], *freeze["problems"]])


def final_rows(data: dict[str, Any]) -> list[list[str]]:
    rows = []
    for f in data["finals"]:
        a = f["baselines"].get("A")
        second = f["baselines"].get("B") or f["baselines"].get("reference")
        rows.append(
            [
                f["task"],
                f["unit"],
                f"{f['version']}, {f['digest'][:12]}",
                f["status"],
                fmt(f["score"]),
                "no pass rule" if f["correct"] is None else fmt(f["correct"]),
                _baseline(a),
                _baseline(second),
                f["failure"],
                ", ".join(f["modes"]) or "none",
                f["sealed_note"],
                _freeze(f.get("freeze")),
            ]
        )
    return rows


FINAL_COLUMNS = (
    "Task",
    "Unit",
    "Frozen version, digest",
    "Status",
    "Score",
    "Passes",
    "Baseline A",
    "Second comparison",
    "Failure",
    "Modes",
    "Sealed instance",
    "Freeze",
)


def attempt_rows(data: dict[str, Any]) -> list[list[str]]:
    rows = []
    for a in data["attempts"]:
        cost = a["cost"]
        rows.append(
            [
                a["id"],
                a["status"],
                a["failure"],
                fmt(a["score"]),
                "no pass rule" if a["correct"] is None else fmt(a["correct"]),
                f"{a['probes']} of {a['budget']}",
                str(a["model_calls"]),
                str(a["tool_calls"]),
                "not recorded"
                if not isinstance(cost, dict)
                else f"{cost['input_tokens']} in, {cost['output_tokens']} out,"
                f" EUR {fmt(cost['cost_eur'])}",
                "; ".join(f"{k}: {v}" for k, v in a["events"].items() if v) or "none",
                ", ".join(a["modes"]) or "none",
            ]
        )
    return rows


ATTEMPT_COLUMNS = (
    "Attempt",
    "Status",
    "Failure class",
    "Score",
    "Passes",
    "Probes or measurements used",
    "Model calls",
    "Tool calls",
    "Tokens and EUR",
    "Events",
    "Modes",
)


def earlier_rows(data: dict[str, Any]) -> list[list[str]]:
    return [
        [
            e["task"],
            e["unit"],
            f"{e['lesson']}: {e['run']}",
            e["model"] or "n/a",
            e["recorded"] or "n/a",
            fmt(e["score"]),
            "no pass rule" if e["correct"] is None else fmt(e["correct"]),
            e["note"],
        ]
        for e in data["earlier"]
    ]


EARLIER_COLUMNS = (
    "Task",
    "Unit",
    "Lesson run",
    "Agent configuration (as recorded)",
    "Recorded",
    "Score",
    "Passes",
    "Note",
)


def adaptive_rows(data: dict[str, Any]) -> list[list[str]]:
    return [
        [u["task"], u["unit"], _baseline(u["baselines"]["adaptive"])]
        for u in data["units"]
        if "adaptive" in u["baselines"]
    ]


def access_rows(data: dict[str, Any]) -> list[list[str]]:
    return [
        [u["task"], u["unit"], u["withheld"], u["access"], u["prior"]]
        for u in data["units"]
    ]


ACCESS_COLUMNS = (
    "Task",
    "Unit",
    "Withheld from the candidate",
    "Hidden-value access in the run",
    "Possible prior knowledge of a public problem",
)

# ---------------------------------------------------------------------------
# Figures

ALT = {
    "fig-per-task": (
        "One small panel per task, stacked, each with its own horizontal score"
        " axis (logarithmic for the errors, from zero to one for the share of"
        " answers correct). In each panel three rows: the candidate as a round"
        " marker at its median with a line over the range of its repeats,"
        " baseline A as a square, and the second comparison as a triangle with"
        " a dashed line over its range. No panel combines tasks."
    ),
    "fig-cost-against-correctness": (
        "Two panels side by side on the same rows, one row per task. Left: the"
        " candidate's model calls per run as a round marker, and baseline A as a"
        " square at zero, since it uses no model. Right: the candidate's pass"
        " rate as a round marker with a line over its exact interval, and"
        " baseline A's pass rate as a square; for the two question tasks, which"
        " have no pass rule, the share of answers correct as a diamond."
    ),
    "fig-sample-efficiency": (
        "One panel per experiment task. Each shows, against the number of"
        " measurements on a linear axis, the evaluator's error on a logarithmic"
        " axis (for the frequency response the relative width of the interval"
        " of f0): the candidate's repeats as solid lines with round markers,"
        " baseline A dashed with squares, and the first random baseline dotted"
        " with triangles."
    ),
    "fig-failures": (
        "A grid with one row per task and one column per failure class; each"
        " cell holds the number of the candidate's development attempts of"
        " that class, written as a number, with an empty cell for zero."
    ),
}

CAPTIONS = {
    "fig-per-task": "Per task, the candidate's score over its repeats beside the"
    " baselines; each panel has its own scale and no panel combines tasks.",
    "fig-cost-against-correctness": "The model calls a run cost against what it"
    " achieved, per task; the baselines use no model.",
    "fig-sample-efficiency": "What the measurements had shown after each number"
    " of them: the evaluator's error of the public family fitted to the first"
    " readings (T7: the width of the interval of f0).",
    "fig-failures": "The failure classes of the candidate's development"
    " attempts, per task, as counts.",
}


def _figure(height: float, rows: int = 1, cols: int = 1):
    matplotlib.rcParams["svg.hashsalt"] = "testbench-report"
    matplotlib.rcParams["font.size"] = 9
    figure = Figure(figsize=(7.0, height), layout="constrained")
    axes = figure.subplots(rows, cols, squeeze=False)
    return figure, axes


def _svg(figure: Figure) -> str:
    buffer = io.StringIO()
    figure.savefig(buffer, format="svg", metadata={"Date": None})
    return buffer.getvalue()


def draw_per_task(data: dict[str, Any]) -> str:
    units = data["units"]
    figure, axes = _figure(max(1.15 * len(units), 2.0), len(units), 1)
    for ax, u in zip(axes[:, 0], units, strict=True):
        series = [
            ("candidate", u["score"], "o", "-", FIGURE_COLOURS[0]),
            (
                "A",
                (u["baselines"].get("A") or {}).get("score"),
                "s",
                "",
                FIGURE_COLOURS[1],
            ),
            (
                "B" if "B" in u["baselines"] else "ref.",
                (
                    (u["baselines"].get("B") or u["baselines"].get("reference")) or {}
                ).get("score"),
                "^",
                "--",
                FIGURE_COLOURS[2],
            ),
        ]
        values = []
        for y, (_label, s, marker, style, colour) in enumerate(series):
            if not s or s.get("n", 0) == 0:
                ax.text(
                    0.01, y, "no score", va="center", transform=ax.get_yaxis_transform()
                )
                continue
            if style and s["n"] > 1:
                ax.plot([s["low"], s["high"]], [y, y], linestyle=style, color=colour)
            ax.plot([s["median"]], [y], marker=marker, color=colour, linestyle="")
            values += [s["low"], s["high"]]
        ax.set_yticks(range(3), [lab for lab, *_ in series])
        ax.set_ylim(-0.6, 2.6)
        ax.invert_yaxis()
        positive = [v for v in values if v is not None and v > 0]
        if u["lower_is_better"] and positive:
            ax.set_xscale("log")
        elif not u["lower_is_better"]:
            ax.set_xlim(-0.02, 1.02)
        ax.set_title(
            f"{u['task']} {u['unit']}: {u['score_name']}", loc="left", fontsize=8
        )
    return _svg(figure)


def draw_cost(data: dict[str, Any]) -> str:
    """Two panels on shared task rows: the candidate's model calls per run
    (the baselines use none), and what the runs achieved, the pass rate
    with its exact interval (the questions: the share of answers
    correct)."""
    units = data["units"]
    figure, axes = _figure(0.34 * len(units) + 1.3, 1, 2)
    calls_ax, done_ax = axes[0]
    for i, u in enumerate(units):
        calls = u["cost"]["model_calls"] / max(u["repeats"], 1)
        calls_ax.plot([calls], [i], marker="o", color=FIGURE_COLOURS[0], linestyle="")
        calls_ax.plot([0], [i], marker="s", color=FIGURE_COLOURS[1], linestyle="")
        a = u["baselines"].get("A") or {}
        if u["rate"] is not None and u["rate"]["n"]:
            low, high = u["rate"]["interval"]
            done_ax.plot([low, high], [i, i], color=FIGURE_COLOURS[0])
            done_ax.plot(
                [u["rate"]["passes"] / u["rate"]["n"]],
                [i],
                marker="o",
                color=FIGURE_COLOURS[0],
                linestyle="",
            )
            rate = a.get("rate")
            if rate and rate["n"]:
                done_ax.plot(
                    [rate["passes"] / rate["n"]],
                    [i],
                    marker="s",
                    color=FIGURE_COLOURS[1],
                    linestyle="",
                )
        elif u["rate"] is None and u["score"]["n"]:
            done_ax.plot(
                [u["score"]["median"]],
                [i],
                marker="D",
                color=FIGURE_COLOURS[0],
                linestyle="",
            )
            if a.get("score", {}).get("n"):
                done_ax.plot(
                    [a["score"]["median"]],
                    [i],
                    marker="s",
                    color=FIGURE_COLOURS[1],
                    linestyle="",
                )
    labels = [f"{u['task']} {u['unit']}" for u in units]
    for ax in (calls_ax, done_ax):
        ax.set_ylim(len(units) - 0.5, -0.5)
        ax.grid(axis="y", linewidth=0.4)
    calls_ax.set_yticks(range(len(units)), labels, fontsize=7)
    done_ax.set_yticks(range(len(units)), [""] * len(units))
    calls_ax.set_xlabel("model calls per run (count); squares: baseline A, none")
    done_ax.set_xlabel(
        "pass rate with its interval (dimensionless);\ndiamonds: share of answers"
        " correct (no pass rule)"
    )
    calls_ax.set_xlim(left=-0.5)
    done_ax.set_xlim(-0.03, 1.03)
    return _svg(figure)


def _curves(data, unit):
    candidate = [
        a["curve"]
        for a in data["attempts"]
        if a["unit"] == unit and a["split"] == "development" and a["curve"]
    ]
    baselines = data["baselines"].get(unit, [])
    first = next((b["curve"] for b in baselines if b["role"] == "A" and b["curve"]), [])
    random = next(
        (
            b["curve"]
            for b in baselines
            if b["role"] in ("B", "reference") and b["curve"]
        ),
        [],
    )
    return candidate, first, random


def draw_efficiency(data: dict[str, Any]) -> str | None:
    units = [u for u in data["units"] if any(_curves(data, u["unit"]))]
    if not units:
        return None
    cols = 2
    rows = -(-len(units) // cols)
    figure, axes = _figure(2.0 * rows + 0.4, rows, cols)
    flat = axes.ravel()
    for ax, u in zip(flat, units, strict=False):
        candidate, first, random = _curves(data, u["unit"])
        for k, curve in enumerate(candidate):
            x, y = zip(*curve, strict=True)
            ax.plot(
                x,
                y,
                marker="o",
                linestyle="-",
                color=FIGURE_COLOURS[0],
                label="candidate" if k == 0 else None,
            )
        for curve, marker, style, colour, label in (
            (first, "s", "--", FIGURE_COLOURS[1], "A"),
            (random, "^", ":", FIGURE_COLOURS[2], "second"),
        ):
            if curve:
                x, y = zip(*curve, strict=True)
                ax.plot(x, y, marker=marker, linestyle=style, color=colour, label=label)
        ax.set_yscale("log")
        ax.set_title(f"{u['task']} {u['unit']}", loc="left", fontsize=8)
        ax.set_xlabel("measurements (count)")
        ax.set_ylabel(
            "relative width of f0 interval"
            if u["unit"] == "lab-frequency-response"
            else "held-out error (relative)"
        )
        ax.legend(fontsize=7, frameon=False)
    for ax in flat[len(units) :]:
        ax.set_visible(False)
    return _svg(figure)


def draw_failures(data: dict[str, Any]) -> str:
    from pbc.products.testbench.evaluate import FAILURE_CLASSES

    units = data["units"]
    classes = list(FAILURE_CLASSES)
    figure, axes = _figure(0.35 * len(units) + 1.9)
    ax = axes[0, 0]
    for i, u in enumerate(units):
        for j, c in enumerate(classes):
            n = u["failures"].get(c, 0)
            if n:
                ax.text(j, i, str(n), ha="center", va="center", fontsize=9)
    ax.set_xticks(range(len(classes)), classes, rotation=35, ha="right", fontsize=7)
    ax.set_yticks(
        range(len(units)), [f"{u['task']} {u['unit']}" for u in units], fontsize=7
    )
    ax.set_xlim(-0.5, len(classes) - 0.5)
    ax.set_ylim(len(units) - 0.5, -0.5)
    ax.set_xticks(np.arange(-0.5, len(classes)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(units)), minor=True)
    ax.grid(which="minor", linewidth=0.5)
    ax.tick_params(which="minor", length=0)
    return _svg(figure)


def figures(data: dict[str, Any]) -> dict[str, str]:
    found = {
        "fig-per-task": draw_per_task(data),
        "fig-cost-against-correctness": draw_cost(data),
        "fig-failures": draw_failures(data),
    }
    efficiency = draw_efficiency(data)
    if efficiency is not None:
        found["fig-sample-efficiency"] = efficiency
    return found


# ---------------------------------------------------------------------------
# Markdown


def _md_table(head, rows) -> list[str]:
    def cell(text: str) -> str:
        return str(text).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    return lines


def markdown(data: dict[str, Any], figure_files: dict[str, str]) -> str:
    c = data["candidate"]
    lines = [
        f"# Testbench evaluation: {c['name']}, version {c['version']}",
        "",
    ]
    if data["placeholder"]:
        lines += [f"**{PLACEHOLDER_BANNER}**", ""]
    lines += [
        f"What is evaluated: {data['what_is_evaluated']}.",
        "",
        f"Candidate digest {c['digest'][:16]}; provider {c['provider']}, model"
        f" {c['model']}; harness: {c['harness']}. Evaluator: {data['evaluator']}."
        f" Execution modes: {', '.join(data['execution_modes'])}.",
        "",
        LIMITS,
        "",
        "## Per task (development split)",
        "",
        "Each row is one task; nothing is summed or averaged across rows. The"
        " pass rate's interval is the exact (Clopper-Pearson) 95% interval; with"
        " so few repeats it is wide.",
        "",
        *_md_table(PER_TASK_COLUMNS, per_task_rows(data)),
        "",
    ]
    adaptive = adaptive_rows(data)
    if adaptive:
        lines += [
            "The lab tasks have no random baseline: their second comparison is"
            " an additional reference run of the same scripted route at another"
            " noise seed, which shows the variation of one fixed workflow; it is"
            " not an independent method. The physics lab's adaptive policy is"
            " shown beside them as the lab's own comparison:",
            "",
            *_md_table(("Task", "Unit", "Adaptive policy"), adaptive),
            "",
        ]
    lines += ["## The sealed final evaluation", ""]
    if data["finals"]:
        lines += [
            "The candidate was frozen by its digest before each sealed run; each"
            " sealed instance was scored once. The column Freeze says whether"
            " the sealed trace is bound to the freeze recorded at the time of"
            " the recording; a final that is not bound is invalid.",
            "",
            *_md_table(FINAL_COLUMNS, final_rows(data)),
            "",
            "Isolation, as it actually was:",
            "",
            *[f"- {s}" for s in data["isolation"]],
            "",
        ]
    else:
        lines += ["No unit of this evaluation has a final run.", ""]
    lines += ["## Figures", ""]
    for name, file in figure_files.items():
        lines += [f"![{ALT[name]}]({file})", "", f"*{CAPTIONS[name]}*", ""]
    lines += [
        "## Every attempt",
        "",
        *_md_table(ATTEMPT_COLUMNS, attempt_rows(data)),
        "",
        "## What the candidate could reach",
        "",
        *_md_table(ACCESS_COLUMNS, access_rows(data)),
        "",
    ]
    if data.get("conditions"):
        cond = data["conditions"]
        lines += [
            "## T1 and T2: the conditions",
            "",
            "Kept the same: " + "; ".join(cond["same"]) + ".",
            "",
            "Every remaining difference:",
            "",
            *[f"- {d}" for d in cond["differ"]],
            "",
        ]
    lines += [
        "## The candidate's own words (unverified)",
        "",
        "What the candidate wrote at the end of each run. It is not a score and"
        " no number of this report comes from it.",
        "",
        *[f"- {r['attempt']}: {r['text']}" for r in data["candidate_reports"]],
        "",
    ]
    if data["earlier"]:
        lines += [
            "## Earlier recorded runs of the lessons (other agent configurations),"
            " not the candidate",
            "",
            "Read in place from the lessons' fixtures and scored by the same"
            " evaluator, on the lessons' own instances. They show the evaluator"
            " working on real model runs of the same task families; they are"
            " not results of the candidate.",
            "",
            *_md_table(EARLIER_COLUMNS, earlier_rows(data)),
            "",
        ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# HTML

_STYLE = """
:root { --text: #1c1b19; --background: #faf8f3; --muted: #57606a; --link: #0047ab;
  --rule: #857f73; --surface: #f1ede4; --plate: #ffffff; --focus: #0047ab;
  --warning: #7a4100; --warning-surface: #fbf0dc; --night: #0f2240;
  --night-text: #faf8f3; --night-muted: #b4c2d9; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--background); color: var(--text);
  font: 1rem/1.55 system-ui, -apple-system, "Segoe UI", sans-serif;
  overflow-wrap: break-word; }
::selection { background: var(--night); color: var(--night-text); }
header { background: var(--night); color: var(--night-text);
  padding: 1.5rem 1rem 1.25rem; }
header .inner, main { max-width: 76rem; margin: 0 auto; }
header h1 { margin: 0 0 .5rem; font-size: 1.5rem; line-height: 1.25;
  font-weight: 650; }
header p { margin: .25rem 0; max-width: 72ch; }
header .scope { color: var(--night-muted); }
main { padding: 0 1rem 3rem; }
section { margin-top: 2.5rem; }
h2 { font-size: 1.2rem; margin: 0 0 .6rem; }
p, li { max-width: 72ch; }
.banner { background: var(--warning-surface); color: var(--warning);
  padding: .75rem 1rem; border: 1px solid var(--warning); font-weight: 600; }
table { border-collapse: collapse; width: 100%; font-variant-numeric: tabular-nums;
  background: var(--plate); font-size: .92rem; }
.caption { color: var(--muted); margin: 0; padding: 0 0 .4rem; }
th, td { text-align: left; vertical-align: top; padding: .4rem .55rem;
  border-bottom: 1px solid var(--rule); }
th { background: var(--surface); font-weight: 600; }
.scroll { overflow-x: auto; }
figure { margin: 1.5rem 0 0; }
figure img { max-width: 100%; height: auto; background: var(--plate);
  border: 1px solid var(--rule); }
figcaption { color: var(--muted); max-width: 72ch; margin-top: .4rem; }
a { color: var(--link); text-underline-offset: 3px; }
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
footer { max-width: 76rem; margin: 0 auto; padding: 1rem; color: var(--muted);
  border-top: 1px solid var(--rule); }
@media (max-width: 40rem) {
  .scroll table, .scroll tbody, .scroll tr, .scroll td { display: block; }
  .scroll thead { position: absolute; width: 1px; height: 1px; overflow: hidden;
    clip-path: inset(50%); white-space: nowrap; }
  .scroll tr { border-bottom: 2px solid var(--rule); padding: .4rem 0; }
  .scroll td { border: 0; padding: .2rem .6rem; }
  .scroll td::before { content: attr(data-label); display: block;
    color: var(--muted); font-size: .85rem; font-weight: 600; }
}
"""


def _e(value) -> str:
    return html.escape(str(value), quote=True)


def _table(caption: str, head, rows, ident: str | None = None) -> str:
    key = ident or "t-" + hashlib.sha256(caption.encode()).hexdigest()[:10]
    out = [
        f'<p class="caption" id="{key}-caption">{_e(caption)}</p>'
        f'<div class="scroll" role="region" tabindex="0"'
        f' aria-labelledby="{key}-caption">'
        f'<table id="{key}" aria-labelledby="{key}-caption"><thead><tr>'
    ]
    out += [f'<th scope="col">{_e(h)}</th>' for h in head]
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append(
            "<tr>"
            + "".join(
                f'<td data-label="{_e(h)}">{_e(c)}</td>'
                for h, c in zip(head, row, strict=True)
            )
            + "</tr>"
        )
    out.append("</tbody></table></div>")
    return "".join(out)


def _figure_html(name: str, svg: str) -> str:
    data = base64.b64encode(svg.encode()).decode()
    return (
        f'<figure id="{name}"><img src="data:image/svg+xml;base64,{data}"'
        f' alt="{_e(ALT[name])}"><figcaption>{_e(CAPTIONS[name])}</figcaption>'
        "</figure>"
    )


def page(data: dict[str, Any], svgs: dict[str, str]) -> str:
    c = data["candidate"]
    parts = [
        "<!DOCTYPE html>",
        '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>Testbench: {_e(c['name'])} {_e(c['version'])}</title>",
        f"<style>{_STYLE}</style></head><body>",
        '<header><div class="inner">',
        f"<h1>Testbench evaluation: {_e(c['name'])}, version {_e(c['version'])}</h1>",
        f"<p>What is evaluated: {_e(data['what_is_evaluated'])}.</p>",
        f'<p class="scope">Candidate digest {_e(c["digest"][:16])}; provider'
        f" {_e(c['provider'])}, model {_e(c['model'])}. Evaluator"
        f" {_e(data['evaluator'])}. Execution modes:"
        f" {_e(', '.join(data['execution_modes']))}.</p>",
        "</div></header><main>",
    ]
    if data["placeholder"]:
        parts.append(
            f'<section><p class="banner">{_e(PLACEHOLDER_BANNER)}</p></section>'
        )
    parts.append(f"<section><p>{_e(LIMITS)}</p></section>")
    parts.append("<section><h2>Per task (development split)</h2>")
    parts.append(
        _table(
            "One row per task; nothing is summed or averaged across rows. The"
            " pass rate's interval is the exact 95% interval.",
            PER_TASK_COLUMNS,
            per_task_rows(data),
            PER_TASK_ID,
        )
    )
    adaptive = adaptive_rows(data)
    if adaptive:
        parts.append(
            "<p>The lab tasks have no random baseline: their second comparison"
            " is an additional reference run of the same scripted route at"
            " another noise seed, not an independent method.</p>"
        )
        parts.append(
            _table(
                "The physics lab's adaptive policy, its own comparison",
                ("Task", "Unit", "Adaptive policy"),
                adaptive,
            )
        )
    parts.append("</section><section><h2>The sealed final evaluation</h2>")
    if data["finals"]:
        parts.append(
            _table(
                "Each sealed instance scored once, after the freeze",
                FINAL_COLUMNS,
                final_rows(data),
                "finals",
            )
        )
        parts.append(
            "<ul>" + "".join(f"<li>{_e(s)}</li>" for s in data["isolation"]) + "</ul>"
        )
    else:
        parts.append("<p>No unit of this evaluation has a final run.</p>")
    parts.append("</section><section><h2>Figures</h2>")
    parts += [_figure_html(name, svg) for name, svg in svgs.items()]
    parts.append("</section><section><h2>Every attempt</h2>")
    parts.append(
        _table(
            "Every attempt with its class and cost",
            ATTEMPT_COLUMNS,
            attempt_rows(data),
            "attempts",
        )
    )
    parts.append("</section><section><h2>What the candidate could reach</h2>")
    parts.append(
        _table("Withheld values and prior knowledge", ACCESS_COLUMNS, access_rows(data))
    )
    parts.append("</section>")
    if data.get("conditions"):
        cond = data["conditions"]
        parts.append("<section><h2>T1 and T2: the conditions</h2>")
        parts.append(f"<p>Kept the same: {_e('; '.join(cond['same']))}.</p>")
        parts.append(
            "<ul>" + "".join(f"<li>{_e(d)}</li>" for d in cond["differ"]) + "</ul>"
        )
        parts.append("</section>")
    parts.append(
        '<section id="candidate-words"><h2>The candidate\'s own words (unverified)</h2>'
    )
    parts.append(
        "<p>What the candidate wrote at the end of each run. It is not a score"
        " and no number of this report comes from it.</p><ul>"
        + "".join(
            f"<li>{_e(r['attempt'])}: {_e(r['text'])}</li>"
            for r in data["candidate_reports"]
        )
        + "</ul></section>"
    )
    if data["earlier"]:
        parts.append(
            "<section><h2>Earlier recorded runs of the lessons (other agent"
            " configurations), not the candidate</h2>"
            "<p>Read in place from the lessons' fixtures and scored by the same"
            " evaluator, on the lessons' own instances; not results of the"
            " candidate.</p>"
        )
        parts.append(
            _table(
                "The lessons' recorded runs",
                EARLIER_COLUMNS,
                earlier_rows(data),
                "earlier",
            )
        )
        parts.append("</section>")
    parts.append(
        "</main><footer>Written from run.json by pbc.products.testbench;"
        " static, no script.</footer></body></html>"
    )
    return "\n".join(parts) + "\n"


def write_report(data: dict[str, Any], out_dir: Path) -> dict[str, Path]:
    """Write ``report.md``, ``report.html``, and the figures' SVG files from
    ``data`` (the content of ``run.json``)."""
    svgs = figures(data)
    files = {}
    for name, svg in svgs.items():
        path = out_dir / f"{name}.svg"
        path.write_text(svg, encoding="utf-8")
        files[name] = path
    md = out_dir / "report.md"
    md.write_text(markdown(data, {n: f"{n}.svg" for n in svgs}), encoding="utf-8")
    page_path = out_dir / "report.html"
    page_path.write_text(page(data, svgs), encoding="utf-8")
    files.update({"report": md, "html": page_path})
    problems = check_report(page_path.read_text(encoding="utf-8"))
    if problems:
        raise ValueError(
            "the report fails its structural check: " + "; ".join(problems)
        )
    return files


# ---------------------------------------------------------------------------
# The structural check


def _cells(table_html: str) -> tuple[list[str], list[list[str]]]:
    head = [html.unescape(h) for h in re.findall(r"<th\b[^>]*>(.*?)</th>", table_html)]
    rows = [
        [html.unescape(c) for c in re.findall(r"<td\b[^>]*>(.*?)</td>", row)]
        for row in re.findall(r"<tr>(.*?)</tr>", table_html.split("</thead>", 1)[-1])
    ]
    return head, rows


def per_task_table(page_html: str) -> tuple[list[str], list[list[str]]] | None:
    """The head and rows of the per-task table of a report, None without it."""
    match = re.search(
        rf'<table id="{PER_TASK_ID}"[^>]*>(.*?)</table>', page_html, re.DOTALL
    )
    return None if match is None else _cells(match.group(1))


def check_report(page_html: str) -> list[str]:
    """The structural problems of a report: no per-task table; a column of
    the comparison, the interval, the cost, or the failures missing, or
    empty in a row; or any text that announces a score combined over
    tasks."""
    problems = []
    table = per_task_table(page_html)
    if table is None:
        problems.append("no per-task table")
    else:
        head, rows = table
        if not rows:
            problems.append("the per-task table has no row")
        for column in REQUIRED_COLUMNS:
            if column not in head:
                problems.append(f"the per-task table has no column {column!r}")
                continue
            k = head.index(column)
            empty = [r[1] for r in rows if len(r) <= k or not r[k].strip()]
            if empty:
                problems.append(f"rows without {column!r}: {', '.join(empty)}")
    # The candidate's own words are its, not the report's: a model may write
    # anything there, and they are shown labelled unverified.
    own = re.sub(
        r'<section id="candidate-words">.*?</section>', "", page_html, flags=re.DOTALL
    )
    text = re.sub(r"<[^>]+>", " ", re.sub(r'src="data:[^"]*"', "", own))
    for match in COMBINED.finditer(html.unescape(text)):
        problems.append(f"a score combined over tasks is announced: {match.group(0)!r}")
    return problems
