"""Version 2 of the LED pair's amplitude response (Issue #633): step 1, the
input ranges by declared circuit, the instrument zero, the two linear
references, the pre-check, the check of the series resistor and the wait
after the plug-in, the analysis in three parts, the asymmetry, the new
protocol version, and the export that the evaluator recomputes from; step
2, the LED pair's limit of 2.3 V with at least 99 ohm, and the valid,
unclipped capture at 2.2 V before anything above it in each segment.

The simulated benches stand in for the owner's: an instrument offset, an
unequal pair, a series resistance of the LEDs, and the wiring faults are
put into ``SimulatedLEDBench`` and ``RealLEDPair``, never into the analysis.
"""

import dataclasses
import hashlib
import json
import math
from datetime import UTC, datetime, timedelta

import numpy as np
import pytest

from pbc.data import SAMPLES_DIR
from pbc.data.reference import ad3_bench_2026_11 as dataset
from pbc.electromagnetism.led_pair import LEDPair, RealLEDPair
from pbc.instruments import (
    DEFAULT_RANGES,
    LIVE,
    SIMULATED,
    Capture,
    InputRanges,
    Instrument,
    OutOfEnvelope,
    Refused,
)
from pbc.instruments.simulated import (
    DIVIDER,
    LED_BENCH_PAIR,
    MISSING_RESISTOR,
    SHORTED_RESISTOR,
    SWAPPED_INPUTS,
    SimulatedLEDBench,
)
from pbc.products.physics_lab import lab, led_reference
from pbc.products.physics_lab.bench import (
    amplitude_limit_v,
    lab_envelope,
    make_instrument,
)
from pbc.products.physics_lab.campaign import (
    AMPLITUDE_RESPONSE,
    CIRCUIT_RANGES,
    FAILED,
    INTERRUPTED,
    LED_PAIR,
    SERIES_RLC,
    CampaignPlan,
    Step,
)
from pbc.products.physics_lab.protocol import LIVE_CURRENT_LIMIT_A, live_envelope
from pbc.products.physics_lab.quality import LIVE_RAILS, Rails, gate, rails_for

EXAMPLES = lab.EXAMPLES
V2 = CampaignPlan(
    circuit=LED_PAIR,
    protocols=(AMPLITUDE_RESPONSE,),
    amplitude_protocol=2,
    amplitudes_v=(0.5, 1.0, 1.4, 1.6, 1.8, 2.0),
    budget=60,
)
NOW = datetime(2026, 12, 8, 10, 30, tzinfo=UTC)
BENCH = {
    "plugged_in": "2026-12-08T09:30+00:00",
    "room_temperature_c": 20.5,
    "resistance_measured_ohm": 99.8,
    "resistance_leads_ohm": 0.2,
    "resistance_meter_range": "200 ohm",
    "resistance_meter_accuracy_ohm": 0.9,
}


def bench_of(plan=V2, seed=0, **options):
    """A simulated LED bench of version 2 with ``options``."""
    options.setdefault("pair", RealLEDPair())
    options.setdefault("noise_v", 0.0003)
    options.setdefault("ranges", plan.input_ranges)
    return SimulatedLEDBench(seed=seed, **options)


def campaign(tmp_path, name="run", plan=V2, seed=0, **options):
    return lab.run_campaign(
        plan,
        tmp_path / name,
        confirmed=True,
        seed=seed,
        wrap_driver=lambda _: bench_of(plan, seed, **options),
    )


def amplitude(result):
    return result.evaluation[AMPLITUDE_RESPONSE]


class LiveLEDBench(SimulatedLEDBench):
    """The simulated LED bench declared live: the stand-in for the owner's
    Analog Discovery 3 in the tests of the live mode."""

    mode = LIVE

    def __init__(self, **options):
        options.setdefault("pair", RealLEDPair())
        options.setdefault("noise_v", 0.0003)
        options.setdefault("ranges", V2.input_ranges)
        super().__init__(**options)
        self.outputs: list[float] = []

    def set_output(self, amplitude_v, frequency_hz):
        self.outputs.append(amplitude_v)
        super().set_output(amplitude_v, frequency_hz)


def live_campaign(tmp_path, driver, bench=BENCH, now=NOW, reconfigure=None, plan=V2):
    if reconfigure is None:

        def reconfigure(configuration):
            driver.configure(configuration)
            return True

    return lab.run_campaign(
        plan,
        tmp_path / "live",
        mode=LIVE,
        driver=driver,
        confirmed=True,
        bench=bench,
        reconfigure=reconfigure,
        now=lambda: now,
    )


# -- item 1: the ranges by declared circuit ----------------------------------------


def test_an_rlc_plan_keeps_its_ranges_rails_envelope_and_run_record():
    """The series RLC circuit keeps channel 2 on the 50 V range, the rails
    of before, the envelope of before, and the plan dictionary of before:
    the plan of a live export made before Issue #633 reads back to the very
    dictionary that export holds."""
    plan = CampaignPlan()
    assert plan.input_ranges == DEFAULT_RANGES == InputRanges(5.0, 50.0)
    assert CIRCUIT_RANGES[SERIES_RLC] == DEFAULT_RANGES
    assert rails_for(LIVE, plan.input_ranges) == LIVE_RAILS == Rails(2.5, 25.0)
    assert rails_for(LIVE) == LIVE_RAILS
    _, rails = make_instrument(plan, LIVE, driver=LiveLEDBench(), confirmed=True)
    assert rails == Rails(2.5, 25.0)
    envelope = lab_envelope(plan, live=True)
    before = dataclasses.replace(live_envelope(99.0), waveforms=envelope.waveforms)
    assert envelope.describe() == before.describe()
    assert "amplitude_protocol" not in plan.to_dict()
    sample = SAMPLES_DIR / dataset.DATASET
    records = [dataset.read_run(f) for f in dataset.export_dirs(sample)]
    rlc = [r for r in records if r["plan"]["circuit"] == SERIES_RLC]
    assert len(rlc) == 27
    for data in rlc:
        assert CampaignPlan.from_dict(data["plan"]).to_dict() == data["plan"]
        assert "input_ranges" not in data["run"]["configuration"]
        assert lab.ranges_of(data["run"]) == DEFAULT_RANGES


def test_the_live_pilot_input_is_unchanged_byte_for_byte():
    """``live-pilot.toml`` as it was before Issue #633, by its digest."""
    path = lab.EXAMPLES / "live-pilot.toml"
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "78f99d784235b6b8909e1e948740c73fa48019c5e079b93768864ea3af233e5d"
    )


def test_only_the_led_pair_puts_channel_2_on_the_5_v_range():
    led = CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,))
    assert led.input_ranges == InputRanges(5.0, 5.0)
    _, rails = make_instrument(led, LIVE, driver=LiveLEDBench(), confirmed=True)
    assert rails == Rails(2.5, 2.5)


def test_a_capture_at_the_ranges_rail_is_rejected_as_clipped():
    rails = rails_for(LIVE, CIRCUIT_RANGES[LED_PAIR])
    t = np.arange(513) / 64_000.0
    source = 2.0 * np.cos(2 * np.pi * 1000.0 * t)
    response = np.clip(2.6 * np.cos(2 * np.pi * 1000.0 * t), -2.5, 2.5)
    capture = Capture(64_000.0, t, {"source": source, "response": response}, {})
    verdict = gate(capture, 2.0, 7_000.0, rails)
    assert not verdict.valid
    assert any("response clipped" in r for r in verdict.reasons)
    # The same capture on the 50 V range was not clipped: the rails follow
    # the ranges.
    assert gate(capture, 2.0, 7_000.0, LIVE_RAILS).valid


def test_a_replay_takes_the_ranges_its_export_names():
    assert lab.ranges_of({"configuration": {}}) == DEFAULT_RANGES
    named = {"configuration": {"input_ranges": {"source_v": 5.0, "response_v": 5.0}}}
    assert lab.ranges_of(named) == InputRanges(5.0, 5.0)


# -- the envelope and the current bound --------------------------------------------


V1_LED = CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,))


@pytest.mark.parametrize(
    ("plan", "limit"),
    [
        (CampaignPlan(), 2.0),
        (dataclasses.replace(CampaignPlan(), series_resistance_ohm=1000.0), 2.0),
        (V1_LED, 2.0),
        (V2, 2.3),
    ],
)
@pytest.mark.parametrize("mode", [LIVE, SIMULATED])
def test_an_amplitude_above_the_circuits_limit_is_refused(plan, limit, mode):
    """Each declared circuit's own limit, in the live and the simulated
    mode: the RLC circuit 2.0 V also after step 2 and with any resistance,
    the LED pair 2.3 V under version 2 (Issue #633, step 2), 2.0 V under
    version 1."""
    instrument, _ = make_instrument(plan, mode, driver=LiveLEDBench(), confirmed=True)
    with pytest.raises(OutOfEnvelope, match=f"to {limit:g} V"):
        instrument.excite(limit + 0.01, 1000.0)
    instrument.excite(limit, 1000.0)
    assert lab_envelope(plan, live=mode == LIVE).amplitude.high == limit
    assert amplitude_limit_v(plan) == (None if limit == 2.0 else limit)


def test_nothing_above_2_3_v_is_permitted_for_any_plan():
    for resistance in (99.0, 100.0, 200.0, 10_000.0):
        for plan in (V1_LED, V2, CampaignPlan()):
            plan = dataclasses.replace(plan, series_resistance_ohm=resistance)
            for live in (True, False):
                assert lab_envelope(plan, live=live).amplitude.high <= 2.3


def test_the_led_pairs_envelope_differs_from_step_1_only_in_its_limit():
    """Version 2 of the LED pair at 100 ohm: the envelope of step 1 (the
    frequencies, the sampling, the timeout, the 30 mA bound through 99 ohm)
    with the amplitude limit 2.3 V instead of 2.0 V."""
    envelope = lab_envelope(V2, live=True)
    step_1 = dataclasses.replace(live_envelope(99.0), waveforms=envelope.waveforms)
    assert envelope.amplitude.high == 2.3 and step_1.amplitude.high == 2.0
    raised = dataclasses.replace(
        step_1, amplitude=dataclasses.replace(step_1.amplitude, high=2.3)
    )
    assert envelope.describe() == raised.describe()
    assert envelope.current == step_1.current
    assert envelope.current.high == LIVE_CURRENT_LIMIT_A == 0.030


def test_2_3_v_at_99_ohm_stays_under_the_bound_and_below_99_ohm_is_refused():
    """The 100 ohm declared is 99 ohm at its 1 % tolerance: 2.3 V drives at
    most 23.2 mA there. A resistor declared below 100 ohm (below 99 ohm at
    its tolerance) keeps the limit of 2.0 V, although 2.3 V would still be
    under the current bound."""
    envelope = lab_envelope(V2, live=True)
    assert envelope.series_resistance_ohm == pytest.approx(99.0)
    assert 2.3 / envelope.series_resistance_ohm == pytest.approx(0.02323, abs=1e-5)
    Instrument(LiveLEDBench(), envelope).excite(2.3, 1000.0)
    for declared in (99.9, 99.0, 50.0):
        below = dataclasses.replace(V2, series_resistance_ohm=declared)
        for live in (True, False):
            limited = lab_envelope(below, live=live)
            assert limited.amplitude.high == 2.0
            with pytest.raises(OutOfEnvelope, match="to 2 V"):
                Instrument(LiveLEDBench(), limited).excite(2.3, 1000.0)


@pytest.mark.parametrize("resistance", [10.0, 33.0, 50.0, 66.0])
def test_the_current_bound_refuses_every_amplitude_above_30_ma(resistance):
    plan = dataclasses.replace(V2, series_resistance_ohm=resistance)
    envelope = lab_envelope(plan, live=True)
    lowest = resistance * 0.99
    for amplitude in np.linspace(0.05, 2.0, 40):
        instrument = Instrument(LiveLEDBench(), envelope)
        if amplitude / lowest > 0.030:
            with pytest.raises(OutOfEnvelope, match="A"):
                instrument.excite(float(amplitude), 1000.0)
        else:
            instrument.excite(float(amplitude), 1000.0)


# -- item 2: the instrument zero ---------------------------------------------------


def test_an_instrument_offset_of_44_mv_gives_the_fit_of_no_offset(tmp_path):
    clean = amplitude(campaign(tmp_path, "clean"))
    offset = amplitude(campaign(tmp_path, "offset", offsets_v=(0.002, 0.044)))
    assert offset["zero"]["before"]["response"]["value"] == pytest.approx(
        0.044, abs=1e-4
    )
    for key in ("n", "v_ref_v"):
        a, b = clean["precision"][key], offset["precision"][key]
        assert abs(a["value"] - b["value"]) <= 0.2 * a["se"]
    assert offset["validity"]["verdict"] == led_reference.MODEL_VALID


def test_the_offset_uncorrected_would_bias_the_fit():
    """The analysis is not insensitive by accident: without the zero the
    same offset moves the characteristic by many standard errors."""
    bench = bench_of(offsets_v=(0.0, 0.044))
    clean = bench_of()
    fits = []
    for b in (clean, bench):
        instrument = Instrument(b, lab_envelope(V2, live=False))
        measurements = []
        for a in V2.amplitudes_v:
            m = led_reference.measure(
                instrument,
                Step(AMPLITUDE_RESPONSE, a, "sweep"),
                V2,
                rails_for(SIMULATED),
            )
            measurements.append(
                led_reference._series_measurement(m.capture, a, m.verdict, 1000.0)
            )
        fits.append(
            led_reference._folded(*led_reference.signed_samples(measurements, 100.0))
        )
    assert abs(fits[1].n.value - fits[0].n.value) > 10 * fits[0].n.se


def test_the_physical_dc_of_an_unequal_pair_survives_the_zero(tmp_path):
    pair = RealLEDPair(reverse_saturation_current=3e-17)
    result = amplitude(campaign(tmp_path, pair=pair, offsets_v=(0.0, 0.044)))
    theta = 2 * np.pi * np.arange(4096) / 4096
    for row in result["asymmetry"]["dc"]:
        expected = float(np.mean(pair.pair_voltage(row["amplitude_v"] * np.cos(theta))))
        assert row["dc_v"] == pytest.approx(expected, abs=1e-4)
    largest = max(result["asymmetry"]["dc"], key=lambda r: r["amplitude_v"])
    assert abs(largest["dc_v"]) > 5e-3  # a DC the analysis keeps and reports


def test_the_zero_before_and_after_and_its_change_are_recorded(tmp_path):
    result = campaign(tmp_path)
    zero = amplitude(result)["zero"]
    assert zero["before"]["captures"] == V2.zero_captures
    assert zero["after"]["captures"] == V2.zero_captures
    stages = [r.step.stage for r in result.records]
    assert stages[: V2.zero_captures] == [led_reference.ZERO_BEFORE] * 3
    assert stages[-V2.zero_captures :] == [led_reference.ZERO_AFTER] * 3
    assert set(zero["change_v"]) == {"source", "response"}


# -- item 3: the linear references -------------------------------------------------


def test_the_references_show_no_nonlinearity_and_recover_the_divider(tmp_path):
    references = amplitude(campaign(tmp_path))["references"]
    divider = references[DIVIDER]
    assert divider["nonlinearity"]["found"] is False
    expected = 1000.0 / 1100.0
    assert divider["expected_ratio"] == pytest.approx(expected)
    for row in divider["amplitudes"]:
        assert abs(row["ratio"] - expected) <= 3 * row["ratio_se"] + 1e-4
    rd = divider["reference_ohm"]
    assert abs(rd["value"] - 1000.0) <= 3 * rd["se"]
    gain = references["open"]["relative_gain"]
    assert abs(gain["value"] - 1.0) <= 3 * gain["se"] + 1e-5


def test_the_open_reference_reads_a_relative_gain_of_the_channels(tmp_path):
    gain = amplitude(campaign(tmp_path, response_gain=0.997))["references"]["open"]
    assert gain["relative_gain"]["value"] == pytest.approx(0.997, abs=2e-4)
    assert gain["fundamental_difference_v"] < 0


# -- item 4: the pre-check, the resistor, the wait ---------------------------------


@pytest.mark.parametrize("fault", [MISSING_RESISTOR, SHORTED_RESISTOR, SWAPPED_INPUTS])
def test_the_precheck_refuses_a_wiring_fault_and_switches_the_output_off(
    tmp_path, fault
):
    result = campaign(tmp_path, fault=fault)
    assert result.segment.status == FAILED
    assert "pre-check failed" in result.segment.diagnostics[0]
    assert result.segment.output is None
    stages = [r.step.stage for r in result.records]
    assert stages[-1] == led_reference.PRECHECK[DIVIDER]
    assert led_reference.REFERENCE[DIVIDER] not in stages
    # Recorded and exported with what it saw.
    precheck = amplitude(result)["precheck"][DIVIDER]
    assert precheck["passed"] is False


def test_the_precheck_refuses_ranges_that_are_not_the_plans(tmp_path):
    result = campaign(tmp_path, ranges=DEFAULT_RANGES)
    assert result.segment.status == FAILED
    assert "50 V range" in result.segment.diagnostics[0]
    # The evaluator recomputes the live verdict, ranges read back included,
    # from the export (MIN1); the report does not call it passed.
    precheck = amplitude(result)["precheck"][DIVIDER]
    assert precheck["passed"] is False
    assert "50 V range" in precheck["note"]
    assert precheck["ranges_read_back"] == DEFAULT_RANGES.to_dict()
    assert "- divider: FAILED" in result.files["report"].read_text()


class RecordingLEDBench(SimulatedLEDBench):
    """The simulated LED bench that keeps every amplitude it was set to."""

    def __init__(self, **options):
        super().__init__(**options)
        self.outputs: list[float] = []

    def set_output(self, amplitude_v, frequency_hz):
        self.outputs.append(amplitude_v)
        super().set_output(amplitude_v, frequency_hz)


def _interrupted_in_the_series(tmp_path):
    """A campaign of version 2 stopped after its first capture of the LED
    series, as a pulled cable or a stop does."""
    held = {}

    def stop(record):
        if record.step.stage == "sweep" and "stopped" not in held:
            held["stopped"] = True
            held["instrument"].request_stop("the cable was pulled")

    result = lab.run_campaign(
        V2,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: bench_of(),
        on_record=stop,
        on_campaign=lambda c: held.__setitem__("instrument", c.instrument),
    )
    assert result.segment.status == INTERRUPTED
    return result


def _resumed(tmp_path, fault=None):
    """The campaign of ``_interrupted_in_the_series`` resumed on a bench
    that the learner rewires, with ``fault`` made while it was stopped."""
    driver = RecordingLEDBench(
        pair=RealLEDPair(), noise_v=0.0003, ranges=V2.input_ranges
    )

    def reconfigure(configuration):
        driver.configure(configuration)
        driver.fault = fault
        return True

    result = lab.run_campaign(
        V2,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )
    return result, driver


def test_a_resumed_campaign_repeats_the_precheck_before_the_series(tmp_path):
    first = _interrupted_in_the_series(tmp_path)
    result, driver = _resumed(tmp_path)
    assert result.segment.status == "complete"
    made = result.records[len(first.records) :]
    precheck = [led_reference.PRECHECK["led"]] * len(V2.precheck_amplitudes_v)
    assert [r.step.stage for r in made][: len(precheck)] == precheck
    assert driver.outputs[: len(precheck)] == list(V2.precheck_amplitudes_v)
    assert amplitude(result)["precheck"]["led"]["passed"] is True


def test_a_resumed_campaign_stops_on_a_fault_made_while_it_was_stopped(tmp_path):
    _interrupted_in_the_series(tmp_path)
    result, driver = _resumed(tmp_path, fault=MISSING_RESISTOR)
    assert result.segment.status == FAILED
    assert "pre-check failed" in result.segment.diagnostics[0]
    assert result.segment.output is None
    # Nothing above the pre-check's amplitudes was driven in the segment.
    assert max(driver.outputs) <= max(V2.precheck_amplitudes_v)
    assert result.records[-1].step.stage == led_reference.PRECHECK["led"]


def test_a_resumed_campaign_checks_the_ranges_of_the_reopened_device(tmp_path):
    _interrupted_in_the_series(tmp_path)
    driver = RecordingLEDBench(
        pair=RealLEDPair(), noise_v=0.0003, ranges=V2.input_ranges
    )

    def reconfigure(configuration):
        driver.configure(configuration)
        driver.ranges = DEFAULT_RANGES  # reopened on the old ranges
        return True

    result = lab.run_campaign(
        V2,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )
    assert result.segment.status == FAILED
    assert "50 V range" in result.segment.diagnostics[0]
    assert max(driver.outputs) <= max(V2.precheck_amplitudes_v)


# -- step 2: the capture at 2.2 V before anything above it ---------------------------

STEP_2 = dataclasses.replace(V2, amplitudes_v=(0.5, 1.0, 2.0, 2.25, 2.3))


def _stepped_up_before(records):
    """Every capture above 2.2 V follows, in its segment, a valid capture
    of its configuration at 2.2 V with no channel clipped."""
    for i, r in enumerate(records):
        if (r.step.setting or 0.0) > led_reference.STEP_UP_V:
            configuration = led_reference.configuration_of(r.step.stage)
            assert led_reference.stepped_up(records[:i], configuration), r


@pytest.mark.parametrize("route", [lab.ADAPTIVE, lab.SCRIPTED])
def test_above_2_2_v_follows_a_valid_capture_at_2_2_v(tmp_path, route):
    """The plan names no 2.2 V: the campaign measures it first in each
    driven configuration, with that configuration's stage, whatever the
    route asks."""
    result = lab.run_campaign(STEP_2, tmp_path / route, route=route, confirmed=True)
    assert result.segment.status == "complete"
    records = result.records
    _stepped_up_before(records)
    at_2_2 = [r.step.stage for r in records if r.step.setting == 2.2]
    assert at_2_2 == ["reference-divider", "reference-open", "sweep"]
    assert max(r.step.setting or 0.0 for r in records) == 2.3


def test_a_plan_with_2_2_v_needs_no_extra_capture(tmp_path):
    plan = dataclasses.replace(V2, amplitudes_v=(0.5, 1.0, 2.0, 2.2, 2.3))
    result = lab.run_campaign(plan, tmp_path / "run", confirmed=True)
    assert result.segment.status == "complete"
    _stepped_up_before(result.records)
    assert [r.step.setting for r in result.records].count(2.2) == 3


def test_a_budget_spent_at_the_inserted_capture_at_2_2_v_drives_nothing_more(
    tmp_path,
):
    """The budget runs out exactly at the capture at 2.2 V the campaign
    inserts: the step above it is refused, not measured past the budget."""
    full = lab.run_campaign(STEP_2, tmp_path / "full", confirmed=True)
    first = next(i for i, r in enumerate(full.records) if r.step.setting == 2.2)
    plan = dataclasses.replace(STEP_2, budget=first + 1)
    result = lab.run_campaign(plan, tmp_path / "run", confirmed=True)
    assert len(result.records) == plan.budget
    assert result.records[-1].step.setting == 2.2
    assert max(r.step.setting or 0.0 for r in result.records) == 2.2
    assert "budget" in result.segment.diagnostics[0]


def test_a_budget_spent_at_a_repeated_pre_check_drives_nothing_more(tmp_path):
    """Resumed with exactly the pre-check's captures left in the budget:
    the step after the repeated pre-check is refused, not measured past
    the budget."""
    plan = dataclasses.replace(V2, amplitudes_v=(0.5, 1.0, 2.0, 2.2, 2.25, 2.3))
    full = lab.run_campaign(plan, tmp_path / "full", confirmed=True)
    stop_at = next(
        i
        for i, r in enumerate(full.records)
        if r.step.stage == "sweep" and r.step.setting == 1.0
    )
    budget = stop_at + 1 + len(plan.precheck_amplitudes_v)
    plan = dataclasses.replace(plan, budget=budget)
    held = {}

    def stop(record):
        if record.step.stage == "sweep" and record.step.setting == 1.0:
            held["instrument"].request_stop("the cable was pulled")

    first = lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: bench_of(plan),
        on_record=stop,
        on_campaign=lambda c: held.__setitem__("instrument", c.instrument),
    )
    assert first.segment.status == INTERRUPTED
    assert len(first.records) == stop_at + 1
    driver = RecordingLEDBench(
        pair=RealLEDPair(), noise_v=0.0003, ranges=plan.input_ranges
    )

    def reconfigure(configuration):
        driver.configure(configuration)
        return True

    result = lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )
    assert len(result.records) == budget
    assert driver.outputs == list(plan.precheck_amplitudes_v)
    assert "budget" in result.segment.diagnostics[0]


class ClippingLEDBench(LiveLEDBench):
    """The live stand-in whose source channel carries 0.32 V of offset and
    is clipped at the 5 V range's rails: a capture at 2.2 V reaches them."""

    def __init__(self, **options):
        options.setdefault("offsets_v", (0.32, 0.0))
        super().__init__(**options)

    def capture(self, sample_rate_hz, samples):
        c = super().capture(sample_rate_hz, samples)
        channels = {k: np.clip(v, -2.5, 2.5) for k, v in c.channels.items()}
        return dataclasses.replace(c, channels=channels)


def test_a_clipped_capture_at_2_2_v_stops_before_anything_above_it(tmp_path):
    driver = ClippingLEDBench()
    result = live_campaign(tmp_path, driver, plan=STEP_2)
    assert result.segment.status == FAILED
    assert "2.2 V" in result.segment.diagnostics[0]
    assert "clipped" in result.segment.diagnostics[0]
    assert result.segment.output is None
    # The divider, the first configuration, went to 2.2 V and no higher.
    assert max(driver.outputs) == 2.2
    last = result.records[-1]
    assert last.step.setting == 2.2 and not last.valid
    assert last.step.stage == "reference-divider"


def test_a_resumed_segment_repeats_the_capture_at_2_2_v(tmp_path):
    """Interrupted after the series' capture at 2.2 V: the resumed segment
    repeats the pre-check and the capture at 2.2 V before 2.25 V."""
    plan = dataclasses.replace(V2, amplitudes_v=(0.5, 1.0, 2.0, 2.2, 2.25, 2.3))
    held = {}

    def stop(record):
        if record.step.stage == "sweep" and record.step.setting == 2.2:
            held["instrument"].request_stop("the cable was pulled")

    first = lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: bench_of(plan),
        on_record=stop,
        on_campaign=lambda c: held.__setitem__("instrument", c.instrument),
    )
    assert first.segment.status == INTERRUPTED
    driver = RecordingLEDBench(
        pair=RealLEDPair(), noise_v=0.0003, ranges=plan.input_ranges
    )

    def reconfigure(configuration):
        driver.configure(configuration)
        return True

    result = lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )
    assert result.segment.status == "complete"
    made = result.records[len(first.records) :]
    precheck = list(plan.precheck_amplitudes_v)
    assert driver.outputs[: len(precheck) + 2] == [*precheck, 2.2, 2.25]
    assert [r.step.stage for r in made][len(precheck)] == "sweep"
    _stepped_up_before(made)


def test_a_resumed_segment_stops_when_its_capture_at_2_2_v_is_invalid(tmp_path):
    plan = dataclasses.replace(V2, amplitudes_v=(0.5, 1.0, 2.0, 2.2, 2.25, 2.3))
    held = {}

    def stop(record):
        if record.step.stage == "sweep" and record.step.setting == 2.2:
            held["instrument"].request_stop("the cable was pulled")

    lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: bench_of(plan),
        on_record=stop,
        on_campaign=lambda c: held.__setitem__("instrument", c.instrument),
    )

    class Clipping(RecordingLEDBench):
        def capture(self, sample_rate_hz, samples):
            c = super().capture(sample_rate_hz, samples)
            if self.outputs and self.outputs[-1] >= 2.2:
                # The gate's verdict in the simulated mode has ideal rails;
                # a lost half of the samples makes the capture invalid.
                v = np.array(c.channels["source"], dtype=float)
                v[::2] = np.nan
                return dataclasses.replace(c, channels={**c.channels, "source": v})
            return c

    driver = Clipping(pair=RealLEDPair(), noise_v=0.0003, ranges=plan.input_ranges)

    def reconfigure(configuration):
        driver.configure(configuration)
        return True

    result = lab.run_campaign(
        plan,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )
    assert result.segment.status == FAILED
    assert "2.2 V" in result.segment.diagnostics[0]
    assert max(driver.outputs) == 2.2


def test_the_led_prompt_names_the_residual_risk_of_a_shorted_resistor():
    prompt = led_reference.WIRING["led"]
    assert "series resistor is in place" in prompt
    assert "cannot see a resistor shorted" in prompt


def test_a_correct_bench_passes_every_precheck(tmp_path):
    result = campaign(tmp_path)
    assert result.segment.status == "complete"
    checks = amplitude(result)["precheck"]
    assert set(checks) == {"divider", "open", "led"}
    assert all(c["passed"] for c in checks.values())


def test_a_live_campaign_refuses_a_resistor_below_the_declared_one(tmp_path):
    low = {**BENCH, "resistance_measured_ohm": 98.0}  # 97.8 < 100 - 0.9 - 1
    driver = LiveLEDBench()
    with pytest.raises(Refused, match="below the declared"):
        live_campaign(tmp_path, driver, bench=low)
    assert driver.outputs == []
    # Within the meter's accuracy plus 1 % it starts.
    edge = {**BENCH, "resistance_measured_ohm": 98.3}  # 98.1 >= 98.1
    lab.check_live_bench(V2, edge, NOW)


def test_a_live_campaign_waits_45_minutes_after_the_plug_in(tmp_path):
    driver = LiveLEDBench()
    with pytest.raises(Refused, match=r"15 minutes ago.*wait 30 more"):
        live_campaign(tmp_path, driver, now=NOW - timedelta(minutes=45))
    assert driver.outputs == []
    with pytest.raises(Refused, match="names no time zone"):
        lab.check_live_bench(V2, {**BENCH, "plugged_in": "2026-12-08T09:30"}, NOW)


def test_a_live_campaign_needs_every_bench_condition(tmp_path):
    for key in lab.V2_REQUIRED:
        given = {k: v for k, v in BENCH.items() if k != key}
        with pytest.raises(Refused, match=key):
            lab.check_live_bench(V2, given, NOW)


def test_an_unconfirmed_configuration_keeps_the_output_off(tmp_path):
    driver = LiveLEDBench()
    result = live_campaign(tmp_path, driver, reconfigure=lambda _: False)
    assert result.segment.status == FAILED
    assert "not confirmed" in result.segment.diagnostics[0]
    assert driver.outputs == [] and result.records == []


def test_a_live_campaign_records_the_bench_the_checks_and_the_ranges(tmp_path):
    driver = LiveLEDBench()
    result = live_campaign(tmp_path, driver)
    assert result.segment.status == "complete"
    configuration = json.loads(result.files["run"].read_text())["run"]["configuration"]
    assert configuration["bench"]["resistance_measured_ohm"] == 99.8
    assert configuration["bench"]["room_temperature_c"] == 20.5
    checks = configuration["bench_checks"]
    assert checks["series_resistance_ohm"] == pytest.approx(99.6)
    assert checks["minutes_since_plug_in"] == pytest.approx(60.0)
    assert configuration["input_ranges"] == {"source_v": 5.0, "response_v": 5.0}
    assert configuration["input_ranges_read_back"] == configuration["input_ranges"]
    assert configuration["protocols"] == {
        AMPLITUDE_RESPONSE: led_reference.PROTOCOL_VERSION
    }
    resistance = amplitude(result)["series_resistance"]
    assert resistance["value_ohm"] == pytest.approx(99.6)
    assert resistance["se_ohm"] == 0.9
    # Every output stayed within the envelope; the pre-check came first.
    assert max(driver.outputs) <= 2.0
    assert driver.outputs[: len(V2.precheck_amplitudes_v)] == list(
        V2.precheck_amplitudes_v
    )


# -- items 5 and 6: the analysis in three parts, the asymmetry ---------------------


def test_the_report_keeps_precision_systematics_and_validity_apart(tmp_path):
    result = campaign(tmp_path)
    report = result.files["report"].read_text()
    for heading in (
        "### Precision of the fit",
        "### Systematic uncertainty",
        "### Validity of the LED model",
        "### Asymmetry of the pair",
        "### The instrument zero",
        "### The linear references",
    ):
        assert heading in report
    analysis = amplitude(result)
    assert analysis["validity"]["verdict"] == led_reference.MODEL_VALID
    assert result.evaluation["simulator_checks"][AMPLITUDE_RESPONSE]["correct"]
    terms = [t["term"] for t in analysis["systematics"]["terms"]]
    assert terms == [
        "series resistance",
        "instrument zero, its standard error",
        "instrument zero, its change during the series",
        "relative gain of the channels (open reference)",
        "resolution of the range (half a step)",
    ]
    assert json.loads(result.files["run"].read_text())["verdict"] is True
    # Reference (a)'s harmonic floor with its expectation, and the zero's
    # own standard error as a systematic term (MIN4).
    floor = analysis["references"]["open"]["harmonic_floor"]
    assert floor["expected"] == 0.0
    assert 0 <= floor["source"] < 1e-3 and 0 <= floor["response"] < 1e-3
    assert "the harmonic floor" in report and "(expected 0)." in report
    zero_term = analysis["systematics"]["terms"][1]
    se = analysis["zero"]["before"]["response"]["se"]
    assert 0 < se < 1e-4
    assert zero_term["size"].endswith(f"{se * 1e3:.3g} mV")
    assert "instrument zero, its standard error" in report


def test_a_precise_fit_of_leds_with_series_resistance_is_not_a_valid_model(tmp_path):
    result = campaign(tmp_path, pair=RealLEDPair(led_resistance=10.0))
    analysis = amplitude(result)
    n = analysis["precision"]["n"]
    assert n["se"] / n["value"] < 0.01  # precise
    assert abs(n["value"] - 2.0) > 10 * n["se"]  # and wrong
    assert analysis["validity"]["valid"] is False
    assert analysis["validity"]["verdict"] == "model not valid for these data"
    assert json.loads(result.files["run"].read_text())["verdict"] is False
    assert "model not valid for these data" in result.files["report"].read_text()


def test_an_unequal_pair_is_reported_asymmetric_and_an_equal_one_is_not(tmp_path):
    equal = amplitude(campaign(tmp_path, "equal"))["asymmetry"]
    unequal = amplitude(
        campaign(
            tmp_path, "unequal", pair=RealLEDPair(reverse_saturation_current=2e-17)
        )
    )
    assert equal["asymmetric"] is False
    assert unequal["asymmetry"]["asymmetric"] is True
    # The polarities fitted apart: the one with the larger saturation current
    # conducts at a lower voltage.
    assert unequal["asymmetry"]["v_ref_difference_v"] > 0.01
    assert unequal["validity"]["checks"]["even_harmonics"] is False
    # Reported, never a rejection: every measurement stays valid.
    assert unequal["invalid"] == 0


def test_the_equal_pair_of_realledpair_is_the_ledpair():
    v = np.linspace(-2.0, 2.0, 41)
    real = RealLEDPair(saturation_current=1e-17, reverse_saturation_current=1e-17)
    assert np.allclose(
        real.pair_voltage(v),
        LEDPair(saturation_current=1e-17).pair_voltage(v),
        atol=1e-12,
    )
    lossy = RealLEDPair(led_resistance=10.0)
    assert lossy.forward_voltage(0.01) == pytest.approx(
        RealLEDPair().forward_voltage(0.01) + 0.1
    )
    # The branch current with a series resistance solves its own equation.
    i = float(lossy.current(np.array([1.9]))[0])
    nvt = lossy.slope_voltage
    assert (
        pytest.approx(
            nvt * math.log1p(i / lossy.saturation_current) + i * 10.0, abs=1e-9
        )
        == 1.9
    )


# -- items 8 and 9: the protocol version and the export ----------------------------


def test_version_2_is_a_plan_of_the_led_pair_only():
    with pytest.raises(ValueError, match="led-pair"):
        CampaignPlan(amplitude_protocol=2)
    with pytest.raises(ValueError, match="belong to amplitude_protocol 2"):
        CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,), zero_captures=5)
    with pytest.raises(ValueError, match="pre-check amplitudes"):
        dataclasses.replace(V2, precheck_amplitudes_v=(0.8,))
    assert CampaignPlan.from_dict(V2.to_dict()) == V2
    assert V2.protocol_version(AMPLITUDE_RESPONSE) == "f633-amplitude-response-2"
    v1 = CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,))
    assert v1.protocol_version(AMPLITUDE_RESPONSE) == "f145-amplitude-response-1"


def test_the_agent_route_does_not_run_version_2(tmp_path):
    with pytest.raises(Refused, match="adaptive or the scripted"):
        lab.run_campaign(V2, tmp_path / "agent", route=lab.AGENT, confirmed=True)


def test_the_example_plans_of_version_2_load_and_run(tmp_path):
    plan, seed = lab.load_plan(EXAMPLES / "campaign-led-pair-v2.toml")
    assert plan.amplitude_protocol == 2
    result = lab.run_campaign(plan, tmp_path / "example", confirmed=True, seed=seed)
    assert result.segment.status == "complete"
    live, _ = lab.load_plan(EXAMPLES / "live-campaign-led-pair-v2.toml")
    assert live.amplitude_protocol == 2 and max(live.amplitudes_v) <= 2.0
    assert lab.load_bench(EXAMPLES / "live-campaign-led-pair-v2.toml") == {}
    # Step 2's plan beside it: 2.0 V to 2.3 V finely, 2.2 V among them, the
    # same protocol version, the bench left for the bench.
    higher, seed = lab.load_plan(EXAMPLES / "live-campaign-led-pair-v2-2v3.toml")
    assert dataclasses.replace(
        higher, amplitudes_v=live.amplitudes_v, budget=live.budget
    ) == dataclasses.replace(live, amplitudes_v=live.amplitudes_v)
    assert max(higher.amplitudes_v) == 2.3 and 2.2 in higher.amplitudes_v
    assert [a for a in higher.amplitudes_v if a >= 2.0] == [
        2.0,
        2.05,
        2.1,
        2.15,
        2.2,
        2.25,
        2.3,
    ]
    assert higher.protocol_version(AMPLITUDE_RESPONSE) == led_reference.PROTOCOL_VERSION
    assert lab.load_bench(EXAMPLES / "live-campaign-led-pair-v2-2v3.toml") == {}
    result = lab.run_campaign(higher, tmp_path / "2v3", confirmed=True, seed=seed)
    assert result.segment.status == "complete"
    assert max(r.step.setting or 0.0 for r in result.records) == 2.3
    # The runs of 2026-11-26 keep their protocol version.
    old, _ = lab.load_plan(EXAMPLES / "live-campaign-led-pair.toml")
    assert old.protocol_version(AMPLITUDE_RESPONSE) == "f145-amplitude-response-1"


def test_the_scripted_route_runs_the_sequence_without_refinements(tmp_path):
    result = lab.run_campaign(
        V2, tmp_path / "scripted", route=lab.SCRIPTED, confirmed=True
    )
    stages = [r.step.stage for r in result.records]
    assert "refine" not in stages and "retry" not in stages
    assert stages.count("sweep") == len(V2.amplitudes_v)


def test_a_live_export_replays_and_the_evaluator_recomputes_every_number(tmp_path):
    """Item 9: the zero, the references, the pre-checks, and the series are
    in raw.csv, the resistor and the ranges in run.json; the replay of the
    export, a recorded run, gives the same analysis."""
    live = live_campaign(tmp_path, LiveLEDBench(offsets_v=(0.001, 0.03)))
    run = json.loads(live.files["run"].read_text())
    sample, plan, mode = lab.read_campaign_export(live.out_dir)
    assert mode == LIVE and plan == V2
    off = [c for c in sample.captures if c.waveform == "off"]
    assert len(off) == 2 * V2.zero_captures
    replay = lab.run_campaign(
        plan,
        tmp_path / "replay",
        mode="recorded",
        sample=sample,
        recorded_live=True,
        bench=run["run"]["configuration"]["bench"],
        ranges=lab.ranges_of(run["run"]),
    )
    assert replay.segment.status == "complete"
    a, b = amplitude(live), amplitude(replay)
    for key in ("zero", "precision", "systematics", "references", "asymmetry"):
        assert a[key] == b[key]
    assert a["validity"]["verdict"] == b["validity"]["verdict"]
    # Recomputed from the export alone.
    again = lab.evaluate(live.files["raw"], V2, LIVE, run_record=run["run"])
    assert again[AMPLITUDE_RESPONSE]["precision"] == a["precision"]


def test_the_command_line_refuses_a_live_v2_campaign_before_the_device(
    tmp_path, monkeypatch, capsys
):
    from pbc.instruments import analog_discovery
    from pbc.products.physics_lab.__main__ import main

    opened = []
    monkeypatch.setattr(
        analog_discovery, "AnalogDiscovery3", lambda **k: opened.append(k)
    )
    code = main(
        [
            "campaign",
            "--mode",
            "live",
            "--plan",
            str(EXAMPLES / "live-campaign-led-pair-v2.toml"),
            "--out",
            str(tmp_path / "out"),
            "--circuit-confirmed",
        ]
    )
    assert code == 1 and opened == []
    assert "needs the bench conditions" in capsys.readouterr().err


def test_the_simulated_v2_bench_models_the_5_v_range():
    instrument, rails = make_instrument(V2, SIMULATED, confirmed=True)
    assert instrument.input_ranges() == InputRanges(5.0, 5.0)
    assert instrument.snapshot()["device"]["noise_v"] == "0.0003"
    assert rails == rails_for(SIMULATED)
    assert LED_BENCH_PAIR.ideality == 2.0


def test_the_command_line_runs_a_live_v2_campaign_with_its_wiring(
    tmp_path, monkeypatch, capsys
):
    """C1 of review 691-02, the LED's side: the live command line prompts
    with the LED pair's wiring and runs version 2 to its end, the learner
    rewiring the bench at each prompt."""
    from pbc.instruments import analog_discovery
    from pbc.products.physics_lab.__main__ import main

    opened = []

    class Device(LiveLEDBench):
        def close(self):
            self.closed = True

    def fake(**options):
        opened.append(Device(**options))
        return opened[-1]

    asked, printed = [], []

    def answer(_prompt):
        printed.append(capsys.readouterr().out)
        wanted = next(
            c for c, text in led_reference.WIRING.items() if text in printed[-1]
        )
        asked.append(wanted)
        opened[-1].configure(wanted)
        return "yes"

    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", fake)
    monkeypatch.setattr("builtins.input", answer)
    plan_file = tmp_path / "plan.toml"
    text = (EXAMPLES / "live-campaign-led-pair-v2.toml").read_text()
    # Plugged in long before any day the test runs: the warm-up has passed.
    given = {**BENCH, "plugged_in": "2026-01-01T00:00+00:00"}
    bench = "\n[bench]\n" + "".join(
        f"{k} = {json.dumps(v)}\n" for k, v in given.items()
    )
    plan_file.write_text(text + bench)
    code = main(
        [
            "campaign",
            "--mode",
            "live",
            "--plan",
            str(plan_file),
            "--out",
            str(tmp_path / "out"),
            "--circuit-confirmed",
        ]
    )
    assert asked and asked[0] == led_reference.ZERO
    assert led_reference.LED in asked
    assert code == 0 and opened[0].closed
