"""The digest of a selection by lines, and the selections of the lesson pages
(Issue #707, Part B)."""

from pathlib import Path

import pytest

from pbc.authoring import excerpt
from pbc.authoring.excerpt import _location, selection_digest
from pbc.authoring.excerpt_check import _cells, selection_problems, selections
from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.mechanics import dynamics

LESSONS = REPOSITORY_ROOT / "site" / "lessons"


def _pages() -> list[Path]:
    """Every page the build renders, or a lesson is made from, that selects
    by lines: the lessons, the other pages of the site (the rendering check),
    and the lesson template; not the lessons alone, or a page outside them
    passes here and fails the build (CI of 0030899)."""
    found = [
        *(REPOSITORY_ROOT / "site").rglob("*.qmd"),
        *(REPOSITORY_ROOT / "docs").rglob("*.qmd"),
    ]
    return sorted(
        page
        for page in found
        if not any(part.startswith(("_", ".")) for part in page.parts)
        and "lines=" in page.read_text("utf-8")
    )


PAGES = _pages()
# The documents whose examples select by lines, with the imports the
# examples leave out: an example is copied as it stands, so its range and
# its digest are checked like a page's.
DOCUMENTED = {"docs/authoring.md": "from pbc.mechanics import dynamics\n"}


def test_the_pages_have_selections_by_lines():
    """The check below reads real pages: there are selections to check, in
    the lessons and outside them."""
    assert sum(len(selections(page)) for page in PAGES) >= 30
    assert REPOSITORY_ROOT / "site" / "rendering-check.qmd" in PAGES


@pytest.mark.parametrize(
    "page", PAGES, ids=lambda p: str(p.relative_to(REPOSITORY_ROOT))
)
def test_every_selection_holds_the_text_it_was_written_for(page: Path):
    """A change of the source that moves or changes a selected range fails
    here, on every pull request, until an author confirms or moves it."""
    assert selection_problems(page) == []


def _selecting_cells(text: str) -> list[str]:
    return [code for _, code in _cells(text) if "excerpt(" in code and "lines=" in code]


def test_every_document_that_selects_by_lines_in_an_example_is_checked():
    documents = sorted(
        str(path.relative_to(REPOSITORY_ROOT))
        for path in (REPOSITORY_ROOT / "docs").rglob("*.md")
        if _selecting_cells(path.read_text("utf-8"))
    )
    assert documents == sorted(DOCUMENTED)


@pytest.mark.parametrize("document", sorted(DOCUMENTED))
def test_every_example_selection_holds_the_text_it_was_written_for(
    document: str, tmp_path: Path
):
    """An example an author copies selects what its text says it does."""
    cells = _selecting_cells((REPOSITORY_ROOT / document).read_text("utf-8"))
    page = tmp_path / "example.qmd"
    page.write_text(
        "".join(
            f"```{{python}}\n{code}```\n\n" for code in [DOCUMENTED[document], *cells]
        ),
        encoding="utf-8",
    )
    assert len(selections(page)) == len(cells)
    assert selection_problems(page) == []
    # And it builds: its notes are on the lines it shows.
    for code in cells:
        namespace: dict = {}
        exec(f"from pbc.authoring import excerpt\n{DOCUMENTED[document]}", namespace)
        exec(code, namespace)


def _lines():
    return _location(dynamics.euler_step)[0]


def test_the_digest_follows_the_selected_text_only():
    lines = list(_lines())
    digest = selection_digest(lines, (13, 15))
    assert len(digest) == 12
    changed_after = [*lines[:15], "    # a new line\n", *lines[15:]]
    assert selection_digest(changed_after, (13, 15)) == digest
    moved = [*lines[:12], "    # a new line\n", *lines[12:]]
    assert selection_digest(moved, (13, 15)) != digest
    changed_inside = [*lines[:13], "        t=state.t,\n", *lines[14:]]
    assert selection_digest(changed_inside, (13, 15)) != digest
    assert selection_digest(lines, [(13, 13), (15, 15)]) != digest


def test_a_selection_by_lines_without_its_digest_fails():
    with pytest.raises(ValueError, match="names no digest"):
        excerpt(dynamics.euler_step, lines=(13, 15))


def test_a_selection_whose_text_changed_fails_and_names_todays_digest():
    today = selection_digest(_lines(), (13, 15))
    with pytest.raises(ValueError, match=f"today '{today}'"):
        excerpt(dynamics.euler_step, lines=(13, 15), digest="000000000000")


def test_a_selection_with_its_digest_is_shown():
    digest = selection_digest(_lines(), (13, 15))
    shown = excerpt(dynamics.euler_step, lines=(13, 15), digest=digest)
    assert shown.selection


def test_a_digest_belongs_to_a_selection_by_lines():
    with pytest.raises(TypeError, match="selection by lines"):
        excerpt(dynamics.euler_step, digest="000000000000")


def _selected(page: str, name: str) -> str:
    found = [s for s in selections(LESSONS / page / "index.qmd") if s.name == name]
    assert len(found) == 1, found
    return found[0].text


# The six selections the F160 assessment found wrong, each with the lines
# the sentence around it names (Issue #707, Part B, criterion 1).
RESTORED = [
    (
        "electromagnetism/10-simulators-and-instruments",
        "contract.Instrument",
        ["raise InterlockOpen(", "self._call(", "self.output_off()", "raise Stopped("],
    ),
    (
        "electromagnetism/10-simulators-and-instruments",
        "recorded.RecordedBench",
        ["def capture(", "a recorded run cannot make a new measurement", "_same("],
    ),
    (
        "agents-llm/25-autonomous-physics-lab",
        "campaign.Campaign",
        [
            "the plan does not run the protocol",
            "the budget of",
            "the step names measurements not made",
            "resonance.measure_point(",
            "record = Record(",
            "save_checkpoint(self.checkpoint, self)",
        ],
    ),
    (
        "agents-llm/01-an-agent-runs-an-experiment",
        "experiment.draw_agent_evidence",
        ['asked[call.arguments["angle"]] = result.content["range_m"]'],
    ),
    (
        "materials/05-stress-strain-measurements",
        "experiment.draw_elastic_regime",
        [
            "shown = model < 1000",
            "keep = (shifted > 0) & (shifted < 1000)",
            "upto = s < 700",
            "(s - hooke_stress(e, MODEL_MODULUS))[upto]",
            "return finish(fig)",
        ],
    ),
    (
        "waves/09-lycopodium-diffraction-lab",
        "experiment.draw_scaling",
        [
            "ax_fold.axvline(radii[w][nominal] / w",
            "ratios = radii[VIOLET] / radii[RED]",
            "ratios - predicted",
        ],
    ),
]


@pytest.mark.parametrize(("page", "name", "expected"), RESTORED)
def test_the_restored_selections_show_what_their_sentences_name(page, name, expected):
    text = _selected(page, name)
    for line in expected:
        assert line in text, (name, line)
