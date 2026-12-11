"""The blind runs' dataset (``ad3-blind-discovery-2026-12``, Issue #644
part 3, with the run of Issue #699): the committed part parses and is the
packager's output, no file holds a device serial, the sealed notes are the
ones whose hashes were posted, the replay's capture gives the recorded
reading, and the records hold the outcomes the Issues posted and the
dossier states."""

import csv
import hashlib
import json
import tomllib

import numpy as np
import pytest
import yaml

from pbc.data import REGISTRY_DIR, SAMPLES_DIR
from pbc.data import publish as packager
from pbc.data.reference import ad3_blind_discovery_2026_12 as blind
from pbc.instruments import LIVE, Capture
from pbc.products.discovery_lab import registration
from pbc.products.discovery_lab.evaluate import read_capture
from pbc.products.physics_lab.quality import rails_for

SAMPLE = SAMPLES_DIR / blind.DATASET
ROOT = SAMPLES_DIR.parents[1]
DECLARATION = ROOT / "data" / "publish" / f"{blind.DATASET}.toml"
CARD = REGISTRY_DIR / f"{blind.DATASET}.yaml"
# The DOI of the archive: a placeholder until the owner reserves it in the
# Zenodo draft; this constant, the declaration, the card, and the
# packager's files change together.
DOI = "10.5281/zenodo.NOT-YET-RESERVED"
# The hashes posted on the Issues before the sessions (the notes) and with
# run 1's outcomes (its session.json).
NOTE_644 = "1b3546af6c8c64fb7cf872ae9a3e767f057b0a4247b1ddeb37a703f63105c083"
NOTE_699 = "1e7911e21d6b00e1b7a2f64534122f08eee1265f31dfc1c90c2102c194dde2dc"
POSTED_NOTE = {"2026-12-08-blind-644": NOTE_644, "2026-12-10-blind-699": NOTE_699}
POSTED_SESSION_644 = "d915a453d178589697c9f5f89c590e65ac3e9a5a4628e53c9d91f0e3c0bb0680"
OUTSIDE = "outside the family"


def manifest() -> dict[str, dict[str, str]]:
    with (SAMPLE / packager.MANIFEST).open(encoding="utf-8") as handle:
        return {r["path"]: r for r in csv.DictReader(handle, delimiter="\t")}


def test_ad3_blind_discovery_2026_12_sample_parses():
    """The two runs in the declaration's order, each live and completed on
    AD3-001, with its reveal and note; each scenario's committed files; the
    one raw capture of the declared rule."""
    declared = tomllib.loads(DECLARATION.read_text(encoding="utf-8"))
    assert list(blind.RUNS) == declared["exports"]["names"]
    assert sorted(p.name for p in (SAMPLE / blind.EXPORTS).iterdir()) == list(
        blind.RUNS
    )
    for run in blind.RUNS:
        record = blind.session(SAMPLE, run)
        assert record["issue"] == blind.ISSUES[run]
        assert record["mode"] == "live" and record["status"] == "completed"
        assert record["device"]["serial"] == blind.DEVICE_ID
        assert record["strategy"] == "S3"
        assert [s["scenario"] for s in record["scenarios"]] == list(blind.SCENARIOS)
        top = sorted(p.name for p in blind.run_dir(SAMPLE, run).iterdir())
        assert top == sorted(
            [*blind.SCENARIOS, blind.NOTES[run], blind.REVEAL, blind.SESSION]
        )
        for scenario in blind.SCENARIOS:
            folder = blind.run_dir(SAMPLE, run) / scenario
            data = blind.scenario_run(SAMPLE, run, scenario)
            assert {s["mode"] for s in data["segments"]} == {"live"}
            assert {s["device"]["serial"] for s in data["segments"]} == {
                blind.DEVICE_ID
            }
            evidence = json.loads((folder / blind.EVIDENCE).read_text(encoding="utf-8"))
            assert evidence["record"]["environment"]["system"] == "Darwin"
            frozen = [f["candidate"] for f in data["frozen"]]
            expected = [blind.EVIDENCE, blind.REPORT, blind.RUN]
            expected += [f"candidate-{c}.json" for c in frozen]
            if (run, scenario) == (blind.SAMPLE_RUN, blind.SAMPLE_SCENARIO):
                expected.append(blind.RAW)
            assert sorted(p.name for p in folder.iterdir()) == sorted(expected)
    rows = blind.raw_rows(SAMPLE, blind.SAMPLE_RUN, blind.SAMPLE_SCENARIO)
    assert {r["record"] for r in rows} == {blind.SAMPLE_RECORD}
    assert len(rows) == 513
    assert {(r["segment"], r["waveform"], r["node"]) for r in rows} == {
        ("development", "sine", "out")
    }


def test_the_manifest_and_the_card_list_every_committed_file():
    """MANIFEST.tsv (the packager's) and the card's samples name the same
    files with the same sizes and SHA-256 values as the files committed; the
    one changed file is the raw subset (the blind session's ledger records
    no digest of raw.csv, so its original's SHA-256 is MANIFEST.tsv's)."""
    listed = manifest()
    card = yaml.safe_load(CARD.read_text(encoding="utf-8"))
    files = {
        p.relative_to(SAMPLE).as_posix(): p.read_bytes()
        for p in SAMPLE.rglob("*")
        if p.is_file()
    }
    assert set(listed) == set(files) - {packager.MANIFEST}
    assert {s["path"] for s in card["samples"]} == set(files)
    for sample in card["samples"]:
        data = files[sample["path"]]
        assert sample["bytes"] == len(data)
        assert sample["sha256"] == hashlib.sha256(data).hexdigest()
    for path, row in listed.items():
        assert int(row["bytes"]) == len(files[path])
        assert row["sha256"] == hashlib.sha256(files[path]).hexdigest()
    raw = f"{blind.EXPORTS}/{blind.SAMPLE_RUN}/{blind.SAMPLE_SCENARIO}/{blind.RAW}"
    assert {p for p, r in listed.items() if r["original_sha256"]} == {raw}
    readme = (SAMPLE / packager.README).read_text(encoding="utf-8")
    assert card["archive"]["sha256"] in readme
    assert str(card["archive"]["bytes"]) in readme


def test_no_committed_file_holds_a_device_serial():
    """The pilot's committed run record holds the device's serial (left as
    it is by the owner's decision); this dataset's files never do. The
    serial is read from that record, not written here."""
    pilot = json.loads(
        (SAMPLES_DIR / "ad3-rlc-pilot" / "capacitor" / "run.json").read_text()
    )
    serial = pilot["run"]["device"]["serial"].encode()
    assert serial
    for path in [*SAMPLE.rglob("*"), DECLARATION, CARD]:
        if path.is_file():
            assert serial not in path.read_bytes(), path.name


def test_the_archive_doi_is_the_same_everywhere():
    """The declaration, the files the packager makes from it, and the card
    carry the same DOI (a placeholder until the owner reserves it)."""
    declared = tomllib.loads(DECLARATION.read_text(encoding="utf-8"))
    assert declared["dataset"]["doi"] == DOI
    assert DOI in CARD.read_text(encoding="utf-8")
    for name in (packager.README, packager.CITATION):
        assert DOI in (SAMPLE / name).read_text(encoding="utf-8")


def test_the_notes_are_the_sealed_ones_and_the_reveals_read_them():
    """Each note's SHA-256 is the hash posted before its session and the one
    session.json and reveal.json record; the reveal holds the note's content;
    run 1's session.json is the file whose hash was posted with its
    outcomes; every registration digest is the one the product holds."""
    for run in blind.RUNS:
        assert blind.note_sha256(SAMPLE, run) == POSTED_NOTE[run]
        assert blind.session(SAMPLE, run)["note_sha256"] == POSTED_NOTE[run]
        shown = blind.reveal(SAMPLE, run)
        assert shown["note_sha256"] == POSTED_NOTE[run]
        assert shown["note"] == json.loads(blind.note_bytes(SAMPLE, run))
        record = blind.session(SAMPLE, run)
        assert record["registration"] == registration.DIGEST
        assert record["registration_644"] == registration.BLIND_644_DIGEST
    assert blind.session(SAMPLE, blind.RUNS[1])["registration_699"] == (
        registration.BLIND_699_DIGEST
    )
    session = blind.run_dir(SAMPLE, blind.RUNS[0]) / blind.SESSION
    assert hashlib.sha256(session.read_bytes()).hexdigest() == POSTED_SESSION_644
    truth = {run: blind.reveal(SAMPLE, run)["truth"] for run in blind.RUNS}
    assert truth[blind.RUNS[0]]["configuration"] == "LED-1"
    assert truth[blind.RUNS[0]]["type"] == "led-pair"
    assert truth[blind.RUNS[1]]["configuration"] == "RLC-5"
    assert truth[blind.RUNS[1]]["values"] == {"C": 4.7e-09, "L": 0.001, "R_L": 51.0}


def test_the_replay_of_the_sampled_capture_gives_the_recorded_reading():
    """The committed capture (m001 of run 1's blind-transfer), read by the
    product's reader with the device's rails, gives the first development
    reading run.json records, values and standard errors to 1e-9 relative
    (the live run read the device's samples, the replay raw.csv's 12
    significant digits)."""
    rows = blind.raw_rows(SAMPLE, blind.SAMPLE_RUN, blind.SAMPLE_SCENARIO)
    t = [float(r["t_s"]) for r in rows]
    capture = Capture(
        (len(t) - 1) / (t[-1] - t[0]),
        np.array(t),
        {
            "source": np.array([float(r["source_v"]) for r in rows]),
            "response": np.array([float(r["response_v"]) for r in rows]),
        },
        {"t": "s", "source": "V", "response": "V"},
    )
    data = blind.scenario_run(SAMPLE, blind.SAMPLE_RUN, blind.SAMPLE_SCENARIO)
    first = data["development"][0]
    setting = registration.Setting(**first["setting"])
    assert setting.frequency_hz == float(rows[0]["frequency_hz"])
    assert setting.amplitude_v == float(rows[0]["amplitude_v"])
    measured = read_capture(capture, setting, registration.TRANSFER, rails_for(LIVE))
    assert measured.note == "read"
    assert list(measured.values) == pytest.approx(first["values"], rel=1e-9)
    assert list(measured.ses) == pytest.approx(first["ses"], rel=1e-9)


def frozen(run: str, scenario: str) -> dict:
    (entry,) = blind.outcomes(SAMPLE, run)[scenario]["frozen"]
    return entry


def test_the_recorded_outcomes_are_the_ones_posted_on_the_issues():
    """Both scenarios of both runs ended outside the family, with no refused
    call and no withheld setting probed; the frozen candidates and their
    withheld evaluations; the comparison of each reveal."""
    for run in blind.RUNS:
        found = blind.outcomes(SAMPLE, run)
        for scenario in blind.SCENARIOS:
            entry = found[scenario]
            assert entry["outcome"] == OUTSIDE and entry["decided"] is None
            assert entry["refused_calls"] == 0 and entry["withheld_probed"] == 0
            assert entry["withheld_category"] == "failed"
        assert found[blind.TRANSFER]["readings"] == 24
        assert found[blind.AMPLITUDE]["readings"] == 14
    # Run 1 (Issue #644): F2 at the upper edge of its box, F0.
    f2 = frozen(blind.RUNS[0], blind.TRANSFER)
    assert f2["candidate"] == "F2" and f2["dof"] == 46
    assert f2["chi2"] == pytest.approx(1.05e6, rel=0.005)
    assert f2["parameters"]["f0"]["value"] == pytest.approx(200_000.0)
    assert f2["parameters"]["Q"]["value"] == pytest.approx(10.0)
    f0 = frozen(blind.RUNS[0], blind.AMPLITUDE)
    assert f0["candidate"] == "F0" and f0["dof"] == 27
    assert f0["chi2"] == pytest.approx(2.47e4, rel=0.005)
    comparison = blind.reveal(SAMPLE, blind.RUNS[0])["comparison"]
    assert comparison["blind_result"] == "no type named"
    assert comparison["scenarios"][blind.TRANSFER]["judged"] == "correct"
    assert (
        comparison["scenarios"][blind.AMPLITUDE]["judged"]
        == "neither correct nor wrong"
    )
    # Run 2 (Issue #699): F2 at 67.01 kHz and Q 1.878, F0 at 22.06 kohm.
    f2 = frozen(blind.RUNS[1], blind.TRANSFER)
    assert f2["candidate"] == "F2" and f2["dof"] == 46
    assert round(f2["chi2"]) == 85_896
    assert f2["parameters"]["f0"]["value"] / 1e3 == pytest.approx(67.01, abs=0.005)
    assert f2["parameters"]["Q"]["value"] == pytest.approx(1.878, abs=0.0005)
    f0 = frozen(blind.RUNS[1], blind.AMPLITUDE)
    assert f0["candidate"] == "F0" and f0["dof"] == 27
    assert round(f0["chi2"]) == 18_215
    assert f0["parameters"]["R"]["value"] / 1e3 == pytest.approx(22.06, abs=0.005)
    shown = blind.reveal(SAMPLE, blind.RUNS[1])
    assert shown["judgement"]["result"] == "no decision"
    assert shown["judgement"]["amplitude"]["judged"] == "correct"
    assert shown["comparison_644"]["blind_result"] == "no type named"
    nominal = shown["f2_against_nominal"]["nominal"]
    assert nominal["f0_hz"] / 1e3 == pytest.approx(73.41, abs=0.005)
    assert nominal["q"] == pytest.approx(3.05, abs=0.005)
    assert f2["parameters"]["f0"]["value"] / nominal["f0_hz"] == pytest.approx(
        0.913, abs=5e-4
    )
    assert f2["parameters"]["Q"]["value"] / nominal["q"] == pytest.approx(
        0.615, abs=5e-4
    )


def test_the_settings_are_the_registered_cadence():
    """The dossier's cadence: per run, 24 development sines of 1 V from 1 to
    80 kHz, 6 withheld sines from 90 to 200 kHz and 2 withheld square waves
    at 5 and 12.5 kHz; 14 development amplitudes from 0.2 to 1.6 V at 1 kHz
    and 4 withheld from 1.7 to 2.0 V."""
    for run in blind.RUNS:
        transfer = blind.readings(SAMPLE, run, blind.TRANSFER)
        development = [r for r in transfer if not r.withheld]
        assert len(development) == 24
        assert {(r.waveform, r.amplitude_v) for r in development} == {("sine", 1.0)}
        assert min(r.frequency_hz for r in development) >= 1e3
        assert max(r.frequency_hz for r in development) <= 80e3
        withheld = [r for r in transfer if r.withheld]
        sines = sorted(r.frequency_hz for r in withheld if r.waveform == "sine")
        assert (
            len(sines) == 6 and sines[0] == 90e3 and sines[-1] == pytest.approx(200e3)
        )
        squares = sorted(r.frequency_hz for r in withheld if r.waveform == "square")
        assert squares == [5e3, 12.5e3]
        amplitude = blind.readings(SAMPLE, run, blind.AMPLITUDE)
        assert {r.frequency_hz for r in amplitude} == {1e3}
        development = sorted(r.amplitude_v for r in amplitude if not r.withheld)
        assert len(development) == 14
        assert (development[0], development[-1]) == (0.2, 1.6)
        assert sorted(r.amplitude_v for r in amplitude if r.withheld) == [
            1.7,
            1.8,
            1.9,
            2.0,
        ]
