"""The lab's guarded instrument for a campaign (F145): the envelope of the
execution mode with both waveforms of the contract, the declared circuit,
and the interlock of the learner's confirmation of that circuit.

The circuit is declared by the plan (``campaign.SERIES_RLC``,
``campaign.LED_PAIR``, or ``campaign.SERIES_SPEAKER``) and confirmed by
the learner, never changed by the product: a topology change is a new
plan and a new confirmation. The current bound of the live envelope uses
the declared series resistance at its lower tolerance; it is model-based
and holds for the declared circuit as wired (F140), for the sine and for
the square wave (a step of height A drives at most A / R through either
circuit).
"""

import dataclasses
from collections.abc import Callable
from typing import Any

from pbc.instruments import (
    DEFAULT_RANGES,
    LIVE,
    RECORDED,
    SIMULATED,
    SINE,
    SQUARE,
    Driver,
    Envelope,
    InputRanges,
    Instrument,
    Interlock,
    Limit,
)
from pbc.instruments.recorded import RecordedBench, RecordedSample
from pbc.instruments.simulated import (
    LED_BENCH_PAIR,
    RANGE_5V_NOISE_V,
    SimulatedLEDBench,
    SimulatedRLCBench,
    SimulatedSpeakerBench,
)
from pbc.products.physics_lab.campaign import (
    LED_PAIR,
    SERIES_RLC,
    SERIES_SPEAKER,
    CampaignPlan,
)
from pbc.products.physics_lab.protocol import (
    BENCH_LOW_HZ,
    LIVE_CURRENT_LIMIT_A,
    LIVE_LOW_HZ,
    SPEAKER_LIVE_LOW_HZ,
    bench_envelope,
    live_envelope,
)
from pbc.products.physics_lab.quality import Rails, rails_for

RESISTANCE_TOLERANCE = 0.01  # of the declared series resistor
# The amplitude limit of the declared LED pair under version 2 of the
# amplitude response (Issue #633, step 2): 2.3 V with the declared series
# resistance at least 99 ohm at its lower tolerance (100 ohm declared),
# 23.2 mA under the current bound, which stays. Every other circuit, and
# the LED pair under version 1 or with less in series, keeps the
# envelope's 2.0 V.
LED_PAIR_LIMIT_V = 2.3
LED_PAIR_LIMIT_MIN_OHM = 99.0


def wiring(plan: CampaignPlan) -> str:
    """The circuit the learner confirms, in words."""
    r = plan.series_resistance_ohm
    if plan.circuit == SERIES_RLC:
        return (
            f"W1 -> {r:g} ohm -> the coil -> node A -> the capacitor -> ground;"
            " scope 1+ at W1, 2+ at node A, both minus at ground"
        )
    if plan.circuit == SERIES_SPEAKER:
        return (
            f"W1 -> {r:g} ohm -> node A -> the speaker -> ground;"
            " scope 1+ at W1, 2+ at node A, both minus at ground"
        )
    return (
        f"W1 -> {r:g} ohm -> two LEDs of one colour in anti-parallel -> ground;"
        " scope 1+ at W1, 2+ across the LEDs, both minus at ground"
    )


def confirmation(plan: CampaignPlan, live: bool) -> str:
    """What the learner confirms before the output may go on."""
    text = f"confirm that the declared circuit is connected: {wiring(plan)}."
    if live:
        lowest = plan.series_resistance_ohm * (1.0 - RESISTANCE_TOLERANCE)
        text += (
            f" The {LIVE_CURRENT_LIMIT_A * 1e3:g} mA current bound assumes at least"
            f" {lowest:g} ohm in series; it is computed from the declared circuit,"
            " not measured, and does not hold under other wiring."
        )
    if plan.circuit == SERIES_SPEAKER:
        text += (
            " The impedance response then asks, with the output off, for each"
            " bench configuration in turn (the reference resistor in the"
            " speaker's place, then the speaker) and goes on only when you"
            " confirm it."
        )
    if plan.amplitude_protocol == 2:
        text += (
            " Version 2 of the amplitude response then asks, with the output"
            " off, for each bench configuration in turn (the inputs at ground,"
            " the divider, the LEDs removed, the LEDs) and goes on only when"
            " you confirm it."
        )
    return text + " The product never rewires a circuit."


def lab_envelope(
    plan: CampaignPlan, live: bool, interlocks: tuple[Interlock, ...] = ()
) -> Envelope:
    """The envelope of the bench (simulated) or of the live bench, with the
    sine and the square wave permitted. The declared speaker circuit alone
    has a lower frequency limit of its own (``SPEAKER_LIVE_LOW_HZ``, Issue
    #691); every other circuit keeps the envelope's."""
    speaker = plan.circuit == SERIES_SPEAKER
    if live:
        lowest = plan.series_resistance_ohm * (1.0 - RESISTANCE_TOLERANCE)
        low_hz = SPEAKER_LIVE_LOW_HZ if speaker else LIVE_LOW_HZ
        envelope = live_envelope(lowest, interlocks, low_hz=low_hz)
    else:
        low_hz = SPEAKER_LIVE_LOW_HZ if speaker else BENCH_LOW_HZ
        envelope = bench_envelope(interlocks, low_hz=low_hz)
    return dataclasses.replace(
        envelope,
        waveforms=(SINE, SQUARE),
        amplitude=_amplitude_limit(envelope.amplitude, plan),
    )


def amplitude_limit_v(plan: CampaignPlan) -> float | None:
    """The amplitude limit (V) of the declared circuit where it is its own:
    ``LED_PAIR_LIMIT_V`` for the LED pair under version 2 of the amplitude
    response with at least ``LED_PAIR_LIMIT_MIN_OHM`` in series at the lower
    tolerance of the declared resistor; None, the envelope's limit, for
    every other plan. The rule is the same in every mode, so a simulation
    shows what the live run does."""
    lowest = plan.series_resistance_ohm * (1.0 - RESISTANCE_TOLERANCE)
    if (
        plan.circuit == LED_PAIR
        and plan.amplitude_protocol == 2
        and round(lowest, 9) >= LED_PAIR_LIMIT_MIN_OHM
    ):
        return LED_PAIR_LIMIT_V
    return None


def _amplitude_limit(limit: Limit, plan: CampaignPlan) -> Limit:
    high = amplitude_limit_v(plan)
    return limit if high is None else dataclasses.replace(limit, high=high)


def simulated_driver(plan: CampaignPlan, seed: int) -> Driver:
    """The simulated bench of the declared topology; for version 2 of the
    amplitude response, one that the simulated learner rewires, with the
    plan's ranges and divider (Issue #633)."""
    if plan.circuit == SERIES_SPEAKER:
        return SimulatedSpeakerBench(
            series_ohm=plan.series_resistance_ohm,
            reference_ohm=plan.speaker_reference_ohm,
            seed=seed,
            ranges=plan.input_ranges,
        )
    if plan.circuit == LED_PAIR and plan.amplitude_protocol == 2:
        return SimulatedLEDBench(
            pair=LED_BENCH_PAIR,
            seed=seed,
            noise_v=RANGE_5V_NOISE_V,
            reference_ohm=plan.reference_resistance_ohm,
            ranges=plan.input_ranges,
        )
    if plan.circuit == LED_PAIR:
        return SimulatedLEDBench(pair=LED_BENCH_PAIR, seed=seed)
    return SimulatedRLCBench(circuit=plan.declared_circuit, seed=seed)


def make_instrument(
    plan: CampaignPlan,
    mode: str = SIMULATED,
    *,
    seed: int = 0,
    confirmed: bool = False,
    driver: Driver | None = None,
    sample: RecordedSample | None = None,
    recorded_live: bool = False,
    wrap_driver: Callable[[Driver], Driver] | None = None,
    ranges: InputRanges | None = None,
) -> tuple[Instrument, Rails]:
    """The guarded instrument of ``mode`` and the rails of its channels.

    Simulated: the bench of the declared topology with ``seed``. Recorded:
    ``sample`` replayed in order (a campaign repeats settings), under the
    live envelope when it was measured live (``recorded_live``). Live: the
    opened ``driver`` (the caller closes it). The interlock
    ``circuit-confirmed`` is the learner's ``confirmed``; a recorded sample
    drives nothing, so it has none.

    ``wrap_driver`` (simulated mode only) is the hook for changing the bench
    below the guard: it receives the simulated driver and returns the driver
    the instrument is built on, for example a lossy link around it, a call
    log, or a bench holding another circuit. It is applied before the
    ``Instrument`` is built, so the envelope check, the interlock, the
    watchdog, and the stop stay in the instrument above whatever it
    returns; nothing reaches the instrument's driver after it is built. The
    returned driver must keep the simulated mode, so the run record's label
    stays true. A recorded sample is a replay and a live driver is the
    caller's own, so neither is wrapped.

    The rails of a live run are those of the declared circuit's input
    ranges (``plan.input_ranges``, Issue #633), with which the caller opens
    the live adapter; a replay of a live export takes the ``ranges`` its
    run record names, and the default ranges when it names none (the
    exports made before Issue #633)."""
    if wrap_driver is not None and mode != SIMULATED:
        raise ValueError("only the simulated driver is wrapped (wrap_driver)")
    flag = {"confirmed": confirmed}
    interlock = Interlock(
        "circuit-confirmed", confirmation(plan, mode == LIVE), lambda: flag["confirmed"]
    )
    if mode == SIMULATED:
        built: Any = simulated_driver(plan, seed)
        envelope = lab_envelope(plan, False, (interlock,))
        rails = rails_for(SIMULATED)
    elif mode == RECORDED:
        if sample is None:
            raise ValueError("the recorded mode needs a sample")
        built = RecordedBench(sample, sequential=True)
        envelope = lab_envelope(plan, recorded_live)
        rails = rails_for(
            LIVE if recorded_live else SIMULATED, ranges or DEFAULT_RANGES
        )
    elif mode == LIVE:
        if driver is None or driver.mode != LIVE:
            raise ValueError("the live mode needs an opened live driver")
        built = driver
        envelope = lab_envelope(plan, True, (interlock,))
        rails = rails_for(LIVE, plan.input_ranges)
    else:
        raise ValueError(f"unknown execution mode {mode!r}")
    if wrap_driver is not None:
        built = wrap_driver(built)
        if getattr(built, "mode", None) != SIMULATED:
            raise ValueError("the wrapped driver must keep the simulated mode")
    return Instrument(built, envelope), rails
