"""The live blind run of the System Discovery Lab (Issue #644).

The registration is ``products/discovery-lab/registration-644.md``, a byte
copy of the text between the markers of the plan of Issue #644, with the
digest ``registration.BLIND_644_DIGEST``. It uses F148's registration and
its addenda by reference and changes none of them. This module holds:

- the configurations the owner may hide (B.2), with their nominal f0 and
  Q, and the current bound of each under the live envelope as it stands
  (B.3, ``bounds``);
- the two scenarios run on every box (B.4, ``scenarios``): the public parts
  of F148's controls C2a and C2e, so that the registered calibration of
  part 1 serves unchanged;
- the lot and the sealed note (B.6, ``draw`` and ``write_note``), which
  only the owner runs, outside the repository, and which prints only the
  note's SHA-256;
- the session on the box (B.7, ``run``), on a driver the caller opened (the
  command line opens the Analog Discovery 3 lazily; a test passes a
  stand-in), with the private part unknown to the product;
- the reveal and the comparison with the truth (B.7 (4) and B.8,
  ``reveal`` and ``compare``), which refuse before both final evaluations
  are recorded or when the note is not the posted one.

The session and its export take the registration they run under
(``Under``); the default, ``UNDER_644``, is this registration's. The
second run, Issue #699, runs the same session under its own
(``blind_rlc``).

No module here imports a device driver; the device is the caller's.
"""

import hashlib
import json
import math
import os
import re
import secrets
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

import numpy as np

from pbc.electromagnetism.networks import OUT
from pbc.evidence.records import load
from pbc.instruments import (
    LIVE,
    SINE,
    SQUARE,
    Driver,
    Envelope,
    Instrument,
    InstrumentRun,
    Interlock,
    Refused,
    utc_now,
)
from pbc.instruments.simulated import (
    LED_BENCH_PAIR,
    SimulatedNetworkBench,
    square_wave,
)
from pbc.products.discovery_lab import calibrate, report, rule
from pbc.products.discovery_lab.family import member, truth_network
from pbc.products.discovery_lab.registration import (
    ADDENDUM_5_DIGEST,
    ADDENDUM_8_2_DIGEST,
    ADDENDUM_14_DIGEST,
    BLIND_644_DIGEST,
    CAPTURE_SAMPLES,
    DIGEST,
    SERIES_RESISTANCE_OHM,
    Private,
    Scenario,
    Setting,
    led,
    transfer,
)
from pbc.products.discovery_lab.session import SessionResult, run_session
from pbc.products.discovery_lab.space import capture_rate
from pbc.products.physics_lab.bench import RESISTANCE_TOLERANCE
from pbc.products.physics_lab.protocol import LIVE_CURRENT_LIMIT_A, live_envelope
from pbc.products.physics_lab.quality import rails_for

ISSUE = 644
SERIES_RLC = "series-rlc"
LED_PAIR = "led-pair"
TYPES = (SERIES_RLC, LED_PAIR)  # lot 1, in this order
DEVICE_ID = "AD3-001"  # the public identifier; the serial is written nowhere
STRATEGY = "S3"
SESSION_FILE = "session.json"
REVEAL_FILE = "reveal.json"
NOTE_SCHEMA = "pbc-blind-note/1"
SALT_BYTES = 32  # 256 bits; the registration asks for at least 128
MIN_SALT_BITS = 128
SHA256 = re.compile(r"^[0-9a-f]{64}$")
# B.3: R_s at its lower tolerance, as F145's live bench builds the envelope.
LOWEST_SERIES_OHM = SERIES_RESISTANCE_OHM * (1.0 - RESISTANCE_TOLERANCE)
INTERLOCK = "box-connected"
CONFIRMATION = (
    "confirm that the box is connected as registered: W1 -> 100 ohm -> the"
    " box's IN; scope 1+ at W1, 2+ at the box's OUT, both minus and the"
    " box's GND at ground. The current bound assumes at least"
    f" {LOWEST_SERIES_OHM:g} ohm in series and a passive box; it is computed"
    " from the declared wiring, not measured, and does not hold under other"
    " wiring. The product never rewires a circuit."
)
ASSUMPTIONS = (
    "The box is one of the configurations of the registration of Issue #644,"
    " drawn by lot and sealed; the product does not know which.",
    "The channels and their noise are the device's; each reading's SEs are"
    " its capture's.",
)


@dataclass(frozen=True)
class Under:
    """The registration a blind run runs under: its Issue, the registrations
    whose digests the session and its export record (its own first, then any
    it uses by reference), and the assumptions of the ledger."""

    issue: int
    registrations: tuple[tuple[int, str], ...]
    assumptions: tuple[str, ...]

    def digests(self) -> dict[str, str]:
        return {f"registration_{n}": d for n, d in self.registrations}


UNDER_644 = Under(ISSUE, ((ISSUE, BLIND_644_DIGEST),), ASSUMPTIONS)


@dataclass(frozen=True)
class Configuration:
    """A configuration the owner may build (B.2): its key, its type, its
    nominal element values in SI units, and what it is in words."""

    key: str
    kind: str
    values: tuple[tuple[str, float], ...]
    description: str

    def value(self, name: str) -> float:
        return dict(self.values)[name]

    @property
    def f0_hz(self) -> float | None:
        if self.kind != SERIES_RLC:
            return None
        return 1.0 / (2.0 * math.pi * math.sqrt(self.value("L") * self.value("C")))

    @property
    def q_nominal(self) -> float | None:
        """sqrt(L/C) / (R_s + R_L), the coil's resistance left out (it is
        not measured, F155's reservation), so the real Q is lower."""
        if self.kind != SERIES_RLC:
            return None
        return math.sqrt(self.value("L") / self.value("C")) / (
            SERIES_RESISTANCE_OHM + self.value("R_L")
        )

    def record(self) -> dict[str, Any]:
        found: dict[str, Any] = {
            "configuration": self.key,
            "type": self.kind,
            "values": dict(self.values),
            "description": self.description,
        }
        if self.kind == SERIES_RLC:
            found |= {"f0_hz": self.f0_hz, "q_nominal": self.q_nominal}
        return found


def _rlc(key: str, c: float, r_l: float, words: str) -> Configuration:
    return Configuration(
        key, SERIES_RLC, (("R_L", r_l), ("L", 1e-3), ("C", c)), f"IN -> {words}"
    )


# B.2, in the order of lot 2.
RLC_CONFIGURATIONS = (
    _rlc("RLC-1", 4.7e-9, 0.0, "the 1 mH coil -> OUT -> 4.7 nF -> GND"),
    _rlc("RLC-2", 10e-9, 0.0, "the 1 mH coil -> OUT -> 10 nF -> GND"),
    _rlc("RLC-3", 15e-9, 0.0, "the 1 mH coil -> OUT -> 15 nF -> GND"),
    _rlc("RLC-4", 47e-9, 0.0, "the 1 mH coil -> OUT -> 47 nF -> GND"),
    _rlc("RLC-5", 4.7e-9, 51.0, "51 ohm -> the 1 mH coil -> OUT -> 4.7 nF -> GND"),
    _rlc("RLC-6", 10e-9, 51.0, "51 ohm -> the 1 mH coil -> OUT -> 10 nF -> GND"),
)
LED_CONFIGURATION = Configuration(
    "LED-1",
    LED_PAIR,
    (),
    "IN joined to OUT; two red 5 mm LEDs in anti-parallel from OUT to GND"
    " (F145's pair)",
)
CONFIGURATIONS = (*RLC_CONFIGURATIONS, LED_CONFIGURATION)


def configuration(key: str) -> Configuration:
    for c in CONFIGURATIONS:
        if c.key == key:
            return c
    raise KeyError(f"no configuration {key!r} in the registration of Issue #644")


# -- B.4: the scenarios ----------------------------------------------------------------


def scenarios() -> tuple[Scenario, Scenario]:
    """blind-transfer (C2a's public part, F1 and F2) and blind-amplitude
    (C2e's public part, F0 and F6), in the order they run."""
    return (
        replace(transfer(("F1", "F2")), name="blind-transfer"),
        replace(led(("F0", "F6")), name="blind-amplitude"),
    )


# -- B.3: the envelope and the current bounds ------------------------------------------


def box_envelope(confirmed: Callable[[], bool]) -> Envelope:
    """The live envelope as it stands, as F145's live bench builds it: R_s
    at its lower tolerance, the sine and the square wave, and the interlock
    that the box is connected as registered."""
    interlock = Interlock(INTERLOCK, CONFIRMATION, confirmed)
    return replace(
        live_envelope(LOWEST_SERIES_OHM, (interlock,)), waveforms=(SINE, SQUARE)
    )


def _settings(scenario: Scenario) -> tuple[Setting, ...]:
    return (*scenario.structural, *scenario.withheld)


def bounds() -> list[dict[str, Any]]:
    """For each configuration and scenario: the stated bound, the largest
    amplitude over the scenario's settings divided by R_s at its lower
    tolerance (a passive box behind R_s, for the sine and for a step); and
    the largest current the simulated box at its nominal values reaches
    over every setting, with the largest response at OUT (V)."""
    found = []
    for c in CONFIGURATIONS:
        for sc in scenarios():
            settings = _settings(sc)
            largest_a = max(s.amplitude_v for s in settings)
            simulated, response = _simulated_extremes(c, settings)
            found.append(
                {
                    "configuration": c.key,
                    "scenario": sc.name,
                    "largest_amplitude_v": largest_a,
                    "bound_a": largest_a / LOWEST_SERIES_OHM,
                    "envelope_limit_a": LIVE_CURRENT_LIMIT_A,
                    "simulated_largest_current_a": simulated,
                    "simulated_largest_response_v": response,
                }
            )
    return found


def source_wave(setting: Setting, t: np.ndarray) -> np.ndarray:
    """W1 at the times ``t``: a sine about 0 V, or the contract's square
    wave from 0 V to the amplitude."""
    if setting.waveform == SQUARE:
        return square_wave(setting.amplitude_v, setting.frequency_hz, t)
    return setting.amplitude_v * np.cos(2.0 * math.pi * setting.frequency_hz * t)


def _simulated_extremes(
    c: Configuration, settings: Sequence[Setting]
) -> tuple[float, float]:
    if c.kind == LED_PAIR:  # memoryless: the current follows the source
        current = response = 0.0
        for s in settings:
            t = np.arange(CAPTURE_SAMPLES) / capture_rate(s)
            v = source_wave(s, t)
            pair = LED_BENCH_PAIR.pair_voltage(v)
            current = max(
                current, float(np.max(np.abs(v - pair))) / SERIES_RESISTANCE_OHM
            )
            response = max(response, float(np.max(np.abs(pair))))
        return current, response
    bench = SimulatedNetworkBench(
        truth_network(SERIES_RLC, dict(c.values)), OUT, noise_v=0.0
    )
    response = 0.0
    for s in settings:
        if s.waveform == SQUARE:
            bench.set_output(s.amplitude_v, s.frequency_hz, SQUARE)
        else:
            bench.set_output(s.amplitude_v, s.frequency_hz)
        capture = bench.capture(capture_rate(s), CAPTURE_SAMPLES)
        response = max(response, float(np.max(np.abs(capture.channels["response"]))))
    return float(bench.identity()["largest_current_a"]), response


# -- B.6: the lot and the sealed note --------------------------------------------------


def draw(
    randbelow: Callable[[int], int] = secrets.randbelow,
    token: Callable[[int], bytes] = secrets.token_bytes,
    now: Callable[[], str] = utc_now,
) -> bytes:
    """The note's bytes: lot 1 the type (1/2 each), for the series RLC lot 2
    the configuration (1/6 each), a salt of 256 random bits, the
    registration's digest; canonical JSON with a final newline."""
    k1 = randbelow(len(TYPES))
    lots: dict[str, int] = {"type": k1}
    if TYPES[k1] == SERIES_RLC:
        k2 = randbelow(len(RLC_CONFIGURATIONS))
        lots["configuration"] = k2
        chosen = RLC_CONFIGURATIONS[k2]
    else:
        chosen = LED_CONFIGURATION
    note = {
        "schema": NOTE_SCHEMA,
        "issue": ISSUE,
        "registration": BLIND_644_DIGEST,
        "type": chosen.kind,
        "configuration": chosen.key,
        "values": dict(chosen.values),
        "description": chosen.description,
        "lots": lots,
        "salt": token(SALT_BYTES).hex(),
        "drawn_utc": now(),
    }
    return (json.dumps(note, sort_keys=True, indent=1) + "\n").encode("utf-8")


def inside_repository(path: Path) -> bool:
    """Whether ``path`` lies in a Git repository or worktree: any of its
    directories holds a ``.git`` entry."""
    resolved = path.expanduser().resolve()
    return any((d / ".git").exists() for d in resolved.parents)


def write_note(path: Path, note: bytes) -> str:
    """Write the note to ``path``, never inside a repository and never over
    a file, readable by its owner only; return its SHA-256."""
    path = path.expanduser()
    if inside_repository(path):
        raise ValueError(
            f"{path} lies inside a Git repository; the note is kept outside it"
        )
    if not path.parent.is_dir():
        raise ValueError(f"no directory {path.parent}")
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "wb") as handle:
        handle.write(note)
    return hashlib.sha256(note).hexdigest()


def read_note(data: bytes) -> tuple[dict[str, Any], Configuration]:
    """The note and its configuration, checked against this registration:
    the schema, the Issue, the digest, a salt of at least 128 bits, and the
    configuration's type and values as registered."""
    note = json.loads(data.decode("utf-8"))
    problems = []
    if note.get("schema") != NOTE_SCHEMA:
        problems.append("the schema")
    if note.get("issue") != ISSUE:
        problems.append("the Issue")
    if note.get("registration") != BLIND_644_DIGEST:
        problems.append("the registration's digest")
    salt = str(note.get("salt", ""))
    if not re.fullmatch(r"[0-9a-f]+", salt) or 4 * len(salt) < MIN_SALT_BITS:
        problems.append("a salt of at least 128 bits")
    try:
        chosen = configuration(str(note.get("configuration")))
    except KeyError:
        problems.append("a registered configuration")
        chosen = None
    if chosen is not None and (
        note.get("type") != chosen.kind or note.get("values") != dict(chosen.values)
    ):
        problems.append("the configuration's type and values as registered")
    if problems:
        raise ValueError("the note does not hold " + ", ".join(problems))
    assert chosen is not None
    return note, chosen


# -- B.7: the session on the box -------------------------------------------------------


def public_identity(identity: Mapping[str, str]) -> dict[str, str]:
    """The device's identity as published: the serial replaced by the public
    identifier, the local library path left out."""
    found = {k: str(v) for k, v in identity.items() if k != "library"}
    if "serial" in found:
        found["serial"] = DEVICE_ID
    return found


class AttemptEnded(Exception):
    """A refusal of the device or the envelope during the blind run: it ends
    the attempt (B.7). Deliberately neither a ``ValueError`` nor a
    ``RuntimeError``, so that the candidate's tool does not turn it into a
    refused call and the session does not measure on."""

    def __init__(self, reason: Refused):
        super().__init__(str(reason))
        self.reason = reason


class WatchedInstrument(Instrument):
    """The guarded instrument, unchanged, whose refusals end the attempt."""

    def excite(self, *args: Any, **kwargs: Any) -> None:
        try:
            super().excite(*args, **kwargs)
        except Refused as reason:
            raise AttemptEnded(reason) from reason

    def acquire(self, *args: Any, **kwargs: Any) -> Any:
        try:
            return super().acquire(*args, **kwargs)
        except Refused as reason:
            raise AttemptEnded(reason) from reason

    def output_off(self) -> None:
        # A stop that a lost device does not confirm ends the attempt too,
        # also inside a development call (DevelopmentBench.measure).
        try:
            super().output_off()
        except Refused as reason:
            raise AttemptEnded(reason) from reason


def _check_hash(note_sha256: str) -> str:
    value = note_sha256.strip().lower()
    if not SHA256.fullmatch(value):
        raise ValueError("the note's SHA-256 is 64 hexadecimal digits")
    return value


def check(out: Path, note_sha256: str, calibration: Path) -> tuple[str, Any]:
    """The checks of an attempt that need no device: the note's SHA-256,
    an empty or new output directory, and the readable calibration file of
    part 1. Returns the hash and the calibration's data; raises
    ``ValueError`` or ``OSError`` with the reason. The command runs them
    before it opens the device, and ``run`` again."""
    sha = _check_hash(note_sha256)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError(f"{out} is not empty; each attempt has its own directory")
    data = json.loads(calibration.read_text(encoding="utf-8"))
    return sha, data


def run(
    driver: Driver,
    out: Path,
    note_sha256: str,
    confirmed: bool,
    calibration: Path,
    under: Under = UNDER_644,
) -> dict[str, Any]:
    """Run blind-transfer, then blind-amplitude, on the box behind
    ``driver`` (opened by the caller, who closes it), and write each
    scenario's export and ``session.json`` into ``out``. ``calibration`` is
    the registered calibration file of part 1; ``under`` the registration
    the run runs under (Issue #644's by default). The private part is unknown:
    no truth reaches the product. A refusal of the device or the envelope
    ends the attempt (``WatchedInstrument``), as does any other error; it
    is written with its reason (and a failed stop of W1, if any) and raised
    again."""
    sha, data = check(out, note_sha256, calibration)
    out.mkdir(parents=True, exist_ok=True)
    calibration_digest = calibrate.digest(calibration)
    flag = {"confirmed": bool(confirmed)}
    envelope = box_envelope(lambda: flag["confirmed"])
    mode = str(getattr(driver, "mode", LIVE))

    def bench(scenario: Scenario, private: Private, seed: int) -> dict[int, Instrument]:
        return {0: WatchedInstrument(driver, envelope)}

    session: dict[str, Any] = {
        "issue": under.issue,
        **under.digests(),
        "registration": DIGEST,
        "addenda": {
            "14": ADDENDUM_14_DIGEST,
            "5": ADDENDUM_5_DIGEST,
            "8.2": ADDENDUM_8_2_DIGEST,
        },
        "note_sha256": sha,
        "calibration": calibration_digest,
        "mode": mode,
        "device": public_identity(driver.identity()),
        "envelope": envelope.describe(),
        "strategy": STRATEGY,
        "started": utc_now(),
        "status": "running",
        "scenarios": [],
    }
    try:
        for scenario in scenarios():
            started = utc_now()
            result = run_session(
                scenario,
                Private(None, 0),
                STRATEGY,
                calibrate.thresholds(scenario, data),
                calibration_digest,
                out_dir=out / scenario.name,
                evaluability=True,
                bench=bench,
                rails=rails_for(mode),
                assumptions=under.assumptions,
            )
            _export(out / scenario.name, result, scenario, calibration_digest, mode,
                    session["device"], started, under)  # fmt: skip
            session["scenarios"].append(_summary(result, scenario))
    except BaseException as ended:
        # Any end before both evaluations is a failed attempt, kept with its
        # reason (B.7). The stop of W1 may itself fail (a lost device: the
        # stop is not confirmed); that is recorded too, and neither it nor
        # anything else keeps session.json from being written.
        reason = ended.reason if isinstance(ended, AttemptEnded) else ended
        session |= {
            "status": "failed",
            "reason": f"{type(reason).__name__}: {reason}",
            "finished": utc_now(),
        }
        try:
            driver.output_off()  # W1 off at once; the caller closes the device
        except Exception as stop:
            session["output_off_error"] = f"{type(stop).__name__}: {stop}"
        finally:
            _write_session(out, session)
        if isinstance(ended, AttemptEnded):
            raise reason from None
        raise
    session |= {"status": "completed", "finished": utc_now()}
    _write_session(out, session)
    return session


def _write_session(out: Path, session: dict[str, Any]) -> None:
    (out / SESSION_FILE).write_text(
        json.dumps(session, indent=1, default=_plain) + "\n", encoding="utf-8"
    )


def _export(
    directory: Path,
    result: SessionResult,
    scenario: Scenario,
    calibration: str,
    mode: str,
    device: dict[str, str],
    started: str,
    under: Under = UNDER_644,
) -> None:
    """The scenario's export: the raw samples, ``run.json`` (the session's
    data with the execution mode of its segments), and ``report.md``; the
    ledger ``evidence.json`` is the session's own."""
    report.write_raw(directory / "raw.csv", result, scenario)
    data = report.run_data(result, scenario, calibration)
    data["segments"] = [
        InstrumentRun(
            mode=mode,
            device=device,
            configuration={"segment": name},
            units={"t": "s", "source": "V", "response": "V"},
            processing=(
                "quality gate with the device's rails",
                "observables of registration 1",
            ),
            started=started,
            finished=utc_now(),
            new_experiment=True,
        ).to_dict()
        for name in ("development", "withheld evaluation")
    ]
    data["seed"] = None  # no seed: the readings are the device's
    data |= under.digests()
    (directory / "run.json").write_text(
        json.dumps(data, indent=1, default=_plain) + "\n", encoding="utf-8"
    )
    (directory / "report.md").write_text(_report(data, mode, under), encoding="utf-8")


def _summary(result: SessionResult, scenario: Scenario) -> dict[str, Any]:
    frozen = []
    for f in result.frozen:
        m = member(f.candidate)
        se = np.sqrt(np.diag(np.array(f.fit.covariance)))
        frozen.append(
            {
                "candidate": f.candidate,
                "label": f.label,
                "parameters": {
                    p.name: {"value": v, "fitted": u, "se_fitted": s, "unit": p.unit}
                    for p, v, u, s in zip(
                        m.parameters, m.natural(f.fit.u), f.fit.u, se, strict=True
                    )
                },
                "chi2": f.fit.chi2,
                "dof": f.fit.dof,
                "withheld_category": f.category,
            }
        )
    return {
        "scenario": scenario.name,
        "port": scenario.port,
        "candidates": list(scenario.candidates),
        "outcome": result.outcome,
        "decided": result.decided,
        "tie_group": list(result.tie_group),
        "label": result.label,
        "readings": result.readings,
        "frozen": frozen,
        "withheld_category": result.withheld_category,
        "withheld_probed": result.probed_withheld,
        "refused_calls": result.refused_calls,
        "evidence": f"{scenario.name}/evidence.json",
    }


def _report(data: dict[str, Any], mode: str, under: Under = UNDER_644) -> str:
    sc = data["scenario"]
    registrations = "; ".join(
        f"Registration of Issue #{n}: `{d[:16]}`" for n, d in under.registrations
    )
    lines = [
        f"# System Discovery Lab, the blind run of Issue #{under.issue}: {sc['name']}",
        "",
        f"Execution mode: **{mode}**. The box was drawn by lot and sealed; the"
        " product did not know it. An educational and experimental tool, not a"
        " certified laboratory instrument.",
        "",
        f"- Port: {sc['port']}; candidates: {', '.join(sc['candidates'])}",
        f"- Strategy: {data['strategy']}; readings: {data['readings']} of"
        f" {sc['budget']}",
        f"- {registrations}; F148's: `{DIGEST[:16]}`; calibration file"
        f" `{data['calibration'][:16]}`",
        "",
        f"## Outcome: {data['outcome']}",
        "",
    ]
    if data.get("decided"):
        lines.append(f"Decided for {data['decided']}.")
    if data.get("tie_group"):
        lines.append(f"Tie group: {', '.join(data['tie_group'])}.")
    if data.get("label"):
        lines.append(data["label"])
    lines += ["", "## Frozen candidates and the withheld evaluation", ""]
    for f in data["frozen"]:
        lines.append(
            f"- {f['candidate']} ({f['label']}): chi^2 {f['chi2']:.6g} with"
            f" {f['dof']} dof; withheld: {f.get('withheld_category', 'n/a')}"
        )
    lines += [
        "",
        f"Withheld settings probed by any accepted call: {data['withheld_probed']}"
        " (it must be 0).",
        "",
    ]
    return "\n".join(lines)


def _plain(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    raise TypeError(type(value).__name__)


# -- B.7 (4) and B.8: the reveal and the comparison ------------------------------------

CORRECT = "correct"
WRONG = "wrong"
NEITHER = "neither correct nor wrong"
NO_TYPE = "no type named"
# The member of each type at its scenario's port (B.8).
MEMBER_OF = {("blind-transfer", SERIES_RLC): "F2", ("blind-amplitude", LED_PAIR): "F6"}


def judge(scenario: str, kind: str, outcome: str, decided: str | None) -> str:
    """B.8 for one scenario: correct, wrong, or neither, against the truth's
    membership at the scenario's port."""
    expected = MEMBER_OF.get((scenario, kind))
    if expected is not None:  # the truth is a member at this port
        if outcome == rule.DECIDED:
            return CORRECT if decided == expected else WRONG
        return WRONG if outcome == rule.NOT_DISTINGUISHABLE else NEITHER
    if outcome == rule.OUTSIDE:
        return CORRECT
    if outcome in (rule.DECIDED, rule.NOT_DISTINGUISHABLE):
        return WRONG
    return NEITHER


def named_type(outcomes: Mapping[str, tuple[str, str | None]]) -> str | None:
    """The type the run names (B.8): the series RLC iff blind-transfer is
    decided for F2 and blind-amplitude not for F6; the LED pair iff
    blind-amplitude is decided for F6 and blind-transfer not for F2."""
    t_outcome, t_decided = outcomes["blind-transfer"]
    a_outcome, a_decided = outcomes["blind-amplitude"]
    rlc = t_outcome == rule.DECIDED and t_decided == "F2"
    pair = a_outcome == rule.DECIDED and a_decided == "F6"
    if rlc and not pair:
        return SERIES_RLC
    if pair and not rlc:
        return LED_PAIR
    return None


def compare(
    kind: str, outcomes: Mapping[str, tuple[str, str | None]]
) -> dict[str, Any]:
    """B.8: each scenario judged, the type named, and the blind result."""
    named = named_type(outcomes)
    result = NO_TYPE if named is None else CORRECT if named == kind else WRONG
    return {
        "scenarios": {
            name: {
                "outcome": outcome,
                "decided": decided,
                "judged": judge(name, kind, outcome, decided),
            }
            for name, (outcome, decided) in outcomes.items()
        },
        "type_named": named,
        "blind_result": result,
    }


def _finals_recorded(session_dir: Path, session: dict[str, Any]) -> list[str]:
    """What is missing before the reveal: every scenario completed, its
    ledger present, a final evaluation of each frozen candidate in it."""
    missing = []
    if session.get("status") != "completed":
        missing.append("a completed session")
    names = [s["scenario"] for s in session.get("scenarios", [])]
    for sc in scenarios():
        if sc.name not in names:
            missing.append(f"the scenario {sc.name}")
    for s in session.get("scenarios", []):
        path = session_dir / s["evidence"]
        if not path.is_file():
            missing.append(f"the ledger {s['evidence']}")
            continue
        finals = {f.candidate for f in load(path).finals}
        for f in s["frozen"]:
            if f["candidate"] not in finals:
                missing.append(
                    f"the final evaluation of {f['candidate']} in {s['scenario']}"
                )
    return missing


def reveal(session_dir: Path, note_path: Path) -> dict[str, Any]:
    """Check that both final evaluations are recorded and that the note is
    the posted one, then write ``reveal.json``: the note, the comparison of
    B.8, and for a series RLC the frozen F2's f0 and Q beside the nominal
    values (reported, not scored)."""
    session = json.loads((session_dir / SESSION_FILE).read_text(encoding="utf-8"))
    missing = _finals_recorded(session_dir, session)
    if missing:
        raise ValueError("no reveal before " + "; ".join(missing))
    data = note_path.expanduser().read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    if sha != session["note_sha256"]:
        raise ValueError("the note's SHA-256 is not the hash posted for this session")
    note, chosen = read_note(data)
    outcomes = {
        s["scenario"]: (s["outcome"], s["decided"]) for s in session["scenarios"]
    }
    found: dict[str, Any] = {
        "issue": ISSUE,
        "registration_644": BLIND_644_DIGEST,
        "note_sha256": sha,
        "note": note,
        "truth": chosen.record(),
        "comparison": compare(chosen.kind, outcomes),
        "revealed": utc_now(),
    }
    if chosen.kind == SERIES_RLC:
        found["f2_against_nominal"] = _f2_against_nominal(session, chosen)
    path = session_dir / REVEAL_FILE
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(found, indent=1, default=_plain) + "\n")
    return found


def _f2_against_nominal(session: dict[str, Any], chosen: Configuration) -> dict:
    """Each frozen F2 of blind-transfer: f0 and Q with their 95 % intervals
    from the fitted coordinates (logarithms), beside the nominal f0 and
    Q_nom (the coil's resistance and the probe's capacitance are not in
    them); descriptive only."""
    transfer_run = next(
        s for s in session["scenarios"] if s["scenario"] == "blind-transfer"
    )
    found: dict[str, Any] = {"nominal": {"f0_hz": chosen.f0_hz, "q": chosen.q_nominal}}
    frozen = []
    for f in transfer_run["frozen"]:
        if f["candidate"] != "F2":
            continue
        entry = {"label": f["label"]}
        for name, p in f["parameters"].items():
            u, se = p["fitted"], p["se_fitted"]
            entry[name] = {
                "value": p["value"],
                "interval_95": [math.exp(u - 1.96 * se), math.exp(u + 1.96 * se)],
            }
        frozen.append(entry)
    found["frozen_f2"] = frozen
    return found
