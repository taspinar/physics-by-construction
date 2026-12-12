# Roadmap history: Phase 3 — Next phase (change cycle `physics-next-phase`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 2564 to 4547.
## Phase 3 — Next phase (change cycle `physics-next-phase`)

Every feature in this phase comes from `docs/changes/physics-next-phase.md`
(2026-10-09); each block names its candidate or section there. The wave R0
and the wave R1 are specified in detail, because they are the first wave of
the change request. Waves R2 to R5 are deliberately coarser: revalidate each
feature against the architecture, the requirements, and the delivered
features before creating its Issue, and expect a feature plan to refine it.

What every feature of this phase inherits, without repeating it in each
block: the invariants of `docs/architecture.md` (static site, no other-origin
resource, readable without JavaScript, WCAG 2.1 AA, deterministic builds,
verified display forms, no credential anywhere in CI); the lesson format and
checks of `docs/authoring.md`; the CI budget of ADR 003; and the editorial
standard of the requirements ("UX expectations"): self-contained
progressive-depth lessons, purposeful researched external references,
scientifically faithful figures, typed claims.

### Wave R0 — Keep the pipeline within budget

### F58 — Parallel verification jobs behind one required check

**Source.** `docs/release-readiness.md` (F10, "CI time against the budget")
and ADR 003, decision 6; change request Section 14, point 7 (verification
strategy). No candidate number.

**Problem.** With eleven lessons the `verify` job takes about 15 minutes
with warm caches against a 12 minute budget (measured 2026-10-08, runs
37857338092 and 37859587548). The first response of ADR 003 was applied in
F10 and saved about a minute and a half. Every feature of this phase adds
pages, and every page adds execution and checking time, so the second
response is due. The roadmap recommends it before them without making it a
dependency of any feature: the per-check budgets and the over-budget
response of ADR 003 decision 6 stay the guard while the overrun lasts.

**Goal.** Apply the second response of ADR 003: run named subsets of the
same `verify.conf` checks in parallel CI jobs behind one aggregate required
status check, without changing what is checked or how a laptop verifies.

**User-visible outcome.** A contributor still sees one required check,
`verify`, on every pull request; it finishes within the budget. Locally,
`./scripts/verify.sh` is unchanged.

**In scope.**

- A subset mechanism in `scripts/verify.sh` (for example `--only <group>`),
  with groups declared in `scripts/verify.conf` by a tag on each check, so
  that every check stays declared in one file and no check is declared in
  workflow YAML. A check without a tag belongs to a default group, so a new
  check is never silently skipped.
- The workflow: one job per group in parallel, each with the setup and
  caches it needs, and one aggregate job named `verify` that fails when any
  group fails, is skipped, or is cancelled. The deploy job depends on the
  aggregate job and still publishes the artifact the site-building group
  uploaded.
- The determinism check and the built-site checks consume the site that the
  build group produced, either in the same job or through a job artifact,
  without rebuilding in a way that could differ from what is published.
- A test in `tests/integration/test_ci_workflow.py` that the union of the
  groups the workflow runs is every check of `verify.conf` and of
  `verify-workflow.conf`, that the aggregate job is the only job named
  `verify`, and that no job has write permissions except deploy.
- An ADR that amends decision 2 of ADR 003 and decision 2 of ADR 005 (the
  single verify job that is the one required status check) with the group
  design, written in this feature as ADR 005 and ADR 006 were, and the matching update of
  the CI section of `docs/architecture.md` and of `docs/deployment.md`.
- The required status check of the `main` ruleset keeps its name `verify`,
  so no ruleset change is needed; if GitHub requires one, it is a human step
  recorded in the pull request.

**Out of scope.** Dropping, filtering, or scheduling a check (not available
without a new ADR). Changing any check's content. Self-hosted runners.

**Dependencies.** F10. ADR 003 decision 6 authorises the split.

**Acceptance criteria.**

1. A warm-cache pull request run finishes within 12 minutes wall clock,
   measured on three consecutive pull requests and recorded in the pull
   request and in `docs/release-readiness.md`'s table. (Revised to a
   measured and recorded run time by the owner on 2026-10-12, ADR 012
   decision 8; the budget itself is 20 minutes since ADR 015, 2026-10-15.)
2. Every check of `verify.conf` and `verify-workflow.conf` runs in exactly
   one group; a test fails when a check is in no group or in two.
3. `./scripts/verify.sh` without arguments runs every product check locally
   as before; `--only <group>` runs one group; a test covers both.
4. A failing check in any group fails the aggregate `verify` check, shown by
   a test on a violating input per group, and a pull request with a failing
   group cannot be merged.
5. The deploy job publishes the artifact built by the build group of the
   same commit; no job builds the site twice for publication.
6. Workflow permissions stay `contents: read` by default, with write scopes
   only in the deploy job; every action is pinned by SHA.
7. The ADR amending ADR 003 and ADR 005 is accepted with the merge, and the
   status of both names it.

**Risk.** High. The feature changes the CI workflow structure, the required
status check, and the deploy chain, which need explicit human approval and
security-focused review. Technical risk: cache restores multiplied by the
number of jobs; a group that needs Mathlib and the browser both.

**Detailed implementation plan expected.** Yes.

### Wave R1 — Clarity, usability, identity, and the editorial pilots

Order within the wave, by dependency: F44 and F57 and F37 and F35 and F36
and F39 are independent of each other and may run in parallel worktrees;
F25 after F57; F26 and F27 after F37; F28 after F37, F44, F35, F36; F30
after F28; F29 after the M5 pilot of F30 has been reviewed.

### F44 — Visual design and accessibility system

**Source.** Candidate F44; Section 8.3 (component rules); Section 10.2
(footer attribution slot); Section 14 (design constraints).

**Problem.** The site runs on Quarto's default theme with one short
stylesheet. The lesson constructs the next phase adds (claim labels, figure
status, "Go deeper" blocks, self-checks, hint steps, cards, a footer
attribution line) have no visual language, and the manual audit of F10 left
two observations open: no skip link, and a low-contrast focus ring on the
navigation.

**Goal.** One coherent, accessible visual system for the site chrome and the
lesson components, defined as CSS tokens and a small set of component
styles, so that later features add components without inventing styles.

**User-visible outcome.** The site reads consistently on phone, tablet, and
desktop: clear heading hierarchy, readable figures at every width, a skip
link, visible focus everywhere, accessible colours, and a discreet footer
line that F57 fills. Nothing a reader relies on changes meaning.

**In scope.**

- Design tokens in `site/assets/site.css`: type scale, spacing, colour
  palette with contrast-checked pairs for text, links, labels, and the five
  figure-status and four claim-type labels, and the colour-blind-safe
  sequence Matplotlib figures use, exposed to lesson code through one
  `pbc.authoring` constant so figures and CSS agree.
- Component styles: lesson header, "What you'll learn", assumptions list,
  claim labels, figure status and caption, semantic result tables (F36),
  annotated excerpts (F35), "Go deeper" block, self-check and hint details,
  path cards (F27), the prerequisite graph container (F26), the footer
  attribution slot (F57).
- A skip link and a focus style for the navigation that passes the
  contrast of WCAG 2.2's focus appearance criterion, closing the two
  observations of F10's audit.
- The page payload budget check of the architecture (initial payload
  1.5 MB), added to `tests/e2e` with the measured sizes of every page
  recorded in the pull request.
- A section in `docs/authoring.md` on the components and the tokens.

**Out of scope.** A JavaScript build toolchain, a third-party CSS framework,
a theme switch, decorative imagery, any branding graphic, any marketing
surface. Content changes to lessons (the editorial passes). [Note of the
change cycle `scientific-atelier-atlas`, 2026-10-17: "decorative imagery,
any branding graphic" is superseded by the three asset classes of
requirements decision 37 and ADR 018: interface artwork (the project mark,
the map's course areas, the openings), conceptual illustrations, and
accessible animation are allowed where that record says, each with its
source in the repository; the toolchain, framework, theme-switch, and
marketing-surface exclusions stand. The tokens and components of F44 are
extended by F123, not replaced. This block is the record of what F44
delivered and is not rewritten.]

**Dependencies.** F10.

**Acceptance criteria.**

1. Every page passes the automated WCAG 2.1 A/AA scan, and the skip link and
   navigation focus pass the scripted keyboard pass of F10's audit on the
   same scope, recorded in the pull request.
2. Every colour pair used for text and labels has a contrast ratio of at
   least 4.5:1 (3:1 for large text and controls), shown by a unit test over
   the token definitions.
3. The eleven lesson pages, the path page, and the chrome pages are usable
   at 320, 768, and 1280 CSS px without two-way scrolling, and figures scale
   to the viewport, shown by the built-site checks.
4. A sample page that uses every component renders correctly in the current
   Chromium, Firefox, and WebKit engines, recorded with screenshots in the
   pull request.
5. The initial payload of every page is at most 1.5 MB, shown by the new
   built-site check, with the sizes recorded.
6. Physics content stays central: no page gains an element that is not
   content, navigation, licence, or attribution; the built-site check for
   other-origin resources and cookies still passes.
7. The build stays deterministic and within the CI budget.

**Risk.** Medium. Theme-level changes touch every page; the accessibility
scan and the three-engine check limit regressions.

**Detailed implementation plan expected.** Yes, short: tokens, component
list, and the check.

### F57 — Open-source identity, attribution, and citation

**Source.** Section 10 of the change request (unnumbered proposal); Section
3G; requirements decisions 20 and 21; unresolved questions 5 and 7.

**Decision on placement (Section 3G).** One small independently testable
feature, not deliverables scattered over F25, F44, and F12: the acceptance
checks (a) to (h) of Section 10.5 span the home page, footer, About, README,
`CITATION.cff`, and the Issue forms, and they are testable together. F25
and F44 consume the canonical text this feature defines; F12's Issue form
pattern is reused, not rebuilt. The JIDAI website page and the organization
profile are outside this repository (see "Candidate mapping").

**Decisions recorded before any copy is written** (from the requirements):

- Creator: Ahmet Taspinar, TU Delft Applied Physics alumnus, founder of
  JIDAI. Canonical description: "Physics by Construction is a free,
  open-source educational initiative by JIDAI, created by Ahmet Taspinar."
  One sentence, carried verbatim on the home page, the About page, the
  README, and in `CITATION.cff`. The footer carries a shortened attribution
  line derived from the same source, the sentence without its subject ("An
  open-source educational initiative by JIDAI, created by Ahmet Taspinar");
  no surface types either text by hand.
- Rights: the copyright line "Ahmet Taspinar and the Physics by Construction
  contributors" stays; JIDAI is the initiative's company, not a copyright
  holder, funder, or university partner; MIT for code and CC BY 4.0 for
  content are unchanged; no legal notice changes in this feature.
- Repository and address: `github.com/taspinar/physics-by-construction` and
  the Pages URL stay; the `jidai-nl` organization exists with the creator as
  owner, may link to the repository from its profile (a human action outside
  this repository), and no transfer follows.
- Citation: `CITATION.cff` names the actual authors and the project URL and
  repository, with the licence fields; no DOI until a release policy exists.
- Community: nothing requires an account, contact with JIDAI, tracking, or a
  corporate link; no marketing surface.

**Goal.** Make the creator and the JIDAI association discoverable, truthful,
and discreet, give the project citation metadata, and give contributors two
more entry points, without touching ownership, licences, or addresses.

**User-visible outcome.** An ordinary visitor understands the project from
the home page and finds one low-key link to the creator and JIDAI context;
the About page explains the creator, what JIDAI is, why the project is open
source, how to cite, and how to contribute; the footer carries one concise
line; the README has the same description; a researcher can cite the
project from `CITATION.cff`; a contributor can open a scientific correction
or a dataset suggestion from a form.

**In scope.**

- The canonical description and attribution text in one place
  (`site/_quarto.yml` metadata or a `pbc.authoring` constant) and rendered
  from there on the home page (F25 places it), the footer, the About page,
  and the README; the instructor packs (F59) and `CITATION.cff` reuse it.
- Footer line: the shortened attribution line derived from the canonical
  sentence, with one link to `https://jidai.nl`;
  readable without JavaScript and at phone width; not repeated in lessons.
- About page sections: creator and background; what JIDAI is and what it
  does for the project, distinguishing creator and maintainer from rights
  holder; why open source and editorial independence; how to cite (the
  `CITATION.cff` text); how to contribute; the existing licence and
  third-party material sections unchanged.
- `CITATION.cff` validated against the CFF schema by a test, with the
  authors, the project and repository URLs, `license: MIT` for the code and
  the content licence stated in the message, and the version left to the
  release tag once it exists.
- README: the description, the creator and JIDAI line, the homepage, the
  contribution entry points, and where the licences are; the physics
  overview stays first.
- Two Issue forms reusing the F12 pattern: `scientific-correction.yml`
  (page, the statement, the correction, the source and its licence, the
  evidence) and `dataset-suggestion.yml` (source URL or DOI, creator,
  licence, measurement type, size, what a lesson could learn from it);
  `CONTRIBUTING.md` and the Contribute page name them. A scientific
  submission requires a source, a licence, and independent review, which
  the forms say.
- A built-site check that the canonical sentence appears on the home page
  and the About page, that the footer carries the derived line, that no
  other page repeats the footer line in its content, that the home page's
  content outside the footer carries exactly one attribution link and it
  leads to the About page, and that the site still loads nothing from
  another origin.
- An "Identity and attribution" section in `docs/authoring.md` stating the
  rules above for every future page.

**Out of scope.** Changing copyright holders, licences, repository owner,
or Pages URL. A JIDAI.nl page. The organization profile. Logos, banners,
badges beyond a plain text line in the README, splash screens, forms that
collect contact details, any analytics. University names or logos.

**Dependencies.** F10; F12, whose Issue-form set, `CONTRIBUTING.md`, and
Contribute page this feature extends. The human approves the final wording
of the footer, About, README, and `CITATION.cff` on the pull request before
merge.

**Acceptance criteria.**

1. (a) From the home page, a visitor reaches the About page's creator and
   JIDAI section in one click, and that is the only attribution link in the
   home page's content, excluding the site footer, whose derived line
   carries the `https://jidai.nl` link on every page.
2. (b) Every statement about authorship, ownership, licences, JIDAI's role,
   and published versus planned content on the home, About, README, and
   `CITATION.cff` matches the decisions above; the human confirms it on the
   pull request.
3. (c) The canonical sentence is identical on the home page, the About page,
   the README, and in `CITATION.cff`, and the footer line is the shortened
   attribution derived from the same source, shown by a test that reads all
   five surfaces and compares them with the one source.
4. (d) The Contribute page and `CONTRIBUTING.md` describe how to correct,
   propose, and suggest a dataset without contacting JIDAI, and the five
   Issue forms (the existing bug, feature, and lesson-proposal forms and the
   two new ones) open with their required fields, shown by a schema test.
5. (e) No new account, analytics, lead form, mailing list, or outbound
   request; the other-origin and cookie checks pass.
6. (f) `LICENSE`, `LICENSE-CONTENT`, the repository address, and
   `website.site-url` are byte-identical to before the feature.
7. (g) The footer and About page pass the accessibility scan, the keyboard
   pass, the no-JavaScript check, and the width checks.
8. (h) All eleven lesson pages are unchanged by the feature, shown by a
   before-and-after comparison of the built pages recorded in the pull
   request. The comparison excludes the footer element and normalises the
   built commit, which every lesson page embeds and which differs between
   any two commits (the SHA in the excerpt links, in the Lean evidence box,
   and in "Reproduce this"); after that normalisation the pages are
   byte-identical. The same-commit determinism check is unchanged and still
   passes.
9. `CITATION.cff` validates and contains no DOI field.

**Risk.** Medium. Public copy about a company and a person must be accurate
and discreet; the human approves the wording. No technical risk.

**Detailed implementation plan expected.** No. The Issue holds the copy for
approval; a checklist is enough.

### F25 — Homepage narrative: Construct, Investigate, Verify

**Source.** Candidate F25; Section 1 (mission); Section 10.2 (homepage
row); Section 14, slice 1.

**Problem.** The home page presents three pillars, "Simulate, Experiment
with agents, Prove", and the requirements now state three activities,
Construct, Investigate, Verify, with real measurements as first-class
content that does not exist yet. The page must say so honestly.

**Goal.** A home page that states the mission in the approved terms, shows
what is published and what is planned without overstating either, and
leads to the learning path, the methods, and the About page.

**User-visible outcome.** A visitor learns in one screen what the site
teaches and how (Construct, Investigate, Verify), sees the eleven published
lessons and the mechanics course as published, sees the measured-data labs
and further courses as planned, with no date promised, and finds the
attribution line F57 defined.

**In scope.**

- The narrative: mission, the three activities with one concrete example
  each that exists on the site today (a simulation, an agent run, a proof),
  and a plain "what is published, what is planned" section generated from
  the lesson metadata and a short hand-maintained list of planned items
  that names this roadmap's IDs.
- The "One result, three ways" example kept or replaced by one that spans
  the three activities.
- The F57 attribution placement.
- Links to the path page by course and by method (F37, if delivered; else
  the current path page).

**Out of scope.** Any marketing tone, hero imagery, testimonials, claims of
adoption, counters, or news. Changes to lessons. [Note of the change cycle
`scientific-atelier-atlas`, 2026-10-17: the exclusion of hero imagery is
superseded for the one opening figure of the home page, a static figure
drawn by an existing verified implementation with its status and
provenance (requirements decision 36, ADR 018 decision 4, F124); marketing
tone, testimonials, claims of adoption, counters, and news stay excluded.
This block is the record of what F25 delivered and is not rewritten.]

**Dependencies.** F57 (the canonical description). F37 is not required;
the page links to what exists.

**Acceptance criteria.**

1. The page names Construct, Investigate, and Verify and links each to one
   published example, shown by a built-site test of the links.
2. The counts and names of published lessons on the page come from the
   lesson metadata, not from typed numbers, shown by a test that changes the
   lessons and rebuilds.
3. Every planned item on the page names a roadmap ID and is labelled
   planned; no planned item is linked as if it existed.
4. The page is readable without JavaScript, passes the accessibility scan,
   and fits phone width.
5. A reviewer who did not write the page confirms that every sentence about
   the site is true of the published site at that commit, recorded on the
   pull request.

**Risk.** Low.

**Detailed implementation plan expected.** No.

### F37 — Lesson metadata and course navigation

**Source.** Candidate F37; Section 1 (curriculum and navigation); Section
12 (F26 + F27 + F37 one source of truth); ADR 008.

**Decision on slicing (Section 12).** The shared source of truth, the
metadata extension and the path page by course and method, is this feature;
the prerequisite graph (F26) and the cards (F27) are separate consumers of
it, each deliverable and reviewable on its own.

**Problem.** The learning path is one linear list of four strands. The
requirements organise content as courses by subject with methods
cross-cutting, and ask that a lab belong to one primary course and link to
its extensions. There is no field for a course, a method, an outcome, or a
related lesson, and the path page cannot show them.

**Goal.** Extend the lesson metadata with `course`, `methods`, `outcomes`,
and `related`, keep the strands as URL groups and ordering, and generate
the learning path page by course with one path per method, all from front
matter.

**User-visible outcome.** The learning path page lists the mechanics course
with its eight core lessons and its agent, agent-based-modelling, and proof
extensions, then one section per method listing the lessons that use it. A
lesson header names its course, its methods, its position, its outcomes
("What you'll learn"), its prerequisites, its related lessons, and previous
and next. Every existing URL still works.

**In scope.**

- `COURSES` and `METHODS` vocabularies in `pbc.authoring.path`, next to
  `STRANDS` and `DIFFICULTIES`; the four new front-matter fields with
  validation (course exists, at least one method, two to five outcomes,
  related lessons exist and are not already among this lesson's
  prerequisites); the rule that a course appears only when it has a lesson.
- Migration of all eleven lessons: `course: mechanics` for every lesson,
  methods and outcomes written from each lesson's current description and
  text, related links one-directional from the prerequisite side: M3 → A1
  (`agent-experiment`), M7 → the gas lesson (`particles-in-a-box`), M1 → L1
  and M4 → L1 (`proving-what-the-simulation-showed`). The extension lesson
  keeps the mechanics lesson among its prerequisites and does not list it
  as related, so every pair passes the validation above. The migration
  changes front matter only.
- The path page by course and by method; the lesson header; a Quarto
  sidebar that lists the current course's lessons and works without
  JavaScript at every width, or no sidebar if the no-JavaScript check cannot
  be met.
- An explanation on the path page of what previous and next mean (the one
  linear order) against what the course order and the prerequisites mean.
- `docs/authoring.md` and the lesson template updated; the content proposal
  form's strand dropdown gains a course field; `docs/content-proposals.md`
  criteria name the course.

**Out of scope.** The graph (F26), the cards (F27), search (F41), a second
course (F15), changing any strand identifier or address, changing any
lesson body.

**Dependencies.** F10; F12, whose lesson-proposal form and
`docs/content-proposals.md` criteria this feature changes.

**Acceptance criteria.**

1. All eleven lessons carry the four new fields, and a test shows the build
   fails on a lesson that lacks `course`, has no method, has an outcome
   count outside two to five, names a related lesson that does not exist,
   or names one of its own prerequisites as related.
2. The path page shows every lesson under its course and under each of its
   methods, generated from front matter, shown by a built-site test that
   compares the page with the metadata.
3. Every lesson URL that existed before the feature resolves to the same
   lesson, shown by a test over the list of previous addresses.
4. From the home page, with JavaScript disabled, a reader reaches every
   lesson through the course list and through each method path.
5. The header of every lesson shows course, methods, outcomes, prerequisites
   with links, related lessons, previous and next, consistent with the front
   matter, shown by the existing header test extended.
6. The path page and a lesson page are usable at phone, tablet, and desktop
   widths, and pass the accessibility scan.
7. Lesson source bodies (everything below the front matter) are
   byte-identical to before, shown by the diff of the pull request.

**Risk.** Medium. The migration touches every lesson's front matter and the
header every page renders; the tests of F03 catch drift. The sidebar is the
one piece of Quarto chrome that may need JavaScript; the fallback is to
omit it.

**Detailed implementation plan expected.** Yes, short: schema, vocabularies,
migration table, page layout.

### F26 — Generated prerequisite graph

**Source.** Candidate F26; Section 14, slice 3.

**Problem.** Prerequisites are visible only lesson by lesson; a reader
cannot see the shape of the path, which lessons are required before which,
and where the extensions branch off.

**Goal.** A clickable prerequisite graph on the learning path page,
generated from front matter, accessible, with a text fallback.

**User-visible outcome.** The path page shows a directed graph of lessons
grouped by course, with arrows from prerequisite to dependant and a distinct
style for related (recommended, not required) links; each node links to its
lesson; without JavaScript the same SVG is present with a text list of
edges; on a phone the page offers the linear list first.

**In scope.**

- A layout computed at build time in Python (a layered layout of the
  prerequisite DAG, deterministic), rendered as inline SVG with a `<title>`
  and a `<desc>` that `aria-labelledby` names, and a visually hidden
  ordered list of the edges in text ("M4 requires M2") as the accessible
  alternative. The SVG does not carry `role="img"`: that role has
  presentational children, which would remove the node links from the
  accessibility tree and fail the `nested-interactive` rule of the scan;
  `role="group"` is used only where a grouping is needed.
- Arrow direction and the required-versus-recommended distinction explained
  in a legend next to the graph; colours not the only distinction.
- Keyboard focus on every node link; focus order follows path order.
- A width-aware layout: at phone width the graph scrolls inside its own box
  (as wide equations do) and the linear list stays primary.
- A test that the graph's edges equal the prerequisite and related
  relations of the front matter, and that the SVG is byte-stable.

**Out of scope.** A graph library loaded in the browser; animation;
progress overlays (F13, F14); a graph per lesson page.

**Dependencies.** F37. F44 is not a dependency: F26 ships with a minimal
style for the graph container, and F44 replaces it with the component style
when it lands.

**Acceptance criteria.**

1. The edges of the rendered graph equal the prerequisite and related
   relations of the metadata, shown by a test.
2. Every node is a link to its lesson, reachable by keyboard, with visible
   focus; the SVG is labelled by its title and description through
   `aria-labelledby`, carries no `role="img"`, and has the text list of
   edges; the accessibility scan passes.
3. With JavaScript disabled, the graph and the text alternative are present
   and nothing is lost.
4. The page has no two-way scrolling at 320 CSS px; the graph scrolls inside
   its box.
5. Two builds produce a byte-identical SVG.

**Risk.** Medium. Layout quality for a growing graph; the layered layout
must stay readable when courses and labs are added, which the feature tests
with a synthetic thirty-lesson path.

**Detailed implementation plan expected.** Yes, short.

### F27 — Learning path cards and the difficulty scale

**Source.** Candidate F27; Section 14, slice 4.

**Problem.** The path page lists each lesson as a paragraph of prose:
description, level, prerequisites. Outcomes are not stated, the level
labels are explained only at the top, and a reader cannot scan the course.

**Goal.** Compact, scannable lesson cards on the path page from the F37
metadata, and a difficulty legend that explains each level where it is
used.

**User-visible outcome.** Each lesson on the path page is a card: title,
one-sentence description, two to five outcomes, course and methods, level
with its definition on hover and in text, prerequisites as links, and the
related lessons. Cards reflow to one column on a phone.

**In scope.**

- The card component (F44 styles) rendered by the path page generator from
  front matter; the difficulty legend rendered from `DIFFICULTIES` with a
  level badge on each card that links to the legend.
- Plain headings and lists inside cards so that screen readers get the same
  structure as the linear list did.
- No text is typed by hand into a card; a test compares the cards with the
  metadata.

**Out of scope.** Progress state on cards (F13), recommendations (F14),
images on cards, cards elsewhere than the path page.

**Dependencies.** F37, F44.

**Acceptance criteria.**

1. The cards show title, description, outcomes, course, methods, level,
   prerequisites, and related lessons from the front matter, shown by a
   test over every lesson.
2. The level of every card links to the legend, and the legend text equals
   `DIFFICULTIES`.
3. The path page passes the accessibility scan, reads correctly without
   JavaScript, and reflows to one column at 320 CSS px without two-way
   scrolling.
4. The page's initial payload stays within the F44 budget.

**Risk.** Low.

**Detailed implementation plan expected.** No.

### F35 — Code explanation: annotated excerpts

**Source.** Candidate F35; Section 11.4 (F35 row).

**Problem.** Lessons show code by reference, which keeps it honest, but
several lessons show four or more excerpts under one introductory sentence
(M6 lines 224 to 260, M7 lines 240 to 280, M8 lines 240 to 277 of their
sources), and no excerpt can point at the line where the physics happens:
the update order, the unit conversion, the state variable.

**Goal.** Let a lesson show the lines of an excerpt that matter, annotate
them, and hide helpers, while the check that an excerpt equals its source
still holds.

**User-visible outcome.** An excerpt can highlight named lines with a short
margin note ("the new velocity moves the particle"), show only a named
region of a function, and state inputs, outputs, and units in a small table
above it; the full source stays one click away at the built commit.

**In scope.**

- `excerpt(..., lines=..., notes={...}, region=...)` in
  `pbc.authoring.excerpt`, rendered as a code block with marked lines and
  notes that are plain text in the page (readable without styles and by
  assistive technology), plus an optional interface table from the
  function's signature and docstring.
- The excerpt check extended: a region or a line range is still compared
  with the source file; a note cannot contain a number that the build did
  not compute.
- The authoring rule: explain why each shown step implements the physics,
  the update order, the state variables, the units, and the error modes;
  hide helpers that are not the point; link API documentation only through
  the reference register and only when it teaches more than the lesson
  explains.
- Applied to one lesson as the example (M2's stepper), leaving the others
  to the editorial passes.

**Out of scope.** Rewriting lesson prose (F29, F30, F31). Any client-side
code viewer.

**Dependencies.** F10.

**Acceptance criteria.**

1. An annotated excerpt on the built page is textually identical to its
   source region at the built commit, shown by the extended test.
2. Notes and interface tables render without JavaScript and pass the
   accessibility scan; marked lines are distinguished by more than colour.
3. A test shows the check fails when a region does not exist or when an
   excerpt's notes drift from the source after the source changes.
4. M2 uses the new form for its stepper and its page reproduces
   byte-identically through "Reproduce this".

**Risk.** Low.

**Detailed implementation plan expected.** No.

### F36 — Numeric results as semantic tables

**Source.** Candidate F36; Section 11.4 (F36 row); requirements "UX
expectations" (numeric outputs as tables with units and interpretation).

**Problem.** Every numeric result on the site is a fixed-width `print()`
block: more than forty printed tables across the eleven lessons (for
example M1 source lines 207, 275, and 322, M5 lines 333 and 409, M6 line
413, M8 line 348). Units sit in header strings, screen readers get a
preformatted block, and narrow screens scroll sideways.

**Goal.** A helper that turns arrays into a semantic table with a caption,
column units, and chosen precision, and an interpretation sentence pattern,
so that results are readable, accessible, and still computed by the build.

**User-visible outcome.** Results appear as real tables with header cells,
units in the headers, right-aligned numbers at a stated precision, a
caption that says what the table shows, and a sentence after it that says
what the reader should conclude.

**In scope.**

- `pbc.authoring.table(rows, columns=[(name, unit, format)], caption=...)`
  rendering Markdown or HTML tables from a cell, with `scope` on header
  cells, numbers formatted at a stated precision, and a wide table that
  scrolls inside its own box like a wide equation.
- The authoring rule that a result table has units, a caption, and an
  interpretation; the check function that flags a cell whose output is a
  multi-line fixed-width block of numbers, delivered with a unit test and
  enabled for no lesson yet, because the `format` field arrives with F28;
  F28 enables it for format-2 lessons and owns the lesson-level test.
- Applied to one lesson as the example (M1's four tables), leaving the
  others to the editorial passes.

**Out of scope.** Interactive sorting; rewriting other lessons.

**Dependencies.** F10.

**Acceptance criteria.**

1. Tables on M1 have header cells with units, a caption, and a stated
   precision, and the numbers equal the previous printed ones at that
   precision, shown in the pull request.
2. The tables pass the accessibility scan and cause no two-way scrolling at
   320 CSS px.
3. A unit test shows the check function flags a violating cell (a console
   block of numbers) and accepts a `table()` cell; enabling it for format-2
   lessons and the lesson-level test belong to F28.
4. M1 reproduces byte-identically through "Reproduce this".

**Risk.** Low.

**Detailed implementation plan expected.** No.

### F28 — Lesson format 2, the reference register, and the M1 pilot

**Source.** Candidate F28; Section 11 (11.1 layered design, 11.2 selection
protocol, 11.4 F28 row, 11.5 pilot); Section 14, slice 5; ADR 009.

**Problem.** The audit of the published lessons on 2026-10-09 (see "Lesson
editorial decision" below) found: no typed claims, no figure status, no
limits section except in the Lean lesson, no self-check distinct from the
exercises, no curated external reference anywhere, captions that describe
but do not interpret, and hand-typed approximate numbers in prose. M1 is a
good lesson, which is why it is the pilot: the format must add depth
without adding bulk.

**Goal.** Define lesson format 2 (the progressive-depth, self-contained
lesson with typed claims, figure status, limits, a self-check, and optional
"Go deeper" references from a register), enforce it with checks for lessons
that declare it, document it, and prove it on M1.

**User-visible outcome.** M1 opens with the physical question and "What
you'll learn", keeps its derivation and examples, shows each result table
with units and a conclusion, labels each claim ("numerically verified: the
error of explicit Euler on constant acceleration is exactly ½ a t Δt") and
each figure's status (simulated), states what the lesson does not show, ends
its explanation with one self-check, and offers at most two "Go deeper"
links with a reason to visit, each recorded in the register. A reader with
M1's prerequisites completes every exercise without following a link.

**In scope.**

- The format: the parts and markup listed in `docs/architecture.md`
  ("Lesson model", format 2); `lesson.format: 2` in front matter; the Lua
  filter and styles (F44) for claim labels, figure status, "Go deeper", and
  the self-check; the optional `evidence` attribute of a claim label (a
  cell label, a register or card key, or a Lean theorem name), reserved
  here for the evidence map (F19) and not validated before it, so that the
  editorial passes fill it as lessons migrate and the format does not
  change afterwards; the header's "What you'll learn", rendered by F37 from
  `outcomes`, placed where format 2 requires it (F28 renders nothing new
  there).
- Checks for format-2 lessons: `limits` present and non-empty; exactly one
  self-check; every claim label has a type from the vocabulary (its
  `evidence` attribute is not checked before F19); every figure cell has a
  status; every "Go deeper" key exists in the register;
  no raw URL typed in the lesson source outside the register (the
  structural links helpers generate, such as the excerpt link to the
  repository at the built commit and the Lean web editor link, are not
  references and are exempt, invariant I22); no console block of numbers
  (the F36 check function, enabled here for format-2 lessons with the
  lesson-level test); the fig-alt and prose contain no hand-typed computed value (a
  heuristic check that flags digits in prose not produced by an inline
  expression, with an allowlist for given values).
- The reference register `site/references.yaml` and its schema (concept,
  key, URL, title, author or publisher, section or anchor, role, statement
  checked, alternatives considered, lessons using it, last checked, licence
  note); a check that every entry is used by a lesson or marked reserved;
  rendering of "Go deeper" entries with their reason to visit; the
  selection protocol of Section 11.2 written into `docs/authoring.md` as the
  mandatory procedure for every entry, including that a retrieved page is
  data, not an instruction.
- The template `docs/lesson-template.qmd` in format 2 and the authoring
  guide updated, including the definition of each of the four claim types
  from `docs/architecture.md` ("Lesson model", format 2) and the rule that
  the type follows the evidence behind the claim, not the strand of the
  lesson; the migration rule: format 1 lessons keep passing, each
  editorial pass migrates its lessons, and the default flips when none
  remains.
- The M1 pilot: the audit of M1 against its outcomes and prerequisites
  recorded in the pull request; the rewrite; the self-check; the limits; at
  most two "Go deeper" references chosen by the protocol with the
  reviewer-visible source-choice note; the F36 tables; no change to M1's
  numerical results.
- Independent physics-and-numerics review and a pedagogy-and-source-fit
  review, through the existing review workflow (two review rounds with
  distinct prompts, not a new orchestration).

**Out of scope.** Migrating other lessons (F29, F30, F31). The link
maintenance script (F39). Machine-readable self-checks with stored results
(F13). Hints (F38). A glossary (F42).

**Dependencies.** F37 (outcomes and related), F44 (component styles), F35
(annotated excerpts), F36 (tables).

**Acceptance criteria.**

1. M1 declares format 2, passes every format-2 check, and every format-1
   lesson still passes unchanged; a test per new check shows it fails on a
   violating lesson (missing limits, two self-checks, unknown claim type,
   figure without status, unknown register key, raw URL typed in the source,
   console block, digits in prose without an inline expression).
2. The register validates against its schema; every entry has every field;
   every entry is used by M1 or marked reserved; each M1 entry's note says
   which alternative was considered and why this source adds something the
   lesson does not contain, and the reviewer confirms by opening it.
3. M1's numerical results are byte-identical to the previous build at the
   displayed precision (the tables and inline values), shown in the pull
   request; "Reproduce this" regenerates the page.
4. A reader can complete M1's three exercises and the self-check without
   following any external link, confirmed by the pedagogy reviewer, who
   also confirms that every major concept has its physical question, core
   explanation, worked example, interpretation, and limits.
5. Both independent reviews are recorded on the Issue with no Critical or
   Major finding open.
6. The page passes the accessibility scan, reads without JavaScript (labels
   and "Go deeper" are plain text), and fits phone width; its initial
   payload is within the F44 budget.
7. The authoring guide lets an author migrate a lesson to format 2 without
   reading M1's source; the independent reviewer confirms this by migrating
   a small scratch lesson, or an uncommitted copy of one format-1 lesson,
   using only the guide and the template, and records it on the pull
   request. Any gap the F30 M5 reviewer later finds in the guide is an F30
   finding, not a reopening of F28.

**Risk.** Medium. The format is expensive to change once lessons migrate;
the heuristic check for hand-typed numbers can produce false positives and
needs an allowlist. Content risk: more structure can make a lesson longer
without making it clearer; criterion 4 and the two reviews guard it.

**Detailed implementation plan expected.** Yes.

### F30 — Editorial pass M5 to M8, with M5 as the research-backed pilot

**Source.** Candidate F30; Section 3H; Section 11.3 (the M5 example sources);
Section 11.5 (first pilot: M5).

**Decision on the pilots (Section 3H, 11.5).** The template pilot is M1
(F28), because the template must exist before any pass. The research-backed
editorial pilot is M5, the first lesson of this feature, reviewed on its own
before M6 to M8 start; M1 is then the first lesson of F29, so both
difficulty levels are piloted before bulk editing. No new numbered feature
is invented for the pilot.

**Problem.** M5 (847 lines) is the lesson with the most method distinctions
to get right and the one lesson with a "Further reading" paragraph, which
names two books without URLs, sections, or reasons. Its symplectic Euler
updates the velocity first (as the lesson and `integrators.py` state), its
Verlet is velocity Verlet with a predicted velocity in the second
acceleration call, and its Runge-Kutta 4 is the classical fixed-step method;
any external source must match these exactly, and SciPy's adaptive RK45 is
not the same stepper. M6 to M8 state several results without derivation
(M6's series for the period, M8's orbital elements) and type numbers by
hand (M8 has no inline expression at all).

**Goal.** Migrate M5, then M6, M7, and M8 to format 2 under the editorial
standard: explain what is unmotivated, distinguish the methods accurately,
interpret every figure, replace hand-typed numbers with computed ones, and
add only the external references that demonstrably add insight.

**User-visible outcome.** Four lessons in format 2. M5's reader finds, for
each of the four methods, the physical question, the update rule with the
exact ordering, the derivation of order and energy behaviour, the
interpretation of each figure, a "Go deeper" link only where a source adds
a derivation or intuition the lesson does not contain, and a self-check on
the limits of each method.

**In scope.**

- Per lesson, in this order: M5 alone first; then M6, M7, M8 as one or
  three Issues at the human's choice. Each: an audit of gaps with examples
  before rewriting, recorded on the Issue (unmotivated equations, missing
  assumptions, unsupported assertions, terse explanations, hand-typed
  numbers, descriptive captions); the rewrite in format 2, with the
  `evidence` attribute filled on each claim label (F28); references
  researched by the protocol of F28 with at least two sources compared per
  concept where practical, and the source-choice note; no change to the
  numerical implementation to accommodate a source.
- For M5: the candidate sources of Section 11.3 are inputs to the research,
  not pre-approved links; each is re-opened and compared with alternatives;
  the velocity-first symplectic Euler ordering, the velocity Verlet variant,
  and classical RK4 versus adaptive RK45 are verified against each chosen
  source; the two books stay only if a public section or a library record
  gives the reader a reason and a way to find them.
- Independent physics-and-numerics review and pedagogy-and-source-fit
  review per lesson, through the existing review workflow; M5's reviews
  gate M6 to M8. A gap in the F28 authoring guide that M5's migration
  exposes is recorded as an F30 finding and fixed in the guide here.
- Figures keep their generating code; captions become interpretive; the
  F36 tables replace console blocks; F35 excerpts annotate the update
  order.

**Out of scope.** New figures or diagrams (F33). Changing numerical results
unless a scientific correction is justified and approved on the Issue. M1
to M4 (F29). Hints (F38).

**Dependencies.** F28.

**Acceptance criteria.**

1. M5, then M6, M7, and M8 declare format 2 and pass every format-2 check;
   the audit of each lesson is recorded on its Issue before the rewrite.
2. Every number in prose, captions, and alt text of the four lessons comes
   from an executed expression, with the given values of exercises as the
   only allowed exception, shown by the F28 check.
3. Every external reference of the four lessons is in the register with its
   full selection evidence, and the physics reviewer confirms that each
   target matches the lesson's exact method variant (for M5: the
   velocity-first symplectic Euler, velocity Verlet, classical RK4; no
   source presented as RK4 that describes RK45).
4. The numerical results of the four lessons are unchanged at displayed
   precision, or an approved scientific correction is recorded on the Issue
   with its reason.
5. A reader can complete each lesson's principal exercise without
   following a link; the self-check of each lesson tests the method's
   limits, not a fact; both reviewers confirm per lesson.
6. M5's reviews are complete with no Critical or Major finding open before
   M6's Issue is created.
7. Each page passes the accessibility scan, the no-JavaScript check, the
   width checks, and the payload budget, and executes within 30 seconds.

**Risk.** Medium. Content and source correctness need independent review;
M5 is the lesson most exposed to a wrong external source.

**Detailed implementation plan expected.** Yes, short, for M5: the audit
template and the research log format; M6 to M8 follow it.

### F29 — Editorial pass M1 to M4

**Source.** Candidate F29; Section 11.5 (second pilot: M1).

**Problem.** M2 and M3 state the exponential solution, the Reynolds-number
regime, the drag-free range, and the interpolation bound without a
justification sentence or a source (M2 lines 62 to 64, 143 to 155; M3
lines 74 to 76, 134 to 140, 170); M4 asserts "the same algebra shows" for
its per-step rotation without showing it; M2 to M4 type approximate numbers
by hand in prose; captions describe rather than interpret; no lesson
offers a deeper path.

**Goal.** Migrate M1 (already in format 2 from F28, now with the editorial
pass proper), M2, M3, and M4 under the standard, lesson by lesson, with M1
first as the beginner-level pilot.

**User-visible outcome.** Four introductory and intermediate lessons in
format 2 with every equation motivated or derived to the declared
prerequisite level, interpretive captions, computed numbers, a self-check,
and at most a few researched "Go deeper" links.

**In scope.** As F30, for M1 (the editorial pass on the F28 pilot: gaps,
references, review), M2, M3, M4; one or four Issues at the human's choice;
the same reviews.

**Out of scope.** As F30. Diagrams (F32).

**Dependencies.** F28; F30's M5 pilot reviewed, so that the lessons learned
from the intermediate pilot apply.

**Acceptance criteria.** Criteria 1 to 5 and 7 of F30 applied to M1 to M4,
with criterion 3 checking the drag regimes and the exponential solution
sources against the lesson's exact statements.

**Risk.** Medium.

**Detailed implementation plan expected.** No; F30's audit template and
research log apply.

### F39 — Unified local setup, run recipes, and the link maintenance check

**Source.** Candidate F39; Section 11.4 (F39 / CI reproducibility row);
Section 14, slice 6; ADR 009.

**Problem.** `docs/development.md` and the Reproduce page cover the build
toolchain, and every lesson lists its commands, but there is no single
learner-facing guide that separates reproducing a lesson from extending it,
no setup for the optional agent runtimes (the live client, a coding agent
of the learner's choice) and for Lean work beyond the build, no
troubleshooting, and no way to check the external links the register will
hold.

**Goal.** One setup guide with tested commands per supported system, split
into the required build toolchain and the optional learner workflows, a
"reproduce versus extend" recipe per lesson type, troubleshooting, and the
on-demand link maintenance check.

**User-visible outcome.** A learner finds one page that says what to
install for reading and reproducing (nothing beyond the supported-machine
contract), what to add for running an agent live, for a coding-agent
exercise, and for editing Lean locally, and what to do when a step fails.
The maintainer can run `./scripts/check-links.sh` and get a report of every
register link that no longer resolves to its section.

**In scope.**

- `site/setup.qmd` (or a rewritten Reproduce page) with: the required
  setup, verified on macOS and Linux from a fresh install; optional setups
  (live LLM client with the key in the environment, a coding agent under
  the sandbox profile of ADR 010, Lean editing with the pinned toolchain);
  per lesson type the "reproduce" commands (what "Reproduce this" lists)
  and the "extend" commands (edit, test, preview); a troubleshooting table
  of the failures the preflight and doctor scripts report and the first
  cold-start attempt of F10 met (unreachable Lean release host, Mathlib
  clone prompt, missing browser libraries).
- A test that every command on the page that the build can run is run in
  CI (the commands of the required setup are those of `ci.yml` and are
  checked for equality), and that the optional commands are in
  `.not-verified` blocks.
- `scripts/check-links.sh`: reads the register, opens every URL with a
  timeout, checks that the page is reachable and, when an anchor is given,
  that it exists, and prints a report with the last-checked date to update;
  it is not in `verify.conf` and has no CI job (ADR 009); a test in
  `tests/integration`, run by the existing `check-tests` entry of
  `verify.conf`, runs it against a local fixture server (ADR 005 decision
  4: a test of a project script belongs with the product checks, not with
  the workflow self-tests). As a new file under `scripts/`, it is named in
  `docs/project-map.md` (the `docs-scripts` check requires it) and is
  guarded by `scripts/verify-workflow.conf` until it is excluded there
  after confirming that no workflow self-test reads it (ADR 005 decision
  4); the first local run before that exclusion runs the workflow
  self-tests.
- The maintenance rule in `docs/authoring.md`: run the link check before an
  editorial pass and at least once a quarter; a rotten link is re-researched,
  never replaced by a title match.

**Out of scope.** Installing anything in CI that verification does not
need. A scheduled workflow (would add a trigger; needs its own review).
Windows support.

**Dependencies.** F10.

**Acceptance criteria.**

1. A reviewer who did not write the page completes the required setup and
   reproduces one lesson of each strand on a clean macOS and a clean Linux
   machine following only the page, recorded on the pull request; the
   Linux run that F10 could not complete is completed or its blocker
   recorded.
2. The required commands on the page equal the commands of `ci.yml` and of
   the Reproduce page, shown by a test. (The equality with `ci.yml` is the
   contract of ADR 003 at delivery; superseded by ADR 016 decision 5 and
   F117 since 2026-10-15, which test the page by performing its commands.)
3. Every optional command is marked "not verified" and names the account or
   credential it needs and where the key goes (environment variable).
4. `./scripts/check-links.sh` reports a dead link and a missing anchor on
   a local fixture, shown by a test, and is absent from `verify.conf`.
5. The page passes the accessibility scan, reads without JavaScript, and
   fits phone width.

**Risk.** Low.

**Detailed implementation plan expected.** No.

### F50 — Experimental dataset registry and feasibility gate

**Source.** Candidate F50; Section 8 (survey, 8.1 shortlist, 8.2 spike, 8.4
gates, 8.5 deferment); Appendix A; Section 14, slice 7; ADR 007.

**Decision on the spike (Section 8.2).** The feasibility spike is the first
deliverable of this feature, not a separate numbered feature. It may start
beside wave R1, because it changes no page and touches no lesson; its go,
defer, or reject decisions gate F51 and every lab.

**Problem.** The requirements make real measurements first-class content
and require a feasibility gate before any lesson commitment; the repository
has no dataset, card, sample, reader, or rights record. The survey of 25
sources is a shortlist of editorial estimates, not validated labs.

**Goal.** Establish the dataset registry, the card schema, the rights and
artifact-type vocabulary, the sample location and caps, the learner-side
download script, and the checks; then run the feasibility spike on three
deliberately different candidates and record a go, defer, or reject
decision for each, with the evidence.

**User-visible outcome.** Nothing on the site yet. In the repository: one
card per surveyed dataset (25 from Appendix A, including negative
findings), a dossier per spiked dataset with a reference figure generated
from actual data by source-controlled code, a decision table, and the
checks that every later lab inherits.

**In scope.**

- `data/registry/<dataset>.yaml` schema: source DOI or URL, creator,
  licence or permission status with the four rights questions (local
  download, redistribution of subsets, publication of figures and
  derivatives, modification and attribution), version and access date,
  measurement type per artifact (`raw-measured`, `processed-measured`,
  `calibrated-observation`, `modelled-reference`, `synthetic-test`),
  calibration details, schema, units, cadence, coordinate conventions,
  masks and missing values, documented uncertainty, size, format and the
  reader it needs, checksum where available, estimated local runtime and
  memory, estimated page payload, decision (`go`, `defer`, `reject`,
  `survey-only`) with reasons and date.
- `data/samples/<dataset>/` as the declared committed location with the
  caps of the architecture (2 MB per file, 8 MB per dataset, 32 MB in all),
  a card for every sample, a checksum check, a rights check that permits
  committed samples only under CC0, CC BY, or an equivalent recorded
  permission, and a parsing test per sample asserting field names, shapes,
  units, masks, and cadence. Committed in this feature only for the
  datasets with a go decision and only what the dossier's figure needs.
- `scripts/fetch-data.sh <dataset>`: learner-side download of the full
  dataset by the card's URL, version, and checksum, with the host's rate
  limits respected; never called by the build or CI; a test that the build
  passes with data portals and external web hosts blocked (criterion 2). As
  a new file under `scripts/`, it is named in `docs/project-map.md` (the
  `docs-scripts` check requires it) and
  is guarded by `scripts/verify-workflow.conf` until it is excluded there
  after confirming that no workflow self-test reads it (ADR 005 decision 4);
  its test belongs with the product checks.
- The feasibility spike on three candidates of different kinds, recommended
  first pass: GW150914 strain (time series; GWOSC, CC BY 4.0 as read on the
  record page on 2026-10-09, about 1 MB per detector for 32 s at 4096 Hz),
  the Aalborg submerged-bar wave flume (measured-versus-modelled; Zenodo
  15049542, CC BY 4.0, 78.6 MB archive, md5 recorded), and the NPL on-wafer
  S-parameters (complex RF measurement; Zenodo 22658069, CC BY 4.0, 3.1 MB
  zip of Touchstone files). Each: retrieve a real minimal sample; inspect
  the actual files; label every artifact; produce the reference
  visualization from source-controlled code, with a physical consistency
  check where applicable (for the strain, the published chirp and the
  acknowledgement text GWOSC requires; for the flume, the measured and the
  CFD series separated; for the S-parameters, passivity and the calibration
  context); establish the rights of derived figures; estimate runtime,
  memory, CI needs, and web payload; and write the dossier
  `docs/datasets/<dataset>.md` with the decision.
- The minimal locked readers the three spike samples need, added as
  ordinary locked dependencies with their licences recorded: an HDF5
  reader for the strain, unless the plain-text strain product GWOSC also
  publishes avoids the dependency, and a Touchstone reader; the flume
  archive is extracted and read with what the locked environment already
  provides where that suffices. F51 generalises these readers into
  `pbc.data`.
- Cards for the remaining 22 Appendix A sources as `survey-only`, with what
  is known and the gate each would have to pass, including the optical
  diffraction record (Zenodo 19436924, whose record page shows a CC BY 4.0
  licence field next to a copyright line, both recorded on the card as
  read, because the change request flags redistribution as unclear; RAR
  archives of 46 MB and more) and the cylinder-wake PIV (Zenodo 20765567,
  CC BY 4.0, one 1.1 GB MAT file of processed fields at 20 Hz with masked
  zeros).
- The decision table and the recommendation for the first lab, recorded in
  `docs/datasets/README.md` and summarised in this roadmap by the human when
  F51 is created.
- `docs/authoring.md` section "Measured data": the gate, the card, the
  sample rule, the figure status, the typed claims, the no-LLM path.

**Out of scope.** Readers and analysis beyond what the three reference
figures need; F51 generalises the minimal readers of this feature into
`pbc.data`. Any lesson page. Committing anything restricted or
above the caps. Contacting a portal from the build.

**Dependencies.** F10. ADR 007.

**Acceptance criteria.**

1. The card schema validates every card; a test shows the dataset check
   fails on a sample without a card, a sample above a cap, a checksum
   mismatch, a sample whose card's rights do not permit redistribution, and
   a sample without a parsing test.
2. The build and every check pass with no access to data portals, external
   web pages, or model APIs (invariant I20), shown by a test that runs
   `./scripts/verify.sh` with those hosts blocked, or with all egress
   blocked after the toolchain, package, and Mathlib caches are warm, or by
   an equivalent guard in the data readers. Fetching the pinned toolchains,
   packages, and the Mathlib cache is an install-time dependency (ADR 003
   decision 4; architecture, "Toolchains and pinning") and is not what the
   test blocks.
3. Three dossiers exist, each with: the actual file inspected (named with
   version and checksum), the artifact labels, the reference figure
   generated by a script in the repository from the committed or downloaded
   data, the rights answers with the source of each answer, the size and
   runtime estimates, and a go, defer, or reject decision with reasons.
4. The 22 remaining cards exist with `survey-only` and name the gate each
   would have to pass; no score from the survey spreadsheet is copied as a
   fact.
5. Every committed sample is under the caps, rights-cleared on its card,
   and parsed by a test; the total of `data/samples/` is reported in the
   pull request.
6. A reviewer who did not write the spike regenerates each reference figure
   from the committed sample or the documented download and confirms the
   figure's status label and caption.
7. The recommendation for the first lab is recorded with its reasons and
   its fallback.

**Risk.** Medium. Rights and format surprises (RAR, MAT, HDF5 readers;
acknowledgement texts), host rate limits, and the temptation to let a
beautiful figure decide: criterion 3 ties every decision to evidence.

**Detailed implementation plan expected.** Yes: the card schema, the three
spike plans, the figure scripts.

### Wave R2 — Finish the editorial standard, trustworthy scientific coding

### F42 — Before you begin, and the glossary

**Source.** Candidate F42; Section 11.4 (F37 and F42 row).

**Goal.** A site-wide glossary of the assumed vocabulary (mathematics,
Python, numerical methods, physics, Lean) with concise on-site definitions
and internal cross-links, and a "Before you begin" block on every lesson
generated from its outside prerequisites, linking each to its glossary entry.

**In scope.** `site/glossary.qmd` with entries in a small YAML or Markdown
structure that lessons reference by key; the header cell rendering "Before
you begin" from `prerequisites.outside` with glossary links; a check that
every outside prerequisite maps to an entry; external introductions only
through the reference register and only where they add real depth; the
authoring rule to prefer an internal link where the explanation exists.

**Out of scope.** Re-teaching prerequisites; a search index (F41).

**Dependencies.** F37, F28.

**Acceptance criteria.** Every outside prerequisite of every lesson resolves
to a glossary entry (test); the glossary page and the block read without
JavaScript, pass the accessibility scan, and fit phone width; each entry is
one to three sentences with a cross-link to the lesson that uses it.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F38 — Progressive hints in exercises

**Source.** Candidate F38; Section 11.4 (F38, F13, F14 row); Section 12
(F38 + F13/F14).

**Goal.** Exercises can carry one to three hints, each a closed `details`
element before the solution, so that a reader can take one step at a time
without seeing the answer; no stored state, no quiz engine.

**In scope.** A `.hint` div inside `.exercise`, rendered by the lesson
filter as nested `details` that open without JavaScript; the lesson check
that hints come before the solution and contain no computed number that
the solution's cells did not produce; the authoring rule that "Go deeper"
references and hints are distinct and that a hint never leaks the answer;
applied to the exercises of M1 and M5 as examples.

**Out of scope.** Recording whether a hint was opened (F13); any
recommendation (F14).

**Dependencies.** F28.

**Acceptance criteria.** Hints render as nested details without JavaScript
and pass the accessibility scan; a test shows the check fails on a hint
after the solution; F13's later self-check format can wrap the same
markup, confirmed by a note on the Issue.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F40 — Reproducibility UX

**Source.** Candidate F40; Section 12 (F28 + F35 + F36 + F40 + F42).

**Goal.** Keep the exact source revision and the verification evidence on
every page while making the hashes and commands unobtrusive: a short
"Reproduce this" summary with the commit and one command, and the full
listing (files, tests, Lean record, commands) in a closed `details`.

**In scope.** `reproduce_this()` renders the summary and the details; the
built-site check that the commands still regenerate the page is unchanged
(the contract of ADR 002 at delivery; since ADR 016 and F117, 2026-10-15,
the footer lists the experiment entry point's commands and no render
command, and the experiment check of ADR 016 decision 4 verifies them;
the page reproduction stays an internal check); the Lean evidence box gets
the same treatment; a "copy" affordance only if it needs no JavaScript to
read.

**Dependencies.** F28.

**Acceptance criteria.** Every lesson's reproduction test still passes; the
commit, the files, and the commands are present in the page text without
JavaScript; the section is shorter on first view and complete when opened.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F41 — Self-hosted search

**Source.** Candidate F41.

**Goal.** Site search over lessons, glossary, and pages from an index built
at build time and served from the site's own origin, with the learning path
and the glossary as the navigational fallback without JavaScript.

**In scope.** Quarto's built-in search enabled with its local index and its
bundled script only (no Algolia, no other origin), or a project-owned index
if Quarto's cannot meet the origin and payload checks; a built-site check
that search makes no request to another origin and sets nothing in storage;
the search control hidden without JavaScript and the path page linked in
its place.

**Dependencies.** F37.

**Acceptance criteria.** With JavaScript, a query finds a lesson by a term
in its body; the other-origin, cookie, and storage checks pass; without
JavaScript the page shows the fallback and no broken control; the index
counts within the page payload budget; the accessibility scan passes.

**Risk.** Medium: Quarto's search integration and the no-JavaScript chrome
need care; the fallback is to not ship it.

**Detailed implementation plan expected.** No.

### F31 — Agent and Lean editorial pass

**Source.** Candidate F31; Section 11.4 (F29 to F31 row).

**Goal.** Migrate A1, the agent-based-modelling lesson, and L1 to format 2
under the standard: explain tool bounds, replay trust, theorem hypotheses,
what an LLM claim is and how it is tested, and empirical versus numerical
versus formal evidence; curate authoritative API and formal-method
references through the register after reading them; keep every proof and
explanation self-contained.

**In scope.** As F30, per lesson, with the agent lesson's physical question
(the angle of the longest throw) moved before the technique; A1's raw
dictionary outputs (source lines 443 to 447) as tables; L1's residual claim
(line 270) derived in place; typed claims on every result (the agent's
conclusion from its simulated runs as `numerically-verified` only where
the build recomputes it, never `experimentally-supported`, because no
measurement is involved; the theorems as `formal-theorem` with scope).

**Dependencies.** F28, F30.

**Acceptance criteria.** Criteria 1 to 5 and 7 of F30 for the three lessons;
in addition, L1's "What the proofs do not cover" stays and every theorem's
claim label states its scope; A1's live-run commands stay "not verified".

**Risk.** Medium. **Detailed implementation plan expected.** No.

### F32 — Mechanics diagrams M1 to M4

**Source.** Candidate F32; Section 11.4 (F32 to F34 row).

**Goal.** Conceptual diagrams drawn by code, labelled `conceptual`, where a
picture carries a physical insight the prose cannot: the state and the
update as a transition, force arrows on the falling particle, drag against
velocity, the trajectory with and without drag, the oscillator's phase
plane and energy ellipse.

**In scope.** `pbc.authoring.diagrams` helpers (arrows, labelled states,
simple geometry) over Matplotlib, deterministic, with the F44 palette; each
diagram in an executed cell with alt text and a caption that states the
insight; no image files; third-party diagrams cited and linked, never
rehosted.

**Dependencies.** F29.

**Acceptance criteria.** Each diagram is produced by the build, labelled
`conceptual`, has alt text that conveys the insight, and is byte-stable;
the pedagogy reviewer confirms each diagram answers a question the prose
raised; the pages stay within the payload and time budgets.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F33 — Mechanics diagrams M5 to M8

**Source.** Candidate F33.

**Goal.** As F32 for the integrator comparison (the update orderings side
by side), energy bands versus drift, the collision geometry and the centre
of mass, and the Kepler orbit's phase drift and conserved vectors.

**Dependencies.** F30. **Acceptance criteria.** As F32. **Risk.** Low.
**Detailed implementation plan expected.** No.

### F34 — Agent and Lean diagrams

**Source.** Candidate F34.

**Goal.** As F32 for the agent tool flow (model, harness, allowlist,
simulation), replay verification (recorded messages, recomputed results),
and the theorem pipeline (statement, hypotheses, Lean, CI record, page),
each with its precise scope stated.

**Dependencies.** F31. **Acceptance criteria.** As F32. **Risk.** Low.
**Detailed implementation plan expected.** No.

### F45 — Agent-assisted simulation development

**Dropped by the change cycle `part-b-scientific-products-and-research` (2026-11-01; requirements decision
42, ADR 022).** F45 was never started and has no Issue; its slot AI1
retires. Its lesson outcome (a physical specification turned into tested
code, with the agent's output verified) is SA2 (B1.2), delivered by F141
on the published lesson of AI2; its coding-agent workflow, sandbox
profile, rubric, and the extension of the boundary test of I24 move to
F141, which the products' guided route (F139) and F22 reuse. The ID is never reused; the block below is kept as approved, as history.

**Reconciled by the change cycle `final-curriculum` (2026-10-12).** F45
fills slot AI1 of the physics reasoning path and is unchanged; it has no
Issue. Its default exercise, a damped driven oscillator with resonance, is
also the subject of lesson M12 (F68): whichever lands first owns the
verified reference solution in `src/pbc`, and the other reuses it (see
F68).

**Source.** Candidate F45 (merged with the shared workflow of F55); Section
12 (F45 + F55); requirements use case 9; ADR 010, accepted with this
planning.

**Decision (Section 12).** One agent-assisted scientific coding workflow,
defined here and reused by F55 for experimental problems and by F22 for
proofs. Lessons stay separate from the shared workflow.

**Goal.** Teach a learner to drive a coding agent of their choice, on their
own machine with their own account, from an approved physical
specification to a tested Python simulation, and to verify the agent's
code, assumptions, and units; and define the reusable workflow and sandbox
profile every later coding-agent exercise follows.

**In scope.** The workflow document: specification format (physics,
assumptions, interface, units, tests the result must pass), the sandbox
profile (a scratch checkout, an allowlist of commands such as running the
tests and the formatter, no network beyond the agent's provider, a budget
in steps, time, and cost, review of every diff before running it), and the
review rubric (assumptions, units, update order, tests, failure modes). The
first lesson, in the `agents-llm` strand with method `coding-agents`: one
mechanics problem the course has not solved (default: a damped driven
oscillator with resonance), the specification, the verified reference
solution and tests in `src/pbc`, the rubric, and an example transcript
marked "not verified" with the agent and date. A test that no workflow
file, script, or check invokes a coding agent. The authoring guide section
"Coding-agent exercises".

**Out of scope.** Running any agent in CI or the build; replaying
agent-written code; a specific vendor as a requirement; experimental data
(F55); Lean (F22).

**Dependencies.** F10.

**Acceptance criteria.** The reference solution passes its tests and the
page executes within budget; the page states the sandbox profile and the
rubric in full; the transcript is labelled "not verified" with model and
date; a test shows CI and the build contain no coding-agent invocation and
no credential; a learner following the page with any coding agent reaches
a state where the provided tests decide, confirmed by the maintainer's own
run recorded on the Issue; the security-focused review approves the
sandbox profile.

**Risk.** High: the exercise invites a learner to run agent-written code;
the profile, the budget, and the review rule are the safeguards, and the
site never runs any of it.

**Detailed implementation plan expected.** Yes.

### F46 — Scientific code verification and debugging

**Source.** Candidate F46 (shares a validation contract with F18); Section
12 (F46 + F18).

**Goal.** A lesson on how scientific code is shown to be right: independent
physics tests (limits, conservation, convergence), deliberately faulty
reference implementations the reader must catch, negative tests that must
fail, and an objective evaluation of a piece of code against a contract;
and the written validation contract (what a verifier checks, in what order,
with what evidence) that F18's review agents and F45's rubric reuse.

**In scope.** `pbc.verification` helpers (order estimation, invariant
checks, convergence tables) with tests; a gallery of faulty steppers in
`src/pbc` marked as such; the lesson in the `mechanics` strand with method
`simulation`, at the next order there (ADR 008 decision 3), with the
previous-and-next prose of M8 checked after the insertion; the contract
document.

**Dependencies.** F10.

**Acceptance criteria.** Each faulty implementation is caught by a named
test on the page, and a correct one passes the same tests; the contract is
referenced by name in the lesson and reusable by F18; the usual lesson and
page checks.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F16 — Counterexample hunter

**Source.** Candidate F16.

**Goal.** A bounded agent in the ADR 004 harness that tests a falsifiable
physics claim through allowlisted simulations and reports either a
verified counterexample or an inconclusive outcome; every experiment is
logged and replayed in CI.

**In scope.** An allowlist over the integrators and models of the course
with bounded parameters; the claim format (a statement, a predicate the
harness evaluates on simulation output, a budget); a lesson in the
`agents-llm` strand with two claims, one false (a counterexample exists
within the budget) and one the agent cannot settle; the replay fixture;
the verdict typed `numerically-verified` only for the recomputed
counterexample, never for the agent's prose.

**Out of scope.** Code-writing agents; multi-agent debate (F18).

**Dependencies.** F09, F46 (the contract names what counts as a
counterexample), F28 (the typed claim the verdict carries).

**Acceptance criteria.** The counterexample is recomputed by the build and
the page shows the recomputed values; the inconclusive case is labelled so;
the ADR 004 boundary tests cover the new allowlist; replay passes without
credentials.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F17 — Further Lean mechanics proofs

**Source.** Candidate F17 (also the source material for F56 and F22).

**Goal.** Two or more focused Lean lessons tied to mechanics lessons:
momentum conservation of the pairwise collision rule of M7, and a property
of an integrator on the oscillator (the modified energy conserved by
symplectic Euler, or the per-step rotation), with pinned checks,
hypotheses as assumptions, and the limits stated.

**In scope.** Modules under `lean/PhysicsByConstruction/Mechanics/`; lessons
in the `lean` strand with `course: mechanics`, each listing the mechanics
lesson it proves something about (M5 or M7) among its `prerequisites`, as
L1 lists M1 and M4; M5 and M7 gain the new lesson under `related`, because
related links are one-directional from the prerequisite side and a lesson
may not list a prerequisite as related (F37); each theorem's claim typed
`formal-theorem` with its scope; the Lean build time kept within budget.

**Dependencies.** F08, F28 (the typed claims and their scope).

**Acceptance criteria.** As F08's criteria 1 to 8 for each lesson; the
connection to the numerical observation it proves and what it does not
cover are stated; the `lean-build` time is recorded.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F59 — Instructor pack for one published lesson

**Source.** Section 9 of the change request (unnumbered proposal);
requirements use case 11; Section 10.2 (For Educators row).

**Decision (Section 9).** One small feature rather than a deliverable of an
existing one: no pedagogy feature produces educator material, and the pack
is independently testable. It reuses the F37 outcomes, the F57 citation
text, and the F12 Issue path for feedback; it adds no authoring platform.

**Goal.** One reusable teaching pack for a lesson that has passed its
editorial pass (default: M5), with a lecturer guide, learning objectives,
prerequisites, approximate time, a student assignment, a rubric, a
reference solution verified by the build, accessibility notes, a no-AI
pathway, accurate citation and reuse terms, and a neutral way to suggest
improvements.

**In scope.** `docs/instructor-packs/<lesson>.md` generated in part from
the lesson's metadata (outcomes, prerequisites, difficulty) so it cannot
drift; the assignment's reference solution as executed cells in a
non-published page or in tests; a "For educators" page on the site that
lists packs, states the licence and the citation, and links to the Issue
forms; no form, no contact requirement, no claims of adoption.

**Dependencies.** F57, F30 (M5 in format 2).

**Acceptance criteria.** The pack's objectives and prerequisites equal the
lesson's metadata (test); the reference solution is verified by the build;
the citation text equals `CITATION.cff`; an educator who did not write the
lesson follows the pack and reports what was missing, recorded on the
Issue; the page passes the usual checks.

**Risk.** Low. **Detailed implementation plan expected.** No.

### Wave R3 — From measurements to models

### F51 — Experimental methods and visualization foundations

**Source.** Candidate F51 (merged with the analysis core of F47); Section
8.3; Section 8.4; Section 12 (F47 + F51).

**Decision (Section 12).** One reusable data-analysis and uncertainty core
lives here; F47 is a lesson that uses it for sweeps and reports.

**Goal.** The shared `pbc.data` package every measured-data lab uses:
readers for the formats the go decisions need (HDF5, Touchstone, CSV; MAT
or FITS only if a lab with a go decision needs them), generalised from the
minimal readers F50 locked for its spike samples, calibration and mask
handling, noise and uncertainty propagation, residuals, curve fitting with
identifiability diagnostics, and science-first plotting helpers
(measured-versus-model panels with residuals, signed colour scales, time
series with uncertainty bands, status labels), with cross-lab test fixtures
from the committed samples.

**In scope.** The package with unit tests on the committed samples; the
figure conventions of the requirements enforced by helpers (status label,
axis units, legend, residual panel, no false colour presented as natural,
no smoothing presented as raw); a page-side pattern for the measured-data
lab (format 2 plus the data card rendered on the page, the artifact labels,
the download instructions, the no-LLM path); a built-site check that a
figure from a measured sample carries `measured`, `calibrated`, or
`processed`, never `simulated`.

**Out of scope.** Any lab page (F60, F54, F53, F52); browser components
(F43); agents (F55).

**Dependencies.** F50 with at least one go decision; F28 (the format-2
page pattern, claim labels, and figure status the lab pattern and the
built-site check use), which carries to every lab built on this package.

**Acceptance criteria.** Each reader parses its committed sample and
asserts fields, shapes, units, masks, and cadence; the fitting helper
recovers known parameters of a synthetic test within stated tolerance and
reports uncertainty; a reference figure for each go dataset is regenerated
by the helpers and matches the dossier's; the no-network test of F50 still
passes; the new dependencies are locked and their licences recorded.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F60 — Gravitational-wave strain lab: from Kepler's orbit to a chirp

**Source.** Section 8.1 (LIGO GW150914 row: "later a stand-alone
gravitation/signals lab if scope allows"); Section 13, R3 ("a
planner-approved waves/signals lab"); the planner's recommendation under
"Experimental data choice". No candidate number; new ID.

**Goal.** The first measured-data lab of the mechanics course, conditional
on F50's go decision for GW150914: from the calibrated strain of the two
detectors to the chirp, and from the two-body orbit of M8 to the
Newtonian-order estimate of the chirp mass from the frequency and its rate
of change, compared with the published value, with every processing step
(bandpass, whitening, time-frequency resolution) disclosed and every claim
typed.

**In scope.** A lesson at the next order in the `mechanics` strand (ADR 008
decision 3; F46 may have taken an order before it), with `course:
mechanics`, methods `measured-data` and `simulation`, M8 among its
`prerequisites`, M8's front matter gaining the lab under `related` (links
are one-directional from the prerequisite side, F37), and the
previous-and-next prose of M8 and of the lesson before it checked after the
insertion; the committed 32 s sample
of each detector at 4096 Hz with its card and the GWOSC acknowledgement;
measured-versus-model panels (whitened strain against the Newtonian chirp
model and residuals); the spectrogram with an explained colour scale and a
static keyframe; a typed claim set: `observational` (the signal is present
in both detectors), `experimentally-supported` (the chirp-mass estimate,
an inference from the measured strain through the stated Newtonian model
with its uncertainty), and an explicit statement of what the Newtonian
model does not capture; the no-LLM path; the plain-language conclusion.

**Out of scope.** General relativity beyond the stated order-of-magnitude
model; matched filtering against a template bank; any claim of detection
significance beyond the published one, which is cited `observational`.

**Dependencies.** F51, F06. F50's go decision for the dataset.

**Acceptance criteria.** All the gates of Section 8.4 of the change
request: the sample parses with asserted fields; the reference figure is
regenerated from the committed sample with pinned settings; rights and the
acknowledgement are recorded and shown; every figure is labelled; the
measured strain stays distinct from the filtered signal and the model;
download and reproduction are versioned and tested; a no-LLM path exists;
the page is within the time and payload budgets, readable without
JavaScript, and accessible; the physical assumptions, the error metric,
and the interpretation are stated; an independent physics review confirms
the model statement and the claim types.

**Risk.** Medium: signal processing can mislead (a whitened signal is not
a measurement); the status labels and the review guard it.

**Detailed implementation plan expected.** Yes.

### F43 — Science-first visualization components

**Source.** Candidate F43; Section 8.3 (reusable visualization system).

**Goal.** At most four reusable browser components, built on the F07 widget
convention, that present verified data derived from executed cells: a field
viewer (scalar map with vector overlay and time slider over sparse verified
frames), an image-versus-model comparator (synchronized panes and
difference map on shared scales), a signal explorer (trace, filtered
signal, time-frequency view, model overlay), and a waveform comparator
(measured against simulated profiles with error metrics). A 3D viewer only
if a lab with settled rights and size needs it.

**In scope.** One component per lab that needs it, no component without a
lab; the on-demand data budget of the architecture (3 MB per page, own
origin, after a user action) with the built-site check; static keyframes
and captions in the page; keyboard and mobile operation; export of the
displayed values as text; the rule that a component never alters a claimed
observed value (a test that displayed values equal the embedded data).

**Out of scope.** A separate engine per lab; animation that cannot stop
under reduced motion; computing physics in the browser.

**Dependencies.** F07, F51; delivered component by component with F60,
F53, F52, F54 as each needs one.

**Acceptance criteria.** As F07's criteria for each component, plus the
on-demand budget check, the observed-value test, and a keyframe for every
animation.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, per
component.

### Wave R4 — Evidence and advanced labs

### F54 — Microwave S-parameter lab

**Reconciled by the change cycle `final-curriculum` (2026-10-12).** The
lab's course is `electromagnetism`, created by F72 (ADR 013); the references to
F15 below are history, F15 is dropped, and the `mechanics` framing is no
longer a route. The feature is otherwise unchanged and has no Issue; it
starts when F72 and its other dependencies are delivered.

**Source.** Candidate F54; Section 8.1 (NPL row, "strong low-friction
candidate").

**Goal.** From calibrated vector-network-analyser Touchstone `.s2p` files
to complex transmission and reflection, the Smith chart, and a fitted
transmission-line or lumped model, with the calibration assumptions,
passivity and energy context, and uncertainty quantified; power and
amplitude definitions distinguished; an optional focused Lean theorem on
the model (F56).

**Dependencies.** F51; F50's go decision; a course that exists. Every
lesson belongs to exactly one primary course and no lesson is placed by a
method tag (ADR 008 decisions 3 and 4, invariant I18), so this lab is
published only in an electromagnetism or waves-and-optics course. F15
yields one course of the human's choosing: if the human chooses one of
these subjects for F15, that course is the lab's home; otherwise the lab
waits for a later course feature, which takes the next unused ID when the
human asks for it. The only other route is the `mechanics` course if the
lab's Issue justifies that framing under ADR 008 decision 3, which the
planner does not expect because RF transmission is not the physics of the
mechanics course. The F50 dossier is evidence for the F15 choice.

**Acceptance criteria.** The gates of Section 8.4 as in F60.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F53 — Flow measurement lab with PIV fields

**Reconciled by the change cycle `final-curriculum` (2026-10-12).** The
lab's course is `fluids`, created by F73 (ADR 013); the references to
F15 below are history, F15 is dropped, and the `mechanics` framing is no
longer a route. The feature is otherwise unchanged and has no Issue; it
starts when F73 and its other dependencies are delivered.

**Source.** Candidate F53; Section 8.1 (cylinder-wake and Rostock rows).

**Goal.** From processed PIV velocity fields to vorticity, streamlines, and
the vortex-shedding frequency and Strouhal number, with the field viewer of
F43; raw frames distinguished from PIV-derived fields; masked regions and
cadence handled explicitly; a compact local subset designed from the 1.1 GB
file, or the small Sheffield or OpenPIV example, either usable only after
its `survey-only` card and a feasibility spike with a go decision under F50
(its provenance check).

**Dependencies.** F51, F43; F50's go decision; a course that exists: a
fluid-dynamics course if the human chooses that subject for F15 (F15
yields one course), otherwise a later course feature that takes the next
unused ID when the human asks for it, or the `mechanics` course if the
lab's Issue justifies that framing under ADR 008 decision 3 (vortex
shedding as the fluid mechanics of the course), the one lab for which that
framing is plausible. No placement by method tag (ADR 008 decision 4).

**Acceptance criteria.** The gates of Section 8.4; the committed subset
under the caps; the animation with a keyframe within the on-demand budget.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F52 — Optical diffraction lab

**Reconciled by the change cycle `final-curriculum` (2026-10-12).** The
lab's course is `waves`, created by F71 (ADR 013); the references to
F15 below are history, F15 is dropped, and the `mechanics` framing is no
longer a route. The feature is otherwise unchanged and has no Issue; it
starts when F71 and its other dependencies are delivered.

**Source.** Candidate F52; Section 8.1 (Fraunhofer row).

**Goal.** From a measured far-field diffraction photograph to the Fourier
optics model, side-by-side measured and simulated intensity with residuals,
uncertainty, and inference of the grating geometry, with the comparator of
F43. The record page (Zenodo 19436924) shows a CC BY 4.0 licence field next
to a copyright line and the change request flags redistribution as unclear;
the gate decides, and still verifies the terms of the photographs, the RAR
extraction in a locked environment, and the sample size.

**Dependencies.** F51, F43; F50's go decision; a course that exists: the
waves-and-optics course if the human chooses it for F15 (F15 yields one
course), otherwise a later course feature that takes the next unused ID
when the human asks for it. No placement by method tag (ADR 008 decision
4); a `mechanics` framing under ADR 008 decision 3 is not plausible for
diffraction, so this lab has no home until a waves-and-optics course
exists.

**Acceptance criteria.** The gates of Section 8.4.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F55 — Agent-assisted experimental physics

**Dropped by the change cycle `part-b-scientific-products-and-research` (2026-11-01; requirements decision
42, ADR 022).** F55 was never started and has no Issue; its slot AI5
retires. Measured data with an agent, and optional live experimentation,
are carried by SA3, SA4, SA6, and the Autonomous Physics Lab (F142, F143,
F145). The ID is never reused; the block below is kept as approved, as history.

**Source.** Candidate F55 (lesson only; the workflow is F45's); Section 12
(F45 + F55).

**Goal.** One lesson that applies the F45 workflow to a measured dataset
with a go decision: inspect, specify, implement the analysis in Python with
a coding agent, visualize, validate independently against the F51
reference, and report; no second workflow and no shell access beyond the
F45 profile.

**Dependencies.** F45; one of F60 or F54.

**Acceptance criteria.** As F45's criteria on the chosen dataset; the
agent's result is compared with the verified reference analysis and the
difference reported.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F23 — Inverse physics: parameter discovery with uncertainty

**Source.** Candidate F23; Section 12 (F20 + F23).

**Goal.** Fit model parameters to measured or synthetic observations,
quantify residuals, uncertainty, and identifiability, and show when a fit
is not evidence; an optional bounded agent in the harness proposes fits.

**Dependencies.** F51; one of F60 or F54 for the measured case.

**Acceptance criteria.** The fitting helpers recover synthetic parameters
within tolerance and report a non-identifiable case as such; the measured
case states its uncertainty; claims typed; the usual lesson checks.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F47 — Automated analysis pipelines

**Source.** Candidate F47 (lesson; its core merged into F51).

**Goal.** A lesson that builds a reusable analysis and report workflow on
`pbc.data`: parameter sweeps, statistics, uncertainty, figures, and a
reproducible report generated by the build, shown on one simulated and one
measured problem.

**Dependencies.** F51.

**Acceptance criteria.** The report is regenerated by the build and
compared with a committed expectation at displayed precision; the usual
checks.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F18 — Multi-agent scientific review

**Source.** Candidate F18 (shares the contract of F46); Section 12.

**Goal.** Independent review agents in the ADR 004 harness, one for
physical assumptions, one for the numerical implementation, one for the
evidence, each with bounded local tools over `src/pbc` and the F46
contract; visible disagreement and resolution; reproducible transcripts
replayed in CI; a lesson that reviews a piece of lesson code and a faulty
variant.

**Dependencies.** F09, F46.

**Acceptance criteria.** Each reviewer's tool results are recomputed by the
build; the faulty variant is flagged by at least one reviewer through a
recomputed check, not through prose; the ADR 004 boundary holds; no new
orchestration framework beyond the harness loop run three times.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F19 — Scientific evidence map

**Source.** Candidate F19.

**Goal.** A static, accessible page that lists every typed claim of the
site with its scope and links it to its evidence: the executed cell, the
sample and card, the replayed agent run, or the Lean theorem; generated
from the claim markup of format 2 through the `evidence` attribute that
F28 reserves and the editorial passes fill, so this feature adds only the
page and the check, not a format change.

**Dependencies.** F28, F29, F30, F31 (every lesson in format 2), F37.

**Acceptance criteria.** Every claim on the site appears once with its type,
scope, lesson, and evidence link (test); the page reads without JavaScript
and passes the accessibility scan; a claim without an `evidence` attribute,
or whose attribute names no existing cell, register or card key, or Lean
theorem, fails the build.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F56 — Lean proofs for the models of measured-data labs

**Source.** Candidate F56; Section 12 (F17 + F56 + F22).

**Goal.** Prove selected exact properties of the mathematical models or
numerical schemes a lab uses (for example passivity or energy relations of
the transmission-line model of F54, or a property of the fitting scheme),
never of the data or the Python; delivered as lessons in the `lean` strand
with `course` set to the lab's course and the lab among their
`prerequisites`; the lab's front matter gains the proof lesson under
`related` (links are one-directional from the prerequisite side, F37).

**Dependencies.** F17, F54 (or the first lab whose model has a provable
property).

**Acceptance criteria.** As F08 and F17; the page states that the theorem
proves nothing about the measurement.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### Wave R5 — Research capstones

### F20 — Autonomous experimental design

**Source.** Candidate F20; Section 12 (F20 + F23).

**Goal.** An agent in the harness chooses measurements and parameters under
a budget to discriminate between competing models, estimates uncertainty,
and has its conclusions independently assessed; built on the F16 loop and
the F23 fitting helpers.

**Dependencies.** F16, F23.

**Acceptance criteria.** The chosen design is recomputed and scored by the
build; the agent's conclusion is typed only as the recomputed evidence
supports; replay passes.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F21 — Interactive Lean exercises

**Source.** Candidate F21.

**Goal.** Learners complete pinned Lean exercises locally; the site shows
the statements, hints, and checked solutions without in-browser Lean.

**Note for planning.** Exercise stubs contain `sorry`, which invariant I12
forbids in `lean/`. The feature plan must propose, as a new ADR, a declared
exercise location outside the checked library (for example a second Lake
package `lean-exercises/`) whose solutions live in the checked library, with
a check that every stub has a solution that builds without `sorry`; the
site shows stubs "not verified" and solutions by reference.

**Dependencies.** F17.

**Acceptance criteria.** Every stub has a checked solution; the hints
render as details without JavaScript; the exercise package builds within
the Lean budget; the ADR is accepted.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F22 — Agent-assisted theorem proving

**Note of the change cycle `part-b-scientific-products-and-research` (2026-11-01).** F45 is dropped; its
coding-agent workflow and sandbox profile, which this block calls "the
F45 profile", are delivered by F141, so the dependency on F45 reads F141.
The block is otherwise unchanged.

**Source.** Candidate F22; Section 12 (F17 + F56 + F22); ADR 010.

**Goal.** A local, constrained workflow under the F45 profile: conjecture,
counterexample search with F16's loop, Lean formalization by a coding
agent, proof checking with `lake build`, and human semantic review, starting
from the known reference proofs of F17 and F21.

**Dependencies.** F21, F45.

**Acceptance criteria.** Any proof shown on the site is compiled by CI like
every proof; the agent's transcript is "not verified"; the page states
what a compiled proof does and does not establish; the security review
approves the profile for Lean.

**Risk.** High (agent-written code on the learner's machine).
**Detailed implementation plan expected.** Yes.

### F49 — Research capstone: reproduce an open physics paper with a multi-agent team

**Dropped by the change cycle `part-b-scientific-products-and-research` (2026-11-01; requirements decision
42, ADR 022).** F49 was never started and has no Issue; its slot R4
retires. The multi-agent investigation is RR5 (F153) and the reproduction
of a published result is the reproduction track of the Scientific
Research Workspace (F155). The ID is never reused; the block below is kept as approved, as history.

**Source.** Candidates F48 and F49, merged (Section 12: "a single capstone
may be preferable").

**Goal.** One capstone project: reproduce a focused open-access paper (DOI,
parameter provenance, fit and figure comparison, a residual discrepancy
report) with a planner, a coder, an analyst, and independent reviewers
built from F45, F46, F47, and F18; human review required; no new
orchestration framework.

**Dependencies.** F18, F45, F46, F47.

**Acceptance criteria.** The reproduced figures are regenerated by the
build from documented inputs under the dataset rules; discrepancies are
reported as such, typed, and not explained away; the reviewers' recomputed
checks are shown; the paper's licence and the data rights are recorded.

**Risk.** High (scope). **Detailed implementation plan expected.** Yes,
likely several Issues.

