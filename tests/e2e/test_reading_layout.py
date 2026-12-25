"""The reading layout: the header on a phone, the end of a lesson, the marks of
a box that scrolls, and whole Source links, on the built site (Issues #720,
#719, and #730; site/reading.py)."""

import itertools
import runpy

import pytest
from playwright.sync_api import Browser, Locator, Page
from support import site_checks
from support.paths import SITE_SOURCE
from support.site_server import SiteServer

from pbc.authoring.path import LearningPath

WIDTHS = {"phone": 375, "desktop": 1280}
LESSON = LearningPath.read(SITE_SOURCE).lessons[0].page.removesuffix(".qmd") + ".html"
CAPSTONE = "lessons/electromagnetism/07-adaptive-phased-array-beam-steering/index.html"

# Every box of the content that scrolls sideways, with all disclosures open:
# whether it shows a shade that stays with the box under a cover that moves
# with the content, and whether the cover has the colour of the ground behind
# the box's content. Returns what is wrong.
_CUES = """
() => {
  const problems = [];
  document.querySelectorAll("main details").forEach((d) => { d.open = true; });
  const clear = "rgba(0, 0, 0, 0)";
  for (const box of document.querySelectorAll("main *")) {
    const style = getComputedStyle(box);
    if (!/auto|scroll/.test(style.overflowX)) continue;
    if (box.scrollWidth <= box.clientWidth + 1 || !box.checkVisibility()) continue;
    const text = box.textContent.trim().slice(0, 30);
    const name = `${box.localName}.${box.className} "${text}"`;
    const covers = [...style.backgroundImage.matchAll(
      /linear-gradient\\(to (?:left|right), (rgba?\\([^)]*\\))/g)].map((m) => m[1]);
    const fixed = style.backgroundAttachment.split(", ");
    if (!fixed.includes("local") || !fixed.includes("scroll") || !covers.length) {
      problems.push("no scroll cue: " + name);
      continue;
    }
    let ground = box;
    while (ground && getComputedStyle(ground).backgroundColor === clear) {
      ground = ground.parentElement;
    }
    const colour = ground ? getComputedStyle(ground).backgroundColor : "none";
    if (covers[0] !== colour) {
      problems.push(`cover ${covers[0]} on ground ${colour}: ${name}`);
    }
  }
  return problems;
}
"""

# Every inline equation with punctuation directly after it, also across the
# edges of inline elements: those whose punctuation does not stand to the right
# of the equation, on its line.
_SPLIT = """
() => {
  const split = [];
  let count = 0;
  for (const math of document.querySelectorAll("main math[display=inline]")) {
    let next = math;
    const inline = (node) => node.nodeType === 3
      || (node.nodeType === 1 && getComputedStyle(node).display === "inline");
    while (next && (next === math || next.nodeType !== 3)) {
      if (next !== math && next.firstChild) {
        next = next.firstChild;
      } else {
        while (next && !next.nextSibling) {
          next = inline(next.parentElement) ? next.parentElement : null;
        }
        next = next && next.nextSibling;
      }
      if (next && !inline(next)) next = null;
    }
    if (!next || !/^\\p{P}/u.test(next.data)) continue;
    const range = document.createRange();
    range.setStart(next, 0);
    range.setEnd(next, 1);
    const mark = range.getBoundingClientRect();
    if (!mark.width) continue;
    count += 1;
    if (mark.left < math.getBoundingClientRect().right - 3) {
      split.push(math.textContent.slice(0, 30) + next.data.slice(0, 10));
    }
  }
  return [count, split];
}
"""

# Every Source link: those of whose line of text a box around the link cuts
# off a part, above or below. Returns the number of links and what is wrong.
_CLIPPED = """
() => {
  const clipped = [];
  const links = document.querySelectorAll("main a.source-link");
  for (const link of links) {
    if (!link.checkVisibility()) continue;
    const text = link.getClientRects()[0];
    for (let box = link.parentElement; box.localName !== "main";
         box = box.parentElement) {
      if (getComputedStyle(box).overflowY === "visible") continue;
      const edge = box.getBoundingClientRect();
      const scrolls = box.scrollHeight > box.clientHeight;
      if (text.top < edge.top - 0.5
          || (text.bottom > edge.bottom + 0.5 && !scrolls)) {
        clipped.push(link.textContent.slice(0, 60));
        break;
      }
    }
  }
  return [links.length, clipped];
}
"""


@pytest.mark.parametrize("width", WIDTHS.values(), ids=WIDTHS)
def test_scroll_boxes_show_a_cue_equations_keep_punctuation_and_links_are_whole(
    browser: Browser, server: SiteServer, site_dir, width: int
):
    context = browser.new_context(viewport={"width": width, "height": 800})
    page = context.new_page()
    problems: list[str] = []
    equations = links = 0
    for built in site_checks.checked_pages(site_dir):
        name = built.relative_to(site_dir).as_posix()
        page.goto(server.url + name, wait_until="load")
        if page.locator("main").count() == 0:
            continue
        page.evaluate("document.fonts.ready.then(() => null)")
        problems += [f"{name}: {found}" for found in page.evaluate(_CUES)]
        count, split = page.evaluate(_SPLIT)
        equations += count
        problems += [f"{name}: split: {found}" for found in split]
        count, clipped = page.evaluate(_CLIPPED)
        links += count
        problems += [f"{name}: cut off: {found}" for found in clipped]
    context.close()
    assert not problems, "\n".join(problems)
    assert equations, "no page has an inline equation with punctuation after it"
    assert links, "no page has a Source link"


@pytest.mark.parametrize(
    "sentence",
    [
        "One two three MATH, four five six",
        "One two three MATH<em>, four five six</em> seven",
        "One <em>two three four five MATH</em>, six seven",
        "One <em>two three MATH</em><strong>, four five</strong> six",
        "One two MATH<em>, three four MATH</em>, five six",
    ],
    ids=["text", "starts an element", "ends an element", "between two", "shared"],
)
def test_an_equation_keeps_its_punctuation_across_inline_elements_at_any_width(
    browser: Browser, server: SiteServer, sentence: str
):
    """In a box of every width, the browser breaks a sentence as written
    between the equation and its punctuation, and never after the rewrite,
    while the words beside them still wrap (Issue #730)."""
    written = sentence.replace(
        "MATH", '<math display="inline"><mi>x</mi><mo>=</mo><mn>10</mn></math>'
    )
    rewrite = runpy.run_path(str(SITE_SOURCE / "reading.py"))["with_math_tails"]
    page = browser.new_page()
    page.goto(server.url + LESSON, wait_until="load")

    def splits(html: str) -> tuple[int, int]:
        """The number of widths with a split, and the most lines of text."""
        page.evaluate(
            """html => {
              document.querySelector("main").innerHTML = `<p id="box">${html}</p>`;
            }""",
            html,
        )
        found = lines = 0
        for width in range(80, 420, 3):
            lines = max(
                lines,
                page.evaluate(
                    """width => {
                      const box = document.querySelector("#box");
                      box.style.width = `${width}px`;
                      return Math.round(box.getBoundingClientRect().height
                        / parseFloat(getComputedStyle(box).lineHeight));
                    }""",
                    width,
                ),
            )
            count, split = page.evaluate(_SPLIT)
            assert count == sentence.count("MATH")
            found += bool(split)
        return found, lines

    before, lines_before = splits(written)
    after, lines_after = splits(rewrite(written))
    page.close()
    assert before, "the browser breaks no line here; the test shows nothing"
    assert after == 0
    assert lines_after >= lines_before


@pytest.mark.parametrize("scripts", [True, False], ids=["scripts", "no scripts"])
def test_on_a_phone_the_contents_are_one_closed_line_after_the_title(
    browser: Browser, server: SiteServer, scripts: bool
):
    context = browser.new_context(
        viewport=site_checks.PHONE, java_script_enabled=scripts
    )
    page = context.new_page()
    for name in (LESSON, "courses/lean/index.html", "evidence.html"):
        page.goto(server.url + name, wait_until="load")
        contents = page.locator(".contents-phone")
        assert not page.locator("#TOC").is_visible()
        assert contents.locator("summary").is_visible()
        first = contents.locator("a").first
        assert not first.is_visible()
        title = page.locator("main h1").bounding_box()
        assert contents.bounding_box()["y"] >= title["y"] + title["height"]
        # The keyboard opens it and goes on to its first entry.
        contents.locator("summary").focus()
        page.keyboard.press("Enter")
        assert first.is_visible()
        page.keyboard.press("Tab")
        page.keyboard.press("Enter")
        target = first.evaluate("a => a.hash")
        assert page.url.endswith(target)
        assert page.locator(target).count() == 1
    context.close()


# The focus ring of an element with the focus: the boxes around the element that
# cut off a part of it, and "no ring" when it has none.
_RING_CUT = """
(element) => {
  const style = getComputedStyle(element);
  if (style.outlineStyle === "none") return ["no ring"];
  const reach = parseFloat(style.outlineOffset) + parseFloat(style.outlineWidth);
  const ring = element.getBoundingClientRect();
  const cut = [];
  for (let box = element.parentElement; box.localName !== "body";
       box = box.parentElement) {
    const { overflowX, overflowY } = getComputedStyle(box);
    if (overflowX === "visible" && overflowY === "visible") continue;
    const edge = box.getBoundingClientRect();
    if (ring.left - reach < edge.left - 0.5 || ring.top - reach < edge.top - 0.5
        || ring.right + reach > edge.right + 0.5
        || ring.bottom + reach > edge.bottom + 0.5) {
      cut.push(`${box.localName}.${box.className}`);
    }
  }
  return cut;
}
"""


@pytest.mark.parametrize("width", [320, 375])
@pytest.mark.parametrize("name", [LESSON, CAPSTONE], ids=["lesson", "capstone"])
def test_the_cell_around_the_contents_of_a_lesson_changes_nothing(
    browser: Browser, server: SiteServer, name: str, width: int
):
    """The contents stand beside the lesson header, not in it, in the cell that
    must be the first block of the page (test_learning_path.py); on a capstone
    after the kind line, which continues the title. They look and work as they
    would directly in the page: same places, whole focus rings, and the
    keyboard goes on to the header."""
    context = browser.new_context(viewport={"width": width, "height": 800})
    page = context.new_page()
    page.goto(server.url + name, wait_until="networkidle")
    contents = page.locator(".contents-phone")
    assert contents.evaluate(
        """n => [n.closest(".lesson-header") === null,
          n.parentElement.matches("main > .cell > .cell-output-display"),
          n.nextElementSibling.classList.contains("lesson-header"),
          n.previousElementSibling?.className ?? null]"""
    ) == [True, True, True, "capstone-kind" if name == CAPSTONE else None]
    above = ".capstone-kind" if name == CAPSTONE else "#title-block-header"
    boxes = [
        page.locator(selector).bounding_box()
        for selector in (above, ".contents-phone", ".lesson-header")
    ]
    for upper, lower in itertools.pairwise(boxes):
        assert upper["y"] + upper["height"] < lower["y"]

    # By keyboard: the control, then the first link of the header; opened, the
    # first entry of the list. Every ring is whole.
    summary = contents.locator("summary")
    page.locator(".skip-link").focus()
    while not summary.evaluate("s => s === document.activeElement"):
        assert page.evaluate("document.activeElement !== document.body")
        page.keyboard.press("Tab")
    assert summary.evaluate(_RING_CUT) == []
    page.keyboard.press("Tab")
    first = page.locator(".lesson-header a").first
    assert first.evaluate("a => a === document.activeElement")
    page.keyboard.press("Shift+Tab")
    page.keyboard.press("Enter")
    page.keyboard.press("Tab")
    entry = contents.locator("a").first
    assert entry.evaluate("a => a === document.activeElement")
    assert entry.evaluate(_RING_CUT) == []
    if name == CAPSTONE:
        context.close()
        return

    # Outside the cell, directly in the page, the control looks the same.
    page.keyboard.press("Shift+Tab")
    page.keyboard.press("Enter")
    area = page.locator(".lesson-header").bounding_box()
    assert area is not None
    clip = {"x": 0, "y": 0, "width": width, "height": area["y"] + area["height"]}
    in_the_cell = page.screenshot(clip=clip, full_page=True)
    contents.evaluate("""n => {
      const summary = document.activeElement;
      n.closest(".cell").before(n);
      summary.focus({ focusVisible: true });
    }""")
    assert page.screenshot(clip=clip, full_page=True) == in_the_cell
    context.close()


def test_from_the_tablet_width_the_contents_stand_in_the_margin_alone(
    browser: Browser, server: SiteServer
):
    context = browser.new_context(viewport={"width": 768, "height": 1024})
    page = context.new_page()
    page.goto(server.url + LESSON, wait_until="load")
    assert page.locator("#TOC").is_visible()
    assert not page.locator(".contents-phone").is_visible()
    context.close()


def _tab_reaches(page: Page, target: Locator) -> bool:
    """Whether the Tab key, from the element with the focus, reaches ``target``
    before it is past the lesson header."""
    while True:
        page.keyboard.press("Tab")
        if target.evaluate("t => t === document.activeElement"):
            return True
        if page.evaluate(
            """() => document.activeElement === document.body
              || !!(document.querySelector(".lesson-header")
                .compareDocumentPosition(document.activeElement)
                & Node.DOCUMENT_POSITION_FOLLOWING
                && !document.activeElement.closest(".lesson-header"))"""
        ):
            return False


@pytest.mark.parametrize("width", WIDTHS.values(), ids=WIDTHS)
def test_the_outcomes_are_one_closed_line_that_the_keyboard_opens(
    browser: Browser, server: SiteServer, width: int
):
    """At every width (Issue #786)."""
    context = browser.new_context(viewport={"width": width, "height": 800})
    page = context.new_page()
    page.goto(server.url + LESSON, wait_until="load")
    outcomes = page.locator(".lesson-outcomes")
    entry = outcomes.locator("li").first
    control = outcomes.locator("summary")
    assert not entry.is_visible()
    # The control's label is text of the page, and its name contains it.
    label = control.inner_text()
    assert label == f"{outcomes.locator('li').count()} outcomes"
    assert control.bounding_box()["height"] > 10
    assert control.get_attribute("aria-label") == f"What you'll learn: {label}"
    page.locator(".skip-link").focus()
    assert _tab_reaches(page, control)
    assert control.evaluate(_RING_CUT) == []
    page.keyboard.press("Enter")
    assert entry.is_visible()
    # What the reader opened stays open when the window changes its width.
    page.set_viewport_size({"width": 1655 - width, "height": 800})
    assert entry.is_visible()
    page.locator(".lesson-outcomes summary").press("Enter")
    assert not entry.is_visible()
    context.close()


def test_the_outcomes_are_open_without_scripts(browser: Browser, server: SiteServer):
    for width in WIDTHS.values():
        context = browser.new_context(
            viewport={"width": width, "height": 800}, java_script_enabled=False
        )
        page = context.new_page()
        page.goto(server.url + LESSON, wait_until="load")
        outcomes = page.locator(".lesson-outcomes")
        assert outcomes.locator("summary").is_visible()
        assert all(entry.is_visible() for entry in outcomes.locator("li").all())
        context.close()


@pytest.mark.parametrize("opened", [False, True], ids=["closed", "opened"])
def test_a_print_has_the_outcomes_and_leaves_them_as_the_reader_had_them(
    browser: Browser, server: SiteServer, opened: bool
):
    """A real print, to PDF: the list is open and laid out while the browser
    prints, and afterwards as before (Issue #786)."""
    context = browser.new_context(viewport=site_checks.DESKTOP)
    page = context.new_page()
    page.goto(server.url + LESSON, wait_until="load")
    outcomes = page.locator(".lesson-outcomes")
    if opened:
        outcomes.locator("summary").click()
    # Registered after the page's own listener, so it sees what is printed.
    page.evaluate("""() => {
      window.printed = [];
      window.addEventListener("beforeprint", () => {
        window.printed = [...document.querySelectorAll(".lesson-outcomes li")]
          .map((entry) => entry.checkVisibility()
            && entry.getBoundingClientRect().height > 0);
      });
    }""")
    page.pdf()
    assert page.evaluate("window.printed") == [True] * outcomes.locator("li").count()
    assert outcomes.locator("li").first.is_visible() is opened
    context.close()


def test_an_introduction_without_an_illustration_uses_the_width_for_its_text(
    browser: Browser, server: SiteServer
):
    context = browser.new_context(viewport=site_checks.DESKTOP)
    page = context.new_page()
    page.goto(server.url + "courses/lean/index.html", wait_until="load")
    head = page.locator(".intro-head")
    assert head.locator(".intro-figure").count() == 0
    text = head.locator(":scope > div").bounding_box()
    assert text["width"] == pytest.approx(head.bounding_box()["width"], abs=1)
    context.close()


@pytest.mark.parametrize("width", WIDTHS.values(), ids=WIDTHS)
def test_the_progress_of_the_reader_stands_right_before_previous_and_next(
    browser: Browser, server: SiteServer, width: int
):
    """The completion button and "What to do next" end the lesson (Issue #720):
    the text follows the header, and the keyboard goes from the button through
    the suggestions to Previous and Next."""
    context = browser.new_context(viewport={"width": width, "height": 800})
    page = context.new_page()
    page.goto(server.url + LESSON, wait_until="networkidle")
    button = page.locator("#learner-panel button")
    button.wait_for()
    assert page.evaluate(
        """() => [...document.querySelector("main").children].slice(-3)
          .map((e) => e.id || e.className)"""
    ) == ["learner-panel", "recommendations", "lesson-pager"]
    assert not page.locator("#recommendations").is_visible()

    button.focus()
    page.keyboard.press("Enter")
    assert page.locator("#recommendations h2").is_visible()
    order = []
    for _ in range(40):
        page.keyboard.press("Tab")
        place = page.evaluate(
            """() => document.activeElement.closest(
              "#learner-panel, #recommendations, .lesson-pager")
              ?.getAttribute("class") ?? null"""
        )
        if place not in order:
            order.append(place)
        if place == "lesson-pager":
            break
    assert order == ["learner-panel", "recommendations-panel", "lesson-pager"]

    # The state is stored, and a new load of the page restores it here.
    page.reload(wait_until="networkidle")
    assert button.inner_text() == "Mark lesson as not completed"
    assert "have completed" in page.locator("#learner-panel").inner_text()
    assert page.locator("#recommendations h2").is_visible()
    button.click()
    page.reload(wait_until="networkidle")
    assert button.inner_text() == "Mark lesson as completed"
    context.close()


def test_every_lesson_has_the_place_of_the_progress_once_and_at_its_end(site_dir):
    for lesson in LearningPath.read(SITE_SOURCE).lessons:
        built = site_dir / lesson.page.replace(".qmd", ".html")
        text = built.read_text(encoding="utf-8")
        for place in ("learner-panel", "recommendations"):
            assert text.count(f'id="{place}"') == 1, lesson.id
        assert (
            text.index('id="reproduce-this"')
            < text.index('id="learner-panel"')
            < text.index('id="recommendations"')
            < text.index('<nav class="lesson-pager"')
        ), lesson.id
