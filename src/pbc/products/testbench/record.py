"""Writing traces: the scripted placeholders, and the live recording of the
owner or the supervisor (F151; the plan's "The live evaluation").

``write_placeholders`` runs the scripted placeholder (``ScriptedClient``)
on every instance of an evaluation and writes its traces, marked as
placeholders, to the fixture directory. It calls no provider.

``record_live`` is the recording path of the live evaluation, run only by
the owner or the supervisor session with a key, never by the build, a
check, CI, or an implementer session. It takes a client that the command
line built (the provider is imported only there, lazily) and wraps it:
``GuardedClient`` turns a provider's error into the run's final message, so
that the run is saved and reported with the class "provider error or
refusal" instead of being lost; ``MeteredClient`` (the physics lab's,
unchanged) counts the tokens of every call at the recorder's prices and
stops at the ceiling. The rules fixed before the first live call hold here:
the development runs stop where the spend reaches the ceiling less the
reserve kept for the sealed runs; no trace is overwritten, so no run is
re-run silently.

**The freeze** (``freeze``) is recorded when it is made, between the
development runs and the sealed ones: it writes into the metering file,
under ``"freeze"``, the candidate's identity on the evaluation's units and
the sha256 of every development trace (null for a run the ceiling left
unrecorded), and it is refused once a sealed trace exists or a freeze is
recorded. A sealed run is recorded only after it, only while the candidate's
identity and the development traces are those the freeze recorded, and
only when the recorder gives the frozen digest kept there
(``--frozen-digest``); its metering entry and its spend-ledger entry carry
that digest. The evaluator checks the same binding when it replays
(``evaluate.freeze_problems``).
"""

import datetime
import json
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pbc.agents.loop import Transcript, run
from pbc.agents.messages import ModelMessage, ToolSpec, Turn
from pbc.agents.replay import save_recording
from pbc.agents.secrets import Secret
from pbc.products.physics_lab.agent_campaign import (
    MeteredClient,
    Prices,
    add_to_ledger,
    spent_so_far,
)
from pbc.products.testbench import candidate as candidates
from pbc.products.testbench import tasks
from pbc.products.testbench.evaluate import (
    PROVIDER_MARK,
    EvaluationConfig,
    development_traces,
    fixture_name,
    instances,
)
from pbc.products.testbench.tasks import DEVELOPMENT, SEALED

# The date of the committed placeholder traces: fixed, so that writing them
# again on the same platform gives the same bytes (on another, the last digits
# of a computed reading can differ: `evaluate.REPLAY_TOLERANCE`).
PLACEHOLDER_DATE = "2026-12-05"


def run_one(
    client: Any, unit: tasks.Unit, instance: tasks.Instance, pictures=None
) -> Transcript:
    """Run ``client`` on ``instance`` of ``unit`` through the harness, with
    the unit's prompts, tools, pictures, and step limit."""
    session = unit.session(instance)
    system, task = unit.prompts()
    transcript = run(
        client,
        session.allowlist,
        system,
        task,
        unit.max_steps(),
        pictures=unit.pictures() if pictures is None else pictures,
    )
    session.finish(transcript)  # switches a lab bench off
    return transcript


def plan(
    config: EvaluationConfig,
    units: Sequence[str] | None = None,
    splits: Sequence[str] = (DEVELOPMENT, SEALED),
) -> list[tuple[tasks.Unit, tasks.Instance, str]]:
    """Every run of an evaluation, in order: each unit's development
    repeats, then the sealed runs of every unit."""
    sealed_split = tasks.load_sealed(config.sealed)
    runs, finals = [], []
    for unit_id in units or config.units:
        unit = tasks.UNITS[unit_id]
        development, final = instances(config, sealed_split, unit_id)
        if DEVELOPMENT in splits:
            runs += [
                (unit, i, fixture_name(config.prefix, unit_id, DEVELOPMENT, i.repeat))
                for i in development
            ]
        if SEALED in splits and final is not None:
            finals.append(
                (unit, final, fixture_name(config.prefix, unit_id, SEALED, 1))
            )
    return runs + finals


def write_placeholders(
    config: EvaluationConfig,
    out: Path | None = None,
    *,
    units: Sequence[str] | None = None,
    seed: int = 1,
    defect: bool = False,
) -> list[Path]:
    """Write the scripted placeholder's traces of ``config`` to ``out``
    (default: the evaluation's fixture directory). ``defect`` writes
    version 2, with the deliberate defect on T6."""
    directory = config.fixtures if out is None else out
    directory.mkdir(parents=True, exist_ok=True)
    pictures = None
    written = []
    for unit, instance, name in plan(config, units):
        client = candidates.ScriptedClient(unit.id, instance.repeat, seed, defect)
        if isinstance(unit, tasks.QuestionUnit) and unit.with_pictures:
            pictures = pictures or unit.pictures()
            transcript = run_one(client, unit, instance, pictures)
        else:
            transcript = run_one(client, unit, instance, ())
        path = directory / name
        save_recording(path, transcript, PLACEHOLDER_DATE, placeholder=True)
        written.append(path)
    return written


# ---------------------------------------------------------------------------
# The live recording


@dataclass
class GuardedClient:
    """``client`` with a provider's error turned into the run's last
    message (``PROVIDER_MARK``), with no tool call, so that the run ends and
    is saved; the error's text names no key (the clients' errors never
    contain one, and the recording is redacted besides)."""

    client: Any
    failed: str | None = None

    @property
    def model(self) -> str:
        return self.client.model

    @property
    def secrets(self) -> tuple[Secret, ...]:
        return self.client.secrets

    @property
    def last_usage(self) -> dict[str, int] | None:
        # A request the provider refused returned no completion and no
        # usage: it is counted at zero tokens, and the spend ledger names
        # the provider's error beside it.
        if self.failed:
            return {"input_tokens": 0, "output_tokens": 0}
        return getattr(self.client, "last_usage", None)

    def complete(
        self, system: str, conversation: Sequence[Turn], tools: Sequence[ToolSpec]
    ) -> ModelMessage:
        try:
            return self.client.complete(system, conversation, tools)
        except RuntimeError as error:
            self.failed = f"{type(error).__name__}: {str(error).splitlines()[0]}"
            return ModelMessage(f"{PROVIDER_MARK} {self.failed}", ())


class RecordingRefused(RuntimeError):
    """A recording the fixed rules do not allow, with the reason."""


def _metering(path: Path) -> dict[str, Any]:
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"runs": {}}


def _write_metering(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def freeze(
    config: EvaluationConfig, *, metering: Path, today: str | None = None
) -> dict[str, Any]:
    """Record the freeze of the candidate in the metering file, after the
    development runs and before any sealed run; returns the freeze."""
    data = _metering(metering)
    if "freeze" in data:
        raise RecordingRefused(
            f"a freeze is already recorded in {metering}: the candidate is frozen once"
        )
    sealed = [
        name
        for _, _, name in plan(config, config.units, (SEALED,))
        if (config.fixtures / name).exists()
    ]
    if sealed:
        raise RecordingRefused(
            f"{sealed[0]} exists: the freeze comes before every sealed run"
        )
    candidate = candidates.load_candidate(config.candidate)
    identity = candidates.identity(candidate, config.units)
    data["freeze"] = {
        "candidate": identity["candidate"],
        "digests": identity,
        "version": candidate.version,
        "development": development_traces(config),
        "frozen": today or datetime.date.today().isoformat(),
    }
    data.setdefault("runs", {})
    _write_metering(metering, data)
    return data["freeze"]


def _check_freeze(
    config: EvaluationConfig, metering: Path, frozen_digest: str | None
) -> str:
    """The frozen digest a sealed run is recorded under, or the refusal."""
    recorded = _metering(metering).get("freeze")
    if recorded is None:
        raise RecordingRefused(
            f"no freeze is recorded in {metering}: run the command 'freeze'"
            " after the development runs"
        )
    if frozen_digest != recorded["candidate"]:
        raise RecordingRefused(
            "a sealed run is recorded only for the frozen candidate: give"
            f" --frozen-digest as recorded under 'freeze' in {metering}"
        )
    candidate = candidates.load_candidate(config.candidate)
    if candidates.identity(candidate, config.units)["candidate"] != frozen_digest:
        raise RecordingRefused(
            "the candidate (its configuration, interface, or code) changed since"
            f" the freeze recorded in {metering}"
        )
    now, then = development_traces(config), recorded["development"]
    changed = sorted(n for n in set(now) | set(then) if now.get(n) != then.get(n))
    if changed:
        raise RecordingRefused(
            f"the development trace {changed[0]} changed since the freeze"
        )
    return frozen_digest


def record_live(
    client: Any,
    config: EvaluationConfig,
    *,
    split: str,
    prices: Prices,
    spend_ledger: Path,
    metering: Path,
    units: Sequence[str] | None = None,
    frozen_digest: str | None = None,
    today: str | None = None,
    on_run: Callable[[str, dict[str, Any]], None] | None = None,
) -> list[dict[str, Any]]:
    """Record the runs of ``split`` with ``client`` into the evaluation's
    fixture directory, metered, under the rules of ``config.recording``.
    Returns one entry per run recorded (or stopped)."""
    candidate = candidates.load_candidate(config.candidate)
    chosen = tuple(units or config.units)
    ceiling = float(config.recording.get("ceiling_eur", candidate.ceiling_eur))
    if ceiling > candidate.ceiling_eur:
        raise RecordingRefused(
            f"the recording's ceiling EUR {ceiling:g} is above the candidate's"
            f" EUR {candidate.ceiling_eur:g}"
        )
    reserve = float(config.recording.get("reserve_final_eur", 0.0))
    frozen = None
    if split == SEALED:
        frozen = _check_freeze(config, metering, frozen_digest)
        limit = ceiling
    else:
        if "freeze" in _metering(metering):
            raise RecordingRefused(
                f"a freeze is recorded in {metering}: no development run follows it"
            )
        limit = ceiling - reserve
    today = today or datetime.date.today().isoformat()
    config.fixtures.mkdir(parents=True, exist_ok=True)
    done = []
    for unit, instance, name in plan(config, chosen, (split,)):
        path = config.fixtures / name
        if path.exists():
            raise RecordingRefused(
                f"{path.name} exists: a recorded run is never re-run silently"
            )
        spent = spent_so_far(spend_ledger)
        if spent >= limit:
            entry = {
                "fixture": name,
                "stopped": f"the spend EUR {spent:.2f} reached"
                f" the limit EUR {limit:g} of the {split} runs",
            }
            done.append(entry)
            break
        guarded = GuardedClient(client)
        metered = MeteredClient(guarded, prices, ceiling_eur=limit, spent_before=spent)
        transcript = run_one(metered, unit, instance)
        save_recording(path, transcript, today, *metered.secrets)
        summary = metered.summary()
        entry = {
            "fixture": name,
            "unit": unit.id,
            "split": split,
            "repeat": instance.repeat,
            "model": metered.model,
            "input_tokens": summary["input_tokens"],
            "output_tokens": summary["output_tokens"],
            "cost_eur": summary["cost_eur"],
            "stopped": summary["stop_reason"],
            "provider_error": guarded.failed,
            "recorded": today,
        }
        if frozen is not None:
            entry["frozen_digest"] = frozen
        add_to_ledger(spend_ledger, {**entry, "product": "testbench"})
        data = _metering(metering)
        data["runs"][name] = {
            k: entry[k]
            for k in ("input_tokens", "output_tokens", "cost_eur", "frozen_digest")
            if k in entry
        }
        _write_metering(metering, data)
        done.append(entry)
        if on_run is not None:
            on_run(name, entry)
        if metered.stopped:
            break
    return done
