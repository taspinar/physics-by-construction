"""The status lines of the decision records (Issue #676, D2a; findings P7/G4).

Every ADR begins its section "Status" with one status line in fixed words,
an accepted record names the date, the merge commit, and the pull request of
its acceptance, and so does each addendum. The index in
``docs/decisions/README.md`` repeats the status word and the date. Whether a
date belongs to the commit it names is not recomputed from Git here (CI does
not depend on the full history); the pull request that wrote the lines lists
the commands."""

import re
from pathlib import Path

import pytest
from support.paths import REPO_ROOT

DECISIONS = REPO_ROOT / "docs" / "decisions"
RECORDS = sorted(DECISIONS.glob("[0-9][0-9][0-9]-*.md"))
STATUS = re.compile(
    r"\*\*Status:\*\* (Accepted|Accepted, amended by .+"
    r"|Superseded in part by .+|Proposed, not accepted)"
)
DATE = r"(20[0-9]{2}-[0-9]{2}-[0-9]{2})"
MERGE = r"merge commit [0-9a-f]{7,40} of pull request #[0-9]+"
ACCEPTED = re.compile(
    rf"\*\*Accepted:\*\* (?:decisions [0-9 a-z,]+ )?(?:on )?{DATE}, {MERGE}"
)
ADDENDUM_HEADING = re.compile(
    r"^### Addendum[^\n]*\(Issue (#[0-9]+), ([0-9-]+)\)", re.M
)
ADDENDUM_STATUS = re.compile(
    rf"^\*\*Addendum[^*]*\(Issue (#[0-9]+), ([0-9-]+)\)[^*]*:\*\* Accepted on {DATE},"
    rf" {MERGE}\.$",
    re.M,
)
WORD = {
    "Accepted": "Accepted",
    "Accepted, amended": "Accepted, amended",
    "Superseded": "Superseded in part",
    "Proposed": "Proposed, not accepted",
}


def status_section(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    start = text.index("\n## Status\n") + len("\n## Status\n")
    end = text.index("\n## ", start)
    return [line for line in text[start:end].splitlines() if line.strip()]


def word(status: str) -> str:
    """The status word of a status line, as the index states it."""
    if status.startswith("Accepted, amended"):
        return "Accepted, amended"
    return WORD[status.split(",")[0].split(" ")[0]]


def test_every_record_is_read():
    assert len(RECORDS) >= 23


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.name[:3])
def test_the_status_section_begins_with_one_status_line_in_fixed_words(path: Path):
    lines = status_section(path)
    assert STATUS.fullmatch(lines[0]), lines[0]
    assert sum(line.startswith("**Status:**") for line in lines) == 1


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.name[:3])
def test_an_accepted_record_names_the_merge_that_accepted_it(path: Path):
    lines = status_section(path)
    accepted = [line for line in lines if line.startswith("**Accepted:**")]
    assert len(accepted) == 1, "one line of acceptance"
    assert ACCEPTED.match(accepted[0]), accepted[0]
    if lines[0] == "**Status:** Proposed, not accepted":
        # Accepted in part only: the line names the decisions.
        assert accepted[0].startswith("**Accepted:** decisions ")


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.name[:3])
def test_every_addendum_has_its_own_status_line(path: Path):
    text = path.read_text(encoding="utf-8")
    headed = ADDENDUM_HEADING.findall(text)
    in_status = ADDENDUM_STATUS.findall("\n".join(status_section(path)))
    assert [(issue, day) for issue, day, _ in in_status] == headed


def test_the_index_repeats_the_status_word_and_the_date_of_every_record():
    index = (DECISIONS / "README.md").read_text(encoding="utf-8")
    for path in RECORDS:
        row = re.search(
            rf"^\| \[{path.name[:3]}\]\({re.escape(path.name)}\) \| ([^|]+) \|",
            index,
            re.M,
        )
        assert row, f"no row of {path.name}"
        cell = row.group(1)
        status = status_section(path)[0].removeprefix("**Status:** ")
        assert cell.startswith(word(status) + ";"), (path.name, cell)
        accepted = ACCEPTED.match(
            next(
                line
                for line in status_section(path)
                if line.startswith("**Accepted:**")
            )
        )
        assert accepted and cell.endswith(accepted.group(1)), (path.name, cell)
