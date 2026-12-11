"""Check the selections by lines of the lesson pages without a build.

Every ``excerpt(..., lines=..., digest=...)`` call of a page names the digest
of the text its ranges select (``pbc.authoring.excerpt.selection_digest``,
Issue #707). The build checks it when the page renders; this check reads the
code cells of every page, runs their import statements, resolves the object
of each call, and compares the digest with today's source, so that a change
of ``src/pbc`` that moves a selected range fails the unit tests even when no
lesson is rendered.
"""

import ast
import re
from dataclasses import dataclass
from pathlib import Path

from pbc.authoring.excerpt import _location, check_digest, select

_CELL = re.compile(r"^```\{python\}[^\n]*\n(.*?)^```", re.DOTALL | re.MULTILINE)


@dataclass(frozen=True)
class Selection:
    """One ``excerpt(..., lines=...)`` call of a page."""

    where: str  # the page and the line of the call
    name: str  # the object as the call names it
    object_lines: tuple[str, ...]
    lines: object  # the ranges as written
    digest: str | None

    @property
    def text(self) -> str:
        """The text the ranges select, the ranges joined by a newline."""
        ranges = select(list(self.object_lines), self.lines, None)  # type: ignore[arg-type]
        return "\n".join("".join(self.object_lines[a - 1 : b]) for a, b in ranges)


def _cells(text: str) -> list[tuple[int, str]]:
    """The Python code cells of a page, each with the line of the page its
    code starts on."""
    return [
        (text.count("\n", 0, found.start(1)) + 1, found.group(1))
        for found in _CELL.finditer(text)
    ]


def _is_excerpt(call: ast.Call) -> bool:
    func = call.func
    name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
    return name == "excerpt"


def selections(page: Path) -> list[Selection]:
    """Every selection by lines of ``page``, its object resolved by the
    page's own imports."""
    trees = [
        (start, ast.parse(code)) for start, code in _cells(page.read_text("utf-8"))
    ]
    imports = [
        node
        for _, tree in trees
        for node in tree.body
        if isinstance(node, ast.Import | ast.ImportFrom)
    ]
    namespace: dict = {}
    module = ast.Module(body=imports, type_ignores=[])
    exec(compile(module, str(page), "exec"), namespace)
    found = []
    for start, tree in trees:
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and _is_excerpt(node)):
                continue
            keywords = {k.arg: k.value for k in node.keywords}
            if "lines" not in keywords:
                continue
            expression = ast.Expression(node.args[0])
            obj = eval(compile(expression, str(page), "eval"), namespace)
            digest = keywords.get("digest")
            found.append(
                Selection(
                    where=f"{page}:{start + node.lineno - 1}",
                    name=ast.unparse(node.args[0]),
                    object_lines=tuple(_location(obj)[0]),
                    lines=ast.literal_eval(keywords["lines"]),
                    digest=None if digest is None else ast.literal_eval(digest),
                )
            )
    return found


def selection_problems(page: Path) -> list[str]:
    """Every selection by lines of ``page`` whose digest is missing or no
    longer that of its text, as a message; an empty list when all hold."""
    problems = []
    for selection in selections(page):
        try:
            check_digest(
                selection.object_lines,
                selection.lines,
                selection.digest,
                selection.name,
            )
        except ValueError as error:
            problems.append(f"{selection.where}: {error}")
    return problems
