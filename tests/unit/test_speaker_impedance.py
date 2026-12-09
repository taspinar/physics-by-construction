"""The impedance of a small loudspeaker around its resonance (Issue #691):
the lower frequency limit of the declared speaker circuit alone, its
current bound, the pre-check, the linear reference, the fit of the lumped
model, the report in three parts, and the export the evaluator recomputes
from.

The simulated speaker bench stands in for the owner's: a wrong model (a
second resonance), a wrong reference (a channel gain), and a missing
speaker are put into ``SimulatedSpeakerBench``, never into the analysis.
"""

import dataclasses
import json
import math

import numpy as np
import pytest

from pbc.electromagnetism.loudspeaker import (
    LumpedSpeaker,
    impedance_from_ratio,
    ratio,
)
from pbc.instruments import (
    DEFAULT_RANGES,
    LIVE,
    InputRanges,
    Instrument,
    OutOfEnvelope,
    Refused,
)
from pbc.instruments.simulated import (
    SPEAKER_BENCH_SPEAKER,
    SimulatedSpeakerBench,
)
from pbc.products.physics_lab import lab, speaker
from pbc.products.physics_lab.bench import lab_envelope, make_instrument
from pbc.products.physics_lab.campaign import (
    AMPLITUDE_RESPONSE,
    FAILED,
    IMPEDANCE_RESPONSE,
    INTERRUPTED,
    LED_PAIR,
    SERIES_SPEAKER,
    SPEAKER_FIELDS,
    CampaignPlan,
)
from pbc.products.physics_lab.protocol import (
    LIVE_LOW_HZ,
    SPEAKER_LIVE_LOW_HZ,
    bench_envelope,
    live_envelope,
)

EXAMPLES = lab.EXAMPLES
PLAN = lab.load_plan(EXAMPLES / "campaign-series-speaker.toml")[0]
BENCH = {
    "plugged_in": "2026-12-08T09:30+00:00",
    "room_temperature_c": 20.5,
    "resistance_measured_ohm": 99.8,
    "resistance_leads_ohm": 0.2,
    "resistance_meter_range": "200 ohm",
    "resistance_meter_accuracy_ohm": 0.9,
    "reference_measured_ohm": 22.3,
    "reference_meter_accuracy_ohm": 0.3,
}
OTHER_PLANS = (
    CampaignPlan(),
    CampaignPlan(circuit=LED_PAIR, protocols=(AMPLITUDE_RESPONSE,)),
    CampaignPlan(
        circuit=LED_PAIR,
        protocols=(AMPLITUDE_RESPONSE,),
        amplitude_protocol=2,
        amplitudes_v=(0.5, 1.0, 2.0),
    ),
)


class TwoModeSpeaker:
    """A speaker the lumped model does not describe: a second mechanical
    resonance at 3 kHz (a break-up of the cone)."""

    def impedance(self, f):
        second = LumpedSpeaker(1e-9, 1e-12, 6.0, 3000.0, 8.0)
        return SPEAKER_BENCH_SPEAKER.impedance(f) + second.impedance(f)


class MissingSpeaker:
    """Nothing between node A and ground: the scope's 1 Mohm input."""

    def impedance(self, f):
        return np.asarray(1e6 + 0j)


class LiveSpeakerBench(SimulatedSpeakerBench):
    """The simulated speaker bench declared live: the stand-in for the
    owner's Analog Discovery 3, keeping every excitation it was given."""

    mode = LIVE

    def __init__(self, **options):
        options.setdefault("ranges", PLAN.input_ranges)
        super().__init__(**options)
        self.outputs: list[tuple[float, float]] = []

    def set_output(self, amplitude_v, frequency_hz):
        self.outputs.append((amplitude_v, frequency_hz))
        super().set_output(amplitude_v, frequency_hz)


def campaign(tmp_path, name="run", plan=PLAN, route=lab.ADAPTIVE, **options):
    options.setdefault("ranges", plan.input_ranges)
    return lab.run_campaign(
        plan,
        tmp_path / name,
        route=route,
        confirmed=True,
        wrap_driver=lambda _: SimulatedSpeakerBench(**options),
    )


def live_campaign(tmp_path, driver, bench=BENCH, reconfigure=None):
    if reconfigure is None:

        def reconfigure(configuration):
            driver.configure(configuration)
            return True

    return lab.run_campaign(
        PLAN,
        tmp_path / "live",
        mode=LIVE,
        driver=driver,
        confirmed=True,
        bench=bench,
        reconfigure=reconfigure,
    )


def impedance(result):
    return result.evaluation[IMPEDANCE_RESPONSE]


# -- criterion 2: the limits ------------------------------------------------------


@pytest.mark.parametrize("plan", OTHER_PLANS, ids=["rlc", "led", "led-v2"])
def test_every_other_circuit_keeps_its_limits(plan):
    """The live and the simulated envelope of every other declared circuit
    are those of before Issue #691, limit for limit; the live one refuses
    999 Hz as before. The one limit that differs is not the speaker's: the
    amplitude limit of the LED pair under version 2, 2.3 V since step 2 of
    Issue #633, which is stated here and tested in test_led_reference.py."""
    high = 2.3 if (plan.circuit, plan.amplitude_protocol) == (LED_PAIR, 2) else 2.0

    def with_amplitude(envelope, waveforms):
        return dataclasses.replace(
            envelope,
            waveforms=waveforms,
            amplitude=dataclasses.replace(envelope.amplitude, high=high),
        )

    live = lab_envelope(plan, live=True)
    assert live_envelope(99.0).amplitude.high == 2.0
    assert (
        live.describe()
        == with_amplitude(live_envelope(99.0), live.waveforms).describe()
    )
    assert live.frequency.low == LIVE_LOW_HZ == 1_000.0
    simulated = lab_envelope(plan, live=False)
    assert simulated.frequency.low == 100.0
    assert (
        simulated.describe()
        == with_amplitude(bench_envelope(), simulated.waveforms).describe()
    )
    assert plan.settle_s is None
    instrument = Instrument(LiveSpeakerBench(), live)
    with pytest.raises(OutOfEnvelope, match="excitation frequency"):
        instrument.excite(1.0, 999.0)
    assert not set(SPEAKER_FIELDS) & set(plan.to_dict())


def test_the_speaker_changes_only_its_lower_frequency_limit():
    """The speaker's live envelope is the RLC circuit's but for the lower
    frequency limit: the amplitude, the current bound, the samples, the
    sample rate, the timeout, and the upper limit are the same."""
    speaker_live = lab_envelope(PLAN, live=True).describe()
    rlc_live = lab_envelope(CampaignPlan(), live=True).describe()
    assert speaker_live["limits"][1]["low"] == SPEAKER_LIVE_LOW_HZ == 50.0
    speaker_live["limits"][1]["low"] = rlc_live["limits"][1]["low"]
    assert speaker_live == rlc_live
    current = lab_envelope(PLAN, live=True).current
    assert current is not None and current.high == 0.030


def test_a_frequency_below_the_speakers_limit_is_refused():
    instrument = Instrument(LiveSpeakerBench(), lab_envelope(PLAN, live=True))
    for frequency in (49.99, 20.0, 0.0):
        with pytest.raises(OutOfEnvelope, match="excitation frequency"):
            instrument.excite(1.0, frequency)
    instrument.excite(1.0, 50.0)  # the limit itself is permitted
    simulated = Instrument(SimulatedSpeakerBench(), lab_envelope(PLAN, live=False))
    with pytest.raises(OutOfEnvelope):
        simulated.excite(1.0, 49.0)


def test_a_plan_below_the_limit_is_refused_before_its_first_low_point(tmp_path):
    """A plan that asks 40 Hz: the envelope refuses the first point below
    50 Hz, the output is off, and nothing below the limit reached the
    device."""
    low = dataclasses.replace(PLAN, low_hz=40.0)
    driver = LiveSpeakerBench()
    result = lab.run_campaign(
        low,
        tmp_path / "low",
        mode=LIVE,
        driver=driver,
        confirmed=True,
        bench=BENCH,
        reconfigure=lambda c: driver.configure(c) or True,
    )
    assert result.segment.status == FAILED
    assert "excitation frequency 40" in result.segment.diagnostics[0]
    assert all(f >= SPEAKER_LIVE_LOW_HZ for _, f in driver.outputs)
    assert result.segment.output is None


def test_the_live_envelope_takes_no_other_lower_limit():
    with pytest.raises(ValueError, match="lower frequency limit"):
        live_envelope(99.0, low_hz=10.0)


def test_the_current_bound_holds_at_every_amplitude_of_the_envelope():
    """1 V over 99 ohm is 10.1 mA; the envelope's 2 V is 20.2 mA; the bound
    refuses an amplitude that would drive more than 30 mA through a smaller
    resistor."""
    envelope = lab_envelope(PLAN, live=True)
    envelope.check_current(PLAN.amplitude_v)
    envelope.check_current(2.0)
    assert PLAN.amplitude_v / 99.0 == pytest.approx(0.0101, abs=1e-4)
    small = lab_envelope(dataclasses.replace(PLAN, series_resistance_ohm=47.0), True)
    with pytest.raises(OutOfEnvelope, match="current"):
        small.check_current(2.0)


def test_the_speaker_fields_belong_to_the_speaker_only():
    with pytest.raises(ValueError, match="speaker_reference_ohm"):
        CampaignPlan(speaker_reference_ohm=10.0)
    assert set(SPEAKER_FIELDS) <= set(PLAN.to_dict())
    assert CampaignPlan.from_dict(PLAN.to_dict()) == PLAN
    with pytest.raises(ValueError, match="impedance-response"):
        CampaignPlan(circuit=SERIES_SPEAKER)
    assert PLAN.input_ranges == InputRanges(5.0, 5.0)
    assert PLAN.settle_s == 0.2


# -- the model ---------------------------------------------------------------------


def test_the_lumped_model_peaks_at_fs_and_inverts():
    s = SPEAKER_BENCH_SPEAKER
    z = s.impedance(s.fs_hz)
    assert z.real == pytest.approx(s.re_ohm + s.res_ohm)
    assert z.imag == pytest.approx(2 * math.pi * s.fs_hz * s.le_h)
    f = np.geomspace(50, 10_000, 9)
    assert np.allclose(
        impedance_from_ratio(ratio(s.impedance(f), 100.0), 100.0), s.impedance(f)
    )
    with pytest.raises(ValueError):
        LumpedSpeaker(7.0, 0.0, 20.0, 450.0, 3.0)


# -- the registration in the sequence -----------------------------------------------


def test_the_sequence_follows_the_registration(tmp_path):
    result = campaign(tmp_path)
    assert result.segment.status == "complete"
    stages = [r.step.stage for r in result.records]
    sweep = speaker.sweep_frequencies(PLAN)
    assert len(sweep) == 41 and sweep[0] == 50.0 and sweep[-1] == 10_000.0
    assert stages[0] == "precheck-reference"
    assert stages[1:42] == ["reference"] * 41
    assert stages[42] == "precheck-speaker"
    assert stages[43:84] == ["sweep"] * 41
    assert stages[84:] == ["refine"] * PLAN.speaker_refine_points
    refine = [r.step.setting for r in result.records[84:]]
    assert 400 < min(refine) < 450 < max(refine) < 560  # around f_s = 450 Hz
    held = speaker.held_out_frequencies(PLAN)
    assert sorted(held) == [sweep[i] for i in range(2, 41, 5)]
    # The pre-checks at 0.2 V and 1 kHz, inside every circuit's envelope.
    pre = [r for r in result.records if r.step.stage.startswith("precheck")]
    assert {r.step.setting for r in pre} == {1000.0}


def test_the_scripted_route_makes_no_refinement(tmp_path):
    result = campaign(tmp_path, route=lab.SCRIPTED)
    assert result.segment.status == "complete"
    assert "refine" not in {r.step.stage for r in result.records}
    assert len(result.records) == 84


def test_the_agent_route_does_not_run_the_speaker(tmp_path):
    with pytest.raises(Refused, match="adaptive or the scripted"):
        lab.run_campaign(PLAN, tmp_path / "agent", route=lab.AGENT, confirmed=True)


# -- the pre-check -----------------------------------------------------------------


def test_the_precheck_refuses_a_missing_speaker_and_switches_off(tmp_path):
    result = campaign(tmp_path, speaker=MissingSpeaker())
    assert result.segment.status == FAILED
    assert "pre-check failed" in result.segment.diagnostics[0]
    assert "missing or shorted speaker" in result.segment.diagnostics[0]
    assert result.records[-1].step.stage == "precheck-speaker"
    assert result.segment.output is None
    assert "sweep" not in {r.step.stage for r in result.records}


def _interrupted_in_the_sweep(tmp_path):
    """A speaker campaign stopped after its first capture of the sweep, as
    a pulled cable or a stop does."""
    held = {}

    def stop(record):
        if record.step.stage == "sweep" and "stopped" not in held:
            held["stopped"] = True
            held["instrument"].request_stop("the cable was pulled")

    result = lab.run_campaign(
        PLAN,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: SimulatedSpeakerBench(ranges=PLAN.input_ranges),
        on_record=stop,
        on_campaign=lambda c: held.__setitem__("instrument", c.instrument),
    )
    assert result.segment.status == INTERRUPTED
    return result


def _resumed(tmp_path, removed=False):
    """The campaign of ``_interrupted_in_the_sweep`` resumed on a bench the
    learner confirms again, with the speaker ``removed`` while it was
    stopped."""
    driver = SimulatedSpeakerBench(ranges=PLAN.input_ranges)

    def reconfigure(configuration):
        driver.configure(configuration)
        if removed:
            driver.speaker = MissingSpeaker()
        return True

    return lab.run_campaign(
        PLAN,
        tmp_path / "run",
        confirmed=True,
        wrap_driver=lambda _: driver,
        reconfigure=reconfigure,
        resume_from_checkpoint=True,
    )


def test_a_resumed_campaign_repeats_the_speakers_precheck_before_the_sweep(tmp_path):
    first = _interrupted_in_the_sweep(tmp_path)
    result = _resumed(tmp_path)
    assert result.segment.status == "complete"
    made = result.records[len(first.records) :]
    assert made[0].step.stage == "precheck-speaker"
    assert made[1].step.stage == "sweep"


def test_a_resumed_campaign_stops_when_the_speaker_was_removed(tmp_path):
    first = _interrupted_in_the_sweep(tmp_path)
    result = _resumed(tmp_path, removed=True)
    assert result.segment.status == FAILED
    assert "pre-check failed" in result.segment.diagnostics[0]
    assert result.segment.output is None
    made = result.records[len(first.records) :]
    assert [r.step.stage for r in made] == ["precheck-speaker"]


def test_the_precheck_refuses_ranges_that_are_not_the_plans(tmp_path):
    assert PLAN.input_ranges != DEFAULT_RANGES
    result = campaign(tmp_path, ranges=DEFAULT_RANGES)
    assert result.segment.status == FAILED
    assert "50 V range" in result.segment.diagnostics[0]
    # The evaluator recomputes the live verdict, ranges read back included,
    # from the export (review 01, MIN1); the report does not call it passed.
    precheck = impedance(result)["precheck"][speaker.REFERENCE]
    assert precheck["passed"] is False
    assert "50 V range" in precheck["note"]
    assert precheck["ranges_read_back"] == DEFAULT_RANGES.to_dict()
    assert "- Pre-check (reference): failed" in result.files["report"].read_text()


def test_the_precheck_refuses_a_wrong_reference(tmp_path):
    result = campaign(tmp_path, reference_ohm=47.0)
    assert result.segment.status == FAILED
    assert len(result.records) == 1
    assert "not 0.1803" in result.segment.diagnostics[0]


# -- criterion 3: the analysis and the export -----------------------------------------


def test_the_simulated_campaign_recovers_the_speaker(tmp_path):
    result = campaign(tmp_path)
    section = impedance(result)
    assert result.evaluation["simulator_checks"][IMPEDANCE_RESPONSE]["correct"]
    assert section["reference"]["passed"]
    assert section["validity"]["verdict"] == speaker.MODEL_VALID
    assert section["verdict"] is True
    assert json.loads(result.files["run"].read_text())["verdict"] is True
    found = section["precision"]["parameters"]
    for name, value in SPEAKER_BENCH_SPEAKER.to_dict().items():
        assert found[name]["value"] == pytest.approx(value, rel=0.01)


def test_the_report_keeps_precision_systematics_and_validity_apart(tmp_path):
    result = campaign(tmp_path)
    report = result.files["report"].read_text()
    for heading in (
        "### The linear reference",
        "### Precision (the fit's standard errors)",
        "### Systematic terms",
        "### Validity of the model",
    ):
        assert heading in report
    systematics = impedance(result)["systematics"]
    # A relative error of R_s scales every resistance and the inductance and
    # leaves f_s and Q_ms: the analysis shows it.
    shift = systematics["series_resistance"]["shift"]
    assert shift["re_ohm"] / SPEAKER_BENCH_SPEAKER.re_ohm == pytest.approx(
        0.01, rel=0.02
    )
    assert abs(shift["fs_hz"]) < 1e-6 and abs(shift["qms"]) < 1e-6


def test_a_wrong_model_fails_its_validity_however_precise(tmp_path):
    result = campaign(tmp_path, speaker=TwoModeSpeaker())
    section = impedance(result)
    assert section["precision"] is not None
    assert section["reference"]["passed"]
    assert section["validity"]["verdict"] == speaker.MODEL_NOT_VALID
    assert section["verdict"] is False
    # The second mode is in the band above 2 f_s, where the residuals show it.
    assert not section["validity"]["checks"]["above 2 f_s"]
    assert "model not valid" in result.files["report"].read_text()


def test_a_reference_off_by_a_channel_gain_fails_and_is_kept(tmp_path):
    """A gain of channel 2 of 1.025 passes the pre-check (3 %) and fails the
    reference (2 %): the campaign goes on, and the failed reference is kept
    and reported; the channels' term of the systematics corrects it."""
    result = campaign(tmp_path, response_gain=1.025)
    assert result.segment.status == "complete"
    section = impedance(result)
    assert not section["reference"]["passed"]
    assert section["verdict"] is False
    assert "Failed" in result.files["report"].read_text()
    shift = section["systematics"]["channels"]["shift"]["re_ohm"]
    found = section["precision"]["parameters"]["re_ohm"]["value"]
    assert found + shift == pytest.approx(SPEAKER_BENCH_SPEAKER.re_ohm, rel=0.002)


def test_a_live_export_replays_and_the_evaluator_recomputes_every_number(tmp_path):
    """The reference and the series are in raw.csv, the resistors and the
    ranges in run.json; the replay of the export gives the same analysis."""
    driver = LiveSpeakerBench(series_ohm=99.6, reference_ohm=22.1)
    live = live_campaign(tmp_path, driver)
    assert live.segment.status == "complete"
    run = json.loads(live.files["run"].read_text())
    configuration = run["run"]["configuration"]
    assert configuration["input_ranges"] == {"source_v": 5.0, "response_v": 5.0}
    assert configuration["input_ranges_read_back"] == configuration["input_ranges"]
    assert configuration["bench_checks"]["series_resistance_ohm"] == pytest.approx(99.6)
    assert configuration["protocols"] == {IMPEDANCE_RESPONSE: speaker.PROTOCOL_VERSION}
    assert min(f for _, f in driver.outputs) == 50.0
    assert driver.outputs[0] == (0.2, 1000.0)
    sample, plan, mode = lab.read_campaign_export(live.out_dir)
    assert mode == LIVE and plan == PLAN
    replay = lab.run_campaign(
        plan,
        tmp_path / "replay",
        mode="recorded",
        sample=sample,
        recorded_live=True,
        bench=configuration["bench"],
        ranges=lab.ranges_of(run["run"]),
    )
    assert replay.segment.status == "complete"
    a, b = impedance(live), impedance(replay)
    for key in ("series_resistance", "reference_resistance"):
        assert a[key] == b[key]
    # The recorded replay's adapter reads back no ranges; the rest of each
    # pre-check is the live one's.
    for name, check in a["precheck"].items():
        assert check["ranges_read_back"] == configuration["input_ranges"]
        assert b["precheck"][name] == {**check, "ranges_read_back": None}
    for name, e in a["precision"]["parameters"].items():
        assert b["precision"]["parameters"][name]["value"] == pytest.approx(
            e["value"], rel=1e-8
        )
    assert a["validity"]["verdict"] == b["validity"]["verdict"]
    assert a["verdict"] == b["verdict"] is True
    again = lab.evaluate(live.files["raw"], PLAN, LIVE, run_record=run["run"])
    assert again[IMPEDANCE_RESPONSE]["precision"] == a["precision"]
    # The evaluator takes the ranges read back from run.json (review 01, MIN1).
    assert again[IMPEDANCE_RESPONSE]["precheck"] == a["precheck"]


# -- the live bench ------------------------------------------------------------------


def test_a_live_campaign_needs_both_resistors_measured(tmp_path):
    for key in lab.SPEAKER_REQUIRED:
        given = {k: v for k, v in BENCH.items() if k != key}
        driver = LiveSpeakerBench()
        with pytest.raises(Refused, match=key):
            live_campaign(tmp_path, driver, bench=given)
        assert driver.outputs == []


def test_a_live_campaign_refuses_a_series_resistor_below_the_declared_one(tmp_path):
    driver = LiveSpeakerBench()
    with pytest.raises(Refused, match="below the declared"):
        live_campaign(
            tmp_path, driver, bench={**BENCH, "resistance_measured_ohm": 98.0}
        )
    assert driver.outputs == []


def test_an_unconfirmed_configuration_keeps_the_output_off(tmp_path):
    driver = LiveSpeakerBench()
    result = live_campaign(tmp_path, driver, reconfigure=lambda _: False)
    assert result.segment.status == FAILED
    assert "not confirmed" in result.segment.diagnostics[0]
    assert driver.outputs == [] and result.records == []


def test_the_command_line_opens_the_device_with_the_speakers_settle_time(
    tmp_path, monkeypatch, capsys
):
    """Refused before the device without the bench conditions; with them,
    the adapter is opened with the speaker's ranges and its 0.2 s wait."""
    from pbc.instruments import analog_discovery
    from pbc.products.physics_lab.__main__ import main

    opened = []

    def fake(**options):
        opened.append(options)
        raise Refused("no device in the test")

    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", fake)
    arguments = [
        "campaign",
        "--mode",
        "live",
        "--plan",
        str(EXAMPLES / "live-campaign-series-speaker.toml"),
        "--out",
        str(tmp_path / "out"),
        "--circuit-confirmed",
    ]
    assert main(arguments) == 1 and opened == []
    assert "needs the bench conditions" in capsys.readouterr().err
    plan_file = tmp_path / "plan.toml"
    text = (EXAMPLES / "live-campaign-series-speaker.toml").read_text()
    bench = "\n[bench]\n" + "".join(
        f"{k} = {json.dumps(v)}\n" for k, v in BENCH.items()
    )
    plan_file.write_text(text + bench)
    arguments[4] = str(plan_file)
    assert main(arguments) == 1
    assert opened == [{"ranges": InputRanges(5.0, 5.0), "settle_s": 0.2}]


def test_the_live_example_is_the_simulated_one_with_its_bench():
    live = lab.load_plan(EXAMPLES / "live-campaign-series-speaker.toml")[0]
    assert live == PLAN
    _, rails = make_instrument(PLAN, LIVE, driver=LiveSpeakerBench(), confirmed=True)
    assert rails.response_v == 2.5


def test_the_command_line_runs_a_live_speaker_campaign_with_its_wiring(
    tmp_path, monkeypatch, capsys
):
    """C1 of review 02: the live command line prompts with the speaker's
    wiring (not the LED pair's) and runs the campaign to its end, the
    learner rewiring the bench at each prompt."""
    from pbc.instruments import analog_discovery
    from pbc.products.physics_lab.__main__ import main

    opened = []

    class Device(LiveSpeakerBench):
        def close(self):
            self.closed = True

    def fake(**options):
        options.pop("settle_s")
        opened.append(Device(**options))
        return opened[-1]

    asked, printed = [], []

    def answer(_prompt):
        printed.append(capsys.readouterr().out)
        wanted = next(c for c, text in speaker.WIRING.items() if text in printed[-1])
        asked.append(wanted)
        opened[-1].configure(wanted)
        return "yes"

    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", fake)
    monkeypatch.setattr("builtins.input", answer)
    plan_file = tmp_path / "plan.toml"
    text = (EXAMPLES / "live-campaign-series-speaker.toml").read_text()
    bench = "\n[bench]\n" + "".join(
        f"{k} = {json.dumps(v)}\n" for k, v in BENCH.items()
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
    assert asked == [speaker.REFERENCE, speaker.SPEAKER]
    assert speaker.WIRING[speaker.REFERENCE] in printed[0]
    assert code == 0 and opened[0].closed
    assert any(f > 0 for _, f in opened[0].outputs)
