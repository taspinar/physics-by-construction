"""Give the built pages the parts of the reading layout that need markup
(Issue #720; docs/atelier.md, "The mobile rule").

Runs after the site is rendered (``post-render`` in ``_quarto.yml``) and
rewrites three things on every built page:

- **The contents on a phone.** Below the theme's break point (768 CSS px) the
  margin with "On this page" is hidden. The page gets a second list of its
  sections, a native ``<details>`` that is closed in the HTML, after the title
  (on a lesson directly above the lesson header, on an introduction after the
  breadcrumb). The style sheet shows it only where the margin is hidden, so a
  reader meets one of the two, and it opens without a script.
- **The outcomes.** The list in the header's row "What you'll learn" is put in
  a native ``<details>`` that is open in the HTML, so a reader without scripts
  has the list as before; ``site/learner/outcomes.js``, loaded right after the
  header, closes it on a phone before the first paint. Its summary holds the
  number of outcomes as text, so it has a label without the style sheet too;
  it is a control of the phone layout only, and at every other width the script
  takes it away, and without scripts the style sheet clips its label.
- **Inline mathematics and the punctuation directly after it** (Issue #730).
  A browser may break the line between an equation and the comma after it, so
  the two are put in one ``<span class="math-tail">`` that does not wrap. When
  the tag of an inline element stands between them (an emphasis that ends with
  the equation or starts with the comma), the span takes the whole element,
  whose own text wraps as before, and an equation inside that element has
  such a span of its own. No character of the page changes.

The rewrites find their places in the HTML that Quarto and the header cell
write, and rely on this of it: the table of contents (``<nav id="TOC">``), the
title block, and the breadcrumb hold no element of their own kind, and the
outcomes are one list without a list inside it. Where a page does not have
that, the end of the element cannot be told, so the script stops the render
with the name of the page instead of placing markup by a guess. Inline
elements that cross, or lack a tag, are never taken into a span.

Idempotent; no inputs but the built files.
"""

import html
import os
import re
import unicodedata
from pathlib import Path

CONTENTS = "contents-phone"
OUTCOMES = "lesson-outcomes"
MATH_TAIL = "math-tail"
SCRIPT = "learner/outcomes.js"

TOC = re.compile(r'<nav id="TOC"[^>]*>.*?</nav>', re.S)
LIST_TAG = re.compile(r"<(/?)ul\b[^>]*>")
SECTION = re.compile(r'<a href="(#[^"]*)"[^>]*>(.*?)</a>', re.S)
LESSON_HEADER = re.compile(r'<div class="lesson-header(?: [^"]*)?">')
BREADCRUMB = re.compile(r'\s*<nav class="pbc-breadcrumb".*?</nav>', re.S)
TITLE_BLOCK = re.compile(r'<header id="title-block-header".*?</header>', re.S)
OUTCOMES_ROW = re.compile(
    r"(<dt>\s*What you(?:\u2019|'|&#39;|&rsquo;)ll learn\s*</dt>\s*<dd>\s*)"
    r"(<ul>.*?</ul>)(\s*</dd>)",
    re.S,
)
DETAILS = '<details class="lesson-header-details">'
# The elements that may stand between an equation and its punctuation.
INLINE = "a|abbr|b|cite|code|del|em|i|ins|mark|q|s|small|span|strong|sub|sup|u"
# What with_math_tails reads of a page: an equation, or a tag of an inline
# element; a comment, a script, and a style sheet are passed over whole.
PART = re.compile(
    r"<!--.*?-->|<(?P<raw>script|style)\b.*?</(?P=raw)>"
    r"|(?P<math><math\b(?P<attributes>[^>]*)>.*?</math>)"
    rf"|<(?P<close>/?)(?P<name>{INLINE})(?=[\s>])(?:[^>\"]|\"[^\"]*\")*>",
    re.S,
)
MATH_TAIL_OPEN = f'<span class="{MATH_TAIL}">'
ENTITY = re.compile(r"&(?:#\d+|#[xX][0-9a-fA-F]+|\w+);")


def sections(toc: str) -> list[tuple[str, str]]:
    """The address and the title (HTML) of every top section of a table of
    contents: the entries of its outer list, without the lists inside it."""
    outer, depth, last = [], 0, 0
    for tag in LIST_TAG.finditer(toc):
        if depth == 1:
            outer.append(toc[last : tag.start()])
        depth += -1 if tag.group(1) else 1
        last = tag.end()
    return SECTION.findall("".join(outer))


def whole(found: re.Match[str], tag: str, what: str) -> str:
    """The HTML of the element that ``found`` matched up to the first closing
    ``tag``; an error when it holds another ``tag``, since it is then cut off."""
    part = found.group(0)
    if len(re.findall(rf"<{tag}\b", part)) != 1:
        raise ValueError(
            f"{what} holds a <{tag}> inside it; site/reading.py expects none"
        )
    return part


def with_contents(text: str) -> str:
    """The page with its sections in a closed disclosure after the title."""
    toc = TOC.search(text)
    if toc is None or f'class="{CONTENTS}"' in text:
        return text
    found = sections(whole(toc, "nav", "the table of contents"))
    title = TITLE_BLOCK.search(text)
    if not found or title is None:
        return text
    whole(title, "header", "the title block")
    items = "".join(f'<li><a href="{href}">{name}</a></li>' for href, name in found)
    box = (
        f'<nav class="{CONTENTS}" role="doc-toc" aria-label="On this page">'
        f"<details><summary>On this page</summary><ol>{items}</ol></details></nav>\n"
    )
    header = LESSON_HEADER.search(text, title.end())
    if header is not None:
        place = header.start()
    else:
        crumbs = BREADCRUMB.match(text, title.end())
        if crumbs:
            whole(crumbs, "nav", "the breadcrumb")
        place = crumbs.end() if crumbs else title.end()
        box = "\n" + box
    return text[:place] + box + text[place:]


def with_outcomes(text: str, depth: int) -> str:
    """The page with the outcomes of its lesson header in a disclosure."""
    header = LESSON_HEADER.search(text)
    if header is None or f'class="{OUTCOMES}"' in text:
        return text
    end = text.find(DETAILS, header.end())
    row = OUTCOMES_ROW.search(text, header.end(), end if end >= 0 else len(text))
    if row is None:
        return text
    whole(row, "ul", "the list of outcomes")
    count = row.group(2).count("<li>")
    label = f"{count} outcome{'' if count == 1 else 's'}"
    script = f'<script src="{"../" * depth}{SCRIPT}"></script>'
    return (
        text[: row.start()]
        + row.group(1)
        + f'<details class="{OUTCOMES}" open>'
        + f'<summary aria-label="What you\'ll learn: {label}">'
        + f'<span class="{OUTCOMES}-label">{label}</span></summary>\n'
        + f"{row.group(2)}</details>{script}"
        + row.group(3)
        + text[row.end() :]
    )


def is_punctuation(character: str) -> bool:
    """Whether ``character``, as a reader sees it, is punctuation. An ampersand
    is not: it stands between two things, not at the end of one."""
    return unicodedata.category(character).startswith("P") and character != "&"


def punctuation_at_the_start(text: str, start: int) -> int:
    """Where the punctuation that stands at ``start`` in the HTML ``text``
    ends; ``start`` itself when none does. A character reference (``&comma;``,
    ``&#44;``) counts as the character it stands for."""
    end = start
    while end < len(text):
        if entity := ENTITY.match(text, end):
            if not all(map(is_punctuation, html.unescape(entity.group(0)))):
                break
            end = entity.end()
        elif is_punctuation(text[end]):
            end += 1
        else:
            break
    return end


def math_tails(text: str) -> list[tuple[int, int]]:
    """The start and the end of every range that holds an inline equation and
    the punctuation directly after it, also when tags of inline elements stand
    between the two; and of an equation inside an element of its range. A range
    holds whole elements, and no two ranges cross."""
    equations: list[re.Match[str]] = []
    tags: dict[int, re.Match[str]] = {}
    partner: dict[int, re.Match[str]] = {}
    open_tags: list[re.Match[str]] = []
    for part in PART.finditer(text):
        if part["math"]:
            if 'display="block"' not in part["attributes"]:
                equations.append(part)
        elif part["name"]:
            tags[part.start()] = part
            if not part["close"]:
                open_tags.append(part)
            elif open_tags and open_tags[-1]["name"] == part["name"]:
                opening = open_tags.pop()
                partner[part.start()], partner[opening.start()] = opening, part
            else:
                # Elements that cross, or a tag without its partner: what is
                # open here has no end that can be told.
                open_tags.clear()

    ranges: list[tuple[int, int]] = []
    for equation in equations:
        start, end, place = equation.start(), equation.end(), equation.end()
        while (tag := tags.get(place)) and (other := partner.get(place)):
            start, end = min(start, other.start()), max(end, other.end())
            place = tag.end()
        length = punctuation_at_the_start(text, place) - place
        if length:
            ranges.append((start, max(end, place + length)))
            if start < equation.start():
                # Chromium takes the break after the equation from the element
                # it stands in, so the equation has a span of its own there.
                ranges.append(equation.span())

    apart: list[tuple[int, int]] = []
    around: list[tuple[int, int]] = []  # those that hold the place reached
    for start, end in sorted(ranges, key=lambda r: (r[0], -r[1])):
        while around and around[-1][1] <= start:
            apart.append(around.pop())
        # Two ranges that cross share an element: they become one.
        while around and around[-1][1] < end:
            start = around.pop()[0]
        around.append((start, end))
    return sorted(apart + around)


def with_math_tails(text: str) -> str:
    """The page with every inline equation and the punctuation directly after
    it in one span that does not wrap."""
    added: list[tuple[int, int, str]] = []
    for start, end in math_tails(text):
        if text.endswith(MATH_TAIL_OPEN, 0, start):
            continue
        added.append((start, 1, MATH_TAIL_OPEN))
        added.append((end, 0, "</span>"))
    pieces, last = [], 0
    for place, _, tag in sorted(added):
        pieces += [text[last:place], tag]
        last = place
    return "".join(pieces) + text[last:]


def finished(text: str, depth: int) -> str:
    """The page ``text``, ``depth`` directories below the site's root, with
    the three rewrites."""
    return with_math_tails(with_outcomes(with_contents(text), depth))


def main() -> None:
    output = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
    for page in sorted(output.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        try:
            updated = finished(text, len(page.relative_to(output).parts) - 1)
        except ValueError as error:
            raise SystemExit(f"{page.relative_to(output)}: {error}") from None
        if updated != text:
            page.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
