"""Synthetic records in the published formats of R1 to R3 (F148 part 2a):
the tests of the recorded track run on these, never on the published
records, whose response values a session does not read (the Issue's
instructions for parts 2a and 2b).

Each record is written by the simulator from a seed: the pilot's format
(``point,frequency_hz,amplitude_v,t_s,source_v,response_v`` and a run
record with the declared circuit) for R1, the physics lab's export format
(``raw.csv``, ``run.json`` with the plan, ``measurements.csv``) for R2 and
R3's two runs, at the registered record ids, frequencies, and amplitudes.
R2's ring-down rows of ``measurements.csv`` hold the truth's f0 and Q with
a small SE, as the derived record holds them. The files are written under
a temporary root at the registered relative paths, beside a copy of the
addendum to registration 12 (its item 4 is read from there).
"""

import csv
import json
import math
import shutil
from pathlib import Path

import numpy as np

from pbc.electromagnetism import networks as nw
from pbc.electromagnetism.led_pair import LEDPair
from pbc.instruments.simulated import SimulatedLEDBench, SimulatedNetworkBench
from pbc.products.discovery_lab import registration as rg

REPO = Path(__file__).parents[2]
EXPORT_COLUMNS = (
    "record",
    "protocol",
    "stage",
    "valid",
    "waveform",
    "amplitude_v",
    "frequency_hz",
    "asked_rate_hz",
    "t_s",
    "source_v",
    "response_v",
)
PILOT_COLUMNS = (
    "point",
    "frequency_hz",
    "amplitude_v",
    "t_s",
    "source_v",
    "response_v",
)
# The truth of the synthetic RLC records: the series RLC of F2 (R_L 20 ohm,
# L 1 mH, C 10 nF); of the LED records: the simulator's LED pair.
RLC = nw.series_rlc(20.0, 1e-3, 10e-9, 100.0)
F0_HZ = 1.0 / (2.0 * math.pi * math.sqrt(1e-3 * 10e-9))
Q = math.sqrt(1e-3 / 10e-9) / 120.0
PILOT_FREQUENCIES = (
    *np.geomspace(5_000.0, 200_000.0, 13),
    44_934.2132469,
    46_951.4798031,
    49_059.3090746,
    51_261.7667636,
    53_563.1010974,
    55_967.7510219,
)
EXPORT_FREQUENCIES = (
    *np.geomspace(5_000.0, 200_000.0, 13),
    *np.linspace(46_000.0, 50_200.0, 18),
)
LED_AMPLITUDES = (0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 0.35, 1.95)


def _n(x: float) -> str:
    return f"{float(x):.12g}"


def _sine_capture(bench, amplitude: float, frequency: float):
    rate = 64.0 * frequency
    bench.set_output(amplitude, frequency)
    return rate, bench.capture(rate, 513)


def write_pilot(directory: Path, seed: int) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    bench = SimulatedNetworkBench(RLC, nw.OUT, seed)
    with (directory / "raw.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(PILOT_COLUMNS)
        for point, f in enumerate(PILOT_FREQUENCIES, start=1):
            _, c = _sine_capture(bench, 1.0, f)
            for t, s, v in zip(
                c.t, c.channels["source"], c.channels["response"], strict=True
            ):
                writer.writerow([point, _n(f), 1, _n(t), _n(s), _n(v)])
    run = {
        "product": "physics-lab",
        "run": {
            "mode": "simulated",
            "configuration": {
                "samples_per_period": 64,
                "circuit": {"resistance_ohm": 100.0},
            },
        },
        "check": {"correct": False, "note": "not for the candidate"},
        "candidate_answer": None,
    }
    (directory / "run.json").write_text(json.dumps(run), encoding="utf-8")


def _plan(square_hz: float = 1000.0) -> dict:
    return {
        "series_resistance_ohm": 100.0,
        "samples_per_period": 64,
        "square_hz": square_hz,
        "amplitude_v": 1.0,
        "transient_rate_hz": 1e7,
        "ringing_max_hz": 200_000.0,
    }


def write_rlc_export(directory: Path, seed: int) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    bench = SimulatedNetworkBench(RLC, nw.OUT, seed)
    with (directory / "raw.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(EXPORT_COLUMNS)
        for k, f in enumerate(EXPORT_FREQUENCIES, start=1):
            rate, c = _sine_capture(bench, 1.0, f)
            stage = "sweep" if k <= 13 else "refine"
            head = [f"m{k:03d}", "frequency-response", stage, 1, "sine", 1, _n(f)]
            for t, s, v in zip(
                c.t, c.channels["source"], c.channels["response"], strict=True
            ):
                writer.writerow([*head, _n(rate), _n(t), _n(s), _n(v)])
    columns = [
        "record", "protocol", "stage", "setting", "basis", "valid", "note",
        "f0_hz", "f0_se", "q", "q_se", "samples",
    ]  # fmt: skip
    rng = np.random.default_rng(seed)
    with (directory / "measurements.csv").open("w", newline="", encoding="utf-8") as h:
        writer = csv.writer(h, lineterminator="\n")
        writer.writerow(columns)
        for k in range(32, 37):
            f0 = F0_HZ * (1.0 + 1e-3 * rng.normal())
            q = Q * (1.0 + 1e-3 * rng.normal())
            writer.writerow(
                [f"m{k:03d}", "transient", "repeat", "", "", 1, "fitted",
                 _n(f0), _n(F0_HZ * 1e-3), _n(q), _n(Q * 1e-3), 4950]
            )  # fmt: skip
    run = {
        "plan": _plan(),
        "evaluation": {"not": "for the candidate"},
        "candidate_answer": None,
        "run": {"mode": "simulated"},
    }
    (directory / "run.json").write_text(json.dumps(run), encoding="utf-8")


def write_led_export(directory: Path, seed: int) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    pair = LEDPair(100.0, 1e-17, 2.0)
    bench = SimulatedLEDBench(pair=pair, seed=seed)
    with (directory / "raw.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(EXPORT_COLUMNS)
        for k, a in enumerate(LED_AMPLITUDES, start=1):
            rate, c = _sine_capture(bench, a, rg.LED_FREQUENCY_HZ)
            stage = "sweep" if k <= 11 else "refine"
            head = [f"m{k:03d}", "amplitude-response", stage, 1, "sine", _n(a), 1000]
            for t, s, v in zip(
                c.t, c.channels["source"], c.channels["response"], strict=True
            ):
                writer.writerow([*head, _n(rate), _n(t), _n(s), _n(v)])
    (directory / "measurements.csv").write_text(
        "record,protocol,stage,setting,basis,valid,note,amplitude_v,gain\n",
        encoding="utf-8",
    )
    run = {"plan": _plan(100.0), "evaluation": {}, "run": {"mode": "simulated"}}
    (directory / "run.json").write_text(json.dumps(run), encoding="utf-8")


def write_records(root: Path, seed: int = 11) -> Path:
    """Every synthetic record at its registered path under ``root``."""
    write_pilot(root / rg.R1_DIRECTORY, seed)
    write_rlc_export(root / rg.R2_DIRECTORY, seed + 1)
    for k, directory in enumerate(rg.R3_DIRECTORIES):
        write_led_export(root / directory, seed + 2 + k)
    target = root / rg.ADDENDUM_12_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REPO / rg.ADDENDUM_12_FILE, target)
    return root
