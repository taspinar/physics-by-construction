"""The slot counts of the roadmap, generated from the curriculum file and the lessons.

``docs/roadmap.md`` states how many core slots the reference curriculum has,
how many a lesson fills, how many are open, and how many lesson directories
the site holds (Issue #676, D2a). The numbers are never written by hand: they
sit between the markers ``<!-- generated: slot-counts -->`` and
``<!-- end generated: slot-counts -->``, computed from ``site/curriculum.yaml``
(:class:`pbc.authoring.path.Curriculum`) and the front matter of the lessons
(:func:`pbc.authoring.path.read_lessons`)::

    uv run python -m pbc.authoring.roadmap          # show what differs
    uv run python -m pbc.authoring.roadmap --write  # write the region

``--write`` replaces the region where it stands, or appends it to the end of
the roadmap when it has none; the markers may then be moved by hand to where
the region belongs, and the next ``--write`` keeps them there. The feature that
fills a slot runs it.

``tests/unit/test_roadmap_slot_counts.py`` fails when the region differs from
what the sources give, and when the roadmap has no region, except while it is
still the roadmap before the change cycle of D2b: one with no region and with
a section "State at the change cycle ...".
"""

import difflib
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from pbc.authoring.path import Curriculum, read_lessons

REPO_ROOT = Path(__file__).resolve().parents[3]
ROADMAP = Path("docs/roadmap.md")
SITE = Path("site")
REGION = "slot-counts"
_START = f"<!-- generated: {REGION} -->"
_END = f"<!-- end generated: {REGION} -->"
_WRITE = "uv run python -m pbc.authoring.roadmap --write"
# The heading of a dated state section of the roadmap before D2b's cycle.
_STATE_SECTION = re.compile(r"^## State at the change cycle ", re.MULTILINE)
_PATTERN = re.compile(
    rf"^{re.escape(_START)}\n(.*?)^{re.escape(_END)}$", re.DOTALL | re.MULTILINE
)


@dataclass(frozen=True)
class SlotCounts:
    """The counts of the reference curriculum's core slots and the lessons."""

    core: int
    filled: int
    lessons: int

    @property
    def open(self) -> int:
        return self.core - self.filled


def slot_counts(site: Path) -> SlotCounts:
    """Count the core slots, the core slots a lesson fills, and the lesson
    directories of the website project ``site``. Extension slots are not
    core slots (ADR 022 decision 2) and are not counted."""
    core = Curriculum.read(site).core
    lessons = read_lessons(site)
    filled_labels = {lesson.slot for lesson in lessons if lesson.slot}
    return SlotCounts(
        core=len(core),
        filled=sum(slot.label in filled_labels for slot in core),
        lessons=len(lessons),
    )


def region_body(counts: SlotCounts) -> str:
    """The generated lines: a table of the four numbers."""
    return "\n".join(
        [
            "| Count | Number |",
            "|---|---|",
            f"| Core slots of the reference curriculum | {counts.core} |",
            f"| Core slots filled by a lesson | {counts.filled} |",
            f"| Core slots open | {counts.open} |",
            f"| Lesson directories on the site | {counts.lessons} |",
        ]
    )


def region_text(text: str) -> str | None:
    """The body of the generated region of ``text``, or None when it has none."""
    match = _PATTERN.search(text)
    return match.group(1).rstrip("\n") if match else None


def with_region(text: str, body: str) -> str:
    """``text`` with its region replaced by ``body``; appended when absent."""
    block = f"{_START}\n{body}\n{_END}"
    if _PATTERN.search(text):
        return _PATTERN.sub(lambda _: block, text, count=1)
    return text.rstrip("\n") + "\n\n" + block + "\n"


def before_the_cycle(text: str) -> bool:
    """Whether ``text`` is still the roadmap before the change cycle of D2b:
    it has no region and still has a dated state section. Only then may the
    check of the counts skip."""
    return region_text(text) is None and bool(_STATE_SECTION.search(text))


def problems(text: str, counts: SlotCounts) -> list[str]:
    """What is wrong with the region of the roadmap ``text``."""
    current = region_text(text)
    if current is None:
        return [f"{ROADMAP}: no generated region {REGION!r}; run {_WRITE}"]
    body = region_body(counts)
    if current == body:
        return []
    diff = difflib.unified_diff(
        current.splitlines(), body.splitlines(), "roadmap", "sources", lineterm=""
    )
    return [
        f"{ROADMAP}: the slot counts differ from the sources (run {_WRITE}):\n"
        + "\n".join(diff)
    ]


def write(root: Path = REPO_ROOT, counts: SlotCounts | None = None) -> bool:
    """Write the region of the roadmap under ``root``, with the counts of its
    site unless ``counts`` are given; returns whether the roadmap changed."""
    path = Path(root) / ROADMAP
    text = path.read_text(encoding="utf-8")
    if counts is None:
        counts = slot_counts(Path(root) / SITE)
    new = with_region(text, region_body(counts))
    if new != text:
        path.write_text(new, encoding="utf-8")
    return new != text


def main(argv: list[str]) -> int:
    if argv not in ([], ["--write"]):
        print("usage: python -m pbc.authoring.roadmap [--write]", file=sys.stderr)
        return 2
    if argv == ["--write"]:
        if write():
            print(f"wrote {ROADMAP}")
        return 0
    text = (REPO_ROOT / ROADMAP).read_text(encoding="utf-8")
    if before_the_cycle(text):
        print(
            f"{ROADMAP} has no region {REGION!r} yet:"
            " it is the roadmap before the cycle"
        )
        return 0
    found = problems(text, slot_counts(REPO_ROOT / SITE))
    for problem in found:
        print(problem, file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
