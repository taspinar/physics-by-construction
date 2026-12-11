"""The LED campaigns' dataset (``ad3-led-v2-2026-12``, Issue #633's runs of
2026-12-08, declared under Issue #644 part 3): the committed part parses
and is the packager's output, the device serial is replaced everywhere, the
replay's capture gives the recorded row of the measurement table, and the
records hold the outcomes the Issue posted and the dossier states."""

import csv
import hashlib
import json
import tomllib

import numpy as np
import pytest
import yaml

from pbc.data import REGISTRY_DIR, SAMPLES_DIR
from pbc.data import publish as packager
from pbc.data.reference import ad3_led_v2_2026_12 as led
from pbc.instruments import LIVE, Capture
from pbc.products.physics_lab import led_reference
from pbc.products.physics_lab.campaign import CIRCUIT_RANGES, LED_PAIR
from pbc.products.physics_lab.quality import rails_for

SAMPLE = SAMPLES_DIR / led.DATASET
ROOT = SAMPLES_DIR.parents[1]
DECLARATION = ROOT / "data" / "publish" / f"{led.DATASET}.toml"
CARD = REGISTRY_DIR / f"{led.DATASET}.yaml"
# The DOI of the archive: a placeholder until the owner reserves it in the
# Zenodo draft; this constant, the declaration, the card, and the
# packager's files change together.
DOI = "10.5281/zenodo.NOT-YET-RESERVED"
# The commit each campaign ran on, as Issue #633 records it.
HEADS = {
    "2026-12-08-led-v2-2v0-pair1": "303ea0c7994d556ea9997016e14b81626390d613",
    "2026-12-08-led-v2-2v3-pair1": "940b39106c7a5792a81885b3bb33e1092fe871fc",
    "2026-12-08-led-v2-2v3-pair2": "10423693751642e9ac6425ea66d6c914b8fc1e6f",
}
CHECKS = ("residuals", "polarities", "even_harmonics", "held_out")


def manifest() -> dict[str, dict[str, str]]:
    with (SAMPLE / packager.MANIFEST).open(encoding="utf-8") as handle:
        return {r["path"]: r for r in csv.DictReader(handle, delimiter="\t")}


def test_ad3_led_v2_2026_12_sample_parses():
    """The three campaigns in the declaration's order, each live on AD3-001
    with every capture valid; the files of the declared rule; the commit
    each ran on; the one raw capture of the rule."""
    declared = tomllib.loads(DECLARATION.read_text(encoding="utf-8"))
    assert list(led.RUNS) == declared["exports"]["names"]
    for run in led.RUNS:
        folder = SAMPLE / led.EXPORTS / run
        assert sorted(p.name for p in folder.iterdir()) == sorted(
            [led.CAMPAIGNS[run], led.HEAD, led.PLAN]
        )
        assert HEADS[run] in (folder / led.HEAD).read_text(encoding="utf-8")
        plan = tomllib.loads((folder / led.PLAN).read_text(encoding="utf-8"))
        assert plan["campaign"]["circuit"] == "led-pair"
        assert plan["campaign"]["amplitude_protocol"] == 2
        assert plan["bench"]["plugged_in"] == "2026-12-08T12:20+01:00"
        record = led.read_run(SAMPLE, run)
        assert record["run"]["mode"] == "live"
        assert record["run"]["device"]["serial"] == led.DEVICE_ID
        assert record["execution_modes"] == ["live"]
        rows = led.read_measurements(SAMPLE, run)
        assert len(rows) == record["evaluation"]["acquisitions"]
        assert {r["valid"] for r in rows} == {"1"}
        evidence = json.loads(
            (led.campaign_dir(SAMPLE, run) / led.EVIDENCE).read_text(encoding="utf-8")
        )
        assert evidence["record"]["environment"]["execution_mode"] == "live"
        assert evidence["record"]["protocol_version"] == "f633-amplitude-response-2"
        expected = [led.EVIDENCE, led.MEASUREMENTS, led.RUN]
        if run == led.SAMPLE_RUN:
            expected.append(led.RAW)
        assert sorted(
            p.name for p in led.campaign_dir(SAMPLE, run).iterdir()
        ) == sorted(expected)
    rows = led.raw_rows(SAMPLE, led.SAMPLE_RUN)
    assert {r["record"] for r in rows} == {led.SAMPLE_RECORD}
    assert len(rows) == 513
    table = {r["record"]: r for r in led.read_measurements(SAMPLE, led.SAMPLE_RUN)}
    sweep = [k for k, r in table.items() if r["stage"] == "sweep"]
    assert sweep[0] == led.SAMPLE_RECORD


def test_the_manifest_and_the_card_list_every_committed_file():
    """MANIFEST.tsv (the packager's) and the card's samples name the same
    files with the same sizes and SHA-256 values as the files committed;
    the changed files are the run records and the raw subset, whose
    original is the file the campaign's evidence log names."""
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
    prefix = {run: f"{led.EXPORTS}/{run}/{led.CAMPAIGNS[run]}" for run in led.RUNS}
    raw = f"{prefix[led.SAMPLE_RUN]}/{led.RAW}"
    changed = {p for p, r in listed.items() if r["original_sha256"]}
    assert changed == {f"{prefix[run]}/{led.RUN}" for run in led.RUNS} | {raw}
    evidence = json.loads(
        (led.campaign_dir(SAMPLE, led.SAMPLE_RUN) / led.EVIDENCE).read_text(
            encoding="utf-8"
        )
    )
    named = [
        a["sha256"]
        for attempt in evidence["attempts"]
        for a in attempt["artifacts"]
        if a["path"] == led.RAW
    ]
    assert named == [listed[raw]["original_sha256"]]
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


def test_the_replay_of_the_sampled_capture_gives_the_recorded_row():
    """The committed capture (m030, the first of the LED series of run 1),
    read by the product's reader with the device's rails on the LED pair's
    input ranges, gives its row of the measurement table to 1e-9 relative
    (the table keeps 12 significant digits)."""
    rows = led.raw_rows(SAMPLE, led.SAMPLE_RUN)
    t = np.array([float(r["t_s"]) for r in rows])
    capture = Capture(
        (len(t) - 1) / (t[-1] - t[0]),
        t,
        {
            "source": np.array([float(r["source_v"]) for r in rows]),
            "response": np.array([float(r["response_v"]) for r in rows]),
        },
        {"t": "s", "source": "V", "response": "V"},
    )
    table = {r["record"]: r for r in led.read_measurements(SAMPLE, led.SAMPLE_RUN)}
    row = table[led.SAMPLE_RECORD]
    rails = rails_for(LIVE, CIRCUIT_RANGES[LED_PAIR])
    measured = led_reference.read_capture(
        capture,
        row["stage"],
        float(row["setting"]),
        float(rows[0]["frequency_hz"]),
        rails,
    )
    assert measured.note == "read"
    for key in ("gain", "gain_se", "h2", "h3", "h4", "source_v"):
        assert measured.numbers[key] == pytest.approx(float(row[key]), rel=1e-9), key


def test_the_recorded_outcomes_are_the_ones_posted_on_the_issue():
    """Every campaign completed with every capture valid and every pre-check
    passed; the evaluator's verdict is false and all four validity checks of
    the LED model failed; the characteristic, the asymmetry, the references,
    and the gains the Issue's comments give (their +- are two standard
    errors)."""
    found = {c.name: c for c in led.campaigns(SAMPLE)}
    for c in found.values():
        assert c.status == "completed" and c.verdict is False
        assert c.invalid == 0
        assert c.prechecks == {"divider": True, "open": True, "led": True}
        assert c.checks == dict.fromkeys(CHECKS, False)
        assert c.validity == "model not valid for these data"
    run1, run2, run3 = (found[run] for run in led.RUNS)
    assert (run1.acquisitions, run2.acquisitions, run3.acquisitions) == (44, 53, 53)
    assert [c.pair for c in (run1, run2, run3)] == [1, 1, 2]
    # Run 1, up to 2.0 V.
    assert run1.n.value == pytest.approx(1.465, abs=5e-4)
    assert 2 * run1.n.se == pytest.approx(0.317, abs=5e-4)
    assert run1.v_ref.value == pytest.approx(1.8454, abs=5e-5)
    assert 2 * run1.v_ref.se == pytest.approx(0.0030, abs=5e-5)
    assert run1.asymmetry.value * 1e3 == pytest.approx(-44.75, abs=0.005)
    assert 2 * run1.asymmetry.se * 1e3 == pytest.approx(0.35, abs=0.005)
    assert run1.divider_ohm.value == pytest.approx(977.8, abs=0.05)
    assert run1.open_gain.value == pytest.approx(0.99951, abs=5e-6)
    assert led.gain_at(SAMPLE, led.RUNS[0], 2.0) == pytest.approx(0.9744, abs=5e-5)
    # Runs 2 and 3, up to 2.3 V: pair 1 and pair 2.
    assert run2.n.value == pytest.approx(2.249, abs=5e-4)
    assert 2 * run2.n.se == pytest.approx(0.122, abs=5e-4)
    assert run3.n.value == pytest.approx(2.437, abs=5e-4)
    assert 2 * run3.n.se == pytest.approx(0.074, abs=5e-4)
    assert run2.v_ref.value == pytest.approx(1.8585, abs=5e-5)
    assert run3.v_ref.value == pytest.approx(1.8709, abs=5e-5)
    assert run2.asymmetry.value * 1e3 == pytest.approx(61.18, abs=0.005)
    assert run3.asymmetry.value * 1e3 == pytest.approx(40.05, abs=0.005)
    assert run2.divider_ohm.value == pytest.approx(994.25, abs=0.005)
    assert run3.divider_ohm.value == pytest.approx(993.49, abs=0.005)
    assert run2.open_gain.value == pytest.approx(1.00014, abs=5e-6)
    assert run3.open_gain.value == pytest.approx(1.00017, abs=5e-6)
    gains = {
        run: {
            a: led.gain_at(SAMPLE, run, a)
            for a in (1.8, 1.9, 2.0, 2.15, 2.2, 2.25, 2.3)
        }
        for run in led.RUNS[1:]
    }
    pair1, pair2 = gains[led.RUNS[1]], gains[led.RUNS[2]]
    assert [round(pair1[a], 4) for a in (2.0, 2.2, 2.25, 2.3)] == [
        0.9759,
        0.9402,
        0.9305,
        0.9205,
    ]
    assert [round(pair2[a], 4) for a in (2.0, 2.3)] == [0.9782, 0.9236]
    # The report's corrections of the Issue's comment on run 2: 0.9976 is
    # the gain at 1.8 V (at 1.9 V it is 0.9895), and 2.15 V rounds to 0.9498.
    assert round(pair1[1.8], 4) == 0.9976 and round(pair1[1.9], 4) == 0.9895
    assert round(pair1[2.15], 4) == 0.9498
