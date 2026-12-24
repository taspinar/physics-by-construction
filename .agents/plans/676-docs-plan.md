# Plan: the documentation work D1 to D3 (Issue #676)

Source: Issue #676 (the goal, the three features D1 to D3, the owner's
decisions B1 to B4 of 2026-12-05) and its first comment, the supervisor's
read-only documentation audit of 2026-11-23 at 84d1477. Written by the plan
session of 2026-12-05 on `feature/676-docs-plan` at 86ac4b6 (`main`), which
changed only this file (and the Git-ignored handoff note, completion record,
and summary), called no provider, and ran no heavy verification.

**State of the plan (2026-12-11).** The plan was merged with pull request
680 (fa8aa57). The owner answered every question on 2026-12-06 (see
"Decisions of the owner"); the questions are no longer open, and the
sections below follow the answers. **D1 is carried out** on
`feature/676-module-map`, in one pull request with this update of the plan
(see "D1 as delivered"). **D2a is carried out** on
`feature/676-d2a-history-and-records`, started by the owner on 2026-12-11
together with the records of the F160 assessment (see "D2a as
delivered"). **D2b and D3 (D3a, D3b) are not started.** (Since: D2b
merged with pull request 724; **D3, part 1** is carried out on
`feature/676-d3-teaching-rules-scope`, started by the owner on
2026-12-13; see "D3, part 1" under D3. **D3a** is carried out on
`feature/676-d3a-docs`, started by the owner on 2026-12-14; see "D3a as
delivered" under D3. **D3b** is carried out on
`feature/676-d3b-protected-docs`, started by the owner on 2026-12-23; see
"D3b as delivered" under D3.)

A path in backticks exists on this branch. A path written without backticks
and marked *(new, Dn)* is one that feature Dn creates.

Skills: none (no visual deliverable: D1 to D3 change Markdown documents, one
generator, and tests; no page, layout, diagram, figure, or animation).
Skills: none (pbc-physics-teaching not applicable: no lesson's sequence,
explanations, exercises, or displayed code is written or revised; D3 brings
the authoring guide and the teaching skill's text in line with decision B4,
which is a change of the rules' scope, not of a lesson's teaching).

## Checked before writing

On 2026-12-05, this branch at 86ac4b6 (`main`):

- **The documents.** `docs/roadmap.md` has 13,818 lines: nine sections "State
  at the change cycle ..." (lines 33 to 1385, one per change cycle from
  `physics-next-phase` to `teaching-by-construction`), the overview (1386),
  eleven phase sections (1768 to 12917) with 177 feature headings
  (`### F<n> — ...`), the candidate mapping (12918), the two slot mappings
  (12983, 13148), and six closing sections (13247 to the end).
  `docs/architecture.md` has 3,598 lines; its repository layout is lines 192
  to 386. `docs/project-map.md` has 201 lines. `docs/PROJECT_REQUIREMENTS.md`
  has 2,754 lines.
- **Merge pressure on the map.** 22 of the last 40 first-parent commits on
  `main` changed `docs/project-map.md` (the audit counted 12 of 12 at
  84d1477; the recent F148 follow-ups changed it less). Pull request #670
  (F151 part 1), open when this tree was read and merged into `main` later
  on 2026-12-05 (c9298d2), changes `docs/project-map.md` line 20 and
  `docs/architecture.md` line 1508; all line numbers in this plan were
  checked at 86ac4b6, before that merge.
- **What gates a change to the planning documents.** Three mechanisms that
  the audit's proposal did not take into account decide how D2 and parts of
  D3 can be delivered:
  1. *The check `planning-drift`* (`scripts/verify.conf` line 65,
     `./scripts/check-guardrails.sh --planning`, CI group `code`) fails a
     branch that changes `docs/PROJECT_DESCRIPTION.md`, `docs/changes/`,
     `docs/PROJECT_REQUIREMENTS.md`, or `docs/roadmap.md` (the
     `PLANNING_PRODUCT_SCOPE` of `scripts/lib/planning.sh`) unless the
     planning approval is current for the change.
  2. *`finish-planning.sh --amend`* makes the approval current only for
     changes to `docs/architecture.md`, edits of ADRs, and **added** dated
     notes in the requirements or the roadmap: a new paragraph that begins
     `*Note of the owner's decision of YYYY-MM-DD (<URL of a comment>).*`,
     with the URL of an Issue or pull-request **comment**
     (`PLANNING_NOTE_PATTERN`, `planning_note_errors`). Existing text may not
     be changed or removed by an amendment. Everything else needs a change
     cycle, `./scripts/start-planning.sh <name> --change <file>`.
  3. *A change cycle* lets the project planner write only
     `docs/architecture.md`, `docs/roadmap.md`, and ADRs directly under
     `docs/decisions/` (`scope_planner_allowed` in `scripts/lib/scope.sh`):
     no new directory such as a history directory, no test, no script.
     **The planner may not change the requirements.** `planner_allowed`
     (`scripts/start-planning.sh` lines 259 to 268) admits the requirements
     path only so that the check after the planner can compare it with the
     approved signature, and the cycle fails when the planner changed it
     (line 584). Only Project Grill changes the requirements, and only when
     the cycle is started with `--grill` (lines 22 to 26 and 511 to 515:
     "Without --grill the requirements stay as they are"). Project Grill is
     an interactive session with the owner; it must leave the requirements
     at `Status: Draft` and `Approved at: Not approved` (line 436), the
     script shows the diff, and the owner approves it before the planner
     phase starts (lines 541 to 569). And it fails
     when a feature ID heading of the roadmap disappears
     (`roadmap_feature_ids`, `scripts/start-planning.sh` lines 637 to 662):
     "Feature IDs are stable; mark a feature as dropped instead of
     removing it". Moving the 177 feature blocks out of the roadmap as the
     audit proposed therefore fails the cycle unless a heading per ID stays.
  4. *The requirements* must keep exactly one line beginning `Status: ` and
     one `Approved at: `, and each of the thirteen required sections
     exactly once and not empty (`scripts/start-planning.sh` lines 356 to
     447): a table of open questions or a section of rules in force must
     not start a line with `Status: `, and the table of open questions stays
     under the one heading `## Unresolved questions`.
- **What reads these documents** (each must keep passing, or change in the
  same feature):

  | Reader | What it reads | Affected by |
  |---|---|---|
  | `scripts/verify.conf` `docs-scripts` | every `scripts/*.sh` and `scripts/lib/*.sh` named in `docs/project-map.md` | D1 |
  | `scripts/verify.conf` `docs-references` (`scripts/check-docs.sh`) | relative links and backticked paths of tracked Markdown | D1, D2, D3 |
  | `scripts/verify.conf` `template-structure` | `docs/architecture.md` exists | none |
  | `tests/integration/test_learner_instructions.py` lines 95 to 116 | `docs/project-map.md` whole; `docs/authoring.md` sections "Create a lesson", "The experiment of a lesson", "The last section" (no rebuild or preview instructions) | D1, D3 |
  | `tests/integration/test_content_proposals.py` line 104 | "ADR 006" in `docs/architecture.md`; the ADR 006 file name in `docs/decisions/README.md` | D1, D2 |
  | `tests/unit/test_curriculum.py` lines 118 to 149 | the roadmap headings `## Slot mapping (change cycle \`final-curriculum\`)`, `### Enhancements of existing slots`, `### Part B, 33 slots`, `### The Lean slot and the lessons beyond the baseline`, `## Slot mapping (change cycle \`part-b-scientific-products-and-research\`)`, `### Retired Part B labels`, and the label rows between them | D2 |
  | `scripts/create-feature-issue.sh` lines 76 to 146 | the one roadmap heading that starts with a feature ID, and its block up to the next heading of the same level | D2 |
  | `scripts/start-planning.sh` lines 637 to 662 | the set of `F<n>` heading IDs before and after a cycle | D2 |
  | `scripts/check-guardrails.sh --planning`, `scripts/finish-planning.sh` | the planning scope and the approval (`docs/PLANNING_APPROVAL.md`) | D2, D3 |
  | Section titles quoted in code and test docstrings (`src/pbc/experiment.py`, `src/pbc/figure_language.py`, `src/pbc/authoring/*.py`, `tests/e2e/*.py`, `tests/support/part_b.py` line 8, which quotes the roadmap section "State at the change cycle \`part-b-scientific-products-and-research\`") | headings of `docs/authoring.md`, `docs/architecture.md`, `docs/roadmap.md` | D1 (A17 makes them checked), D2, D3 |

## Revalidation of the audit

Every finding this plan relies on was checked again on 2026-12-05 at 86ac4b6.
Line numbers are current. "Holds" means the finding is still true as the
audit stated it. **Dropped** findings are not worked on.

**Governance (G)**

| Id | Now | Evidence at 86ac4b6 | Feature |
|---|---|---|---|
| G1 | Holds | `.github/workflows/ci.yml` line 116 `timeout-minutes: 150` for `build` (45 for the other check jobs), which `tests/integration/test_ci_workflow.py` line 294 asserts. Against it: `docs/process.md` line 91 "120 min" (line 110 says 150); the status paragraphs of ADR 003 (lines 13 to 14), 012 (9 to 10), 014 (9), and 015 (9 to 10) say 120; ADR 015 lines 30 to 31 say 60. | D3 |
| G2 | Partly | `docs/process.md` lines 355 to 383, "Where the ADRs and the scripts disagree": item 1 (60 against 120 minutes) is outdated, item 7 is settled in ADR 012's status; the other items are real. | D3 |
| G3 | Holds | `docs/process.md` lines 77 to 78 (95 lessons, 80 minutes) and 123 (100 minutes) beside line 110 (150, 127); ADR 014 lines 157 to 159 and 179 to 184; ADR 020 decision 6 lines 432 to 434 (42/44 lessons, 45 minutes); ADR 017 lines 144 and 154. | D3 (documents), D2b (roadmap) |
| G4/P7 | Holds | ADR 011, 013, 016, 018, 021, 022, and 023 still say "Proposed ... accepted when ..."; eight ADRs (003, 005, 012, 014, 015, 017, 019, 020) begin "Current rules: see `docs/process.md`"; `docs/decisions/README.md` has the columns ADR and Decision only. | D2a |
| G5 | Holds | `README.md` lines 20 to 21: "twenty-five lessons in five strands"; there are 125 lesson directories in 11 strands. | D3 |
| G6 | Holds | `docs/operations.md` line 30: "its 12 minute budget ... then split the job", against ADR 020 decision 6 (lines 428 to 446). | D3 |
| G7/B2 | Holds | `docs/process.md` line 185 "since no agent merges"; `scripts/merge-feature.sh` line 250 runs `gh pr merge`; also `docs/PROJECT_REQUIREMENTS.md` line 1963, ADR 020 lines 364 and 590, `docs/repository-setup.md` line 184, and the comment of `.agents/policies/guardrails.conf` line 8. | D2b (requirements), D3 |
| G8 | Holds | The mechanical triage rule in `docs/process.md` lines 233 to 236 and 371 to 373, `.agents/prompts/triage-reviewer.md` lines 20 to 24, `scripts/triage-review.sh` lines 20 to 24 and 200 to 205, and `docs/workflow.md` lines 201 to 202. | D3 |
| G9 | Holds | "`complete` means every criterion met" without `not_applicable` in `AGENTS.md` line 31, `.agents/policies/autonomy.md` lines 37 to 38, `docs/architecture.md` line 2706, the requirements lines 1911 to 1912, the roadmap (9098, 9244, 13642), and the README row of ADR 020; only `docs/process.md` line 211 and `docs/development.md` line 1149 are right. | D2b (requirements; the roadmap lines go to the history), D3 |
| G10 | Holds | `docs/repository-setup.md` line 193 "one CI job"; lines 121 to 124 and 411 the `@YOUR_GITHUB_USERNAME` placeholder, while `.github/CODEOWNERS` names the owner; `/infra/` is in CODEOWNERS but `infra/` holds no file. | D3 |
| G11 | **Dropped** | `docs/architecture.md` lines 2663 to 2676 now say "sensitive", as `.agents/policies/guardrails.conf` line 72 does. The only stale sentence is in the roadmap's F130 history (line 9154), which D2 moves to the history unchanged. | none |
| G12 | Holds | `scripts/lib/risk.sh` lines 46 to 50 (fixed groups `default code integration-other`, about 13 against 68 minutes) against `docs/development.md` lines 142 to 145 (the groups the paths touch, about 26 against 100). | D3 |
| G13 | Holds (residual) | "30-second budget" in `docs/development.md` line 498, `docs/release-readiness.md` line 236, ADR 020 line 437, and old roadmap blocks; the rest says warning at 30 s, error at 60 s. | D3; roadmap blocks go to the history |
| G14 | Holds | `docs/content-proposals.md` line 88 names `./scripts/start-planning.sh` for a lesson's plan. | D3 |
| G15 | Partly | "still to be added" is gone; the generic "a project can add it to `scripts/verify.conf`" remains in `docs/project-map.md` line 132 and `docs/workflow.md` line 347. | D3 |
| G16 | Partly | The script closes the Issue only on `complete` (`scripts/publish-feature.sh` lines 61 to 74); the text is right except the diagram of `docs/workflow.md` line 269. | D3 |

**Planning (P)**

| Id | Now | Evidence at 86ac4b6 | Feature |
|---|---|---|---|
| P1 | Holds | `docs/roadmap.md` line 1141 "State at the change cycle `teaching-by-construction`", lines 1153 to 1155 "this section is the current state", lines 1228 to 1236 "99 of the 116 core slots ... One hundred and nine lesson directories ... Open Issues: #150, #151, #230, #385, #508, #512". | D2b |
| P2 | Holds | `docs/roadmap.md` lines 13158 to 13200 ("Part B core, 34 slots") give a feature only for slots that are filled since, and line 13197 says "17 published at `cd69524`". 32 of 34 Part B core slots are filled now; MD10 and AE7 are open. | D2b |
| P3/B1 | Holds | ADR 013 lines 98 to 99 (`agents-llm` for the method-path lessons "whose subject is the method", a narrower wording than the audit gave), 230, and 261; `docs/authoring.md` lines 27 and 48; `docs/architecture.md` lines 427, 437, and 1513; roadmap line 10733. Twelve Part B lessons live in subject strands: `mechanics` 09, 10, 12, 21 to 26 (SA2, RR4, MD2, SA1, RR1, RR2, RR3, RR6, RR7) and `electromagnetism` 10 to 12 (SA3, SA4, SA6); the capstones SA9 and RR8 are in `agents-llm`. | D3 (ADR 013, guide, architecture), D2b (roadmap) |
| P4 | Holds | `docs/products.md` lines 13 to 15 record F140's go of 2026-11-22; the roadmap (lines 1070, 1222, 1330, 1699, 10083, 10157, 10459, 13518) and the requirements lines 2689 to 2690 still wait for the device. | D2b |
| P5 | Holds | Requirements lines 1114 to 1120 ("holds at 110 lessons ... the 45-minute timeout per job are unchanged") and line 1526, with no superseding note. | D2b |
| P6 | Holds | Requirements lines 2573 to 2575 list questions 13 to 24 as open. Q13 was answered by F122, Q19 and Q21 by `docs/products.md` lines 6 to 8, Q20 with F136 (roadmap line 13153). | D2b |
| P8 | Holds | The README row of ADR 014 describes decision 11 (shards at 110 lessons), which is paused. | D2a |
| P9 | Holds | Every Phase 4 feature F66 to F111 depends on F113 (roadmap lines 1487 to 1532 and the blocks), while the lessons were delivered. | D2b (the delivered blocks go to the history unchanged) |

**Architecture (A)**

| Id | Now | Evidence at 86ac4b6 | Feature |
|---|---|---|---|
| A1/A2 | Holds | 19 packages under `src/pbc/`. `docs/project-map.md` has rows for 10 of them; `abm`, `astrophysics`, `fem`, `fluids`, `materials`, `quantum`, `thermodynamics`, and `waves` are not named, and `electromagnetism` only through file paths. `figure_language.py`, `figure_audit.py`, `sample.py`, `skills.py`, `discovery/quality.py`, `site/curriculum.yaml`, and `.agents/skills/` are missing. 457 of 475 modules are named by path in neither the map nor the architecture. **Every module has a docstring** (checked with `ast` under the project's Python; the system Python cannot parse the sources), so the generator starts without a docstring backlog. | D1 |
| A4 | Holds | `docs/architecture.md` lines 22 to 51: ADR 017 "proposed, not accepted, and paused" and ADR 020 "proposed", while ADR 017's status records decisions 7 and 8 accepted on 2026-10-15 and ADR 020's status "In force from this record". | D2b |
| A5 | Partly | Line 1492 says 116, as the test does; 115 remains only in the dated snapshots at lines 3359 and 3504. | D2b (the snapshot leaves the architecture) |
| A6 | Holds | Line 425: "`mechanics`, `thermodynamics`, and `waves` are the ones with lessons today"; all 11 strands have lessons. | D1 (the layout) |
| A7 | Holds | Line 766 describes F117 as future; lines 2040 to 2052 and 3313 describe F170's figure language as a plan, delivered in e4b5b8c. | D3 |
| A8 | Holds | Lines 735, 2369, 3008, 3151, and 3520: "21 to 31 minutes with thirty-two lessons" in the present tense. | D3 (735, 2369), D2b (the snapshot) |
| A9 | Partly | `pbc.figure_language` and `pbc.figure_audit` are absent from the architecture and the map, but `docs/authoring.md` line 1095 ("**Figure language.**", a paragraph that the module docstrings cite as a section) covers them. | D1 (generated lines), D3 (the section title) |
| A10 | Holds | The AD3 driver: `docs/architecture.md` line 184 "optional dependency group"; `docs/products.md` lines 62 to 63 "the learner's own installation", line 421 "`ctypes` or `dwfpy` in the optional group"; `src/pbc/instruments/analog_discovery.py` line 13 "`ctypes` ... never in the lock"; `pyproject.toml` lines 30 to 35 promise a driver in the group `physics-lab`, which holds none. | D3a (the text follows the module); D3b (the comment in `pyproject.toml`, a dependency file and so Level 3, is corrected with no dependency changed: decision Q9 (b), 2026-12-06) |
| A11 | Holds | `docs/products.md` line 56 "EM8's RLC data has no granted dataset gate"; `data/registry/bayreuth-rlc-impedance.yaml` has `go` since 2026-11-08. | D3 |
| A12 | Holds | `docs/products.md` line 507 "the product's *live* mode has no adapter", against lines 59 to 62 and the F140 adapter. | D3 |
| A13 | **Dropped** | Both starters are pinned (`products/physics-lab/starter/pyproject.toml` line 22, `products/research-workspace/starter/pyproject.toml` line 17); fixed by #611. | none |
| A14 | Partly | "is a goal" is gone; line 1469 says "this section is a target"; three products of four exist (`physics_lab`, `discovery_lab`, `research_workspace`), the Testbench was in the then open #670 (merged since, c9298d2). | D3, after #670 (merged) |
| A15 | Holds | The architecture layout (lines 252 to 335) and the map list different packages; neither has `figure_language`, `figure_audit`, or `sample`. | D1 |
| A17 | Holds | `scripts/check-docs.sh` lines 13 to 14 and 244 check `.md`, `.sh`, `.conf`, `.json`, `.yml`, `.yaml` only. site/learner/path.js does not exist but is named at `docs/architecture.md` lines 546 and 549 and as the constant `PATH_SCRIPT` at `src/pbc/authoring/path.py` line 42. | D1 (the check, and the two sentences); the constant is code: D1 removes it if nothing reads it, else it is reported |

**Authoring (W)**

| Id | Now | Evidence at 86ac4b6 | Feature |
|---|---|---|---|
| W1 | Holds | `docs/lesson-template.qmd` line 103 "`scope` and `evidence` are optional"; `docs/authoring.md` line 1491 and `src/pbc/authoring/evidence.py` line 407 require `evidence`. | D3 |
| W2 | Holds | `docs/authoring.md` lines 702 to 711: `lines=(8, 12)` of `euler_step` are its docstring; the noted statement is on line 15. | D3 |
| W3 | Holds | The example at lines 928 to 941 computes in the cell, calls `plt.show()`, and has no `fig-status`, against lines 1049 and 1528. | D3 |
| W4 | Holds | Line 1269 gives `data-type="observational"`; `src/pbc/authoring/evidence.py` reads `type` only (lines 250, 405 to 406). | D3 |
| W5 | Holds | Lines 1251 to 1253: a raster "stay[s] rejected (ADR 018 decision 2)"; `tests/support/lesson_checks.py` admits WebP and PNG with a raster entry (ADR 021). | D3 |
| W6 | Holds | Lines 1569 to 1577 allow exceptions in a caption or alt text; `tests/support/lesson_checks.py` lines 2196 to 2203 apply the rule to every word of `fig-alt` and `fig-cap`. The guide follows the check; the check is not changed. | D3 |
| W7 | Holds | The SKILL.md of the skill pbc-physics-teaching, line 72 (capstone "before or beside the method") and line 75 (proof order) against `docs/authoring.md` lines 494 to 495 and 503 to 507; SKILL.md lines 256 to 265 "Leave as it is (AST8)" against the guide's use of AST8 as a model (line 472) and `docs/teaching-calibration.md` lines 259 to 261 and 338. The guide says at lines 398 to 399 that the skill wins where they differ. | D3 |
| W8 | Holds | `docs/teaching-calibration.md` lines 349 to 350 "until then F169 does not start"; F169 was delivered (7058ed7). | D3 |
| W11 | **Dropped** | Fixed by #611: `src/pbc/authoring/excerpt.py` lines 37 to 60 and 653 to 666 no longer take "(same unit as the values)" or "(one or two per cell)" as units. | none |
| W14 | Holds | `src/pbc/mechanics/experiments/lesson_template.py` lines 42 and 46 hard-code `#00429d` and `#93003a` instead of `pbc.figure_language`. | D3 |
| B4 | Partly | The guide does not say "every lesson". The three rules are unscoped imperatives (lines 485, 672 to 675, 2064 to 2066), and the scope is limited elsewhere ("no published lesson is rewritten to match another", line 483; "No published lesson is edited to meet the rubric", lines 1436 to 1438). B4 is worked in as one explicit scope sentence beside the rules. | D3 |

The low findings (G17 to G19, P10 to P15, A16, A18 to A22, W9, W10, W12,
W13, W15) were listed in the audit only by identifier, without enough text to
check. D3 starts with a pass that rechecks them against the tree and records
each as corrected or dropped (criterion 1 of D3). The plan names no work for
them beyond that.

## What the gates mean for D1 to D3

The audit proposed three feature pull requests. Under the gates checked
above, that holds for D1 and D3 but not for D2, and a few items of D3 belong
in D2:

- **D1** changes no document of the planning product scope. It is an ordinary
  feature. It is at Level 3 only because of its ADR 020 addendum (decision
  B3). Without that addendum it would be Level 2 (a generator, a test,
  `docs/architecture.md`).
- **D2** rewrites `docs/roadmap.md` and `docs/PROJECT_REQUIREMENTS.md`.
  Rewriting is more than adding a dated note, so only a **planning change
  cycle** makes the approval current. The cycle's planner cannot create the
  history directory, cannot write the test of the slot counts, and must keep
  one heading per feature ID. D2 is therefore split into a small feature
  **D2a** before the cycle and the cycle **D2b** itself (see "D2").
- **D3** changes the authoring guide, the process documents, the products
  document, the README, the teaching skill, and three ADRs. Each change to
  existing text of the roadmap or the requirements that D3 needs moves into
  D2b's change request, so that D3 touches no planning-product document. It
  may still add dated notes there by `--amend`, but the plan needs none.

So there are **five pull requests**: D1, D2a, D2b (the change cycle's
planning pull request), D3a, and D3b, in that order (D3 split by the
owner's decision Q9 (b)). Each is a part of #676 (decision Q1 (b)).

## D1 — The generated module map

**Resolves:** A1, A2, A15, A16, A17, A22 (see "Revalidation"); the merge
conflicts on `docs/project-map.md`.

**What is built.**

1. A generator, src/pbc/authoring/modules.py *(new, D1)*, with the pattern
   of `src/pbc/data/registry.py` (its module docstring, lines 1 to 22):
   - It reads every module under `src/pbc/` with `ast`, never by import, so
     that an optional dependency (the vendor SDK of
     `pbc.instruments.analog_discovery`) is never loaded.
   - It takes the first sentence of each module docstring: the text up to
     the first full stop followed by whitespace, with line breaks joined.
   - It writes one line per module, sorted by dotted name, as
     `` - `pbc.<package>.<module>`: <first sentence> ``, between the markers
     `<!-- generated: modules -->` and `<!-- end generated: modules -->` of
     one file per top-level package, docs/modules/<package>.md *(new, D1)*.
     The top-level modules (`pbc.experiment`, `pbc.figure_language`,
     `pbc.figure_audit`, `pbc.sample`, `pbc.skills`) go in
     docs/modules/pbc.md *(new, D1)*.
   - Command: `uv run python -m pbc.authoring.modules` shows what differs;
     `--write` writes the regions. The text outside the markers is
     hand-written and kept: one paragraph per package that says what the
     package is for, with links to the documents that specify it.
2. A unit test, tests/unit/test_module_map.py *(new, D1)*. It fails when a
   region differs from what the sources give, when a module has no
   docstring, when the first sentence is empty or longer than 300
   characters, and when a package has no file. It runs in the `unit-tests`
   check (group `code`), so **no line of `scripts/verify.conf` changes**.
   The alternative, a check line of its own beside `dataset-checks`, would
   be sensitive (an added check). The owner chose the test (decision Q2 (a),
   2026-12-06): it needs no change to the gate's configuration and is
   selected whenever a module changes.
3. **No docstring is missing today** (see "Revalidation", A1/A2). The
   test keeps it that way. Some first sentences may be too long or
   generic for a one-line map entry. Rewording them is Level 2 and changes
   no behaviour. D1 rewrites only the ones the test rejects.
4. **`docs/project-map.md` reduced.**
   - Each product row of a code directory becomes one fixed row with a link
     to its docs/modules/<package>.md (`src/pbc/agents/`,
     `src/pbc/discovery/`, `src/pbc/evidence/`, `src/pbc/instruments/`,
     `src/pbc/research/`, `src/pbc/products/`, `src/pbc/data/`, and the
     subject packages that are missing today). The feature tags ("F145
     part 1 adds ...") are dropped.
   - The missing non-code rows are added: `site/curriculum.yaml`,
     `.agents/skills/`, `tests/support/`, and the others the revalidation
     lists.
   - The rows of `scripts/` and `scripts/lib/` stay one per script. The
     check `docs-scripts` requires every script name in this file. Scripts
     are added rarely, and changing that check line would be protected.
5. **The layout in `docs/architecture.md`** ("Repository layout", lines 192
   to 386) is reduced to one line per package with a link to its module
   file. Under decision B3, this is the exact division:
   - **Moves to `docs/modules/`:** the per-module descriptions (what a
     file holds, which lesson uses it, which feature added it).
   - **Stays in `docs/architecture.md`:** every statement of a boundary,
     an interface, or an invariant ("nothing calls it", "imports no
     product", "the only place where X is decided", "never contacts a
     network", the invariants I1 to I34, the component responsibilities,
     and the data flows). Where a layout row holds such a statement, the
     statement stays as one sentence beside the package line, or moves to
     "Invariants and boundaries" when it is a rule.
   - The Part B product detail of the layout moves to `docs/products.md`
     and `docs/discovery-protocol.md`, where those products are specified.
     The research package's detail goes to docs/modules/research.md
     *(new, D1)*. The audit's proposed separate docs/research.md is
     dropped: one place per package is enough.
6. **The ADR 020 addendum of decision B3**, "Addendum to decision 1 (Issue
   #<D1>, <date>): descriptive module documentation is Level 1", in
   `docs/decisions/020-risk-proportionate-verification-and-review.md`. It
   states:
   - `docs/modules/` holds descriptions only and is Level 1 by path, as
     `scripts/lib/risk.sh` (`risk_level1_path`) already derives for
     `docs/*`. No script changes.
   - `docs/modules/` is outside the planning scope. Its generated regions
     are checked by the test of point 2.
   - A statement of a decision, a module boundary, an interface, or an
     invariant is architecture. It belongs in `docs/architecture.md`
     (sensitive, Level 2) or an ADR (Level 3). The text written by hand
     in `docs/modules/` states none, and the reviewer treats one found
     there as a finding; a generated line may restate the first sentence
     of a module docstring that cites one, and the architecture or the ADR
     stays the authoritative statement (review finding MIN2).
   - Its row in `docs/decisions/README.md` is extended.
7. **The path check extended to code and page sources (A17).**
   - `scripts/check-docs.sh` also reads backticked paths and relative links
     in the comments and docstrings of `*.py`, in `*.js`, and in `*.qmd`.
   - For `.py` and `.js`, only text inside comments and docstrings is read,
     never string literals that a program uses.
   - For `.qmd`, the prose outside code cells is read.
   - It is tested in `tests/check-docs-test.sh`. The command line of the
     check `docs-references` in `scripts/verify.conf` stays as it is, so no
     protected line changes. If extending the check needs a new option on
     that line, that is a changed line: protected, and asked of the owner
     in D1's pull request.
   - The dead references it finds are corrected in the same pull request,
     for example site/learner/path.js (see "Revalidation").

**Paths and levels of D1.**

| Path | Level by path |
|---|---|
| src/pbc/authoring/modules.py, module docstrings under `src/pbc/` | 2 |
| tests/unit/test_module_map.py, `tests/check-docs-test.sh` | 2 |
| `scripts/check-docs.sh` | 2 (not on a protected line of `.agents/policies/guardrails.conf`) |
| docs/modules/*.md, `docs/project-map.md`, `docs/products.md`, `docs/discovery-protocol.md` | 1 |
| `docs/architecture.md` | 2, sensitive |
| `docs/decisions/020-risk-proportionate-verification-and-review.md`, `docs/decisions/README.md` | 3, protected |

Level of D1: **3** (the ADR addendum), with the full `./scripts/verify.sh`
at the end, which a session does not run (see "Verification" below).

**Checks and tests that must keep passing:** `docs-scripts`,
`docs-references`, `template-structure`, `unit-tests`,
`tests/integration/test_learner_instructions.py` (it reads the whole
`docs/project-map.md`), `tests/integration/test_content_proposals.py`
("ADR 006" in `docs/architecture.md`), and the workflow self-test
`tests/check-docs-test.sh`. `planning-drift` is unaffected: the architecture
and the ADRs are outside the product scope.

**Acceptance criteria of D1.**

1. `uv run python -m pbc.authoring.modules` reports no difference.
   `docs/modules/` has one file per top-level package under `src/pbc/`,
   with one generated line per module.
2. tests/unit/test_module_map.py fails on a changed docstring without
   `--write`, on a module without a docstring, and on a package without a
   file. Each case is shown by a test.
3. `docs/project-map.md` has one row per directory, a link to the module
   file of each code package, no feature tags, and every script row the
   check `docs-scripts` needs.
4. The layout of `docs/architecture.md` has one line per package. No
   statement of a boundary, interface, or invariant that the layout held
   is lost: the pull request lists each such statement and where it now
   stands.
5. `scripts/check-docs.sh` reads paths in `.py`, `.js`, and `.qmd` as
   described, with tests. The tree has no dead reference that it reports.
6. The ADR 020 addendum of B3 is written with the status `Proposed` and
   is accepted by the owner's merge.
7. The verification tier passes (full, Level 3). It is `pr_ci` pending
   when a session cannot run it.

### D1 as delivered (2026-12-06, `feature/676-module-map`)

What the pull request of D1 holds, and where it departs from the text
above, with the reason:

- **The generator** `src/pbc/authoring/modules.py` and **the test**
  `tests/unit/test_module_map.py`, as points 1 and 2 say. The first
  sentence ends at a full stop that follows a word and is followed by
  whitespace; `et al.`, `e.g.`, and `i.e.` end no sentence (otherwise
  `pbc.data.reference.xu_pendulum` read "Xu et al."). The map writes
  Markdown code spans with one backtick where the docstrings have two.
  484 modules, 20 files (`docs/modules/pbc.md` and one per package), and
  an index `docs/modules/README.md`.
- **Twelve first sentences were longer than 300 characters** and were split,
  with no other change to the docstring (point 3): the package docstrings
  of `astrophysics`, `fluids`, `materials`, and `quantum`, and
  `pbc.data.reference.ad3_rlc_coil_followup`, `pbc.fluids.navier_stokes`,
  `pbc.fluids.tsunami_benchmarks`,
  `pbc.products.discovery_lab.followup_runs`, `.identify`, `.report`,
  `.rule`, and `pbc.products.physics_lab.campaign_interface`. No lesson
  shows one of these docstrings by line range.
- **The digest.** `src/pbc/authoring` is an input of every lesson's digest
  (`src/pbc/authoring/digest.py`), so this pull request, and any later
  change to the generator, selects every lesson. The generator changes
  rarely; a docstring change elsewhere selects only the lessons that import
  its module, as before.
- **`docs/project-map.md`**: one row per package of `src/pbc/` with a link
  to its module file, no feature tags in the rows of the code directories,
  `products/<product>/`, `data/registry/`, and `lean/`; added rows for
  `site/curriculum.yaml`, `data/publish/<dataset>.toml`, `docs/modules/`,
  and `.agents/skills/`. The script rows are unchanged.
- **The layout of `docs/architecture.md`**: one line per package of
  `src/pbc/` (the courses on one line, the shared top-level modules on
  another), each naming its module file, and a paragraph after the block
  that links the module map. The statements of a boundary that the layout
  held stay beside their package line: the hidden truth kept apart from the
  agent (`discovery/`), the evaluator's recomputed scores kept apart from
  candidate diagnostics (`evidence/`), the optional live adapter
  (`instruments/`), and a review finding resolved only by new evidence,
  never by a revision of the prose (`research/`). The per-module
  descriptions it held are the generated lines now. A6 is corrected in the
  table of facets ("every course has lessons").
- **Point 5, the Part B product detail**: nothing is moved into
  `docs/products.md` or `docs/discovery-protocol.md`. The layout row of
  `products/` was already one line, and the detail the map's rows held is
  per-module description, which the generated lines of
  `docs/modules/products.md`, `docs/modules/research.md`, and
  `docs/modules/instruments.md` now carry; the products themselves are
  specified in those two documents already.
- **The path check (point 7).** `scripts/check-docs.sh` reads the
  docstrings and the comments on a line of their own of every tracked
  Python file (a docstring is a triple-quoted string that begins a
  statement; a string passed to a call or assigned is not read), the
  comments of the JavaScript files, and the prose of the page sources
  outside code cells. There a backticked path may also name a `.py`,
  `.js`, or `.qmd` file. A page's link is read as the site reads it (a
  leading `/` from `site/`, an `.html` destination as its page source), and
  a code file of a nested project (a directory with its own
  `pyproject.toml`, such as a product's starter) may name a path from that
  project's root. The command line in `scripts/verify.conf` is unchanged.
  **The Markdown files keep their extensions** (`.md`, `.sh`, `.conf`,
  `.json`, `.yml`, `.yaml`): widening them to `.py`, `.js`, and `.qmd`
  reports about thirty references in `docs/roadmap.md`, ADR 017,
  `docs/products.md`, and historical plans, of which the roadmap and the
  ADR belong to D2b and D3b and the plans are history. The dead
  references the check found are corrected: the docstring of
  `tests/unit/test_starter_ringdown.py`; site/learner/path.js in the two
  sentences of `docs/architecture.md` (lines 546 and 549 at 86ac4b6); and
  the unused constant `PATH_SCRIPT` of `src/pbc/authoring/path.py`, which
  nothing read, is removed. The check takes about twice as long as before
  (22 against 10 seconds on the owner's machine).
- **The ADR 020 addendum** of B3, written `Proposed`, with a line in the
  ADR's status and its row of `docs/decisions/README.md` extended.

## D2 — One current state, history apart

**Resolves:** P1, P2, P4 to P9, G3 and G4 (as they stand in the roadmap and
the requirements), and the roadmap and requirements parts of B1, B2, B4,
G9, and G13.

### D2a — the feature before the cycle

1. **The history, copied verbatim.** docs/roadmap-history/ *(new, D2a)*
   gets:
   - one file per change cycle with that cycle's "State at" section;
   - one file per phase with the phase section as it is at the base commit
     of D2a, every delivered feature block included.

   The files are **copies, not moves**: the roadmap is not changed in D2a.
   They are made by a recorded command (`git show <base>:docs/roadmap.md |
   sed -n '<a>,<b>p'`). The pull request lists each file with its line
   range and base commit, so a reviewer can repeat the command. Each file
   begins with two added lines (a heading and "Copied unchanged from
   `docs/roadmap.md` at <commit>, lines a to b") and is otherwise
   byte-identical.
2. **A test of the history, tests/unit/test_roadmap_history.py**
   *(new, D2a)*. It checks that each history file names its commit and
   range, and that no feature heading ID appears twice in the history. It
   does not recompute the copy from Git (decision Q4 (a), 2026-12-06): CI
   does not depend on the full Git history, and the commands are in D2a's
   pull request.
3. **The test of the slot counts**, prepared so that it passes before and
   after the cycle. It derives from `site/curriculum.yaml` (through
   `pbc.authoring` as `tests/unit/test_curriculum.py` does) the numbers of
   core slots, filled slots, open slots, and lesson directories. It checks
   them against a region of the roadmap marked
   `<!-- generated: slot-counts -->`, which a command
   `uv run python -m pbc.authoring.roadmap --write` *(new, D2a)* writes. The
   test skips only while the roadmap is still the one before the cycle: it
   has no such region **and** still has a section "State at the change
   cycle ...". A roadmap without "State at" sections and without the region
   fails the test, and so does a region whose counts do not match. The
   cycle adds the region (the planner may run the command; the region is
   roadmap text) and removes the "State at" sections, so from D2b's pull
   request on the test checks and cannot skip; no window of several pull
   requests is left in which it checks nothing. The planner may not edit a
   test, so the dead skip branch is removed in D3 (criterion 4 of D3).
   The next feature that fills a slot runs `--write`, so the counts never
   go stale.
4. **The feature IDs that leave the roadmap.** The cycle check
   (`roadmap_feature_ids`) compares the IDs of the roadmap only. Of the two
   ways, the owner chose (a) (decision Q3, 2026-12-06):
   - **(a) Chosen:** the roadmap keeps **one heading line per
     delivered feature** in its status section, for example
     `#### F62 — The curriculum file (Issue #210, delivered; block in
     docs/roadmap-history/phase-4.md)`, with no block under it. That is 177
     short lines. No gate script changes. `create-feature-issue.sh` still
     finds every ID once, and a reader finds each feature in one search.
   - **(b) Not chosen:** a status table, and `roadmap_feature_ids` in
     `scripts/start-planning.sh` extended to the union of `docs/roadmap.md`
     and docs/roadmap-history/*.md. The existing scripts are not changed.
5. **The ADR status lines** (P7/G4), since the planner may also edit ADRs
   but this needs no planning judgement:
   - one fixed status line per ADR and per addendum, from the four words
     `Accepted`, `Accepted, amended by <addenda>`, `Superseded in part by
     <ADR or addendum>`, and `Proposed, not accepted`;
   - an acceptance date per ADR, taken from the merge commit of the pull
     request that the status names (`git log --first-parent`), and listed
     in the pull request with each commit;
   - a status column in `docs/decisions/README.md`;
   - the row of ADR 014 corrected to its accepted decisions (P8);
   - the back-references of ADR 022 (A21).

   The body text of a decision does not change. Level 3.

Level of D2a: **3** (the ADRs).

### D2a as delivered (2026-12-11, `feature/676-d2a-history-and-records`)

The owner started D2a on 2026-12-11 (Issue #676, comment of that day),
with the records of the F160 assessment added to its scope. Base:
953d714 (`main`). What the pull request holds, and where it departs from
the text above, with the reason:

- **The history** (point 1): 23 files in docs/roadmap-history/ and a
  README that lists each file with its line range and repeats the command.
  Besides the nine "State at" sections and the eleven phase sections, the
  preamble (lines 1 to 32), the overview (1386 to 1767), and everything
  after the phases (12924 to 13835) are copied too, so that **every line of
  the roadmap at 953d714 is in exactly one file** and D2b may remove any
  section the current state does not need without a further copy. Each
  file was compared with `git show 953d714:docs/roadmap.md | sed -n
  'a,bp'` and is identical apart from its two added lines.
- **The test of the history** (point 2), `tests/unit/test_roadmap_history.py`:
  the form of the two added lines, the number of copied lines against the
  range, that the files of one commit cover its lines once with no gap or
  overlap, no feature heading twice in the history, every feature of the
  history still a heading of the roadmap (decision Q3 (a)), the README
  listing every file, and the SHA-256 of every file as it was copied. The
  last check is the protection the Issue's comment asks for ("Protect the
  history folders"): a change to the history fails a test instead of
  passing as an ordinary edit. Adding the folder to the protected list of
  `.agents/policies/guardrails.conf` was not done: that list is the Level 3
  paths of ADR 020 decision 1, and a new entry would need an addendum to
  that decision, which is outside D2a; it is the owner's to decide.
- **The slot counts** (point 3): `src/pbc/authoring/roadmap.py`
  (`uv run python -m pbc.authoring.roadmap [--write]`) and
  `tests/unit/test_roadmap_slot_counts.py`, with the skip condition of
  point 3. Four numbers: core slots (116), core slots filled (116 at
  953d714), core slots open (0), lesson directories (127). The roadmap is
  not changed: the test skips on it until D2b adds the region. `--write`
  appends the region when there is none; the planner moves the markers
  where the region belongs, and the next `--write` keeps them there.
- **The ADR status lines** (point 5): every ADR's section "Status" begins
  with `**Status:** ` in the fixed words and an `**Accepted:** ` line with
  the date of the merge commit, the commit, and the pull request (for
  ADR 014 decisions 1 to 10, accepted by pull request #186; for ADR 017
  decisions 7 and 8 only, by pull request #184, with the status
  `Proposed, not accepted`); each of the ten `### Addendum` sections has its
  own line there. A record of which a part is superseded is `Superseded in
  part by ...` and may also name what amends it (003, 005, 008, 012, 014,
  018, 020): one of the four words alone would drop either fact. The dated
  amendment notes inside a decision or a status (ADR 014, 021, 022) are
  named in the status line, not given a line each: they are not addenda
  with a heading. The prose of the status sections is kept as it was
  written; no decision text changed. The README of `docs/decisions/` has
  the column "Status and acceptance", a paragraph on the fixed words, the
  template's status line, the row of ADR 014 corrected to its accepted
  decisions (P8), the "Proposed ..." prefixes of rows 017 and 020 to 023
  removed, and the row of ADR 020 naming its addendum of 2026-12-06 as
  accepted. The back-references of ADR 022 (A21): ADR 004, 007, and 010
  name ADR 022 as extending them, in their status sections and their rows.
  A new test, `tests/unit/test_decision_status.py`, checks the lines and
  the column.
- **The F160 records**: the files of the assessment directory of
  2026-12-09 copied unchanged to `docs/reviews/f160/` (the group files,
  the overview, the rubric, the reader brief, the checks, the site
  investigation, the decision list and the three plans of that day, and
  `register/register-all.csv` with its README as they stood on
  2026-12-11), with a README of the directory. Not copied: the four partial
  registers, the routing check, and the brief of the register.
- **The path check**: `scripts/check-docs.sh` does not read the files of
  docs/roadmap-history/ and `docs/reviews/f160/`, except their READMEs (the
  copies' relative links were written for `docs/`, and the records name
  files of their day); `tests/check-docs-test.sh` covers it. The command
  line in `scripts/verify.conf` is unchanged.
- `docs/project-map.md` has a row for each of the two directories; the
  module map has the line of `pbc.authoring.roadmap`.
- **Verification in the session**: no `--targeted` run and no full run (the
  Issue's rule of 2026-12-11: two other implementer sessions run beside
  this one). Run instead: pytest on the new and the affected tests,
  `ruff`, `scripts/check-docs.sh`, and `tests/check-docs-test.sh`. The
  full verification is `pr_ci`, pending.

### D2b — the change cycle

A change request docs/changes/current-state-and-history.md, drafted by a
drafting session for the owner to assess (decision Q5 (b), 2026-12-06),
started with
`./scripts/start-planning.sh current-state-and-history --change
docs/changes/current-state-and-history.md --grill`, reviewed by
`review-planning.sh`, and approved with `finish-planning.sh`.

`--grill` is required, because point 3 changes the requirements, and
without it the cycle keeps them as approved (see "Checked before writing",
item 3). The cycle then has two phases with different writers:

- **Project Grill (phase 1), with the owner:** point 3 only, the
  requirements. The change request states point 3 as the requirement
  changes it asks for, so that Grill asks only about those. Grill leaves
  the requirements at `Status: Draft` and `Approved at: Not approved`; the
  owner reads the diff the script shows and approves it, and the script
  sets `Status: Approved` with the time.
- **The project planner (phase 2):** points 1, 2, 4, and 5, the roadmap,
  the architecture, and the ADRs. The planner does not touch the approved
  requirements; the cycle fails if it does.

The request asks for:

1. **`docs/roadmap.md` as the current state only:**
   - A preamble saying the document states the current state, and that its
     history is in docs/roadmap-history/.
   - A status section: per phase, one heading per delivered feature
     (decision Q3 (a)), with its Issue, its
     state (delivered, in progress, not started, paused, dropped), and its
     open dependencies.
   - The slot counts in their generated region.
   - The open decisions of the owner.
   - The gates in force: 127 lessons and 150 minutes for the `build` job,
     each stated once, with a link to `docs/process.md`, which holds the
     numbers.
   - **The full blocks of every feature whose Issue is open or not yet
     created.** The Issue says "features not started", but F127 (#675),
     F148 (#642), F151 (#667), F163 (#674), F112 (#151), F113 (#150), and
     F160 cite their roadmap block as their specification, so their blocks
     stay (decision Q6, 2026-12-06).
   - The two slot mappings unchanged, with their headings, because
     `tests/unit/test_curriculum.py` reads them, and P2's status cells
     corrected (32 of 34 Part B core slots filled, MD10 and AE7 open).
   - The closing sections that are still in force; the rest goes to the
     history.
   - The nine "State at" sections, the overview, and the delivered feature
     blocks are **removed** from the roadmap, because D2a already holds
     them verbatim. Removed text is not paraphrased into the current state:
     the current state is written from the repository and the open Issues.
2. **The dependencies on F113 (P9)** are dropped from the blocks that stay,
   where the lessons were delivered without it. F140's "waits for the
   device" (P4) is replaced by the go of 2026-11-22.
3. **`docs/PROJECT_REQUIREMENTS.md` (Project Grill, phase 1):**
   - A short section "Rules in force", with a reference per rule to the
     decision or ADR that sets it. No line begins with `Status: `.
   - The open questions as a table with columns Question / Answered by /
     Date, under the existing heading `## Unresolved questions`. Q13, Q19,
     Q20, and Q21 are marked answered with their sources (P6).
   - The superseded statements of decision 30 and line 1526 (P5) get a
     superseding sentence.
   - The `complete` definition gains `not_applicable` (G9).
   - The Level 3 merge statement (line 1963) is reworded under decision
     B2: **only the owner initiates and authorises a merge, possibly
     through `scripts/merge-feature.sh`.**
   - The decision log is kept as it is: it is the history of the
     requirements, and its decisions are cited by number throughout the
     repository.
4. **The roadmap's parts of B1 and B4 (the planner, phase 2):**
   - The sentences that place Part B lessons in `agents-llm` say "in the
     strand of its primary subject" (B1). No lesson moves, and every URL
     stays.
   - The block of F160 says that the teaching rules are review criteria
     there, with specific attention to the didactic relevance of displayed
     source code, and that there is no separate migration (B4).
5. **`docs/architecture.md`:** its header's list of ADR states becomes a
   reference to `docs/decisions/README.md` (A4). The section "Repository
   state compared with the requirements" (line 3286) is archived as a
   dated snapshot and the architecture keeps a link (decision Q7 (a)). The
   planner writes no file under `docs/changes/`: `scope_planner_allowed`
   (`scripts/lib/scope.sh`) admits only the architecture, the roadmap, and
   the ADRs, and `start-planning.sh` copies the change request into the
   worktree before either phase. So **whoever drafts the change request
   (the drafting session of Q5 (b), assessed by the owner) copies the
   snapshot into it as an annex before `start-planning.sh ... --grill`
   runs**; the planner only removes the section from
   `docs/architecture.md` and leaves the link (Issue #681, finding MIN1 of
   review round 2).

Level of D2b: **3** (roadmap, requirements, ADRs), approved through the
planning approval. Its pull request is the planning pull request of the
cycle, which the owner merges.

**Checks and tests that must keep passing (D2a and D2b):**
`planning-drift` (current after `finish-planning.sh`), `docs-references`,
`tests/unit/test_curriculum.py`, tests/unit/test_roadmap_history.py,
the slot-count test, `scripts/create-feature-issue.sh` for each feature
whose block stays (dry run: the heading is found once), the cycle's feature
ID check, the requirements' checks of the cycle (one `Status: ` and one
`Approved at: ` line, `Status: Draft` after Grill and `Status: Approved`
after the owner's approval, each of the thirteen required sections once and
not empty, and the planner's check that the approved requirements are
unchanged), and
`tests/integration/test_content_proposals.py` (the ADR 006 row of the
README).

**Acceptance criteria of D2.**

1. (D2a) Every "State at" section and every phase section of the roadmap
   at the base commit is in docs/roadmap-history/, byte-identical apart
   from the two added lines, and the pull request shows the commands.
2. (D2a) Every ADR has one status line in the fixed words and an acceptance
   date, or `Proposed, not accepted`; `docs/decisions/README.md` has a
   status column.
3. (D2b) `docs/roadmap.md` states one current state: no section "State at",
   no delivered feature block, the full block of every feature with an open
   or uncreated Issue, the slot counts in their generated region, the
   open decisions, and the gates in force. Every feature ID of the base
   still has its heading (decision Q3 (a)).
4. (D2b) The cycle was started with `--grill`. Project Grill wrote the
   requirements' section of rules in force and the table of open questions
   and corrected P5, P6, G9, and B2 there; it left `Status: Draft` and
   `Approved at: Not approved`, and the owner approved the diff, after which
   the requirements have one `Status: Approved` and one `Approved at: `
   line with the time, and each required section once and not empty. The
   planner phase left the approved requirements unchanged.
5. (D2b) The cycle's review passes and `finish-planning.sh` records the
   approval. `planning-drift` passes on the pull request.
6. (D2b) The slot-count test runs and passes on the cycle's pull request,
   not skipped: the roadmap no longer has a section "State at", so the
   test's skip condition (D2a point 3) no longer holds, and the region the
   cycle added is checked.
7. The verification tier passes (`pr_ci` pending in a session).

## D3 — The corrections

**Resolves:** every finding the revalidation keeps that D1 and D2 do not
resolve, and the non-planning parts of B1, B2, and B4.

1. **Budgets and timeouts in one place (G1, G3, G6, G13).**
   - `docs/process.md` states each budget once: `build` 150 minutes up to
     127 lessons; the other jobs 45 minutes; a lesson's experiment warns
     from 30 s and fails at 60 s. Its own line 91 ("120 min") is corrected.
   - Its section "Where the ADRs and the scripts disagree" (G2) is brought
     up to date.
   - The status paragraphs of ADR 003, 012, 014, 015, 017, and 020 that
     name a number are reduced to one line with a reference to
     `docs/process.md`. The decision texts stay, as history.
   - `docs/operations.md` line 30 is corrected to ADR 020 decision 6.
   - `docs/development.md` line 498 and `docs/release-readiness.md` line
     236 lose "30-second budget".
2. **The workflow documents (G8, G9, G12, G14, G15, G16).**
   - The mechanical triage rule keeps one source, `docs/process.md`; the
     other places refer to it. `scripts/triage-review.sh` and
     `.agents/prompts/triage-reviewer.md` are protected and keep their
     text: they are the implementation and the contract, and
     `docs/process.md` defers to them.
   - "`complete` means every criterion met or not applicable" in
     `docs/architecture.md`. `AGENTS.md` and `.agents/policies/autonomy.md`
     are protected; their correction is asked of the owner in D3's pull
     request (Level 3).
   - `docs/development.md` lines 142 to 147 follow `scripts/lib/risk.sh`.
   - `docs/content-proposals.md` line 88 names the feature plan, not
     `start-planning.sh`.
   - The generic "a project can add it" wording is dropped from
     `docs/project-map.md` (after D1) and `docs/workflow.md` line 347.
   - The diagram of `docs/workflow.md` line 269 shows the conditional
     close.
3. **`README.md` (G5) and `docs/repository-setup.md` (G10).**
   - The README states the site without a lesson count that goes stale: it
     points to the path page and the curriculum.
   - `docs/repository-setup.md` describes this repository's CI jobs and
     `.github/CODEOWNERS` as they are. The generic template text goes; the
     owner's setup steps stay.
   - Merging it into `docs/deployment.md` is not proposed: the two have
     different readers.
4. **The test of the slot counts loses its skip branch**, which cannot be
   taken since D2b removed the "State at" sections; the test has checked
   the region since D2b's pull request.
5. **Authoring (W1 to W6, W9 to W15, as the revalidation keeps them).**
   - `docs/authoring.md`, `docs/lesson-template.qmd`, and the template
     experiment are brought in line with the checks: `evidence` required;
     an excerpt example that points at code, not a docstring; figure
     examples that follow the guide's own rules; `type=` in the components
     table; the image rule of ADR 021; the caption and alt rule as the
     check enforces it.
   - The sections that `tests/integration/test_learner_instructions.py`
     reads keep their titles.
6. **Decision B4.** The authoring guide says the teaching rules (equation
   pairs, the first observation early in a measurement lab, drawing code
   shown as a link) hold for **new and revised lessons**, are review
   criteria in F160 with specific attention to the didactic relevance of
   displayed source code, and need no separate migration.
   - The teaching skill `.agents/skills/pbc-physics-teaching/` (protected,
     ADR 019) is brought in line with the guide (W7, W8): AST8, the
     capstone order, the proof order, and the scope of B4.
   - Its `PROVENANCE.yaml` digest is renewed as `skills-config` requires
     (`uv run python -m pbc.skills --digest`).
   - `docs/teaching-calibration.md` loses "F169 does not start".
   - The F160 block itself was aligned in D2b.
7. **Decision B1.**
   - An addendum to ADR 013 decision 2: "a Part B lesson lives in the
     strand of its primary subject; a product capstone page lives in
     `agents-llm`; every existing address is kept".
   - `docs/authoring.md` lines 27 and 48 and `docs/architecture.md` lines
     427, 437, and 1513 follow the addendum.
8. **Decision B2.**
   - An addendum to ADR 020 decision 3: "only the owner initiates and
     authorises a merge; `scripts/merge-feature.sh` is a tool the owner
     starts, and it merges only on GitHub's decision".
   - `docs/process.md` line 185 ("since no agent merges") and
     `docs/repository-setup.md` line 184 are reworded.
   - The comment of `.agents/policies/guardrails.conf` line 8 ("no script
     or agent merges it") is corrected in D3b to "only the owner initiates
     and authorises its merge, possibly through `scripts/merge-feature.sh`";
     the mechanism is not changed (decision Q8, 2026-12-06). It is part of
     the gate's file, protected, and approved by the owner on the exact
     commit of D3b.
9. **Products (A10 to A14, as the revalidation keeps them):** in
   `docs/products.md` and the Part B section of `docs/architecture.md`.
10. **The small code matters.** The starter pin (A13) and the units parser
    (W11) were fixed by Issue #611 and are dropped. The hard-coded colours
    of the template experiment (W14) still hold. They are replaced by
    `pbc.figure_language` in D3 (Level 2). Because the template lesson's
    figure may change by a colour, this is a changed figure, not a changed
    claim.

**Paths and levels of D3.** The documents are Level 1. `docs/architecture.md`
is Level 2, sensitive. The ADRs 003, 012, 013, 014, 015, 017, and 020,
`.agents/skills/pbc-physics-teaching/`, `AGENTS.md`,
`.agents/policies/autonomy.md`, and `.agents/policies/guardrails.conf` are
Level 3, protected. The template experiment and the slot-count test are
Level 2.

**D3 is split in two pull requests (decision Q9 (b), 2026-12-06)**, so that
the protected changes are reviewed apart:

- **D3a, Level 2:** the Level 1 and 2 documents (points 1 to 3, 5, 9, and
  the unprotected parts of 2 and 6 to 8: `docs/process.md`,
  `docs/operations.md`, `docs/development.md`, `docs/release-readiness.md`,
  `docs/content-proposals.md`, `docs/workflow.md`, `docs/project-map.md`,
  `README.md`, `docs/repository-setup.md`, `docs/authoring.md`,
  `docs/lesson-template.qmd`, `docs/teaching-calibration.md`,
  `docs/products.md`, `docs/architecture.md`), the template experiment
  (point 10), and the slot-count test (point 4). An ordinary review and a
  targeted verification.
- **D3b, Level 3:** the protected part: the addenda of B1 (ADR 013) and B2
  (ADR 020), the ADR status paragraphs of point 1, the teaching skill and
  its digest (point 6), `AGENTS.md` and `.agents/policies/autonomy.md`
  (point 2), the guardrails comment (point 8, decision Q8), and the comment
  in `pyproject.toml` lines 30 to 31 (A10), corrected with no dependency
  changed. One small diff for the owner's approval of the exact commit,
  with the full verification (`pr_ci` pending in a session).

D3a goes first; D3b follows it.

**D3, part 1 (started by the owner on 2026-12-13, branch
`feature/676-d3-teaching-rules-scope`, Level 3).** Requirements decision 45
routes point 6 outside the change cycle `current-state-and-history`, into
a small Level 3 part that merges before the first F160 batch (roadmap,
"The remaining work up to 1.0", item 3). Decision 45 (a) replaces B4's
"with no separate large migration": under F160 every published lesson is
assessed and corrected where an accepted finding justifies it. This part
takes out of D3a and D3b exactly:

- `docs/authoring.md`: one paragraph, "Which lessons the teaching rules
  hold for", after the rules of "Archetype examples", states the scope
  (new and revised lessons; every published lesson assessed and corrected
  under F160; the code that stays and the code that may go behind Source
  links; restructuring with the science and results unchanged). The two
  sentences that excluded published lessons ("no published lesson is
  rewritten to match another"; "No published lesson is edited to meet the
  rubric") are brought in line with decision 45 (a); the second keeps its
  rule outside F160.
- The teaching skill (W7): the capstone and formal-proof rows of the
  archetype table follow the guide's order; the AST8 example says that its
  verdict covers the lineage, not the presentation; a section "Which
  lessons" points to the guide's scope paragraph.
- Its digest renewed. `skills-config` compares every plan's `Skills:` pin
  with the current digest, and 27 `Skills:` lines in 26 plans of delivered
  features named `pbc-physics-teaching@7f34987`. They keep that pin (the
  owner's decision of 2026-12-13, option (b)): the record gains the field
  `previous_digests` with `7f34987…`, and `src/pbc/skills.py` accepts a
  plan at a listed digest and checks the field (a list of SHA-256 digests,
  never the current one); tests in `tests/unit/test_skills_config.py`;
  the README of .agents/skills says so.
- `docs/teaching-calibration.md` (W8): "until then F169 does not start"
  becomes "F169 carried it out", and a note under "The skill after the
  calibration" records that its deferred rows are now made.

No lesson and no ADR changes: no ADR sentence contradicts the scope (ADR
019 decision 6 conditions retroactive change on the owner's approval,
which decision 45 gives). The rest of point 6 is done; D3a and D3b keep
the other points.

**D3a as delivered (2026-12-14, branch `feature/676-d3a-docs`, Level 2).**
Started on the owner's instruction of 2026-12-14 (the Issue's current
task). D3a takes, besides the points of D3 assigned to it above, what the
approved planning routed to it after this plan was written: the owner's
decision 5 of 2026-12-09 as requirements decision 45 and the roadmap
("The remaining work up to 1.0", item 5) record it: the split of
`docs/products.md` into the current state and a history folder, the
reduction of the verification sections of `docs/architecture.md` to the
invariants with pointers (decision 45, "Routed outside this change"),
the statements of `docs/architecture.md` that decision 45 (d) amended,
and F129's removal as a pending pilot. The protection of the history
folders is a line of `.agents/policies/guardrails.conf` and stays in D3b.

- **Point 1 (budgets, G1, G2, G3, G6, G13).** `docs/process.md` states it
  is the one place of the numbers; line 91's "120 min" is 150; the
  capacity paragraph names 127 lessons and the re-assessment points of
  ADR 014's note of 2026-11-15 instead of 95 lessons and 80 minutes;
  "Where the ADRs and the scripts disagree" is current (item 1 names 150
  and D3b; item 7, ADR 012's job table, left the list since ADR 012's
  status records it; the old item 8 names the note of 2026-11-15). The
  page, payload, and data budgets moved from `docs/architecture.md` into
  its "Budgets". `docs/operations.md` follows ADR 020 decision 6;
  `docs/development.md` and `docs/release-readiness.md` lose the
  "30-second budget". After review 01 (M1), the current budgets, timeouts,
  the 127-lesson boundary, and the re-assessment points are no longer
  restated in `docs/development.md` ("Budgets", the check table, the
  store), `docs/release-readiness.md` (the opening of "CI time against the
  budget"; the dated sections stay as history), `docs/architecture.md`
  (the reproduction tests, the heavy-tools rule, the introduction pages,
  two risks, the "CI time budget" row), and `docs/authoring.md` ("Limits",
  the site-checks row): each refers to `docs/process.md`. The ADR status
  paragraphs stay for D3b.
- **Point 2 (G8, G9, G12, G14, G15, G16).** `docs/workflow.md` refers to
  `docs/process.md` for the triage rule, shows the conditional close in
  the text and in both diagrams, and names `docs-references`;
  `docs/project-map.md` too. `complete` with `not_applicable` in
  `docs/architecture.md` and `docs/development.md` ("Done").
  `docs/development.md` describes the fixed feedback groups of
  `scripts/lib/risk.sh`. `docs/content-proposals.md` names the feature
  plan, not `start-planning.sh`.
- **Point 3 (G5, G10).** `README.md` states the courses and paths and
  points to `site/curriculum.yaml` and the path page, with no count.
  `docs/repository-setup.md`: the code-owners file as it is here (and the
  empty `/infra/` line), this repository's CI jobs and the one required
  check, and the merge practice of B2. Template-owned text otherwise kept.
- **Point 4.** The slot-count test runs unskipped. `before_the_cycle` in
  `src/pbc/authoring/roadmap.py`, its use in the module's command, and its
  own test stay: `src/pbc/authoring` is a shared input (a change makes the
  targeted run a full run), and removing a test function reads as the
  trigger "test removed" (Level 3). D3b, a full run at Level 3 anyway,
  removes the function, its test, and the stale sentence of the module's
  docstring.
- **Point 5 (W1 to W6).** The template says `evidence` is required. W2
  already holds: the guide's excerpt example selects lines 13 to 17, the
  code, with the digest the source gives. The figure example shows
  `result.show(label)` with `fig-status`, no computation, no
  `plt.show()`. The components table gives `type=` and `evidence=`. The
  image rule is ADR 021's. The caption and alt rule is the check's (every
  word with a decimal, an exponent, or two digits in a row; no
  exceptions there). The `pbc-scientific-visualization` skill's sentence
  on numbers in a caption is protected and goes to D3b.
- **Points 7 and 8, unprotected parts.** B1 in `docs/authoring.md`
  ("Create a lesson") and `docs/architecture.md` (the placement rule); B2
  in `docs/process.md`, `docs/workflow.md`, `docs/repository-setup.md`,
  `docs/development.md`, and `docs/architecture.md`.
- **Point 9 (A10 to A14).** `docs/products.md` is the current state
  (2,160 to 256 lines): the decisions in force from the records, the
  instrument contract, the first protocol, the starters and their pins,
  and one section per product. Its 2,160 lines at 3cf4ca6 are copied
  verbatim into `docs/products-history/` (twenty files, every line once,
  the README with the command), frozen by
  `tests/unit/test_products_history.py`. A11 (EM8's dataset gate) is
  corrected in the kept contract; A12 is a line of the desk spike's
  record, now history; A14: the Part B section of
  `docs/architecture.md` no longer calls itself a target and names the
  four products. A10: the architecture's row of the learner's instrument
  follows the module (the SDK the learner installs, `ctypes`); the
  comment of `pyproject.toml` stays for D3b. The docstring of
  `pbc.products.research_workspace` cites its record in the history.
- **Point 10 (W14).** The template experiment draws in the figure
  language (`figure_style`, `figsize("line")`, `FIGURE_COLOURS`, `LINE`,
  `MARKER`, `finish`); its unit test passes.
- **`docs/architecture.md`** (3,230 to 2,888 lines). The three
  verification sections keep their titles (cited by code, ADR 020, and
  the roadmap history) and state the invariants with pointers to
  `docs/process.md`; the verification matrix stays as ADR 020's standing
  reference; their former text is cited at 3cf4ca6. Decision 45 (d):
  `complete` (`met` or `not_applicable`); the present practice of the
  merge gate (B2); the progression of the Part B introduction in the
  order of `site/curriculum.yaml`. F129: the coverage rows of decisions
  38 and 44, the atelier heading, "Agent skills in the workflow", and the
  conceptual-diagram row of "Verified display forms". A7: F117's
  experiment check and F170/F171's figure language as delivered. A8: the
  "21 to 31 minutes" sentences point to `docs/process.md`; the risk "A
  full run outgrows the job timeout" states the current boundary.
- **The low findings** (criterion 1). Rechecked against the tree: the
  dead reference to the learner path script (A17) was removed by D1; ADR
  022's count of 126 no longer occurs; the dataset README's F50 text is
  gone; `tests/support` has its row in the project map; the hard-coded
  colours (W14) are point 10. Two remain for D3b, both protected:
  `AGENTS.md` does not name `docs/process.md`; the skill sentence of W6.
  The change requests' status lines ("Proposed", "Draft") are the record
  of each request as it was submitted, in the planning scope, and are
  dropped. The low findings the audit named only by identifier, without
  text, cannot be rechecked and are dropped.
- **Left to D3b** (Level 3): the addenda of B1 (ADR 013) and B2 (ADR
  020); the ADR status paragraphs of point 1; `AGENTS.md` (`complete`,
  `docs/process.md`) and `.agents/policies/autonomy.md`; the guardrails
  comment (Q8) and the protection of `docs/roadmap-history/`,
  `docs/reviews/f160/`, and `docs/products-history/`; the comment of
  `pyproject.toml` (A10); the scientific-visualization skill's caption
  sentence (W6); #721; `before_the_cycle` (point 4).

**D3b as delivered (2026-12-23, branch `feature/676-d3b-protected-docs`,
Level 3, with Issue #721).** Started on the owner's instruction of
2026-12-23. Every item of "Left to D3b" was checked again at fd9030e
(`main`) and all of them still held.

- **B1.** The addendum of 2026-12-23 to ADR 013 decision 2, `Proposed`.
  The twelve Part B lessons in `mechanics` (nine) and `electromagnetism`
  (three) and the four capstones in `agents-llm` were counted again from
  the front matter. `docs/architecture.md` cites the addendum.
- **B2.** The addendum of 2026-12-23 to ADR 020 decisions 2 and 3,
  `Proposed`. It covers decision 2's line on *done* (`met` or
  `not_applicable`) too, because the roadmap ("Open decisions of the
  owner") asks for both in one addendum and the correction of `AGENTS.md`
  would otherwise contradict the record above it.
- **The history folders.** `docs/roadmap-history/`, `docs/reviews/f160/`,
  and `docs/products-history/` are a protected line of
  `.agents/policies/guardrails.conf`. The list is ADR 020 decision 1's, so a
  second addendum of the day, to decision 1, names them (the roadmap says
  that the protection needs it). `docs/reviews/f160-register/` is not
  protected. `tests/risk-level-test.sh` shows both. The gate reads the list
  from the base branch, so the protection holds from the merge on.
- **Point 1.** The status paragraphs of ADR 003, 012, 014, 015, 017, and
  020 name no current budget, timeout, or capacity boundary and refer to
  `docs/process.md`. Kept unchanged: the interim full-run gate of
  2026-10-15 and the amendment notes in ADR 014's status, and the owner's
  amendments of 2026-10-16 in ADR 017's. They are the only record of those
  decisions, other documents cite them, and ADR 014's status now says that
  they are no statement of the current numbers. No decision text changed.
- **#721.** `Accepted in part` is the fifth fixed status, applied to ADR
  017 and its index row. `tests/unit/test_decision_status.py` accepts it
  only with an `**Accepted:** ` line that names the decisions, and no longer
  accepts such a line under `Proposed, not accepted`. The title of ADR 017
  keeps "(proposed)": its own status says that it stays until the owner has
  decided on all of its decisions.
- **The status line of a proposed addendum.** The test accepted only an
  addendum with its merge commit, which does not exist before the merge. It
  now also accepts one fixed sentence ("Proposed with Issue #<n>; accepted
  by the merge of its pull request with the owner's approval of the exact
  commit."). A later change replaces the three sentences by the date and
  the merge commit.
- **`AGENTS.md`** names `docs/process.md` and gives `complete` as met or
  not applicable, and so does `.agents/policies/autonomy.md`.
- **Q8 and A10.** The two comments are corrected; no mechanism and no
  dependency changes (`uv.lock` is unchanged).
- **W6.** The caption sentence of the scientific-visualization skill
  follows the check. Its digest is renewed and the old one is kept under
  `previous_digests`, for the plans that pin it.
- **Point 4.** `before_the_cycle`, its use, its test, and the stale
  sentence of the docstring are removed.
- **`docs/process.md`** follows: the protected list, and items 1 and 4 of
  "Where the ADRs and the scripts disagree".
- **Seen and not done**, outside the scope: `docs/roadmap.md` still lists
  D3b as open work (a planning document; its next cycle), and ADR 013, 022,
  and 023 name roadmap sections that D2b moved to the history (suggestion
  S2 in `docs/PLANNING_APPROVAL.md`).

**Checks and tests that must keep passing:** `docs-references` (now also
over code and pages, from D1), `skills-config`, `lesson-checks` (the
template rules), `tests/integration/test_learner_instructions.py`,
`tests/integration/test_lesson_template.py`, and `unit-tests`.
`planning-drift` is unaffected because D3 changes no planning-product
document.

**Acceptance criteria of D3.**

1. Each finding the revalidation keeps and assigns to D3 is corrected or
   recorded as dropped with its reason, in a table in the pull request.
2. Each budget and timeout is stated in `docs/process.md` only. The ADR
   status paragraphs and `docs/operations.md` refer to it.
3. The decisions B1, B2, and B4 are worked in as described, with the
   addenda to ADR 013 and ADR 020 written `Proposed` (D3b).
4. The slot-count test has no skip branch left.
5. The teaching skill's provenance digest matches (`skills-config`).
6. (D3b) The comment of `.agents/policies/guardrails.conf` line 8 and the
   comment of `pyproject.toml` lines 30 to 31 are corrected; no mechanism
   and no dependency changes.
7. The verification tier passes: targeted for D3a (Level 2); full for D3b
   (Level 3; `pr_ci` pending in a session).

## Sequencing with the features in flight

| In flight | Touches | Order |
|---|---|---|
| F151 part 1 (#670, merged 2026-12-05 as c9298d2, Level 3) | `docs/project-map.md` line 20, `docs/architecture.md` line 1508, `docs/products.md`, `docs/discovery-protocol.md`, new package `pbc.products.testbench` (line numbers as at 86ac4b6, before the merge) | **Before D1, done.** D1 starts on a `main` that includes #670, so the testbench's modules are generated from the start. |
| F148 follow-up #647 (#671, results only), F148 part 3 (MD10) | the plan, results; later a lesson page and possibly `docs/products.md` | Independent of D1. D2b waits until no F148 pull request adds a dated note to the roadmap, because a cycle and an amendment on the same document conflict. |
| F151 part 2 (AE7) | a lesson page, possibly `docs/products.md`, an amendment | As F148: before or after D2b, never during it. |
| F163 (#674) | introductions in `site/` | Independent of D1 and D3. Its roadmap block stays in D2b (open Issue). |
| F127 (#675, plan only) | the plan; later templates, CSS, pages | Independent of D1 and D2. D3's template and guide corrections (point 5) do not touch the reading-column CSS or layout. If F127's rollout runs at the same time, D3's change to `docs/lesson-template.qmd` goes after F127's template work. |
| F160, F112, F113 | not started or paused | Their blocks stay in the roadmap (D2b). F160's block gets B4's addition there. |

**The owner's decision on the timing (2026-12-05, option A, recorded on
the Issue).** The plan is finished now and read by the owner. D1 is
carried out as soon as this plan is merged, because it removes the
conflicts on the map that the parallel features cause. D2 (D2a and D2b)
and D3 are carried out after the capstones F148 (#642) and F151 (#667),
on the owner's word, so that the current state is written once, with
MD10 and AE7 published. Pull request 670 (F151 part 1) was merged on
2026-12-05 (c9298d2), so the former question Q10 is settled: D1 starts
on a `main` that includes it.

The order is **D1 → D2a → D2b → D3a → D3b**:

- D1 first, because it ends the conflicts on the map for every later
  feature.
- D2a before D2b, because the cycle needs the history and the slot-count
  command.
- D3a and D3b last, because they rely on D1's extended path check and
  D2b's slot region; D3a before D3b, so that the protected diff is small.

D1 and D2a can be prepared in parallel in separate worktrees. They touch
different files, except `docs/decisions/README.md`: D1 extends one row, D2a
adds a column. Under the owner's rule of one heavy local verification at a
time, their full runs are sequential, or `pr_ci` pending.

## Verification

Each pull request of D1 to D3 is Level 3 except D3a (Level 2, targeted
verification), so its final tree needs the full
`./scripts/verify.sh` (ADR 020 decision 5). Sessions do not run the full
verification (owner's rule of 2026-11-08, restated in the Issue). Each
session runs `./scripts/verify.sh --targeted` and the `--only` groups of
its changed paths (`code` for D1 and D2a; `default` and `code` for D3), and
records the full run as `pr_ci` pending. CI runs the full set on the pull
request.

The plan-only pull request (680) changed one file, in `.agents/plans/`
(Level 1 by its path). The scripts derive Level 2 for it all the same: the working
tree's fingerprint leaves out `.agents/reviews/` and `.agents/triage/`, so
the tracked placeholder files there (.gitkeep) read as deleted against the base, and a
path outside the Level 1 paths gives Level 2. Its completion record stated
Level 2. It was verified with `./scripts/verify.sh --targeted`.

## Out of scope

- Moving a lesson or changing an address (B1 keeps every URL).
- A migration of published lessons to the teaching rules (B4).
- Rewriting the requirements' decision log or an ADR's decision text.
  Only status lines, addenda, and the references to `docs/process.md`
  change.
- Any change of behaviour of the site, a check, or the workflow, except
  D1's new test and the wider reach of the path check. Decision Q8 edits a
  comment of a gate file and changes no behaviour; decision Q3 (a) changes
  no gate script.
- The low findings beyond the recheck pass of D3.

## Decisions of the owner

The owner answered the questions of the plan on 2026-12-06, on Issue #676,
after the plan was merged (pull request 680, fa8aa57). The decisions are
binding; none of these questions is open. The decisions B1 to B4 of
2026-12-05 and every existing architecture and verification safeguard are
kept, and the scope is not extended.

| Question | Options | Decision (2026-12-06) |
|---|---|---|
| Q1. How the work is tracked | (a) one Issue per pull request; (b) #676 stays open and each pull request is a part of it | **(b).** Every part stays under #676. D2b is a planning cycle on its own branch `planning/current-state-and-history`, which names #676 in its change request. |
| Q2. The check of the module map | (a) a unit test in `unit-tests`; (b) a new check line in `scripts/verify.conf` | **(a).** A unit test, tests/unit/test_module_map.py; no separate verification mechanism. |
| Q3. Where the IDs of delivered features stay | (a) one heading line per delivered feature in the roadmap; (b) a status table and an extended `roadmap_feature_ids` | **(a).** One heading per finished feature; the existing scripts are not changed. |
| Q4. How strictly the history is tested | (a) its form only; (b) also recomputed from `git show` | **(a).** The structure of the history is tested; CI does not depend on the full Git history. |
| Q5. Who writes D2b's change request | (a) the owner; (b) a drafting session, assessed by the owner | **(b).** A drafting session prepares it, with the snapshot of decision Q7 as an annex (D2b point 5, Issue #681); the owner then assesses it before `start-planning.sh ... --grill` runs. |
| Q6. Which feature blocks stay in the roadmap | the recommendation: full blocks for every feature whose Issue is open or not yet created | **The recommendation.** |
| Q7. The section "Repository state compared with the requirements" of `docs/architecture.md` | (a) archived, with a link kept; (b) deleted | **(a).** Archived as an annex of D2b's change request, written in by its drafter (Issue #681); the architecture keeps a link. |
| Q8. The comment in `.agents/policies/guardrails.conf` line 8 | the recommendation: correct the comment, change no mechanism | **The recommendation**, in D3b. |
| Q9. Splitting D3 | (a) one pull request at Level 3; (b) D3a and D3b | **(b).** D3a (Level 1 and 2) and D3b (protected), so that the protected changes are reviewed apart. The incorrect comment in `pyproject.toml` (A10) is corrected in D3b as well, with no dependency changed. |
| Q10. The order of D1 against F151 part 1 (#670) | | **Settled** before the questions were answered: #670 merged on 2026-12-05 (c9298d2), and D1 starts on a `main` that includes it. |

**Timing.** D1 may start now (it is carried out with this update). D2 and
D3 follow after F148 and F151 are finished, on the owner's instruction.

## Acceptance criteria of the plan-only pull request (680, merged)

1. The plan revalidates every finding it relies on against the current tree
   and drops what no longer holds (G11, A13, W11; B4 partly), with
   evidence.
2. For each of D1, D2, and D3, the plan states:
   - the files, and the risk level of each path;
   - the checks and tests that read these documents and must keep passing;
   - the acceptance criteria.
3. It sequences D1 to D3 with F148, F151, F163, and F127.
4. It ends with the options and open questions for the owner, each with a
   recommendation.
5. Skills: none, recorded at the top, with the reason (no visual
   deliverable, and no lesson's teaching changed).
6. Nothing but this plan is changed. `./scripts/verify.sh --targeted`
   passes.
