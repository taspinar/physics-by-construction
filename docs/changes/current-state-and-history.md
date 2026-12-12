# Change request: one current state with history apart, and the finishing scope up to PBC 1.0

Date: 2026-12-12. Owner: Ahmet Taspinar. Drafted by a drafting session for the owner's assessment (decision Q5 (b) of 2026-12-06 on Issue #676), from `main` at 7db3cea. This is part D2b of Issue #676 (`.agents/plans/676-docs-plan.md`, section "D2b — the change cycle"; decision Q1 (b): every part stays under #676). The owner's decisions of 2026-12-09 make the extension of F160 and D2b **one planning cycle**, so this request also carries the extended F160, the definition of PBC 1.0, the retirement of F129, and the changed order of the method paths.

Started with `./scripts/start-planning.sh current-state-and-history --change <this file> --grill` on the branch `planning/current-state-and-history`. Level 3 (roadmap, requirements), approved through the planning approval; the owner merges the planning pull request.

**Who writes what.** Project Grill (phase 1, with the owner) changes `docs/PROJECT_REQUIREMENTS.md` only: section 3. The project planner (phase 2) changes `docs/roadmap.md`, `docs/architecture.md`, and, if needed, the ADRs: section 4; it does not touch the approved requirements. Anything else (tests, scripts, the guardrails file, the authoring guide, the teaching skill, `docs/products.md`, Issue texts) is outside the cycle: section 5 names where it goes.

**How this cycle runs (the owner, 2026-12-12).** The owner agreed to start D2b on 2026-12-12 and wants no new broad planning round: the decisions of the past days are taken and recorded in the Issue comments, the F160 assessment, the register, the decision list, and the optimised pull-request plan. This cycle only (1) records those decisions formally in the requirements and the roadmap, (2) authorises the extension of F160, (3) actually shortens the roadmap, with references to the archived history, (4) brings stale requirements and project states up to date, and (5) records the agreed scope of version 1.0. The required planning gates run, but **Project Grill asks only about matters that are really undecided (section 6) and reopens no decision already taken** (section 2). No new general assessment round, no new optimisation of the pull-request plan, no reassessment of the lessons. The aim is to start the eleven F160 correction batches as soon as possible; their preparation may run in parallel, without anticipating the formal approval of the scope.

**Facts come from the repository and the open Issues**, never from removed roadmap text paraphrased. Removed text is already kept verbatim in `docs/roadmap-history/` (D2a, pull request #716, merge commit 7db3cea; copied from `main` at 953d714, and `docs/roadmap.md`, the requirements, and the architecture have not changed since).

## 1. What I want

1. `docs/roadmap.md` states **one current state**: what is delivered (one heading per feature), what is open, what is left up to PBC 1.0, the open decisions, and the gates in force. The history is in `docs/roadmap-history/` and is not repeated.
2. `docs/PROJECT_REQUIREMENTS.md` gets a short section of the rules in force and a table of the open questions, and its superseded statements say so.
3. The **finishing scope up to PBC 1.0** is recorded explicitly in the requirements and the roadmap: F160 extended to an assessment and correction of all 127 lessons, a definition of PBC 1.0, F129 retired, and the order of the method paths as decided on 2026-12-09.
4. No new large feature. The aim is to correct and finish the existing product (the scope freeze of 2026-12-09).

## 2. Decisions already taken (binding; summarised, with their sources)

- **B1 to B4 (2026-12-05, Issue #676, body).** B1: a Part B lesson lives in the strand of its primary subject; every URL is kept. B2: only the owner initiates and authorises a merge, possibly through the script. B4: the teaching rules hold for new and revised lessons and are review criteria in F160, with specific attention to the didactic relevance of displayed source code. (B4's "with no separate large migration" is replaced on 2026-12-09, decision 1 below.)
- **Q1 to Q10 (2026-12-06, Issue #676, body)**, in particular Q3 (a): the roadmap keeps one heading per finished feature and no gate script changes; Q6: full blocks are kept for every open feature and every feature without an Issue yet; Q7 (a): the architecture section "Repository state compared with the requirements" is archived as an annex of this request (Annex A, as Issue #681 asks) and the architecture keeps a link.
- **The finishing scope up to PBC 1.0 (2026-12-09)**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7554878624, decisions 1 to 8:
  1. F160 is extended: all 127 lessons assessed one by one with the Editorial Voice Guide, the Physics Teaching skill, the Scientific Visualization skill where relevant, and the code-presentation rules; every lesson has an interesting, natural, fitting introduction; every change comes from an accepted finding with its evidence; good passages and lessons stay. This replaces "no separate large migration" of B4.
  2. Restructuring inside F160 is allowed (moving existing figures, experiments, explanations and derivations; improving the teaching order; necessary conceptual bridges) when the scientific content and results stay. New experiments, models, lessons, changes to registrations, and changes to the content of scientific claims stay separately scoped under the existing risk procedures. A small restructuring gets no Issue or cycle of its own.
  3. The F160 extension and D2b are one cycle; requirements, roadmap and guidelines are changed explicitly.
  4. Batches of 4 to 10 lessons per pull request as a starting point, by complexity, not rigid; the owner's visual and didactic acceptance per course or method path, not per batch; the required reviews and verification per pull request stay.
  5. Documentation: `docs/products.md` split into current state and a history folder; the verification sections of `docs/architecture.md` reduced to the invariants with pointers; dropped and retired roadmap blocks and closing sections no longer in force moved to history; target about 34,300 to about 19,000 maintained lines; the history folders protected; historical decisions, architectural boundaries, interfaces, invariants and scientific registrations kept.
  6. PBC 1.0: section 3, R7 (b).
  7. F129 is retired, provided its relevant goals are shown to be covered elsewhere; the reason is recorded.
  8. The diff of executed outputs is a required, recorded step of every revision pull request; no new permanent verification gate now.
- **The clarifications (2026-12-09)**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7555047718: F129 retired (F160 may record a before-and-after comparison of a conceptual diagram it improves; no separate pilot, no required diagram change); F160 assesses every lesson explicitly on the introduction, natural and interesting language, physical intuition, the understandability of the mathematics, the relevance of displayed code, and the reading experience of the rendered page, and the rendered pages and their visual coherence too, not the sources alone; the Lean lessons' place in the acceptance is stated explicitly; one pull request per working day is a planning assumption, not a limit; corrections only after this scope change is approved; all scientific and verification guarantees kept; the planning, the definition of 1.0 and the scope freeze approved.
- **The rubric (2026-12-09)**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7559982671, and **its calibration**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7561908493: ten items; a finding as weakness, evidence, action, what stays; action classes; no numerical score; thirteen groups (eight courses, four method paths, Lean); every finding with a priority (necessary, desirable, optional) and a status; new conceptual diagrams and new visualisations of existing results fall inside F160 when the science and the results do not change; no required number of diagrams and no fixed share of code; the source-code rules (keep code that shows physics, mathematics, numerical methods or a relevant analysis; table formatting and purely graphical code may go behind Source links; short functions not shortened needlessly). The records are in `docs/reviews/f160/` (`docs/reviews/f160/rubric.md`, the group files, the register).
- **The outcome and routing (2026-12-09)**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7563604361: scientific corrections in their own feature (#706, #709); central corrections in #707 (and #708); phone layout and wide tables in F127 part 2; the older figure style and the retired labels inside F160; the triage rule (confirmed errors, concrete didactic improvements, irrelevant code, missing conclusions and demonstrable display problems are corrected; subjective preferences without clear added value and optional extensions may be rejected or deferred; the owner sees the exceptions, the scientific escalations, the architecture decisions and the cases with several solutions); every finding gets a disposition in a register.
- **The order of the method paths (2026-12-09, Issue #708)**, https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528, item 5: autonomous research before benchmarking, because benchmarking builds on it; the change is limited to the order, the navigation, and the introductions, and requirements decision 42's order is changed by that decision. Delivered by pull request #713 (merge dae59ca): `site/curriculum.yaml` lists the paths `reasoning`, `law-discovery`, `autonomous-research`, `benchmarking`; ADR 013 has the accepted addendum to decision 8; the roadmap has the owner's note in "Slot mapping (change cycle `part-b-scientific-products-and-research`)"; `docs/architecture.md` states it. Only the requirements still state the old order.
- **The register (2026-12-11)**, https://github.com/taspinar/physics-by-construction/issues/676#issuecomment-7614337589: the register was copied into `docs/reviews/f160/register/` as it stood on that day and "stays the working progress record outside the repository until D2b decides otherwise" (section 6, choice for the owner).
- **F127 part 2 (2026-12-12, Issue #675)**, https://github.com/taspinar/physics-by-construction/issues/675#issuecomment-7639478378: desktop and tablet accepted; five mobile points bundled in #720 "for version 1.0"; the length and wording of the introductions belong to F160.

## 3. Phase 1 — Project Grill: the requirement changes

Grill asks only about these, keeps every other line, records the decision under `## Major product decisions` with the name of this request, and leaves `Status: Draft` and `Approved at: Not approved`. No line of a new section or table begins with `Status: `; the open questions stay under the one heading `## Unresolved questions`; each of the thirteen required sections stays once and not empty. The decision log is kept as it is: its decisions are cited by number throughout the repository.

- **R1. Rules in force.** A short section listing the rules in force, each with a reference to the decision, ADR, or document that sets it (for numbers: `docs/process.md`).
- **R2. Open questions as a table** (Question / Answered by / Date) under `## Unresolved questions`. Q13 answered by F122; Q19 and Q21 by `docs/products.md` (its opening paragraph, the decision record of the slice); Q20 with F136; Q10, Q17, Q18, Q23 decided and Q14, Q24 parked (the existing notes). The Q17 row also records F140's go of 2026-11-22 for the live adapter (`docs/products.md`), which supersedes "the physical pilot of F140 starts only after the owner confirms the device is available". Q7 (release citation and DOI) stays open and is named as a criterion of 1.0 (R7 (b)).
- **R3. Superseded statements (P5).** Under "Runtime and deployment constraints" ("holds at 110 lessons ... the 45-minute timeout per job are unchanged") and in decision 30 ("holds at 110 lessons"): a superseding sentence each, naming the limit of 127 lessons with the `build` timeout of 150 minutes (Q23, 2026-11-15) and the `code` timeout of 60 minutes (2026-12-07, Issue #695).
- **R4. `complete` (G9).** The definition under decision 39 gains `not_applicable`: every criterion `met` or `not_applicable`.
- **R5. Merges (B2).** The Level 3 merge statement under decision 39 ("an agent merges a Level 3 change only after the owner's explicit word ...") becomes: only the owner initiates and authorises a merge, possibly through `scripts/merge-feature.sh`.
- **R6. The order of the method paths (2026-12-09, Issue #708).** In decision 42 ("Path 1 to 2 to 3 to 4 is recommended, never required") and in the list of the four paths under "Primary use cases and journeys": the recommended reading route becomes reasoning, law discovery, autonomous research, benchmarking (Path 1, 2, 4, 3), because benchmarking builds on autonomous research; still recommended, never required; the path names, keys, and B-numbers stay. Nothing else of decision 42 changes; the sentence on ACT's growing learner independence from Path 1 to Path 4 is left as it is, since the owner limited the change to the order, the navigation, and the introductions.
- **R7. The finishing scope up to PBC 1.0**, one new decision:
  - **(a) F160 extended**, under section 2 (decisions 1, 2, 4 and 8, the clarifications, the rubric and its calibration, the routing). It amends: decision 43, "Not in this change: ... a rewrite of the published lessons"; decision 44, "Lessons outside the pilots are not rewritten as a consequence" and the T3 line "No mass migration of lessons"; and B4's "no separate large migration". Every lesson is assessed and corrected where an accepted finding justifies it; restructuring as in decision 2; new conceptual diagrams and new visualisations of existing results as in the calibration; the executed-output diff recorded in every revision pull request, no new gate; scientific changes stay under the existing risk procedures (Level 3 for a changed claim, ADR 020).
  - **(b) PBC 1.0** is declared when: (1) F112 has run and declares the curriculum complete; (2) F160 is closed: every lesson assessed didactically and editorially, every accepted finding corrected, every lesson with a fitting introduction; (3) F127 part 2 has the owner's visual acceptance; (4) the documentation shows one current state; (5) CI on `main` is green without a rerun; (6) the measured datasets are published with a DOI; (7) the accessibility audit is completed; (8) a tag, a release note and a DOI policy exist (Q7); and all four scientific products are usable. The loudspeaker measurement is a bonus and blocks nothing; a negative or inconclusive scientific outcome blocks nothing when it is reported correctly. Outside the required scope of 1.0: F177, F178, F128, F97, F110, F113, F121, F179. No new large feature until 1.0.
  - **(c) F129 retired.** Decision 38's bounded pilot of "one existing mechanics concept with Diagram Design against a simpler verified SVG" is not carried out as a pilot. Reason: the question it was to answer, whether the guidance reaches the material, was decided and applied (the Diagram Design guidance is required wherever a conceptual diagram is produced, ADR 019 and ADR 023, the README of .agents/skills; eleven merged features selected it, each reviewed against the rendered result), the scientific-figure pilot went to F170 (closed complete), and the extended F160 assesses every existing diagram under that guidance, recording a before-and-after comparison for a diagram it improves. The rest of decision 38 stands.

## 4. Phase 2 — the planner: roadmap, architecture, ADRs

State in each changed entry that it comes from this request.

- **P1. `docs/roadmap.md` as the current state only.**
  - A preamble: the document states the current state; the history is in `docs/roadmap-history/` (its README), copied unchanged, never corrected.
  - A status section: per phase, one heading per delivered or dropped feature (Q3 (a)), for example `#### F62 — Eight courses and the reference curriculum (Issue #148, delivered; block in docs/roadmap-history/phase-04.md)`, with no block under it. Every feature ID of the base keeps exactly one heading (`tests/unit/test_roadmap_history.py` and the cycle's ID check read them).
  - **Full blocks only for features whose Issue is open or not yet created and that are still wanted** (Q6). On 7db3cea: F112 (#151), F113 (#150, paused), F160 (no Issue), F179 (#385, parked), and, without an Issue, F97, F110, F121, F128, F177, F178. The other features Q6 named on 2026-12-06 are delivered since: F127 (#675, complete 2026-12-12), F148 (#642), F151 (#667), F163 (#674). The dropped and retired blocks (F15, F45, F49, F55, F101, F109, F111, and F129 by R7 (c)) become heading lines (decision 5 of 2026-12-09).
  - Open work that is not a feature block, by Issue: #676 (D3a, D3b, below, toward about 19,000 maintained lines, decision 5 of 2026-12-09); the datasets #633, #644, #699 (publication on Zenodo by the owner), #647; the bonus #691 (AD3 access ends 2026-12-15); the follow-ups #672, #673, #681 (settled by Annex A when this cycle merges), #682, #715 (to the F160 prose pass), #719, #720 (for 1.0), #721 (section 5); the open Dependabot pull request #700.
  - The slot counts in their generated region: `uv run python -m pbc.authoring.roadmap --write`, then the markers moved to where the region belongs (the region is roadmap text; the next `--write` keeps it there).
  - The two slot mappings unchanged in their headings and label rows (`tests/unit/test_curriculum.py` reads them); their status cells corrected from `site/curriculum.yaml` (every core slot filled on 7db3cea, MD10 and AE7 included; the extension slot D14 of `law-discovery`).
  - The open decisions of the owner (from the requirements' table and the open Issues).
  - The gates in force, each stated once with a link to `docs/process.md`, which holds the numbers: 127 lessons; `build` 150 minutes; `code` 60 minutes; the other check jobs 45 minutes.
  - **PBC 1.0**: the criteria of R7 (b), each with the Issue or feature that meets it and its state, and the list of what is outside 1.0.
  - **The remaining work up to 1.0 in its order** (from `docs/reviews/f160/optimised-pr-plan-2026-12-09.md`, as delivered since): the datasets; this cycle; the F160 correction batches; D3a and D3b; the F160 book read with F112; the release (section 6, choice 2). No dates.
  - The closing sections still in force kept (with the two slot mappings); the rest removed. The nine "State at" sections, the overview, and the delivered feature blocks are removed. Nothing removed is paraphrased.
- **P2. In the blocks that stay:** the dependency on F113 dropped where the lessons were delivered without it (P9); "waits for the device" replaced by F140's go of 2026-11-22 (P4) wherever it remains; the sentences that place Part B lessons in `agents-llm` say "in the strand of its primary subject" (B1; no lesson moves, every URL stays).
- **P3. The block of F160**, rewritten (it has no Issue) under R7 (a):
  - Goal: every one of the 127 lessons assessed (done read-only on 2026-12-09; the records in `docs/reviews/f160/`) and corrected where an accepted finding justifies it; the introductions of the lessons, and the length and wording of the course and path introductions (#720, "Out of scope"), included; a last book read across the courses.
  - Rules: the rubric as calibrated; the triage rule; restructuring and new diagrams or visualisations as decided; the older figure style and the retired labels; #715's wording; a finding that needs a change of scientific content is routed out of F160 (Level 3).
  - Batches: 4 to 10 lessons per pull request by complexity, grouped by course or path (the eleven batches of the optimised plan are a starting point); one pull request per working day an assumption, not a limit; batches prepared in parallel worktrees, one heavy local verification at a time.
  - Each revision pull request records the diff of executed outputs; no new gate; the targeted verification tier, and `--base` where front matter shown elsewhere changes.
  - The owner's didactic and visual acceptance per course or method path (thirteen groups, Lean its own: section 6, choice 3).
  - Skills: `pbc-physics-teaching` for every lesson; `pbc-scientific-visualization` where a figure is assessed, moved or added; `diagram-design` where a conceptual diagram is; the Editorial Voice Guide (`docs/editorial-voice.md`) and the code-presentation rules of `docs/authoring.md`.
  - Dependencies: #706, #707, #708, #709 (merged), F127 part 2 (merged); the first batch merges only after this cycle is approved.
  - Acceptance criteria: every finding of the register dispositioned and traced to its pull request; every correction names its finding; the executed-output diff recorded per pull request; the owner's acceptance of every group; every lesson with a fitting introduction; the verification tier of every pull request passes.
- **P4. F129** as a heading line, "retired by the change cycle `current-state-and-history`", with the reason of R7 (c) in one sentence and its block in `docs/roadmap-history/phase-06.md`.
- **P5. F112** keeps its full block (Issue #151 open) with a dated change paragraph, as F129 had one before: 116 core slots (the generated region); it is criterion 1 of 1.0 and runs after the F160 batches, with the book read. Its goal and acceptance criteria are not rewritten (the planner's contract); the Issue's text is aligned by the owner after the cycle.
- **P6. `docs/architecture.md`:** the header's list of ADR states becomes a reference to `docs/decisions/README.md` (A4); the section "Repository state compared with the requirements" is removed and replaced by one sentence with a link to Annex A of `docs/changes/current-state-and-history.md` (Q7 (a)). Nothing else unless section 6, choice 4, says so.
- **P7. ADRs:** none expected. `tests/unit/test_decision_status.py` requires every ADR, and every `### Addendum ... (Issue #n, date)`, to name the merge commit and pull request that accepted it, which a planning branch cannot know: a new ADR or addendum would fail it. If the planner finds an ADR change necessary, it reports it instead of writing it.

## 5. Not in this cycle (and where it goes)

- **D3a and D3b** (Issue #676, the plan's section "D3"), after this cycle and after the datasets: the audit's corrections, with these additions of 2026-12-09: `docs/products.md` split into the current state and a history folder (D3a; integrated plan of 2026-12-09, track T9); the protection of `docs/roadmap-history/` and `docs/reviews/f160/` in `.agents/policies/guardrails.conf` with the ADR 020 addendum it needs (D3b; the digest tests of D2a protect the content already); the authoring guide and the teaching skill brought in line with R7 (a) in place of B4's earlier wording (D3); the ADR 017 status word of #721 with its test form; the stale docstring of `tests/support/part_b.py`, which names a roadmap section this cycle removes.
- **F160's Issue**, created from its new block with `scripts/create-feature-issue.sh` after this cycle merges; its plan sets the batches from the register.
- **Issue #151's text** (F112), aligned by the owner.
- No lesson, page, test, script, check, or CI file changes in this cycle; no address changes.

## 6. The only undecided matters

These are the only questions Project Grill asks (choices 1, 2, 3 and 6 touch R7, the requirements). The recommendation is first; it is the proposal unless the owner chooses otherwise. Choices 4 and 5 route work outside this cycle and are taken as recommended unless the owner says otherwise; Grill does not ask about them.

1. **The working register of F160:** (a) a tracked file outside the frozen `docs/reviews/f160/`, updated by each batch pull request; (b) outside the repository until F160 closes, then copied once.
2. **The 1.0 release:** (a) one new small feature (the next free ID) for the tag, the release note, the DOI policy (Q7), and the MVP leftovers of `docs/release-readiness.md`, the accessibility audit included; (b) folded into F112.
3. **The Lean lessons' acceptance:** (a) a group of its own, the thirteenth acceptance, as the rubric's thirteen groups; (b) with the benchmarking path, in one batch.
4. **The verification sections of the architecture** (decision 5 of 2026-12-09): (a) reduced in D3a; (b) reduced by the planner in this cycle.
5. **When the authoring guide and the teaching skill follow R7 (a)** (they still say that no published lesson is edited to meet the rubric; `.agents/skills/` is protected, Level 3): (a) a small Level 3 part of D3 that merges before the first F160 batch; (b) the first F160 batch; (c) D3 as planned, after the batches have started.
6. **#720 (the mobile presentation, "for version 1.0"):** (a) part of 1.0 criterion 3; (b) wanted for 1.0 but not a criterion.

## 7. Checks that must keep passing

`planning-drift` (current after `finish-planning.sh`); `docs-references` (`scripts/check-docs.sh`: a backticked path to a `.md`, `.sh`, `.conf`, `.json`, `.yml`, or `.yaml` file and every relative link must exist, in this request and in its annex too); `tests/unit/test_curriculum.py` (the slot-mapping headings and rows); `tests/unit/test_roadmap_history.py` (every feature of the history keeps its heading; the history unchanged); `tests/unit/test_roadmap_slot_counts.py`, which skips on the roadmap before the cycle and must **run and pass** on the cycle's pull request; `tests/unit/test_decision_status.py`; `tests/unit/test_f160_records.py`; `scripts/create-feature-issue.sh` finding the heading of every feature whose block stays, once; the cycle's feature-ID check; the requirements' checks of the cycle; `tests/integration/test_content_proposals.py` (the ADR 006 row).

## 8. Acceptance

The criteria 3 to 7 of D2 in `.agents/plans/676-docs-plan.md`, with "the open decisions" including section 6; and: the requirements record R6 and R7 under the name of this request; the roadmap states PBC 1.0, the extended F160 block, F129 retired with its reason, and the remaining work in order; Annex A is unchanged in this request and the architecture links to it.

## Material

`.agents/plans/676-docs-plan.md`; Issue #676 with its comments; `docs/reviews/f160/` (in particular `pbc-1.0-remaining-scope-2026-12-09.md`, sections 5, 9 and 10; `integrated-plan-2026-12-09.md`; `optimised-pr-plan-2026-12-09.md`; `decision-list-2026-12-09.md`; `rubric.md`); Issues #706 to #709 and #720.

## Annex A — the architecture's section "Repository state compared with the requirements", archived

Copied unchanged from `docs/architecture.md` at commit 7db3cea (lines 3242 to 3554, the end of the file), as decision Q7 (a) of 2026-12-06 and Issue #681 ask. It is the dated record of its day and is not corrected.

## Repository state compared with the requirements

Checked at the change-cycle base commit `2c411ac` (2026-11-13) against the
requirements of `teaching-by-construction` (decision 44 and its
amendments of decisions 32, 38, and 43). No material conflict was found;
the state of the related features and Issues is in `docs/roadmap.md`,
"State at the change cycle `teaching-by-construction`". The gaps are the
work of F164 to F178 and F116:

- `.agents/skills/` holds no teaching skill, and ADR 019's contract
  selects skills for visual deliverables only (F164, ADR 023).
- `pbc.authoring.excerpt` shows a whole object, one line range, or one
  named region, and writes the repository path and "read from the
  repository when this page was built" after every block; its annotated
  branch emits escaped HTML without token colours (F175).
- Many lessons show whole plotting functions; some of those compute
  residuals, smoothing, or calibrations (the audit's sample: MAT6, W7, Q7)
  (F176 for the pilot set; F165 and F167 for M1 and M5).
- A measured figure states its status twice (the painted box and the
  caption) and paints its credit into the PNG; `check_figure()` and its
  tests require both; `pbc.experiment.encode()` writes no metadata
  (F172, F173). Since F172 and its rollout F173 every figure of a dataset
  (except AI6's model-input picture) and every reference figure carries
  the fixed provenance record that the addendum to ADR 016 decision 2
  allows, and its status and credit are off the chart area; a figure
  without a dataset paints no status (M12's two stopped painting one) and
  every other one keeps its bytes.
- `FIGURE_SETTINGS` sets size and resolution only; lesson figures choose
  their own type sizes, grids, and line weights (F170, F171).
- The lesson header shows every connection, prerequisite, and related
  lesson at once; the reproduction section shows its full steps in the
  reading flow (F174).
- The teaching sequence of M1, M3, and M5 is that of F115's prose-only
  pass; F116 has no Issue (F165 to F167, then F168 and F116).

The gaps recorded at the change-cycle base commit `fc6da35` (2026-11-04),
kept for the history of `textbook-layer`, follow.

Checked at the change-cycle base commit `fc6da35` (2026-11-04) against the
requirements of `textbook-layer` (decision 43 and the amendment notes on
decisions 40 and 41). No material conflict was found; the state of the
related features and Issues is in `docs/roadmap.md`, "State at the change
cycle `textbook-layer`". The gaps are the work of F156 to F163:

- No page introduces a course or a method path; the atlas panels and the
  lesson headers link to none (F156, then the batches).
- The atlas opens with its cards; About has no mission or philosophy
  section, and the Part A and Part B text has no shared source (F157).
- Home shows the two-constellation hero image, three sentences, and three
  example lessons with one capstone chosen by `pbc.authoring.home`; no
  hero-size file of the four Part A illustrations exists, and the
  exoplanet transit's register entry names no script (F158).
- The editorial guide has no section on pages that are not lessons
  (F156), and the review rubric lacks the two additions (F116).
- The change request's material (the audit and the proposal of
  2026-11-03) is not in the repository; the planning does not depend on
  it.

The gaps recorded at the change-cycle base commit `cd69524` (2026-11-01),
kept for the history of `part-b-scientific-products-and-research`, follow.

Checked at the change-cycle base commit `cd69524` (2026-11-01) against the
requirements of `part-b-scientific-products-and-research` (decision 42 and
the amendments of decisions 23, 25, 26, 28, and 31). No material conflict
was found; the inventory of every old Part B slot and every published Part
B lesson, the state of the related features and Issues, and the
coordination with the open pull request #351 (F133) are in
`docs/roadmap.md`, "State at the change cycle
`part-b-scientific-products-and-research`". The gaps are the work of F136
to F155:

- The curriculum file still declares the 33 old Part B slots under the old
  path titles, with no extension slot and no product capstone kind; the
  curriculum test pins 33 and 115 (F136).
- The evidence contract exists since F137 (`src/pbc/evidence/`, piloted
  on the EV3 task with the decision go, recorded in
  `docs/discovery-protocol.md`, "The evidence contract"). The instrument
  contract, the simulator vertical slice of the Autonomous Physics Lab, its
  `products/physics-lab/` material, and its starter with the starter checks
  exist since F138 (`src/pbc/instruments/`, `src/pbc/products/`, go,
  questions 19 and 21 settled in `docs/products.md`); the starter's pin is
  `pending` until its first pin bump after the merge. The other protocols,
  the capstone page, the live adapter, and the other products remain (F140,
  F145, and the product features). The first pin bump was made by Issue
  #610 (2026-11-23): the starter's at-pin check runs.
- Of the 30 taught slots, 17 are filled by published lessons, 14 of them
  only after an extension that delivers the slot's new outcome; 13 taught
  slots and the four capstones have no lesson (the Phase 9 features).
- No lesson or document mentions instrument control or hardware, as the
  previous non-goal required; the bounded exception is new (F138, F140).

The gaps recorded at the change-cycle base commit `c94c045` (2026-10-30),
kept for the history of `site-navigation-and-atlas`, follow.

Checked at the change-cycle base commit `c94c045` (2026-10-30) against the
requirements of `site-navigation-and-atlas` (decisions 40 and 41). One
material conflict was found and corrected in this cycle: the requirements
called the thermal capstone planned and Home's capstone "the published
one", while T11 and EM9 are both published at the base commit (finding M1
of the planning review, round 1, escalated and resolved by the correction
of the requirements). The reconciliation is in `docs/roadmap.md`, "State at
the change cycle `site-navigation-and-atlas`". The gaps are the work of F132
to F135:

- The header carries eight items, with Glossary, Evidence, Set up, and
  Contribute in the bar and Source both in the bar and in the footer
  (F132); the About page still describes one ascending path (F132).
- The Course Atlas page was the map of F125 and F126 (the concept map with three edge types, the Lean and method bands, the controls), followed by the course index, the method paths, and the methods, so that a lesson appeared four to five times; F133 replaces it with the two-layer atlas.
- Home carries the opening of F124 followed by the Part A, Part B, and
  capstone blocks; "Set up" opens with the installation, not with its
  three routes; no page tells in readable form how the science is checked
  (F134).
- The glossary is a page only, with no definition in "Before you begin";
  no lesson ends with a link to an issue form, and none of the five issue
  templates defines a field `id`, which a pre-filled link needs (F135).
- A raster file is not allowed as interface artwork (requirements decision
  37 before this change); the twelve illustrations and the hero are the
  owner's material outside the repository (F133, F134).

The gaps recorded at the change-cycle base commit `36e9d3b` (2026-10-19)
against the requirements re-approved with `risk-proportionate-workflow`,
kept for the history of that phase. No material
conflict was found; the reconciliation of lessons, features, runs, Issues,
the ruleset, and ADRs is in `docs/roadmap.md`, "State at the change cycle
`risk-proportionate-workflow`". The gaps are the work of F130 and F131
and of the owner's actions:

- The completion record has no gate per criterion and no `pending`
  status (`scripts/lib/completion.sh`: `met`, `not_met`,
  `not_applicable`); a criterion whose evidence can only exist after the
  publication, the merge, or the owner's approval needs `--partial` or
  `--no-review`, which the pull requests #205, #220, and #224 record
  (F130).
- No script reads a risk level: `.agents/policies/autonomy.md` names
  three levels in prose, the guardrails gate classifies paths as
  protected or sensitive, and the reviewer classifies the architecture
  impact; no escalation trigger is detected on a diff (F130).
- The owner's approval is the present practice: the owner's word in the
  conversation and the owner's own merge; the ruleset `protect main`
  requires a pull request with zero approving reviews and no code-owner
  review, `CODEOWNERS` names only the owner's login, and no second
  identity exists (the owner's actions of ADR 020 decision 3; F130 tests
  the merge-gate verification against a forged assertion).
- `finish-feature.sh` requires that the latest review is a review of the
  complete feature; a review of changes only (`--changes`) builds on the
  previous round by tree but no chain is verified, findings have no
  disposition across rounds, and the completion record and the handoff
  note are outside the review fingerprint (F131).
- Every finding is triaged by a session with the owner's approval of the
  triage, whatever its severity and the change's level (F131).
- `./scripts/verify.sh` keeps no time log, and `scripts/fetch-base.sh`
  fetches the base on every run (F130).
- The site publishes thirty-eight lessons in seven strands (mechanics
  16, agents-llm 7, agents-abm 1, lean 5, thermodynamics 3, waves 3,
  electromagnetism 3); the complete runs on `main` at that count took 29
  to 39 minutes of wall clock (2026-10-17 to 2026-10-19), within the
  interim full-run gate of 45 lessons and below the 45-minute trigger;
  ADR 017 decisions 1 to 6 and 9 stay proposed and paused, F120 is
  finished, F121 is not started, F113 stays paused.

The gaps recorded at the change-cycle base commit `b4baed1` (2026-10-17)
against the requirements re-approved with `scientific-atelier-atlas`,
kept for the history of that phase. No material conflict was found; the reconciliation of lessons, features, runs, Issues,
and ADRs is in `docs/roadmap.md`, "State at the change cycle
`scientific-atelier-atlas`". The gaps are the work of the features named:

- The site publishes thirty-two lessons in six strands, as at `0c958c8`;
  F117 (pull request #205, merged 2026-10-17) added no lesson and gave
  every lesson a tested experiment entry point and the "Run this
  experiment" footer. The first run on `main` after that merge
  (39010505705) failed in the `code` job on a stochastic unit test of the
  gas lesson (Issue #206), so it published no base and deployed nothing;
  the previous run (38930410769, at `0aedaac`) is the latest successful
  one. F117's criteria 7 and 8 (a reviewer's clean-machine walkthrough, the
  measured first full run after the switch) follow the merge, and Issue
  #202 is open with the follow-ups #203 and #204.
- The site runs on Quarto's default theme with the F44 tokens and one
  self-hosted font (the math font): no project mark, no shared header
  template beyond Quarto's navbar, no atelier typography, no course,
  module, or capstone opening, no reading-column lesson template, and the
  home page of F25 with its three activities, the "One result, constructed
  and proved" section, and the generated published and planned lists
  (F123, F124, F127).
- The Learning Path page, before F125 and F126, was the course-first page of F64 with no map and no manifest; F133 leaves its address as the two-layer atlas, and `site/learner/path.js` is removed.
- No visual on the site belongs to the interface-artwork class; conceptual
  diagrams exist in the lessons of F32 to F34 under the `conceptual`
  status; the two widgets (the integrator explorer, the waveform
  comparator) animate nothing (ADR 018 applies with F123).
- `.agents/skills/` holds the set F122 delivered after the audit of
  `docs/skill-audits/` and the owner's decision per candidate: Anthropic
  Frontend Design vendored at its pin, project adapters for Impeccable (in
  front of its unmodified reference files, without its launcher, binary,
  hooks, or live mode) and Diagram Design, and the project-owned PBC
  Scientific Visualization skill, each with a provenance record; the
  skills configuration check (`skills-config`) validates them and the
  plans' `Skills:` lines. Discovery, shown per provider and profile: Codex
  lists the directory in every profile, Claude Code in none (its write and
  unattended profiles offer only the user-level skills of the machine), so
  `AGENTS.md` and the role prompts name the files to read by path. No plan
  has selected a skill yet; the pilots are F123 to F129.
- The verification capacity of the day: the owner's interim full-run gate
  (ADR 014 status, 2026-10-15) allows the one `build` job 60 minutes for
  up to 45 lessons; two lesson features have open pull requests (F66,
  #208; F72, #207) that would take the count to 38; F120's evidence is
  on Issue #196 and ADR 017 decisions 1 to 6 and 9 stay proposed; F113
  stays paused.

The gaps recorded at the change-cycle base commit `0c958c8` (2026-10-15)
against the requirements re-approved with
`pbc-planning-change-four-workstreams`, kept for the history of that
phase. No material conflict was found; the reconciliation of lessons,
features, measured runs, and ADRs is in `docs/roadmap.md`, "State at the
change cycle `pbc-planning-change-four-workstreams`". The gaps were the
work of the features named:

- Thirty-two lessons are published in six strands (mechanics 16,
  agents-llm 4, agents-abm 1, lean 5, thermodynamics 3, waves 3); the gas
  lesson carries `course: thermodynamics` and `slot: T0` since F70;
  twenty-eight lessons fill a slot and 87 of 115 slots are open.
- No document states the project's editorial voice; the lessons meet the
  format-2 standard and read like specifications (F114, F115, F116).
- Every learner instruction ends in rendering the site: the setup page's
  required setup is CI's, with elan, jq, and a browser; every footer ends
  in `quarto render`; the README's one command is `./scripts/verify.sh`;
  the guides say "preview the site"; the home page's "Source and licence"
  sends every visitor to "rebuild everything on your own machine"; the
  F59 instructor pack sets educators up "as the lesson's 'Reproduce this'
  section describes"; no lesson has an experiment entry point outside its
  page (F117, ADR 016).
- F61 is delivered and measured (13 min 50 s to 14 min 43 s for a
  one-lesson pull request at twenty-two lessons); the budget it is judged
  against is 20 minutes since ADR 015, and the record of three
  consecutive runs is owed.
- F113 is paused with pull request #175 closed and its branch preserved;
  a full run is the one `build` job, at 21 to 31 minutes with thirty-two
  lessons; the roadmap's full-run gate is reached, and the interim gate
  is the owner's decision on F118's record (unresolved question 10).
- F119 applied what F118 justified (2026-10-15, ADR 017 decisions 7 and
  8): a lesson executes three times in a full run (the third build is
  gone), the `integration` job runs in three parts, `tests/integration` is
  out of the check identity, and the agent workflow verifies in three
  tiers (the targeted run for an ordinary change). The measurements after
  the change (three consecutive one-lesson pull requests, one full run)
  are owed.
- Nothing of incremental `main` exists: no environment identity, no
  per-result origin, no provenance record of the site, no manual dispatch
  of a full run (F120 for the evidence, F121 if ADR 017 is accepted).

The gaps recorded at the change-cycle base commit `0580b3a` (2026-10-12)
against the requirements re-approved with `final-curriculum`, kept for the
history of that phase. No material conflict was
found; the reconciliation of lessons, features, and ADRs is in
`docs/roadmap.md`, "State at the change cycle `final-curriculum`". The
following gaps are the work of the roadmap features named:

- Twenty-two lessons are published, all with `course: mechanics`, in the
  four original strands; eighteen fill a slot of the reference curriculum
  (seventeen take their `slot` in F62, the gas lesson T0 in F70 with its
  course) and four are Lean lessons beyond its baseline. The course vocabulary has
  one course, there is no curriculum file, no `slot` field, no method-path
  view, and the home page's planned list is a hand-kept tuple in
  `pbc.authoring.home` that still names F60 (delivered) and F15 (dropped)
  (F62).
- The learning path page is one page of long cards per course and per
  method with the whole graph shown; there are no course panels, no
  disclosures, no thumbnails, and no planned slots (F63, F64).
- Verification executes every lesson three times on every pull request; a
  run takes 18 to 25 minutes with twenty-two lessons, against a budget of
  12 minutes, and there is no base, no digest, and `freeze: false` (F61).
  The three executions of every lesson are in one `build` job that would
  need about 80 minutes at 110 lessons against its 45-minute timeout
  (F113).
- `src/pbc` has packages for mechanics, agent-based modelling, the agent
  harness, data, verification, and authoring; there is no package for any
  other course, no finite-element or finite-volume code, and no discovery
  environment (the course features, F65, F73, F76).
- Three datasets have a go decision (GW150914 strain, used by F60; the
  Aalborg wave flume and the NPL S-parameters, unused because their
  courses do not exist); twenty-two cards are `survey-only`; no card exists
  for a pendulum, heat-transfer, Brownian-motion, RLC, spectroscopy,
  rotation-curve, X-ray-diffraction, stress-strain, turbulence, or
  Kamchatka DART candidate (the lab features and F88, each through the F50
  gate).

The gaps recorded at the previous base commit `2f011ea`, kept for the
history of the next phase:

- The home page names the three activities "Construct, Investigate, Verify"
  and shows published versus planned content honestly (F25, delivered).
  Published counts and names come from the lesson metadata
  (`pbc.authoring.home`); the planned items are a short list in that module
  that names roadmap IDs.
- The About page, the README, and the footer carry no creator or JIDAI
  attribution, and there is no `CITATION.cff`; the Issue forms have no
  scientific-correction or dataset-suggestion form (F57).
- The learning path is one linear sequence of four strands with no course or
  method facet, no outcomes, and no cards (F37, F27).
- Lessons follow format 1: eleven lessons with no typed claims, no figure
  status, no limits section except in the Lean lesson, no self-check
  distinct from the exercises, no curated external references anywhere, one
  "Further reading" paragraph without URLs (M5), console-printed tables in
  every lesson, descriptive rather than interpretive captions, and
  hand-typed approximate numbers in prose in several lessons (F28, F29, F30,
  F31, F35, F36).
- Cards exist for the 25 surveyed datasets and three samples are committed (F50); the shared analysis and plotting core is in `pbc.data` (F51); no lesson uses data yet, the sample page `rendering-check` shows the data card and a measured figure.
- A CI run takes 18 to 25 minutes with twenty-two lessons, in parallel jobs
  (F58, ADR 012), against a budget of 12 minutes. The remainder is for the
  feature that makes verification proportional to what a pull request
  changes.
- The first release has no tag yet; `docs/release-readiness.md` lists the
  human steps that remain (tag, release note, follow-up Issues for the
  accessibility observations and the style differences). They are not
  roadmap features.
