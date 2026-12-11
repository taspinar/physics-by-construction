"""The introductions of courses and method paths (F156): the data file and
its rules, the references, the generated page, the links from the atlas panel
and the lesson header, and the one-to-one rule of page sources and data
files."""

import copy
import html
import importlib.util
import json
import re
import shutil

import pytest
import yaml
from support.paths import SITE_SOURCE
from support.slots import unfilled_slots

from pbc.authoring.atlas import Atlas, AtlasSection
from pbc.authoring.glossary import Glossary
from pbc.authoring.introductions import (
    SECTIONS,
    Introduction,
    IntroductionContent,
    introduction_problems,
    page_source_problems,
    sequence_ids,
)
from pbc.authoring.path import LearningPath, LessonHeader
from pbc.authoring.website import introduced, introduction_page

ATLAS = Atlas.read(SITE_SOURCE)
CURRICULUM = ATLAS.path.curriculum
GLOSSARY = Glossary.read(SITE_SOURCE)
TERMS = tuple(entry.term for entry in GLOSSARY.entries)
PILOT = ("mechanics", "law-discovery")
# The first batch of introductions (F159, Issue #519).
BATCH_1 = ("thermodynamics", "waves", "electromagnetism")
# The second batch (F161, Issue #537).
BATCH_2 = ("fluids", "quantum")
# The third batch (F162, Issue #538).
BATCH_3 = ("astrophysics", "materials")
# The fourth batch, part 1 (F163, Issue #674): two of the method paths.
BATCH_4 = ("reasoning", "autonomous-research")
# The fourth batch, part 2 (Issue #708): the benchmarking path, and the Lean
# lessons, which are neither a course nor a path.
BATCH_5 = ("benchmarking", "lean")
INTRODUCED = PILOT + BATCH_1 + BATCH_2 + BATCH_3 + BATCH_4 + BATCH_5
AVAILABLE = frozenset(INTRODUCED)


def _data(sequence_id: str = "mechanics") -> dict:
    file = SITE_SOURCE / "introductions" / f"{sequence_id}.yaml"
    return yaml.safe_load(file.read_text(encoding="utf-8"))


def _problems(data: object, sequence_id: str = "mechanics") -> list[str]:
    return introduction_problems(data, sequence_id, CURRICULUM, TERMS)


def _content(sequence_id: str, available=AVAILABLE) -> IntroductionContent:
    introduction = Introduction.parse(
        _data(sequence_id), sequence_id, CURRICULUM, TERMS
    )
    return IntroductionContent(ATLAS, GLOSSARY, introduction, frozenset(available))


# --- The data file and its rules ---------------------------------------------


@pytest.mark.parametrize("sequence_id", INTRODUCED)
def test_every_introduction_file_holds_every_section_of_the_decision_and_no_problem(
    sequence_id,
):
    data = _data(sequence_id)

    assert _problems(data, sequence_id) == []
    assert set(data) == {"sequence", *(key for key, _, _ in SECTIONS)}
    assert [key for key, _, _ in SECTIONS] == [
        "why",
        "questions",
        "learn",
        "order",
        "method",
        "capstone",
        "next",
    ]


def test_a_slot_that_is_not_in_the_curriculum_file_is_an_error():
    data = _data()
    data["why"] = ["See {slot:M99} for the start."]

    assert any("M99" in message for message in _problems(data))


def test_a_sequence_that_is_neither_a_course_nor_a_path_is_an_error():
    data = _data()
    data["next"] = ["Go on with {sequence:alchemy}."]

    assert any("alchemy" in message for message in _problems(data))


def test_a_term_that_is_not_in_the_glossary_is_an_error():
    data = _data()
    data["learn"] = ["You need {term:Astrology}."]

    assert any("Astrology" in message for message in _problems(data))


def test_a_reference_of_an_unknown_kind_is_an_error():
    data = _data()
    data["why"] = ["Read {lesson:kinematics} first."]

    assert any("lesson" in message for message in _problems(data))


@pytest.mark.parametrize(
    "text",
    [
        "See {slot:M1 for the start.",
        "See {slot:} for the start.",
        "See {slot:M1}} for the start.",
        "See {term: for the start.",
        "See {} for the start.",
        "See slot:M1} for the start.",
        "See {Slot:M1} for the start.",
    ],
)
def test_a_malformed_or_empty_reference_is_an_error(text):
    data = _data()
    data["why"] = [text]

    assert _problems(data) != []


@pytest.mark.parametrize("field", ["lessons", "title", "count", "prerequisites"])
def test_a_field_outside_the_schema_is_an_error(field):
    data = _data()
    data[field] = ["kinematics"] if field == "lessons" else "x"

    assert any(field in message for message in _problems(data))


def test_a_missing_section_is_an_error():
    data = _data()
    del data["method"]

    assert any("lacks method" in message for message in _problems(data))


def test_a_file_that_names_another_sequence_is_an_error():
    data = _data()
    data["sequence"] = "law-discovery"

    assert any("own sequence" in message for message in _problems(data))


@pytest.mark.parametrize(
    "text",
    [
        "The course has 17 lessons.",
        "It holds seventeen published lessons.",
        "Three planned slots remain.",
        "It holds twenty-one lessons.",
        "There are ninety-four slots.",
        "A forty four lesson course.",
        "A twenty-one-lesson course.",
        "It has 1,200 slots.",
        "Fifteen core-lessons form the path.",
        "Twenty-one Published Lessons.",
        "It has zero lessons yet.",
        "Ninety-nine slots.",
        "It has 0 slots.",
    ],
)
def test_a_count_of_lessons_in_the_prose_is_an_error(text):
    data = _data()
    data["why"] = [text]

    assert any("count" in message for message in _problems(data))


@pytest.mark.parametrize(
    "text",
    [
        "# A heading",
        "- a list item",
        "1. a numbered item",
        "Two paragraphs.\n\nThe second.",
        "A [link](https://example.org) written by hand.",
        "<b>raw html</b>",
        "![an image](a.png)",
        "a | table",
    ],
)
def test_prose_is_inline_markdown_only(text):
    data = _data()
    data["why"] = [text]

    assert _problems(data), text


def test_a_lesson_list_cannot_be_written_as_the_value_of_a_section():
    data = _data()
    data["order"] = {"M1": "Kinematics"}

    assert any("order" in message for message in _problems(data))


def test_a_lesson_list_written_as_prose_is_an_error():
    first, second = CURRICULUM.slots[0], CURRICULUM.slots[1]
    for text in (
        f"The path runs {first.label}, {second.label}.",
        f"First {first.title}, then {second.title}.",
    ):
        data = _data()
        data["order"] = [text]

        assert any("outside a reference" in m for m in _problems(data)), text


def test_a_lesson_named_by_reference_is_not_a_hand_written_list():
    data = _data()
    data["order"] = [
        f"First {{slot:{CURRICULUM.slots[0].label}}}, then"
        f" {{slot:{CURRICULUM.slots[1].label}}}."
    ]

    assert not any("outside a reference" in m for m in _problems(data))


def test_parse_raises_with_every_problem_listed():
    data = _data()
    data["lessons"] = []
    data["why"] = ["{slot:M99}"]

    with pytest.raises(ValueError) as caught:
        Introduction.parse(data, "mechanics", CURRICULUM, TERMS)

    message = str(caught.value)
    assert "lessons" in message and "M99" in message


def test_a_sequence_identifier_used_twice_is_an_error():
    clash = CURRICULUM.__class__(
        paths=(CURRICULUM.paths[0].__class__("mechanics", "A path"),),
        slots=CURRICULUM.slots,
    )

    with pytest.raises(ValueError, match="mechanics"):
        sequence_ids(clash)


def test_the_real_curriculum_has_unique_sequence_identifiers():
    # The eight courses, the four paths, and the Lean lessons (Issue #708).
    assert len(set(sequence_ids(CURRICULUM))) == 13
    assert sequence_ids(CURRICULUM)[-1] == "lean"


# --- Page sources and data files are one to one ------------------------------


def test_the_real_page_sources_and_data_files_are_one_to_one():
    assert page_source_problems(SITE_SOURCE) == []
    assert introduced(SITE_SOURCE) == AVAILABLE
    for sequence_id in AVAILABLE:
        assert (SITE_SOURCE / introduction_page(sequence_id)).is_file()


def _site(tmp_path):
    site = tmp_path / "site"
    (site / "introductions").mkdir(parents=True)
    shutil.copy(SITE_SOURCE / "curriculum.yaml", site / "curriculum.yaml")
    return site


def test_the_title_of_a_page_source_is_the_title_of_its_sequence(tmp_path):
    site = _site(tmp_path)
    (site / "introductions" / "waves.yaml").write_text("sequence: waves\n")
    page = site / "courses" / "waves" / "index.qmd"
    page.parent.mkdir(parents=True)
    page.write_text('---\ntitle: "Wave things"\n---\n')

    found = page_source_problems(site)

    assert len(found) == 1 and "'Wave things'" in found[0]
    page.write_text('---\ntitle: "Waves and optics"\n---\n')
    assert page_source_problems(site) == []


def test_a_data_file_without_a_page_source_is_reported(tmp_path):
    site = _site(tmp_path)
    (site / "introductions" / "mechanics.yaml").write_text("sequence: mechanics\n")

    found = page_source_problems(site)

    assert len(found) == 1 and "no page source" in found[0]


def test_a_page_source_without_a_data_file_is_reported(tmp_path):
    site = _site(tmp_path)
    (site / "courses" / "waves").mkdir(parents=True)
    (site / "courses" / "waves" / "index.qmd").write_text("x\n")

    found = page_source_problems(site)

    assert len(found) == 1 and "no data file" in found[0]


def test_a_data_file_of_an_unknown_sequence_is_reported(tmp_path):
    site = _site(tmp_path)
    (site / "introductions" / "alchemy.yaml").write_text("sequence: alchemy\n")
    (site / "courses" / "alchemy").mkdir(parents=True)
    (site / "courses" / "alchemy" / "index.qmd").write_text("x\n")

    found = page_source_problems(site)

    assert len(found) == 1 and "neither a course nor a method path" in found[0]


# --- The generated page --------------------------------------------------------


@pytest.mark.parametrize("sequence_id", INTRODUCED)
def test_the_page_has_every_section_in_order_with_its_title_first(sequence_id):
    page = _content(sequence_id).markdown()
    sequence = next(s for s in ATLAS.sequences() if s.id == sequence_id)

    assert not page.lstrip().startswith("# ")
    headings = re.findall(r"^## .*\{#([a-z]+)\}$", page, re.MULTILINE)
    assert headings == [
        "why",
        "questions",
        "learn",
        "order",
        "method",
        "capstone",
        "next",
        "prerequisites",
        "lessons",
    ]
    if sequence.illustration:
        assert "alt=" in page and sequence.illustration in page
    else:
        # The Lean lessons have no illustration (Issue #708).
        assert sequence.id == "lean" and "<img" not in page


@pytest.mark.parametrize("sequence_id", INTRODUCED)
def test_the_page_needs_no_script_and_holds_no_state(sequence_id):
    page = _content(sequence_id).markdown()

    for forbidden in ("<script", "data-enhancement", "localStorage", "data-lesson-id"):
        assert forbidden not in page


@pytest.mark.parametrize("sequence_id", INTRODUCED)
def test_the_page_is_byte_stable(sequence_id):
    assert _content(sequence_id).markdown() == _content(sequence_id).markdown()


@pytest.mark.parametrize("sequence_id", INTRODUCED)
def test_the_lesson_list_and_counts_are_those_of_the_atlas(sequence_id):
    content = _content(sequence_id)
    sequence = content.sequence
    page = content.markdown()

    assert f"{sequence.published} of {len(sequence.core)} lessons are published" in page
    for row in sequence.rows:
        if row.lesson is not None:
            assert f">{html.escape(row.title)}</a>" in page
    shown = re.findall(r'<li class="intro-row" data-state="(\w+)"', page)
    assert shown.count("published") == sequence.published + sequence.extension_published
    assert shown.count("planned") == sequence.planned + sequence.extension_planned


def test_a_planned_lesson_is_shown_with_label_and_title_but_not_linked_or_counted():
    """A slot no lesson fills: the capstone MD10 with its lesson taken out
    of the atlas (since F148 part 3 the path has no planned slot), so the
    case holds whichever slot is published."""
    path = ATLAS.path
    lessons = tuple(lesson for lesson in path.lessons if lesson.slot != "MD10")
    assert len(lessons) == len(path.lessons) - 1
    altered = Atlas(LearningPath(lessons, CURRICULUM), ATLAS.manifest)
    introduction = Introduction.parse(
        _data("law-discovery"), "law-discovery", CURRICULUM, TERMS
    )
    content = IntroductionContent(altered, GLOSSARY, introduction, AVAILABLE)
    page = content.markdown()
    planned = [
        item
        for item in re.findall(
            r'<li class="intro-row" data-state="planned">.*?</li>', page
        )
    ]

    assert len(planned) == content.sequence.planned == 1
    assert "MD10" in planned[0] and "<a " not in planned[0]
    assert "Capstone: System Discovery Lab" in planned[0]
    # In the prose too: the planned capstone is text, never a link.
    assert "Capstone: System Discovery Lab (planned)" in page
    assert not re.search(r"\[Capstone: System Discovery Lab\]\(", page)


def test_the_published_capstone_of_the_path_is_linked_and_counted():
    """F148 part 3: MD10 is published, linked in the list and in the prose,
    and the path has no planned slot."""
    content = _content("law-discovery")
    page = content.markdown()

    assert content.sequence.planned == 0
    assert 'data-state="planned"' not in page
    # The link carries the page's own title.
    assert re.search(r"\[Capstone: the System Discovery Lab\]\(", page)
    assert "27-system-discovery-lab/index.html" in page


def test_a_slot_that_becomes_published_is_linked_and_counted():
    path = ATLAS.path
    lessons = path.lessons
    slot = CURRICULUM.slot("M15")
    clone = copy.copy(lessons[0])
    published = type(clone)(
        **{
            **clone.__dict__,
            "id": "pendulum-data",
            "slot": slot.label,
            "page": "lessons/mechanics/99-pendulum-data/index.qmd",
            "title": "A real pendulum",
            "course": "mechanics",
        }
    )
    altered = Atlas(LearningPath((*lessons, published), CURRICULUM), ATLAS.manifest)
    introduction = Introduction.parse(_data(), "mechanics", CURRICULUM, TERMS)
    content = IntroductionContent(altered, GLOSSARY, introduction, AVAILABLE)

    page = content.markdown()

    # Seventeen since the lesson on noisy trajectories took the extension
    # slot D14 of law discovery (Issue #708).
    assert "17 of 17 lessons are published" in page
    assert 'data-state="planned"' not in page
    assert "99-pendulum-data/index.html" in page


def test_a_reference_to_a_planned_slot_in_prose_is_text():
    content = _content("mechanics")
    # A slot no lesson fills, read from the files rather than the code under test.
    planned = unfilled_slots()[0]

    assert content.inline(f"{{slot:{planned['label']}}}") == (
        f"{planned['title']} (planned)"
    )
    assert content.inline("{slot:M1}").startswith("[Kinematics as a program](")


def test_a_sequence_reference_links_to_its_introduction_when_it_has_one():
    """The set of introductions is given here, without reasoning, so that the
    case of a path without an introduction holds whichever batch is merged
    (F163 gives reasoning one; see the test after this one)."""
    content = _content("mechanics", AVAILABLE - {"reasoning"})

    assert content.inline("{sequence:law-discovery}").endswith(
        "(../law-discovery/index.html)"
    )
    assert content.inline("{sequence:waves}").endswith("(../waves/index.html)")
    assert content.inline("{sequence:quantum}").endswith("(../quantum/index.html)")
    assert content.inline("{sequence:reasoning}").endswith(
        "(../../path/index.html#path-reasoning)"
    )


def test_a_reference_to_a_path_of_batch_4_links_to_its_introduction():
    """F163: once a method path has an introduction, a reference to it
    leads there and not to its atlas panel."""
    content = _content("mechanics")

    assert content.inline("{sequence:reasoning}").endswith("(../reasoning/index.html)")
    assert content.inline("{sequence:autonomous-research}").endswith(
        "(../autonomous-research/index.html)"
    )
    # The benchmarking path has its introduction since Issue #708.
    assert content.inline("{sequence:benchmarking}").endswith(
        "(../benchmarking/index.html)"
    )
    without = _content("mechanics", AVAILABLE - {"benchmarking"})
    assert without.inline("{sequence:benchmarking}").endswith(
        "(../../path/index.html#path-benchmarking)"
    )


def test_the_prerequisites_come_from_the_front_matter_of_the_lessons():
    content = _content("law-discovery")
    own = {lesson.id for lesson in content.lessons()}
    outside = {lesson.id for lesson in content.prerequisite_lessons()}

    assert outside and not outside & own
    assert "harmonic-oscillator" in outside
    for lesson in content.lessons():
        for item in lesson.prerequisites:
            assert item in own or item in outside
    assert "[Statistics](../../glossary.html#statistics)" in content.prerequisites()


# --- The links ------------------------------------------------------------------


def test_the_atlas_panel_of_a_sequence_with_an_introduction_links_to_it():
    html = str(AtlasSection(ATLAS, "path/index.qmd", AVAILABLE))

    for sequence_id in INTRODUCED:
        assert f'href="../{introduction_page(sequence_id)[:-4]}.html"' in html
    assert html.count('class="atlas-introduction"') == len(INTRODUCED)


def test_no_sequence_without_an_introduction_shows_a_link():
    html = str(AtlasSection(ATLAS, "path/index.qmd", frozenset({"mechanics"})))
    previous = str(AtlasSection(ATLAS))

    assert html.count('class="atlas-introduction"') == 1
    assert "courses/law-discovery" not in html
    assert "atlas-introduction" not in previous and "courses/" not in previous


def test_the_atlas_link_comes_before_the_lessons_after_the_description():
    """Issue #483: the open row offers the introduction before its lessons,
    never at the bottom; the tab order follows."""
    html = str(AtlasSection(ATLAS, "path/index.qmd", AVAILABLE))
    panel = html[html.index('id="course-mechanics"') : html.index('id="course-thermo')]

    assert (
        panel.index('class="atlas-description"')
        < panel.index("atlas-introduction")
        < panel.index('class="atlas-rows"')
    )
    assert "Read the course introduction</a></p></div><ol" in panel


def test_the_atlas_without_introductions_is_what_it_was():
    with_links = str(AtlasSection(ATLAS, "path/index.qmd", AVAILABLE))
    stripped = re.sub(r'<p class="atlas-introduction">.*?</p>', "", with_links)

    assert stripped == str(AtlasSection(ATLAS))


def test_the_header_of_a_mechanics_lesson_links_to_the_introduction():
    path = ATLAS.path
    header = LessonHeader(
        path, path.lesson("kinematics"), None, (), AVAILABLE
    ).markdown()

    assert (
        "Introduction\n:   [Classical mechanics]"
        "(../../../courses/mechanics/index.html)\n" in header
    )
    # The course link of the header is what it was.
    assert "[Classical mechanics](../../../path/index.html#course-mechanics)," in header


def test_the_header_of_a_law_discovery_lesson_links_to_both_introductions():
    path = ATLAS.path
    lesson = path.lesson("symbolic-regression")
    header = LessonHeader(path, lesson, None, (), AVAILABLE).markdown()

    assert (
        "Introduction\n:   [Classical mechanics]"
        "(../../../courses/mechanics/index.html),"
        " [Physical model discovery through active experiments]"
        "(../../../courses/law-discovery/index.html)\n" in header
    )


def test_the_introduction_row_follows_the_course_and_slot_rows():
    path = ATLAS.path
    header = LessonHeader(
        path, path.lesson("symbolic-regression"), None, (), AVAILABLE
    ).markdown()
    shown, more = header.split("<details", 1)
    terms = re.findall(r"^([A-Z][^\n:]*)\n:   ", shown, re.MULTILINE)
    inside = re.findall(r"^([A-Z][^\n:]*)\n:   ", more, re.MULTILINE)

    # The method path and methods are visible; the subject course, the slot,
    # and the introduction lead the closed disclosure (F174, Issue #708).
    assert terms[:2] == ["Method path", "Methods"]
    assert inside[:3] == ["Course", "Slot", "Introduction"]


def test_a_lesson_of_a_sequence_without_an_introduction_has_no_link():
    """The set of introductions is given here, without astrophysics, so the
    case holds whichever batch of introductions is merged."""
    path = ATLAS.path
    header = LessonHeader(
        path, path.lesson("cosmic-expansion"), None, (), AVAILABLE - {"astrophysics"}
    ).markdown()

    assert "Introduction" not in header


@pytest.mark.parametrize(
    ("lesson_id", "sequence_id", "title"),
    [
        (
            "particles-in-a-box",
            "thermodynamics",
            "Thermodynamics and statistical physics",
        ),
        (
            "random-walks-and-diffusion",
            "thermodynamics",
            "Thermodynamics and statistical physics",
        ),
        ("wave-equation", "waves", "Waves and optics"),
        ("electric-fields-and-potential", "electromagnetism", "Electromagnetism"),
        ("advection-and-diffusion", "fluids", "Fluid dynamics"),
        ("reconstructing-the-2025-kamchatka-tsunami", "fluids", "Fluid dynamics"),
        ("schrodinger-equation", "quantum", "Quantum physics"),
        ("atomic-spectroscopy", "quantum", "Quantum physics"),
    ],
)
def test_the_header_of_a_batch_lesson_links_to_its_course_introduction(
    lesson_id, sequence_id, title
):
    """F159, F161: a lesson of a course of a batch links the course's name
    to its introduction; a lesson of another strand that fills a slot of the
    course (particles-in-a-box) links to it too; a capstone and a lab link
    like a lesson."""
    path = ATLAS.path
    header = LessonHeader(path, path.lesson(lesson_id), None, (), AVAILABLE).markdown()
    without = LessonHeader(
        path, path.lesson(lesson_id), None, (), frozenset(PILOT)
    ).markdown()

    assert (
        f"Introduction\n:   [{title}](../../../courses/{sequence_id}/index.html)\n"
        in header
    )
    assert "Introduction" not in without


@pytest.mark.parametrize(
    ("lesson_id", "sequence_id", "title"),
    [
        (
            "three-body-problem",
            "astrophysics",
            "Astrophysics, cosmology, and relativity",
        ),
        (
            "galaxy-rotation-curves",
            "astrophysics",
            "Astrophysics, cosmology, and relativity",
        ),
        (
            "crystal-lattices-and-phonons",
            "materials",
            "Condensed matter and materials physics",
        ),
        ("xray-diffraction-lab", "materials", "Condensed matter and materials physics"),
    ],
)
def test_the_header_of_a_batch_3_lesson_links_to_its_course_introduction(
    lesson_id, sequence_id, title
):
    """F162: a lesson and a lab of a course of the third batch link the
    course's name to its introduction, and do not without it."""
    path = ATLAS.path
    header = LessonHeader(path, path.lesson(lesson_id), None, (), AVAILABLE).markdown()
    without = LessonHeader(
        path, path.lesson(lesson_id), None, (), AVAILABLE - {sequence_id}
    ).markdown()

    assert (
        f"Introduction\n:   [{title}](../../../courses/{sequence_id}/index.html)\n"
        in header
    )
    assert "Introduction" not in without


@pytest.mark.parametrize("sequence_id", BATCH_3)
def test_a_batch_3_introduction_says_its_course_has_no_capstone_project(sequence_id):
    """Decision 43 and the editorial voice: a course without a capstone
    project says so; neither course of the third batch has one."""
    sequence = next(s for s in ATLAS.sequences() if s.id == sequence_id)
    capstone = " ".join(_data(sequence_id)["capstone"])

    assert not any(row.is_capstone for row in _content(sequence_id).sequence.rows)
    assert "no capstone project" in capstone
    assert sequence.title in _content(sequence_id).markdown()


@pytest.mark.parametrize(
    ("lesson_id", "course", "sequence_id", "title"),
    [
        (
            "experiment-specification",
            "[Classical mechanics](../../../courses/mechanics/index.html)",
            "reasoning",
            "Reliable scientific agents and experiment automation",
        ),
        (
            "autonomous-physics-lab",
            "[Electromagnetism](../../../courses/electromagnetism/index.html)",
            "reasoning",
            "Reliable scientific agents and experiment automation",
        ),
        (
            "from-question-to-research-plan",
            "[Classical mechanics](../../../courses/mechanics/index.html)",
            "autonomous-research",
            "Reproducible research with agents",
        ),
        (
            "scientific-research-workspace",
            "[Electromagnetism](../../../courses/electromagnetism/index.html)",
            "autonomous-research",
            "Reproducible research with agents",
        ),
    ],
)
def test_the_header_of_a_batch_4_lesson_links_to_both_introductions(
    lesson_id, course, sequence_id, title
):
    """F163: a lesson and the product capstone of a path of the fourth batch
    link their course and their path to the introductions, the course first;
    without the path's introduction only the course is linked."""
    path = ATLAS.path
    header = LessonHeader(path, path.lesson(lesson_id), None, (), AVAILABLE).markdown()
    without = LessonHeader(
        path, path.lesson(lesson_id), None, (), AVAILABLE - {sequence_id}
    ).markdown()

    assert (
        f"Introduction\n:   {course},"
        f" [{title}](../../../courses/{sequence_id}/index.html)\n" in header
    )
    assert f"Introduction\n:   {course}\n" in without


@pytest.mark.parametrize(
    ("sequence_id", "capstone"), [("reasoning", "SA9"), ("autonomous-research", "RR8")]
)
def test_a_batch_4_introduction_names_its_product_capstone_and_no_discovery(
    sequence_id, capstone
):
    """Issue #674: each introduction names its path's product capstone as
    the culmination, by reference, and says that what an agent or the
    capstone produces is not a discovery (docs/editorial-voice.md, "An AI
    result is never a discovery")."""
    data = _data(sequence_id)
    rows = [row for row in _content(sequence_id).sequence.rows if row.is_capstone]
    # The prose without its references ({sequence:law-discovery} is one).
    text = re.sub(
        r"\{[a-z]+:[^{}]*\}",
        "",
        " ".join(item for key, _, _ in SECTIONS for item in data[key]),
    )

    assert [row.label for row in rows] == [capstone]
    assert rows[0].kind == "product capstone" and rows[0].lesson is not None
    assert data["capstone"][0].startswith(
        f"The path ends in a product capstone, {{slot:{capstone}}}"
    )
    assert "not a discovery" in " ".join(data["capstone"])
    assert "discovery" not in text.replace("not a discovery", "").replace(
        "presented as a discovery", ""
    )


def test_the_header_without_introductions_is_what_it_was():
    path = ATLAS.path
    for lesson_id in ("kinematics", "symbolic-regression", "wave-equation"):
        lesson = path.lesson(lesson_id)
        plain = LessonHeader(path, lesson).markdown()
        linked = LessonHeader(path, lesson, None, (), AVAILABLE).markdown()
        stripped = re.sub(r"Introduction\n:   [^\n]*\n\n", "", linked)

        assert stripped == plain


def test_every_lesson_address_is_unchanged_by_the_introductions():
    # The introductions add pages under courses/ and links; no lesson page
    # moves: the lessons are still where the curriculum and the path say.
    for lesson in ATLAS.path.lessons:
        assert lesson.page.startswith("lessons/")
        assert (SITE_SOURCE / lesson.page).is_file()
    assert not any(lesson.page.startswith("courses/") for lesson in ATLAS.path.lessons)


# --- The search index --------------------------------------------------------


def _search_index_module():
    spec = importlib.util.spec_from_file_location(
        "search_index", SITE_SOURCE / "search-index.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_introduction_pages_are_not_left_out_of_the_search_index():
    module = _search_index_module()

    for sequence_id in INTRODUCED:
        assert f"courses/{sequence_id}/index.html" not in module.NOT_INDEXED


def test_the_post_render_step_keeps_the_entries_of_an_introduction(
    tmp_path, monkeypatch
):
    module = _search_index_module()
    page = tmp_path / "courses" / "mechanics" / "index.html"
    page.parent.mkdir(parents=True)
    page.write_text("<p>Why it matters</p>", encoding="utf-8")
    entries = [
        {
            "objectID": "a",
            "href": "courses/mechanics/index.html",
            "text": "Why it matters",
        },
        {"objectID": "b", "href": "path/index.html", "text": "navigation"},
    ]
    (tmp_path / "search.json").write_text(json.dumps(entries), encoding="utf-8")
    monkeypatch.setenv("QUARTO_PROJECT_OUTPUT_DIR", str(tmp_path))

    module.main()

    kept = json.loads((tmp_path / "search.json").read_text(encoding="utf-8"))
    assert [entry["href"] for entry in kept] == ["courses/mechanics/index.html"]


def test_the_build_check_fails_on_a_mismatch(tmp_path, capsys):
    from pbc.authoring.introductions import main

    assert main(["--site", str(SITE_SOURCE)]) == 0
    site = tmp_path / "site"
    shutil.copytree(SITE_SOURCE, site, ignore=shutil.ignore_patterns("_*"))
    (site / "courses/mechanics/index.qmd").unlink()
    assert main(["--site", str(site)]) == 1
    assert "has no page source" in capsys.readouterr().err


def test_the_header_of_a_lean_lesson_links_the_lean_introduction():
    # The Lean lessons have an introduction of their own (Issue #708): a
    # Lean lesson's header links it beside its subject course's.
    path = ATLAS.path
    lesson = path.lesson("collision-momentum-proved")
    header = LessonHeader(path, lesson, None, (), AVAILABLE).markdown()

    assert (
        "Introduction\n:   [Classical mechanics]"
        "(../../../courses/mechanics/index.html),"
        " [Beyond the curriculum: proofs in Lean]"
        "(../../../courses/lean/index.html)\n" in header
    )
    page = _content("lean").markdown()
    assert '<p class="intro-kicker">Beyond the curriculum, the Lean lessons</p>' in page
    assert "<img" not in page.split("## Why it matters")[0]
    assert "6 of 6 lessons are published" in page
