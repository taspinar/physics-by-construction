"""The reference curriculum file, the slot of a lesson, the prerequisite rule
over the graph, and the planned slots on the learning path page (ADR 013).

The progress of the curriculum is never written into a test: it is computed
from site/curriculum.yaml and the front matter of the lessons, and compared
with the generated view (#277)."""

import re
import shutil
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import pytest
import yaml
from support import part_b
from support.paths import REPO_ROOT, SITE_SOURCE

from pbc.authoring import COURSES, LearningPath
from pbc.authoring.atlas import (
    ASSET_REGISTER,
    ATLAS_FILE,
    CAPSTONE,
    Atlas,
    AtlasManifest,
    AtlasSection,
)
from pbc.authoring.path import (
    CURRICULUM_FILE,
    Curriculum,
    Lesson,
    LessonHeader,
    curriculum_problems,
    problems,
    read_lessons,
)

FILE = SITE_SOURCE / CURRICULUM_FILE


def data() -> dict:
    return yaml.safe_load(FILE.read_text(encoding="utf-8"))


# --- The file -----------------------------------------------------------------


# The Part B labels that requirements decision 42 retired (ADR 022 decision
# 1; docs/roadmap.md, "Retired Part B labels"): never a slot again.
RETIRED = [
    "AI0", "AI1", "AI2", "AI3", "AI4", "AI5", "AI7",
    "D2", "D6", "D7", "D8", "D9", "D10", "D11", "D12", "D13",
    "EV1", "EV2", "EV3", "EV4", "EV5",
    "R1", "R2", "R3", "R4", "R6",
]  # fmt: skip
# D14, the lesson on noisy trajectories, since Issue #708.
EXTENSIONS = ["AI6", "AI8", "D14", "D1", "D3", "D4", "D5", "R5"]


def test_the_file_holds_the_reference_curriculum_counted():
    # A change of these numbers is a reviewed change of the curriculum, and
    # docs/roadmap.md, "Slot mapping", is updated with it. The counts are
    # those of the core slots; the extension slots are counted apart
    # (ADR 022 decision 2).
    curriculum = Curriculum.read(SITE_SOURCE)
    core = curriculum.core
    in_course = Counter(slot.course for slot in core if slot.course)
    assert [in_course[course.id] for course in COURSES] == [17, 12, 9, 9, 10, 8, 10, 6]
    assert sum(in_course.values()) == 81
    in_path = Counter(slot.path for slot in core if slot.path)
    assert [in_path[path.id] for path in curriculum.paths] == [9, 10, 8, 7]
    assert sum(in_path.values()) == 34
    assert [slot.label for slot in core if slot.strand] == ["L1"]
    assert len(core) == 116
    assert [slot.label for slot in curriculum.slots if slot.extension] == EXTENSIONS
    assert len(curriculum.slots) == 116 + 8
    assert sum(slot.kind == "measured-data lab" for slot in core) == 16
    assert sum(slot.kind == "applied capstone" for slot in core) == 3
    assert sum(slot.kind == "product capstone" for slot in core) == 4


def test_the_method_paths_have_the_titles_of_decision_42_in_their_order():
    paths = Curriculum.read(SITE_SOURCE).paths
    assert [(path.id, path.title) for path in paths] == [
        ("reasoning", "Reliable scientific agents and experiment automation"),
        ("law-discovery", "Physical model discovery through active experiments"),
        # Autonomous research before benchmarking, whose lessons build on
        # it: the owner's decision of 2026-12-09 (Issue #708).
        ("autonomous-research", "Reproducible research with agents"),
        ("benchmarking", "Scientific agent evaluation and improvement"),
    ]


def test_no_retired_label_is_a_slot():
    labels = {slot.label for slot in Curriculum.read(SITE_SOURCE).slots}
    assert len(RETIRED) == 26
    assert not labels & set(RETIRED)
    # Nor does a lesson name one.
    assert not {lesson.slot for lesson in read_lessons(SITE_SOURCE)} & set(RETIRED)


def test_each_path_ends_its_core_with_its_product_capstone_and_then_its_extensions():
    curriculum = Curriculum.read(SITE_SOURCE)
    capstones = []
    for method_path in curriculum.paths:
        slots = curriculum.in_path(method_path)
        core = curriculum.core_in_path(method_path)
        assert slots[: len(core)] == core
        assert all(slot.extension for slot in slots[len(core) :])
        assert [slot.position for slot in slots] == list(range(1, len(slots) + 1))
        assert core[-1].kind == "product capstone"
        assert all(slot.kind == "lesson" for slot in core[:-1])
        capstones.append(core[-1].label)
    assert capstones == ["SA9", "MD10", "RR8", "AE7"]
    prefixes = {"reasoning": "SA", "law-discovery": "MD", "benchmarking": "AE",
                "autonomous-research": "RR"}  # fmt: skip
    for slot in curriculum.core:
        if slot.path:
            assert re.fullmatch(rf"{prefixes[slot.path]}[0-9]+", slot.label)


def roadmap_rows(heading: str, until: str) -> list[str]:
    """The rows of the roadmap's section ``heading`` up to ``until`` that
    begin with a slot label, as the rows that name a slot do."""
    roadmap = (REPO_ROOT / "docs" / "roadmap.md").read_text(encoding="utf-8")
    start = roadmap.index(heading)
    section = roadmap[start : roadmap.index(until, start)]
    return section.splitlines()


def test_every_slot_of_the_file_is_in_the_slot_mapping_of_the_roadmap():
    # Part A and the Lean slot from the slot mapping of the change cycle
    # final-curriculum; Part B from that of part-b-scientific-products-and-
    # research, whose core and extension rows begin with the label.
    final = roadmap_rows(
        "## Slot mapping (change cycle `final-curriculum`)",
        "### Enhancements of existing slots",
    )
    part_a = final[: final.index("### Part B, 33 slots")]
    lean = final[final.index("### The Lean slot and the lessons beyond the baseline") :]
    part_b = roadmap_rows(
        "## Slot mapping (change cycle `part-b-scientific-products-and-research`)",
        "### Retired Part B labels",
    )
    course_row = re.compile(r"^\| [a-z ]+ \| ([A-Z]+[0-9]+) \|")
    label_row = re.compile(r"^\| ([A-Z]+[0-9]+) \|")
    in_roadmap = [m.group(1) for line in part_a if (m := course_row.match(line))]
    in_roadmap += [m.group(1) for line in lean if (m := label_row.match(line))]
    in_roadmap += [m.group(1) for line in part_b if (m := label_row.match(line))]
    # A slot added later by a dated note of the owner's decision, which the
    # planning may add without changing a row (Issue #708: D14).
    in_roadmap += re.findall(
        r"the new extension slot ([A-Z]+[0-9]+) of", " ".join(part_b)
    )
    assert len(in_roadmap) == len(set(in_roadmap))
    assert set(in_roadmap) == {
        slot.label for slot in Curriculum.read(SITE_SOURCE).slots
    }


def test_the_labs_and_capstones_are_where_the_roadmap_puts_them():
    kinds = {slot.label: slot.kind for slot in Curriculum.read(SITE_SOURCE).slots}
    assert {label for label, kind in kinds.items() if kind == "applied capstone"} == {
        "T11",
        "EM9",
        "FL10",
    }
    assert {label for label, kind in kinds.items() if kind == "product capstone"} == {
        "SA9",
        "MD10",
        "AE7",
        "RR8",
    }
    assert {label for label, kind in kinds.items() if kind == "measured-data lab"} == {
        "M15", "M16", "T7", "T8", "W7", "W8", "EM7", "EM8",
        "FL7", "FL8", "Q7", "Q8", "AST8", "AST9", "MAT5", "MAT6",
    }  # fmt: skip


def test_the_teaching_order_of_the_file_is_not_the_label_order():
    curriculum = Curriculum.read(SITE_SOURCE)
    first = lambda *labels: [curriculum.index(label) for label in labels]  # noqa: E731
    for labels in (
        ("T0", "T1"),
        ("T6", "T10", "T11"),
        ("AST10", "AST4"),
        ("FL1", "FL4", "FL9", "FL5", "FL10"),
    ):
        indexes = first(*labels)
        assert indexes == sorted(indexes)
    assert (
        curriculum.index("AST10") < curriculum.index("AST4") < curriculum.index("AST5")
    )
    assert curriculum.index("T9") < curriculum.index("T10")


def broken(change) -> list[str]:
    content = data()
    change(content)
    return curriculum_problems(content)


def test_the_file_as_committed_has_no_problem():
    assert curriculum_problems(data()) == []


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (
            lambda d: d["slots"][0].update(course="chemistry"),
            "slot 'M1': 'chemistry' is not a course of the site",
        ),
        (
            lambda d: d["slots"].append(
                {
                    "label": "ZZ1",
                    "title": "x",
                    "kind": "lesson",
                    "path": "nowhere",
                    "position": 1,
                }
            ),
            "slot 'ZZ1': 'nowhere' is not a path of the curriculum",
        ),
        (
            lambda d: d["slots"][1].update(label="M1"),
            "slot 'M1': the label is used twice",
        ),
        (
            lambda d: d["slots"][0].pop("course"),
            "slot 'M1' has no home: name a course, a path, or a strand",
        ),
        (
            lambda d: d["slots"][0].update(path="reasoning"),
            "slot 'M1' has more than one home: course and path",
        ),
        (
            lambda d: d["slots"][0].update(difficulty=2),
            "slot 'M1': 'difficulty' belongs to the front matter of a lesson,"
            " not to the curriculum file",
        ),
        (
            lambda d: d["slots"][0].update(prerequisites=[]),
            "slot 'M1': 'prerequisites' belongs to the front matter of a"
            " lesson, not to the curriculum file",
        ),
        (
            lambda d: d["slots"][0].update(kind="seminar"),
            "slot 'M1': 'kind' must be one of lesson, measured-data lab,"
            " applied capstone, product capstone",
        ),
        (
            lambda d: d["slots"][0].update(extension=True),
            "slot 'M1': only a slot of a method path is an extension",
        ),
        (
            lambda d: slot_of(d, "SA1").update(extension="yes"),
            "slot 'SA1': 'extension' is true or absent, nothing else",
        ),
        (
            lambda d: slot_of(d, "SA9").update(extension=True),
            "slot 'SA9': a capstone is never an extension",
        ),
        (
            lambda d: slot_of(d, "SA8").update(extension=True),
            "slot 'SA9': a core slot of 'reasoning' comes after its extension"
            " slots; the extensions are listed after the core",
        ),
        (
            lambda d: slot_of(d, "SA9").update(kind="applied capstone"),
            "slot 'SA9': an applied capstone is homed in a course",
        ),
        (
            lambda d: slot_of(d, "T11").update(kind="product capstone"),
            "slot 'T11': a product capstone is homed in a method path",
        ),
        (
            lambda d: d["paths"].pop(),
            "'paths' must list the four method paths, with their identifiers"
            " and titles, in the order of METHOD_PATHS",
        ),
        (
            lambda d: d["paths"][0].update(id="renamed"),
            "'paths' must list the four method paths, with their identifiers"
            " and titles, in the order of METHOD_PATHS",
        ),
        (
            lambda d: d["paths"].append({"id": "extra", "title": "Extra"}),
            "'paths' must list the four method paths, with their identifiers"
            " and titles, in the order of METHOD_PATHS",
        ),
        (
            lambda d: d["courses"].pop(),
            "'courses' must list the eight courses of the site, with their"
            " identifiers and titles, in the order of COURSES",
        ),
        # A capstone integrates its sequence and is taught last (Issue #708).
        (
            lambda d: move_before(d, "T11", "T8"),
            "slot 'T11': a capstone is the last slot of its course"
            " 'thermodynamics'; it integrates what comes before it",
        ),
        (
            lambda d: (
                move_before(d, "SA9", "SA8"),
                slot_of(d, "SA9").update(position=8),
                slot_of(d, "SA8").update(position=9),
            ),
            "slot 'SA9': a capstone is the last core slot of its path"
            " 'reasoning'; it integrates what comes before it",
        ),
    ],
)
def test_a_file_outside_the_schema_is_rejected(change, expected):
    assert expected in broken(change)


def move_before(content: dict, label: str, before: str) -> None:
    slots = content["slots"]
    item = slot_of(content, label)
    slots.remove(item)
    slots.insert(slots.index(slot_of(content, before)), item)


def test_the_capstones_of_the_file_are_last_and_the_file_is_accepted():
    curriculum = Curriculum.read(SITE_SOURCE)
    for course in COURSES:
        slots = curriculum.in_course(course)
        assert all(not slot.is_capstone for slot in slots[:-1]), course.id
    for method_path in curriculum.paths:
        assert curriculum.core_in_path(method_path)[-1].is_capstone


def slot_of(content: dict, label: str) -> dict:
    return next(item for item in content["slots"] if item["label"] == label)


def test_extension_slots_are_counted_apart_and_only_core_slots_are_numbered():
    curriculum = Curriculum.read(SITE_SOURCE)
    reasoning = curriculum.path("reasoning")
    assert [s.label for s in curriculum.core_in_path(reasoning)][-1] == "SA9"
    assert [s.label for s in curriculum.extensions_in_path(reasoning)] == [
        "AI6",
        "AI8",
    ]
    assert len(curriculum.core) == len(curriculum.slots) - len(EXTENSIONS)


def test_reading_a_file_outside_the_schema_fails_with_every_problem(tmp_path: Path):
    content = data()
    content["slots"][0]["course"] = "chemistry"
    content["slots"][1]["label"] = "M1"
    (tmp_path / CURRICULUM_FILE).write_text(yaml.safe_dump(content), encoding="utf-8")

    with pytest.raises(ValueError) as error:
        Curriculum.read(tmp_path)

    assert "'chemistry' is not a course" in str(error.value)
    assert "the label is used twice" in str(error.value)


def test_a_site_without_the_file_has_no_curriculum(tmp_path: Path):
    assert Curriculum.read(tmp_path) == Curriculum()


# --- The slot of a lesson -----------------------------------------------------


def lesson(
    id: str,
    strand: str = "mechanics",
    order: int = 1,
    course: str = "mechanics",
    prerequisites: tuple[str, ...] = (),
    slot: str = "",
    methods: tuple[str, ...] = ("simulation",),
) -> Lesson:
    return Lesson(
        page=f"lessons/{strand}/{order:02d}-{id}/index.qmd",
        id=id,
        title=id.upper(),
        description="",
        strand=strand,
        order=order,
        difficulty=1,
        prerequisites=prerequisites,
        outside=(),
        course=course,
        methods=methods,
        outcomes=("One thing", "Another thing"),
        related=(),
        slot=slot,
    )


CURRICULUM = Curriculum.read(SITE_SOURCE)


def messages(lessons: list[Lesson]) -> list[str]:
    return [f"{p.page}: {p.message}" for p in problems(lessons, CURRICULUM)]


def test_a_lesson_may_fill_a_slot_of_its_course():
    assert messages([lesson("kinematics", slot="M1")]) == []


def test_a_slot_that_is_not_in_the_curriculum_is_reported():
    item = lesson("kinematics", slot="M99")
    assert messages([item]) == [
        f"{item.page}: 'lesson.slot' 'M99' is not a slot of the curriculum"
    ]


def test_a_slot_claimed_by_two_lessons_is_reported_on_the_later_one():
    first = lesson("kinematics", slot="M1")
    second = lesson("newton", order=2, slot="M1")
    assert messages([first, second]) == [
        f"{second.page}: slot 'M1' is already filled by {first.page}"
    ]


def test_a_slot_of_another_course_is_reported():
    item = lesson("kinematics", slot="T1")
    assert messages([item]) == [
        f"{item.page}: slot 'T1' is a slot of the course 'thermodynamics',"
        " but 'lesson.course' is 'mechanics'"
    ]


def test_a_slot_of_a_method_path_may_be_filled_by_a_lesson_of_any_course():
    mechanics = lesson(
        "agent", strand="agents-llm", slot="SA5", methods=("llm-agents",)
    )
    thermodynamics = lesson(
        "thermo-agent",
        strand="agents-llm",
        order=2,
        course="thermodynamics",
        slot="SA1",
        methods=("llm-agents",),
    )
    assert messages([mechanics, thermodynamics]) == []


def test_without_a_curriculum_no_slot_exists():
    item = lesson("kinematics", slot="M1")
    assert [p.message for p in problems([item])] == [
        "'lesson.slot' 'M1' is not a slot of the curriculum"
    ]


def test_the_published_lessons_that_fill_a_slot_carry_it():
    # The course and the slot of every lesson, as its front matter declares
    # them, read without pbc.authoring.path.
    sources = Progress.read(SITE_SOURCE)
    lessons = read_lessons(SITE_SOURCE)
    assert {item.id: (item.course, item.slot) for item in lessons} == sources.lessons
    assert sources.problems() == []
    slots = {item.id: item.slot for item in lessons}
    # The header of every lesson that fills a slot names it.
    path = LearningPath.read(SITE_SOURCE)
    for label, lesson_id in sources.filled().items():
        header = LessonHeader(path, path.lesson(lesson_id)).markdown()
        # The label alone: the lesson's own title is the one shown (#708).
        assert f"Slot\n:   {label}\n" in header
    # The Lean lessons beyond the baseline have no slot.
    for lesson_id in (
        "collision-momentum-proved",
        "symplectic-euler-conserved-energy",
        "lean-exercises-on-your-machine",
        "chirp-law-proved",
    ):
        assert slots[lesson_id] == ""
    # The gas lesson moved to its course by front matter, not by address (F70).
    gas = LearningPath.read(SITE_SOURCE).lesson("particles-in-a-box")
    assert (gas.course, gas.strand) == ("thermodynamics", "agents-abm")


def part_b_failures(site: Path) -> list[str]:
    """How the lessons of ``site`` differ from the inventory of the Part B
    migration (ADR 022 decision 4): an inventory lesson that moved, lost its
    page, or fills another slot, or a lesson outside the inventory in a slot
    the inventory fills. A new lesson in a free slot of a path is progress,
    not a difference (#277)."""
    lessons = {item.page: item for item in read_lessons(site)}
    found = []
    for moved in part_b.LESSONS:
        item = lessons.get(moved.page)
        if item is None:
            found.append(f"{moved.page}: the inventory lesson has no page")
            continue
        have = (item.id, item.strand, item.order, item.course, item.slot)
        want = (moved.id, moved.strand, moved.order, moved.course, moved.slot)
        if have != want:
            found.append(f"{moved.page}: {have}, the inventory gives {want}")
    inventory = {m.page for m in part_b.LESSONS}
    taken = {m.slot for m in part_b.LESSONS if m.slot}
    for item in lessons.values():
        if item.page not in inventory and item.slot in taken:
            found.append(f"{item.page}: fills {item.slot}, a slot of the inventory")
    return found


def test_the_published_part_b_lessons_fill_their_new_slots_and_nothing_else_moved():
    # The inventory of ADR 022 decision 4: 17 lessons move to a core slot,
    # 5 keep theirs as extensions, and the noise lesson, without a slot
    # then, fills the new extension slot D14 since Issue #708;
    # address, identifier, strand, order, and course are those of the base.
    # The inventory is the record of the migration, not the progress: a
    # lesson written after it fills a free slot with no edit of this test.
    curriculum = Curriculum.read(SITE_SOURCE)
    assert part_b_failures(SITE_SOURCE) == []
    slotted = [moved for moved in part_b.LESSONS if moved.slot]
    assert len(slotted) == 23
    core = [m for m in slotted if not curriculum.slot(m.slot).extension]
    extensions = [m for m in slotted if curriculum.slot(m.slot).extension]
    assert len(core) == 17
    assert sorted(m.slot for m in extensions) == [
        "AI6",
        "D1",
        "D14",
        "D3",
        "D4",
        "D5",
    ]
    assert all(m.slot == m.base_slot for m in extensions if m.base_slot)
    assert [m.slot for m in extensions if not m.base_slot] == ["D14"]
    assert all(m.base_slot in RETIRED for m in core)
    assert all(curriculum.slot(m.slot).path for m in slotted)


# --- Prerequisites as a graph (ADR 013 decision 8) ----------------------------

M1 = lesson("kinematics", slot="M1")
GAS = lesson(
    "gas", strand="agents-abm", course="thermodynamics", slot="T0", methods=("abm",)
)
T2 = lesson(
    "kinetic-theory",
    strand="thermodynamics",
    course="thermodynamics",
    prerequisites=("gas",),
    slot="T2",
)


def test_a_prerequisite_in_a_later_strand_is_accepted():
    # T2 builds on the model of the gas lesson T0, which lives in agents-abm,
    # after every thermodynamics lesson in the linear order.
    assert messages([M1, GAS, T2]) == []
    # The course view lists T0 first although its strand comes after.
    path = LearningPath((T2, M1, GAS), CURRICULUM)
    assert [item.id for item in path.in_course(COURSES[1])] == ["gas", "kinetic-theory"]


def test_a_mechanics_lesson_may_require_a_lean_lesson():
    proof = lesson("proof", strand="lean", methods=("lean",))
    needs = lesson("hamiltonian", order=2, prerequisites=("proof",), slot="M11")
    assert messages([M1, needs, proof]) == []


def test_a_prerequisite_later_in_the_same_strand_is_reported():
    early = lesson("kinematics", prerequisites=("newton",), slot="M1")
    later = lesson("newton", order=2, slot="M2")
    assert messages([early, later]) == [
        f"{early.page}: prerequisite 'newton' does not come earlier in its strand"
        " 'mechanics'",
        f"{early.page}: prerequisite 'newton' does not come earlier in the"
        " course Classical mechanics; the curriculum file orders the sequence",
    ]


def test_a_prerequisite_later_in_the_same_course_is_reported():
    # The curriculum orders a course (Issue #708): T0 before T2 in the file,
    # so T0 may not need T2, though T0's strand comes after T2's.
    gas = Lesson(**{**GAS.__dict__, "prerequisites": ("kinetic-theory",)})
    t2 = Lesson(**{**T2.__dict__, "prerequisites": ()})
    assert messages([M1, gas, t2]) == [
        f"{gas.page}: prerequisite 'kinetic-theory' does not come earlier in the"
        " course Thermodynamics and statistical physics; the curriculum file"
        " orders the sequence"
    ]


def test_a_prerequisite_in_another_sequence_may_come_later_on_the_route():
    # A mechanics lesson that needs a Lean lesson: the Lean lessons come after
    # the courses on the reading route, which ADR 013 decision 8 allows.
    proof = lesson("proof", strand="lean", methods=("lean",))
    needs = lesson("hamiltonian", order=2, prerequisites=("proof",), slot="M11")
    path = LearningPath((M1, needs, proof), CURRICULUM)
    assert path.route.index(proof) > path.route.index(needs)
    assert messages([M1, needs, proof]) == []


def test_a_cycle_across_strands_is_reported():
    first = lesson("kinematics", prerequisites=("gas",), slot="M1")
    gas = Lesson(**{**GAS.__dict__, "prerequisites": ("kinematics",)})
    assert messages([first, gas]) == [
        f"{first.page}: prerequisites form a cycle: kinematics -> gas -> kinematics"
    ]


def test_the_published_lessons_pass_the_checks():
    lessons = read_lessons(SITE_SOURCE)
    assert problems(lessons, Curriculum.read(SITE_SOURCE)) == []


def test_the_course_view_orders_by_slot_then_linear_order():
    unslotted = lesson("extra", order=3)
    t1 = lesson("t1", order=2, slot="M2")
    t0 = lesson("t0", order=1, slot="M16")
    # M16 is listed after M2 in the file; the lesson without a slot is last.
    path = LearningPath((t0, t1, unslotted), CURRICULUM)
    assert [item.id for item in path.in_course(COURSES[0])] == ["t1", "t0", "extra"]


# --- The path page: the sequences of the atlas (F133) -------------------------


def atlas_page(path: LearningPath, site: Path = SITE_SOURCE) -> str:
    """The sequences of the path page generated from ``path``, with the
    manifest of ``site``."""
    return str(AtlasSection(Atlas(path, AtlasManifest.read(site, path.curriculum))))


@pytest.fixture(scope="module")
def page() -> str:
    return atlas_page(LearningPath.read(SITE_SOURCE))


def sequence_of(page: str, anchor: str) -> str:
    """The HTML of the sequence with the id ``anchor``; empty without it."""
    found = re.search(rf'<details [^>]*id="{anchor}"[^>]*>.*?</details>', page)
    return found.group(0) if found else ""


def test_the_page_lists_every_published_lesson_under_its_course_and_path(page: str):
    path = LearningPath.read(SITE_SOURCE)
    for course in path.courses:
        section = sequence_of(page, f"course-{course.id}")
        for item in path.in_course(course):
            in_its_course = (
                path.curriculum.slot(item.slot).course
                if item.slot
                else "lean" not in item.methods
            )
            if in_its_course:
                assert f'data-lesson-id="{item.id}"' in section
            else:  # a slot of a path, or a Lean lesson: not under its course
                assert f'data-lesson-id="{item.id}"' not in section
    for method_path in path.paths:
        section = sequence_of(page, f"path-{method_path.id}")
        ids = re.findall(r'<li [^>]*data-lesson-id="([^"]+)"', section)
        assert ids == [item.id for item in path.in_path(method_path)]


def test_the_paths_come_after_the_courses_and_before_the_lean_entry(page: str):
    order = [page.index(f'id="{anchor}"') for anchor in ("courses", "paths", "lean")]
    assert order == sorted(order)


def test_every_unfilled_slot_is_planned_once_in_its_sequence(page: str):
    path = LearningPath.read(SITE_SOURCE)
    planned = PLANNED_LABEL.findall(page)
    expected = [
        slot.label for course in COURSES for slot in path.planned_in_course(course)
    ]
    expected += [
        slot.label for method in path.paths for slot in path.planned_in_path(method)
    ]
    expected += [
        slot.label
        for slot in path.curriculum.slots
        if not (slot.course or slot.path) and slot.label not in path.filled()
    ]
    assert planned == expected
    # The expectation computed from the sources: the unfilled slots of each
    # course, then of every path, then of the strands, in the order of the YAML.
    sources = Progress.read(SITE_SOURCE)
    assert planned == sources.page_planned()
    # A slot is filled or planned, never both, and every slot is on the page
    # once, as one or the other.
    assert not set(sources.filled()) & set(planned)
    assert not path.filled() & set(planned)
    shown = [
        label
        for label in (slot["label"] for slot in sources.slots)
        if (label in sources.filled()) != (label in planned)
    ]
    assert shown == [slot["label"] for slot in sources.slots]


def test_every_course_and_path_has_its_sequence_with_or_without_a_lesson(page: str):
    sources = Progress.read(SITE_SOURCE)
    for course_id in sources.courses:
        assert sequence_of(page, f"course-{course_id}")
    for path_id in sources.paths:
        assert sequence_of(page, f"path-{path_id}")


def test_a_planned_slot_has_no_link_and_no_card(page: str):
    blocks = re.findall(r'<li class="[^"]*planned-slot[^"]*".*?</li>', page, re.S)
    assert blocks
    for block in blocks:
        assert "<a " not in block and "path-card" not in block
        assert ">planned</span>" in block


def test_a_lesson_is_a_row_once(page: str):
    path = LearningPath.read(SITE_SOURCE)
    cards = re.findall(r'<li class="path-card[^"]*"[^>]*data-lesson-id="([^"]+)"', page)
    # The canonical place of a lesson on the page is its row, once.
    assert sorted(cards) == sorted(item.id for item in path.lessons)
    # The cards' progress segments name each lesson of a core once more, and
    # link nothing; an optional extension has its row only.
    ticks = re.findall(r'<i class="path-link" data-lesson-id="([^"]+)"></i>', page)
    extensions = {
        item.id for item in path.lessons if item.slot and path.slot_of(item).extension
    }
    assert extensions
    assert sorted(ticks) == sorted(set(cards) - extensions)


def test_the_header_shows_the_slot_and_the_position_in_the_path():
    # The Slot row shows the label alone; the place is the first row, in the
    # lesson's own course or path (Issue #708).
    path = LearningPath.read(SITE_SOURCE)
    course_lesson = LessonHeader(path, path.lesson("kinematics")).markdown()
    assert "Slot\n:   M1\n" in course_lesson
    assert "#course-mechanics), lesson 1 of 17\n" in course_lesson
    path_lesson = LessonHeader(path, path.lesson("agent-experiment")).markdown()
    assert "Slot\n:   SA5\n" in path_lesson
    assert (
        "Method path\n:   [Reliable scientific agents and experiment automation]"
        "(../../../path/index.html#path-reasoning), lesson 5 of 9\n" in path_lesson
    )
    # An extension slot is named as one, with no number among the core slots.
    extension = LessonHeader(path, path.lesson("discovering-gravity")).markdown()
    assert (
        "Method path\n:   [Physical model discovery through active experiments]"
        "(../../../path/index.html#path-law-discovery), an optional extension\n"
        in extension
    )
    assert "Slot\n:   D4\n" in extension
    gas = LessonHeader(path, path.lesson("particles-in-a-box")).markdown()
    assert "Slot\n:   T0\n" in gas
    assert (
        "Course\n:   [Thermodynamics and statistical physics]"
        "(../../../path/index.html#course-thermodynamics), lesson 1 of 12\n" in gas
    )


def test_a_course_lists_lessons_and_planned_slots_in_the_order_of_the_file(page: str):
    path = LearningPath.read(SITE_SOURCE)
    for course in path.courses:
        section = sequence_of(page, f"course-{course.id}")
        rows = page_rows(section)
        shown = [
            path.lesson(value).slot if kind == "lesson" else value
            for kind, value in rows
        ]
        capstones = [
            s.label for s in path.curriculum.in_course(course) if s.kind == CAPSTONE
        ]
        # The capstone comes last; the other slots in the order of the file.
        if capstones:
            assert shown[-len(capstones) :] == capstones
            shown = shown[: -len(capstones)]
        indexes = [path.curriculum.index(label) for label in shown if label]
        assert indexes == sorted(indexes)
        # A lesson without a slot comes after every other slot.
        assert shown == [label for label in shown if label] + [
            label for label in shown if not label
        ]
        slots = path.curriculum.in_course(course)
        assert len([label for label in shown if label]) + len(capstones) == len(slots)


def test_the_page_opens_no_sequence_and_loads_nothing_from_outside(page: str):
    # None open at load (Issue #483): the eight courses, the four paths, and
    # the Lean entry.
    assert [" open" in tag for tag in re.findall(r"<details [^>]*>", page)] == [
        False
    ] * (len(COURSES) + 5)
    sources = re.findall(r'(?:src|href)="(https?:[^"]+|//[^"]+)"', page)
    assert sources == []
    assert atlas_page(LearningPath.read(SITE_SOURCE)) == page
    ids = re.findall(r' id="([^"]+)"', page)
    assert len(ids) == len(set(ids))


def test_the_page_script_stores_nothing():
    script = (SITE_SOURCE / "learner" / "atlas.js").read_text(encoding="utf-8")
    for forbidden in ("localStorage", "sessionStorage", "document.cookie", "fetch("):
        assert forbidden not in script


# --- The expected progress, computed from the sources (#277) -----------------
#
# The progress of the curriculum (which slots the lessons fill, which are
# planned, and in which order the page shows them) is computed here from
# site/curriculum.yaml and the front matter of the lessons, without
# pbc.authoring.path, and compared with the generated view: LearningPath and
# the learning path page. A new lesson therefore needs no edit of a test, and
# a mismatch between the sources and the view still fails.

LESSON_FRONT_MATTER = re.compile(r"\A---\n(.*?\n)(?:---|\.\.\.)[ \t]*\n", re.S)


@dataclass(frozen=True)
class Progress:
    """What the sources declare: the courses and paths of the YAML in their
    order, its slots in teaching order, and the course and slot of each
    lesson by id, in the order of the lesson files."""

    courses: tuple[str, ...]
    paths: tuple[str, ...]
    slots: tuple[dict, ...]
    lessons: dict[str, tuple[str, str]]  # id -> (course, slot or "")
    lean: frozenset[str] = frozenset()  # the lessons whose methods include Lean

    @classmethod
    def read(cls, site: Path) -> Progress:
        content = yaml.safe_load((site / "curriculum.yaml").read_text(encoding="utf-8"))
        lessons = {}
        lean = set()
        for page in sorted((site / "lessons").glob("*/*/index.qmd")):
            match = LESSON_FRONT_MATTER.match(page.read_text(encoding="utf-8"))
            assert match, f"{page} has no front matter"
            meta = yaml.safe_load(match.group(1))["lesson"]
            lessons[str(meta["id"])] = (
                str(meta["course"]),
                str(meta.get("slot") or ""),
            )
            if "lean" in (meta.get("methods") or []):
                lean.add(str(meta["id"]))
        return cls(
            tuple(item["id"] for item in content["courses"]),
            tuple(item["id"] for item in content["paths"]),
            tuple(content["slots"]),
            lessons,
            frozenset(lean),
        )

    def problems(self) -> list[str]:
        """A slot a lesson names that is not in the YAML, that is the slot of
        another course, or that another lesson already fills."""
        found = []
        homes = {slot["label"]: slot.get("course", "") for slot in self.slots}
        filled: dict[str, str] = {}
        for lesson_id, (course, label) in self.lessons.items():
            if not label:
                continue
            if label not in homes:
                found.append(f"{lesson_id}: slot {label!r} is not in the curriculum")
            elif homes[label] and homes[label] != course:
                found.append(
                    f"{lesson_id}: slot {label!r} is a slot of {homes[label]!r},"
                    f" not of {course!r}"
                )
            if label in filled:
                found.append(
                    f"{lesson_id}: slot {label!r} is already filled by {filled[label]}"
                )
            filled.setdefault(label, lesson_id)
        return found

    def filled(self) -> dict[str, str]:
        """The label of each slot a lesson fills, and the lesson."""
        return {
            label: lesson_id for lesson_id, (_, label) in self.lessons.items() if label
        }

    def shown_courses(self) -> list[str]:
        """The courses with a lesson, in the order of the YAML."""
        return [
            course
            for course in self.courses
            if any(home == course for home, _ in self.lessons.values())
        ]

    def planned_courses(self) -> list[str]:
        return [course for course in self.courses if course not in self.shown_courses()]

    def rows(self, key: str, home: str) -> list[tuple[str, str]]:
        """The rows of the course or path ``home`` in the order of the YAML:
        ("lesson", id) for a slot of ``home`` that a lesson fills,
        ("planned", label) for one that none fills, and, under a course, also
        ("lesson", id) for a lesson of the course that fills a slot of a path
        or a strand."""
        filled = self.filled()
        rows = []
        for slot in self.slots:
            label = slot["label"]
            if slot.get(key) == home:
                rows.append(
                    ("lesson", filled[label]) if label in filled else ("planned", label)
                )
            elif (
                key == "course"
                and label in filled
                and not slot.get("course")
                and self.lessons[filled[label]][0] == home
            ):
                rows.append(("lesson", filled[label]))
        return rows

    def extensions(self, key: str, home: str) -> list[str]:
        """The labels of the extension slots of ``home``, in the YAML order."""
        return [
            slot["label"]
            for slot in self.slots
            if slot.get(key) == home and slot.get("extension")
        ]

    def planned(self, key: str, home: str) -> list[str]:
        return [label for kind, label in self.rows(key, home) if kind == "planned"]

    def unslotted(self, course: str) -> set[str]:
        """The lessons of the course without a slot: shown after every slot."""
        return {
            lesson_id
            for lesson_id, (home, label) in self.lessons.items()
            if home == course and not label
        }

    def sequence_rows(self, key: str, home: str) -> list[tuple[str, str]]:
        """The rows of the sequence of the course or path ``home`` on the
        atlas page, in the order of the YAML: ("lesson", id) for a slot of
        ``home`` that a lesson fills and ("planned", label) for one that none
        fills. A lesson of a course that fills a slot of a path is a row of
        the path, not of its course."""
        filled = self.filled()
        rows = [
            ("lesson", filled[slot["label"]])
            if slot["label"] in filled
            else ("planned", slot["label"])
            for slot in self.slots
            if slot.get(key) == home
        ]
        # A capstone's row is the last of its course, after the lessons
        # without a slot (compared apart, see ``capstone_rows``).
        return [row for row in rows if row not in self.capstone_rows(key, home)]

    def capstone_rows(self, key: str, home: str) -> list[tuple[str, str]]:
        """The rows of the capstone slots of the course or path ``home``."""
        filled = self.filled()
        return [
            ("lesson", filled[slot["label"]])
            if slot["label"] in filled
            else ("planned", slot["label"])
            for slot in self.slots
            if slot.get(key) == home and slot["kind"] == "applied capstone"
        ]

    def strand_rows(self) -> list[tuple[str, str]]:
        """The rows of the slots of no course and no path (the Lean strand)."""
        filled = self.filled()
        return [
            ("lesson", filled[slot["label"]])
            if slot["label"] in filled
            else ("planned", slot["label"])
            for slot in self.slots
            if not (slot.get("course") or slot.get("path"))
        ]

    def beyond(self, course: str) -> set[str]:
        """The lessons of the course without a slot that are not Lean
        lessons: rows of the course after its slots."""
        return self.unslotted(course) - self.lean

    def page_planned(self) -> list[str]:
        """The planned slots in the order of the page: those of each course,
        then those of every path, then those of the strands."""
        rows = [
            row
            for c in self.courses
            for row in (
                *self.sequence_rows("course", c),
                *self.capstone_rows("course", c),
            )
        ]
        rows += [
            row
            for p in self.paths
            for row in (*self.sequence_rows("path", p), *self.capstone_rows("path", p))
        ]
        rows += self.strand_rows()
        return [label for kind, label in rows if kind == "planned"]


def counts(lessons: int, planned: int) -> list[str]:
    """What the row of a sequence says of its lessons (Issue #483: the one
    count on the row, no second one in the content)."""
    return [f"{lessons} published" + (f" · {planned} planned" if planned else "")]


def shown_counts(section: str) -> list[str]:
    assert "atlas-counts" not in section
    return re.findall(r'<span class="atlas-card-count">([^<]*)</span>', section)


PLANNED_LABEL = re.compile(
    r'<li class="[^"]*planned-slot[^"]*" data-state="planned">'
    r'<span class="atlas-label">([A-Z]+[0-9]+)</span>'
)
PAGE_ROW = re.compile(
    r'<li class="path-card[^"]*" data-state="published" data-lesson-id="([^"]+)"'
    r'|<li class="[^"]*planned-slot[^"]*" data-state="planned">'
    r'<span class="atlas-label">([A-Z]+[0-9]+)</span>'
)


def extension_group(section: str) -> str:
    """The group of the optional extensions of a path's panel; empty without
    one."""
    found = re.search(r'<section class="atlas-extensions".*?</section>', section)
    return found.group(0) if found else ""


def page_rows(section: str) -> list[tuple[str, str]]:
    return [
        ("lesson", lesson_id) if lesson_id else ("planned", label)
        for lesson_id, label in PAGE_ROW.findall(section)
    ]


def mismatches(sources: Progress, path: LearningPath, page: str) -> list[str]:
    """Every way the view differs from the progress the sources declare, and
    every problem of the sources themselves."""
    found = sources.problems()

    def compare(what: str, view: object, expected: object) -> None:
        if view != expected:
            found.append(f"{what}: the view shows {view}, the sources give {expected}")

    compare(
        "the course and the slot of each lesson",
        {item.id: (item.course, item.slot) for item in path.lessons},
        sources.lessons,
    )
    compare(
        "the courses with a lesson",
        [c.id for c in path.courses],
        sources.shown_courses(),
    )
    compare(
        "the courses without a lesson",
        [c.id for c in path.planned_courses],
        sources.planned_courses(),
    )
    courses = {course.id: course for course in COURSES}
    for course_id in sources.shown_courses():
        course = courses[course_id]
        rows = sources.rows("course", course_id)
        slotted = [value for kind, value in rows if kind == "lesson"]
        taught = [item.id for item in path.in_course(course)]
        compare(f"the slotted lessons of {course_id}", taught[: len(slotted)], slotted)
        compare(
            f"the lessons of {course_id} without a slot",
            set(taught[len(slotted) :]),
            sources.unslotted(course_id),
        )
        compare(
            f"the planned slots of {course_id}",
            [slot.label for slot in path.planned_in_course(course)],
            sources.planned("course", course_id),
        )
        section = sequence_of(page, f"course-{course_id}")
        if not section:
            found.append(f"the page has no sequence of the course {course_id}")
            continue
        page_rows_expected = sources.sequence_rows("course", course_id)
        capstones = sources.capstone_rows("course", course_id)
        shown = page_rows(section)
        compare(
            f"the rows of {course_id} on the page",
            shown[: len(page_rows_expected)],
            page_rows_expected,
        )
        compare(
            f"the rows of {course_id} without a slot on the page",
            set(
                value
                for _, value in shown[
                    len(page_rows_expected) : len(shown) - len(capstones)
                ]
            ),
            sources.beyond(course_id),
        )
        compare(
            f"the capstone of {course_id}, last on the page",
            shown[len(shown) - len(capstones) :] if capstones else [],
            capstones,
        )
        page_rows_expected = page_rows_expected + capstones
        planned = sum(kind == "planned" for kind, _ in page_rows_expected)
        compare(
            f"the count of {course_id} on the page",
            shown_counts(section),
            counts(
                len(page_rows_expected) - planned + len(sources.beyond(course_id)),
                planned,
            ),
        )
    for method_path in path.paths:
        rows = sources.rows("path", method_path.id)
        compare(
            f"the lessons of the path {method_path.id}",
            [item.id for item in path.in_path(method_path)],
            [value for kind, value in rows if kind == "lesson"],
        )
        compare(
            f"the planned slots of the path {method_path.id}",
            [slot.label for slot in path.planned_in_path(method_path)],
            sources.planned("path", method_path.id),
        )
        section = sequence_of(page, f"path-{method_path.id}")
        if not section:
            found.append(f"the page has no sequence of the path {method_path.id}")
            continue
        compare(
            f"the rows of the path {method_path.id} on the page",
            page_rows(section),
            rows,
        )
        # The counts are those of the core rows; the extension rows, after
        # them, are counted apart in their own group (ADR 022 decision 2).
        extensions = sources.extensions("path", method_path.id)
        core = rows[: len(rows) - len(extensions)]
        planned = sum(kind == "planned" for kind, _ in core)
        compare(
            f"the count of the path {method_path.id} on the page",
            shown_counts(section),
            counts(len(core) - planned, planned),
        )
        compare(
            f"the optional extensions of the path {method_path.id} on the page",
            page_rows(extension_group(section)),
            rows[len(core) :],
        )
    section = sequence_of(page, "lean")
    strand = sources.strand_rows()
    shown = page_rows(section)
    compare("the rows of the strands on the page", shown[: len(strand)], strand)
    compare(
        "the Lean lessons without a slot on the page",
        set(value for _, value in shown[len(strand) :]),
        {lesson for lesson in sources.lean if not sources.lessons[lesson][1]},
    )
    compare(
        "the planned slots on the page",
        PLANNED_LABEL.findall(page),
        sources.page_planned(),
    )
    return found


def view_failures(site: Path) -> list[str]:
    """The mismatches between the sources of ``site`` and the view generated
    from them; a view that rejects the sources is one."""
    sources = Progress.read(site)
    try:
        path = LearningPath.read(site)
    except ValueError as error:
        return [*sources.problems(), f"the view rejects the sources: {error}"]
    return mismatches(sources, path, atlas_page(path, site))


def test_the_view_shows_the_progress_the_sources_declare():
    assert view_failures(SITE_SOURCE) == []


# --- The check still fails (#277) ---------------------------------------------


def site_copy(tmp_path: Path) -> Path:
    """A throwaway copy of the sources of the progress: the curriculum file,
    the lesson pages, and the atlas manifest with the register it names."""
    shutil.copy(FILE, tmp_path / CURRICULUM_FILE)
    shutil.copy(SITE_SOURCE / ATLAS_FILE, tmp_path / ATLAS_FILE)
    (tmp_path / "assets").mkdir()
    shutil.copy(SITE_SOURCE / ASSET_REGISTER, tmp_path / ASSET_REGISTER)
    for page in (SITE_SOURCE / "lessons").glob("*/*/index.qmd"):
        target = tmp_path / page.relative_to(SITE_SOURCE)
        target.parent.mkdir(parents=True)
        shutil.copy(page, target)
    return tmp_path


def front_matter(page: Path) -> tuple[dict, str]:
    text = page.read_text(encoding="utf-8")
    match = LESSON_FRONT_MATTER.match(text)
    assert match
    return yaml.safe_load(match.group(1)), text[match.end() :]


def write_front_matter(page: Path, content: dict, body: str = "") -> None:
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(
        f"---\n{yaml.safe_dump(content, sort_keys=False)}---\n{body}", encoding="utf-8"
    )


def page_of(site: Path, lesson_id: str) -> Path:
    for page in (site / "lessons").glob("*/*/index.qmd"):
        if front_matter(page)[0]["lesson"]["id"] == lesson_id:
            return page
    raise LookupError(lesson_id)


def first_slot_of(course: str) -> str:
    return next(
        slot["label"] for slot in data()["slots"] if slot.get("course") == course
    )


@pytest.mark.parametrize(
    ("slot", "expected"),
    [
        ("M99", "kinematics: slot 'M99' is not in the curriculum"),
        (first_slot_of("quantum"), "is a slot of 'quantum', not of 'mechanics'"),
        ("M2", "slot 'M2' is already filled by"),
    ],
)
def test_a_lesson_whose_front_matter_names_the_wrong_slot_fails(
    tmp_path: Path, slot: str, expected: str
):
    site = site_copy(tmp_path)
    page = page_of(site, "kinematics")
    content, body = front_matter(page)
    content["lesson"]["slot"] = slot
    write_front_matter(page, content, body)

    failures = view_failures(site)

    assert any(expected in failure for failure in failures), failures


class FillsLess(LearningPath):
    """A defective view: it forgets that a lesson fills one slot, so the page
    shows that slot as planned."""

    def filled(self) -> frozenset[str]:
        filled = super().filled()
        return filled - {min(filled)}


class DropsPlanned(LearningPath):
    """A defective view: it drops the last planned slot of each course and
    path."""

    def planned_in_course(self, course):
        return super().planned_in_course(course)[:-1]

    def planned_in_path(self, path):
        return super().planned_in_path(path)[:-1]


@pytest.mark.parametrize("view", [FillsLess, DropsPlanned])
def test_a_view_that_misstates_the_planned_slots_fails(view: type[LearningPath]):
    path = LearningPath.read(SITE_SOURCE)
    defective = view(path.lessons, path.curriculum)

    failures = mismatches(Progress.read(SITE_SOURCE), defective, atlas_page(defective))

    assert any("planned" in failure for failure in failures), failures


def test_a_page_that_shows_a_filled_slot_as_planned_or_drops_one_fails(page: str):
    sources = Progress.read(SITE_SOURCE)
    path = LearningPath.read(SITE_SOURCE)
    label, lesson_id = next(iter(sources.filled().items()))
    planned = (
        '<li class="atlas-row planned-slot" data-state="planned">'
        f'<span class="atlas-label">{label}</span></li>'
    )
    row = re.search(
        rf'<li class="path-card[^"]*" data-state="published"'
        rf' data-lesson-id="{lesson_id}"',
        page,
    ).group(0)
    shown_as_planned = page.replace(row, planned + row, 1)
    dropped = re.sub(r'<li class="[^"]*planned-slot.*?</li>', "", page, count=1)

    for broken_page in (shown_as_planned, dropped):
        assert broken_page != page
        failures = mismatches(sources, path, broken_page)
        assert any("the planned slots on the page" in item for item in failures)


def test_a_new_lesson_that_fills_a_slot_needs_no_edit_of_a_test(tmp_path: Path):
    site = site_copy(tmp_path)
    before = Progress.read(site)
    if not any(before.planned("course", c) for c in before.shown_courses()):
        # Every course slot is filled (since FL10 and EM7): free the slot of
        # the newest lesson of the last course in the copy, so the test still
        # writes a new lesson into a planned course slot.
        course = before.shown_courses()[-1]
        newest = max((site / "lessons" / course).glob("*/index.qmd"))
        shutil.rmtree(newest.parent)
        before = Progress.read(site)
    course = next(c for c in before.shown_courses() if before.planned("course", c))
    label = before.planned("course", course)[0]
    pages = sorted((site / "lessons" / course).glob("*/index.qmd"))
    template, _ = front_matter(pages[-1])
    order = max(front_matter(page)[0]["lesson"]["order"] for page in pages) + 1
    template["title"] = "A throwaway lesson"
    template["lesson"].update(
        id="throwaway-lesson",
        order=order,
        slot=label,
        prerequisites={"lessons": [], "outside": []},
        related=[],
    )
    write_front_matter(
        site / "lessons" / course / f"{order:02d}-throwaway" / "index.qmd", template
    )

    after = Progress.read(site)

    assert after.filled()[label] == "throwaway-lesson"
    assert label not in after.page_planned()
    assert len(after.page_planned()) == len(before.page_planned()) - 1
    assert view_failures(site) == []


def free_path_slot(site: Path) -> tuple[str, str]:
    """A planned slot of a method path, and the course of a lesson of that
    path, by the sources."""
    progress = Progress.read(site)
    curriculum = Curriculum.read(site)
    for method_path in curriculum.paths:
        planned = progress.planned("path", method_path.id)
        if planned:
            return planned[0], method_path.id
    raise LookupError("every slot of every path is filled")


def test_a_new_lesson_in_a_free_slot_of_a_path_needs_no_edit_of_a_test(
    tmp_path: Path,
):
    # #277: the Part B inventory check compared the filled path slots with
    # the inventory, so the first lesson written into a path slot failed it.
    site = site_copy(tmp_path)
    label, _ = free_path_slot(site)
    moved = part_b.LESSONS[0]
    template, _ = front_matter(site / moved.page)
    pages = sorted((site / "lessons" / moved.strand).glob("*/index.qmd"))
    order = max(front_matter(page)[0]["lesson"]["order"] for page in pages) + 1
    template["title"] = "A throwaway path lesson"
    template["lesson"].update(
        id="throwaway-path-lesson",
        order=order,
        slot=label,
        prerequisites={"lessons": [], "outside": []},
        related=[],
    )
    write_front_matter(
        site / "lessons" / moved.strand / f"{order:02d}-throwaway" / "index.qmd",
        template,
    )

    assert Progress.read(site).filled()[label] == "throwaway-path-lesson"
    assert part_b_failures(site) == []
    assert view_failures(site) == []


def test_an_inventory_lesson_that_moves_or_a_lesson_in_its_slot_still_fails(
    tmp_path: Path,
):
    site = site_copy(tmp_path)
    label, _ = free_path_slot(site)
    moved = next(m for m in part_b.LESSONS if m.slot)
    page = site / moved.page
    content, body = front_matter(page)
    content["lesson"]["slot"] = label
    write_front_matter(page, content, body)

    assert any(
        failure.startswith(f"{moved.page}: ") and "the inventory gives" in failure
        for failure in part_b_failures(site)
    )

    other = next(
        item
        for item in read_lessons(site)
        if item.page not in {m.page for m in part_b.LESSONS}
    )
    content, body = front_matter(site / other.page)
    content["lesson"]["slot"] = moved.slot
    write_front_matter(site / other.page, content, body)

    assert f"{other.page}: fills {moved.slot}, a slot of the inventory" in (
        part_b_failures(site)
    )
