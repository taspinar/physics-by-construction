# The scientific atelier: the design specification

Status: F123 (Issue #217). The owner approved the direction, the faces,
the mark, and the start link on 2026-10-19; this file records what was
built, and the implementation copies its values.

This is the one description of how the site looks. Every feature that
changes a page applies it (see "How a feature applies it"); a feature that
needs something this file does not define adds it here in the same pull
request. The sources it rests on: requirements decisions 36 ("Visual
direction", "Shared templates") and 37 (the asset classes), ADR 018, and
ADR 019 for the agent skills that informed it. Where this file and an ADR
disagree, the ADR wins and this file is corrected.

## The direction

A scientific atelier with the quality of a carefully designed scientific
publication and optional interactive experiments: warm paper-white
backgrounds, nearly black text, cobalt blue and vermilion accents, elegant
serif headings, readable body typography, precise monospaced annotations,
thin rules, and generous whitespace (change request, section 1).

The owner chose the direction from five visual proposals; the later
physics-map concept is the direction of the atlas. Those mockups are
inspiration, never data: their regions, equations, plots, illustrated
measurements, counts, and copy are not curriculum facts and not verified
science, and none of them is copied into a page, a test, or an asset.

What it means in practice, in three rules:

1. **The frame commits, the column stays calm.** The header, the footer,
   the page ground, the titles, and the way code, tables, figures, and
   labels are set carry the atelier. The text a learner reads sits in a
   quiet column at a real measure, with nothing behind it.
2. **One signature: the construction.** The project's name is "by
   construction", and its one memorable move is a construction drawing: the
   mark (a compass arc, a radius, and one constructed point) and the thin
   cobalt rules that structure a page. Vermilion is that constructed point:
   it marks where the reader is (the mark's point, the current navigation
   entry, the current lesson) and appears nowhere for decoration.
3. **A figure is a plate.** Figures, the widget, and result tables sit on a
   white plate with a thin rule, set into the paper page as plates are in a
   printed monograph. The figures themselves do not change: their white
   ground becomes the plate.

## Tokens

The colours are defined once in `src/pbc/authoring/design.py` and copied to
the `:root` block of `site/assets/site.css`; `tests/unit/test_design.py`
compares the two and checks every pair below. Type, spacing, and rules are
defined in `site.css` only. A component uses the tokens and introduces no
colour, size, or face of its own.

### Colours of the page

Contrast is against the ground named, computed with
`pbc.authoring.design.contrast_ratio` (WCAG 2.1); the requirement is 4.5:1
for text and 3:1 for controls and lines, unchanged from F44.

| Token (`--pbc-…`) | Value | Use | Pairs (contrast) |
|---|---|---|---|
| `background` (paper) | `#faf8f3` | the ground of every page | |
| `surface` | `#f1ede4` | the lesson header, framed boxes | |
| `plate` | `#ffffff` | the ground of figures, the widget, result tables, code listings | |
| `text` (ink) | `#1c1b19` | body text and headings | paper 16.2, surface 14.7, plate 17.2 |
| `muted` | `#57606a` (kept) | metadata, captions' secondary lines, the footer | paper 6.0, surface 5.5 |
| `link` (cobalt) | `#0047ab` | links, the start link's ground, the construction rules | paper 8.0, surface 7.2, plate 8.4 |
| `accent` (vermilion) | `#c2381d` | the current position only (see the signature) | paper 5.1, surface 4.6 |
| `rule` | `#857f73` | thin rules and borders | paper 3.8, surface 3.4, plate 4.0 |
| `focus` | `#0047ab` | the focus ring | paper 8.0, surface 7.2 |
| `warning`, `warning-surface` | `#7a4100`, `#fbf0dc` | the "not verified" mark | 7.2; ink on it 15.2 |
| `header`, `header-text` | paper, ink | the header (it replaces the navbar's blue bar) | 16.2 |
| `start`, `start-text` | cobalt, paper | the start link, the one filled control | 8.0 |
| `night`, `night-text`, `night-muted`, `night-line` | `#0f2240`, paper, `#b4c2d9`, `#7ea6e0` | the dark navy ground of a featured capstone (ADR 018 decision 5; F124's tsunami section), its text, its secondary text, and its lines and focus ring | 15.0, 8.8, 6.4 |
| `copper`, `copper-surface` | `#8a4b1f`, `#f4ebe0` | the ink of Part B, the four method paths, in the course atlas (F133), and the ground of its open row | paper 6.4, its surface 5.7; ink on the surface 14.6, muted 5.4 |

The bright vermilion of the mockups (about `#e34234`) has 3.9:1 on paper:
enough for a line or the mark's point, not for text, so text in the accent
uses `#c2381d`; the mark may use either, since it is not text.

### Colours kept as they are

The claim labels (`CLAIM_LABELS`), the figure statuses (`STATUS_LABELS`),
and the figure colours (`FIGURE_COLOURS`) keep their values and their
meaning: lesson figures read `FIGURE_COLOURS`, so a change there would
change figures, which this redesign does not do. Each label keeps its own
ground (the chips have about 1.1:1 against the paper, as they had against
white: they are words in a tinted chip, never colour alone). Every figure
colour has at least 5.5:1 against the paper and 3:1 against the plate.
`muted` keeps its F44 value, `#57606a`: lesson cells draw axes and
annotations in it, and one lesson shows that code, so a warmer grey would
change figures and displayed code. It has 6.0:1 on the paper.

### Type

Two families, both self-hosted under `site/assets/fonts/` with their
licences, beside the math font already there:

| Role | Face | Weights | Why |
|---|---|---|---|
| Headings and body | STIX Two Text | Regular, Italic, SemiBold | the companion of STIX Two Math: prose and native MathML share one design, which no generic serif pairing gives a physics text |
| Code and annotations | IBM Plex Mono | Regular | a monospace with clear `0O`, `1lI` distinctions for code, units, values, and source addresses |
| Mathematics | STIX Two Math | Regular | unchanged (F44) |

The fallbacks are metric-close local faces (`"STIX Two Text", "Times New
Roman", serif`; `"IBM Plex Mono", ui-monospace, Menlo, monospace`), with
`font-display: swap`. Only the weights listed are loaded. Monospace is for
code, numbers with units in annotations, file and command names, and the
source line of an excerpt; never for running text, headings, or labels as a
"technical" costume.

Scale (a ratio of about 1.25 from a body of 1.125rem, the larger body that
a serif with this x-height needs on screen):

| Token | Size | Leading | Use |
|---|---|---|---|
| `--pbc-text-small` | 0.875rem | 1.5 | metadata, the footer, captions' notes |
| `--pbc-text-base` | 1.125rem | 1.6 | body text |
| `--pbc-text-large` | 1.25rem | 1.5 | a lesson's opening paragraph if it has the class (none yet) |
| `--pbc-heading-3` | 1.25rem | 1.3 | h3, SemiBold |
| `--pbc-heading-2` | 1.625rem | 1.25 | h2, SemiBold, a thin rule below |
| `--pbc-heading-1` | 2.25rem | 1.15 | the page title, SemiBold |
| code | 0.9375rem | 1.5 | listings and inline code |

Headings use sentence case and their own weight: no eyebrow or kicker above
a heading, no all-caps label, no accented single word in a heading.

### Space, measure, rules

- Spacing scale: `--pbc-space-1` to `--pbc-space-5` as today (0.25, 0.5, 1,
  1.5, 2.5rem); `--pbc-space-5` is also the space between the header and
  the title of every page. More space above a heading than below it.
- Measure: `--pbc-measure: 68ch` for prose (paragraphs, lists, headings,
  block quotes) inside the reading column.
- Rules: 1px in `rule` for separators and borders; one 2px cobalt rule, the
  construction line, under the header. A new component has no coloured side
  border above 1px. The side rules of the F44 components (the exercise bar,
  a claim box, the "not verified" frame, the marked line of an excerpt)
  carry meaning the reader already knows and stay as they are; F127 reviews
  them with the other lessons.
- Radius: `--pbc-radius` 0.25rem on controls (the start link, buttons,
  inputs, chips); boxes and plates are square. No soft shadows; a plate is
  set apart by its white ground and its rule.

## Components

The markup of every lesson component stays what `rendering-check.qmd`
shows; only its styles change, and the meaning and contrast of each are
kept.

- **Header** (every page). Quarto's navigation bar, on paper, with ink
  entries and the construction line below it. Left: the mark and the site
  title (the mark 2.25rem, with the title as its link's name), both links to
  the home page. Then the primary navigation: Home, Course Atlas (the
  display label of the learning path page, chosen by the owner on 2026-10-22;
  the address `path/` and every anchor are unchanged), and About. Right:
  the start link, "Start learning", the one filled control of the site
  (paper on cobalt), to the first lesson of the learning path, and the
  search box (9rem from 992 CSS px, so that one line holds the bar at desktop width;
  an ink icon below that width). The current page's entry has a 2px vermilion underline and
  `aria-current`. Without a script nothing collapses: the entries wrap onto
  further lines, an entry of two words stays together, and the skip link is
  the first stop of the keyboard. The header scrolls away with the page:
  a fixed header covered a third of a phone screen and could hide the
  focused element, and the theme's reveal on scrolling is motion.
  Between 640 and 768 CSS px the bar is compact: the mark and the title
  share a row with the search control, and the entries wrap onto two rows
  below it; the lesson's contents are one closed line after the title, so
  that the title is on the first screen.
  Below 640 CSS px (F158, round 2) the bar is one line of 52 px: the mark
  (2.25rem, growing with the text to 44 px at most), the title's initials
  "PBC" (the full name stays rendered but clipped, as the link's name), the
  search icon, and a menu toggle, a 44 px square at the right gutter with
  three ink lines that become an X when the menu is open. The four
  entries are in that menu (`site/navigation.py` wraps Quarto's lists in a
  native `details`), a column under the bar at the content's gutter, each
  entry a 46 px row, the start link last as the filled control; the menu is
  open in the HTML and closed at load by `site/learner/menu.js` below the
  break point, which also closes it on Escape. The bar's gutter is the
  content column's (1.5em plus 5px), capped at 29px, the gaps between its
  parts are the space-2 step capped at 9px, and the toggle, the mark's
  cap, the gutter, and the gaps are in px, so that at 200 % text the row
  still holds the mark, "PBC", and the search on one line, also at 320 px
  (the owner's correction of 2026-11-10, round 2, third part: with the
  gaps growing to 16 px the search fell onto a second line there and the
  bar was 134 px tall; it is 74 px, as at 360 and 390 px); were the row
  ever too narrow, the search would wrap under them before anything
  overlapped.
- **Footer** (every page). A thin rule, then three groups: the F57
  attribution line exactly as `pbc.authoring.identity` writes it; the
  licences (code MIT, text and figures CC BY 4.0); the secondary pages and
  the source (Run the code, Glossary, Scientific evidence, For educators,
  Contribute, Source). No link is both in the header and in the footer (F132).
  Small text in `muted`, links in cobalt.
- **Lesson reading column** (every lesson since F127; see "The page
  opt-in"). The title, then the lesson
  header (strand, position, difficulty, prerequisites, previous and next) on
  `surface` with a thin rule, then the body. Prose at the measure; display
  equations, code listings, figures, tables, and the widget take the full
  width of the main column, wider than the prose, so a figure is larger
  where the page has room. The table of contents is in the right margin
  from 768 CSS px (the theme's breakpoint). Below that width the page shows
  a second list of its sections, "On this page", a native disclosure that
  is closed in the HTML and needs no script: one framed line of 44 px after
  the title (on a lesson directly above the lesson header, on an
  introduction after the breadcrumb), whose open list takes at most 60 % of
  the screen's height and scrolls inside (the evidence map). A reader meets
  one of the two lists at any width. Below 576 CSS px the lesson header
  gives the first screen to the lesson (F127, part 2; Issue #720): its six
  rows stand as term and value side by side, in the small size with lines
  of 1.4, the terms in at most a third of the width, so that a long course
  or path name takes few lines; the outcomes are one line with their number
  that opens the list. That list is a native disclosure, open in the HTML:
  a reader without scripts has it as before, and
  `site/learner/outcomes.js` closes it on a phone before the first paint.
  The number is text of the page, not CSS generated content. From 576 CSS px
  the list stands open without a control, for a screen reader too: the
  script hides the number, which repeats the list, and without scripts the
  style sheet clips it. `site/reading.py` puts
  both disclosures into the built page after the render; the text, the
  rows, and their order are F174's. The reader's progress (the completed
  status with its button) and "What to do next" end the lesson, directly
  before Previous and Next, at every width (the owner's decision of
  2026-12-23, Issue #720): a reader marks a lesson when it is finished, and
  the text follows the header. The
  "Run this experiment" section and its anchor are untouched (ADR 016).
- **Capstone page** (F127; `.agents/plans/675-rollout-plan.md`, section 2).
  One template, recognised on every capstone, existing and future: a
  lesson that fills a slot of the kind `applied capstone` or `product
  capstone` takes it by its slot, never by its front matter.
  `pbc.authoring.path.LessonHeader` adds, for such a slot only, the class
  `lesson-header-capstone` to the header block and, before the block, one
  generated paragraph `capstone-kind`, the kind line: "Applied capstone of
  the course …" or "Product capstone of the method path …", from the
  curriculum's titles. The header itself stays F174's (no text, field, or
  order changes), and every other lesson's header is byte for byte what it
  was. The kind line is the one text the template shows that a lesson does
  not; it is text in the page, never CSS generated content. The stylesheet
  scopes the template to `body:has(.lesson-header-capstone)`. Its one move
  is the `night` ground of ADR 018 decision 5:
  - *The project opening.* The title block (title and description) on
    `night`, in `night-text`, the title a step larger than a lesson's
    (2rem on a phone to 2.75rem on a desktop, SemiBold, balanced), with
    `space-5` above and `space-4` at the sides (`space-4` and `space-3`
    below 576 CSS px). The kind line joins it without a gap, below an
    inset 1px hairline in `night-line` (the construction line on the dark
    ground), in SemiBold at the small size. The opening spans the main
    column; the lesson header follows on the paper, as in every lesson.
  - *The results.* A figure's plate (the holder of the image or the
    widget's drawing) stands in a navy frame of `space-2` with `space-3`
    of white inside it (`space-1` and `space-2` below 576 CSS px, so that
    the figure keeps its width on a phone), and figures and result tables have `space-5` above
    and below. Captions, instructions, exercises, the "Run this experiment"
    section, and every piece of prose stay on the paper at the measure:
    navy frames visualizations, never instructions.
  - *Contrast.* `text on night` (15.0), `line on night` (6.4), and the
    frame against the paper and against the plate (`night frame on paper`,
    `night frame on plate`, both above 3:1) are pairs of `design.py`.
  - *Without styles or on paper.* The title, the description, the kind
    line, and the header read in that order; in print the opening is ink
    on white.
  - *The sample.* `site/rendering-check.qmd`, section "Capstone page": a
    fixed block of the class `capstone-sample` with a sample opening
    (`capstone-sample-opening`, its title a paragraph of the class
    `capstone-sample-title`, so that the sample adds no heading), the kind line, and one framed figure. It is
    not a second header generator: on a capstone page the opening is the
    page's own title block and the line comes from its header.
  - *Applied to* T11, EM9, FL10, SA9, and RR8 when F127's part 1 merged,
    and to MD10, AE7, and any later capstone slot when its page is
    published, with no line in the page; the capstone feature's rendered
    review looks at the opening and the framed figures at 1280, 768, and
    375 CSS px (`docs/authoring.md`, "The capstone template").
- **Links.** Cobalt, underlined in running text with an offset of 0.15em;
  the underline thickens on hover. No arrow appended to link text.
- **Code.** Listings on the plate with a 1px rule, IBM Plex Mono at the code
  size, the existing `a11y` highlight style; the excerpt's source line and
  its numbered notes as today (F35). A Source link alone in its cell, under
  printed output, a table, or a figure, stands as close and is not cut off by
  the cell's scroll box (Issue #720). Not on `surface`: four colours of the
  highlight style have only 4.3 to 4.4:1 there, against at least 4.8:1 on
  the paper and 5.1:1 on the plate.
- **Mathematics.** Native MathML in STIX Two Math; a wide display equation
  scrolls in its own focusable box (as today). An inline equation and the
  punctuation directly after it never split across lines: `site/reading.py`
  puts the two in one span that does not wrap, together with an emphasis or
  other inline element whose edge stands between them (Issue #730).
- **Figures.** On a white plate with a 1px rule and a small inner margin;
  the caption under the plate in the body face, the figure-status label at
  its start as today (F28).
- **Result tables** (F36). On the plate; numerals tabular and right
  aligned, a number never broken across lines; header row in SemiBold over
  a rule; no zebra stripes. The plate is the table's scroll box, which
  holds the caption and the table; the caption stays at the box's left edge
  at its width, so it reads whole while a wide table scrolls (F127, part 2;
  the F160 finding C8). Below 576 CSS px the cells take half the side
  padding.
- **The scroll cue** (F127, part 2; Issue #719). A box that scrolls sideways
  (a result table, a display equation, a code listing, an excerpt's
  selection, printed output) shows a soft shade at an edge
  where more content waits, in ink at 24 % over the box's ground, and none
  at an end that is reached or on a box that fits. The covers take the
  colour of the ground the box sits on, the property `--scroll-ground`: the
  paper, unless a container with a ground of its own sets it (the plate, the
  surface boxes, the "Not verified" box). A new container with a ground of
  its own sets it too. It is the box's own
  background (covers that move with the content over shades that stay with
  the box): no script, no markup, nothing for a screen reader to skip.
- **Claim labels, figure status.** The chips of F44, in the body face, with
  their own colours; the figure status is no longer set in capitals.
- **"Go deeper", self-checks, hints, learning box, assumptions.** Their
  F44 shapes, with the paper and surface grounds and the rules of this
  file; the dashed rule of "Go deeper" stays its distinguishing mark.
- **Path rows, path cards, the prerequisite graph** (F26, F64). Unchanged
  in structure; on paper with the rules of this file.
- **The route of a change** (Issue #469), on "How we verify the science".
  One conceptual diagram drawn by `pbc.authoring.route` as inline SVG in
  two layouts from one list of steps: two rows of four for a column of at
  least 44rem and one column below that, chosen by a container query on
  the figure's own width, so that it never scrolls sideways. Boxes on the
  plate with the 1px rule; the steps where the owner decides carry a 2px
  cobalt outline; forward arrows in `rule`, arrows back dashed in `muted`,
  labels in the body face in user units of the drawing. Each SVG is
  `role="img"` with a title and a description, and the ordered list under
  the figure is the complete text version. The section hyphenates, so a
  long word fits the 212px column of 200 % text at 320 CSS px.
- **The course atlas** (F133, ADR 021 decision 3 as amended on 2026-11-11;
  Issue #483). The path page, under its title and the owner's subtitle in
  the large text size, in the reading column (no breadcrumb, no
  `column-page`): two paragraphs on Part A and Part B, then three figures
  (the number at the second heading size in the text face with tabular
  numerals, its label under it in the small muted size, no accent, no
  card), then the sequences. Each of the eight courses, the four method
  paths, and the smaller entry "Beyond the curriculum: proofs in Lean" is
  one native `<details>` of the exclusive group `name="atlas"`, none open
  at load, between hairlines. The `<summary>` is the row: the illustration
  in the 76 px slot (56 px below 40 em), the title in SemiBold (in the
  part's ink while open), "n published · k planned" in Plex Mono, a
  progress hairline of one segment per published lesson that stays hidden
  until `site/learner/progress.js` marks one, and a drawn chevron at the
  right that turns when the row opens (150 ms, none under reduced motion);
  a hovered or open row sits on its part's surface. The content expands
  beneath the row at every width, indented under the title with a 1px rule
  in the part's ink at its left: the title as the second heading level at
  the third heading's size, the manifest's one sentence in `muted`, the
  link "Read the course introduction" (a path: "Read the method path
  introduction") in SemiBold where an introduction exists, and the lesson
  rows between hairlines: the slot's label in Plex Mono, muted; the title
  as a link in the part's ink (underlined on hover and focus), or for a
  planned slot the working title in italics in `muted` with the word
  planned, no link and no focus; the difficulty of the front matter in the
  small muted size; and only the marks Lab, Capstone, and Lean, in words
  and Plex Mono. The capstone is the last row, its title in SemiBold; a
  planned capstone shows its planned description from the manifest. No
  kicker, no panel illustration, no night ground, no accent hairline.
  Below 40 em the marks stand under the title; a title breaks inside a
  word only when the word cannot fit (200 % text at 320 CSS px). Part A is
  in the cobalt ink, Part B in `copper`; the part's label ("Part A" before
  the courses, "Part B" before the paths) says it in words. Below the
  sequences: "Your progress" (the owner's sentence, or with saved progress
  the count with a 2px hairline indicator, the completed lessons in a
  closed disclosure, and the clear button; what is stored in a closed
  disclosure "What is stored, and how to clear it") with the
  recommendations (F13, F14), then "How the lessons work" (the difficulty
  in one sentence with the levels in a closed disclosure, the methods one
  line each between hairlines, the order and the prerequisites in two
  short paragraphs), and the textual equivalent, visually hidden. A closed
  disclosure of these sections (`atlas-note`) has its summary in cobalt at
  the small size. The illustrations are interface artwork (WebP, see "The
  three asset classes"), set on the paper with `mix-blend-mode: multiply`.
- **Home page** (F134, F158; ADR 021 decision 4 as amended;
  `body.pbc-home`, `page-layout: full`; generated whole by
  `pbc.authoring.home` from `site/hero.yaml`, `site/home.yaml`, and the
  learning journey). The hero: the owner's one fixed headline as the
  page's one `<h1>` with its one fixed subtext (round 2 of F158: nothing
  is picked at random, so the block is as tall as its text and leaves no
  empty space under it), in a column of 20 characters at a display size
  between 2rem and 3rem (1.75rem with tighter lines below 30em, the
  subtext at the body size below 22em, so that the message and the primary
  action fit 360 by 640 and 320 by 568 CSS px under the compact header with
  room to spare; never larger than 17.5 % of its column's width, which at
  normal text changes nothing and at 200 % text on a phone lowers it to
  37 px at 320 and 44 px at 360 CSS px, so that every word of it fits on
  one line instead of breaking inside), the two actions under it, 1.5rem
  below the subtext (the
  Course Atlas as the one filled control of the page, the first lesson as a
  text link), and, since Issue #482, over one large illustration from 992
  CSS px: since Issue #487 the owner's double pendulum (a double pendulum
  at the left, a dotted trace with a dashed curve through the middle, a
  ball in a glowing well at the right) as the ground of the hero, from the
  left edge of the content column to the right edge of the screen, its
  left part lifted toward the paper under the copy and every edge fading
  into the paper (the ground is keyed to the paper and the lift is in the
  file's pixels, the edge fade in its alpha channel, so no box shows and
  no blend is needed), in a 2:1 box reserved before the image arrives;
  before #487 the vortex street of fluid dynamics at 78 % of the column,
  mirrored and faded toward the left; below 992
  px the image follows the actions, 2rem under them, at the full width of
  the column, and at 390 by 844 it is whole on the first screen. Nothing
  in the hero moves. Then four
  sections from the copy file, the owner's text of Issue #481:
  what Physics by Construction is (the one link to the creator and JIDAI;
  the attribution itself is on About and in the footer), "Build.
  Experiment. Understand.", Part A and Part B (side by side from 992 px,
  each under a rule in the ink of its part; after Part A the eight course
  subjects as one run of names in the small muted size, separated by a
  drawn cobalt middle dot, under a hairline; no example lesson; the
  transition "First understand the physics. Then challenge the AI." below
  them across both columns, under a hairline and with a heading at the
  large text size, lighter than a part), and, last and quietest, how we
  verify what we teach (its heading a step smaller, its prose in the muted
  ink, more room above it), with the links to "How we verify the science"
  and the source. No eyebrow, no card box, no badge, no count of lessons:
  the atlas gives the overview.
- **Run the code** (F134). The three routes as the first sections of the
  page, side by side from 768 px under the construction line; "Optional:
  drive a coding agent" and "Troubleshooting" keep their headings with
  their content in a closed native disclosure.
- **How we verify the science** (F134). The four claim labels, as in the
  lessons, each heading its paragraph; each worked example under the
  construction line with its statement as a quotation.
- **The atlas's address module** (F133, Issue #483, `site/learner/atlas.js`).
  About thirty lines and no dependency: the address follows the sequence a
  reader opens (`#course-quantum` is a bookmark), an address opens its
  sequence, an anchor of the previous atlas (`#course-<id>-lessons`,
  `#concept-<id>`) opens the sequence that holds it now, opening scrolls
  the row to the top of the window at every width, and in a browser
  without exclusive disclosures (before Chromium 120, Firefox 130, Safari
  17.2) opening one row closes the others. No request, cookie, or storage;
  nothing moves.
- **Widget.** On a plate; its controls take the radius, the focus ring,
  and the cobalt of this file.
- **Focus.** A 3px cobalt ring with a 2px offset on every focusable element,
  on the header too (the white ring on the blue bar is no longer needed).
- **Browser surfaces.** Text selection in a pale cobalt tint with ink text,
  the caret and the scrollbars of scroll regions in cobalt and rule, tabular
  numerals in tables.

## The three asset classes

Every visual belongs to one class, decided by what it claims (ADR 018
decision 2, ADR 021 decision 1). An example of each:

| Class | Example | Source | Rules |
|---|---|---|---|
| Interface artwork | the project mark in the header | an authored SVG under `site/assets/` with its entry (author, licence) in the provenance register there | no number, no caption of a result, no evidence claim; decorative or named by its link |
| Interface artwork, a derived raster at hero size | the hero image of the home page (F158; since Issue #482 one image; since Issue #487 the owner's double-pendulum illustration): a double pendulum, a dotted trace with a dashed curve, a ball in a glowing well, lifted under the copy and edge-faded | WebP files with an alpha channel under `site/assets/hero/`, one per width, derived from the owner's master by `tools/illustrations/derive_assets.py --hero`, each registered by its author and date with the master's hash (no statement of how the master was made) | as below; its alternative text in `site/hero.yaml` names what is seen; an illustration, never presented as a result (the trace and the curve are nobody's data) |
| Interface artwork, a derived raster | the twelve illustrations of the course atlas (F133) | WebP files under `site/assets/atlas/`, each with its entry in the provenance register (its origin: a script under `tools/illustrations/`, an author, or an image model with its prompt and date; a licence; its master and the master's SHA-256) | no text, number, or formula in the pixels; never in a lesson's body; alt text that names it; accepted by the visual check (composition, legibility at 76 and 200 px, colour, consistency with its family) |
| Conceptual illustration | the diagrams drawn by `pbc.authoring.diagrams` in a lesson cell | an executed cell, `fig-status: conceptual` | drawn by code, labelled `conceptual`, never a result |
| Scientific result | the phase-space figure of "Numerical integrators" | an executed cell over `pbc.mechanics.integrators` | the rules of "Scientifically faithful figures" and the F63 preview contract |

An authored SVG under `site/assets/` passes the committed-artifact check
only with its provenance entry, and a WebP or PNG there only with a complete
raster entry; an unregistered SVG or raster, a raster with an incomplete
entry, every other image type, and every image outside `site/assets/` stay
rejected, and an entry without its file fails the asset-source rule (ADR 018
decision 2, ADR 021 decision 2). The masters are not committed;
`tools/illustrations/regenerate.py` compares a master its script renders
with the register, on demand and never in CI.

Known limit: for an entry that names a generating module, the check confirms
that the module can be imported, not that it writes the registered file; the
author of such an entry keeps the two in agreement. A stronger check is a
follow-up, not part of this feature.

## The mobile rule

- Below 576 CSS px the page is one column: the header is the compact bar
  with its menu (below 640 CSS px), the table of
  contents is one closed line after the title, figures and tables scale or scroll inside
  their own box, and nothing scrolls the page sideways at 320 CSS px, also
  at 200 % text.
- The course atlas (F133, Issue #483) is an accordion at every width: each
  row with its content under it, the lesson rows on one column, and below
  40 em the marks under the title.

## Accessibility rules

WCAG 2.1 AA on every page; reflow at 320 CSS px without two-way scrolling;
a visible focus ring on everything focusable; no meaning by colour alone;
`prefers-reduced-motion` honoured, and no motion in the chrome at all; text
resizable to 200 percent; the skip link first; every page usable without a
script. The built-site checks enforce the scan, the reflow, the keyboard
pass, and the payload; they test behaviour, never CSS values or pixels
(ADR 018 decision 6).

## The page opt-in

Since F127 every lesson reads in the column by default, with no line in its
front matter: the rules select a lesson by the header every lesson page has
(`body:has(.lesson-header)`). A Lua filter cannot give the page a class,
since Quarto reads `body-classes` from the front matter before Pandoc runs
(F127, part 1, checked on a fixture build); so the default is the
stylesheet's. A page that is not a lesson takes the shared rules (the
measure, the title block, the space above a section) with the front-matter line `body-classes:
pbc-reading-column`, which selects them with the same specificity; the
rules only a lesson needs (the header's box) select a lesson alone, so they
never reach such a page. Since F127's part 2 the eight supporting pages
carry that line (About, the glossary, the evidence map, Run the code, How
we verify the science, Contribute, For educators, and the component sample
page), and the introductions take the same shared rules by their own class
`pbc-introduction`, with no line and no text changed; Home and the atlas
keep their own templates. The lesson source checks still admit that line in
a lesson with exactly that value, where it changes nothing. F123 applied
the column to "Numerical integrators" by that line, which F127 removed.

## How a feature applies it

1. Read this file and, for a page or layout, the skills its plan selects
   (the README of `.agents/skills/`).
2. Use the tokens and components here; add a new one here first, with its
   contrast pairs in `design.py`.
3. Classify every new visual by its asset class and record its source.
4. Look at the built page at 1280, 768, and 375 CSS px and record the
   screenshots as evidence of the feature (never committed); the reviewer
   and the owner look at the same pages (ADR 018 decision 6).

## What the skills changed

Recorded per ADR 019 decision 6, with the skill and its revision.

**In the plan and this specification** (impeccable at 08d5b470,
frontend-design at dbd4588f):

- Frontend Design lists a warm cream ground near `#F4F1EA`, a high-contrast
  serif, vermilion, and hairline rules among the defaults of generated
  pages. The brief pins those very traits, and the brief wins; the freedom
  left was spent on what is specific to this site: the paper is lighter and
  less yellow than that cream, the serif is the companion of the math font
  rather than a display face, the signature is the construction (mark and
  rules) with vermilion only for the current position, and the plate gives
  figures a reason to be white.
- Frontend Design and Impeccable's craft floor both reject monospace as a
  costume and all-caps or eyebrow labels: monospace is limited to code,
  values with units, and addresses; labels and headings are sentence case.
- Impeccable's Read mode set the split between the frame and the column,
  the 65 to 75 character measure (68ch here), and the larger body size for
  the serif; its typeset playbook set two families and only the weights
  used.
- Impeccable's craft floor added the browser surfaces (selection, caret,
  scrollbars, tabular numerals) and the rule of more space above a heading
  than below.
- Impeccable's shape playbook ends with a confirmed brief and no code: this
  file and the plan are that brief, and the implementation waited for the
  owner's answers.

**After the build** (step 9 of the plan), from screenshots of the built
site at 1280, 768, and 375 CSS px (home, the lesson, the path page, the
glossary, and `rendering-check.qmd` in Chromium, Firefox, and WebKit):

- Frontend Design's self-critique ("a picture is worth 1000 tokens") on the
  first render: the search box fell onto a second line of the header at
  1280 px, "Source" sat off the baseline of the start link, and the site
  title was cut off with an ellipsis at 375 px. The entries went a step
  below the body size with less padding, the search box to 9rem, the bar's
  items were centred, and the title wraps.
- Impeccable's Read mode and typeset playbook: the page description under
  the title was capped at the measure like the prose; captions too.
- Impeccable's craft floor ("browser surfaces"): the table of contents kept
  the theme's bright blue for its current entry; it is vermilion now, the
  current position of the signature.
- Impeccable's audit: the first stylesheet stopped every transition and
  animation for a reader who asks for less motion, the global kill the
  audit flags; the theme already handles its own, so the rule was narrowed
  to the chrome and to scrolling.
- Impeccable's critique, its design review run as an isolated sub-agent on
  the screenshots (the detector of its second assessment did not run):
  the fixed header covered about 240 of 812 px on a phone and the theme
  revealed it on scrolling, so the header now scrolls away; the result
  tables still showed the theme's zebra stripes, which the plate removes;
  titles sat too close to the header on every page; the search icon was
  pale grey at narrow widths and is ink now; the contents above the body
  on a phone marked a "current" section and mark none now; the footer's
  secondary navigation gained About; the mark grew to 2.25rem. Its finding
  that the construction reads faintly at header size was weighed against
  the restraint of the frame and left to the owner's preview.

**The atlas** (F125; impeccable at 08d5b470, frontend-design at dbd4588f,
diagram-design at 550fd66e), from screenshots of the built path page at
1280, 768, and 375 CSS px:

- Impeccable's adapt playbook and the mobile rule above: the first render
  in Quarto's `column-page` ran under the sticky contents in the margin; the
  contents stay at the top of the page now, and the map's width (1120) was
  cut until it fits the page column at 1280 px without scrolling, while a
  phone scrolls it in its box at full size.
- Impeccable's layout and clarify playbooks: the state line of a
  three-line concept name collided with the name (the node grew to 76
  units), a capstone's state was shortened to "capstone, planned" to stay
  in its box, the view names wrap onto two lines, and on a phone the switch
  comes before the explanation, which was cut to the facts, so the course
  index is one tap away.
- Frontend Design's "visual structure is information": the areas are a
  grid in the curriculum's order, not a geography; the only accents are the
  construction rail of the paths and the cobalt of links; no card shadows,
  no numbering, no eyebrow labels.
- Diagram Design's principles for the illustrations: one system per course
  in a 44-unit box, about nine elements at most, meaning by line and shape
  (no colour-only cue), no text and no number, `aria-hidden` because the
  course title beside it names the area; the geometry is right (the
  pendulum's arc is centred on its pivot, the star sits at a focus of the
  orbit, the oscillator's levels are equally spaced from half a spacing
  above the bottom of a true parabola, the field lines and the streamlines
  are symmetric).
- Diagram Design's "arrows mean something, and the legend says what": three
  edge types, three dash patterns, three end marks, each named in the
  legend; the remove test dropped labels on edges, which the panels and the
  textual equivalent carry. Its rule that an arrow passes behind no element
  it does not connect, raised by the independent review of the first
  render (straight edges crossed the concepts at 1280 px): the edges are
  routed along the gutters at right angles, each on its own track, and the
  gutters were widened for them.

**The home page** (F124; impeccable at 08d5b470, frontend-design at
dbd4588f, pbc-scientific-visualization at a70b5016), from screenshots of
the built home page at 1280, 768, and 375 CSS px:

- Frontend Design's "open with the most characteristic thing in the
  subject's world": the opening is a computed figure of the site's own
  physics, not a hero metric or an illustration; its one memorable move is
  the construction line over the plate, shared with the atlas, and the rest
  stays quiet.
- Impeccable's Persuade mode ("make the offer intelligible, expose a clear
  action, demonstrate something only this product can prove") and its
  layout playbook: the first render stacked the lead and the figure, which
  put the figure below the first screen at 1280 px; the figure now stands
  beside the lead from 992 px, the title runs on one line, the lead was cut
  to four sentences, and the provenance line comes before the numbers, so
  the provenance is in the first screen. The action is the link to the
  atlas, the filled control of the opening.
- Impeccable's craft floor and Frontend Design's refusals: no eyebrow
  labels, no numbered sections, no identical cards for the courses (a
  ruled list), no arrow after a link; the three activities are a sentence,
  not a three-step formula.
- PBC Scientific Visualization: the figure's values come from the verified
  implementation, every axis names its quantity and unit, the two series
  are told apart by panel, shape, and line style as well as colour, the
  caption states the conclusion without computed numbers (they are in the
  note, from the run), the alt text describes the plots, and the status is
  `simulated`. The first draft carried text labels on the poses and a
  legend that covered the path; they moved into the caption and the panel
  titles. The figure was narrowed to 7.2 inches so that its text keeps its
  size on the plate at 1280 px.

**The atlas's controls** (F126; impeccable at 08d5b470, frontend-design at
dbd4588f), from screenshots of the built path page at 1280, 768, and 375
CSS px, with a concept chosen and without:

- Impeccable's operate playbook: native controls only (a select, radio
  buttons, buttons, a disclosure), one vocabulary with the index's filters;
  the selection's states (current, related, faded) standardised and used
  for nothing else; the vermilion kept for the current position, as in the
  targeted panel; no modal: the chosen concept's panel is inline and docked.
- Impeccable's adapt playbook: the first render docked the panel at 45 % of
  the screen and hid the very marks a choice shows; it is a third of the
  screen now, with the explanation beside the facts from the tablet width,
  and the page scrolls so that the chosen box stays above it. On a phone
  the strip stacked into a tall column; the four "Show" choices sit in two
  columns and the zoom buttons on one row now, and the map opens on one
  region at its natural size (the whole map is one choice away), with its
  ordinary list below.
- Impeccable's craft floor: zoom is named in words, not by Unicode glyphs;
  a faded concept keeps a muted name on a surface plate instead of an
  opacity, so its text keeps its contrast; the zoom level uses tabular
  numerals; the select's focus ring is the site's cobalt ring.
- Impeccable's animate playbook and the Issue: no motion at all, so the
  reduced-motion rule holds by construction.
- Frontend Design's "spend your boldness in one place": the map stays the
  one memorable thing; the controls are a quiet strip on paper, with no
  card, no shadow, no eyebrow label, and copy that names the action ("Zoom
  in", "Show all", "Close").

The automated detector of Impeccable did not run and will not: the project
runs none of a skill's scripts (ADR 019).

**The home page, the visual revision** (F124, the owner's decisions of
2026-10-21; the same skills and revisions), from screenshots at 1280, 768,
and 375 CSS px:

- Frontend Design's "spend your boldness in one place" and Impeccable's
  Persuade mode: the double pendulum became the dominant visual (one square
  panel, both bobs' paths, the lead in a narrow column beside it), and the
  one contrasting move further down is the dark tsunami section; the rest
  stays on paper. The first version's two-panel figure and the provenance
  in the first screen gave way to a concise caption and a closed native
  disclosure.
- Impeccable's layout playbook ("repeated cards are genuinely equivalent?"):
  the eight courses are not eight equal rows any more: three featured with
  the atlas's illustrations, five in a compact row; at 768 px the featured
  grid broke two and one, and was fixed to three columns from 768 px. The
  method paths are a second layer on the surface, not a ninth to twelfth
  course.
- Impeccable's craft floor: the "planned" outline stretched across the
  compact grid cell in the first render and was set to its own width; no
  eyebrow above "Model a wave. Understand a coastline."; the night tokens
  are checked for contrast like the others.
- PBC Scientific Visualization: the two paths are told apart by width and a
  direct label at each bob's start as well as by colour; the axes keep
  their quantities and units; the energy axis says it is dimensionless
  (review 01, MIN1); the tsunami drawing is interface artwork, labelled as
  such, without axes, scales, or numbers. Its first render filled the land
  and showed a hard rectangle at the drawing's edge; the land is now only
  the coastline.


**The reading column on every lesson and the capstone page** (F127, part
1; impeccable at 08d5b470, frontend-design at dbd4588f), from screenshots
of the built pages at 1280, 768, and 375 CSS px (the five capstones, the
pilot, a format-1 lesson, a Lean lesson, the clip viewer, the waveform
comparator, a measured-data lab, a long agents lesson, a quantum lesson
with display equations, and the sample page) in Chromium:

- Frontend Design's "spend your boldness in one place" and Impeccable's
  Read mode ("the world owns the frame and serves the column"): the
  capstone's one move is the night ground of the frame (the opening, and
  the frame of a figure's plate); the prose, the captions, the header, and
  the instructions stay on the paper. No eyebrow above the title: the kind
  line stands below the description, as a colophon, in sentence case.
- Impeccable's layout playbook (one continuous reading order): the first
  design put the kind line inside the header's box, where it would have
  been a navy strip of the measure's width under an opening of the main
  column's width; it stands before the box now and joins the opening at
  its width, with an inset hairline in `night-line` as the construction
  line on the dark ground.
- Impeccable's adapt playbook: at 375 px the first render set the title at
  the desktop's 2.25rem inside the band's padding, six lines for a short
  title; it scales from 2rem now, and the band's padding steps down below
  576 px. The figure's navy frame took 48 px of a 318 px column on a phone;
  below 576 px it is 4 px with the plate's usual margin.
- Impeccable's craft floor ("read the computed values"): Quarto's title
  block zeroes the title's bottom margin and the description's top margin
  with stronger selectors, so the description touched the title; the space
  is set on the title with a selector that outweighs Quarto's.
- The sample's title was first an `h3`: it took Quarto's heading opacity
  and a section anchor in cobalt on the navy; it is a paragraph now, so
  the sample adds no heading and no link on the dark ground.

The automated detector of Impeccable did not run (ADR 019).

**The supporting pages, the phone layout, and wide tables** (F127, part
2; impeccable at 08d5b470, frontend-design at dbd4588f), from screenshots
at 1280, 768, and 375 CSS px in Chromium of Home, the atlas, two
introductions, the lesson types of part 1, the seven capstones, and the
eight supporting pages:

- Impeccable's adapt playbook ("progressive disclosure", "prioritise
  primary content"; adaptation is not scaling): on a phone the lesson
  header was two screens of metadata before the first sentence. The CSS
  sets the short rows as term and value on one line; the outcomes, which
  the reader needs before starting, stay whole. Leaving Previous and Next
  to the pager by hiding them on a phone was tried and dropped: the
  no-script check rightly rejects text a phone does not show. The CSS
  gains 12 to 195 px; the larger remedies (the outcomes behind a
  disclosure, the completion box moved) change F174's header and are the
  owner's to decide.
- Impeccable's craft floor ("browser surfaces": the scrollbars) and Read
  mode (tables "in the standard forms readers already know"): an overlay
  scrollbar shows only while scrolling, so a wide table gave no sign that
  it continued. The shade at the edge is the box's own background, set
  in ink over the box's ground, with no colour and no motion.
- Frontend Design's "structural devices encode information": the shade
  appears only where more content waits and vanishes at the end, so it
  says something; a box that fits shows none.
- Impeccable's harden playbook (real content at every width): the evidence
  map's 124 sections made the contents box 778 px tall on a phone, and its
  claims broke inside words; the box scrolls inside at 14rem, and table
  links wrap between words.

The automated detector of Impeccable did not run (ADR 019).

**The mobile presentation** (Issues #720, #719, and #730; impeccable at
08d5b470, frontend-design at dbd4588f), from screenshots at 375 and 1280 CSS
px in Chromium of lessons, capstones, introductions, and supporting pages,
before and after:

- Impeccable's adapt playbook ("progressive disclosure", "prioritise primary
  content"): the contents and the outcomes, about a screen together, are one
  line each on a phone and open on a tap. Both are native disclosures, and
  the order is title, contents, facts, text.
- Impeccable's distill playbook ("reduce scope", "clear hierarchy"): the
  header's facts are reference, not reading, so they take the small size and
  tight lines there; no row and no word is removed.
- Impeccable's craft floor ("verify by looking at the render"): the first
  version of the closed contents line was in the page and passed the
  measurements, and the theme hid it; the screenshot showed that it was
  missing.
- Frontend Design's "structural devices encode information": the cue has to
  belong to its box, so its covers take the box's ground instead of one
  fixed colour, which showed as a pale strip on a listing in a "Not
  verified" box.

The automated detector of Impeccable did not run (ADR 019).
