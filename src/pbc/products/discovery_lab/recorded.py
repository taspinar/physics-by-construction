"""The recorded track (part 2a): registration 12 and its addendum, the
published records R1 to R3 replayed through the product.

R1 is the pilot's capacitor sweep (``ad3-rlc-pilot``), R2 the series RLC
export of ``ad3-bench-2026-11`` with its ring-down as a derived record, R3
the two LED runs of that dataset, each separately. Each record makes **one
look** on its whole development set (L = 1): there is no selection, and no
claim about selection. The track is a replay of published data whose split
was fixed after the outcomes of SA9 and RR8 were published: it is not a
blind test.

**What the candidate receives** (``CandidateSample``): the ``raw.csv`` rows
of the development record ids, and each capture's frequency, amplitude,
sample rate, sample count, and the declared series resistance; nothing
else (no ``evaluation``, ``check``, ``candidate_answer``, held-out or
transient row, and no other export's file). The withheld records are read
by the evaluator (``Record.withheld``) only after the frozen candidates are
in the ledger.

**The analyses.** For each record and each fitting method (SS, the
registered fit, the primary method and the outcome of record; MS5, the
labelled secondary method of the addendum to registration 12, with its own
calibration), two analyses: the registered rule unscaled (for SS, the
primary) and the Birge-ratio secondary ("secondary, conditional on the
family"), every SE of the development data and of the withheld data of the
same protocol and record, and Sigma_pred through the scaled covariance,
multiplied by sqrt(B) when B > 1; R2's ring-down record is not scaled. The
secondary never changes the primary outcome and never makes a candidate
"accepted"; an MS5 result never changes the outcome of record. Every rule is
``rule``'s; the withheld settings are assessed by the addendum to
registration 8.2 (``rule.assess``), and a ring-down that a frozen candidate
does not predict fails with the reason (registration 8.3,
``rule.no_oscillation``).

**R2's withheld ring-down** is f0 and Q of the records m032 to m036 from
``measurements.csv``, combined by ``physics_lab.estimates.combine``, scored
with d_w = 2 and a diagonal Sigma_meas, labelled "derived record, not
recomputed from raw" (its raw samples are on Zenodo only); the frozen
candidate's prediction is its simulated square-wave response at the
record's square-wave setting, read by ``physics_lab.ringdown.fit_ringdown``
on the window ``physics_lab.transient.ringdown_window`` finds.

The captures are read by the protocols' own analysis with the device's
rails (``physics_lab.quality.rails_for(LIVE)``), so the SEs are recomputed
from raw. No device is opened, nothing is downloaded, and the published
files are read only.
"""

import csv
import json
import math
import time
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np

from pbc.electromagnetism.networks import OUT, TERMINAL, phase_of, square_response
from pbc.evidence.pilot import environment
from pbc.evidence.records import (
    COMPLETED,
    DERIVED,
    RAW,
    Artifact,
    Attempt,
    Evaluation,
    FinalEvaluation,
    Ledger,
    RunRecord,
    digest_bytes,
    digest_value,
    save,
)
from pbc.instruments import LIVE, SINE, SQUARE, Capture
from pbc.instruments.recorded import (
    MEASURED,
    Declaration,
    RecordedCapture,
    RecordedSample,
)
from pbc.products.discovery_lab import calibrate, rule
from pbc.products.discovery_lab.evaluate import Measurement, predict, read_capture
from pbc.products.discovery_lab.family import LOG, SELF, SHIFT, Member, member
from pbc.products.discovery_lab.identify import Fit, Reading, fit, with_accuracy
from pbc.products.discovery_lab.registration import (
    ADDENDUM_5_DIGEST,
    ADDENDUM_8_2_DIGEST,
    ADDENDUM_12_DIGEST,
    ADDENDUM_12_FILE,
    AMPLITUDE_PORT,
    COVERAGE_Z,
    DERIVED_LABEL,
    DIGEST,
    FOLLOWUP_647_DIGEST,
    LED_FREQUENCY_HZ,
    MS5,
    MS5_LABEL,
    R1_DIRECTORY,
    R1_SPLIT_HZ,
    R2_DEVELOPMENT,
    R2_DIRECTORY,
    R2_RINGDOWN,
    R3_DEVELOPMENT,
    R3_DIRECTORIES,
    R3_WITHHELD,
    RECORDED_LED_CANDIDATES,
    RECORDED_LOOKS,
    RECORDED_RLC_CANDIDATES,
    RINGDOWN_OBSERVABLES,
    SECONDARY_LABEL,
    SS,
    TRANSFER,
    VERSION,
    Scenario,
    Setting,
)
from pbc.products.physics_lab.estimates import Estimate, combine
from pbc.products.physics_lab.quality import rails_for
from pbc.products.physics_lab.ringdown import fit_ringdown
from pbc.products.physics_lab.transient import TransientSettings, ringdown_window

REPOSITORY = Path(__file__).parents[4]
RAILS = rails_for(LIVE)
FILES = {SS: "recorded-ss.json", MS5: "recorded-ms5.json"}
CALIBRATION_FILES = {
    SS: "calibration-recorded-ss.json",
    MS5: "calibration-recorded-ms5.json",
}
REPORT = "recorded-report.md"
PRIMARY = "primary"
SECONDARY = "secondary"
EVALUATOR = (
    "pbc.products.discovery_lab recorded track, withheld evaluation"
    " (the addendum to registration 8.2)"
)
# The fields of each capture the candidate receives (registration 12).
WHITELIST = (
    "frequency_hz",
    "amplitude_v",
    "sample_rate_hz",
    "samples",
    "series_resistance_ohm",
)
# The columns of the raw rows the candidate's sample keeps: the samples.
SAMPLE_COLUMNS = ("t_s", "source_v", "response_v")
ISOLATION = (
    "The candidate received the raw.csv rows of the development records and"
    " each capture's frequency, amplitude, sample rate, sample count, and the"
    " declared series resistance; no evaluation, check, candidate answer,"
    " held-out or transient row, and no other export's file.",
    "The frozen candidates entered the ledger before the evaluator read the"
    " withheld records.",
    "The recorded track is a replay of published data with a split fixed"
    " after the outcomes of SA9 and RR8 were published; it is not a blind"
    " test, and its refinement points were placed by the original baselines"
    " from all of each sweep.",
)
STATEMENTS = (
    "One look on the whole development set (L = 1): no selection, and no"
    " claim about selection (registration 12).",
    "The recorded track is a replay of published data, not a blind test: the"
    " split was fixed after the outcomes of SA9 and RR8 were published, and"
    " the refinement points were placed by the original baselines from all"
    " of each sweep.",
    "The probe of channel 2 loads its node with about 1 Mohm in parallel with"
    " tens of picofarads; in recorded data its capacitance is absorbed in the"
    " identified C and f0 (the plan's 'The probe').",
    "F148's chi^2 of a sine reading is F145's observable (ln gain and phase,"
    " each over its capture SE); it differs from F145's fit in two ways only:"
    " F145's model has a free gain k, which F148's members lack, and F145"
    " scales its covariance by max(1, reduced chi^2). F2 at the transfer port"
    " is F145's model at k = 1, so on the same records F148's chi^2 for F2 is"
    " at least F145's (owner's point 4). The Birge ratio of the secondary is"
    " computed from F148's own fits, never from F145's numbers.",
    "Live support is claimed only for F2 and F6, as F140 and F145 measured"
    " them; ad3-rlc-coil-followup is not used, and the cause of the coil's"
    " loss is not established (RR8); this track ranks no explanation of it.",
    "R2's withheld ring-down is a derived record (f0 and Q from"
    " measurements.csv, combined by physics_lab.estimates.combine), not"
    " recomputed from raw; its SEs are never scaled by the Birge ratio.",
)


# -- the scenarios --


@dataclass(frozen=True)
class RecordedScenario(Scenario):
    """A recorded scenario: one look (L = 1, registration 4), its
    development set the record's valid development settings (G_dev, the
    calibration's design), its structural grid G every sine or amplitude
    setting the record holds (the record's allowed space), and its budget
    the development readings, so that no reading is left (n_left = 0)."""

    record: str = ""

    @property
    def looks(self) -> int:
        return RECORDED_LOOKS


# -- reading the published files (read only) --


@dataclass(frozen=True)
class Rows:
    """One record's rows of a ``raw.csv``: the header, the rows' lines as
    in the file, and the rows parsed."""

    header: tuple[str, ...]
    lines: tuple[str, ...]
    rows: tuple[dict[str, str], ...]


def read_rows(path: Path, key: str) -> dict[str, Rows]:
    """The rows of ``path`` grouped by the column ``key`` (``record`` of an
    export, ``point`` of the pilot), in the order of the file."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    header = tuple(next(csv.reader([lines[0]])))
    index = header.index(key)
    grouped: dict[str, tuple[list[str], list[dict[str, str]]]] = {}
    for line in lines[1:]:
        if not line.strip():
            continue
        values = next(csv.reader([line]))
        name = values[index]
        block = grouped.setdefault(name, ([], []))
        block[0].append(line)
        block[1].append(dict(zip(header, values, strict=True)))
    return {
        name: Rows(header, tuple(ls), tuple(rs)) for name, (ls, rs) in grouped.items()
    }


def _run(directory: Path) -> dict[str, Any]:
    return json.loads((directory / "run.json").read_text(encoding="utf-8"))


def series_resistance(directory: Path) -> float:
    """The declared series resistance (ohm) of a record's run: an export's
    plan, or the pilot's declared circuit. Nothing else of the run record
    is read (its device fields are never copied)."""
    run = _run(directory)
    if "plan" in run:
        return float(run["plan"]["series_resistance_ohm"])
    return float(run["run"]["configuration"]["circuit"]["resistance_ohm"])


def samples_per_period(directory: Path) -> int:
    run = _run(directory)
    if "plan" in run:
        return int(run["plan"]["samples_per_period"])
    return int(run["run"]["configuration"]["samples_per_period"])


@dataclass(frozen=True)
class SampleCapture:
    """One capture of the candidate's sample: its record id, its setting,
    and the whitelisted fields with the samples."""

    record: str
    setting: Setting
    fields: Mapping[str, float]
    capture: Capture


@dataclass(frozen=True)
class CandidateSample:
    """What the candidate receives of a record (registration 12): the
    development record ids, each capture with its whitelisted fields, the
    recorded sample in the adapter's form (``pbc.instruments.recorded``),
    and the SHA-256 of the raw rows it holds (the header and the rows of the
    development records, as in the file): its only declared file is
    ``raw.csv``."""

    dataset: str
    records: tuple[str, ...]
    captures: tuple[SampleCapture, ...]
    sample: RecordedSample
    files: tuple[str, ...]
    digest: str

    def keys(self) -> set[str]:
        return {k for c in self.captures for k in c.fields}


def _capture(rows: Sequence[dict[str, str]]) -> Capture:
    t = np.array([float(r["t_s"]) for r in rows])
    rate = (len(t) - 1) / (t[-1] - t[0])
    return Capture(
        rate,
        t,
        {
            "source": np.array([float(r["source_v"]) for r in rows]),
            "response": np.array([float(r["response_v"]) for r in rows]),
        },
        {"t": "s", "source": "V", "response": "V"},
    )


@dataclass(frozen=True)
class Record:
    """A recorded scenario of registration 12: R1, R2, or one run of R3."""

    key: str
    directory: str
    port: str
    candidates: tuple[str, ...]
    kind: str  # "pilot" or "export"
    development: tuple[str, ...]  # record ids ("" for R1: by frequency)
    withheld: tuple[str, ...]
    ringdown: tuple[str, ...] = ()

    @property
    def nodes(self) -> tuple[str, ...]:
        return (OUT,) if self.port == TRANSFER else (TERMINAL,)

    def path(self, root: Path = REPOSITORY) -> Path:
        return root / self.directory

    def _rows(self, root: Path) -> dict[str, Rows]:
        key = "point" if self.kind == "pilot" else "record"
        return read_rows(self.path(root) / "raw.csv", key)

    def _setting(self, rows: Sequence[dict[str, str]]) -> Setting:
        first = rows[0]
        if self.port == AMPLITUDE_PORT:
            return Setting(0, LED_FREQUENCY_HZ, float(first["amplitude_v"]))
        return Setting(0, float(first["frequency_hz"]), float(first["amplitude_v"]))

    def split(self, root: Path = REPOSITORY) -> tuple[list[str], list[str]]:
        """The development and the withheld record ids of the record's
        scored protocol. R1's split is by frequency (below and above
        60 kHz); R2's and R3's by record id."""
        if self.kind != "pilot":
            return list(self.development), list(self.withheld)
        rows = self._rows(root)
        below = [
            k
            for k, r in rows.items()
            if self._setting(r.rows).frequency_hz < R1_SPLIT_HZ
        ]
        above = [k for k in rows if k not in below]
        return below, above

    def candidate_sample(self, root: Path = REPOSITORY) -> CandidateSample:
        """The candidate's sample: the development rows and whitelisted
        fields only."""
        rows = self._rows(root)
        development, _ = self.split(root)
        rs = series_resistance(self.path(root))
        per_period = samples_per_period(self.path(root))
        header = next(iter(rows.values())).header
        text = ",".join(header) + "\n"
        captures, recorded = [], []
        for name in development:
            block = rows[name]
            text += "".join(block.lines)
            capture = _capture(block.rows)
            setting = self._setting(block.rows)
            first = block.rows[0]
            asked = (
                float(first["asked_rate_hz"])
                if "asked_rate_hz" in first
                else per_period * setting.frequency_hz
            )
            fields = {
                "frequency_hz": float(first["frequency_hz"]),
                "amplitude_v": float(first["amplitude_v"]),
                "sample_rate_hz": asked,
                "samples": float(len(block.rows)),
                "series_resistance_ohm": rs,
            }
            captures.append(SampleCapture(name, setting, fields, capture))
            recorded.append(
                RecordedCapture(
                    fields["amplitude_v"],
                    fields["frequency_hz"],
                    asked,
                    {k: tuple(map(float, v)) for k, v in capture.channels.items()},
                    realised_rate_hz=capture.sample_rate_hz,
                    waveform=SINE,
                )
            )
        declaration = Declaration(
            dataset=self.directory,
            origin=MEASURED,
            description=(
                f"the development captures of {self.key} (registration 12),"
                f" declared series resistance {rs:g} ohm"
            ),
            units={"source": "V", "response": "V"},
            provenance=f"{self.directory}/raw.csv, the development rows only",
        )
        return CandidateSample(
            self.directory,
            tuple(development),
            tuple(captures),
            RecordedSample(declaration, tuple(recorded)),
            ("raw.csv",),
            digest_bytes(text.encode("utf-8")),
        )

    def structural(self, root: Path = REPOSITORY) -> tuple[Setting, ...]:
        """G of the record: every setting of its scored protocol it holds
        (development and withheld), in the order of registration 3."""
        rows = self._rows(root)
        found = {
            self._setting(r.rows)
            for name, r in rows.items()
            if not self.ringdown or name not in self.ringdown
            if r.rows[0].get("protocol", "frequency-response") != "transient"
        }
        return tuple(sorted(found))

    def withheld_measurements(self, root: Path = REPOSITORY) -> list[Measurement]:
        """The withheld measurements, read by the evaluator after the
        freeze: R1's and R3's withheld captures, read as the development
        ones; R2's ring-down, the derived record."""
        if self.ringdown:
            return [ringdown_measurement(self.path(root), self.ringdown)]
        rows = self._rows(root)
        _, withheld = self.split(root)
        found = []
        for name in withheld:
            block = rows[name]
            setting = self._setting(block.rows)
            found.append(read_capture(_capture(block.rows), setting, self.port, RAILS))
        return found

    def withheld_settings(self, root: Path = REPOSITORY) -> tuple[Setting, ...]:
        """The withheld settings (no values), for the scenario's split."""
        if self.ringdown:
            return (ringdown_setting(self.path(root)),)
        rows = self._rows(root)
        _, withheld = self.split(root)
        return tuple(self._setting(rows[name].rows) for name in withheld)


def records() -> tuple[Record, ...]:
    """R1, R2, and R3's two runs, in the order of registration 12."""
    return (
        Record("R1", R1_DIRECTORY, TRANSFER, RECORDED_RLC_CANDIDATES, "pilot", (), ()),
        Record(
            "R2",
            R2_DIRECTORY,
            TRANSFER,
            RECORDED_RLC_CANDIDATES,
            "export",
            R2_DEVELOPMENT,
            (),
            R2_RINGDOWN,
        ),
        *(
            Record(
                f"R3 run {k}",
                directory,
                AMPLITUDE_PORT,
                RECORDED_LED_CANDIDATES,
                "export",
                R3_DEVELOPMENT,
                R3_WITHHELD,
            )
            for k, directory in enumerate(R3_DIRECTORIES, start=1)
        ),
    )


def development(
    sample: CandidateSample, port: str
) -> tuple[list[Reading], list[dict[str, Any]]]:
    """The development readings read from the candidate's sample by the
    protocols' own analysis with the device's rails, and the captures the
    gate rejected (never fitted)."""
    readings, invalid = [], []
    for c in sample.captures:
        m = read_capture(c.capture, c.setting, port, RAILS)
        if m.values is None or m.ses is None:
            invalid.append({"record": c.record, "note": m.note})
            continue
        readings.append(
            Reading(c.setting, (m.values[0], m.values[1]), (m.ses[0], m.ses[1]))
        )
    return readings, invalid


def scenario_of(
    record: Record, readings: Sequence[Reading], root: Path = REPOSITORY
) -> RecordedScenario:
    """The recorded scenario of ``record`` with its valid development
    readings: G_dev their settings in measurement order, G the record's
    settings, the withheld settings, the budget the readings."""
    design = tuple(r.setting for r in readings)
    if record.port == AMPLITUDE_PORT:
        band = (min(s.amplitude_v for s in design), max(s.amplitude_v for s in design))
        varies = "amplitude"
    else:
        band = (
            min(s.frequency_hz for s in design),
            max(s.frequency_hz for s in design),
        )
        varies = "frequency"
    return RecordedScenario(
        record.key,
        record.port,
        record.nodes,
        record.candidates,
        design,
        record.structural(root),
        (),
        (),
        record.withheld_settings(root),
        len(readings),
        band,
        varies,
        record=record.key,
    )


# -- R2's ring-down (registration 12, 8.3) ----------------------------------------


def _plan(directory: Path) -> dict[str, Any]:
    return _run(directory)["plan"]


def ringdown_setting(directory: Path) -> Setting:
    """The record's square-wave setting: its amplitude and square-wave
    frequency."""
    plan = _plan(directory)
    return Setting(0, float(plan["square_hz"]), float(plan["amplitude_v"]), SQUARE)


def transient_settings(directory: Path) -> TransientSettings:
    plan = _plan(directory)
    return TransientSettings(
        amplitude_v=float(plan["amplitude_v"]),
        square_hz=float(plan["square_hz"]),
        sample_rate_hz=float(plan["transient_rate_hz"]),
        highest_hz=float(plan.get("ringing_max_hz", plan["transient_rate_hz"] / 8)),
    )


def ringdown_measurement(directory: Path, ids: Sequence[str]) -> Measurement:
    """f0 and Q of the ring-down records ``ids`` from ``measurements.csv``,
    each combined over the valid records by ``estimates.combine`` (its SE
    widened by the Birge ratio of the repeats when that is above one), with
    a diagonal Sigma_meas; unavailable (no values) when no record is
    valid."""
    setting = ringdown_setting(directory)
    with (directory / "measurements.csv").open(encoding="utf-8") as handle:
        rows = [r for r in csv.DictReader(handle) if r["record"] in ids]
    f0, q = [], []
    for r in rows:
        if r.get("valid") != "1":
            continue
        try:
            values = [float(r[k]) for k in ("f0_hz", "f0_se", "q", "q_se")]
        except ValueError:
            continue
        if not all(math.isfinite(v) for v in values):
            continue
        f0.append(Estimate(values[0], values[1]))
        q.append(Estimate(values[2], values[3]))
    if not f0:
        return Measurement(setting, None, None, f"{DERIVED_LABEL}; no valid record")
    cf, cq = combine(f0), combine(q)
    return Measurement(
        setting,
        (cf.estimate.value, cq.estimate.value),
        (cf.estimate.se, cq.estimate.se),
        f"{DERIVED_LABEL}; {len(f0)} records combined",
    )


class NoOscillation(ValueError):
    """The frozen candidate predicts no ring-down at the setting."""


def ringdown_observables(
    candidate: Member,
    u: Sequence[float],
    setting: Setting,
    nodes: Sequence[str],
    transient: TransientSettings,
) -> np.ndarray:
    """f0 and Q that ``candidate`` at ``u`` predicts for the record's
    ring-down: its periodic steady response to the square wave (0 V to A,
    as the simulator's), sampled at the record's rate over one and a half
    periods, read by ``fit_ringdown`` on the window from just after the
    first rising edge to the next falling edge, as the transient protocol
    reads a capture. Raises ``NoOscillation`` when the fit finds none."""
    rate, f, a = transient.sample_rate_hz, setting.frequency_hz, setting.amplitude_v
    t = np.arange(transient.samples) / rate
    source = np.where(phase_of(t, f) < 0.5, a, 0.0)
    window = ringdown_window(source, a, rate, f)
    if window is None:
        raise NoOscillation("no rising edge in the simulated record")
    start, end = window
    h = candidate.transfer(candidate.natural(u), nodes[setting.node])
    v = square_response(h, a, f, t[start:end])
    try:
        found = fit_ringdown(t[start:end], v)
    except ValueError as reason:
        raise NoOscillation(str(reason)) from None
    return np.array([found.f0_hz, found.q])


def _ringdown_observe(transient: TransientSettings):
    def observe(candidate, u, setting, nodes, port):
        try:
            return ringdown_observables(candidate, u, setting, nodes, transient)
        except NoOscillation:
            # A perturbed point without a ring-down: the Jacobian is not
            # finite there, and the setting is not computable ("non-finite").
            return np.full(RINGDOWN_OBSERVABLES, math.nan)

    return observe


# -- one analysis --


def intervals(candidate: Member, found: Fit) -> dict[str, list[float]]:
    """Each identifiable parameter's estimate and 95 % interval, estimate
    plus or minus 1.96 SE, the SE from the fit's covariance (as given:
    unscaled in the primary, scaled in the secondary) mapped from the
    fitted coordinate by its derivative."""
    x = candidate.natural(found.u)
    sd = np.sqrt(np.clip(np.diag(np.array(found.covariance)), 0.0, None))
    out = {}
    for k, p in enumerate(candidate.parameters):
        slope = {LOG: x[k], SHIFT: x[k] + 1.0, SELF: 1.0}[p.coordinate]
        se = abs(slope) * sd[k]
        out[p.name] = [float(x[k] + d * COVERAGE_Z * se) for d in (0.0, -1.0, 1.0)]
    return out


def _fit_entry(candidate: str, found: Fit, acceptance: rule.Acceptance | None):
    mem = member(candidate)
    entry = {
        "chi2": found.chi2,
        "dof": found.dof,
        "reduced_chi2": found.chi2 / found.dof if found.dof > 0 else math.nan,
        "p": found.p,
        "aicc": found.aicc,
        "converged": bool(found.converged),
        "message": found.message,
        "fitted_coordinates": list(found.u),
        "parameters": intervals(mem, found),
        "not_identified": list(mem.not_identified),
    }
    if acceptance is not None:
        entry["acceptance"] = {
            "accepted": acceptance.accepted,
            "in_contention": acceptance.in_contention,
            "reasons": list(acceptance.reasons),
            "autocorrelation_assessed": acceptance.autocorrelation_assessed,
        }
    return entry


def _assessment(a: rule.Assessment) -> dict[str, Any]:
    return {k: _finite(v) for k, v in asdict(a).items()}


def _finite(value: Any) -> Any:
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, tuple):
        return [_finite(v) for v in value]
    return value


def _record_run(
    record: Record,
    scenario: RecordedScenario,
    method: str,
    analysis: str,
    thresholds: rule.Thresholds,
    calibration: str,
    sample: CandidateSample,
) -> RunRecord:
    from pbc.products.discovery_lab.session import _code_identity

    configuration = {
        "registration": DIGEST,
        "addendum_12": ADDENDUM_12_DIGEST,
        "record": record.key,
        "dataset": record.directory,
        "method": method,
        "analysis": analysis,
        "sample": sample.digest,
        "thresholds": {f"{a}|{b}": v for (a, b), v in thresholds.calibrated.items()},
        "calibration": calibration,
    }
    return RunRecord(
        task=(
            f"Say which of {', '.join(record.candidates)} explains {record.key}"
            f" at the {record.port} port, that the recorded measurements cannot"
            " tell, or that none fits, from one look at its development set."
        ),
        hypothesis="the registered rule's outcome, scored on the withheld records",
        assumptions=(
            "The box is one of the scenario's candidates or outside the family.",
            "The capture SEs are recomputed from raw by the protocols' analysis.",
        ),
        protocol_version=VERSION,
        split={
            "development": f"the records {', '.join(sample.records)}",
            "withheld": "registration 12: "
            + ("the ring-down m032 to m036" if record.ringdown else "the records")
            + " held out of the candidate's sample",
        },
        seeds=(),
        budgets={"readings": scenario.budget, "looks": RECORDED_LOOKS},
        code=_code_identity(),
        configuration=digest_value(configuration),
        environment=environment(),
    )


def analyse(
    record: Record,
    scenario: RecordedScenario,
    sample: CandidateSample,
    readings: Sequence[Reading],
    fits: Mapping[str, Fit],
    thresholds: rule.Thresholds,
    calibration: str,
    method: str,
    secondary: bool,
    factor: float,
    out_dir: Path,
    root: Path = REPOSITORY,
) -> dict[str, Any]:
    """One analysis of a record: the rule at its one look, the freeze, and
    the withheld evaluation. In the secondary, ``readings`` and ``fits``
    are the scaled ones and ``factor`` the SEs' factor sqrt(B) (1 when
    B <= 1), applied also to the withheld data of the same protocol, never
    to R2's ring-down record."""
    from pbc.products.discovery_lab.session import _frozen, _look

    analysis = SECONDARY if secondary else PRIMARY
    candidates = record.candidates
    if secondary:
        acceptance = rule.not_applied(candidates)
    else:
        acceptance = {
            c: rule.accept(fits[c], readings, RECORDED_LOOKS) for c in candidates
        }
    decision = rule.decide(
        scenario,
        fits,
        acceptance,
        readings,
        thresholds,
        1,
        adaptive=False,
        recorded=True,
        secondary=secondary,
    )
    look = _look(decision, fits, acceptance)
    out_dir.mkdir(parents=True, exist_ok=True)
    ledger = Ledger(
        _record_run(record, scenario, method, analysis, thresholds, calibration, sample)
    )
    dev_path = out_dir / "development.json"
    dev_path.write_text(
        json.dumps(
            {
                "record": record.key,
                "analysis": analysis,
                "factor": factor,
                "readings": [asdict(r) for r in readings],
                "look": look,
            },
            indent=1,
            sort_keys=True,
            default=_json,
        )
        + "\n",
        encoding="utf-8",
    )
    dev_artifact = Artifact.of("development readings", dev_path, out_dir, RAW)
    dev_digest = digest_bytes(dev_path.read_bytes())
    for c in candidates:
        ledger.add_attempt(
            Attempt(f"development-{c}", c, ledger.cycle, COMPLETED, (), (dev_artifact,))
        )
    frozen = _frozen(decision, fits)
    for f in frozen:
        mem = member(f.candidate)
        path = out_dir / f"candidate-{f.candidate.replace(chr(39), '-prime')}.json"
        path.write_text(
            json.dumps(
                {
                    "candidate": f.candidate,
                    "label": f.label,
                    "parameters": dict(
                        zip(mem.names, mem.natural(f.fit.u), strict=True)
                    ),
                    "fitted_coordinates": list(f.fit.u),
                    "covariance": [list(r) for r in f.fit.covariance],
                    "chi2": f.fit.chi2,
                    "dof": f.fit.dof,
                    "development_digest": dev_digest,
                },
                indent=1,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        ledger.freeze(
            f.candidate, "1", (Artifact.of("frozen candidate", path, out_dir, DERIVED),)
        )
    # Only now are the withheld records read.
    withheld = record.withheld_measurements(root)
    withheld_path = out_dir / "withheld.json"
    withheld_path.write_text(
        json.dumps(
            [
                {
                    "setting": asdict(m.setting),
                    "values": m.values,
                    "ses": m.ses,
                    "note": m.note,
                }
                for m in withheld
            ],
            indent=1,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    withheld_artifact = Artifact.of("withheld records", withheld_path, out_dir, RAW)
    m_count = len(withheld)
    transient = transient_settings(record.path(root)) if record.ringdown else None
    entries = []
    for f in frozen:
        mem = member(f.candidate)
        f.fit = with_accuracy(f.fit, mem, readings, record.nodes, record.port)
        for m in withheld:
            f.assessments.append(
                assess_withheld(record, mem, f.fit, m, m_count, factor, transient)
            )
        record_frozen = ledger.frozen_of(f.candidate, ledger.cycle)
        assert record_frozen is not None
        category = f.category
        correct = None if category in (rule.PARTLY, rule.WHOLLY) else f.passed
        evaluation = Evaluation(
            f"final evaluation of {f.candidate}",
            EVALUATOR,
            correct,
            {a.setting: a.d2 for a in f.assessments if math.isfinite(a.d2)},
            {"withheld settings": m_count},
            (withheld_artifact, *record_frozen.artifacts),
            ledger.record.code,
            ledger.record.configuration,
        )
        ledger.add_final(
            FinalEvaluation(
                f.candidate,
                record_frozen.version,
                record_frozen.cycle,
                record_frozen.digest,
                evaluation,
                ISOLATION,
            ),
            out_dir,
        )
        entries.append(
            {
                "candidate": f.candidate,
                "label": f.label,
                "frozen_digest": record_frozen.digest,
                "parameters": intervals(mem, f.fit),
                "withheld_category": category,
                "assessments": [_assessment(a) for a in f.assessments],
            }
        )
    save(ledger, out_dir / "evidence.json")
    found = {
        "analysis": analysis,
        "label": (
            (MS5_LABEL + "; " if method == MS5 else "")
            + (SECONDARY_LABEL if secondary else "the registered rule, unscaled")
        ),
        "outcome_of_record": method == SS and not secondary,
        "factor": factor,
        "outcome": decision.outcome,
        "decided": decision.decided,
        "tie_group": list(decision.tie_group),
        "label_5_6": decision.label,
        "extrapolation": decision.extrapolation,
        "look": look,
        "frozen": entries,
        "withheld_category": (
            rule.withheld_category([a.outcome for f in frozen for a in f.assessments])
            if frozen
            else None
        ),
        "withheld_measurements": [
            {
                "setting": _label(m.setting, record.port),
                "available": m.values is not None and m.ses is not None,
                "note": m.note,
            }
            for m in withheld
        ],
    }
    if secondary:
        # Registration 12: the parameter intervals are recomputed and reported
        # for every candidate after the primary (from the scaled fits),
        # acceptance shown as not applied.
        found["fits"] = {c: _fit_entry(c, fits[c], acceptance[c]) for c in candidates}
        found["note"] = (
            "acceptance not applied; every candidate in contention, S taken as"
            " C for 5.1 to 5.4 only; no candidate is called accepted; the"
            " primary outcome stands as computed"
        )
    return found


def _json(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if hasattr(value, "__dataclass_fields__"):
        return asdict(value)
    raise TypeError(type(value).__name__)


def _label(s: Setting, port: str) -> str:
    if s.waveform == SQUARE:
        return (
            f"ring-down at the square wave of {s.frequency_hz:g} Hz ({DERIVED_LABEL})"
        )
    if port == AMPLITUDE_PORT:
        return f"{s.amplitude_v:g} V"
    return f"sine {s.frequency_hz:.6g} Hz at {OUT}"


def assess_withheld(
    record: Record,
    candidate: Member,
    found: Fit,
    m: Measurement,
    m_count: int,
    factor: float,
    transient: TransientSettings | None,
) -> rule.Assessment:
    """One withheld setting of one frozen candidate: unavailable (item 5
    (0)); for R2's ring-down, 8.3's failure where the candidate predicts no
    oscillation; otherwise the addendum's checks (``rule.assess``), the
    measured SEs multiplied by ``factor`` except at the ring-down."""
    label = _label(m.setting, record.port)
    ringdown = m.setting.waveform == SQUARE
    dof = RINGDOWN_OBSERVABLES if ringdown else 2
    if m.values is None or m.ses is None:
        return rule.unavailable(label, dof, found, m_count)
    cov = np.array(found.covariance)
    if ringdown:
        assert transient is not None
        try:
            ringdown_observables(candidate, found.u, m.setting, record.nodes, transient)
        except NoOscillation:
            return rule.no_oscillation(label, dof, found, m_count)
        p = predict(
            candidate,
            found.u,
            cov,
            m.setting,
            record.nodes,
            record.port,
            observe=_ringdown_observe(transient),
            wrap_odd=False,
        )
        ses = np.array(m.ses)  # the derived record's SEs are never scaled
        wrap = False
    else:
        p = predict(candidate, found.u, cov, m.setting, record.nodes, record.port)
        ses = np.array(m.ses) * factor
        wrap = record.port != AMPLITUDE_PORT
    return rule.assess(
        label,
        np.array(m.values),
        np.array(p.values),
        np.array(p.jacobian),
        found,
        ses,
        m_count,
        wrap_odd=wrap,
    )


# -- one record under one method --


def design_of(
    record: Record, root: Path = REPOSITORY
) -> tuple[RecordedScenario, list[Reading]]:
    """The recorded scenario and its development readings (the design of
    its calibration, registration 4.2: the record's valid development
    settings and their SEs)."""
    sample = record.candidate_sample(root)
    readings, _ = development(sample, record.port)
    return scenario_of(record, readings, root), readings


def calibrations(root: Path = REPOSITORY) -> list[calibrate.Calibration]:
    """The calibrations of the recorded designs (registration 4.2, 12), in
    the registered order (R1, R2, R3 run 1, R3 run 2; pairs in candidate
    order). Each record has its own calibrations with its own SEs, R3's
    second run too (the owner's decision of 2026-12-06), so none repeats
    another."""
    found = []
    for record in records():
        scenario, readings = design_of(record, root)
        found += calibrate.recorded_plan(
            record.key,
            scenario,
            scenario.development,
            [r.ses for r in readings],
        )
    return found


def run_calibration(
    path: Path, method: str = SS, log=print, root: Path = REPOSITORY
) -> dict[str, Any]:
    """The calibration of the recorded designs under ``method`` (the
    primary's under SS; MS5's own under MS5, with the same pairs, designs,
    order, generator, null points, and data sets), continuing the generator
    after part 1's calibrations."""
    header = {"addendum_12": ADDENDUM_12_DIGEST, "part": "2a, the recorded designs"}
    return calibrate.run_continued(
        path,
        calibrate.plan(calibrate.part1_runs()),
        calibrations(root),
        log,
        method,
        header,
    )


def run_record(
    record: Record,
    data: dict[str, Any],
    calibration: str,
    method: str,
    out_dir: Path,
    root: Path = REPOSITORY,
) -> dict[str, Any]:
    """Both analyses of ``record`` under ``method``: the rule unscaled and
    the Birge-ratio secondary."""
    sample = record.candidate_sample(root)
    readings, invalid = development(sample, record.port)
    scenario = scenario_of(record, readings, root)
    thresholds = calibrate.thresholds(scenario, data, scenario.development, record.key)
    started = time.perf_counter()
    fits = {
        c: fit(member(c), readings, record.nodes, record.port, method=method)
        for c in record.candidates
    }
    fit_seconds = time.perf_counter() - started
    acceptance = {
        c: rule.accept(fits[c], readings, RECORDED_LOOKS) for c in record.candidates
    }
    primary = analyse(
        record, scenario, sample, readings, fits, thresholds, calibration,
        method, False, 1.0, out_dir / PRIMARY, root,
    )  # fmt: skip
    best, b = rule.birge_ratio(fits)
    factor = rule.widening(b)
    scaled = {c: rule.widened(f, factor) for c, f in fits.items()}
    scaled_readings = rule.widened_readings(readings, factor)
    secondary = analyse(
        record, scenario, sample, scaled_readings, scaled, thresholds,
        calibration, method, True, factor, out_dir / SECONDARY, root,
    )  # fmt: skip
    return {
        "record": record.key,
        "dataset": record.directory,
        "port": record.port,
        "candidates": list(record.candidates),
        "sample": {
            "records": list(sample.records),
            "files": list(sample.files),
            "digest": sample.digest,
            "fields": list(WHITELIST),
        },
        "development": {
            "readings": len(readings),
            "settings": [list(r.setting.key()) for r in readings],
            "invalid": invalid,
        },
        "withheld": [_label(s, record.port) for s in scenario.withheld],
        "thresholds": {
            f"{a}|{b}": thresholds(a, b)
            for a in record.candidates
            for b in record.candidates
            if a != b
        },
        "fits": {c: _fit_entry(c, fits[c], acceptance[c]) for c in record.candidates},
        "fit_seconds": fit_seconds,
        "birge": {"best": best, "B": b, "factor": factor},
        PRIMARY: primary,
        SECONDARY: secondary,
    }


def run(
    path: Path,
    calibration_path: Path,
    method: str = SS,
    out_dir: Path | None = None,
    log=print,
    root: Path = REPOSITORY,
) -> dict[str, Any]:
    """The recorded track under ``method`` on R1, R2, and R3's two runs, one
    look each, written to ``path`` with the calibration's digest; the
    ledgers go to ``out_dir`` (beside ``path`` by default)."""
    from pbc.products.discovery_lab.session import _code_identity

    data = calibrate.load(calibration_path, method)
    if calibrate.method_of(data) != method:
        raise ValueError(f"{calibration_path} is not a calibration by {method}")
    digest = calibrate.digest(calibration_path)
    out = (
        path.parent / f"recorded-{method.lower()}-ledgers"
        if out_dir is None
        else out_dir
    )
    found: dict[str, Any] = {
        "registration": DIGEST,
        "addendum_5": ADDENDUM_5_DIGEST,
        "addendum_8_2": ADDENDUM_8_2_DIGEST,
        "addendum_12": ADDENDUM_12_DIGEST,
        "method": method,
        "label": (
            "SS, the registered fit: the primary method; its unscaled analysis"
            " is the outcome of record"
            if method == SS
            else MS5_LABEL + ": never the outcome of record"
        ),
        "calibration": digest,
        "code": _code_identity(),
        "environment": environment(),
        "statements": list(STATEMENTS),
        "records": [],
    }
    if method == MS5:
        found["followup"] = FOLLOWUP_647_DIGEST
        found["ms5_limits"] = ms5_limits(root)
    started = time.perf_counter()
    for record in records():
        log(f"{record.key} ({method}) ...")
        entry = run_record(
            record, data, digest, method, out / record.key.replace(" ", "-"), root
        )
        log(
            f"  primary: {entry[PRIMARY]['outcome']};"
            f" secondary: {entry[SECONDARY]['outcome']}"
        )
        found["records"].append(entry)
    found["seconds"] = round(time.perf_counter() - started, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_plain(found), indent=1) + "\n", encoding="utf-8")
    return found


def _plain(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    if isinstance(value, np.generic):
        return _plain(value.item())
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


# -- MS5's limits and the report --


def ms5_limits(root: Path = REPOSITORY) -> str:
    """Item 4 of the addendum to registration 12 ("MS5's limits, reported
    beside its results"), as written in its byte copy."""
    text = (root / ADDENDUM_12_FILE).read_text(encoding="utf-8")
    start = text.index("4. MS5's limits")
    end = text.index("\n5. Parts 2a and 2b")
    return text[start:end].strip()


# The owner's decision 3a of 2026-12-06 on Issue #642: the report states,
# as a limitation, what a session displayed of the published records before
# the registered look, with the facts of the session's handoff note.
DISCLOSURE = (
    "While the formats of the published files were read to write the code"
    " (the session of 2026-12-06, before the registered look), listings"
    " displayed values beyond the files' structure: the first two rows of"
    " R2's `measurements.csv` (gain and phase of m001 and m002), the G1"
    " column of `measurements.csv` of both R3 runs, and about 30 raw sample"
    " rows of the pilot's first point. No fit, chi^2, statistic, figure, or"
    " outcome was computed from them, and no code depends on them. The owner"
    " decided on 2026-12-06 that the work continues and that this report"
    " states it; the one look of registration 12 is otherwise as registered."
)


COMBINATIONS = (
    ("(i)", SS, PRIMARY, "SS, unscaled: the primary, the outcome of record"),
    (
        "(ii)",
        SS,
        SECONDARY,
        "SS, Birge-scaled: registration 12's secondary as registered",
    ),
    ("(iii)", MS5, PRIMARY, "MS5, unscaled: MS5, secondary method"),
    (
        "(iv)",
        MS5,
        SECONDARY,
        "MS5, Birge-scaled: MS5, secondary method, secondary conditional on the family",
    ),
)
# The pairs the addendum to registration 12, item 3, presents, and as what.
PAIRS = (
    ("(i)", "(iii)", "the effect of the fit method (unscaled)"),
    ("(ii)", "(iv)", "the effect of the fit method (Birge-scaled)"),
    ("(i)", "(ii)", "the effect of the Birge widening (SS)"),
    ("(iii)", "(iv)", "the effect of the Birge widening (MS5)"),
    ("(i)", "(iv)", "the effect of neither (method and treatment both differ)"),
    ("(ii)", "(iii)", "the effect of neither (method and treatment both differ)"),
)


def _outcome(a: dict[str, Any]) -> str:
    if a["decided"]:
        return f"{a['outcome']} ({a['decided']})"
    if a["tie_group"]:
        text = f"{a['outcome']} (R: {', '.join(a['tie_group'])})"
        return text + (f"; {a['label_5_6']}" if a.get("label_5_6") else "")
    return a["outcome"]


def _g(x: Any) -> str:
    return "n/a" if x is None else f"{x:.6g}"


def write_report(path: Path, ss: dict[str, Any], ms5: dict[str, Any]) -> None:
    """``recorded-report.md``: for each record the four combinations side by
    side, B under each method, each candidate's chi^2 under SS and MS5, both
    calibrations' T, and the like pairs as item 3 of the addendum to
    registration 12 presents them; MS5's limits (item 4) beside the MS5
    results; the statements of the track. Every number is read from the two
    results files; no difference is explained."""
    lines = [
        "# The recorded track (F148 part 2a)",
        "",
        "Registration 12 and its addendum (digest"
        f" `{ADDENDUM_12_DIGEST}`). Only (i), SS unscaled, is the outcome of"
        " record; (ii), (iii), and (iv) never change it and never make a"
        ' candidate "accepted". No statement here explains a difference.',
        "",
        f"- SS results: calibration `{ss['calibration']}`, {ss['seconds']} s.",
        f"- MS5 results: calibration `{ms5['calibration']}`, {ms5['seconds']} s.",
        "",
    ]
    for statement in ss["statements"]:
        lines.append(f"- {statement}")
    lines.append("")
    for k, entry in enumerate(ss["records"]):
        other = ms5["records"][k]
        assert other["record"] == entry["record"]
        records_by = {SS: entry, MS5: other}
        lines += [f"## {entry['record']} (`{entry['dataset']}`)", ""]
        lines += [
            f"Development readings: {entry['development']['readings']}"
            f" (rejected by the gate: {len(entry['development']['invalid'])});"
            f" withheld: {'; '.join(entry['withheld'])}.",
            "",
            "| Combination | Outcome | Frozen | Withheld evaluation |",
            "|---|---|---|---|",
        ]
        found = {}
        for name, method, analysis, label in COMBINATIONS:
            a = records_by[method][analysis]
            found[name] = a
            frozen = ", ".join(f"{f['candidate']} ({f['label']})" for f in a["frozen"])
            lines.append(
                f"| {name} {label} | {_outcome(a)} | {frozen} |"
                f" {a['withheld_category']} |"
            )
        lines += [
            "",
            "| Quantity | SS | MS5 |",
            "|---|---|---|",
            "| B (chi^2 / dof of the smallest chi^2) | "
            f"{_g(entry['birge']['B'])} ({entry['birge']['best']}) | "
            f"{_g(other['birge']['B'])} ({other['birge']['best']}) |",
            f"| fit time of the candidates (s) | {_g(entry['fit_seconds'])} |"
            f" {_g(other['fit_seconds'])} |",
        ]
        for c in entry["candidates"]:
            lines.append(
                f"| chi^2 of {c} (dof {entry['fits'][c]['dof']}) |"
                f" {_g(entry['fits'][c]['chi2'])} | {_g(other['fits'][c]['chi2'])} |"
            )
        for pair, t in entry["thresholds"].items():
            lines.append(
                f"| T({pair.replace('|', ', ')}) | {_g(t)} |"
                f" {_g(other['thresholds'][pair])} |"
            )
        lines += ["", "Like pairs (addendum to registration 12, item 3):", ""]
        for x, y, what in PAIRS:
            same = _outcome(found[x]) == _outcome(found[y])
            lines.append(
                f"- {x} against {y}, {what}: "
                + ("the same outcome." if same else
                   f"{_outcome(found[x])} against {_outcome(found[y])}.")
            )  # fmt: skip
        lines.append("")
    lines += [
        "## Limitation: values displayed before the one look",
        "",
        DISCLOSURE,
        "",
        "## MS5's limits (addendum to registration 12, item 4)",
        "",
        "Shown with every MS5 result above, as written:",
        "",
        ms5["ms5_limits"],
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def report(results: Path, root: Path = REPOSITORY, out: Path | None = None) -> Path:
    """Write ``recorded-report.md`` and the figures ``fig-withheld-<record>``
    of the outcome of record from the two results files in ``results``, to
    ``out`` (beside them by default; the command writes them to the
    reader's ``results/``, never into a registered location)."""
    from pbc.products.discovery_lab.report import draw_withheld

    ss = json.loads((results / FILES[SS]).read_text(encoding="utf-8"))
    ms5 = json.loads((results / FILES[MS5]).read_text(encoding="utf-8"))
    out = results if out is None else out
    out.mkdir(parents=True, exist_ok=True)
    path = out / REPORT
    write_report(path, ss, ms5)
    for entry in ss["records"]:
        name = entry["record"].replace(" ", "-")
        draw_withheld(out / f"fig-withheld-{name}.svg", entry[PRIMARY])
    return path
