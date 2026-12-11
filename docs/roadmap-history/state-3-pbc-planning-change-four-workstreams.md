# Roadmap history: State at the change cycle `pbc-planning-change-four-workstreams`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 211 to 373.
## State at the change cycle `pbc-planning-change-four-workstreams`

Checked on 2026-10-15 at the base commit `0c958c8` of the planning branch
`planning/pbc-planning-change-four-workstreams`, against the repository,
`gh issue list --state all`, `gh pr list --state all`, and the runs of
`.github/workflows/ci.yml` on `main` read from the Actions API. This is the
reconciliation that change 3 of
`docs/changes/pbc-planning-change-four-workstreams.md` asks for
("reconcile with current main rather than blindly replacing numbers"); the
files are the truth, this section is their summary at that commit.

### Published lessons

Thirty-two lessons are published in six strands: the twenty-two of the
table under "State at the change cycle `final-curriculum`" and the ten
below, merged on 2026-10-14. The change request's count of 25 counted the
three thermodynamics lessons of F70 and predates the merges of F68 and
F71 on the same day.

| Lesson directory under `site/lessons/` | `id` | Strand, order | Course | Slot | Feature, pull request |
|---|---|---|---|---|---|
| `mechanics/13-double-pendulum-chaos` | `double-pendulum-chaos` | mechanics 13 | mechanics | M9 | F68, #174 |
| `mechanics/14-lagrangian-mechanics` | `lagrangian-mechanics` | mechanics 14 | mechanics | M10 | F68, #174 |
| `mechanics/15-hamiltonian-mechanics` | `hamiltonian-mechanics` | mechanics 15 | mechanics | M11 | F68, #174 |
| `mechanics/16-resonance` | `resonance` | mechanics 16 | mechanics | M12 | F68, #174 |
| `thermodynamics/01-random-walks-and-diffusion` | `random-walks-and-diffusion` | thermodynamics 1 | thermodynamics | T1 | F70, #171 |
| `thermodynamics/02-kinetic-theory-of-gases` | `kinetic-theory-of-gases` | thermodynamics 2 | thermodynamics | T2 | F70, #171 |
| `thermodynamics/03-entropy-from-ensembles` | `entropy-from-ensembles` | thermodynamics 3 | thermodynamics | T3 | F70, #171 |
| `waves/01-the-wave-equation` | `wave-equation` | waves 1 | waves | W1 | F71, #172 |
| `waves/02-interference-and-resonance` | `interference-and-resonance` | waves 2 | waves | W2 | F71, #172 |
| `waves/03-sound-and-the-doppler-effect` | `sound-and-the-doppler-effect` | waves 3 | waves | W9 | F71, #172 |

The gas lesson `agents-abm/01-particles-in-a-box` carries `course:
thermodynamics` and `slot: T0` since F70 (confirmed in its front matter at
`0c958c8`); its address is unchanged, and the row of the
`final-curriculum` table above records the delivery. By course the
thirty-two lessons are: mechanics 25 (the `mechanics`, `agents-llm`, and
`lean` strands), thermodynamics 4 (T0 to T3), waves 3. Twenty-eight fill
a slot of the reference curriculum (the eighteen of `final-curriculum`,
T0 now with its `slot`, and the ten above); four are Lean lessons beyond
the baseline. Slots to fill: 87 of 115 (97 at `0580b3a`, minus the ten
above). The lesson count when the reference curriculum is complete stays
119. Three lessons (`counterexample-hunter`, `scientific-review`,
`experimental-design-agent`) and `verifying-scientific-code` still declare
no `format`; not a concern of this change.

### Features of Phase 4: state

| Feature, Issue | State at `0c958c8` | Note |
|---|---|---|
| F61, #147 | Open; delivered in steps (pull requests #152, #158, #159, #160, #164, #166) and measured on 2026-10-14 | Criterion 1 was not met at 12 minutes (13 min 50 s to 14 min 43 s); it is judged against 20 minutes since ADR 015, and the record of three consecutive runs is still owed (the three ran at the same time). Criterion 9's projection of the full run was handed to F113 and is not recorded; F118 records the measured full run at the current count (criterion 9 carries a note dated 2026-10-15). The Issue decides what closes it; the Phase 5 features that list F61 as a dependency depend on its delivered selection, base, and regenerated context (pull requests #152 to #166), not on the closure of Issue #147. |
| F62, #148; F63, #153; F65, #154 | Delivered | The curriculum file, the slots, the previews, the discovery foundation. |
| F64, #167 | Open; pull request #176 merged on 2026-10-15 as partial (criteria 6 and 8 are manual verifications) | The human's manual passes remain. |
| F68, #168; F70, #169; F71, #170 | Delivered (pull requests #174, #171, #172, 2026-10-14) | The ten lessons above; the first lessons of the thermodynamics and waves courses created their strands and packages. |
| F113, #150 | **Paused** (requirements decision 35): pull request #175 closed on 2026-10-15 without a merge; the branch `feature/150-bounded-full-verification-same` is preserved; the Issue stays open | Not restarted, not duplicated, not merged before the owner's decision on ADR 017 (proposed). Its block below is kept as approved, with a banner. |
| F112, #151 | Open as a status report | Declares no completion while slots are outstanding. |
| The lesson features F66, F67, F69, F72 to F111 and the Phase 3 features without an Issue | Not started | Every one that takes the lesson count past 32 waits for the amended full-run gate (below). |

Issue #165 ("Select agent models by feature risk") concerns the agent
workflow's configuration and is no roadmap feature. The deferred review
findings #8, #34, #66, and #138 stay open.

### The full run on `main` at the current lesson count

ADR 014 decision 7 budgets 35 minutes for one job of a full run and the
roadmap's full-run gate lets the one `build` job carry at most 32 lessons
before F113. The measured full runs, read from the Actions API on
2026-10-15 (job start to job end; the cache state of each run was not read
from its log, which F118 does):

| Run on `main` | Lessons | Wall clock | `build` | `integration` | Slowest `e2e` |
|---|---|---|---|---|---|
| 38545077253, 2026-10-14 (`docs/release-readiness.md`, warm caches) | 22 | 21 min 59 s | 15 min 42 s | 13 min 58 s | 5 min 25 s |
| 38527223459, 2026-10-14 (`docs/release-readiness.md`, cold caches) | 22 | 29 min 46 s | 23 min 05 s | 13 min 41 s | 6 min 05 s |
| 38607388478, 2026-10-14, after F71 | 28 | 34 min 01 s | 26 min 57 s | 13 min 33 s | 6 min 32 s |
| 38621916706, 2026-10-14, after F68 | 32 | 40 min 48 s (`deploy` 1 min 43 s) | 31 min 15 s | 16 min 08 s | 7 min 30 s |
| 38639021950, 2026-10-14 | 32 | 37 min 27 s | 30 min 32 s | 15 min 28 s | 6 min 26 s |
| 38659296393, 2026-10-15, after F64 | 32 | 27 min 20 s | 21 min 07 s | 12 min 08 s | 5 min 48 s |
| 38687330455, 2026-10-15, after the dependency bump #173 | 32 | 35 min 08 s | 27 min 58 s | 15 min 52 s | 6 min 44 s |

At 32 lessons the `build` job of a full run takes 21 to 31 minutes: within
the 35-minute planning budget by 4 to 14 minutes, and within the
45-minute timeout by 14 to 24 minutes, on the runners of these runs. The
variation between runs of the same size (10 minutes) is larger than the
growth from 28 to 32 lessons, so a cost per lesson is not read off these
runs here; F118 separates it from the cache state and the runner. The
consequence for the roadmap is immediate: the full-run gate of Phase 4
("no lesson feature takes the count past 32 before F113") is reached, and
F113 is paused. **Until the owner decides the interim gate (requirements,
unresolved question 10: an approved timeout for the one `build` job of a
full run, from F118's record, with the lesson count it covers), or ADR
017 is accepted and F121 delivered, or F113 is resumed, no lesson feature
starts.** [Decided the same day, 2026-10-15: 60 minutes for the one
`build` job, up to 45 lessons (ADR 014 status); the sentence is history
since.] The dependency tables keep "F113" and "F113 by the lesson-shard
rule"; the amended gate under "Phase 4" says how to read them. F118 is
therefore the first feature of the verification workstream, and its
measurement record is short work: the runs above exist.

### Architecture decisions of this change cycle

- **ADR 015** records the owner's decision of 2026-10-14: the budget of a
  typical pull request with warm caches is 20 minutes, 15 minutes is a
  non-blocking target, every measurement records both; it amends the
  budget row of ADR 003 decision 5, ADR 012 decision 8, and ADR 014
  decision 7 and changes nothing else. F61's criterion 1 is amended
  accordingly (above).
- **ADR 016** (accepted when this planning is approved) makes the learner
  run a lesson's experiment through a declared, tested entry point and
  removes every instruction to rebuild or preview the website from
  maintained documentation without relocating it; the footer keeps its
  anchor and names the activity; the setup page is organised by activity;
  the page reproduction and the setup-page equality with CI are
  superseded as learner-facing contracts. F117 delivers it.
- **ADR 017** is **proposed and not accepted** by this planning: the
  critical review of an F61-based incremental `main` that the owner asked
  for, with the weaker guarantee stated for the owner's decision after
  the evidence of F118 and F120. ADR 014 decision 11 (F113) is paused;
  decisions 7 and 8 of ADR 017 (proportional local verification, removals
  by coverage) do not depend on incremental `main` and may be accepted
  separately on F118's evidence, which ADR 017's status provides for: a
  partial acceptance is a dated status line naming the accepted decisions
  and the evidence. ADR 017 decision 7 names what it amends on
  acceptance: ADR 012 decision 1, ADR 005 decision 3, and ADR 003
  decision 1 as ADR 005 decision 5 restates it (a recorded targeted run
  is the finish and review evidence of an ordinary change; only a run
  without options is a verification of the content; CI stays the
  publication gate).
- The statuses of ADR 002, ADR 003, ADR 005, ADR 012, and ADR 014 name
  these records; no decision of theirs is rewritten.

### Reconciliation notes

- The change request's F1 to F3 are local labels of the editorial proposal
  and are F114 to F116 here, as successors of the delivered editorial
  features F28 to F31, which keep their blocks.
- The change request's line numbers for the 12-minute statements had
  moved; every current statement of the typical-pull-request budget in
  this roadmap, the architecture, and the ADR statuses was found by search
  and says 20 minutes. The acceptance criteria of the delivered features
  F01 (criterion 10) and F58 (criterion 1) quote 12 minutes as the budget
  of their day; they are records and carry a bracketed note instead of a
  rewrite. The paused block of F113 (the measurement item of "In scope"
  and acceptance criterion 5) carries the same bracketed note, and its
  banner says so.
- The delivered blocks that quote the learner-facing contracts ADR 016
  supersedes carry a bracketed note in the same way and are not rewritten:
  the Phase 4 inherited rule "The definition of done of a lesson"
  (requirements decision 31; the tested "Reproduce this" path), F02's
  user-visible outcome and in-scope item (the "Reproduce this" section
  whose commands regenerate the lesson's results), F39 criterion 2 (the
  equality of the setup page's commands with `ci.yml`), and F40's
  in-scope line (the built-site check of the footer's render commands);
  the "Local execution" row of "Verification strategy for the next
  phase" carries the same note and points at the row of F117.
- The request's "25-minute cold-cache budget", the "45-minute timeout",
  and the per-check budgets are untouched by change 3; change 4 revisits
  the timeout of an exceptional full run through question 10.
- No conflict with the approved requirements was found. Requirements
  decision 30's rule that `main` verifies everything stands until the
  owner accepts ADR 017; decisions 32 to 35 are covered by F114 to F121
  and ADR 015 to ADR 017.

