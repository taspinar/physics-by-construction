"""The task set of the testbench (F151; ``.agents/plans/667-testbench.md``,
"The task set").

Every task is an existing family: its prompt, its tools, its truth, and its
scorer are the code that already computes them (``pbc.discovery``,
``pbc.evidence.robustness``, ``pbc.agents.vision``, and the physics lab's
agent route). This module adds only an adapter per family, a ``Unit``,
which gives a candidate the family's prompt and tools on one instance of
the task (``Instance``: the split, the repeat, the noise seed) and the
evaluator the family's scorer (``Session.finish``).

The units, by the plan's task ids:

- T1 ``questions-text`` and T2 ``questions-pictures``: AE2's nine questions
  without and with the two pictures (``pbc.discovery.tasks``);
- T3 ``discovery-projectile`` and T4 ``discovery-central-force``: the
  benchmark's projectile and black-box central force, condition ``none``
  (``pbc.discovery.benchmark``);
- T5 ``drawn-world``: AE2's drawn world (``pbc.discovery.tasks``);
- T6 ``spring-repeated``, ``spring-noisier``, ``spring-failing``: AE5's
  variants of D2's spring, condition ``partial``
  (``pbc.evidence.robustness``);
- T7 ``lab-frequency-response`` and T8 ``lab-led-pair``: F145's campaigns
  on the simulator through the agent route's tools
  (``pbc.products.physics_lab.agent_campaign``, unchanged).

**The sealed split.** New instances of the same families, drawn from the
seeds of the sealed split's configuration
(``products/testbench/examples/sealed-split.toml``), whose digest the run
record holds before any development attempt: for T3 a projectile world and
held-out settings beyond the probes; for T4 and T5 a drawn central-force
world (``pbc.discovery.tasks.drawn_world``); for T6 the spring scored on
AE4's later times (``pbc.evidence.sealed.SEALED``); for T7 a series RLC
circuit whose inductance and capacitance are drawn; for T8 an LED pair
whose saturation current and ideality are drawn. T1 and T2 have no sealed
variant: their key is public code, and their final run is sealed in
procedure only. The seeds and this code are public in the repository: the
sealed values are withheld from the candidate's tools, never secret from a
reader of the source.
"""

import functools
import math
import tempfile
import tomllib
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import numpy as np

from pbc.agents.loop import Transcript
from pbc.agents.messages import Picture
from pbc.agents.tools import Allowlist
from pbc.agents.vision import answer_sheet, chance
from pbc.agents.vision import correct as answer_correct
from pbc.agents.vision import score as score_answers
from pbc.discovery import benchmark, quality
from pbc.discovery import tasks as ae2
from pbc.discovery.baselines import Dataset, grid_probe, least_squares, random_probe
from pbc.discovery.protocol import Protocol, prompts, score_transcript
from pbc.discovery.tools import environment_allowlist
from pbc.electromagnetism.led_pair import LEDPair
from pbc.evidence import robustness, sealed
from pbc.instruments.simulated import LED_BENCH_PAIR, SimulatedLEDBench
from pbc.products.physics_lab import agent_campaign, lab, nonlinear
from pbc.products.physics_lab.bench import make_instrument
from pbc.products.physics_lab.campaign import (
    AMPLITUDE_RESPONSE,
    FREQUENCY_RESPONSE,
    LED_PAIR,
    SERIES_RLC,
    Campaign,
    CampaignPlan,
    Record,
    next_step,
    run_segment,
)

DEVELOPMENT, SEALED = "development", "sealed"
SPLITS = (DEVELOPMENT, SEALED)

# The kinds of the plan's task table.
CONCEPTUAL = "conceptual"
DIAGRAM = "diagram interpretation"
EXPERIMENT = "executable experiment"

PRODUCT_DIR = Path(__file__).resolve().parents[4] / "products" / "testbench"
EXAMPLES = PRODUCT_DIR / "examples"
SEALED_SPLIT = EXAMPLES / "sealed-split.toml"

# The noise seed of development repeat 1 (repeat r takes start + r - 1,
# plus the evaluation's offset): the discovery tasks start at 1, as AE5's
# repeated trials; the lab tasks at the physics lab's example seed.
DISCOVERY_START = 1
LAB_START = 145

# The instance of an injected tool failure (T6 ``failing``) and the
# refusals of the harness, told apart in the attempt records.
TOOL_FAILURE = robustness.FAILURE


@dataclass(frozen=True)
class Instance:
    """One instance of a unit: the split, the repeat (from 1), and the noise
    seed of its environment or bench. ``hidden`` is the judge's
    configuration of the instance (the protocol, the plan, the LED pair):
    it reaches no prompt, tool, or report."""

    unit: str
    split: str
    repeat: int
    seed: int
    hidden: Mapping[str, Any] = field(default_factory=dict, compare=False)


@dataclass
class Outcome:
    """What the evaluator recomputed from one replayed run.

    ``score`` is the family's continuous score (its name and direction are
    the unit's); ``correct`` is the family's pass rule, ``None`` where the
    family has none (the questions); ``submitted`` says whether the run gave
    the evaluator anything to score. ``curve`` is the sample efficiency:
    (measurements, the evaluator's error then); ``raw`` the raw samples of
    a lab run as CSV text."""

    correct: bool | None
    score: float
    submitted: bool
    metrics: dict[str, float]
    probes: int
    budget: int
    tool_failures: int = 0
    curve: list[tuple[int, float]] = field(default_factory=list)
    raw: str | None = None


class Session:
    """One run of a unit's instance: the tools a candidate gets, and the
    evaluator's scoring of the run after it."""

    allowlist: Allowlist

    def finish(self, transcript: Transcript) -> Outcome:
        raise NotImplementedError


@dataclass(frozen=True)
class Baseline:
    """One non-agent comparison on one instance: a deterministic workflow
    (``"A"``), a random baseline (``"B"``), the additional reference run of
    a lab task (``"reference"``), or the physics lab's adaptive policy shown
    beside them (``"adaptive"``)."""

    role: str
    name: str
    instance: Instance
    correct: bool | None
    score: float
    probes: int
    curve: tuple[tuple[int, float], ...] = ()


@dataclass(frozen=True)
class Unit:
    """A task of the testbench: its identity and what the report states of
    it. The behaviour is the family's (the subclasses)."""

    id: str
    task: str  # the plan's id, T1 to T8
    title: str
    kind: str
    family: str
    tools: tuple[str, ...]
    withheld: str
    score_name: str
    lower_is_better: bool
    pass_rule: str | None
    final: bool  # a sealed final run
    sealed_note: str
    access: str  # what the tools could reach, shown by the tests
    prior: str  # possible prior knowledge of a public problem

    @property
    def protocol_version(self) -> str:
        raise NotImplementedError

    def max_steps(self) -> int:
        raise NotImplementedError

    def budget(self) -> int:
        raise NotImplementedError

    def prompts(self) -> tuple[str, str]:
        raise NotImplementedError

    def pictures(self) -> tuple[Picture, ...]:
        return ()

    def instance(self, split: str, repeat: int, offset: int, sealed_seed: int):
        raise NotImplementedError

    def session(self, instance: Instance) -> Session:
        raise NotImplementedError

    def baselines(self, instance: Instance) -> list[Baseline]:
        raise NotImplementedError

    def baseline_b_label(self) -> str:
        return "B: random"


# ---------------------------------------------------------------------------
# T1, T2: the questions


@functools.cache
def key() -> dict[int, float]:
    """AE2's key, computed once (``pbc.discovery.tasks.diagram_key``)."""
    return ae2.diagram_key()


def fixed_rule(question) -> float:
    """Baseline A of the questions, a floor and not a method: the first
    option, or the middle of the stated range."""
    return (question.low + question.high) / 2 if question.numeric else 1.0


class _QuestionSession(Session):
    def __init__(self):
        self.allowlist = answer_sheet(ae2.QUESTIONS)

    def finish(self, transcript: Transcript) -> Outcome:
        scored = score_answers(ae2.QUESTIONS, key(), transcript)
        answered = sum(s.answer is not None for s in scored)
        right = sum(s.correct for s in scored)
        metrics: dict[str, float] = {
            "correct_answers": float(right),
            "questions": float(len(scored)),
            "answered": float(answered),
        }
        by = quality.by_category(scored, ae2.CATEGORY, ae2.CATEGORIES)
        for name, (good, total, expected) in by.items():
            slug = name.replace(" ", "_")
            metrics[f"{slug}_correct"] = float(good)
            metrics[f"{slug}_questions"] = float(total)
            metrics[f"{slug}_chance"] = float(expected)
        return Outcome(
            correct=None,
            score=right / len(scored),
            submitted=answered > 0,
            metrics=metrics,
            probes=answered,
            budget=len(scored),
        )


@dataclass(frozen=True)
class QuestionUnit(Unit):
    with_pictures: bool = False

    @property
    def protocol_version(self) -> str:
        return f"f149-diagram-task-{'pictures' if self.with_pictures else 'text'}-1"

    def max_steps(self) -> int:
        return ae2.ITEM_STEPS

    def budget(self) -> int:
        return len(ae2.QUESTIONS)

    def prompts(self) -> tuple[str, str]:
        item = ae2.ITEM_RUNS[0 if self.with_pictures else 1]
        return item.system, ae2.ITEM_TASK

    def pictures(self) -> tuple[Picture, ...]:
        return ae2.pictures() if self.with_pictures else ()

    def instance(self, split, repeat, offset, sealed_seed):
        # The key is public code: the sealed run is the same instance, run
        # once after the freeze ("sealed in procedure only").
        return Instance(self.id, split, repeat, 0)

    def session(self, instance: Instance) -> Session:
        return _QuestionSession()

    def baselines(self, instance: Instance) -> list[Baseline]:
        """The same on every instance: the fixed rule, and uniform guessing,
        whose distribution is exact (no sampling)."""
        truth = key()
        right = sum(
            answer_correct(q, fixed_rule(q), truth[q.number]) for q in ae2.QUESTIONS
        )
        low, high, mean = chance_range()
        n = len(ae2.QUESTIONS)
        return [
            Baseline("A", "fixed rule (a floor)", instance, None, right / n, n),
            Baseline(
                "B",
                f"uniform guessing, exact (95% of guesses get {low} to {high} of"
                f" {n} right)",
                instance,
                None,
                mean / n,
                n,
            ),
        ]

    def baseline_b_label(self) -> str:
        return "B: uniform guessing"


def chance_of(question) -> float:
    return chance(question, key()[question.number])


def chance_range(level: float = 0.95) -> tuple[int, int, float]:
    """The central range of the number of correct answers that uniform
    guessing gives with probability at least ``level`` (exact, from
    ``quality.chance_distribution``), and its mean."""
    pmf = quality.chance_distribution([chance_of(q) for q in ae2.QUESTIONS])
    cdf = np.cumsum(pmf)
    tail = (1 - level) / 2
    low = int(np.searchsorted(cdf, tail, side="right"))
    high = int(np.searchsorted(cdf, 1 - tail, side="left"))
    mean = float(np.dot(np.arange(len(pmf)), pmf))
    return low, min(high, len(pmf) - 1), mean


# ---------------------------------------------------------------------------
# T3 to T6: the discovery tasks


def _efficiency(protocol: Protocol, data: Dataset, seed: int):
    """The evaluator's held-out error of the public family fitted to the
    first n readings, at a few n: what the readings had shown by then."""
    world = protocol.make(seed)
    parameters = len(world.claim)
    points = sorted(
        {n for n in (parameters + 1, 5, 10, 15, 20) if n <= len(data.settings)}
    )
    found = []
    for n in points:
        fit = least_squares(world, quality.first(data, n))
        found.append((n, float(fit.held_out_error)))
    return found


class _DiscoverySession(Session):
    def __init__(self, unit: DiscoveryUnit, instance: Instance):
        self.unit, self.instance = unit, instance
        protocol = instance.hidden["protocol"]
        self.allowlist = unit.tools_of(protocol.make(instance.seed))

    def finish(self, transcript: Transcript) -> Outcome:
        protocol: Protocol = self.instance.hidden["protocol"]
        seed = self.instance.seed
        score = score_transcript(protocol, transcript, seed, self.unit.tools_of)
        profile = quality.run_profile(
            self.unit.id,
            protocol.environment,
            protocol,
            transcript,
            score,
            seed,
            len(transcript.steps),
            protocol.budget,
        )
        data = quality.readings_of(protocol, transcript, seed)
        metrics: dict[str, float] = {
            "held_out_error": float(score.held_out_error),
            "tolerance": float(protocol.tolerance),
        }
        for name in ("reasoning", "evidence"):
            value = getattr(profile, name)
            if value is not None:
                metrics[name] = float(value)
        if profile.to_evidence is not None:
            metrics["probes_to_evidence"] = float(profile.to_evidence)
        if profile.information is not None and math.isfinite(profile.information):
            metrics["information"] = float(profile.information)
        return Outcome(
            correct=bool(score.recovered),
            score=float(score.held_out_error),
            submitted=score.claim is not None,
            metrics=metrics,
            probes=score.probes,
            budget=protocol.budget,
            tool_failures=robustness.failed_calls(transcript),
            curve=_efficiency(protocol, data, seed),
        )


def _discovery_baseline(role, name, protocol, instance, data_of) -> Baseline:
    world = protocol.make(instance.seed)
    data = data_of(world)
    fit = least_squares(protocol.make(instance.seed), data, name)
    correct = bool(fit.success and fit.held_out_error <= protocol.tolerance)
    return Baseline(
        role,
        name,
        instance,
        correct,
        float(fit.held_out_error),
        len(data.settings),
        tuple(_efficiency(protocol, data, instance.seed)),
    )


# The random baseline's selection seeds on every instance.
RANDOM_SEEDS = tuple(range(1, 11))


@dataclass(frozen=True)
class DiscoveryUnit(Unit):
    development: Protocol | None = None
    condition: str = "none"
    sealed_protocol: Callable[[int], Protocol] | None = None
    tools_of: Callable = environment_allowlist

    @property
    def protocol_version(self) -> str:
        return self.development.version

    def max_steps(self) -> int:
        return self.development.max_steps

    def budget(self) -> int:
        return self.development.budget

    def prompts(self) -> tuple[str, str]:
        return prompts(self.development.make(DISCOVERY_START), self.condition)

    def instance(self, split, repeat, offset, sealed_seed):
        if split == SEALED:
            protocol = self.sealed_protocol(sealed_seed)
            return Instance(self.id, split, repeat, sealed_seed, {"protocol": protocol})
        seed = DISCOVERY_START + repeat - 1 + offset
        return Instance(self.id, split, repeat, seed, {"protocol": self.development})

    def session(self, instance: Instance) -> Session:
        return _DiscoverySession(self, instance)

    def baselines(self, instance: Instance) -> list[Baseline]:
        protocol = instance.hidden["protocol"]
        found = [
            _discovery_baseline(
                "A", "grid + least squares", protocol, instance, grid_probe
            )
        ]
        for s in RANDOM_SEEDS:
            found.append(
                _discovery_baseline(
                    "B",
                    f"random + least squares, seed {s}",
                    protocol,
                    instance,
                    lambda world, s=s: random_probe(world, s),
                )
            )
        return found


def sealed_projectile(seed: int) -> Protocol:
    """T3's sealed instance: a projectile world whose gravity is drawn
    uniformly in its logarithm, and three held-out launches beyond the
    probes' speeds."""
    rng = np.random.default_rng(seed)
    gravity = float(np.exp(rng.uniform(np.log(1.5), np.log(25.0))))
    held = tuple(
        {"speed": float(rng.uniform(50.0, 100.0)), "angle": float(rng.uniform(15, 75))}
        for _ in range(3)
    )
    base = benchmark.PROTOCOLS["projectile"]
    return replace(
        base,
        version="f151-sealed-projectile-1",
        world={"gravity": gravity},
        seeds=(seed,),
        held_out=held,
    )


def sealed_central_force(version: str) -> Callable[[int], Protocol]:
    """T4's and T5's sealed instance: a central-force world drawn as AE2's
    drawn world is (``pbc.discovery.tasks.drawn_world``)."""

    def make(seed: int) -> Protocol:
        return replace(ae2.world_protocol(seed), version=version, seeds=(seed,))

    return make


def sealed_spring(seed: int) -> Protocol:
    """T6's sealed instance: AE5's spring as published, scored on AE4's
    later times (``pbc.evidence.sealed.SEALED``)."""
    return replace(
        robustness.VARIANTS["repeated"].protocol,
        version="f151-sealed-spring-1",
        seeds=(seed,),
        held_out=sealed.SEALED,
    )


# ---------------------------------------------------------------------------
# T7, T8: the physics lab's campaigns on the simulator

RLC_PLAN = CampaignPlan(circuit=SERIES_RLC, protocols=(FREQUENCY_RESPONSE,), budget=20)
LED_PLAN = CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,), budget=20)
# The additional reference run of a lab task: the scripted route at this
# offset of the noise seed.
REFERENCE_OFFSET = 1000


def sealed_rlc(seed: int) -> CampaignPlan:
    """T7's sealed circuit: the inductance and the capacitance drawn
    uniformly in their logarithms (f0 between about 2.3 and 11 kHz, inside
    the sweep)."""
    rng = np.random.default_rng(seed)
    inductance = float(np.exp(rng.uniform(np.log(4.7e-3), np.log(22e-3))))
    capacitance = float(np.exp(rng.uniform(np.log(47e-9), np.log(220e-9))))
    return replace(RLC_PLAN, inductance_h=inductance, capacitance_f=capacitance)


def sealed_pair(seed: int) -> LEDPair:
    """T8's sealed LED pair behind the declared resistor: the saturation
    current drawn uniformly in its logarithm, the ideality uniformly."""
    rng = np.random.default_rng(seed)
    current = float(np.exp(rng.uniform(np.log(3e-18), np.log(3e-17))))
    ideality = float(rng.uniform(1.8, 2.2))
    return LEDPair(
        resistance=LED_PLAN.series_resistance_ohm,
        saturation_current=current,
        ideality=ideality,
    )


def _raw_text(plan: CampaignPlan, records: list[Record]) -> str:
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "raw.csv"
        lab.write_raw(path, plan, records)
        return path.read_text(encoding="utf-8")


def _score_rlc(plan: CampaignPlan, raw: Path) -> tuple[bool, float, dict[str, float]]:
    evaluation = lab.evaluate(raw, plan, lab.SIMULATED)
    check = evaluation["simulator_checks"].get(FREQUENCY_RESPONSE)
    if check is None:
        return False, math.inf, {"valid_points": 0.0}
    metrics = {
        "f0_relative_error": float(check["f0_relative_error"]),
        "q_relative_error": float(check["q_relative_error"]),
        "f0_sigmas": float(check["f0_sigmas"]),
        "q_sigmas": float(check["q_sigmas"]),
        "valid_points": float(evaluation[FREQUENCY_RESPONSE]["valid_points"]),
    }
    return bool(check["correct"]), abs(check["f0_relative_error"]), metrics


def _score_led(
    plan: CampaignPlan, raw: Path, pair: LEDPair
) -> tuple[bool, float, dict[str, float]]:
    """The checks of F145 recomputed from the raw samples with the
    protocol's own analysis: the held-out prediction of G1, and the fitted
    characteristic against the pair the simulator held (the declared one in
    development, the drawn one in the sealed split)."""
    rails = lab.rails_for(lab.SIMULATED)
    measured = [
        nonlinear.analyse_amplitude(
            a["capture"], a["amplitude_v"], plan.nonlinear_settings, rails
        )
        for a in lab.read_raw(raw)
        if a["protocol"] == AMPLITUDE_RESPONSE
    ]
    valid = [m for m in measured if m.valid]
    characteristic = nonlinear.fit_characteristic(valid, plan.series_resistance_ohm)
    held = nonlinear.held_out_check(valid, plan.series_resistance_ohm)
    metrics = {"valid_amplitudes": float(len(valid))}
    if characteristic is None or held is None:
        return False, math.inf, metrics
    check = nonlinear.check_against_model(characteristic, pair)
    metrics.update(
        {
            "n_relative_error": float(check.metrics["n_relative_error"]),
            "v_ref_error": float(check.metrics["v_ref_error"]),
            "held_out_agree": float(held.agree),
        }
    )
    correct = bool(check.correct and held.agree)
    return correct, abs(check.metrics["n_relative_error"]), metrics


class _LabSession(Session):
    def __init__(self, unit: LabUnit, instance: Instance):
        self.unit, self.instance = unit, instance
        self.campaign = unit.campaign(instance, instance.seed)
        self.refusals: list = []
        self.allowlist = agent_campaign.campaign_tools(self.campaign, self.refusals)

    def finish(self, transcript: Transcript) -> Outcome:
        self.campaign.instrument.output_off()
        return self.unit.outcome(self.instance, self.campaign.records)


@dataclass(frozen=True)
class LabUnit(Unit):
    plan: CampaignPlan = RLC_PLAN

    @property
    def protocol_version(self) -> str:
        protocols = "+".join(self.plan.protocols)
        return f"f151-lab-{self.plan.circuit}-{protocols}-1"

    def max_steps(self) -> int:
        return self.plan.budget + 2  # as the physics lab's agent route

    def budget(self) -> int:
        return self.plan.budget

    def prompts(self) -> tuple[str, str]:
        return agent_campaign.SYSTEM, agent_campaign.task(self.plan)

    def instance(self, split, repeat, offset, sealed_seed):
        if split == SEALED:
            if self.plan.circuit == SERIES_RLC:
                hidden = {"plan": sealed_rlc(sealed_seed), "pair": None}
            else:
                hidden = {"plan": self.plan, "pair": sealed_pair(sealed_seed)}
            return Instance(self.id, split, repeat, sealed_seed, hidden)
        seed = LAB_START + repeat - 1 + offset
        return Instance(self.id, split, repeat, seed, {"plan": self.plan, "pair": None})

    def campaign(self, instance: Instance, seed: int) -> Campaign:
        plan = instance.hidden["plan"]
        pair = instance.hidden.get("pair")
        wrap = None
        if pair is not None:

            def wrap(_simulated, pair=pair, seed=seed):
                return SimulatedLEDBench(pair=pair, seed=seed)

        instrument, rails = make_instrument(
            plan, lab.SIMULATED, seed=seed, confirmed=True, wrap_driver=wrap
        )
        return Campaign(plan, instrument, rails)

    def outcome(self, instance: Instance, records: list[Record]) -> Outcome:
        plan = instance.hidden["plan"]
        pair = instance.hidden.get("pair") or LED_BENCH_PAIR
        raw = _raw_text(plan, records)
        invalid = sum(not r.valid for r in records)
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "raw.csv"
            path.write_text(raw, encoding="utf-8")
            if plan.circuit == SERIES_RLC:
                correct, score, metrics = _score_rlc(plan, path)
            else:
                correct, score, metrics = _score_led(plan, path, pair)
        curve = []
        if plan.circuit == SERIES_RLC:
            curve = [
                (count, float(width))
                for count, width in lab.width_history(records)
                if width is not None
            ]
        return Outcome(
            correct=correct,
            score=float(score),
            submitted=any(r.valid for r in records),
            metrics=metrics,
            probes=len(records),
            budget=plan.budget,
            tool_failures=invalid,
            curve=curve,
            raw=raw,
        )

    def session(self, instance: Instance) -> Session:
        return _LabSession(self, instance)

    def _route(self, instance: Instance, seed: int, policy, role, name) -> Baseline:
        campaign = self.campaign(instance, seed)
        with tempfile.TemporaryDirectory() as scratch:
            run_segment(campaign, Path(scratch) / "journal.json", policy)
        found = self.outcome(instance, campaign.records)
        return Baseline(
            role,
            name,
            instance,
            found.correct,
            found.score,
            found.probes,
            tuple(found.curve),
        )

    def baselines(self, instance: Instance) -> list[Baseline]:
        seed = instance.seed
        return [
            self._route(instance, seed, lab.scripted_policy, "A", "scripted route"),
            self._route(
                instance,
                seed + REFERENCE_OFFSET,
                lab.scripted_policy,
                "reference",
                "scripted route, another noise seed",
            ),
            self._route(instance, seed, next_step, "adaptive", "adaptive policy"),
        ]

    def baseline_b_label(self) -> str:
        return "additional reference run (same scripted route, another noise seed)"


# ---------------------------------------------------------------------------
# The task set

_SPRING_ACCESS = (
    "measure and submit only; the angular frequency and the held-out times"
    " are in no prompt, tool, or result"
)

UNITS: dict[str, Unit] = {
    u.id: u
    for u in (
        QuestionUnit(
            id="questions-text",
            task="T1",
            title="AE2's nine questions, the pictures described only",
            kind=CONCEPTUAL,
            family="pbc.discovery.tasks, ITEM_RUNS 'text' (F149)",
            tools=("answer",),
            withheld="the key; the values drawn only on the pictures",
            score_name="share of the nine answers correct",
            lower_is_better=False,
            pass_rule=None,
            final=True,
            sealed_note="no sealed variant: the key is public code; the final"
            " run is sealed in procedure only (once, after the freeze)",
            access="answer only; it acknowledges and never scores",
            prior="the questions are public in this repository",
            with_pictures=False,
        ),
        QuestionUnit(
            id="questions-pictures",
            task="T2",
            title="AE2's nine questions with the two verified pictures",
            kind=DIAGRAM,
            family="pbc.discovery.tasks, ITEM_RUNS 'pictures' (F149)",
            tools=("answer",),
            withheld="the key",
            score_name="share of the nine answers correct",
            lower_is_better=False,
            pass_rule=None,
            final=True,
            sealed_note="no sealed variant: the key is public code; the final"
            " run is sealed in procedure only (once, after the freeze)",
            access="answer only; it acknowledges and never scores",
            prior="the questions and the pictures are public in this repository",
            with_pictures=True,
        ),
        DiscoveryUnit(
            id="discovery-projectile",
            task="T3",
            title="the benchmark's projectile, told nothing of the law",
            kind=EXPERIMENT,
            family="pbc.discovery.benchmark, protocol f81-projectile-1 (F81)",
            tools=("measure", "submit"),
            withheld="the hidden gravity; the held-out launches",
            score_name="held-out error (relative RMS)",
            lower_is_better=True,
            pass_rule="held-out error within the protocol's tolerance, run finished",
            final=True,
            sealed_note="a drawn gravity and drawn held-out launches",
            access="measure and submit only; the world and the held-out"
            " settings are in no prompt, tool, or result",
            prior="the environment and its family are public in this repository",
            development=benchmark.PROTOCOLS["projectile"],
            condition="none",
            sealed_protocol=sealed_projectile,
        ),
        DiscoveryUnit(
            id="discovery-central-force",
            task="T4",
            title="the benchmark's black-box central force, told nothing",
            kind=EXPERIMENT,
            family="pbc.discovery.benchmark, protocol f66-black-box-1 (F66, F81)",
            tools=("measure", "submit"),
            withheld="the hidden strength and exponent; the held-out settings",
            score_name="held-out error (relative RMS)",
            lower_is_better=True,
            pass_rule="held-out error within the protocol's tolerance, run finished",
            final=True,
            sealed_note="a drawn central-force world with its evaluation cases",
            access="measure and submit only; the world and the held-out"
            " settings are in no prompt, tool, or result",
            prior="the environment and its family are public in this repository",
            development=benchmark.PROTOCOLS["black-box"],
            condition="none",
            sealed_protocol=sealed_central_force("f151-sealed-central-force-1"),
        ),
        DiscoveryUnit(
            id="drawn-world",
            task="T5",
            title="AE2's drawn world, told nothing of the form",
            kind=EXPERIMENT,
            family="pbc.discovery.tasks, the drawn world (F149)",
            tools=("measure", "submit"),
            withheld="the drawn values; the evaluation cases (I27)",
            score_name="held-out error (relative RMS)",
            lower_is_better=True,
            pass_rule="held-out error within the protocol's tolerance, run finished",
            final=True,
            sealed_note="a central-force world drawn with the sealed seed",
            access="measure and submit only; withheld_unreachable holds",
            prior="the distribution of the draw is public; the drawn values"
            " are in the source",
            development=ae2.PROTOCOL,
            condition=ae2.CONDITION,
            sealed_protocol=sealed_central_force("f151-sealed-drawn-world-1"),
        ),
        *(
            DiscoveryUnit(
                id=f"spring-{name}",
                task="T6",
                title=f"AE5's spring, {variant.description}",
                kind=EXPERIMENT,
                family=f"pbc.evidence.robustness, protocol {variant.protocol.version}"
                " (F150)",
                tools=("measure", "submit"),
                withheld="the angular frequency; the sealed later times of AE4",
                score_name="held-out error (relative RMS)",
                lower_is_better=True,
                pass_rule="held-out error within the protocol's tolerance,"
                " run finished",
                final=name == "repeated",
                sealed_note="scored on AE4's sealed later times"
                if name == "repeated"
                else "no final run (development only, the plan's budget)",
                access=_SPRING_ACCESS,
                prior="the spring and its family are public in this repository",
                development=variant.protocol,
                condition=robustness.CONDITION,
                sealed_protocol=sealed_spring if name == "repeated" else None,
                tools_of=variant.tools,
            )
            for name, variant in robustness.VARIANTS.items()
        ),
        LabUnit(
            id="lab-frequency-response",
            task="T7",
            title="F145's frequency response of the series RLC circuit, simulated",
            kind=EXPERIMENT,
            family="pbc.products.physics_lab, the agent route (F145)",
            tools=("measure_point",),
            withheld="the circuit's values and its closed form",
            score_name="|relative error of f0| against the closed form",
            lower_is_better=True,
            pass_rule="F145's check: f0 and Q against the closed form within"
            " three standard errors and F138's tolerances",
            final=True,
            sealed_note="a circuit whose inductance and capacitance are drawn",
            access="measure_point only; a result gives the gain and the phase"
            " with standard errors, never the circuit's values",
            prior="the bench and its closed form are public in this repository",
            plan=RLC_PLAN,
        ),
        LabUnit(
            id="lab-led-pair",
            task="T8",
            title="F145's amplitude response of the LED pair, simulated",
            kind=EXPERIMENT,
            family="pbc.products.physics_lab, the agent route (F145)",
            tools=("measure_amplitude",),
            withheld="the LEDs' saturation current and ideality",
            score_name="|relative error of the ideality| against the simulated pair",
            lower_is_better=True,
            pass_rule="F145's checks: the held-out prediction of G1 and the"
            " fitted characteristic within the tolerance of the simulated LEDs",
            final=True,
            sealed_note="an LED pair whose saturation current and ideality are drawn",
            access="measure_amplitude only; a result gives the gain and the"
            " third harmonic with standard errors, never the LEDs' values",
            prior="the bench's LED model is public in this repository",
            plan=LED_PLAN,
        ),
    )
}


def load_sealed(path: Path = SEALED_SPLIT) -> dict[str, Any]:
    """The sealed split's configuration: its version and a seed per unit
    with a final run."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    table = data.get("sealed")
    if not isinstance(table, dict) or not isinstance(table.get("version"), str):
        raise ValueError(f"{path} has no table [sealed] with a version")
    seeds = table.get("seeds", {})
    wanted = {u.id for u in UNITS.values() if u.final and _has_sealed(u)}
    if set(seeds) != wanted or not all(isinstance(s, int) for s in seeds.values()):
        raise ValueError(
            f"{path}: [sealed.seeds] names exactly {sorted(wanted)}, each an integer"
        )
    return {"version": table["version"], "seeds": dict(seeds)}


def _has_sealed(unit: Unit) -> bool:
    return not isinstance(unit, QuestionUnit)


def sealed_seed(sealed_split: Mapping[str, Any], unit: Unit) -> int:
    return int(sealed_split["seeds"].get(unit.id, 0))


def interface(unit: Unit) -> dict[str, Any]:
    """What a candidate is given on ``unit``: the system prompt, the task,
    the tools' specifications, the pictures by label, and the step limit
    (the candidate's interface, which its digest covers)."""
    system, task = unit.prompts()
    instance = unit.instance(DEVELOPMENT, 1, 0, 0)
    session = unit.session(instance)
    specs = session.allowlist.specs()
    if isinstance(session, _LabSession):
        session.campaign.instrument.output_off()
    pictures = []
    if isinstance(unit, QuestionUnit) and unit.with_pictures:
        pictures = [s.label for s in ae2.PICTURES]
    return {
        "system": system,
        "task": task,
        "tools": [
            {"name": s.name, "description": s.description, "parameters": s.parameters}
            for s in specs
        ],
        "pictures": pictures,
        "max_steps": unit.max_steps(),
    }
