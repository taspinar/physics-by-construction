"""The completion audit: the class of every core slot, and what may be declared.

Every core slot of the reference curriculum is in exactly one of four classes:

- ``filled``: a published lesson names the slot in its front matter;
- ``gated``: a designated measured-data lab without a lesson, whose dataset
  gate recorded defer or reject. The dataset card says so: its ``decision``
  has that value and names the slot (``decision.slot``), and its dossier exists;
- ``removed``: the row of the slot in the roadmap's slot mapping says "Removed
  by requirements decision N", that decision names the slot, and
  ``site/curriculum.yaml`` no longer has it;
- ``outstanding``: everything else. A slot that was not scheduled, not
  started, or not finished is outstanding, never deferred.

The reference is the roadmap's two slot mappings, so that a slot that
disappears from the curriculum file without a decision is still counted. They
also say which slots are the designated labs, so that a lab that disappears is
still reported, as outstanding or as removed. No
list of classes is kept by hand. The audit reports four indicators apart
(Issue #151): the reconciliation, the coverage by published lessons, the
outcomes of the labs, and whether the curriculum is fully published. A gated
or removed slot is reconciled and never counted as published::

    uv run python -m pbc.authoring.completion                   # what differs
    uv run python -m pbc.authoring.completion --write           # write it
    uv run python -m pbc.authoring.completion --write --commit <sha>

It writes ``docs/reviews/f112/completion.json`` and the generated region of
``docs/release-readiness.md``, the only place that says "complete".
``--commit`` names the audited commit and is refused unless the sources
(:data:`SOURCES`) are those of that commit; without it the recorded commit
stays, and the record says whether the sources changed since.
``tests/unit/test_curriculum_completion.py`` fails when either file differs
from what the sources give.
"""

import csv
import json
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import NamedTuple

from pbc.authoring.evidence import read_claims
from pbc.authoring.path import Curriculum, Lesson, Slot, read_lessons
from pbc.data.card import load_cards, validate_card

REPO_ROOT = Path(__file__).resolve().parents[3]
SITE = Path("site")
REGISTRY = Path("data/registry")
ROADMAP = Path("docs/roadmap.md")
REQUIREMENTS = Path("docs/PROJECT_REQUIREMENTS.md")
REGISTER = Path("docs/reviews/f160-register/register.csv")
SUMMARY = Path("docs/reviews/f112/completion.json")
REPORT = Path("docs/release-readiness.md")
# What the classes are read from: the files that must be those of the audited
# commit. The register is no source of a class and closes its last row with
# the audit itself.
SOURCES = (
    "site/curriculum.yaml",
    "site/lessons",
    "data/registry",
    "docs/datasets",
    "docs/roadmap.md",
    "docs/PROJECT_REQUIREMENTS.md",
)

FILLED, GATED, REMOVED, OUTSTANDING = "filled", "gated", "removed", "outstanding"
CLASSES = (FILLED, GATED, REMOVED, OUTSTANDING)
LAB = "measured-data lab"
# The outcome of a gate that did not decide go, in the words of the report.
GATE_OUTCOMES = {"defer": "deferred", "reject": "rejected"}
LAB_OUTCOMES = ("published", "deferred", "rejected", REMOVED, OUTSTANDING)
# The states of a finding that leave nothing to do before the release.
SETTLED = {"closed", "deferred"}

_START = "<!-- generated: curriculum-completion -->"
_END = "<!-- end generated: curriculum-completion -->"
_REGION = re.compile(
    rf"^{re.escape(_START)}\n(.*?)^{re.escape(_END)}$", re.DOTALL | re.MULTILINE
)
_COMMAND = "uv run python -m pbc.authoring.completion --write"
_REMOVED = re.compile(r"\bRemoved by requirements decision (\d+)\b")
_DATA_CARD = re.compile(r"\bdata_card\(\s*[\"']([a-z0-9-]+)[\"']")
# The tables of the roadmap that hold the core slots: the heading of the
# mapping, the heading of the table, and the column of the label.
_TABLES = (
    ("## Slot mapping (change cycle `final-curriculum`)", "### Part A, ", 1),
    (
        "## Slot mapping (change cycle `final-curriculum`)",
        "### The Lean slot and the lessons beyond the baseline",
        0,
    ),
    (
        "## Slot mapping (change cycle `part-b-scientific-products-and-research`)",
        "### Part B core, ",
        0,
    ),
)


@dataclass(frozen=True)
class Gate:
    """The recorded defer or reject of the dataset gate of one lab."""

    dataset: str
    decision: str  # "defer" or "reject"
    dossier: str


class Reference(NamedTuple):
    """One core slot as the roadmap's slot mappings have it."""

    title: str
    status: str
    course: str = ""  # of a Part A slot
    lab: bool = False  # a designated measured-data lab


@dataclass(frozen=True)
class SlotRecord:
    """One core slot with its class and what shows it."""

    label: str
    title: str
    kind: str
    home: str
    slot_class: str
    lesson: str = ""  # the id of the lesson that fills it
    page: str = ""
    evidence: str = ""  # a dossier, or the decision that removed the slot


# --- The sources ---------------------------------------------------------------


def reference_slots(roadmap: str) -> dict[str, Reference]:
    """The core slots of the roadmap's slot mappings, by label. Only the
    table of Part A has the columns course and kind."""
    found: dict[str, Reference] = {}
    lines = roadmap.splitlines()
    for mapping, heading, column in _TABLES:
        inside = table = False
        rows = 0
        for line in lines:
            if line.startswith("## "):
                inside, table = line == mapping, False
            elif line.startswith("### "):
                table = inside and line.startswith(heading)
            elif table and line.startswith("|"):
                cells = [cell.strip() for cell in line.strip("|").split("|")]
                if not re.fullmatch(r"[A-Z]+[0-9]+", cells[column]):
                    continue
                label = cells[column]
                if label in found:
                    raise ValueError(f"{ROADMAP}: the slot {label} has two rows")
                part_a = column == 1
                found[label] = Reference(
                    title=cells[column + 1],
                    status=cells[-1],
                    course=cells[0] if part_a else "",
                    lab=part_a and cells[3].split(",")[0] == "lab",
                )
                rows += 1
        if not rows:
            raise ValueError(f"{ROADMAP}: no slots under {mapping!r}, {heading!r}")
    return found


def requirements_decisions(requirements: str) -> dict[int, str]:
    """The numbered decisions of the requirements, by number."""
    section = requirements.partition("\n## Major product decisions\n")[2]
    section = section.partition("\n## ")[0]
    parts = re.split(r"^(\d+)\. (?=\*\*)", section, flags=re.MULTILINE)
    return {int(n): text for n, text in zip(parts[1::2], parts[2::2], strict=True)}


def read_gates(
    cards: Mapping[str, dict], curriculum: Curriculum, root: Path
) -> dict[str, Gate]:
    """The labs whose dataset gate recorded defer or reject, by slot. A card
    that names a slot which is no lab, or whose dossier is missing, is an
    error: a class needs its evidence."""
    found: dict[str, Gate] = {}
    for name, card in cards.items():
        decision = card.get("decision") or {}
        label = decision.get("slot")
        if label is None or decision.get("value") not in GATE_OUTCOMES:
            continue
        slot = curriculum.slot(label)
        if slot is None or slot.kind != LAB:
            raise ValueError(f"the card {name} gates {label}, which is no lab")
        dossier = str(card.get("dossier") or "")
        if not dossier or not (root / dossier).is_file():
            raise ValueError(f"the slot {label} is gated by {name} without a dossier")
        found[label] = Gate(name, decision["value"], dossier)
    return found


def classify(
    curriculum: Curriculum,
    lessons: Sequence[Lesson],
    gates: Mapping[str, Gate],
    reference: Mapping[str, Reference],
    decisions: Mapping[int, str],
) -> tuple[SlotRecord, ...]:
    """The class of every core slot: those of the curriculum in its order,
    then those the roadmap has and the curriculum does not. A contradiction
    between the sources is an error, never a class."""
    by_slot = {lesson.slot: lesson for lesson in lessons if lesson.slot}
    records = []
    for slot in curriculum.core:
        if slot.label not in reference:
            raise ValueError(f"the core slot {slot.label} is not in {ROADMAP}")
        if (slot.kind == LAB) != reference[slot.label].lab:
            raise ValueError(
                f"{ROADMAP} and the curriculum differ on whether {slot.label} is a lab"
            )
        if _REMOVED.search(reference[slot.label].status):
            raise ValueError(
                f"{ROADMAP} says that {slot.label} was removed; the curriculum has it"
            )
        records.append(_of_the_curriculum(slot, by_slot, gates))
    present = {slot.label for slot in curriculum.core}
    for label, row in reference.items():
        if label in present:
            continue
        fields = (label, row.title, LAB if row.lab else "", row.course)
        removed = _REMOVED.search(row.status)
        if removed is None:
            records.append(SlotRecord(*fields, OUTSTANDING))
            continue
        number = int(removed.group(1))
        if not re.search(rf"\b{label}\b", decisions.get(number, "")):
            raise ValueError(
                f"{label} is said to be removed by requirements decision {number},"
                " which does not name it"
            )
        records.append(
            SlotRecord(*fields, REMOVED, evidence=f"{REQUIREMENTS}, decision {number}")
        )
    return tuple(records)


def _of_the_curriculum(
    slot: Slot, by_slot: Mapping[str, Lesson], gates: Mapping[str, Gate]
) -> SlotRecord:
    home = slot.course or slot.path or slot.strand
    fields = (slot.label, slot.title, slot.kind, home)
    lesson = by_slot.get(slot.label)
    if lesson is not None:
        return SlotRecord(*fields, FILLED, lesson.id, lesson.page)
    gate = gates.get(slot.label)
    if gate is not None:
        return SlotRecord(*fields, GATED, evidence=gate.dossier)
    return SlotRecord(*fields, OUTSTANDING)


def lessons_with_open_findings(
    rows: Sequence[Mapping[str, str]], lessons: Sequence[Lesson]
) -> set[str]:
    """The ids of the lessons that an open row of the F160 register names. An
    open row that names no lesson of the site counts against every lesson."""
    found: set[str] = set()
    for row in rows:
        if row["status"] in SETTLED:
            continue
        # A row names lessons as "strand/directory" or as "directory".
        names = {part.strip() for part in row["path"].split(";")}
        hit = {
            lesson.id
            for lesson in lessons
            if names
            & {Path(lesson.page).parts[2], "/".join(Path(lesson.page).parts[1:3])}
        }
        found |= hit or {lesson.id for lesson in lessons}
    return found


# --- The summary ---------------------------------------------------------------


def _count(numerator: int, denominator: int) -> dict[str, int]:
    return {"numerator": numerator, "denominator": denominator}


def indicators(
    records: Sequence[SlotRecord], unfinished: set[str], gates: Mapping[str, Gate]
) -> dict:
    """The four indicators of the Issue. ``unfinished`` holds the lessons with
    an open finding, which fill a slot and are not counted as covered."""
    classes = Counter(record.slot_class for record in records)
    classified = len(records) - classes[OUTSTANDING]
    required = len(records) - classes[REMOVED]
    covered = sum(
        r.slot_class == FILLED and r.lesson not in unfinished for r in records
    )
    outcomes = Counter(_lab_outcome(r, gates) for r in records if r.kind == LAB)
    return {
        "reconciliation": {
            **_count(classified, len(records)),
            "classes": {name: classes[name] for name in CLASSES},
            "reconciled": classes[OUTSTANDING] == 0,
        },
        "published_coverage": _count(covered, required),
        "labs": {
            "designated": sum(outcomes.values()),
            **{name: outcomes[name] for name in LAB_OUTCOMES},
        },
        "fully_published": covered == required,
    }


def _lab_outcome(record: SlotRecord, gates: Mapping[str, Gate]) -> str:
    if record.slot_class == FILLED:
        return "published"
    if record.slot_class == GATED:
        return GATE_OUTCOMES[gates[record.label].decision]
    return record.slot_class  # removed or outstanding


def declaration(found: Mapping) -> str:
    """What the audit may declare. "Complete" is written only when no slot is
    outstanding, and "fully published" only when every required slot has a
    lesson without an open finding."""
    reconciliation = found["reconciliation"]
    coverage = found["published_coverage"]
    outstanding = reconciliation["classes"][OUTSTANDING]
    if outstanding:
        return (
            f"This is a status report. {outstanding} of"
            f" {reconciliation['denominator']} core slots are outstanding."
        )
    if found["fully_published"]:
        return (
            "The reference curriculum is complete and fully published: every core"
            " slot has a published lesson."
        )
    return (
        "The reference curriculum is complete: no core slot is outstanding. It is"
        f" not fully published: {coverage['numerator']} of"
        f" {coverage['denominator']} required slots have a published lesson without"
        " an open finding."
    )


def lab_records(
    root: Path,
    records: Sequence[SlotRecord],
    gates: Mapping[str, Gate],
    cards: Mapping[str, dict],
) -> list[dict]:
    """The designated labs with their outcome and, for a published one, every
    dataset its page shows: the card, the licence, the source, the dossier,
    and how many claims of the lesson name the dataset as their evidence."""
    found = []
    for record in records:
        if record.kind != LAB:
            continue
        datasets = []
        if record.page:
            text = (root / SITE / record.page).read_text(encoding="utf-8")
            claims = read_claims(record.page, text)
            for name in dict.fromkeys(_DATA_CARD.findall(text)):
                card = cards.get(name, {})
                source = card.get("source") or {}
                datasets.append(
                    {
                        "id": name,
                        "card": f"{REGISTRY}/{name}.yaml",
                        "decision": (card.get("decision") or {}).get("value"),
                        "dossier": card.get("dossier"),
                        "licence": (card.get("rights") or {}).get("licence"),
                        "source": source.get("url"),
                        "claims": sum(name in claim.evidence for claim in claims),
                    }
                )
        elif record.label in gates:
            gate = gates[record.label]
            datasets.append(
                {
                    "id": gate.dataset,
                    "card": f"{REGISTRY}/{gate.dataset}.yaml",
                    "decision": gate.decision,
                    "dossier": gate.dossier,
                }
            )
        found.append(
            {
                "slot": record.label,
                "outcome": _lab_outcome(record, gates),
                "lesson": record.lesson,
                "datasets": datasets,
            }
        )
    return found


def lab_problems(
    root: Path, labs: Sequence[Mapping], cards: Mapping[str, dict]
) -> list[str]:
    """What a published lab lacks: a dataset, a valid card with a go, its
    dossier, or a claim that names the dataset as evidence."""
    found = []
    for lab in labs:
        if lab["outcome"] != "published":
            continue
        slot = lab["slot"]
        if not lab["datasets"]:
            found.append(f"{slot}: the page shows no data card")
        for dataset in lab["datasets"]:
            name = dataset["id"]
            if name not in cards:
                found.append(f"{slot}: no card {name}")
                continue
            found += [f"{slot}: {name}: {p}" for p in validate_card(cards[name], name)]
            if dataset["decision"] != "go":
                found.append(f"{slot}: {name} has no go decision")
            if not dataset["dossier"] or not (root / dataset["dossier"]).is_file():
                found.append(f"{slot}: {name} has no dossier")
        if lab["datasets"] and not any(d["claims"] for d in lab["datasets"]):
            found.append(f"{slot}: no claim of the lesson names a dataset")
    return found


def summary(root: Path, commit: str, sources: str) -> dict:
    """The machine-readable summary of the site under ``root``. ``commit`` and
    ``sources`` are recorded as given (:func:`write`)."""
    curriculum = Curriculum.read(root / SITE)
    lessons = read_lessons(root / SITE)
    cards = load_cards(root / REGISTRY)
    gates = read_gates(cards, curriculum, root)
    records = classify(
        curriculum,
        lessons,
        gates,
        reference_slots((root / ROADMAP).read_text(encoding="utf-8")),
        requirements_decisions((root / REQUIREMENTS).read_text(encoding="utf-8")),
    )
    with (root / REGISTER).open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    unfinished = lessons_with_open_findings(rows, lessons)
    labs = lab_records(root, records, gates, cards)
    if missing := lab_problems(root, labs, cards):
        raise ValueError("the evidence of the labs:\n" + "\n".join(missing))
    found = indicators(records, unfinished, gates)
    by_slot = {lesson.slot: lesson for lesson in lessons if lesson.slot}
    return {
        "audited_commit": commit,
        "sources": sources,
        "declaration": declaration(found),
        "indicators": found,
        "slots": [
            {key: value for key, value in asdict(record).items() if value != ""}
            for record in records
        ],
        "labs": labs,
        "extension_slots": [
            {
                "label": slot.label,
                "path": slot.path,
                "state": "published" if slot.label in by_slot else "open, optional",
                "lesson": by_slot[slot.label].id if slot.label in by_slot else None,
            }
            for slot in curriculum.slots
            if slot.extension
        ],
        "lessons": {
            "directories": len(lessons),
            "without_a_slot": [lesson.id for lesson in lessons if not lesson.slot],
            "with_open_findings": sorted(unfinished),
        },
    }


# --- The two files -------------------------------------------------------------


def region_body(found: Mapping) -> str:
    """The generated region of the report."""
    numbers = found["indicators"]
    reconciliation, labs = numbers["reconciliation"], numbers["labs"]
    classes, coverage = reconciliation["classes"], numbers["published_coverage"]
    extensions = found["extension_slots"]
    published = sum(slot["state"] == "published" for slot in extensions)

    def of(count: Mapping) -> str:
        return f"{count['numerator']} of {count['denominator']}"

    return "\n".join(
        [
            f"**{found['declaration']}**",
            "",
            f"Audited commit: `{found['audited_commit']}`; the sources are"
            f" {found['sources']}.",
            "",
            "| Indicator | Result |",
            "|---|---|",
            "| 1. Core slots with a class other than outstanding |"
            f" {of(reconciliation)} |",
            *(f"| Class: {name} | {classes[name]} |" for name in CLASSES),
            "| 2. Required core slots with a published lesson and no open finding"
            f" | {of(coverage)} |",
            f"| 3. Designated labs: {', '.join(LAB_OUTCOMES)} |"
            f" {', '.join(str(labs[name]) for name in LAB_OUTCOMES)}"
            f" (of {labs['designated']}) |",
            "| 4. Fully published curriculum |"
            f" {'yes' if numbers['fully_published'] else 'no'} |",
            "| Outside the core: extension slots with a lesson |"
            f" {published} of {len(extensions)} |",
            "| Outside the core: lessons without a slot |"
            f" {len(found['lessons']['without_a_slot'])} |",
            f"| Lesson directories | {found['lessons']['directories']} |",
        ]
    )


def region_text(text: str) -> str | None:
    """The body of the generated region of the report, or None without one."""
    match = _REGION.search(text)
    return match.group(1).rstrip("\n") if match else None


def serialised(found: Mapping) -> str:
    return json.dumps(found, indent=2, ensure_ascii=False) + "\n"


def problems(root: Path = REPO_ROOT) -> list[str]:
    """What differs between the two files and what the sources give. The
    commit and the state of the sources are those the record names."""
    path = root / SUMMARY
    if not path.is_file():
        return [f"{SUMMARY} is missing; run {_COMMAND} --commit <sha>"]
    recorded = json.loads(path.read_text(encoding="utf-8"))
    found = summary(root, recorded["audited_commit"], recorded["sources"])
    out = []
    if recorded != found:
        keys = [key for key in found if recorded.get(key) != found[key]]
        out.append(f"{SUMMARY}: {', '.join(keys)} differ from the sources; {_COMMAND}")
    if region_text((root / REPORT).read_text(encoding="utf-8")) != region_body(found):
        out.append(f"{REPORT}: the generated region differs; run {_COMMAND}")
    return out


def _changed_since(root: Path, commit: str) -> bool:
    """Whether a source differs between ``commit`` and the working tree, a
    file that Git does not track yet included."""
    diff = subprocess.run(
        ["git", "diff", "--quiet", commit, "--", *SOURCES], cwd=root, check=False
    )
    if diff.returncode not in (0, 1):
        raise ValueError(f"git cannot compare the sources with {commit}")
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "--", *SOURCES],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return diff.returncode == 1 or bool(untracked.strip())


def write(root: Path = REPO_ROOT, commit: str | None = None) -> None:
    """Write both files; ``commit`` makes it the audit of that commit."""
    if commit is None:
        recorded = json.loads((root / SUMMARY).read_text(encoding="utf-8"))
        sha = recorded["audited_commit"]
    else:
        sha = subprocess.run(
            ["git", "rev-parse", "--verify", f"{commit}^{{commit}}"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    changed = _changed_since(root, sha)
    if commit is not None and changed:
        raise ValueError(f"the sources are not those of {sha}; nothing was written")
    state = "changed since that commit" if changed else "those of that commit"
    report = (root / REPORT).read_text(encoding="utf-8")
    if region_text(report) is None:
        raise ValueError(f"{REPORT} has no region {_START}")
    found = summary(root, sha, state)
    (root / SUMMARY).parent.mkdir(parents=True, exist_ok=True)
    (root / SUMMARY).write_text(serialised(found), encoding="utf-8")
    block = f"{_START}\n{region_body(found)}\n{_END}"
    (root / REPORT).write_text(
        _REGION.sub(lambda _: block, report, count=1), encoding="utf-8"
    )


def main(argv: list[str]) -> int:
    try:
        if argv == []:
            found = problems()
            print("\n".join(found) or "the audit agrees with the sources")
            return 1 if found else 0
        if argv == ["--write"] or (
            len(argv) == 3 and argv[:2] == ["--write", "--commit"]
        ):
            write(commit=argv[2] if len(argv) == 3 else None)
            print(f"wrote {SUMMARY} and the region of {REPORT}")
            return 0
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(
        "usage: python -m pbc.authoring.completion [--write [--commit <sha>]]",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
