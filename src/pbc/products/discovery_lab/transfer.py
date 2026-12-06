"""The transfer exercise (part 2b): registration 13, the method carried to
a thermal system in simulation.

The thermal bench is the physics of ``pbc.discovery.thermal_transfer``
(F147, MD9), imported unchanged: TH-a the bare aluminium sphere (``bare``,
convection and a little radiation), TH-b the sphere in its sheath
(``sheathed``, two heat capacities), both starting at 20 degC. The
excitation is the air temperature, the response the thermometer's reading
(noise 0.05 K): a slow sinusoidal oscillation of the air, 20 + 5 sin(2 pi t
/ P) degC, is the analogue of a sine (registration 1.4: the body read every
10 s over 3 periods after 3 periods of settling, ln|H| and arg H from a
least-squares sine fit at P with a constant, their SEs from the residual
variance); the withheld air step and hot start are the analogues of the
square wave and a new regime.

The bench is not an ``Instrument`` (the contract is electrical); it is a
box behind an allowlist whose one tool, ``oscillate_air(period_s)``, is
bounded to the development periods (600 to 3600 s), so a withheld period,
the step, and the hot start cannot be asked for (criterion 2): the tool
refuses before anything runs, and ``ThermalDevelopmentBench`` refuses again
before the simulation. The evaluator's bench (noise seed 1000000 + the
session's) exists only after the frozen candidates are in the ledger.

Every rule is ``rule``'s (the thermal sigma model of registration 1.5, the
acceptance, the thresholds of the thermal calibration, the decision, D(n),
the design of S3, and the withheld assessment of the addendum to
registration 8.2); the fits are SS, as registered (the addendum to
registration 12 changes nothing of part 2b). The family is Th1, Th2, and
Th-res (``family.THERMAL_MEMBERS``): the exact thermal-electrical RC
analogy, the same linear real-pole mathematics. The linear frozen model
predicts the step and the hot start from its step response. No count of
registration 13 is a requirement; every count is reported as computed, and
nothing here supports a claim beyond the analogy: not about other
mathematical structures, real thermal data, or physical understanding.
Thermal hardware is out of scope.
"""

import functools
import json
import math
import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from scipy.signal import step as lti_step

from pbc.agents.messages import ToolCall
from pbc.agents.tools import Allowlist, Parameter, Tool
from pbc.discovery import thermal_transfer as tt
from pbc.evidence.pilot import environment
from pbc.evidence.records import (
    COMPLETED,
    DERIVED,
    RAW,
    Artifact,
    Attempt,
    Evaluation,
    FinalEvaluation,
    Ledger,
    RunRecord,
    digest_bytes,
    digest_value,
    save,
)
from pbc.products.discovery_lab import calibrate, rule
from pbc.products.discovery_lab.evaluate import (
    Measurement,
    log_and_phase_se,
    predict,
    wrap,
)
from pbc.products.discovery_lab.family import (
    Member,
    member,
    ordered_time_constants,
)
from pbc.products.discovery_lab.identify import Fit, Reading, fit, with_accuracy
from pbc.products.discovery_lab.registration import (
    ADDENDUM_8_2_DIGEST,
    AIR_STEP,
    CI_SEEDS,
    DIGEST,
    EVALUATOR_SEED_OFFSET,
    HOT_START,
    HOT_START_C,
    OPENING_SETTINGS,
    SINE,
    STEP_DURATION_S,
    STEP_INTERVAL_S,
    THERMAL_AIR_AMPLITUDE_K,
    THERMAL_AIR_C,
    THERMAL_NOISE_K,
    THERMAL_READ_INTERVAL_S,
    THERMAL_READ_PERIODS,
    THERMAL_SETTLE_PERIODS,
    VERSION,
    Run,
    Scenario,
    Setting,
    thermal_runs,
)
from pbc.products.discovery_lab.select import S3, Strategy

TOOL = "oscillate_air"
FILE = "thermal.json"
CALIBRATION_FILE = "calibration-thermal.json"
REPORT = "thermal-report.md"
FIGURE = "fig-thermal-transfer.svg"
EVALUATOR = (
    "pbc.products.discovery_lab thermal transfer, withheld evaluation"
    " (the addendum to registration 8.2)"
)
ISOLATION = (
    "The candidate's only tool, oscillate_air, is bounded to the development"
    " periods (600 to 3600 s) and has no other argument; a withheld period,"
    " the air step, and the hot start are refused by the tool and again by"
    " the development bench before the simulation.",
    "The frozen candidates entered the ledger before the evaluator's bench"
    " existed; the evaluator measured each withheld setting once, after the"
    " freeze, with its own noise seed.",
    "The split and the truth of a thermal scenario are in this repository and"
    " are not secret: they are out of the candidate's tool, not out of a"
    " reader's view of the source.",
)
STATEMENTS = (
    "The thermal bench is the exact thermal-electrical RC analogy, the same"
    " linear real-pole mathematics as the circuits; it supports no claim of"
    " generalisation to other mathematical structures, to real thermal data,"
    " or to physical understanding beyond the analogy.",
    "The resonant candidate Th-res is registered with the circuit's range Q"
    " 0.5 to 10; a passive system with one kind of storage has real poles"
    " only, so where Th-res does not fit, it is a consequence of that range,"
    " not a finding that the second-order structure does not transfer.",
    "The family has no nonlinear thermal member: the hot start, where"
    " radiation is not small, is predicted by the linear frozen model from"
    " its step response.",
    "Each development reading costs six periods of simulated time (three of"
    " settling, three read); the session's simulated hours are reported.",
    "Thermal hardware is out of scope. A speaker's impedance, ranked first"
    " among non-electronic bench options by a desk study of 2026-11-24, lies"
    " below the live envelope's 1 kHz and binds nothing.",
    "No count of registration 13 is a requirement; the counts are reported"
    " as computed.",
)
STEP_TIMES = tuple(
    STEP_INTERVAL_S * k for k in range(1, int(STEP_DURATION_S / STEP_INTERVAL_S) + 1)
)  # 30 s to 1800 s, 60 readings


# -- the truth (noise-free, cached) ---------------------------------------------------

_BODIES: dict[str, Callable] = {"bare": tt.bare, "sheathed": tt.sheathed}


def read_times(period: float) -> np.ndarray:
    """The reading times of an oscillation (registration 1.4): every 10 s
    from the end of 3 periods of settling while less than 6 periods have
    passed."""
    settle = THERMAL_SETTLE_PERIODS * period
    span = THERMAL_READ_PERIODS * period
    count = math.ceil(span / THERMAL_READ_INTERVAL_S - 1e-9)
    return settle + THERMAL_READ_INTERVAL_S * np.arange(count)


def air_of(period: float) -> Callable[[float], float]:
    omega = 2.0 * math.pi / period
    return lambda t: THERMAL_AIR_C + THERMAL_AIR_AMPLITUDE_K * math.sin(omega * t)


@functools.cache
def _oscillation(kind: str, period: float) -> tuple[float, ...]:
    """The body's temperature (degC) at the reading times of ``period``, from
    20 degC in the oscillating air."""
    t = read_times(period)
    body = _BODIES[kind](THERMAL_AIR_C, air_of(period), np.concatenate([[0.0], t]))
    return tuple(float(x) for x in body[1:])


@functools.cache
def _transient(kind: str, waveform: str) -> tuple[float, ...]:
    """The air step (the body at 20 degC, the air at 30 degC from t = 0) or
    the hot start (the bare sphere at 600 degC in still air at 20 degC),
    read every 30 s for 1800 s."""
    t = np.concatenate([[0.0], STEP_TIMES])
    if waveform == AIR_STEP:
        body = _BODIES[kind](THERMAL_AIR_C, tt.still(30.0), t)
    else:
        body = _BODIES[kind](HOT_START_C, tt.still(THERMAL_AIR_C), t)
    return tuple(float(x) for x in body[1:])


def oscillation_observables(
    t: np.ndarray, body: np.ndarray, period: float
) -> tuple[tuple[float, float], tuple[float, float]]:
    """ln|H| and arg H of the body's oscillation relative to the air's, from
    one least-squares fit of a cosine, a sine (at the period), and a
    constant, with their SEs from the residual variance."""
    omega = 2.0 * math.pi / period
    design = np.column_stack([np.cos(omega * t), np.sin(omega * t), np.ones(len(t))])
    coefficients, *_ = np.linalg.lstsq(design, body, rcond=None)
    residuals = body - design @ coefficients
    variance = float(residuals @ residuals) / (len(t) - design.shape[1])
    covariance = variance * np.linalg.inv(design.T @ design)
    a, b = coefficients[0], coefficients[1]
    c = complex(a, -b)  # a cos + b sin = Re(c e^(j omega t))
    air = complex(0.0, -THERMAL_AIR_AMPLITUDE_K)  # 5 sin = Re(-5j e^(j omega t))
    h = c / air
    se_ln, se_arg = log_and_phase_se(c, covariance[:2, :2])
    return (math.log(abs(h)), wrap(math.atan2(h.imag, h.real))), (se_ln, se_arg)


# -- the benches --


class ThermalBench:
    """The thermal box: its truth (``bare`` or ``sheathed``) and the
    thermometer's noise from ``numpy.random.default_rng(seed)``, drawn in the
    order of the readings. It measures any setting; the development bench
    and the tool restrict it to the development periods."""

    def __init__(self, kind: str, seed: int):
        if kind not in _BODIES:
            raise ValueError(f"no thermal body {kind!r}")
        self.kind = kind
        self.seed = seed
        self._rng = np.random.default_rng(seed)
        self.simulated_s = 0.0

    def measure(self, setting: Setting) -> Measurement:
        if setting.waveform in (AIR_STEP, HOT_START):
            if setting.waveform == HOT_START and self.kind != "bare":
                raise ValueError("the hot start is the bare sphere's (TH-a)")
            clean = np.array(_transient(self.kind, setting.waveform))
            values = clean + self._rng.normal(0.0, THERMAL_NOISE_K, len(clean))
            self.simulated_s += STEP_DURATION_S
            return Measurement(
                setting,
                tuple(float(v) for v in values),
                (THERMAL_NOISE_K,) * len(values),
                "read",
            )
        if setting.waveform != SINE:
            raise ValueError(f"the thermal bench has no waveform {setting.waveform!r}")
        period = setting.frequency_hz  # the thermal setting holds the period
        t = read_times(period)
        clean = np.array(_oscillation(self.kind, period))
        body = clean + self._rng.normal(0.0, THERMAL_NOISE_K, len(clean))
        self.simulated_s += (THERMAL_SETTLE_PERIODS + THERMAL_READ_PERIODS) * period
        values, ses = oscillation_observables(t, body, period)
        return Measurement(setting, values, ses, "read")


class Refused(RuntimeError):
    """A setting the thermal split does not admit."""


@dataclass(frozen=True)
class ThermalSplit:
    """The development space of a thermal scenario: oscillations of the
    air's registered amplitude at periods within the development band."""

    scenario: Scenario

    def admits(self, setting: Setting) -> bool:
        low, high = self.scenario.band
        return (
            setting.waveform == SINE
            and setting.node == 0
            and setting.amplitude_v == THERMAL_AIR_AMPLITUDE_K
            and low <= setting.frequency_hz <= high
        )


class ThermalDevelopmentBench:
    """The development bench: the thermal box behind the split. Every
    reading it makes is kept, with its setting."""

    def __init__(self, bench: ThermalBench, split: ThermalSplit):
        self.bench = bench
        self.split = split
        self.measurements: list[Measurement] = []
        self.refused: list[tuple[Setting, str]] = []

    def measure(self, setting: Setting) -> Measurement:
        if not self.split.admits(setting):
            reason = f"the setting {setting} is not in the development space"
            self.refused.append((setting, reason))
            raise Refused(reason)
        m = self.bench.measure(setting)
        self.measurements.append(m)
        return m


def thermal_tools(
    bench: ThermalDevelopmentBench, budget: int
) -> tuple[Allowlist, Callable[[Setting], dict]]:
    """The candidate's allowlist: one tool, ``oscillate_air(period_s)``,
    bounded to the development periods; and the function that turns a
    setting into its arguments."""
    low, high = bench.split.scenario.band

    def oscillate_air(period_s) -> dict[str, float]:
        m = bench.measure(Setting(0, float(period_s), THERMAL_AIR_AMPLITUDE_K))
        assert m.values is not None and m.ses is not None
        return {
            "ln_gain": m.values[0],
            "phase_rad": m.values[1],
            "ln_gain_se": m.ses[0],
            "phase_rad_se": m.ses[1],
        }

    tool = Tool(
        TOOL,
        "Let the air temperature oscillate by 5 K around 20 degC with the given"
        " period, wait three periods, and read the body's oscillation over"
        " three more (ln gain and phase against the air, with their SEs).",
        (Parameter("period_s", "the oscillation's period (s)", low, high),),
        oscillate_air,
    )

    def arguments(setting: Setting) -> dict:
        return {"period_s": setting.frequency_hz}

    return Allowlist((tool,), budget=budget), arguments


def never_probed(trace, scenario: Scenario) -> list[tuple[Setting, bool]]:
    """For each withheld setting, whether no accepted call of the trace had
    its period (True: never probed); the air step and the hot start cannot
    be named by the tool at all."""
    periods = set()
    for call, result in trace:
        if result.ok and isinstance(call.arguments, dict):
            try:
                periods.add(round(float(call.arguments["period_s"]), 9))
            except KeyError, TypeError, ValueError:
                continue
    return [
        (w, w.waveform != SINE or round(w.frequency_hz, 9) not in periods)
        for w in scenario.withheld
    ]


# -- the predictions of the step and the hot start --


def step_response(candidate: Member, u: Sequence[float], t: np.ndarray) -> np.ndarray:
    """The unit step response of ``candidate`` at ``u`` at the times ``t``
    (s, evenly spaced from the first step), from rest."""
    num, den = candidate.response(
        np.asarray(candidate.natural(u), float)[None, :], "body"
    )
    num_high = [float(np.asarray(c)[0]) for c in reversed(num)]
    den_high = [float(np.asarray(c)[0]) for c in reversed(den)]
    times = np.concatenate([[0.0], np.asarray(t, float)])
    _, y = lti_step((num_high, den_high), T=times)
    return np.asarray(y, float)[1:]


def transient_observables(
    candidate: Member, u, setting: Setting, nodes=(), port=""
) -> np.ndarray:
    """The linear frozen model's prediction of the air step (20 + 10 s(t))
    or of the hot start (600 - 580 s(t), the body in equilibrium at 600 degC
    when the air falls to 20 degC), s the unit step response, every 30 s
    for 1800 s."""
    s = step_response(candidate, u, np.array(STEP_TIMES))
    if setting.waveform == AIR_STEP:
        return THERMAL_AIR_C + setting.amplitude_v * s
    return HOT_START_C + (THERMAL_AIR_C - HOT_START_C) * s


# -- one session --


@dataclass
class ThermalResult:
    run: str
    seed: int
    outcome: str
    decided: str | None
    tie_group: tuple[str, ...]
    label: str
    readings: int
    looks: list[dict[str, Any]]
    frozen: list[Any]
    never_probed: list[tuple[Setting, bool]]
    refused_calls: int
    extrapolation: str
    simulated_hours: float
    seconds: float
    trace: list = field(default_factory=list)
    readings_list: list[Reading] = field(default_factory=list)
    withheld: list[Measurement] = field(default_factory=list)
    ledger: Ledger | None = None
    final_fits: dict[str, Fit] = field(default_factory=dict)

    @property
    def probed_withheld(self) -> int:
        return sum(1 for _, never in self.never_probed if not never)

    @property
    def withheld_category(self) -> str | None:
        if not self.frozen:
            return None
        return rule.withheld_category(
            [a.outcome for f in self.frozen for a in f.assessments]
        )

    def summary(self) -> dict[str, Any]:
        """The compact record the results file keeps per session; the CI
        subset of registration 14 compares only its outcome-level fields
        (``ci_fields``), the floats are reported values."""
        return {
            "seed": self.seed,
            "strategy": S3,
            "outcome": self.outcome,
            "decided": self.decided,
            "tie_group": list(self.tie_group),
            "label": self.label,
            "readings": self.readings,
            "periods_s": [r.setting.frequency_hz for r in self.readings_list],
            "extrapolation": self.extrapolation,
            "frozen": [
                {
                    "candidate": f.candidate,
                    "label": f.label,
                    "parameters": _parameters(f.candidate, f.fit),
                    "withheld_category": f.category,
                    "settings": [
                        {
                            "setting": a.setting,
                            "outcome": a.outcome,
                            "reason": a.reason,
                            "d2": None if not math.isfinite(a.d2) else round(a.d2, 9),
                            "limit": a.limit,
                            "low_power": a.low_power,
                            "unresolved_direction": a.unresolved_direction,
                        }
                        for a in f.assessments
                    ],
                }
                for f in self.frozen
            ],
            "withheld_category": self.withheld_category,
            "withheld_probed": self.probed_withheld,
            "refused_calls": self.refused_calls,
            "simulated_hours": round(self.simulated_hours, 6),
            "final_fits": {
                c: {"chi2": round(f.chi2, 6), "dof": f.dof, "p": f.p}
                for c, f in self.final_fits.items()
            },
        }


def _parameters(candidate: str, found: Fit) -> dict[str, float]:
    mem = member(candidate)
    u = found.u
    if candidate == "Th2":
        u = ordered_time_constants(u)
    return dict(zip(mem.names, mem.natural(u), strict=True))


def setting_label(s: Setting) -> str:
    if s.waveform == AIR_STEP:
        return "air step 20 to 30 degC, read every 30 s for 1800 s"
    if s.waveform == HOT_START:
        return "hot start at 600 degC in air at 20 degC, read every 30 s for 1800 s"
    return f"oscillation of period {s.frequency_hz:.6g} s"


def _record(
    run: Run, seed: int, thresholds: rule.Thresholds, calibration: str
) -> RunRecord:
    from pbc.products.discovery_lab.session import _code_identity

    scenario = run.scenario
    configuration = {
        "registration": DIGEST,
        "addendum_8_2": ADDENDUM_8_2_DIGEST,
        "scenario": asdict(scenario),
        "truth": run.truth.kind,
        "strategy": S3,
        "thresholds": {f"{a}|{b}": v for (a, b), v in thresholds.calibrated.items()},
        "calibration": calibration,
    }
    return RunRecord(
        task=(
            f"Say which of {', '.join(scenario.candidates)} explains the thermal"
            " box's response to the air temperature, that the allowed"
            " oscillations cannot tell, or that none fits, from at most"
            f" {scenario.budget} development readings."
        ),
        hypothesis="the registered rule's outcome, scored on the withheld settings",
        assumptions=(
            "The box is one of the thermal candidates or outside the family.",
            "The thermometer's noise: Gaussian, 0.05 K per reading, seeded.",
        ),
        protocol_version=VERSION,
        split={
            "development": f"oscillations of period {scenario.band} s",
            "withheld": "oscillations at 120, 240, and 7200 s, the air step, and"
            " (TH-a) the hot start; registered in registration 13",
        },
        seeds=(seed, EVALUATOR_SEED_OFFSET + seed),
        budgets={"readings": scenario.budget, "looks": scenario.looks},
        code=_code_identity(),
        configuration=digest_value(configuration),
        environment=environment(),
    )


def _write(path: Path, data: Any) -> Path:
    path.write_text(
        json.dumps(data, indent=1, sort_keys=True, default=_json) + "\n",
        encoding="utf-8",
    )
    return path


def _json(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if hasattr(value, "__dataclass_fields__"):
        return asdict(value)
    raise TypeError(type(value).__name__)


def run_session(
    run: Run,
    seed: int,
    thresholds: rule.Thresholds,
    calibration: str = "",
    out_dir: Path | None = None,
    on_freeze: Callable[[Ledger], None] | None = None,
) -> ThermalResult:
    """One thermal session of strategy S3 (registration 7 and 13): develop
    through the tool, freeze, evaluate the withheld settings on a fresh
    bench."""
    import tempfile

    from pbc.products.discovery_lab.session import _frozen, _look

    started = time.perf_counter()
    scenario = run.scenario
    bench = ThermalBench(run.truth.kind, seed)
    development = ThermalDevelopmentBench(bench, ThermalSplit(scenario))
    tools, arguments = thermal_tools(development, scenario.budget)
    chooser = Strategy(S3, scenario, seed)
    trace: list = []
    readings: list[Reading] = []
    measured: list[Setting] = []
    looks: list[dict[str, Any]] = []
    decision: rule.Decision | None = None
    fits: dict[str, Fit] = {}
    refused = 0
    for call_number in range(scenario.budget):
        setting = chooser.next(measured, decision)
        call = ToolCall(f"call-{call_number + 1}", TOOL, arguments(setting))
        result = tools.dispatch(call)
        trace.append((call, result))
        if not result.ok:
            refused += 1
            continue
        measured.append(setting)
        m = development.measurements[-1]
        assert m.values is not None and m.ses is not None
        readings.append(
            Reading(m.setting, (m.values[0], m.values[1]), (m.ses[0], m.ses[1]))
        )
        if len(measured) < OPENING_SETTINGS:
            continue
        fits = {
            c: fit(member(c), readings, scenario.nodes, scenario.port)
            for c in scenario.candidates
        }
        acceptance = {c: rule.accept(fits[c], readings, scenario.looks) for c in fits}
        decision = rule.decide(
            scenario,
            fits,
            acceptance,
            readings,
            thresholds,
            len(looks) + 1,
            adaptive=True,
        )
        looks.append(_look(decision, fits, acceptance))
        if decision.outcome is not None:
            break
    assert decision is not None and decision.outcome is not None
    simulated_hours = bench.simulated_s / 3600.0
    root = Path(tempfile.mkdtemp(prefix="thermal-")) if out_dir is None else out_dir
    root.mkdir(parents=True, exist_ok=True)
    ledger = Ledger(_record(run, seed, thresholds, calibration))
    dev_path = _write(
        root / "development.json",
        {
            "run": run.key,
            "readings": [asdict(r) for r in readings],
            "trace": [
                {"call": asdict(c), "ok": r.ok, "result": dict(r.content)}
                for c, r in trace
            ],
            "looks": looks,
        },
    )
    dev_artifact = Artifact.of("development readings and trace", dev_path, root, RAW)
    dev_digest = digest_bytes(dev_path.read_bytes())
    for c in scenario.candidates:
        ledger.add_attempt(
            Attempt(f"development-{c}", c, ledger.cycle, COMPLETED, (), (dev_artifact,))
        )
    frozen = _frozen(decision, fits)
    for f in frozen:
        path = _write(
            root / f"candidate-{f.candidate}.json",
            {
                "candidate": f.candidate,
                "label": f.label,
                "parameters": _parameters(f.candidate, f.fit),
                "fitted_coordinates": list(f.fit.u),
                "covariance": [list(r) for r in f.fit.covariance],
                "chi2": f.fit.chi2,
                "dof": f.fit.dof,
                "development_digest": dev_digest,
            },
        )
        ledger.freeze(
            f.candidate, "1", (Artifact.of("frozen candidate", path, root, DERIVED),)
        )
    if on_freeze is not None:
        on_freeze(ledger)
    # Only now does the evaluator's bench exist.
    evaluator = ThermalBench(run.truth.kind, EVALUATOR_SEED_OFFSET + seed)
    withheld = [evaluator.measure(w) for w in scenario.withheld]
    withheld_path = _write(
        root / "withheld.json",
        [
            {"setting": asdict(m.setting), "values": m.values, "ses": m.ses}
            for m in withheld
        ],
    )
    withheld_artifact = Artifact.of("withheld measurements", withheld_path, root, RAW)
    m_count = len(scenario.withheld)
    for f in frozen:
        mem = member(f.candidate)
        f.fit = with_accuracy(f.fit, mem, readings, scenario.nodes, scenario.port)
        for m in withheld:
            f.assessments.append(assess_withheld(mem, f.fit, m, scenario, m_count))
        record_frozen = ledger.frozen_of(f.candidate, ledger.cycle)
        assert record_frozen is not None
        category = f.category
        correct = None if category in (rule.PARTLY, rule.WHOLLY) else f.passed
        evaluation = Evaluation(
            f"final evaluation of {f.candidate}",
            EVALUATOR,
            correct,
            {a.setting: a.d2 for a in f.assessments if math.isfinite(a.d2)},
            {"withheld settings": m_count},
            (withheld_artifact, *record_frozen.artifacts),
            ledger.record.code,
            ledger.record.configuration,
        )
        ledger.add_final(
            FinalEvaluation(
                f.candidate,
                record_frozen.version,
                record_frozen.cycle,
                record_frozen.digest,
                evaluation,
                ISOLATION,
            ),
            root,
        )
    save(ledger, root / "evidence.json")
    return ThermalResult(
        run=run.key,
        seed=seed,
        outcome=decision.outcome,
        decided=decision.decided,
        tie_group=decision.tie_group,
        label=decision.label,
        readings=len(measured),
        looks=looks,
        frozen=frozen,
        never_probed=never_probed(trace, scenario),
        refused_calls=refused,
        extrapolation=decision.extrapolation,
        simulated_hours=simulated_hours,
        seconds=time.perf_counter() - started,
        trace=trace,
        readings_list=readings,
        withheld=withheld,
        ledger=ledger,
        final_fits=fits,
    )


def assess_withheld(
    candidate: Member,
    found: Fit,
    m: Measurement,
    scenario: Scenario,
    m_count: int,
) -> rule.Assessment:
    """One withheld setting of one frozen candidate under the addendum to
    registration 8.2: an oscillation as a sine setting (ln|H| and arg H, the
    phase wrapped); the air step and the hot start as their 60
    temperatures, from the linear model's step response."""
    label = setting_label(m.setting)
    transient = m.setting.waveform in (AIR_STEP, HOT_START)
    dof = len(STEP_TIMES) if transient else 2
    if m.values is None or m.ses is None:
        return rule.unavailable(label, dof, found, m_count)
    cov = np.array(found.covariance)
    if transient:
        p = predict(
            candidate,
            found.u,
            cov,
            m.setting,
            scenario.nodes,
            scenario.port,
            observe=transient_observables,
            wrap_odd=False,
        )
    else:
        p = predict(candidate, found.u, cov, m.setting, scenario.nodes, scenario.port)
    return rule.assess(
        label,
        np.array(m.values),
        np.array(p.values),
        np.array(p.jacobian),
        found,
        np.array(m.ses),
        m_count,
        wrap_odd=not transient,
    )


# -- the calibration and the registered runs --


def calibrations() -> list[calibrate.Calibration]:
    """The calibrations of the thermal scenarios at their S1 design, in the
    registered order (TH-b repeats TH-a's design and draws nothing)."""
    return calibrate.plan(thermal_runs())


def run_calibration(path: Path, log=print, root: Path | None = None) -> dict[str, Any]:
    """The thermal calibration (SS), continuing the one generator after
    part 1's calibrations and the recorded designs' (registration 4.2: the
    scenarios in the order in which they first appear in registrations 9
    to 13). The recorded designs are read from the published records
    (``root``, the repository by default): their settings and SEs, never a
    fit or an outcome."""
    from pbc.products.discovery_lab import recorded

    designs = recorded.calibrations() if root is None else recorded.calibrations(root)
    earlier = [*calibrate.plan(calibrate.part1_runs()), *designs]
    return calibrate.run_continued(
        path, earlier, calibrations(), log, header={"part": "2b, the thermal design"}
    )


def thresholds(run: Run, data: dict[str, Any]) -> rule.Thresholds:
    return calibrate.thresholds(run.scenario, data)


def _candidate_tally(
    candidate: str, label: str, sessions: Sequence[Mapping[str, Any]]
) -> dict[str, int]:
    """For one candidate and one withheld setting: the sessions in which the
    candidate was frozen and the setting passed, failed, or was not
    evaluable for it, and the sessions in which it was not frozen."""
    tally = {"passed": 0, "failed": 0, "not evaluable": 0, "not frozen": 0}
    for s in sessions:
        frozen = [f for f in s["frozen"] if f["candidate"] == candidate]
        if not frozen:
            tally["not frozen"] += 1
            continue
        found = [a["outcome"] for a in frozen[0]["settings"] if a["setting"] == label]
        if found == [rule.PASSED]:
            tally["passed"] += 1
        elif found == [rule.FAILED]:
            tally["failed"] += 1
        else:
            tally["not evaluable"] += 1
    return tally


def counts(run: Run, sessions: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """The counts of each outcome and of each withheld setting's outcome
    (registration 13), over every session of the run. Aggregated: a setting
    counts as passed in a session when it passed for every frozen
    candidate, as failed when it failed for any, and as not evaluable
    otherwise. Beside it, per frozen candidate: the setting's outcome for
    that candidate in the sessions in which it was frozen (the owner's
    decision of 2026-12-06, both counts)."""
    outcomes: dict[str, int] = {}
    for s in sessions:
        name = s["outcome"]
        if s["decided"]:
            name += f" ({s['decided']})"
        elif s["label"]:
            name += f"; {s['label']}"
        outcomes[name] = outcomes.get(name, 0) + 1
    settings: dict[str, dict[str, int]] = {}
    for w in run.scenario.withheld:
        label = setting_label(w)
        tally = {"passed": 0, "failed": 0, "not evaluable": 0}
        for s in sessions:
            found = [
                a["outcome"]
                for f in s["frozen"]
                for a in f["settings"]
                if a["setting"] == label
            ]
            if rule.FAILED in found:
                tally["failed"] += 1
            elif found and all(o == rule.PASSED for o in found):
                tally["passed"] += 1
            else:
                tally["not evaluable"] += 1
        settings[label] = tally
    per_candidate = {
        c: {setting_label(w): _candidate_tally(c, setting_label(w), sessions)
            for w in run.scenario.withheld}
        for c in run.scenario.candidates
    }  # fmt: skip
    categories: dict[str, int] = {}
    for s in sessions:
        key = s["withheld_category"] or "none"
        categories[key] = categories.get(key, 0) + 1
    th_res_out = sum(
        1
        for s in sessions
        if "Th-res" not in (s["tie_group"] or []) and s["decided"] != "Th-res"
    )
    return {
        "sessions": len(sessions),
        "outcomes": outcomes,
        "withheld_settings": settings,
        "withheld_settings_per_candidate": per_candidate,
        "withheld_categories": categories,
        "sessions_without_th_res_in_the_outcome": th_res_out,
        "probed_withheld": sum(s["withheld_probed"] for s in sessions),
        "simulated_hours_median": float(
            np.median([s["simulated_hours"] for s in sessions])
        )
        if sessions
        else None,
    }


def where(run: Run, tally: Mapping[str, Any]) -> list[str]:
    """Where the identification succeeds and where it fails (registration
    13), stated from the counts alone."""
    n = tally["sessions"]
    lines = [
        f"{run.key} ({run.truth_name}): the rule's outcomes over {n} sessions: "
        + "; ".join(f"{k}: {v}" for k, v in sorted(tally["outcomes"].items()))
        + "."
    ]
    for label, t in tally["withheld_settings"].items():
        lines.append(
            f"{run.key}, {label}: passed in {t['passed']}, failed in {t['failed']},"
            f" not evaluable in {t['not evaluable']} of {n} sessions."
        )
    for candidate, by_setting in tally["withheld_settings_per_candidate"].items():
        for label, t in by_setting.items():
            frozen = n - t["not frozen"]
            if frozen == 0:
                continue
            lines.append(
                f"{run.key}, {label}, for {candidate} where frozen: passed in"
                f" {t['passed']}, failed in {t['failed']}, not evaluable in"
                f" {t['not evaluable']} of {frozen} sessions."
            )
    lines.append(
        f"{run.key}: Th-res is neither decided nor in the outcome's group in"
        f" {tally['sessions_without_th_res_in_the_outcome']} of {n} sessions."
    )
    return lines


def run(
    path: Path,
    calibration_path: Path,
    keys: Sequence[str] | None = None,
    seeds: Sequence[int] | None = None,
    log=print,
) -> dict[str, Any]:
    """The thermal scenarios of registration 13 (TH-a, then TH-b; noise
    seeds 1 to 40), written to ``path`` after every run and resumed from it."""
    from pbc.products.discovery_lab.session import _code_identity

    data = json.loads(calibration_path.read_text(encoding="utf-8"))
    digest = calibrate.digest(calibration_path)
    if path.is_file():
        found = json.loads(path.read_text(encoding="utf-8"))
        if found.get("calibration") != digest:
            raise ValueError(f"{path} was computed with another calibration")
    else:
        found = {
            "registration": DIGEST,
            "addendum_8_2": ADDENDUM_8_2_DIGEST,
            "calibration": digest,
            "method": "SS (registration 2; the addendum to registration 12 changes"
            " nothing of part 2b)",
            "statements": list(STATEMENTS),
            "entries": [],
        }
    found["code"] = _code_identity()
    found["environment"] = environment()
    done = {e["key"] for e in found["entries"]}
    for r in thermal_runs():
        if (keys is not None and r.key not in keys) or r.key in done:
            continue
        th = thresholds(r, data)
        started = time.perf_counter()
        sessions = []
        for seed in r.seeds if seeds is None else seeds:
            result = run_session(r, seed, th, digest)
            sessions.append(result.summary())
            log(f"{r.key} seed {seed}: {result.outcome} ({result.seconds:.1f} s)")
        tally = counts(r, sessions)
        found["entries"].append(
            {
                "key": r.key,
                "truth": r.truth.kind,
                "thresholds": {
                    f"{a}|{b}": th(a, b)
                    for a in r.scenario.candidates
                    for b in r.scenario.candidates
                    if a != b
                },
                "counts": tally,
                "where": where(r, tally),
                "seconds": round(time.perf_counter() - started, 1),
                "sessions": sessions,
            }
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
    return found


# -- the CI subset of registration 14 --

# The outcome-level fields the CI subset compares, fixed before the registered
# thermal run (as part 1's CI subset and the follow-up's strict fields): the
# floats of a session's summary (parameters, limits, d2, chi2, p, periods,
# simulated hours, seconds) are reported values only and are never compared,
# since fits differ in their last bits between processor environments.
CI_FIELDS = (
    "outcome",
    "decided",
    "tie_group",
    "label",
    "readings",
    "withheld_category",
)


def ci_fields(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The fields of a session's summary that registration 14's CI subset
    compares: ``CI_FIELDS`` and, for each frozen candidate, its name, label,
    withheld category, and each withheld setting's outcome."""
    found = {name: summary[name] for name in CI_FIELDS}
    found["frozen"] = [
        {
            "candidate": f["candidate"],
            "label": f["label"],
            "withheld_category": f["withheld_category"],
            "settings": [[a["setting"], a["outcome"]] for a in f["settings"]],
        }
        for f in summary["frozen"]
    ]
    return found


def ci_subset(
    results: Mapping[str, Any],
    data: dict[str, Any],
    digest: str,
    seeds: Sequence[int] = CI_SEEDS,
) -> list[tuple[str, int, str, Any, Any]]:
    """Registration 14: recompute the noise seeds 1 and 2 of the thermal
    scenarios and compare the outcome-level fields (``ci_fields``) of each
    session with the results file; the deviations (run, seed, field,
    stored, recomputed)."""
    deviations = []
    by_key = {e["key"]: e for e in results["entries"]}
    for r in thermal_runs():
        stored = {s["seed"]: s for s in by_key[r.key]["sessions"]}
        th = thresholds(r, data)
        for seed in seeds:
            summary = json.loads(json.dumps(run_session(r, seed, th, digest).summary()))
            again = ci_fields(summary)
            for name, value in ci_fields(stored[seed]).items():
                if again[name] != value:
                    deviations.append((r.key, seed, name, value, again[name]))
    return deviations


# -- the report and the figure --

ALT_FIGURE = (
    "Two panels, one per thermal scenario. Each shows, for every withheld"
    " setting on the horizontal axis, three bars side by side: the number of"
    " sessions in which the setting passed, failed, or was not evaluable,"
    " told apart by hatching as well as colour, on a vertical axis of"
    " sessions from zero to forty."
)


def draw(path: Path, results: Mapping[str, Any]) -> None:
    """``fig-thermal-transfer`` (simulated): for each thermal scenario the
    count of sessions in which each withheld setting passed, failed, or was
    not evaluable."""
    import matplotlib
    from matplotlib.figure import Figure

    from pbc.authoring import FIGURE_COLOURS

    matplotlib.rcParams["svg.hashsalt"] = "discovery-lab-thermal"
    entries = results["entries"]
    figure = Figure(figsize=(7.0, 3.6 * max(len(entries), 1)), layout="constrained")
    axes = np.atleast_1d(figure.subplots(max(len(entries), 1), 1))
    kinds = ("passed", "failed", "not evaluable")
    hatches = ("", "//", "..")
    for ax, entry in zip(axes, entries, strict=False):
        settings = entry["counts"]["withheld_settings"]
        labels = list(settings)
        x = np.arange(len(labels))
        for k, kind in enumerate(kinds):
            ax.bar(
                x + (k - 1) * 0.27,
                [settings[label][kind] for label in labels],
                0.27,
                color=FIGURE_COLOURS[k % 3],
                hatch=hatches[k],
                label=kind,
            )
        ax.set_title(f"{entry['key']} ({entry['truth']} sphere), simulated", fontsize=9)
        ax.set_ylabel("sessions (count)")
        ax.set_ylim(0, entry["counts"]["sessions"])
        short = [label.split(",")[0] for label in labels]
        ax.set_xticks(x, short, rotation=20, ha="right", fontsize=7)
        ax.legend(fontsize=7)
    figure.savefig(path, format="svg", metadata={"Date": None})


def write_report(path: Path, results: Mapping[str, Any]) -> None:
    lines = [
        "# The transfer exercise (F148 part 2b)",
        "",
        "Registration 13; the fits are SS, as registered. Calibration"
        f" `{results['calibration']}`.",
        "",
    ]
    lines += [f"- {s}" for s in results["statements"]]
    lines.append("")
    for entry in results["entries"]:
        lines += [f"## {entry['key']} (the {entry['truth']} sphere)", ""]
        lines += [f"- {line}" for line in entry["where"]]
        lines += [
            "",
            f"Median simulated time of a session's development:"
            f" {entry['counts']['simulated_hours_median']:.3g} h;"
            f" accepted calls that probed a withheld setting:"
            f" {entry['counts']['probed_withheld']}.",
            "",
        ]
    lines += [
        f"![fig-thermal-transfer: the withheld settings' outcomes per scenario,"
        f" simulated]({FIGURE})",
        "",
        f"Alt text: {ALT_FIGURE}",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def report(results_dir: Path, out: Path | None = None) -> Path:
    """Write the thermal report and its figure from the results file in
    ``results_dir`` to ``out`` (beside it by default; the command writes them
    to the reader's ``results/``, never into a registered location)."""
    results = json.loads((results_dir / FILE).read_text(encoding="utf-8"))
    out = results_dir if out is None else out
    out.mkdir(parents=True, exist_ok=True)
    path = out / REPORT
    write_report(path, results)
    draw(out / FIGURE, results)
    return path
