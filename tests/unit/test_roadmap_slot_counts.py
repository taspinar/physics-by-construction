"""The slot counts of the roadmap, generated from the curriculum file (Issue #676, D2a).

The roadmap's region ``slot-counts`` is checked against the counts that
``site/curriculum.yaml`` and the lessons' front matter give. The check skips
only while the roadmap is the one before the change cycle of D2b (no region,
and a section "State at the change cycle ..."); from the cycle's pull request
on, a roadmap without the region fails, and so does a region whose counts do
not match."""

from pathlib import Path

import pytest
import yaml
from support.paths import REPO_ROOT, SITE_SOURCE

from pbc.authoring import roadmap
from pbc.authoring.roadmap import SlotCounts

ROADMAP = REPO_ROOT / "docs" / "roadmap.md"
COUNTS = SlotCounts(core=116, filled=114, lessons=125)
STATE = "## State at the change cycle `physics-next-phase`\n\nText.\n"


@pytest.fixture(scope="module")
def counts() -> SlotCounts:
    """The counts of the repository's site, read once: reading every
    lesson's front matter is the slow part."""
    return roadmap.slot_counts(SITE_SOURCE)


def test_the_roadmap_states_the_counts_of_the_sources(counts: SlotCounts):
    text = ROADMAP.read_text(encoding="utf-8")
    if roadmap.before_the_cycle(text):
        pytest.skip(
            "the roadmap before the change cycle of D2b: no region yet, and"
            " its dated state sections are still in it"
        )
    assert roadmap.problems(text, counts) == []


def test_the_counts_are_those_of_the_curriculum_file_and_the_lessons(
    counts: SlotCounts,
):
    data = yaml.safe_load((SITE_SOURCE / "curriculum.yaml").read_text("utf-8"))
    core = [slot for slot in data["slots"] if not slot.get("extension", False)]
    assert counts.core == len(core)
    pages = list((SITE_SOURCE / "lessons").glob("*/*/index.qmd"))
    assert counts.lessons == len(pages)
    assert 0 <= counts.filled <= counts.core
    assert counts.open == counts.core - counts.filled


def test_a_roadmap_before_the_cycle_is_recognised_and_nothing_else():
    assert roadmap.before_the_cycle("# Roadmap\n\n" + STATE)
    # Without the state sections the region is required.
    assert not roadmap.before_the_cycle("# Roadmap\n\nThe current state.\n")
    # A region present is checked, state sections or not.
    with_region = roadmap.with_region("# Roadmap\n\n" + STATE, "x")
    assert not roadmap.before_the_cycle(with_region)


def test_a_roadmap_without_the_region_fails():
    found = roadmap.problems("# Roadmap\n\nThe current state.\n", COUNTS)
    assert len(found) == 1 and "no generated region" in found[0]


def test_a_region_with_other_counts_fails_and_the_written_one_passes():
    text = roadmap.with_region("# Roadmap\n", roadmap.region_body(COUNTS))
    assert roadmap.problems(text, COUNTS) == []
    other = SlotCounts(core=116, filled=115, lessons=125)
    found = roadmap.problems(text, other)
    assert len(found) == 1
    assert "| Core slots open | 1 |" in found[0]


def test_writing_replaces_the_region_where_it_stands(
    tmp_path: Path, counts: SlotCounts
):
    (tmp_path / "docs").mkdir()
    path = tmp_path / "docs" / "roadmap.md"
    stale = roadmap.region_body(COUNTS)
    path.write_text(
        roadmap.with_region("# Roadmap\n\n## Counts\n", stale) + "\n## After\n",
        encoding="utf-8",
    )
    assert roadmap.write(tmp_path, counts)
    text = path.read_text(encoding="utf-8")
    assert roadmap.problems(text, counts) == []
    assert text.index("## Counts") < text.index("generated: slot-counts")
    assert text.rstrip().endswith("## After")
    assert not roadmap.write(tmp_path, counts)


def test_writing_appends_the_region_to_a_roadmap_without_it(
    tmp_path: Path, counts: SlotCounts
):
    (tmp_path / "docs").mkdir()
    path = tmp_path / "docs" / "roadmap.md"
    path.write_text("# Roadmap\n", encoding="utf-8")
    assert roadmap.write(tmp_path, counts)
    text = path.read_text(encoding="utf-8")
    assert roadmap.problems(text, counts) == []


def test_writing_without_counts_counts_the_site_under_the_root(tmp_path: Path):
    # The curriculum file of the repository, and no lesson: every core slot
    # is open.
    (tmp_path / "site" / "lessons").mkdir(parents=True)
    (tmp_path / "site" / "curriculum.yaml").write_bytes(
        (SITE_SOURCE / "curriculum.yaml").read_bytes()
    )
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "roadmap.md").write_text("# Roadmap\n", encoding="utf-8")
    assert roadmap.write(tmp_path)
    text = (tmp_path / "docs" / "roadmap.md").read_text(encoding="utf-8")
    assert "| Core slots open | 116 |" in text
    assert "| Lesson directories on the site | 0 |" in text
