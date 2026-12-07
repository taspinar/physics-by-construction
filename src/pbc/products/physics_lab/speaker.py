"""The impedance of a small loudspeaker around its mechanical resonance
(Issue #691): a mechanical resonance read electrically, through a known
series resistor, with the registration of
``.agents/plans/691-speaker-impedance.md`` fixed in the constants below.

**The circuit** (``campaign.SERIES_SPEAKER``): W1 -> R_s -> node A -> the
speaker -> ground, scope 1+ at W1 and 2+ at node A. The response over the
source is H = Z / (R_s + Z), so Z = R_s H / (1 - H)
(``pbc.electromagnetism.loudspeaker``). Each point is F145's point of the
frequency response (``resonance.measure_point``): the quality gate, then
a sine fit of each channel at the excitation frequency.

**The sequence.** Every step is a step of the impedance response; its
stage names the bench configuration the learner set by hand and confirmed
(``campaign.Campaign`` asks for it, with the output off, before the first
step of a configuration):

1. ``precheck-reference``, then ``reference`` at every sweep frequency:
   the speaker replaced by the reference resistor R_ref;
2. ``precheck-speaker``, then the ``sweep``, the ``refine`` points, and a
   ``retry`` of an invalid point, with the speaker in place.

The refinement (the adaptive route only): ``speaker_refine_points``
frequencies spaced geometrically between the two sweep neighbours of the
sweep point of largest |Z|. A retry repeats an invalid point once.

**The pre-check** at ``speaker_precheck_v`` and ``speaker_precheck_hz``
(1 kHz, inside the envelope of every circuit) before each driven series:
with the reference, |H| within ``PRECHECK_TOLERANCE`` of R_ref / (R_s +
R_ref) and its phase within ``PRECHECK_PHASE_DEG``; with the speaker, |Z|
within ``PRECHECK_Z_RANGE`` times the nominal impedance (a missing speaker
reads the scope's 1 Mohm, a short near 0); a valid capture; and the input
ranges read back as the plan's. A failure switches the output off, is
recorded, and ends the segment.

**The analysis** (``analyse``), recomputed by the evaluator from
``raw.csv`` and the run record, keeps three things apart:

- the precision: the five parameters of the lumped model with the fit's
  standard errors and the reduced chi-square (``fit_speaker``);
- the systematic terms, each as a shift of every parameter: the series
  resistance's uncertainty, the channels' relative gain and phase from the
  reference, and the range's resolution (reported);
- the model's validity: the held-out frequencies and the residuals by
  band; and, apart from the model, the linear reference, which checks the
  measurement chain.
"""

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.optimize import least_squares

from pbc.electromagnetism.loudspeaker import (
    PARAMETERS,
    LumpedSpeaker,
    impedance_from_ratio,
)
from pbc.instruments import InputRanges, Instrument
from pbc.instruments.simulated import REFERENCE, SPEAKER
from pbc.products.physics_lab import resonance
from pbc.products.physics_lab.estimates import Estimate
from pbc.products.physics_lab.led_reference import (
    RANGE_TOLERANCE,
    Measured,
    resistance_of,
)
from pbc.products.physics_lab.quality import Rails

PROTOCOL_VERSION = "f691-impedance-response-1"

PRECHECK = {REFERENCE: "precheck-reference", SPEAKER: "precheck-speaker"}
REFERENCE_STAGE = "reference"
SWEEP, REFINE, RETRY = "sweep", "refine", "retry"
SERIES_STAGES = (SWEEP, REFINE, RETRY)
STAGES = (*PRECHECK.values(), REFERENCE_STAGE, *SERIES_STAGES)
WIRING = {
    REFERENCE: "W1 -> the series resistor -> node A -> the reference resistor"
    " (22 ohm by default) -> ground, the speaker removed; scope 1+ at W1,"
    " 2+ at node A, both minus at ground",
    SPEAKER: "W1 -> the series resistor -> node A -> the speaker -> ground;"
    " scope 1+ at W1, 2+ at node A, both minus at ground",
}

# The registration (.agents/plans/691-speaker-impedance.md).
# The pre-check: the reference's ratio within this fraction and its phase
# within this many degrees; the speaker's |Z| within these multiples of its
# nominal impedance.
PRECHECK_TOLERANCE = 0.03
PRECHECK_PHASE_DEG = 2.0
PRECHECK_Z_RANGE = (0.5, 10.0)
# The linear reference: R_s H / (1 - H) within this fraction of R_ref and
# within this many degrees of zero.
REFERENCE_TOLERANCE = 0.02
REFERENCE_PHASE_DEG = 1.0
# The held-out frequencies: the sweep's indices START, START + EVERY, ...
HELD_OUT_START = 2
HELD_OUT_EVERY = 5
HELD_OUT_TOLERANCE = 0.05
# The bands of the residuals, in units of the fitted f_s, and the largest
# root-mean-square relative residual in each.
BANDS = (("below f_s / 2", 0.0, 0.5), ("f_s / 2 to 2 f_s", 0.5, 2.0))
BANDS += (("above 2 f_s", 2.0, math.inf),)
BAND_TOLERANCE = 0.05
# The series resistance's uncertainty when it was not measured: the
# resistor's tolerance.
DECLARED_TOLERANCE = 0.01
CONVERTER_BITS = 14
# The simulator's check: each parameter within this many standard errors
# (of the precision) and this fraction of the simulated speaker's value.
CHECK_SIGMAS = 4.0
CHECK_TOLERANCE = 0.03
MODEL_VALID = "model valid for these data"
MODEL_NOT_VALID = "model not valid for these data"


def configuration_of(stage: str) -> str:
    """The bench configuration of a step's ``stage``."""
    if stage in (PRECHECK[REFERENCE], REFERENCE_STAGE):
        return REFERENCE
    if stage == PRECHECK[SPEAKER] or stage in SERIES_STAGES:
        return SPEAKER
    raise ValueError(f"unknown stage {stage!r} of {PROTOCOL_VERSION}")


def amplitude_of(plan: Any, stage: str) -> float:
    """The excitation's amplitude (V) of ``stage``: the pre-check's, or the
    plan's."""
    return plan.speaker_precheck_v if stage in PRECHECK.values() else plan.amplitude_v


def sweep_frequencies(plan: Any) -> list[float]:
    """The sweep: ``sweep_points`` frequencies spaced geometrically from
    ``low_hz`` to ``high_hz`` (Hz, rounded to the millihertz)."""
    grid = np.geomspace(plan.low_hz, plan.high_hz, plan.sweep_points)
    return [round(float(f), 3) for f in grid]


def held_out_frequencies(plan: Any) -> set[float]:
    """The sweep frequencies left out of the fit and predicted by it."""
    sweep = sweep_frequencies(plan)
    return {sweep[i] for i in range(HELD_OUT_START, len(sweep), HELD_OUT_EVERY)}


# -- the sequence -------------------------------------------------------------------


def _impedance_abs(record: Any) -> float:
    return float(record.numbers.get("z_abs_ohm", math.nan))


def refine_targets(plan: Any, series: Sequence[Any]) -> tuple[list[float], tuple]:
    """The refinement's frequencies and the ids of the two sweep points they
    lie between: ``speaker_refine_points`` frequencies spaced geometrically
    between the sweep neighbours of the valid sweep point of largest |Z|,
    both neighbours excluded."""
    sweep = set(sweep_frequencies(plan))
    points = sorted(
        (
            r
            for r in series
            if r.valid and r.step.setting in sweep and r.step.stage != REFINE
        ),
        key=lambda r: r.step.setting,
    )
    if len(points) < 3 or plan.speaker_refine_points < 1:
        return [], ()
    peak = max(range(len(points)), key=lambda k: _impedance_abs(points[k]))
    low = points[max(peak - 1, 0)]
    high = points[min(peak + 1, len(points) - 1)]
    grid = np.geomspace(
        low.step.setting, high.step.setting, plan.speaker_refine_points + 2
    )[1:-1]
    targets = [round(float(f), 3) for f in grid]
    targets = [f for f in dict.fromkeys(targets) if f not in sweep]
    return targets, (low.id, high.id)


def next_step(plan: Any, records: Sequence[Any], adaptive: bool = True) -> Any:
    """The next step of the sequence, or None when it is done. ``adaptive``
    False is the scripted route: no retries and no refinement."""
    from pbc.products.physics_lab.campaign import IMPEDANCE_RESPONSE, Step

    mine = [r for r in records if r.step.protocol == IMPEDANCE_RESPONSE]

    def done(stage: str, setting: float | None = None) -> bool:
        return any(
            r.step.stage == stage and (setting is None or r.step.setting == setting)
            for r in mine
        )

    sweep = sweep_frequencies(plan)
    precheck_hz = float(plan.speaker_precheck_hz)
    if not done(PRECHECK[REFERENCE]):
        return Step(IMPEDANCE_RESPONSE, precheck_hz, PRECHECK[REFERENCE])
    for f in sweep:
        if not done(REFERENCE_STAGE, f):
            return Step(IMPEDANCE_RESPONSE, f, REFERENCE_STAGE)
    if not done(PRECHECK[SPEAKER]):
        return Step(IMPEDANCE_RESPONSE, precheck_hz, PRECHECK[SPEAKER])
    series = [r for r in mine if r.step.stage in SERIES_STAGES]
    if adaptive and series and not series[-1].valid and series[-1].step.stage != RETRY:
        last = series[-1]
        return Step(IMPEDANCE_RESPONSE, last.step.setting, RETRY, (last.id,))
    asked = {r.step.setting for r in series}
    for f in sweep:
        if f not in asked:
            return Step(IMPEDANCE_RESPONSE, f, SWEEP)
    if not adaptive:
        return None
    targets, basis = refine_targets(plan, series)
    for f in targets:
        if f not in asked:
            return Step(IMPEDANCE_RESPONSE, f, REFINE, basis)
    return None


# -- one measurement ------------------------------------------------------------------


def point_numbers(
    point: resonance.ResponsePoint, series_ohm: float
) -> dict[str, float]:
    """The point's gain and phase with their errors, and the impedance
    they give behind ``series_ohm`` (ohm)."""
    h = point.gain * np.exp(1j * math.radians(point.phase_deg))
    z = complex(impedance_from_ratio(h, series_ohm))
    return {
        **point.to_dict(),
        "z_re_ohm": z.real,
        "z_im_ohm": z.imag,
        "z_abs_ohm": abs(z),
    }


def measure(instrument: Instrument, step: Any, plan: Any, rails: Rails) -> Measured:
    """Measure ``step`` through the guarded instrument: F145's point at the
    step's frequency and its stage's amplitude. The route's impedance uses
    the declared series resistance; the evaluator's, the measured one."""
    measured = resonance.measure_point(
        instrument,
        float(step.setting or 0.0),
        amplitude_of(plan, step.stage),
        plan.periods,
        plan.samples_per_period,
        rails,
    )
    numbers = (
        {}
        if measured.point is None
        else point_numbers(measured.point, plan.series_resistance_ohm)
    )
    return Measured(measured.capture, measured.verdict, numbers, measured.note)


# -- the pre-check -------------------------------------------------------------------


@dataclass(frozen=True)
class Precheck:
    """The pre-check of one configuration: whether it ``passed``, why not,
    what it read, and what it expected."""

    configuration: str
    passed: bool
    note: str
    read: dict[str, float]
    expected: dict[str, float]
    ranges_read_back: dict[str, float] | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "configuration": self.configuration,
            "passed": self.passed,
            "note": self.note,
            "read": dict(self.read),
            "expected": dict(self.expected),
            "ranges_read_back": self.ranges_read_back,
        }


def check_precheck(
    configuration: str,
    readings: Sequence[tuple[bool, str, float, float]],
    plan: Any,
    series_ohm: float,
    reference_ohm: float,
    ranges_read_back: InputRanges | None,
) -> Precheck:
    """The pre-check's verdict from its ``readings`` (valid, the gate's
    note, the gain, the phase in degrees) and the ranges read back."""
    problems: list[str] = []
    read: dict[str, float] = {}
    if configuration == REFERENCE:
        ratio = reference_ohm / (reference_ohm + series_ohm)
        expected = {
            "gain": ratio,
            "tolerance": PRECHECK_TOLERANCE,
            "phase_deg": 0.0,
            "phase_tolerance_deg": PRECHECK_PHASE_DEG,
        }
    else:
        low, high = (k * plan.speaker_nominal_ohm for k in PRECHECK_Z_RANGE)
        expected = {"z_abs_low_ohm": low, "z_abs_high_ohm": high}
    for valid, note, gain, phase in readings:
        if not valid:
            problems.append(f"a capture failed the quality gate ({note})")
            continue
        read = {"gain": gain, "phase_deg": phase}
        if configuration == REFERENCE:
            if not abs(gain / expected["gain"] - 1.0) <= PRECHECK_TOLERANCE:
                problems.append(
                    f"the response is {gain:.4f} of the source, not"
                    f" {expected['gain']:.4f} within {PRECHECK_TOLERANCE:.0%}:"
                    " a wrong resistor, a wrong node, or swapped inputs"
                )
            if not abs(phase) <= PRECHECK_PHASE_DEG:
                problems.append(
                    f"the response is {phase:.2f} degrees from the source, not"
                    f" within {PRECHECK_PHASE_DEG:g}: the reference is not a"
                    " resistor"
                )
        else:
            h = gain * np.exp(1j * math.radians(phase))
            z = abs(complex(impedance_from_ratio(h, series_ohm)))
            read["z_abs_ohm"] = z
            if not expected["z_abs_low_ohm"] <= z <= expected["z_abs_high_ohm"]:
                problems.append(
                    f"the load reads {z:.4g} ohm, outside {expected['z_abs_low_ohm']:g}"
                    f" to {expected['z_abs_high_ohm']:g} ohm: a missing or shorted"
                    " speaker, a wrong node, or swapped inputs"
                )
    found = None
    if ranges_read_back is not None:
        found = ranges_read_back.to_dict()
        for channel in ("source", "response"):
            value, planned = ranges_read_back.of(channel), plan.input_ranges.of(channel)
            if not abs(value / planned - 1.0) <= RANGE_TOLERANCE:
                problems.append(
                    f"the {channel} channel is on the {value:g} V range, not the"
                    f" plan's {planned:g} V"
                )
    if not readings:
        problems.append("no capture")
    note = "; ".join(dict.fromkeys(problems)) or "within the registered bounds"
    return Precheck(configuration, not problems, note, read, expected, found)


def precheck_complete(plan: Any, records: Sequence[Any], step: Any) -> bool:
    """Whether ``step`` was its configuration's pre-check (one capture)."""
    return step.stage in PRECHECK.values()


def precheck(
    plan: Any,
    records: Sequence[Any],
    configuration: str,
    ranges_read_back: InputRanges | None,
    resistance_ohm: float | None,
    reference_ohm: float | None = None,
) -> Precheck:
    """The pre-check of ``configuration`` from its records, with the series
    and the reference resistance as measured (the declared ones when
    None)."""
    stage = PRECHECK[configuration]
    readings = [
        (
            r.valid,
            r.note,
            float(r.numbers.get("gain", math.nan)),
            float(r.numbers.get("phase_deg", math.nan)),
        )
        for r in records
        if r.step.stage == stage
    ]
    return check_precheck(
        configuration,
        readings,
        plan,
        plan.series_resistance_ohm if resistance_ohm is None else resistance_ohm,
        plan.speaker_reference_ohm if reference_ohm is None else reference_ohm,
        ranges_read_back,
    )


# -- the fit -------------------------------------------------------------------------


@dataclass(frozen=True)
class ImpedancePoint:
    """One point of the impedance: ``frequency_hz`` (Hz), Z (ohm, complex),
    and the standard error of each of its parts (ohm)."""

    frequency_hz: float
    z: complex
    z_se: float


def impedance_point(
    point: resonance.ResponsePoint, series_ohm: float, correction: complex = 1.0
) -> ImpedancePoint:
    """Z = R_s H / (1 - H) of ``point``, H divided by the channels'
    ``correction`` first; the error of each part of Z propagated to first
    order from those of the gain and the phase, taken as isotropic in the
    complex plane."""
    h = point.gain * np.exp(1j * math.radians(point.phase_deg)) / correction
    h_se = math.sqrt(
        0.5 * (point.gain_se**2 + (point.gain * math.radians(point.phase_se_deg)) ** 2)
    ) / abs(correction)
    z = complex(impedance_from_ratio(h, series_ohm))
    z_se = abs(series_ohm / (1.0 - h) ** 2) * h_se
    return ImpedancePoint(point.frequency_hz, z, z_se)


@dataclass(frozen=True)
class SpeakerFit:
    """The fitted parameters with their standard errors, the reduced
    chi-square, and the number of points."""

    parameters: dict[str, Estimate]
    reduced_chi2: float
    points: int

    @property
    def speaker(self) -> LumpedSpeaker:
        return LumpedSpeaker(**{k: e.value for k, e in self.parameters.items()})

    def values(self) -> dict[str, float]:
        return {k: e.value for k, e in self.parameters.items()}

    def to_dict(self) -> dict[str, Any]:
        return {
            "parameters": {k: e.to_dict() for k, e in self.parameters.items()},
            "reduced_chi2": self.reduced_chi2,
            "points": self.points,
        }


def _start(points: Sequence[ImpedancePoint], q: float) -> np.ndarray:
    f = np.array([p.frequency_hz for p in points])
    z = np.array([p.z for p in points])
    re = max(float(np.min(z.real)), 0.1)
    peak = int(np.argmax(np.abs(z)))
    res = max(float(np.abs(z[peak])) - re, 0.1)
    top = int(np.argmax(f))
    le = max(float(z[top].imag) / (2.0 * math.pi * f[top]), 1e-7)
    return np.log([re, le, res, float(f[peak]), q])


def fit_speaker(points: Sequence[ImpedancePoint]) -> SpeakerFit | None:
    """The weighted least-squares fit of the lumped model to the real and
    the imaginary part of Z at ``points``, or None with fewer points than
    parameters or no convergence. The parameters are fitted as logarithms;
    the covariance is scaled by the reduced chi-square when that is above
    one. Three starts of Q_ms (1, 3, 10); the best is kept."""
    if len(points) < len(PARAMETERS) or any(not p.z_se > 0 for p in points):
        return None
    f = np.array([p.frequency_hz for p in points])
    z = np.array([p.z for p in points])
    se = np.array([p.z_se for p in points])

    def residuals(x: np.ndarray) -> np.ndarray:
        model = LumpedSpeaker(*np.exp(x)).impedance(f)
        return np.concatenate([(model.real - z.real) / se, (model.imag - z.imag) / se])

    best = None
    for q in (1.0, 3.0, 10.0):
        try:
            solution = least_squares(residuals, _start(points, q), method="lm")
        except ValueError:
            continue
        if solution.success and (best is None or solution.cost < best.cost):
            best = solution
    if best is None:
        return None
    dof = 2 * len(points) - len(PARAMETERS)
    reduced = float(best.fun @ best.fun) / dof if dof > 0 else math.inf
    try:
        covariance = np.linalg.inv(best.jac.T @ best.jac) * max(1.0, reduced)
    except np.linalg.LinAlgError:
        return None
    if not np.all(np.isfinite(covariance)):
        return None
    values = np.exp(best.x)
    relative = np.sqrt(np.diag(covariance))
    return SpeakerFit(
        {
            name: Estimate(float(v), float(v * r))
            for name, v, r in zip(PARAMETERS, values, relative, strict=True)
        },
        reduced,
        len(points),
    )


def relative_residual(fit: SpeakerFit, point: ImpedancePoint) -> float:
    """|Z - Z_model| / |Z_model| at ``point``."""
    predicted = complex(fit.speaker.impedance(point.frequency_hz))
    return abs(point.z - predicted) / abs(predicted)


# -- the analysis ---------------------------------------------------------------------


def reference_of(
    bench: Mapping[str, Any] | None, declared_ohm: float
) -> tuple[float, float, str]:
    """The reference resistance (ohm), its uncertainty (ohm), and where it
    comes from, as ``led_reference.resistance_of`` reads the series one."""
    bench = bench or {}
    measured = bench.get("reference_measured_ohm")
    if isinstance(measured, int | float) and not isinstance(measured, bool):
        leads = bench.get("resistance_leads_ohm")
        leads = float(leads) if isinstance(leads, int | float) else 0.0
        accuracy = bench.get("reference_meter_accuracy_ohm")
        accuracy = float(accuracy) if isinstance(accuracy, int | float) else 0.0
        return float(measured) - leads, accuracy, "measured out of circuit"
    return declared_ohm, 0.0, "declared, not measured"


def reference_check(
    points: Sequence[tuple[resonance.ResponsePoint | None, float]],
    series_ohm: float,
    reference_ohm: float,
) -> dict[str, Any]:
    """The linear reference: R_s H / (1 - H) of every valid reference point
    against R_ref, and the channels' correction (the measured ratio over the
    expected one) at each frequency."""
    expected = reference_ohm / (reference_ohm + series_ohm)
    rows = []
    for point, frequency in points:
        if point is None:
            rows.append({"frequency_hz": frequency, "valid": False})
            continue
        h = point.gain * np.exp(1j * math.radians(point.phase_deg))
        z = complex(impedance_from_ratio(h, series_ohm))
        rows.append(
            {
                "frequency_hz": frequency,
                "valid": True,
                "z_abs_ohm": abs(z),
                "relative_error": abs(z) / reference_ohm - 1.0,
                "phase_deg": math.degrees(math.atan2(z.imag, z.real)),
                "correction_gain": point.gain / expected,
                "correction_phase_deg": point.phase_deg,
            }
        )
    valid = [r for r in rows if r["valid"]]
    failed = [
        r["frequency_hz"]
        for r in valid
        if not (
            abs(r["relative_error"]) <= REFERENCE_TOLERANCE
            and abs(r["phase_deg"]) <= REFERENCE_PHASE_DEG
        )
    ]
    passed = bool(valid) and not failed
    return {
        "reference_ohm": reference_ohm,
        "tolerance": REFERENCE_TOLERANCE,
        "phase_tolerance_deg": REFERENCE_PHASE_DEG,
        "valid": len(valid),
        "invalid": len(rows) - len(valid),
        "largest_relative_error": max(
            (abs(r["relative_error"]) for r in valid), default=None
        ),
        "largest_phase_deg": max((abs(r["phase_deg"]) for r in valid), default=None),
        "failed_at_hz": failed,
        "passed": passed,
        "note": "every valid reference point within the tolerances"
        if passed
        else (
            "no valid reference point"
            if not valid
            else f"outside the tolerances at {len(failed)} frequencies"
        ),
        "points": rows,
    }


def correction_at(reference: dict[str, Any], frequency_hz: float) -> complex:
    """The channels' correction at ``frequency_hz``, interpolated in the
    logarithm of the frequency between the valid reference points (1 when
    there are none)."""
    rows = sorted(
        (r for r in reference["points"] if r["valid"]), key=lambda r: r["frequency_hz"]
    )
    if not rows:
        return 1.0
    x = np.log([r["frequency_hz"] for r in rows])
    gain = float(
        np.interp(math.log(frequency_hz), x, [r["correction_gain"] for r in rows])
    )
    phase = float(
        np.interp(math.log(frequency_hz), x, [r["correction_phase_deg"] for r in rows])
    )
    return gain * np.exp(1j * math.radians(phase))


def _shifts(base: SpeakerFit, other: SpeakerFit | None) -> dict[str, float | None]:
    return {
        k: None if other is None else other.parameters[k].value - e.value
        for k, e in base.parameters.items()
    }


def validity(
    fit: SpeakerFit, fitted: Sequence[ImpedancePoint], held: Sequence[ImpedancePoint]
) -> dict[str, Any]:
    """The model's validity: the held-out frequencies within
    ``HELD_OUT_TOLERANCE``, and the root-mean-square relative residual of
    the fitted points in each band within ``BAND_TOLERANCE`` (a band with
    no point fails: the data do not test it)."""
    fs = fit.parameters["fs_hz"].value
    held_rows = [
        {"frequency_hz": p.frequency_hz, "relative_residual": relative_residual(fit, p)}
        for p in held
    ]
    held_passed = bool(held_rows) and all(
        r["relative_residual"] <= HELD_OUT_TOLERANCE for r in held_rows
    )
    bands = []
    for name, low, high in BANDS:
        inside = [
            relative_residual(fit, p)
            for p in fitted
            if low * fs <= p.frequency_hz < high * fs
        ]
        rms = math.sqrt(sum(r * r for r in inside) / len(inside)) if inside else None
        bands.append(
            {
                "band": name,
                "points": len(inside),
                "rms_relative_residual": rms,
                "passed": rms is not None and rms <= BAND_TOLERANCE,
            }
        )
    checks = {"held_out": held_passed, **{b["band"]: b["passed"] for b in bands}}
    reasons = [f"the {k} check failed" for k, ok in checks.items() if not ok]
    return {
        "held_out": {
            "tolerance": HELD_OUT_TOLERANCE,
            "points": held_rows,
            "passed": held_passed,
        },
        "bands": {"tolerance": BAND_TOLERANCE, "rows": bands},
        "checks": checks,
        "valid": not reasons,
        "verdict": MODEL_VALID if not reasons else MODEL_NOT_VALID,
        "reasons": reasons,
    }


def analyse(
    acquisitions: Sequence[Mapping[str, Any]],
    plan: Any,
    rails: Rails,
    bench: Mapping[str, Any] | None = None,
    reference_speaker: LumpedSpeaker | None = None,
    ranges_read_back: InputRanges | None = None,
) -> dict[str, Any]:
    """The evaluator's analysis, recomputed from the acquisitions of
    ``raw.csv`` (each with its stage, excitation, and capture), the plan,
    and the bench conditions and the input ranges read back of the run
    record (``ranges_read_back``: the pre-check's verdict is the live
    one's, ranges included). With ``reference_speaker``
    (the simulated bench's) it adds the simulator's check as
    ``simulator_check``."""
    from pbc.products.physics_lab.campaign import IMPEDANCE_RESPONSE

    series_ohm, series_se, series_source = resistance_of(
        bench, plan.series_resistance_ohm
    )
    reference_ohm, reference_se, reference_source = reference_of(
        bench, plan.speaker_reference_ohm
    )
    by_stage: dict[str, list[tuple[resonance.ResponsePoint | None, float, str]]] = {}
    for a in acquisitions:
        if a["protocol"] != IMPEDANCE_RESPONSE:
            continue
        measured = resonance.analyse_point(
            a["capture"], a["frequency_hz"], a["amplitude_v"], rails
        )
        by_stage.setdefault(a["stage"], []).append(
            (measured.point, a["frequency_hz"], measured.note)
        )
    result: dict[str, Any] = {"protocol_version": PROTOCOL_VERSION}
    result["series_resistance"] = {
        "value_ohm": series_ohm,
        "se_ohm": series_se,
        "source": series_source,
    }
    result["reference_resistance"] = {
        "value_ohm": reference_ohm,
        "se_ohm": reference_se,
        "source": reference_source,
    }
    prechecks = {}
    for configuration, stage in PRECHECK.items():
        readings = [
            (
                point is not None,
                note,
                math.nan if point is None else point.gain,
                math.nan if point is None else point.phase_deg,
            )
            for point, _, note in by_stage.get(stage, [])
        ]
        if readings:
            prechecks[configuration] = check_precheck(
                configuration,
                readings,
                plan,
                series_ohm,
                reference_ohm,
                ranges_read_back,
            ).to_dict()
    result["precheck"] = prechecks
    reference = reference_check(
        [(p, f) for p, f, _ in by_stage.get(REFERENCE_STAGE, [])],
        series_ohm,
        reference_ohm,
    )
    result["reference"] = reference

    held_out = held_out_frequencies(plan)
    series = [(p, f) for stage in SERIES_STAGES for p, f, _ in by_stage.get(stage, [])]
    valid = sorted(
        (p for p, _ in series if p is not None), key=lambda p: p.frequency_hz
    )
    result["valid"] = len(valid)
    result["invalid"] = len(series) - len(valid)

    def points(ohm: float, corrected: bool = False) -> tuple[list, list]:
        fitted, held = [], []
        for p in valid:
            correction = correction_at(reference, p.frequency_hz) if corrected else 1.0
            z = impedance_point(p, ohm, correction)
            (held if p.frequency_hz in held_out else fitted).append(z)
        return fitted, held

    fitted, held = points(series_ohm)
    result["impedance"] = [
        {
            "frequency_hz": z.frequency_hz,
            "z_re_ohm": z.z.real,
            "z_im_ohm": z.z.imag,
            "z_se_ohm": z.z_se,
            "held_out": z in held,
        }
        for z in sorted([*fitted, *held], key=lambda z: z.frequency_hz)
    ]
    fit = fit_speaker(fitted)
    if fit is None:
        result["precision"] = None
        result["systematics"] = None
        result["validity"] = {
            "valid": False,
            "verdict": MODEL_NOT_VALID,
            "reasons": ["the model could not be fitted"],
        }
        result["verdict"] = False
        return result
    result["precision"] = fit.to_dict()
    # The systematic terms, each a shift of every parameter.
    delta = series_se if series_se > 0 else DECLARED_TOLERANCE * series_ohm
    shifted = fit_speaker(points(series_ohm + delta)[0])
    channels = fit_speaker(points(series_ohm, corrected=True)[0])
    terms = {
        "series_resistance": _shifts(fit, shifted),
        "channels": _shifts(fit, channels),
    }
    total = {
        k: math.sqrt(sum((t[k] or 0.0) ** 2 for t in terms.values()))
        for k in fit.parameters
    }
    smallest = min(p.gain for p in valid) * plan.amplitude_v
    step = plan.input_ranges.response_v / 2**CONVERTER_BITS
    result["systematics"] = {
        "series_resistance": {
            "delta_ohm": delta,
            "source": "the meter's stated accuracy"
            if series_se > 0
            else f"{DECLARED_TOLERANCE:.0%} of the declared value",
            "shift": terms["series_resistance"],
        },
        "channels": {
            "source": "the reference's measured over its expected ratio",
            "reference_uncertainty_ohm": reference_se,
            "shift": terms["channels"],
        },
        "resolution": {
            "step_v": step,
            "smallest_response_v": smallest,
            "relative": step / smallest if smallest > 0 else None,
        },
        "total": total,
    }
    result["validity"] = validity(fit, fitted, held)
    result["verdict"] = bool(reference["passed"] and result["validity"]["valid"])
    if reference_speaker is not None:
        rows = {}
        for name, estimate in fit.parameters.items():
            true = getattr(reference_speaker, name)
            rows[name] = {
                "true": true,
                "relative_error": estimate.value / true - 1.0,
                "sigmas": abs(estimate.value - true) / estimate.se
                if estimate.se > 0
                else math.inf,
            }
        correct = all(
            abs(r["relative_error"]) <= CHECK_TOLERANCE or r["sigmas"] <= CHECK_SIGMAS
            for r in rows.values()
        )
        result["simulator_check"] = {
            "correct": bool(correct),
            "note": "every parameter within"
            f" {CHECK_SIGMAS:g} standard errors or {CHECK_TOLERANCE:.0%}"
            if correct
            else "a parameter is off the simulated speaker",
            "parameters": rows,
        }
    return result


# -- the report -----------------------------------------------------------------------

UNITS = {
    "re_ohm": ("R_e", "ohm", 1.0),
    "le_h": ("L_e", "uH", 1e6),
    "res_ohm": ("R_es", "ohm", 1.0),
    "fs_hz": ("f_s", "Hz", 1.0),
    "qms": ("Q_ms", "", 1.0),
}


def _value(x: float | None, scale: float) -> str:
    return "n/a" if x is None else f"{x * scale:.4g}"


def report_lines(section: Mapping[str, Any]) -> list[str]:
    """The report's section of the speaker's impedance: the checks of the
    chain, then the precision, the systematic terms, and the model's
    validity, each under its own heading."""
    lines = [
        "",
        "## Impedance of the loudspeaker",
        "",
        f"Protocol {section.get('protocol_version')}. Valid points:"
        f" {section.get('valid', 0)}; invalid: {section.get('invalid', 0)}."
        f" Series resistance {section['series_resistance']['value_ohm']:.5g} ohm"
        f" ({section['series_resistance']['source']}); reference resistance"
        f" {section['reference_resistance']['value_ohm']:.5g} ohm"
        f" ({section['reference_resistance']['source']}).",
    ]
    for configuration, check in section.get("precheck", {}).items():
        verdict = "passed" if check["passed"] else "failed"
        lines.append(f"- Pre-check ({configuration}): {verdict}; {check['note']}.")
    ref = section["reference"]
    lines += [
        "",
        "### The linear reference",
        "",
        f"{'Passed' if ref['passed'] else 'Failed'}: {ref['note']}"
        f" ({ref['valid']} valid points, tolerance {ref['tolerance']:.0%} and"
        f" {ref['phase_tolerance_deg']:g} degrees; largest error"
        f" {_value(ref['largest_relative_error'], 100)} %, largest phase"
        f" {_value(ref['largest_phase_deg'], 1)} degrees).",
    ]
    precision = section.get("precision")
    if precision is None:
        lines += ["", "No fit: " + "; ".join(section["validity"]["reasons"]) + "."]
        return lines
    systematics = section["systematics"]
    lines += [
        "",
        "### Precision (the fit's standard errors)",
        "",
        f"{precision['points']} points fitted; reduced chi-square"
        f" {precision['reduced_chi2']:.3g}.",
        "",
        "| Parameter | Value | Standard error | Systematic (series R) |"
        " Systematic (channels) | Systematic (total) |",
        "|---|---|---|---|---|---|",
    ]
    for name, (label, unit, scale) in UNITS.items():
        e = precision["parameters"][name]
        sr = systematics["series_resistance"]["shift"][name]
        ch = systematics["channels"]["shift"][name]
        lines.append(
            f"| {label} ({unit or 'dimensionless'}) | {_value(e['value'], scale)}"
            f" | {_value(e['se'], scale)} | {_value(sr, scale)} | {_value(ch, scale)}"
            f" | {_value(systematics['total'][name], scale)} |"
        )
    resolution = systematics["resolution"]
    validity_ = section["validity"]
    largest = max(
        (r["relative_residual"] for r in validity_["held_out"]["points"]),
        default=None,
    )
    delta = systematics["series_resistance"]["delta_ohm"]
    lines += [
        "",
        "### Systematic terms",
        "",
        f"- Series resistance: shifted by {delta:.3g}"
        f" ohm ({systematics['series_resistance']['source']}).",
        "- Channels' relative gain and phase: the fit made again with each"
        " ratio divided by the reference's measured over its expected ratio.",
        f"- Resolution: one converter step {resolution['step_v'] * 1e3:.3g} mV"
        f" against the smallest response {resolution['smallest_response_v'] * 1e3:.3g}"
        " mV (reported, not added).",
        "",
        "### Validity of the model",
        "",
        f"Verdict: {validity_['verdict']}.",
        f"- Held-out frequencies ({len(validity_['held_out']['points'])}):"
        f" {'passed' if validity_['held_out']['passed'] else 'failed'}"
        f" (tolerance {validity_['held_out']['tolerance']:.0%}; largest"
        f" {_value(largest, 100)} %).",
    ]
    for band in validity_["bands"]["rows"]:
        lines.append(
            f"- Residuals {band['band']} ({band['points']} points): rms"
            f" {_value(band['rms_relative_residual'], 100)} %,"
            f" {'passed' if band['passed'] else 'failed'}."
        )
    return lines
