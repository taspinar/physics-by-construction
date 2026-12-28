"""The hand-run accessibility audit finds each defect it looks for (Issue #816).

Every test plants one defect in a page that is clean, so that a check which
has stopped seeing its defect fails here, and not silently in an audit.
The last tests hold the corrections of site.css that the audit led to.
"""

import importlib.util
import re

import pytest
from support.paths import REPO_ROOT, SITE_SOURCE
from support.site_server import SiteServer

PATH = REPO_ROOT / "tools" / "audit" / "accessibility.py"
SPEC = importlib.util.spec_from_file_location("accessibility", PATH)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)

FORMULA = (
    '<span class="math"><math><semantics><mrow><mi>x</mi><mo>=</mo><mn>2</mn></mrow>'
    '<annotation encoding="application/x-tex">x = 2</annotation></semantics></math>'
    "</span>"
)
CLEAN = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>A page</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {{ margin: 1rem; font: 16px/1.4 sans-serif; color: #111; background: #fff }}
:focus-visible {{ outline: 3px solid #0047ab; outline-offset: 2px }}
.box {{ width: 12em }}
</style></head><body>
<header><nav aria-label="Site"><a href="#one">One</a> <a href="#two">Two</a></nav>
</header>
<main><h1 id="one">Title</h1><p>Text with <a href="#two">a link</a>, {FORMULA}.</p>
<nav aria-label="Pages"><a href="#one">Next</a></nav>
<h2 id="two">Part</h2>
<details name="group"><summary>More</summary><h3>Inside</h3>
<p><button type="button">Press</button> and a sentence.</p></details>
<details name="group"><summary>Still more</summary><p>Words.</p></details>
<table><caption>Numbers</caption><thead><tr><th>A</th><th>B</th></tr></thead>
<tbody><tr><td>1</td><td>2</td></tr></tbody></table>
<figure><p>Drawing</p><figcaption>A drawing</figcaption></figure>
<div class="box"><p>A sentence in a box that is as high as its text.</p></div>
<label>Name <input type="text"></label>
<fieldset><legend>Pick</legend><label><input type="radio" name="r"> a</label>
<label><input type="radio" name="r"> b</label></fieldset>
<!-- here --></main>
<footer><a href="#one">Top</a></footer></body></html>
"""


@pytest.fixture(scope="module")
def served(tmp_path_factory):
    directory = tmp_path_factory.mktemp("site")
    with SiteServer(directory) as server:
        yield directory, server


@pytest.fixture
def run(browser, served):
    """Run one check on ``CLEAN`` with the replacements made in it."""

    def result(check, *replacements, viewport=audit.DESKTOP, disclosures=True):
        html = CLEAN
        for old, new in replacements:
            assert old in html
            html = html.replace(old, new, 1)
        directory, server = served
        (directory / "page.html").write_text(html, encoding="utf-8")
        with audit.opened(browser, server, "page.html", viewport, disclosures) as (
            page,
            found,
        ):
            more, facts = check(page)
        return {item["check"] for item in found + more}, facts, found + more

    return result


def add(html: str) -> tuple[str, str]:
    return "<!-- here -->", html


@pytest.mark.parametrize(("name", "viewport", "disclosures", "check"), audit.RUNS)
def test_a_clean_page_passes(run, name, viewport, disclosures, check):
    found, facts, details = run(check, viewport=viewport, disclosures=disclosures)
    # axe leaves the parts of a formula to a person, on every page.
    left = {"axe-review:color-contrast", "plain-review:color-contrast"}
    assert found <= left, details
    assert all("formula" in item for item in details)
    if name.startswith("keyboard"):
        # Four links outside the closed parts, one in the footer, two summaries,
        # the field, and one stop for the two radio buttons; then the button.
        assert facts["stops"] == (10 if disclosures else 9)
        # The way back starts from the last of them.
        assert facts["back"] == facts["stops"] - 1


TRAP = """<button type="button" id="trap">Trap</button><script>
document.getElementById("trap").addEventListener("keydown", (event) => {
  if (event.key === "Tab") event.preventDefault(); });</script>"""
PAIR = """<button type="button" id="a">A</button><button type="button" id="b">B</button>
<script>document.getElementById("b").addEventListener("keydown", (event) => {
  if (event.key === "Tab" && !event.shiftKey) { event.preventDefault();
    document.getElementById("a").focus(); } });</script>"""
BACKWARDS = TRAP.replace('"Tab")', '"Tab" && event.shiftKey)')
SKIPPED = """<button type="button" id="before">Before</button>
<button type="button">Skipped</button><button type="button" id="after">After</button>
<script>document.getElementById("before").addEventListener("keydown", (event) => {
  if (event.key === "Tab" && !event.shiftKey) { event.preventDefault();
    document.getElementById("after").focus(); } });</script>"""
MOUSE = """<div id="mouse">Click me</div><script>
document.getElementById("mouse").addEventListener("click", () => {});</script>"""
SMALL = "position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"


@pytest.mark.parametrize(
    ("html", "expected"),
    [
        (TRAP, "keyboard-trap"),
        (PAIR, "keyboard-trap"),
        (BACKWARDS, "keyboard-trap"),
        (SKIPPED, "keyboard-not-reached"),
        (MOUSE, "mouse-only"),
        ('<p onclick="void 0">Click me</p>', "mouse-only"),
        ('<a href="#one" style="outline:none">No ring</a>', "focus-ring"),
        ('<a href="#one" style="outline-color:#ddd">Pale ring</a>', "focus-ring"),
        ('<a href="#one" style="outline:none">No ring</a>', "focus-no-change"),
        # A ring that the box around the link cuts off on every side.
        (
            '<div style="overflow:hidden;width:6em;height:2em">'
            '<a href="#one" style="display:block;height:100%">Cut</a></div>',
            "focus-no-change",
        ),
        # The second of a kind is photographed only because it is tall: its box
        # cuts the sides of the ring, and the screen its top and bottom.
        (
            '<div><p tabindex="0">Short</p></div><div style="overflow:auto">'
            '<p tabindex="0" style="height:1500px">Tall</p></div>',
            "focus-no-change",
        ),
        (f'<div style="{SMALL}"><a href="#one">Hidden</a></div>', "focus-covered"),
        (
            '<div style="position:relative"><a href="#one">Under</a><div'
            ' style="position:absolute;inset:-9px;background:#fff"></div></div>',
            "focus-covered",
        ),
        (
            '<a href="#one" style="position:absolute;left:-500px">Away</a>',
            "focus-invisible",
        ),
    ],
)
def test_the_keyboard_check_finds(run, html, expected):
    assert expected in run(audit.check_keyboard, add(html))[0]


def test_a_control_in_a_closed_part_is_audited_only_when_open(run):
    plant = ("<p>Words.</p>", '<p><a href="#one" style="outline:none">x</a></p>')
    assert "focus-ring" not in run(audit.check_keyboard, plant, disclosures=False)[0]
    assert "focus-ring" in run(audit.check_keyboard, plant)[0]


def test_a_part_that_closes_again_is_reported(run):
    html = """<details id="shut"><summary>Shut</summary>x</details><script>
      const shut = document.getElementById("shut");
      new MutationObserver(() => { if (shut.open) shut.open = false; })
        .observe(shut, { attributes: true });</script>"""
    assert "does-not-open" in run(audit.check_structure, add(html))[0]


def test_a_request_to_another_host_is_reported(run):
    html = '<img alt="x" src="http://other.invalid/x.png">'
    assert "other-origin" in run(audit.check_structure, add(html))[0]


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        ('<h1 id="one">Title</h1>', '<p id="one">Title</p>', "heading-one"),
        ("<!-- here -->", "<h1>Again</h1>", "heading-one"),
        ("<h3>Inside</h3>", "<h4>Inside</h4>", "heading-skip"),
        ("<h3>Inside</h3>", "<h3></h3>", "heading-empty"),
        ('<nav aria-label="Pages">', "<nav>", "landmark-name"),
        ('<nav aria-label="Pages">', '<nav aria-label="Site">', "landmark-name"),
        ("<!-- here -->", "</main><main>", "landmark-count"),
        ("<th>A</th><th>B</th>", "<td>A</td><td>B</td>", "table-headers"),
        ("<th>A</th>", "<td>A</td>", "table-headers"),
        ("<th>A</th>", "<th></th>", "table-empty-header"),
        ("<caption>Numbers</caption>", "", "table-caption"),
        ("<figcaption>A drawing</figcaption>", "", "figure-caption"),
        ('<a href="#one">Next</a>', '<a href="#one" tabindex="3">N</a>', "tab-order"),
    ],
)
def test_the_structure_check_finds(run, old, new, expected):
    assert run(audit.check_structure, (old, new))[0] == {expected}


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        (">x = 2</annotation>", "></annotation>", "equation-tex"),
        ("<mi>x</mi><mo>=</mo><mn>2</mn>", "", "equation-empty"),
        ("<mi>x</mi>", "<merror><mi>x</mi></merror>", "equation-error"),
        ("<mi>x</mi>", '<mi style="color:#ccc">x</mi>', "equation-colour"),
        ('<span class="math">', '<span aria-hidden="true">', "equation-hidden"),
        (FORMULA, '<span class="math">x = 2</span>', "equation-raw"),
        (FORMULA, r"\(x = 2\)", "equation-raw"),
        (FORMULA, "$$x$$", "equation-raw"),
    ],
)
def test_the_equation_check_finds(run, old, new, expected):
    assert run(audit.check_equations, (old, new))[0] == {expected}


def test_the_equation_check_lists_the_longest_formula(run):
    _, facts, _ = run(audit.check_equations)
    assert facts == {"formulas": 1, "longest": [{"characters": 5, "tex": "x = 2"}]}


def test_axe_sees_inside_an_open_disclosure_only(run):
    plant = ("<p>Words.</p>", '<p style="color:#bbb">Words that are pale.</p>')
    closed = run(audit.check_axe, plant, disclosures=False)[0]
    assert "axe:color-contrast" not in closed
    assert "axe:color-contrast" in run(audit.check_axe, plant)[0]


def test_the_results_that_axe_cannot_decide_are_listed(run):
    html = (
        '<div style="background:linear-gradient(#fff,#000)"><p>On a gradient</p></div>'
    )
    _, _, found = run(audit.check_axe, add(html))
    assert any(
        item["check"] == "axe-review:color-contrast" and "gradient" in item["detail"]
        for item in found
    )


def test_pale_text_on_a_gradient_is_found(run):
    html = """<div style="background:linear-gradient(#fff0,#fff0),#fff">
      <p style="color:#bbb">Pale words</p></div>"""
    assert "axe:color-contrast" not in run(audit.check_axe, add(html))[0]
    assert "plain:color-contrast" in run(audit.check_contrast, add(html))[0]


FIXED_HEIGHT = (
    '<div class="box">',
    '<div class="box" style="height:70px;overflow:hidden">',
)
WIDE = f'<p style="white-space:nowrap">{"A long line of text. " * 8}</p>'
LINE = '<p style="white-space:nowrap;width:{}px{}">A line that does not wrap here</p>'


@pytest.mark.parametrize(
    ("check", "plant", "expected"),
    [
        (audit.check_text_spacing, FIXED_HEIGHT, "spacing-cut"),
        (audit.check_large_text, FIXED_HEIGHT, "large-text-cut"),
        (
            audit.check_text_spacing,
            add(LINE.format(235, ";overflow:hidden")),
            "spacing-cut",
        ),
        (
            audit.check_text_spacing,
            add('<div style="height:1.4em"><p style="margin:0">Two words of text that'
                " fill about one line and then some more, on a wide screen, and go on"
                " to its very end so that they need a second one.</p></div>"
                "<p style='margin:0'>Under it.</p>"),
            "spacing-overlap",
        ),
        (audit.check_large_text, add(WIDE), "large-text-wide"),
        (audit.check_text_spacing, add(WIDE), "spacing-wide"),
        (audit.check_zoom, add(LINE.format(90, ";overflow:hidden")), "zoom-cut"),
        (
            audit.check_zoom,
            add('<div style="width:900px">A box wider than the screen</div>'),
            "zoom-wide",
        ),
        (
            audit.check_zoom,
            add('<p style="margin-bottom:-2em">First line</p><p>Second line</p>'),
            "zoom-overlap",
        ),
        (
            audit.check_text_spacing,
            add(LINE.format(90, ";overflow:hidden")),
            "unchanged-cut",
        ),
    ],
)  # fmt: skip
def test_the_text_checks_find(run, check, plant, expected):
    viewport = audit.ZOOMED if check is audit.check_zoom else audit.DESKTOP
    found, _, details = run(check, plant, viewport=viewport)
    assert expected in found, details


def test_text_in_a_box_that_scrolls_is_not_lost(run):
    html = LINE.format(90, ";overflow-x:auto")
    assert run(audit.check_text_spacing, add(html))[0] == set()


def test_the_summary_counts_a_defect_once_per_page_and_keeps_formulas_apart():
    review = "axe-review:color-contrast"
    found = [
        {"run": run, "check": check, "element": element, "detail": "why"}
        for run in ("axe/1280", "axe/320")
        for check, element in [
            ("mouse-only", "p"),
            (review, "b"),
        ]
    ]
    found.append({**found[1], "element": "mi", "formula": True})
    raw = {"commit": "c", "versions": {}, "runs": []}
    raw["pages"] = [
        {"page": name, "found": found, "facts": {}} for name in ("a.html", "b.html")
    ]
    summary = audit.summarise(raw)
    assert summary["pages"]["a.html"]["found"] == {review: 1, "mouse-only": 1}
    assert summary["checks"]["mouse-only"]["pages"] == 2
    [entry] = summary["axe_needs_review"]
    assert (entry["in_formulas"], entry["elsewhere"]) == (2, 2)


# Without the fonts, whose files the small page does not have.
STYLESHEET = re.sub(
    r"@font-face \{.*?\}",
    "",
    (SITE_SOURCE / "assets" / "site.css").read_text(encoding="utf-8"),
    flags=re.DOTALL,
)
RING_INSIDE = "outline-offset: calc(-1 * var(--pbc-focus-width));"
WORDS_BREAK = "main p {\n  overflow-wrap: break-word;"


def styled(stylesheet: str) -> tuple[str, str]:
    """The site's own style sheet in the page, and what the theme adds to it."""
    theme = ".cell-output-display { overflow: auto }"
    return "</style></head>", f"{theme}{stylesheet}</style></head>"


@pytest.mark.parametrize(
    "box",
    [
        '<div class="table-scroll" tabindex="0">{}</div>',
        '<div class="sourceCode" tabindex="0">{}</div>',
        '<div class="excerpt-selection" tabindex="0">{}</div>',
        '<pre tabindex="0">{}</pre>',
    ],
    ids=["table", "code", "selection", "pre"],
)
@pytest.mark.parametrize("viewport", [audit.DESKTOP, audit.PHONE], ids=["1280", "320"])
def test_a_box_taller_than_the_screen_shows_its_focus(run, box, viewport):
    tall = box.format('<div style="height:1500px">Words</div>')
    plant = add(f'<div class="cell-output-display">{tall}</div>')
    found, _, details = run(
        audit.check_keyboard, styled(STYLESHEET), plant, viewport=viewport
    )
    assert not found & {"focus-no-change", "focus-ring"}, details
    # Without the correction the same page fails, so the test can see it.
    assert STYLESHEET.count(RING_INSIDE) == 1
    before = STYLESHEET.replace(RING_INSIDE, "")
    found = run(audit.check_keyboard, styled(before), plant, viewport=viewport)[0]
    assert "focus-no-change" in found


def test_a_long_name_in_a_sentence_does_not_widen_the_page(run):
    plant = add("<p>Call energy_change_unit_direction_of_the_force here.</p>")
    found, _, details = run(
        audit.check_text_spacing, styled(STYLESHEET), plant, viewport=audit.PHONE
    )
    assert not found, details
    assert STYLESHEET.count(WORDS_BREAK) == 1
    before = STYLESHEET.replace(WORDS_BREAK, "main p {")
    found = run(audit.check_text_spacing, styled(before), plant, viewport=audit.PHONE)[
        0
    ]
    assert "spacing-wide" in found
