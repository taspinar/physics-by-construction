# Roadmap history: Phase 11 — Teaching by construction (change cycle `teaching-by-construction`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 11965 to 12923.
## Phase 11 — Teaching by construction (change cycle `teaching-by-construction`)

Every feature in this phase comes from
`docs/changes/teaching-by-construction.md` (human-supplied, 2026-11-13,
revised draft v3, with its Appendix A of owner additions and its
Appendix B, the cross-curriculum audit) and the requirements re-approved
with it on 2026-11-13 (decision 44, with its amendments of decisions 32,
38, and 43 and of the UX expectation on displayed code), and from ADR 023.
`docs/architecture.md`, "Teaching by construction", describes the skill,
the display forms of code, figure provenance, and the reading experience.
What the features inherit without repeating it: the invariants of the
architecture (I36 and I37 added by this cycle), the risk levels of ADR
020 (no level is pre-assigned; each feature's is computed from its paths
and triggers when it runs), the verification tiers of ADR 017 decision 7,
the three-part rendered review of ADR 018 decision 6, the asset classes
and the provenance register of ADR 021 (no new raster permission, no
AVIF), the skills contract of ADR 019 as amended by ADR 023, and the
out-of-scope list of the change request's section 16.

Rules of this phase:

- **Lesson names.** Every block, plan, and Issue names a lesson by its
  slot label and its path, never by its directory number alone (decision
  44; the mapping is in "State at the change cycle
  `teaching-by-construction`").
- **Nothing scientific changes for presentation.** No equation, computed
  value, verified output, unit, figure series, regression, uncertainty
  semantics, reference key, or claim of a lesson changes in a
  presentation or teaching-sequence pull request; a changed published
  claim is the "changed scientific claim" trigger of ADR 020 (Level 3) in
  its own reviewed change. The experiment check, the reproduction check,
  and the diff of the executed outputs show it.
- **Progressive disclosure never deletes.** A derivation essential to
  the main idea stays in the main text; an optional one moves to a
  labelled, linkable depth section, unweakened; every documented anchor
  stays or gets a compatible link.
- **No recipe, no mass migration.** No compulsory narrative sequence is
  imposed; only the named pilot lessons, and at most one approved
  calibration lesson (F169), are revised in sequence. Lessons outside
  them change only through their own separately scoped features.
- **Pilots before rollouts.** F171, F173, F169, F177, and F178 start only
  on the owner's recorded decision on the pilot they follow, recorded on
  the pilot's Issue; a declined or parked rollout is recorded there and
  the feature stays in this roadmap as not started.
- **One writer of the shared files.** F174, F175, F171, and F173 change
  shared inputs (`pbc.authoring`, the lesson filters or template, the
  shared CSS, `pbc.experiment`, `pbc.data.plotting`); none is in flight
  with another of them, with F127, or with another writer of the same
  module; whichever starts second starts after the first is merged. A
  lesson pilot that touches a lesson another open feature touches is
  sequenced or rebased, never merged as one diff.
- **No new mandatory machinery.** No new review role, agent, model
  invocation, review round, frontend framework, backend, external CDN,
  runtime AI service, ECharts, or Plotly.
- **Verification tier.** A feature that changes a shared input is a full
  run; a lesson pilot runs `--base` when its header or front matter
  changes, otherwise the targeted run, and the full run when the targeted
  run reports it. None adds a lesson.
- **When the change is complete.** The criteria of the change request's
  section 15 apply (decision 44, "Acceptance"): the change cycle is
  complete when F164 to F168, F170, F172, F174 to F176, and F116 are
  delivered and each conditional feature (F169, F171, F173, F177, F178)
  is delivered with its evidence or declined or parked by the owner on
  the pilot's Issue. F179 belongs to question 24, not to this criterion.

### F164 — The PBC Physics Teaching skill and its selection rule

**Source.** Change request section 5 (T1) and section 17; requirements
decision 44 ("Physics Teaching skill (T1)"), amending decision 38; ADR
023 decisions 1 and 2.

**Problem.** The voice guide governs sentences and the authoring guide
the scientific and format rules, but nothing helps an author or reviewer
decide how a learner comes to understand the physics: what to ask first,
which step is missing, when a prediction helps, which derivation is
essential, why a code block is shown. The governed skills of ADR 019
cover visual work only.

**Goal.** A concise, versioned, project-owned skill,
.agents/skills/pbc-physics-teaching/SKILL.md, that owns the
pedagogical reasoning layer, with its provenance record, its README entry,
and the selection rule of ADR 023 decision 2 in the workflow documents.

**User-visible outcome.** None directly; the lesson pilots and later
lesson features are planned and reviewed with it.

**In scope.**

- The skill, as `docs/architecture.md`, "Teaching by construction",
  lists its content: the target learner and assumed prerequisites; the
  central question and the counterintuitive point; prerequisite gaps;
  one or two deliberate prediction, experiment, or interpretation
  moments; prediction, derived property, simulation output, measurement,
  and inference kept apart; essential versus optional derivations; the
  archetype of the lesson and its learner journey (the six archetypes,
  with the measured-data lineage, the engineering brief first, the AI
  evidence kind at once, and the proof's assumptions, theorem, proof, and
  numeric example); the teaching purpose of every displayed code block
  and the four display choices of ADR 023; when a long plotting function
  embeds a scientific transformation, showing that transformation;
  types kept where they are the concept; just-in-time placement of
  essential assumptions without dropping any.
- Distilled teaching practice of the named sources (Feynman; Chabay and
  Sherwood; Taylor; OpenStax; McDermott and Shaffer; MIT OpenCourseWare
  and PhET), each with the chapter or section and what its practice
  contributes; original examples; no copied diagram, long extract, or
  unlicensed figure.
- Short PBC before-and-after examples, one of them a case where no
  restructuring is right, each stating why the change improves
  comprehension rather than uniformity.
- Explicit ownership boundaries with `docs/editorial-voice.md`,
  `docs/authoring.md`, and the scientific-visualization skill: the skill
  points to their rules and repeats none.
- The provenance record and the entry in the README of `.agents/skills/`; the
  skills configuration check passes with it.
- The selection rule (ADR 023 decision 2) in `AGENTS.md`, "Visual
  deliverables and skills", and in `docs/process.md`, "Agent skills"; the
  template-owned change to `AGENTS.md` recorded so a template sync keeps
  it.
- A dry run, not merged as lesson changes: the skill applied to two
  lessons of different archetypes (for example M1 and AST8), recorded on
  the Issue as the decisions it produced.

**Out of scope.** Changing any published lesson; the authoring guide,
template, and rubric (F116); a new review role, agent, or score; an
AI-text-detector criterion.

**Dependencies.** This planning (ADR 023); F122 (the skills contract and
the check).

**Visual deliverables and skills.** None (a skill file); the skill is
written under the skill-creation conventions of the README of `.agents/skills/`.
`Skills: none (no visual deliverable; the feature writes the teaching
skill itself)`.

**Acceptance criteria.**

1. .agents/skills/pbc-physics-teaching/SKILL.md exists, concise and
   readable, with its provenance record and README entry; the skills
   configuration check passes.
2. The skill covers the content of the in-scope list, with specific
   references for each named source and no copied diagram or long
   extract.
3. The ownership boundaries with the voice guide, the authoring guide,
   and the visualization skill are stated in the skill, and none of their
   rules is restated.
4. `AGENTS.md` and `docs/process.md` state the selection rule of ADR 023
   decision 2; no review role, agent, model call, or round is added.
5. The dry run on two lessons of different archetypes is recorded with
   the concrete decisions the skill produced, including at least one
   "leave as it is".
6. No published lesson changed; the verification tier the change needs
   passes, run last.

**Risk.** High. `.agents/skills` and `AGENTS.md` are protected paths,
so the detector's minimum is Level 3: the full verification, the full
review, and the owner's approval of the exact commit.

**Detailed implementation plan expected.** Yes, short.

### F165 — Didactic pilot on M1, `mechanics/01-kinematics-as-a-program`

**Source.** Change request section 6 (T2, the row of lesson 01, and
acceptance 1 to 9); requirements decision 44 ("Mechanics didactic pilot
(T2)"), amending decision 32.

**Problem.** F115 improved M1's sentences but could not move a
visualization, an experiment, or a derivation. The lesson relates a
state-update rule to an exact trajectory and first-order convergence;
whether a learner meets a concrete prediction and a small Euler step
before the local and global error analysis is a sequencing question.

**Goal.** M1's teaching sequence redesigned with the skill, with the
code-reading journey made clear by the forms of F175, scientifically
unchanged, and judged by the owner on the rendered page.

**User-visible outcome.** M1 leads with the question, a prediction, and
a small step, then the discrepancy and its meaning, then the asymptotic
analysis; the learner finds the state update without reading plot layout
or repeated docstrings.

**In scope.** The record of the learner, the target misconceptions, and
why the sequence suits this subject; the before-and-after reading map
(where the main question, first intuition, first calculation, first
experiment, interpretation, key derivation, and conclusion appear, and
what stayed and why); the revised sequence; the code display of M1 under
ADR 023 (exact full or exact selections; a derived form only where F175
built it and it clarifies); a Δt interaction as a candidate for F177,
recorded, not built; the independent scientific and editorial review;
rendered screenshots at desktop and phone widths; concrete observations
of comprehension (for example, an unfamiliar reviewer explains the
experiment's purpose and answers the self-check), never statistics.

**Out of scope.** M2 and M4 (comparison cases); a changed claim; a new
widget; other lessons; the header and reproduction presentation (F174).

**Dependencies.** F164; F175 (the excerpt forms, so that M1 is revised
once); F115 (delivered).

**Visual deliverables and skills.** A lesson's teaching sequence;
scientific figures only if one moves or is redrawn. `Skills:
pbc-physics-teaching, pbc-scientific-visualization` (the second only if
a figure changes).

**Acceptance criteria.**

1. The learner, the misconceptions, and the reason for the sequence are
   recorded on the Issue.
2. The before-and-after reading map is recorded, with what stayed
   unchanged and why.
3. A reader reaches the central experiment and its purpose without first
   parsing implementation or build provenance.
4. Every equation, scope, claim, computed value, figure, exercise
   solution, and excerpt is unchanged in substance (the experiment and
   reproduction checks and the diff of the executed outputs); any change
   to a published claim was split out and escalated.
5. Moved material stays accessible and linkable; documented anchors stay
   or have compatible links (the anchor test).
6. The state update is locatable without plot layout or redundant
   docstrings; every displayed block names its teaching purpose in the
   plan or review; exact and derived forms are labelled (I36).
7. The independent review is recorded; the owner accepted or rejected
   the approach on the rendered page at desktop and phone widths,
   recorded on the Issue.
8. Concrete comprehension observations are recorded; no invented
   statistics.
9. The verification tier the change needs passes, run last.

**Risk.** Medium. One published lesson's sequence changes; the checks
and the independent review guard its science.

**Detailed implementation plan expected.** Yes, short.

### F166 — Didactic pilot on M3, `mechanics/03-projectile-motion-with-drag`

**Source.** Change request section 6 (T2, the row of lesson 03);
requirements decision 44.

**Problem.** M3 separates numerical validation from whether the model
describes a real ball, but the best-launch-angle question can fall out of
view behind the validation.

**Goal.** M3's sequence redesigned: the launch-angle question stays
visible, drag and no-drag trajectories are compared early, and the
convergence and limiting-case checks answer whether the simulation is
trustworthy.

**User-visible outcome.** The learner sees the question and the
drag/no-drag comparison early, then why the simulation can be trusted,
then what it does not say about a real tennis ball.

**In scope.** As F165's in-scope list, for M3, with the code display
under the existing exact forms (F175's forms if merged first); a
launch-angle interaction recorded as a candidate for F177, not built; a
precomputed angle grid never presented as continuous optimisation.

**Out of scope.** As F165's.

**Dependencies.** F164; F115 (delivered). F175 is not required.

**Visual deliverables and skills.** As F165. `Skills:
pbc-physics-teaching, pbc-scientific-visualization` (the second only if
a figure changes).

**Acceptance criteria.** Criteria 1 to 5 and 7 to 9 of F165, for M3;
and: 6. the launch-angle question is visible from the opening to the
conclusion, and the model's limits (the real ball) stay stated.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F167 — Didactic pilot on M5, `mechanics/05-numerical-integrators`, and the review of the M1 to M5 sequence

**Source.** Change request section 6 (T2, the row of lesson 05, the
control cases, and the sequence review) and section 10 (the integrator
explorer); requirements decision 44.

**Problem.** M5 compares error, force-evaluation cost, and long-run
energy well, and has an interactive explorer, but carries about 5,300
words and 28 excerpt calls at difficulty 2; the essential choice of
update rule sits among complex-number, eigenvalue, and modified-energy
derivations that may be optional at that level.

**Goal.** M5's sequence redesigned: the comparison or the explorer
closer to the central question, the essential choice of update rule in
the main text, the advanced derivations in labelled, linkable depth
sections unweakened, and the integrator order findable in the code
without plot layout; then the M1 to M5 sequence reviewed and the owner's
decision on the pilot approach recorded.

**User-visible outcome.** M5 asks which update rule to trust and shows
the answer early; the derivations remain one link away; the explorer
sits where it teaches.

**In scope.** As F165's in-scope list, for M5, with the existing
explorer moved and explained, not rebuilt (no new data, controls, or
dependency); the annotated integrator excerpts under F175's forms and
highlighting; then the review of the whole M1 to M5 sequence for
progression and missing bridges (M2 and M4 as comparison cases, with any
needed scientific correction recorded as separate work); and the owner's
decision on the pilot approach (accept, revise, or reject), recorded on
the Issue as the gate of F168 and F116.

**Out of scope.** As F165's; rebuilding the explorer; changing M2 or M4.

**Dependencies.** F164; F175; F165 and F166 (the sequence review needs
all three).

**Visual deliverables and skills.** As F165; the explorer's placement is
a page change. `Skills: pbc-physics-teaching,
pbc-scientific-visualization` (the second only if a figure changes).

**Acceptance criteria.** Criteria 1 to 9 of F165, for M5; and:
10. The explorer is moved and explained without a change to its data,
    controls, or tests (the F07 checks pass unchanged).
11. The sequence review of M1 to M5 is recorded with the bridges added or
    proposed, and the owner's decision on the pilot approach is recorded
    on the Issue.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F168 — Cross-course teaching calibration on four lesson archetypes

**Source.** Change request section 7 (T3) and Appendix B; requirements
decision 44 ("Cross-course calibration (T3)").

**Problem.** M1, M3, and M5 are simulation lessons; a method learned on
them may fit a measured-data lab, an engineering capstone, an agent
lesson, or a proof badly. F116 must not generalise from one archetype.

**Goal.** A source-only diagnostic of the skill and of the code-display
policy on four archetypes, recording good practice and gaps, and a
decision on at most one further redesign.

**User-visible outcome.** None directly.

**In scope.** One teaching map per archetype (the physical question, the
prerequisite bridge, the first observable, the main derivation, the role
of the code, the evidence and its limits, the exercises): a measured-data
lab (AST8 `astrophysics/09-exoplanet-light-curves` and/or MAT6
`materials/05-stress-strain-measurements`, with the data lineage, fit
assumptions, and uncertainty); an engineering capstone (EM9
`electromagnetism/07-adaptive-phased-array-beam-steering` and/or T11
`thermodynamics/09-thermal-engineering-of-an-ai-accelerator`, comparing
where each states its requirements); an AI-evidence lesson with a
recorded replay or held-out evaluation (for example AE3
`agents-llm/13-agent-versus-non-agent-baselines`); a Lean lesson
(`lean/04-lean-exercises-on-your-machine`, a lesson beyond the baseline
without a slot). Examples of good existing
practice and of gaps; the skill corrected where the calibration shows it
wrong (a skill change, re-pinned); the decision on one further redesign
(F169) or none, proposed with its learner-facing problem for the owner.

**Out of scope.** Editing any of these lessons; more than one redesign
proposal; a mass migration.

**Dependencies.** F164; F167 and the owner's decision on the pilot
approach.

**Visual deliverables and skills.** None. `Skills: pbc-physics-teaching`.

**Acceptance criteria.**

1. The four teaching maps are recorded (on the Issue or in a document
   registered in `docs/project-map.md`), each with good practice and
   gaps.
2. Each archetype's distinct journey is stated, and where the pilots'
   method does not transfer is said.
3. Any correction of the skill is made, re-pinned, and passes the skills
   configuration check.
4. The proposal for at most one further redesign, or none, is recorded
   with its learner-facing problem, and the owner's decision on it.
5. No lesson changed; the verification tier the change needs passes.

**Risk.** Low (documentation and, if corrected, the skill; a skill change
is a protected path and raises the level).

**Detailed implementation plan expected.** No.

### F169 — One cross-course teaching redesign (conditional)

**Source.** Change request section 7 ("at most one additional
cross-module teaching redesign"); requirements decision 44.

**Gate.** Starts only if the owner approves, on F168's Issue, the
lesson and the scope F168 proposes; otherwise it stays not started.

**Goal.** One lesson outside mechanics revised in sequence, as F165 does
for M1, with its learner-facing problem solved and its science
unchanged.

**In scope, out of scope, and acceptance criteria.** Those of F165 for
the approved lesson (its name by slot label and path in the Issue), and
the archetype's journey of F168.

**Dependencies.** F168 and the owner's approval; F175 if its code display
changes.

**Visual deliverables and skills.** `Skills: pbc-physics-teaching`, and
the visualization skill if a figure changes.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F170 — Figure language: the six-class audit and the bounded style pilot

**Source.** Change request section 8 (V1, phases 1 and 2) and Appendix
B; requirements decision 44 ("Figure language (V1)"); the scientific
figure pilot of F129, moved here by this planning.

**Problem.** The page's typography and palette are designed and
centralised, but Matplotlib figures start from the defaults except their
size and resolution, and lessons choose their own type sizes, grids,
line weights, legends, and colormaps; the site reads as figures from
unrelated papers.

**Goal.** A documented figure design language, proven on samples of six
classes before anything is rolled out.

**User-visible outcome.** The sample figures read as one system and stay
legible at phone width; nothing else changes.

**In scope.** Phase 1, the audit: representative figures of six classes
(a trajectory, a multi-series numerical comparison, a phase-space plot, a
convergence plot on log–log axes, a heatmap or field, a measured-versus-
model figure with residuals), one of them a numerical-integration figure
outside M1 to M5 or sequenced with F167 (F129's former figure pilot),
baselined at desktop and phone widths with legibility, typography against
the page, legend placement, line and marker hierarchy, colour-scale
semantics, and file sizes. Phase 2, the pilot: the style as an extension
of `FIGURE_SETTINGS` and the tokens of `pbc.authoring.design` (or one
helper beside them) with fonts available to the pinned runner and
deterministic rendering, a restrained plate, axis and label hierarchy,
light grids where useful, line widths, stable dimensions; the one
documented rule for `FIGURE_COLOURS` and the Okabe–Ito `COLOURS`;
sequential and diverging colormaps by data semantics; direct labels where
they help, legends kept where labels collide; repeated status words,
duplicate titles, crowded legends, and excess markers audited without
deleting uncertainty, model identity, units, or needed labels;
specialised styles for phase space, convergence, multi-panel measured
data, and conceptual diagrams. Applied to the sample figures only; their
values, series, and claims unchanged; before-and-after samples; contrast
checks; payload measured; the independent science review; the owner's
decision on rollout (all figures, a selective migration, or none)
recorded.

**Out of scope.** A global change of `FIGURE_SETTINGS` (F171); the
figure status and credit (F172); a new palette; any figure outside the
samples; the conceptual-diagram pilot (F129).

**Dependencies.** This planning; F122 (the visualization skill).

**Visual deliverables and skills.** Scientific figures. `Skills:
pbc-scientific-visualization`.

**Acceptance criteria.**

1. The six-class audit is recorded with baselines at desktop and phone
   widths.
2. The design language is documented (in the visualization skill or the
   authoring guide's figure section), with the usage rule of the two
   palettes and colormaps by semantics.
3. The sample figures follow it with values, series, units, uncertainty,
   and claims unchanged (the experiment and reproduction checks), bytes
   reproducible, and contrast checks passing.
4. Payload and build cost are measured and within the accepted budgets.
5. The independent science review confirms that no sample misrepresents
   values, uncertainty, residuals, or scales.
6. The owner's decision on rollout is recorded on the Issue.
7. The verification tier the change needs passes, run last.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F171 — Figure language rollout (conditional)

**Source.** Change request section 8 (phase 3); requirements decision 44.

**Gate.** Starts only on the owner's decision on F170's Issue, and with
the scope it names (all figures or a selective migration).

**Goal.** The approved defaults centralised and applied with the
plot-specific helpers the decision needs.

**In scope.** The shared settings or helper; the figures in the approved
scope; the full run with the artifact and reproduction comparisons and
visual spot checks; payload and visual differences measured; AI6's
model-input figures excluded unless separately reviewed (I37).

**Out of scope.** Figures outside the approved scope; figure status and
credit (F173).

**Dependencies.** F170 and the owner's decision.

**Visual deliverables and skills.** `Skills: pbc-scientific-visualization`.

**Acceptance criteria.**

1. The approved scope is applied and nothing beyond it.
2. Every figure's values, series, and claims are unchanged (the full run
   with the experiment and reproduction checks); the build is
   deterministic.
3. Visual spot checks per figure class at desktop and phone widths are
   recorded; payload and build time stay within budget.
4. AI6's input fixtures are byte-identical, or their separate review is
   recorded.

**Risk.** High (planning risk: every figure; a shared input). The ADR 020
level is computed from the paths and triggers when the feature runs.

**Detailed implementation plan expected.** Yes.

### F172 — Figure status, credits, and portable provenance: the pilot on AST8, MAT6, and one mixed figure of another course

**Source.** Change request section 9 (V2a to V2c) and Appendix B,
sections 3 to 5; requirements decision 44 ("Figure status, credits, and
portable provenance (V2)").

**Problem.** A measured figure states its status twice (the box
`label_status()` paints and the caption's `fig-status`) and paints a long
credit into its PNG with `add_credit()`, crowding the chart; but
`check_figure()` and its tests require both, and the PNG is the same
bytes on the page and in the experiment output, so the credit travels
with a saved image today. Removing the labels alone would weaken checks
and sometimes break attribution.

**Goal.** One validated metadata and credit contract across the page and
the exported PNG, proven on AST8 (`draw_transit_fit`), MAT6
(`draw_stress_strain`), and one mixed measured-and-model figure of
another course, with the owner's choice on branding.

**User-visible outcome.** On the sample figures the chart area holds the
data; one status and a short credit sit at the caption, with the full
provenance on demand; a saved PNG still says what it is and whose data it
shows.

**In scope.** The contract of `docs/architecture.md`, "Figure provenance
off the chart area": the caption's one status (stating mixed processed
and simulated roles) and short credit rendered from the cell's
declarations and the dataset card, the full provenance in a native
`<details>` or the dossier; the portable PNG metadata written by
`pbc.experiment.encode()` from the same declarations (or the sidecar
manifest bound to the figure digest, if embedded metadata fails), for
figures that opt in only, which in this pilot are the three samples, and a
short visible credit where a card's terms require it; the per-card rights
check; shorter labels, a shared legend or direct labels on the samples
with equivalent machine-checked title and legend semantics; disclosed
display thinning, if any, with computation on all records; the migrated
assertions of `check_figure()` and `tests/unit/test_data_plotting.py`
for the samples, equally strong or stronger; examples with and without a
small visualization credit for the owner's choice; every figure that
does not opt in keeps byte-identical PNGs, AI6 called out: its
model-input figures stay byte-identical; desktop and phone legibility,
file size, determinism, page-to-experiment byte identity, and the
downloaded image's identity; the independent rights and science review.

**Out of scope.** Figures beyond the three samples (F173); the figure
style (F170); a watermark, a mark over data, a mandatory brand, any
ownership wording for external data; removing a status or credit without
the migrated checks.

**Dependencies.** This planning; F50 (the dataset cards); F104 and F107
(the sample lessons, delivered).

**Visual deliverables and skills.** Scientific figures and their caption
presentation. `Skills: pbc-scientific-visualization`.

**Acceptance criteria.**

1. Before-and-after evidence for the three samples at desktop and phone
   widths and as exported PNGs is recorded.
2. One authoritative strategy for status and credit across the page and
   the export is documented and validated: the PNG's metadata (or bound
   manifest) holds status, figure identity, dataset, and attribution
   consistent with the card, deterministically, with page and experiment
   bytes identical.
3. The status, rights, and figure checks for the samples are equal or
   stronger; no third-party attribution is lost; no ownership wording
   appears.
4. The metadata is written only for the three samples, which opt in:
   every other figure's PNG is byte-identical before and after (the
   experiment and reproduction comparisons of the full run), and AI6's
   model-input figures and replay evidence are unchanged (its replay
   check). If the metadata cannot be kept opt-in, the change is reviewed
   as a figure change across the whole site before it proceeds.
5. The owner's branding choice is recorded on the Issue, with the
   decision on rollout (F173).
6. The verification tier the change needs passes, run last.

**Risk.** Medium (sample figures and their checks; a change to
`pbc.experiment.encode()` or `pbc.data.plotting` is a shared input that
every lesson imports and raises the tier to a full run; the opt-in keeps
every other figure's bytes unchanged, and without it the change is a
figure change across the whole site).

**Detailed implementation plan expected.** Yes.

### F173 — Figure status and credit rollout (conditional)

**Source.** Change request section 9 (V2b in the slice table) and
section 14; requirements decision 44.

**Gate.** Starts only on the owner's decision on F172's Issue.

**Goal.** The validated single-source provenance applied to every
figure that paints a status or a credit, with the tests migrated.

**In scope.** `label_status()`, `add_credit()`, and `check_figure()` as
the contract requires; every dataset's credit rendered from its card;
every measured figure's caption and PNG metadata; the reference-figure
and lesson tests migrated; per-card rights; AI6 excluded unless
separately reviewed; the full run.

**Out of scope.** Figure styling (F171); new datasets.

**Dependencies.** F172 and the owner's decision.

**Visual deliverables and skills.** `Skills: pbc-scientific-visualization`.

**Acceptance criteria.**

1. Every figure has one visible status on the page, every figure that
   declares a dataset (`fig-dataset`, `fig-model-of`, or a dataset-backed
   `fig-artifact`) also its card's credit (I37), and its PNG carries the
   portable provenance; no figure loses an attribution its card requires.
2. The migrated checks are equal or stronger, shown by their tests,
   including the reference-figure tests; no check is dropped.
3. The full run passes; the build is deterministic and page and
   experiment bytes are identical.
4. AI6's fixtures are byte-identical or separately reviewed.

**Risk.** High (planning risk: shared figure code and checks). The ADR
020 level is computed from the paths and triggers when the feature runs.

**Detailed implementation plan expected.** Yes.

### F174 — Reading experience: the compact lesson header and the reproduction disclosure

**Source.** Change request section 11 (U1a, U1c, U1d) and Appendix A3;
requirements decision 44 ("Reading experience and code presentation
(U1)").

**Problem.** The lesson header gives connections, prerequisites, related
lessons, and catalogue metadata the same prominence as the lesson's
purpose; the reproduction section repeats infrastructure detail in the
reading flow.

**Goal.** A shorter above-the-fold orientation and a quieter last
section, with every fact still on the page.

**User-visible outcome.** A lesson opens with its title, place, level and
method, purpose, and key outcomes; the details are one click away in a
native disclosure; previous and next are easy to find, also at the end;
the reproduction section reads as one sentence with the full commands in
a disclosure.

**In scope.** The header's visible part and the closed native
`<details>` for the full connections, prerequisites, glossary, and
related lessons, generated by the context regions of
`pbc.authoring.context` and `site/context.py`; previous and next at the
end of the lesson without repeating identical navigation; the
reproduction section's sentence and closed disclosure from
`pbc.authoring.reproduce`, with its heading, anchor, commands, files, and
tests kept and no command shown twice; the surrounding CSS of figure
status only (V2 owns the status); no-script operation, keyboard and
screen-reader order, 320 CSS px reflow, and every anchor and link;
before-and-after rendered screenshots on M1, M5, and MAT6.

**Out of scope.** The excerpt presentation (F175); the reading-column
rollout (F127); figure status (F172); any lesson's prose.

**Dependencies.** This planning; never in flight with F175 or F127.

**Visual deliverables and skills.** Page and layout. `Skills: impeccable,
frontend-design` (as approved under ADR 019).

**Acceptance criteria.**

1. The header shows the stated visible items; the rest is in a closed
   native disclosure on the same page; no metadata, link, or anchor is
   lost (the page tests and the anchor test).
2. Previous and next are reachable at the top and at the end of a lesson.
3. The reproduction section keeps its anchor, commands, files, and tests,
   with the reproduction and experiment checks passing; no command is
   shown twice.
4. Everything works without scripts; the accessibility scan, keyboard
   pass, and 320 CSS px reflow pass.
5. Before-and-after screenshots of M1, M5, and MAT6 are recorded; the
   owner's acceptance is recorded on the Issue.
6. The full verification run passes, run last.

**Risk.** Medium (every lesson page; nothing scientific changes).

**Detailed implementation plan expected.** Yes, short.

### F175 — Code presentation: exact selections, the generated signature, executed teaching code, the Source link, and annotated highlighting

**Source.** Change request section 11 (U1b, U1f, U1g, U1i) and section
14; requirements decision 44 ("Reading experience and code presentation
(U1)", "Derived code on the page"); ADR 023 decisions 3 to 7.

**Problem.** An excerpt today is a whole object, a line range, or one
region, followed by its repository path and "read from the repository
when this page was built"; a docstring that repeats the prose cannot be
left out of the display; a learner who needs the body of a long function
gets all of it; annotated excerpts emit escaped HTML without token
colours.

**Goal.** The display forms of ADR 023 in `pbc.authoring.excerpt`, with
their checks, a compact Source link, and the same build-time highlighting
for plain and annotated excerpts; only the support the pilot lessons need.

**User-visible outcome.** Excerpts carry a short Source link in place of
the path sentence; long functions can be shown as labelled exact
selections; annotated excerpts are coloured like the others; copying
code copies code only.

**In scope.** Multi-range exact selections with visible omission markers
and source line numbers; the marked display-only docstring omission; the
generated signature (from the function, with defaults and the units of
the interface table, labelled); executed teaching code as ADR 023
decision 5 says, only if a pilot lesson (F165, F167, F176) needs it, with
its checks; the labels of each form; the compact Source link and the
Figure source link, with path, line range, and commit in the link and the
marker's metadata; build-time deterministic highlighting of annotated
excerpts (a highlighter already pinned; a pinned dependency change if
Pygments becomes direct), with line numbers, note anchors, and marked
lines distinguishable without colour; copy behaviour; the checks of ADR
023 decision 7 in the excerpt tests and the lesson source check; the
authoring guide's excerpt section updated; keyboard scrolling,
screen-reader order, contrast of the marked-line background, 320 CSS px
overflow, and consistency with Lean formatting.

**Out of scope.** Deciding which code each lesson shows (F165, F167,
F176); a general code-simplification facility; changing any Python
source to shorten a display; a runtime highlighter or CDN; Lean
simplification.

**Dependencies.** This planning (ADR 023); F164 (merged first: the
skills check of ADR 019 decision 3 fails on a plan that names
`pbc-physics-teaching` before it exists); F35 (the annotated excerpts);
never in flight with F174 or F127.

**Visual deliverables and skills.** Page presentation of code. `Skills:
frontend-design` (as approved), `pbc-physics-teaching` for the labels'
wording.

**Acceptance criteria.**

1. Each form of ADR 023 decisions 3 to 5 is available, labelled, and
   covered by tests: an exact selection matches the pinned lines (or the
   one documented whitespace rule) with accurate markers and line
   numbers; a generated signature equals what the build reads from the
   function, defaults included; executed teaching code, if built, runs
   with its checks.
2. Unmarked non-executed code still fails the build; no check is weakened.
3. Every excerpt shows the compact Source link; the path, range, and
   commit are in the link and metadata, and the link opens the right
   lines at the right commit (a built-site test).
4. Plain and annotated Python excerpts render with the same accessible,
   deterministic token highlighting; notes work; copied text holds no
   line number or glyph.
5. Accessibility, 320 CSS px overflow, and the determinism check pass.
6. The full verification run passes, run last.

**Risk.** Medium (shared authoring; every page with an excerpt).

**Detailed implementation plan expected.** Yes.

### F176 — Code-selection pilot on MAT6, W7, FL2, SA5, and one Lean lesson

**Source.** Change request sections 4 ("Focused cross-module
code-presentation review"), 11 (U1e, U1h, U1i, the pilot review set), and
17; requirements decision 44.

**Problem.** In the audit's sample 13 of 17 lessons show at least one
complete `draw_*` function; some of those compute the science
(MAT6 `draw_elastic_regime`, W7 `draw_scaling`), others only lay out a
plot, and some lessons already separate the two well (T11, AST8).

**Goal.** The code display of five pilot lessons decided block by block
under the skill and ADR 023, with each lesson's science unchanged.

**User-visible outcome.** In the pilot lessons the physics-bearing code
is visible, plot layout is one Source link away, and the scientific
transformations inside plotting functions are shown as exact selections.

**In scope.** MAT6 (`materials/05-stress-strain-measurements`: the
offset crossing from `gap = ...` through the interpolation, return, and
guard as an exact selection, `e` and `s` explained, the generated
signature or a prose interface summary, the full `draw_*` listings
replaced by figures, interpretation, and Figure source links unless a
transformation must stay visible; the owner reviews the elastic-regime
figure and its source navigation); W7
(`waves/09-lycopodium-diffraction-lab`: smoothing and the `r/λ` scaling
test shown or extracted, with their processed status); FL2
(`fluids/05-navier-stokes-fundamentals`: the projection stages shown,
`draw_projection` linked, the false-colour status and diverging scale
kept); SA5 (`agents-llm/01-an-agent-runs-an-experiment`: allowlist
validation and the trust boundary shown, the diagram's drawing linked);
one Lean lesson (L1 `lean/01-proving-what-the-simulation-showed`, or
`lean/04-lean-exercises-on-your-machine`, a lesson beyond the baseline
without a slot: proofs unchanged, irrelevant diagram code linked). For each displayed block the teaching purpose in
the plan; for each hidden block the dependency check that it holds no
scientific transformation; a moved computation only through a separately
reviewed, risk-classified scientific refactor, never in this feature; T11
and AST8 cited as positive examples, unchanged.

**Out of scope.** M1 and M5 (F165, F167); other lessons (display-only
prototypes or source checks only); a changed computation, plot, or claim;
the excerpt helper (F175).

**Dependencies.** F175; F164.

**Visual deliverables and skills.** Lesson code display. `Skills:
pbc-physics-teaching`.

**Acceptance criteria.**

1. Each pilot lesson's displayed blocks have a recorded teaching purpose,
   and each hidden block a recorded dependency check.
2. No scientific transformation is hidden behind a link because of a
   function's name; the MAT6 guard and W7's smoothing and scaling are
   visible.
3. Every lesson's values, figures, and claims are unchanged (the
   experiment and reproduction checks); exact and derived forms are
   labelled (I36); the Lean proofs are unchanged.
4. A reviewer can name the operation each retained excerpt teaches and
   reach the complete plotting code in one action; recorded with
   before-and-after rendered screenshots.
5. The independent science review of every changed visible algorithm is
   recorded; the owner reviewed MAT6's elastic-regime figure and its
   source navigation.
6. The verification tier the change needs passes, run last.

**Risk.** Medium (five published lessons' display).

**Detailed implementation plan expected.** Yes, short.

### F177 — First selected lesson interaction (conditional)

**Source.** Change request section 10 (I1); requirements decision 44
("Selective interactions (I1)").

**Gate.** Starts only when the owner chooses, on F167's or F168's Issue,
a lesson and an interaction from the candidates the pilots recorded (M1
Δt, M3 launch angle, EM9 steering and phase resolution, AST7 impact
parameter and limb darkening, Q4 analyser angle, T4 temperature, FL5
dam-break depth), with the misconception or prediction a static figure
cannot address; otherwise it stays not started.

**Goal.** One purposeful interaction on the F07 convention.

**In scope.** The chosen widget: a static figure and text first, a
dependency-free module, data precomputed by Python and embedded by an
executed cell (no browser physics unless separately approved), native
accessible controls, no request, storage, or layout shift, reduced
motion; the interactive and static views telling the same story; the
pedagogical need recorded; the scientific review of what the interaction
establishes (a coarse grid never presented as continuous optimisation).

**Out of scope.** F128; ECharts, Plotly, a framework, or a bundler; a
second widget (F178).

**Dependencies.** F167, F168, the owner's choice; F07, F43.

**Visual deliverables and skills.** An interactive figure. `Skills:
pbc-scientific-visualization, frontend-design` (as approved).

**Acceptance criteria.**

1. The pedagogical need is recorded against the pilot record.
2. The widget's values equal the `pbc` data (the F07 observed-value test).
3. Keyboard and screen-reader operation, reduced motion, and the static
   fallback pass the F07 checks; no new network destination, storage,
   dependency, or layout shift; payload within budget.
4. The scientific reviewer approves the scope of what it establishes.
5. The verification tier the change needs passes, run last.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F178 — Second selected lesson interaction (conditional)

**Source and gate.** As F177; starts only if the owner chooses a second
interaction after F177 is merged; at most two in this change.

**Goal, scope, and acceptance criteria.** Those of F177 for the second
chosen lesson.

**Dependencies.** F177 and the owner's choice; F07, F43.

**Visual deliverables and skills.** As F177.

**Risk.** Medium.

**Detailed implementation plan expected.** Yes, short.

### F179 — Reuse of a passed verification group (conditional, requirements question 24)

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked (requirements
question 24; recorded on #385). #385 and this feature stay parked;
question 23 is solved by the higher timeout and the lesson limit. The
reuse of verification groups is assessed later, on the measured time it
saves on ordinary changes; a Level 3 final verification always runs in
full; the decision gives no permission for incremental `main`.

**Source.** The change request's Appendix A6; the owner's proposal #385;
requirements unresolved question 24.

**Gate.** Starts only if the owner answers question 24 with yes at the
review of this planning (or later, recorded on #385); otherwise #385
stays parked and this block not started.

**Problem.** A pull request that changes one group's inputs reruns every
group, although a passed group's result for unchanged inputs and checks
is already known.

**Goal.** A verification group's passed result reused when its inputs
and checks are unchanged, failing closed otherwise, with a Level 3 final
verification always run in full.

**In scope.** The definition of a group's inputs (the files and the
check versions it reads, derived, not listed by hand); where a pass is
stored (a verified run's record, never a committed file); when reuse is
forbidden (a changed input or check, a changed environment identity, a
missing or unverifiable record, a Level 3 final verification, a run on
`main` unless question 23 chose incremental `main`); the record of a
reused group in the run's evidence; tests per case.

**Out of scope.** Reuse inside a group's lessons (ADR 014 already
selects lessons); incremental `main` (F121).

**Dependencies.** The owner's yes; F130 (the risk levels), F61 (the
selection).

**Visual deliverables and skills.** None. `Skills: none (verification
tooling)`.

**Acceptance criteria.**

1. A group is reused only when its derived inputs, checks, and
   environment identity equal those of a stored verified pass, shown by
   a test per forbidding case.
2. A Level 3 final verification runs every group, shown by a test.
3. The run's evidence names each reused group and its origin.
4. The full verification run passes, run last.

**Risk.** High (`scripts/verify.sh` and the workflow are protected paths,
so the detector's minimum is Level 3).

**Detailed implementation plan expected.** Yes.

