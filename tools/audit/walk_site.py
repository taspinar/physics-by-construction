"""Walks a built site by Next and Previous, and looks up its past addresses (F112).

    uv run python tools/audit/walk_site.py <site-dir> --commit <sha> [--out FILE]

``<site-dir>`` is the site CI built for ``<sha>``. The walk follows the links
"Next" at the end of the pages, from the one lesson without a "Previous", and
requires that it visits every lesson once, that "Previous" leads back the same
way, and that the eight courses, the four method paths, and the Lean lessons
each come as one unbroken stretch in the order of the curriculum. The
addresses are those of every page that the first-parent history of ``<sha>``
ever added under ``site/``: each must still be a page of the site.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from pbc.authoring.path import Curriculum, build_sequences, read_lessons

ROOT = Path(__file__).resolve().parents[2]
_PAGER = re.compile(r'<nav class="lesson-pager".*?</nav>', re.DOTALL)
_ROW = re.compile(r"<dt>(Previous|Next)</dt>\s*<dd>(.*?)</dd>", re.DOTALL)
_LINK = re.compile(r'href="([^"#]+index\.html)"')


def neighbours(site: Path, page: str) -> dict[str, str | None]:
    """The lesson pages that the pager of ``page`` links as Previous and Next."""
    pager = _PAGER.search((site / page).read_text(encoding="utf-8"))
    if pager is None:
        raise ValueError(f"{page} has no pager")
    found: dict[str, str | None] = {"Previous": None, "Next": None}
    for name, cell in _ROW.findall(pager.group(0)):
        targets = [
            ((site / page).parent / href).resolve().relative_to(site.resolve())
            for href in _LINK.findall(cell)
        ]
        lessons = [t.as_posix() for t in targets if t.parts[0] == "lessons"]
        found[name] = lessons[0] if lessons else None
    return found


def walk(site: Path, pages: list[str]) -> tuple[list[str], list[str]]:
    """The pages in the order of "Next", and what is wrong with the walk."""
    links = {page: neighbours(site, page) for page in pages}
    starts = [page for page, link in links.items() if link["Previous"] is None]
    if len(starts) != 1:
        return [], [f"{len(starts)} lessons have no Previous: {starts}"]
    order, found, page = [], [], starts[0]
    while page is not None:
        if page in order or page not in links:
            return order, [*found, f"Next leads to {page}, visited or no lesson"]
        if order and links[page]["Previous"] != order[-1]:
            found.append(f"Previous of {page} is not {order[-1]}")
        order.append(page)
        page = links[page]["Next"]
    missing = sorted(set(pages) - set(order))
    return order, found + [f"{page} is not on the walk" for page in missing]


def addresses(commit: str) -> list[str]:
    """The built address of every page ever added on the way to ``commit``."""
    log = subprocess.run(
        [
            *("git", "log", "--first-parent", "--diff-filter=AR", "--format="),
            *("--name-only", commit, "--", "site/*.qmd"),
        ],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    pages = {Path(line).relative_to("site") for line in log.splitlines() if line}
    # Quarto renders no file or directory whose name starts with an underscore.
    return sorted(
        page.with_suffix(".html").as_posix()
        for page in pages
        if not any(part.startswith("_") for part in page.parts)
    )


def report(site: Path, source: Path, commit: str) -> dict:
    lessons = read_lessons(source)
    built = {lesson.id: lesson.page.replace(".qmd", ".html") for lesson in lessons}
    order, found = walk(site, list(built.values()))
    sequences = []
    for sequence in build_sequences(lessons, Curriculum.read(source)):
        pages = [built[lesson.id] for lesson in sequence.lessons]
        at = order.index(pages[0]) if pages[0] in order else 0
        unbroken = order[at : at + len(pages)] == pages
        if not unbroken:
            found.append(f"{sequence.id}: not one stretch in the curriculum's order")
        sequences.append(
            {
                "id": sequence.id,
                "kind": sequence.kind,
                "lessons": len(pages),
                "unbroken": unbroken,
            }
        )
    ever = addresses(commit)
    gone = [address for address in ever if not (site / address).is_file()]
    return {
        "commit": commit,
        "lessons": len(built),
        "visited": len(order),
        "sequences": sequences,
        "addresses_ever_published": len(ever),
        "addresses_gone": gone,
        "problems": found,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", type=Path)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--out", type=Path)
    options = parser.parse_args()
    built = options.site / "lessons/mechanics/01-kinematics-as-a-program/index.html"
    if options.commit not in built.read_text(encoding="utf-8"):
        parser.error(f"the site was not built from {options.commit}")
    found = report(options.site, ROOT / "site", options.commit)
    text = json.dumps(found, indent=2) + "\n"
    if options.out:
        options.out.write_text(text, encoding="utf-8")
    print(text, end="")
    return 1 if found["problems"] or found["addresses_gone"] else 0


if __name__ == "__main__":
    sys.exit(main())
