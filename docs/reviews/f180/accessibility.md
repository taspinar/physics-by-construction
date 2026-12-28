# The scripted accessibility audit of PBC 1.0 (F180, Issue #816)

Run on 2026-12-28 with `tools/audit/accessibility.py`. It does not replace the
[screen-reader pass](../f112/screen-reader-checklist.md) by a person, which
covers the home page and one lesson.

**Result: four failures of WCAG 2.1 A or AA, all corrected on the same day.** Two
come from the shared style and settings, the other two are on one page and on
two pages. axe-core finds no violation on any page, also with every disclosure
open. "Failures" and `accessibility.json` describe the site before the
corrections; "Corrections" says what was done and how it was checked.

**The whole audit was then run again on the corrected site, as CI built it: no
failure is left on any of the 150 pages.** See "The corrected site".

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

### 4. The search field is called "Submit" (2.4.6, AA)

- **Where:** the header of every page, at 1280 px. The first run did not flag it:
  it was found when a newer axe (4.14.1) listed the label for review.
- **What:** Quarto names the field by the text of its button. A screen reader
  says "Submit" for a field to search in.

## Corrections

Checked with the same tool after the merge of #815, with axe-core 4.14.1,
Chromium 161.0.8219.4, and Playwright 1.66.1, on a copy of the audited site with
the new `site.css` and with the eight changed pages rendered again.

| | Correction | Test that fails without it |
|---|---|---|
| 1 | `site/assets/site.css`: a table, a code block, a selection, and a `pre` that scroll have their ring inside the edge, at the same width and colour (`outline-offset: calc(-1 * var(--pbc-focus-width))`) | `test_a_box_taller_than_the_screen_shows_its_focus` |
| 2 | `src/pbc/authoring/atlas.py`: the hidden heading has the class `no-anchor` | `test_the_hidden_list_of_the_atlas_holds_no_tab_stop`, and `test_the_hidden_text_of_the_atlas_takes_no_focus` on the built site |
| 3 | The two formulas stand on a line of their own, which scrolls in its box; the solutions say the same | none: the tool finds it when it is run |
| 4 | `site/_quarto.yml`: the text of the search button is "Search" | `test_the_search_field_is_named_for_what_it_does` on the built site |

On all 150 pages, with everything open, the walks by keyboard at both widths,
the text spacing at 320 px, and the zoom to 200 % were run again: no finding.
So every ring of failure 1 shows, and the breaking of long words does no harm.

The ten pages named in this record (the eight changed ones and two that only the
style changes) passed every check of the tool at both widths, with everything
open: nothing is left but what axe leaves to a person. A tall code block and a
tall table with the focus were looked at on screenshots at both widths: the ring
shows at the left, right, and top edge.

## The corrected site

Every check was run again on 2026-12-28 on all 150 pages of the site that CI run
52199374740 built for pull request #807: its head 50667dd9 merged with `main`
40ce78d3, named cccefc7f on the pages. The versions are those of "Corrections".
The record is [accessibility-corrected.json](accessibility-corrected.json).

Of the ten kinds of finding in the first record one is left, the caption of the
illustration on 12 course and method pages, which stays for the reason below.
axe-core finds no violation. What it leaves to a person is of the kinds judged
below.

## Observations, not failures

Corrected:

| What | Correction |
|---|---|
| With the text spacing of 1.4.12 at 320 px four pages scrolled sideways by up to 40 px | The two formulas above; the table of `agents-llm/24-failure-analysis-and-reviewer-evaluation` got the box that scrolls; a word longer than the line now breaks in every paragraph (`site.css`; test `test_a_long_name_in_a_sentence_does_not_widen_the_page`) |
| Two regions of the atlas were both named "Optional extensions" | Each names its path, for a screen reader only; the visible heading is the same |
| Six tables on four pages had no caption | Each has one |
| The rendering check went from a heading of level 2 to one of level 4 | The sample card has a heading of level 3 |

Left, with the reason:

| What | Why no action |
|---|---|
| Every anchor link is called "Anchor", as a part of its heading's name | Quarto writes the name in its own template and has no setting for it. A script of our own on every page would only replace one spoken word by a longer one. The listener judges whether it disturbs. |
| The illustration at the top of 12 course and method pages has no caption | It has a text alternative and shows no data. A caption would repeat the title beside it. |
| Text under the shade at the edge of a box that scrolls has a contrast of about 3 to 1 for some colours of the code (calculated) | For 4.5 to 1 the shade would have to go from 24 % to about 6 %, and nobody would see it: the sign that more follows would be lost. The shade is 12 px wide, and the text is clear once scrolled. |

## What axe leaves to a person

axe could not decide the contrast of these. No other rule was left open.

| Reason | Judgement |
|---|---|
| A gradient behind the text: every table, code block, and wide equation | So CI's scan never judged this text. The tool scanned again without background pictures: no violation. |
| Code wider than its box, or partly under another element | An artefact in the eleven cases opened: the line runs on past its box, which scrolls. All colours of the code were calculated on five lessons against the grounds they stand on: 4.66 to 1 or better. |
| Parts of a formula, "too short" | All 7631 formulas have the colour of the text around them, which axe judges. |
| The picture behind the text of the home page | Measured on the pixels at 320, 768, 1280, and 1920 px: 4.88 to 1 or better. |
| Labels in the diagram of `verify.html` and in the widget of the integrators | Dark text on white or on the paper, read from the style and, for the diagram, on a screenshot. |
| The label of the search field has an `aria-label` (axe 4.14.1 only) | Browsers use it as the name of the field; that name was wrong, see failure 4. |
| A single digit in code, and the sign for the real numbers in the Lean lessons | They have the colours of the code around them. |

## What passed

- **Keyboard:** about 80,000 tab stops in four walks forwards, and the same back.
  Every control is reached, nothing traps the focus, no focused control is wholly
  covered, except the one of failure 2, nothing works by mouse alone. The style of every stop
  promises a ring of at least 2 px and 3 to 1.
- **Structure:** one heading of level 1 on every page, header cells in all 860
  tables, landmarks with a name of their own but for the two regions of the atlas, no title used twice.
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
- Pages that change after 50667dd9, but for `about.html` and `educators.html`:
  both name the DOI since then, were rendered on macOS into a copy of the site,
  and passed every check again.
