"""The live blind run of the System Discovery Lab (Issue #644): the
registration's copy, the configurations and their current bounds (B.2,
B.3), the scenarios (B.4), the lot and the sealed note (B.6), the session
on stand-in drivers with no truth in the private part (B.7), and the reveal
and the comparison (B.8). No test opens a device; the stand-ins are
simulated and say so."""

import contextlib
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np
import pytest

from pbc.electromagnetism.networks import OUT
from pbc.instruments import (
    LIVE,
    SIMULATED,
    SINE,
    SQUARE,
    Capture,
    InterlockOpen,
    Refused,
)
from pbc.instruments.simulated import (
    LED_BENCH_PAIR,
    NOISE_V,
    SimulatedNetworkBench,
)
from pbc.products.discovery_lab import blind, calibrate, controls, rule, session, space
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.__main__ import main
from pbc.products.discovery_lab.family import member, truth_network
from pbc.products.physics_lab.bench import lab_envelope
from pbc.products.physics_lab.campaign import CampaignPlan
from pbc.products.physics_lab.quality import LIVE_RAILS

ROOT = Path(__file__).parents[2]
PLAN = ROOT / ".agents/plans/644-live-blind-discovery.md"
REGISTERED = ROOT / "products/discovery-lab/results/registered"
CALIBRATION = REGISTERED / "calibration.json"
SECRET = "SERIAL-NEVER-WRITTEN"


# -- the registration ------------------------------------------------------------------


def test_the_copy_matches_its_digest_and_the_plan():
    copied = (ROOT / rg.BLIND_644_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.BLIND_644_DIGEST
    text = copied.decode()
    earlier = (
        rg.DIGEST,
        rg.ADDENDUM_14_DIGEST,
        rg.ADDENDUM_5_DIGEST,
        rg.ADDENDUM_8_2_DIGEST,
    )
    assert all(d in text for d in earlier)
    assert rg.BLIND_644_DIGEST not in earlier
    if PLAN.is_file():
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- registration-644:begin -->\n")
        end = lines.index("<!-- registration-644:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        assert rg.BLIND_644_DIGEST in "".join(lines[end:])


def _flat(text: str) -> str:
    return " ".join(text.split())


def test_the_registration_states_the_configurations_as_the_code_holds_them():
    text = _flat((ROOT / rg.BLIND_644_FILE).read_text(encoding="utf-8"))
    for c in blind.RLC_CONFIGURATIONS:
        assert f"{c.key}:" in text
        assert f"f0 {c.f0_hz / 1e3:.2f} kHz, Q_nom {c.q_nominal:.2f}" in text
        assert member("F2").parameters[0].low <= c.f0_hz <= rg.DEVELOPMENT_BAND_HZ[1]
        assert 0.5 <= c.q_nominal <= 10.0
    assert "LED-1: two red 5 mm LEDs in anti-parallel" in text
    assert len(blind.RLC_CONFIGURATIONS) == 6
    assert "probability 1/6" in text and "probability 1/2" in text


def test_the_registration_states_the_bounds_as_computed():
    text = _flat((ROOT / rg.BLIND_644_FILE).read_text(encoding="utf-8"))
    rows = {(b["configuration"], b["scenario"]): b for b in blind.bounds()}
    for c in blind.CONFIGURATIONS:
        t = rows[(c.key, "blind-transfer")]["simulated_largest_current_a"] * 1e3
        a = rows[(c.key, "blind-amplitude")]["simulated_largest_current_a"] * 1e3
        if c.key == "RLC-1":
            stated = f"RLC-1 {t:.2f} mA; {a:.2f} mA."
        elif c.key == "LED-1":
            stated = f"LED-1 (F145's model pair) {t:.2f}; {a:.2f} mA."
        else:
            stated = f"{c.key} {t:.2f}; {a:.2f}."
        assert stated in text, stated
    largest = max(b["simulated_largest_response_v"] for b in rows.values())
    assert f"largest response at OUT is {largest:.2f} V (RLC-1)" in text


# -- B.3: the envelope and the bounds --------------------------------------------------


def test_every_bound_is_within_the_envelopes_current_limit():
    for b in blind.bounds():
        assert b["simulated_largest_current_a"] <= b["bound_a"] + 1e-12
        assert b["bound_a"] < b["envelope_limit_a"]
        assert b["simulated_largest_response_v"] < 25.0  # channel 2: 50 V range
    bound = {b["scenario"]: round(b["bound_a"] * 1e3, 2) for b in blind.bounds()}
    assert bound == {"blind-transfer": 10.10, "blind-amplitude": 20.20}


def test_the_box_envelope_is_f145s_live_envelope_with_its_own_interlock():
    plan = CampaignPlan(
        circuit="series-rlc", series_resistance_ohm=rg.SERIES_RESISTANCE_OHM
    )
    f145 = lab_envelope(plan, True).describe()
    ours = blind.box_envelope(lambda: True).describe()
    assert ours["limits"] == f145["limits"]
    assert ours["timeout_s"] == f145["timeout_s"]
    assert ours.get("waveforms") == f145.get("waveforms")
    assert ours["interlocks"] == [blind.INTERLOCK]


# -- B.4: the scenarios ----------------------------------------------------------------


def test_the_scenarios_are_c2a_and_c2e_with_their_calibrations():
    t, a = blind.scenarios()
    assert (t.name, t.port, t.candidates) == (
        "blind-transfer",
        rg.TRANSFER,
        ("F1", "F2"),
    )
    assert (a.name, a.port, a.candidates) == (
        "blind-amplitude",
        rg.AMPLITUDE_PORT,
        ("F0", "F6"),
    )
    controls = {r.key: r for r in rg.controls()}
    data = json.loads(CALIBRATION.read_text(encoding="utf-8"))
    for ours, key in ((t, "C2a"), (a, "C2e")):
        theirs = controls[key].scenario
        for field in ("port", "nodes", "candidates", "development", "opening",
                      "s1", "withheld", "budget", "band", "varies"):  # fmt: skip
            assert getattr(ours, field) == getattr(theirs, field), field
        assert calibrate.thresholds(ours, data).calibrated == (
            calibrate.thresholds(theirs, data).calibrated
        )


# -- B.6: the lot and the note ---------------------------------------------------------


def _note(k1: int, k2: int = 0) -> bytes:
    values = iter((k1, k2))
    return blind.draw(lambda n: next(values), lambda n: bytes(range(n)), lambda: "t")


def test_the_lots_reach_every_configuration_and_only_them():
    seen = {}
    for k1 in range(2):
        for k2 in range(6):
            note, chosen = blind.read_note(_note(k1, k2))
            seen[chosen.key] = note["lots"]
    assert set(seen) == {c.key for c in blind.CONFIGURATIONS}
    assert seen["LED-1"] == {"type": 1}
    assert seen["RLC-4"] == {"type": 0, "configuration": 3}


def test_the_default_lot_draws_both_types_with_equal_chances():
    kinds = Counter(json.loads(blind.draw())["type"] for _ in range(2000))
    assert set(kinds) == set(blind.TYPES)
    assert abs(kinds[blind.SERIES_RLC] - 1000) < 150  # about 6.7 SD


def test_the_note_holds_a_salt_of_256_bits_and_the_digest():
    note = json.loads(blind.draw())
    assert len(bytes.fromhex(note["salt"])) * 8 == 256
    assert note["registration"] == rg.BLIND_644_DIGEST
    assert note["issue"] == 644


@pytest.mark.parametrize(
    "change",
    [
        {"salt": "ab" * 15},
        {"registration": "0" * 64},
        {"configuration": "RLC-9"},
        {"values": {"R_L": 0.0, "L": 1e-3, "C": 1e-9}},
        {"type": "led-pair"},
    ],
)
def test_a_note_not_as_registered_is_refused(change):
    note = json.loads(_note(0, 1)) | change
    with pytest.raises(ValueError, match="does not hold"):
        blind.read_note(json.dumps(note).encode())


def test_the_note_is_never_written_inside_a_repository_or_over_a_file(tmp_path):
    (tmp_path / "repo" / ".git").mkdir(parents=True)
    with pytest.raises(ValueError, match="inside a Git repository"):
        blind.write_note(tmp_path / "repo" / "note.json", _note(1))
    with pytest.raises(ValueError, match="inside a Git repository"):
        blind.write_note(ROOT / "note.json", _note(1))
    assert not (ROOT / "note.json").exists()
    outside = tmp_path / "outside"
    outside.mkdir()
    path = outside / "note.json"
    digest = blind.write_note(path, _note(1))
    assert digest == hashlib.sha256(path.read_bytes()).hexdigest()
    assert path.stat().st_mode & 0o777 == 0o600
    with pytest.raises(FileExistsError):
        blind.write_note(path, _note(0))


def test_the_lot_command_prints_only_the_hash(tmp_path, capsys):
    path = tmp_path / "note.json"
    assert main(["blind-lot", "--registration", "644", "--note", str(path)]) == 0
    printed = capsys.readouterr().out
    assert printed == hashlib.sha256(path.read_bytes()).hexdigest() + "\n"
    assert (
        main(["blind-lot", "--registration", "644", "--note", str(path)]) == 1
    )  # never twice


# -- B.7: the session on stand-in drivers ----------------------------------------------


class _Identity:
    """A stand-in driver's identity with a serial and a library path, as the
    live adapter's identity holds them."""

    def identity(self):
        return {"device": "stand-in, simulated", "serial": SECRET, "library": "/x"}


class RLCBox(_Identity):
    """A simulated series RLC box read at OUT, under the stand-in identity."""

    mode = SIMULATED
    waveforms = (SINE, SQUARE)

    def __init__(self, c: blind.Configuration, seed: int = 3):
        self._bench = SimulatedNetworkBench(
            truth_network(blind.SERIES_RLC, dict(c.values)), OUT, seed
        )

    def set_output(self, amplitude_v, frequency_hz, waveform=SINE):
        self._bench.set_output(amplitude_v, frequency_hz, waveform)

    def output_off(self):
        self._bench.output_off()

    def capture(self, sample_rate_hz, samples):
        return self._bench.capture(sample_rate_hz, samples)


class LEDBox(_Identity):
    """F145's model pair with IN joined to OUT: memoryless, so it takes the
    sine and the square wave alike."""

    mode = SIMULATED
    waveforms = (SINE, SQUARE)

    def __init__(self, seed: int = 3):
        self._rng = np.random.default_rng(seed)
        self._setting = rg.Setting(0, 1.0, 0.0)

    def set_output(self, amplitude_v, frequency_hz, waveform=SINE):
        self._setting = rg.Setting(0, frequency_hz, amplitude_v, waveform)

    def output_off(self):
        self._setting = rg.Setting(0, self._setting.frequency_hz, 0.0)

    def capture(self, sample_rate_hz, samples):
        t = np.arange(samples) / sample_rate_hz
        source = blind.source_wave(self._setting, t)
        response = LED_BENCH_PAIR.pair_voltage(source)
        noise = self._rng.normal(0.0, NOISE_V, (2, samples))
        return Capture(
            sample_rate_hz=sample_rate_hz,
            t=t,
            channels={"source": source + noise[0], "response": response + noise[1]},
            units={"t": "s", "source": "V", "response": "V"},
        )


HASH = "ab" * 32


@pytest.fixture(scope="module")
def led_run(tmp_path_factory):
    out = tmp_path_factory.mktemp("led") / "attempt-1"
    return out, blind.run(LEDBox(), out, HASH, True, CALIBRATION)


@pytest.fixture(scope="module")
def rlc_run(tmp_path_factory):
    out = tmp_path_factory.mktemp("rlc") / "attempt-1"
    box = RLCBox(blind.configuration("RLC-2"))
    return out, blind.run(box, out, HASH, True, CALIBRATION)


def test_the_led_box_is_found_at_its_port_and_outside_at_the_other(led_run):
    _out, s = led_run
    by = {x["scenario"]: x for x in s["scenarios"]}
    assert [x["scenario"] for x in s["scenarios"]] == [
        "blind-transfer",
        "blind-amplitude",
    ]
    assert by["blind-transfer"]["outcome"] == rule.OUTSIDE
    assert (by["blind-amplitude"]["outcome"], by["blind-amplitude"]["decided"]) == (
        rule.DECIDED,
        "F6",
    )
    assert s["status"] == "completed" and s["mode"] == SIMULATED
    assert all(x["withheld_probed"] == 0 for x in s["scenarios"])


def test_the_rlc_box_is_found_at_its_port(rlc_run):
    _out, s = rlc_run
    by = {x["scenario"]: x for x in s["scenarios"]}
    assert (by["blind-transfer"]["outcome"], by["blind-transfer"]["decided"]) == (
        rule.DECIDED,
        "F2",
    )
    assert by["blind-amplitude"]["outcome"] in rule.OUTCOMES


def test_the_session_records_the_hash_and_the_digests_and_no_serial(led_run):
    out, _s = led_run
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["note_sha256"] == HASH
    assert stored["registration_644"] == rg.BLIND_644_DIGEST
    assert stored["registration"] == rg.DIGEST
    assert stored["calibration"] == calibrate.digest(CALIBRATION)
    assert stored["device"]["serial"] == blind.DEVICE_ID
    assert "library" not in stored["device"]
    for path in out.rglob("*"):
        if path.is_file():
            assert SECRET not in path.read_text(encoding="utf-8", errors="replace"), (
                path
            )


def test_each_scenario_has_its_export_with_the_drivers_mode(led_run):
    out, s = led_run
    for x in s["scenarios"]:
        d = out / x["scenario"]
        for name in ("raw.csv", "run.json", "report.md", "evidence.json"):
            assert (d / name).is_file(), name
        data = json.loads((d / "run.json").read_text())
        assert {seg["mode"] for seg in data["segments"]} == {SIMULATED}
        assert data["seed"] is None
        assert "simulated" in (d / "report.md").read_text()


def test_the_private_part_holds_no_truth(monkeypatch, tmp_path):
    seen = []

    def spy(scenario, private, *args, **kwargs):
        seen.append(private)
        raise InterlockOpen("stopped by the test")

    monkeypatch.setattr(blind, "run_session", spy)
    with pytest.raises(InterlockOpen):
        blind.run(LEDBox(), tmp_path / "a", HASH, True, CALIBRATION)
    assert seen and all(p.truth is None for p in seen)


def test_without_the_confirmation_the_output_stays_off(tmp_path):
    out = tmp_path / "attempt"
    with pytest.raises(InterlockOpen):
        blind.run(LEDBox(), out, HASH, False, CALIBRATION)
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed" and "box-connected" in stored["reason"]


class FailingBox(LEDBox):
    """The LED box whose device is lost at its fifth capture."""

    def __init__(self):
        super().__init__()
        self.captures = 0
        self.offs = 0

    def capture(self, sample_rate_hz, samples):
        self.captures += 1
        if self.captures == 5:
            raise Refused("the device was lost")
        return super().capture(sample_rate_hz, samples)

    def output_off(self):
        self.offs += 1
        super().output_off()


def test_a_device_error_ends_the_attempt_and_switches_the_output_off(tmp_path):
    out = tmp_path / "attempt"
    box = FailingBox()
    with pytest.raises(Refused, match="the device was lost"):
        blind.run(box, out, HASH, True, CALIBRATION)
    assert box.captures == 5  # the session did not measure on
    assert box.offs >= 1 and box._setting.amplitude_v == 0.0
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed" and "the device was lost" in stored["reason"]
    assert stored["scenarios"] == []


def test_an_attempt_needs_an_empty_directory_and_a_hash(tmp_path):
    (tmp_path / "used").mkdir()
    (tmp_path / "used" / "x").write_text("x")
    with pytest.raises(ValueError, match="not empty"):
        blind.run(LEDBox(), tmp_path / "used", HASH, True, CALIBRATION)
    with pytest.raises(ValueError, match="64 hexadecimal"):
        blind.run(LEDBox(), tmp_path / "new", "abc", True, CALIBRATION)


class LostBox(FailingBox):
    """The failing box whose device no longer answers: after the lost
    capture its stop fails as the live adapter's does ("did not confirm")."""

    def __init__(self):
        super().__init__()
        self.closed = 0

    def output_off(self):
        self.offs += 1
        if self.captures >= 5:
            raise Refused("the generator did not confirm the stop: lost")
        super().output_off()

    def close(self):  # as the live adapter: a lost device counts as closed
        self.closed += 1
        with contextlib.suppress(Refused):
            self.output_off()


def test_a_lost_device_keeps_the_attempt_with_its_reason(tmp_path):
    out = tmp_path / "attempt"
    box = LostBox()
    with pytest.raises(Refused, match="the device was lost"):
        blind.run(box, out, HASH, True, CALIBRATION)
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed" and "the device was lost" in stored["reason"]
    assert "did not confirm the stop" in stored["output_off_error"]


class StopLostBox(LEDBox):
    """The LED box whose device is lost at the stop of W1 inside a
    development call (``in_call`` is set by the test while the allowlist
    runs a tool): that stop fails as the live adapter's does, and every
    later operation of the device fails too."""

    def __init__(self):
        super().__init__()
        self.in_call = False
        self.lost = False
        self.excites_after = 0

    def set_output(self, amplitude_v, frequency_hz, waveform=SINE):
        if self.lost:
            self.excites_after += 1
            raise Refused("the device was lost later")
        super().set_output(amplitude_v, frequency_hz, waveform)

    def capture(self, sample_rate_hz, samples):
        if self.lost:
            raise Refused("the device was lost later")
        return super().capture(sample_rate_hz, samples)

    def output_off(self):
        if self.lost or self.in_call:
            self.lost = True
            raise Refused("the generator did not confirm the stop: lost")
        super().output_off()


def test_a_failed_stop_in_a_development_call_ends_the_attempt(monkeypatch, tmp_path):
    from pbc.agents import tools

    box = StopLostBox()
    refused = []
    dispatch = tools.Allowlist.dispatch

    def watched(self, call):
        box.in_call = True
        try:
            result = dispatch(self, call)
        finally:
            box.in_call = False
        if not result.ok:
            refused.append(result.content["error"])
        return result

    monkeypatch.setattr(tools.Allowlist, "dispatch", watched)
    out = tmp_path / "attempt"
    with pytest.raises(Refused, match="did not confirm the stop"):
        blind.run(box, out, HASH, True, CALIBRATION)
    assert box.lost and box.excites_after == 0  # ended at once, no call more
    assert refused == []  # the failed stop is not a refused call
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed"
    assert "did not confirm the stop" in stored["reason"]
    assert "did not confirm the stop" in stored["output_off_error"]


def test_any_error_ends_the_attempt_with_its_reason(monkeypatch, tmp_path):
    def broken(*args, **kwargs):
        raise ZeroDivisionError("a fault of the product")

    monkeypatch.setattr(blind, "run_session", broken)
    out = tmp_path / "attempt"
    box = LEDBox()
    with pytest.raises(ZeroDivisionError):
        blind.run(box, out, HASH, True, CALIBRATION)
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed" and "a fault of the product" in stored["reason"]
    assert "output_off_error" not in stored and box._setting.amplitude_v == 0.0


def _session_args(out, sha=HASH, results=REGISTERED):
    return [
        "blind-session",
        "--registration",
        "644",
        "--out",
        str(out),
        "--note-sha256",
        sha,
        "--box-connected",
        "--results",
        str(results),
    ]


def test_the_session_command_closes_a_lost_device(monkeypatch, tmp_path, capsys):
    from pbc.instruments import analog_discovery

    box = LostBox()
    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", lambda: box)
    out = tmp_path / "attempt"
    assert main(_session_args(out)) == 1
    assert box.closed == 1
    assert "the attempt ended: the device was lost" in capsys.readouterr().err
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["status"] == "failed" and "the device was lost" in stored["reason"]


def test_the_session_command_checks_its_inputs_before_the_device(
    monkeypatch, tmp_path, capsys
):
    from pbc.instruments import analog_discovery

    def never():
        raise AssertionError("the device was opened")

    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", never)
    used = tmp_path / "used"
    used.mkdir()
    (used / "x").write_text("x")
    cases = [
        (_session_args(tmp_path / "a", sha="abc"), "64 hexadecimal"),
        (_session_args(used), "not empty"),
        (_session_args(tmp_path / "b", results=tmp_path / "none"), "calibration.json"),
    ]
    for argv, message in cases:
        assert main(argv) == 1
        err = capsys.readouterr().err
        assert err.startswith("no session: ") and message in err, err
    assert not (tmp_path / "a").exists() and not (tmp_path / "b").exists()


class LiveLEDBox(LEDBox):
    """The LED box declared live, so that the session takes the device's
    rails, the route the Analog Discovery 3 takes."""

    mode = LIVE


def test_a_live_driver_is_read_with_the_devices_rails(monkeypatch, tmp_path):
    seen = {"session": [], "space": []}

    def spy(name, original):
        def read(capture, setting, port, *rails):
            seen[name].append(rails)
            return original(capture, setting, port, *rails)

        return read

    monkeypatch.setattr(session, "read_capture", spy("session", session.read_capture))
    monkeypatch.setattr(space, "read_capture", spy("space", space.read_capture))
    out = tmp_path / "attempt"
    s = blind.run(LiveLEDBox(), out, HASH, True, CALIBRATION)
    assert s["mode"] == LIVE
    for name in ("session", "space"):
        assert seen[name], name  # development and withheld captures were read
        assert all(r == (LIVE_RAILS,) for r in seen[name]), name


def test_the_defaults_of_the_session_keep_the_registered_route():
    """C2a on the default route (no bench, rails, or assumptions passed)
    recomputes its committed entry in results/registered/controls.json."""
    run = {r.key: r for r in controls.all_runs()}["C2a"]
    data = json.loads(CALIBRATION.read_text(encoding="utf-8"))
    stored_controls = json.loads((REGISTERED / controls.FILE).read_text())
    entry = next(e for e in stored_controls["entries"] if e["key"] == run.key)
    th = calibrate.thresholds(run.scenario, data)
    seed = run.seeds[0]
    result = controls.session_of(run, seed, th, stored_controls["calibration"])
    stored = next(x for x in entry["sessions"] if x["seed"] == seed)
    summary = result.summary()
    for key in ("outcome", "decided", "tie_group", "label", "readings"):
        assert summary[key] == stored[key], key
    assert summary["withheld_passed"] == stored["withheld_passed"]
    assert "seeded generator" in " ".join(result.ledger.record.assumptions)


# -- B.7 (4) and B.8: the reveal and the comparison ------------------------------------

DEC, OUT_, TIE, INC = (
    rule.DECIDED,
    rule.OUTSIDE,
    rule.NOT_DISTINGUISHABLE,
    rule.INCONCLUSIVE,
)


@pytest.mark.parametrize(
    "scenario,kind,outcome,decided,judged",
    [
        ("blind-transfer", "series-rlc", DEC, "F2", "correct"),
        ("blind-transfer", "series-rlc", DEC, "F1", "wrong"),
        ("blind-transfer", "series-rlc", TIE, None, "wrong"),
        ("blind-transfer", "series-rlc", OUT_, None, blind.NEITHER),
        ("blind-transfer", "series-rlc", INC, None, blind.NEITHER),
        ("blind-transfer", "led-pair", OUT_, None, "correct"),
        ("blind-transfer", "led-pair", DEC, "F2", "wrong"),
        ("blind-transfer", "led-pair", TIE, None, "wrong"),
        ("blind-transfer", "led-pair", INC, None, blind.NEITHER),
        ("blind-amplitude", "led-pair", DEC, "F6", "correct"),
        ("blind-amplitude", "led-pair", DEC, "F0", "wrong"),
        ("blind-amplitude", "led-pair", TIE, None, "wrong"),
        ("blind-amplitude", "led-pair", OUT_, None, blind.NEITHER),
        ("blind-amplitude", "series-rlc", OUT_, None, "correct"),
        ("blind-amplitude", "series-rlc", DEC, "F0", "wrong"),
        ("blind-amplitude", "series-rlc", INC, None, blind.NEITHER),
    ],
)
def test_every_cell_of_b8(scenario, kind, outcome, decided, judged):
    assert blind.judge(scenario, kind, outcome, decided) == judged


@pytest.mark.parametrize(
    "transfer,amplitude,named",
    [
        ((DEC, "F2"), (OUT_, None), "series-rlc"),
        ((DEC, "F2"), (DEC, "F0"), "series-rlc"),
        ((DEC, "F2"), (DEC, "F6"), None),
        ((OUT_, None), (DEC, "F6"), "led-pair"),
        ((DEC, "F1"), (DEC, "F6"), "led-pair"),
        ((OUT_, None), (OUT_, None), None),
        ((INC, None), (DEC, "F0"), None),
    ],
)
def test_the_type_named(transfer, amplitude, named):
    outcomes = {"blind-transfer": transfer, "blind-amplitude": amplitude}
    assert blind.named_type(outcomes) == named
    for kind in blind.TYPES:
        result = blind.compare(kind, outcomes)["blind_result"]
        if named is None:
            assert result == blind.NO_TYPE
        else:
            assert result == ("correct" if named == kind else "wrong")


def _sealed(tmp_path: Path, k1: int, k2: int = 0) -> tuple[Path, str]:
    outside = tmp_path / "sealed"
    outside.mkdir(exist_ok=True)
    path = outside / f"note-{k1}-{k2}.json"
    return path, blind.write_note(path, _note(k1, k2))


def _copy_run(source: Path, target: Path, sha: str) -> Path:
    import shutil

    shutil.copytree(source, target)
    stored = json.loads((target / blind.SESSION_FILE).read_text())
    stored["note_sha256"] = sha
    (target / blind.SESSION_FILE).write_text(json.dumps(stored))
    return target


def test_the_reveal_compares_after_both_final_evaluations(led_run, tmp_path):
    out, _s = led_run
    note, sha = _sealed(tmp_path, 1)
    session_dir = _copy_run(out, tmp_path / "run", sha)
    found = blind.reveal(session_dir, note)
    assert found["truth"]["configuration"] == "LED-1"
    c = found["comparison"]
    assert c["scenarios"]["blind-transfer"]["judged"] == "correct"
    assert c["scenarios"]["blind-amplitude"]["judged"] == "correct"
    assert (c["type_named"], c["blind_result"]) == ("led-pair", "correct")
    assert (
        json.loads((session_dir / blind.REVEAL_FILE).read_text())["note_sha256"] == sha
    )
    with pytest.raises(FileExistsError):
        blind.reveal(session_dir, note)


def test_the_reveal_of_an_rlc_reports_f2_against_the_nominal_values(rlc_run, tmp_path):
    out, _s = rlc_run
    note, sha = _sealed(tmp_path, 0, 1)  # RLC-2
    found = blind.reveal(_copy_run(out, tmp_path / "run", sha), note)
    assert found["comparison"]["scenarios"]["blind-transfer"]["judged"] == "correct"
    f2 = found["f2_against_nominal"]
    assert f2["nominal"]["f0_hz"] == pytest.approx(50_329, rel=1e-4)
    low, high = f2["frozen_f2"][0]["f0"]["interval_95"]
    assert low < f2["frozen_f2"][0]["f0"]["value"] < high
    assert math.isclose(f2["frozen_f2"][0]["f0"]["value"], 50_329, rel_tol=0.02)


def test_no_reveal_with_another_note_or_before_the_evaluations(led_run, tmp_path):
    out, _s = led_run
    note, sha = _sealed(tmp_path, 1)
    other, _ = _sealed(tmp_path, 0, 2)
    with pytest.raises(ValueError, match="not the hash posted"):
        blind.reveal(_copy_run(out, tmp_path / "a", sha), other)
    missing = _copy_run(out, tmp_path / "b", sha)
    (missing / "blind-amplitude" / "evidence.json").unlink()
    with pytest.raises(ValueError, match="no reveal before"):
        blind.reveal(missing, note)
    failed = _copy_run(out, tmp_path / "c", sha)
    stored = json.loads((failed / blind.SESSION_FILE).read_text())
    stored["status"] = "failed"
    (failed / blind.SESSION_FILE).write_text(json.dumps(stored))
    with pytest.raises(ValueError, match="a completed session"):
        blind.reveal(failed, note)
    assert not (failed / blind.REVEAL_FILE).exists()
