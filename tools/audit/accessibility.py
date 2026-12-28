"""The scripted accessibility audit of a built site (F180, Issue #816).

    uv run python tools/audit/accessibility.py <site-dir> --commit <sha> \\
        --out RAW.json [--summary FILE] [--only PATTERN ...] [--workers N]

Run by hand, on the site CI built for ``<sha>``. It is no gate: it lists
candidates, and a person decides which of them is a failure of WCAG 2.1. It
looks where ``tests/support/site_checks.py`` does not. On every page, in
Chromium, at 1280 and at 320 px:

``keyboard``   Tab from the top to the end and back, with every disclosure
               closed and with every one open: each control is reached, is on
               the screen and not covered, shows its focus, and lets go of it;
               nothing answers to the mouse alone.
``structure``  Headings, landmarks, tables, and figures, every disclosure open.
``axe``        The rules of WCAG 2.1 A and AA as the page loads and with every
               disclosure open, then the open menu; the results that axe cannot
               decide ("incomplete") as well as the violations.
``contrast``   The contrast of the text where a gradient keeps axe from
               judging it: every code block and every table.
``text``       The text spacing of 1.4.12, a page zoomed to 200 %, and text
               alone at 200 % (1.4.4): what is cut off, runs into other text,
               or makes the page scroll sideways, and did not do so before.
``equations``  Every formula has MathML and its TeX; the longest ones.

The site is served as the tests serve it, and no request leaves the machine.
``tests/integration/test_accessibility_audit.py`` plants a defect for each
check and shows that it is found.
"""

import argparse
import fnmatch
import io
import json
import sys
import time
from collections import Counter
from collections.abc import Callable, Iterator
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import contextmanager
from importlib.metadata import version
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import Browser, Page, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))

from support.site_checks import (  # noqa: E402
    DESKTOP,
    PHONE,
    WCAG_TAGS,
    Axe,
    _context,
    _focus_ring_problem,
    _load_fonts,
    _load_lazy_images,
    html_pages,
)
from support.site_server import SiteServer, configured_base_path  # noqa: E402

WORKERS = 4
LONGEST = 3  # formulas listed per page
EXAMPLES = 5  # elements kept per rule and page
ZOOMED = {"width": 640, "height": 400}  # 1280 px at 200 %
MENU = ".navbar details.pbc-menu"

# --- In the page ----------------------------------------------------------------

# Shared by the scripts below: a short address of an element, and visibility.
_HELPERS = """
() => {
  const audit = (window.__audit = { mouse: new Set() });
  audit.name = (element) => {
    if (!element || !element.localName) return "document";
    const parts = [];
    let node = element;
    for (; node && node !== document.body; node = node.parentElement) {
      if (node.id) { parts.unshift(`#${node.id}`); break; }
      const kind = [...node.classList].slice(0, 2).map((c) => `.${c}`).join("");
      const same = node.parentElement
        ? [...node.parentElement.children].filter((n) => n.localName === node.localName)
        : [node];
      const place = same.length > 1 ? `:nth-of-type(${same.indexOf(node) + 1})` : "";
      parts.unshift(node.localName + kind + place);
      if (parts.length === 5) break;
    }
    return parts.join(" > ");
  };
  audit.words = (element) =>
    (element.getAttribute?.("aria-label") || element.textContent || "")
      .trim().replace(/\\s+/g, " ").slice(0, 60);
  audit.visible = (element) => {
    const box = element.getBoundingClientRect();
    return element.checkVisibility({ visibilityProperty: true }) &&
      box.width > 0 && box.height > 0;
  };
  const KINDS = ["click", "mousedown", "mouseup", "pointerdown", "dblclick"];
  const add = EventTarget.prototype.addEventListener;
  EventTarget.prototype.addEventListener = function (type, ...rest) {
    if (KINDS.includes(type) && this instanceof Element) audit.mouse.add(this);
    return add.call(this, type, ...rest);
  };
}
"""

_CONTROLS = """
() => {
  const audit = window.__audit;
  const candidates = document.querySelectorAll(
    "a[href], area[href], button, input, select, textarea, summary, iframe," +
    " audio[controls], video[controls], [tabindex], [contenteditable='true']");
  const groups = new Set();
  audit.controls = [...candidates].filter((element) => {
    if (element.tabIndex < 0 || element.matches(":disabled")) return false;
    if (element.closest("[inert]") || !audit.visible(element)) return false;
    if (element.localName === "summary" &&
        element.parentElement.querySelector(":scope > summary") !== element)
      return false;
    if (element.type === "radio" && element.name) {
      // One Tab stop for a group of radio buttons; the arrow keys do the rest.
      const key = `${element.form?.id}/${element.name}`;
      const chosen = [...document.getElementsByName(element.name)]
        .some((radio) => radio.checked);
      if (chosen ? !element.checked : groups.has(key)) return false;
      groups.add(key);
    }
    return true;
  });
  return audit.controls.length;
}
"""

# The focused element: which control it is, and whether a reader can see it.
_FOCUS = """
() => {
  const audit = window.__audit;
  const element = document.activeElement;
  if (!element || element === document.body || element === document.documentElement)
    return null;
  const style = getComputedStyle(element);
  const colourOf = (candidate) => {
    for (let node = candidate; node; node = node.parentElement) {
      const colour = getComputedStyle(node).backgroundColor;
      if (!/, 0\\)$|transparent/.test(colour)) return colour;
    }
    return "rgb(255, 255, 255)";
  };
  let shown = false, onScreen = false;
  for (const box of element.getClientRects()) {
    const left = Math.max(box.left, 0), right = Math.min(box.right, innerWidth);
    const top = Math.max(box.top, 0), bottom = Math.min(box.bottom, innerHeight);
    if (right - left < 1 || bottom - top < 1) continue;
    onScreen = true;
    for (const x of [0.02, 0.25, 0.5, 0.75, 0.98])
      for (const y of [0.05, 0.5, 0.95]) {
        const hit = document.elementFromPoint(
          left + x * (right - left), top + y * (bottom - top));
        if (hit && element.contains(hit)) shown = true;
      }
  }
  let index = audit.controls.indexOf(element);
  if (index < 0) index = audit.controls.push(element) - 1;
  return {
    index, onScreen, shown,
    tall: element.getBoundingClientRect().height > innerHeight - 20,
    visible: audit.visible(element),
    name: audit.name(element), words: audit.words(element),
    kind: [element.localName, ...element.classList].join(".") + "/" +
      (element.parentElement?.className || element.parentElement?.localName),
    outlineStyle: style.outlineStyle, outlineWidth: parseFloat(style.outlineWidth),
    outlineColour: style.outlineColor, background: colourOf(element.parentElement),
  };
}
"""

_NOT_REACHED = """
(reached) => window.__audit.controls
  .filter((element, index) => !reached.includes(index) && element.isConnected &&
    window.__audit.visible(element) && element.tabIndex >= 0)
  .map((element) =>
    `${window.__audit.name(element)} "${window.__audit.words(element)}"`)
"""

# Elements that listen for the mouse and offer the keyboard nothing: not
# focusable, with no control inside or around them.
_MOUSE_ONLY = """
() => {
  const audit = window.__audit;
  const control = "a[href], button, input, select, textarea, summary, label," +
    " [tabindex]:not([tabindex='-1'])";
  const listening = [...audit.mouse, ...document.querySelectorAll("[onclick]")];
  return [...new Set(listening)]
    .filter((element) => element.isConnected && audit.visible(element) &&
      element !== document.body && element !== document.documentElement &&
      !element.closest(control) && !element.querySelector(control))
    .map(audit.name);
}
"""

# Opens every disclosure but the menu, which would lie over the page, and
# names those that did not stay open.
_OPEN_ALL = """
async (menu) => {
  const all = [...document.querySelectorAll("details")]
    .filter((details) => !details.matches(menu));
  for (const details of all) details.open = true;
  const settled = () => new Promise(
    (done) => requestAnimationFrame(() => setTimeout(done, 50)));
  await settled();
  // The atlas shows one course at a time, by the name its courses share and by
  // a script. Each has been opened once by now; without the name, and with the
  // script no longer told, all of them stay open.
  addEventListener("toggle", (event) => event.stopImmediatePropagation(), true);
  for (const details of all) details.removeAttribute("name");
  for (const details of all) details.open = true;
  await settled();
  return all.filter((details) => !details.open).map(window.__audit.name);
}
"""

_STRUCTURE = """
() => {
  const audit = window.__audit;
  const found = [];
  const report = (check, element, detail) => found.push(
    { check, element: element ? audit.name(element) : "", detail });
  const shown = (selector) => [...document.querySelectorAll(selector)]
    .filter((element) => element.checkVisibility({ visibilityProperty: true }) &&
      !element.closest("[aria-hidden='true']"));
  const nameOf = (element) => {
    const by = (element.getAttribute("aria-labelledby") || "").split(/\\s+/)
      .filter(Boolean).map((id) => document.getElementById(id)?.textContent || "");
    return (by.join(" ") || element.getAttribute("aria-label") || "").trim();
  };

  const headings = shown("h1, h2, h3, h4, h5, h6, [role='heading']").map((element) => ({
    element, words: audit.words(element),
    level: Number(element.getAttribute("aria-level") || element.localName[1]) }));
  const first = headings.filter(({ level }) => level === 1);
  if (first.length !== 1)
    report("heading-one", null, `${first.length} headings of level 1`);
  headings.forEach(({ element, level, words }, place) => {
    if (!words) report("heading-empty", element, `level ${level}`);
    const before = headings[place - 1];
    if (before && level > before.level + 1)
      report("heading-skip", element,
        `level ${level} "${words}" after ${before.level} "${before.words}"`);
  });

  const sectioning = "article, aside, main, nav, section";
  const kinds = {
    main: "main, [role='main']", navigation: "nav, [role='navigation']",
    complementary: "aside, [role='complementary']", search: "[role='search'], search",
    region: "section[aria-label], section[aria-labelledby], [role='region']",
    banner: "header, [role='banner']", contentinfo: "footer, [role='contentinfo']" };
  const landmarks = {};
  for (const [role, selector] of Object.entries(kinds)) {
    // Another role on the element replaces the one of its name.
    const own = shown(selector).filter((element) =>
      [null, role, "doc-toc"].includes(element.getAttribute("role")) &&
      (!["header", "footer"].includes(element.localName) ||
        !element.parentElement.closest(sectioning)));
    landmarks[role] = own.length;
    if (["main", "banner", "contentinfo"].includes(role)) {
      if (own.length !== 1 && (role === "main" || own.length > 1))
        report("landmark-count", own[1] || null, `${own.length} of ${role}`);
      continue;
    }
    const names = own.map(nameOf);
    own.forEach((element, place) => {
      if (own.length > 1 && !names[place])
        report("landmark-name", element, `${role}, without a name`);
      else if (names.indexOf(names[place]) !== place)
        report("landmark-name", element, `a second ${role} "${names[place]}"`);
    });
  }

  const tables = shown("table").filter((table) =>
    !["presentation", "none"].includes(table.getAttribute("role")));
  for (const table of tables) {
    const rows = [...table.rows];
    const headers = [...table.querySelectorAll("th")];
    if (!headers.length) { report("table-headers", table, "no header cell"); }
    else {
      const columns = Math.max(...rows.map((row) => row.cells.length));
      const top = rows[0] ? [...rows[0].cells] : [];
      const topHeads = top.filter((cell) => cell.localName === "th").length;
      const leftHeads = rows.every((row) => row.cells[0]?.localName === "th");
      if (!leftHeads && topHeads < top.length)
        report("table-headers", table,
          `${topHeads} of ${columns} columns have a header cell`);
      for (const head of headers)
        if (!head.textContent.trim() && !head.querySelector("img[alt], math") &&
            !nameOf(head))
          report("table-empty-header", head, `in "${audit.words(table)}"`);
    }
    if (!table.caption?.textContent.trim() && !nameOf(table))
      report("table-caption", table, audit.words(table));
  }

  const figures = shown("figure");
  for (const figure of figures) {
    const caption = figure.querySelector("figcaption");
    if (!caption?.textContent.trim() && !nameOf(figure))
      report("figure-caption", figure, audit.words(figure));
  }
  for (const element of document.querySelectorAll("[tabindex]"))
    if (element.tabIndex > 0)
      report("tab-order", element, `tabindex ${element.tabIndex}`);
  return { found, title: document.title, landmarks, headings: headings.length,
    tables: tables.length, figures: figures.length };
}
"""

_EQUATIONS = """
(longest) => {
  const audit = window.__audit;
  const found = [];
  const formulas = [...document.querySelectorAll("math")];
  const report = (check, element, detail) => found.push(
    { check, element: audit.name(element), detail: detail || "" });
  const rows = formulas.map((math) => {
    const tex = math.querySelector("annotation[encoding='application/x-tex']")
      ?.textContent.trim();
    if (!tex) report("equation-tex", math, audit.words(math));
    const content = math.querySelector("semantics")?.firstElementChild ||
      math.firstElementChild;
    if (!content?.textContent.trim() || content.localName === "annotation")
      report("equation-empty", math, tex);
    if (math.querySelector("merror"))
      report("equation-error", math, tex);
    if (math.closest("[aria-hidden='true']"))
      report("equation-hidden", math, tex);
    // axe cannot judge the contrast of a formula's short parts. They take the
    // colour of the text around them, which it does judge, or are named here.
    const colour = getComputedStyle(math.parentElement).color;
    if ([math, ...math.querySelectorAll("*")]
      .some((part) => getComputedStyle(part).color !== colour))
      report("equation-colour", math, tex);
    return { characters: (tex || "").length, tex: tex || "" };
  });
  for (const span of document.querySelectorAll(".math"))
    if (!span.querySelector("math") && span.localName !== "math")
      report("equation-raw", span, audit.words(span));
  const text = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (text.nextNode()) {
    const parent = text.currentNode.parentElement;
    if (parent.closest("code, pre, script, style, noscript, annotation, .math"))
      continue;
    if (/\\$\\$|\\\\[(\\[]|\\\\(frac|sum|int|vec|hat)\\b/.test(text.currentNode.data))
      report("equation-raw", parent, text.currentNode.data.trim().slice(0, 60));
  }
  rows.sort((a, b) => b.characters - a.characters);
  return { found, formulas: formulas.length, longest: rows.slice(0, longest) };
}
"""

# What a reader loses: lines of text that a box with a hidden overflow cuts
# or that lie past the edge of the page, lines that run into another text, and
# a page wider than the screen. Formulas and pictures are left out: their
# parts overlap by design.
_LOST_TEXT = """
() => {
  const audit = window.__audit;
  const screen = document.documentElement.clientWidth;
  const lines = [];
  const cut = new Map();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node = 0;
  while (walker.nextNode()) {
    const text = walker.currentNode;
    const parent = text.parentElement;
    if (!text.data.trim() || parent.closest("script, style, noscript, math, svg"))
      continue;
    if (!parent.checkVisibility({ visibilityProperty: true, opacityProperty: true }))
      continue;
    node += 1;
    const clips = [];
    let scrolls = false, hiddenText = false, layer = null;
    for (let box = parent; box && box !== document.documentElement;
         box = box.parentElement) {
      const style = getComputedStyle(box);
      const edges = box.getBoundingClientRect();
      if (/fixed|sticky|absolute/.test(style.position)) layer ||= box;
      if (style.clipPath !== "none" || style.clip !== "auto" ||
          edges.width <= 1 && edges.height <= 1 && style.overflowX !== "visible")
        hiddenText = true;  // text for a screen reader only
      scrolls = /auto|scroll/.test(style.overflowX + style.overflowY);
      if (scrolls) break;
      if (/hidden|clip/.test(style.overflowX)) clips.push([edges, "x"]);
      if (/hidden|clip/.test(style.overflowY)) clips.push([edges, "y"]);
      if (style.position === "fixed") break;
    }
    if (hiddenText) continue;
    const range = document.createRange();
    range.selectNodeContents(text);
    for (const line of range.getClientRects()) {
      if (line.width < 2 || line.height < 2) continue;
      // The middle of the line: the letters without the room above and below.
      const trim = line.height * 0.25;
      const top = line.top + trim, bottom = line.bottom - trim;
      let lost = scrolls ? 0 : Math.max(line.right - screen, -line.left);
      for (const [edges, axis] of clips)
        lost = axis === "x"
          ? Math.max(lost, line.right - edges.right, edges.left - line.left)
          : Math.max(lost, bottom - edges.bottom, edges.top - top);
      if (lost > 2) cut.set(audit.name(parent),
        `${Math.round(lost)} px of "${text.data.trim().slice(0, 40)}"`);
      // What scrolled out of its own box is not on the page.
      if (!scrolls)
        lines.push({ node, layer, parent, top, bottom,
          left: line.left, right: line.right });
    }
  }
  lines.sort((a, b) => a.top - b.top);
  const over = new Map();
  for (let i = 0; i < lines.length; i += 1)
    for (let j = i + 1; j < lines.length; j += 1) {
      const a = lines[i], b = lines[j];
      if (b.top >= a.bottom - 2) break;
      if (a.node === b.node || a.layer !== b.layer) continue;
      if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2)
        over.set(`${audit.name(a.parent)} and ${audit.name(b.parent)}`,
          `"${audit.words(a.parent)}" and "${audit.words(b.parent)}"`);
    }
  return { cut: Object.fromEntries(cut), over: Object.fromEntries(over),
    wide: Math.max(0, document.documentElement.scrollWidth - screen) };
}
"""

# The distances of WCAG 1.4.12, as an author's style sheet cannot refuse them.
_SPACING = """
*:not(math, math *, svg, svg *) { line-height: 1.5 !important;
  letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }
p { margin-bottom: 2em !important; }
"""

# Text alone at 200 %, as Firefox offers it: every size and line height twice.
_LARGE_TEXT = """
() => {
  const sizes = [...document.body.querySelectorAll("*")].map((element) => {
    const style = getComputedStyle(element);
    return [element, parseFloat(style.fontSize), parseFloat(style.lineHeight)];
  });
  for (const [element, size, height] of sizes) {
    if (!element.style) continue;
    element.style.setProperty("font-size", `${2 * size}px`, "important");
    if (height)
      element.style.setProperty("line-height", `${2 * height}px`, "important");
  }
}
"""

_STILL = (
    "*, *::before, *::after { transition: none !important; animation: none !important }"
)


# --- The checks -----------------------------------------------------------------


def finding(check: str, element: str, detail: str = "") -> dict:
    return {"check": check, "element": element, "detail": detail}


def _tab(
    page: Page, key: str, at_stop: Callable[[dict], None] = lambda stop: None
) -> tuple[list[dict], str | None]:
    """The stops of ``key`` from where the focus is until it leaves the page,
    and where it was caught, if it was. ``at_stop`` runs on each of them."""
    stops: list[dict] = []
    seen: set[int] = set()
    while True:
        page.keyboard.press(key)
        stop = page.evaluate(_FOCUS)
        if stop is None:
            return stops, None
        if stop["index"] in seen:
            # Back at the first stop: the focus has gone round the page.
            caught = stop["index"] != stops[0]["index"] or len(stops) == 1
            return stops, stop["name"] if caught else None
        seen.add(stop["index"])
        stops.append(stop)
        at_stop(stop)


def _changed_pixels(page: Page) -> int:
    """How many pixels around the focused control its focus changes."""
    box = page.evaluate(
        """() => {
          const box = document.activeElement.getBoundingClientRect();
          const left = Math.max(0, box.left - 6), top = Math.max(0, box.top - 6);
          return { x: left, y: top,
            width: Math.min(innerWidth, box.right + 6) - left,
            height: Math.min(innerHeight, box.bottom + 6) - top };
        }"""
    )
    if box["width"] < 1 or box["height"] < 1:
        return 0
    with_focus = page.screenshot(clip=box)
    page.evaluate(
        """() => {
          window.__audit.focused = document.activeElement;
          window.__audit.focused.blur();
        }"""
    )
    without = page.screenshot(clip=box)
    page.evaluate(
        """() => window.__audit.focused.focus(
            { focusVisible: true, preventScroll: true })"""
    )
    shots = [
        Image.open(io.BytesIO(shot)).convert("L") for shot in (with_focus, without)
    ]
    changed = ImageChops.difference(*shots).point(lambda step: 255 * (step > 40))
    return changed.histogram()[255]


def check_keyboard(page: Page) -> tuple[list[dict], dict]:
    """2.1.1, 2.1.2, 2.4.7: the whole page by Tab and by Shift+Tab."""
    page.add_style_tag(content=_STILL)
    found = []
    kinds: set[str] = set()

    # The style can promise a ring that a box around the control cuts off, so
    # one control of each kind is photographed with and without the focus, and
    # every one so tall that its top and bottom are off the screen.
    def photograph(stop: dict) -> None:
        if (stop["kind"] in kinds and not stop["tall"]) or not stop["shown"]:
            return
        kinds.add(stop["kind"])
        if (changed := _changed_pixels(page)) < 20:
            detail = f"{changed} pixels change: {stop['words']}"
            found.append(finding("focus-no-change", stop["name"], detail))

    page.evaluate(_CONTROLS)
    stops, caught = _tab(page, "Tab", photograph)
    if caught:
        found.append(finding("keyboard-trap", caught, "Tab does not get past it"))
    missed = page.evaluate(_NOT_REACHED, [stop["index"] for stop in stops])
    found += [finding("keyboard-not-reached", name) for name in missed]
    for stop in stops:
        name, words = stop["name"], stop["words"]
        if not stop["visible"] or not stop["onScreen"]:
            found.append(finding("focus-invisible", name, words))
        elif not stop["shown"]:
            found.append(finding("focus-covered", name, words))
        if problem := _focus_ring_problem(stop):
            found.append(finding("focus-ring", name, f"{problem}: {words}"))
    found += [
        finding("mouse-only", name, "listens for the mouse, takes no focus")
        for name in page.evaluate(_MOUSE_ONLY)
    ]
    # Backwards from the last stop, which is where the way up begins.
    back: list[dict] = []
    if stops and not caught:
        page.evaluate(
            "(index) => window.__audit.controls[index].focus()", stops[-1]["index"]
        )
        back, caught = _tab(page, "Shift+Tab")
        if caught:
            detail = "Shift+Tab does not get past it"
            found.append(finding("keyboard-trap", caught, detail))
    for stop in back:
        if stop["visible"] and stop["onScreen"] and not stop["shown"]:
            detail = f"backwards, {stop['words']}"
            found.append(finding("focus-covered", stop["name"], detail))
    return found, {"stops": len(stops), "kinds": len(kinds), "back": len(back)}


def check_structure(page: Page) -> tuple[list[dict], dict]:
    """1.3.1, 2.4.1, 2.4.6: headings, landmarks, tables, and figures."""
    result = page.evaluate(_STRUCTURE)
    return result.pop("found"), result


def check_equations(page: Page) -> tuple[list[dict], dict]:
    """1.1.1, 1.3.1: MathML and TeX for every formula."""
    result = page.evaluate(_EQUATIONS, LONGEST)
    return result.pop("found"), result


def check_axe(page: Page, within: str | None = None) -> tuple[list[dict], dict]:
    """The violations of axe, and the results it leaves to a person."""
    options = {
        "runOnly": {"type": "tag", "values": WCAG_TAGS},
        "resultTypes": ["violations", "incomplete"],
    }
    return _axe_findings(page, options, within)


def check_contrast(page: Page) -> tuple[list[dict], dict]:
    """1.4.3: axe's contrast rule with every background picture taken away.

    axe does not judge text on a gradient, and each table, code block, and
    wide equation has one: the shade that says that the box scrolls. Without
    it stands the colour of the box, on which the text is read everywhere but
    under the shade itself, 12 px wide at an edge with more behind it."""
    page.add_style_tag(content="* { background-image: none !important; }")
    options = {
        "runOnly": {"type": "rule", "values": ["color-contrast"]},
        "resultTypes": ["violations", "incomplete"],
    }
    found, facts = _axe_findings(page, options)
    for item in found:
        item["check"] = item["check"].replace("axe", "plain", 1)
    return found, facts


def _axe_findings(
    page: Page, options: dict, within: str | None = None
) -> tuple[list[dict], dict]:
    response = Axe().run(page, context=within, options=options).response
    found = []
    for outcome, prefix in (("violations", "axe"), ("incomplete", "axe-review")):
        for rule in response[outcome]:
            for node in rule["nodes"]:
                checks = node["any"] + node["all"] + node["none"]
                why = checks[0]["message"] if checks else rule["help"]
                target = " ".join(str(part) for part in node["target"])
                found.append(finding(f"{prefix}:{rule['id']}", target, why))
    # The parts of a formula, which axe calls too short to judge: their colour
    # is the concern of check_equations.
    formulas = page.evaluate(
        """(targets) => targets.map((target) => {
          try { return Boolean(document.querySelector(target)?.closest("math")); }
          catch { return false; }
        })""",
        [item["element"] for item in found],
    )
    for item, formula in zip(found, formulas, strict=True):
        if formula:
            item["formula"] = True
    return found, {"passed": len(response["passes"])}


def _new_losses(check: str, before: dict, after: dict) -> list[dict]:
    """What is lost after a change of the text and was not lost before it."""
    found = []
    if after["wide"] > before["wide"] + 1:
        found.append(finding(f"{check}-wide", "page", f"{after['wide']} px too wide"))
    for kind, name in (("cut", "cut"), ("over", "overlap")):
        found += [
            finding(f"{check}-{name}", element, detail)
            for element, detail in after[kind].items()
            if element not in before[kind]
        ]
    return found


def _settle(page: Page) -> None:
    page.evaluate(
        "() => new Promise((done) => requestAnimationFrame(() => setTimeout(done, 80)))"
    )


def check_text_spacing(page: Page) -> tuple[list[dict], dict]:
    """1.4.12: the distances of the criterion lose no text."""
    before = page.evaluate(_LOST_TEXT)
    page.add_style_tag(content=_SPACING)
    _settle(page)
    after = page.evaluate(_LOST_TEXT)
    already = {"cut": {}, "over": {}, "wide": 0}
    return (
        _new_losses("spacing", before, after)
        # What the page loses without any change is worth knowing too.
        + _new_losses("unchanged", already, before),
        {},
    )


def check_large_text(page: Page) -> tuple[list[dict], dict]:
    """Text alone at 200 %. Stricter than 1.4.4, which zoom satisfies."""
    before = page.evaluate(_LOST_TEXT)
    page.evaluate(_LARGE_TEXT)
    _settle(page)
    return _new_losses("large-text", before, page.evaluate(_LOST_TEXT)), {}


def check_zoom(page: Page) -> tuple[list[dict], dict]:
    """1.4.4: nothing is lost on a page of 1280 px zoomed to 200 %."""
    nothing = {"cut": {}, "over": {}, "wide": 0}
    return _new_losses("zoom", nothing, page.evaluate(_LOST_TEXT)), {}


# --- A page, and the site -------------------------------------------------------

# The name of a run, the screen, whether the disclosures are open, the check.
RUNS = (
    ("keyboard/1280", DESKTOP, False, check_keyboard),
    ("keyboard/1280/open", DESKTOP, True, check_keyboard),
    ("keyboard/320", PHONE, False, check_keyboard),
    ("keyboard/320/open", PHONE, True, check_keyboard),
    ("structure/1280/open", DESKTOP, True, check_structure),
    ("structure/320/open", PHONE, True, check_structure),
    ("equations/1280/open", DESKTOP, True, check_equations),
    ("axe/1280", DESKTOP, False, check_axe),
    ("axe/1280/open", DESKTOP, True, check_axe),
    ("axe/320", PHONE, False, check_axe),
    ("axe/320/open", PHONE, True, check_axe),
    ("contrast/1280/open", DESKTOP, True, check_contrast),
    ("contrast/320/open", PHONE, True, check_contrast),
    ("spacing/1280/open", DESKTOP, True, check_text_spacing),
    ("spacing/320/open", PHONE, True, check_text_spacing),
    ("large-text/1280/open", DESKTOP, True, check_large_text),
    ("zoom/1280/open", ZOOMED, True, check_zoom),
)


@contextmanager
def opened(
    browser: Browser, server: SiteServer, name: str, viewport: dict, disclosures: bool
) -> Iterator[tuple[Page, list[dict]]]:
    """A fresh copy of a page, whole and at rest, and what is already wrong:
    a disclosure that cannot be opened, a request that leaves the machine."""
    found: list[dict] = []
    with _context(
        browser,
        server,
        lambda url: found.append(finding("other-origin", url)),
        viewport=viewport,
        reduced_motion="reduce",
        device_scale_factor=2 if viewport is ZOOMED else 1,
    ) as context:
        context.add_init_script(f"({_HELPERS})()")
        page = context.new_page()
        page.goto(server.url + name, wait_until="networkidle")
        _load_lazy_images(page)
        _load_fonts(page)
        if disclosures:
            closed = page.evaluate(_OPEN_ALL, MENU)
            found += [finding("does-not-open", element) for element in closed]
        yield page, found


def audit_page(browser: Browser, server: SiteServer, name: str) -> dict:
    """Every run on one page, each on a fresh copy of it."""
    record: dict = {"page": name, "found": [], "facts": {}}
    for run, viewport, disclosures, check in RUNS:
        with opened(browser, server, name, viewport, disclosures) as (page, found):
            more, record["facts"][run] = check(page)
            found += more
            if run == "axe/320" and page.locator(MENU).count():
                page.locator(MENU).evaluate("(menu) => { menu.open = true; }")
                found += check_axe(page, ".navbar")[0]
        record["found"] += [{"run": run, **item} for item in found]
    return record


_worker: dict = {}


def _start_worker(url_of: tuple[str, str]) -> None:
    _worker["playwright"] = sync_playwright().start()
    _worker["browser"] = _worker["playwright"].chromium.launch()
    _worker["server"] = _Address(*url_of)


class _Address:
    """What the checks need of a SiteServer that another process runs."""

    def __init__(self, origin: str, url: str) -> None:
        self.origin, self.url = origin, url


def _audit_in_worker(name: str) -> dict:
    started = time.monotonic()
    try:
        record = audit_page(_worker["browser"], _worker["server"], name)
    except Exception as error:  # one page must not end the run; it is reported
        record = {"page": name, "found": [], "facts": {}, "error": repr(error)[:500]}
    return {**record, "seconds": round(time.monotonic() - started, 1)}


def summarise(raw: dict) -> dict:
    """The compact record: per page the counts, per check the pages and the
    elements it names, so that one defect of a template is one entry."""
    checks: dict[str, dict] = {}
    pages = {}
    formulas: list[tuple[int, str, str]] = []
    titles: dict[str, list[str]] = {}
    reviews: dict[tuple[str, str], dict[str, set]] = {}
    for record in raw["pages"]:
        name = record["page"]
        counts: Counter[str] = Counter()
        for check, _ in {
            (f["check"], f["element"]) for f in record["found"] if "formula" not in f
        }:
            counts[check] += 1
        for item in record["found"]:
            if "-review:" in item["check"]:
                key = (item["check"], item["detail"])
                kind = "in_formulas" if "formula" in item else "elsewhere"
                reviews.setdefault(key, {}).setdefault(kind, set()).add(
                    (name, item["element"])
                )
                continue
            entry = checks.setdefault(
                item["check"], {"pages": set(), "runs": set(), "examples": []}
            )
            entry["pages"].add(name)
            entry["runs"].add(item["run"])
            example = {"page": name, **{k: item[k] for k in ("element", "detail")}}
            if len(entry["examples"]) < EXAMPLES and example not in entry["examples"]:
                entry["examples"].append(example)
        facts = record["facts"]
        pages[name] = {
            "tab_stops": {
                run.removeprefix("keyboard/"): fact["stops"]
                for run, fact in facts.items()
                if run.startswith("keyboard/")
            },
            **{
                key: facts.get("structure/1280/open", {}).get(key)
                for key in ("headings", "tables", "figures")
            },
            "formulas": facts.get("equations/1280/open", {}).get("formulas"),
            "found": dict(sorted(counts.items())),
        }
        if "error" in record:
            pages[name]["error"] = record["error"]
        if title := facts.get("structure/1280/open", {}).get("title"):
            titles.setdefault(title, []).append(name)
        for row in facts.get("equations/1280/open", {}).get("longest", []):
            formulas.append((row["characters"], name, row["tex"]))
    return {
        **{key: raw[key] for key in ("commit", "versions", "runs")},
        "pages_audited": len(pages),
        "checks": {
            check: {
                "pages": len(entry["pages"]),
                "runs": sorted(entry["runs"]),
                "examples": entry["examples"],
            }
            for check, entry in sorted(checks.items())
        },
        # What axe leaves to a person, by its reason. An element that a page
        # has in several runs counts once.
        "axe_needs_review": [
            {
                "rule": rule,
                "reason": reason,
                "in_formulas": len(kinds.get("in_formulas", ())),
                "elsewhere": len(kinds.get("elsewhere", ())),
                "pages_elsewhere": len({p for p, _ in kinds.get("elsewhere", ())}),
                "examples": [
                    {"page": page, "element": element}
                    for page, element in sorted(kinds.get("elsewhere", ()))[:EXAMPLES]
                ],
            }
            for (rule, reason), kinds in sorted(reviews.items())
        ],
        "titles_used_twice": {t: p for t, p in titles.items() if len(p) > 1},
        "longest_formulas": [
            {"characters": size, "page": name, "tex": tex}
            for size, name, tex in sorted(formulas, reverse=True)[:12]
        ],
        "pages": pages,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", type=Path)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--out", type=Path, required=True, help="every finding")
    parser.add_argument("--summary", type=Path, help="the compact record")
    parser.add_argument("--only", nargs="+", metavar="PATTERN", help="e.g. 'courses/*'")
    parser.add_argument("--workers", type=int, default=2, choices=range(1, WORKERS + 1))
    options = parser.parse_args()
    site = options.site.resolve()
    built = site / "lessons/mechanics/01-kinematics-as-a-program/index.html"
    if options.commit not in built.read_text(encoding="utf-8"):
        parser.error(f"the site was not built from {options.commit}")
    names = [page.relative_to(site).as_posix() for page in html_pages(site)]
    if options.only:
        names = [n for n in names if any(fnmatch.fnmatch(n, p) for p in options.only)]
    if not names:
        parser.error("no page matches")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        axe = Axe().run(page).response["testEngine"]["version"]
        versions = {
            "axe-core": axe,
            "chromium": browser.version,
            "playwright": version("playwright"),
            "axe-playwright-python": version("axe-playwright-python"),
        }
        browser.close()
    raw: dict = {
        "commit": options.commit,
        "versions": versions,
        "runs": [run[0] for run in RUNS],
        "pages": [],
    }
    with (
        SiteServer(site, configured_base_path(ROOT / "site")) as server,
        ProcessPoolExecutor(
            options.workers,
            initializer=_start_worker,
            initargs=((server.origin, server.url),),
        ) as pool,
    ):
        waiting = [pool.submit(_audit_in_worker, name) for name in names]
        for done, future in enumerate(as_completed(waiting), 1):
            record = future.result()
            raw["pages"].append(record)
            raw["pages"].sort(key=lambda item: item["page"])
            options.out.write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
            print(
                f"{done}/{len(names)} {record['page']}: {len(record['found'])} found,"
                f" {record['seconds']} s {record.get('error', '')}",
                flush=True,
            )
    if options.summary:
        text = json.dumps(summarise(raw), indent=1, ensure_ascii=False)
        options.summary.write_text(text + "\n", encoding="utf-8")
    failed = [record["page"] for record in raw["pages"] if "error" in record]
    if failed:
        print(f"NOT AUDITED: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
