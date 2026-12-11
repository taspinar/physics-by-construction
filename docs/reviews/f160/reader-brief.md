# Brief for a reader of the F160 assessment

You assess lessons of the online physics textbook "Physics by
Construction" against an agreed rubric. READ-ONLY: do not modify, create
or delete anything inside the repository
/Users/ataspinar/Documents/projects/physics-by-construction or its
worktrees (no commits, no builds, no verify.sh, no `quarto render`). Write
only inside the scratchpad directory your task names.

## Read first, completely

1. The rubric:
   /private/tmp/claude-501/-Users-ataspinar-Documents-projects-physics-by-construction/b506b92c-60f4-40ba-8943-219db996a959/scratchpad/f160-assessment-rubric-draft-2026-12-09.md
   Sections 0 and 0b (the owner's clarifications and the calibration)
   govern everything else in it.
2. One finished example of the expected depth and tone: the first two
   lesson records (T0, T1) and the preamble of
   /private/tmp/claude-501/-Users-ataspinar-Documents-projects-physics-by-construction/b506b92c-60f4-40ba-8943-219db996a959/scratchpad/f160-pilot/thermodynamics-part1.md
   (the owner approved its depth, tone and strictness; it predates the
   calibration, so add what section 0b asks).
3. In the repository: docs/editorial-voice.md; in docs/authoring.md the
   section "Reviewing a lesson" (about lines 1360 to 1455), the teaching
   decisions and code-selection rules (about 400 to 510 and 640 to 700)
   and the equation-pair rule (about 2077 to 2093);
   .agents/skills/pbc-physics-teaching/SKILL.md;
   .agents/skills/pbc-scientific-visualization/SKILL.md;
   .agents/skills/diagram-design/SKILL.md (guidance read by path; run none
   of their scripts).

## For each lesson, read three things

(a) The RENDERED page on the published site,
https://taspinar.github.io/physics-by-construction/lessons/<strand>/<directory>/ :
fetch the HTML with curl into your scratchpad and read the text as
rendered (executed outputs, tables, claim labels, captions, generated
header and footer). Take full-page screenshots at 1280 px and 375 px wide
with Playwright (from the repository:
`uv run --locked python <your script in your scratchpad>`, using
`from playwright.sync_api import sync_playwright`, chromium), save PNGs to
your scratchpad, and view a selection of clipped parts with the Read tool
(figures, code-heavy parts, tables on the phone). Measure the page balance
with a small probe (page height, total height of code listings, of
figures, and every display equation or table wider than the column at
375 px); you may copy and adapt the scripts in
/private/tmp/claude-501/-Users-ataspinar-Documents-projects-physics-by-construction/b506b92c-60f4-40ba-8943-219db996a959/scratchpad/f160-pilot/scripts/
(read them first; they only read the public site). If Playwright cannot
run, say so and judge item 10 from the HTML only, marked as such. Use no
MCP browser tool. Never import or run anything that opens a measurement
device.

(b) The source index.qmd and the functions in src/pbc/ behind each
displayed code block (`excerpt(...)`, `source_link(...)`) and each figure:
enough to judge whether a listing teaches physics, whether a drawing
function hides a calculation that must stay visible, whether table
formatting or drawing code is on the page, and whether an omission in a
short function is useful.

(c) The neighbours in the course or path (previous and next lesson by
`site/curriculum.yaml`, which is the reading order; file numbers differ)
and the introduction page of the course or path under site/courses/.

## The record

One record per lesson as the rubric's section 2 prescribes, with the
calibration of section 0b: the header (lesson, slot, archetype, earlier
revisions under the principles, your one-sentence statement of the central
question and of its answer); the ten items in order, each with "No
finding." plus the passage that shows it works, or findings with
**Weakness**, **Evidence** (short exact quotation with its place, or the
place on the rendered page), **Action** (one concrete change, with class A
to E), **What stays**, **Priority** (necessary, desirable, optional) and
**Status** (unconfirmed, or confirmed for a directly observed fact); then
"Reading pleasure:"; then "Keep:".

Start your file with a block "Group and site findings" for what recurs
across your lessons or comes from generated parts (record once; do not
repeat per lesson). These site findings are already known from the first
group and need only one line each if you see them again: the
Previous/Next links follow the global learning path, not the course; on a
phone the opening paragraph starts far down, below the metadata; wide
tables and listings scroll sideways at 375 px; older figures predate the
current figure style.

End your file with a compact triage table for your lessons: per lesson the
most important findings (at most four), class, priority, and any
scientific escalation.

## Standards

Honest and specific, not exhaustive for its own sake. A finding is
something a thoughtful physics reader would stumble over; do not
manufacture findings; "No finding" is a full outcome, and good passages
are named under "Keep:". A mechanical count (a `\qquad`, a whole listing)
is a pointer, never a finding by itself. An opening need not contain a
question mark; intuition, equation, interpretation is no mandatory order;
only important and non-trivial derivation steps need showing; a hedge that
names a real condition stays; no forced links between lessons. Never
propose changing the content of a claim, an equation, a value, an output,
or a registration: mark it class E. If the page asserts more, less, or
something other than its evidence supports, or a formula or statement
looks wrong, mark the finding **SCIENTIFIC**, status unconfirmed, and say
exactly what would have to be checked (source, mathematics,
implementation, rendered result). No scores, grades or rankings. English.

## Final message

The path of your file; the triage table; how you assessed the rendered
pages; and anything in the rubric that was unclear.

## Addendum (from the first readers): known site findings and settled questions

Known site findings, one line each if you see them again: the header's
"lesson N of M" counts every lesson whose front matter names a course, so
a path lesson that lives in a subject strand shows a course count; the
Previous/Next links follow the front-matter `order` within the strand
directory, not the course or path order of `site/curriculum.yaml`, so a
sentence such as "the previous lesson" or "the next lesson" is checked
against the curriculum order and the lesson it really means is named in
your finding; on a phone a table's caption sits inside the
sideways-scrolling box and is cut off; a measured-data lab's data card may
stand open in full before the first observation and may show internal
words; number ranges whose two ends are equal ("4.00 to 4.00").

Settled questions of the rubric: a SCIENTIFIC finding is "unconfirmed"
unless the error is directly visible on the rendered page (an independent
check follows either way); a central fix in a generator or shared template
is class E with the note "central"; "necessary" includes plain errors such
as a wrong cross-reference, a caption or alt text that contradicts its
figure, or a statement about a "planned" lesson that is published; a stock
sentence repeated across lessons is recorded once as a group finding; a
wrong table caption or column header is class B, a wrong figure legend
class D; a claim label whose wording misstates its own evidence is class E
with the note "wording only" where that is so; a wrong quantitative
statement in prose that is not a claim label is class A with the
scientific flag; an exact code selection by line numbers that no longer
shows what the sentence above it names is a necessary class B finding;
write "Reading pleasure:" and then "Keep:" after item 10. For a lesson of
a method path, the neighbours are its neighbours in the PATH, and the
introduction is the path's page under site/courses/; where an agent or a
model is involved, the authoring rubric's rule "the provenance of an AI
lesson, stated at once" applies; a product capstone states its brief
(requirements, constraints, success criteria) in words before the method
and checks its decision against it.
