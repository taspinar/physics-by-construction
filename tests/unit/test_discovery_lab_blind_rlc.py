"""The second live blind run of the System Discovery Lab (Issue #699),
series RLC boxes only: the registration's copy and the unchanged
registration of Issue #644, the lot over RLC-1 to RLC-6 and its note
(C.2), the session under this registration (C.3), the judgement fixed
before the lot (C.5) on simulated sessions for an accepted F2, a wrong
decision, and "outside the family", and the reveal. No test opens a
device; the stand-in boxes are simulated and say so."""

import hashlib
import json
import math
import shutil
from collections import Counter
from pathlib import Path

import pytest

from pbc.electromagnetism.networks import OUT
from pbc.instruments import SIMULATED, SINE, SQUARE
from pbc.instruments.simulated import SimulatedNetworkBench
from pbc.products.discovery_lab import blind, blind_rlc, rule
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.__main__ import main
from pbc.products.discovery_lab.family import truth_network

ROOT = Path(__file__).parents[2]
PLAN = ROOT / ".agents/plans/699-blind-rlc-second-run.md"
CALIBRATION = ROOT / "products/discovery-lab/results/registered/calibration.json"
# The digest of Issue #644's registration as revised on 2026-12-08, the one
# this registration uses by reference.
REVISED_644 = "d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f"
# F140's pilot circuit measured apart (C.4 (3)): R_L is the coil's loss
# near the resonance.
PILOT = {"R_L": 63.0, "L": 0.861e-3, "C": 14.55e-9}
HASH = "cd" * 32


def _flat(text: str) -> str:
    return " ".join(text.split())


# -- the registration ------------------------------------------------------------------


def test_the_copy_matches_its_digest_and_the_plan():
    copied = (ROOT / rg.BLIND_699_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.BLIND_699_DIGEST
    text = copied.decode()
    assert rg.BLIND_644_DIGEST in text and rg.DIGEST in text
    assert rg.BLIND_699_DIGEST not in (rg.DIGEST, rg.BLIND_644_DIGEST)
    if PLAN.is_file():
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- registration-699:begin -->\n")
        end = lines.index("<!-- registration-699:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        assert rg.BLIND_699_DIGEST in "".join(lines[end:])


def test_the_registration_of_issue_644_is_unchanged():
    assert rg.BLIND_644_DIGEST == REVISED_644
    copied = (ROOT / rg.BLIND_644_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == REVISED_644
    assert blind.UNDER_644.digests() == {"registration_644": REVISED_644}
    assert blind.UNDER_644.issue == 644
    assert blind.UNDER_644.assumptions == blind.ASSUMPTIONS


def test_the_registration_states_the_windows_and_the_lot_as_the_code_holds_them():
    text = _flat((ROOT / rg.BLIND_699_FILE).read_text(encoding="utf-8"))
    f0_low, f0_high = blind_rlc.F0_WINDOW
    q_low, q_high = blind_rlc.Q_WINDOW
    assert f"{f0_low:.2f} <= f0*/f0_nom <= {f0_high:.2f}" in text
    assert f"{q_low:.2f} <= Q*/Q_nom <= {q_high:.2f}" in text
    assert "one of RLC-1 to RLC-6, probability 1/6 each" in text
    assert "The LED pair is not in the lot." in text
    for result in blind_rlc.RESULTS:
        assert f'"{result}":' in text, result
    assert "--registration 699" in text


def test_the_pilot_of_c4_lies_in_the_windows_of_rlc_2():
    """C.4 (3) and C.5 (a): the pilot's parts give 0.89 f0_nom and 0.47
    Q_nom of RLC-2, inside both windows; neighbouring nominal f0 lie
    further apart than the f0 window's half width."""
    text = _flat((ROOT / rg.BLIND_699_FILE).read_text(encoding="utf-8"))
    rlc2 = blind_rlc.configuration("RLC-2")
    f0 = 1 / (2 * math.pi * math.sqrt(PILOT["L"] * PILOT["C"]))
    q = math.sqrt(PILOT["L"] / PILOT["C"]) / (rg.SERIES_RESISTANCE_OHM + PILOT["R_L"])
    assert f"f0 {f0 / 1e3:.1f} kHz ({f0 / rlc2.f0_hz:.2f} times" in text
    assert f"({1.50 / rlc2.q_nominal:.2f} times the nominal 3.16)" in text
    a = blind_rlc.agreement(f0, q, rlc2)
    assert a["f0_agrees"] and a["q_agrees"]
    gap = (
        blind_rlc.configuration("RLC-2").f0_hz / blind_rlc.configuration("RLC-3").f0_hz
    )
    assert f"lie {100 * (gap - 1):.0f} % apart" in text
    assert blind_rlc.F0_WINDOW[1] - 1 > (gap - 1) / 2  # wider than half the gap


# -- C.2: the lot and the note ---------------------------------------------------------


def _note(k: int) -> bytes:
    return blind_rlc.draw(lambda n: k, lambda n: bytes(range(n)), lambda: "t")


def test_the_lot_reaches_the_six_rlc_configurations_and_only_them():
    seen = {}
    for k in range(6):
        note, chosen = blind_rlc.read_note(_note(k))
        assert note["type"] == blind.SERIES_RLC
        seen[chosen.key] = note["lots"]
    assert list(seen) == [f"RLC-{n}" for n in range(1, 7)]
    assert seen["RLC-4"] == {"configuration": 3}
    assert blind.LED_CONFIGURATION not in blind_rlc.CONFIGURATIONS


def test_the_default_lot_draws_each_configuration_with_equal_chances():
    drawn = Counter(json.loads(blind_rlc.draw())["configuration"] for _ in range(3000))
    assert set(drawn) == {c.key for c in blind_rlc.CONFIGURATIONS}
    assert all(abs(n - 500) < 150 for n in drawn.values()), drawn  # about 7 SD


def test_the_note_holds_a_salt_of_256_bits_and_this_registrations_digest():
    note = json.loads(blind_rlc.draw())
    assert len(bytes.fromhex(note["salt"])) * 8 == 256
    assert (note["issue"], note["registration"]) == (699, rg.BLIND_699_DIGEST)
    assert note["schema"] == blind.NOTE_SCHEMA


def test_a_note_is_refused_under_the_wrong_registration():
    led_note = blind.draw(lambda n: 1, lambda n: bytes(range(n)), lambda: "t")
    rlc_note_644 = blind.draw(lambda n: 0, lambda n: bytes(range(n)), lambda: "t")
    for note in (led_note, rlc_note_644):
        with pytest.raises(ValueError, match="the Issue, the registration's digest"):
            blind_rlc.read_note(note)
    with pytest.raises(ValueError, match="the Issue, the registration's digest"):
        blind.read_note(_note(1))


@pytest.mark.parametrize(
    "change",
    [
        {"salt": "ab" * 15},
        {"registration": "0" * 64},
        {"configuration": "LED-1", "type": "led-pair", "values": {}},
        {"configuration": "RLC-9"},
        {"values": {"R_L": 0.0, "L": 1e-3, "C": 1e-9}},
        {"lots": {"type": 0, "configuration": 1}},
        {"type": "led-pair"},
    ],
)
def test_a_note_not_as_registered_is_refused(change):
    note = json.loads(_note(1)) | change
    with pytest.raises(ValueError, match="does not hold"):
        blind_rlc.read_note(json.dumps(note).encode())


def test_the_lot_command_takes_its_registration_and_prints_only_the_hash(
    tmp_path, capsys
):
    path = tmp_path / "note.json"
    with pytest.raises(SystemExit):
        main(["blind-lot", "--note", str(path)])  # no default registration
    assert not path.exists()
    capsys.readouterr()
    assert main(["blind-lot", "--registration", "699", "--note", str(path)]) == 0
    assert (
        capsys.readouterr().out == hashlib.sha256(path.read_bytes()).hexdigest() + "\n"
    )
    _note_read, chosen = blind_rlc.read_note(path.read_bytes())
    assert chosen in blind_rlc.CONFIGURATIONS
    with pytest.raises(SystemExit):
        main(["blind-lot", "--registration", "700", "--note", str(tmp_path / "x")])


def test_the_configurations_command_shows_the_lot_of_its_registration(capsys):
    assert main(["blind-configurations", "--registration", "699"]) == 0
    shown = capsys.readouterr().out
    assert "LED-1" not in shown and "RLC-6" in shown
    assert main(["blind-configurations", "--registration", "644"]) == 0
    assert "LED-1" in capsys.readouterr().out


# -- C.3: the session on simulated stand-in boxes --------------------------------------


class NetworkBox:
    """A simulated box of a network read at OUT, with a stand-in identity."""

    mode = SIMULATED
    waveforms = (SINE, SQUARE)

    def __init__(self, kind: str, values: dict[str, float], node: str = OUT):
        self._bench = SimulatedNetworkBench(truth_network(kind, values), node, 5)

    def identity(self):
        return {"device": "stand-in, simulated", "serial": "NEVER-WRITTEN"}

    def set_output(self, amplitude_v, frequency_hz, waveform=SINE):
        self._bench.set_output(amplitude_v, frequency_hz, waveform)

    def output_off(self):
        self._bench.output_off()

    def capture(self, sample_rate_hz, samples):
        return self._bench.capture(sample_rate_hz, samples)


def _session(factory, name: str, box: NetworkBox) -> Path:
    out = factory.mktemp(name) / "attempt-1"
    blind_rlc.run(box, out, HASH, True, CALIBRATION)
    return out


@pytest.fixture(scope="module")
def pilot_run(tmp_path_factory):
    """F2 accepted: the pilot's measured parts, a series RLC."""
    return _session(tmp_path_factory, "pilot", NetworkBox(blind.SERIES_RLC, PILOT))


@pytest.fixture(scope="module")
def rc_run(tmp_path_factory):
    """A wrong decision: an RC low-pass box, decided for F1."""
    box = NetworkBox("rc-lowpass", {"R1": 1e3, "C": 10e-9})
    return _session(tmp_path_factory, "rc", box)


@pytest.fixture(scope="module")
def tank_run(tmp_path_factory):
    """Outside the family: a parallel tank behind R_s, read across it."""
    box = NetworkBox("parallel-tank", {"L": 1e-3, "C": 10e-9}, "terminal")
    return _session(tmp_path_factory, "tank", box)


def test_the_session_records_both_registrations(pilot_run):
    stored = json.loads((pilot_run / blind.SESSION_FILE).read_text())
    assert stored["issue"] == 699 and stored["status"] == "completed"
    assert stored["registration_699"] == rg.BLIND_699_DIGEST
    assert stored["registration_644"] == rg.BLIND_644_DIGEST
    assert stored["registration"] == rg.DIGEST
    assert [s["scenario"] for s in stored["scenarios"]] == [
        blind_rlc.TRANSFER,
        blind_rlc.AMPLITUDE,
    ]
    for s in stored["scenarios"]:
        run = json.loads((pilot_run / s["scenario"] / "run.json").read_text())
        assert run["registration_699"] == rg.BLIND_699_DIGEST
        assert run["registration_644"] == rg.BLIND_644_DIGEST
        report = (pilot_run / s["scenario"] / "report.md").read_text()
        assert report.startswith("# System Discovery Lab, the blind run of Issue #699")
        assert f"Registration of Issue #699: `{rg.BLIND_699_DIGEST[:16]}`" in report
        assert f"Registration of Issue #644: `{rg.BLIND_644_DIGEST[:16]}`" in report
    evidence = json.loads(
        (pilot_run / blind_rlc.TRANSFER / "evidence.json").read_text()
    )
    assert "Issue #699" in json.dumps(evidence)


class ClosingBox(NetworkBox):
    """The pilot's box as the live command opens it, counting its closes."""

    def __init__(self):
        super().__init__(blind.SERIES_RLC, PILOT)
        self.closed = 0

    def close(self):
        self.closed += 1


def test_the_session_command_runs_the_second_registration(
    monkeypatch, tmp_path, capsys
):
    """The live command under 699 dispatches to blind_rlc.run, not blind.run:
    a wrong dispatch would only show at the reveal, after the attempt."""
    from pbc.instruments import analog_discovery

    box = ClosingBox()
    monkeypatch.setattr(analog_discovery, "AnalogDiscovery3", lambda: box)
    out = tmp_path / "attempt"
    argv = [
        "blind-session",
        "--registration",
        "699",
        "--out",
        str(out),
        "--note-sha256",
        HASH,
        "--box-connected",
        "--results",
        str(CALIBRATION.parent),
    ]
    assert main(argv) == 0
    assert box.closed == 1
    assert "under the registration of Issue #699" in capsys.readouterr().out
    stored = json.loads((out / blind.SESSION_FILE).read_text())
    assert stored["issue"] == 699 and stored["status"] == "completed"
    assert stored["registration_699"] == rg.BLIND_699_DIGEST
    assert [s["scenario"] for s in stored["scenarios"]] == [
        blind_rlc.TRANSFER,
        blind_rlc.AMPLITUDE,
    ]


def test_issue_644s_report_line_is_unchanged():
    data = {
        "scenario": {"name": "blind-transfer", "port": "p", "candidates": ["F1"],
                     "budget": 24},
        "strategy": "S3", "readings": 1, "calibration": "e" * 64,
        "outcome": rule.OUTSIDE, "frozen": [], "withheld_probed": 0,
    }  # fmt: skip
    text = blind._report(data, SIMULATED)
    assert text.startswith("# System Discovery Lab, the blind run of Issue #644:")
    assert (
        f"- Registration of Issue #644: `{rg.BLIND_644_DIGEST[:16]}`; F148's:"
        f" `{rg.DIGEST[:16]}`; calibration file `{'e' * 16}`"
    ) in text


# -- C.5: the judgement ----------------------------------------------------------------


def _sealed(tmp_path: Path, k: int) -> tuple[Path, str]:
    outside = tmp_path / "sealed"
    outside.mkdir(exist_ok=True)
    path = outside / f"note-{k}.json"
    return path, blind.write_note(path, _note(k))


def _copy_run(source: Path, target: Path, sha: str) -> Path:
    shutil.copytree(source, target)
    stored = json.loads((target / blind.SESSION_FILE).read_text())
    stored["note_sha256"] = sha
    (target / blind.SESSION_FILE).write_text(json.dumps(stored))
    return target


def _reveal(run: Path, tmp_path: Path, k: int) -> dict:
    note, sha = _sealed(tmp_path, k)
    return blind_rlc.reveal(_copy_run(run, tmp_path / f"run-{k}", sha), note)


def test_an_accepted_f2_with_the_pilots_parts_agrees_with_rlc_2(pilot_run, tmp_path):
    found = _reveal(pilot_run, tmp_path, 1)  # RLC-2
    j = found["judgement"]
    assert (j["transfer"]["outcome"], j["transfer"]["decided"]) == (rule.DECIDED, "F2")
    assert j["result"] == blind_rlc.AGREES
    star = j["f2_star"]
    assert star["f0_hz"] == pytest.approx(44_960, rel=0.02)
    assert star["q"] == pytest.approx(1.49, rel=0.05)
    assert star["f0_agrees"] and star["q_agrees"]
    assert star["consistent_configurations"] == ["RLC-2", "RLC-3", "RLC-6"]
    assert found["truth"]["configuration"] == "RLC-2"
    assert found["comparison_644"]["scenarios"][blind_rlc.TRANSFER]["judged"] == (
        "correct"
    )
    assert found["f2_against_nominal"]["frozen_f2"]
    # C.5 (c): the simulated pilot's amplitude scenario, judged by B.8 (b).
    assert j["amplitude"] == {
        "outcome": rule.OUTSIDE,
        "decided": None,
        "judged": "correct",
    }
    assert found["comparison_644"]["blind_result"] == "correct"
    # C.5 (d): every frozen candidate's withheld evaluation, F2*'s included.
    held = found["withheld"]
    transfer = held[blind_rlc.TRANSFER]["frozen"]
    assert [(f["candidate"], f["withheld_category"]) for f in transfer] == [
        ("F2", "passed")
    ]
    assert star["withheld_category"] == "passed"
    # The amplitude scenario's frozen candidate is reported as the session
    # recorded it. Its category is not asserted as a literal: it is "failed"
    # on one platform and "partly not evaluable" on another (CI runs
    # 48264273141 and 48321916041), and C.5 (d) reports it without judging.
    stored = json.loads((pilot_run / blind.SESSION_FILE).read_text())
    recorded = {s["scenario"]: s for s in stored["scenarios"]}[blind_rlc.AMPLITUDE]
    amplitude = held[blind_rlc.AMPLITUDE]["frozen"]
    assert [f["candidate"] for f in amplitude] == ["F6"]
    assert [(f["candidate"], f["withheld_category"]) for f in amplitude] == [
        (f["candidate"], f["withheld_category"]) for f in recorded["frozen"]
    ]
    assert amplitude[0]["withheld_category"] in rule.CATEGORIES


def test_an_accepted_f2_under_another_note_is_not_in_agreement(pilot_run, tmp_path):
    found = _reveal(pilot_run, tmp_path, 0)  # RLC-1: 73.41 kHz, Q_nom 4.61
    j = found["judgement"]
    assert j["result"] == blind_rlc.VALUES_DIFFER
    assert not j["f2_star"]["f0_agrees"] and j["f2_star"]["q_agrees"]


def test_a_decision_for_f1_is_wrong(rc_run, tmp_path):
    found = _reveal(rc_run, tmp_path, 1)
    j = found["judgement"]
    assert (j["transfer"]["outcome"], j["transfer"]["decided"]) == (rule.DECIDED, "F1")
    assert j["result"] == blind_rlc.WRONG and "f2_star" not in j
    # The withheld evaluation of the frozen candidates other than F2.
    assert {
        name: [(f["candidate"], f["withheld_category"]) for f in s["frozen"]]
        for name, s in found["withheld"].items()
    } == {
        blind_rlc.TRANSFER: [("F1", "passed")],
        blind_rlc.AMPLITUDE: [("F0", "passed")],
    }


def test_outside_the_family_is_no_decision(tank_run, tmp_path):
    found = _reveal(tank_run, tmp_path, 1)
    j = found["judgement"]
    assert j["transfer"]["outcome"] == rule.OUTSIDE
    assert j["result"] == blind_rlc.NO_DECISION and "f2_star" not in j
    assert found["comparison_644"]["blind_result"] == blind.NO_TYPE
    assert j["amplitude"] == {
        "outcome": rule.OUTSIDE,
        "decided": None,
        "judged": "correct",
    }
    transfer = found["withheld"][blind_rlc.TRANSFER]
    assert [(f["candidate"], f["withheld_category"]) for f in transfer["frozen"]] == [
        ("F2", "failed")
    ]


def _synthetic(outcome: str, decided: str | None, f0: float = 0.0, q: float = 0.0):
    frozen = [
        {
            "candidate": "F2",
            "parameters": {"f0": {"value": f0}, "Q": {"value": q}},
            "withheld_category": "N-0",
        }
    ]
    return {
        "scenarios": [
            {"scenario": blind_rlc.TRANSFER, "outcome": outcome, "decided": decided,
             "frozen": frozen},
            {"scenario": blind_rlc.AMPLITUDE, "outcome": rule.DECIDED,
             "decided": "F0", "frozen": []},
        ]
    }  # fmt: skip


@pytest.mark.parametrize(
    "outcome,decided,result",
    [
        (rule.DECIDED, "F1", blind_rlc.WRONG),
        (rule.NOT_DISTINGUISHABLE, None, blind_rlc.WRONG),
        (rule.OUTSIDE, None, blind_rlc.NO_DECISION),
        (rule.INCONCLUSIVE, None, blind_rlc.NO_DECISION),
    ],
)
def test_every_result_without_a_decision_for_f2(outcome, decided, result):
    c = blind_rlc.configuration("RLC-3")
    j = blind_rlc.judge(_synthetic(outcome, decided, c.f0_hz, c.q_nominal), c)
    assert j["result"] == result and "f2_star" not in j
    assert j["amplitude"]["judged"] == "wrong"  # F0 on a series RLC, B.8 (b)


@pytest.mark.parametrize(
    "f0_ratio,q_ratio,result",
    [
        (1.0, 0.5, blind_rlc.AGREES),
        (1.0, 1.2, blind_rlc.VALUES_DIFFER),
        (1.0, 0.2, blind_rlc.VALUES_DIFFER),
        (0.7, 0.5, blind_rlc.VALUES_DIFFER),
        (1.3, 0.5, blind_rlc.VALUES_DIFFER),
        (1.3, 2.0, blind_rlc.VALUES_DIFFER),
    ],
)
def test_a_decision_for_f2_is_judged_by_its_values(f0_ratio, q_ratio, result):
    c = blind_rlc.configuration("RLC-5")
    session = _synthetic(rule.DECIDED, "F2", f0_ratio * c.f0_hz, q_ratio * c.q_nominal)
    j = blind_rlc.judge(session, c)
    assert j["result"] == result
    assert j["f2_star"]["f0_ratio"] == pytest.approx(f0_ratio)
    assert j["f2_star"]["withheld_category"] == "N-0"


def test_the_windows_include_their_ends():
    for window in (blind_rlc.F0_WINDOW, blind_rlc.Q_WINDOW):
        low, high = window
        assert blind_rlc._within(low, window) and blind_rlc._within(high, window)
        assert not blind_rlc._within(math.nextafter(low, 0.0), window)
        assert not blind_rlc._within(math.nextafter(high, 2.0), window)


def test_a_decision_for_f2_needs_one_frozen_f2():
    c = blind_rlc.configuration("RLC-1")
    session = _synthetic(rule.DECIDED, "F2", c.f0_hz, c.q_nominal)
    session["scenarios"][0]["frozen"] = []
    with pytest.raises(ValueError, match="exactly one frozen F2"):
        blind_rlc.judge(session, c)


# -- C.3: the reveal's refusals --------------------------------------------------------


def test_no_reveal_under_another_registration_or_note(pilot_run, tmp_path):
    note, sha = _sealed(tmp_path, 2)
    other, _ = _sealed(tmp_path, 3)
    with pytest.raises(ValueError, match="not the hash posted"):
        blind_rlc.reveal(_copy_run(pilot_run, tmp_path / "a", sha), other)
    under_644 = _copy_run(pilot_run, tmp_path / "b", sha)
    stored = json.loads((under_644 / blind.SESSION_FILE).read_text())
    stored["issue"] = 644
    del stored["registration_699"]
    (under_644 / blind.SESSION_FILE).write_text(json.dumps(stored))
    with pytest.raises(ValueError, match="not run under the registration of #699"):
        blind_rlc.reveal(under_644, note)
    with pytest.raises(ValueError, match="does not hold the Issue"):
        blind.reveal(_copy_run(pilot_run, tmp_path / "c", sha), note)
    missing = _copy_run(pilot_run, tmp_path / "d", sha)
    (missing / blind_rlc.AMPLITUDE / "evidence.json").unlink()
    with pytest.raises(ValueError, match="no reveal before"):
        blind_rlc.reveal(missing, note)
    for d in ("b", "c", "d"):
        assert not (tmp_path / d / blind.REVEAL_FILE).exists()


def test_the_reveal_command_takes_its_registration(pilot_run, tmp_path, capsys):
    note, sha = _sealed(tmp_path, 1)
    session_dir = _copy_run(pilot_run, tmp_path / "run", sha)
    argv = ["blind-reveal", "--session", str(session_dir), "--note", str(note)]
    assert main([*argv, "--registration", "644"]) == 1
    assert "does not hold the Issue" in capsys.readouterr().err
    assert main([*argv, "--registration", "699"]) == 0
    printed = capsys.readouterr().out
    assert "the box: RLC-2; the result: agrees" in printed
    assert main([*argv, "--registration", "699"]) == 1  # written once
