"""The candidate: an agent configuration, its identity, and the scripted
placeholder that writes the part 1 traces (F151; the plan's "The candidate
interface", the owner's decision Q1).

**What is evaluated is the full agent configuration, not the model alone.**
A candidate is named and versioned in a configuration file
(``products/testbench/examples/candidate.toml``): the provider, the model,
the harness (``pbc.agents.loop``, ADR 004), the budget rules (the spend
ceiling, the metering of ``MeteredClient``), and, on every task, the task's
own prompts and tools. Its identity (``identity``) is one digest over the
configuration, the interface it is given on every unit (``tasks.interface``:
the prompts, the tools' specifications, the pictures, the step limit), and
the code of the client and the harness, read as files and never imported
here. A supplied agent is another configuration with its own client; this
feature evaluates none.

The default candidate is the physics lab's agent route,
``physics-lab-agent-route``: on T7 and T8 the route itself
(``agent_campaign``, unchanged), on T1 to T6 the route's configuration given
each family's prompt and tools.

``ScriptedClient`` is a deterministic policy in the shape of a model client,
like F145's ``ScriptedCampaignClient`` (which it uses on the lab tasks). It
writes the placeholder traces until the live evaluation records the model;
every trace it writes says "placeholder: scripted policy, not a model", and
no report presents it as a model's result.
"""

import shutil
import tomllib
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from pbc.agents.messages import ModelMessage, ToolCall, ToolResult, ToolSpec, Turn
from pbc.agents.secrets import Secret
from pbc.discovery.baselines import Dataset, least_squares
from pbc.discovery.environment import ENVIRONMENTS
from pbc.discovery.tools import MEASURE, SUBMIT
from pbc.evidence.records import DERIVED, Artifact, digest_file, digest_value
from pbc.products.physics_lab import agent_campaign
from pbc.products.testbench import tasks

PLACEHOLDER = "placeholder: scripted policy, not a model"
CONFIGURATION_FIELDS = {
    "name",
    "version",
    "description",
    "provider",
    "model",
    "harness",
    "ceiling_eur",
    "metering",
}

# The code of the client and the harness, as files below src/pbc: its digest
# is part of the candidate's identity. Read, never imported (the products
# import no provider client, test_products_boundary.py).
SOURCE = Path(__file__).resolve().parents[2]
CODE_FILES = (
    "agents/loop.py",
    "agents/messages.py",
    "agents/tools.py",
    "agents/replay.py",
    "agents/secrets.py",
    "agents/providers.py",
    "agents/vision.py",
    "agents/clients/__init__.py",
    "agents/clients/anthropic.py",
    "agents/clients/openai.py",
    "agents/clients/local.py",
    "products/physics_lab/agent_campaign.py",
    "products/testbench/tasks.py",
)


@dataclass(frozen=True)
class Candidate:
    """A candidate's configuration, read from ``path``."""

    path: Path
    name: str
    version: str
    description: str
    provider: str
    model: str
    harness: str
    ceiling_eur: float
    metering: str
    settings: dict[str, Any] = field(default_factory=dict, compare=False)

    def configuration(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "provider": self.provider,
            "model": self.model,
            "harness": self.harness,
            "ceiling_eur": self.ceiling_eur,
            "metering": self.metering,
        }


def load_candidate(path: Path) -> Candidate:
    """The candidate in the TOML file ``path`` (table ``[candidate]``)."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    table = data.get("candidate")
    if not isinstance(table, dict):
        raise ValueError(f"{path} has no table [candidate]")
    unknown = sorted(set(table) - CONFIGURATION_FIELDS)
    missing = sorted(CONFIGURATION_FIELDS - set(table))
    if unknown or missing:
        raise ValueError(
            f"{path}: [candidate] unknown keys {unknown}, missing keys {missing}"
        )
    if float(table["ceiling_eur"]) <= 0:
        raise ValueError(f"{path}: the ceiling is a positive amount in EUR")
    return Candidate(
        path=path,
        name=str(table["name"]),
        version=str(table["version"]),
        description=str(table["description"]),
        provider=str(table["provider"]),
        model=str(table["model"]),
        harness=str(table["harness"]),
        ceiling_eur=float(table["ceiling_eur"]),
        metering=str(table["metering"]),
        settings=dict(table),
    )


def interfaces(units: Sequence[str]) -> dict[str, Any]:
    """The interface of the candidate on every unit of ``units``."""
    return {u: tasks.interface(tasks.UNITS[u]) for u in units}


def code() -> dict[str, str | None]:
    """The digests of the client's and the harness's code files."""
    return {name: digest_file(SOURCE / name) for name in CODE_FILES}


def identity(candidate: Candidate, units: Sequence[str]) -> dict[str, str]:
    """The digests that identify ``candidate`` on ``units``: of its
    configuration, of its interface on every unit, of its code, and of the
    three together (the candidate's digest)."""
    parts = {
        "configuration": digest_value(candidate.configuration()),
        "interface": digest_value(interfaces(units)),
        "code": digest_value(code()),
    }
    return {**parts, "candidate": digest_value(parts)}


def write_frozen_artifacts(
    candidate: Candidate, units: Sequence[str], directory: Path, root: Path
) -> tuple[Artifact, ...]:
    """Write what identifies the candidate into ``directory`` (below the
    ledger's ``root``): a copy of its configuration file, its interface on
    every unit, and the digests of its code. These are the artifacts it is
    frozen by (``Ledger.freeze``)."""
    import json

    directory.mkdir(parents=True, exist_ok=True)
    configuration = directory / "candidate.toml"
    shutil.copyfile(candidate.path, configuration)
    interface = directory / "interface.json"
    interface.write_text(
        json.dumps(interfaces(units), indent=1, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    files = directory / "code.json"
    files.write_text(json.dumps(code(), indent=1) + "\n", encoding="utf-8")
    return tuple(
        Artifact.of(name, path, root, DERIVED)
        for name, path in (
            ("configuration", configuration),
            ("interface", interface),
            ("code", files),
        )
    )


# ---------------------------------------------------------------------------
# The scripted placeholder

# The deliberate defect of version 2 of the scripted placeholder, for the
# regression test: on T6 its submitted angular frequency is off by this
# factor, and nothing else differs.
DEFECT_FACTOR = 1.5
DEFECT_TASK = "T6"
# Probes per message (the harness's limit) and messages of probes.
_PER_MESSAGE = 4


@dataclass
class ScriptedClient:
    """A deterministic policy in the shape of a model client, for one run of
    one unit's instance. It is not a model.

    - The questions: an answer per question by a fixed rule that turns with
      the repeat (option ``(number + repeat) mod n + 1``; a numeric question
      at a point of its range), four answers per message.
    - The discovery tasks: its budget of probes at settings drawn uniformly
      within the controls with a seed of the policy and the repeat, then
      least squares of the public family on its own readings, submitted.
    - The lab tasks: F145's ``ScriptedCampaignClient`` on the instance's
      plan.

    ``defect`` (version 2) multiplies the submitted angular frequency of
    the spring (T6) by ``DEFECT_FACTOR``."""

    unit: str
    repeat: int
    seed: int = 1
    defect: bool = False
    model: str = PLACEHOLDER
    secrets: tuple[Secret, ...] = ()
    _lab: Any = None

    def complete(
        self, system: str, conversation: Sequence[Turn], tools: Sequence[ToolSpec]
    ) -> ModelMessage:
        unit = tasks.UNITS[self.unit]
        if isinstance(unit, tasks.LabUnit):
            if self._lab is None:
                self._lab = agent_campaign.ScriptedCampaignClient(unit.plan)
            return self._lab.complete(system, conversation, tools)
        step = sum(isinstance(t, ModelMessage) for t in conversation)
        if isinstance(unit, tasks.QuestionUnit):
            return self._question(step)
        return self._discovery(unit, step, conversation, tools)

    def _question(self, step: int) -> ModelMessage:
        from pbc.discovery import tasks as ae2

        questions = ae2.QUESTIONS[step * _PER_MESSAGE : (step + 1) * _PER_MESSAGE]
        if not questions:
            return ModelMessage(
                "Scripted placeholder: every question answered by a fixed"
                " rule; nothing was read from a picture.",
                (),
            )
        calls = []
        for q in questions:
            if q.numeric:
                share = (q.number + self.repeat) % 5 / 4
                value = round(q.low + share * (q.high - q.low), 3)
            else:
                value = (q.number + self.repeat) % len(q.options) + 1
            calls.append(
                ToolCall(
                    id=f"call-{step}-{q.number}",
                    name="answer",
                    arguments={"question": q.number, "value": value},
                )
            )
        return ModelMessage("", tuple(calls))

    def _discovery(self, unit, step, conversation, tools) -> ModelMessage:
        environment = ENVIRONMENTS[unit.development.environment]
        budget = unit.development.budget
        messages = -(-budget // _PER_MESSAGE)
        if step < messages:
            rng = np.random.default_rng([self.seed, self.repeat, step, 151])
            count = min(_PER_MESSAGE, budget - step * _PER_MESSAGE)
            calls = tuple(
                ToolCall(
                    id=f"call-{step}-{n}",
                    name=MEASURE,
                    arguments={
                        c.name: round(float(rng.uniform(c.low, c.high)), 4)
                        for c in environment.controls
                    },
                )
                for n in range(count)
            )
            return ModelMessage("", calls)
        if step == messages:
            claim = self._fit(environment, conversation)
            if claim is None:
                return ModelMessage(
                    "Scripted placeholder: no fit of the readings; no claim.", ()
                )
            return ModelMessage(
                "", (ToolCall(id=f"call-{step}-0", name=SUBMIT, arguments=claim),)
            )
        return ModelMessage(
            "Scripted placeholder: submitted the least-squares fit of the public"
            " family to its own readings.",
            (),
        )

    def _fit(self, environment, conversation) -> dict[str, float] | None:
        results = {t.call_id: t for t in conversation if isinstance(t, ToolResult)}
        public = environment(budget=1)  # the public family; its world unused
        settings, values = [], []
        for turn in conversation:
            if not isinstance(turn, ModelMessage):
                continue
            for call in turn.tool_calls:
                result = results.get(call.id)
                if call.name == MEASURE and result is not None and result.ok:
                    settings.append(dict(call.arguments))
                    values.append(result.content[public.observation.name])
        data = Dataset(tuple(settings), np.array(values), public.observation.sigma)
        fit = least_squares(public, data)
        if fit.claim is None:
            return None
        claim = {}
        for c in public.claim:
            value = fit.claim[c.name]
            if self.defect and tasks.UNITS[self.unit].task == DEFECT_TASK:
                value *= DEFECT_FACTOR if c.name == "omega" else 1.0
            claim[c.name] = round(float(np.clip(value, c.low, c.high)), 6)
        return claim
