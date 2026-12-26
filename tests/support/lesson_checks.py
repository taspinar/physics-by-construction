"""Checks on the lesson sources (docs/authoring.md describes the format).

Each check takes the root of a repository and returns the violations it
found, so the same code runs on this repository (tests/lessons) and on small
repositories written to violate one rule (tests/integration).

A lesson is ``site/lessons/<strand>/<nn>-<slug>/index.qmd``. Its front matter
is read as YAML. Its body is read through the Pandoc that Quarto ships, so
headings, code blocks, and divs are found where Pandoc finds them and not by
a second Markdown parser.
"""

import ast
import datetime
import functools
import hashlib
import importlib.util
import itertools
import json
import re
import secrets
import subprocess
from collections.abc import Iterator
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import yaml

from pbc.authoring import (
    atlas,
    evidence,
    glossary,
    home,
    is_numeric_console_block,
    previews,
)
from pbc.authoring import path as learning_path
from pbc.authoring.reproduce import HEADINGS, kind_of
from pbc.data import REGISTRY_DIR
from pbc.data.card import load_card
from pbc.data.status import allowed_statuses, artifact_types, needs_artifact
from support.data_use import DataUse
from support.site_checks import Violation

# --- The format ---------------------------------------------------------------

SITE = "site"
LESSONS = f"{SITE}/lessons"
PAGE = "index.qmd"
# The committed recordings a lesson directory may hold (ADR 002): the replay
# fixture of an agent lesson, ``replay.json``, or, for a lesson with several
# agents, one ``replay-<agent>.json`` for each.
REPLAY_FIXTURE = "replay.json"
# A lesson with several recorded runs names each one replay-<name>.json.
_REPLAY_FIXTURE_NAMED = re.compile(r"replay-[a-z]+\.json")

# The strands in learning path order and the difficulty scale are defined
# once, where the pages are generated from them (pbc.authoring.path).
STRANDS = tuple(strand.id for strand in learning_path.STRANDS)
DIFFICULTIES = tuple(difficulty.level for difficulty in learning_path.DIFFICULTIES)

# Level-2 sections every lesson has, by heading identifier.
REQUIRED_SECTIONS = (
    "assumptions",
    "explanation",
    "code",
    "worked-examples",
    "reproduce-this",
)
# A lesson also has at least one of these.
PRACTICE_SECTIONS = ("exercises", "interactive-visualization")

NOT_VERIFIED = "not-verified"

_ID = re.compile(r"[a-z][a-z0-9]*(-[a-z0-9]+)*")
_LESSON_DIRECTORY = re.compile(r"(\d{2})-[a-z0-9]+(-[a-z0-9]+)*")
_LEAN_MODULE = re.compile(r"PhysicsByConstruction(\.[A-Z][A-Za-z0-9_]*)+")

_FRONT_MATTER_KEYS = {"title", "description", "lesson", "body-classes"}
# The one page class a lesson may set: the reading column (docs/atelier.md,
# "The page opt-in"). Any other Quarto option stays outside the format.
READING_COLUMN = "pbc-reading-column"
_LESSON_KEYS = {
    "id",
    "strand",
    "order",
    "difficulty",
    "prerequisites",
    "course",
    "methods",
    "outcomes",
    "related",
}
_OPTIONAL_LESSON_KEYS = {"lean-modules", "format", "slot", "preview", "experiment"}
# The lesson formats; a lesson without a declaration is in format 1.
FORMATS = (1, 2)
_PREREQUISITE_KEYS = {"lessons", "outside"}


def lesson_pages(repository: Path) -> list[Path]:
    """Return the page of every lesson directory, in path order."""
    return sorted((repository / LESSONS).rglob(PAGE))


def _name(repository: Path, path: Path) -> str:
    return path.relative_to(repository).as_posix()


# --- Reading a lesson ---------------------------------------------------------

# How Quarto recognises the first line of an executable cell
# (breakQuartoMd, startCodeCellRegEx). A language that starts with '=' is a
# raw block, not a cell.
_CELL_START = re.compile(r"^(\s*)(```+)\s*\{([A-Za-z][=A-Za-z]*)( *[ ,].*)?\}\s*$")
# How Quarto recognises an option line at the top of a {python} cell
# (nb_cell_yaml_lines in its notebook.py, which decides whether the cell
# runs): '#|', and also '# |' with any white space in between.
_OPTION_LINE = re.compile(r"#\s*\| ?")
_FRONT_MATTER = re.compile(r"\A---\n(.*?\n)(?:---|\.\.\.)[ \t]*\n", re.DOTALL)
# Shortcodes that bring in content from another file: text and code the
# checks would not see, or stored outputs of a notebook.
_INCLUDE = re.compile(r"\{\{<\s*(include|embed)\b")


@dataclass(frozen=True)
class Cell:
    """An executable cell, as Pandoc sees it after the fence is rewritten."""

    engine: str
    inline_options: bool
    code: str

    @property
    def options(self) -> dict[str, Any]:
        """The ``#|`` options at the top of the cell."""
        lines = []
        for line in self.code.splitlines():
            option = _OPTION_LINE.match(line)
            if option is None:
                break
            lines.append(line[option.end() :])
        try:
            options = yaml.safe_load("\n".join(lines))
        except yaml.YAMLError:
            return {}
        return options if isinstance(options, dict) else {}

    @property
    def executed(self) -> bool:
        return self.engine == "python" and self.options.get("eval", True) is True


@dataclass(frozen=True)
class Lesson:
    front_matter: Any  # parsed YAML; None when there is none
    front_matter_error: str
    blocks: list[dict[str, Any]]  # Pandoc blocks of the body
    includes: tuple[str, ...]  # include and embed shortcodes
    _marker: str

    def cell(self, node: dict[str, Any]) -> Cell | None:
        """Return the cell that code block ``node`` is, or None."""
        if node["t"] != "CodeBlock":
            return None
        (_, classes, attributes), code = node["c"]
        if self._marker not in classes:
            return None
        values = dict(attributes)
        return Cell(values["engine"], values["inline-options"] == "yes", code)


def _pandoc_blocks(markdown: str) -> list[dict[str, Any]]:
    result = subprocess.run(
        ["quarto", "pandoc", "--from", "markdown", "--to", "json"],
        input=markdown,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"pandoc could not read a lesson: {result.stderr}")
    return json.loads(result.stdout)["blocks"]


@functools.cache
def _read(text: str) -> Lesson:
    front_matter, error = None, ""
    match = _FRONT_MATTER.match(text)
    body = text
    if match is None:
        error = "the page does not start with YAML front matter between '---' lines"
    else:
        body = text[match.end() :]
        try:
            front_matter = yaml.safe_load(match.group(1))
        except yaml.YAMLError as problem:
            error = f"front matter is not valid YAML: {problem}"

    # Pandoc does not know Quarto's cell fences. Rewrite each one, the way
    # Quarto finds them, into a fence Pandoc reads as a code block carrying
    # a class no author can have written.
    marker = f"cell-{secrets.token_hex(8)}"
    lines = []
    for line in body.splitlines():
        cell = _CELL_START.match(line)
        if cell is not None:
            indent, fence, engine, options = cell.groups()
            line = (
                f'{indent}{fence}{{.{marker} engine="{engine}"'
                f' inline-options="{"yes" if options else "no"}"}}'
            )
        lines.append(line)
    return Lesson(
        front_matter=front_matter,
        front_matter_error=error,
        blocks=_pandoc_blocks("\n".join(lines) + "\n"),
        includes=tuple(found.group(0) for found in _INCLUDE.finditer(body)),
        _marker=marker,
    )


def read_lesson(page: Path) -> Lesson:
    return _read(page.read_text(encoding="utf-8"))


Node = dict[str, Any]


def _walk(value: Any, ancestors: tuple[Node, ...] = ()) -> Iterator[tuple[Node, ...]]:
    """Yield every node below ``value`` as the path of nodes leading to it."""
    if isinstance(value, dict):
        if "t" in value:
            path = (*ancestors, value)
            yield path
            yield from _walk(value.get("c"), path)
        else:
            for item in value.values():
                yield from _walk(item, ancestors)
    elif isinstance(value, list):
        for item in value:
            yield from _walk(item, ancestors)


def _attributes(node: Node) -> tuple[str, list[str]]:
    """Return the identifier and classes of ``node``; empty when it has none."""
    if node["t"] in ("Div", "Span", "CodeBlock", "Code", "Figure"):
        identifier, classes, _ = node["c"][0]
        return identifier, classes
    if node["t"] == "Header":
        identifier, classes, _ = node["c"][1]
        return identifier, classes
    return "", []


def _has_class(node: Node, name: str) -> bool:
    return node["t"] in ("Div", "Span") and name in _attributes(node)[1]


def _marked_not_verified(path: tuple[Node, ...]) -> bool:
    return any(_has_class(node, NOT_VERIFIED) for node in path[:-1])


def _sections(lesson: Lesson) -> dict[str, list[Node]]:
    """Return the blocks of each level-2 section, by heading identifier."""
    sections: dict[str, list[Node]] = {}
    current: list[Node] | None = None
    for block in lesson.blocks:
        if block["t"] == "Header" and block["c"][0] <= 2:
            current = None
            if block["c"][0] == 2:
                current = sections.setdefault(_attributes(block)[0], [])
        elif current is not None:
            current.append(block)
    return sections


# --- Front matter -------------------------------------------------------------


def _is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _text_list(value: Any) -> bool:
    return isinstance(value, list) and all(_is_text(item) for item in value)


def _metadata_problems(front_matter: Any, strand: str, directory: str) -> list[str]:
    if not isinstance(front_matter, dict):
        return ["front matter is not a mapping"]
    problems = [
        f"front matter key '{key}' is not part of the lesson format"
        for key in sorted(set(front_matter) - _FRONT_MATTER_KEYS, key=str)
    ]
    if not _is_text(front_matter.get("title")):
        problems.append("front matter has no 'title'")
    if "description" in front_matter and not _is_text(front_matter["description"]):
        problems.append("'description' is not a text")
    if "body-classes" in front_matter and front_matter["body-classes"] != (
        READING_COLUMN
    ):
        problems.append(f"'body-classes' is not '{READING_COLUMN}'")

    lesson = front_matter.get("lesson")
    if not isinstance(lesson, dict):
        return [*problems, "front matter has no 'lesson' mapping"]
    problems += [
        f"front matter has no 'lesson.{key}'"
        for key in sorted(_LESSON_KEYS - set(lesson))
    ]
    problems += [
        f"'lesson.{key}' is not part of the lesson format"
        for key in sorted(set(lesson) - _LESSON_KEYS - _OPTIONAL_LESSON_KEYS, key=str)
    ]

    if "id" in lesson and not (
        isinstance(lesson["id"], str) and _ID.fullmatch(lesson["id"])
    ):
        problems.append(
            "'lesson.id' must be lowercase words joined by '-', starting with a letter"
        )
    if "strand" in lesson:
        if lesson["strand"] not in STRANDS:
            problems.append(f"'lesson.strand' must be one of {', '.join(STRANDS)}")
        elif lesson["strand"] != strand:
            problems.append(
                f"'lesson.strand' is {lesson['strand']!r}, but the lesson is in"
                f" the directory of strand {strand!r}"
            )
    if "order" in lesson:
        prefix = _LESSON_DIRECTORY.fullmatch(directory)
        if not (_is_integer(lesson["order"]) and 1 <= lesson["order"] <= 99):
            problems.append("'lesson.order' must be a whole number from 1 to 99")
        elif prefix is not None and int(prefix.group(1)) != lesson["order"]:
            problems.append(
                f"'lesson.order' is {lesson['order']}, but the directory name"
                f" starts with {prefix.group(1)}"
            )
    if "difficulty" in lesson and not (
        _is_integer(lesson["difficulty"]) and lesson["difficulty"] in DIFFICULTIES
    ):
        problems.append(
            f"'lesson.difficulty' must be one of {', '.join(map(str, DIFFICULTIES))}"
        )
    if "prerequisites" in lesson:
        prerequisites = lesson["prerequisites"]
        if not (
            isinstance(prerequisites, dict)
            and set(prerequisites) == _PREREQUISITE_KEYS
            and _text_list(prerequisites["lessons"])
            and _text_list(prerequisites["outside"])
        ):
            problems.append(
                "'lesson.prerequisites' must hold the lists 'lessons' (lesson"
                " ids) and 'outside' (texts), and nothing else"
            )
        else:
            problems += [
                f"prerequisite {entry!r} is not a lesson id"
                for entry in prerequisites["lessons"]
                if not _ID.fullmatch(entry)
            ]
            if lesson.get("id") in prerequisites["lessons"]:
                problems.append("the lesson lists itself as a prerequisite")
    # Which course, methods, outcomes, and related lessons exist is checked
    # with the path (check_path); here only the shape of the fields.
    if "course" in lesson and not (
        isinstance(lesson["course"], str) and _ID.fullmatch(lesson["course"])
    ):
        problems.append("'lesson.course' must be the id of a course")
    for key in ("methods", "outcomes", "related"):
        if key in lesson and not _text_list(lesson[key]):
            problems.append(f"'lesson.{key}' must be a list of texts")
    for key in ("methods", "related"):
        if _text_list(lesson.get(key)):
            problems += [
                f"'lesson.{key}' entry {entry!r} is not an id"
                for entry in lesson[key]
                if not _ID.fullmatch(entry)
            ]
    if "slot" in lesson and not (
        isinstance(lesson["slot"], str)
        and re.fullmatch(r"[A-Z]+[0-9]+", lesson["slot"])
    ):
        problems.append("'lesson.slot' must be a slot label such as M1 or AI0")
    if "preview" in lesson and not (
        isinstance(lesson["preview"], str)
        and re.fullmatch(r"fig-[a-z0-9]+(-[a-z0-9]+)*", lesson["preview"])
    ):
        problems.append(
            "'lesson.preview' must be the label of a figure cell, such as"
            " fig-orbit-four-methods"
        )
    if "format" in lesson and not (
        _is_integer(lesson["format"]) and lesson["format"] in FORMATS
    ):
        problems.append(
            f"'lesson.format' must be one of {', '.join(map(str, FORMATS))}"
        )
    if "experiment" in lesson and not _is_text(lesson["experiment"]):
        problems.append("'lesson.experiment' is not a text")
    if "lean-modules" in lesson and not (
        _text_list(lesson["lean-modules"])
        and all(_LEAN_MODULE.fullmatch(module) for module in lesson["lean-modules"])
    ):
        problems.append(
            "'lesson.lean-modules' must be a list of module names such as"
            " PhysicsByConstruction.Mechanics.Kinematics"
        )
    return problems


def check_metadata(repository: Path) -> list[Violation]:
    """Every lesson has front matter that follows the schema, and its strand
    and order agree with the directory it is in."""
    violations = []
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        if lesson.front_matter_error:
            problems = [lesson.front_matter_error]
        else:
            problems = _metadata_problems(
                lesson.front_matter, page.parent.parent.name, page.parent.name
            )
        violations += [
            Violation("metadata", _name(repository, page), problem)
            for problem in problems
        ]
    return violations


# --- Sections -----------------------------------------------------------------


def _divs(blocks: list[Node], name: str) -> list[tuple[Node, ...]]:
    return [path for path in _walk(blocks) if _has_class(path[-1], name)]


def _calls(lesson: Lesson, blocks: list[Node], function: str) -> bool:
    """Whether an executed cell among ``blocks`` calls ``function``."""
    return any(
        (cell := lesson.cell(path[-1])) is not None
        and cell.executed
        and f"{function}(" in cell.code
        for path in _walk(blocks)
    )


_NUMBER = re.compile(r"\d+(?:[.,]\d+)?")
MAX_HINTS = 3


def _numbers_in(blocks: list[Node]) -> set[str]:
    """The numerals in the prose, the math and the literal inline code of
    ``blocks``; a computed ``{python}`` expression is not a literal."""
    found: set[str] = set()
    for path in _walk(blocks):
        node = path[-1]
        if node["t"] == "Str":
            found.update(_NUMBER.findall(node["c"]))
        elif node["t"] == "Math" or (
            node["t"] == "Code" and not node["c"][1].startswith("{python}")
        ):
            found.update(_NUMBER.findall(node["c"][1]))
    return found


def _hint_problems(exercise: Node) -> Iterator[str]:
    """Hints of one exercise: one to three, each before the solution, none
    holding a number that the statement does not already give, a cell, an
    inline expression, or a "Go deeper" block."""
    content = exercise["c"][1]
    hints = [path[-1] for path in _divs(content, "hint")]
    if not hints:
        return
    if len(hints) > MAX_HINTS:
        yield f"{len(hints)} hints; an exercise has at most {MAX_HINTS}"
    top_level = {id(block): index for index, block in enumerate(content)}
    solution = next(
        (top_level[id(b)] for b in content if _has_class(b, "solution")), None
    )
    statement = [
        block
        for block in content
        if not _has_class(block, "hint") and not _has_class(block, "solution")
    ]
    given = _numbers_in(statement)
    for hint in hints:
        index = top_level.get(id(hint))
        if index is None:
            yield "a '.hint' div is nested in another block; put it in the exercise"
        elif solution is not None and index > solution:
            yield "a '.hint' div comes after the '.solution'; hints come before it"
        body = hint["c"][1]
        if _numbers_in(body) - given:
            yield (
                f"a hint holds the number(s) {sorted(_numbers_in(body) - given)};"
                " a hint repeats only numbers that the statement gives"
            )
        for path in _walk(body):
            node = path[-1]
            if node["t"] == "CodeBlock" or (
                node["t"] == "Code" and node["c"][1].startswith("{")
            ):
                yield "a hint holds code; only a solution computes"
            if _has_class(node, "go-deeper"):
                yield "a hint holds a 'go-deeper' block; they are distinct"


def _choices_problems(lesson: Lesson) -> Iterator[str]:
    """The rules for the choices of a self-check: inside a self-check, two or
    more '.choice' divs and nothing else, exactly one with correct="true",
    each with a '.feedback' div, the whole before the solution."""
    for path in _divs(lesson.blocks, "choices"):
        node = path[-1]
        if not any(_has_class(parent, "self-check") for parent in path[:-1]):
            yield "a '.choices' div is outside a '.self-check' div"
        blocks = node["c"][1]
        choices = [block for block in blocks if _has_class(block, "choice")]
        if len(choices) < 2 or len(choices) != len(blocks):
            yield "'.choices' holds two or more '.choice' divs and nothing else"
        right = [c for c in choices if _attribute(c, "correct") == "true"]
        if len(right) != 1:
            yield f"'.choices' has {len(right)} correct choices; it needs exactly one"
        if any(not _divs(choice["c"][1], "feedback") for choice in choices):
            yield "a '.choice' has no '.feedback' div"
        for choice in choices:
            if _attribute(choice, "correct") not in (None, "true", "false"):
                yield "the 'correct' attribute of a '.choice' is 'true' or 'false'"
        checks = [parent for parent in path[:-1] if _has_class(parent, "self-check")]
        if checks:
            order = [
                _has_class(block, "choices")
                for block in checks[-1]["c"][1]
                if _has_class(block, "choices") or _has_class(block, "solution")
            ]
            if order[:1] == [False]:
                yield "the '.choices' come after the '.solution'; they come before it"


def check_sections(repository: Path) -> list[Violation]:
    """Every lesson has the required sections with content, exercises come
    with solutions (hints, if any, before them), and the header and
    last section are produced by their helpers."""
    violations = []
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        sections = _sections(lesson)
        problems = []
        introduction = list(
            itertools.takewhile(lambda block: block["t"] != "Header", lesson.blocks)
        )
        if not _calls(lesson, introduction, "lesson_header"):
            problems.append(
                "no executed cell that calls lesson_header() before the first heading"
            )
        problems += [
            f"no level-2 section with the identifier '{name}'"
            for name in REQUIRED_SECTIONS
            if name not in sections
        ]
        if not any(name in sections for name in PRACTICE_SECTIONS):
            problems.append(
                "no level-2 section with the identifier"
                f" '{"' or '".join(PRACTICE_SECTIONS)}'"
            )
        problems += [
            f"section '{name}' is empty"
            for name in (*REQUIRED_SECTIONS, *PRACTICE_SECTIONS)
            if name in sections and not sections[name]
        ]

        if sections.get("exercises"):
            exercises = _divs(sections["exercises"], "exercise")
            if not exercises:
                problems.append("section 'exercises' holds no '.exercise' div")
            problems += [
                f"exercise {number} has no '.solution' div"
                for number, path in enumerate(exercises, start=1)
                if not _divs(path[-1]["c"][1], "solution")
            ]
        for path in _divs(lesson.blocks, "exercise"):
            problems += list(_hint_problems(path[-1]))
        problems += [
            "a '.hint' div is outside an '.exercise' div"
            for path in _divs(lesson.blocks, "hint")
            if not any(_has_class(node, "exercise") for node in path[:-1])
        ]
        problems += [
            "a '.solution' div is outside an '.exercise' div"
            for path in _divs(lesson.blocks, "solution")
            if not any(_has_class(node, "exercise") for node in path[:-1])
        ]

        problems += list(_choices_problems(lesson))

        if sections.get("reproduce-this") and not _calls(
            lesson, sections["reproduce-this"], "reproduce_this"
        ):
            problems.append(
                "section 'reproduce-this' has no executed cell that calls"
                " reproduce_this()"
            )
        violations += [
            Violation("sections", _name(repository, page), problem)
            for problem in problems
        ]
    return violations


# --- The learning path --------------------------------------------------------


def check_path(repository: Path) -> list[Violation]:
    """The lessons form one learning path: ids are unique, the orders of a
    strand run from 1 without gaps or duplicates, prerequisites exist, come
    earlier in the path, and form no cycle, and the course, methods,
    outcomes, and related lessons follow the rules of the front matter.

    A lesson whose front matter is outside the schema is left out; that is
    reported by ``check_metadata``.
    """
    lessons = []
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        if lesson.front_matter_error or _metadata_problems(
            lesson.front_matter, page.parent.parent.name, page.parent.name
        ):
            continue
        front_matter, meta = lesson.front_matter, lesson.front_matter["lesson"]
        lessons.append(
            learning_path.Lesson(
                page=page.relative_to(repository / SITE).as_posix(),
                id=meta["id"],
                title=front_matter["title"],
                description=front_matter.get("description", ""),
                strand=meta["strand"],
                order=meta["order"],
                difficulty=meta["difficulty"],
                prerequisites=tuple(meta["prerequisites"]["lessons"]),
                outside=tuple(meta["prerequisites"]["outside"]),
                course=meta["course"],
                methods=tuple(meta["methods"]),
                outcomes=tuple(meta["outcomes"]),
                related=tuple(meta["related"]),
                slot=meta.get("slot", ""),
                preview=meta.get("preview", ""),
            )
        )
    try:
        curriculum = learning_path.Curriculum.read(repository / SITE)
    except ValueError as error:
        return [
            Violation("path", f"{SITE}/{learning_path.CURRICULUM_FILE}", str(error))
        ]
    return [
        Violation("path", f"{SITE}/{problem.page}", problem.message)
        for problem in learning_path.problems(lessons, curriculum)
    ]


def check_atlas(repository: Path) -> list[Violation]:
    """The manifest of the course atlas follows its rules (ADR 018 decision
    3, ADR 021 decision 3): one entry per course and method path with its
    description and a registered illustration, every reference resolves,
    every capstone slot is represented by one concept, and nothing that the
    curriculum file or the front matter holds, and no prerequisite, is
    written in it."""
    try:
        curriculum = learning_path.Curriculum.read(repository / SITE)
        atlas.AtlasManifest.read(repository / SITE, curriculum)
    except ValueError as error:
        return [Violation("atlas", f"{SITE}/{atlas.ATLAS_FILE}", str(error))]
    return []


# --- Displayed code -----------------------------------------------------------

# A cell runs where Quarto finds its fence: at the top level of the page, in
# a div, or in a list item.
_CELL_CONTAINERS = {"Div", "BulletList", "OrderedList"}
# Options that would make the build show code without running it.
_EXECUTION_SWITCHES = {"eval": True, "enabled": True, "freeze": False, "cache": False}


def _first_line(code: str) -> str:
    lines = [line for line in code.splitlines() if line.strip()]
    return (lines[0].strip() if lines else "")[:60]


# The markup of the verified display forms of code (ADR 002, ADR 023): only
# the excerpt helpers write it, at build time. A lesson that wrote it by hand
# would show unverified code as a verified excerpt, selection, or signature.
_FORM_CLASSES = {
    "excerpt",
    "excerpt-source",
    "excerpt-label",
    "excerpt-header",
    "excerpt-frame",
    "omission-mark",
    "excerpt-omission",
    "excerpt-selection",
    "excerpt-listing",
    "excerpt-part",
    "excerpt-signature",
    "lean-excerpt",
    "source-link",
    "figure-source",
}
_FORM_ATTRIBUTES = {"source", "signature", "source-name"}
# In raw HTML: a form class, or one of the form attributes, plain or with the
# 'data-' prefix Pandoc gives it, as an attribute name of a tag (not in the
# text, where 'f(source=1)' is code, nor in another attribute's value) and as
# a whole name ('src', 'resource', and 'x-source' do not match).
_FORM_HTML = re.compile(
    r"""class=["'][^"']*\b(?P<class>"""
    + "|".join(sorted(map(re.escape, _FORM_CLASSES), key=len, reverse=True))
    + r""")\b(?!-)"""
    + r"""|<[\w-]+(?:\s+[\w:.-]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*?"""
    + r"""\s+(?P<attribute>(?:data-)?(?:source-name|signature|source))\s*=""",
    re.IGNORECASE,
)


def _forged_form(node: Node) -> str | None:
    """The class or attribute of a verified display form that ``node``, written
    in a lesson's source, carries; None when it carries none."""
    if node["t"] in ("Div", "Span", "CodeBlock", "Code", "Link"):
        _, classes, pairs = node["c"][0]
        found = sorted(set(classes) & _FORM_CLASSES)
        found += sorted({key for key, _ in pairs} & _FORM_ATTRIBUTES)
        return found[0] if found else None
    if node["t"] in ("RawBlock", "RawInline"):
        match = _FORM_HTML.search(node["c"][1])
        return (match.group("class") or match.group("attribute")) if match else None
    return None


def _code_problems(lesson: Lesson) -> Iterator[tuple[str, str]]:
    for path in _walk(lesson.blocks):
        node = path[-1]
        marked = _marked_not_verified(path)
        forged = _forged_form(node)
        if forged is not None:
            yield (
                "forged-excerpt",
                f"the lesson writes '{forged}', the markup of a verified display"
                " form of code, by hand; show code with excerpt(), source_link(),"
                " or lean_excerpt(), or as not verified",
            )
        cell = lesson.cell(node)
        if cell is not None:
            where = f"cell '{_first_line(cell.code)}'"
            if cell.engine != "python":
                yield (
                    "cell-form",
                    f"{where} is a {{{cell.engine}}} cell; the build executes"
                    " only {python} cells",
                )
            elif cell.inline_options:
                yield (
                    "cell-form",
                    f"{where} has options in its fence; write them as '#|' lines",
                )
            elif any(parent["t"] not in _CELL_CONTAINERS for parent in path[:-1]):
                yield (
                    "cell-form",
                    f"{where} is inside a {path[-2]['t']}; a cell belongs at the"
                    " top level of the page, in a div, or in a list item",
                )
            elif not cell.executed and not marked:
                yield (
                    "unverified-code",
                    f"{where} is not executed (eval) and has no"
                    f" '.{NOT_VERIFIED}' marker",
                )
        elif node["t"] == "CodeBlock" and not marked:
            yield (
                "unverified-code",
                f"code block '{_first_line(node['c'][1])}' is not executed and"
                f" has no '.{NOT_VERIFIED}' marker",
            )
        elif (
            node["t"] in ("RawBlock", "RawInline")
            and re.search(r"<pre\b", node["c"][1], re.IGNORECASE)
            and not marked
        ):
            yield (
                "unverified-code",
                f"raw HTML listing has no '.{NOT_VERIFIED}' marker",
            )
    for shortcode in lesson.includes:
        yield (
            "unverified-code",
            f"'{shortcode} ...' brings in content from another file; a lesson"
            " is one page",
        )


def _execution_problems(site: Path) -> list[str]:
    config = yaml.safe_load((site / "_quarto.yml").read_text(encoding="utf-8")) or {}
    execute = config.get("execute") or {}
    return [
        f"execute.{option} is {execute[option]!r}: pages would be shown without"
        " being executed"
        for option, required in _EXECUTION_SWITCHES.items()
        if option in execute and execute[option] is not required
    ]


def check_displayed_code(repository: Path) -> list[Violation]:
    """Code a lesson displays is an executed {python} cell or carries the
    "not verified" marker, and the site configuration executes every page.

    By-reference excerpts are the output of executed cells, so they need no
    rule here; the built-site checks compare them with their source.
    """
    violations = [
        Violation("execution-disabled", f"{SITE}/_quarto.yml", problem)
        for problem in _execution_problems(repository / SITE)
    ]
    for page in lesson_pages(repository):
        violations += [
            Violation(rule, _name(repository, page), problem)
            for rule, problem in _code_problems(read_lesson(page))
        ]
    return violations


# --- Lean modules -------------------------------------------------------------


def _modules_in(text: str) -> set[str]:
    return {found.group(0) for found in _LEAN_MODULE.finditer(text)}


def check_lean_modules(repository: Path) -> list[Violation]:
    """The Lean modules a lesson names in its front matter are the Lean
    modules it shows: each one exists in ``lean/``, and the body names no
    module the front matter does not list.

    Whether the displayed text is the compiled text is checked on the built
    site and by the Lean check; this rule keeps the list honest.
    """
    violations = []
    for page in lesson_pages(repository):
        name = _name(repository, page)
        text = page.read_text(encoding="utf-8")
        front_matter = read_lesson(page).front_matter
        listed = (
            front_matter.get("lesson", {}).get("lean-modules", [])
            if isinstance(front_matter, dict)
            and isinstance(front_matter.get("lesson"), dict)
            else []
        )
        listed = {module for module in listed if isinstance(module, str)}
        match = _FRONT_MATTER.match(text)
        shown = _modules_in(text[match.end() :] if match else text)
        for module in sorted(listed):
            file = repository / "lean" / f"{module.replace('.', '/')}.lean"
            if not file.is_file():
                violations.append(
                    Violation(
                        "lean-module",
                        name,
                        f"'lesson.lean-modules' lists {module}, but"
                        f" {file.relative_to(repository).as_posix()} does not exist",
                    )
                )
        for module in sorted(shown - listed):
            violations.append(
                Violation(
                    "lean-module",
                    name,
                    f"the page shows {module}, which 'lesson.lean-modules' does"
                    " not list",
                )
            )
        for module in sorted(listed - shown):
            violations.append(
                Violation(
                    "lean-module",
                    name,
                    f"'lesson.lean-modules' lists {module}, which the page does"
                    " not show",
                )
            )
    return violations


# --- Experiments --------------------------------------------------------------

# The entry point of a lesson whose methods are Lean only, when the lesson
# computes nothing it shows: the proof check (ADR 016 decision 2).
LEAN_EXPERIMENT = "./scripts/check-lean.sh"


def experiment_module(course: str, lesson_id: str) -> str:
    """The module of the experiment of the lesson ``lesson_id`` of ``course``
    (``docs/authoring.md``, "The experiment of a lesson")."""
    return f"pbc.{course}.experiments.{lesson_id.replace('-', '_')}"


def experiment_test(module: str) -> str:
    """The unit test of the experiment ``module``, relative to the repository."""
    return f"tests/unit/test_{module.rsplit('.', 1)[-1]}_experiment.py"


def _imported_modules(code: str) -> set[str]:
    """The modules a cell imports, with ``from a import b`` as ``a.b`` too."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return set()
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            found.add(node.module)
            found.update(f"{node.module}.{alias.name}" for alias in node.names)
    return found


def _inline_text(inlines: list[Node]) -> str:
    """The plain text of Pandoc inlines."""
    parts = []
    for node in inlines:
        if node["t"] == "Str":
            parts.append(node["c"])
        elif node["t"] in ("Space", "SoftBreak", "LineBreak"):
            parts.append(" ")
        elif node["t"] in ("Emph", "Strong", "Underline", "SmallCaps"):
            parts.append(_inline_text(node["c"]))
        elif node["t"] in ("Span", "Link", "Quoted"):
            parts.append(_inline_text(node["c"][1]))
        elif node["t"] == "Code":
            parts.append(node["c"][1])
    return "".join(parts)


def _heading_problems(lesson: Lesson, methods: Any) -> Iterator[str]:
    """The last section is headed by the activity of the lesson and keeps the
    identifier 'reproduce-this' (ADR 016 decision 3)."""
    expected = HEADINGS[kind_of(methods if isinstance(methods, list) else [])]
    for block in lesson.blocks:
        if block["t"] == "Header" and _attributes(block)[0] == "reproduce-this":
            shown = _inline_text(block["c"][2])
            if shown != expected:
                yield (
                    f"the section 'reproduce-this' is headed {shown!r}; a lesson"
                    f" of this kind is headed {expected!r}"
                )


def _experiment_problems(repository: Path, lesson: Lesson) -> Iterator[str]:
    meta = lesson.front_matter["lesson"]
    declared = meta.get("experiment")
    methods = meta.get("methods")
    yield from _heading_problems(lesson, methods)
    if declared == LEAN_EXPERIMENT:
        if methods != ["lean"]:
            yield (
                f"'lesson.experiment' is {LEAN_EXPERIMENT}, which only a lesson"
                " whose methods are [lean] may declare"
            )
        elif any(True for _ in _figure_cells(lesson)):
            yield (
                "the lesson draws a figure, so it declares its experiment module;"
                " its proof check comes from 'lesson.lean-modules'"
            )
        return
    expected = experiment_module(str(meta.get("course")), str(meta.get("id")))
    if declared != expected:
        yield f"'lesson.experiment' is {declared!r}; this lesson's module is {expected}"
        return
    file = repository / "src" / f"{expected.replace('.', '/')}.py"
    if not file.is_file():
        yield f"the experiment {expected} has no file {file.relative_to(repository)}"
    test = experiment_test(expected)
    if not (repository / test).is_file():
        yield f"the experiment {expected} has no unit test {test}"
    imported = set()
    for path in _walk(lesson.blocks):
        cell = lesson.cell(path[-1])
        if cell is not None and cell.executed:
            imported |= _imported_modules(cell.code)
    if expected not in imported:
        yield f"no executed cell of the page imports its experiment {expected}"


def check_experiments(repository: Path, *, required: bool = False) -> list[Violation]:
    """A lesson declares its experiment (ADR 016 decision 2): the module
    ``pbc.<course>.experiments.<id>`` that its cells import and that has its
    unit test, or, for a lesson whose methods are Lean only and that computes
    nothing, the proof check. ``required`` reports a lesson without a
    declaration too."""
    violations = []
    for page in lesson_pages(repository):
        name = _name(repository, page)
        lesson = read_lesson(page)
        front_matter = lesson.front_matter
        if not (
            isinstance(front_matter, dict)
            and isinstance(front_matter.get("lesson"), dict)
        ):
            continue
        if "experiment" not in front_matter["lesson"]:
            if required:
                violations.append(
                    Violation(
                        "experiment", name, "the lesson declares no 'lesson.experiment'"
                    )
                )
            continue
        violations += [
            Violation("experiment", name, problem)
            for problem in _experiment_problems(repository, lesson)
        ]
    return violations


# --- Figures ------------------------------------------------------------------


def check_figures(repository: Path) -> list[Violation]:
    """Figures are drawn by executed cells and have alternative text.

    A cell declares a figure with a ``fig-`` label or a caption. An image
    that a cell produces without declaring it has no alternative text in the
    built page, which the built-site checks report.
    """
    violations = []
    for page in lesson_pages(repository):
        name = _name(repository, page)
        lesson = read_lesson(page)
        for path in _walk(lesson.blocks):
            node = path[-1]
            cell = lesson.cell(node)
            if cell is not None:
                options = cell.options
                label = str(options.get("label", ""))
                declared = label.startswith("fig-") or "fig-cap" in options
                alt = options.get("fig-alt")
                texts = alt if isinstance(alt, list) else [alt]
                if declared and not all(_is_text(text) for text in texts):
                    violations.append(
                        Violation(
                            "figure-alt",
                            name,
                            f"figure cell '{label or _first_line(cell.code)}' has"
                            " no 'fig-alt' text",
                        )
                    )
            elif node["t"] == "Image" or (
                node["t"] in ("RawBlock", "RawInline")
                and re.search(r"<img\b", node["c"][1], re.IGNORECASE)
            ):
                violations.append(
                    Violation(
                        "figure-source",
                        name,
                        "image file in the page; a figure is drawn by an executed cell",
                    )
                )
        front_matter = lesson.front_matter
        if isinstance(front_matter, dict) and isinstance(
            front_matter.get("lesson"), dict
        ):
            preview = str(front_matter["lesson"].get("preview") or "")
            violations += [
                Violation("figure-preview", name, message)
                for message in previews.problems(
                    preview, page.read_text(encoding="utf-8")
                )
            ]
    return violations


# --- Committed files ----------------------------------------------------------

# Directories that only a build or an execution writes.
_GENERATED_DIRECTORIES = {
    "_site",
    "_freeze",
    ".quarto",
    ".jupyter_cache",
    ".ipynb_checkpoints",
}
_GENERATED_DIRECTORY_SUFFIXES = ("_files", "_cache")
# File types of rendered pages, executed notebooks, figures, and stored
# results. Under the site sources and the package, nothing of these types is
# written by hand.
_GENERATED_SUFFIXES = {
    "rendered page": {".html", ".htm"},
    "notebook with stored outputs": {".ipynb", ".quarto_ipynb"},
    "figure": {
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".webp",
        ".avif",
        ".bmp",
        ".tif",
        ".tiff",
        ".pdf",
        ".eps",
        ".ps",
        ".mp4",
        ".webm",
    },
    "stored output": {
        ".json",
        ".jsonl",
        ".csv",
        ".tsv",
        ".npy",
        ".npz",
        ".pkl",
        ".pickle",
        ".h5",
        ".hdf5",
        ".parquet",
        ".feather",
        ".mat",
        ".dat",
        ".out",
        ".log",
    },
}
# Where pages take their content from, and the learner material of the Part B
# products (ADR 022 decision 5).
PRODUCTS = "products"
_SOURCE_TREES = (SITE, "src", PRODUCTS)
# The one replay-fixture location of a product (ADR 022 decision 8 amending
# ADR 002 condition 2): products/<product>/fixtures/<name>.json, the replay
# traces of the product's and its starter's agent route.
PRODUCT_FIXTURES = "fixtures"
_PRODUCT_TRACE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.json")
# The one metering file a product may keep beside its traces (ADR 022
# decision 8 as amended on 2026-12-07, Issue #667):
# products/<product>/fixtures/<prefix>-metering.json, the tokens and EUR of
# each live run and the freeze recorded between the development and the
# sealed runs. At most one per product; a JSON object of these keys only,
# every run it names a trace beside it.
_PRODUCT_METERING = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*-metering\.json")
_METERING_KEYS = frozenset({"runs", "freeze"})
# The registered results of a product's scientific experiments (ADR 022
# decision 8 and ADR 002 condition 2 as amended on 2026-11-30, Issue #642,
# on 2026-12-03, Issue #662, and on 2026-12-06, Issue #642; I6):
# products/<product>/results/registered/, the parts' registered-2a/ and
# registered-2b/ (the recorded track and the transfer exercise of F148, each
# with a manifest of the same form), and, for a registered follow-up,
# products/<product>/results/followup-<issue>/, each file directly beside the
# manifest there and named in it with its SHA-256, under one storage limit
# summed over every product and location.
# Every other file under a product's results/ is the reader's output and
# never committed.
PRODUCT_RESULTS = "results"
REGISTERED_RESULTS = "registered"
REGISTERED_PART_RESULTS = ("registered-2a", "registered-2b")
FOLLOWUP_RESULTS = re.compile(r"followup-[1-9][0-9]*")
RESULTS_MANIFEST = "manifest.yaml"
REGISTERED_FILE_LIMIT = 2 * 1024 * 1024
REGISTERED_TOTAL_LIMIT = 8 * 1024 * 1024
_MANIFEST_FIELDS = ("registration", "code", "provenance", "files")
# A follow-up's manifest records the code identity per part, as the
# follow-up's orchestration writes it (Issue #647, followup_runs.py).
_FOLLOWUP_MANIFEST_FIELDS = ("registration", "provenance", "files", "parts")
_SHA256 = re.compile(r"[0-9a-f]{64}")
_DOI = re.compile(r"https://doi\.org/10\.[0-9]{4,9}/\S+")
# The interface artwork of the site and its provenance register.
ASSETS = f"{SITE}/assets"
ASSET_REGISTER = f"{ASSETS}/provenance.yaml"


def _generated(path: Path) -> str | None:
    """Return what kind of generated artifact ``path`` is, or None."""
    for directory in path.parts[:-1]:
        if directory in _GENERATED_DIRECTORIES or directory.endswith(
            _GENERATED_DIRECTORY_SUFFIXES
        ):
            return "build or execution output"
    for kind, suffixes in _GENERATED_SUFFIXES.items():
        if path.suffix.lower() in suffixes:
            return kind
    return None


def _lesson_file(path: Path) -> bool:
    """Whether ``path`` is a file a lesson directory may hold."""
    parts = path.parts
    return (
        len(parts) == 5
        and parts[2] in STRANDS
        and _LESSON_DIRECTORY.fullmatch(parts[3]) is not None
        and (
            parts[4] in (PAGE, REPLAY_FIXTURE)
            or _REPLAY_FIXTURE_NAMED.fullmatch(parts[4]) is not None
        )
    )


def _product_trace(path: Path) -> bool:
    """Whether ``path`` is a replay trace at a product's fixture location."""
    parts = path.parts
    return (
        len(parts) == 4
        and parts[0] == PRODUCTS
        and parts[2] == PRODUCT_FIXTURES
        and _PRODUCT_TRACE.fullmatch(parts[3]) is not None
    )


def _metering_problem(repository: Path, path: Path, files: set[Path]) -> str | None:
    """What makes ``path``, a ``<prefix>-metering.json`` at a product's
    fixture location, other than the product's metering file, or None."""
    try:
        content = json.loads((repository / path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as error:
        return f"a metering file that is not JSON: {error}"
    if not isinstance(content, dict) or not set(content) <= _METERING_KEYS:
        return (
            "a metering file holds one JSON object with the keys"
            f" {sorted(_METERING_KEYS)} only"
        )
    runs = content.get("runs", {})
    if not isinstance(runs, dict):
        return "the metering file's runs are not an object keyed by trace"
    missing = sorted(
        name
        for name in runs
        if not isinstance(name, str)
        or _PRODUCT_METERING.fullmatch(name) is not None
        or path.parent / name not in files
    )
    if missing:
        return f"the metering file names runs with no trace beside it: {missing}"
    return None


def _in_product_results(path: Path) -> bool:
    """Whether ``path`` lies under a product's ``results/``."""
    parts = path.parts
    return len(parts) > 3 and parts[0] == PRODUCTS and parts[2] == PRODUCT_RESULTS


def _results_location(path: Path) -> bool:
    """Whether ``path`` lies directly in an admitted results location of a
    product: ``results/registered/``, ``results/registered-2a/``,
    ``results/registered-2b/``, or ``results/followup-<issue>/``."""
    parts = path.parts
    return len(parts) == 5 and (
        parts[3] == REGISTERED_RESULTS
        or parts[3] in REGISTERED_PART_RESULTS
        or FOLLOWUP_RESULTS.fullmatch(parts[3]) is not None
    )


def _registered_results(repository: Path, files: list[Path]) -> list[Violation]:
    """What the committed-artifact check reports under the products'
    ``results/``.

    Admitted are, per product, the manifest ``results/registered/manifest.yaml``
    with its registration digest, code identity, provenance, and files (and
    a manifest of the same form in ``results/registered-2a/`` and
    ``results/registered-2b/``, the parts' own locations), and
    the manifest ``results/followup-<issue>/manifest.yaml`` of a registered
    follow-up with its registration digest, provenance, files, and parts,
    each part with its code identity; and each file directly beside a
    manifest that the manifest names with the file's SHA-256, at most 2 MiB
    each and 8 MiB in all, summed over every product and every location. A
    follow-up's manifest may also name a file archived elsewhere (its
    ``archived`` DOI, SHA-256, and size), which is not committed. Anything
    else under a product's ``results/`` is reported: an unnamed or changed
    file, a named file that is missing, an archived file that is committed,
    an incomplete manifest, a file above a limit, and every file outside
    the admitted locations (the reader's).
    """
    violations: list[Violation] = []
    by_location: dict[Path, list[Path]] = {}
    for path in files:
        if not _in_product_results(path):
            continue
        if _results_location(path):
            by_location.setdefault(path.parent, []).append(path)
        else:
            violations.append(
                Violation(
                    "registered-result",
                    path.as_posix(),
                    f"{PRODUCTS}/<product>/{PRODUCT_RESULTS}/ is the reader's"
                    " output and never committed; only the registered results"
                    f" in {PRODUCT_RESULTS}/{REGISTERED_RESULTS}/,"
                    f" {PRODUCT_RESULTS}/registered-2a/,"
                    f" {PRODUCT_RESULTS}/registered-2b/, and"
                    f" {PRODUCT_RESULTS}/followup-<issue>/, named in the"
                    f" {RESULTS_MANIFEST} there, are",
                )
            )
    total = 0
    for location, paths in sorted(by_location.items()):
        manifest = location / RESULTS_MANIFEST
        followup = FOLLOWUP_RESULTS.fullmatch(location.name) is not None
        problems, named, archived = _manifest_problems(repository, manifest, followup)
        violations += [
            Violation("registered-result", manifest.as_posix(), p) for p in problems
        ]
        if problems:
            continue
        for name in sorted(set(named) - {p.name for p in paths}):
            violations.append(
                Violation(
                    "registered-result",
                    manifest.as_posix(),
                    f"names {name}, which is not committed beside it",
                )
            )
        for path in paths:
            if path == manifest:
                continue
            content = (repository / path).read_bytes()
            total += len(content)
            if path.name in archived:
                problem = (
                    f"{manifest.as_posix()} records it as archived; an archived"
                    " file is not committed"
                )
            elif path.name not in named:
                problem = f"not named in {manifest.as_posix()}"
            elif hashlib.sha256(content).hexdigest() != named[path.name]:
                problem = "its SHA-256 differs from the one its manifest records"
            elif len(content) > REGISTERED_FILE_LIMIT:
                problem = (
                    f"{len(content)} bytes, above the limit of"
                    f" {REGISTERED_FILE_LIMIT} bytes per registered file"
                )
            else:
                continue
            violations.append(Violation("registered-result", path.as_posix(), problem))
    if total > REGISTERED_TOTAL_LIMIT:
        violations.append(
            Violation(
                "registered-result",
                PRODUCTS,
                f"the registered results hold {total} bytes, above the limit of"
                f" {REGISTERED_TOTAL_LIMIT} bytes in all",
            )
        )
    return violations


def _manifest_problems(
    repository: Path, manifest: Path, followup: bool = False
) -> tuple[list[str], dict[str, str], set[str]]:
    """What is wrong with a registered-results manifest, the SHA-256 of each
    file it names beside it, and the names of the files a follow-up's
    manifest records as archived."""
    fields = _FOLLOWUP_MANIFEST_FIELDS if followup else _MANIFEST_FIELDS
    if not (repository / manifest).is_file():
        return (
            [
                "missing: the registered results need a manifest with the"
                f" {', '.join(fields)} it records"
            ],
            {},
            set(),
        )
    try:
        data = yaml.safe_load((repository / manifest).read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return [f"not valid YAML: {error}"], {}, set()
    if not isinstance(data, dict):
        return ["not a mapping"], {}, set()
    problems = [f"no {field}" for field in fields if not data.get(field)]
    if data.get("registration") and not _SHA256.fullmatch(str(data["registration"])):
        problems.append("the registration digest is not a SHA-256")
    if followup and data.get("parts"):
        parts = data["parts"]
        if not isinstance(parts, list) or not all(
            isinstance(part, dict) and part.get("code") for part in parts
        ):
            problems.append("a part records no code identity")
    named: dict[str, str] = {}
    archived: set[str] = set()
    files = data.get("files") or {}
    if not isinstance(files, dict):
        return [*problems, "files is not a mapping of file names"], {}, set()
    for name, entry in files.items():
        sha = entry.get("sha256") if isinstance(entry, dict) else None
        if not isinstance(sha, str) or not _SHA256.fullmatch(sha):
            problems.append(f"{name} has no SHA-256")
        elif "/" in str(name) or name == RESULTS_MANIFEST:
            problems.append(f"{name} is not a file beside the manifest")
        elif isinstance(entry, dict) and "archived" in entry:
            size = entry.get("bytes")
            if not followup:
                problems.append(f"{name}: only a follow-up's manifest names archives")
            elif not _DOI.fullmatch(str(entry["archived"])):
                problems.append(f"{name}: archived is not a DOI (https://doi.org/...)")
            elif not isinstance(size, int) or isinstance(size, bool) or size <= 0:
                problems.append(f"{name}: an archived file needs its size in bytes")
            else:
                archived.add(str(name))
        else:
            named[str(name)] = sha
    return problems, named, archived


def committed_files(repository: Path) -> list[Path]:
    """Return the files Git tracks or would add: everything it does not
    ignore, relative to the repository root."""
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=repository,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"cannot list the files of {repository}: {result.stderr}")
    return sorted(
        Path(name)
        for name in result.stdout.split("\0")
        if name and (repository / name).is_file()
    )


def check_committed_files(repository: Path) -> list[Violation]:
    """No generated artifact is committed, and a lesson directory holds only
    its page and, for an agent lesson, its replay fixture.

    The replay fixture is exempt by its location alone (ADR 002): it is the
    file ``replay.json``, or ``replay-<name>.json`` where a lesson records
    several runs, next to the page of a lesson. The one other exemption is
    interface artwork (ADR 018 decision 2, ADR 021 decision 2): an SVG under
    ``site/assets/`` that the provenance register names with an author and a
    licence, or a WebP or PNG there that it names with a complete raster
    entry (its origin, a licence, and the SHA-256 of its master; the files
    of the home page's hero, the ones ``site/hero.yaml`` declares, need no
    licence).

    A Part B product has one further fixture location (ADR 022 decision 8):
    ``products/<product>/fixtures/<name>.json``, the replay traces of the
    product's and its starter's agent route, exempt by that location alone;
    beside them at most one metering file, ``<prefix>-metering.json``, a
    JSON object of ``runs`` and ``freeze`` whose runs are traces there (the
    amendment of 2026-12-07, Issue #667); the directory holds nothing else,
    and a trace anywhere else under ``products/`` is reported like any
    other stored output.

    And the locations of committed results (ADR 022 decision 8 as amended
    on 2026-11-30, Issue #642, on 2026-12-03, Issue #662, and on
    2026-12-06, Issue #642): ``products/<product>/results/registered/``, the
    results of a scientific experiment registered beforehand, the parts'
    ``results/registered-2a/`` and ``results/registered-2b/`` with their own
    manifests, and
    ``products/<product>/results/followup-<issue>/``, those of a registered
    follow-up, each file named with its SHA-256 in the manifest beside it,
    within the storage limits summed over every product and location
    (``_registered_results``);
    the rest of a product's ``results/`` is the reader's and reported.
    """
    files = committed_files(repository)
    violations = _registered_results(repository, files)
    artwork = _admitted_artwork(repository)
    present = set(files)
    metering: dict[str, Path] = {}
    for path in files:
        if path.parts[0] not in _SOURCE_TREES:
            # Outside the source trees nothing is checked but the one rule
            # that holds for the whole repository: no image anywhere else
            # than the registered artwork under site/assets/ (I6).
            if path.suffix.lower() in _GENERATED_SUFFIXES["figure"]:
                violations.append(
                    Violation(
                        "committed-artifact",
                        path.as_posix(),
                        "an image outside site/assets/; the only committed images"
                        " are the registered interface artwork there",
                    )
                )
            continue
        in_lessons = path.parts[:2] == Path(LESSONS).parts
        if in_lessons and _lesson_file(path):
            continue
        if _product_trace(path) and _PRODUCT_METERING.fullmatch(path.name):
            problem = _metering_problem(repository, path, present)
            first = metering.setdefault(path.parts[1], path)
            if problem is None and first != path:
                problem = (
                    f"a second metering file; {first.as_posix()} is the"
                    " product's one metering file"
                )
            if problem is not None:
                violations.append(Violation("product-layout", path.as_posix(), problem))
            continue
        if _product_trace(path):
            continue
        if _in_product_results(path):
            continue  # admitted or reported by _registered_results
        if (
            path.parts[0] == PRODUCTS
            and len(path.parts) > 3
            and path.parts[2] == PRODUCT_FIXTURES
        ):
            violations.append(
                Violation(
                    "product-layout",
                    path.as_posix(),
                    f"{PRODUCTS}/<product>/{PRODUCT_FIXTURES}/ holds only the"
                    " replay traces of the product and its starter,"
                    " <name>.json, at most one metering file beside them,"
                    " <prefix>-metering.json, and nothing else",
                )
            )
            continue
        if path in artwork:
            continue
        kind = _generated(path)
        if kind is not None:
            violations.append(
                Violation(
                    "committed-artifact",
                    path.as_posix(),
                    f"{kind}; it is regenerated by every build and never committed",
                )
            )
        elif in_lessons:
            violations.append(
                Violation(
                    "lesson-layout",
                    path.as_posix(),
                    f"not part of a lesson; {LESSONS} holds only"
                    f" <strand>/<nn>-<slug>/{PAGE} and, for an agent lesson,"
                    f" {REPLAY_FIXTURE} next to it",
                )
            )
    return violations


# --- Interface artwork ----------------------------------------------------------
#
# The provenance register, site/assets/provenance.yaml, maps the path of every
# image under site/assets/ (relative to that directory) to its source (ADR 018
# decision 2, ADR 021 decision 2; docs/atelier.md, "The three asset classes"):
# an SVG is authored, with ``author``, ``licence``, and an optional ``source``,
# or generated at build time by ``module``; a WebP or PNG is a derived raster,
# with its origin (``script``, a file of the repository; ``author``; or
# ``model`` with its ``prompt``), a ``licence``, the file name of its
# ``master``, and the master's ``sha256``, and optionally a ``date`` and a
# ``source``. The hero of the home page is the one raster that needs no
# licence (ADR 021 decision 2 as amended on 2026-11-12 by the owner's
# decision on Issue #487): the strict provenance conditions of lesson content
# do not apply to it. The exemption reaches exactly the files the hero's data
# file ``site/hero.yaml`` declares (``_home_hero_rasters``), not a directory:
# any other raster, also one under ``hero/``, keeps the requirement.

_AUTHORED_FIELDS = {"author", "licence", "source"}
_GENERATED_FIELDS = {"module"}
_RASTER_FIELDS = {
    "author",
    "script",
    "model",
    "prompt",
    "date",
    "licence",
    "master",
    "sha256",
    "source",
}
_RASTER_SUFFIXES = {".webp", ".png"}
_IMAGE_SUFFIXES = {".svg", *_RASTER_SUFFIXES}
_SHA256 = re.compile(r"[0-9a-f]{64}")


def _home_hero_rasters(repository: Path) -> frozenset[str]:
    """The register keys of the files of the home page's hero, the rasters
    that need no licence: the files ``site/hero.yaml`` declares (one per
    width, ``pbc.authoring.home``). Nothing is exempt when the data file is
    missing or breaks a rule; the build of Home reports that itself."""
    try:
        hero = home.HeroCopy.read(repository / SITE)
    except ValueError:
        return frozenset()
    return frozenset(file.removeprefix("assets/") for file in hero.image.files)


def _register_entries(repository: Path) -> tuple[dict[str, Any], list[str]]:
    """Return the entries of the register and the problems of its format."""
    path = repository / ASSET_REGISTER
    if not path.is_file():
        return {}, []
    try:
        data = yaml.safe_load(path.read_text())
    except yaml.YAMLError as error:
        return {}, [f"the register is not valid YAML: {error}"]
    if not isinstance(data, dict) or set(data) != {"assets"}:
        return {}, ["the register is not a mapping with the one key 'assets'"]
    entries = data["assets"]
    if not isinstance(entries, dict):
        return {}, ["'assets' is not a mapping of paths to entries"]
    return entries, []


def _asset_path(name: Any) -> Path | None:
    """The repository path of a register key, or None when it is no plain
    path under site/assets."""
    if not _is_text(name) or "\\" in name:
        return None
    relative = Path(name)
    if relative.is_absolute() or ".." in relative.parts or "." in relative.parts:
        return None
    return Path(ASSETS) / relative


def _is_authored(entry: Any) -> bool:
    return (
        isinstance(entry, dict)
        and set(entry) <= _AUTHORED_FIELDS
        and _is_text(entry.get("author"))
        and _is_text(entry.get("licence"))
        and ("source" not in entry or _is_text(entry["source"]))
    )


def _is_date(value: Any) -> bool:
    """A date as YAML reads ``2026-10-30``, or as such a text."""
    if isinstance(value, datetime.date):
        return True
    try:
        datetime.date.fromisoformat(str(value))
    except ValueError:
        return False
    return isinstance(value, str)


def _raster_problems(
    name: str, entry: Any, files: set[Path], unlicensed: frozenset[str] = frozenset()
) -> list[str]:
    """What the entry of the raster ``name`` lacks to be complete;
    ``unlicensed`` names the register keys that need no licence (the files
    of the home page's hero)."""
    if not isinstance(entry, dict):
        return [f"the entry of '{name}' is not a mapping"]
    problems = [
        f"the entry of '{name}' has the unknown field '{field}'"
        for field in sorted(set(entry) - _RASTER_FIELDS)
    ]
    # A file of the home page's hero may leave the licence out; a licence
    # that is given, there or anywhere else, is a text.
    for field in ("licence", "master"):
        if field == "licence" and name in unlicensed and field not in entry:
            continue
        if not _is_text(entry.get(field)):
            problems.append(f"the entry of '{name}' needs a '{field}'")
    if not (
        isinstance(entry.get("sha256"), str) and _SHA256.fullmatch(entry["sha256"])
    ):
        problems.append(
            f"the entry of '{name}' needs the 'sha256' of its master, 64 hex digits"
        )
    for field in ("author", "model", "prompt", "source"):
        if field in entry and not _is_text(entry[field]):
            problems.append(f"the '{field}' of '{name}' is not a text")
    if "date" in entry and not _is_date(entry["date"]):
        problems.append(f"the 'date' of '{name}' is not a date such as 2026-10-30")
    if not any(_is_text(entry.get(field)) for field in ("script", "author", "model")):
        problems.append(
            f"the entry of '{name}' names no origin: a 'script', an 'author',"
            " or a 'model' with its 'prompt' and 'date'"
        )
    if "model" in entry and not (
        _is_text(entry.get("prompt")) and _is_date(entry.get("date"))
    ):
        problems.append(
            f"the entry of '{name}' names a model without its prompt and date"
        )
    if "script" in entry:
        script = entry["script"]
        if not _is_text(script) or Path(script) not in files:
            problems.append(
                f"the script of '{name}' is not a file of the repository: {script!r}"
            )
    return problems


def _admitted_artwork(repository: Path) -> set[Path]:
    """The images under site/assets that the committed-artifact check admits:
    an SVG that the register names with an author and a licence, and a WebP or
    PNG that it names with a complete raster entry."""
    entries, problems = _register_entries(repository)
    if problems:
        return set()
    files = set(committed_files(repository))
    unlicensed = _home_hero_rasters(repository)
    artwork = set()
    for name, entry in entries.items():
        path = _asset_path(name)
        if path is None:
            continue
        if path.suffix == ".svg":
            admitted = _is_authored(entry)
        else:
            admitted = path.suffix in _RASTER_SUFFIXES and not _raster_problems(
                name, entry, files, unlicensed
            )
        if admitted:
            artwork.add(path)
    return artwork


def _asset_entry_problems(
    name: Any, entry: Any, files: set[Path], unlicensed: frozenset[str]
) -> list[str]:
    path = _asset_path(name)
    if path is None:
        return [f"'{name}' is not a path under {ASSETS}"]
    if path.suffix not in _IMAGE_SUFFIXES:
        return [
            f"'{name}' is not an SVG, a WebP, or a PNG; the register names nothing else"
        ]
    if path.suffix in _RASTER_SUFFIXES:
        problems = _raster_problems(name, entry, files, unlicensed)
        if path not in files:
            problems.append(f"'{name}' is registered, but there is no file {path}")
        return problems
    if not isinstance(entry, dict):
        return [f"the entry of '{name}' is not a mapping"]
    problems = [
        f"the entry of '{name}' has the unknown field '{field}'"
        for field in sorted(set(entry) - _AUTHORED_FIELDS - _GENERATED_FIELDS)
    ]
    if set(entry) & _GENERATED_FIELDS:
        if set(entry) & _AUTHORED_FIELDS:
            problems.append(
                f"the entry of '{name}' is either authored (author, licence)"
                " or generated (module), not both"
            )
        module = entry["module"]
        if not _is_text(module) or not _importable(module):
            problems.append(f"the module of '{name}' does not import: {module!r}")
        return problems
    if not _is_authored({key: entry[key] for key in entry if key in _AUTHORED_FIELDS}):
        problems.append(
            f"the entry of '{name}' needs an 'author' and a 'licence' (authored)"
            " or a 'module' (generated)"
        )
    if path not in files:
        problems.append(f"'{name}' is authored, but there is no file {path}")
    return problems


def _importable(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except ImportError, ValueError:
        return False


def check_asset_sources(repository: Path) -> list[Violation]:
    """Every SVG, WebP, and PNG under site/assets has its entry in the
    provenance register, and every entry follows the register's format."""
    entries, problems = _register_entries(repository)
    violations = [
        Violation("asset-source", ASSET_REGISTER, problem) for problem in problems
    ]
    files = set(committed_files(repository))
    unlicensed = _home_hero_rasters(repository)
    for name, entry in entries.items():
        violations += [
            Violation("asset-source", ASSET_REGISTER, problem)
            for problem in _asset_entry_problems(name, entry, files, unlicensed)
        ]
    registered = {_asset_path(name) for name in entries}
    for path in sorted(files):
        if (
            path.parts[:2] == Path(ASSETS).parts
            and path.suffix.lower() in _IMAGE_SUFFIXES
            and path not in registered
        ):
            violations.append(
                Violation(
                    "asset-source",
                    path.as_posix(),
                    f"an image under {ASSETS} without its entry in {ASSET_REGISTER}",
                )
            )
    return violations


# --- Format 2 -----------------------------------------------------------------
#
# The checks below apply to the lessons that declare ``lesson.format: 2``
# (architecture, "Lesson model"); a format 1 lesson passes unchanged.

CLAIM_TYPES = (
    "observational",
    "experimentally-supported",
    "numerically-verified",
    "formal-theorem",
)
FIGURE_STATUSES = (
    "measured",
    "calibrated",
    "processed",
    "simulated",
    "computed",
    "conceptual",
)
REFERENCE_ROLES = ("intuition", "derivation", "figure", "api", "paper", "advanced")
REFERENCES = f"{SITE}/references.yaml"
# Every field of a register entry; `reserved` is optional (see below).
REFERENCE_FIELDS = (
    "key",
    "concept",
    "url",
    "title",
    "author",
    "section",
    "role",
    "statement",
    "alternatives",
    "lessons",
    "last-checked",
    "licence",
)

_URL = re.compile(r"https?://|\bwww\.", re.IGNORECASE)
# A number a reader would take for a result: it has a decimal point or an
# exponent, or at least two digits. Used for alternative text and captions,
# which cannot hold an inline expression; a single digit there is a given
# value such as "slope 1".
_RESULT_LIKE = re.compile(r"\d+[.,]\d|\d[eE][+-]?\d|\d{2}")


def lesson_format(lesson: Lesson) -> int:
    front_matter = lesson.front_matter
    meta = front_matter.get("lesson") if isinstance(front_matter, dict) else None
    if isinstance(meta, dict) and meta.get("format") in FORMATS:
        return meta["format"]
    return 1


def format_2_pages(repository: Path) -> list[Path]:
    return [
        page
        for page in lesson_pages(repository)
        if lesson_format(read_lesson(page)) == 2
    ]


def _attribute(node: Node, name: str) -> str | None:
    """The value of the key-value attribute ``name`` of ``node``, or None."""
    if node["t"] in ("Div", "Span"):
        return dict(node["c"][0][2]).get(name)
    return None


def _figure_cells(lesson: Lesson) -> Iterator[tuple[Cell, dict[str, Any]]]:
    for path in _walk(lesson.blocks):
        cell = lesson.cell(path[-1])
        if cell is not None:
            options = cell.options
            if str(options.get("label", "")).startswith("fig-") or "fig-cap" in options:
                yield cell, options


def _data_use(lesson: Lesson) -> DataUse:
    """What the executed Python cells of the lesson derive from data."""
    cells = (lesson.cell(path[-1]) for path in _walk(lesson.blocks))
    return DataUse(cell.code for cell in cells if cell is not None and cell.executed)


# A figure cell of a lesson with an experiment: it shows the figure that the
# experiment recorded under the cell's label (docs/authoring.md, "The
# experiment of a lesson").
_SHOWN = re.compile(r"""result\.show\(\s*["'](fig-[a-z0-9-]+)["']\s*\)""")


def _records(tree: ast.AST) -> set[str]:
    """The names that hold the record of an experiment: bound to
    ``Experiment()`` or annotated ``Experiment``."""
    names = set()
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Call)
            and isinstance(node.value.func, ast.Name)
            and node.value.func.id == "Experiment"
        ):
            names |= {t.id for t in node.targets if isinstance(t, ast.Name)}
        elif (
            isinstance(node, ast.arg)
            and isinstance(node.annotation, ast.Name)
            and node.annotation.id == "Experiment"
        ):
            names.add(node.arg)
    return names


_UNREADABLE = object()


class ExperimentFigures:
    """Which figures of a lesson's experiment module are made from a dataset.

    The page's cell only shows the figure, so whether it is made from data is
    decided where the module records it, ``<experiment>.figure(label, draw)``:
    by the names that ``draw`` uses, followed through the whole module as
    ``DataUse`` follows them through the cells of a page.
    """

    def __init__(self, source: str, module: str = ""):
        self._tree = ast.parse(source)
        self._use = DataUse([source], inert=_records(self._tree))
        self.module = module

    def uses(self, label: str) -> bool | None:
        """Whether the figure ``label`` is made from data; None when the
        module records no such figure."""
        for node in ast.walk(self._tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "figure"
                and len(node.args) == 2
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == label
            ):
                return self._use.uses(ast.unparse(node.args[1]))
        return None

    def _constant(self, node: ast.AST) -> object:
        """The literal value of ``node``, following a module-level name."""
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            for statement in self._tree.body:
                if isinstance(statement, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == node.id
                    for t in statement.targets
                ):
                    return self._constant(statement.value)
            return _UNREADABLE
        if isinstance(node, ast.Tuple):
            items = tuple(self._constant(item) for item in node.elts)
            return _UNREADABLE if _UNREADABLE in items else items
        if isinstance(node, ast.Call):
            return node
        return _UNREADABLE

    def declaration(self, label: str) -> dict[str, object] | None:
        """The provenance the figure ``label`` declares (Issue #524),
        ``provenance=FigureProvenance(...)`` directly or through a module
        constant, as its keyword values; None when it declares none, and
        ``{"unreadable": True}`` when it cannot be read as literals."""
        for node in ast.walk(self._tree):
            if not (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "figure"
                and node.args
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == label
            ):
                continue
            given = [k.value for k in node.keywords if k.arg == "provenance"]
            given += node.args[2:3]
            if not given:
                return None
            call = self._constant(given[0])
            if not (
                isinstance(call, ast.Call)
                and isinstance(call.func, ast.Name)
                and call.func.id == "FigureProvenance"
                and not call.args
            ):
                return {"unreadable": True}
            values = {k.arg: self._constant(k.value) for k in call.keywords}
            if _UNREADABLE in values.values():
                return {"unreadable": True}
            return values
        return None


def _declaration_problems(
    name: str, options: dict[str, Any], declared: dict[str, object]
) -> Iterator[tuple[str, str]]:
    """The cell of a figure that declares its provenance in the experiment
    (Issue #524) names the same status, dataset, and artifact: the caption
    and the PNG state one provenance."""
    if declared.get("unreadable"):
        yield (
            "figure-dataset",
            f"figure cell '{name}': the experiment's provenance of the figure is"
            " not a FigureProvenance of literal values",
        )
        return
    # A model of the dataset (``model_of=True``) names it as fig-model-of
    # and has no fig-dataset (Issue #531).
    model_of = declared.get("model_of") is True
    expected = {
        "fig-status": declared.get("status"),
        "fig-dataset": None if model_of else declared.get("dataset"),
        "fig-model-of": declared.get("dataset") if model_of else None,
        "fig-artifact": declared.get("artifact"),
    }
    for option, value in expected.items():
        if options.get(option) != value:
            yield (
                "figure-dataset",
                f"figure cell '{name}' has {option} {options.get(option)!r}; its"
                f" experiment declares {value!r}",
            )


# The figures of a dataset that declare no provenance (Issue #531): AI6's
# picture D is a model input whose replay evidence was recorded with its
# painted status and credit, and changes only after its own review
# (I37; docs/architecture.md, "Figure provenance off the chart area").
UNDECLARED_MODEL_INPUTS = frozenset(
    {("pbc.mechanics.experiments.multimodal_physics_reasoning", "fig-picture-d")}
)


def _experiment_figures(repository: Path, lesson: Lesson) -> ExperimentFigures | None:
    """The figures of the lesson's declared experiment module, if it has one."""
    meta = (
        lesson.front_matter.get("lesson")
        if isinstance(lesson.front_matter, dict)
        else None
    )
    module = meta.get("experiment") if isinstance(meta, dict) else None
    if not isinstance(module, str) or not module.startswith("pbc."):
        return None
    file = repository / "src" / f"{module.replace('.', '/')}.py"
    if not file.is_file():
        return None
    try:
        return ExperimentFigures(file.read_text(encoding="utf-8"), module)
    except SyntaxError:
        return None


def declared_figure_pages(repository: Path) -> list[Path]:
    """The lesson pages with a figure whose experiment declares its
    provenance (Issues #524, #531): their captions carry the card's credit."""
    pages = []
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        experiment = _experiment_figures(repository, lesson)
        if experiment is None:
            continue
        for cell, _options in _figure_cells(lesson):
            shown = _SHOWN.search(cell.code)
            declared = None if shown is None else experiment.declaration(shown.group(1))
            if declared is not None and not declared.get("unreadable"):
                pages.append(page)
                break
    return pages


def _artifact_problems(
    card: dict, dataset: str, options: dict[str, Any]
) -> Iterator[tuple[str, str]]:
    """A figure of a dataset carries a status the artifact it shows allows."""
    status = options.get("fig-status")
    artifact = options.get("fig-artifact")
    if artifact is None and needs_artifact(card):
        yield (
            "figure-dataset",
            f"{dataset} holds measurements and a modelled artifact; say which one"
            " the figure shows with 'fig-artifact', one of"
            f" {', '.join(sorted(artifact_types(card)))}",
        )
    elif artifact is not None and str(artifact) not in artifact_types(card):
        yield (
            "figure-dataset",
            f"'fig-artifact' names {artifact!r}; the card of {dataset} has"
            f" {', '.join(sorted(artifact_types(card)))}",
        )
    else:
        allowed = allowed_statuses(card, None if artifact is None else str(artifact))
        if status not in allowed:
            shown = dataset if artifact is None else f"the {artifact} of {dataset}"
            yield (
                "figure-dataset",
                f"a figure of {shown} cannot be {status!r}; its card allows"
                f" {', '.join(sorted(allowed))}",
            )


def _dataset_card(dataset: str) -> dict | None:
    path = REGISTRY_DIR / f"{dataset}.yaml"
    return load_card(path) if path.is_file() else None


def _texts_of(value: Any) -> list[str]:
    return [
        item
        for item in (value if isinstance(value, list) else [value])
        if isinstance(item, str)
    ]


def _hand_typed_numbers(lesson: Lesson) -> Iterator[str]:
    """Words of prose with a digit that no inline expression produced.

    Allowed: math, code, headings, the statement of an exercise (its given
    values; not its solution), a span with the class ``given``, and material
    marked "not verified".
    """
    for path in _walk(lesson.blocks):
        node = path[-1]
        if node["t"] != "Str" or not any(ch.isdigit() for ch in node["c"]):
            continue
        ancestors = path[:-1]
        if any(
            parent["t"] == "Header"
            or _has_class(parent, "given")
            or _has_class(parent, NOT_VERIFIED)
            for parent in ancestors
        ):
            continue
        exercises = [
            i for i, parent in enumerate(ancestors) if _has_class(parent, "exercise")
        ]
        if exercises and not any(
            _has_class(parent, "solution") for parent in ancestors[exercises[-1] :]
        ):
            continue
        yield node["c"]


def _format_2_problems(
    lesson: Lesson, register: set[str], text: str, repository: Path
) -> Iterator[tuple[str, str]]:
    sections = _sections(lesson)
    # The self-check may follow the limits; it is not what the lesson does
    # not show.
    limits = [b for b in sections.get("limits", []) if not _has_class(b, "exercise")]
    if not limits:
        yield "limits", "no non-empty level-2 section with the identifier 'limits'"

    self_checks = _divs(lesson.blocks, "self-check")
    if len(self_checks) != 1:
        yield "self-check", f"{len(self_checks)} self-checks; a lesson has exactly one"
    for path in self_checks:
        node = path[-1]
        if not _has_class(node, "exercise") or not _divs(node["c"][1], "solution"):
            yield (
                "self-check",
                "the self-check is not an '.exercise' div with a '.solution'",
            )

    for path in _walk(lesson.blocks):
        node = path[-1]
        if _has_class(node, "claim") and _attribute(node, "type") not in CLAIM_TYPES:
            yield (
                "claim-type",
                f"claim with type {_attribute(node, 'type')!r}; the types are"
                f" {', '.join(CLAIM_TYPES)}",
            )
        if _has_class(node, "go-deeper") and _attribute(node, "ref") not in register:
            yield (
                "reference-key",
                f"'go-deeper' names {_attribute(node, 'ref')!r}, which is not in"
                f" {REFERENCES}",
            )

    data_use = _data_use(lesson)
    experiment = _experiment_figures(repository, lesson)
    for cell, options in _figure_cells(lesson):
        if options.get("fig-status") not in FIGURE_STATUSES:
            yield (
                "figure-status",
                f"figure cell '{options.get('label') or _first_line(cell.code)}' has no"
                f" 'fig-status' of {', '.join(FIGURE_STATUSES)}",
            )
        name = options.get("label") or _first_line(cell.code)
        dataset = options.get("fig-dataset")
        model_of = options.get("fig-model-of")
        shown = _SHOWN.search(cell.code)
        if experiment is not None and shown is not None:
            made_from_data = experiment.uses(shown.group(1))
            if made_from_data is None:
                yield (
                    "figure-dataset",
                    f"figure cell '{name}' shows {shown.group(1)!r}, which its"
                    " experiment does not record",
                )
        else:
            made_from_data = data_use.uses(cell.code)
        declared = (
            experiment.declaration(shown.group(1))
            if experiment is not None and shown is not None
            else None
        )
        if declared is not None:
            yield from _declaration_problems(name, options, declared)
        elif (
            (dataset is not None or model_of is not None)
            and experiment is not None
            and shown is not None
            and (experiment.module, shown.group(1)) not in UNDECLARED_MODEL_INPUTS
        ):
            # Since F173 every figure of a dataset declares its provenance:
            # its status and credit at the caption and in its PNG (I37).
            yield (
                "figure-dataset",
                f"figure cell '{name}' names a dataset, but its experiment"
                " declares no provenance: pass provenance=FigureProvenance(...)"
                " to experiment.figure",
            )
        if dataset is None and model_of is None and made_from_data:
            yield (
                "figure-dataset",
                f"figure cell '{name}' is made from a dataset (it uses a data"
                " reader, a sample, or a name derived from one) but names none:"
                " add 'fig-dataset' for a figure of the data, or 'fig-model-of'"
                " for a figure of a model fitted to it",
            )
        if dataset is not None and model_of is not None:
            yield (
                "figure-dataset",
                f"figure cell '{name}' has both 'fig-dataset' and 'fig-model-of';"
                " a figure that shows the data is a figure of the dataset",
            )
        if dataset is not None:
            card = _dataset_card(str(dataset))
            if card is None:
                yield (
                    "figure-dataset",
                    f"'fig-dataset' names {dataset!r}, which has no card in"
                    " data/registry",
                )
            else:
                yield from _artifact_problems(card, str(dataset), options)
        if dataset is None and options.get("fig-artifact") is not None:
            yield (
                "figure-dataset",
                f"figure cell '{name}' has 'fig-artifact' without 'fig-dataset'",
            )
        if model_of is not None:
            if _dataset_card(str(model_of)) is None:
                yield (
                    "figure-dataset",
                    f"'fig-model-of' names {model_of!r}, which has no card in"
                    " data/registry",
                )
            elif options.get("fig-status") != "simulated":
                yield (
                    "figure-dataset",
                    f"a figure of a model of {model_of} is 'simulated', not"
                    f" {options.get('fig-status')!r}; a figure that shows the data"
                    " names it with 'fig-dataset'",
                )
        for key in ("fig-alt", "fig-cap"):
            for value in _texts_of(options.get(key)):
                for word in value.split():
                    if _RESULT_LIKE.search(word):
                        yield (
                            "typed-number",
                            f"'{key}' of a figure holds {word!r}; describe the shape"
                            " and leave computed values to the table or the prose",
                        )

    for found in _URL.finditer(text):
        yield "raw-url", f"'{found.group(0)}' in the source; link through the register"
    for word in _hand_typed_numbers(lesson):
        yield (
            "typed-number",
            f"prose holds {word!r} without an inline expression; compute it, or"
            " mark a given value with [..]{.given}",
        )


def read_register(repository: Path) -> tuple[list[Any], str]:
    """Return the entries of the register and a problem text ('' if none)."""
    file = repository / REFERENCES
    if not file.is_file():
        return [], "the register is missing"
    try:
        data = yaml.safe_load(file.read_text(encoding="utf-8"))
    except yaml.YAMLError as problem:
        return [], f"not valid YAML: {problem}"
    entries = data.get("references") if isinstance(data, dict) else None
    if not isinstance(entries, list) or set(data) != {"references"}:
        return [], "must be a mapping with the one key 'references', a list"
    return entries, ""


def check_format_2(repository: Path) -> list[Violation]:
    """A lesson of format 2 has a limits section, exactly one self-check, a
    type on every claim, a status on every figure, only keys that the
    register holds, no URL, and no hand-typed number in prose or in alt text."""
    entries, _ = read_register(repository)
    keys = {entry.get("key") for entry in entries if isinstance(entry, dict)}
    violations = []
    for page in format_2_pages(repository):
        text = page.read_text(encoding="utf-8")
        match = _FRONT_MATTER.match(text)
        violations += [
            Violation(rule, _name(repository, page), problem)
            for rule, problem in _format_2_problems(
                read_lesson(page),
                keys,
                text[match.end() :] if match else text,
                repository,
            )
        ]
    return violations


def _lesson_id(lesson: Lesson) -> str | None:
    front_matter = lesson.front_matter
    meta = front_matter.get("lesson") if isinstance(front_matter, dict) else None
    return meta.get("id") if isinstance(meta, dict) else None


def _entry_problems(entry: Any) -> Iterator[str]:
    if not isinstance(entry, dict):
        yield "entry is not a mapping"
        return
    name = entry.get("key")
    for field in sorted(set(REFERENCE_FIELDS) - set(entry)):
        yield f"entry {name!r} has no field '{field}'"
    for field in sorted(set(entry) - set(REFERENCE_FIELDS) - {"reserved"}):
        yield f"entry {name!r} has the unknown field '{field}'"
    for field in REFERENCE_FIELDS:
        if (
            field in entry
            and field not in ("lessons", "last-checked")
            and not _is_text(entry[field])
        ):
            yield f"entry {name!r}: '{field}' is not a text"
    if _is_text(entry.get("key")) and not _ID.fullmatch(entry["key"]):
        yield f"entry {name!r}: 'key' must be lowercase words joined by '-'"
    if _is_text(entry.get("url")) and not entry["url"].startswith("https://"):
        yield f"entry {name!r}: 'url' must start with https://"
    if "role" in entry and entry["role"] not in REFERENCE_ROLES:
        yield f"entry {name!r}: 'role' must be one of {', '.join(REFERENCE_ROLES)}"
    if "lessons" in entry and not (
        _text_list(entry["lessons"]) and all(_ID.fullmatch(i) for i in entry["lessons"])
    ):
        yield f"entry {name!r}: 'lessons' must be a list of lesson ids"
    if "last-checked" in entry and not isinstance(entry["last-checked"], datetime.date):
        yield f"entry {name!r}: 'last-checked' must be a date such as 2026-10-09"
    if "reserved" in entry and not _is_text(entry["reserved"]):
        yield f"entry {name!r}: 'reserved' must give a reason"


def check_references(repository: Path) -> list[Violation]:
    """The register follows its schema, its keys are unique, and every entry
    is used by the lessons that its 'lessons' field names, or is reserved."""
    entries, problem = read_register(repository)
    if problem:
        return [Violation("register", REFERENCES, problem)]
    problems = [problem for entry in entries for problem in _entry_problems(entry)]
    entries = [entry for entry in entries if isinstance(entry, dict)]
    keys = [entry.get("key") for entry in entries]
    problems += [
        f"key {key!r} appears twice"
        for key in sorted({k for k in keys if keys.count(k) > 1}, key=str)
    ]

    users: dict[str, set[str]] = {}
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        for path in _divs(lesson.blocks, "go-deeper"):
            key = _attribute(path[-1], "ref")
            users.setdefault(str(key), set()).add(str(_lesson_id(lesson)))
    for entry in entries:
        key = entry.get("key")
        used = users.get(str(key), set())
        listed = (
            set(entry.get("lessons") or [])
            if _text_list(entry.get("lessons"))
            else set()
        )
        if not used and "reserved" not in entry:
            problems.append(f"entry {key!r} is used by no lesson and is not reserved")
        elif used and "reserved" in entry:
            problems.append(f"entry {key!r} is reserved but lessons use it")
        elif "reserved" in entry and listed:
            problems.append(
                f"entry {key!r} is reserved, so its 'lessons' must be empty, not"
                f" {sorted(listed)}"
            )
        elif used != listed:
            problems.append(
                f"entry {key!r}: 'lessons' is {sorted(listed)}, but the lessons that"
                f" use it are {sorted(used)}"
            )
    return [Violation("register", REFERENCES, problem) for problem in problems]


class _Outputs(HTMLParser):
    """The text of each stdout block a cell printed."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[str] = []
        self._depth = 0
        self._div_depth = 0
        self._pre = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = dict(attrs).get("class") or ""
        if tag == "div":
            if self._div_depth:
                self._div_depth += 1
            elif "cell-output-stdout" in classes.split():
                self._div_depth = 1
        elif tag == "pre" and self._div_depth:
            self._pre = True
            self.blocks.append("")

    def handle_endtag(self, tag: str) -> None:
        if tag == "div" and self._div_depth:
            self._div_depth -= 1
        elif tag == "pre":
            self._pre = False

    def handle_data(self, data: str) -> None:
        if self._pre:
            self.blocks[-1] += data


def check_console_blocks(repository: Path, site_dir: Path) -> list[Violation]:
    """A built page of a format 2 lesson prints no block of numbers; a
    result table is built by ``table()`` (docs/authoring.md)."""
    violations = []
    for page in format_2_pages(repository):
        built = site_dir / page.relative_to(repository / SITE).with_suffix(".html")
        if not built.is_file():
            violations.append(
                Violation("console-block", _name(repository, page), "no built page")
            )
            continue
        outputs = _Outputs()
        outputs.feed(built.read_text(encoding="utf-8"))
        violations += [
            Violation(
                "console-block",
                _name(repository, page),
                "a cell printed a block of numbers"
                f" ('{block.strip()[:40]}...'); use table()",
            )
            for block in outputs.blocks
            if is_numeric_console_block(block)
        ]
    return violations


# --- The glossary -------------------------------------------------------------

GLOSSARY = f"{SITE}/{glossary.GLOSSARY_FILE}"


def check_glossary(repository: Path) -> list[Violation]:
    """The glossary follows its format, every outside prerequisite of every
    lesson names an entry, and every entry is assumed by a lesson, which the
    glossary page links."""
    try:
        entries = glossary.Glossary.read(repository / SITE)
    except ValueError as error:
        return [Violation("glossary", GLOSSARY, str(error))]
    violations = [
        Violation("glossary", GLOSSARY, problem)
        for problem in glossary.problems(entries.entries)
    ]
    lesson_ids: set[str] = set()
    used: set[str] = set()
    for page in lesson_pages(repository):
        lesson = read_lesson(page)
        if lesson.front_matter_error or not isinstance(lesson.front_matter, dict):
            continue  # check_metadata reports it
        meta = lesson.front_matter.get("lesson")
        if not isinstance(meta, dict):
            continue
        lesson_ids.add(str(meta.get("id")))
        prerequisites = meta.get("prerequisites")
        outside = (
            prerequisites.get("outside") if isinstance(prerequisites, dict) else None
        )
        if not _text_list(outside):
            continue
        for text in outside:
            entry = entries.entry(text)
            if entry is None:
                violations.append(
                    Violation(
                        "glossary",
                        _name(repository, page),
                        f"outside prerequisite {text!r} names no glossary entry;"
                        " write it as 'Term: detail' with the term of an entry"
                        f" of {GLOSSARY}",
                    )
                )
            else:
                used.add(entry.term)
    for entry in entries.entries:
        if entry.term not in used:
            violations.append(
                Violation(
                    "glossary",
                    GLOSSARY,
                    f"entry {entry.term!r} is assumed by no lesson, so no lesson"
                    " links it",
                )
            )
        if entry.see and entry.see not in lesson_ids:
            violations.append(
                Violation(
                    "glossary",
                    GLOSSARY,
                    f"entry {entry.term!r}: 'see' {entry.see!r} is not the id of"
                    " any lesson",
                )
            )
    return violations


# --- The evidence map ---------------------------------------------------------


def check_evidence(repository: Path) -> list[Violation]:
    """Every claim of every lesson names evidence, and each name is an
    executed cell of the lesson, a register or card key, a Lean theorem, or a
    recorded run (pbc.authoring.evidence)."""
    return [
        Violation("evidence", problem.page, problem.message)
        for problem in evidence.problems(evidence.read_all(repository), repository)
    ]
