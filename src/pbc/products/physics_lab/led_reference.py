"""Version 2 of the LED pair's amplitude response (Issue #633): a verified
instrument zero, two linear references, a pre-check, and an analysis that
keeps the fit's precision, its systematics, and the model's validity apart.

It measures F145's protocol, and goes to the amplitudes of the series only
after the pre-check has passed.

**The sequence.** Every step is a step of the amplitude response; its
stage names the bench configuration the learner set by hand and confirmed
(``campaign.Campaign`` asks for it, with the output off, before the first
step of a configuration):

1. ``zero-before``: both scope inputs at ground, the output off, on the
   ranges of the series: the instrument zero of each channel;
2. ``precheck-divider``, ``reference-divider``: the LEDs replaced by a known
   resistor to ground, a linear divider with a known ratio, at the
   pre-check's amplitudes and then at every amplitude of the series;
3. ``precheck-open``, ``reference-open``: the LEDs removed, so channel 2
   reads the source through the resistor: the channels' relative gain,
   their harmonic floor, and the difference of their fundamentals;
4. ``precheck-led``, then the series (``sweep``, ``refine``, ``retry``) of
   F145 with the LEDs in place;
5. ``zero-after``: the instrument zero again.

**The pre-check** at the lowest amplitudes of each driven configuration:
the fundamental of the response over that of the source must equal the
configuration's linear ratio (1 with the LEDs not conducting or removed,
R_d / (R_d + R) for the divider) within ``PRECHECK_TOLERANCE``, every
capture must pass the quality gate, and the input ranges read back from
the device must be the plan's. A failed pre-check switches the output off,
is recorded, and ends the segment. What it sees: a missing resistor (the
response is near zero in every configuration), a wrong node, swapped
inputs and a shorted resistor (the divider's ratio becomes 1.1 and 1);
with the LEDs in place and not conducting, a shorted resistor and swapped
inputs give the ratio 1 and do not show: the divider, which comes first,
shows them, and the learner's confirmation of each configuration stays
required. **The residual risk:** a resistor shorted or bypassed only while
the bench is rewired to the LED configuration, after the divider, passes
the LED pre-check, and the series then drives up to its highest amplitude;
the ratio of the series cannot show it in time either (the declared LEDs
lower it by 3 % only near 1.8 V). The prompt of the LED configuration
(``WIRING``) asks the learner to check the resistor in place before they
confirm it.

**Every segment** passes the pre-check of a driven configuration before
any other step of it (``campaign.Campaign``): a resumed campaign repeats
it, with the ranges read back from the reopened device, before it drives
a reference or the series again.

**The step up** (Issue #633, step 2): the LED pair's limit is 2.3 V
(``bench.amplitude_limit_v``). An amplitude above ``STEP_UP_V`` (2.2 V)
is driven in a configuration only after a valid, unclipped capture of
that configuration at 2.2 V in the same segment; ``campaign.Campaign``
measures one first when the segment has none (a resumed segment too, after
its pre-check), and switches the output off and ends the segment when it
is invalid or clipped. Such a capture has the configuration's own stage
and is analysed like any other.

**The zero.** The instrument zero of each channel is the mean of the
``zero-before`` captures; it is subtracted from every driven capture,
never the mean of a driven capture: an unequal pair rectifies, and the
pair's voltage then has a physical DC component that the correction keeps
and the analysis reports.

**The analysis**, recomputed by the evaluator from ``raw.csv`` and the run
record (``analyse``), reports under separate headings:

- the precision: the fitted n, I_s, and the voltage at 1 mA with the
  standard errors of the fit;
- the systematic uncertainty: the shift of n and of the voltage at 1 mA
  under the series resistance's uncertainty, the zero's own standard error
  and its change during the series, the channels' relative gain from the
  open reference, and the range's resolution, each apart and in quadrature;
- the validity of the model: the residuals of the characteristic against
  the current, binned, against zero; each polarity fitted apart, and their
  agreement; the even harmonics against the noise; and F145's held-out
  check. A model check that fails gives the verdict "model not valid for
  these data", however precise the fit;
- the asymmetry: the two polarities' voltages at 1 mA, the even harmonics,
  and the DC component, reported, never a reason to reject a measurement.
"""

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.stats import chi2

from pbc.electromagnetism.measurement import fit_sine
from pbc.instruments import Capture, InputRanges, Instrument
from pbc.instruments.simulated import DIVIDER, LED, OPEN, ZERO
from pbc.products.physics_lab import nonlinear
from pbc.products.physics_lab.estimates import Estimate, agreement
from pbc.products.physics_lab.quality import Rails, Verdict, gate

PROTOCOL_VERSION = "f633-amplitude-response-2"

ZERO_BEFORE, ZERO_AFTER = "zero-before", "zero-after"
PRECHECK = {
    DIVIDER: "precheck-divider",
    OPEN: "precheck-open",
    LED: "precheck-led",
}
REFERENCE = {DIVIDER: "reference-divider", OPEN: "reference-open"}
SERIES_STAGES = ("sweep", "refine", "retry")
STAGES = (
    ZERO_BEFORE,
    *PRECHECK.values(),
    *REFERENCE.values(),
    *SERIES_STAGES,
    ZERO_AFTER,
)
WIRING = {
    ZERO: "the output off; scope 1+ and 2+ moved to the ground rail at the"
    " breadboard, 1- and 2- at ground",
    DIVIDER: "W1 -> the series resistor -> node A -> the reference resistor"
    " (1 kohm by default) -> ground, the LEDs removed; scope 1+ at W1,"
    " 2+ at node A, both minus at ground",
    OPEN: "W1 -> the series resistor -> node A, nothing from node A to ground"
    " (the LEDs removed); scope 1+ at W1, 2+ at node A, both minus at ground",
    LED: "W1 -> the series resistor -> the two LEDs in anti-parallel ->"
    " ground; scope 1+ at W1, 2+ across the LEDs, both minus at ground."
    " Check that the series resistor is in place and that no lead bypasses"
    " it: the pre-check cannot see a resistor shorted in this configuration,"
    " and the series goes up to its highest amplitude",
}
# The pre-check: the ratio of the fundamentals within this fraction of the
# configuration's linear ratio, and a range read back within this fraction
# of the plan's (the device's ranges differ by a factor of ten).
PRECHECK_TOLERANCE = 0.03
RANGE_TOLERANCE = 0.10
# The step up (Issue #633, step 2): a driven configuration is driven above
# this amplitude (V) only after a valid capture of it at this amplitude,
# with no channel clipped, in the same segment (``campaign.Campaign``); the
# stage that measures such a capture in each configuration.
STEP_UP_V = 2.2
MEASURING = {DIVIDER: "reference-divider", OPEN: "reference-open", LED: "sweep"}
# The analysis: the harmonics fitted together, the converter's bits for the
# range's resolution (the Analog Discovery 3's scope), the bins of the
# residuals, and the probability below which a model check fails.
ORDERS = (1, 2, 3, 4, 5, 6, 7)
EVEN = (2, 4, 6)
CONVERTER_BITS = 14
RESIDUAL_BINS = 8
RESIDUAL_MIN_CURRENT_A = 10e-6
MODEL_P_MIN = 0.001
MODEL_VALID = "model valid for these data"
MODEL_NOT_VALID = "model not valid for these data"


def configuration_of(stage: str) -> str:
    """The bench configuration of a step's ``stage``."""
    if stage in (ZERO_BEFORE, ZERO_AFTER):
        return ZERO
    for configuration, name in (*PRECHECK.items(), *REFERENCE.items()):
        if stage == name:
            return configuration
    if stage in SERIES_STAGES:
        return LED
    raise ValueError(f"unknown stage {stage!r} of {PROTOCOL_VERSION}")


def expected_ratio(
    configuration: str, plan: Any, resistance_ohm: float | None
) -> float:
    """The linear ratio of the response's fundamental to the source's in
    ``configuration``: R_d / (R_d + R) for the divider, 1 otherwise (with
    the LEDs below their conduction)."""
    if configuration == DIVIDER:
        r = plan.series_resistance_ohm if resistance_ohm is None else resistance_ohm
        rd = plan.reference_resistance_ohm
        return rd / (rd + r)
    return 1.0


# -- the sequence -------------------------------------------------------------------


def next_step(plan: Any, records: Sequence[Any], adaptive: bool = True) -> Any:
    """The next step of version 2 (the module's sequence), or None when it
    is done. ``adaptive`` False is the scripted route: the series without
    retries and refinements."""
    from pbc.products.physics_lab.campaign import (
        AMPLITUDE_RESPONSE,
        Step,
        next_amplitude_series,
    )

    mine = [r for r in records if r.step.protocol == AMPLITUDE_RESPONSE]

    def done(stage: str, setting: float | None = None) -> int:
        return sum(
            1
            for r in mine
            if r.step.stage == stage and (setting is None or r.step.setting == setting)
        )

    if done(ZERO_BEFORE) < plan.zero_captures:
        return Step(AMPLITUDE_RESPONSE, None, ZERO_BEFORE)
    for configuration in (DIVIDER, OPEN, LED):
        for amplitude in plan.precheck_amplitudes_v:
            if not done(PRECHECK[configuration], float(amplitude)):
                return Step(
                    AMPLITUDE_RESPONSE, float(amplitude), PRECHECK[configuration]
                )
        if configuration in REFERENCE:
            for amplitude in plan.amplitudes_v:
                if not done(REFERENCE[configuration], float(amplitude)):
                    return Step(
                        AMPLITUDE_RESPONSE, float(amplitude), REFERENCE[configuration]
                    )
    series = [r for r in mine if r.step.stage in SERIES_STAGES]
    step = next_amplitude_series(plan, series, adaptive)
    if step is not None:
        return step
    if done(ZERO_AFTER) < plan.zero_captures:
        return Step(AMPLITUDE_RESPONSE, None, ZERO_AFTER)
    return None


# -- one measurement ------------------------------------------------------------------


@dataclass(frozen=True)
class Measured:
    """One capture of version 2: the gate's verdict, what it gave, and
    whether it may be read."""

    capture: Capture
    verdict: Verdict
    numbers: dict[str, float]
    note: str

    @property
    def valid(self) -> bool:
        return self.verdict.valid


def _highest_hz(frequency_hz: float) -> float:
    return max(ORDERS) * frequency_hz


def zero_numbers(capture: Capture, verdict: Verdict) -> dict[str, float]:
    """The mean and the scatter (V) of each channel of a zero capture."""
    found = {}
    for name in ("source", "response"):
        v = np.asarray(capture.channels[name], dtype=float)[verdict.masks[name]]
        found[f"{name}_mean_v"] = float(np.mean(v)) if len(v) else math.nan
        found[f"{name}_scatter_v"] = (
            float(np.std(v, ddof=1)) if len(v) > 1 else math.nan
        )
    return found


def driven_numbers(
    capture: Capture, verdict: Verdict, frequency_hz: float
) -> dict[str, float]:
    """The source's fundamental, the gain at the fundamental, and the
    second to fourth harmonics of the response relative to its fundamental,
    read from the raw capture (the fitted constant takes any offset)."""
    t = np.asarray(capture.t, dtype=float)
    source = np.asarray(capture.channels["source"], dtype=float)
    response = np.asarray(capture.channels["response"], dtype=float)
    s1 = fit_sine(t, source, frequency_hz, verdict.masks["source"])
    v = nonlinear.fit_harmonics(
        t, response, frequency_hz, ORDERS, verdict.masks["response"]
    )
    v1 = v[1][0]
    return {
        "source_v": s1.amplitude,
        "gain": v1 / s1.amplitude,
        "gain_se": nonlinear._ratio_se(v1, v[1][1], s1.amplitude, s1.amplitude_error),
        "h2": v[2][0] / v1,
        "h3": v[3][0] / v1,
        "h4": v[4][0] / v1,
    }


def read_capture(
    capture: Capture, stage: str, amplitude_v: float, frequency_hz: float, rails: Rails
) -> Measured:
    """Gate ``capture`` of ``stage`` and read it."""
    if configuration_of(stage) == ZERO:
        verdict = gate(capture, 0.0, _highest_hz(frequency_hz), rails)
        numbers = zero_numbers(capture, verdict) if verdict.valid else {}
    else:
        verdict = gate(capture, amplitude_v, _highest_hz(frequency_hz), rails)
        numbers = (
            driven_numbers(capture, verdict, frequency_hz) if verdict.valid else {}
        )
    note = "read" if verdict.valid else "; ".join(verdict.reasons)
    return Measured(capture, verdict, numbers, note)


def measure(instrument: Instrument, step: Any, plan: Any, rails: Rails) -> Measured:
    """Measure ``step`` through the guarded instrument: a zero with the
    output off, any other stage with the sine of its amplitude."""
    settings = plan.nonlinear_settings
    f = settings.frequency_hz
    if configuration_of(step.stage) == ZERO:
        instrument.output_off()
        amplitude = 0.0
    else:
        amplitude = float(step.setting or 0.0)
        instrument.excite(amplitude, f)
    capture = instrument.acquire(settings.sample_rate_hz, settings.samples)
    return read_capture(capture, step.stage, amplitude, f, rails)


# -- the pre-check -------------------------------------------------------------------


@dataclass(frozen=True)
class Precheck:
    """The pre-check of one configuration: whether it ``passed``, why not,
    and what it compared."""

    configuration: str
    passed: bool
    note: str
    ratios: tuple[float, ...]
    expected: float
    ranges_read_back: dict[str, float] | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "configuration": self.configuration,
            "passed": self.passed,
            "note": self.note,
            "ratios": list(self.ratios),
            "expected": self.expected,
            "tolerance": PRECHECK_TOLERANCE,
            "ranges_read_back": self.ranges_read_back,
        }


def stepped_up(records: Sequence[Any], configuration: str) -> bool:
    """Whether ``records`` (one segment's) hold a valid capture of the
    driven ``configuration`` at ``STEP_UP_V`` with no channel clipped."""
    for r in records:
        if (
            r.step.setting == STEP_UP_V
            and r.step.stage not in (ZERO_BEFORE, ZERO_AFTER)
            and configuration_of(r.step.stage) == configuration
            and r.valid
            and not any("clipped" in f for f in r.gate.get("flags", {}).values())
        ):
            return True
    return False


def precheck_complete(plan: Any, records: Sequence[Any], step: Any) -> bool:
    """Whether ``step`` was the last capture of its configuration's
    pre-check."""
    if step.stage not in PRECHECK.values():
        return False
    made = sum(1 for r in records if r.step.stage == step.stage)
    return made >= len(plan.precheck_amplitudes_v)


def check_ratios(
    configuration: str,
    readings: Sequence[tuple[bool, str, float]],
    expected: float,
    ranges_read_back: InputRanges | None,
    ranges_planned: InputRanges,
) -> Precheck:
    """The pre-check's verdict from its ``readings`` (valid, the gate's
    note, the ratio of the fundamentals) and the ranges read back."""
    problems = []
    ratios = []
    for valid, note, ratio in readings:
        if not valid:
            problems.append(f"a capture failed the quality gate ({note})")
            continue
        ratios.append(ratio)
        if not abs(ratio / expected - 1.0) <= PRECHECK_TOLERANCE:
            problems.append(
                f"the response is {ratio:.4f} of the source, not {expected:.4f}"
                f" within {PRECHECK_TOLERANCE:.0%}: a missing or shorted resistor,"
                " a wrong node, or swapped inputs"
            )
    read = None
    if ranges_read_back is not None:
        read = ranges_read_back.to_dict()
        for channel in ("source", "response"):
            found, planned = (
                ranges_read_back.of(channel),
                ranges_planned.of(channel),
            )
            if not abs(found / planned - 1.0) <= RANGE_TOLERANCE:
                problems.append(
                    f"the {channel} channel is on the {found:g} V range, not the"
                    f" plan's {planned:g} V"
                )
    if not readings:
        problems.append("no capture")
    note = "; ".join(dict.fromkeys(problems)) or (
        f"the response is {expected:.4f} of the source within"
        f" {PRECHECK_TOLERANCE:.0%}"
        + ("" if read is None else "; the ranges read back are the plan's")
    )
    return Precheck(configuration, not problems, note, tuple(ratios), expected, read)


def precheck(
    plan: Any,
    records: Sequence[Any],
    configuration: str,
    ranges_read_back: InputRanges | None,
    resistance_ohm: float | None,
) -> Precheck:
    """The pre-check of ``configuration`` from its records."""
    stage = PRECHECK[configuration]
    readings = [
        (r.valid, r.note, float(r.numbers.get("gain", math.nan)))
        for r in records
        if r.step.stage == stage
    ]
    return check_ratios(
        configuration,
        readings,
        expected_ratio(configuration, plan, resistance_ohm),
        ranges_read_back,
        plan.input_ranges,
    )


# -- the analysis ---------------------------------------------------------------------


@dataclass(frozen=True)
class Zero:
    """The instrument zero of each channel (V) from the zero captures:
    the mean with its standard error, and the scatter of the samples."""

    source: Estimate
    response: Estimate
    source_scatter_v: float
    response_scatter_v: float
    captures: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source.to_dict(),
            "response": self.response.to_dict(),
            "source_scatter_v": self.source_scatter_v,
            "response_scatter_v": self.response_scatter_v,
            "captures": self.captures,
        }


def estimate_zero(captures: Sequence[tuple[Capture, Verdict]]) -> Zero | None:
    """The instrument zero from the valid zero ``captures``: each channel's
    mean over every sample, its standard error the larger of the samples'
    and the captures' scatter over their counts."""
    valid = [(c, v) for c, v in captures if v.valid]
    if not valid:
        return None
    found: dict[str, tuple[Estimate, float]] = {}
    for name in ("source", "response"):
        samples = [
            np.asarray(c.channels[name], dtype=float)[v.masks[name]] for c, v in valid
        ]
        every = np.concatenate(samples)
        scatter = float(np.std(every, ddof=1))
        se = scatter / math.sqrt(len(every))
        if len(samples) > 1:
            means = [float(np.mean(s)) for s in samples]
            se = max(se, float(np.std(means, ddof=1)) / math.sqrt(len(means)))
        found[name] = (Estimate(float(np.mean(every)), se), scatter)
    return Zero(
        found["source"][0],
        found["response"][0],
        found["source"][1],
        found["response"][1],
        len(valid),
    )


def corrected(capture: Capture, zero: Zero | None) -> Capture:
    """``capture`` with the instrument zero of each channel subtracted (the
    zero captures' mean, never the capture's own)."""
    if zero is None:
        return capture
    return Capture(
        capture.sample_rate_hz,
        capture.t,
        {
            "source": np.asarray(capture.channels["source"], float) - zero.source.value,
            "response": np.asarray(capture.channels["response"], float)
            - zero.response.value,
        },
        capture.units,
    )


def _series_measurement(
    capture: Capture, amplitude_v: float, verdict: Verdict, frequency_hz: float
) -> nonlinear.AmplitudeMeasurement:
    """A measurement of the series in F145's form, read from the corrected
    ``capture``, gated on the raw one (``verdict``)."""
    if not verdict.valid:
        return nonlinear.AmplitudeMeasurement(
            amplitude_v, capture, verdict, None, "; ".join(verdict.reasons)
        )
    t = np.asarray(capture.t, dtype=float)
    s1 = fit_sine(
        t, np.asarray(capture.channels["source"], float), frequency_hz,
        verdict.masks["source"],
    )  # fmt: skip
    v = nonlinear.fit_harmonics(
        t,
        np.asarray(capture.channels["response"], dtype=float),
        frequency_hz,
        ORDERS,
        verdict.masks["response"],
    )
    (v1, v1_se), (v3, v3_se) = v[1], v[3]
    point = nonlinear.AmplitudePoint(
        amplitude_v=amplitude_v,
        source_v=s1.amplitude,
        gain=v1 / s1.amplitude,
        gain_se=nonlinear._ratio_se(v1, v1_se, s1.amplitude, s1.amplitude_error),
        h3=v3 / v1,
        h3_se=nonlinear._ratio_se(v3, v3_se, v1, v1_se),
    )
    return nonlinear.AmplitudeMeasurement(amplitude_v, capture, verdict, point, "read")


def signed_samples(
    measurements: Sequence[nonlinear.AmplitudeMeasurement],
    resistance_ohm: float,
    gain: float = 1.0,
    shift_v: tuple[float, float] = (0.0, 0.0),
) -> tuple[np.ndarray, np.ndarray]:
    """The current (A) and the pair's voltage (V) of every valid sample,
    not folded; ``gain`` divides the response (the channels' relative
    gain) and ``shift_v`` is subtracted from (source, response), for the
    systematic shifts."""
    currents, voltages = [], []
    for m in measurements:
        if not m.valid:
            continue
        keep = m.verdict.masks["source"] & m.verdict.masks["response"]
        vs = np.asarray(m.capture.channels["source"], float)[keep] - shift_v[0]
        v = (
            np.asarray(m.capture.channels["response"], float)[keep] - shift_v[1]
        ) / gain
        currents.append((vs - v) / resistance_ohm)
        voltages.append(v)
    if not currents:
        return np.array([]), np.array([])
    return np.concatenate(currents), np.concatenate(voltages)


def _folded(i: np.ndarray, v: np.ndarray) -> nonlinear.Characteristic | None:
    sign = np.sign(i)
    return nonlinear.fit_points(i * sign, v * sign)


def _characteristic_dict(c: nonlinear.Characteristic | None) -> dict[str, Any] | None:
    return None if c is None else c.to_dict()


def _shift(
    base: nonlinear.Characteristic, other: nonlinear.Characteristic | None
) -> dict[str, float]:
    if other is None:
        return {"n": math.nan, "v_ref_v": math.nan}
    return {
        "n": other.n.value - base.n.value,
        "v_ref_v": other.v_ref.value - base.v_ref.value,
    }


def systematics(
    series: Sequence[nonlinear.AmplitudeMeasurement],
    base: nonlinear.Characteristic,
    resistance_ohm: float,
    resistance_se_ohm: float,
    zero_change: tuple[float, float],
    relative_gain: float,
    resolution_v: float,
    zero_se: tuple[float, float] = (0.0, 0.0),
) -> dict[str, Any]:
    """The shift of n and of the voltage at 1 mA under each systematic term:
    the series resistance raised by its uncertainty, the zero moved by its
    own standard error (``zero_se``, of the zero subtracted) and by its
    change during the series, the response divided by the channels'
    relative gain, the response moved by half a step of the range; and
    their sum in quadrature."""
    terms = []

    def term(name: str, size: str, i_v: tuple[np.ndarray, np.ndarray]) -> None:
        shift = _shift(base, _folded(*i_v))
        terms.append({"term": name, "size": size, **shift})

    term(
        "series resistance",
        f"{resistance_se_ohm:g} ohm",
        signed_samples(series, resistance_ohm + resistance_se_ohm),
    )
    term(
        "instrument zero, its standard error",
        f"{zero_se[0] * 1e3:.3g} mV, {zero_se[1] * 1e3:.3g} mV",
        signed_samples(series, resistance_ohm, shift_v=zero_se),
    )
    term(
        "instrument zero, its change during the series",
        f"{zero_change[0] * 1e3:.3g} mV, {zero_change[1] * 1e3:.3g} mV",
        signed_samples(series, resistance_ohm, shift_v=zero_change),
    )
    term(
        "relative gain of the channels (open reference)",
        f"{relative_gain:.5f}",
        signed_samples(series, resistance_ohm, gain=relative_gain),
    )
    term(
        "resolution of the range (half a step)",
        f"{resolution_v * 1e3:.3g} mV",
        signed_samples(series, resistance_ohm, shift_v=(0.0, resolution_v / 2)),
    )
    total = {
        key: math.sqrt(sum(t[key] ** 2 for t in terms if math.isfinite(t[key])))
        for key in ("n", "v_ref_v")
    }
    return {"terms": terms, "total": total}


def residual_check(
    series: Sequence[nonlinear.AmplitudeMeasurement],
    characteristic: nonlinear.Characteristic,
    resistance_ohm: float,
    frequency_hz: float,
) -> dict[str, Any]:
    """The residuals of the characteristic against the current: at every
    valid sample of the series, the measured pair's voltage less the one
    the fitted LEDs give for the source (its harmonics fitted, so that the
    prediction carries no noise of the response); the samples whose
    predicted current is at least ``MIN_CURRENT_A`` in ``RESIDUAL_BINS``
    bins of equal count over that current, each bin's mean against zero
    within its standard error, by chi-squared; ``passed`` when its
    probability is at least ``MODEL_P_MIN``. Binned by the prediction, not
    by the measured current, which carries the response's noise."""
    pair = characteristic.pair(resistance_ohm)
    currents, residuals = [], []
    for m in series:
        if not m.valid:
            continue
        keep = m.verdict.masks["source"] & m.verdict.masks["response"]
        t = np.asarray(m.capture.t, dtype=float)
        source = np.asarray(m.capture.channels["source"], dtype=float)
        response = np.asarray(m.capture.channels["response"], dtype=float)
        smooth = _harmonic_curve(t, source, frequency_hz, m.verdict.masks["source"])
        predicted = pair.pair_voltage(smooth)
        current = np.abs(smooth - predicted) / resistance_ohm
        currents.append(current[keep])
        residuals.append((response - predicted)[keep])
    i = np.concatenate(currents) if currents else np.array([])
    residual = np.concatenate(residuals) if residuals else np.array([])
    above = i >= RESIDUAL_MIN_CURRENT_A
    i, residual = i[above], residual[above]
    order = np.argsort(i)
    rows, statistic = [], 0.0
    for b in np.array_split(order, RESIDUAL_BINS) if len(order) else []:
        if len(b) < 2:
            continue
        mean = float(np.mean(residual[b]))
        se = float(np.std(residual[b], ddof=1)) / math.sqrt(len(b))
        statistic += (mean / se) ** 2 if se > 0 else 0.0
        rows.append(
            {
                "current_a": float(np.median(i[b])),
                "mean_residual_v": mean,
                "se_v": se,
            }
        )
    dof = max(len(rows) - 2, 1)
    p = float(chi2.sf(statistic, dof)) if rows else math.nan
    return {
        "bins": rows,
        "chi2": statistic,
        "dof": dof,
        "p": p,
        "largest_mean_residual_v": max(
            (abs(r["mean_residual_v"]) for r in rows), default=0.0
        ),
        "passed": bool(rows) and p >= MODEL_P_MIN,
    }


def _harmonic_curve(
    t: np.ndarray, v: np.ndarray, frequency_hz: float, valid: np.ndarray
) -> np.ndarray:
    """The samples ``v`` at ``t`` as their constant and harmonics
    ``ORDERS`` of ``frequency_hz``, fitted by least squares: the source
    without its noise."""
    keep = np.asarray(valid) & np.isfinite(v)
    columns = [np.ones(len(t))]
    for n in ORDERS:
        omega = 2.0 * math.pi * n * frequency_hz
        columns += [np.cos(omega * t), np.sin(omega * t)]
    design = np.column_stack(columns)
    coefficients, *_ = np.linalg.lstsq(design[keep], v[keep], rcond=None)
    return design @ coefficients


def even_harmonics(
    series: Sequence[nonlinear.AmplitudeMeasurement], frequency_hz: float
) -> dict[str, Any]:
    """The even harmonics of the pair's voltage at every valid amplitude,
    relative to the fundamental, and their sum of squares over their
    standard errors against the noise (chi-squared with two degrees of
    freedom per harmonic); ``passed`` when its probability is at least
    ``MODEL_P_MIN``."""
    rows, statistic, dof = [], 0.0, 0
    for m in series:
        if not m.valid:
            continue
        t = np.asarray(m.capture.t, dtype=float)
        v = nonlinear.fit_harmonics(
            t,
            np.asarray(m.capture.channels["response"], dtype=float),
            frequency_hz,
            ORDERS,
            m.verdict.masks["response"],
        )
        row = {"amplitude_v": m.amplitude_v}
        for n in EVEN:
            amplitude, se = v[n]
            row[f"h{n}"] = amplitude / v[1][0]
            if se > 0:
                statistic += (amplitude / se) ** 2
                dof += 2
        rows.append(row)
    p = float(chi2.sf(statistic, dof)) if dof else math.nan
    return {
        "amplitudes": rows,
        "chi2": statistic,
        "dof": dof,
        "p": p,
        "passed": bool(dof) and p >= MODEL_P_MIN,
    }


def physical_dc(
    series: Sequence[nonlinear.AmplitudeMeasurement],
) -> list[dict[str, float]]:
    """The DC component (V) of the pair's voltage at every valid amplitude
    after the instrument zero is removed: the constant of the harmonic fit
    over whole periods (an unequal pair rectifies)."""
    rows = []
    for m in series:
        if not m.valid:
            continue
        v = np.asarray(m.capture.channels["response"], dtype=float)
        mask = m.verdict.masks["response"]
        whole = len(v) - 1  # the capture spans whole periods and one sample
        rows.append(
            {
                "amplitude_v": m.amplitude_v,
                "dc_v": float(np.mean(v[:whole][mask[:whole]])),
            }
        )
    return rows


def reference_divider(
    captures: Sequence[tuple[Capture, Verdict, float]],
    frequency_hz: float,
    resistance_ohm: float,
    reference_ohm: float,
) -> dict[str, Any]:
    """Reference (b), the divider: the ratio of the fundamentals at every
    amplitude against R_d / (R_d + R); the resistor to ground read from the
    current (v_s - v) / R against v, against R_d; and the harmonics against
    the noise (no nonlinearity where there is none)."""
    expected = reference_ohm / (reference_ohm + resistance_ohm)
    rows, i_all, v_all = [], [], []
    statistic, dof = 0.0, 0
    for capture, verdict, amplitude in captures:
        if not verdict.valid:
            continue
        n = driven_numbers(capture, verdict, frequency_hz)
        rows.append(
            {
                "amplitude_v": amplitude,
                "ratio": n["gain"],
                "ratio_se": n["gain_se"],
                "deviation": n["gain"] / expected - 1.0,
                "h2": n["h2"],
                "h3": n["h3"],
            }
        )
        t = np.asarray(capture.t, dtype=float)
        harmonics = nonlinear.fit_harmonics(
            t,
            np.asarray(capture.channels["response"], dtype=float),
            frequency_hz,
            ORDERS,
            verdict.masks["response"],
        )
        for order in ORDERS[1:]:
            amplitude_h, se = harmonics[order]
            if se > 0:
                statistic += (amplitude_h / se) ** 2
                dof += 2
        keep = verdict.masks["source"] & verdict.masks["response"]
        vs = np.asarray(capture.channels["source"], float)[keep]
        v = np.asarray(capture.channels["response"], float)[keep]
        i_all.append((vs - v) / resistance_ohm)
        v_all.append(v)
    result: dict[str, Any] = {
        "expected_ratio": expected,
        "amplitudes": rows,
    }
    if i_all:
        i, v = np.concatenate(i_all), np.concatenate(v_all)
        rd = float(v @ i / (i @ i))
        residual = v - rd * i
        se = float(np.sqrt(residual @ residual / (len(i) - 1) / (i @ i)))
        result["reference_ohm"] = {
            "value": rd,
            "se": se,
            "expected": reference_ohm,
            "deviation": rd / reference_ohm - 1.0,
        }
    p = float(chi2.sf(statistic, dof)) if dof else math.nan
    result["nonlinearity"] = {
        "chi2": statistic,
        "dof": dof,
        "p": p,
        "found": bool(dof) and p < MODEL_P_MIN,
    }
    return result


def reference_open(
    captures: Sequence[tuple[Capture, Verdict, float]], frequency_hz: float
) -> dict[str, Any]:
    """Reference (a), the LEDs removed: at every amplitude the channels'
    relative gain (expected 1), the difference of their fundamentals
    (expected 0 V), and the harmonic floor of each channel (expected 0)."""
    rows = []
    for capture, verdict, amplitude in captures:
        if not verdict.valid:
            continue
        t = np.asarray(capture.t, dtype=float)
        floors = {}
        for name in ("source", "response"):
            h = nonlinear.fit_harmonics(
                t,
                np.asarray(capture.channels[name], dtype=float),
                frequency_hz,
                ORDERS,
                verdict.masks[name],
            )
            floors[name] = h
        s1, r1 = floors["source"][1][0], floors["response"][1][0]
        rows.append(
            {
                "amplitude_v": amplitude,
                "relative_gain": r1 / s1,
                "relative_gain_se": nonlinear._ratio_se(
                    r1, floors["response"][1][1], s1, floors["source"][1][1]
                ),
                "fundamental_difference_v": r1 - s1,
                **{
                    f"{name}_h{n}": floors[name][n][0] / floors[name][1][0]
                    for name in ("source", "response")
                    for n in (2, 3)
                },
            }
        )
    result: dict[str, Any] = {"expected_relative_gain": 1.0, "amplitudes": rows}
    if rows:
        # The harmonic floor of each channel: the largest second or third
        # harmonic relative to the fundamental over the amplitudes; a
        # linear configuration expects 0, so the floor is its deviation.
        result["harmonic_floor"] = {
            "expected": 0.0,
            **{
                name: max(abs(r[f"{name}_h{n}"]) for r in rows for n in (2, 3))
                for name in ("source", "response")
            },
        }
        gains = np.array([r["relative_gain"] for r in rows])
        se = (
            float(np.std(gains, ddof=1)) / math.sqrt(len(gains))
            if len(gains) > 1
            else rows[0]["relative_gain_se"]
        )
        result["relative_gain"] = {
            "value": float(np.mean(gains)),
            "se": se,
            "deviation": float(np.mean(gains)) - 1.0,
        }
        result["fundamental_difference_v"] = float(
            np.mean([r["fundamental_difference_v"] for r in rows])
        )
    return result


def resistance_of(
    bench: Mapping[str, Any] | None, declared_ohm: float
) -> tuple[float, float, str]:
    """The series resistance (ohm), its uncertainty (ohm), and where it
    comes from: the learner's measurement out of circuit, the leads' zero
    subtracted, with the meter's stated accuracy; otherwise the declared
    value with no uncertainty."""
    bench = bench or {}
    measured = bench.get("resistance_measured_ohm")
    if isinstance(measured, int | float):
        leads = bench.get("resistance_leads_ohm")
        leads = float(leads) if isinstance(leads, int | float) else 0.0
        accuracy = bench.get("resistance_meter_accuracy_ohm")
        accuracy = float(accuracy) if isinstance(accuracy, int | float) else 0.0
        return float(measured) - leads, accuracy, "measured out of circuit"
    return declared_ohm, 0.0, "declared, not measured"


def analyse(
    acquisitions: Sequence[Mapping[str, Any]],
    plan: Any,
    rails: Rails,
    bench: Mapping[str, Any] | None = None,
    reference_pair: Any = None,
    ranges_read_back: InputRanges | None = None,
) -> dict[str, Any]:
    """The evaluator's analysis of version 2, recomputed from the
    acquisitions of ``raw.csv`` (each with its stage, amplitude, and
    capture), the plan, and the bench conditions and the input ranges read
    back of the run record (``ranges_read_back``: the pre-check's verdict
    is the live one's, ranges included). With ``reference_pair`` (the
    simulated bench's LEDs) it adds the simulator's check of F145 as
    ``simulator_check``."""
    from pbc.products.physics_lab.campaign import AMPLITUDE_RESPONSE

    f = plan.amplitude_frequency_hz
    resistance, resistance_se, source = resistance_of(bench, plan.series_resistance_ohm)
    by_stage: dict[str, list[tuple[Capture, Verdict, float]]] = {}
    for a in acquisitions:
        if a["protocol"] != AMPLITUDE_RESPONSE:
            continue
        stage = a["stage"]
        zero_stage = configuration_of(stage) == ZERO
        amplitude = 0.0 if zero_stage else float(a["amplitude_v"])
        verdict = gate(a["capture"], amplitude, _highest_hz(f), rails)
        by_stage.setdefault(stage, []).append((a["capture"], verdict, amplitude))
    before = estimate_zero([(c, v) for c, v, _ in by_stage.get(ZERO_BEFORE, [])])
    after = estimate_zero([(c, v) for c, v, _ in by_stage.get(ZERO_AFTER, [])])

    def fixed(stage: str) -> list[tuple[Capture, Verdict, float]]:
        return [(corrected(c, before), v, a) for c, v, a in by_stage.get(stage, [])]

    result: dict[str, Any] = {"protocol_version": PROTOCOL_VERSION}
    result["series_resistance"] = {
        "value_ohm": resistance,
        "se_ohm": resistance_se,
        "source": source,
    }
    change = (0.0, 0.0)
    if before is not None and after is not None:
        change = (
            after.source.value - before.source.value,
            after.response.value - before.response.value,
        )
    result["zero"] = {
        "before": None if before is None else before.to_dict(),
        "after": None if after is None else after.to_dict(),
        "change_v": {"source": change[0], "response": change[1]},
    }
    prechecks = {}
    for configuration, stage in PRECHECK.items():
        readings = []
        for capture, verdict, _ in fixed(stage):
            ratio = (
                driven_numbers(capture, verdict, f)["gain"]
                if verdict.valid
                else math.nan
            )
            readings.append((verdict.valid, "; ".join(verdict.reasons), ratio))
        if readings:
            prechecks[configuration] = check_ratios(
                configuration,
                readings,
                expected_ratio(configuration, plan, resistance),
                ranges_read_back,
                plan.input_ranges,
            ).to_dict()
    result["precheck"] = prechecks
    divider = reference_divider(
        fixed(REFERENCE[DIVIDER]), f, resistance, plan.reference_resistance_ohm
    )
    opened = reference_open(fixed(REFERENCE[OPEN]), f)
    result["references"] = {DIVIDER: divider, OPEN: opened}

    series = [
        _series_measurement(c, a, v, f)
        for stage in SERIES_STAGES
        for c, v, a in fixed(stage)
    ]
    series.sort(key=lambda m: m.amplitude_v)
    valid = [m for m in series if m.valid]
    result["valid"] = len(valid)
    result["invalid"] = len(series) - len(valid)
    result["points"] = [m.point.to_dict() for m in valid if m.point is not None]
    i, v = signed_samples(valid, resistance)
    base = _folded(i, v)
    result["characteristic"] = _characteristic_dict(base)
    held = nonlinear.held_out_check(valid, resistance)
    result["held_out"] = (
        None
        if held is None
        else {
            "fitted_on_v": held.fitted_on,
            "agree": held.agree,
            "agreements": [
                {"amplitude_v": a, **g.to_dict()} for a, g in held.agreements
            ],
        }
    )
    if base is None:
        result["precision"] = None
        result["systematics"] = None
        result["validity"] = {
            "valid": False,
            "verdict": MODEL_NOT_VALID,
            "reasons": ["no characteristic could be fitted"],
        }
        result["asymmetry"] = None
        return result
    if reference_pair is not None:
        check = nonlinear.check_against_model(base, reference_pair)
        result["simulator_check"] = {
            "correct": check.correct,
            "note": check.note,
            **check.metrics,
        }
    result["precision"] = {
        "n": base.n.to_dict(),
        "log_is": base.log_is.to_dict(),
        "v_ref_v": base.v_ref.to_dict(),
        "reference_current_a": nonlinear.REFERENCE_CURRENT_A,
        "samples": base.samples,
    }
    gain = opened.get("relative_gain", {}).get("value", 1.0)
    resolution = plan.input_ranges.response_v / 2**CONVERTER_BITS
    zero_se = (0.0, 0.0) if before is None else (before.source.se, before.response.se)
    result["systematics"] = systematics(
        valid, base, resistance, resistance_se, change, gain, resolution, zero_se
    )
    positive = nonlinear.fit_points(i[i > 0], v[i > 0])
    negative = nonlinear.fit_points(-i[i < 0], -v[i < 0])
    polarities: dict[str, Any] = {
        "positive": _characteristic_dict(positive),
        "negative": _characteristic_dict(negative),
    }
    if positive is not None and negative is not None:
        v_ref = agreement(
            "v_ref", "positive", positive.v_ref, "negative", negative.v_ref
        )
        ideality = agreement("n", "positive", positive.n, "negative", negative.n)
        polarities["v_ref_agreement"] = v_ref.to_dict()
        polarities["n_agreement"] = ideality.to_dict()
        # The voltage at 1 mA of each polarity: one comparison, at the
        # coverage of every agreement of the lab; n is reported beside it.
        polarities["passed"] = v_ref.agree
    else:
        polarities["passed"] = False
    residuals = residual_check(valid, base, resistance, f)
    evens = even_harmonics(valid, f)
    checks = {
        "residuals": residuals["passed"],
        "polarities": polarities["passed"],
        "even_harmonics": evens["passed"],
        "held_out": held is not None and held.agree,
    }
    reasons = [name for name, passed in checks.items() if not passed]
    result["validity"] = {
        "residuals": residuals,
        "polarities": polarities,
        "even_harmonics": evens,
        "checks": checks,
        "valid": not reasons,
        "verdict": MODEL_VALID if not reasons else MODEL_NOT_VALID,
        "reasons": [f"the {name.replace('_', ' ')} check failed" for name in reasons],
    }
    dc = physical_dc(valid)
    result["asymmetry"] = {
        "v_ref_difference_v": None
        if "v_ref_agreement" not in polarities
        else polarities["v_ref_agreement"]["difference"],
        "v_ref_difference_se_v": None
        if "v_ref_agreement" not in polarities
        else polarities["v_ref_agreement"]["combined_se"],
        "asymmetric": "v_ref_agreement" in polarities
        and not polarities["v_ref_agreement"]["agree"],
        "even_harmonics": evens["amplitudes"],
        "dc": dc,
    }
    return result
