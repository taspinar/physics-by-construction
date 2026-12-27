"""The orchestration of the follow-up's registered computations (Issue #647,
the follow-up's registration F.10).

It is one command line that runs one named part at a time in the registered
order and writes the follow-up's results files, with their own manifest,
under ``products/discovery-lab/results/followup-647/``.

    python -m pbc.products.discovery_lab followup PART [--results DIR]
    python -m pbc.products.discovery_lab followup environment --out DIR \\
        --runner RUNNER --attempt N
    python -m pbc.products.discovery_lab followup divergence --archive DIR \\
        --readings x86 --out DIR --runner linux-x86-64 --attempt N
    python -m pbc.products.discovery_lab followup limits [--results DIR]
    python -m pbc.products.discovery_lab followup record-doi --doi DOI \\
        [--results DIR]
    python -m pbc.products.discovery_lab followup compress [--results DIR]

The parts, in the order of F.10 (``PARTS``): (3) ``calibration``, MS5's
calibration (F.3); (4) ``identity``, SS recomputed on seeds 1 to 40 and
compared with part 1's files (F.9 i); (5) ``same-data-exploratory`` and
``same-data-confirmatory`` (F.7); (6) ``runs-ss-confirmatory``,
``runs-ms5-exploratory``, ``runs-ms5-confirmatory`` (F.5); (7)
``primary`` (F.6); (8) ``secondary`` (F.8); (9) ``environment`` and
``divergence`` on the recording platform, then ``environments`` and
``divergences``, which compare them with the runners' files (F.9 ii and
iii). A runner job calls ``environment`` or ``divergence`` with ``--out``:
the part then writes to that directory only and records nothing in the
manifest.

What it holds to (the owner's scope of step 5a, 2026-12-03):

- One part at a time; a part runs only when every earlier part is recorded
  in the manifest (completed, failed, or stopped), and never twice: a part
  already recorded is refused, and no results file is overwritten. There is
  no option to repeat a part or to change its seeds; the registered
  configuration is the only one the command line knows.
- A failure is recorded as the part's result, and the next parts run, with
  the two exceptions of F.10: (A) a failed identity check stops every later
  part; (B) an unusable or failed MS5 calibration stops the parts that
  depend on it, each recorded as stopped.
- Part 1's eight files are checked against their registered SHA-256 before
  and after every part, and their digests recorded (criterion 2); a part
  refuses to start when one differs.
- The per-fit and per-reading row files (``ARCHIVED_KINDS``, a fixed list
  by kind) go to ``<results>/archive/``, never committed, and are named in
  the manifest with their SHA-256, size, part, and ``archived``; the owner
  publishes them with a DOI, which ``record-doi`` records after checking
  every archived file. Before that the manifest is not committable (the
  committed-artifact check of ADR 022 decision 8 asks for the DOI).
- After every part, and by ``limits``, the size of every file meant for
  commit and their total with every other registered result are checked
  against ADR 022 decision 8 (2 MiB per file, 8 MiB in all); a part above a
  limit stops the orchestration for the owner, and nothing is moved,
  split, or dropped to fit.
- The session files (``COMPRESSED_KINDS``, a fixed list by kind) are
  committed gzip-compressed as ``<name>.gz``, byte-reproducible, holding
  exactly the bytes the writer produced (the owner's decision of
  2026-12-04); their manifest entries hold the SHA-256 and size of the
  committed file and of the content. ``compress`` converts such a file
  written plain before that decision, and the stop of the limits rule is
  lifted only when every file that was above a limit is converted and the
  committed files are within both limits again (``limits_stop``).
- It calls the existing code and decides nothing ``rule``, ``controls``,
  ``compare``, or ``followup`` decide. Wall-clock times are reported, never
  an input of a decision.

The interpretations this module makes where the registration's words leave
a detail open are listed in the plan's notes of step 5a.
"""

import contextlib
import gzip
import hashlib
import io
import json
import math
import os
import platform
import re
import runpy
import shutil
import sys
import time
import traceback
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import numpy as np
import yaml

from pbc.products.discovery_lab import calibrate, compare, controls, followup, rule
from pbc.products.discovery_lab.family import member
from pbc.products.discovery_lab.identify import (
    Reading,
    fit,
    minimum_misfit_multi_start,
    multi_start,
)
from pbc.products.discovery_lab.registration import (
    ADDENDUM_5_DIGEST,
    ADDENDUM_8_2_DIGEST,
    ADDENDUM_14_DIGEST,
    CI_SEEDS,
    CONTROL_SEEDS,
    COVERAGE_SEEDS,
    DIGEST,
    FOLLOWUP_647_DIGEST,
    FOLLOWUP_647_FILE,
    FOLLOWUP_COVERAGE_SEEDS,
    FOLLOWUP_SEEDS,
    MS5,
    SS,
    STRATEGIES,
    Private,
    Run,
    Setting,
    comparison_runs,
)
from pbc.products.discovery_lab.select import s1_unmeasured
from pbc.products.discovery_lab.session import SessionResult, _code_identity
from pbc.products.discovery_lab.session import run_session as _run_session

ROOT = Path(__file__).parents[4]
PRODUCT = Path("products/discovery-lab")
RESULTS = PRODUCT / "results" / "followup-647"
REGISTERED = PRODUCT / "results" / "registered"
MANIFEST = "manifest.yaml"
WORK = ".work"

# The per-fit and per-reading row files of F.7 and F.9 (ii), archived
# outside the repository with a DOI (the owner's option 2 of 2026-12-03):
# written to ``<results>/archive/``, which Git ignores, and named in the
# manifest with their SHA-256, size, part, and ``archived`` (null until
# ``followup record-doi`` records the DOI). Which files are archived is a
# fixed list by kind, never a choice by a computed size or a result.
ARCHIVE_DIRECTORY = "archive"
ARCHIVED_KINDS = (
    # the fit records of full sessions (the runs parts)
    re.compile(r"fits-[a-z0-9-]+\.jsonl\.gz"),
    # the refits on the same measured data (F.7)
    re.compile(r"same-data-[a-z]+-fits\.jsonl\.gz"),
    # the sessions with every fit of F.9 (ii): the recording platform's and
    # the runners' kept beside the comparison
    re.compile(r"[a-z0-9-]+-environment\.jsonl\.gz"),
)
# The files committed gzip-compressed (the owner's decision of 2026-12-04,
# after step 5b stopped at the limits): a fixed list by kind, never by a
# computed size or a result. The session files of the identity part and of
# the three runs parts (``controls-<tag>.json``, ``comparison-<tag>.json``)
# pass 2 MiB uncompressed (the identity part's 2,784,226 and 2,142,533
# bytes). No other kind does on the scaled estimate of the plan's
# "Discoveries during the work" (the largest, ``same-data-<label>.json``,
# about 0.4 MB), so every other file stays plain JSON. A compressed file is
# committed as ``<name>.gz`` and holds exactly the bytes the writer produced.
COMPRESSED_KINDS = (
    re.compile(r"controls-[a-z0-9-]+\.json"),
    re.compile(r"comparison-[a-z0-9-]+\.json"),
)
COMPRESSED_SUFFIX = ".gz"
GZIP_LEVEL = 9
# ADR 022 decision 8 as amended on 2026-12-03 (Issue #662) and on 2026-12-06
# (Issue #642, the parts' registered-2a/ and registered-2b/): every committed
# file of a results location at most 2 MiB, and at most 8 MiB in all,
# summed over every product and location (the committed-artifact check,
# tests/support/lesson_checks.py, holds the same numbers).
FILE_LIMIT = 2 * 1024 * 1024
TOTAL_LIMIT = 8 * 1024 * 1024
RESULTS_LOCATION = re.compile(r"registered(?:-2[ab])?|followup-[1-9][0-9]*")
DOI = re.compile(r"https://doi\.org/10\.[0-9]{4,9}/\S+")
# The two commands beside the parts: the limits report, and the DOI.
LIMITS = "limits"
RECORD_DOI = "record-doi"
COMPRESS = "compress"

# Part 1's eight files with their SHA-256 when the follow-up's registration
# was frozen (the plan of Issue #647, "Checked before writing"; F.11 and
# criterion 2).
PART_1 = {
    "products/discovery-lab/registration.md": DIGEST,
    "products/discovery-lab/registration-addendum-14.md": ADDENDUM_14_DIGEST,
    "products/discovery-lab/registration-addendum-5.md": ADDENDUM_5_DIGEST,
    "products/discovery-lab/registration-addendum-8-2.md": ADDENDUM_8_2_DIGEST,
    "products/discovery-lab/results/registered/calibration.json": (
        "15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799"
    ),
    "products/discovery-lab/results/registered/controls.json": (
        "20722a172929e1a2d7a0466d54de8a75a3fb0b5f46f340465cdd1ddfe5ebdb12"
    ),
    "products/discovery-lab/results/registered/comparison.json": (
        "1d30c6115047fc00ff8de78c12c74df89aca43c2ce62d9d6616c1c6bfc6cd04f"
    ),
    "products/discovery-lab/results/registered/manifest.yaml": (
        "8fd88cc27036f4cc1f042e159c90256f2efbba978f32ea9a172dcb3f4c622eb3"
    ),
}

# F.9 (iii): the archive's script and the two diagnostic files that name the
# 38 sessions, with their SHA-256 as registered, under the archive's
# analysis/platform/archive/.
ARCHIVE = {
    "compare_diag.py": (
        "48cf539041fcdd47c3d2733f58dfa58894c9413b47b618927cd7803818f343f5"
    ),
    "mac/diag.jsonl.gz": (
        "22d776785b96322a9d94c9478393d1c05b2427d75cf4f31067bb50a9e9bbaab0"
    ),
    "linux/diag-x86-default/diag.jsonl.gz": (
        "e9703707fd183aefa768dd9384f6f108098ac9b8c1080a6738c3123907ece19b"
    ),
}
ARCHIVED_READINGS = {
    "mac": "mac/diag.jsonl.gz",
    "x86": "linux/diag-x86-default/diag.jsonl.gz",
}
ARCHIVED_SESSIONS = 38  # read from the archive before the freeze (F.9 iii)

# F.9 (ii): the processor environments of the GitHub-hosted runners.
GROUPS = ("linux-x86-64-avx512", "linux-x86-64-epyc-7763", "linux-arm64")
MAX_ATTEMPTS = 6
# The runner a job asks for, and the groups it can land in: a job cannot
# choose between the two x86-64 groups, so an attempt at either is a job
# on the x86-64 runner (F.9 ii: "a job repeated until each group is
# reached once and at most six times").
RUNNERS = {
    "linux-x86-64": ("linux-x86-64-avx512", "linux-x86-64-epyc-7763"),
    "linux-arm64": ("linux-arm64",),
}

# The fields of a session the registered CI subset compares strictly
# (tests/unit/test_discovery_lab_results.py; the owner's choice 10a), and
# the coarser fields of F.9 (ii) (10b).
STRICT_CONTROL = (
    "outcome",
    "decided",
    "tie_group",
    "label",
    "readings",
    "withheld_passed",
)
STRICT_EXTRA_CONTROL = ("class", "addendum 5 case")
STRICT_COMPARISON = ("outcome", "readings", "category", "cost", "addendum 5 case")
COARSE = ("outcome", "decided", "tie_group", "label", "readings", "withheld_category")
# F.9 (i): the fields compared with part 1's files.
IDENTITY = ("outcome", "decided", "tie_group", "label", "readings")

COMPLETED, FAILED, STOPPED = "completed", "failed", "stopped"
RULE_LIMITS = (
    "stopped for the owner: a file meant for commit, or their total with every"
    " other registered result, is above a limit of ADR 022 decision 8; nothing"
    " is moved to the archive, split, or dropped to fit"
)
RULE_A = "stopped by F.10 (A): the identity check F.9 (i) failed; no later step runs"
RULE_B = (
    "stopped by F.10 (B): the MS5 calibration failed or is unusable; every"
    " step that depends on it stops"
)


class Refused(Exception):
    """A part that may not run now: the order, a repeat, an existing file,
    a changed file of part 1, or another configuration than the
    registered one in the registered directory."""


# -- the configuration -----------------------------------------------------------------


@dataclass(frozen=True)
class Config:
    """What the parts compute. ``REGISTERED_CONFIG`` is the registration's
    and the only one the command line uses; the tests give a smaller one
    and a temporary directory, never the registered directory."""

    exploratory: tuple[int, ...] = CONTROL_SEEDS
    confirmatory: tuple[int, ...] = FOLLOWUP_SEEDS
    coverage_exploratory: tuple[int, ...] = COVERAGE_SEEDS
    coverage_confirmatory: tuple[int, ...] = FOLLOWUP_COVERAGE_SEEDS
    # Limits the runs of controls and comparison by key (tests only).
    keys: tuple[str, ...] | None = None
    # The runs whose calibrations are computed (None: part 1's runs).
    calibration_runs: tuple[Run, ...] | None = None
    ci_seeds: tuple[int, ...] = CI_SEEDS
    root: Path = ROOT

    @property
    def registered(self) -> bool:
        return replace(self, root=ROOT) == REGISTERED_CONFIG

    def record(self) -> dict[str, Any]:
        return {
            "registered": self.registered,
            "exploratory": _span(self.exploratory),
            "confirmatory": _span(self.confirmatory),
            "coverage_exploratory": _span(self.coverage_exploratory),
            "coverage_confirmatory": _span(self.coverage_confirmatory),
            "keys": None if self.keys is None else list(self.keys),
            "calibration_runs": None
            if self.calibration_runs is None
            else [r.key for r in self.calibration_runs],
            "ci_seeds": list(self.ci_seeds),
        }

    def seeds(self, label: str) -> tuple[int, ...]:
        return self.exploratory if label == "exploratory" else self.confirmatory

    def coverage(self, label: str) -> tuple[int, ...]:
        if label == "exploratory":
            return self.coverage_exploratory
        return self.coverage_confirmatory

    def wanted(self, key: str) -> bool:
        return self.keys is None or key in self.keys


REGISTERED_CONFIG = Config()


def _span(seeds: Sequence[int]) -> str:
    seeds = list(seeds)
    if seeds and seeds == list(range(seeds[0], seeds[-1] + 1)):
        return f"{seeds[0]} to {seeds[-1]}"
    return ", ".join(str(s) for s in seeds)


# -- the records -----------------------------------------------------------------------


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def part1_digests(root: Path) -> dict[str, str | None]:
    """The SHA-256 of part 1's eight files now (None: missing)."""
    return {p: sha256(root / p) if (root / p).is_file() else None for p in PART_1}


def part1_unchanged(found: Mapping[str, str | None]) -> bool:
    return dict(found) == PART_1


def platform_record() -> dict[str, Any]:
    """The platform of a computation, in the form part 1's platform
    analysis recorded it (its env.json): Python, the machine, the
    processor, NumPy and SciPy with their build configuration, the thread
    settings, the BLAS thread pools, and the processor's features."""
    import scipy

    facts: dict[str, Any] = {
        "python": sys.version,
        "machine": platform.machine(),
        "platform": platform.platform(),
        "processor": platform.processor(),
        "cpu_count": os.cpu_count(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "threads_env": {
            k: os.environ.get(k)
            for k in (
                "OMP_NUM_THREADS",
                "OPENBLAS_NUM_THREADS",
                "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS",
                "NUMEXPR_NUM_THREADS",
            )
        },
    }
    for name, module in (("numpy_config", np), ("scipy_config", scipy)):
        try:
            facts[name] = module.show_config(mode="dicts")
        except Exception:  # a record, never a decision
            facts[name] = None
    try:
        from threadpoolctl import threadpool_info

        facts["threadpools"] = threadpool_info()
    except ImportError:
        facts["threadpools"] = "threadpoolctl not installed"
    try:
        from numpy._core._multiarray_umath import __cpu_features__

        facts["cpu_features"] = sorted(k for k, v in __cpu_features__.items() if v)
    except ImportError:
        facts["cpu_features"] = []
    if os.path.exists("/proc/cpuinfo"):
        with open("/proc/cpuinfo", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("model name"):
                    facts["cpu_model"] = line.split(":", 1)[1].strip()
                    break
    return json.loads(json.dumps(facts, default=str))


def runner_group(facts: Mapping[str, Any]) -> str | None:
    """The group of F.9 (ii) a platform record belongs to: Linux arm64;
    Linux x86-64 on an AMD EPYC 7763; Linux x86-64 with AVX-512 (another
    processor); None for any other platform (the recording platform
    included)."""
    if "linux" not in str(facts.get("platform", "")).lower():
        return None
    machine = str(facts.get("machine", "")).lower()
    if machine in ("aarch64", "arm64"):
        return "linux-arm64"
    if machine in ("x86_64", "amd64"):
        if "EPYC 7763" in str(facts.get("cpu_model", "")):
            return "linux-x86-64-epyc-7763"
        if "AVX512F" in facts.get("cpu_features", []):
            return "linux-x86-64-avx512"
    return None


def git_commit(root: Path) -> str | None:
    """The commit checked out at ``root``, read from Git's files (a record
    only; None when it cannot be read). Product code starts no process."""
    try:
        git = root / ".git"
        if git.is_file():  # a worktree: "gitdir: <path>"
            git = Path(git.read_text().split(":", 1)[1].strip())
        head = (git / "HEAD").read_text().strip()
        if not head.startswith("ref: "):
            return head
        ref = head[5:]
        common = git
        if (git / "commondir").is_file():
            common = (git / (git / "commondir").read_text().strip()).resolve()
        for base in (git, common):
            if (base / ref).is_file():
                return (base / ref).read_text().strip()
        packed = common / "packed-refs"
        if packed.is_file():
            for line in packed.read_text().splitlines():
                if line.endswith(" " + ref):
                    return line.split(" ", 1)[0]
    except OSError, IndexError:
        return None
    return None


def header(
    config: Config, part: str, calibrations: Mapping[str, str], **extra: Any
) -> dict[str, Any]:
    """What every results file of the follow-up records (F.10): this
    registration's digest, the code identity, the digests of the
    calibrations the part computes with (by their files; ``{}`` for MS5's
    calibration itself, which uses none, its own digest being in the
    manifest), the platform, and the seeds (in the configuration)."""
    return {
        "followup": FOLLOWUP_647_DIGEST,
        "part": part,
        "code": _code_identity(),
        "calibration_digests": dict(calibrations),
        "platform": _platform_summary(platform_record()),
        "configuration": config.record(),
    } | extra


def _platform_summary(facts: Mapping[str, Any]) -> dict[str, Any]:
    keep = ("python", "machine", "platform", "processor", "numpy", "scipy", "cpu_model")
    return {k: facts.get(k) for k in keep if k in facts}


def _plain(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    if isinstance(value, Setting):
        return list(value.key())
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    raise TypeError(type(value).__name__)


def write_json(path: Path, data: Any) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, default=_plain) + "\n", encoding="utf-8")
    return path


def write_jsonl_gz(
    path: Path, rows: Iterable[Mapping[str, Any]], record: Mapping[str, Any]
) -> Path:
    """Rows as gzip JSON lines, byte-reproducible (no file name or time in
    the gzip header). The first line is ``{"header": record}``, the file's
    record of F.10 (``header``)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with (
        open(path, "wb") as raw,
        gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as packed,
    ):
        packed.write((json.dumps({"header": record}, default=_plain) + "\n").encode())
        for row in rows:
            packed.write((json.dumps(row, default=_plain) + "\n").encode())
    return path


def read_jsonl_gz(path: Path) -> list[dict[str, Any]]:
    """The rows of a file of ``write_jsonl_gz``, without its header line."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        rows = [json.loads(line) for line in handle if line.strip()]
    return rows[1:] if rows and set(rows[0]) == {"header"} else rows


def read_jsonl_header(path: Path) -> dict[str, Any] | None:
    """The header line of a file of ``write_jsonl_gz`` (None: none)."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        first = json.loads(handle.readline() or "{}")
    return first["header"] if set(first) == {"header"} else None


def archived_kind(name: str) -> bool:
    """Whether a results file is of an archived kind (``ARCHIVED_KINDS``)."""
    return any(kind.fullmatch(name) for kind in ARCHIVED_KINDS)


def compressed_kind(name: str) -> bool:
    """Whether a results file is of a kind committed gzip-compressed
    (``COMPRESSED_KINDS``; ``name`` is the name the writer gives it)."""
    return any(kind.fullmatch(name) for kind in COMPRESSED_KINDS)


def committed_name(name: str) -> str:
    """The name under which a results file lies: ``<name>.gz`` for a
    compressed kind, ``name`` otherwise."""
    return name + COMPRESSED_SUFFIX if compressed_kind(name) else name


def located(results: Path, name: str) -> Path:
    """Where a results file of the follow-up lies: in the archive directory
    for an archived kind, beside the manifest otherwise, as ``<name>.gz``
    for a compressed kind."""
    if archived_kind(name):
        return results / ARCHIVE_DIRECTORY / name
    return results / committed_name(name)


def compress(content: bytes) -> bytes:
    """``content`` gzip-compressed, byte-reproducible: no file name, the
    modification time 0, and the fixed level ``GZIP_LEVEL``, so the same
    content gives the same file (with the same zlib)."""
    packed = io.BytesIO()
    with gzip.GzipFile(
        filename="", mode="wb", fileobj=packed, mtime=0, compresslevel=GZIP_LEVEL
    ) as handle:
        handle.write(content)
    return packed.getvalue()


def write_compressed(target: Path, content: bytes) -> dict[str, Any]:
    """Write ``content`` compressed to ``target`` (never over a file),
    check that it decompresses to exactly ``content``, and return the
    manifest fields of the committed file and of its content."""
    if target.exists():
        raise Refused(f"{target} exists already; no results file is overwritten")
    packed = compress(content)
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "xb") as handle:
        handle.write(packed)
    if gzip.decompress(target.read_bytes()) != content:
        target.unlink()
        raise Refused(f"{target} does not decompress to the content written")
    return {
        "sha256": sha256(target),
        "bytes": target.stat().st_size,
        "content_sha256": hashlib.sha256(content).hexdigest(),
        "content_bytes": len(content),
    }


def read_json(path: Path) -> Any:
    """A JSON results file, decompressed when it is committed compressed."""
    if path.name.endswith(COMPRESSED_SUFFIX):
        return json.loads(gzip.decompress(path.read_bytes()).decode("utf-8"))
    return json.loads(path.read_text(encoding="utf-8"))


# -- the parts -------------------------------------------------------------------------


@dataclass
class Context:
    """What a part computes with: the configuration, the results
    directory, the part's working directory (its files are moved to the
    results directory when it ends), and the files of the earlier parts."""

    config: Config
    results: Path
    work: Path
    log: Callable[[str], None] = print
    archive: Path | None = None
    readings: str = "mac"
    runners: Path | None = None
    ms5_usable: bool = True
    notes: list[str] = field(default_factory=list)
    # The parts recorded in the manifest when this part started.
    done: Mapping[str, Mapping[str, Any]] = field(default_factory=dict)
    # A runner job's runner kind and attempt number (F.9 ii); None on the
    # recording platform.
    job: Mapping[str, Any] | None = None
    # The digests of the calibrations the part's files record (the manifest
    # records them per part).
    calibrations: dict[str, str] = field(default_factory=dict)

    def header(self, part: str, ms5: bool = False, **extra: Any) -> dict[str, Any]:
        """``header`` with the calibrations the part computes with: part
        1's, and with ``ms5`` MS5's when it is usable (F.10 B)."""
        used = {PART1_CALIBRATION: self.part1_digest(calibrate.FILE)}
        if ms5 and self.ms5_usable:
            used[MS5_CALIBRATION] = self.ms5_calibration()[1]
        self.calibrations |= used
        return header(self.config, part, used, **extra)

    def source(self, part: str) -> str | None:
        """Why the files of an earlier part may not be read (None: they
        may): the part is not recorded as completed."""
        entry = self.done.get(part)
        if entry is None:
            return f"{part} is not recorded"
        if entry.get("status") != COMPLETED:
            why = entry.get("error") or entry.get("reason") or ""
            return f"{part} is recorded {entry.get('status')}" + (
                f" ({why.splitlines()[0]})" if why else ""
            )
        return None

    def earlier(self, name: str) -> Path:
        path = located(self.results, name)
        if not path.is_file():
            raise FileNotFoundError(f"{path}: an earlier part did not write it")
        return path

    def load(self, name: str) -> dict[str, Any]:
        """An earlier part's JSON file by the name its writer gives it,
        read compressed for a compressed kind."""
        return read_json(self.earlier(name))

    def part1(self, name: str) -> dict[str, Any]:
        path = self.config.root / REGISTERED / name
        return json.loads(path.read_text(encoding="utf-8"))

    def part1_digest(self, name: str) -> str:
        return calibrate.digest(self.config.root / REGISTERED / name)

    def ms5_calibration(self) -> tuple[dict[str, Any], str]:
        path = self.earlier(MS5_CALIBRATION)
        return json.loads(path.read_text(encoding="utf-8")), calibrate.digest(path)


@dataclass(frozen=True)
class Part:
    name: str
    step: int  # of F.10
    compute: Callable[[Context], dict[str, Any]]
    # Stops entirely under F.10 (B).
    needs_ms5_calibration: bool = False
    # Keeps its working files across an interruption (the sessions are
    # deterministic: a resumed part computes what an uninterrupted one
    # would).
    resumable: bool = False
    # May be run by a runner job with --out.
    runner: bool = False


MS5_CALIBRATION = "calibration-ms5.json"
PART1_CALIBRATION = str(REGISTERED / "calibration.json")


def compute_calibration(ctx: Context) -> dict[str, Any]:
    """Step (3), F.3: F148 registration 4.2 with every fit by MS5, in its
    own file. Unusable (F.10 B) when it ends without its file or a T it
    yields is not finite."""
    path = ctx.work / MS5_CALIBRATION
    runs = ctx.config.calibration_runs
    data = calibrate.run(path, runs, log=ctx.log, method=MS5)
    data |= header(ctx.config, "calibration", {})
    calibrate.write(path, data)
    thresholds = [e["threshold"] for e in data["calibrations"]]
    planned = calibrate.plan(calibrate.part1_runs() if runs is None else runs)
    usable = len(data["calibrations"]) == len(planned) and all(
        math.isfinite(float(t)) for t in thresholds
    )
    return {
        "status": COMPLETED if usable else FAILED,
        "ms5_usable": usable,
        "summary": {
            "calibrations": len(data["calibrations"]),
            "planned": len(planned),
            "every_T_finite": all(math.isfinite(float(t)) for t in thresholds),
        },
    }


def _seeds_of(ctx: Context, label: str) -> Callable[[Run], Sequence[int]]:
    def seeds(run: Run) -> Sequence[int]:
        if run.key == "C5":
            return ctx.config.coverage(label)
        return ctx.config.seeds(label)

    return seeds


def _keys(ctx: Context, runs: Iterable[Run]) -> list[str] | None:
    if ctx.config.keys is None:
        return None
    return [r.key for r in runs if ctx.config.wanted(r.key)]


def _part1_couplings(ctx: Context) -> dict[str, Any]:
    return ctx.part1(compare.FILE)["couplings"]


def _ks(ctx: Context) -> dict[float, float]:
    return {float(m): v["k"] for m, v in _part1_couplings(ctx).items()}


def run_sessions(ctx: Context, tag: str, method: str, label: str) -> dict[str, Any]:
    """The controls, U1, and the comparison (a) to (d) on one seed set
    under one method (F.5), with part 1's couplings (8a) and, under MS5,
    C3's bands from part 1's T (11a); the withheld settings by the addendum
    to registration 8.2 (9a). Under MS5 every fit's record goes to
    ``fits-<tag>.jsonl.gz`` (F.7 for full sessions)."""
    part1_cal = ctx.part1(calibrate.FILE)
    if method == MS5:
        calibration, cal_digest = ctx.ms5_calibration()
    else:
        calibration, cal_digest = part1_cal, ctx.part1_digest(calibrate.FILE)
    fits_path = ctx.work / f"fits-{tag}.jsonl"
    seeds = _seeds_of(ctx, label)

    def keep(run: Run, strategy: str, result: SessionResult) -> None:
        if not result.fit_log:
            return
        with open(fits_path, "a", encoding="utf-8") as handle:
            for row in result.fit_log:
                where = {"run": run.key, "strategy": strategy, "seed": result.seed}
                handle.write(json.dumps(where | row, default=_plain) + "\n")

    extra = {"label": label, "seeds": _span(ctx.config.seeds(label))}
    record = ctx.header(f"runs-{tag}", ms5=method == MS5, **extra)
    controls.run(
        ctx.work / f"controls-{tag}.json",
        calibration,
        cal_digest,
        seeds=seeds,
        keys=_keys(ctx, controls.all_runs()),
        log=ctx.log,
        method=method,
        bands=part1_cal if method == MS5 else None,
        evaluability=True,
        on_session=keep,
        header=record,
    )
    compare.run(
        ctx.work / f"comparison-{tag}.json",
        calibration,
        cal_digest,
        seeds=ctx.config.seeds(label),
        log=ctx.log,
        method=method,
        fixed_couplings=_part1_couplings(ctx),
        evaluability=True,
        on_session=keep,
        header=record,
        keys=_keys(ctx, comparison_runs(_ks(ctx))),
    )
    if fits_path.is_file():
        rows = _deduplicated(fits_path)
        write_jsonl_gz(ctx.work / f"fits-{tag}.jsonl.gz", rows, record)
        fits_path.unlink()
    return {"status": COMPLETED}


def _deduplicated(path: Path) -> list[dict[str, Any]]:
    """The fit records of a resumed part: a session run again after an
    interruption replaces its earlier records (the same values)."""
    by: dict[tuple[Any, ...], dict[str, Any]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        key = (row["run"], row["strategy"], row["seed"], row["measured"], row["member"])
        by[key] = row
    return list(by.values())


def compute_identity(ctx: Context) -> dict[str, Any]:
    """Step (4), F.9 (i): SS recomputed on seeds 1 to 40 under the code of
    the follow-up (the withheld route of 9a), every session's terminal
    outcome, decided member, tie group, label, and number of readings
    compared with part 1's files. C5 has no terminal outcome: its
    coverage per trial is compared and reported, deciding nothing."""
    run_sessions(ctx, "identity-ss", SS, "exploratory")
    computed = {
        "controls": json.loads((ctx.work / "controls-identity-ss.json").read_text()),
        "comparison": json.loads(
            (ctx.work / "comparison-identity-ss.json").read_text()
        ),
    }
    stored = {
        "controls": ctx.part1(controls.FILE),
        "comparison": ctx.part1(compare.FILE),
    }
    differences, compared, c5 = [], 0, None
    for kind in ("controls", "comparison"):
        mine = {_entry_key(e): e for e in computed[kind]["entries"]}
        theirs = {_entry_key(e): e for e in stored[kind]["entries"]}
        for key, entry in mine.items():
            if key not in theirs:
                differences.append(
                    {"run": list(key), "field": "entry", "detail": "not in part 1"}
                )
                continue
            if key[0] == "C5":
                c5 = _coverage_identity(entry, theirs[key])
                continue
            stored_sessions = {s["seed"]: s for s in theirs[key]["sessions"]}
            for s in entry["sessions"]:
                old = stored_sessions.get(s["seed"])
                compared += 1
                if old is None:
                    differences.append(
                        {"run": list(key), "seed": s["seed"], "field": "seed"}
                    )
                    continue
                for name in IDENTITY:
                    if old[name] != s[name]:
                        differences.append(
                            {
                                "run": list(key),
                                "seed": s["seed"],
                                "field": name,
                                "part1": old[name],
                                "recomputed": s[name],
                            }
                        )
    identical = not differences
    report = ctx.header("identity") | {
        "statement": "F.9 (i): SS on seeds 1 to 40 under the code of the follow-up,"
        " compared with part 1's registered files",
        "fields": list(IDENTITY),
        "sessions_compared": compared,
        "differences": differences,
        "identical": identical,
        "c5_coverage_reported": c5,
    }
    write_json(ctx.work / "identity.json", report)
    return {
        "status": COMPLETED if identical else FAILED,
        "identity_failed": not identical,
        "summary": {"sessions_compared": compared, "differences": len(differences)},
    }


def _entry_key(entry: Mapping[str, Any]) -> tuple[str, str]:
    return (entry["key"], entry.get("strategy", ""))


def _coverage_identity(mine: Mapping[str, Any], theirs: Mapping[str, Any]) -> dict:
    old = {t["seed"]: t for t in theirs.get("per_trial", [])}
    differing = [
        t["seed"]
        for t in mine.get("per_trial", [])
        if t["seed"] not in old or old[t["seed"]]["covered"] != t["covered"]
    ]
    return {
        "trials": len(mine.get("per_trial", [])),
        "covered": mine.get("covered"),
        "part1_covered": theirs.get("covered"),
        "trials_with_another_coverage": differing,
    }


# F.7's runs: every F4-truth run (C3 at its 12 couplings, comparison (b) at
# its three: one set of S1 readings each), C7a, and C2a.
def same_data_runs(ctx: Context) -> list[Run]:
    found = [
        r
        for r in controls.all_runs()
        if r.key.startswith("C3") or r.key in ("C7a", "C2a")
    ]
    found += [r for r in comparison_runs(_ks(ctx)) if r.key.startswith("(b)")]
    return [r for r in found if ctx.config.wanted(r.key)]


def same_data(ctx: Context, label: str) -> dict[str, Any]:
    """Step (5), F.7 on one seed set: the readings of the S1 session
    without stopping, refitted at every look 4 to N by both methods for
    every candidate; per fit chi^2 under SS and MS5, the wall clock of each
    method, the rank of MS5's winning start, the tie flag, and the chi^2
    levels with the same-level other points (``followup.minima``); the
    terminal outcome of the S1 session these readings form under SS and
    under MS5 with part 1's calibration, and under MS5 with MS5's (unless
    F.10 B stops it); the per-seed counts of "outside the family" over the
    distinct sets of S1 readings of the F4-truth runs."""
    tag = f"same-data-{label}"
    part1_cal = ctx.part1(calibrate.FILE)
    ms5_cal = ctx.ms5_calibration()[0] if ctx.ms5_usable else None
    rows: list[dict[str, Any]] = []
    sessions: list[dict[str, Any]] = []
    f4_outcomes: dict[str, list[tuple[Run, int, str]]] = {
        "SS, part 1's calibration": [],
        "MS5, part 1's calibration": [],
        "MS5, MS5's calibration": [],
    }
    for run in same_data_runs(ctx):
        sc = run.scenario
        th = {"part1": calibrate.thresholds(sc, part1_cal)}
        if ms5_cal is not None:
            th["ms5"] = calibrate.thresholds(sc, ms5_cal)
        for seed in ctx.config.seeds(label):
            measurements = followup.s1_measurements(sc, Private(run.truth, seed))
            ss_fits: dict[int, dict] = {}
            ms_fits: dict[int, dict] = {}
            for n, readings in followup.looks(measurements):
                ss_fits[n], ms_fits[n] = {}, {}
                for c in sc.candidates:
                    mem = member(c)
                    began = time.perf_counter()
                    single = fit(mem, readings, sc.nodes, sc.port)
                    seconds_ss = time.perf_counter() - began
                    began = time.perf_counter()
                    found = multi_start(mem, readings, sc.nodes, sc.port)
                    seconds_ms5 = time.perf_counter() - began
                    ss_fits[n][c], ms_fits[n][c] = single, found.fit
                    rows.append(
                        {"run": run.key, "seed": seed, "measured": n}
                        | {"readings": len(readings)}
                        | followup.minima(found, mem).record()
                        | {
                            "seconds_ss": seconds_ss,
                            "seconds_ms5": seconds_ms5,
                            "ss_equal": single.chi2 == found.ss.chi2,
                        }
                    )
            outcomes = {
                "SS, part 1's calibration": _replayed(
                    sc, measurements, ss_fits, th["part1"]
                ),
                "MS5, part 1's calibration": _replayed(
                    sc, measurements, ms_fits, th["part1"]
                ),
                "MS5, MS5's calibration": _replayed(
                    sc, measurements, ms_fits, th["ms5"]
                )
                if "ms5" in th
                else {"outcome": None, "stopped": RULE_B},
            }
            sessions.append({"run": run.key, "seed": seed, "outcomes": outcomes})
            if _f4_truth(run):
                for name, found_outcome in outcomes.items():
                    if found_outcome.get("outcome") is not None:
                        f4_outcomes[name].append((run, seed, found_outcome["outcome"]))
        ctx.log(f"{tag}: {run.key} done")
    counts = {
        name: {str(s): v for s, v in followup.outside_per_seed(found).items()}
        for name, found in f4_outcomes.items()
    }
    record = ctx.header(
        tag, ms5=True, label=label, seeds=_span(ctx.config.seeds(label))
    )
    write_jsonl_gz(ctx.work / f"{tag}-fits.jsonl.gz", rows, record)
    write_json(
        ctx.work / f"{tag}.json",
        record
        | {
            "statement": "F.7: diagnostics on the same measured data; they enter no"
            " test and change no registered outcome",
            "summaries": same_data_summaries(rows),
            "sessions": sessions,
            "outside_per_seed": counts,
            "distinct_sets_per_seed": followup.distinct_sets(
                [r for r in same_data_runs(ctx) if _f4_truth(r)]
            ),
            "not_comparable_with_F6": "each distinct set of S1 readings counts"
            " once (out of 15); X_s and Y_s of F.6 count the 21 F4-truth runs",
        },
    )
    return {"status": COMPLETED}


def _f4_truth(run: Run) -> bool:
    return run.key.startswith("C3") or run.key.startswith("(b)")


def _replayed(scenario, measurements, fits, thresholds) -> dict[str, Any]:
    try:
        d = followup.replay(scenario, measurements, lambda n, r: fits[n], thresholds)
    except ValueError as error:
        return {"outcome": None, "error": str(error)}
    return {
        "outcome": d.outcome,
        "decided": d.decided,
        "tie_group": list(d.tie_group),
        "label": d.label,
        "readings": d.readings,
        "look": d.look,
    }


def same_data_summaries(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """F.7's summaries per run and member: the fits where SS missed a lower
    minimum, the largest such difference, and the time ratio MS5 / SS."""
    groups: dict[tuple[str, str], list[Mapping[str, Any]]] = {}
    for row in rows:
        groups.setdefault((row["run"], row["member"]), []).append(row)
    found = []
    for (run, mem), group in groups.items():
        missed = [r["difference"] for r in group if r["missed"]]
        ss = sum(r["seconds_ss"] for r in group)
        ms5 = sum(r["seconds_ms5"] for r in group)
        found.append(
            {
                "run": run,
                "member": mem,
                "fits": len(group),
                "missed": len(missed),
                "largest_difference": max(missed) if missed else None,
                "several_levels": sum(1 for r in group if r["levels"] > 1),
                "same_level_points": sum(r["same_level_points"] for r in group),
                "tie_decided": sum(1 for r in group if r["tie_decided"]),
                "seconds_ss": ss,
                "seconds_ms5": ms5,
                "time_ratio": ms5 / ss if ss > 0 else None,
            }
        )
    return found


def compute_primary(ctx: Context) -> dict[str, Any]:
    """Step (7), F.6: the primary test on the confirmatory seeds (X_s from
    SS's sessions, Y_s from MS5's), and the same on seeds 1 to 40 (X_s
    from part 1's registered files), labelled exploratory. A label's test
    is computed only when every part it reads is recorded as completed and
    its files hold every one of the 21 F4-truth runs on every seed of the
    label (``f4_truth_runs``); otherwise it is recorded as not computed,
    with the reasons, and the part as failed."""
    report = ctx.header("primary", ms5=True)
    reasons: dict[str, list[str]] = {}
    names = f4_truth_runs(_ks(ctx), ctx.config.wanted)
    for label in ("confirmatory", "exploratory"):
        seeds = ctx.config.seeds(label)
        sources = {
            SS: None if label == "exploratory" else "runs-ss-confirmatory",
            MS5: f"runs-ms5-{label}",
        }
        data: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
        found: list[str] = []
        for method, part in sources.items():
            if part is None:  # X_s on seeds 1 to 40: part 1's registered files
                data[method] = (ctx.part1(controls.FILE), ctx.part1(compare.FILE))
            elif why := ctx.source(part):
                found.append(why)
                continue
            else:
                tag = part.removeprefix("runs-")
                data[method] = (
                    ctx.load(f"controls-{tag}.json"),
                    ctx.load(f"comparison-{tag}.json"),
                )
            found += [
                f"{method} {label}: {gap}"
                for gap in missing_sessions(*data[method], names, seeds)
            ]
        if found:
            reasons[label] = found
            report[label] = {"label": label, "not_computed": found}
            continue
        x, per_run_x = outside_counts(*data[SS], seeds, ctx.config.wanted)
        y, per_run_y = outside_counts(*data[MS5], seeds, ctx.config.wanted)
        report[label] = followup.primary(x, y, label) | {
            "per_seed": {str(s): {"SS": x[s], "MS5": y[s]} for s in seeds},
            "per_run": {
                run: {"SS": per_run_x[run], "MS5": per_run_y[run]} for run in names
            },
        }
    write_json(ctx.work / "primary.json", report)
    shown = ("n_plus", "n_minus", "n_0", "p", "verdict")
    summary = {
        label: {k: report[label][k] for k in shown}
        for label in ("confirmatory", "exploratory")
        if label not in reasons
    }
    return _checked(summary, reasons)


def _checked(summary: dict[str, Any], reasons: Mapping[str, list[str]]) -> dict:
    """A part's outcome: failed, with its reasons, when a quantity was not
    computed because what it reads is incomplete."""
    if not reasons:
        return {"status": COMPLETED, "summary": summary}
    return {
        "status": FAILED,
        "reason": "not computed: "
        + "; ".join(f"{k}: {', '.join(v)}" for k, v in reasons.items()),
        "summary": summary,
    }


def f4_truth_runs(ks: Mapping[float, float], wanted: Callable[[str], bool]) -> list:
    """The names of F.6's 21 F4-truth runs, as ``outside_counts`` names
    them: C3 at its 12 couplings, and comparison (b) at its three under S1,
    S2, and S3. ``wanted`` limits them by key (the tests' configurations)."""
    names = [r.key for r in controls.all_runs() if r.key.startswith("C3")]
    names += [
        f"{r.key} {strategy}"
        for r in comparison_runs(ks)
        if r.key.startswith("(b)")
        for strategy in STRATEGIES
    ]
    return [n for n in names if wanted(n.rsplit(" S", 1)[0] if n[0] == "(" else n)]


def missing_sessions(
    controls_data: Mapping[str, Any],
    comparison_data: Mapping[str, Any],
    names: Sequence[str],
    seeds: Sequence[int],
) -> list[str]:
    """The runs of ``names`` (controls by key, comparison runs as "<key>
    <strategy>") absent from the two files, and the seeds a present run
    has no session for. C5 is checked by its trials."""
    entries = {e["key"]: e for e in controls_data.get("entries", [])}
    entries |= {
        f"{e['key']} {e['strategy']}": e for e in comparison_data.get("entries", [])
    }
    gaps = []
    for name in names:
        entry = entries.get(name)
        if entry is None:
            gaps.append(f"{name} absent")
            continue
        rows = entry.get("per_trial") if name == "C5" else entry.get("sessions")
        have = {s["seed"] for s in rows or []}
        gaps += [f"{name} seed {s}" for s in seeds if s not in have]
    return gaps


def outside_counts(
    controls_data: Mapping[str, Any],
    comparison_data: Mapping[str, Any],
    seeds: Sequence[int],
    wanted: Callable[[str], bool] = lambda key: True,
) -> tuple[dict[int, int], dict[str, int]]:
    """X_s (or Y_s) of F.6: per seed, the F4-truth runs (C3 at its
    couplings; comparison (b) at its couplings under S1, S2, and S3) whose
    session ends "outside the family"; and the count per run. ``wanted``
    limits the runs by key (the tests' configurations)."""
    per_seed = {s: 0 for s in seeds}
    per_run: dict[str, int] = {}
    entries = [
        (e["key"], e["sessions"])
        for e in controls_data["entries"]
        if e["key"].startswith("C3")
    ] + [
        (f"{e['key']} {e['strategy']}", e["sessions"])
        for e in comparison_data["entries"]
        if e["key"].startswith("(b)")
    ]
    for name, sessions in entries:
        if not wanted(name.rsplit(" S", 1)[0] if name.startswith("(b)") else name):
            continue
        per_run[name] = 0
        for s in sessions:
            if s["seed"] in per_seed and s["outcome"] == rule.OUTSIDE:
                per_seed[s["seed"]] += 1
                per_run[name] += 1
    return per_seed, per_run


C3_SECONDARY = "C3 k=0.00639297"
B_HYPOTHESIS = "(b) 1.5 T"
# F.8's methods and seed sets, as secondary.json names them.
SECONDARY_SETS = ("SS confirmatory", "MS5 confirmatory", "MS5 exploratory")


def compute_secondary(ctx: Context) -> dict[str, Any]:
    """Step (8), F.8, in its order: C3 at k = 0.0064 with the criterion of
    its band under part 1's T (F.5); the comparison's hypothesis; every
    other control and U1 with its criterion. Under both methods on the
    confirmatory seeds, then under MS5 on seeds 1 to 40 (exploratory).
    Beside them, deciding nothing: every T of both calibrations (F.3), and
    MS5's T(F4, F2) with the multiples of it at part 1's couplings of (b)
    (F.5). A method and seed set is computed only when its runs part is
    recorded as completed and its files hold every control, U1, and every
    comparison run on every seed of the set (and the comparison's
    hypothesis); otherwise it is recorded as not computed, with the
    reasons, and the part as failed."""
    report = ctx.header("secondary", ms5=True)
    reasons: dict[str, list[str]] = {}
    names = [r.key for r in controls.all_runs() if ctx.config.wanted(r.key)] + [
        f"{r.key} {strategy}"
        for r in comparison_runs(_ks(ctx))
        if ctx.config.wanted(r.key)
        for strategy in STRATEGIES
    ]
    for method, label in (
        (SS, "confirmatory"),
        (MS5, "confirmatory"),
        (MS5, "exploratory"),
    ):
        tag = f"{method.lower()}-{label}"
        found = [why] if (why := ctx.source(f"runs-{tag}")) else []
        if not found:
            data_c = ctx.load(f"controls-{tag}.json")
            data_b = ctx.load(f"comparison-{tag}.json")
            found = [
                g
                for n in names
                for g in missing_sessions(
                    data_c,
                    data_b,
                    [n],
                    ctx.config.coverage(label)
                    if n == "C5"
                    else ctx.config.seeds(label),
                )
            ]
            if "hypothesis" not in data_b:
                found.append("the comparison's hypothesis absent")
        if found:
            reasons[f"{method} {label}"] = found
            report[f"{method} {label}"] = {"not_computed": found}
            continue
        entries = {e["key"]: e for e in data_c["entries"]}
        c3 = entries.get(C3_SECONDARY)
        others = [
            {
                "key": e["key"],
                "criterion": e.get("criterion", e.get("range")),
                "passed": e.get("passed"),
                "counts": e.get("counts", e.get("covered")),
            }
            for e in data_c["entries"]
            if e["key"] != C3_SECONDARY
        ]
        report[f"{method} {label}"] = {
            "C3 at k = 0.0064": None
            if c3 is None
            else {
                k: c3.get(k)
                for k in (
                    "counts",
                    "T(F4,F2)",
                    "lambda_up",
                    "band",
                    "criterion",
                    "passed",
                    "bands_under_the_sessions_T",
                )
                if k in c3
            },
            "hypothesis": data_b.get("hypothesis"),
            "controls": others,
        }
    part1_cal = ctx.part1(calibrate.FILE)
    ms5_cal, _ = ctx.ms5_calibration()
    t_part1 = {e["key"]: e["threshold"] for e in part1_cal["calibrations"]}
    t_ms5 = {e["key"]: e["threshold"] for e in ms5_cal["calibrations"]}
    report["thresholds_side_by_side"] = [
        {"key": k, "SS": t_part1.get(k), "MS5": t_ms5.get(k)}
        for k in dict.fromkeys([*t_part1, *t_ms5])
    ]
    scenario = comparison_runs(_ks(ctx))[1].scenario
    t_f4 = calibrate.thresholds(scenario, ms5_cal)("F4", "F2")
    report["ms5_T(F4,F2)"] = t_f4
    report["multiples_of_ms5_T_at_part_1s_couplings"] = {
        m: v["D_truth"] / t_f4 for m, v in _part1_couplings(ctx).items()
    }
    write_json(ctx.work / "secondary.json", report)
    return _checked(secondary_summary(report), reasons)


def secondary_summary(report: Mapping[str, Any]) -> dict[str, Any]:
    """The manifest's summary of ``secondary.json`` (Issue #672), per method
    and seed set that was computed: C3 at k = 0.0064 with its counts and its
    verdict, the p value and the verdict of the comparison's hypothesis, and
    how many of the other controls and U1 passed, failed, or have no
    criterion to pass (``passed`` null: C3 between its bands)."""
    summary: dict[str, Any] = {}
    for name in SECONDARY_SETS:
        found = report[name]
        if "not_computed" in found:
            continue
        c3, hypothesis = found["C3 at k = 0.0064"], found["hypothesis"]
        verdicts = [c["passed"] for c in found["controls"]]
        summary[name] = {
            "C3 at k = 0.0064": None
            if c3 is None
            else {k: c3.get(k) for k in ("counts", "passed")},
            "hypothesis": {k: hypothesis.get(k) for k in ("p", "supported")},
            "controls": {
                "passed": verdicts.count(True),
                "failed": verdicts.count(False),
                "no_criterion": verdicts.count(None),
            },
        }
    return summary


# -- F.9 (ii): the processor environments ----------------------------------------------


def environment_sessions(ctx: Context) -> list[tuple[str, Run, str, int, bool]]:
    """The sessions of F.9 (ii) on one environment: (kind, run, strategy,
    seed, evaluability). The registered CI subset (registration 14: seeds 1
    and 2 of every control, C5's first two, and of the comparison) under
    part 1's withheld route as registration 14 runs it, and the sessions of
    the F4-truth runs and C7a on seeds 1 to 40 under the addendum to
    registration 8.2 (9a)."""
    found = []
    for r in controls.all_runs():
        if not ctx.config.wanted(r.key):
            continue
        first = r.seeds[: len(ctx.config.ci_seeds)]  # C5: its first two
        for seed in first if r.key == "C5" else ctx.config.ci_seeds:
            found.append(("ci", r, r.strategy, seed, False))
    ks = _ks(ctx)
    for r in comparison_runs(ks):
        if ctx.config.wanted(r.key):
            for strategy in STRATEGIES:
                for seed in ctx.config.ci_seeds:
                    found.append(("ci", r, strategy, seed, False))
    for r in controls.all_runs():
        if (r.key.startswith("C3") or r.key == "C7a") and ctx.config.wanted(r.key):
            for seed in ctx.config.exploratory:
                found.append(("f4", r, "S3", seed, True))
    for r in comparison_runs(ks):
        if r.key.startswith("(b)") and ctx.config.wanted(r.key):
            for strategy in STRATEGIES:
                for seed in ctx.config.exploratory:
                    found.append(("f4", r, strategy, seed, True))
    return found


def session_record(
    kind: str, run: Run, strategy: str, method: str, result: SessionResult
) -> dict[str, Any]:
    """One session of F.9 (ii) with what the comparison of environments
    reads: the strict fields of the registered CI subset, the coarser ones,
    the readings, every fit, and every look."""
    summary = result.summary()
    record: dict[str, Any] = {
        "kind": kind,
        "run": run.key,
        "strategy": strategy,
        "seed": result.seed,
        "method": method,
        "summary": summary,
        "withheld_category": result.withheld_category,
        "settings": [list(r.setting.key()) for r in result.readings_list],
        "values": [list(r.values) for r in result.readings_list],
        "fits": result.fit_log,
        "looks": result.looks,
    }
    if run.key == "C5":
        record["coverage"] = controls.coverage(run, [result])["per_trial"][0]["covered"]
        return record
    if run.key in {r.key for r in controls.all_runs()}:
        record["class"] = controls.classify(run, result)
    else:
        record["category"] = compare.category(run, result)
        record["cost"] = compare.run_cost(run, result)
    record["addendum 5 case"] = any(rule.ALONE in x["notes"] for x in result.looks)
    return record


def environment(ctx: Context, out: Path) -> dict[str, Any]:
    """F.9 (ii) on this environment: under both methods, each with the
    recording platform's calibration of that method (part 1's for SS, the
    follow-up's for MS5; the MS5 half stops under F.10 B), the calibration
    subset of registration 14 and the sessions of ``environment_sessions``,
    every fit recorded. Writes environment.jsonl.gz and platform.json."""
    facts = platform_record()
    record = ctx.header("environment", ms5=True, job=ctx.job)
    write_json(
        out / "platform.json",
        facts | {"group": runner_group(facts), "job": ctx.job, "header": record},
    )
    calibrations = {SS: (ctx.part1(calibrate.FILE), ctx.part1_digest(calibrate.FILE))}
    if ctx.ms5_usable:
        calibrations[MS5] = ctx.ms5_calibration()
    rows: list[dict[str, Any]] = []
    for method, (data, digest) in calibrations.items():
        try:
            recomputed, kept = calibrate.ci_subset(data)
            subset: dict[str, Any] = {
                "recomputed": [round(v, 9) for v in recomputed],
                "kept": kept,
            }
        except StopIteration:
            subset = {"error": "the calibration holds no CI pair"}
        rows.append({"kind": "calibration subset", "method": method} | subset)
        for kind, run, strategy, seed, evaluability in environment_sessions(ctx):
            th = calibrate.thresholds(run.scenario, data)
            result = _run_session(
                run.scenario,
                Private(run.truth, seed),
                "S1" if run.key == "C5" else strategy,
                th,
                digest,
                stop=run.key != "C5",
                evaluability=evaluability,
                method=method,
                log_fits=True,
            )
            rows.append(session_record(kind, run, strategy, method, result))
        ctx.log(f"environment: {method} done")
    write_jsonl_gz(out / "environment.jsonl.gz", rows, record)
    return {"status": COMPLETED, "group": runner_group(facts)}


def compute_environment(ctx: Context) -> dict[str, Any]:
    """Step (9), F.9 (ii) on the recording platform, the reference."""
    found = environment(ctx, ctx.work)
    for name in ("environment.jsonl.gz", "platform.json"):
        (ctx.work / name).rename(ctx.work / f"recording-{name}")
    if not ctx.ms5_usable:
        found["notes"] = [RULE_B + " (the MS5 half of F.9 ii)"]
    return found


def _rel(a: Any, b: Any) -> float:
    if a is None or b is None:
        return 0.0 if a == b else math.inf
    a, b = float(a), float(b)
    if a == b:
        return 0.0
    if not (math.isfinite(a) and math.isfinite(b)):
        return math.inf
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


REFINEMENT_GAP = 1e-6  # as the archive's compare_diag.py


def first_divergence(a: Mapping[str, Any], b: Mapping[str, Any]) -> tuple[str, str]:
    """The class of the first divergence of one session on two
    environments (F.9 ii), in the way of the archive's compare_diag.py,
    walking the fits in time: "adaptive choice" (a setting chosen before a
    fit differs), "start choice" (the fit's start-grid point differs),
    "refinement" (the same start, chi^2 or a fitted coordinate differs by
    more than 1e-6 relative), "threshold" (equal fits, the decision at the
    look differs); else "structure", "withheld evaluation", or "none
    found"."""
    for i, (fa, fb) in enumerate(zip(a["fits"], b["fits"], strict=False)):
        n = fa["readings"]
        if (fa["member"], fa["readings"]) != (fb["member"], fb["readings"]):
            return "structure", f"fit {i}"
        if a["settings"][:n] != b["settings"][:n]:
            k = next(j for j in range(n) if a["settings"][j] != b["settings"][j])
            return "adaptive choice", f"reading {k + 1}"
        if fa["start"] != fb["start"]:
            return "start choice", f"{fa['member']} at {n} readings"
        gap = max(
            _rel(fa["chi2"], fb["chi2"]),
            *(_rel(x, y) for x, y in zip(fa["u"], fb["u"], strict=True)),
        )
        if gap > REFINEMENT_GAP:
            return "refinement", f"{fa['member']} at {n} readings"
        last = i + 1 == len(a["fits"]) or a["fits"][i + 1]["readings"] != n
        la = [x for x in a["looks"] if x["readings"] == n]
        lb = [x for x in b["looks"] if x["readings"] == n]
        if last and la and lb and _look_view(la[0]) != _look_view(lb[0]):
            return "threshold", f"the decision at {n} readings, at equal fits"
    if len(a["fits"]) != len(b["fits"]) or a["settings"] != b["settings"]:
        n = min(len(a["settings"]), len(b["settings"]))
        if a["settings"][:n] != b["settings"][:n]:
            k = next(j for j in range(n) if a["settings"][j] != b["settings"][j])
            return "adaptive choice", f"reading {k + 1}"
        return "structure", "lengths"
    if (a["summary"].get("frozen"), a.get("withheld_category")) != (
        b["summary"].get("frozen"),
        b.get("withheld_category"),
    ):
        return "withheld evaluation", ""
    return "none found", ""


def _look_view(look: Mapping[str, Any]) -> tuple:
    return (
        look["readings"],
        tuple(
            sorted(
                (c, f["accepted"], f["in_contention"]) for c, f in look["fits"].items()
            )
        ),
        json.dumps(look["rejected"], sort_keys=True, default=str),
        tuple(look["remaining"]),
        look["top"],
        look["rival"],
        look["outcome"],
        look["decided"],
    )


def strict_fields(record: Mapping[str, Any]) -> dict[str, Any]:
    """The fields the registered CI subset compares strictly (10a)."""
    if record["run"] == "C5":
        return {"coverage": record["coverage"]}
    s = record["summary"]
    if "class" in record:
        return {k: s[k] for k in STRICT_CONTROL} | {
            k: record[k] for k in STRICT_EXTRA_CONTROL
        }
    return {k: s[k] if k in s else record[k] for k in STRICT_COMPARISON}


def coarse_fields(record: Mapping[str, Any]) -> dict[str, Any]:
    """The coarser fields of F.9 (ii) (10b)."""
    s = record["summary"]
    return {k: s[k] for k in COARSE if k in s} | {
        "withheld_category": record.get("withheld_category")
    }


def compare_environments(
    reference: Sequence[Mapping[str, Any]], other: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """One environment against the recording platform, per method: the
    sessions identical by the strict fields, by the coarser ones, the class
    of each first divergence, and whether every session of the CI subset is
    identical."""

    def by_key(rows):
        return {
            (r["kind"], r["run"], r["strategy"], r["seed"], r["method"]): r
            for r in rows
            if r["kind"] != "calibration subset"
        }

    ref, oth = by_key(reference), by_key(other)
    found: dict[str, Any] = {}
    for method in sorted({k[4] for k in ref}):
        keys = [k for k in ref if k[4] == method and k in oth]
        strict = [k for k in keys if strict_fields(ref[k]) == strict_fields(oth[k])]
        coarse = [k for k in keys if coarse_fields(ref[k]) == coarse_fields(oth[k])]
        classes: dict[str, int] = {}
        divergences = []
        for k in keys:
            if k in strict and k in coarse:
                continue
            cls, detail = first_divergence(ref[k], oth[k])
            classes[cls] = classes.get(cls, 0) + 1
            divergences.append(
                {"kind": k[0], "run": k[1], "strategy": k[2], "seed": k[3]}
                | {"class": cls, "detail": detail}
            )
        ci = [k for k in keys if k[0] == "ci"]
        subset = [
            (r, o)
            for r in reference
            if r["kind"] == "calibration subset" and r["method"] == method
            for o in other
            if o["kind"] == "calibration subset" and o["method"] == method
        ]
        found[method] = {
            "sessions": len(keys),
            "missing": [list(k) for k in ref if k[4] == method and k not in oth],
            "identical_strict": len(strict),
            "identical_coarse": len(coarse),
            "first_divergence": classes,
            "divergences": divergences,
            "ci_subset_identical": all(k in strict for k in ci)
            and len(ci) == len([k for k in ref if k[0] == "ci" and k[4] == method]),
            "calibration_subset_equal": bool(subset)
            and all(
                "recomputed" in r
                and "recomputed" in o
                and np.allclose(r["recomputed"], o["recomputed"], rtol=1e-7, atol=1e-6)
                for r, o in subset
            ),
        }
    return found


def reach(jobs: Sequence[tuple[str, Any, str | None]]) -> dict[str, Any]:
    """F.9 (ii)'s six attempts: ``jobs`` are (name, the job's record
    {"runner", "attempt"}, the group its platform belongs to). The jobs of
    one runner are its attempts, ordered by their recorded attempt number
    (then name); a job's attempt is the larger of its recorded number and
    its place in that order, so a missing or repeated number cannot hide
    an attempt. A group is reached by the first job of its runner that
    lands in it within six attempts; a job beyond the sixth, or without a
    runner and attempt, is rejected and reaches nothing."""
    rejected = []
    by_runner: dict[str, list[tuple[int, str, str | None]]] = {r: [] for r in RUNNERS}
    for name, job, group in jobs:
        runner = (job or {}).get("runner")
        attempt = (job or {}).get("attempt")
        if runner not in RUNNERS or not isinstance(attempt, int) or attempt < 1:
            rejected.append({"job": name, "reason": "no runner and attempt recorded"})
            continue
        by_runner[runner].append((attempt, name, group))
    reached: dict[str, dict[str, Any]] = {}
    tried: dict[str, list[dict[str, Any]]] = {g: [] for g in GROUPS}
    for runner, found in by_runner.items():
        for place, (attempt, name, group) in enumerate(sorted(found), start=1):
            attempt = max(attempt, place)
            if attempt > MAX_ATTEMPTS:
                rejected.append(
                    {"job": name, "attempt": attempt, "reason": "beyond the sixth"}
                )
                continue
            for g in RUNNERS[runner]:
                tried[g].append({"job": name, "attempt": attempt, "landed": group})
                if g == group and g not in reached:
                    reached[g] = {"job": name, "attempt": attempt}
    return {"reached": reached, "tried": tried, "rejected": rejected}


def compute_environments(ctx: Context) -> dict[str, Any]:
    """Step (9), F.9 (ii): every runner directory under ``--runners`` (each
    a job's environment.jsonl.gz and platform.json) compared with the
    recording platform; per group the first job that reached it within
    six attempts of its runner (``reach``), a group not reached named as
    not examined. The runners' files are kept beside the comparison. Not
    computed, and failed, when the recording platform's part is not
    recorded as completed."""
    report = ctx.header("environments", ms5=True)
    if why := ctx.source("environment"):
        report["not_computed"] = [why]
        write_json(ctx.work / "environments.json", report)
        return _checked({}, {"environments": [why]})
    reference = read_jsonl_gz(ctx.earlier("recording-environment.jsonl.gz"))
    jobs = [] if ctx.runners is None else sorted(ctx.runners.glob("*"))
    jobs = [p for p in jobs if (p / "environment.jsonl.gz").is_file()]
    found_jobs = []
    for job in jobs:
        facts = json.loads((job / "platform.json").read_text(encoding="utf-8"))
        group = facts.get("group") or runner_group(facts)
        found_jobs.append((job.name, facts.get("job"), group))
    attempts = reach(found_jobs)
    report |= {"groups": {}, "rejected_jobs": attempts["rejected"]}
    restorable: dict[str, bool] = {}
    for group in GROUPS:
        tried = attempts["tried"][group]
        if group not in attempts["reached"]:
            report["groups"][group] = {"examined": False, "attempts": tried}
            continue
        name = attempts["reached"][group]["job"]
        job = ctx.runners / name
        for file in ("environment.jsonl.gz", "platform.json"):
            shutil.copyfile(job / file, ctx.work / f"{group}-{file}")
        other = read_jsonl_gz(job / "environment.jsonl.gz")
        found = compare_environments(reference, other)
        report["groups"][group] = {
            "examined": True,
            "attempts": tried,
            "job": name,
            "attempt": attempts["reached"][group]["attempt"],
        } | found
        for method, values in found.items():
            restorable[method] = (
                restorable.get(method, True) and values["ci_subset_identical"]
            )
    report["strict_check_restorable"] = {
        m: v
        if len(attempts["reached"]) == len(GROUPS)
        else f"{v} on the examined environments"
        for m, v in restorable.items()
    }
    report["statement"] = (
        "Restoring the strict check is a research goal; whether it is restored is"
        " the owner's decision in a later addendum (F.9 ii)."
    )
    write_json(ctx.work / "environments.json", report)
    return {"status": COMPLETED}


# -- F.9 (iii): the adaptive-choice divergences of the archive -------------------------

_LISTED = re.compile(
    r"^  (?P<run>.+) (?P<strategy>S1|S2|S3) seed (?P<seed>\d+): .*"
    r"\| adaptive choice: reading (?P<k>\d+)$"
)


def archived_sessions(listing: str) -> list[dict[str, Any]]:
    """The sessions the archive's compare_diag.py --list classes as
    "adaptive choice", with the diverging reading k (F.9 iii)."""
    found = []
    for line in listing.splitlines():
        m = _LISTED.match(line)
        if m:
            found.append(
                {
                    "run": m["run"],
                    "strategy": m["strategy"],
                    "seed": int(m["seed"]),
                    "k": int(m["k"]),
                }
            )
    return found


def archive_listing(archive: Path) -> str:
    """What the archive's compare_diag.py prints with --list on the Mac's
    file against the x86-64 file (F.9 iii), run in this process on the
    files whose SHA-256 ``check_archive`` verified."""
    script = archive / "compare_diag.py"
    argv = [
        str(script),
        str(archive / ARCHIVED_READINGS["mac"]),
        str(archive / ARCHIVED_READINGS["x86"]),
        "--list",
    ]
    saved, buffer = sys.argv, io.StringIO()
    try:
        sys.argv = argv
        with contextlib.redirect_stdout(buffer):
            runpy.run_path(str(script), run_name="__main__")
    finally:
        sys.argv = saved
    return buffer.getvalue()


def check_archive(archive: Path) -> None:
    for name, digest in ARCHIVE.items():
        path = archive / name
        if not path.is_file() or sha256(path) != digest:
            raise Refused(f"{path}: missing or not the registered file (F.9 iii)")


def _archived_setting(text: str) -> Setting:
    """A setting as the archive wrote it, ``repr(Setting(...))``."""
    fields = dict(re.findall(r"(\w+)=('[^']*'|[^,)]+)", text))
    return Setting(
        int(fields["node"]),
        float(fields["frequency_hz"]),
        float(fields["amplitude_v"]),
        fields.get("waveform", "'sine'").strip("'"),
    )


def divergence_at(
    run: Run, readings: Sequence[Reading], part1_cal: Mapping[str, Any]
) -> dict[str, Any]:
    """F.9 (iii) for one session: the rule applied look by look on fixed
    readings (SS fits, part 1's calibration, the adaptive strategy) up to
    the look made with all of ``readings``; at that look every design's D
    under the registered minimisation and under the five-start one, and
    the setting each would choose next."""
    sc = run.scenario
    th = calibrate.thresholds(sc, part1_cal)
    decision = None
    for number, (_, found) in enumerate(followup.looks(list(readings)), start=1):
        fits = {c: fit(member(c), found, sc.nodes, sc.port) for c in sc.candidates}
        acceptance = {c: rule.accept(fits[c], found, sc.looks) for c in sc.candidates}
        decision = rule.decide(sc, fits, acceptance, found, th, number, adaptive=True)
        if decision.outcome is not None:
            return {"error": f"the session stopped at {len(found)} readings"}
    if decision is None or decision.discriminability is None:
        return {"error": "no D at the look that chose reading k"}
    top, rival = decision.top, decision.rival
    models = {c: rule.Model(member(c), fits[c].u) for c in (top, rival)}
    five = rule.discriminability(
        decision.n_left,
        models[top],
        models[rival],
        readings,
        sc,
        decision.larger_only,
        minimiser=minimum_misfit_multi_start,
    )
    registered = decision.discriminability
    return {
        "look": decision.look,
        "readings": len(readings),
        "top": top,
        "rival": rival,
        "registered": dict(registered.per_design),
        "five_start": dict(five.per_design),
        "design_registered": registered.design,
        "design_five_start": five.design,
        "next_registered": list(_next_setting(decision, readings, sc).key()),
        "next_five_start": list(
            rule.next_from_design(five, models[top], models[rival], sc).key()
        ),
        "next_rule": decision.next_rule,
    }


def _next_setting(decision: rule.Decision, readings: Sequence[Reading], sc) -> Setting:
    """The setting S3 measures next after ``decision`` (``select.Strategy``)."""
    if decision.next_rule == "design" and decision.next_setting is not None:
        return decision.next_setting
    return s1_unmeasured(sc, [r.setting for r in readings])


def divergence(ctx: Context, out: Path, runner: bool = True) -> dict[str, Any]:
    """F.9 (iii) on this environment from the archived readings of
    ``ctx.readings`` (mac on the recording platform, x86 on a runner of
    the x86-64 AVX-512 group)."""
    if ctx.archive is None:
        raise Refused(
            "divergence needs --archive (the archive's analysis/platform/archive)"
        )
    check_archive(ctx.archive)
    listing = archive_listing(ctx.archive)
    sessions = archived_sessions(listing)
    archived = {}
    with gzip.open(ctx.archive / ARCHIVED_READINGS[ctx.readings], "rt") as handle:
        for line in handle:
            row = json.loads(line)
            archived[(row["key"], row["strategy"], row["seed"])] = row
    runs = {r.key: r for r in (*controls.all_runs(), *comparison_runs(_ks(ctx)))}
    part1_cal = ctx.part1(calibrate.FILE)
    facts = platform_record()
    rows = []
    for s in sessions:
        row = archived[(s["run"], s["strategy"], s["seed"])]
        k = s["k"]
        readings = [
            Reading(_archived_setting(st), tuple(v), tuple(e))
            for st, v, e in zip(row["settings"], row["values"], row["ses"], strict=True)
        ][: k - 1]
        found = divergence_at(runs[s["run"]], readings, part1_cal)
        kth = list(_archived_setting(row["settings"][k - 1]).key())
        found["archived_kth_setting"] = kth
        found["reproduced"] = found.get("next_registered") == kth
        rows.append(s | found)
    record = ctx.header("divergence", readings=ctx.readings, job=ctx.job)
    if runner:  # a runner job records its platform
        write_json(
            out / "platform.json",
            facts | {"group": runner_group(facts), "job": ctx.job, "header": record},
        )
    report = record | {
        "group": runner_group(facts),
        "sessions": rows,
        "listed": len(sessions),
        "registered_count": ARCHIVED_SESSIONS,
    }
    write_json(out / f"divergence-{ctx.readings}.json", report)
    return {
        "status": COMPLETED if len(sessions) == ARCHIVED_SESSIONS else FAILED,
        "summary": {"listed": len(sessions), "registered": ARCHIVED_SESSIONS},
    }


def compute_divergence(ctx: Context) -> dict[str, Any]:
    """Step (9), F.9 (iii) on the recording platform with the Mac's
    readings."""
    ctx.readings = "mac"
    return divergence(ctx, ctx.work, runner=False)


def compute_divergences(ctx: Context) -> dict[str, Any]:
    """Step (9), F.9 (iii): the classes (a), (b), (c) of each session
    from the D of both environments under the registered minimisation,
    and whether the two choose the same design under each minimisation;
    "not examined" when no job of the x86-64 runner reached the AVX-512
    group within six attempts (``reach``, as F.9 ii reaches it). Not
    computed, and failed, when the recording platform's part is not
    recorded as completed (it lists the 38 sessions)."""
    report = ctx.header("divergences")
    if why := ctx.source("divergence"):
        report["not_computed"] = [why]
        write_json(ctx.work / "divergences.json", report)
        return _checked({}, {"divergences": [why]})
    mac = ctx.load("divergence-mac.json")
    x86_path = None
    if ctx.runners is not None:
        candidates = []
        for job in sorted(p for p in ctx.runners.glob("*") if p.is_dir()):
            candidate = job / "divergence-x86.json"
            if candidate.is_file():
                data = json.loads(candidate.read_text(encoding="utf-8"))
                candidates.append((job.name, data.get("job"), data.get("group")))
        found = reach(candidates)
        report["attempts"] = found["tried"]["linux-x86-64-avx512"]
        report["rejected_jobs"] = found["rejected"]
        if "linux-x86-64-avx512" in found["reached"]:
            name = found["reached"]["linux-x86-64-avx512"]["job"]
            x86_path = ctx.runners / name / "divergence-x86.json"
    if x86_path is None:
        report["result"] = "not examined"
        write_json(ctx.work / "divergences.json", report)
        return {"status": COMPLETED, "summary": {"result": "not examined"}}
    shutil.copyfile(x86_path, ctx.work / "divergence-x86.json")
    x86 = json.loads(x86_path.read_text(encoding="utf-8"))
    other = {(s["run"], s["strategy"], s["seed"]): s for s in x86["sessions"]}
    rows = []
    for s in mac["sessions"]:
        o = other.get((s["run"], s["strategy"], s["seed"]))
        row = {k: s[k] for k in ("run", "strategy", "seed", "k")}
        if o is None or "error" in s or "error" in o:
            row["class"] = None
            row["error"] = s.get("error") or (o or {}).get("error") or "missing"
        else:
            row["class"] = followup.divergence_class(s["registered"], o["registered"])
            row["reproduced"] = {"mac": s["reproduced"], "x86": o["reproduced"]}
            row["same_design"] = {
                "registered": s["design_registered"] == o["design_registered"],
                "five_start": s["design_five_start"] == o["design_five_start"],
            }
        rows.append(row)
    report["sessions"] = rows
    report["classes"] = {
        c: sum(1 for r in rows if r["class"] == c) for c in ("a", "b", "c")
    }
    write_json(ctx.work / "divergences.json", report)
    return {"status": COMPLETED, "summary": report["classes"]}


PARTS: tuple[Part, ...] = (
    Part("calibration", 3, compute_calibration, resumable=True),
    Part("identity", 4, compute_identity, resumable=True),
    Part("same-data-exploratory", 5, lambda c: same_data(c, "exploratory")),
    Part("same-data-confirmatory", 5, lambda c: same_data(c, "confirmatory")),
    Part(
        "runs-ss-confirmatory",
        6,
        lambda c: run_sessions(c, "ss-confirmatory", SS, "confirmatory"),
        resumable=True,
    ),
    Part(
        "runs-ms5-exploratory",
        6,
        lambda c: run_sessions(c, "ms5-exploratory", MS5, "exploratory"),
        needs_ms5_calibration=True,
        resumable=True,
    ),
    Part(
        "runs-ms5-confirmatory",
        6,
        lambda c: run_sessions(c, "ms5-confirmatory", MS5, "confirmatory"),
        needs_ms5_calibration=True,
        resumable=True,
    ),
    Part("primary", 7, compute_primary, needs_ms5_calibration=True),
    Part("secondary", 8, compute_secondary, needs_ms5_calibration=True),
    Part("environment", 9, compute_environment, runner=True),
    Part("divergence", 9, compute_divergence, runner=True),
    Part("environments", 9, compute_environments),
    Part("divergences", 9, compute_divergences),
)
BY_NAME = {p.name: p for p in PARTS}


# -- the manifest and the run of one part ----------------------------------------------


def load_manifest(results: Path) -> dict[str, Any]:
    path = results / MANIFEST
    if path.is_file():
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    return {
        "experiment": "The follow-up of F148 (Issue #647): multi-start least squares"
        " against the registered fit, under its own registration; post hoc (the"
        " method was conceived after the results of seeds 1 to 40 were seen).",
        "registration": FOLLOWUP_647_DIGEST,
        "registration_file": FOLLOWUP_647_FILE,
        "part1_registration": DIGEST,
        "provenance": "Computed by `python -m pbc.products.discovery_lab followup"
        " PART`, one part at a time in the order of the registration's F.10; each"
        " part's code, platform, and the digests of part 1's files before and after"
        " are recorded below.",
        "archive": "A file whose entry holds `archived` is a per-fit or"
        " per-reading row file, kept in the archive directory beside this"
        " manifest, never committed, and published by the owner with a DOI;"
        " `followup record-doi` records the DOI after checking every archived"
        " file against its SHA-256 and size. Every other file is committed"
        " beside this manifest.",
        "compressed": COMPRESSED_STATEMENT,
        "parts": [],
        "files": {},
    }


COMPRESSED_STATEMENT = (
    "A file whose entry holds `content_sha256` is committed gzip-compressed"
    " (`<name>.gz`, no file name, modification time 0, level 9; the owner's"
    " decision of 2026-12-04): `sha256` and `bytes` are the committed file's,"
    " `content_sha256` and `content_bytes` those of the JSON it decompresses"
    " to, exactly the bytes the part's writer produced."
)


def write_manifest(results: Path, data: Mapping[str, Any]) -> None:
    results.mkdir(parents=True, exist_ok=True)
    (results / MANIFEST).write_text(
        yaml.safe_dump(json.loads(json.dumps(data, default=_plain)), sort_keys=False),
        encoding="utf-8",
    )


def recorded(manifest: Mapping[str, Any]) -> dict[str, Mapping[str, Any]]:
    return {p["part"]: p for p in manifest.get("parts", [])}


def check_registration(root: Path) -> None:
    path = root / FOLLOWUP_647_FILE
    if not path.is_file() or sha256(path) != FOLLOWUP_647_DIGEST:
        raise Refused(f"{path}: not the frozen registration of the follow-up")


def admissible(
    part: Part, manifest: Mapping[str, Any], config: Config, results: Path
) -> None:
    """Refuse a part that may not run now (see the module's docstring)."""
    registered = (ROOT / RESULTS).resolve()
    if not config.registered and results.resolve() == registered:
        raise Refused(
            "only the registered configuration writes the registered directory"
        )
    done = recorded(manifest)
    if part.name in done:
        status = done[part.name]["status"]
        raise Refused(f"{part.name} is recorded ({status}); no part is repeated")
    in_order(part, manifest, results, config.root)


def converted(manifest: Mapping[str, Any]) -> set[str]:
    """The names of the files a recorded conversion compressed (``compress``)."""
    return {
        str(c["from"])
        for record in manifest.get("conversions") or []
        for c in record.get("converted") or []
    }


def limits_stop(manifest: Mapping[str, Any], results: Path, root: Path) -> str | None:
    """Why the limits rule still stops the orchestration (None: it does
    not). A part recorded above a limit stops every later part until the
    state the rule protects holds again: a recorded conversion exists for
    every file that was above a limit, and the committed files are within
    both limits now (``commit_limits``). No option overrides it."""
    done = recorded(manifest)
    over = [n for n, e in done.items() if not e.get("limits", {}).get("within", True)]
    if not over:
        return None
    done_names = converted(manifest)
    open_files = sorted(
        {
            name
            for n in over
            for name in done[n]["limits"].get("above") or []
            if Path(name).name not in done_names
        }
    )
    if open_files:
        return (
            f"{RULE_LIMITS} (after {', '.join(over)}; not converted:"
            f" {', '.join(open_files)})"
        )
    found = commit_limits(results, root, manifest)
    if not found["within"]:
        return (
            f"{RULE_LIMITS} (after {', '.join(over)}; now above:"
            f" {', '.join(found['above']) or 'the total'})"
        )
    return None


def in_order(
    part: Part, manifest: Mapping[str, Any], results: Path, root: Path
) -> None:
    """F.10's order: after a failed identity check no later part runs (A);
    a part above a limit stops every later part until ``limits_stop``
    lifts it; otherwise every earlier part must be recorded."""
    done = recorded(manifest)
    identity = done.get("identity")
    later = PARTS.index(part) > PARTS.index(BY_NAME["identity"])
    if later and identity is not None and identity.get("identity_failed"):
        raise Refused(RULE_A)
    if why := limits_stop(manifest, results, root):
        raise Refused(why)
    earlier = PARTS[: PARTS.index(part)]
    missing = [p.name for p in earlier if p.name not in done]
    if missing:
        raise Refused(
            f"{part.name} needs the earlier parts first: {', '.join(missing)}"
        )


def run_part(
    name: str,
    results: Path = RESULTS,
    config: Config = REGISTERED_CONFIG,
    log: Callable[[str], None] = print,
    out: Path | None = None,
    archive: Path | None = None,
    readings: str = "mac",
    runners: Path | None = None,
    runner: str | None = None,
    attempt: int | None = None,
) -> dict[str, Any]:
    """Run one part (``PARTS``). With ``out`` (a runner job: ``environment``
    or ``divergence`` only) the part writes there and records nothing; the
    job names its ``runner`` (``RUNNERS``) and its ``attempt`` on it, 1 to
    six (F.9 ii), which its files record."""
    if name not in BY_NAME:
        raise Refused(f"unknown part {name!r}; the parts: {', '.join(BY_NAME)}")
    part = BY_NAME[name]
    root = config.root
    if not results.is_absolute():
        results = root / results
    check_registration(root)
    before = part1_digests(root)
    if not part1_unchanged(before):
        raise Refused("a file of part 1 differs from its registered SHA-256 (F.11)")
    manifest = load_manifest(results)
    done = recorded(manifest)
    ms5_usable = bool(done.get("calibration", {}).get("ms5_usable", False))
    if out is not None:
        if not part.runner:
            raise Refused(f"{name} is not a runner part")
        if runner not in RUNNERS or attempt is None or not 1 <= attempt <= MAX_ATTEMPTS:
            raise Refused(
                f"a runner job names its runner ({', '.join(RUNNERS)}) and its"
                f" attempt, 1 to {MAX_ATTEMPTS} (F.9 ii)"
            )
        in_order(part, manifest, results, root)
        out.mkdir(parents=True, exist_ok=True)
        if any(out.iterdir()):
            raise Refused(f"{out} is not empty; no results file is overwritten")
        ctx = Context(config, results, out, log, archive, readings, runners, ms5_usable)
        ctx.done, ctx.job = done, {"runner": runner, "attempt": attempt}
        compute = environment if name == "environment" else divergence
        return compute(ctx, out)
    admissible(part, manifest, config, results)
    work = results / WORK / name
    if work.exists() and not part.resumable:
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    ctx = Context(config, results, work, log, archive, readings, runners, ms5_usable)
    ctx.done = done
    entry: dict[str, Any] = {"part": name, "step": part.step}
    started = time.perf_counter()
    entry["started"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if part.needs_ms5_calibration and not ms5_usable:
        outcome: dict[str, Any] = {"status": STOPPED, "reason": RULE_B}
    else:
        try:
            outcome = part.compute(ctx)
        except Refused:
            raise
        except Exception as error:  # a failure is a result (F.10)
            outcome = {
                "status": FAILED,
                "error": f"{type(error).__name__}: {error}",
                "traceback": traceback.format_exc(),
            }
            if name == "calibration":
                outcome["ms5_usable"] = False
            if name == "identity":
                outcome["identity_failed"] = True
    produced = sorted(p for p in work.iterdir() if p.is_file())
    clash = [
        p.name
        for p in produced
        if located(results, p.name).exists() or (results / p.name).exists()
    ]
    if clash:
        raise Refused(f"results files exist already: {', '.join(clash)}")
    after = part1_digests(root)
    entry |= outcome
    entry |= {
        "seconds": round(time.perf_counter() - started, 1),
        "code": _code_identity(),
        "commit": git_commit(root),
        "platform": _platform_summary(platform_record()),
        "configuration": config.record(),
        "calibration_digests": ctx.calibrations,
        "part1_before": before,
        "part1_after": after,
        "part1_unchanged": part1_unchanged(before) and part1_unchanged(after),
        "files": [located(results, p.name).name for p in produced],
    }
    for p in produced:
        target = located(results, p.name)
        if compressed_kind(p.name):
            fields = write_compressed(target, p.read_bytes())
            p.unlink()
            manifest["files"][target.name] = {
                "sha256": fields["sha256"],
                "bytes": fields["bytes"],
                "part": name,
                "content_sha256": fields["content_sha256"],
                "content_bytes": fields["content_bytes"],
            }
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        p.rename(target)
        manifest["files"][p.name] = {
            "sha256": sha256(target),
            "bytes": target.stat().st_size,
            "part": name,
        }
        if archived_kind(p.name):
            manifest["files"][p.name]["archived"] = None
    shutil.rmtree(work, ignore_errors=True)
    found = commit_limits(results, root, manifest)
    entry["limits"] = {
        "total": found["total"],
        "within": found["within"],
        "above": found["above"],
    }
    manifest["parts"].append(entry)
    write_manifest(results, manifest)
    log(f"{name}: {entry['status']} ({entry['seconds']} s)")
    if not found["within"]:
        log(f"{name}: {RULE_LIMITS}: {', '.join(found['above']) or 'the total'}")
    return entry


# -- the limits of the committed files and the archive's DOI ---------------------------


def _committed(location: Path, manifest: Mapping[str, Any] | None) -> list[Path]:
    """The files of a results location that are committed: every file
    directly in it but its manifest and the files it records as archived."""
    entries = (manifest or {}).get("files") or {}
    archived = {
        n for n, e in entries.items() if isinstance(e, dict) and "archived" in e
    }
    return sorted(
        p
        for p in location.iterdir()
        if p.is_file() and p.name != MANIFEST and p.name not in archived
    )


def commit_limits(
    results: Path = RESULTS,
    root: Path = ROOT,
    manifest: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """The size of every file meant for commit, against ADR 022 decision 8:
    the follow-up's committed files (``results``; its ``manifest``, or the
    one written there) with every other results location of every product
    under ``root`` (part 1's ``results/registered/`` included), at most
    ``FILE_LIMIT`` each and ``TOTAL_LIMIT`` in all; a manifest is not
    counted, as the committed-artifact check counts none. A report only:
    nothing is moved, split, or dropped."""
    if not results.is_absolute():
        results = root / results
    if manifest is None:
        manifest = load_manifest(results) if (results / MANIFEST).is_file() else {}
    locations: dict[Path, Mapping[str, Any] | None] = {}
    for location in sorted((root / PRODUCT.parent).glob("*/results/*")):
        if (
            location.is_dir()
            and RESULTS_LOCATION.fullmatch(location.name)
            and location.resolve() != results.resolve()
        ):
            other = location / MANIFEST
            locations[location] = (
                yaml.safe_load(other.read_text(encoding="utf-8"))
                if other.is_file()
                else None
            )
    if results.is_dir():
        locations[results] = manifest
    files: dict[str, int] = {}
    for location, data in locations.items():
        for path in _committed(location, data):
            try:
                shown = path.resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                shown = path.as_posix()
            files[shown] = path.stat().st_size
    above = [n for n, size in files.items() if size > FILE_LIMIT]
    total = sum(files.values())
    return {
        "file_limit": FILE_LIMIT,
        "total_limit": TOTAL_LIMIT,
        "files": files,
        "total": total,
        "above": above,
        "total_above": total > TOTAL_LIMIT,
        "within": not above and total <= TOTAL_LIMIT,
    }


def remaining_parts(done: Mapping[str, Mapping[str, Any]]) -> list[str]:
    """The parts that can still run: not recorded, and not stopped for good
    by a failed identity check (F.10 A)."""
    identity = done.get("identity")
    stopped = identity is not None and bool(identity.get("identity_failed"))
    after = PARTS.index(BY_NAME["identity"])
    return [
        p.name
        for p in PARTS
        if p.name not in done and not (stopped and PARTS.index(p) > after)
    ]


def record_doi(doi: str, results: Path = RESULTS, root: Path = ROOT) -> list[str]:
    """Record the archive's DOI in the entries of the archived files
    (``archived``), after every part has run and every archived file in the
    archive directory matches the SHA-256 and the size the manifest holds.
    Changes no other field. Refused: a DOI in another form, a part that can
    still run, no archived file, a DOI recorded already (no second DOI), a
    file missing or different. Returns the names of the archived files."""
    if not DOI.fullmatch(doi):
        raise Refused(f"{doi!r} is not a DOI of the form https://doi.org/10.<n>/...")
    if not results.is_absolute():
        results = root / results
    if not (results / MANIFEST).is_file():
        raise Refused(f"{results / MANIFEST}: no manifest")
    manifest = load_manifest(results)
    if waiting := remaining_parts(recorded(manifest)):
        raise Refused(
            "the archive is published after the last part; not yet recorded: "
            + ", ".join(waiting)
        )
    entries = {
        n: e
        for n, e in manifest["files"].items()
        if isinstance(e, dict) and "archived" in e
    }
    if not entries:
        raise Refused("the manifest names no archived file")
    if given := sorted({str(e["archived"]) for e in entries.values() if e["archived"]}):
        raise Refused(f"a DOI is recorded already ({', '.join(given)}); no second DOI")
    problems = []
    for name, entry in entries.items():
        path = results / ARCHIVE_DIRECTORY / name
        if not path.is_file():
            problems.append(f"{name}: missing from {path.parent}")
        elif path.stat().st_size != entry["bytes"]:
            problems.append(
                f"{name}: {path.stat().st_size} bytes, not {entry['bytes']}"
            )
        elif sha256(path) != entry["sha256"]:
            problems.append(f"{name}: its SHA-256 differs from the manifest's")
    if problems:
        raise Refused("the archive differs from the manifest: " + "; ".join(problems))
    for entry in entries.values():
        entry["archived"] = doi
    write_manifest(results, manifest)
    return sorted(entries)


def compress_files(results: Path = RESULTS, root: Path = ROOT) -> list[str]:
    """Convert the files of a compressed kind written plain before the
    owner's decision of 2026-12-04 (``COMPRESSED_KINDS``): for each plain
    file of such a kind beside the manifest, check it against the SHA-256
    and size the manifest holds, write ``<name>.gz`` (``write_compressed``),
    check that it decompresses to the same bytes, move the plain file's
    SHA-256 and size to the entry's ``content_sha256`` and
    ``content_bytes`` (the entry renamed to the committed file, its part
    kept), record the conversion in ``conversions`` (what, when, the code
    identity, the commit), write the manifest, and only then remove the
    plain files. Recomputes nothing and changes no other field; the parts'
    own records stay as written. Refused: no manifest, no plain file to
    convert, a file the manifest does not name or that differs from its
    entry, a compressed file that exists already. Returns the names
    converted."""
    if not results.is_absolute():
        results = root / results
    if not (results / MANIFEST).is_file():
        raise Refused(f"{results / MANIFEST}: no manifest")
    manifest = load_manifest(results)
    plain = sorted(
        p for p in results.iterdir() if p.is_file() and compressed_kind(p.name)
    )
    if not plain:
        raise Refused("no plain file of a compressed kind to convert")
    problems = []
    for path in plain:
        entry = manifest["files"].get(path.name)
        target = located(results, path.name)
        if not isinstance(entry, dict):
            problems.append(f"{path.name}: not named in the manifest")
        elif path.stat().st_size != entry.get("bytes"):
            problems.append(
                f"{path.name}: {path.stat().st_size} bytes, not {entry.get('bytes')}"
            )
        elif sha256(path) != entry.get("sha256"):
            problems.append(f"{path.name}: its SHA-256 differs from the manifest's")
        elif target.exists() or target.name in manifest["files"]:
            problems.append(f"{target.name}: exists already; nothing is overwritten")
    if problems:
        raise Refused("no file is converted: " + "; ".join(problems))
    converted_now = []
    written: list[Path] = []
    try:
        for path in plain:
            target = located(results, path.name)
            fields = write_compressed(target, path.read_bytes())
            written.append(target)
            old = manifest["files"][path.name]
            if (fields["content_sha256"], fields["content_bytes"]) != (
                old["sha256"],
                old["bytes"],
            ):
                raise Refused(f"{path.name}: changed while it was converted")
            converted_now.append(
                {"from": path.name, "to": target.name, "part": old.get("part")} | fields
            )
    except Exception:
        for target in written:
            target.unlink(missing_ok=True)
        raise
    files: dict[str, Any] = {}
    renamed = {c["from"]: c for c in converted_now}
    for key, entry in manifest["files"].items():
        if key in renamed:
            c = renamed[key]
            files[c["to"]] = {
                k: v for k, v in entry.items() if k not in ("sha256", "bytes")
            } | {
                "sha256": c["sha256"],
                "bytes": c["bytes"],
                "content_sha256": c["content_sha256"],
                "content_bytes": c["content_bytes"],
            }
        else:
            files[key] = entry
    manifest["files"] = files
    manifest.setdefault("conversions", []).append(
        {
            "converted": converted_now,
            "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "code": _code_identity(),
            "commit": git_commit(root),
            "statement": COMPRESSED_STATEMENT
            + " Converted by `followup compress` from the plain files the"
            " part wrote, checked against the manifest; nothing recomputed.",
        }
    )
    write_manifest(results, manifest)
    for path in plain:
        path.unlink()
    return [c["from"] for c in converted_now]


def main(argv: Sequence[str] | None = None) -> int:
    import argparse

    prog = "python -m pbc.products.discovery_lab followup"
    parser = argparse.ArgumentParser(prog=prog)
    add_arguments(parser)
    return run_from(parser.parse_args(argv))


def add_arguments(parser: Any) -> None:
    parser.add_argument("part", choices=[*BY_NAME, LIMITS, RECORD_DOI, COMPRESS])
    parser.add_argument("--doi", default=None)
    parser.add_argument("--results", type=Path, default=RESULTS)
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--archive", type=Path, default=None)
    parser.add_argument("--readings", choices=list(ARCHIVED_READINGS), default="mac")
    parser.add_argument("--runners", type=Path, default=None)
    parser.add_argument("--runner", choices=list(RUNNERS), default=None)
    parser.add_argument("--attempt", type=int, default=None)


def run_from(args: Any) -> int:
    if args.part == LIMITS:
        found = commit_limits(args.results)
        print(yaml.safe_dump(found, sort_keys=False), end="")
        if not found["within"]:
            print(RULE_LIMITS, file=sys.stderr)
        return 0 if found["within"] else 1
    try:
        if args.part == COMPRESS:
            names = compress_files(args.results)
            print(f"compressed {len(names)} files: {', '.join(names)}")
            return 0
        if args.part == RECORD_DOI:
            if args.doi is None:
                raise Refused("record-doi needs --doi https://doi.org/...")
            names = record_doi(args.doi, args.results)
            print(f"recorded {args.doi} for {len(names)} archived files")
            return 0
        entry = run_part(
            args.part,
            results=args.results,
            out=args.out,
            archive=args.archive,
            readings=args.readings,
            runners=args.runners,
            runner=args.runner,
            attempt=args.attempt,
        )
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2
    return 0 if entry.get("status") != FAILED else 1
