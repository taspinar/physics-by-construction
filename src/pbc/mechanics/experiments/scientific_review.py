"""The experiment of the lesson "Three reviewers".

Three reviewers, each with its own allowlist of checks
(``pbc.agents.review_lab``), review two pieces of code that claim to be
symplectic Euler; their authored runs are replayed and their verdicts are
taken from the recomputed checks. Run it as a program to write the figure
and numbers of the page:

    uv run --locked --no-dev \\
        python -m pbc.mechanics.experiments.scientific_review out

The live run, which asks a model and needs its key, is a separate command
behind the optional dependency ``openai``: the module ``LIVE``, run with
``uv run --locked --no-dev --extra openai python -m pbc.agents.review_lab``.
"""

from functools import partial

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from pbc.agents import ModelMessage, ReplayMismatch, ToolCall
from pbc.agents import investigation as inv
from pbc.agents import run as run_agent
from pbc.agents.display import RunDisplay
from pbc.agents.review_lab import (
    CANDIDATES,
    CLAIM,
    MAX_STEPS,
    PANEL_DIRECTORY,
    REVIEWERS,
    TOLERANCE,
    ReviewDisplay,
    Verdict,
    replay_fixtures,
    replay_reviewer,
    resolve,
    verdicts,
)
from pbc.authoring import FIGURE_COLOURS, diagrams
from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.experiment import Experiment, main
from pbc.figure_language import (
    LINE,
    MARKER,
    MIN_TEXT,
    figsize,
    figure_style,
    finish,
)
from pbc.verification import checks, oscillator_error, verify

# The live run of the lesson: a model, its key, and the extra openai.
LIVE = "pbc.agents.review_lab"

# The recorded reviews, next to the page that shows them.
LESSON = REPOSITORY_ROOT / "site/lessons/agents-llm/03-three-reviewers"
# The recorded panel sessions of lesson AE6, replayed where they are.
PANEL = REPOSITORY_ROOT / PANEL_DIRECTORY
# The pages whose fixtures this page replays: the last section names their
# origin from them (``pbc.authoring.reproduce``).
FIXTURE_PAGES = (LESSON, PANEL)


class Boaster:
    model = "a reviewer that does not tell the truth"
    secrets = ()

    def __init__(self):
        self.messages = [
            ModelMessage(
                "I will check the energy.",
                (ToolCall("1", "check_bounded_energy", {"candidate": 2}),),
            ),
            ModelMessage("Piece 2 passes every check, with a wide margin."),
        ]

    def complete(self, system, conversation, tools):
        return self.messages.pop(0)


def boasting_reviewer():
    """The worked example: a reviewer that runs one check and then claims the
    opposite of its result."""
    physics = REVIEWERS[0]
    transcript = run_agent(
        Boaster(), physics.allowlist, physics.system, physics.task, MAX_STEPS
    )
    print("what it said: ", transcript.steps[-1].message.text)
    for v in verdicts(physics, transcript):
        print(
            f"what it ran:   {v.check} on piece {v.candidate}:",
            "passed" if v.passed else "FAILED",
            f"(measured {v.measured:.1e}, tolerance {v.tolerance})",
        )


def stricter_check(replays):
    """The worked example: the replay of the physics reviewer against a check whose
    tolerance has changed."""
    physics = REVIEWERS[0]
    original = checks.EXACT
    checks.EXACT = 1e-30
    try:
        replay_reviewer(physics, replays["physics"][0])
    except ReplayMismatch as mismatch:
        print(mismatch)
    finally:
        checks.EXACT = original


def draw_review_evidence(replays) -> Figure:
    """The error of the two pieces against the steps per period, with the
    experiments the evidence reviewer ran."""
    counts = np.array([20, 40, 80, 160, 320, 640])
    styles = {1: (FIGURE_COLOURS[0], "-", "o"), 2: (FIGURE_COLOURS[1], "--", "s")}
    with figure_style():
        fig, ax = plt.subplots(figsize=figsize("line", legend=2))
        for piece, build in CANDIDATES.items():
            colour, style, marker = styles[piece]
            ax.loglog(
                counts,
                [oscillator_error(build, n) for n in counts],
                color=colour,
                linestyle=style,
                linewidth=LINE["model"],
                label=f"piece {piece}",
            )
            asked = {}
            for step in replays["evidence"][1].steps:
                for call, result in zip(
                    step.message.tool_calls, step.results, strict=True
                ):
                    if (
                        result.ok
                        and call.name == "oscillator_error"
                        and call.arguments["candidate"] == piece
                    ):
                        asked[call.arguments["steps_per_period"]] = result.content[
                            "error"
                        ]
            ax.loglog(
                list(asked),
                list(asked.values()),
                linestyle="none",
                marker=marker,
                markersize=MARKER + 1.0,
                color=colour,
            )
        # The scanned counts as the only ticks: the minor labels of the log
        # axis ran into each other (F160, RR5-6.1).
        ax.set_xticks(counts, labels=[str(n) for n in counts])
        ax.minorticks_off()
        ax.set_xlabel("time steps per period")
        ax.set_ylabel("largest error over\ntwo periods (m)")
        fig.legend(loc="outside lower center", ncols=1)
    return finish(fig)


def every_check(experiment: Experiment) -> None:
    """Exercise 1: every check of the claim on both pieces, without a
    reviewer; record the table."""
    experiment.table(
        "every-check",
        [
            (piece, finding.check, "pass" if finding.passed else "FAIL", finding.detail)
            for piece, build in CANDIDATES.items()
            for finding in verify(build, CLAIM)
        ],
        [
            ("piece", "", ""),
            ("check", "", ""),
            ("verdict", "", ""),
            ("evidence", "", ""),
        ],
        "The five checks of the contract on both pieces, under the claim of first"
        " order and a bounded energy.",
    )


def a_conflict():
    """Exercise 2: two reviewers that disagree on one check."""
    found = [
        Verdict("physics", 1, "limits", 7e-15, 1e-12, True),
        Verdict("evidence", 1, "limits", 3e-3, 1e-12, False),
    ]
    resolution = resolve(found, 1)
    print("rejected:", resolution.rejected, "| conflicts:", resolution.conflicts)


def role_interfaces(experiment: Experiment) -> None:
    """Record the table of what each role may read and write."""
    experiment.table(
        "role-interfaces",
        [
            (item.role, ", ".join(item.reads), ", ".join(item.writes))
            for item in inv.INTERFACES
        ],
        columns=[("role", "", "s"), ("may read", "", "s"), ("may write", "", "s")],
        caption="The interface of each role of the investigation: the fields of"
        " the board it may read and the one it may write.",
    )


def investigate(transcripts) -> inv.Board:
    """The extraction, the implementation, and the replayed review, written
    to one board in that order."""
    board = inv.Board()
    inv.extract(board, inv.EXTRACTION)
    inv.implement(board)
    inv.review(board, transcripts)
    return board


def human_step(board: inv.Board) -> None:
    """The human accepts piece 1, tries to accept piece 2, and sends piece 2
    back with its failed check as the reason."""
    inv.steer(board, inv.Steering(inv.ACCEPT, 1, "every check of its claim passed"))
    try:
        inv.steer(board, inv.Steering(inv.ACCEPT, 2, "the order is right"))
    except inv.OutOfBounds as refusal:
        print(f"refused: {refusal}")
    failed = ", ".join(inv.failed_checks(board, 2))
    inv.steer(board, inv.Steering(inv.SEND_BACK, 2, f"{failed} failed"))
    for piece in CANDIDATES:
        print(f"piece {piece}: {inv.decision(board, piece)}")


def implementer_reads_the_verdicts(board: inv.Board) -> None:
    """An implementer that asks for the reviewers' verdicts."""
    try:
        board.read("implementation", "verdicts")
    except inv.OutOfBounds as refusal:
        print(f"refused: {refusal}")


def vote_against_checks(experiment: Experiment) -> int:
    """The recorded panel sessions' decisions on the three tied cases,
    counted as votes in every panel, beside the recomputed checks; record
    the table and return the number of majorities that accept a faulty
    case."""
    decided, found = inv.panel(PANEL)
    tied = (1, 4, 6)
    rows = []
    wrong = 0
    for sessions in inv.panels():
        cells = []
        for case in tied:
            accept, reject, outcome = inv.votes(decided, case, sessions)
            wrong += outcome == "accept"
            cells.append(f"{accept} to {reject}: {outcome}")
        checks = sorted({inv.checked(found, case, sessions) for case in tied})
        rows.append((", ".join(sessions), *cells, " and ".join(checks)))
    experiment.table(
        "vote-against-checks",
        rows,
        columns=[
            ("panel", "", "s"),
            ("case 1, accept to reject", "", "s"),
            ("case 4, accept to reject", "", "s"),
            ("case 6, accept to reject", "", "s"),
            ("recomputed checks, all three", "", "s"),
        ],
        caption="The decisions of the recorded panel sessions of lesson AE6 on"
        " the three faulty cases where four sessions tie, counted as votes, for"
        " the panel of four and each panel of three, and the decision of the"
        " recomputed checks the same sessions ran.",
    )
    return wrong


def draw_investigation_roles() -> Figure:
    """The roles of the investigation and what each hands on, as a sketch."""
    with figure_style():
        fig, ax = diagrams.column(6.9)
        x, width, height = 1.5, 2.2, 0.56
        boxes = (
            (5.8, "extraction\n(scripted)", 1),
            (4.6, "implementation\n(scripted)", 1),
            (3.4, "review (3 authored\nexamples)", 0),
            (2.2, "build\n(recomputes)", 2),
            (1.0, "human", 2),
        )
        for y, label, colour in boxes:
            diagrams.state_box(
                ax, (x, y), label, width=width, height=height, colour=colour,
                size=MIN_TEXT,
            )  # fmt: skip
        # What is handed on, beside each arrow from one box down to the next.
        steps = (
            (6.55, "handover", 1),
            (5.8, "claim", 1),
            (4.6, "pieces", 1),
            (3.4, "tool calls", 1),
            (2.2, "failed checks", 1),
            (1.0, "accept", 2),
        )
        for y, label, colour in steps:
            top = y if label == "handover" else y - height / 2
            foot = 5.8 + height / 2 if label == "handover" else top - 0.62
            diagrams.arrow(ax, (x, top), (x, foot), colour=colour)
            diagrams.text(
                ax, (x + 0.1, (top + foot) / 2 + 0.03), label, ha="left", size=MIN_TEXT
            )
        diagrams.text(ax, (x, 0.0), "decision", va="center", size=MIN_TEXT)
        edge, turn = x + width / 2, 3.15
        diagrams.line(
            ax, [(edge, 1.0), (turn, 1.0), (turn, 4.6)], colour=2, linestyle="--",
            width=1.6,
        )  # fmt: skip
        diagrams.arrow(ax, (turn, 4.6), (edge, 4.6), colour=2, linestyle="--")
        diagrams.text(ax, (turn + 0.1, 2.8), "send\nback", ha="left", size=MIN_TEXT)
        ax.set_ylim(-0.15, 6.75)
    return fig


def narrowed_claim(transcripts) -> None:
    """Exercise 3: the human narrows the claim of piece 2 to first order for
    a run of two periods, then accepts it."""
    board = investigate(transcripts)
    inv.steer(
        board,
        inv.Steering(
            inv.NARROW, 2, "used for runs of two periods", drop="bounded_energy"
        ),
    )
    inv.steer(board, inv.Steering(inv.ACCEPT, 2, "first order holds"))
    print(f"piece 2: {inv.decision(board, 2)}")
    found = board.read("human", "verdicts")
    kept = [v for v in found if v.candidate == 2 and not v.passed]
    print(f"failed checks still in the record: {sorted({v.check for v in kept})}")


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    experiment.number("claim", f"{CLAIM}")

    # region: replay
    replays = replay_fixtures(LESSON)
    review = ReviewDisplay(
        {name: transcript for name, (_, transcript) in replays.items()}
    )
    # endregion: replay
    growth = next(
        v.measured
        for v in review.verdicts
        if v.candidate == 2 and v.check == "bounded-energy"
    )
    for name in ("physics", "numerics", "evidence"):
        experiment.display(f"{name}-run", RunDisplay(*replays[name]))
    experiment.display("review", review)
    experiment.number("growth", growth, ".1e")
    experiment.number("tolerance", TOLERANCE, "g")

    with experiment.capture("boasting-reviewer"):
        boasting_reviewer()
    with experiment.capture("stricter-check"):
        stricter_check(replays)
    experiment.figure("fig-review-evidence", partial(draw_review_evidence, replays))
    every_check(experiment)
    with experiment.capture("a-conflict"):
        a_conflict()

    transcripts = {name: transcript for name, (_, transcript) in replays.items()}
    role_interfaces(experiment)
    experiment.figure("fig-investigation-roles", draw_investigation_roles)
    board = investigate(transcripts)
    with experiment.capture("implementer-reads-the-verdicts"):
        implementer_reads_the_verdicts(board)
    with experiment.capture("human-step"):
        human_step(board)
    experiment.number("wrong-majorities", vote_against_checks(experiment))
    experiment.number("panel-votes", 3 * len(inv.panels()))
    with experiment.capture("narrowed-claim"):
        narrowed_claim(transcripts)
    return experiment


if __name__ == "__main__":
    main(run)
