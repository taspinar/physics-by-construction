"""The evaluator of the testbench and the export of an evaluation (F151; the
plan's "The evaluator and the records", "The sealed final evaluation", and
"The report and the export").

**Every score is the evaluator's.** Each committed trace is replayed
through the ADR 004 harness against the unit's tools on its instance: every
tool call is executed again and compared with the recorded result
(``pbc.agents.replay``), and the family's score is recomputed from the
re-executed results (``tasks.Session.finish``). What the candidate wrote
about itself (its final message) is a ``CandidateReport``, labelled
unverified and shown apart; it never enters a score.

**The order.** For each unit the run record, whose configuration digest
covers the evaluation's configuration and the sealed split, is written
before the first development attempt; then the development attempts (the
repeats, each its own session); then the freeze of the candidate by the
digest of what identifies it (``candidate.write_frozen_artifacts``); then
the one final run on the sealed instance, scored once and bound to that
digest (``FinalEvaluation``). The freeze of a live evaluation is recorded
when it is made (``record.freeze``, in the metering file), and a recorded
sealed trace is checked against it (``freeze_problems``): the evaluated
candidate's identity, the development traces, and the frozen digest of the
sealed run's metering entry must be those of the freeze, or the final
evaluation is ``invalid`` with the reason. A unit without a final run (two of T6's
variants) stops after development.

**Failure classes** (closed list, from the attempt records): no
submission; budget exhausted (the step limit, the probes or measurements
spent, or the spend ceiling); tool call refused by the harness; tool
failure (injected in T6 ``failing``, an invalid measurement or a refusal of
the instrument in T7 and T8); provider error or refusal (live only); replay
mismatch (the evaluator's own failure); wrong answer (completed, scored
incorrect). An attempt has one class, the first that applies in that order
of severity, and the counts of every event besides. A trace that was not
recorded (a run the spend ceiling stopped before it began) is an attempt
with the status ``missing`` and the class "not recorded"; it is reported,
never dropped.

**Cost** is counted by the evaluator from the trace: the model calls and the
tool calls. Tokens and EUR come only from the recorder's metering file (the
``MeteredClient`` of the recording), "not recorded" otherwise, never
estimated.

The export of an evaluation, in its output directory: ``attempts.csv``,
``scores.csv``, ``run.json`` (the run record, the candidate's configuration
and digest, the evaluator's version, the splits described without their
values, the execution modes, the candidate's own reports labelled
unverified, and every number of the report), ``evidence.json`` (the index
of the ledgers in ``evidence/``, one per unit), ``candidate/`` (what the
candidate is frozen by), ``attempts/`` (each attempt's calls with the
recomputed results, and the raw samples of a lab run), and ``report.md``
and ``report.html`` with their figures (``pbc.products.testbench.report``).
No recorded tool result of a trace is exported (ADR 002 condition 3).
"""

import csv
import json
import math
import statistics
import tomllib
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from pbc.agents.loop import Transcript
from pbc.agents.replay import Recording, ReplayMismatch, load_recording, replay
from pbc.evidence.pilot import environment
from pbc.evidence.records import (
    COMPLETED,
    DERIVED,
    FAILED,
    INVALID,
    MISSING,
    RAW,
    Artifact,
    Attempt,
    CandidateReport,
    Evaluation,
    FinalEvaluation,
    Ledger,
    RunRecord,
    digest_file,
    digest_files,
    digest_value,
    save,
    summary,
)
from pbc.evidence.robustness import FAILURE, success_interval
from pbc.products.physics_lab import agent_campaign
from pbc.products.testbench import candidate as candidates
from pbc.products.testbench import tasks
from pbc.products.testbench.tasks import DEVELOPMENT, SEALED

EVALUATOR = "pbc.products.testbench.evaluate, version 1"
FORMAT = 1

PLACEHOLDER_MODE = "scripted placeholder"
REPLAY_MODE = "replay"
LIVE_MODE = "live"
SIMULATED_MODE = "simulated"

NONE = "none"
NO_SUBMISSION = "no submission"
BUDGET = "budget exhausted"
REFUSED = "tool call refused by the harness"
TOOL_FAILURE = "tool failure"
PROVIDER = "provider error or refusal"
MISMATCH = "replay mismatch"
WRONG = "wrong answer"
NOT_RECORDED = "not recorded"
# In order of severity: an attempt takes the first that applies.
FAILURE_CLASSES = (
    MISMATCH,
    NOT_RECORDED,
    PROVIDER,
    BUDGET,
    NO_SUBMISSION,
    WRONG,
    TOOL_FAILURE,
    REFUSED,
)

# The final messages a recording writes in place of a model's (never a model
# call): the metering's stop at the ceiling, and a provider's error.
STOPPED = "Stopped at the spend ceiling"
PROVIDER_MARK = "Provider error:"

NOT_RECORDED_COST = "not recorded"

ISOLATION = (
    "The candidate saw the system prompt, the task, the pictures of T2, and"
    " the tool specifications of each unit, and the results of its own tool"
    " calls; the hidden world, the held-out settings, the circuit's values,"
    " and the key reach no prompt, tool, or result.",
    "The candidate was frozen by the digest of its configuration, its"
    " interface on every unit, and its code before the sealed run was"
    " replayed; the sealed instance was scored once.",
    "The sealed split's seeds and this code are public in the repository:"
    " the sealed values are withheld from the candidate's tools, not secret"
    " from a reader of the source.",
    "The questions (T1, T2) have no sealed variant: their key is public code,"
    " and their final run is sealed in procedure only.",
)

REPOSITORY = Path(__file__).resolve().parents[4]


@dataclass(frozen=True)
class EvaluationConfig:
    """An evaluation: the candidate, the sealed split, the fixtures and the
    prefix of their names, the units with their development repeats, the
    offset of the development noise seeds, the recorder's metering file,
    and the recording rules (fixed before the first live call)."""

    path: Path
    candidate: Path
    sealed: Path
    fixtures: Path
    prefix: str
    seed_offset: int
    repeats: dict[str, int]
    metering: Path | None
    recording: dict[str, Any] = field(default_factory=dict)

    @property
    def units(self) -> tuple[str, ...]:
        return tuple(self.repeats)

    def describe(self) -> dict[str, Any]:
        return {
            "prefix": self.prefix,
            "seed_offset": self.seed_offset,
            "repeats": dict(self.repeats),
            "recording": dict(self.recording),
        }


def load_config(path: Path) -> EvaluationConfig:
    """The evaluation in the TOML file ``path``; its paths are relative to
    the file's directory."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    table = data.get("evaluation")
    repeats = data.get("repeats")
    if not isinstance(table, dict) or not isinstance(repeats, dict):
        raise ValueError(f"{path} needs the tables [evaluation] and [repeats]")
    unknown = sorted(set(repeats) - set(tasks.UNITS))
    if unknown or not repeats:
        raise ValueError(f"{path}: unknown units {unknown}")
    if not all(isinstance(n, int) and n >= 1 for n in repeats.values()):
        raise ValueError(f"{path}: every unit has at least one development repeat")
    base = path.parent
    metering = table.get("metering")
    return EvaluationConfig(
        path=path,
        candidate=(base / table["candidate"]).resolve(),
        sealed=(base / table["sealed"]).resolve(),
        fixtures=(base / table["fixtures"]).resolve(),
        prefix=str(table["prefix"]),
        seed_offset=int(table.get("seed_offset", 0)),
        repeats={u: int(n) for u, n in repeats.items()},
        metering=None if metering is None else (base / metering).resolve(),
        recording=dict(data.get("recording", {})),
    )


def fixture_name(prefix: str, unit: str, split: str, repeat: int) -> str:
    return f"{prefix}-{unit}-{split}-{repeat}.json"


def instances(config: EvaluationConfig, sealed_split: dict[str, Any], unit_id: str):
    """The development instances of a unit, and its sealed one or None."""
    unit = tasks.UNITS[unit_id]
    seed = tasks.sealed_seed(sealed_split, unit)
    development = [
        unit.instance(DEVELOPMENT, r, config.seed_offset, seed)
        for r in range(1, config.repeats[unit_id] + 1)
    ]
    final = unit.instance(SEALED, 1, config.seed_offset, seed) if unit.final else None
    return development, final


def development_traces(config: EvaluationConfig) -> dict[str, str | None]:
    """The sha256 of every development trace of the evaluation's units, by
    fixture name; None for a run that was not recorded."""
    traces = {}
    for unit_id in config.units:
        for r in range(1, config.repeats[unit_id] + 1):
            name = fixture_name(config.prefix, unit_id, DEVELOPMENT, r)
            path = config.fixtures / name
            traces[name] = digest_file(path) if path.is_file() else None
    return traces


# The binding of a sealed run to the freeze, as the final row reports it.
FREEZE_BOUND = "bound to the recorded freeze"
FREEZE_PLACEHOLDER = "scripted placeholder: no recorded freeze"
FREEZE_NOT_BOUND = "not bound to the recorded freeze"
FREEZE_NOT_RECORDED = "no sealed trace"


def freeze_problems(
    config: EvaluationConfig,
    freeze: dict[str, Any] | None,
    entry: dict[str, Any] | None,
    evaluated_digest: str,
) -> list[str]:
    """Why a recorded sealed trace is not bound to the recorded freeze:
    no freeze, an evaluated candidate other than the frozen one, a
    development trace changed or added since the freeze, or a metering
    entry without the frozen digest. Empty when it is bound."""
    if freeze is None:
        return ["no freeze is recorded in the metering file"]
    problems = []
    if freeze.get("candidate") != evaluated_digest:
        problems.append("the evaluated candidate's digest is not the frozen one")
    now, then = development_traces(config), freeze.get("development", {})
    changed = sorted(n for n in set(now) | set(then) if now.get(n) != then.get(n))
    if changed:
        problems.append(f"development traces changed since the freeze: {changed}")
    if not entry or entry.get("frozen_digest") != freeze.get("candidate"):
        problems.append("the sealed run's metering entry has no frozen digest of it")
    return problems


# ---------------------------------------------------------------------------
# One attempt


@dataclass
class AttemptResult:
    """One attempt as the evaluator recorded it."""

    id: str
    unit: str
    task: str
    split: str
    repeat: int
    status: str
    failure: str
    events: dict[str, int]
    modes: list[str]
    model: str
    correct: bool | None
    score: float | None
    metrics: dict[str, float]
    model_calls: int
    tool_calls: int
    probes: int
    budget: int
    cost: dict[str, Any] | str
    curve: list[tuple[int, float]]
    claims: str | None
    fixture: str
    fixture_sha256: str | None
    diagnostics: list[str]


def _final_text(transcript: Transcript) -> str:
    return transcript.steps[-1].message.text if transcript.steps else ""


def _synthesized(text: str) -> bool:
    return text.startswith(STOPPED) or text.startswith(PROVIDER_MARK)


def _events(transcript: Transcript, instrument_refusals: int, invalid: int) -> dict:
    """The events of a run: the calls the harness refused (validation, an
    unknown tool, too many calls in a message), the calls refused because
    the budget was spent, and the tool failures (an injected failure, a
    refusal of the instrument, an invalid measurement)."""
    budget = refused = injected = 0
    for step in transcript.steps:
        for result in step.results:
            if result.ok:
                continue
            error = str(result.content.get("error", ""))
            if error == FAILURE:
                injected += 1
            elif "budget of" in error and "is spent" in error:
                budget += 1
            else:
                refused += 1
    return {
        "refused by the harness": max(refused - instrument_refusals, 0),
        "budget refusals": budget,
        "tool failures": injected + instrument_refusals + invalid,
    }


def classify(transcript: Transcript, outcome, events: dict[str, int]) -> str:
    """The failure class of a replayed attempt (``FAILURE_CLASSES``)."""
    text = _final_text(transcript)
    if text.startswith(PROVIDER_MARK):
        return PROVIDER
    if text.startswith(STOPPED) or not transcript.finished:
        return BUDGET
    if not outcome.submitted:
        return BUDGET if events["budget refusals"] else NO_SUBMISSION
    if outcome.correct is False:
        return WRONG
    if events["tool failures"]:
        return TOOL_FAILURE
    if events["refused by the harness"]:
        return REFUSED
    return NONE


def _modes(recording: Recording, unit: tasks.Unit) -> list[str]:
    placeholder = recording.placeholder or recording.model == candidates.PLACEHOLDER
    modes = [PLACEHOLDER_MODE if placeholder else REPLAY_MODE]
    if isinstance(unit, tasks.LabUnit):
        modes.append(SIMULATED_MODE)
    return modes


def _cost(metering: dict[str, Any], name: str) -> dict[str, Any] | str:
    entry = metering.get(name)
    if not entry:
        return NOT_RECORDED_COST
    return {
        "input_tokens": int(entry["input_tokens"]),
        "output_tokens": int(entry["output_tokens"]),
        "cost_eur": float(entry["cost_eur"]),
    }


# The tolerance, relative and absolute, within which a recomputed tool result
# reproduces the recorded one. Recorded and recomputed numbers can differ in
# their last digits between platforms: the system's sine differs by one unit
# in the last place between macOS arm64 and Linux x86-64 at some arguments,
# which moved one committed reading by 1.75e-16 relative (Issue #667, CI of
# pull request 670). The lab keeps the physics lab's tolerance
# (``agent_campaign.TOLERANCE``, set for the same effect on its simulator).
REPLAY_TOLERANCE = 1e-9


def replay_tolerance(unit: tasks.Unit) -> float:
    """The tolerance with which ``unit``'s traces are replayed: the lab's
    for the lab tasks, ``REPLAY_TOLERANCE`` otherwise."""
    if isinstance(unit, tasks.LabUnit):
        return agent_campaign.TOLERANCE
    return REPLAY_TOLERANCE


def replay_attempt(
    unit: tasks.Unit,
    instance: tasks.Instance,
    path: Path,
    metering: dict[str, Any],
) -> tuple[AttemptResult, Transcript | None, Any]:
    """Replay the trace at ``path`` on ``instance`` and score it."""
    attempt_id = f"{unit.id}-{instance.split}-{instance.repeat}"
    base = dict(
        id=attempt_id,
        unit=unit.id,
        task=unit.task,
        split=instance.split,
        repeat=instance.repeat,
        fixture=path.name,
        fixture_sha256=digest_file(path),
        cost=_cost(metering, path.name),
    )
    empty = dict(
        events={},
        correct=None,
        score=None,
        metrics={},
        model_calls=0,
        tool_calls=0,
        probes=0,
        budget=0,
        curve=[],
        claims=None,
    )
    if not path.is_file():
        result = AttemptResult(
            **base,
            **empty,
            status=MISSING,
            failure=NOT_RECORDED,
            modes=[],
            model="",
            diagnostics=[f"no trace {path.name}"],
        )
        return result, None, None
    try:
        recording = load_recording(path)
    except (ValueError, KeyError, TypeError) as error:
        result = AttemptResult(
            **base,
            **empty,
            status=INVALID,
            failure=MISMATCH,
            modes=[],
            model="",
            diagnostics=[f"{type(error).__name__}: {str(error).splitlines()[0]}"],
        )
        return result, None, None
    system, task = unit.prompts()
    session = unit.session(instance)
    try:
        transcript = replay(
            recording,
            session.allowlist,
            system=system,
            task=task,
            tolerance=replay_tolerance(unit),
            max_steps=unit.max_steps(),
            rerecord="python -m pbc.products.testbench record (the owner or"
            " the supervisor only)",
        )
    except ReplayMismatch as error:
        if isinstance(session, tasks._LabSession):
            session.campaign.instrument.output_off()
        result = AttemptResult(
            **base,
            **empty,
            status=INVALID,
            failure=MISMATCH,
            modes=_modes(recording, unit),
            model=recording.model,
            diagnostics=[f"ReplayMismatch: {str(error).splitlines()[0]}"],
        )
        return result, None, None
    outcome = session.finish(transcript)
    refusals = len(getattr(session, "refusals", ()))
    invalid = outcome.tool_failures if isinstance(unit, tasks.LabUnit) else 0
    events = _events(transcript, refusals, invalid)
    failure = classify(transcript, outcome, events)
    text = _final_text(transcript)
    model_calls = len(transcript.steps) - (1 if _synthesized(text) else 0)
    result = AttemptResult(
        **base,
        status=COMPLETED if outcome.submitted else FAILED,
        failure=failure,
        events=events,
        modes=_modes(recording, unit),
        model=recording.model,
        correct=outcome.correct,
        score=outcome.score if math.isfinite(outcome.score) else None,
        metrics=outcome.metrics,
        model_calls=model_calls,
        tool_calls=sum(len(s.message.tool_calls) for s in transcript.steps),
        probes=outcome.probes,
        budget=outcome.budget,
        curve=list(outcome.curve),
        claims=text or None,
        diagnostics=[] if transcript.finished else ["the run reached the step limit"],
    )
    return result, transcript, outcome


def _write_attempt(
    directory: Path, result: AttemptResult, transcript: Transcript | None, outcome
) -> list[Path]:
    """The attempt's calls with the results the replay recomputed (never the
    recorded ones), and the raw samples of a lab run."""
    directory.mkdir(parents=True, exist_ok=True)
    calls = []
    if transcript is not None:
        for step in transcript.steps:
            for call, res in zip(step.message.tool_calls, step.results, strict=True):
                calls.append(
                    {
                        "tool": call.name,
                        "arguments": dict(call.arguments),
                        "accepted": res.ok,
                        "recomputed": dict(res.content),
                    }
                )
    path = directory / f"{result.id}.json"
    path.write_text(
        json.dumps(
            {
                "attempt": result.id,
                "fixture": result.fixture,
                "fixture_sha256": result.fixture_sha256,
                "model": result.model,
                "modes": result.modes,
                "calls": calls,
            },
            indent=1,
        )
        + "\n",
        encoding="utf-8",
    )
    paths = [path]
    if outcome is not None and outcome.raw is not None:
        raw = directory / f"{result.id}-raw.csv"
        raw.write_text(outcome.raw, encoding="utf-8")
        paths.append(raw)
    return paths


# ---------------------------------------------------------------------------
# The ledger of a unit


def code_identity() -> str:
    """The digest of the evaluator's code and of the families it scores
    with."""
    src = REPOSITORY / "src"
    files = [
        p
        for package in (
            "pbc/products/testbench",
            "pbc/discovery",
            "pbc/evidence",
            "pbc/agents",
            "pbc/products/physics_lab",
        )
        for p in sorted((src / package).glob("*.py"))
    ]
    return digest_files(files, src)


def run_record(
    unit: tasks.Unit,
    config: EvaluationConfig,
    sealed_split: dict[str, Any],
    code: str,
) -> RunRecord:
    development, _ = instances(config, sealed_split, unit.id)
    _system, task = unit.prompts()
    return RunRecord(
        task=f"{unit.task} {unit.id}: {unit.title}. {task}",
        hypothesis=(
            "None tested (B-1): the testbench describes the candidate's runs"
            " on this task, beside the baselines, with their uncertainty."
        ),
        assumptions=(
            "Each repeat is a fresh session of the candidate on its own"
            " instance; the repeats of a unit are independent.",
            "The evaluator replays every trace and recomputes every score; the"
            " candidate's own words are never a score.",
            "What is evaluated is the full agent configuration, not the model alone.",
        ),
        protocol_version=unit.protocol_version,
        split={
            DEVELOPMENT: f"{len(development)} repeats on the published"
            " instance, each with its own noise seed",
            SEALED: unit.sealed_note,
        },
        seeds=tuple(i.seed for i in development),
        budgets={"probes or measurements": unit.budget(), "steps": unit.max_steps()},
        code=code,
        configuration=digest_value(
            {
                "evaluation": config.describe(),
                "sealed": sealed_split,
                "unit": unit.id,
                "protocol": unit.protocol_version,
            }
        ),
        environment=environment(),
    )


def _evaluation(
    result: AttemptResult, depends: tuple[Artifact, ...], record
) -> Evaluation:
    resources = {
        "model_calls": result.model_calls,
        "tool_calls": result.tool_calls,
        "probes_or_measurements": result.probes,
        **{k.replace(" ", "_"): v for k, v in result.events.items()},
    }
    metrics = dict(result.metrics)
    if result.score is not None:
        metrics["score"] = result.score
    return Evaluation(
        attempt=result.id,
        evaluator=EVALUATOR,
        correct=result.correct,
        metrics=metrics,
        resources=resources,
        depends_on=depends,
        code=record.code,
        configuration=record.configuration,
    )


# ---------------------------------------------------------------------------
# Summaries


def _median_range(values: Sequence[float]) -> dict[str, Any]:
    finite = [v for v in values if v is not None and math.isfinite(v)]
    if not finite:
        return {"n": 0, "median": None, "low": None, "high": None}
    return {
        "n": len(finite),
        "median": statistics.median(finite),
        "low": min(finite),
        "high": max(finite),
    }


def _rate(passes: int, n: int) -> dict[str, Any]:
    if n == 0:
        return {"passes": 0, "n": 0, "interval": None}
    low, high = success_interval(passes, n)
    return {"passes": passes, "n": n, "interval": [low, high]}


def _baseline_summary(rows: list[tasks.Baseline]) -> dict[str, Any] | None:
    if not rows:
        return None
    decided = [b for b in rows if b.correct is not None]
    return {
        "name": rows[0].name.split(", seed")[0],
        "score": _median_range([b.score for b in rows]),
        "rate": _rate(sum(bool(b.correct) for b in decided), len(decided))
        if decided
        else None,
        "probes": _median_range([float(b.probes) for b in rows]),
        "model_calls": 0,
    }


def _cost_sum(results: list[AttemptResult]) -> dict[str, Any]:
    metered = [r.cost for r in results if isinstance(r.cost, dict)]
    return {
        "model_calls": sum(r.model_calls for r in results),
        "tool_calls": sum(r.tool_calls for r in results),
        "tokens_in": sum(c["input_tokens"] for c in metered) if metered else None,
        "tokens_out": sum(c["output_tokens"] for c in metered) if metered else None,
        "cost_eur": sum(c["cost_eur"] for c in metered) if metered else None,
        "metered_runs": len(metered),
        "runs": len(results),
    }


def unit_summary(
    unit: tasks.Unit,
    results: list[AttemptResult],
    baselines: list[tasks.Baseline],
) -> dict[str, Any]:
    """The development rows of one unit: the candidate's score with its
    median and range over the repeats, its pass rate with the exact
    interval, the baselines beside it, the cost, and the failures."""
    decided = [r for r in results if r.correct is not None]
    failures: dict[str, int] = {}
    for r in results:
        if r.failure != NONE:
            failures[r.failure] = failures.get(r.failure, 0) + 1
    roles = {}
    for role in ("A", "B", "reference", "adaptive"):
        found = [b for b in baselines if b.role == role]
        if found:
            roles[role] = _baseline_summary(found)
    modes = sorted({m for r in results for m in r.modes})
    return {
        "unit": unit.id,
        "task": unit.task,
        "title": unit.title,
        "kind": unit.kind,
        "score_name": unit.score_name,
        "lower_is_better": unit.lower_is_better,
        "pass_rule": unit.pass_rule,
        "repeats": len(results),
        "completed": sum(r.status == COMPLETED for r in results),
        "score": _median_range([r.score for r in results]),
        "rate": _rate(sum(bool(r.correct) for r in decided), len(decided))
        if unit.pass_rule
        else None,
        "baselines": roles,
        "baseline_b_label": unit.baseline_b_label(),
        "cost": _cost_sum(results),
        "probes": _median_range([float(r.probes) for r in results]),
        "budget": results[0].budget if results else 0,
        "failures": failures,
        "modes": modes,
        "access": unit.access,
        "prior": unit.prior,
        "withheld": unit.withheld,
    }


# ---------------------------------------------------------------------------
# The evaluation


def _metering_file(path: Path | None) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def load_metering(path: Path | None) -> dict[str, Any]:
    """The recorder's metering file: ``{"runs": {fixture: {input_tokens,
    output_tokens, cost_eur[, frozen_digest]}}, "freeze": {...}}``; the
    runs, empty without one."""
    return dict(_metering_file(path).get("runs", {}))


def load_freeze(path: Path | None) -> dict[str, Any] | None:
    """The freeze recorded in the metering file (``record.freeze``), or
    None."""
    return _metering_file(path).get("freeze")


def baselines_of(
    unit: tasks.Unit,
    instance: tasks.Instance,
    split_digest: str,
    shared: dict[tuple, list[tasks.Baseline]] | None,
) -> list[tasks.Baseline]:
    """The baselines of ``instance``, computed once per key in ``shared``.
    The key is everything they depend on: the unit, the split, the repeat,
    the noise seed, and the digest of the sealed split, which fixes the
    instance's hidden configuration; the candidate's traces do not enter
    them."""
    if shared is None:
        return unit.baselines(instance)
    key = baseline_key(unit, instance, split_digest)
    if key not in shared:
        shared[key] = unit.baselines(instance)
    return shared[key]


def baseline_key(unit: tasks.Unit, instance: tasks.Instance, split_digest: str):
    """The key of ``instance``'s baselines in the dictionary ``baselines_of``
    shares."""
    return (unit.id, instance.split, instance.repeat, instance.seed, split_digest)


def baseline_instances(
    unit: tasks.Unit,
    development: list[tasks.Instance],
    sealed_instance: tasks.Instance | None,
) -> list[tasks.Instance]:
    """The instances whose baselines the evaluation reports: the
    development ones and the sealed one. The questions' baselines are the
    same on every instance, so only their first is reached."""
    reached = development[:1] if isinstance(unit, tasks.QuestionUnit) else development
    return [*reached, *([sealed_instance] if sealed_instance else [])]


def baseline_jobs(
    config: EvaluationConfig, units: Sequence[str] | None = None
) -> list[tuple[tuple, tuple]]:
    """Every baseline computation that ``evaluate`` of ``units`` makes, as
    its key in the shared dictionary (``baselines_of``) and the argument of
    ``baseline_job``, so that a caller can compute them beforehand."""
    sealed_split = tasks.load_sealed(config.sealed)
    split_digest = digest_value(sealed_split)
    found = []
    for unit_id in tuple(units) if units else config.units:
        unit = tasks.UNITS[unit_id]
        for instance in baseline_instances(
            unit, *instances(config, sealed_split, unit_id)
        ):
            job = (config, sealed_split, unit_id, instance.split, instance.repeat)
            found.append((baseline_key(unit, instance, split_digest), job))
    return found


def baseline_job(job: tuple) -> list[tasks.Baseline]:
    """The baselines of the instance a job of ``baseline_jobs`` names,
    computed by its unit as ``evaluate`` computes them."""
    config, sealed_split, unit_id, split, repeat = job
    development, sealed_instance = instances(config, sealed_split, unit_id)
    if split == SEALED:
        instance = sealed_instance
    else:
        instance = next(i for i in development if i.repeat == repeat)
    return tasks.UNITS[unit_id].baselines(instance)


def evaluate(
    config: EvaluationConfig,
    out_dir: Path,
    *,
    earlier: bool = True,
    units: Sequence[str] | None = None,
    baselines: dict[tuple, list[tasks.Baseline]] | None = None,
    with_report: bool = True,
) -> dict[str, Any]:
    """Evaluate the candidate of ``config`` from its committed traces and
    write the export to ``out_dir``; returns the content of ``run.json``.
    ``earlier`` adds the lessons' earlier recorded runs, read in place and
    reported apart (``pbc.products.testbench.earlier``). ``baselines``, a
    dictionary the caller keeps, shares the baselines between evaluations
    of the same instances in one process (``baselines_of``); without it
    every evaluation computes its own. ``with_report=False`` leaves out the
    report and its figures, for a caller that reads only the returned
    content; nothing else of the export changes."""
    from pbc.products.testbench import report

    chosen = tuple(units) if units else config.units
    unknown = [u for u in chosen if u not in config.repeats]
    if unknown:
        raise ValueError(f"units not in the evaluation: {unknown}")
    sealed_split = tasks.load_sealed(config.sealed)
    split_digest = digest_value(sealed_split)
    candidate = candidates.load_candidate(config.candidate)
    identity = candidates.identity(candidate, chosen)
    metering = load_metering(config.metering)
    recorded_freeze = load_freeze(config.metering)
    # The freeze covers the evaluation's units, whichever are evaluated.
    evaluated = candidates.identity(candidate, config.units)["candidate"]
    binding = (config, recorded_freeze, evaluated)
    out_dir.mkdir(parents=True, exist_ok=True)
    frozen_by = candidates.write_frozen_artifacts(
        candidate, chosen, out_dir / "candidate", out_dir
    )
    if recorded_freeze is not None:
        kept = out_dir / "candidate" / "freeze.json"
        kept.write_text(
            json.dumps(recorded_freeze, indent=1, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        frozen_by += (Artifact.of("freeze", kept, out_dir, DERIVED),)
    code = code_identity()
    every: list[AttemptResult] = []
    unit_rows, finals, ledgers, baselines_out = [], [], {}, {}
    for unit_id in chosen:
        unit = tasks.UNITS[unit_id]
        ledger = Ledger(run_record(unit, config, sealed_split, code))
        development, sealed_instance = instances(config, sealed_split, unit_id)
        results, prior = [], ()
        for instance in development:
            name = fixture_name(config.prefix, unit_id, DEVELOPMENT, instance.repeat)
            result = _record(
                ledger,
                unit,
                instance,
                config.fixtures / name,
                metering,
                out_dir,
                candidate,
                prior,
            )
            prior = (result.id,)
            results.append(result)
        reached = baseline_instances(unit, development, None)
        dev_baselines = [
            b for i in reached for b in baselines_of(unit, i, split_digest, baselines)
        ]
        final_row = None
        if sealed_instance is not None:
            ledger.freeze(candidate.name, candidate.version, frozen_by)
            name = fixture_name(config.prefix, unit_id, SEALED, 1)
            final_row = _final(
                ledger,
                unit,
                sealed_instance,
                config.fixtures / name,
                metering,
                out_dir,
                candidate,
                binding,
            )
            sealed_baselines = baselines_of(
                unit, sealed_instance, split_digest, baselines
            )
            final_row["baselines"] = {
                role: _baseline_summary([b for b in sealed_baselines if b.role == role])
                for role in ("A", "B", "reference", "adaptive")
                if any(b.role == role for b in sealed_baselines)
            }
            finals.append(final_row)
            results.append(final_row.pop("_result"))
        every += results
        dev_results = [r for r in results if r.split == DEVELOPMENT]
        unit_rows.append(unit_summary(unit, dev_results, dev_baselines))
        baselines_out[unit_id] = [
            {
                "role": b.role,
                "name": b.name,
                "repeat": b.instance.repeat,
                "correct": b.correct,
                "score": b.score if math.isfinite(b.score) else None,
                "probes": b.probes,
                "curve": [list(p) for p in b.curve],
            }
            for b in dev_baselines
        ]
        ledgers[unit_id] = ledger
    evidence = _save_ledgers(ledgers, out_dir)
    data = {
        "format": FORMAT,
        "product": "testbench",
        "kind": "evaluation",
        "evaluator": EVALUATOR,
        "what_is_evaluated": "the full agent configuration (provider client,"
        " model, harness, budget rules, metering, and each task's prompts and"
        " tools), not the model alone",
        "candidate": {
            **candidate.configuration(),
            "digest": identity["candidate"],
            "digests": identity,
            "frozen_by": [asdict(a) for a in frozen_by],
        },
        "configuration": config.describe(),
        "sealed_split": {
            "version": sealed_split["version"],
            "digest": digest_value(sealed_split),
            "units": {u: tasks.UNITS[u].sealed_note for u in chosen},
        },
        "execution_modes": sorted({m for r in every for m in r.modes}),
        "placeholder": any(PLACEHOLDER_MODE in r.modes for r in every),
        "units": unit_rows,
        "finals": finals,
        "attempts": [asdict(r) for r in every],
        "baselines": baselines_out,
        "candidate_reports": [
            {"attempt": r.id, "text": r.claims, "label": "unverified"}
            for r in every
            if r.claims
        ],
        "protocols": {u: tasks.UNITS[u].protocol_version for u in chosen},
        "conditions": conditions_of_t1_t2(chosen),
        "isolation": list(ISOLATION),
        "evidence": evidence,
        "earlier": [],
    }
    if earlier:
        from pbc.products.testbench import earlier as previous

        data["earlier"] = previous.earlier_runs(
            [u for u in chosen if u in previous.SOURCES]
        )
    _write_tables(out_dir, every)
    (out_dir / "run.json").write_text(
        json.dumps(data, indent=1, default=_json) + "\n", encoding="utf-8"
    )
    data = json.loads((out_dir / "run.json").read_text(encoding="utf-8"))
    if with_report:
        report.write_report(data, out_dir)
    return data


def _json(value):
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    raise TypeError(f"not serialisable: {type(value).__name__}")


def _record(
    ledger, unit, instance, path, metering, out_dir, candidate, prior
) -> AttemptResult:
    result, transcript, outcome = replay_attempt(unit, instance, path, metering)
    written = _write_attempt(out_dir / "attempts", result, transcript, outcome)
    artifacts = tuple(Artifact.of(p.name, p, out_dir, RAW) for p in written)
    ledger.add_attempt(
        Attempt(
            result.id,
            candidate.name,
            ledger.cycle,
            result.status,
            (f"failure class: {result.failure}", *result.diagnostics),
            artifacts,
            prior,
        )
    )
    if result.status != MISSING:
        ledger.add_evaluation(_evaluation(result, artifacts, ledger.record))
    if result.claims:
        ledger.add_report(
            CandidateReport(
                result.id, None, {"final message": result.claims, "cost": result.cost}
            )
        )
    return result


def _final(ledger, unit, instance, path, metering, out_dir, candidate, binding) -> dict:
    frozen = ledger.frozen_of(candidate.name, ledger.cycle)
    result, transcript, outcome = replay_attempt(unit, instance, path, metering)
    if result.status == MISSING:
        bound, problems = FREEZE_NOT_RECORDED, []
    elif PLACEHOLDER_MODE in result.modes:
        bound, problems = FREEZE_PLACEHOLDER, []
    else:
        problems = freeze_problems(*binding[:2], metering.get(path.name), binding[2])
        bound = FREEZE_NOT_BOUND if problems else FREEZE_BOUND
    if problems:
        result.status = INVALID
        result.diagnostics = [
            *result.diagnostics,
            *(f"freeze: {p}" for p in problems),
        ]
    written = _write_attempt(out_dir / "attempts", result, transcript, outcome)
    artifacts = tuple(Artifact.of(p.name, p, out_dir, RAW) for p in written)
    final = FinalEvaluation(
        candidate.name,
        frozen.version,
        frozen.cycle,
        frozen.digest,
        _evaluation(result, artifacts, ledger.record),
        ISOLATION,
        result.status,
        (f"failure class: {result.failure}", *result.diagnostics),
    )
    ledger.add_final(final, out_dir)
    return {
        "unit": unit.id,
        "task": unit.task,
        "version": frozen.version,
        "digest": frozen.digest,
        "status": result.status,
        "failure": result.failure,
        "correct": result.correct,
        "score": result.score,
        "score_name": unit.score_name,
        "modes": result.modes,
        "sealed_note": unit.sealed_note,
        "freeze": {"binding": bound, "problems": problems},
        "_result": result,
    }


def _save_ledgers(ledgers: dict[str, Ledger], out_dir: Path) -> dict[str, Any]:
    directory = out_dir / "evidence"
    directory.mkdir(parents=True, exist_ok=True)
    index = {}
    for unit_id, ledger in ledgers.items():
        path = directory / f"{unit_id}.json"
        save(ledger, path)
        index[unit_id] = {
            "file": path.relative_to(out_dir).as_posix(),
            "sha256": digest_file(path),
            "summary": summary(ledger, out_dir).text(),
        }
    (out_dir / "evidence.json").write_text(
        json.dumps({"format": FORMAT, "ledgers": index}, indent=1) + "\n",
        encoding="utf-8",
    )
    return {"file": "evidence.json", "units": sorted(index)}


ATTEMPT_COLUMNS = (
    "attempt",
    "unit",
    "task",
    "split",
    "repeat",
    "status",
    "failure",
    "modes",
    "model",
    "fixture",
)
SCORE_COLUMNS = (
    "attempt",
    "correct",
    "score",
    "model_calls",
    "tool_calls",
    "probes_or_measurements",
    "budget",
    "tokens_in",
    "tokens_out",
    "cost_eur",
)


def _write_tables(out_dir: Path, results: list[AttemptResult]) -> None:
    with (out_dir / "attempts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(ATTEMPT_COLUMNS)
        for r in results:
            writer.writerow(
                [
                    r.id,
                    r.unit,
                    r.task,
                    r.split,
                    r.repeat,
                    r.status,
                    r.failure,
                    "+".join(r.modes),
                    r.model,
                    r.fixture,
                ]
            )
    with (out_dir / "scores.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(SCORE_COLUMNS)
        for r in results:
            cost = r.cost if isinstance(r.cost, dict) else {}
            writer.writerow(
                [
                    r.id,
                    "" if r.correct is None else r.correct,
                    "" if r.score is None else repr(r.score),
                    r.model_calls,
                    r.tool_calls,
                    r.probes,
                    r.budget,
                    cost.get("input_tokens", NOT_RECORDED_COST),
                    cost.get("output_tokens", NOT_RECORDED_COST),
                    cost.get("cost_eur", NOT_RECORDED_COST),
                ]
            )


def conditions_of_t1_t2(units: Sequence[str]) -> dict[str, Any] | None:
    """The owner's decision Q4: the conditions of T1 and T2 as equal as
    possible, and every remaining difference listed."""
    if not {"questions-text", "questions-pictures"} <= set(units):
        return None
    text, pictures = tasks.UNITS["questions-text"], tasks.UNITS["questions-pictures"]
    same = []
    differ = []
    s_text, t_text = text.prompts()
    s_pic, t_pic = pictures.prompts()
    if t_text == t_pic:
        same.append("the task text: the same nine questions in the same order")
    else:
        differ.append("the task text")
    same.append(f"the step limit ({text.max_steps()} model messages)")
    same.append("the tool (answer), its budget, and the harness")
    same.append("the candidate's model and settings, and the number of repeats")
    common = _common_prefix(s_text, s_pic)
    differ.append(
        "the system prompt's last sentence: with the pictures, \""
        + s_pic[len(common) :].strip()
        + '"; without them, "'
        + s_text[len(common) :].strip()
        + '"'
    )
    differ.append("the two pictures, attached to the task in T2 only")
    return {"same": same, "differ": differ}


def _common_prefix(a: str, b: str) -> str:
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return a[: a.rfind(". ", 0, n) + 1] if ". " in a[:n] else a[:n]
