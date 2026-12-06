"""The capstone template of the lesson header (F127, docs/atelier.md, "Capstone
page"): a lesson that fills a capstone slot of the curriculum gets the kind
line and the class of the template from its slot; every other lesson's
header is what it was."""

import dataclasses
import json
import subprocess

from support.paths import SITE_SOURCE

from pbc.authoring.path import (
    APPLIED_CAPSTONE,
    CAPSTONE_HEADER_CLASS,
    CAPSTONE_KIND_CLASS,
    COURSES,
    PRODUCT_CAPSTONE,
    LearningPath,
    LessonHeader,
)

PATH = LearningPath.read(SITE_SOURCE)
COURSE_TITLES = {course.id: course.title for course in COURSES}
# The capstones published when F127 part 1 was written; a later one only
# adds to them.
PUBLISHED = {"T11", "EM9", "FL10", "SA9", "RR8"}


def _capstones() -> list:
    return [
        lesson
        for lesson in PATH.lessons
        if (slot := PATH.slot_of(lesson)) is not None and slot.is_capstone
    ]


def _kind_line(text: str) -> str:
    return f'<p class="{CAPSTONE_KIND_CLASS}">{text}</p>\n\n'


def _expected_kind(slot) -> str:
    if slot.kind == APPLIED_CAPSTONE:
        return f"Applied capstone of the course {COURSE_TITLES[slot.course]}"
    assert slot.kind == PRODUCT_CAPSTONE
    return (
        f"Product capstone of the method path {PATH.curriculum.path(slot.path).title}"
    )


def test_every_published_capstone_takes_the_template_by_its_slot():
    capstones = _capstones()
    assert {lesson.slot for lesson in capstones} >= PUBLISHED

    for lesson in capstones:
        header = LessonHeader(PATH, lesson).markdown()
        kind = _expected_kind(PATH.slot_of(lesson))

        # The kind line first, then the header block with the template's class.
        assert header.startswith(
            _kind_line(kind) + f"::: {{.lesson-header .{CAPSTONE_HEADER_CLASS}}}\n"
        ), lesson.id
        assert header.count(CAPSTONE_KIND_CLASS) == 1, lesson.id


def test_the_header_of_a_capstone_is_the_header_of_a_lesson_after_its_kind_line():
    """The template adds the line and the class and changes no text, field, or
    order of the header (F174's): without them the header is the one the same
    slot would give if it were not a capstone."""
    for lesson in _capstones():
        slot = PATH.slot_of(lesson)
        curriculum = dataclasses.replace(
            PATH.curriculum,
            slots=tuple(
                dataclasses.replace(item, kind="lesson") if item == slot else item
                for item in PATH.curriculum.slots
            ),
        )
        as_lesson = LessonHeader(LearningPath(PATH.lessons, curriculum), lesson)
        header = LessonHeader(PATH, lesson).markdown()

        stripped = header.removeprefix(_kind_line(_expected_kind(slot))).replace(
            f"::: {{.lesson-header .{CAPSTONE_HEADER_CLASS}}}",
            "::: {.lesson-header}",
            1,
        )
        assert stripped == as_lesson.markdown(), lesson.id


def test_a_lesson_outside_a_capstone_slot_has_the_header_it_had():
    capstones = {lesson.id for lesson in _capstones()}
    others = [lesson for lesson in PATH.lessons if lesson.id not in capstones]
    assert others

    for lesson in others:
        header = LessonHeader(PATH, lesson).markdown()

        assert header.startswith("::: {.lesson-header}\n"), lesson.id
        assert CAPSTONE_KIND_CLASS not in header, lesson.id
        assert CAPSTONE_HEADER_CLASS not in header, lesson.id


def test_a_later_capstone_slot_takes_the_template_without_a_change_to_its_page():
    """MD10 and AE7, and any later capstone slot: the template comes from the
    slot the front matter names, so the page needs no line of its own."""
    filled = {lesson.slot for lesson in PATH.lessons}
    open_slots = [
        slot
        for slot in PATH.curriculum.slots
        if slot.is_capstone and slot.label not in filled
    ]
    stand_in = PATH.lesson("kinematics")
    for slot in open_slots:
        lesson = dataclasses.replace(stand_in, slot=slot.label)
        lessons = tuple(lesson if item == stand_in else item for item in PATH.lessons)
        path = LearningPath(lessons, PATH.curriculum)

        header = LessonHeader(path, lesson).markdown()

        assert header.startswith(_kind_line(_expected_kind(slot))), slot.label


def test_the_kind_line_is_a_paragraph_before_the_header_block():
    """Read by the Pandoc Quarto ships: the line is its own block, outside
    the definition list, and the block carries both classes."""
    lesson = _capstones()[0]
    markdown = LessonHeader(PATH, lesson).markdown()
    result = subprocess.run(
        ["quarto", "pandoc", "--from", "markdown", "--to", "json"],
        input=markdown,
        capture_output=True,
        text=True,
        check=True,
    )
    blocks = json.loads(result.stdout)["blocks"]

    # Pandoc keeps the paragraph's tags as raw HTML around its text.
    divs = [index for index, block in enumerate(blocks) if block["t"] == "Div"]
    before, header = blocks[: divs[0]], blocks[divs[0]]
    assert before[0]["t"] == "RawBlock"
    assert before[0]["c"][1] == f'<p class="{CAPSTONE_KIND_CLASS}">'
    assert before[-1] == {"t": "RawBlock", "c": ["html", "</p>"]}
    assert "DefinitionList" not in json.dumps(before)
    assert header["c"][0][1] == ["lesson-header", CAPSTONE_HEADER_CLASS]
    assert header["c"][1][0]["t"] == "DefinitionList"
