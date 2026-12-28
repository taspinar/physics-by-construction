# The scripted accessibility audit of PBC 1.0 (F180, Issue #816)

Run on 2026-12-28 with `tools/audit/accessibility.py`. The audit corrects
nothing. It does not replace the
[screen-reader pass](../f112/screen-reader-checklist.md) by a person, which is
still to be done, so criterion 7 of `docs/release-readiness.md` stays open.

**Result: three failures of WCAG 2.1 A or AA.** One comes from a style rule and
is on 115 pages. The other two are on one page and on two pages. axe-core finds
no violation on any page, also with every disclosure open.

| | |
|---|---|
| Audited site | 8d9aa0d32fa8ff782402ce48c0905a0f639ff708 (pull request #815), all 150 pages |
| Tools | axe-core 4.12.1, Chromium 159.0.8154.6 without a window, Playwright 1.65.2, axe-playwright-python 0.1.8 |
| Screens | 1280 x 800 and 320 x 568 px, and 640 x 400 px for a page zoomed to 200 % |
| Record | [accessibility.json](accessibility.json): per check the pages and examples, per page the counts |

```bash
uv run python tools/audit/accessibility.py <site> --commit <sha> --workers 4 \
    --out <raw.json> --summary docs/reviews/f180/accessibility.json
```

The run takes about 35 minutes. Every check was tried on a planted defect and on
a clean page (`tests/integration/test_accessibility_audit.py`).

## Failures

Each was confirmed on a screenshot and in the source.

### 1. A tall box that scrolls shows no focus (2.4.7, AA)

- **Where:** 480 code blocks and tables on 115 lesson pages at 320 px. On 66 of
  these pages it also happens at 1280 px.
- **What:** the focus ring lies outside the box. The output cell around it
  (`.cell-output-display`, `overflow: auto` in the theme) cuts off the left and
  right sides. When the box is about as tall as the screen or taller, the top
  and bottom are off the screen too, so nothing shows where the focus is.
- **See it:** open `lessons/agents-llm/15-unknown-physical-worlds/` in a window
  of 1280 x 800 px and press Tab until the table "The baselines without a model"
  is at the top.
- **Smallest correction:** in `site/assets/site.css`, draw the ring inside the
  box: `main [tabindex="0"]:focus-visible { outline-offset: -3px; }`, after the
  shared rule. Tried on eight of the pages, at both widths: every ring shows.

### 2. The atlas has a tab stop that nobody can see (2.4.7, AA)

- **Where:** `path/index.html`, at both widths.
- **What:** the list "The atlas in words" is for screen readers only. Quarto
  puts an anchor link in its heading, and that link takes the focus while it is
  hidden.
- **See it:** press Tab through the page. After the last course the focus
  disappears for one stop.
- **Smallest correction:** in `src/pbc/authoring/atlas.py`, give the heading
  `atlas-text-title` the class `no-anchor`, which Quarto respects. Read in
  Quarto's source, not yet built.

### 3. Two formulas make the page scroll sideways at 320 px (1.4.10, AA)

- **Where:** in solutions, so only when these are open:

| Page | Source | Too wide |
|---|---|---|
| `lessons/agents-llm/14-discovering-gravity/`, exercise 2 | `index.qmd`, line 441 | 4 px |
| `lessons/waves/02-interference-and-resonance/`, exercise 2 | `index.qmd`, line 590 | 7 px |

- **What:** an inline formula and the mark after it do not wrap. Only the comma
  or the colon is off the screen. This is a failure by the letter, and small.
- **Smallest correction:** make each a displayed equation, which scrolls in its
  own box, or split the first into two formulas.

## Observations, not failures

| What | Pages | Remark |
|---|---|---|
| With the text spacing of 1.4.12 at 320 px the page scrolls sideways by up to 40 px | 4: the two above, `agents-llm/24-failure-analysis-and-reviewer-evaluation`, `lean/06-a-proof-an-agent-proposed` | No text is lost: it can be scrolled to. The causes on the last two are a table without its scroll box and long names that are not marked as code. |
| Every anchor link is called "Anchor", and it is part of the heading's name | all with headings | A screen reader may say "Limits Anchor". A question for the listener. |
| Two regions have the same name, "Optional extensions" | the atlas, when several method paths are open | A browser shows one path at a time, so a reader does not meet both. |
| Tables without a caption | 4: About, Reproduce, `agents-llm/02-a-counterexample-hunter`, `agents-llm/24-failure-analysis-and-reviewer-evaluation` | Six tables. Each has header cells. WCAG does not ask for a caption. |
| A figure without a caption | 12 course and method pages | The illustration at the top. It has a text alternative. |
| A heading of level 4 after one of level 2 | the rendering check | A sample page. No level is skipped elsewhere. |
| Text under the shade at the edge of a box that scrolls | tables and code | The shade is 12 px wide and lowers the contrast there to about 3 to 1 for some colours of the code. The text is readable once scrolled. Calculated, not measured. |

## What axe leaves to a person

axe could not decide the contrast of these. No other rule was left open.

| Reason | Judgement |
|---|---|
| A gradient behind the text: every table, code block, and wide equation | So CI's scan never judged this text. The tool scanned again without background pictures: no violation. |
| Code wider than its box, or partly under another element | An artefact in the eleven cases opened: the line runs on past its box, which scrolls. All colours of the code were calculated on five lessons against the grounds they stand on: 4.66 to 1 or better. |
| Parts of a formula, "too short" | All 7631 formulas have the colour of the text around them, which axe judges. |
| The picture behind the text of the home page | Measured on the pixels at 320, 768, 1280, and 1920 px: 4.88 to 1 or better. |
| Labels in the diagram of `verify.html` and in the widget of the integrators | Dark text on white or on the paper, read from the style and, for the diagram, on a screenshot. |
| A single digit in code, and the sign for the real numbers in the Lean lessons | They have the colours of the code around them. |

## What passed

- **Keyboard:** about 80,000 tab stops in four walks forwards, and the same back.
  Every control is reached, nothing traps the focus, no focused control is wholly
  covered, except the one of failure 2, nothing works by mouse alone. The style of every stop
  promises a ring of at least 2 px and 3 to 1.
- **Structure:** one heading of level 1 on every page, header cells in all 860
  tables, landmarks with a name of their own but for the two regions above, no title used twice.
- **Text:** nothing newly cut or overlapping at 200 % zoom, or with text alone at 200 %.
- **Equations:** each of the 7631 formulas has MathML and TeX. The twelve
  longest are in the record, as candidates for the listener.

## Not covered

- What a screen reader says, and whether it makes sense.
- Whether text alternatives, headings, and link texts are good, and the
  meaning of colours in figures.
- Firefox, Safari, a real phone, touch, and speech input.
- Whether each control works by keyboard once it has the focus. The tests in
  `tests/e2e/` cover the atlas, the widgets, and the menu.
- The ring was photographed once per kind of control and page, and for every
  box as tall as the screen. A ring cut off on one other control could be missed.
- Overlaps inside formulas and pictures, and search results.
- The pages as they are after a later merge. Run the audit again on the site of
  the release candidate once the corrections are in.
