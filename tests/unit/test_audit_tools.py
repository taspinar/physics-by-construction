"""The tools of the completion audit under tools/audit/ (F112, Issue #151)."""

import importlib.util
import json
import math
from pathlib import Path

import pytest
from PIL import Image
from support.paths import REPO_ROOT, SITE_SOURCE

from pbc.authoring.path import Curriculum, read_lessons


def tool(name: str):
    path = REPO_ROOT / "tools" / "audit" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


reproduction = tool("reproduce_lessons")
walking = tool("walk_site")


# --- The reproduction -----------------------------------------------------------


def results(directory: Path, page: Path, shown: str = "1.50") -> tuple[Path, Path]:
    """The results of an experiment, and a page that shows ``shown``."""
    directory.mkdir()
    page.mkdir()
    found = {"numbers": {"speed": "1.50"}, "figures": ["fig-a.png"], "tables": {}}
    found |= {"outputs": {}, "displays": {}, "widgets": ["w.json"]}
    (directory / "results.json").write_text(json.dumps(found))
    (directory / "w.json").write_text(json.dumps({"x": [1.0, 2.0]}))
    figures = page / "index_files" / "figure-html"
    figures.mkdir(parents=True)
    Image.new("RGB", (2, 2), "white").save(directory / "fig-a.png")
    Image.new("RGB", (2, 2), "white").save(
        figures / "fig-a-output-1.png", compress_level=1
    )
    data = json.dumps({"x": [1.0, 2.0 + 1e-15]})
    (page / "index.html").write_text(
        f"<main><p>The speed is {shown} m/s.</p>"
        f'<script type="application/json" id="w-data">{data}</script></main>'
    )
    (page / "index.qmd").write_text('The speed is `{python} result["speed"]` m/s.\n')
    return directory, page


def test_other_bytes_and_round_off_are_no_difference_in_a_number(tmp_path):
    ours, page = results(tmp_path / "ours", tmp_path / "page")
    widgets, problems = reproduction.compare_results(
        ours, page / "index.html", page / "index.qmd"
    )
    # The bytes of the picture are compared elsewhere, as a picture. This
    # also holds the words of compare_with_page that the tool reads.
    assert problems == []
    assert 0 < widgets["w"] < reproduction.WIDGET_TOLERANCE


def test_another_number_and_another_widget_are_differences(tmp_path):
    ours, page = results(tmp_path / "ours", tmp_path / "page", shown="1.51")
    (ours / "w.json").write_text(json.dumps({"x": [1.0, 2.001]}))
    _, problems = reproduction.compare_results(
        ours, page / "index.html", page / "index.qmd"
    )
    assert len(problems) == 2
    assert "speed" in problems[0] and "widget w" in problems[1]


@pytest.mark.parametrize(
    "ours, theirs, expected",
    [
        ({"a": [1, 2.0]}, {"a": [1, 2.0]}, 0.0),
        ({"a": 2.0}, {"a": 1.0}, 0.5),
        ({"a": 1.0}, {"b": 1.0}, reproduction.NOT_A_NUMBER),
        ([1.0], [1.0, 2.0], reproduction.NOT_A_NUMBER),
        (["yes"], ["no"], reproduction.NOT_A_NUMBER),
        ([True], [0], reproduction.NOT_A_NUMBER),
    ],
)
def test_the_relative_difference_of_two_widgets(ours, theirs, expected):
    assert reproduction.relative_difference(ours, theirs) == expected


def test_a_difference_that_is_no_number_is_recorded_as_standard_json(tmp_path):
    ours, page = results(tmp_path / "ours", tmp_path / "page")
    (ours / "w.json").write_text(json.dumps({"x": [1.0, "two"]}))
    widgets, problems = reproduction.compare_results(
        ours, page / "index.html", page / "index.qmd"
    )
    assert len(problems) == 1 and "widget w" in problems[0]
    text = reproduction.serialised({"widgets": widgets})
    assert json.loads(text, parse_constant=pytest.fail) == {
        "widgets": {"w": reproduction.NOT_A_NUMBER}
    }
    with pytest.raises(ValueError):
        reproduction.serialised({"widgets": {"w": math.inf}})


@pytest.mark.parametrize("audit", ["f112", "f180"])
def test_the_records_of_the_audits_are_standard_json(audit):
    files = sorted((REPO_ROOT / "docs" / "reviews" / audit).glob("*.json"))
    assert files
    for file in files:
        json.loads(file.read_text(encoding="utf-8"), parse_constant=pytest.fail)


def test_a_lesson_is_in_one_class():
    assert reproduction.class_of([], same_bytes=True) == "identical"
    assert reproduction.class_of([], same_bytes=False) == "equal-at-precision"
    assert reproduction.class_of(["a number"], same_bytes=True) == "differs"


def test_the_pixels_of_two_pictures_are_counted(tmp_path):
    first = Image.new("RGB", (3, 2), (10, 10, 10))
    first.save(tmp_path / "a.png")
    first.putpixel((0, 0), (10, 17, 10))
    first.save(tmp_path / "b.png")
    Image.new("RGB", (2, 2)).save(tmp_path / "c.png")
    found = reproduction.compare_images(tmp_path / "a.png", tmp_path / "b.png")
    assert found == {"pixels": 6, "pixels_that_differ": 1, "largest_step": 7}
    assert "size" in reproduction.compare_images(tmp_path / "a.png", tmp_path / "c.png")


def test_a_missing_or_extra_file_of_a_page_is_a_difference(tmp_path):
    for name in ("ours", "theirs"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "data.json").write_text(name)
    (tmp_path / "ours" / "extra.json").write_text("")
    (tmp_path / "theirs" / "gone.json").write_text("")
    changed, problems = reproduction.compare_files(
        tmp_path / "ours", tmp_path / "theirs"
    )
    assert changed == [{"file": "data.json"}]
    assert len(problems) == 2


def test_the_name_of_the_stylesheet_is_told_apart_from_other_text(tmp_path):
    def compare(ours: str, theirs: str) -> dict:
        for name, text in (("a", ours), ("b", theirs)):
            (tmp_path / name).write_text(text)
        return reproduction.compare_pages(tmp_path / "a", tmp_path / "b")

    page = "bootstrap-{}.min.css <main><p>It is {}.</p></main>"
    first = page.format("0" * 32, "1.5")
    assert compare(first, first)["html"] == "identical"
    assert compare(first, page.format("f" * 32, "1.5"))["html"] == "stylesheet-name"
    other = compare(first, page.format("0" * 32, "1.6"))
    assert other == {"html": "other", "text": ["1.5. | 1.6."]}


def test_the_collection_keeps_the_classes_apart_and_names_what_is_missing():
    lessons = read_lessons(SITE_SOURCE)[:3]
    records = [
        {"lesson": lessons[0].id, "class": "identical"},
        {"lesson": lessons[1].id, "class": "failed"},
    ]
    found = reproduction.collect(records, lessons, [])
    assert found["every_lesson"]["classes"] == {
        "identical": 1,
        "equal-at-precision": 0,
        "differs": 0,
        "failed": 1,
    }
    assert found["without_a_record"] == [lessons[2].id]


def test_the_detailed_lessons_cover_every_course_path_lean_and_three_labs():
    curriculum = Curriculum.read(SITE_SOURCE)
    slots = [curriculum.slot(label) for label in reproduction.DETAILED]
    assert {slot.path for slot in slots if slot.path} == {
        p.id for p in curriculum.paths
    }
    courses = {slot.course for slot in slots if slot.course}
    assert courses == {s.course for s in curriculum.slots if s.course}
    assert any(slot.strand == "lean" for slot in slots)
    assert sum(slot.kind == "measured-data lab" for slot in slots) >= 3
    assert len(slots) == 14


# --- The walk --------------------------------------------------------------------


def built(site: Path, links: dict[str, tuple[str | None, str | None]]) -> list[str]:
    """Pages under ``site`` whose pagers link the given neighbours."""

    def cell(target: str | None) -> str:
        return "none" if target is None else f'<a href="../{target}/index.html">x</a>'

    for name, (previous, following) in links.items():
        (site / "lessons" / "s" / name).mkdir(parents=True)
        (site / "lessons" / "s" / name / "index.html").write_text(
            '<nav class="lesson-pager"><dl>'
            f"<dt>Previous</dt><dd>{cell(previous)}</dd>"
            f"<dt>Next</dt><dd>{cell(following)}</dd></dl></nav>"
        )
    return [f"lessons/s/{name}/index.html" for name in links]


def test_the_walk_visits_every_lesson_once(tmp_path):
    pages = built(tmp_path, {"a": (None, "b"), "b": ("a", "c"), "c": ("b", None)})
    assert walking.walk(tmp_path, pages) == (pages, [])


@pytest.mark.parametrize(
    "links, problem",
    [
        ({"a": (None, None), "b": ("a", None)}, "is not on the walk"),
        ({"a": (None, "b"), "b": ("b", None)}, "Previous of"),
        ({"a": (None, "b"), "b": ("a", "a")}, "visited or no lesson"),
        ({"a": (None, "b"), "b": (None, None)}, "2 lessons have no Previous"),
    ],
)
def test_a_break_in_the_walk_is_named(tmp_path, links, problem):
    _, found = walking.walk(tmp_path, built(tmp_path, links))
    assert any(problem in text for text in found), found
