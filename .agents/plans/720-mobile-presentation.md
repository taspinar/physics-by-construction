# Plan: the mobile presentation of lessons and introductions (Issues #720, #719, #730)

Source: the owner's combined task on Issue #720 (2026-12-23), with the
acceptance criteria of #719 and #730. A presentation change of every page:
no lesson, introduction, number, figure, or claim changes, and the F160
register is left to the supervisor.

**Level 3**, by assessment: the markup of the lesson header changes in the
built page (the Issue names it Level 3). The paths alone give Level 2.

## Visual deliverables

Skills: impeccable@08d5b470, frontend-design@dbd4588f
Skills: none (teaching: no lesson's sequence, explanation, exercise, or displayed code changes)

- **Page and layout** (the phone layout of every page with contents, the
  lesson header, the head of an introduction, the scroll cue). Expected
  artifact: before-and-after screenshots at 375 and 1280 CSS px of the cases
  the Issue lists. Validation: the built-site checks unchanged, and the new
  tests below. Accessible fallback: native `<details>`; the contents open
  without a script, the outcomes stand open without one.
- No scientific figure, diagram, or animation.

## Decisions

1. **One post-render script**, `site/reading.py`, like `site/navigation.py`:
   it rewrites finished pages, so no lesson runs again, the header's Markdown
   and its unit tests stay as they are, and the script can be tried on the CI
   site of `main`.
2. **"On this page" on a phone** (point 1): a second list of the top sections
   in a closed `<details>` after the title. Moving the one list would need a
   script and a layout shift. On a lesson it stands inside the header's cell,
   above the header, since the first block of the content must hold the
   lesson header (`tests/e2e/test_learning_path.py`), and on a capstone the
   kind line in that cell continues the title. The cell's theme box cut the
   control's focus ring off, so it cuts off nothing there (review 04, M1).
3. **Compact facts** (point 2): below 576 CSS px the header takes the small
   size, lines of 1.4, and all six rows side by side.
4. **"What you'll learn"** (point 3): a `<details open>` that
   `site/learner/outcomes.js` closes on a phone before the first paint. Its
   summary holds "5 outcomes" as text (review 01, M3). The control exists on
   a phone only: at other widths the script hides the summary, so a screen
   reader meets no disclosure either (review 06, M2). Without scripts it has
   no box there (`display: contents`) and so no focus, and its text stays
   rendered but clipped, as the header's short name does, since the no-script
   check rightly rejects text a width hides.
5. **The completion button** (point 4): at the end of the lesson, directly
   before Previous and Next, with "What to do next" (the owner's decision of
   2026-12-23, option a below:
   https://github.com/taspinar/physics-by-construction/issues/720#issuecomment-7975089596).
   The post-render step that writes the pager
   (`pbc.authoring.context`, F174) writes their places too; the header keeps
   only the data and the script. Their text, ids, and script do not change, so
   the saved state and the atlas are as they were.
6. **An introduction without an illustration** (point 5): one column.
7. **The scroll cue** (#719): the covers read `--scroll-ground`, which each
   container with a ground of its own sets. Excerpt selections and printed
   output get the cue.
   The right cover reaches one pixel over the edge: a box of a fractional width
   that fits showed a hairline of the shade, on `main` too.
8. **Punctuation after inline mathematics** (#730): a span that does not wrap
   around the equation and the punctuation directly after it. Where the tag of
   an inline element stands between them, the span takes the whole element
   (whose text still wraps), and an equation inside it has a span of its own
   (review 02, M1).
9. **The clipped Source link** (added by the supervisor on 2026-12-23): a link
   alone in its cell, under printed output, a table, or a figure, stands in the
   theme's `overflow: auto` box, which cuts off what the link's negative margin
   pulls above it. Such a box holds nothing that scrolls, so it no longer
   clips: one rule. It cut off 326 links on `main`: "Figure source" under
   figures, and "Source" under tables and printed output.

## The completion button: the options, and the owner's choice of a

Before this change the box "You have not marked this lesson as completed" stood
between the header and the first paragraph: 190 px at 375 CSS px, 135 px at 1280.

- **a. At the end of the lesson, before Previous and Next** (recommended).
  The reader marks a lesson when it is finished, and the text starts about
  190 px earlier on a phone. The box is then out of sight at the start, so a
  returning reader sees the state in the atlas and at the end only.
- **b. At the end, with one line of state in the header once the lesson is
  completed.** Keeps the state in view for a returning reader; one more
  element to keep in step.
- **c. Where it is.** No change; the box stays the largest block between the
  header and the text.

"What to do next" (shown with saved progress) moves with the box.

## Outside this change

- The register row RESEARCH-P2-G3 (small labels in wide, short diagrams on a
  phone) needs new figures; it is named for the owner. FLUIDS-G8 is routed to
  this Issue in the same way.
- The register rows of #719 that also ask for wrapped or shorter printed
  output or wider listings (SA2-10.1, SA5-10.1, REASON-P1-G5, WAVES-G2,
  LEAN-G3) get the cue only: the other remedies change a lesson or the
  listing's display.
- The site has one light palette (`docs/atelier.md`); a dark colour scheme of
  the reader's system changes nothing, which the screenshots show.

## Tests

- `tests/unit/test_reading.py`: the three rewrites, their limits, and
  that a second run changes nothing.
- `tests/e2e/test_reading_layout.py`: on every page at 375 and 1280 CSS px,
  each box that scrolls shows a cue in the colour of its ground and no
  equation is split from its punctuation; the contents and the outcomes by
  keyboard, with and without scripts; the head of the Lean introduction.
- The same file: the cell around the contents changes nothing, on a lesson and
  a capstone: their place, whole focus rings, the order of the keyboard, and on
  the lesson the same picture as directly in the page.
- The same file: no Source link is cut off, on every page at both widths; the
  progress stands right before Previous and Next, by keyboard and in the HTML
  of every lesson.
- One existing test changes: `tests/unit/test_progress.py` held the place of
  the suggestions to the header's markup; it now holds both places to the
  lesson's end and out of the header and the path page. The test of the page's
  end (`tests/unit/test_lesson_header.py`) also asserts the progress there.

## Steps

1. The script, the style sheet, the browser script.
2. The tests, on the CI site of `main` with the script and the styles applied.
3. `docs/atelier.md` and `docs/architecture.md`.
4. Screenshots and measurements for the owner.
5. The completion button at the end of the lesson; the clipped Source link.
