"""The module map: one generated line per module of ``src/pbc/``, per package.

Every module of the package is listed in ``docs/modules/<package>.md`` with
the first sentence of its docstring (Issue #676, D1), so that a module added,
removed, or redescribed changes one line in the file of its own package, and
no shared table grows with every feature. The top-level modules
(``pbc.experiment``, ``pbc.figure_language``, ...) and the package ``pbc``
itself are listed in ``docs/modules/pbc.md``.

The sources are read with :mod:`ast`, never imported, so that a module whose
optional dependency is absent (the vendor SDK of
``pbc.instruments.analog_discovery``) is still described. The first sentence
is the docstring's text, its line breaks joined, up to the first full stop
that follows a word and is followed by whitespace; the abbreviations
``et al.``, ``e.g.``, and ``i.e.`` end no sentence.

The generated lines sit between the markers ``<!-- generated: modules -->``
and ``<!-- end generated: modules -->``, sorted by dotted name; the text
outside the markers is written by hand and kept: what the package is for, and
links to the documents that specify it. The files hold descriptions only: a
statement of a decision, a boundary, an interface, or an invariant belongs in
``docs/architecture.md`` or an ADR (ADR 020, the addendum of Issue #676)::

    uv run python -m pbc.authoring.modules          # show what differs
    uv run python -m pbc.authoring.modules --write  # write the regions

``tests/unit/test_module_map.py`` fails when a region differs from what the
sources give, when a module has no docstring or a first sentence that is empty
or longer than :data:`MAX_SENTENCE` characters, and when a package has no file.
"""

import ast
import difflib
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
SOURCE_DIR = Path("src")
MODULES_DIR = Path("docs/modules")
REGION = "modules"
MAX_SENTENCE = 300
_START = f"<!-- generated: {REGION} -->"
_END = f"<!-- end generated: {REGION} -->"
_WRITE = "uv run python -m pbc.authoring.modules --write"
# A full stop after a non-space character, followed by whitespace or the end,
# and not the stop of an abbreviation that ends no sentence.
_SENTENCE_END = re.compile(r"(?<=\S)(?<!\bal)(?<!e\.g)(?<!i\.e)\.(?=\s|$)")


@dataclass(frozen=True)
class Module:
    """One module: its dotted name, its package file, and its first sentence."""

    name: str
    package: str
    sentence: str | None


def first_sentence(docstring: str | None) -> str | None:
    """The first sentence of ``docstring``, line breaks joined; None if empty."""
    if docstring is None:
        return None
    text = " ".join(docstring.split())
    if not text:
        return None
    match = _SENTENCE_END.search(text)
    return text[: match.end()] if match else text


def dotted_name(path: Path, source: Path) -> str:
    """The dotted name of the module at ``path`` under ``source``."""
    parts = list(path.relative_to(source).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def package_of(name: str, package_names: set[str]) -> str:
    """The file a module is listed in: its top-level package, or ``pbc``."""
    parts = name.split(".")
    return parts[1] if len(parts) > 1 and parts[1] in package_names else "pbc"


def modules(root: Path = REPO_ROOT) -> list[Module]:
    """Every module under ``src/pbc/``, sorted by dotted name."""
    source = Path(root) / SOURCE_DIR
    package_dir = source / "pbc"
    package_names = {
        p.name
        for p in package_dir.iterdir()
        if p.is_dir() and (p / "__init__.py").is_file()
    }
    out = []
    for path in sorted(package_dir.rglob("*.py")):
        name = dotted_name(path, source)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        out.append(
            Module(
                name,
                package_of(name, package_names),
                first_sentence(ast.get_docstring(tree)),
            )
        )
    return sorted(out, key=lambda m: m.name)


def packages(root: Path = REPO_ROOT) -> list[str]:
    """The names of the module files: ``pbc`` and every top-level package."""
    return sorted({m.package for m in modules(root)} | {"pbc"})


def problems_of_docstrings(found: list[Module]) -> list[str]:
    """Every module without a docstring, or whose first sentence is too long."""
    out = []
    for module in found:
        if module.sentence is None:
            out.append(f"{module.name}: no module docstring")
        elif len(module.sentence) > MAX_SENTENCE:
            out.append(
                f"{module.name}: first sentence has {len(module.sentence)} characters, "
                f"more than {MAX_SENTENCE}"
            )
    return out


def region_body(found: list[Module], package: str) -> str:
    """The generated lines of the file of ``package``."""
    return "\n".join(
        f"- `{m.name}`: {_markdown(m.sentence)}" for m in found if m.package == package
    )


def _markdown(sentence: str | None) -> str:
    # A docstring marks code with two backticks (reStructuredText), the map
    # with one (Markdown).
    return sentence.replace("``", "`") if sentence else "(no docstring)"


def _pattern() -> re.Pattern:
    start, end = re.escape(_START), re.escape(_END)
    return re.compile(rf"^{start}\n(.*?)^{end}$", re.DOTALL | re.MULTILINE)


def region_text(text: str) -> str | None:
    """The body of the generated region of ``text``, or None when it has no markers."""
    match = _pattern().search(text)
    return match.group(1).rstrip("\n") if match else None


def with_region(text: str, body: str) -> str:
    """``text`` with its generated region replaced by ``body``; appended if absent."""
    block = f"{_START}\n{body}\n{_END}"
    if _pattern().search(text):
        return _pattern().sub(lambda _: block, text, count=1)
    return text.rstrip("\n") + ("\n\n" if text.strip() else "") + block + "\n"


def check(root: Path = REPO_ROOT) -> list[str]:
    """Every problem of the module map: docstrings, missing files, and stale regions."""
    root = Path(root)
    found = modules(root)
    out = problems_of_docstrings(found)
    for package in packages(root):
        relative = MODULES_DIR / f"{package}.md"
        path = root / relative
        if not path.is_file():
            out.append(f"{relative}: missing; run {_WRITE}")
            continue
        current = region_text(path.read_text(encoding="utf-8"))
        body = region_body(found, package)
        if current is None:
            out.append(f"{relative}: no generated region {REGION!r}")
        elif current != body:
            diff = difflib.unified_diff(
                current.splitlines(),
                body.splitlines(),
                "map",
                "sources",
                lineterm="",
                n=0,
            )
            out.append(
                f"{relative}: region differs from the sources (run {_WRITE}):\n"
                + "\n".join(diff)
            )
    expected = {f"{p}.md" for p in packages(root)}
    directory = root / MODULES_DIR
    if directory.is_dir():
        for path in sorted(directory.glob("*.md")):
            if path.name not in expected and path.name != "README.md":
                out.append(
                    f"{MODULES_DIR / path.name}: no package of that name under src/pbc/"
                )
    return out


def write(root: Path = REPO_ROOT) -> list[Path]:
    """Write the generated region of every module file; returns the files changed."""
    root = Path(root)
    found = modules(root)
    changed = []
    for package in packages(root):
        path = root / MODULES_DIR / f"{package}.md"
        title = "pbc" if package == "pbc" else f"pbc.{package}"
        text = path.read_text(encoding="utf-8") if path.is_file() else f"# `{title}`\n"
        new = with_region(text, region_body(found, package))
        if new != text or not path.is_file():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(new, encoding="utf-8")
            changed.append(path)
    return changed


def main(argv: list[str]) -> int:
    if argv not in ([], ["--write"]):
        print("usage: python -m pbc.authoring.modules [--write]", file=sys.stderr)
        return 2
    if argv == ["--write"]:
        for path in write():
            print(f"wrote {path.relative_to(REPO_ROOT)}")
        problems = problems_of_docstrings(modules())
    else:
        problems = check()
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
