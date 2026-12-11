"""The two live blind runs of the System Discovery Lab (Issue #644, part 3;
Issue #699): one hidden box each, measured with an Analog Discovery 3.

Status of the figure: *processed*. The committed part of the dataset is, of
each run, the session record (``session.json``), the reveal
(``reveal.json``), and the sealed note; of each scenario, the run record
(``run.json``), the evidence log, the report, and the frozen candidates, as
the product exported them; and one capture of raw samples, the replay's
sample (the first capture of run 1's blind-transfer). The complete session
folders are in the archive the card names.

Everything here is read as recorded: the readings are the observables of
F148's registration 1 (at the transfer port the natural logarithm of the
gain and the phase in radians; at the amplitude port the gain at the
fundamental G1 and the third harmonic over the fundamental h3), each with
the standard error the quality gate gave; the outcomes, the frozen
candidates, and the comparison with the truth are those of ``session.json``
and ``reveal.json``. Nothing is refitted and no model is drawn.
"""

import csv
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pbc.data.figure_provenance import FigureProvenance, role
from pbc.data.plotting import COLOURS

DATASET = "ad3-blind-discovery-2026-12"
EXPORTS = "exports"
SESSION, REVEAL, RUN, EVIDENCE, REPORT, RAW = (
    "session.json",
    "reveal.json",
    "run.json",
    "evidence.json",
    "report.md",
    "raw.csv",
)
DEVICE_ID = "AD3-001"
TRANSFER, AMPLITUDE = "blind-transfer", "blind-amplitude"
SCENARIOS = (TRANSFER, AMPLITUDE)
# The two runs in the order measured, with the Issue each ran under and the
# file name of its sealed note (as the owner's lot wrote it).
RUNS = ("2026-12-08-blind-644", "2026-12-10-blind-699")
ISSUES = {"2026-12-08-blind-644": 644, "2026-12-10-blind-699": 699}
NOTES = {"2026-12-08-blind-644": "note.txt", "2026-12-10-blind-699": "note-699.json"}
# The replay's sample, chosen by a rule that does not depend on a result:
# the first capture of the first scenario of run 1.
SAMPLE_RUN, SAMPLE_SCENARIO, SAMPLE_RECORD = RUNS[0], TRANSFER, "m001"
REFERENCE = FigureProvenance(
    status="processed",
    dataset=DATASET,
    processing="The development and withheld sine readings of both scenarios"
    " of both runs, as each run.json records them (the observables of F148's"
    " registration 1 read through the quality gate with the device's rails,"
    " with their standard errors); the gain is exp of the recorded log gain,"
    " its error bar the log gain's standard error times the gain. No fit and"
    " no model is drawn.",
)


@dataclass(frozen=True)
class Reading:
    """One recorded reading: the setting, the observables and their SEs, and
    whether it was a development or a withheld reading."""

    frequency_hz: float
    amplitude_v: float
    waveform: str
    values: tuple[float, ...]
    ses: tuple[float, ...]
    withheld: bool


def run_dir(data_dir: Path, run: str) -> Path:
    return data_dir / EXPORTS / run


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def session(data_dir: Path, run: str) -> dict:
    return read_json(run_dir(data_dir, run) / SESSION)


def reveal(data_dir: Path, run: str) -> dict:
    return read_json(run_dir(data_dir, run) / REVEAL)


def scenario_run(data_dir: Path, run: str, scenario: str) -> dict:
    return read_json(run_dir(data_dir, run) / scenario / RUN)


def note_bytes(data_dir: Path, run: str) -> bytes:
    return (run_dir(data_dir, run) / NOTES[run]).read_bytes()


def note_sha256(data_dir: Path, run: str) -> str:
    """The SHA-256 of the sealed note's bytes, the hash posted before the
    session."""
    return hashlib.sha256(note_bytes(data_dir, run)).hexdigest()


def outcomes(data_dir: Path, run: str) -> dict[str, dict]:
    """Scenario -> its entry of ``session.json`` (outcome, decided, frozen
    candidates, withheld category, readings)."""
    return {s["scenario"]: s for s in session(data_dir, run)["scenarios"]}


def readings(data_dir: Path, run: str, scenario: str) -> list[Reading]:
    """The development readings, then the withheld ones, as run.json holds
    them."""
    record = scenario_run(data_dir, run, scenario)
    found = []
    for withheld, entries in (
        (False, record["development"]),
        (True, record["withheld"]),
    ):
        for e in entries:
            s = e["setting"]
            found.append(
                Reading(
                    float(s["frequency_hz"]),
                    float(s["amplitude_v"]),
                    s["waveform"],
                    tuple(float(v) for v in e["values"]),
                    tuple(float(v) for v in e["ses"]),
                    withheld,
                )
            )
    return found


def raw_rows(data_dir: Path, run: str, scenario: str) -> list[dict[str, str]]:
    """The rows of a scenario's committed ``raw.csv`` (only the replay's
    sample is committed)."""
    with (run_dir(data_dir, run) / scenario / RAW).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def make_figure(data_dir: Path) -> plt.Figure:
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
    (ax_gain, ax_phase), (ax_g1, ax_h3) = axes
    markers = {(RUNS[0], False): "o", (RUNS[0], True): "s"}
    markers |= {(RUNS[1], False): "^", (RUNS[1], True): "D"}
    for k, run in enumerate(RUNS):
        truth = reveal(data_dir, run)["truth"]["configuration"]
        name = f"run {k + 1} (Issue #{ISSUES[run]}, box {truth})"
        for withheld in (False, True):
            kind = "withheld" if withheld else "development"
            style = {
                "color": COLOURS[k],
                "marker": markers[(run, withheld)],
                "ms": 4,
                "ls": "none",
                "capsize": 2,
                "mfc": "none" if withheld else COLOURS[k],
                "label": f"{name}, {kind}, 1 s.e.",
            }
            sines = [
                r
                for r in readings(data_dir, run, TRANSFER)
                if r.withheld == withheld and r.waveform == "sine"
            ]
            f = [r.frequency_hz / 1e3 for r in sines]
            gain = [math.exp(r.values[0]) for r in sines]
            bars = ax_gain.errorbar(
                f,
                gain,
                yerr=[g * r.ses[0] for g, r in zip(gain, sines, strict=True)],
                **style,
            )
            role(bars, "processed")
            bars = ax_phase.errorbar(
                f,
                [math.degrees(r.values[1]) for r in sines],
                yerr=[math.degrees(r.ses[1]) for r in sines],
                **style,
            )
            role(bars, "processed")
            led = [
                r for r in readings(data_dir, run, AMPLITUDE) if r.withheld == withheld
            ]
            a = [r.amplitude_v for r in led]
            for ax, i in ((ax_g1, 0), (ax_h3, 1)):
                bars = ax.errorbar(
                    a, [r.values[i] for r in led], yerr=[r.ses[i] for r in led], **style
                )
                role(bars, "processed")
    ax_gain.set_xscale("log")
    ax_gain.set_yscale("log")
    ax_gain.set_xlabel("frequency [kHz]")
    ax_gain.set_ylabel("gain at OUT over W1 [V/V]")
    ax_gain.set_title("blind-transfer: gain of the sines (log-log)", fontsize=10)
    ax_gain.legend(fontsize=7)
    ax_phase.set_xscale("log")
    ax_phase.set_xlabel("frequency [kHz]")
    ax_phase.set_ylabel("phase at OUT against W1 [degrees]")
    ax_phase.set_title("blind-transfer: phase of the sines", fontsize=10)
    ax_phase.legend(fontsize=7)
    ax_g1.set_xlabel("amplitude of the generator [V]")
    ax_g1.set_ylabel("gain at the fundamental G1 [V/V]")
    ax_g1.set_title("blind-amplitude at 1 kHz: G1", fontsize=10)
    ax_g1.legend(fontsize=7)
    ax_h3.set_xlabel("amplitude of the generator [V]")
    ax_h3.set_ylabel("third harmonic over the fundamental h3 [V/V]")
    ax_h3.set_title("blind-amplitude at 1 kHz: h3", fontsize=10)
    ax_h3.legend(fontsize=7)
    return fig
