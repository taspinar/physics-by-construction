"""The lessons' earlier recorded runs, read in place (the owner's decision
Q6).

The lessons AE2, EV2, and AE5 hold recorded runs of other agent
configurations on the same task families: a model in a Claude Code session,
with no token counts and no price. They are **not** results of the
candidate. The testbench reads them in place, never copied, replays each
with the lesson's own replay function (which checks it against its record
of model, date, and prompt), and scores it with the evaluator's scorer of
the family; the report shows them only in a separate section, "earlier
recorded runs of the lessons (other agent configurations), not the
candidate", never mixed with the candidate's rows. They ran on the lessons'
instances (their seeds), not on the testbench's.

The directories read are declared in ``digest-inputs.toml`` beside this
module (ADR 014, addendum to decision 1).
"""

from pathlib import Path
from typing import Any

from pbc.agents.replay import ReplayMismatch
from pbc.agents.vision import score as score_answers
from pbc.discovery import benchmark
from pbc.discovery import tasks as ae2
from pbc.evidence import robustness
from pbc.products.testbench import tasks

_LEVELS = 4


def repository() -> Path:
    """The root of the repository that holds this module."""
    return Path(__file__).resolve().parents[_LEVELS]


# The lessons' fixture directories, relative to the repository.
AE2_DIRECTORY = ae2.DIRECTORY  # AE2's and EV2's fixtures
AE5_DIRECTORY = robustness.DIRECTORY

# The units with earlier recorded runs, and the runs of each.
SOURCES = {
    "questions-text": ("AE2", ["text"]),
    "questions-pictures": ("AE2", ["pictures"]),
    "discovery-projectile": ("EV2", ["projectile-none"]),
    "discovery-central-force": ("EV2", ["central-none"]),
    "drawn-world": ("AE2", ["drawn-world"]),
    **{
        f"spring-{variant}": (
            "AE5",
            [name for name, t in robustness.TRIALS.items() if t.variant == variant],
        )
        for variant in robustness.VARIANTS
    },
}


def _questions(run: str, directory: Path) -> dict[str, Any]:
    item = next(i for i in ae2.ITEM_RUNS if i.id == run)
    recording, transcript = ae2.replay_items(item, directory)
    scored = score_answers(ae2.QUESTIONS, tasks.key(), transcript)
    right = sum(s.correct for s in scored)
    return {
        "model": recording.model,
        "recorded": recording.recorded,
        "score": right / len(scored),
        "correct": None,
        "note": f"{right} of {len(scored)} answers correct",
    }


def _discovery(replayed) -> dict[str, Any]:
    recording, _transcript, score = replayed
    return {
        "model": recording.model,
        "recorded": recording.recorded,
        "score": score.held_out_error if score.claim is not None else None,
        "correct": bool(score.recovered),
        "note": score.outcome,
    }


def _replay(unit: str, run: str) -> dict[str, Any]:
    root = repository()
    if unit.startswith("questions"):
        return _questions(run, root / AE2_DIRECTORY)
    if unit in ("discovery-projectile", "discovery-central-force"):
        cell = benchmark.Cell(run, "EV2")
        return _discovery(benchmark.replay_cell(cell, root / AE2_DIRECTORY))
    if unit == "drawn-world":
        return _discovery(ae2.replay_world(root / AE2_DIRECTORY))
    return _discovery(robustness.replay_trial(run, root / AE5_DIRECTORY))


def earlier_runs(units: list[str]) -> list[dict[str, Any]]:
    """The earlier recorded runs of ``units``, replayed and scored; a run
    that no longer replays is reported with the reason, never dropped."""
    rows = []
    for unit in units:
        lesson, runs = SOURCES[unit]
        for run in runs:
            base = {"unit": unit, "task": tasks.UNITS[unit].task, "lesson": lesson}
            try:
                found = _replay(unit, run)
            except (ReplayMismatch, ValueError) as error:
                found = {
                    "model": "",
                    "recorded": "",
                    "score": None,
                    "correct": None,
                    "note": f"does not replay: {str(error).splitlines()[0]}",
                }
            rows.append({**base, "run": run, **found, "mode": "replay"})
    return rows
