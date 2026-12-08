"""The campaigns of the Autonomous Physics Lab (F145): a plan over the three
protocols, executed step by step through the guarded instrument, with a
checkpoint after every measurement and a resume that accepts only a valid
checkpoint.

**The plan** (``CampaignPlan``) is fixed before the first measurement: the
declared circuit (its topology, ``SERIES_RLC``, ``LED_PAIR``, or
``SERIES_SPEAKER``, Issue #691), the
protocols in order, their settings, the target interval widths, the
repetitions, and the budget of measurements over every segment. The
circuit is the learner's: the product never rewires it, and another
topology is another plan, with its own confirmation of the circuit.

**A step** names a protocol, a setting, the stage that asked for it
(``SWEEP``, ``REFINE``, ``REPEAT``, ``RETRY``), and the measurements it
follows from. ``Campaign.execute`` measures it through the protocol's own
function, passes the capture through the quality gate, and records the
result with its raw samples; an invalid capture is recorded and never
fitted. Every route, the classical adaptive policy (``next_step``), the
scripted sweep, and the agent's tools, reaches the instrument only here.

**The classical adaptive policy**: the frequency response sweeps, then
measures at the geometric middle of the two valid points that bracket
-90 degrees until the interval of f0 is at its target; the transient
protocol repeats the ring-down until the interval of Q is at its target;
the amplitude response measures its amplitudes, then the middle of the
two neighbours whose gains differ most, ``amplitude_refinements`` times.
An invalid measurement is retried once at the same setting.

**Checkpoints and resume.** After each measurement the campaign writes its
checkpoint atomically and records the checkpoint's digest in its journal.
A stop of the instrument ends the segment: the output is off, the
measurement in flight is not kept, and the journal records the segment as
interrupted. ``resume`` accepts only the journal's latest checkpoint,
unchanged since, written for the same plan on the same bench, by a
campaign that was interrupted; anything else is refused before the
instrument is touched.
"""

import hashlib
import itertools
import json
import math
import os
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from pbc.electromagnetism.circuits import SeriesRLC
from pbc.instruments import (
    DEFAULT_RANGES,
    Capture,
    InputRanges,
    Instrument,
    InterlockOpen,
    Refused,
    Stopped,
)
from pbc.products.physics_lab import nonlinear, resonance, transient
from pbc.products.physics_lab.estimates import Estimate
from pbc.products.physics_lab.quality import IDEAL_RAILS, Rails

FORMAT = 1
FREQUENCY_RESPONSE = "frequency-response"
TRANSIENT = "transient"
AMPLITUDE_RESPONSE = "amplitude-response"
# The speaker's impedance against frequency (Issue #691).
IMPEDANCE_RESPONSE = "impedance-response"
PROTOCOLS = (FREQUENCY_RESPONSE, TRANSIENT, AMPLITUDE_RESPONSE, IMPEDANCE_RESPONSE)
PROTOCOL_VERSIONS = {
    FREQUENCY_RESPONSE: resonance.PROTOCOL_VERSION,
    TRANSIENT: transient.PROTOCOL_VERSION,
    AMPLITUDE_RESPONSE: nonlinear.PROTOCOL_VERSION,
    IMPEDANCE_RESPONSE: "f691-impedance-response-1",
}
SERIES_RLC = "series-rlc"
LED_PAIR = "led-pair"
# A loudspeaker behind the series resistor (Issue #691).
SERIES_SPEAKER = "series-speaker"
CIRCUITS = {
    SERIES_RLC: (FREQUENCY_RESPONSE, TRANSIENT),
    LED_PAIR: (AMPLITUDE_RESPONSE,),
    SERIES_SPEAKER: (IMPEDANCE_RESPONSE,),
}
# The input ranges of each declared circuit (Issue #633): the series RLC
# circuit keeps the ranges it always had, channel 2 on the 50 V range for the
# resonant capacitor; the LED pair's voltage never exceeds the source's 2 V,
# so channel 2 reads it on the 5 V range, with less noise and a finer step.
CIRCUIT_RANGES = {
    SERIES_RLC: DEFAULT_RANGES,
    LED_PAIR: InputRanges(source_v=5.0, response_v=5.0),
    # The speaker's voltage is at most the source's 2 V, and about 0.4 V at
    # the plan's 1 V (Issue #691).
    SERIES_SPEAKER: InputRanges(source_v=5.0, response_v=5.0),
}
# The live adapter's wait after a change of the excitation, before a record
# starts (s): the driver's 10 ms for every circuit but the speaker, whose
# moving system rings for a few of Q_ms / (pi f_s), about 6 ms at 150 Hz
# and Q_ms = 3 (Issue #691).
SPEAKER_SETTLE_S = 0.2
# The protocol versions of the amplitude response (Issue #633): 1, F145's;
# 2, with the instrument zero, the linear references, and the pre-check.
AMPLITUDE_PROTOCOLS = (1, 2)
# The fields of a plan that only version 2 of the amplitude response reads,
# with their defaults; a version-1 plan leaves them out of its dictionary, so
# that its digest and its run record are those of before.
AMPLITUDE_V2_FIELDS = (
    "precheck_amplitudes_v",
    "zero_captures",
    "reference_resistance_ohm",
)
# The fields of a plan that only the speaker circuit reads (Issue #691),
# left out of every other plan's dictionary, so that its digest and its run
# record do not change: the reference resistor that replaces the speaker
# (ohm), the speaker's nominal impedance (ohm), the pre-check's amplitude
# (V) and frequency (Hz), and the refinement's points around the peak.
SPEAKER_FIELDS = (
    "speaker_reference_ohm",
    "speaker_nominal_ohm",
    "speaker_precheck_v",
    "speaker_precheck_hz",
    "speaker_refine_points",
)
SWEEP, REFINE, REPEAT, RETRY = "sweep", "refine", "repeat", "retry"
# How a segment ended.
COMPLETE, INTERRUPTED, BUDGET_SPENT, FAILED = (
    "complete",
    "interrupted",
    "budget spent",
    "failed",
)


class ResumeRefused(Refused):
    """A checkpoint the campaign may not resume from, with the check it
    failed."""

    def __init__(self, check: str, reason: str):
        super().__init__(f"resume refused ({check}): {reason}")
        self.check = check


@dataclass(frozen=True)
class CampaignPlan:
    """The fixed decisions of a campaign (units in the field names).

    ``f0_target`` and ``q_target`` are the relative widths of the
    intervals (two standard errors either side) at which the adaptive
    policy stops refining; ``budget`` counts every measurement, valid or
    not, over every segment."""

    circuit: str = SERIES_RLC
    protocols: tuple[str, ...] = (FREQUENCY_RESPONSE, TRANSIENT)
    amplitude_v: float = 1.0
    # the frequency response
    low_hz: float = 1_000.0
    high_hz: float = 25_000.0
    sweep_points: int = 9
    periods: int = 8
    samples_per_period: int = 64
    f0_target: float = 0.0005
    # the transient response
    square_hz: float = 100.0
    transient_rate_hz: float = 500_000.0
    ringing_max_hz: float = 25_000.0
    min_ringdowns: int = 3
    q_target: float = 0.01
    # the amplitude response
    amplitudes_v: tuple[float, ...] = (0.2, 0.5, 1.0, 1.4, 1.6, 1.8, 2.0)
    amplitude_frequency_hz: float = 1_000.0
    amplitude_refinements: int = 2
    series_resistance_ohm: float = 100.0
    # the declared parts of the series RLC circuit (nominal values): the
    # simulator's circuit, and the bound on the square wave's frequency
    inductance_h: float = 10e-3
    capacitance_f: float = 100e-9
    # every protocol
    budget: int = 40
    # the amplitude response's protocol version (Issue #633) and the fields
    # of version 2: the amplitudes of the pre-check (the LEDs do not conduct
    # there), the captures of each instrument zero, and the resistor of the
    # divider reference (ohm)
    amplitude_protocol: int = 1
    precheck_amplitudes_v: tuple[float, ...] = (0.2, 0.5)
    zero_captures: int = 3
    reference_resistance_ohm: float = 1000.0
    # the speaker circuit (Issue #691): SPEAKER_FIELDS
    speaker_reference_ohm: float = 22.0
    speaker_nominal_ohm: float = 8.0
    speaker_precheck_v: float = 0.2
    speaker_precheck_hz: float = 1_000.0
    speaker_refine_points: int = 8

    def __post_init__(self):
        if self.circuit not in CIRCUITS:
            raise ValueError(
                f"unknown circuit {self.circuit!r}; one of {list(CIRCUITS)}"
            )
        allowed = CIRCUITS[self.circuit]
        wrong = [p for p in self.protocols if p not in allowed]
        if not self.protocols or wrong:
            raise ValueError(
                f"the {self.circuit} circuit runs {', '.join(allowed)}; not {wrong}"
            )
        if not 0 < self.low_hz < self.high_hz or self.sweep_points < 3:
            raise ValueError("need 0 < low_hz < high_hz and 3 sweep points")
        if self.min_ringdowns < 1 or self.budget < 1:
            raise ValueError("need a ring-down and a budget")
        if len(self.amplitudes_v) < 2:
            raise ValueError("need two amplitudes")
        if TRANSIENT in self.protocols:
            transient.check_settings(self.transient_settings, self.declared_circuit)
        if self.amplitude_protocol not in AMPLITUDE_PROTOCOLS:
            raise ValueError(
                f"unknown amplitude_protocol {self.amplitude_protocol!r};"
                f" one of {list(AMPLITUDE_PROTOCOLS)}"
            )
        if self.amplitude_protocol == 1:
            changed = [
                k
                for k in AMPLITUDE_V2_FIELDS
                if getattr(self, k) != CampaignPlan.__dataclass_fields__[k].default
            ]
            if changed:
                raise ValueError(f"{', '.join(changed)} belong to amplitude_protocol 2")
        else:
            if self.circuit != LED_PAIR:
                raise ValueError("amplitude_protocol 2 is a protocol of the led-pair")
            if not self.precheck_amplitudes_v or not all(
                0 < a <= min(self.amplitudes_v) for a in self.precheck_amplitudes_v
            ):
                raise ValueError(
                    "the pre-check amplitudes must be positive and at most the"
                    " lowest amplitude of the series"
                )
            if self.zero_captures < 1 or not self.reference_resistance_ohm > 0:
                raise ValueError("need a zero capture and a positive reference")
        if self.circuit != SERIES_SPEAKER:
            changed = [
                k
                for k in SPEAKER_FIELDS
                if getattr(self, k) != CampaignPlan.__dataclass_fields__[k].default
            ]
            if changed:
                raise ValueError(f"{', '.join(changed)} belong to the {SERIES_SPEAKER}")
        else:
            if not (
                self.speaker_reference_ohm > 0
                and self.speaker_nominal_ohm > 0
                and 0 < self.speaker_precheck_v <= self.amplitude_v
                and self.low_hz <= self.speaker_precheck_hz <= self.high_hz
                and self.speaker_refine_points >= 0
            ):
                raise ValueError(
                    "the speaker needs a positive reference and nominal impedance,"
                    " a pre-check amplitude at most the plan's, a pre-check"
                    " frequency within the sweep, and refine points >= 0"
                )

    @property
    def declared_circuit(self) -> SeriesRLC:
        """The series RLC circuit as declared: nominal parts."""
        return SeriesRLC(
            self.series_resistance_ohm, self.inductance_h, self.capacitance_f
        )

    @property
    def input_ranges(self) -> InputRanges:
        """The input ranges of the declared circuit (Issue #633)."""
        return CIRCUIT_RANGES[self.circuit]

    @property
    def settle_s(self) -> float | None:
        """The live adapter's wait after a change of the excitation for this
        circuit, None for the adapter's own (Issue #691)."""
        return SPEAKER_SETTLE_S if self.circuit == SERIES_SPEAKER else None

    def protocol_version(self, protocol: str) -> str:
        """The version of ``protocol`` this plan runs."""
        if protocol == AMPLITUDE_RESPONSE and self.amplitude_protocol == 2:
            from pbc.products.physics_lab import led_reference

            return led_reference.PROTOCOL_VERSION
        return PROTOCOL_VERSIONS[protocol]

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["protocols"] = list(self.protocols)
        data["amplitudes_v"] = list(self.amplitudes_v)
        if self.amplitude_protocol == 1:
            # As before Issue #633: the dictionary, the digest, and the run
            # record of a version-1 plan do not change.
            for key in ("amplitude_protocol", *AMPLITUDE_V2_FIELDS):
                del data[key]
        else:
            data["precheck_amplitudes_v"] = list(self.precheck_amplitudes_v)
        if self.circuit != SERIES_SPEAKER:
            # Issue #691: every other plan's dictionary as before.
            for key in SPEAKER_FIELDS:
                del data[key]
        return data

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> CampaignPlan:
        known = set(cls.__dataclass_fields__)
        unknown = sorted(set(data) - known)
        if unknown:
            raise ValueError(f"unknown keys of a campaign plan: {', '.join(unknown)}")
        values = dict(data)
        for key in ("protocols", "amplitudes_v", "precheck_amplitudes_v"):
            if key in values:
                values[key] = tuple(values[key])
        return cls(**values)

    def digest(self) -> str:
        text = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(text.encode()).hexdigest()

    @property
    def transient_settings(self) -> transient.TransientSettings:
        return transient.TransientSettings(
            self.amplitude_v,
            self.square_hz,
            self.transient_rate_hz,
            self.ringing_max_hz,
        )

    @property
    def nonlinear_settings(self) -> nonlinear.NonlinearSettings:
        return nonlinear.NonlinearSettings(
            self.amplitude_frequency_hz,
            self.periods,
            self.samples_per_period,
            self.series_resistance_ohm,
        )


@dataclass(frozen=True)
class Step:
    """What to measure next: the ``protocol``, its ``setting`` (the
    frequency in Hz for a point of the frequency response, the amplitude in
    V for the amplitude response, none for a ring-down), the ``stage`` that
    asked for it, and the ids of the measurements it follows from."""

    protocol: str
    setting: float | None
    stage: str
    basis: tuple[str, ...] = ()


@dataclass(frozen=True)
class Record:
    """One measurement of the campaign: its id in the order made, the step,
    whether the gate found it valid, the gate's note, the numbers it gave,
    and its raw capture."""

    id: str
    step: Step
    valid: bool
    note: str
    numbers: Mapping[str, float]
    capture: Capture
    gate: Mapping[str, Any] = field(default_factory=dict)


def _numbers(measurement: Any) -> dict[str, float]:
    if isinstance(measurement, resonance.PointMeasurement):
        return {} if measurement.point is None else measurement.point.to_dict()
    if isinstance(measurement, transient.Ringdown):
        return {} if measurement.fit is None else measurement.fit.to_dict()
    if isinstance(measurement, nonlinear.AmplitudeMeasurement):
        return {} if measurement.point is None else measurement.point.to_dict()
    raise TypeError(type(measurement))


class Campaign:
    """A campaign under ``plan`` on ``instrument``: the records so far, the
    budget, and the checkpoint at ``checkpoint`` (none when None)."""

    def __init__(
        self,
        plan: CampaignPlan,
        instrument: Instrument,
        rails: Rails = IDEAL_RAILS,
        checkpoint: Path | None = None,
        records: Sequence[Record] = (),
        on_record: Callable[[Record], None] | None = None,
        reconfigure: Callable[[str], bool] | None = None,
        resistance_ohm: float | None = None,
        reference_ohm: float | None = None,
    ):
        """``reconfigure`` (version 2 of the amplitude response, Issue #633)
        asks the learner to set the bench to a configuration and returns
        whether they confirmed it; ``resistance_ohm`` is the series
        resistance as measured, the declared one when None;
        ``reference_ohm`` (the speaker circuit, Issue #691) is the reference
        resistor as measured, the declared one when None."""
        self.plan = plan
        self.instrument = instrument
        self.rails = rails
        self.checkpoint = checkpoint
        self.records: list[Record] = list(records)
        self.on_record = on_record
        self.reconfigure = reconfigure
        self.resistance_ohm = resistance_ohm
        self.reference_ohm = reference_ohm
        # The bench configuration confirmed in this segment: none at its
        # start, so that a resumed campaign asks again.
        self.configuration: str | None = None
        # The driven configurations whose pre-check passed in this segment,
        # and the records made before it: a resumed segment repeats the
        # pre-check before it drives a configuration again (Issue #633).
        self.prechecked: set[str] = set()
        self.segment_start = len(self.records)

    @property
    def remaining(self) -> int:
        return self.plan.budget - len(self.records)

    def execute(self, step: Step) -> Record:
        """Measure ``step`` through the protocol's function and record it.
        Refuses a step outside the plan, beyond the budget, or one whose
        basis names a measurement the campaign did not make."""
        if step.protocol not in self.plan.protocols:
            raise Refused(f"the plan does not run the protocol {step.protocol!r}")
        if self.remaining <= 0:
            raise Refused(f"the budget of {self.plan.budget} measurements is spent")
        made = {r.id for r in self.records}
        unknown = [b for b in step.basis if b not in made]
        if unknown:
            raise Refused(f"the step names measurements not made: {unknown}")
        plan = self.plan
        if step.protocol == AMPLITUDE_RESPONSE and plan.amplitude_protocol == 2:
            return self._execute_v2(step)
        if step.protocol == IMPEDANCE_RESPONSE:
            from pbc.products.physics_lab import speaker

            return self._execute_v2(step, speaker)
        # region: execute
        if step.protocol == FREQUENCY_RESPONSE:
            measured: Any = resonance.measure_point(
                self.instrument,
                float(step.setting or 0.0),
                plan.amplitude_v,
                plan.periods,
                plan.samples_per_period,
                self.rails,
            )
        elif step.protocol == TRANSIENT:
            measured = transient.measure_ringdown(
                self.instrument, plan.transient_settings, self.rails
            )
        else:
            measured = nonlinear.measure_amplitude(
                self.instrument,
                float(step.setting or 0.0),
                plan.nonlinear_settings,
                self.rails,
            )
        # endregion: execute
        record = Record(
            id=f"m{len(self.records) + 1:03d}",
            step=step,
            valid=measured.valid,
            note=measured.note,
            numbers=_numbers(measured),
            capture=measured.capture,
            gate=measured.verdict.to_dict(),
        )
        return self._keep(record)

    def _keep(self, record: Record) -> Record:
        self.records.append(record)
        if self.checkpoint is not None:
            save_checkpoint(self.checkpoint, self)
        if self.on_record is not None:
            self.on_record(record)
        return record

    def _execute_v2(self, step: Step, v2: Any = None) -> Record:
        """One step of version 2 of the amplitude response (Issue #633), or
        of the speaker's impedance (Issue #691) when ``v2`` is its module
        (``speaker``): a change of the bench configuration first switches
        the output off and waits for the learner's confirmation; the
        measurement is recorded; a failed pre-check switches the output off
        and is refused after it is recorded. A driven configuration is
        measured only after its pre-check passed in this segment: a step of
        it that is not its pre-check (a resumed segment) first repeats the
        pre-check, with the ranges read back from the device as it is now."""
        if v2 is None:
            from pbc.products.physics_lab import led_reference as v2

        wanted = v2.configuration_of(step.stage)
        if wanted != self.configuration:
            self.instrument.output_off()
            self.configuration = None
            if self.reconfigure is None or not self.reconfigure(wanted):
                raise InterlockOpen(
                    f"the bench configuration {wanted!r} was not confirmed:"
                    f" {v2.WIRING[wanted]}"
                )
            self.configuration = wanted
        if (
            wanted in v2.PRECHECK
            and step.stage != v2.PRECHECK[wanted]
            and wanted not in self.prechecked
        ):
            if step.protocol == AMPLITUDE_RESPONSE:
                settings = [float(a) for a in self.plan.precheck_amplitudes_v]
            else:
                settings = [float(self.plan.speaker_precheck_hz)]
            for setting in settings:
                if self.remaining <= 0:
                    raise Refused(
                        f"the budget of {self.plan.budget} measurements is spent"
                        " before the pre-check of this segment"
                    )
                self._measure_v2(Step(step.protocol, setting, v2.PRECHECK[wanted]), v2)
            self._judge_precheck(wanted, v2)
        self._step_up(wanted, step)
        # The pre-check and the capture at 2.2 V above may have spent the
        # budget: the requested step is refused rather than measured past it.
        if self.remaining <= 0:
            raise Refused(
                f"the budget of {self.plan.budget} measurements is spent"
                " before this step"
            )
        record = self._measure_v2(step, v2)
        segment = self.records[self.segment_start :]
        if v2.precheck_complete(self.plan, segment, step):
            self._judge_precheck(wanted, v2)
        return record

    def _measure_v2(self, step: Step, v2: Any) -> Record:
        measured = v2.measure(self.instrument, step, self.plan, self.rails)
        return self._keep(
            Record(
                id=f"m{len(self.records) + 1:03d}",
                step=step,
                valid=measured.valid,
                note=measured.note,
                numbers=measured.numbers,
                capture=measured.capture,
                gate=measured.verdict.to_dict(),
            )
        )

    def _step_up(self, configuration: str, step: Step) -> None:
        """Before ``step`` in the driven ``configuration`` of version 2
        (Issue #633, step 2): an amplitude above ``STEP_UP_V`` follows a
        valid, unclipped capture of the configuration at ``STEP_UP_V`` in
        this segment. When the segment has none, it is measured and
        recorded first; invalid or clipped, the output goes off and
        ``step`` is refused. Nothing to do for any other step."""
        from pbc.products.physics_lab import led_reference as v2

        if (
            step.protocol != AMPLITUDE_RESPONSE
            or configuration not in v2.MEASURING
            or (step.setting or 0.0) <= v2.STEP_UP_V
            or v2.stepped_up(self.records[self.segment_start :], configuration)
        ):
            return
        if self.remaining <= 0:
            raise Refused(
                f"the budget of {self.plan.budget} measurements is spent"
                f" before the capture at {v2.STEP_UP_V:g} V of this segment"
            )
        self._measure_v2(
            Step(AMPLITUDE_RESPONSE, v2.STEP_UP_V, v2.MEASURING[configuration]), v2
        )
        if not v2.stepped_up(self.records[self.segment_start :], configuration):
            self.instrument.output_off()
            raise Refused(
                f"the capture at {v2.STEP_UP_V:g} V of the {configuration}"
                " configuration is invalid or clipped: nothing above it is"
                f" driven ({self.records[-1].note or 'no note'})"
            )

    def _judge_precheck(self, configuration: str, v2: Any) -> None:
        """The pre-check of ``configuration`` from this segment's records:
        passed, it is noted; failed, the output goes off and it is
        refused."""
        check = v2.precheck(
            self.plan,
            self.records[self.segment_start :],
            configuration,
            self.instrument.input_ranges(),
            self.resistance_ohm,
            **(
                {}
                if self.reference_ohm is None
                else {"reference_ohm": self.reference_ohm}
            ),
        )
        if not check.passed:
            self.instrument.output_off()
            raise Refused(f"the pre-check failed: {check.note}")
        self.prechecked.add(configuration)

    def of(self, protocol: str) -> list[Record]:
        return [r for r in self.records if r.step.protocol == protocol]


# -- the analysis of the records -----------------------------------------------------


def response_points(records: Sequence[Record]) -> list[resonance.ResponsePoint]:
    return [
        resonance.ResponsePoint(**{k: float(v) for k, v in r.numbers.items()})
        for r in records
        if r.valid and r.step.protocol == FREQUENCY_RESPONSE
    ]


def resonance_fit(records: Sequence[Record]) -> resonance.ResonanceFit | None:
    return resonance.fit_resonance(response_points(records))


def ringdown_estimates(records: Sequence[Record]) -> tuple[Estimate, Estimate] | None:
    """The combined f0 and Q of the valid ring-downs."""
    fits = [r.numbers for r in records if r.valid and r.step.protocol == TRANSIENT]
    if not fits:
        return None
    from pbc.products.physics_lab.estimates import combine

    f0 = combine([Estimate(f["f0_hz"], f["f0_se"]) for f in fits]).estimate
    q = combine([Estimate(f["q"], f["q_se"]) for f in fits]).estimate
    return f0, q


def bracket(records: Sequence[Record]) -> tuple[Record, Record] | None:
    """The two valid points of the frequency response nearest each other
    whose phases bracket -90 degrees."""
    points = sorted(
        (r for r in records if r.valid and r.step.protocol == FREQUENCY_RESPONSE),
        key=lambda r: r.numbers["frequency_hz"],
    )
    found = None
    for a, b in itertools.pairwise(points):
        if a.numbers["phase_deg"] >= -90.0 >= b.numbers["phase_deg"]:
            width = b.numbers["frequency_hz"] / a.numbers["frequency_hz"]
            if found is None or width < found[0]:
                found = (width, a, b)
    return None if found is None else (found[1], found[2])


# -- the classical adaptive policy ---------------------------------------------------


def _retry(records: Sequence[Record], protocol: str) -> Step | None:
    """A retry of the last measurement of ``protocol`` when it was invalid
    and not itself a retry."""
    mine = [r for r in records if r.step.protocol == protocol]
    if mine and not mine[-1].valid and mine[-1].step.stage != RETRY:
        last = mine[-1]
        return Step(protocol, last.step.setting, RETRY, (last.id,))
    return None


def _next_frequency_response(plan: CampaignPlan, records: list[Record]) -> Step | None:
    retry = _retry(records, FREQUENCY_RESPONSE)
    if retry is not None:
        return retry
    sweep = np.geomspace(plan.low_hz, plan.high_hz, plan.sweep_points)
    asked = [r for r in records if r.step.protocol == FREQUENCY_RESPONSE]
    swept = {r.step.setting for r in asked if r.step.stage in (SWEEP, RETRY)}
    for frequency in sweep:
        if round(float(frequency), 3) not in swept:
            return Step(FREQUENCY_RESPONSE, round(float(frequency), 3), SWEEP)
    found = bracket(records)
    if found is None:
        return None
    fit = resonance_fit(records)
    if fit is not None and fit.f0_hz.relative_width <= plan.f0_target:
        return None
    a, b = found
    middle = math.sqrt(a.numbers["frequency_hz"] * b.numbers["frequency_hz"])
    if middle / a.numbers["frequency_hz"] - 1.0 < 1e-6:
        return None  # the bracket cannot be split further
    return Step(FREQUENCY_RESPONSE, round(middle, 3), REFINE, (a.id, b.id))


def _next_transient(plan: CampaignPlan, records: list[Record]) -> Step | None:
    retry = _retry(records, TRANSIENT)
    if retry is not None:
        return retry
    done = [r for r in records if r.step.protocol == TRANSIENT]
    valid = [r for r in done if r.valid]
    if len(valid) < plan.min_ringdowns:
        return Step(TRANSIENT, None, REPEAT, tuple(r.id for r in valid))
    estimates = ringdown_estimates(records)
    if estimates is not None and estimates[1].relative_width > plan.q_target:
        return Step(TRANSIENT, None, REPEAT, tuple(r.id for r in valid))
    return None


def _next_amplitude(plan: CampaignPlan, records: list[Record]) -> Step | None:
    if plan.amplitude_protocol == 2:
        from pbc.products.physics_lab import led_reference

        return led_reference.next_step(plan, records)
    return next_amplitude_series(plan, records)


def next_amplitude_series(
    plan: CampaignPlan, records: Sequence[Record], adaptive: bool = True
) -> Step | None:
    """The next step of the amplitude series: the plan's amplitudes, then,
    when ``adaptive``, the retries and the refinements. ``records`` are
    those of the series alone."""
    records = list(records)
    if adaptive:
        retry = _retry(records, AMPLITUDE_RESPONSE)
        if retry is not None:
            return retry
    done = [r for r in records if r.step.protocol == AMPLITUDE_RESPONSE]
    asked = {r.step.setting for r in done}
    for amplitude in plan.amplitudes_v:
        if float(amplitude) not in asked:
            return Step(AMPLITUDE_RESPONSE, float(amplitude), SWEEP)
    if not adaptive:
        return None
    refined = [r for r in done if r.step.stage == REFINE]
    if len(refined) >= plan.amplitude_refinements:
        return None
    valid = sorted((r for r in done if r.valid), key=lambda r: r.step.setting or 0.0)
    best = None
    for a, b in itertools.pairwise(valid):
        change = abs(a.numbers["gain"] - b.numbers["gain"])
        if best is None or change > best[0]:
            best = (change, a, b)
    if best is None:
        return None
    _, a, b = best
    middle = round(0.5 * ((a.step.setting or 0.0) + (b.step.setting or 0.0)), 4)
    if middle in asked:
        return None
    return Step(AMPLITUDE_RESPONSE, middle, REFINE, (a.id, b.id))


def _next_impedance(plan: CampaignPlan, records: list[Record]) -> Step | None:
    from pbc.products.physics_lab import speaker

    return speaker.next_step(plan, records)


NEXT = {
    FREQUENCY_RESPONSE: _next_frequency_response,
    TRANSIENT: _next_transient,
    AMPLITUDE_RESPONSE: _next_amplitude,
    IMPEDANCE_RESPONSE: _next_impedance,
}


def next_step(plan: CampaignPlan, records: Sequence[Record]) -> Step | None:
    """The classical adaptive policy: the next step of the first protocol
    of the plan that is not done, or None when every one is."""
    for protocol in plan.protocols:
        step = NEXT[protocol](plan, list(records))
        if step is not None:
            return step
    return None


# -- checkpoints and the journal ------------------------------------------------------


def _capture_dict(capture: Capture) -> dict[str, Any]:
    return {
        "sample_rate_hz": capture.sample_rate_hz,
        "channels": {
            k: [None if not math.isfinite(x) else float(x) for x in np.asarray(v)]
            for k, v in capture.channels.items()
        },
        "units": dict(capture.units),
    }


def _capture_from(data: Mapping[str, Any]) -> Capture:
    channels = {
        k: np.array([np.nan if x is None else float(x) for x in v])
        for k, v in data["channels"].items()
    }
    n = len(next(iter(channels.values())))
    rate = float(data["sample_rate_hz"])
    return Capture(rate, np.arange(n) / rate, channels, dict(data["units"]))


def record_dict(record: Record) -> dict[str, Any]:
    return {
        "id": record.id,
        "step": {**asdict(record.step), "basis": list(record.step.basis)},
        "valid": record.valid,
        "note": record.note,
        "numbers": dict(record.numbers),
        "gate": dict(record.gate),
        "capture": _capture_dict(record.capture),
    }


def record_from(data: Mapping[str, Any]) -> Record:
    step = data["step"]
    return Record(
        id=data["id"],
        step=Step(
            step["protocol"], step["setting"], step["stage"], tuple(step["basis"])
        ),
        valid=bool(data["valid"]),
        note=data["note"],
        numbers={k: float(v) for k, v in data["numbers"].items()},
        capture=_capture_from(data["capture"]),
        gate=dict(data.get("gate", {})),
    )


def bench(instrument: Instrument) -> dict[str, str]:
    """The bench as the instrument names it, without the seed of a
    simulated bench's noise (a resumed segment draws new noise)."""
    found = {k: str(v) for k, v in instrument.snapshot()["device"].items()}
    found.pop("seed", None)
    return found


def save_checkpoint(path: Path, campaign: Campaign) -> None:
    """Write the campaign's state to ``path`` atomically: a reader finds the
    old checkpoint or the new one, never half of one."""
    data = {
        "format": FORMAT,
        "plan": campaign.plan.to_dict(),
        "plan_digest": campaign.plan.digest(),
        "bench": bench(campaign.instrument),
        "records": [record_dict(r) for r in campaign.records],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(path.name + ".partial")
    partial.write_text(json.dumps(data) + "\n", encoding="utf-8")
    os.replace(partial, path)


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@dataclass(frozen=True)
class Segment:
    """One run of the campaign: its number, how it ended, the records it
    made, the step in flight when it stopped (not kept), the digest of the
    checkpoint it left, and the instrument's output after the cleanup
    (None: off)."""

    number: int
    status: str
    made: tuple[str, ...]
    lost: Step | None
    checkpoint_digest: str | None
    output: Mapping[str, Any] | None
    diagnostics: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "number": self.number,
            "status": self.status,
            "made": list(self.made),
            "lost": None if self.lost is None else asdict(self.lost),
            "checkpoint_digest": self.checkpoint_digest,
            "output": None if self.output is None else dict(self.output),
            "diagnostics": list(self.diagnostics),
        }


def load_journal(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))["segments"]


def append_journal(path: Path, segment: Segment) -> None:
    segments = [*load_journal(path), segment.to_dict()]
    partial = path.with_name(path.name + ".partial")
    partial.write_text(json.dumps({"segments": segments}, indent=1) + "\n")
    os.replace(partial, path)


Policy = Callable[[CampaignPlan, Sequence[Record]], Step | None]


def run_segment(
    campaign: Campaign,
    journal: Path,
    policy: Policy = next_step,
    start: int | None = None,
    refused: Refused | None = None,
) -> Segment:
    """Run ``campaign`` under ``policy`` until it is done, its budget is
    spent, or the instrument refuses; switch the output off at the end in
    every case; record the segment in ``journal``. The segment made the
    records from index ``start`` on: by default those made here; a caller
    that executed steps before (the agent's replay) passes the count it
    started from, and the refusal that already ended them as ``refused``,
    so that the journal records the segment as failed with its reason."""
    number = len(load_journal(journal)) + 1
    start = len(campaign.records) if start is None else start
    status, lost, diagnostics = COMPLETE, None, ()
    if refused is not None:
        status, diagnostics = FAILED, (str(refused),)
    try:
        # region: segment
        while refused is None:
            step = policy(campaign.plan, campaign.records)
            if step is None:
                break
            if campaign.remaining <= 0:
                status = BUDGET_SPENT
                break
            lost = step
            campaign.execute(step)
            lost = None
        # endregion: segment
    except Stopped as reason:
        status, diagnostics = INTERRUPTED, (str(reason),)
    except Refused as reason:
        status, diagnostics = FAILED, (str(reason),)
    finally:
        campaign.instrument.output_off()
    digest = (
        file_digest(campaign.checkpoint)
        if campaign.checkpoint is not None and campaign.checkpoint.exists()
        else None
    )
    segment = Segment(
        number,
        status,
        tuple(r.id for r in campaign.records[start:]),
        lost,
        digest,
        campaign.instrument.snapshot()["output"],
        diagnostics,
    )
    append_journal(journal, segment)
    return segment


RESUME_CHECKS = ("recorded", "unchanged", "plan", "bench", "interrupted")


def resume(
    journal: Path,
    checkpoint: Path,
    plan: CampaignPlan,
    instrument: Instrument,
    rails: Rails = IDEAL_RAILS,
    on_record: Callable[[Record], None] | None = None,
    **campaign_options: Any,
) -> Campaign:
    """The campaign at ``checkpoint``, if it may be resumed; otherwise
    ``ResumeRefused``, raised before the instrument is asked to do
    anything. The checks, in ``RESUME_CHECKS`` order: the journal's latest
    segment recorded this checkpoint, it is unchanged since, it was written
    for ``plan``, on this bench, and that segment was interrupted."""
    segments = load_journal(journal)
    latest = segments[-1] if segments else None
    if latest is None or latest["checkpoint_digest"] is None or not checkpoint.exists():
        raise ResumeRefused("recorded", "the journal records no checkpoint")
    if file_digest(checkpoint) != latest["checkpoint_digest"]:
        raise ResumeRefused("unchanged", "it changed after the journal recorded it")
    data = json.loads(checkpoint.read_text(encoding="utf-8"))
    if data.get("format") != FORMAT or data.get("plan_digest") != plan.digest():
        raise ResumeRefused("plan", "it was written for another plan")
    if data.get("bench") != bench(instrument):
        raise ResumeRefused("bench", "it was written on another bench")
    if latest["status"] != INTERRUPTED:
        raise ResumeRefused("interrupted", f"its campaign ended {latest['status']}")
    records = [record_from(r) for r in data["records"]]
    return Campaign(
        plan, instrument, rails, checkpoint, records, on_record, **campaign_options
    )
