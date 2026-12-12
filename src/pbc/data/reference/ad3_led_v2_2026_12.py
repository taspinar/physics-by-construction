"""The three live LED campaigns of 2026-12-08, version 2 of the amplitude
response (Issue #633; declared under Issue #644, part 3): two red LED pairs
measured with an Analog Discovery 3.

Status of the figure: *processed*. The committed part of the dataset is, of
every campaign, the run record (``run.json``), the measurement table
(``measurements.csv``), and the evidence log (``evidence.json``) the product
exported, with the device's serial number replaced by ``AD3-001``
(``MANIFEST.tsv``), the plan with the bench values, and the commit it ran
on; and one capture of raw samples, the replay's sample (the first capture
of the LED series of run 1). The complete exports are in the archive the
card names.

Everything here is read as recorded: the points (the gain at the
fundamental and the third harmonic over the fundamental, with their
standard errors), the characteristic, the asymmetry, the references, the
model's validity checks, and the verdict are the evaluator's, in each
run.json. Nothing is refitted. The pairs are kept apart: runs 1 and 2 are
pair 1 (re-seated between them), run 3 is pair 2.
"""

import csv
import json
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pbc.data.figure_provenance import FigureProvenance, role
from pbc.data.plotting import COLOURS

DATASET = "ad3-led-v2-2026-12"
EXPORTS = "exports"
RUN, MEASUREMENTS, EVIDENCE, RAW = (
    "run.json",
    "measurements.csv",
    "evidence.json",
    "raw.csv",
)
HEAD, PLAN = "HEAD.txt", "plan-with-bench.toml"
DEVICE_ID = "AD3-001"
# The campaigns in the order measured, the pair each measured, and the
# folder of the product's export inside each.
RUNS = (
    "2026-12-08-led-v2-2v0-pair1",
    "2026-12-08-led-v2-2v3-pair1",
    "2026-12-08-led-v2-2v3-pair2",
)
PAIRS = dict(zip(RUNS, (1, 1, 2), strict=True))
CAMPAIGNS = dict(
    zip(
        RUNS,
        (
            "physics-lab-live-led-v2",
            "physics-lab-live-led-v2-2v3",
            "physics-lab-live-led-v2-2v3",
        ),
        strict=True,
    )
)
# The replay's sample, chosen by a rule that does not depend on a result:
# the first capture of the LED series (stage sweep) of run 1.
SAMPLE_RUN, SAMPLE_RECORD = RUNS[0], "m030"
REFERENCE = FigureProvenance(
    status="processed",
    dataset=DATASET,
    processing="The evaluator's points of each campaign as its run.json"
    " records them (the gain at the fundamental and the third harmonic over"
    " the fundamental at each amplitude of the LED series, with their"
    " standard errors). No fit and no model is drawn.",
)


@dataclass(frozen=True)
class Estimate:
    value: float
    se: float


@dataclass(frozen=True)
class Campaign:
    """One campaign's recorded results."""

    name: str
    pair: int
    started: str
    status: str
    verdict: bool
    acquisitions: int
    valid: int
    invalid: int
    prechecks: dict[str, bool]
    n: Estimate
    v_ref: Estimate  # V at the reference current
    asymmetry: Estimate  # V, the difference of v_ref between the polarities
    checks: dict[str, bool]  # the model's validity checks, passed or not
    validity: str
    divider_ohm: Estimate  # the divider's resistor to ground, as read
    open_gain: Estimate  # the open reference's relative gain of the channels


def campaign_dir(data_dir: Path, run: str) -> Path:
    return data_dir / EXPORTS / run / CAMPAIGNS[run]


def read_run(data_dir: Path, run: str) -> dict:
    return json.loads((campaign_dir(data_dir, run) / RUN).read_text(encoding="utf-8"))


def read_measurements(data_dir: Path, run: str) -> list[dict[str, str]]:
    with (campaign_dir(data_dir, run) / MEASUREMENTS).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def raw_rows(data_dir: Path, run: str) -> list[dict[str, str]]:
    """The rows of the committed ``raw.csv`` (only the replay's sample is
    committed)."""
    with (campaign_dir(data_dir, run) / RAW).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _estimate(entry: dict) -> Estimate:
    return Estimate(float(entry["value"]), float(entry["se"]))


def campaign(data_dir: Path, run: str) -> Campaign:
    record = read_run(data_dir, run)
    a = record["evaluation"]["amplitude-response"]
    validity = a["validity"]
    checks = {
        "residuals": bool(validity["residuals"]["passed"]),
        "polarities": bool(validity["polarities"]["passed"]),
        "even_harmonics": bool(validity["even_harmonics"]["passed"]),
        "held_out": bool(a["held_out"]["agree"]),
    }
    references = a["references"]
    return Campaign(
        name=run,
        pair=PAIRS[run],
        started=record["run"]["started"],
        status=record["status"],
        verdict=record["verdict"],
        acquisitions=int(record["evaluation"]["acquisitions"]),
        valid=int(a["valid"]),
        invalid=int(a["invalid"]),
        prechecks={k: bool(v["passed"]) for k, v in a["precheck"].items()},
        n=_estimate(a["characteristic"]["n"]),
        v_ref=_estimate(a["characteristic"]["v_ref"]),
        asymmetry=Estimate(
            float(a["asymmetry"]["v_ref_difference_v"]),
            float(a["asymmetry"]["v_ref_difference_se_v"]),
        ),
        checks=checks,
        validity=validity["verdict"],
        divider_ohm=_estimate(references["divider"]["reference_ohm"]),
        open_gain=_estimate(references["open"]["relative_gain"]),
    )


def campaigns(data_dir: Path) -> list[Campaign]:
    return [campaign(data_dir, run) for run in RUNS]


def points(data_dir: Path, run: str) -> list[dict]:
    """The evaluator's points of the LED series, ordered by the amplitude."""
    found = read_run(data_dir, run)["evaluation"]["amplitude-response"]["points"]
    return sorted(found, key=lambda p: p["amplitude_v"])


def gain_at(data_dir: Path, run: str, amplitude_v: float) -> float:
    """The recorded gain at the fundamental at ``amplitude_v`` (V)."""
    for p in points(data_dir, run):
        if abs(p["amplitude_v"] - amplitude_v) < 1e-9:
            return float(p["gain"])
    raise KeyError(f"{run}: no point at {amplitude_v} V")


def make_figure(data_dir: Path) -> plt.Figure:
    fig, (ax_gain, ax_h3) = plt.subplots(
        1, 2, figsize=(11, 4.5), constrained_layout=True
    )
    markers = ("o", "s", "^")
    for k, run in enumerate(RUNS):
        found = points(data_dir, run)
        a = [p["amplitude_v"] for p in found]
        top = max(a)
        label = f"run {k + 1}, pair {PAIRS[run]}, up to {top:.1f} V, 1 s.e."
        for ax, key in ((ax_gain, "gain"), (ax_h3, "h3")):
            bars = ax.errorbar(
                a,
                [p[key] for p in found],
                yerr=[p[f"{key}_se"] for p in found],
                label=label,
                color=COLOURS[k],
                marker=markers[k],
                ms=4,
                ls="none",
                capsize=2,
            )
            role(bars, "processed")
    ax_gain.set_xlabel("amplitude of the generator [V]")
    ax_gain.set_ylabel("gain at the fundamental [V/V]")
    ax_gain.set_title("LED pairs at 1 kHz: gain at the fundamental", fontsize=10)
    ax_gain.legend(fontsize=8)
    ax_h3.set_xlabel("amplitude of the generator [V]")
    ax_h3.set_ylabel("third harmonic over the fundamental [V/V]")
    ax_h3.set_title("LED pairs at 1 kHz: third harmonic", fontsize=10)
    ax_h3.legend(fontsize=8)
    return fig
