"""The status lines of the decision records (Issue #676, D2a; findings P7/G4).

Every ADR begins its section "Status" with one status line in fixed words,
an accepted record names the date, the merge commit, and the pull request of
its acceptance, and so does each addendum, which until then says that the
merge of its pull request accepts it. "Accepted in part" is the word of a
record of which only the decisions named on the line of acceptance are
accepted (Issue #721); a proposed record has no such line. The index in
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
    r"|Superseded in part by .+|Accepted in part|Proposed, not accepted)"
)
DATE = r"(20[0-9]{2}-[0-9]{2}-[0-9]{2})"
MERGE = r"merge commit [0-9a-f]{7,40} of pull request #[0-9]+"
ACCEPTED = re.compile(
    rf"\*\*Accepted:\*\* (?:decisions [0-9 a-z,]+ )?(?:on )?{DATE}, {MERGE}"
)
NAMED = re.compile(r"\*\*Accepted:\*\* decisions? [0-9]+(?:, | and | to |[0-9])*")
ADDENDUM_HEADING = re.compile(
    r"^### Addendum[^\n]*\(Issue (#[0-9]+), ([0-9-]+)\)", re.M
)
ADDENDUM_STATUS = re.compile(
    rf"^\*\*Addendum[^*]*\(Issue (#[0-9]+), ([0-9-]+)\)[^*]*:\*\* "
    rf"(?:Accepted on {DATE}, {MERGE}\."
    r"|Proposed with Issue \1; accepted by the merge of its pull request with"
    r" the owner's approval of the exact commit\.)$",
    re.M,
)
WORD = {
    "Accepted": "Accepted",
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
    if status == "Accepted in part":
        return status
    return WORD[status.split(",")[0].split(" ")[0]]


def acceptance_problem(lines: list[str]) -> str | None:
    """What is wrong with the line of acceptance of a status section, given
    its status word."""
    accepted = [line for line in lines if line.startswith("**Accepted:**")]
    if lines[0] == "**Status:** Proposed, not accepted":
        return "a proposed record has a line of acceptance" if accepted else None
    if len(accepted) != 1:
        return f"{len(accepted)} lines of acceptance"
    if not ACCEPTED.match(accepted[0]):
        return f"not a line of acceptance: {accepted[0]}"
    if lines[0] == "**Status:** Accepted in part" and not NAMED.match(accepted[0]):
        return "accepted in part without the names of the accepted decisions"
    return None


def test_every_record_is_read():
    assert len(RECORDS) >= 23


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.name[:3])
def test_the_status_section_begins_with_one_status_line_in_fixed_words(path: Path):
    lines = status_section(path)
    assert STATUS.fullmatch(lines[0]), lines[0]
    assert sum(line.startswith("**Status:**") for line in lines) == 1


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.name[:3])
def test_an_accepted_record_names_the_merge_that_accepted_it(path: Path):
    assert acceptance_problem(status_section(path)) is None


ON = "2026-10-15, merge commit 5ff6273 of pull request #184"


@pytest.mark.parametrize(
    ("status", "accepted", "valid"),
    [
        ("Accepted in part", [f"decisions 7 and 8 only, on {ON}."], True),
        ("Accepted in part", [f"{ON}."], False),
        ("Accepted in part", ["decisions 7 and 8 only."], False),
        ("Accepted in part", [], False),
        ("Proposed, not accepted", [], True),
        ("Proposed, not accepted", [f"decisions 7 and 8 only, on {ON}."], False),
        ("Accepted", [f"{ON}."], True),
        ("Accepted", [], False),
    ],
)
def test_accepted_in_part_needs_the_names_of_the_accepted_decisions(
    status: str, accepted: list[str], valid: bool
):
    lines = [f"**Status:** {status}"] + [f"**Accepted:** {line}" for line in accepted]
    assert STATUS.fullmatch(lines[0])
    assert (acceptance_problem(lines) is None) == valid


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
        if status == "Proposed, not accepted":
            assert cell == status, (path.name, cell)
            continue
        assert cell.startswith(word(status) + ";"), (path.name, cell)
        accepted = ACCEPTED.match(
            next(
                line
                for line in status_section(path)
                if line.startswith("**Accepted:**")
            )
        )
        assert accepted and cell.endswith(accepted.group(1)), (path.name, cell)
