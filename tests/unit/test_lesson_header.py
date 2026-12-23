"""The compact lesson header and the previous and next lesson at the end of a
lesson (F174): what a reader sees first, what the closed disclosure holds,
and that no fact of the header is lost."""

import re
from itertools import pairwise

import pytest
from support.paths import SITE_SOURCE

from pbc.authoring.context import InvalidContext, marker, regenerate_page
from pbc.authoring.glossary import Glossary
from pbc.authoring.path import (
    COURSE_SEQUENCE,
    HEADER_DETAILS_CLASS,
    LEAN_SEQUENCE,
    PAGER_CLASS,
    PAGER_LABEL,
    PATH_SEQUENCE,
    LearningPath,
    LessonHeader,
    lesson_pager,
    place_row,
    previous_and_next,
)
from pbc.authoring.repository import BuildCommit

PATH = LearningPath.read(SITE_SOURCE)
GLOSSARY = Glossary.read(SITE_SOURCE)
_TERM = re.compile(r"^([A-Z][^\n:]*)\n:   ", re.MULTILINE)
SHOWN = ["Course", "Methods", "Difficulty", "What you'll learn", "Previous", "Next"]
# The first row names the lesson's sequence (Issue #708): a lesson read in a
# method path or among the Lean lessons names its subject course inside.
FIRST_ROW = {
    COURSE_SEQUENCE: "Course",
    PATH_SEQUENCE: "Method path",
    LEAN_SEQUENCE: "Lean lessons",
}
# Every term the header had before F174, in its order.
ALL = [
    "Course",
    "Slot",
    "Introduction",
    "Methods",
    "Difficulty",
    "What you'll learn",
    "Prerequisites",
    "Before you begin",
    "Related",
    "Connections",
    "Previous",
    "Next",
]


def _parts(text: str) -> tuple[str, str]:
    shown, _, more = text.partition(f'<details class="{HEADER_DETAILS_CLASS}">')
    return shown, more


def test_every_header_shows_the_orientation_and_closes_the_rest():
    for lesson in PATH.lessons:
        text = LessonHeader(PATH, lesson, GLOSSARY).markdown()
        shown, more = _parts(text)

        assert more, lesson.id
        assert "<details open" not in text
        kind = PATH.sequence_of(lesson).kind
        first = FIRST_ROW[kind]
        assert _TERM.findall(shown) == [first, *SHOWN[1:]], lesson.id
        inside = _TERM.findall(more)
        subject = [] if kind == COURSE_SEQUENCE else ["Course"]
        assert inside[: len(subject) + 1] == subject + (
            ["Slot"] if lesson.slot else ["Prerequisites"]
        )
        assert {"Prerequisites", "Before you begin", "Related"} <= set(inside)
        assert set(inside).isdisjoint([first, *SHOWN[1:]])
        # Nothing is lost: every term the header had (this one has no
        # introductions and no connections), each once, in its old order.
        expected = {*SHOWN, "Prerequisites", "Before you begin", "Related"}
        if lesson.slot:
            expected.add("Slot")
        # The first row is the old "Course" row; the subject course inside
        # is the one row added.
        terms = [*SHOWN, *inside[len(subject) :]]
        assert sorted(terms) == sorted(expected), lesson.id
        assert inside == sorted(inside, key=ALL.index)
        for outcome in lesson.outcomes:
            assert f"    - {outcome}" in shown
        for related in lesson.related:
            assert PATH.lesson(related).title in more
        for prerequisite in lesson.prerequisites:
            assert PATH.lesson(prerequisite).title in more


def test_the_pager_repeats_the_previous_and_next_lesson_of_the_header():
    lessons = PATH.lessons
    for lesson in (lessons[0], lessons[len(lessons) // 2], lessons[-1]):
        header = LessonHeader(PATH, lesson).markdown()
        pager = lesson_pager(PATH, lesson)

        assert pager.startswith(
            f'<nav class="{PAGER_CLASS}" aria-label="{PAGER_LABEL}">'
        )
        assert pager.rstrip().endswith("</nav>")
        assert _TERM.findall(pager) == ["Previous", "Next"]
        rows = pager.split("\n\n", 1)[1].rsplit("\n\n", 1)[0]
        assert rows in header
    first = lesson_pager(PATH, lessons[0])
    assert "none; this is the first lesson of the" in first
    previous = PATH.previous(lessons[1])
    assert f"[{previous.title}](" in lesson_pager(PATH, lessons[1])


def test_the_pager_and_the_count_follow_the_lesson_s_own_sequence():
    # One source (Issue #708): inside a course, a method path, or the Lean
    # lessons, Previous and Next are the neighbours in the sequence's order,
    # and the header's "lesson N of M" is the place among its own lessons.
    for sequence in PATH.sequences:
        lessons = sequence.lessons
        for number, lesson in enumerate(lessons):
            rows = dict(previous_and_next(PATH, lesson))
            if number > 0:
                assert PATH.previous(lesson) == lessons[number - 1]
                assert "begins here" not in rows["Previous"], lesson.id
            if number + 1 < len(lessons):
                assert PATH.next(lesson) == lessons[number + 1]
                assert "ends here" not in rows["Next"], lesson.id
            name, text = place_row(PATH, lesson.page, lesson)
            if sequence.is_extension(lesson):
                assert (name, text.endswith("an optional extension")) == (
                    "Method path",
                    True,
                )
                continue
            core = sequence.core
            assert text.endswith(f", lesson {core.index(lesson) + 1} of {len(core)}"), (
                lesson.id
            )


def test_the_pager_says_where_a_course_or_path_ends_and_the_next_begins():
    # At the border of a sequence the pager crosses to the neighbouring
    # sequence of the reading route and names both.
    sequences = [sequence for sequence in PATH.sequences if sequence.lessons]
    for before, after in pairwise(sequences):
        last, first = before.lessons[-1], after.lessons[0]
        assert PATH.next(last) == first and PATH.previous(first) == last
        following = dict(previous_and_next(PATH, last))["Next"]
        assert following.startswith(f"[{first.title}](")
        assert f": {before.name} ends here, and the [reading route](" in following
        assert following.endswith(f" continues with {after.name}")
        preceding = dict(previous_and_next(PATH, first))["Previous"]
        assert preceding.startswith(f"[{last.title}](")
        assert f": {after.name} begins here; on the [reading route](" in preceding
        assert preceding.endswith(f" it follows {before.name}")


def test_the_counts_of_the_published_courses_and_paths():
    # The header counts the course's or the path's own lessons (Issue #708),
    # not every lesson whose front matter names the course.
    counts = {sequence.id: len(sequence.core) for sequence in PATH.sequences}
    assert counts["mechanics"] == 17
    assert counts["electromagnetism"] == 9
    assert counts["astrophysics"] == 10
    assert counts["reasoning"] == 9
    assert counts["law-discovery"] == 10
    assert counts["autonomous-research"] == 8
    assert counts["benchmarking"] == 7
    assert counts["lean"] == 6
    header = LessonHeader(PATH, PATH.lesson("kepler-orbit")).markdown()
    assert "#course-mechanics), lesson 8 of 17" in header


def test_the_page_ends_with_the_pager_after_everything_the_render_wrote():
    lesson = PATH.lesson("kinematics")
    payload = {
        "page": f"site/{lesson.page}",
        "code": ["src/pbc/mechanics/kinematics.py"],
        "tests": [],
        "experiment": "pbc.mechanics.experiments.kinematics",
        "kind": "run",
        "lean_modules": [],
        "live": "",
    }
    markers = "".join(
        _html_marker(marker(kind, lesson.page, payload if kind == "reproduce" else {}))
        for kind in ("header", "reproduce")
    )
    # A data lab has a paragraph after the last section's cell.
    text = f"<main>{markers}<p>The data card above.</p></main><script></script>"

    built = regenerate_page(
        text,
        lesson.page,
        SITE_SOURCE,
        BuildCommit("0" * 40, False),
        "https://github.com/example/physics-by-construction",
        convert=lambda chunks: chunks,
    )

    before, _, end = built.partition(f'<nav class="{PAGER_CLASS}"')
    assert end.count(f'<nav class="{PAGER_CLASS}"') == 0
    assert "suggest-improvement" in before and "The data card above." in before
    # The reader's progress stands between that text and the pager (#720).
    text, _, progress = before.partition('<div id="learner-panel"')
    assert "The data card above." in text and "learner-state-data" in text
    assert '<div id="recommendations"' in progress and "<p>The" not in progress
    assert end.rstrip().endswith("</main><script></script>")
    assert "</nav>\n\n</main>" in end
    assert before.count("</main>") == 0


def test_a_lesson_page_without_main_cannot_take_the_pager():
    lesson = PATH.lesson("kinematics")
    payload = {
        "page": f"site/{lesson.page}",
        "code": [],
        "tests": [],
        "experiment": "pbc.mechanics.experiments.kinematics",
        "kind": "run",
        "lean_modules": [],
        "live": "",
    }
    text = "".join(
        _html_marker(marker(kind, lesson.page, payload if kind == "reproduce" else {}))
        for kind in ("header", "reproduce")
    )

    with pytest.raises(InvalidContext, match="previous and next lesson"):
        regenerate_page(
            text,
            lesson.page,
            SITE_SOURCE,
            BuildCommit("0" * 40, False),
            "https://github.com/example/physics-by-construction",
            convert=lambda chunks: chunks,
        )


def _html_marker(text: str) -> str:
    """The marker as pandoc writes it into the built page."""
    attributes = re.search(r"\{\.pbc-context ([^}]*)\}", text).group(1)
    data = re.sub(r"pbc-", "data-pbc-", attributes)
    return f'<div class="pbc-context" {data}>\n</div>'
