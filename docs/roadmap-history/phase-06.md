# Roadmap history: Phase 6 — The scientific atelier and the course atlas (change cycle `scientific-atelier-atlas`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 7812 to 8994.
## Phase 6 — The scientific atelier and the course atlas (change cycle `scientific-atelier-atlas`)

Every feature in this phase comes from
`docs/changes/scientific-atelier-atlas.md` (2026-10-17) and the
requirements re-approved with it on 2026-10-17 (decisions 36 to 38), with
ADR 018 (the atelier, the asset classes, the atlas) and ADR 019 (the agent
skills) as their decision records. Each block names the slice of section 8
of the change request it comes from. What they inherit from the earlier
phases without repeating it: the invariants of `docs/architecture.md`
(with I30 to I32 added by this cycle), the risk levels of
`.agents/policies/autonomy.md`, the rule that a feature that changes CI,
workflow permissions, a protected script, the merge gate, or the
instructions of a write-capable agent is High and needs the owner's
explicit approval, and the three local verification tiers of ADR 017
decision 7.

Rules of this phase:

- **Every shared change is a full run.** `site/assets/site.css`, the
  templates and includes, the fonts, `site/_quarto.yml`, and
  `src/pbc/authoring` are shared inputs (ADR 014 decision 4): a pull
  request that touches them executes every lesson, and no feature of this
  phase claims a targeted-only tier for such a change. Each feature
  changes shared inputs in as few pull requests as it can, and the
  record of its verification names the full run.
- **The preview gate.** F123 (the foundations and one lesson), F124 (the
  home page), F125 and F126 (the atlas) together are the end-to-end
  preview the change request asks for first. F127 (the rollout) starts
  only after the owner's review of that preview at desktop, tablet, and
  phone widths is recorded on the Issues of F124 and F126, with the
  display label of the atlas and the navigation wording decided. Each of
  the four also has its own three-part rendered review (ADR 018 decision
  6).
- **Skills first, never blocking.** F122 precedes every other feature of
  the phase. A feature of this phase that produces a visual deliverable
  classifies it in its plan and names the approved skills it selects, or
  why none applies (ADR 019 decision 5); the first such plan is the one
  that demonstrates deliberate selection. If F122 drops or adapts a
  candidate, the feature proceeds with the recorded fallback: for F123,
  which creates the design specification, the direction of the change
  request's section 1 as recorded in requirements decision 36 and the
  project-owned skill; for F124 to F129, the design specification
  docs/atelier.md once it exists and the project-owned skill. Nothing
  waits for a candidate that failed its audit.
- **Lesson authoring is not blocked.** The lesson features of waves C1 to
  C4 proceed in their own worktrees within the interim full-run gate. A
  feature of this phase that changes a shared template, the lesson
  header, or the CSS rebases on the lesson features that merged before
  it, and a lesson feature in flight rebases on the merged foundations;
  neither changes a scientific claim, a computed number, a figure's data,
  a reference key, or a verified artifact, and the reproduction and
  experiment checks prove it on every pull request. Nothing of this phase
  is imposed retroactively on a lesson's text.
- **Coordination with the editorial programme.** F127 and F129 touch
  lesson pages that F115 edits (mechanics 01 to 05). F127 changes the
  template and the CSS, never the prose; F129's figure pilot takes a
  figure of a lesson outside mechanics 01 to 05, or its plan sequences
  the pull requests with F115's. No "Observe, Predict, Build, Explain" or
  other narrative structure is imposed on any lesson; the voice of
  decision 32 stays F114 to F116's.
- **One writing agent per worktree**, as everywhere; the features of this
  phase that may run in parallel are named under "Execution order".

### F122 — Governed visual agent skills: the audit, the pinned skills, the PBC Scientific Visualization skill, and the workflow contract

**Source.** Change request section 7 (all of it) and section 8, slices A
(the candidate skill audit) and A2; requirements decision 38, "External
integrations" (visual agent skills), "Security and privacy constraints"
(the supply chain), and unresolved question 13; ADR 019, proposed with
this planning and accepted when it is approved.

**Problem.** Every visual feature so far was guided by ad hoc prompting.
The owner named five candidate skills, none of which is audited, pinned,
or present in the repository; the only skills on the owner's machine are
user-level ones that a feature worktree elsewhere does not see; the
workflow runs two providers (Claude Code for the writing roles, Codex for
the reviewing roles) with their own skill locations and read-only profiles
that drop the user's configuration; and nothing records which skill, if
any, shaped an artifact.

**Goal.** Implement ADR 019: each candidate audited and decided by the
owner (vendored at a pinned revision, replaced by a thin project-owned
adapter, or dropped); the approved skills at `.agents/skills/` with a
provenance record each; the project-owned PBC Scientific Visualization
skill; discovery verified for every role and profile from a worktree; the
skills configuration check, the one check that reads the directory, which
fails visibly on a missing or moved skill; and
the planner, implementer, reviewer, and verification contract introduced
where it is supported, without a new mandatory review agent and without a
change to the owner approval hierarchy.

**User-visible outcome.** Nothing on the site. For the workflow: a
feature plan names the skills it selects for each visual deliverable or
says why none applies; a completion record names the skill and revision
behind an artifact; a review checks the rendered or generated artifact
against its sources and the selected guidance; a missing required skill
stops a feature with a clear message instead of being silently omitted.

**In scope.**

- **The audit, one record per candidate** (Impeccable, Anthropic Frontend
  Design, Diagram Design): the exact upstream repository and `SKILL.md`
  at a named revision; every script and reference file it carries and
  what a script would execute; its licence and the redistribution
  decision; its dependencies and security assumptions; its compatibility
  with the Quarto, `.qmd`, CSS, SVG, native MathML, Python, and GitHub
  Pages stack and with both runners; what is removed or adapted. The
  owner approves each outcome on the Issue (unresolved question 13); a
  candidate that fails licensing, security, or quality review becomes an
  adapter that references the approved source material, or is dropped
  with the reason recorded. Manim is not audited (question 15: not
  scheduled); FreeCAD and OpenSCAD are not candidates.
- **The project-local copies** at `.agents/skills/<name>/`, with the
  provenance record beside each (upstream, revision, licence, the
  audit's findings, the review date, the update and re-review policy),
  and the digest of the copied files recorded so that the check below
  can tell a moved copy from the pinned one. Nothing is installed by a
  third-party installer, fetched at run time, or placed in a user-level
  directory.
- **Discovery verified.** From a feature worktree, for each role's
  permission profile and provider of `.agents/agents.conf` (write and
  unattended for Claude Code; read-only for Codex; the other combinations
  the configuration allows), a recorded demonstration that the runner
  lists or reads the skill directory; where a profile does not load it
  (the read-only profiles run without the user's configuration), the
  role's instructions name the skill files to read, which the Read tool
  of every profile allows.
- **The PBC Scientific Visualization skill**: a concise, practical
  `SKILL.md` with representative good and bad examples drawn from
  existing lessons (a convergence figure of M5, a measured-versus-model
  panel with residuals of M16, a conceptual diagram of F32, a preview of
  F63) and the references of the existing rules (`docs/authoring.md`:
  "Figures", "Visual design", "Lesson format 2", "Measured data";
  `docs/validation-contract.md`; the design specification of F123 once it
  exists). It covers: which visual to use (conceptual diagram, analytic
  or numerical plot, experimental data plot, uncertainty or residual
  display, animation, interface illustration); axes, units, scales,
  legends, symbols, uncertainty bounds, captions, accessible palettes and
  colour-independent encodings; comparisons of numerical, analytic, and
  experimental results, convergence, conserved quantities, error sources,
  and stability; reproducible Python generation with authoritative inputs,
  deterministic seeds, retained sources, and provenance; the explicit
  separation of decorative illustration from validated model or
  measurement, with no invented result, equation, or datum in a final
  figure; accessible static equivalents, reduced-motion controls, and no
  unnecessary browser payload. It supplements the visual quality gate,
  the authoring rules, and the scientific contracts and contradicts no
  check.
- **A README of the skills directory**: the set, the selection policy of
  ADR 019 decision 2, how a plan selects and records, how a completion
  record evidences, how a review verifies, how a pin is moved.
- **The skills configuration check**, an ungrouped entry of
  `scripts/verify.conf`, in the group `default` beside the other
  structural checks (template-structure, shell-syntax, docs-scripts,
  docs-references, documentation), run by the `workflow` job in CI and by
  the targeted run (`./scripts/verify.sh --targeted`) locally; no new
  group and no change to the CI workflow, so every group still runs in
  exactly one CI job (ADR 012 decision 2). It verifies that
  every directory under `.agents/skills/` has a `SKILL.md` and a
  provenance record with the required fields and a matching digest; every
  skill a committed feature plan under `.agents/plans/` names exists; a
  violation fails with a message that names the skill. A test per case.
  It is the one check that reads `.agents/skills/`, and it reads the
  skills as data to validate, never as instructions to follow (ADR 019
  decision 1); the site, the build, the lesson and built-site checks, the
  deployment, and every CI job stay independent of the directory.
- **The workflow contract where it is supported**: a short section of
  `AGENTS.md` (the planner's classification and selection, the
  implementer's evidence, the reviewer's verification, the rule that a
  skill is no evidence); a section "Visual deliverables and skills" of
  `docs/authoring.md`; the plan contents of `.agents/prompts/planner.md`
  and the evidence rule of `.agents/prompts/implementer.md` and
  `.agents/prompts/reviewer.md` where a line suffices, with every change
  to a template-owned file (`.agents/prompts`, `AGENTS.md` in
  `.agents/template.conf`) recorded so that `scripts/sync-template.sh`
  keeps it, or carried in the project's own files instead; the review
  criteria of `docs/evaluation.md` only if a line is needed. No new
  mandatory review agent; the owner approval hierarchy unchanged.
- **The boundary test**, created by this feature (no test under `tests/`
  checks for an agent invocation today; F45 later extends it to coding
  agents, I24): no workflow, script, check, build step, or CI job
  invokes, installs, or fetches a skill, and the build and every check
  except the skills configuration check pass with `.agents/skills/`
  absent from a scratch copy.

**Out of scope.** Any change to the site; a Manim pilot; CAD skills; the
pilots of F129 beyond the examples the skill carries; the choice of
providers and models (Issue #165); a skill that writes code or runs
tools outside the audited scripts.

**Dependencies.** F119 (the delivered workflow: the targeted tier for the
evidence and the `default` group of `verify.conf` the check joins); the owner's
approval of each candidate's outcome and of the contract. No other
roadmap feature.

**Visual deliverables and skills.** None: this feature produces no visual
artifact; it produces the skills and the contract.

**Acceptance criteria.**

1. Each of the three candidates has an audit record with the fields
   above and an owner-approved outcome on the Issue; a vendored skill is
   at its pinned revision with its licence text; an adapter names its
   approved source material; a dropped candidate has its reason.
2. Discovery is demonstrated per role, profile, and provider from a
   feature worktree and recorded; where a profile does not discover the
   directory, the role's instructions name the files to read.
3. The project-owned skill exists with the topics above, its examples
   trace to existing lessons and their figure cells, its references
   resolve, and the independent reviewer confirms that it contradicts no
   rule of `docs/authoring.md`, `docs/validation-contract.md`, or
   `scripts/verify.conf`.
4. The skills configuration check fails on a missing skill, a missing or
   incomplete provenance record, a digest that does not match, and a plan
   that names an unknown skill, a test per case; it is an ungrouped entry
   of `scripts/verify.conf` (the group `default`), runs in the targeted
   run locally and in the `workflow` job in CI with no new group and no
   workflow change, and it is the only check that reads
   `.agents/skills/`.
5. The contract is in `AGENTS.md` and `docs/authoring.md`, and in the role
   instructions where a line suffices; every changed template-owned file
   is recorded for the template sync; no new review agent exists and no
   approval step moved.
6. No workflow, script, check, build step, or CI job invokes, installs,
   or fetches a skill, shown by a test; the build and every check except
   the skills configuration check pass with `.agents/skills/` absent from
   a scratch copy.
7. The owner's explicit approval of the set and of the contract is
   recorded on the Issue (the High-risk gate).

**Risk.** High. Third-party instructions reach agents with write access
to the repository, the role instructions of the workflow change, and the
skills are a supply-chain input; the audit, the pins, the per-candidate
approval, the skills configuration check, and the boundary test limit it.

**Detailed implementation plan expected.** Yes: the audit template, the
per-candidate decision table, the discovery matrix, the check, and the
places the contract goes.

### F123 — The atelier foundations: the design specification, tokens, typography and fonts, the shared header and footer, and the lesson template on one existing lesson

**Source.** Change request sections 1, 3, 4 ("Remaining templates"),
7 (the Home, atlas, and lesson preview pilot), 8 (slices A, the design
specification, and B), and 9; requirements decision 36 ("Visual
direction", "Shared templates"), decision 37, "Runtime and deployment
constraints" (the rendered review), and the non-goals; ADR 018 decisions
1, 2, 5, and 6; ADR 019 (Impeccable and Anthropic Frontend Design, as
F122 approved them).

**Problem.** The site runs on Quarto's default theme with the F44 tokens,
one self-hosted font (the math font), Quarto's navigation bar, and no
project mark, no shared header or opening template, no atelier
typography, and no reading-column lesson layout. There is no document
that says what the atelier is, so every later feature would invent it
again.

**Goal.** The foundations every later feature of the phase uses, in one
place: the design specification; the tokens and component styles that
extend F44; the serif, body, and monospace faces self-hosted with their
licences; the shared header with the project mark, concise navigation,
and the start link; the shared footer with attribution, source, licences,
and secondary navigation; and the calm reading-column lesson template,
applied to one existing lesson. The foundations reach the chrome of every
page at once, so that the site never shows two headers; the lesson
template reaches every lesson in F127.

**User-visible outcome.** Every page shows the atelier: warm paper-white
background, nearly black text, cobalt blue and vermilion accents, serif
headings, readable body text, monospaced annotations, thin rules, and
generous whitespace; the header with the project mark, the navigation,
and a clear start link; the footer with attribution, source, and
licences. One existing lesson (chosen in the Issue: a format-2 mechanics
lesson with figures, code, equations, and a widget, for example
"Numerical integrators" or "The harmonic oscillator") reads in a calm
column of appropriate line length with a table of contents, its
prerequisites, and previous and next, with nothing of its content
changed.

**In scope.**

- **The design specification**, docs/atelier.md (a file this feature creates), registered in
  `docs/project-map.md`: the direction and its reference mockups named
  as inspiration and never as data; the tokens (colours defined once in
  `src/pbc/authoring/design.py` and copied to `site/assets/site.css`
  under the existing test; the type scale, spacing, rules); the
  components; the three asset classes with an example each; the mobile
  rule (a readable region selector, a focused view, and the list; a
  desktop map never shrunk until its labels are unreadable); the
  accessibility rules (WCAG 2.1 AA, 320 CSS px reflow, visible focus,
  reduced motion); how a feature applies it; and what the selected skills
  changed. The "Visual design" section of `docs/authoring.md` points to
  it.
- **Tokens and components** in `site/assets/site.css`, extending F44
  (claim labels, figure status, tables, excerpts, "Go deeper",
  self-checks, path rows, the graph keep their meaning and their
  contrast); the contrast test extended to every new pair.
- **Fonts**: the serif, body, and monospace faces as self-hosted woff2
  subsets under `site/assets/fonts/` with their licence texts beside
  them (an open licence such as the SIL Open Font License, recorded as
  the math font's is), listed among the resources of `site/_quarto.yml`,
  with the complete initial payload of every page measured; a face that
  does not fit the budget is subset further or dropped.
- **The shared header and footer** through Quarto's template partials
  and includes: the project mark (interface artwork: an SVG produced by
  code in the repository or an authored SVG source under `site/assets/`
  with its author and licence recorded), concise primary navigation
  (home, the atlas under the label the preview settles, glossary,
  evidence, about, set up, contribute, source) that works without a
  script, the start link; the footer with the F57 attribution line
  unchanged and its check passing, the source link, the licences, and
  secondary navigation; the skip link and the focus styles kept; the
  "Run this experiment" section of every lesson untouched (ADR 016; the
  F117 tests pass).
- **The lesson reading-column template**: line length, the table of
  contents, legible code and MathML, larger figures where useful, the
  current prerequisites, previous and next, as CSS and the existing
  header cell, applied by a page-level opt-in the plan chooses (a class
  or a front-matter flag that the schema check allows) to the one lesson
  of this feature; every executed cell, number, figure, claim, section
  identifier, and footer command of that lesson unchanged.
- **The design skills piloted**: the Impeccable and Anthropic Frontend
  Design guidance of F122 applied to the typography, layout, hierarchy,
  responsive presentation, and the components, and what they changed
  recorded in the specification and in the completion evidence (ADR 019
  decision 6); the comparison of the real responsive layouts, legibility,
  and accessibility against the direction.
- **The checks**: the contrast test; the payload check with the fonts;
  the accessibility scan; the keyboard pass of F10's audit on the new
  header; the reflow at 320 CSS px; the three-engine render of the
  component sample page (`rendering-check.qmd`); every internal link; the
  determinism check; the F57 identity check; the asset-source rule (every
  SVG under `site/assets/` has a provenance entry: author and licence, or
  the module that generates it; the register's file and format fixed in
  the plan); the committed-artifact check narrowed to the one declared
  exemption of ADR 018 decision 2 (amending ADR 002 decision 2): a
  tracked `.svg` under `site/assets/` passes only when the provenance
  register names it with an author and a licence, while an unregistered
  SVG, a raster of any type anywhere, every other image type, and every
  image file outside `site/assets/` stay rejected as today, with a
  failing test per case written before the change, in the same pull
  request as the register, so that the exemption and the provenance
  entry are one mechanism; the experiment and reproduction checks of the
  one lesson.
- **The rendered review**: screenshots at desktop, tablet, and phone
  widths of the home page as it is, the one lesson, the path page, and a
  supporting page, as evidence artifacts; the reviewer's assessment with
  the built HTML and the sources; the owner's pass recorded on the Issue.

**Out of scope.** The home page's content and figure (F124); the map
(F125, F126); the other lessons, the course openings, the capstone
template, and the supporting pages' layout beyond the shared chrome
(F127); any change to a lesson's text, numbers, or figures; a theme
switch; animation; an experiment gallery.

**Dependencies.** F122 (the approved design skills, or the recorded
fallback: this feature creates the design specification, so its fallback
is the direction of the change request's section 1 as recorded in
requirements decision 36 and the project-owned skill, never
docs/atelier.md itself), F44 (the tokens it extends), F57 (the attribution text and its
check), F63 (the preview sizes), F64 (the path page the chrome frames),
F117 (the footer contract: the entry-point contract and the footer merged
by pull request #205, not the closure of Issue #202, whose criteria 7 and
8 follow the merge; in practice a passing `main` after Issue #206, which
every feature of the cycle needs for its base and its deployment).

**Visual deliverables and skills.** Page and layout (the chrome, the
lesson column): Impeccable and Anthropic Frontend Design as approved;
interface artwork (the project mark): Anthropic Frontend Design as
approved; no conceptual diagram and no scientific figure, so Diagram
Design and the PBC Scientific Visualization skill do not apply, stated in
the plan.

**Acceptance criteria.**

1. Every page carries the shared header (mark, navigation, start link)
   and footer (attribution, source, licences, secondary navigation); the
   F57 identity check passes unchanged; every lesson's experiment section
   keeps its identifier and commands (the F117 tests pass).
2. The fonts are served from the site's own origin with their licence
   texts; no request leaves the origin; the initial payload of every page
   is within the 3 MB budget with the sizes of the heaviest lesson, the
   path page, and the home page recorded on the pull request.
3. The one lesson in the reading-column template has its executed cells,
   numbers, figures, claims, section identifiers, and footer commands
   unchanged (the diff of the pull request, the reproduction check, and
   the experiment check), and shows the table of contents, the
   prerequisites, and previous and next.
4. The accessibility scan passes on every page; the keyboard pass over
   the header and the lesson is recorded; every page reflows at 320 CSS
   px without two-way scrolling; reduced motion is respected; every new
   colour pair passes the contrast test; the component sample renders in
   the three engines, recorded with screenshots.
5. The design specification docs/atelier.md exists, is registered in `docs/project-map.md`,
   names the three asset classes with an example each, and is pointed to
   by the authoring guide; every SVG under `site/assets/` has its
   provenance entry, shown by the new check; the committed-artifact check
   accepts a tracked `.svg` under `site/assets/` only when the register
   names it with an author and a licence, and rejects an unregistered
   SVG there, a raster of any type anywhere, every other image type, and
   an image file outside `site/assets/`, each shown by a test that fails
   before the change (ADR 018 decision 2; the one amendment of ADR 002
   this cycle makes, and the only change to that check).
6. The rendered review has its three parts on the Issue: the
   implementer's screenshots at three widths, the reviewer's assessment,
   and the owner's pass; the plan's skill selection and the observable
   effect of each selected skill are recorded (ADR 019).
7. The full verification run passes with no check weakened beyond the
   declared exemption of criterion 5; the build is deterministic.

**Risk.** Medium. The chrome and the tokens touch every page; the
accessibility scan, the identity check, the payload check, the
three-engine render, and the F64 and F117 tests catch regressions; the
reading column is applied to one lesson only.

**Detailed implementation plan expected.** Yes: the specification's
outline, the token table, the partials, the font subsets, and the
page-level opt-in.

### F124 — The home page of the atelier, with a static verified opening figure

**Changed by the change cycle `site-navigation-and-atlas` (requirements
decision 40, ADR 021 decision 4, 2026-10-30):** delivered by pull request
#252, Issue #238 open for the owner's rendered pass. F134 replaces the
opening "Build a world. See if it obeys physics." with its
double-pendulum figure on Home by the hero, and the Part A, Part B, and
capstone blocks by three example lessons and one capstone; the figure's
function, energy check, and provenance stay in `src/pbc`. This block is
the record of what F124 delivered and is not rewritten.

**Source.** Change request sections 1 (the removed section), 4 ("Home"),
6 (the homepage pendulum), and 8 (slice C); requirements decision 36
("Home page"), the owner's answer of 2026-10-17 (the static figure), and
unresolved question 14; ADR 018 decision 4; F25 as the delivered record it
succeeds.

**Problem.** The home page of F25 names the three activities with one
example each, explains "One result, constructed and proved", and lists
what is published and planned; it has no opening, no project structure in
the atelier's sense, no capstone highlights, and its layout predates the
foundations. The direction asks for an opening with a figure, which must
be verified science, not an illustration that looks like one.

**Goal.** The home page of decision 36: the shared header; the opening
"Build a world. See if it obeys physics." with a static figure drawn by an
existing verified implementation; the introduction of Part A and Part B
from the real course structure with links into the atlas; capstone
highlights grounded in the current delivery state; a short invitation to
begin; the shared footer. The section "From a question to a working
model" is absent and nothing renamed takes its place.

**User-visible outcome.** A visitor sees, in one screen, what the site is
and the opening figure with its provenance; reads what Part A (the eight
courses) and Part B (the four method paths) are, with their real published
counts; sees the three capstones labelled planned with their roadmap
descriptions (the thermal project as a hypothetical accelerator, never a
named chip; the tsunami reconstruction; the phased array); and is invited
to begin with the atlas. No metric, testimonial, or progress claim.

**In scope.**

- **The opening figure**: a figure-writing function in `src/pbc` (the
  pattern of ADR 016 decision 2, beside the lesson's experiment module)
  called by an executed cell of `site/index.qmd`, drawing from the
  double-pendulum implementation of `pbc.mechanics.chaos` (validated in
  its lesson against its small-oscillation modes and its energy) if the
  plan judges that validation sufficient, otherwise from another verified
  mechanics figure, composed in the atelier language (the tokens, the
  figure colours), scientifically faithful to the model, with the
  `simulated` status, alt text, explicit dimensions, and the provenance
  (the module and the commit) stated beside it. No script computes or
  animates it; the figure is byte-stable.
- **The structure**: the introduction (the three activities Construct,
  Investigate, Verify stay named with their published examples, as the
  project goal, not as a three-step teaching formula or a section of
  steps); Part A and Part B from the curriculum file and the front matter
  (`pbc.authoring.home` extended), with links into the atlas by course
  and by path at the existing address and anchors; capstone highlights
  from the curriculum file's capstone slots, labelled planned until a
  capstone is published, their text the short explanation of each
  capstone's concept in the map manifest of F125 (ADR 018 decision 3:
  the one place that text lives, kept consistent with the roadmap's
  description, the thermal project a hypothetical accelerator), read by
  `pbc.authoring.home` through the same validated reader and typed into
  neither `site/index.qmd` nor the module; the invitation;
  the footer of F123. The sections "One result, constructed and proved"
  and the hand-written parts of the F25 page are replaced only where this
  structure replaces them; the published and planned lists stay derived.
- **The tests**: the F25 and F62 tests adapted (counts and names from the
  metadata; every planned item labelled and never linked; the examples
  link to published lessons); a test that the capstone highlights render
  only the manifest's explanation of each capstone's concept and no other
  description; a test that the heading "From a question to
  a working model" is absent; the no-script, accessibility, 320 CSS px,
  payload, and determinism checks; the figure's source traced to its
  module by the asset-source rule.
- **The rendered review** of the page at three widths; the skills of
  F122 as the plan selects them.

**Out of scope.** Interactive controls or animation of the opening
(F128); an experiment gallery; any lesson; a change to the identity text
(F57; the owner approves copy); counters, testimonials, news.

**Dependencies.** F123 (the foundations), F125 (the map manifest and its
validated reader, which the capstone highlights read: the home page waits
for the curated manifest, independently reviewed and approved by the
owner as F125 delivers it, because the three capstone explanations it
shows exist nowhere else; F125 does not land the capstone concepts
separately), F25 (the page it
succeeds), F62
(the planned structure), F68 (the double-pendulum implementation), F117
(the figure-writing pattern: the entry-point contract merged by pull
request #205, not the closure of Issue #202, whose criteria 7 and 8
follow the merge; in practice a passing `main` after Issue #206), F57
(the identity text).

**Visual deliverables and skills.** Page and layout: Impeccable and
Anthropic Frontend Design as approved; a scientific figure (the opening):
the PBC Scientific Visualization skill; no conceptual diagram.

**Acceptance criteria.**

1. The page has the header, the opening with the figure, the Part A and
   Part B introduction with links into the atlas, the capstone highlights,
   the invitation, and the footer; the heading "From a question to a
   working model" is absent and no section presents a numbered teaching
   formula, shown by a test and confirmed in review.
2. The opening figure is drawn by an executed cell calling a function of
   `src/pbc` over a verified implementation, carries its status, alt
   text, and provenance, is byte-stable, and is computed by no script;
   the plan records which implementation and why its validation suffices.
3. Every count and name comes from the lesson metadata and the curriculum
   file; every planned item, including the three capstones, is labelled
   planned and never linked; each capstone's text is the manifest's
   explanation of its concept and nothing else; the thermal capstone is
   described as a hypothetical accelerator; shown by the adapted tests.
4. The page is complete without JavaScript, passes the accessibility
   scan, reflows at 320 CSS px, and is within the payload budget.
5. A reviewer who did not write the page confirms that every sentence
   about the site is true of the published site at that commit (F25's
   criterion kept).
6. The rendered review has its three parts on the Issue, with the owner's
   pass as half of the preview gate; the selected skills and their
   observable effect are recorded.
7. The full verification run passes.

**Risk.** Medium. The page is the site's front door and shows a
scientific figure; the metadata tests, the asset-source rule, and the
independent review of the figure's provenance guard it.

**Detailed implementation plan expected.** Yes, short: the figure's
module and validation, the page structure, the adapted tests.

### F125 — The map manifest and the static atlas: curated concepts and connections, the generated map with its textual equivalent

**Changed by the change cycle `site-navigation-and-atlas` (requirements
decision 40, ADR 021 decision 3, 2026-10-30):** delivered by pull request
#247, Issue #239 open. F133 replaces the map with its three edge types,
the Lean and method views, the code-drawn course illustrations, and their
textual equivalent by the two-layer atlas; the manifest, its concept
rules, and the three relationship types as data stay, the relationships
shown on the lesson pages, and the manifest gains the sequences'
descriptions and illustrations. This block is the record of what F125
delivered and is not rewritten.

**Source.** Change request sections 4 ("Course atlas"), 5 (all of it), 7
(the conceptual-diagram guidance where useful), and 8 (slices A, the map
data contract, and D); requirements decision 36 ("Course atlas"), "Data
and persistence" (the map manifest), and "UX expectations" (the Learning
Path page); ADR 018 decision 3; ADR 013; ADR 019 (Diagram Design, as F122
approved it).

**Problem.** The path page of F64 is course-first and complete, but it
has no map: no concepts, no placement, no scientific connections, and no
illustrated view of the eight courses and the four paths. The only data
the site holds are the curriculum file and the front matter; a map needs
a small addition that must not become a second catalogue, must not infer
concepts from titles, and must not draw a relationship it cannot state.

**Goal.** The map manifest and its validation; the curated concepts and
connections, reviewed as scientific claims about the curriculum; and the
atlas as build-generated semantic HTML and inline SVG with a textual
equivalent, placed on the path page above the index of F64 behind a
switch that works without a script, with every published lesson reachable
and every planned slot labelled.

**User-visible outcome.** A reader of the path page sees, above the
familiar index, a large illustrated map of the eight courses with their
concepts, the four method paths as a connected research layer, the Lean
and method views, the three kinds of connection drawn distinctly and
explained in words, planned concepts visibly labelled, and the three
capstones as planned projects; follows a concept to its lessons by plain
links; and, without scripts, reads the same map as text.

**In scope.**

- **The map manifest**, one YAML file beside site/curriculum.yaml (named
  in the plan; the architecture calls it the map manifest), read and
  validated by `pbc.authoring`, holding exactly what the requirements
  enumerate: concept identifiers with a short explanation each; display
  placement (course area, position); the slots each concept belongs to
  (capstone membership among them: an association whose slot is a
  capstone slot); curated conceptual connections, each with its two
  concepts, its type, and a short rationale. Nothing else: no reference
  to the course areas' illustrations (the generator maps each course of
  the curriculum file to its drawing) and no lesson reference (a lesson
  reaches the map through its slot or through the Lean and method
  views). Every capstone slot (T11, EM9, FL10) is represented by a
  concept, and that concept's short explanation, kept consistent with
  the roadmap's description of the capstone, is the planned description
  the atlas reveals and the home page's highlights show (F124); it is
  the concept's explanation, not a description field of its own, and the
  curriculum file gains no field (ADR 013 decision 3 unchanged). The
  rules, each with a failing test: every course, path, slot, and concept
  reference resolves (the schema defines course, path, slot, and concept
  references only and admits no lesson reference, so the requirements'
  lesson-reference rule holds vacuously); every concept names at least one slot; every
  capstone slot of the curriculum file is represented by exactly one
  concept (the home page's highlights of F124 depend on it); no title,
  description, outcome, prerequisite, publication state, or count is
  written in it; no prerequisite edge is written in it; the schema
  rejects an unknown field. Concept membership is never inferred from a
  lesson's title.
- **The curation**: concepts for the eight Part A courses and the four
  Part B paths, limited to the approved curriculum (the 115 slots and the
  Lean view), with the connections and their rationales; reviewed
  independently as scientific claims before merge, with the owner's
  approval of the file as of the curriculum file.
- **The derivation at build time** (ADR 018 decision 3): the state of
  every concept from the lessons that fill its slots; the prerequisite
  edges between concepts from the lessons' prerequisites (an edge when a
  lesson of one concept requires a lesson of the other; a planned lesson
  has none); the capstone memberships from the manifest, linked only when
  the capstone is published; the published counts from the lessons.
- **The drawing** in Python (as the graph of F26): course areas with
  subtle boundaries and meaningful small illustrations (interface
  artwork, drawn by code, one drawing per course of the curriculum file
  mapped by the generator with no reference in the manifest, with the
  Diagram Design guidance of F122 where approved and useful), concept
  positions from the manifest, the three edge types with distinct marks
  (never colour alone), the method paths as a connected layer that keeps
  their distinctions, the Lean and method views as part of the map
  (every published lesson listed by its method tags from the front
  matter, the lessons without a slot included, as links in the SVG's
  view layer and as sentences in the textual equivalent, with no manifest
  entry; a concept's lessons still come only from its slots), planned
  concepts and slots labelled and distinguishable without colour, the
  three capstones labelled planned with their planned descriptions from
  the manifest (the explanation of each capstone's concept, consistent
  with the roadmap's; the thermal project a hypothetical accelerator; EM9
  kept in the index and on the map); no raster, no arbitrary geography.
- **The page**: breadcrumb, title, and a short explanation; the switch
  between the map and the index as anchors or native disclosures that
  work without a script; the SVG with real links; the selected-concept
  panels as native disclosures reachable by links, each with the short
  explanation, the slots with their state, the canonical lesson links,
  and the rationale of its conceptual connections; the visually hidden
  textual equivalent (every concept with its course, its slots and their
  state, and its edges as sentences); the F64 index, progress marks,
  recommendations, filters, and search unchanged in content; the address
  and every anchor and graph node address kept. Without a script on a
  narrow screen, the map scrolls in its own focusable region at its
  readable size, as the graph of F26 does, and the index is the primary
  route; F126 adds the region selector and the focused view.
- **The tests**: the manifest rules; all eight courses, four paths, and
  the Lean and method views present; the published counts equal to the
  lessons; the prerequisite edges equal to the front matter; every
  conceptual edge with its type and rationale; every capstone link only
  for a published capstone; no planned slot linked or counted; every
  published lesson reachable without scripts through the map (the
  lessons without a slot through the Lean and method views) and through
  the index; the atlas rendering only the manifest's explanation as a
  capstone's planned description; every previous address and graph node
  resolving; the textual equivalent naming every concept, every edge,
  and every lesson of the Lean and method views; the accessibility scan;
  the keyboard pass; the reflow at 320 CSS px; the payload of the page;
  byte-stable rebuilds; the search index unchanged in meaning.
- **The rendered review** of the atlas at three widths.

**Out of scope.** Selection, zoom, filters, the phone's region selector,
and the switch as a script (F126); any change to the index's content, the
progress or recommendation behaviour, or the search; new lessons; course
openings (F127); a second catalogue; a raster map; an experiment gallery.

**Dependencies.** F122 (Diagram Design as approved, or the fallback), F62
(the curriculum file and the slots), F63 (the previews the index keeps),
F64 (the page), F26 (the prerequisite graph's layout and data), F37 (the
metadata), F41 (the search index).

**Visual deliverables and skills.** Page and layout (the atlas section):
Impeccable and Anthropic Frontend Design as approved; interface artwork
(the course areas' illustrations): Diagram Design as approved, with the
science of each illustration checked independently; no scientific figure
(the previews are F63's); the PBC Scientific Visualization skill does not
apply, stated in the plan.

**Acceptance criteria.**

1. The manifest validates under the rules above, a failing test per
   violation; it holds no field the curriculum file or the front matter
   holds and no prerequisite; every reference resolves; the owner
   approved its content on the Issue after the independent review of the
   connections as scientific claims.
2. The map shows all eight Part A courses, the four Part B paths as a
   connected layer, the Lean and method views listing every published
   lesson by its method tags (the lessons without a slot included), and
   the three capstones labelled planned with their planned descriptions
   from the manifest (the explanation of each capstone's concept and
   nothing else); EM9 is on the map and in the index; shown by a test
   over the manifest, the curriculum file, and the page.
3. The three edge types are explicit in the drawing and in the words of
   the textual equivalent; the prerequisite edges equal the front matter
   and none belongs to a planned lesson; every conceptual edge has its
   type and rationale; capstone links exist only for a published
   capstone; shown by tests.
4. A planned concept or slot is labelled, distinguishable without colour
   alone, never a lesson link, and never counted; the published counts
   equal the lessons; shown by tests.
5. With JavaScript disabled every published lesson is reachable through
   the map's links and through the index; every previous address, anchor,
   and graph node address resolves; the switch works by links or native
   disclosures; shown by tests, whose cases include the lessons without
   a slot, reached through the Lean and method views.
6. The textual equivalent names every concept and every edge; the
   accessibility scan passes; the keyboard pass and the screen-reader
   reading order are recorded in the manual pass; the page reflows at
   320 CSS px; the payload is within budget; the rebuild is byte-stable;
   the search index is unchanged in meaning.
7. The rendered review has its three parts on the Issue; the selected
   skills and their observable effect are recorded; every illustration's
   generating code is in the repository.
8. The full verification run passes.

**Risk.** Medium. The manifest is a curated scientific artifact and the
page is the site's main navigation; the manifest rules, the F64 tests,
and the independent review of the connections guard it.

**Detailed implementation plan expected.** Yes: the manifest schema, the
derivation rules, the layout approach, the curation and review process,
the page sections.

### F126 — The atlas interaction: the switch, selection, zoom, filters, and the phone's region selector

**Changed by the change cycle `site-navigation-and-atlas` (requirements
decision 40, ADR 021 decision 3, 2026-10-30):** delivered by pull request
#255, Issue #244 open; the label "Course Atlas" chosen by the owner on it
stays. F133 replaces the switch, selection, modes, zoom, filters, and the
region selector by native exclusive disclosures and one address module,
and their tests by tests of the new interaction. This block is the record
of what F126 delivered and is not rewritten. Issue #483 (2026-11-11)
replaces F133's two-layer layout by inline expanding rows; see F133.

**Source.** Change request sections 4 ("Course atlas", items 2 and 4, the
mobile rule), 5 ("Accessible interactions"), and 8 (slice E);
requirements decision 36 ("Course atlas"); ADR 018 decision 3.

**Problem.** The static atlas of F125 is complete and reachable, but a
large map is read by selecting, zooming, and filtering, and a phone needs
a region at a time; without an enhancement the page is correct and
laborious.

**Goal.** Small dependency-free modules that enhance the generated atlas:
the switch between map and index, selection with the selected-concept
panel, the modes that show concepts and prerequisites separately, zoom,
filters coordinated with the index's filters and the search, and the
phone's region selector with a focused map view; storing nothing,
requesting nothing, with every lesson still reachable without them. The
display label of the atlas and the navigation wording are settled here,
in the owner's review of the preview, with the address unchanged.

**User-visible outcome.** A reader switches between the map and the
index; selects a concept by pointer or keyboard and reads its panel;
shows concepts or prerequisites apart; zooms a region; filters by course,
path, method, difficulty, or publication state, with the search finding
the same lessons; on a phone picks a region from a readable selector and
sees it focused, with the ordinary list below. Nothing is remembered
between pages; the progress marks and recommendations behave as before.

**In scope.**

- The modules in `site/learner/` under the convention of `path.js`
  (dependency-free ES modules; without them the page is complete; no
  request, cookie, or storage; nothing animated beyond the reduced-motion
  rule); the switch, selection and the panel, the modes, zoom with
  keyboard operation and visible focus, labelled controls, the filters
  coordinated with F64's filters and the search index (which is built
  from the page and never changed by a filter), the region selector and
  the focused view on narrow screens; a desktop map never shrunk until
  its labels are unreadable.
- The display label ("the atlas" or the owner's choice) in the navigation
  and the page title, decided in the owner's review and applied without
  changing the address or any anchor.
- The tests: the F125 tests pass unchanged with scripts disabled; the
  scan of I16 extended to the modules (no request, cookie, or storage
  while every control is operated); keyboard operation of every control
  with visible focus; the accessibility scan; the reflow at 320 CSS px;
  the payload of the enhancement measured apart from the page; the
  progress, recommendation, and search tests of F13, F14, and F41
  unchanged; the minimum rendered label size of the map at desktop and
  tablet widths checked by a test, with the map scrolling instead of
  shrinking below it.
- The rendered review of the atlas at three widths, as the second half
  of the preview gate.

**Out of scope.** Changing the manifest or the drawing (F125); browser
storage for any control; animation; a canvas map; new lessons; the
course openings (F127).

**Dependencies.** F123 (the foundations), F125 (the static atlas), F64
(the index and its filters), F13 and F14 (the learner state and the
recommendations keep their contract), F41 (the search).

**Visual deliverables and skills.** Page and layout (the interaction and
the phone view): Impeccable and Anthropic Frontend Design as approved; no
diagram and no scientific figure, stated in the plan.

**Acceptance criteria.**

1. With JavaScript disabled nothing is lost: the F125 tests pass
   unchanged.
2. The modules make no request, set no cookie, and write to no browser
   storage while every control is operated, shown by the extended scan;
   `site/learner/progress.js` stays the only script that stores anything.
3. Every control (switch, selection, modes, zoom, filters, region
   selector) works by keyboard with visible focus and a label; the
   accessibility scan passes; the screen-reader reading order is recorded
   in the manual pass; reduced motion is respected.
4. On a phone the region selector, the focused view, and the list are
   present and the page reflows at 320 CSS px; at desktop and tablet
   widths the map's labels stay at or above the minimum size, shown by a
   test.
5. The payload of the enhancement is measured and within budget; the
   search finds the same lessons with and without the filters; the
   progress marks and recommendations behave as before (the F13, F14, and
   F41 tests pass).
6. The display label and the navigation wording are decided by the owner
   in the review of the preview and applied with the address and every
   anchor unchanged, shown by the test over the previous addresses.
7. The rendered review has its three parts on the Issue, and the owner's
   pass over the preview (the home page of F124, this atlas, the lesson
   of F123) at desktop, tablet, and phone widths is recorded here as the
   preview gate; the selected skills and their observable effect are
   recorded.
8. The full verification run passes.

**Risk.** Medium. The modules touch the site's main navigation; the
no-script tests, the storage scan, and the keyboard tests guard them.

**Detailed implementation plan expected.** Yes, short: the modules, the
controls, the tests.

### F127 — The rollout: every lesson in the reading-column template, the capstone and supporting-page templates, and the final visual acceptance

**Changed by the change cycle `site-navigation-and-atlas` (requirements
decisions 40 and 41, ADR 021, 2026-10-30), before any Issue exists:** the
rollout starts after F132 to F135 are merged, since they change the
header, the footer, About, the setup page, the lesson template, and the
shared CSS it rolls out; the preview gate is the owner's rendered pass on
F133 (the atlas) and F134 (Home), with F123's lesson, recorded on their
Issues, in place of the review on the Issues of F124 and F126. A course
opening's illustration may be the sequence's illustration of the atlas
(interface artwork of decision 41) or a verified figure of the course; the
About and supporting pages take their content from F132 and F134 and only
their layout from this feature. The rest of the block stands.

**Changed by the change cycle `textbook-layer` (requirements decision 43,
2026-11-04), before any Issue exists:** the course openings leave this
feature. They become the course and method-path introductions of F156
(the source, the generator, and the pilot on Classical mechanics and the
law-discovery path) and of the batch features F159, F161, F162, and F163
(the other sequences); the About text comes from F157. F127 keeps the
reading-column rollout of every lesson, the capstone template, the
supporting pages, and the final visual acceptance; its title, goal,
outcome, scope, and criterion 2 below are brought in line, and its
migration plan adds no course route (the introductions' address
`/courses/<sequence-id>/` is F156's). An introduction page already
published when F127 runs takes the reading column and the shared chrome
like any other supporting page, and its text is not changed here. A
module opening (a grouping within a course for a purpose the migration
plan names) stays this feature's, as before; none is invented.

**Changed by the change cycle `teaching-by-construction` (requirements
decision 44, 2026-11-13; the overlap of the change request's Appendix
A3), before any Issue exists:** the compact lesson header and the
reproduction disclosure are F174's, and the excerpt presentation (the
Source link, the display forms, the highlighting) is F175's. Both precede
F127, which rolls the reading column out over them and does not rework
the header, the last section, or the excerpts; its migration plan
sequences the teaching pilots F165 to F167 and F176 as it sequences the
other lesson features in flight. F127 gains F174 and F175 as
dependencies; the rest of the block stands.

**Source.** Change request sections 4 ("Remaining templates"), 6, 8
(slice F, and the publication-ready polish of slice G), and 9;
requirements decision 36 ("Shared templates"), decision 37, and the
non-goals; ADR 018 decisions 2, 5, and 6.

**Problem.** After the preview, the chrome is the atelier's but one
lesson reads in the new column, no capstone
template exists, and the About and supporting pages have the chrome
without the language.

**Goal.** Roll the design out across the site: every lesson in the
reading-column template, the capstone template defined and sampled, the supporting pages
in the same language with every function preserved, and the owner's final
visual acceptance at desktop, tablet, and phone widths.

**User-visible outcome.** The whole site reads as one scientific
publication: every
lesson has the calm column, the table of contents, legible code and
equations, larger figures where useful, its prerequisites, and previous
and next; the glossary, evidence map, setup, contribution, search, and
licence pages look like the rest and work as before.

**In scope.**

- **The migration plan**, written first: which pages, in which order, in
  how many pull requests (each a full run), which routes are added (only
  for a clear purpose named here; the introductions' routes are F156's,
  not this feature's), and how
  the lesson features in flight, F115, and the introduction features
  (F156, F159, F161 to F163) are sequenced or rebased.
- **Every lesson in the reading-column template**: the opt-in of F123
  becomes the default; every executed cell, number, figure, claim,
  section identifier, reference, and footer command unchanged (the diff
  of the executed outputs, the reproduction check, and the experiment
  check on every lesson in a full run).
- **The capstone template**: the strong project opening and the spacious
  model and results presentation, with the rule that dark navy may frame
  visualizations while instructions stay readable (the contrast test),
  specified in the design specification docs/atelier.md, implemented in the CSS, and sampled on
  the component sample page; applied by the first capstone feature that
  publishes a capstone (F80, F87, or F88), since none is published today.
  A standalone interactive lab stays separately scoped.
- **About and the supporting pages** (about, glossary, evidence, set up,
  contribute, educators, the component sample page) in the same language
  with every function preserved: the glossary's terms and links, the
  evidence map's claims, the setup page's commands and its test, the
  contribution forms, the search, the licences; the instructor packs
  unaffected (F59).
- **The polish**: the owner's final visual acceptance across the
  representative pages at three widths, recorded on the Issue; what it
  changes is applied in the same feature.
- **The tests**: every existing page test (F41, F42, F19, F39, F57, F59,
  F62, F64, F117); the accessibility scan, the keyboard pass, the reflow
  at 320 CSS px, reduced motion, and the payload on every page; the
  asset-source rule for every illustration; every internal link, anchor,
  and previous address; determinism.

**Out of scope.** Any change to a lesson's prose (F115, F116), numbers,
figures, or claims; animation; the interactive pendulum (F128); an
experiment gallery; a route without a purpose named in the migration
plan; a published capstone (the capstone features).

**Dependencies.** F123, F124, F126, and the owner's recorded review of
the preview (the preview gate); coordinated with F115 and F116 and with
the lesson features in flight, as the rules of this phase say; since
`teaching-by-construction`, F174 and F175.

**Visual deliverables and skills.** Page and layout (the lessons, the
supporting pages, the capstone template): Impeccable and Anthropic
Frontend Design as approved. (Since `textbook-layer` the openings and
their illustrations are F156's and the batch features'.)

**Acceptance criteria.**

1. Every lesson renders in the reading-column template with its executed
   cells, numbers, figures, claims, section identifiers, references, and
   footer commands unchanged, shown by the diff of the executed outputs
   and by the reproduction and experiment checks of a full run.
2. Routes exist only as the migration plan says; every existing
   address, anchor, and link (the introductions' included) resolves,
   shown by the test over the previous addresses. (Since `textbook-layer`
   the course openings are F156's and the batch features'.)
3. The supporting pages keep every function: the tests of F41, F42, F19,
   F39, F57, F59, F62, F64, and F117 pass unchanged.
4. The accessibility scan passes on every page; the keyboard pass, the
   reflow at 320 CSS px, reduced motion, and the payload hold on every
   page, with the sizes recorded.
5. The capstone template is specified, implemented, and sampled with the
   navy framing and readable instructions passing the contrast test, and
   named by the capstone features' definition of done.
6. The rendered review has its three parts for the representative pages,
   and the owner's final visual acceptance is recorded on the Issue; the
   selected skills and their observable effect are recorded.
7. Every full verification run of the feature passes with no check
   weakened; the build is deterministic.

**Risk.** Medium. Every page changes layout; the tests of every earlier
page feature, the reproduction and experiment checks, and the rendered
review catch regressions; nothing scientific changes.

**Detailed implementation plan expected.** Yes: the migration plan is the
plan.

### F128 — The validated interactive pendulum on the home page

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked (requirements
question 14). The interactive pendulum has no priority now. No
interactive pendulum is added to the site; the existing implementation
and validation code are kept unchanged; the feature is reconsidered when
there is a concrete didactic need. No Issue is created until then. The
block below is kept as approved.

**Changed by the change cycle `site-navigation-and-atlas` (requirements
decision 40 and unresolved question 14, 2026-10-30):** since F134 the home
opening is the hero, not the pendulum figure, so this feature is no longer
tied to Home. It is neither cancelled nor dropped: whether it is still
wanted, and where (the classical mechanics course or "How we verify the
science"), is the owner's decision when creating its Issue; the block's
validation, cross-language check, and controls stand for whichever page
is chosen, with "the home page" read as that page.

**Source.** Change request sections 4 ("Home", item 2), 6 (the homepage
pendulum), and 8 (slice G); requirements decision 36 (the owner's answer
of 2026-10-17) and unresolved question 14; ADR 018 decision 4; the widget
rules of F07 and F43 and the verified display forms. **Gate:** this
feature starts only when the owner decides question 14 by creating its
Issue; until then the home opening stays the static figure of F124.

**Problem.** The opening figure of F124 is static by decision. An
interactive double pendulum would let a visitor play with the model, but
physics computed in the browser must agree with the verified Python
implementation, must not drift from it, and must stay optional,
accessible, and honest about what is validated.

**Goal.** A widget under the F07 convention that integrates the double
pendulum in the browser, validated numerically and checked against the
Python reference across languages, with play, pause, and reset, parameter
controls with units and sensible limits, starting paused or under reduced
motion, with the static figure as its fallback and a label that says what
is validated.

**User-visible outcome.** The opening figure gains controls: a visitor
starts, pauses, and resets the pendulum, changes a parameter within its
limits, and reads what the animation does and does not establish; without
scripts, or under reduced motion, the static figure stands.

**In scope.** The numerical validation record of the model in Python
(the existing checks of M9: the small-oscillation modes and the energy;
a reference trajectory at fixed parameters and step with a stated
tolerance, and a convergence check); the browser implementation as a
dependency-free module that integrates the same equations with the same
scheme; the cross-language reference check as a built-site test (the
browser trajectory at the reference parameters compared with the Python
reference embedded by an executed cell, within the stated tolerance); the
controls, units, limits, and the paused start; the reduced-motion rule;
keyboard operation and visible focus; the static fallback kept; no
request, cookie, or storage; the payload; the label that distinguishes
the validated model from an illustration (the step, the regime, the
sensitivity to initial conditions); an independent scientific review.

**Out of scope.** A physics engine or any library; canvas without a
static equivalent; other animations; an experiment gallery; a standalone
interactive lab (separately scoped); a change to the M9 lesson beyond
reusing its code.

**Dependencies.** F124, F68 (the implementation), F07 and F43 (the widget
convention and the observed-value test), the owner's decision (question
14).

**Visual deliverables and skills.** An animation of a scientific result:
the PBC Scientific Visualization skill; the interaction: Anthropic
Frontend Design as approved; no diagram.

**Acceptance criteria.**

1. The validation record exists and the Python reference trajectory and
   tolerance are stated.
2. The browser trajectory equals the Python reference within the
   tolerance at the reference parameters, shown by the built-site test;
   a changed browser implementation that drifts fails it.
3. Play, pause, and reset work by keyboard with visible focus; the
   parameters have units and limits; the widget starts paused and stays
   static under reduced motion; the static figure is the fallback without
   scripts.
4. The widget makes no request, sets no cookie, uses no storage, and
   stays within the payload budget, shown by the F07 checks.
5. The label states what is validated and what is not; the independent
   scientific review confirms it.
6. The rendered review has its three parts on the Issue; the full
   verification run passes.

**Risk.** Medium. Physics computed in the browser; the cross-language
test and the independent review are the guard.

**Detailed implementation plan expected.** Yes, short.

### F129 — The scientific-figure and conceptual-diagram skill pilots, and the owner's decision on authoring integration

**Changed by the change cycle `teaching-by-construction` (requirements
decision 44, 2026-11-13; the overlap of the change request's Appendix
A3), before any Issue exists:** the scientific-figure pilot leaves this
feature for F170, whose six-class audit and style pilot include a
numerical-integration figure under the same skill, with the same
preserved values, commands, and claims. F129 keeps the conceptual-diagram
pilot and the owner's decision on how the skills reach the lesson
templates, coordinated with F116 and with F170's design language; read
"both pilots" below as the diagram pilot, and the scientific-figure
parts of the scope and criteria as F170's. The two are never in flight on
the same lesson. The title stays, for its identifier's history.

**Source.** Change request section 7 ("Bounded pilots and approval": the
conceptual-diagram pilot and the scientific-figure pilot) and section 8
(slice H); requirements decision 38 (the pilots) and unresolved question
15 (no Manim pilot); ADR 019 decision 6.

**Problem.** The project-owned skill and the approved Diagram Design
guidance of F122 are untested on real material. Whether they improve a
figure or a diagram, at what cost, and whether they should reach the
lesson templates is unknown, and must not be decided by applying them
everywhere.

**Goal.** Two bounded pilots on existing material, each with before and
after artifacts, qualitative rubric findings, build and runtime cost,
known limitations, and the owner's decision, with the verified values and
commands preserved; and the owner's decision on whether and how the
skills reach future lesson templates, coordinated with F116.

**User-visible outcome.** At most one lesson's conceptual diagram and one
lesson's figure read more clearly, with the same values, commands, and
claims; nothing else changes.

**In scope.** The conceptual-diagram pilot: one existing mechanics
concept (chosen in the Issue, from a lesson of F32 or F33), redrawn with
the Diagram Design guidance (or, if F122 dropped it, with the
project-owned skill's conceptual guidance and the design specification,
stated) and compared with the existing simpler verified SVG, for learner
value without a new heavyweight dependency; its science checked
independently. The scientific-figure pilot: one existing mechanics or
numerical-integration plot (chosen in the Issue; a lesson outside
mechanics 01 to 05, or sequenced with F115), recomposed under the
project-owned skill in its figure-writing function with the values at
displayed precision, the commands, and the claims unchanged (the
experiment check and the reproduction check), evaluated for clarity,
uncertainty display, and reproducibility. The record of both pilots
(before and after artifacts as evidence, the rubric findings, the cost,
the limitations) on the Issue or in a document registered in
`docs/project-map.md`; the owner's decision on expansion recorded; what
the decision changes in the skill, the specification, or the authoring
guide applied in the same feature, nothing applied to any other lesson.

**Out of scope.** A Manim pilot (not scheduled); any other lesson;
mandating a skill on lessons; the lesson template and the authoring
guide's editorial sections (F116); changing a value, a command, or a
claim; an authored committed SVG as the lesson's diagram (the redrawn
diagram stays an executed cell with its `conceptual` label, ADR 018
decision 2; if the pilot finds a need the code-drawn form cannot meet,
the record says so and a later ADR decides).

**Dependencies.** F122 (the skills), F32 and F33 (the diagrams), F05 (the
numerical-integration figures); coordinated with F114 to F116.

**Visual deliverables and skills.** A conceptual diagram: Diagram Design
as approved; a scientific figure: the PBC Scientific Visualization skill;
no page or layout work, so Impeccable and Anthropic Frontend Design do not
apply, stated in the plan.

**Acceptance criteria.**

1. Both pilots have before and after artifacts, the rubric findings, the
   build and runtime cost, and the known limitations recorded.
2. The piloted lesson's values at displayed precision, commands, claims,
   and references are unchanged, shown by the experiment and reproduction
   checks and the diff.
3. The diagram's science and semantics are checked independently of the
   skill and recorded.
4. The owner's decision on expansion is recorded; nothing is applied
   beyond the two pilots; whatever the decision changes in the skill, the
   specification, or the authoring guide is applied here, coordinated
   with F116.
5. The selected skills and their observable effect are recorded in the
   completion evidence; the independent review names the artifacts it
   evaluated.
6. The verification tier the change needs passes (a figure function
   change selects its lesson; a shared change is a full run).

**Risk.** Medium. One figure and one diagram of published lessons change
presentation; the experiment check and the independent scientific review
guard them.

**Detailed implementation plan expected.** Yes, short: the two choices,
the rubric, the record.

