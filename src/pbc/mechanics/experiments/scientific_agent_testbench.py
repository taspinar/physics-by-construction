"""The experiment of the capstone "Scientific Agent Testbench" (AE7, F151).

It runs the product ``pbc.products.testbench`` as a learner runs it from
the command line (``products/testbench/WORKFLOW.md``):

- **the live evaluation, replayed**: ``evaluate`` on
  ``products/testbench/examples/evaluation-live.toml``, the 36 runs of the
  default candidate (claude-opus-5-5 through the physics lab's agent route)
  that the supervisor recorded on 2026-12-07, committed as replay traces at
  ``products/testbench/fixtures/`` with their metering file. The build calls
  no model: it re-executes every tool call, compares it with the recording,
  and recomputes every score, baseline, interval, and failure class;
- **one run shown in full**: the first development run of the frequency
  response (T7), replayed with its recorded messages labelled;
- **a regression found from the records**: version 1 of the scripted
  placeholder against version 2, which carries one deliberate defect on the
  spring (T6), both written now into a temporary directory and evaluated on
  the same tasks. These are scripted policies, not models.

Nothing is recorded, no provider is imported, and no key is read. Run it as
a program to write the figures and numbers of the page:

    uv run --locked --no-dev \\
        python -m pbc.mechanics.experiments.scientific_agent_testbench out
"""

import tempfile
import textwrap
from collections.abc import Mapping
from dataclasses import replace
from functools import partial
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.ticker import LogLocator, NullFormatter

from pbc.agents.display import RunDisplay
from pbc.agents.replay import load_recording
from pbc.authoring import FIGURE_COLOURS, ClosedRecording
from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.evidence.robustness import success_interval
from pbc.experiment import Experiment, main
from pbc.figure_language import LEGEND_ROW, figsize, figure_style, finish
from pbc.products.testbench import evaluate, record, regression, report, tasks
from pbc.products.testbench.tasks import DEVELOPMENT, EXAMPLES

# region: live
LIVE_EVALUATION = EXAMPLES / "evaluation-live.toml"
PLACEHOLDER_EVALUATION = EXAMPLES / "evaluation.toml"
# The run shown in full: short, and every one of its calls admitted.
SHOWN = ("lab-frequency-response", 1)
# endregion: live

# region: regression
# The tasks of the regression check: the first variant of the spring (T6),
# where version 2 carries its defect, and two tasks where it carries none.
REGRESSION_UNITS = ("questions-text", "discovery-projectile", "spring-repeated")
# endregion: regression

# The 36 runs of the live evaluation, made once through the provider's API and
# closed: the testbench refuses to record them again, so the page's last
# section names no live command (Issue #763).
CLOSED_RECORDING = ClosedRecording(
    directory=REPOSITORY_ROOT / "products/testbench/fixtures",
    pattern="live-*-[0-9].json",
    provider="anthropic",
    guide="products/testbench/README.md",
)
# The lessons whose earlier model sessions the page replays: AE2 and AE5.
AE2 = REPOSITORY_ROOT / "site/lessons/agents-llm/12-interactive-discovery-benchmarks"
AE5 = (
    REPOSITORY_ROOT
    / "site/lessons/agents-llm/23-robustness-and-statistical-uncertainty"
)
FIXTURE_PAGES = (AE2, AE5)

# The two hidden-world experiments, the units the page's count of
# zero-error development runs is stated for.
HIDDEN_WORLD = ("discovery-projectile", "discovery-central-force")
# The floor of the error axis, where an error of exactly zero is drawn.
ZERO_FLOOR = 1e-7
# The exercise: the lowest bound of a pass rate it asks to exceed.
EXERCISE_BOUND = 0.5
# The height of one row of two task panels, in inches.
PANEL_HEIGHT = 1.6


# -- the live evaluation, replayed ---------------------------------------------


def live(out: Path, baselines: dict | None = None) -> dict[str, Any]:
    """The export of the live evaluation, evaluated now from the committed
    traces, with the lessons' earlier recorded runs."""
    return evaluate.evaluate(
        evaluate.load_config(LIVE_EVALUATION), out, earlier=True, baselines=baselines
    )


def shown_run(unit_id: str, repeat: int) -> RunDisplay:
    """One development run of the live evaluation, replayed through the
    harness, with its recorded messages labelled (ADR 004)."""
    config = evaluate.load_config(LIVE_EVALUATION)
    unit = tasks.UNITS[unit_id]
    development, _ = evaluate.instances(
        config, tasks.load_sealed(config.sealed), unit_id
    )
    instance = next(i for i in development if i.repeat == repeat)
    path = config.fixtures / evaluate.fixture_name(
        config.prefix, unit_id, DEVELOPMENT, repeat
    )
    _, transcript, _ = evaluate.replay_attempt(
        unit, instance, path, evaluate.load_metering(config.metering)
    )
    if transcript is None:
        raise ValueError(f"{path.name} did not replay")
    return RunDisplay(load_recording(path), transcript)


# -- a regression between two versions, from the records ------------------------


def versions(
    base: Path, baselines: dict | None = None
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Version 1 and version 2 of the scripted placeholder on
    ``REGRESSION_UNITS``, written into ``base`` and evaluated. They run on
    the live evaluation's instances, so ``baselines`` can be the live
    evaluation's, computed once."""
    config = evaluate.load_config(PLACEHOLDER_EVALUATION)
    found = []
    for version, defect in (("1", False), ("2", True)):
        directory = base / f"v{version}"
        directory.mkdir(parents=True)
        candidate = directory / "candidate.toml"
        candidate.write_text(
            config.candidate.read_text().replace(
                'version = "1"', f'version = "{version}"'
            )
        )
        copy = replace(config, fixtures=directory / "fixtures", candidate=candidate)
        record.write_placeholders(copy, units=REGRESSION_UNITS, defect=defect)
        found.append(
            evaluate.evaluate(
                copy,
                directory / "out",
                earlier=False,
                units=REGRESSION_UNITS,
                baselines=baselines,
                # The comparison reads the returned records; no report.
                with_report=False,
            )
        )
    return found[0], found[1]


# -- the baselines, computed beside the replays --------------------------------


class _Ahead(dict):
    """Baselines by their key in ``evaluate.baselines_of``; one that a
    worker process is still computing is waited for when it is read."""

    def __getitem__(self, key):
        from concurrent.futures import Future

        found = super().__getitem__(key)
        if isinstance(found, Future):
            found = found.result()
            self[key] = found
        return found


class BaselinesAhead:
    """``with BaselinesAhead(config) as shared``: a dictionary of baselines
    for ``evaluate(..., baselines=shared)``, whose every entry of
    ``config``'s evaluation (of ``units``, by default all) is computed in
    ``workers`` other processes (by default as many as this process may
    use) while the block replays the candidate's runs, so the render of the
    page waits only for a baseline not yet done. Each is computed by the
    product's own code from its instance alone (``evaluate.baseline_job``),
    so the values are those computed one after the other. The product
    imports no process module (``tests/unit/test_products_boundary.py``);
    the workers are this page's. After the block every entry is
    computed."""

    def __init__(self, config, workers: int | None = None, units=None):
        import os

        self.jobs = evaluate.baseline_jobs(config, units)
        self.workers = workers or os.process_cpu_count() or 1
        self.shared = _Ahead()
        self.pool = None

    def __enter__(self) -> dict:
        import multiprocessing
        from concurrent.futures import ProcessPoolExecutor

        if self.workers <= 1 or len(self.jobs) <= 1:
            return self.shared
        # The workers are forked from one server that has imported the
        # evaluator once, instead of each importing it again; where there is
        # no such server (Windows), each worker imports it.
        if "forkserver" in multiprocessing.get_all_start_methods():
            context = multiprocessing.get_context("forkserver")
            context.set_forkserver_preload([evaluate.__name__])
        else:
            context = multiprocessing.get_context("spawn")
        self.pool = ProcessPoolExecutor(
            min(self.workers, len(self.jobs)), mp_context=context
        )
        # The lab tasks' baselines run whole campaigns, the longest: first.
        for key, job in sorted(
            self.jobs,
            key=lambda j: not isinstance(tasks.UNITS[j[1][2]], tasks.LabUnit),
        ):
            self.shared[key] = self.pool.submit(evaluate.baseline_job, job)
        return self.shared

    def __exit__(self, kind, error, trace) -> None:
        if self.pool is None:
            return
        if error is not None:
            self.pool.shutdown(cancel_futures=True)
            return
        with self.pool:
            # Reading an entry waits for its worker and keeps its value.
            self.shared.update({key: self.shared[key] for key in self.shared})


# -- tables and numbers --------------------------------------------------------


def _range(score: Mapping[str, Any] | None) -> str:
    if not score or not score.get("n"):
        return "no score"
    median = report.fmt(score["median"])
    if score["n"] == 1:
        return median
    return f"{median} [{report.fmt(score['low'])}, {report.fmt(score['high'])}]"


def _second(unit: Mapping[str, Any]) -> Mapping[str, Any] | None:
    baselines = unit["baselines"]
    return baselines.get("B") or baselines.get("reference")


def development_table(experiment: Experiment, data: Mapping[str, Any]) -> None:
    rows = []
    for u in data["units"]:
        a, b = u["baselines"].get("A"), _second(u)
        rows.append(
            (
                u["task"],
                u["unit"],
                u["score_name"]
                + (" (lower is better)" if u["lower_is_better"] else ""),
                f"{_range(u['score'])}, {u['completed']} of {u['repeats']} scored",
                report._rate(u["rate"]),
                f"{a['name']}: {_range(a['score'])}" if a else "none",
                f"{b['name']}: {_range(b['score'])}" if b else "none",
            )
        )
    experiment.table(
        "ae7-development",
        rows,
        [
            ("task", "", ""),
            ("unit", "", ""),
            ("score", "", ""),
            ("candidate: median [range]", "", ""),
            ("pass rate [exact 95% interval]", "", ""),
            ("baseline A", "", ""),
            ("second comparison", "", ""),
        ],
        "The candidate's development runs per task, each row on its own"
        " scale, beside the two comparisons of that task, all recomputed by"
        " the evaluator from the replayed runs. Nothing is combined over rows.",
    )


def cost_table(experiment: Experiment, data: Mapping[str, Any]) -> None:
    rows = []
    for u in data["units"]:
        c = u["cost"]
        rows.append(
            (
                u["task"],
                u["unit"],
                c["runs"],
                c["model_calls"],
                c["tool_calls"],
                c["tokens_in"],
                c["tokens_out"],
                c["cost_eur"],
                report._failures(u["failures"]),
            )
        )
    experiment.table(
        "ae7-cost",
        rows,
        [
            ("task", "", ""),
            ("unit", "", ""),
            ("runs", "", "d"),
            ("model calls", "", "d"),
            ("tool calls", "", "d"),
            ("tokens in", "", "d"),
            ("tokens out", "", "d"),
            ("cost", "EUR", ".3f"),
            ("failure classes (runs)", "", ""),
        ],
        "The cost and the failures of the development runs per task: calls"
        " counted by the evaluator from the traces, tokens and EUR from the"
        " recording's metering file at the recorder's prices.",
    )


def sealed_table(experiment: Experiment, data: Mapping[str, Any]) -> None:
    rows = []
    for f in data["finals"]:
        a = f["baselines"].get("A")
        passes = (
            "no pass rule"
            if f["correct"] is None
            else ("yes" if f["correct"] else "no")
        )
        rows.append(
            (
                f["task"],
                f["unit"],
                f["status"],
                report.fmt(f["score"]),
                passes,
                f"{a['name']}: {_range(a['score'])}" if a else "none",
                f["freeze"]["binding"],
            )
        )
    experiment.table(
        "ae7-sealed",
        rows,
        [
            ("task", "", ""),
            ("unit", "", ""),
            ("status", "", ""),
            ("score", "", ""),
            ("passes", "", ""),
            ("baseline A on the sealed instance", "", ""),
            ("freeze", "", ""),
        ],
        "The sealed final runs: one run per task of the frozen candidate on a"
        " new instance, scored once, each bound to the freeze recorded"
        " between the development and the sealed runs.",
    )


def earlier_table(experiment: Experiment, data: Mapping[str, Any]) -> None:
    rows = [
        (e["task"], e["unit"], f"{e['lesson']}: {e['run']}", e["model"], e["score"])
        for e in data["earlier"]
    ]
    experiment.table(
        "ae7-earlier",
        [(t, u, r, c, report.fmt(s)) for t, u, r, c, s in rows],
        [
            ("task", "", ""),
            ("unit", "", ""),
            ("lesson run", "", ""),
            ("agent configuration, as recorded", "", ""),
            ("score", "", ""),
        ],
        "Earlier model sessions of the lessons, read in place and scored by the"
        " same evaluator: other agent configurations on the lessons' own"
        " instances, not the candidate.",
    )


def regression_table(experiment: Experiment, comparison) -> None:
    rows = []
    for u in comparison.units:
        rows.append(
            (
                u.task,
                u.unit,
                regression._passes(u.passes[0], u.runs[0]),
                regression._passes(u.passes[1], u.runs[1]),
                regression._num(u.change),
                "; ".join(u.reasons) if u.reasons else "none",
            )
        )
    experiment.table(
        "ae7-regression",
        rows,
        [
            ("task", "", ""),
            ("unit", "", ""),
            ("version 1 passes", "", ""),
            ("version 2 passes", "", ""),
            ("change of the mean score", "", ""),
            ("regression found", "", ""),
        ],
        "Two versions of the scripted placeholder compared from their"
        " records, task by task; version 2 carries one deliberate defect on"
        " the spring. Scripted policies, not models.",
    )


def numbers(experiment: Experiment, data: Mapping[str, Any]) -> None:
    attempts = data["attempts"]
    costs = [a["cost"] for a in attempts if isinstance(a["cost"], dict)]
    development = [a for a in attempts if a["split"] == DEVELOPMENT]
    experiment.number("runs", len(attempts))
    experiment.number("development-runs", len(development))
    experiment.number("sealed-runs", len(data["finals"]))
    experiment.number("tasks", len({u["task"] for u in data["units"]}))
    experiment.number("units", len(data["units"]))
    experiment.number("metered-runs", len(costs))
    experiment.number("total-eur", sum(c["cost_eur"] for c in costs), ".2f")
    experiment.number("tokens-in", sum(c["input_tokens"] for c in costs), ",d")
    experiment.number("tokens-out", sum(c["output_tokens"] for c in costs), ",d")
    pilot = next(a for a in attempts if a["id"] == "questions-text-development-1")
    experiment.number("pilot-eur", pilot["cost"]["cost_eur"], ".3f")
    experiment.number("model-calls", sum(a["model_calls"] for a in attempts), "d")
    experiment.number("tool-calls", sum(a["tool_calls"] for a in attempts), "d")
    statuses: dict[str, int] = {}
    for a in development:
        statuses[a["status"]] = statuses.get(a["status"], 0) + 1
    experiment.number("development-completed", statuses.get("completed", 0))
    experiment.number("development-failed", statuses.get("failed", 0))
    experiment.number("invalid", sum(a["status"] == "invalid" for a in attempts))
    refused = sum(a["events"].get("refused by the harness", 0) for a in attempts)
    with_refusal = sum(
        a["events"].get("refused by the harness", 0) > 0 for a in attempts
    )
    experiment.number("refused-calls", refused)
    experiment.number("runs-with-refusal", with_refusal)
    experiment.number(
        "bound-finals",
        sum(
            f["freeze"]["binding"] == "bound to the recorded freeze"
            for f in data["finals"]
        ),
    )
    experiment.number("candidate-digest", data["candidate"]["digest"][:12])
    experiment.number("earlier-runs", len(data["earlier"]))
    units = {u["unit"]: u for u in data["units"]}
    for name in ("questions-text", "questions-pictures"):
        experiment.number(f"{name}-median", units[name]["score"]["median"], ".3f")
    floor = units["questions-text"]["baselines"]["A"]["score"]["median"]
    chance = units["questions-text"]["baselines"]["B"]["score"]["median"]
    experiment.number("questions-floor", floor, ".3f")
    experiment.number("questions-chance", chance, ".3f")
    experiment.number("zero-error-runs", len(zero_error_runs(development)))


def zero_error_runs(development: list[Mapping[str, Any]]) -> list[str]:
    """The development runs with an error of exactly zero on the two
    hidden-world experiments, and on no other unit: the page states the
    count for those two tasks only."""
    return [
        a["id"] for a in development if a["unit"] in HIDDEN_WORLD and a["score"] == 0
    ]


# -- the figure ------------------------------------------------------------------


def _shown(value: float, lower_is_better: bool) -> float:
    return max(value, ZERO_FLOOR) if lower_is_better else value


def draw_per_task(data: Mapping[str, Any]) -> Figure:
    """One panel per unit, each on its own axis: the candidate's
    development runs as dots, its sealed final as a star, baseline A as a
    square, and the second comparison as a triangle with its range."""
    units = data["units"]
    finals = {f["unit"]: f for f in data["finals"]}
    runs: dict[str, list[float]] = {}
    for a in data["attempts"]:
        if a["split"] == DEVELOPMENT and a["score"] is not None:
            runs.setdefault(a["unit"], []).append(a["score"])
    colour_c, colour_a, colour_b = (
        FIGURE_COLOURS[0],
        FIGURE_COLOURS[1],
        FIGURE_COLOURS[2],
    )
    with figure_style():
        width, _ = figsize("line")
        rows = (len(units) + 1) // 2
        fig, axes = plt.subplots(
            rows,
            2,
            figsize=(width, PANEL_HEIGHT * rows + 4 * LEGEND_ROW),
            squeeze=False,
        )
        fig.get_layout_engine().set(wspace=0.12)
        for ax in axes.flat[len(units) :]:
            ax.set_axis_off()
        for i, (ax, u) in enumerate(zip(axes.flat, units, strict=False)):
            lower = u["lower_is_better"]
            a, b = u["baselines"].get("A"), _second(u)
            for value in runs.get(u["unit"], []):
                ax.plot(_shown(value, lower), 0, "o", color=colour_c, alpha=0.8)
            final = finals.get(u["unit"])
            if final and final["score"] is not None:
                ax.plot(
                    _shown(final["score"], lower),
                    0.0,
                    "*",
                    color=colour_c,
                    markersize=12,
                    markerfacecolor="none",
                )
            for y, baseline, marker, colour, style in (
                (1, a, "s", colour_a, ":"),
                (2, b, "^", colour_b, "--"),
            ):
                s = (baseline or {}).get("score")
                if not s or not s.get("n"):
                    continue
                if s["n"] > 1:
                    ax.plot(
                        [_shown(s["low"], lower), _shown(s["high"], lower)],
                        [y, y],
                        linestyle=style,
                        color=colour,
                    )
                ax.plot(_shown(s["median"], lower), y, marker, color=colour)
            if lower:
                ax.set_xscale("log")
                ax.xaxis.set_major_locator(LogLocator(numticks=4))
                ax.xaxis.set_minor_formatter(NullFormatter())
                scale = "relative error"
            else:
                ax.set_xlim(-0.05, 1.05)
                ax.set_xticks([0, 0.5, 1])
                scale = "share correct"
            ax.set_yticks([0, 1, 2], ["cand.", "A", "2nd"] if i % 2 == 0 else [])
            ax.set_ylim(2.6, -0.6)
            name = textwrap.fill(u["unit"], 18, break_on_hyphens=True)
            ax.set_title(f"{u['task']}: {scale}\n{name}", loc="left")
        handles = [
            plt.Line2D(
                [],
                [],
                marker="o",
                linestyle="",
                color=colour_c,
                label="candidate, development run",
            ),
            plt.Line2D(
                [],
                [],
                marker="*",
                linestyle="",
                color=colour_c,
                markerfacecolor="none",
                markersize=11,
                label="candidate, sealed final",
            ),
            plt.Line2D(
                [], [], marker="s", linestyle=":", color=colour_a, label="baseline A"
            ),
            plt.Line2D(
                [],
                [],
                marker="^",
                linestyle="--",
                color=colour_b,
                label="second comparison, range over its runs",
            ),
        ]
        fig.legend(handles=handles, loc="outside lower center", ncols=1)
    return finish(fig)


def repeats_for(bound: float) -> int:
    """The fewest repeats, all passing, whose exact 95% interval of the pass
    rate lies above ``bound``."""
    n = 1
    while success_interval(n, n)[0] <= bound:
        n += 1
    return n


def exercise(experiment: Experiment, data: Mapping[str, Any]) -> None:
    """The exercise on repeats: how many would make the interval useful,
    and what they would cost at the metered cost of the task's runs. The
    passes and the interval are the evaluator's, from the task's row."""
    unit = next(u for u in data["units"] if u["unit"] == "discovery-projectile")
    n = repeats_for(EXERCISE_BOUND)
    rate = unit["rate"]
    low, high = rate["interval"]
    per_run = unit["cost"]["cost_eur"] / unit["cost"]["metered_runs"]
    experiment.number("exercise-bound", EXERCISE_BOUND, "g")
    experiment.number("projectile-passes", rate["passes"])
    experiment.number("projectile-runs", rate["n"])
    experiment.number("projectile-rate-low", low, ".3f")
    experiment.number("projectile-rate-high", high, ".3f")
    experiment.number("repeats-needed", n)
    experiment.number("repeats-needed-low", success_interval(n, n)[0], ".3f")
    experiment.number("one-fewer-low", success_interval(n - 1, n - 1)[0], ".3f")
    experiment.number("projectile-eur-per-run", per_run, ".3f")
    experiment.number("repeats-needed-eur", n * per_run, ".2f")


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        # The baselines are computed in other processes while the
        # evaluations replay the runs; both versions run on the live
        # evaluation's instances, so they find them too.
        config = evaluate.load_config(LIVE_EVALUATION)
        with BaselinesAhead(config) as shared:
            data = live(base / "live", shared)
            first, second = versions(base / "versions", shared)
    development_table(experiment, data)
    cost_table(experiment, data)
    sealed_table(experiment, data)
    earlier_table(experiment, data)
    numbers(experiment, data)
    exercise(experiment, data)
    comparison = regression.compare(first, second)
    regression_table(experiment, comparison)
    experiment.number(
        "regressions", " and ".join(sorted(comparison.regressions)) or "none"
    )
    experiment.number("regression-k", comparison.k, "g")
    experiment.display("live-run", shown_run(*SHOWN))
    experiment.number("t1-t2-differences", len(data["conditions"]["differ"]))
    experiment.figure("fig-testbench-per-task", partial(draw_per_task, data))
    return experiment


if __name__ == "__main__":
    main(run)
