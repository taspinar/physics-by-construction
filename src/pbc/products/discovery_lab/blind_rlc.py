"""The second live blind run of the System Discovery Lab (Issue #699):
series RLC boxes only.

The registration is ``products/discovery-lab/registration-699.md``, a byte
copy of the text between the markers of the plan of Issue #699, with the
digest ``registration.BLIND_699_DIGEST``. A second, separate experiment,
conceived after the outcome of the first (Issue #644) was known. It uses
the registration of Issue #644 by reference (the box, the wiring, the
envelope, the scenarios, the split, the freeze, the comparison of B.8) and
changes none of it; this module adds only what C.2 to C.5 register:

- the lot over RLC-1 to RLC-6 and its note (C.2, ``draw`` and
  ``read_note``; the note is written by ``blind.write_note``);
- the session under this registration (C.3, ``run``, ``blind.run`` with
  ``UNDER``);
- the judgement fixed before the lot (C.5, ``agreement`` and ``judge``);
- the reveal (C.3, ``reveal``).

No module here imports a device driver; the device is the caller's.
"""

import hashlib
import json
import os
import re
import secrets
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from pbc.instruments import Driver, utc_now
from pbc.products.discovery_lab import blind, rule
from pbc.products.discovery_lab.blind import (
    MIN_SALT_BITS,
    NOTE_SCHEMA,
    REVEAL_FILE,
    SALT_BYTES,
    SERIES_RLC,
    SESSION_FILE,
    Configuration,
)
from pbc.products.discovery_lab.registration import (
    BLIND_644_DIGEST,
    BLIND_699_DIGEST,
)

ISSUE = 699
CONFIGURATIONS = blind.RLC_CONFIGURATIONS  # C.2: RLC-1 to RLC-6, 1/6 each
ASSUMPTIONS = (
    "The box is one of the series RLC configurations RLC-1 to RLC-6 of the"
    " registration of Issue #644, drawn by lot under the registration of"
    " Issue #699 and sealed; the product does not know which.",
    "The channels and their noise are the device's; each reading's SEs are"
    " its capture's.",
)
UNDER = blind.Under(
    ISSUE, ((ISSUE, BLIND_699_DIGEST), (blind.ISSUE, BLIND_644_DIGEST)), ASSUMPTIONS
)

# C.5 (a): the windows of f0*/f0_nom and Q*/Q_nom, both ends included.
F0_WINDOW = (0.80, 1.20)
Q_WINDOW = (0.25, 1.10)

# C.5 (b): the result of this run.
AGREES = "agrees"
VALUES_DIFFER = "values not in agreement"
WRONG = "wrong"
NO_DECISION = "no decision"
RESULTS = (AGREES, VALUES_DIFFER, WRONG, NO_DECISION)
TRANSFER = "blind-transfer"
AMPLITUDE = "blind-amplitude"


def configuration(key: str) -> Configuration:
    for c in CONFIGURATIONS:
        if c.key == key:
            return c
    raise KeyError(f"no configuration {key!r} in the lot of Issue #699")


# -- C.2: the lot and the note ---------------------------------------------------------


def draw(
    randbelow: Callable[[int], int] = secrets.randbelow,
    token: Callable[[int], bytes] = secrets.token_bytes,
    now: Callable[[], str] = utc_now,
) -> bytes:
    """The note's bytes: one lot over RLC-1 to RLC-6 (1/6 each), a salt of
    256 random bits, this registration's digest; canonical JSON with a
    final newline, as the note of Issue #644."""
    k = randbelow(len(CONFIGURATIONS))
    chosen = CONFIGURATIONS[k]
    note = {
        "schema": NOTE_SCHEMA,
        "issue": ISSUE,
        "registration": BLIND_699_DIGEST,
        "type": chosen.kind,
        "configuration": chosen.key,
        "values": dict(chosen.values),
        "description": chosen.description,
        "lots": {"configuration": k},
        "salt": token(SALT_BYTES).hex(),
        "drawn_utc": now(),
    }
    return (json.dumps(note, sort_keys=True, indent=1) + "\n").encode("utf-8")


def read_note(data: bytes) -> tuple[dict[str, Any], Configuration]:
    """The note and its configuration, checked against this registration:
    the schema, the Issue, the digest, a salt of at least 128 bits, a
    configuration of the lot (RLC-1 to RLC-6), its type and values as
    registered, and the lot that drew it."""
    note = json.loads(data.decode("utf-8"))
    problems = []
    if note.get("schema") != NOTE_SCHEMA:
        problems.append("the schema")
    if note.get("issue") != ISSUE:
        problems.append("the Issue")
    if note.get("registration") != BLIND_699_DIGEST:
        problems.append("the registration's digest")
    salt = str(note.get("salt", ""))
    if not re.fullmatch(r"[0-9a-f]+", salt) or 4 * len(salt) < MIN_SALT_BITS:
        problems.append("a salt of at least 128 bits")
    try:
        chosen: Configuration | None = configuration(str(note.get("configuration")))
    except KeyError:
        problems.append("a configuration of the lot")
        chosen = None
    if chosen is not None and (
        note.get("type") != chosen.kind
        or note.get("values") != dict(chosen.values)
        or note.get("lots") != {"configuration": CONFIGURATIONS.index(chosen)}
    ):
        problems.append("the configuration's type, values, and lot as registered")
    if problems:
        raise ValueError("the note does not hold " + ", ".join(problems))
    assert chosen is not None
    return note, chosen


# -- C.3: the session ------------------------------------------------------------------


def run(
    driver: Driver,
    out: Path,
    note_sha256: str,
    confirmed: bool,
    calibration: Path,
) -> dict[str, Any]:
    """The session of Issue #644's B.7 on the box behind ``driver``, under
    this registration: ``session.json`` and each export record its digest
    and that of Issue #644."""
    return blind.run(driver, out, note_sha256, confirmed, calibration, under=UNDER)


# -- C.5: the judgement ----------------------------------------------------------------


def _within(ratio: float, window: tuple[float, float]) -> bool:
    return window[0] <= ratio <= window[1]


def agreement(f0_hz: float, q: float, chosen: Configuration) -> dict[str, Any]:
    """C.5 (a): the ratios of the fitted f0 and Q to the configuration's
    nominal values, and whether each lies in its window."""
    assert chosen.f0_hz is not None and chosen.q_nominal is not None
    f0_ratio = f0_hz / chosen.f0_hz
    q_ratio = q / chosen.q_nominal
    return {
        "f0_ratio": f0_ratio,
        "q_ratio": q_ratio,
        "f0_agrees": _within(f0_ratio, F0_WINDOW),
        "q_agrees": _within(q_ratio, Q_WINDOW),
    }


def consistent(f0_hz: float, q: float) -> list[str]:
    """C.5 (d): the configurations whose windows both contain f0 and Q."""
    found = []
    for c in CONFIGURATIONS:
        a = agreement(f0_hz, q, c)
        if a["f0_agrees"] and a["q_agrees"]:
            found.append(c.key)
    return found


def _transfer(session: Mapping[str, Any]) -> Mapping[str, Any]:
    return next(s for s in session["scenarios"] if s["scenario"] == TRANSFER)


def judge(session: Mapping[str, Any], chosen: Configuration) -> dict[str, Any]:
    """C.5 (b) and (c): the result of this run from blind-transfer, with
    F2*'s agreement when it is decided for F2; blind-amplitude judged by
    B.8 (b) of Issue #644, reported beside it."""
    t = _transfer(session)
    outcome, decided = t["outcome"], t["decided"]
    found: dict[str, Any] = {"transfer": {"outcome": outcome, "decided": decided}}
    if outcome == rule.DECIDED and decided == "F2":
        star = [f for f in t["frozen"] if f["candidate"] == "F2"]
        if len(star) != 1:
            raise ValueError("a decision for F2 needs exactly one frozen F2")
        p = star[0]["parameters"]
        f0, q = p["f0"]["value"], p["Q"]["value"]
        a = agreement(f0, q, chosen)
        result = AGREES if a["f0_agrees"] and a["q_agrees"] else VALUES_DIFFER
        found["f2_star"] = {
            "f0_hz": f0,
            "q": q,
            "nominal": {"f0_hz": chosen.f0_hz, "q": chosen.q_nominal},
            **a,
            "withheld_category": star[0]["withheld_category"],
            "consistent_configurations": consistent(f0, q),
        }
    elif outcome in (rule.DECIDED, rule.NOT_DISTINGUISHABLE):
        result = WRONG
    else:
        result = NO_DECISION
    found["result"] = result
    a_run = next(s for s in session["scenarios"] if s["scenario"] == AMPLITUDE)
    found["amplitude"] = {
        "outcome": a_run["outcome"],
        "decided": a_run["decided"],
        "judged": blind.judge(
            AMPLITUDE, SERIES_RLC, a_run["outcome"], a_run["decided"]
        ),
    }
    return found


# -- C.3: the reveal -------------------------------------------------------------------


def withheld(session: Mapping[str, Any]) -> dict[str, Any]:
    """C.5 (d): each scenario's frozen candidates with their withheld
    evaluation, F2*'s included; reported, not judged."""
    return {
        s["scenario"]: {
            "withheld_category": s["withheld_category"],
            "frozen": [
                {
                    "candidate": f["candidate"],
                    "label": f["label"],
                    "withheld_category": f["withheld_category"],
                }
                for f in s["frozen"]
            ],
        }
        for s in session["scenarios"]
    }


def reveal(session_dir: Path, note_path: Path) -> dict[str, Any]:
    """Check that the session ran under this registration, that both final
    evaluations are recorded, and that the note is the posted one; then
    write ``reveal.json``: the note, the result of C.5, B.8 of Issue #644 as
    a whole, each frozen candidate's withheld evaluation (C.5 (d)), and every
    frozen F2 against the nominal values."""
    session = json.loads((session_dir / SESSION_FILE).read_text(encoding="utf-8"))
    if (
        session.get("issue") != ISSUE
        or session.get(f"registration_{ISSUE}") != BLIND_699_DIGEST
    ):
        raise ValueError("the session was not run under the registration of #699")
    missing = blind._finals_recorded(session_dir, session)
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
        **UNDER.digests(),
        "note_sha256": sha,
        "note": note,
        "truth": chosen.record(),
        "judgement": judge(session, chosen),
        "comparison_644": blind.compare(chosen.kind, outcomes),
        "withheld": withheld(session),
        "f2_against_nominal": blind._f2_against_nominal(session, chosen),
        "revealed": utc_now(),
    }
    path = session_dir / REVEAL_FILE
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(found, indent=1, default=blind._plain) + "\n")
    return found
