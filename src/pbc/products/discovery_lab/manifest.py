"""The manifests of the registered results of parts 2a and 2b (F148).

ADR 022 decision 8 as amended on 2026-12-06 (Issue #642, the owner's
decision 1a) admits ``products/discovery-lab/results/registered-2a/`` (the
recorded track, registration 12 and its addendum) and ``registered-2b/``
(the transfer exercise, registration 13), each with its own
``manifest.yaml`` of the form of part 1's ``results/registered/``: the
registration digest, the code identity, the provenance, and the SHA-256 of
every file beside it. The commands of the parts write their files there by
default and bring the manifest up to date after every file they write, so
the committed-artifact check (``tests/support/lesson_checks.py``) admits
exactly what was computed. Part 1's ``results/registered/`` and its
manifest are never touched.

Only the JSON files directly in the location are named: the reports and
figures are regenerated from them (``recorded-report``,
``thermal-report``) into the reader's ``results/``, and the ledgers of the
recorded track lie in a subdirectory that Git ignores.
"""

from __future__ import annotations

import datetime
import hashlib
import platform
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml

from pbc.products.discovery_lab.registration import DIGEST

NAME = "manifest.yaml"
LOCATIONS = ("registered-2a", "registered-2b")
EXPERIMENTS = {
    "registered-2a": (
        "F148 part 2a: the recorded track on R1, R2, and R3's two runs"
        " (registration 12 and its addendum): the calibrations of the"
        " recorded designs under SS and under MS5, and the track under each"
        " method, one look per record. SS unscaled is the outcome of record."
    ),
    "registered-2b": (
        "F148 part 2b: the transfer exercise on the thermal bench"
        " (registration 13, SS only): the thermal calibration and TH-a and"
        " TH-b over the noise seeds 1 to 40."
    ),
}
HEADER = (
    "# The registered results of a part of the System Discovery Lab (F148,\n"
    "# Issue #642), committed as computed (ADR 022 decision 8 as amended on\n"
    "# 2026-12-06). Written by the part's commands\n"
    "# (pbc.products.discovery_lab.manifest); positive and negative results\n"
    "# alike, nothing recomputed or edited.\n"
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


REPOSITORY = Path(__file__).parents[4]


def git_commit(root: Path = REPOSITORY) -> str | None:
    from pbc.products.discovery_lab.followup_runs import git_commit as commit

    return commit(root)


def update(
    location: Path,
    command: str,
    seconds: float,
    produced: Mapping[str, str] | None = None,
    root: Path | None = None,
) -> dict[str, Any]:
    """Bring ``location``'s manifest up to date after ``command`` wrote
    its files: the registration digest, the code identity of this run, a
    provenance step (the command, when it finished, its run time, the
    platform), and the SHA-256 and size of every JSON file directly in the
    location (``produced`` describes the files by name). Earlier steps are
    kept; nothing else is changed."""
    from pbc.products.discovery_lab.session import _code_identity

    if location.name not in LOCATIONS:
        raise ValueError(
            f"{location} is not a registered location of parts 2a and 2b"
            f" ({', '.join(LOCATIONS)})"
        )
    path = location / NAME
    data: dict[str, Any] = (
        yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else {}
    ) or {}
    code = {
        "package_digest": _code_identity(),
        "commit": git_commit(root or REPOSITORY),
    }
    steps = list(data.get("provenance") or [])
    steps.append(
        {
            "command": f"uv run python -m pbc.products.discovery_lab {command}",
            "finished": datetime.datetime.now(datetime.UTC).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            ),
            "seconds": round(float(seconds), 1),
            "code": code,
            "platform": {
                "python": platform.python_version(),
                "machine": platform.machine(),
                "system": platform.platform(),
            },
        }
    )
    described = dict(data.get("files") or {})
    files: dict[str, Any] = {}
    for p in sorted(location.glob("*.json")):
        before = described.get(p.name) or {}
        content = (produced or {}).get(p.name) or before.get("content")
        entry: dict[str, Any] = {"sha256": _sha256(p), "bytes": p.stat().st_size}
        if content:
            entry["content"] = content
        files[p.name] = entry
    data = {
        "experiment": EXPERIMENTS[location.name],
        "registration": DIGEST,
        **{k: v for k, v in data.items() if k not in ("experiment", "registration")},
        "code": code,
        "provenance": steps,
        "files": files,
    }
    location.mkdir(parents=True, exist_ok=True)
    path.write_text(
        HEADER + "\n" + yaml.safe_dump(data, sort_keys=False, width=79),
        encoding="utf-8",
    )
    return data
