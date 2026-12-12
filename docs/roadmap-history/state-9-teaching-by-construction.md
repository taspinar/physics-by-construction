# Roadmap history: State at the change cycle `teaching-by-construction`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 1141 to 1385.
## State at the change cycle `teaching-by-construction`

Checked on 2026-11-13 at the base commit `2c411ac` of the planning branch
`planning/teaching-by-construction` (the planning re-approval of #511),
against the repository, `gh issue list --state all`, `gh pr list`, the
runs of the CI workflow, and `git worktree list`. The files are the
truth, this section is their summary at that commit. The change request
improves how the site teaches and presents physics (requirements decision
44, with its amendments of decisions 32, 38, and 43 and of the UX
expectation on displayed code); it takes one ADR, ADR 023, which amends
ADR 002 (item 1 of the display forms) and ADR 019 decisions 2 and 5. Its
features are F164 to F179 (the roadmap's last identifier before this
cycle is F163). The earlier "State at" sections are dated snapshots and
stay as written; where they and this section differ, this section is the
current state.

**Lesson names.** This roadmap names a lesson by its slot label and its
path (decision 44; the change request's Appendix A4). The change
request's directory numbers map as follows: M1, M3, M5, M8 are
`mechanics/01-kinematics-as-a-program`, `03-projectile-motion-with-drag`,
`05-numerical-integrators`, `08-kepler-orbit`; M9, M10, M15 are
`mechanics/13-double-pendulum-chaos`, `14-lagrangian-mechanics`,
`20-pendulum-measurements`; MAT6 is `materials/05-stress-strain-measurements`
(slot MAT5 is `materials/06-xray-diffraction-lab`); AST10, AST4, AST7,
AST8 are `astrophysics/04-special-relativity`, `05-relativistic-orbits`,
`08-exoplanet-transit`, `09-exoplanet-light-curves` (slot AST9 is
`astrophysics/10-galaxy-rotation-curves`); EM9 is
`electromagnetism/07-adaptive-phased-array-beam-steering`; Q1, Q4, Q8, Q7
are `quantum/01-the-schrodinger-equation`, `04-spin-and-stern-gerlach`,
`07-quantum-measurement-statistics`, `08-atomic-spectroscopy`; T4, T6,
T11, T7, T8 are `thermodynamics/04-ising-model-and-phase-transitions`,
`07-heat-conduction-and-diffusion`, `09-thermal-engineering-of-an-ai-accelerator`,
`10-soil-temperature-measurements`, `11-brownian-motion-tracking`; W8, W7
are `waves/08-wave-flume-lab`, `09-lycopodium-diffraction-lab`; FL5, FL2,
FL6, FL8 are `fluids/04-shallow-water-equations`,
`05-navier-stokes-fundamentals`, `07-particle-based-fluid-simulation`,
`08-turbulent-boundary-layer-measurements`; AI6 and SA5 are
`agents-llm/16-multimodal-physics-reasoning` and
`01-an-agent-runs-an-experiment`.

**The audit.** The cross-curriculum teaching and figure audit is
Appendix B of the change request, committed with it: a dated snapshot of
2026-11-13 (104 lesson sources, 255 figure declarations, before MAT5,
AST9, and FL7 merged), source- and sample-based, not a rendered review of
every figure. It is not recounted; its findings are hypotheses for the
pilots, not defects.

**Delivered since the planning approval of 2026-11-04** (Appendix A2;
the approval became stale when merged features changed the roadmap and
the requirements, `create-feature-issue.sh` refused, and #454, #470, #507,
and #508 were created by hand on the owner's word; the planning was
re-approved by #511):

- **The Part B migration and the textbook layer.** F136 (#370, closed
  2026-11-08), F156 (#372), F157 (#436, pull request #445), F158 (#462,
  pull request #466); F137 (#359) and F138 (#360) before them.
- **The editorial pilot.** F115 (#375, with #392 to #395 per lesson,
  closed 2026-11-07); F116 has no Issue and is changed in place below.
- **Home and the Course Atlas.** #481 to #483 and #487 (pull requests
  #484, #485, #486, #490): the owner's copy, the single double-pendulum
  hero, the inline-expanding atlas.
- **The gate chain.** #463, #464, #465 after the inventory #446 (pull
  requests #468, #474, #476).
- **Verification.** #430 and #431 (parallel groups of `verify.sh`), #412
  and #432 (the protected list and the settled verification
  architecture), #404 and #413 (`docs/process.md`), #389 (the Level 3
  pipeline); the lesson time budgets as one rule (#383, pull request #398);
  the build timeout of 120 minutes (#373).
- **The measured-data labs.** EM8 (F86, #418, pull request #478), Q8
  (F103, #419, #480), AST8 (F104, #420, #489), MAT6 (F107, #421, #488),
  T7 (F84, #438, #491), M15 (F83, #437, #492), T8 (F85, #439, #493), W7
  (F52, #440, #495), Q7 (F102, #442, #497), FL8 (F108, #441, #498), MAT5
  (F106, #443, #499), AST9 (F105, #470, #502), FL7 (F53, #454, #503), and
  the figure follow-ups of #496, #500, and #501 (pull request #505).
- **In flight when the change request was written, merged since.** FL10
  (F88, #444, pull request #506), EM7 (F54, #507, pull request #510), the
  desk spike of F140 (#508, pull request #509; the Issue stays open for
  the owner's decision on questions 17 and 18 and the physical pilot),
  and #353, #423, #494 (pull request #504).

  *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* The Issue's wait is over for the decision:
  questions 17 and 18 are decided on #508 on 2026-11-13: the Analog Discovery 3 Pro Bundle, at most EUR 1,000; F140's physical pilot starts when the owner confirms that the device is available.

So the status rows of F52, F53, and F54 in the earlier snapshots ("no
Issue; not started") and their slot rows ("gated") are history: all
three are delivered. **Slots at `2c411ac`** (filled from the front
matter against `site/curriculum.yaml`): Part A 81 of 81 (mechanics 17,
thermodynamics 12, waves 9, electromagnetism 9, fluids 10, quantum 8,
astrophysics 10, materials 6, every slot filled); Part B core 17 of 34
(`reasoning` 4 of 9, `law-discovery` 9 of 10, `benchmarking` 2 of 7,
`autonomous-research` 2 of 8), the 17 to fill being the work of F141 to
F155; the Lean slot 1 of 1; so 99 of the 116 core slots, 17 to fill;
extension slots 5 of 7. One hundred and nine lesson directories in eleven
strands. Open Issues: #150 (F113, paused), #151 (F112), #230 (F61
follow-up), #385 (the proposal of question 24), #508 (F140), and #512 (a
planning-process change with its own worktree, outside this cycle).

**Roadmap corrections of Appendix A1, applied in this planning.**
F136's outcome check (Issue #370; the plan
`.agents/plans/370-part-b-curriculum-migration.md`, "Roadmap updates left
for the next planning change") moves D7 and D8 from *reuse* to *extend*:
the Part B inventory rows of D7, D8, and D13 and its count (1 reused, 16
extended), the slot mapping of MD3 (extended by F146, operator choices)
and MD4 (extended by F147, state selection), the scope and new criteria
of F146 (6) and F147 (7), and the slot-mapping sentence on the curriculum
file, which has held the new slots since F136. The capacity gate under
"Phase 9" now names the 120-minute `build` timeout of #373 (2026-11-04)
in place of the 90 minutes of 2026-10-24; the earlier snapshots keep their
dated figures.

**Overlaps resolved (Appendix A3).**

- **U1 and F127.** F127 (the reading-column rollout of every lesson, the
  capstone template, the supporting pages, the final visual acceptance;
  no Issue) is not replaced and absorbs nothing: the reading experience
  of U1 is split by component, and its two shared-template parts precede
  F127. F174 (the compact header and the reproduction disclosure) and
  F175 (the excerpt forms, the Source link, and the highlighting) change
  the generated header, the last section, and the excerpt helper, which
  every lesson already uses whichever column it renders in; F127 then
  rolls the reading column out over them and does not rework them. F127
  gains F174 and F175 as dependencies, by a dated note in its block.
- **V1a and F129.** F129 (no Issue) held two pilots: a conceptual diagram
  and one scientific figure under the visualization skill. The figure
  pilot moves into F170, whose six-class audit and style pilot include a
  numerical-integration figure; F129 keeps the conceptual-diagram pilot
  and the owner's decision on how the skills reach the templates, by a
  dated note in its block. The two are never in flight on the same
  lesson.
- **I1 and F128, and the sequencing of F116**, are settled by the change
  request (sections 10 and 12) and by F177, F178, and F116 below.

**Capacity: requirements question 23** (Appendix A5; the owner decides
it with question 24 at the review of this planning). Measured on
2026-11-13:

- **Lessons.** 109 on `main` (107 before FL10 and EM7); Part B stages C
  and D add 17 lesson pages (13 lessons and four capstones), about 126.
  This change cycle adds none. The capacity gate (110) stops the second
  new lesson after today.
- **Full runs.** Every push run on `main` executes every lesson (I26; the
  comment of the `build` job). The `build` job of the 18 successful push
  runs from 2026-11-11 to 2026-11-13 (95 to 107 lessons) took 52 to 84
  minutes, median 61 (runs 43109939679 to 43501467860); the spread
  follows the runner and its caches more than the lesson count (52
  minutes at 103 lessons, 84 at 105, the same morning). A linear projection of the
  slowest run to 126 lessons, labelled so, is about 100 minutes, the
  owner's re-decision point of #373, against the timeout of 120.
- **Selective runs.** Pull request runs whose selection was a few lessons
  took 15 to 23 minutes in `build`; those that selected every lesson (a
  shared input) took 53 to 87, the same as `main`.
- **The triggers of #412** (95 lessons; a run on `main` near 80 minutes)
  are both met.

The options, with their cost:

| Option | What changes | Cost | Risk |
|---|---|---|---|
| Keep the cap at 110 | Nothing | None in engineering; Part B stages C and D stop after one more lesson | No capacity risk; the curriculum cannot be completed |
| A further timeout (for example 150 minutes) | One line of `.github/workflows/ci.yml` (protected, Level 3) and the architecture's record | Minutes of the owner's review; runs on `main` of up to about 100 minutes at 126 lessons, and later publication after a merge; pull requests unaffected | The margin shrinks as lessons grow; nothing gets faster |
| Lesson shards (F113, #150; ADR 014 decision 11) | The `build` job of a full run becomes a matrix of same-machine shards and one assembly | F113's block as written (a feature of several pull requests, Level 3: the workflow, `scripts/verify.sh`, the selection); more parallel runner minutes per run; every comparison of bytes kept on one machine | The assembly and the determinism comparisons are new failure points; wall clock per run falls to about one shard |
| Incremental `main` (ADR 017, F121; question 9) | A run on `main` executes only the lessons whose inputs changed, against a verified base, with an exceptional full run | F121's block (the largest change, Level 3); ADR 017 accepted by the owner; F120's evidence exists | The weaker guarantee ADR 017 states for the owner's decision; a run on `main` falls to the size of its change |

Whichever is chosen also settles how questions 9 (incremental `main`), 10
(the exceptional full run's timeout), and 12 (closing F113) proceed. The
planner's view, for the owner's decision and not a choice: the further
timeout is the cheapest way to finish Part B now, and shards or
incremental `main` are the way to keep the run on `main` short; they are
not exclusive.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Superseded
by that decision: the lesson limit is 127, not 110, so the statement
above that the capacity gate (110) stops the second new lesson, and the
option "Keep the cap at 110" with its cost, are history. The option
taken is the further timeout, 150 minutes for the `build` job up to the
127 lessons of the complete curriculum, so Part B stages C and D can
proceed (the note on question 23 in this section).

**Reuse of a passed verification group: requirements question 24**
(Appendix A6, the owner's parked proposal #385). Planned here only as a
conditional block, F179, which starts if the owner answers yes: what
counts as a group's inputs, where passes are stored, and when reuse is
forbidden, with a Level 3 final verification always run in full. Kept
parked otherwise, with #385 open.

*Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Questions 17 and 18
are answered on #508: the Analog Discovery 3 Pro Bundle (DigiKey NL
471-060) and a maximum budget of EUR 1,000. Recorded by Issue #543 on
2026-11-15, with the owner's conditions of that day: the physical pilot
of F140 starts only after the owner confirms the device is available;
the current total price including VAT, shipping, and the needed
accessories is checked before any purchase; the owner buys, the project
buys nothing. The desk spike's budget proposal (EUR 500, or EUR 550 for
the Pro Bundle) is superseded history (`docs/products.md`, the F140
decision record).

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 14: F128 is
parked. The interactive pendulum has no priority now: no interactive
pendulum is added to the site, the existing implementation and
validation code are kept unchanged, and F128 is reconsidered when there
is a concrete didactic need.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 23: a higher
timeout and an exact lesson limit. The `build` job of a full run gets
150 minutes (from 120), and the lesson limit becomes 127 in place of
110, the exact number of lessons needed to complete the planned
curriculum: 109 published on `main`, 13 taught lessons and 4 product
capstones for the 17 empty core slots of `site/curriculum.yaml`, and the
Lean lesson of F22; the optional extension lessons of F97 and F110 only
if the owner schedules them. The "about 126" above leaves out F22, and
the "119 lessons" of the search-index budget are the count of
`final-curriculum`; the curriculum file resolves both to 127. Fourteen
push runs on `main` at 109 lessons, 2026-11-13 to 2026-11-15, took 52 to
93 minutes in the `build` job, median about 69; the slowest projects to
about 108 minutes at 127 lessons (a projection), a margin of about 42
minutes to 150. Capacity is reassessed before the next lesson batch if a
complete run on `main` approaches 125 minutes, repeated runs show too
little margin, verification failures point to a capacity problem, or a
lesson feature would take the count past 127. The path-page and
search-index budgets hold at 127 lessons (projections), and none is
raised. The line-by-line derivation, the run IDs, and the budget
measurements are in `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes". Full verification on every push to `main`
stays (I26 unchanged in substance). F113 stays a possible next step;
incremental `main` (F121) and ADR 017 are not approved by this decision.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* What question 23 means
for questions 9, 10, and 12: question 9 (incremental `main`) stays
unresolved and is not approved; question 10 (the timeout of an
exceptional full run) is answered by 150 minutes for the one `build` job
up to 127 lessons; question 12 (closing F113) stays open, F113 remaining
a possible follow-up with #150 open and its branch preserved.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 24: #385 and F179
stay parked. Question 23 is solved by the higher timeout and the lesson
limit; the reuse of verification groups is assessed later on the
measured time saved on ordinary changes; a Level 3 final verification
always runs in full; the decision gives no permission for incremental
`main`. Recorded on #385
(<https://github.com/taspinar/physics-by-construction/issues/385#issuecomment-6902453316>).

**No conflict with the requirements** was found. The change request's
lesson names are replaced by slot labels and paths as decision 44 says;
its slice table (section 13) is followed with the identifiers above, its
"U1a–d" split by component as the overlap with F127 requires.

