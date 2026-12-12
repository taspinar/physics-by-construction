# Roadmap history: Phase 8 — The quieter site and the two-layer atlas (change cycle `site-navigation-and-atlas`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 9422 to 10050.
## Phase 8 — The quieter site and the two-layer atlas (change cycle `site-navigation-and-atlas`)

Every feature in this phase comes from
`docs/changes/site-navigation-and-atlas.md` (2026-10-30) and the
requirements re-approved with it on 2026-10-30 (decisions 40 and 41), with
ADR 021 as their decision record. The four Issues existed before this
planning (#337 to #340, created from the owner's review of 2026-10-29); the
blocks below are written from them and from the requirements, which win
where the two differ, and "State at the change cycle
`site-navigation-and-atlas`" lists every difference so that the Issue
bodies can be brought in line. What they inherit from the earlier phases
without repeating it: the invariants of `docs/architecture.md` (I6, I30,
and I31 restated by this cycle), the risk levels of ADR 020, the three
local verification tiers of ADR 017 decision 7, the three-part rendered
review of ADR 018 decision 6, and the skills contract of ADR 019.

Rules of this phase:

- **Order.** F132 first, so the others are designed against the new menu;
  then F133; then F134, whose home page links into the atlas and composes
  its hero image from the atlas's illustrations. F135 is independent of
  them in content but shares the lesson template and the shared CSS with
  F133: the two are never in flight together, and whichever starts second
  starts after the first is merged.
- **Every shared change is a full run** (ADR 014 decision 4, as in Phase
  6): `site/_quarto.yml`, the shared partials, `site/assets/site.css`,
  `src/pbc/authoring`, and everything under `site/assets/`. The targeted
  run reports it, and the full `./scripts/verify.sh` runs last.
- **Nothing scientific changes.** No lesson's text, scientific code,
  computed values, units, reference keys, or claims change; the
  prerequisite data and every check of scientific or curriculum
  correctness stay; obsolete tests of the removed map and controls are
  replaced by tests of the new interaction, never deleted without a
  replacement.
- **Interface artwork is accepted visually** (requirements decision 41,
  ADR 021 decision 1): a visual check (composition, legibility at the
  sizes shown, consistency with its family, no text, number, or formula
  in its pixels) recorded in the completion evidence and assessed by the
  reviewer on the rendered page; no scientific-correctness checklist, no
  diagnostic plate, disclaimer, or script required, all welcome where they
  exist. Its provenance entry records where it came from and proves
  nothing about correctness.
- **The owner's material stays the owner's.** The delivered illustrations,
  their scripts, the text-free Part B masters, and the mocks are named in
  the change request as staged for this planning; they are not in the
  repository at the base commit of this planning. Only the derived files
  the pages show, their register entries, and the scripts that exist
  enter the repository, in the feature that uses them; masters,
  intermediates, option boards, and mock sources are not committed.
- **The preview gate of Phase 6 moves.** F127 (the rollout) starts after
  F132 to F135 and the owner's rendered pass on the new Home and atlas
  (see the note on F127).

### F132 — Quieter navigation: a four-item menu, the secondary pages in the footer, About brought up to date

**Issue.** #337 (created 2026-10-29, before this planning).

**Note of the change cycle `textbook-layer` (2026-11-04).** What F132
delivered stands as recorded. F157 changes About after it (the mission and
the educational philosophy, the Part A and Part B text from the one source
of the learning journey, and a reference to "How we verify the science"
instead of a repetition), and F158 gives the header's Start learning
button and Home the same two destinations; the header keeps its four
items. Round 2 of F158 (the owner's critique, 2026-11-10) puts the four
items in a native menu below 640 CSS px, behind a toggle, with the title
shortened to "PBC" there; from 640 CSS px the bar is as F132 delivered it.

**Source.** Change request "What I want", item 1; requirements decision
40 ("Menu"), "UX expectations" ("Site navigation"; "Shared templates": the
supporting pages from the footer); ADR 021 decision 5.

**Problem.** The navigation bar offers eight items, as if course
navigation, documentation, and scientific accountability mattered equally
to every visitor; Source appears twice (bar and footer). About still
describes "one path of increasing difficulty: mechanics, then agents, then
Lean", the architecture before ADR 013.

**Goal.** A primary menu of exactly four items and a footer that carries
the secondary pages; About corrected and refocused.

**User-visible outcome.** The header shows the project mark, Home, Course
Atlas, About, the search, and the Start learning button; the footer shows
Run the code, Glossary, Scientific evidence, For educators, Contribute,
and Source beside the attribution and the licences; About says who makes
PBC, why it exists, who it is for, and how its scientific reliability is
secured, and names the eight courses and four method paths.

**In scope.**

- `site/_quarto.yml` and the shared partials of F123: the navigation bar
  with Home, Course Atlas, About on the left and the Start learning button
  on the right, the search kept; Glossary, Evidence, Set up, Contribute,
  and Source removed from the bar.
- The footer: Run the code (the setup page `site/reproduce.qmd`, retitled,
  address unchanged), Glossary, Scientific evidence (the Evidence page
  until F134 points the link at "How we verify the science"), For
  educators, Contribute, Source; no link shown twice.
- `site/about.qmd`: the stale description replaced; the page restructured
  around who makes PBC and why, who it is for, what distinguishes it, and
  one short section on reproducibility; the eight courses and four method
  paths named with a link to the atlas; licences and citation kept at the
  end; every existing anchor kept (`#creator-and-jidai` is linked from the
  home page). The F57 identity text and its check unchanged.
- `site/reproduce.qmd`: the title "Run the code"; its content reordering
  is F134's.
- Every page stays reachable; the link check, the search index, and the
  home page's links are unchanged or updated with it.

**Out of scope.** The atlas (F133); Home, the content of "Run the code",
and "How we verify the science" (F134); the glossary on demand and the
improvement link (F135); a change to the attribution or identity text
(the owner approves copy).

**Dependencies.** F123 (the shared header and footer, merged by pull
request #237); F57 (the identity text and its check). F127 is not a
dependency: it has not started, and it rolls out after this phase (the
note on F127).

**Visual deliverables and skills.** Page and layout (the header, the
footer, About): the approved design skills of `.agents/skills/` as the
plan selects them; no artwork, diagram, or figure, stated in the plan.

**Acceptance criteria.**

1. The navigation bar shows exactly Home, Course Atlas, About, and the
   Start learning button, with the search; the footer shows the secondary
   links above; no link appears twice; every page stays reachable and
   every address resolves, shown by the link check and a test over the
   built header and footer.
2. About answers plainly who makes PBC, why it exists, who it is for, and
   how its scientific reliability is secured; it no longer describes a
   single ascending path, names the eight courses and four method paths,
   and links to the atlas; licences and citation stay; every existing
   anchor resolves; the F57 identity check passes unchanged. No word count
   is prescribed.
3. The keyboard order of the header is unchanged in kind (mark, items,
   Start) and the skip link still targets the main content; the
   accessibility scan and the reflow at 320 CSS px pass.
4. The rendered review has its three parts on the Issue.
5. The verification the targeted run reports passes, run last (the full
   run: `site/_quarto.yml` is a shared input); CI builds the site.

**Risk.** High (Level 3 by trigger: the assertion of
`tests/unit/test_site_chrome.py` that lists the eight items of the bar,
and the start link's text, change with the menu, a changed assertion of
ADR 020 decision 1 that the scripts detect; otherwise Level 2, site
configuration and page text, `site/_quarto.yml` being a sensitive path of
`guardrails.conf` and a shared input). The changed assertions are
replaced by the stricter test of criterion 1, which the review checks.

**Detailed implementation plan expected.** No; a short plan.

### F133 — The Course Atlas as a two-layer navigation page: twelve sequence cards and the lessons of the selected one, with generated illustrations

**Issue.** #338 (created 2026-10-29, before this planning).

**Note of the change cycle `textbook-layer` (2026-11-04).** What F133
delivered stands as recorded. F156 adds to an open sequence's panel the
link to its introduction where one exists, and F157 opens the page with
the learning journey before the cards; neither changes the cards, the
panels' lesson rows, the anchors, or the address module.

**Note of Issue #483 (2026-11-11).** The owner's redesign decision reverses
the two-layer layout of this block (ADR 021 decision 3 as amended that
day): every sequence expands inline beneath its own row on every viewport,
none open at load; the panel illustration, the kicker, the summary
sentence, and the breadcrumb leave; the rows gain the difficulty; the
learning journey of F157 leaves the atlas. The tests of the wide-screen
layout and of the journey on the atlas are replaced (the plan of #483
lists them). The address, the anchors, the manifest, the illustrations,
the learner state, and the relationships on the lesson pages stand.

**Source.** Change request "What I want", item 2, and "Decisions already
taken" (artwork, atlas shape, the exoplanet transit, Part B's text-free
versions); requirements decisions 40 ("Atlas") and 41, "UX expectations"
("Course atlas", "Learning Path page", "Visual asset classes"), "Data and
persistence" (the manifest, the raster assets); ADR 021 decisions 1 to 3,
superseding ADR 018 decisions 2 and 3 in part and amending ADR 002.

**Problem.** The atlas of F125 and F126 stacks the concept map with three
edge types and its legend, the Lean and method view bands, the controls
and modes, the concept panels, the course index, the method paths, and the
methods: a lesson appears four or five times on a page about 8000 px tall.
The owner's illustrations are raster images that ADR 018 forbade.

**Goal.** The atlas as a two-layer navigation page (the owner's mocks 3
and 4): the twelve sequences as cards, the lessons of the one open
sequence beside them, an accordion on a phone, every lesson one click
away, usable without scripts; the illustrations as registered WebP
interface artwork; the committed-artifact check widened to admit them and
nothing else.

**User-visible outcome.** On a wide screen, twelve cards (eight courses in
cobalt, four method paths in a copper ink) in one column and the open
sequence's panel beside them: a larger illustration, "Part A · Course 3"
or its Part B equivalent, the title, one sentence, "n published · k
planned", and the lesson rows; on a phone the same cards as an accordion
with the panel under its card; a smaller entry "Beyond the curriculum:
proofs in Lean". A lesson page shows, beside its prerequisites, the
concepts it connects to and the capstone it serves.

**In scope.**

- **The page** at the path address, display label "Course Atlas", built
  by `pbc.authoring` (ADR 021 decision 3): one `<details name="atlas">`
  per sequence, the `<summary>` the card (illustration, title, "n of m
  lessons", the progress hairline that `site/learner/progress.js` sets),
  the content the panel (illustration, kicker, title, description, counts,
  lesson rows: label in the monospace face, title as a link or, for a
  planned lesson, an entry marked planned that is no link, and only the
  marks Lab, Capstone, and Lean; no level or difficulty in the rows); the
  Lean entry; Part A and Part B told apart by more than colour; a semantic
  textual equivalent (a visually hidden list of every sequence with its
  lessons and their state), so that a screen reader reaches every lesson
  whichever sequence is open.
- **The layout**: at 56 em and wider, CSS grid with `::details-content`
  places the summaries in the left column and the open panel in the right
  (sticky, its height absorbed by a trailing row); without that selector
  the accordion; on a phone always the accordion.
- **The address module** in `site/learner/` (about twenty lines,
  dependency-free): the hash follows the open sequence and a hash opens
  its sequence; on a phone, opening scrolls to the card; no request,
  cookie, or storage.
- **The anchors**: every anchor the page has at the base commit resolves;
  the course and path anchors (today `#course-<id>` and `#path-<id>`) open
  their sequence; `#choose` and the page's other anchors resolve to the
  sequences or the top. The plan lists them from the built page of the
  base.
- **Removed from the atlas**: the concept map with its edges, legend, and
  modes; the Lean and method view bands; the controls, filters, zoom, the
  region selector, and the switch; the standalone concepts, method-path,
  and methods sections; the dependency-map disclosure; the lesson
  previews on this page (they stay on the course pages and Home). The
  modules of F126 that only served them are removed with their tests,
  which are replaced by the tests below.
- **The learner state on the page** (F13, F14; requirements "Course
  atlas": the progress and recommendation behaviour keeps its contract):
  the progress hairline on each card; under the sequences, the section
  that explains what is stored (its anchor `#your-progress`, which every
  lesson page links to), the control that clears it, and the "What to do
  next" recommendations panel, each as today; the page keeps carrying the
  learning path as data (each lesson's id, title, address, and
  prerequisites, in the data element `site/learner/progress.js` reads and
  passes to `site/learner/recommend.js`), so the recommendations are
  computed as before with no request; `path.json` unchanged. The
  prerequisite data and the code that writes it for these consumers stay
  when the map's drawing of it leaves.
- **The manifest** (`site/atlas.yaml`): one entry per sequence with its
  one-line description and its illustration (a path the register names),
  for every course and method path of the curriculum file and no other,
  checked with a failing test per rule; the concept rules of ADR 018
  decision 3 kept; the display placement the map used removed with its
  check if nothing reads it; the curriculum file unchanged.
- **The relationships on the lesson pages**: from the manifest, the
  conceptual connections (with their rationale) and the capstone
  membership of the concept a published lesson's slot belongs to, shown
  in the lesson header beside the prerequisites, never for a planned
  lesson; the prerequisite data, its checks, and the generation code with
  other consumers kept. Coordinated with F135, which changes the same
  template.
- **The illustrations**: twelve WebP files in one visual family (warm
  paper, cobalt, steel, copper, orange, fine lines, translucent fields),
  one per sequence, the astrophysics one the exoplanet transit and the
  Part B ones the text-free versions, at the card (about 76 px) and panel
  (about 200 px) sizes and their high-density variants, from the owner's
  delivered set, adapted, cropped, or replaced as the visual check
  decides; each registered in `site/assets/provenance.yaml` with its
  origin (script path, author, or image model with model, prompt, and
  date), licence or terms, and the SHA-256 of its master; the scripts
  that exist committed outside `site/` in a place the plan names, with a
  regeneration check on demand outside `scripts/verify.conf`; alt text
  that names each illustration, and for a Part B panel says in one line
  that it shows a toy-model example.
- **The committed-artifact check and the asset-source rule** (ADR 021
  decision 2): a tracked `.webp` or `.png` under `site/assets/` accepted
  only with its complete register entry; an unregistered raster, a raster
  with an incomplete entry, every other image type, and every image file
  outside `site/assets/` (a lesson directory included) rejected; an entry
  without its file failing the asset-source rule; a failing test per case
  written before the change.
- **The documents the feature owns**: the design specification
  docs/atelier.md and the "course atlas" section of `docs/authoring.md`
  brought in line with the new page and asset rules.

**Out of scope.** Home and its hero (F134); the glossary on demand and the
improvement link (F135); a change to the curriculum file, a lesson's
scientific content, or the prerequisite data; a dependency visualisation
elsewhere (a later decision); browser storage of the open sequence; a
canvas or an image as the only navigation surface.

**Dependencies.** F132 (the menu the page is designed against), F125 and
F126 (what is replaced, merged by pull requests #247 and #255), F123 (the
foundations), F64, F13, and F14 (the progress marks, the progress
explanation and controls, and the recommendations keep their contract),
the owner's approval of the twelve illustrations on the Issue, and the
pre-start gate: #338 brought in line with this block by the edits the
reconciliation notes list ("State at the change cycle
`site-navigation-and-atlas`"), before the feature starts.

**Visual deliverables and skills.** Page and layout (the atlas, the lesson
header line): the approved design skills of `.agents/skills/` as the plan
selects them; interface artwork (the twelve illustrations): the design
skill the plan selects for their composition and family, with the visual
check of the phase's rules; no scientific figure and no conceptual
diagram, so the PBC Scientific Visualization skill does not apply, stated
in the plan.

**Acceptance criteria.**

1. At 1280 by 800 CSS px the page shows the twelve cards and one open
   panel, and the first course's panel is readable without scrolling the
   page; at 390 by 844 it is an accordion with the open panel under its
   card; the Lean entry is present.
2. With scripts disabled every published lesson is reachable through the
   cards and by keyboard alone (Tab to a card, Enter or Space opens it,
   focus visible, the open panel next in order); with one sequence open,
   no other is; the textual equivalent names every sequence and every
   lesson with its state, shown by a test.
3. The existing course and path anchors open their sequence; the hash
   follows a click; every anchor of the base page resolves; the module
   makes no request, sets no cookie, and uses no storage while operated
   (the scan of I16), and `progress.js` stays the only storing script.
4. Published and planned lessons are distinguishable without colour
   alone; planned lessons are not links and are not counted as published;
   the counts equal the lessons; a published capstone is a link to its
   lesson (T11 and EM9 at the base commit) and a capstone without a lesson
   (FL10) shows its planned description from the manifest.
5. The manifest's sequence entries validate (one per course and path, a
   description, a registered illustration), a failing test per rule; the
   concept rules of ADR 018 decision 3 still pass; the curriculum file is
   unchanged.
6. Every published lesson whose concept has conceptual connections or a
   capstone membership shows them with the rationale, equal to the
   manifest, and no planned lesson shows any, shown by a test; every
   lesson's executed cells, numbers, claims, and section identifiers are
   unchanged (the reproduction and experiment checks).
7. The twelve illustrations are registered with their provenance, contain
   no text, number, or formula, and pass the recorded visual check
   (composition, recognisability at the card size, colour, consistency
   with the other eleven), assessed by the reviewer on the rendered page;
   a failing image is regenerated or replaced; the owner's approval is on
   the Issue; the page's complete initial payload is within the
   architecture's budget, with the size recorded.
8. The committed-artifact check accepts a registered WebP or PNG under
   `site/assets/` and rejects an unregistered raster, an incomplete entry,
   every other image type, and every image outside `site/assets/`; the
   asset-source rule fails an entry without its file; a test per case
   that fails before the change.
9. The open sequence and its lessons work in Chromium, Firefox, and WebKit
   under the project's Playwright, with the keyboard alone and with
   scripts disabled; the accordion fallback is tested by disabling the
   wide rule; a Safari behaviour WebKit does not cover has a recorded
   manual check; the accessibility scan and the reflow at 320 CSS px
   pass.
10. The tests of the removed map, views, and controls are replaced by
    tests of this interaction, the generated HTML (unit tests of
    `pbc.authoring.atlas`), the anchors, and the data; no check of
    scientific or curriculum correctness is weakened; the search index is
    unchanged in meaning; the rebuild is byte-stable.
11. The progress marks, the progress explanation and its control, and
    the recommendations keep their contract on the new page: the
    recommendations panel is present and the page carries every lesson of
    the learning path with its prerequisites as data; the F13 and F14 tests
    (`tests/e2e/test_learner_state.py`, `tests/e2e/test_recommendations.py`)
    pass unchanged, or a test that addresses the removed markup is replaced
    by an equivalent test of the same behaviour on the new page, named in
    the plan and checked by the reviewer; `progress.js` and `recommend.js`
    are unchanged in behaviour.
12. The rendered review has its three parts on the Issue; the selected
    skills and their observable effect are recorded.
13. The full verification run passes, run last.

**Risk.** High (Level 3, assessed: the feature widens the exemption of
the committed-artifact check, a guard of I6, and changes the site's main
navigation, the shared CSS, and the lesson template; and by trigger: the
tests of the removed map, views, and controls of F125 and F126 are
removed or replaced, criterion 10).

**Detailed implementation plan expected.** Yes: the page structure, the
anchors of the base, the manifest schema change, the asset entries and
the check's cases, the lesson-header line, the place of the learner-state
section and the recommendations, the tests replaced and added.

### F134 — Home as a landing page, Set up as Run the code, and a readable How we verify the science page

**Issue.** #339 (created 2026-10-29, before this planning).

**Note of the change cycle `textbook-layer` (2026-11-04).** What F134
delivered stands as recorded. Requirements decision 43 replaces, on Home,
the two-constellation hero image, the three sentences, and the three
example lessons with one capstone chosen by code; F158 delivers the
replacement and names F134 as its dependency. The hero copy and its
script, "Run the code", and "How we verify the science" are unchanged.

**Source.** Change request "What I want", item 3, and "Decisions already
taken" (hero copy, hero image); requirements decision 40 ("Home"),
"UX expectations" ("Home page", "Site navigation"), "Data and
persistence" (the hero's data file), unresolved question 14; ADR 021
decisions 1, 4, and 5, superseding ADR 018 decision 4 in part.

**Problem.** Home has become an introduction, a course catalogue, and a
roadmap at once; "Set up" hides three clear routes behind the
installation; the reason PBC is different, that every claim is checked, is
told in fragments on Home, About, and the Evidence introduction, never in
one place.

**Goal.** Home answers what makes PBC different, what a visitor can learn,
and where to begin, opening with the owner's hero; "Run the code" offers
its three routes first; one readable page, "How we verify the science",
explains the evidence system with examples and leads to the Evidence map.

**User-visible outcome.** A visitor sees one of the owner's headlines with
its subtext and the two-constellation image, with the start button,
without scrolling; reads three sentences on what PBC is; sees three
example lessons from different courses and one published capstone; is
invited to begin. "Run the code" starts with Run a simulation, Replay an
AI experiment, and Verify a formal proof. "How we verify the science"
walks through three worked examples and the four claim types.

**In scope.**

- **The hero** (ADR 021 decision 4): the owner's three headlines and
  eight subtexts (supplied on Issue #339, 2026-10-30) in one data file
  beside the curriculum file (named in the plan; the architecture calls
  it the hero's data file), read and validated by `pbc.authoring.home`:
  exactly the eight pairs of the Issue, each a headline and one of its
  subtexts, identified by the headline's number and the subtext's letter,
  1a, 1b, 1c (headline 1), 2a, 2b, 2c (headline 2), 3a, 3b (headline 3),
  each present once and no other; one default among them; plain English
  text; one fixed default pair in the HTML with the fixed page
  title and description; one `<h1>`, unchanged after load; the hero
  script from the site's origin that picks a pair at random per visit and
  sets it before first paint from the pairs the build embedded, or the
  pair the `hero` parameter names; the height reserved for the longest
  pair; no storage, no request, no measurement.
- **The hero image**: interface artwork of decision 41, two connected
  constellations (the eight courses and the four method paths) composed
  from F133's illustrations with its labels as HTML or SVG text and its
  decorative connections implying no prerequisite; registered parts; not
  the delivered composite with labels in its pixels; every link an HTML
  link.
- **The rest of Home**: "What this site is" in three sentences; three
  example lessons from different courses (title, one line, preview,
  level) and one capstone, chosen from the published ones (T11 and EM9 at
  the base commit), chosen in
  `pbc.authoring.home` from the front matter and the manifest; "Begin"
  with the start link and the atlas, nothing else. The Part A, Part B,
  and capstone blocks of F124 and the opening "Build a world. See if it
  obeys physics." with its double-pendulum figure leave Home; the figure's
  function, energy check, and provenance stay in `src/pbc` with their
  tests and may be shown on "How we verify the science"; the capstone
  artwork module of F124 is removed or reused as the plan decides. The
  section "From a question to a working model" stays absent.
- **Run the code** (`site/reproduce.qmd`, address unchanged): three route
  cards at the top, each one sentence and a jump link; the shared
  installation under them; "Drive a coding agent" and troubleshooting
  behind disclosures; the content otherwise unchanged, the
  verified-command classes (`.required-setup`, `.experiment`, `.lean`,
  `.not-verified`) and the checks that read them unchanged.
- **How we verify the science** (a new page, site/verify.qmd, with its
  generated parts in `pbc.authoring`): three worked examples from
  published lessons (a numerically verified claim with its cell, a
  measured-data claim with its dataset card, a formal theorem with its
  Lean module), each linked to its place in the lesson and its row of the
  Evidence map, whose targets the build checks as it checks claims (a
  missing target fails the build); the four claim types, a paragraph each
  with the existing claim labels; a link to the Evidence map, whose
  introduction is shortened to point back; the footer link "Scientific
  evidence" pointed at the new page.

**Out of scope.** The atlas (F133); the interactive pendulum (F128, no
longer tied to Home); a measurement of which hero pair works better; a
change to the identity text (the owner approves copy); counters,
testimonials, news; an experiment gallery.

**Dependencies.** F132 (the menu and footer), F133 (the atlas the page
links into and the illustrations the hero image is composed from), F124
(the home page this changes, merged by pull request #252), F19 (the
Evidence map), F117 (the setup page's verified commands), and the
pre-start gate: #339 brought in line with this block by the edits the
reconciliation notes list ("State at the change cycle
`site-navigation-and-atlas`"), before the feature starts.

**Visual deliverables and skills.** Page and layout (Home, the hero, Run
the code, How we verify the science): the approved design skills as the
plan selects them; interface artwork (the hero image): the design skill
the plan selects, with the visual check; a scientific figure only if the
plan places the verified pendulum figure on "How we verify the science",
then the PBC Scientific Visualization skill with its data unchanged.

**Acceptance criteria.**

1. The central message and the primary start button are visible without
   scrolling at 1280 by 800 and at 390 by 844 CSS px; the page tells one
   story (what makes PBC different, what you can learn, where to begin)
   without repeating the atlas's overview of the courses; the example
   lessons and the capstone are chosen by code from data, and every link
   on the page is generated from data; the heading "From a question to a
   working model" is absent. No page-length limit is prescribed.
2. The hero: the data file holds exactly the eight pairs 1a, 1b, 1c, 2a,
   2b, 2c, 3a, and 3b (a unit test of the schema fails on a missing,
   duplicate, or extra identifier); each of them renders correctly (an
   end-to-end test sets the `hero` parameter to each of the eight); the HTML
   carries the one default pair, which is what remains with scripts
   disabled; the swap causes no layout shift; there is one `<h1>` and it
   does not change after load; the script makes no request and uses no
   storage; no copy is written on the page.
3. The hero image has its labels as text, no text, number, or formula in
   its pixels, registered parts, and a recorded visual check; the owner's
   approval is on the Issue.
4. "Run the code" starts with the three routes, whose headings are the
   first three in the table of contents; the verified-command checks pass
   unchanged.
5. "How we verify the science" exists with three examples whose targets
   the build checks (a test shows that a missing target fails the build);
   the Evidence map is reachable from it and from the footer.
6. Every count, name, and sentence about the site is true of the
   published site at that commit, confirmed by a reviewer who did not
   write the page; the pages are complete without JavaScript, pass the
   accessibility scan, reflow at 320 CSS px, and are within the payload
   budget.
7. The rendered review has its three parts on the Issue; the selected
   skills and their observable effect are recorded.
8. The full verification run passes, run last.

**Risk.** High (Level 3 by trigger: the opening figure and the Part A,
Part B, and capstone blocks of F124 leave Home with the tests that assert
them, a removed or changed assertion of ADR 020 decision 1 that the
scripts detect; otherwise Level 2, pages, `pbc.authoring`, a small
script, and data; ADR 018's amendment is made by this planning, not by
the feature). The tests of the figure's function, energy check, and
provenance in `src/pbc` stay.

**Detailed implementation plan expected.** Yes, short: the hero data
schema and script, the selection rule of the examples, the verify page's
examples and their checks, the tests.

### F135 — The glossary in context and a Suggest an improvement link on every lesson, through pre-filled issue forms

**Issue.** #340 (created 2026-10-29, before this planning).

**Source.** Change request "What I want", item 4, and "Decisions already
taken" (no backend); requirements decision 40 ("Glossary and
contribution"), "UX expectations" ("Shared templates"), unresolved
question 16; ADR 021 decisions 5 and 6.

**Problem.** The glossary resolves a lesson's outside prerequisites, but a
long alphabetical page is documentation, not something a learner opens.
Contributing is possible only from the Contribute page, with no way to
reach a form from the lesson where a mistake was seen.

**Goal.** The glossary as a contextual resource inside lessons, and a
discreet "Suggest an improvement" link at the end of every lesson that
opens the right GitHub issue form with the lesson already named; no
backend, no secret, no script.

**User-visible outcome.** In "Before you begin" a learner opens the short
definition of an outside prerequisite in place and follows it to the
glossary; at the end of a lesson they choose scientific correction,
report a problem, or propose a change, and land on GitHub's form with the
page field filled in.

**In scope.**

- **Glossary**: in "Before you begin", each outside prerequisite with a
  glossary entry shows its short definition in a native disclosure (or
  the `popover` attribute, if it needs no script) from
  `site/glossary.yaml`, with a link to the entry on the glossary page;
  nothing written twice; the glossary page, its address, and the checks
  that resolve prerequisites against it unchanged.
- **Suggest an improvement**: one line in the last section of every
  published lesson, three links to the matching forms of
  `.github/ISSUE_TEMPLATE/` (`scientific-correction.yml`, `bug.yml`,
  `feature.yml`, or the form the plan names for "propose a change"), each
  with the lesson's canonical address pre-filled through the query
  parameter of a field `id`; an `id` added to the page field of each form
  that lacks one, and the field added where a form lacks it.
- **Contribute**: the same three links at the top, and a sentence that a
  GitHub account is needed and that issues are public; the existing
  `forms_list()` of `pbc.authoring.educators` reused.

**Out of scope.** A form on the site that creates issues without a GitHub
account (requirements, unresolved question 16; it needs a server and a
stored credential and would amend a core requirement); a change to the
glossary's content; any lesson's scientific content.

**Dependencies.** F132 (the footer), F117 (the lesson's last section,
the experiment footer of ADR 016), F42 (the glossary and "Before you
begin"), F12 (the issue forms), F57 (the scientific-correction form, which
extended F12's set); never in flight with F133 (the same lesson template
and shared CSS).

**Visual deliverables and skills.** Page and layout (the disclosure and
the link line): the approved design skills as the plan selects them, or
none with the reason; no artwork, diagram, or figure.

**Acceptance criteria.**

1. In a published lesson with outside prerequisites, each prerequisite
   with a glossary entry shows its definition on demand without a script
   and links to the glossary page; a prerequisite without an entry is
   unchanged; the glossary and prerequisite checks pass unchanged.
2. Every published lesson ends with the improvement links, and following
   one opens the GitHub issue form with the lesson's address filled in,
   shown three ways: (a) each pre-filled field of the forms has an `id`;
   (b) a unit test fails when a generated link names a form that does not
   exist or a parameter that is not an `id` of a field of that form; (c)
   one manual check in a real browser on github.com, recorded in the
   completion evidence, that the page field shows the lesson's address
   (CI cannot reach github.com).
3. The Contribute page carries the three links and says that a GitHub
   account is needed and issues are public.
4. No new script, no storage, and no request from the page; the
   accessibility scan passes.
5. The verification the targeted run reports passes, run last (the base
   run at least, since every lesson page's display changes; the full run
   where `pbc.authoring` or the template makes it a shared change).

**Risk.** Medium (Level 2: the lesson template, `pbc.authoring`, and the
issue forms under `.github/ISSUE_TEMPLATE/`, which `guardrails.conf` does
not protect at the base commit). The test trigger of ADR 020 decision 1
does not fire by design: the feature adds tests and removes or replaces
none, since its criteria keep the glossary, prerequisite, and
educators' checks unchanged and the forms only gain a field `id`. If the
implementation changes an existing assertion, the scripts raise it to
Level 3, as for any other trigger.

**Detailed implementation plan expected.** No; a short plan.

