"""The origin of a replay fixture's messages, from the registry of origins.

Issue #707, the owner's decision of 2026-12-09 (three categories):

- ``authored``: an authored example, written, composed, or illustrative, or
  one for which it cannot be established sufficiently that it comes from a
  real model session;
- ``session``: real model messages generated during a Claude Code session,
  in which the model was led through the loop of the lesson or its harness
  and responded to the intermediate results;
- ``provider``: a model run made through a provider API by the described
  protocol.

The fixture files do not change, so the origin of each one is recorded in
one registry beside them, ``site/agent-origins.yaml``, keyed by the
fixture's path, with what the project's records show of how it came about
and the sources the classification rests on. A page names the origin the
registry gives, never a default and never the wording of the ``model`` field
alone: a fixture a page shows without an entry fails the build. Each entry
holds the digest of its fixture's content (``content_digest``), by which a
page's replayed recording finds its entry without reading any other file;
the unit tests check every digest against its fixture and that every fixture
of a lesson has an entry. The ``model`` field still has to agree with the
entry: a fixture that says it was written in a Claude Code session is never
a provider run, and one that records a model identifier alone never a
session.

A module of its own, outside ``pbc.agents``: the agent package reads and
writes no file but a replay fixture (ADR 004, ``tests/unit/test_agents_boundary.py``),
and ``pbc/agents/replay.py`` is part of the frozen identity of the testbench's
candidate.
"""

import dataclasses
import hashlib
import json
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import yaml

from pbc.agents.replay import Recording

AUTHORED = "authored"
SESSION = "session"
PROVIDER = "provider"
CATEGORIES = (PROVIDER, SESSION, AUTHORED)
# The registry of the origins of every fixture a page shows.
REGISTRY = Path(__file__).resolve().parents[2] / "site" / "agent-origins.yaml"
REGISTRY_FORMAT = 1
ANSWERS = ("yes", "no", "unknown")
# A task whose tools return only an acknowledgement (a submitted claim, an
# answer recorded) offers the model no intermediate result to respond to.
NONE_OFFERED = "none offered"
# The fields of an entry, beside its category, and the answers they take.
_ANSWERED = ("model_generated", "responded_to_results", "results_by_harness")
_TEXTS = ("environment", "steering", "limits", "note", "content")
_FIELDS = frozenset({"category", *_ANSWERED, *_TEXTS, "sources"})

_MODEL = r"(?P<model>[A-Za-z0-9][\w.:/-]*)"
# The two ways the fixtures written in a Claude Code session name it.
_SESSION_FORMS = (
    re.compile(rf"{_MODEL} in a Claude Code session"),
    re.compile(
        rf"{_MODEL} \(run by Claude Code in a session, not through a provider API\)"
    ),
)
# What ``save_recording`` writes for a live run: the provider's model identifier.
_PROVIDER_FORM = re.compile(_MODEL)


@dataclass(frozen=True)
class Origin:
    """Where the messages of a fixture come from (the registry's entry)."""

    category: str  # AUTHORED, SESSION, or PROVIDER
    model: str  # the model identifier, without the words on the origin
    recorded: str  # the date the fixture records
    note: str  # the sentence a page shows on how the fixture came about
    fixture: str = ""  # the fixture's path in the repository

    @property
    def authored(self) -> bool:
        return self.category == AUTHORED


@dataclass(frozen=True)
class Entry:
    """One entry of the registry: the record of the origin check."""

    fixture: str  # the fixture's path from the repository's root
    category: str
    content: str  # content_digest of the fixture
    environment: str
    model_generated: str  # yes, no, or unknown
    responded_to_results: str
    results_by_harness: str
    steering: str  # known human steering, selection, or rewriting
    limits: str  # the relevant limits, and what the record lacks
    note: str  # the sentence a page shows
    sources: tuple[str, ...]  # what the classification rests on


def content_digest(recording: Recording) -> str:
    """The first sixteen hexadecimal digits of the SHA-256 of ``recording``'s
    content, independent of how its file is laid out."""
    text = json.dumps(dataclasses.asdict(recording), sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def model_of(recording: Recording) -> tuple[str, str]:
    """The model identifier of ``recording`` and the form its ``model`` field
    takes: ``session`` (written in a Claude Code session), ``provider`` (the
    identifier alone, as ``save_recording`` writes a live run), or
    ``placeholder``. Any other text is an error."""
    if recording.placeholder:
        return recording.model, "placeholder"
    for form in _SESSION_FORMS:
        found = form.fullmatch(recording.model)
        if found:
            return found["model"], SESSION
    if _PROVIDER_FORM.fullmatch(recording.model):
        return recording.model, PROVIDER
    raise ValueError(
        f"the model field {recording.model!r} names no origin: a provider"
        " run records the model identifier alone, a Claude Code session"
        " '<model> in a Claude Code session'"
    )


def _words(text: str) -> str:
    return " ".join(text.split())


def _entry(key: str, raw: object, name: str) -> Entry:
    def fail(problem: str) -> ValueError:
        return ValueError(f"{name}, {key}: {problem}")

    if not isinstance(raw, dict):
        raise fail("the entry is not a mapping")
    if set(raw) != _FIELDS:
        raise fail(f"the entry needs exactly the fields {sorted(_FIELDS)}")
    category = raw["category"]
    if category not in CATEGORIES:
        raise fail(f"the category {category!r} is none of {CATEGORIES}")
    for field in _ANSWERED:
        allowed = (
            (*ANSWERS, NONE_OFFERED) if field == "responded_to_results" else ANSWERS
        )
        if raw[field] not in allowed:
            raise fail(f"{field} is none of {allowed}")
    for field in _TEXTS:
        if not isinstance(raw[field], str) or not raw[field].strip():
            raise fail(f"{field} is not a text")
    sources = raw["sources"]
    if (
        not isinstance(sources, list)
        or not sources
        or not all(isinstance(s, str) and s.strip() for s in sources)
    ):
        raise fail("sources is not a list of texts")
    # A category is only as strong as what the record shows.
    if category in (SESSION, PROVIDER) and raw["model_generated"] != "yes":
        raise fail(f"a {category} run needs model_generated: yes")
    if category == SESSION and raw["responded_to_results"] not in (
        "yes",
        NONE_OFFERED,
    ):
        raise fail(
            f"a session run needs responded_to_results: yes (or {NONE_OFFERED!r})"
        )
    return Entry(
        fixture=key,
        category=category,
        content=raw["content"].strip(),
        environment=_words(raw["environment"]),
        model_generated=raw["model_generated"],
        responded_to_results=raw["responded_to_results"],
        results_by_harness=raw["results_by_harness"],
        steering=_words(raw["steering"]),
        limits=_words(raw["limits"]),
        note=_words(raw["note"]),
        sources=tuple(_words(s) for s in sources),
    )


def registry(path: Path | None = None) -> dict[str, Entry]:
    """Every entry of the registry (``REGISTRY`` unless ``path`` is given),
    keyed by the fixture's path from the repository's root. A malformed
    entry fails, and so do two entries with the same content."""
    return _read(path or REGISTRY)


@cache
def _read(path: Path) -> dict[str, Entry]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != REGISTRY_FORMAT:
        raise ValueError(f"{path.name}: format is not {REGISTRY_FORMAT}")
    fixtures = data.get("fixtures")
    if set(data) != {"format", "fixtures"} or not isinstance(fixtures, dict):
        raise ValueError(f"{path.name}: needs exactly format and fixtures")
    entries = {key: _entry(key, raw, path.name) for key, raw in fixtures.items()}
    contents = [entry.content for entry in entries.values()]
    if len(set(contents)) != len(contents):
        raise ValueError(f"{path.name}: two entries name the same content")
    return entries


def check_entry(entry: Entry, recording: Recording) -> Origin:
    """The origin ``entry`` gives ``recording``, after checking that it
    describes it: the same content, and a ``model`` field that agrees with
    the category."""
    if content_digest(recording) != entry.content:
        raise ValueError(
            f"{entry.fixture}: the fixture's content is not the one its entry"
            f" was written for ({content_digest(recording)}, not {entry.content})"
        )
    model, form = model_of(recording)
    if entry.category == SESSION and form != SESSION:
        raise ValueError(
            f"{entry.fixture}: the fixture does not say it was made in a"
            " Claude Code session"
        )
    if entry.category == PROVIDER and form != PROVIDER:
        raise ValueError(
            f"{entry.fixture}: the fixture does not record a run through a provider API"
        )
    return Origin(
        category=entry.category,
        model=model,
        recorded=recording.recorded,
        note=entry.note,
        fixture=entry.fixture,
    )


def entry_for(key: str, path: Path | None = None) -> Entry:
    """The entry of the fixture at ``key`` (its path from the repository's
    root); a fixture without one fails."""
    entry = registry(path).get(key)
    if entry is None:
        raise KeyError(
            f"{key} has no entry in {(path or REGISTRY).name}: record its origin there"
            " (docs/authoring.md, 'Agent lessons')"
        )
    return entry


def origin(recording: Recording, path: Path | None = None) -> Origin:
    """The registered origin of ``recording``, found by its content (a page
    replays a fixture it loaded itself). A recording that is no registered
    fixture fails the build."""
    digest = content_digest(recording)
    found = [e for e in registry(path).values() if e.content == digest]
    if not found:
        raise KeyError(
            f"the recording of {recording.model!r} ({recording.recorded}) is no"
            f" fixture of {(path or REGISTRY).name}: record its origin there,"
            " with the"
            f" content {digest}"
        )
    return check_entry(found[0], recording)


def recording_origin(
    recordings: Sequence[Recording], path: Path | None = None
) -> Origin:
    """The origin of one closed recording of runs through a provider's API
    (Issue #763): its registered runs, at least one, stand for the whole.
    Every run of it has to record the same provider model and the same date
    as they do, so that no other run is counted among them."""
    known = {entry.content for entry in registry(path).values()}
    registered = [origin(r, path) for r in recordings if content_digest(r) in known]
    if not registered:
        raise KeyError(
            "no run of the closed recording has an entry in"
            f" {(path or REGISTRY).name}: record the origin of one there"
        )
    first = registered[0]
    for found in registered:
        if found.category != PROVIDER:
            raise ValueError(
                f"{found.fixture}: a closed recording holds provider runs only,"
                f" not {found.category!r}"
            )
    for recording in recordings:
        model, form = model_of(recording)
        if (model, form, recording.recorded) != (first.model, PROVIDER, first.recorded):
            raise ValueError(
                f"a run of {recording.model!r} ({recording.recorded}) is not of"
                f" the closed recording of {first.model!r} ({first.recorded})"
            )
    return first
