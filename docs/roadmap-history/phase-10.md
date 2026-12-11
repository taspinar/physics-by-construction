# Roadmap history: Phase 10 — The textbook layer (change cycle `textbook-layer`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 11262 to 11964.
## Phase 10 — The textbook layer (change cycle `textbook-layer`)

Every feature in this phase comes from `docs/changes/textbook-layer.md`
(2026-11-03) and the requirements re-approved with it on 2026-11-04
(decision 43, with the amendment notes on decisions 40 and 41). The change
is content and presentation inside ADR 018 and ADR 021; it takes no new
ADR, and ADR 021 decision 4 carries a dated amendment note for the hero
image and the copy of Home. `docs/architecture.md`, "The textbook layer",
describes the sources, the generator, and the pages. What the features
inherit without repeating it: the invariants of the architecture (I35
added by this cycle), the risk levels of ADR 020, the verification tiers
of ADR 017 decision 7, the three-part rendered review of ADR 018 decision
6, the asset classes and the provenance register of ADR 021, and the
skills contract of ADR 019.

Rules of this phase:

- **Order.** This planning; then F156, after F136 is merged and never in
  flight with it (the owner's decision of 2026-11-04, "State at the change
  cycle `textbook-layer`"); then F157; then F158, with the hero last. The
  batches F159, F161, and F162 follow F156, each when its courses are
  content-stable, in any order; F163 follows F136 and the capstones of its
  three paths. F160 is last. F115 and F116 run on their own course.
- **One writer of the shared files.** F156, F157, and F158 change
  `pbc.authoring`, the atlas page, and the shared CSS; they are never in
  flight with each other, with F136, or with another feature that writes
  `pbc.authoring` or `site/atlas.yaml` (F127 included); whichever starts
  second starts after the first is merged.
- **Nothing scientific changes.** No equation, computed value, verified
  output, unit, reference key, or claim of a lesson changes in F156 to
  F158; the batch features and F160 change a lesson only as their blocks
  say, and a changed published claim is the "changed scientific claim"
  trigger of ADR 020 (Level 3). The curriculum file, the lesson addresses,
  identifiers, and order, the learner state, and every bookmark and anchor
  stay as they are.
- **Prose only in the new sources** (I35). An introduction file, the
  journey file, and the Home copy file hold prose and references; the
  lessons, counts, prerequisites, the capstone, and published or planned
  state come from the curriculum file and the front matter. A reference
  that does not resolve fails the build; a planned lesson is never a link
  and never counted.
- **Introductions stay true.** A later feature that adds, moves, retitles,
  or removes a lesson of a sequence that has an introduction re-reads the
  introduction's prose and corrects, in the same pull request, a sentence
  that no longer holds; the lists and counts follow by themselves.
- **No boilerplate.** Transitions between lessons are written only in a
  new or revised lesson, never as one paragraph added to every page; no
  feature rewrites the published lessons (the audit's per-lesson
  suggestions are hypotheses, not defects).
- **Content-stable.** A sequence is content-stable for its introduction
  when no lesson feature of it is open or in flight and the owner confirms
  on the batch's Issue that its lesson order and its capstone are settled;
  planned slots may remain, and are shown as planned.
- **Verification tier.** F156, F157, and F158 change shared inputs and are
  full runs. A batch feature changes the lesson headers of its sequences
  (they gain their link), so it runs at least `--base`, and the full run
  when the targeted run reports it.

### F156 — Course introductions: the source, the generator, and the pilot on Classical mechanics and the law-discovery path

**Source.** Change request "What I want", item 1, "Decisions already
taken" (F127 split, the phases), "The features" (F156), and "Open for the
planning" 1 and 2; requirements decision 43, "UX expectations" ("Shared
templates", "Course atlas"), "Data and persistence"; ADR 018 decision 3
and ADR 021 decision 3, which it extends without changing their rules.

**Problem.** The site reads as a collection of lessons: no page says why a
course or a method path matters, why its lessons come in their order, or
how its capstone completes it. The course openings that F127 would have
built were a lesson list with an illustration, not that narrative.

**Goal.** One validated source per sequence for the editorial text of an
introduction, a generator that writes the introduction page from it and
from the curriculum file and the front matter, and two introductions that
set the standard: Classical mechanics and the law-discovery method path,
as F136 leaves it.

**User-visible outcome.** From the atlas panel of Classical mechanics and
of the law-discovery path, and from the header of each of their lessons,
a reader opens an introduction that reads like the first chapter of a
textbook: why the subject matters, its central questions, what the reader
learns, why the lessons come in this order, which method is used and why,
the capstone as the culmination, what comes next, and the prerequisites as
links, followed by the sequence's lessons as the atlas shows them.

**In scope.**

- **The address** (the change request's open point 1, decided here): the
  flat form `/courses/<sequence-id>/`, one page per course or method path
  that has an introduction, from the sequence identifiers of the curriculum
  file (unique across courses and paths, which the reader checks). No
  existing address changes and no page exists for a sequence without an
  introduction file.
- **The source**: one data file per sequence, site/introductions/<sequence-id>.yaml
  beside the atlas manifest, read and validated by a new module
  `pbc.authoring.introductions` through the validated reader the other
  sources use. It holds the sections of decision 43 as prose (inline
  Markdown only) and references (to a sequence, a slot, or a glossary term,
  in a syntax the plan fixes); no lesson list, title, count, prerequisite,
  outcome, capstone identity, or publication state; any other field is an
  error.
- **The generator**: the introduction page, from a thin page source per
  introduced sequence that calls the generator, as Home does (a test keeps
  the page sources and the data files one to one), with the sequence's
  title, its atlas illustration (interface artwork already registered; no
  new artwork), the editorial sections, the prerequisites from outside the
  sequence derived from the front matter of its lessons as links, and the
  lesson list with the published and planned counts and the capstone as
  the atlas derives them; a planned lesson is shown with its label and
  working title, never as a link, never counted.
- **The links**: the atlas panel of a sequence with an introduction links
  to it; a lesson's header links the name of its sequence to the
  introduction when one exists (the lesson template is a shared input). No
  card, panel row, anchor, or address module of F133 changes.
- **The pages**: complete without scripts, readable at 320 CSS px, in the
  site's search index (`site/search-index.py`), within the payload budget,
  and with the shared header and footer; no new script, storage, or
  request; `progress.js` and the recommendations unchanged.
- **The pilot text**: the two introduction files, written to the
  editorial rules below, with independent scientific review by a
  different model as for a lesson feature, and the owner's approval of
  the two as the standard the batches follow, recorded on the Issue.
- **The editorial rules for pages that are not lessons**: a short section
  of `docs/editorial-voice.md` (the editorial guide of F114) on the voice
  of an introduction, the atlas's journey, About, and Home: what such a
  page may claim, how it refers to lessons and evidence, and that it
  never repeats a lesson list by hand.
- **The tests**, written to fail first: an unresolved reference, an extra
  field, a lesson list or count in a data file, a page source without its
  data file and the reverse, a planned lesson linked or counted, a missing
  link from the atlas panel or the lesson header, the page absent from the
  search index, a script required to read the page; the existing tests of
  the atlas, the lesson header, and the learner state pass unchanged or
  are replaced by equivalent ones with the reason recorded.

**Out of scope.** The introductions of the other sequences (F159, F161,
F162, F163); the atlas's journey and About (F157); Home (F158); any change
to a lesson's prose, numbers, figures, or claims; new artwork; a course
route under the lesson tree; a progress mark on the introduction page;
F127's reading column.

**Dependencies.** This planning; F136 merged and never in flight with it;
F135 (merged; the lesson template it changed); F133 (the atlas panel and
the sequence illustrations); F64 and F62 (the curriculum reader and the
path); F42 (the glossary terms an introduction may reference). Not F115.

**Visual deliverables and skills.** Page and layout (the introduction
page template): the expected artifact is the rendered pilot pages at
desktop and phone widths; validation is the rendered review and the tests
above; the accessible fallback is the page itself without scripts, and
the illustration's alternative text from its register entry. Interface
artwork: the sequence's registered atlas illustration, reused, no new
image. Skills: impeccable, frontend-design.

**Acceptance criteria.**

1. Classical mechanics and the law-discovery path each have an
   introduction at `/courses/<sequence-id>/` with every section of
   decision 43, generated from its data file and from the curriculum file
   and the front matter; no second lesson list exists, shown by the data
   file validation.
2. The atlas panel and the header of each lesson of the two sequences
   link to the introduction; no sequence without an introduction shows a
   link; every lesson address, anchor, bookmark, and the learner state are
   unchanged, shown by the test over the previous addresses and the F13,
   F14, and F133 tests.
3. A reference that does not resolve, an extra field, a lesson list or
   count in a data file, and a page source without its data file each
   fail the build, with a failing test per case written before the
   change; a planned lesson is shown but not linked and not counted.
4. The pages are complete without scripts, pass the accessibility scan,
   the keyboard pass, the reflow at 320 CSS px, and the payload check, and
   are found by the site search.
5. The editorial guide has its section on pages that are not lessons; the
   pilot text has its independent scientific review with every finding
   dispositioned, and the owner's approval of the two introductions as
   the standard is recorded on the Issue (`owner_approval`).
6. The rendered review has its three parts for the two pages; the full
   verification run passes with no check weakened; the build is
   deterministic.

**Risk.** Medium (Level 2; Level 3 if an existing assertion of the atlas,
lesson-header, or learner-state tests changes). A new shared generator
and a change of the lesson template; nothing scientific changes.

**Detailed implementation plan expected.** Yes.

### F157 — The learning journey: the Course Atlas introduction and About

**Note of Issue #483 (2026-11-11).** The owner's redesign of the Course
Atlas removes the journey's disclosure from the atlas: the atlas opens
with the owner's own two paragraphs (`pbc.authoring.atlas`), About keeps
the Part A and Part B text from `site/journey.yaml`, and the file's other
sections (background, routes, capstones, the three kinds of evidence) are
validated as before and shown on no page; "How we verify the science"
explains the kinds of evidence. The source, its rules, and About stand as
delivered.

**Source.** Change request "What I want", items 2 and 3, "The features"
(F157), and "Open for the planning" 2; requirements decision 43, "UX
expectations" ("Course atlas", "Site navigation": About), "Data and
persistence"; I23 for the attribution.

**Problem.** The atlas opens with twelve cards and no account of how they
form one journey; About describes the site but not its mission and
philosophy, and the Part A and Part B text is written separately where it
appears.

**Goal.** One source for the Part A and Part B text of the learning
journey, used by the Course Atlas, which opens with it, and by About,
which explains the mission and the philosophy and leaves how results are
verified to "How we verify the science".

**User-visible outcome.** The Course Atlas opens, before the cards, with
the journey from computational physics to AI-supported scientific
investigation: how Part A leads to Part B, the expected background, that
a route needs only its stated prerequisites, how a capstone fits, and the
difference between numerical evidence, empirical evidence, and formal
proof. About states the mission and the educational philosophy, describes
Part A and Part B in the same words, keeps the attribution, and links to
"How we verify the science".

**In scope.**

- **The source** (the change request's open point 2, decided here): one
  file site/journey.yaml beside the atlas manifest, read and validated
  by `pbc.authoring` like it (prose and references only, any other field
  an error, every reference resolving; no lesson list, count, or state).
- **The atlas introduction**: the journey before the cards, from the
  source; the cards, panels, anchors, address module, learner state, and
  recommendations of F133 unchanged; the introduction never states that an
  AI result is a discovery, and states which kind of evidence each part
  produces.
- **About**: the mission and the educational philosophy; the Part A and
  Part B text from the source; the attribution to JIDAI and Ahmet Taspinar
  as the canonical description of I23 (the F57 check passes); a reference
  to "How we verify the science" in place of any repetition of how
  results are verified; every existing anchor of About kept.
- **The tests**: the same journey text on both pages from the one source;
  the source's validation; the atlas's existing tests; the identity check;
  the anchors of About.

**Out of scope.** Home (F158); the introductions (F156 and the batches);
a change of the atlas's cards or of "How we verify the science"; new
artwork.

**Dependencies.** F156 (the editorial rules for pages that are not
lessons, and the shared generator conventions); F133 (the atlas); F132
(About and the navigation); F57 (the identity text and its check).

**Visual deliverables and skills.** Page and layout (the atlas's opening
section and About): expected artifact the rendered pages; validation the
rendered review and the tests; accessible fallback the pages without
scripts. No new artwork. Skills: impeccable, frontend-design.

**Acceptance criteria.**

1. The Course Atlas offers the learning journey before the cards,
   behind a native disclosure that is closed at load and whose summary
   line is always visible; opened, it covers the five points of
   decision 43, from site/journey.yaml; the cards, panels, anchors, and
   learner state are unchanged, shown by the F133, F13, and F14 tests.
2. About carries the mission, the philosophy, the Part A and Part B text
   from the same source (shown by a test), the attribution unchanged
   (the F57 check), and a link to "How we verify the science" instead of
   its own account of verification; every existing anchor of About
   resolves.
3. The journey source is validated like the atlas manifest, with a
   failing test per rule written before the change.
4. No sentence on either page presents an AI result as a discovery, and
   the three kinds of evidence are distinguished: checked by the review
   and recorded in the completion evidence.
5. The accessibility scan, the keyboard pass, the reflow at 320 CSS px,
   and the payload hold on both pages; the rendered review has its three
   parts; the full verification run passes; the build is deterministic.

**Risk.** Medium (Level 2; Level 3 if an existing assertion changes).

**Detailed implementation plan expected.** Yes, short.

### F158 — Home: orientation, the hero image from four Part A illustrations, and the first step

**Source.** Change request "What I want", item 4, "Decisions already
taken" (hero, start learning), and "The features" (F158); requirements
decision 43, "UX expectations" ("Home page", "Site navigation"), the
amendment notes on decisions 40 and 41, and the non-goals (no measurement
of which hero works better); ADR 021 decision 4 as amended.

**Note of round 2 (the owner's critique of the rendered Home, 2026-11-10,
Issue #462).** Three decisions of this block change for what the feature
delivers, as the owner decided on the Issue: (1) the hero text is one
fixed headline ("The universe has no obligation to fit the limits of human
intelligence.") and one fixed subtext, the owner's words, the same with and
without scripts and after a reload; the eight pairs of F134 and the `hero`
parameter that forced one are gone, and the pairs stay in the hero data file
as an unused editorial reference (ADR 021 decision 4, the round 2 note);
(2) below 640 CSS px the shared header is one line, the mark, the initials
"PBC" (the full name stays the home link's accessible name), the search
control, and a menu toggle, and its four items are in a native menu that
works without a script and is closed at load with one (ADR 021 decision 5,
the round 2 note); the F132 header test is unchanged, and the keyboard and
navigation checks of the built site open the menu; (3) at 390 by 844 a
substantial, recognisable part of the hero image is above the fold, at
least 40 % of its height (measured whole on the render), instead of "its
top on the screen"; at 360 by 640 and 320 by 568 the primary action ends at
least 24 px above the fold. The rest of the block stands; "the headline
pair" below reads as the fixed text.

**Correction of round 2 (the owner, 2026-11-10, Issue #462).** The fixed
subtext is the owner's second text ("Explore physics by building models,
testing predictions against real data, and discovering what AI might make
possible."). At 200 % text on a narrow column the headline is lowered by
size, never by breaking a word inside: it is at most 17.5 % of its
column's width (about 37 px at 320 and 44 px at 360 CSS px at 200 %;
unchanged at normal text). The reflow test's floor of 28 px times the text
scale, which blocked this, is replaced for 200 % text by assertions that no
word of the headline or the subtext is broken inside, that the headline is
still enlarged (at least 1.35 times its normal size, 1.2 at 320 px, where
the column holds the longest word at 1.27 at most), with no overlap and no
horizontal overflow; the floor stands at normal text.

**Follow-up after the merge: the owner's copy of 2026-11-11 (Issue #481,
Home: copy and structure).** The owner fixed the text of Home: a new hero
subtext ("Explore physics by building simulations, working with
experimental data, and investigating how AI could help us understand the
physical world."), and the sections "What is Physics by Construction?"
(the introduction without the canonical attribution, which About and the
footer keep), "Build. Experiment. Understand.", "From computational
physics to artificial intelligence" (Part A, Part B, and the transition
"First understand the physics. Then challenge the AI.", each from the Home
copy file, in place of the journey text), and "How we verify what we
teach", the quietest. The example lesson per part of this block is
withdrawn: Home shows none, and after Part A it names the eight course
subjects from the curriculum, a planned course marked as planned. The word
"discover" has no rule on Home, which is not part of the curriculum (the
owner's decision of 2026-11-11 on Issue #481).
ADR 021 decision 4 (the amendment of 2026-11-11) and the requirements'
"Home page" record it; the rest of this block stands.

**Follow-up after the merge: the owner's decision of 2026-11-11 (Issue
#482, Home: the hero as one large fluid-dynamics illustration).** The hero
image of this block (four Part A illustrations, one picked at random by
the hero script, the `hero-image` parameter) is replaced by one image, the
vortex street of fluid dynamics, derived from the same registered master
as a mirrored (the flow from right to left), edge-faded 2:1 band at three
widths, in the HTML as one `<img>` with `srcset`, no script in the hero,
exactly one hero file requested per load. From 992 CSS px the image is the
ground of the hero at 78 % of its width and the copy stands over the faint
end of its trail, with the text's contrast measured on the render; below
992 px the copy, the actions, and then the image at the full width of the
column. The hero script and its tests, the per-image tests, and the three
other hero-size files leave (Level 3 by trigger, as this block's risk);
the above-the-fold rule, the reflow and layout tests, the accessibility
scan, the keyboard pass, and the payload check hold. ADR 021 decision 4
(the second amendment of 2026-11-11) and the requirements' "Home page"
record it; criterion 2 of this block reads as history.

**Follow-up after the merge: the owner's request of 2026-11-12 (Issue
#487, Home: the hero image replaced by the double-pendulum illustration,
wider, with a fade on the left).** The vortex street is replaced by the
owner's own illustration (a double pendulum, a dotted trace with a dashed
curve, a ball in a glowing well), registered as a derived raster from the
owner's master by its author and date, with no statement of how it was
made; from 992 CSS px the image runs from the left edge of the content
column to the right edge of the viewport (the column plus its gutter,
1207 px at 1280 against 885 px before), and under the copy it is lifted
toward the paper by what the text's contrast needs, pixel by pixel, so
that the pendulum stays a pale drawing; the edges fade as before. The
tests of the matte, the mirror, the register, the share, and the
requested widths of #482 are replaced (Level 3 by trigger, as before);
the contrast, edge, one-request, stability, above-the-fold, reflow, and
no-script tests hold. ADR 021 decision 4 (the amendment of 2026-11-12)
and the requirements' "Home page" record it.

**Problem.** Home answers what PBC is in three sentences and shows three
example lessons and a capstone chosen by code; a first-time visitor learns
neither how physics is learned here nor how Part A and Part B relate, and
the two-constellation image says little about physics.

**Goal.** Home orients a first-time visitor: identity, educational
philosophy, the curriculum (Part A and Part B), and integrity last, with
no sentence limit; the hero image is one of four Part A illustrations
picked at random; the first step is the same two actions on Home and in
the header.

**User-visible outcome.** A visitor sees the owner's headline and subtext
beside one of four illustrations (the double pendulum, the vortex street,
the hot and cold gas, the exoplanet transit), with the Course Atlas as
the primary action and the first lesson of Part A as the secondary one;
reads what PBC is, how physics is learned here (building models,
predicting, measuring, interpreting), what Part A and Part B teach and how
they relate, and, last, how the results are kept honest.

**In scope.**

- **The copy**: one Home copy file beside the curriculum file
  (site/home.yaml, read and validated by `pbc.authoring.home`), in the
  order identity, educational philosophy, curriculum, integrity, never
  written on the page; "What you can learn" from the journey source of
  F157 with at most one representative published lesson per part, chosen
  by the owner and named in the copy file by slot, resolved and checked
  against the published lessons at build time, or none. The code that
  chooses three examples and a capstone, and its tests, are replaced.
- **The hero image**: four derived WebP files at hero size under
  `site/assets/hero/`, made from the masters of the atlas illustrations of
  mechanics, fluids, thermodynamics, and astrophysics by
  `tools/illustrations/derive_assets.py` (outside the build), each with its
  own register entry carrying its master's origin as recorded (the
  exoplanet transit by its author, with no script), its own alternative
  text, and its own test; the set and its default (the double pendulum)
  in the hero data file, whose schema this feature extends; the owner may
  change the set when this feature starts, recorded on the Issue. The
  masters are not in the repository (ADR 021 decision 2: only the card
  and panel sizes are committed), so the owner supplies the four masters
  before the feature starts, recorded on the Issue, each matched against
  the SHA-256 of its atlas entry in `site/assets/provenance.yaml`; for
  mechanics, fluids, and thermodynamics a master regenerated by its
  registered script may stand in for the owner's copy when its hash
  matches the register or, where the render is not byte-stable across
  library versions, when the comparison of
  `tools/illustrations/regenerate.py` passes, in which case the hero
  entry records the hash of the master used and the Issue says why; the
  exoplanet transit has no script and comes only from the owner's master.
  No hero file is upscaled from an atlas file, and a hero file whose
  master's hash matches neither its atlas entry nor a regeneration the
  check accepted is rejected (the register's hash rule). If the owner
  changes the set, the same conditions hold for the masters of the new
  set. The
  hero script picks one image per visit before the image is requested,
  so that exactly one hero image is loaded; its own query parameter
  (`hero-image`, named in this feature's plan; since round 2 the only
  parameter, the `hero` parameter of the pairs being gone) forces
  one for tests; the default stays in
  the HTML for a page without scripts and for link previews; no storage,
  no request beyond the image, no animation, no measurement. The
  constellation composition and its CSS leave; nothing presents an image
  as a verified result.
- **The first step**: two distinct actions, the Course Atlas (primary on
  Home) and the first lesson of Part A (secondary), with the same
  destinations as the header's Course Atlas link and Start learning
  button; the labels are settled here; the header keeps its four items.
- **The layout**: responsive and content-first as "Home page" states:
  on desktop the identity message and both actions without scrolling; on
  a phone the identity message and the primary action, the secondary
  action allowed just below the fold on small screens; the image never
  weakened (shrunk, cropped, hidden) for a pixel rule: in view at 1280
  by 800, 768 by 1024, and 390 by 844, and on the smallest phones (360
  by 640, 320 by 568) following the actions below the fold, whole and at
  the size it has at 390 wide scaled by the width (the owner's decision
  of 2026-11-10 on Issue #462, option C); the message and the primary
  action in view at 390 by 844, 360 by 640, and 320 by 568, at 320 CSS
  px by tighter spacing on Home and a shorter shared header, with the
  headline at its phone size and every header item kept (the owner's
  decision of 2026-11-10, second part, option a); validated at 1280 by 800, 390
  by 844, 360 by 640, and 320 CSS px wide, and at 200 % text scaling,
  readability and accessibility before any pixel rule.
- **The owner's approval** of the hero on the rendered page, last,
  recorded on the Issue.

**Out of scope.** Animation (a new headline or subtext was out of scope
until round 2, which fixed the owner's new subtext and the first headline); the interactive pendulum (F128); a measurement of
which image works better; a new illustration; a change of the atlas or of
About beyond F157.

**Dependencies.** F157 (the journey source); F134 (Home and the hero
script it changes); F132 (the header); F133 (the atlas illustrations and
their register entries); through F156, F136 (Home's counts and
capstone choice after the Part B re-slotting). Pre-start condition: the
owner's four masters of the hero illustrations, supplied as "The hero
image" states and recorded on the Issue; the feature does not start, and
the hero is not derived from the committed atlas files, without them.

**Visual deliverables and skills.** Page and layout (Home and its hero):
expected artifact the rendered Home at the sizes above, with each forced
image; validation the rendered review, the layout tests, the payload
check, and the owner's approval; accessible fallback the default image
and copy without scripts, and each image's alternative text. Interface
artwork: four derived files from existing masters, accepted by the visual
check of ADR 021 decision 1 (no text, number, or formula in the pixels).
Skills: impeccable, frontend-design.

**Acceptance criteria.**

1. Home's copy follows the order identity, educational philosophy,
   curriculum, integrity, from the copy file; "What you can learn"
   explains Part A, Part B, and their relation from the journey source,
   with at most one owner-chosen published lesson per part, each
   validated at build time; no code chooses example lessons or a
   capstone.
2. Each of the four hero images has its derived file, its register entry,
   its alternative text, and its own test; the default image is in the
   HTML; with scripts exactly one hero image is requested per load, picked
   independently of the headline pair, and the parameter forces each one;
   the page stores nothing and makes no other request (the scan of I16).
3. Home and the header give the same two destinations, the Course Atlas
   primary on Home and the first lesson of Part A secondary; the header
   keeps its four items (the F132 header test).
4. The layout rule of "Home page" holds at the sizes and the text
   scaling above, as the layout bullet states it per size (the image in
   view from 390 by 844 up, below the fold but whole and unshrunk at 360
   by 640 and 320 by 568; the message and the primary action in view at
   390 by 844, 360 by 640, and 320 by 568), shown by the layout tests, with no layout
   shift from the swap; the accessibility scan, the keyboard pass, the
   reflow, and the payload hold.
5. The rendered review has its three parts with each image forced, and
   the owner's approval of the hero on the rendered page is recorded on
   the Issue (`owner_approval`); the full verification run passes with no
   check weakened; the build is deterministic.

**Risk.** High (Level 3 by trigger: tests of the examples, the capstone
choice, and the constellation image are removed or replaced).

**Detailed implementation plan expected.** Yes.

### F159 — Introductions, batch 1: thermodynamics, waves and optics, electromagnetism

**Source.** Change request "The features" (F159) and "Order";
requirements decision 43 (the introductions in batches of about three,
each after its sequence is content-stable, with the scientific review of
a lesson feature; phase 2); the owner's decision of 2026-11-04 on the
batch identifiers.

**Goal.** Introductions for Thermodynamics and statistical physics, Waves
and optics, and Electromagnetism, to the standard F156 set, each written
when its course is content-stable (the rules of this phase).

**In scope.** One introduction file and its page source per course, with
every section of decision 43; independent scientific review by a
different model, as for a lesson feature; targeted improvements of an
existing lesson of these courses only where the batch's editorial review
names a weakness with its evidence and an action under F116's rubric,
never a rewrite, with transitions only in a lesson so revised and the
lesson's equations, values, outputs, and claims unchanged unless the
block's Level 3 rule applies.

**Out of scope.** Other sequences; new lessons or capstones; a change of
the generator beyond a defect it reveals (a defect found is fixed with
its test and named in the completion evidence); boilerplate transitions.

**Dependencies.** F156 (the source, the generator, and the standard);
each of the three courses content-stable, confirmed on the Issue; F116
for the rubric when a lesson is revised.

**Visual deliverables and skills.** Skills: none (text in the template of
F156; the courses' registered atlas illustrations are reused, no new
visual).

**Acceptance criteria.**

1. The three courses have their introductions with every section of
   decision 43, linked from their atlas panels and their lesson headers;
   the checks of F156 pass for them.
2. The scientific review of the three texts is recorded with every
   finding dispositioned, and the owner's confirmation that each course
   was content-stable is on the Issue.
3. Every lesson revised by the batch has its rubric finding as the
   reason, no equation, value, output, or claim changed (or the Level 3
   path of ADR 020 followed), and no transition added to an unrevised
   lesson.
4. The verification tier of the phase passes; the rendered review covers
   the three pages.

**Risk.** Medium (Level 2; Level 3 for a changed published claim).

**Detailed implementation plan expected.** Short.

### F160 — The book review: the whole material read as one book

**Source.** Change request "What I want", item 5, "Decisions already
taken" (phase 3), "The features" (F160), and "Open for the planning" 3
(the identifier taken now); requirements decision 43 ("Phases").

**Goal.** At the end, read the whole material as one book (the
transitions, the terminology, the references, the figures, and the
learning progression) and correct only what needs it.

**In scope.** A review of every published page in reading order, with
each finding recorded as a weakness, its evidence, and an action, and the
corrections that the findings justify; the plan sets the reading order,
the record, and how the corrections are split into pull requests.

**Out of scope.** A rewrite; new lessons, capstones, or introductions;
anything this block does not name. No more detail at the planning stage.

**Dependencies.** F156 to F159 and F161 to F163; F115, F116, and F127;
the lesson features of the curriculum that the owner wants inside the
book at that time.

**Visual deliverables and skills.** Skills: none (a reading review; a
figure correction, if one is needed, selects pbc-scientific-visualization
in the plan).

**Acceptance criteria.**

1. The review record covers every published page in the plan's reading
   order, with every finding dispositioned.
2. Every correction names its finding; a changed published claim followed
   the Level 3 path of ADR 020.
3. The verification tier of every correction passes.

**Risk.** Medium (Level 2; Level 3 for a changed published claim).

**Detailed implementation plan expected.** Yes, when it starts.

### F161 — Introductions, batch 2: fluid dynamics, quantum physics

**Source.** As F159 (change request "The features", F159; requirements
decision 43; the owner's decision of 2026-11-04 on the batch identifiers).

**Goal.** Introductions for Fluid dynamics and Quantum physics, to the
standard F156 set, each written when its course is content-stable (the rules of this phase).

**In scope.** One introduction file and its page source per course, with
every section of decision 43; independent scientific review by a
different model, as for a lesson feature; targeted improvements of an
existing lesson of these courses only where the batch's editorial review
names a weakness with its evidence and an action under F116's rubric,
never a rewrite, with transitions only in a lesson so revised.

**Out of scope.** As F159: other sequences, new lessons or capstones,
boilerplate transitions.

**Dependencies.** F156; each of the two courses content-stable, confirmed
on the Issue; F116 for the rubric when a lesson is revised.

**Visual deliverables and skills.** Skills: none (text in the template of
F156; the registered atlas illustrations are reused, no new visual).

**Acceptance criteria.** Criteria 1 to 4 of F159, for these two courses.

**Risk.** Medium (Level 2; Level 3 for a changed published claim).

**Detailed implementation plan expected.** Short.

### F162 — Introductions, batch 3: astrophysics, condensed matter and materials

**Source.** As F159 (change request "The features", F159; requirements
decision 43; the owner's decision of 2026-11-04 on the batch identifiers).

**Goal.** Introductions for Astrophysics, cosmology, and relativity and
for Condensed matter and materials physics, to the standard F156 set,
each written when its course is content-stable (the rules of this phase).

**In scope.** One introduction file and its page source per course, with
every section of decision 43; independent scientific review by a
different model, as for a lesson feature; targeted improvements of an
existing lesson of these courses only where the batch's editorial review
names a weakness with its evidence and an action under F116's rubric,
never a rewrite, with transitions only in a lesson so revised.

**Out of scope.** As F159: other sequences, new lessons or capstones,
boilerplate transitions.

**Dependencies.** F156; each of the two courses content-stable, confirmed
on the Issue; F116 for the rubric when a lesson is revised.

**Visual deliverables and skills.** Skills: none (text in the template of
F156; the registered atlas illustrations are reused, no new visual).

**Acceptance criteria.** Criteria 1 to 4 of F159, for these two courses.

**Risk.** Medium (Level 2; Level 3 for a changed published claim).

**Detailed implementation plan expected.** Short.

### F163 — Introductions, batch 4: the three other method paths

**Source.** As F159; requirements decision 43 ("the Part B introductions
follow the re-slotting of Part B") and decision 42 (the four paths).

**Goal.** Introductions for the `reasoning`, `benchmarking`, and
`autonomous-research` method paths under their titles of decision 42,
each after its path is content-stable, and the law-discovery introduction
of F156 re-read against the path as F146 to F148 left it.

**In scope.** As F159, for the three paths; each introduction names the
path's product capstone as the culmination and states the kind of
evidence the path produces without presenting an AI result as a
discovery; the law-discovery introduction corrected where it no longer
holds.

**Out of scope.** As F159; a change of a product or of its capstone page.

**Dependencies.** F156; F136; the capstones of the three paths (F145,
F151, F155) and F148, each path content-stable, confirmed on the Issue;
F116 for the rubric when a lesson is revised.

**Visual deliverables and skills.** Skills: none (as F159).

**Acceptance criteria.** Criteria 1 to 4 of F159, for the three paths,
and the law-discovery introduction re-read with its corrections, or none,
recorded.

**Risk.** Medium (Level 2; Level 3 for a changed published claim).

**Detailed implementation plan expected.** Short.

*Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* F163's remaining
work, the benchmarking introduction and the re-read of the law-discovery
introduction, is delivered by Issue #708 with a compact introduction of
the Lean lessons and the one source of the lesson order; the reasoning and
autonomous-research introductions are those of Issue #674.

