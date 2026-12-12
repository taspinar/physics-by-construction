# Roadmap history: State at the change cycle `final-curriculum`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 68 to 210.
## State at the change cycle `final-curriculum`

Checked on 2026-10-12 at the base commit `0580b3a` of the planning branch
`planning/final-curriculum`, against the repository, `gh issue list
--state all`, and `gh pr list --state all`. This is the reconciliation
report that section 9 of `docs/changes/final-curriculum.md` asks for; the
files are the truth, this section is their summary at that commit.

### Published lessons and their slots

Twenty-two lessons are published, all with `course: mechanics`, in the
four strands. The slot labels are the curriculum labels of the change
request (ADR 013); eighteen lessons fill a slot (seventeen take their
`slot` in F62, the gas lesson T0 in F70 together with its course) and four
are Lean lessons beyond the one Lean slot of the baseline.

| Lesson directory under `site/lessons/` | `id` | Strand, order | Methods | Feature | Slot |
|---|---|---|---|---|---|
| `mechanics/01-kinematics-as-a-program` | `kinematics` | mechanics 1 | simulation | F02 | M1 |
| `mechanics/02-newtons-laws` | `newtons-laws` | mechanics 2 | simulation | F04 | M2 |
| `mechanics/03-projectile-motion-with-drag` | `projectile-with-drag` | mechanics 3 | simulation | F04 | M3 |
| `mechanics/04-harmonic-oscillator` | `harmonic-oscillator` | mechanics 4 | simulation | F05 | M4 |
| `mechanics/05-numerical-integrators` | `numerical-integrators` | mechanics 5 | simulation | F05 (editorial F30) | M5 |
| `mechanics/06-energy-conservation` | `energy-conservation` | mechanics 6 | simulation | F06 | M6 |
| `mechanics/07-momentum-and-collisions` | `momentum-and-collisions` | mechanics 7 | simulation | F06 | M7 |
| `mechanics/08-kepler-orbit` | `kepler-orbit` | mechanics 8 | simulation | F06 | M8 |
| `mechanics/09-verifying-scientific-code` | `verifying-scientific-code` | mechanics 9 | simulation | F46 | AI2 (physics reasoning path; a mechanics lesson, no agent) |
| `mechanics/10-automated-analysis-pipelines` | `automated-analysis-pipelines` | mechanics 10 | simulation, measured-data | F47 | R1 (autonomous research path) |
| `mechanics/11-gravitational-wave-strain` | `gravitational-wave-strain` | mechanics 11 | measured-data, simulation | F60 | M16 (designated lab; primary home mechanics) |
| `mechanics/12-inverse-physics-parameter-discovery` | `inverse-physics` | mechanics 12 | simulation, measured-data | F23 | D6 (law discovery path) |
| `agents-llm/01-an-agent-runs-an-experiment` | `agent-experiment` | agents-llm 1 | simulation, llm-agents | F09 | AI0 |
| `agents-llm/02-a-counterexample-hunter` | `counterexample-hunter` | agents-llm 2 | simulation, llm-agents | F16 | AI3 |
| `agents-llm/03-three-reviewers` | `scientific-review` | agents-llm 3 | simulation, llm-agents | F18 | AI4 |
| `agents-llm/04-an-experimental-design-agent` | `experimental-design-agent` | agents-llm 4 | simulation, llm-agents | F20 | D9 (law discovery path) |
| `agents-abm/01-particles-in-a-box` | `particles-in-a-box` | agents-abm 1 | simulation, abm | F11 | T0; at `0580b3a` no `slot` until F70 sets `slot: T0` and `course: thermodynamics` together (ADR 013 decision 6). Delivered: since F70 (pull request #171, 2026-10-14) the front matter carries `slot: T0` and `course: thermodynamics`, confirmed on `main` at `0c958c8`; address unchanged |
| `lean/01-proving-what-the-simulation-showed` | `proving-what-the-simulation-showed` | lean 1 | lean | F08 | L1 |
| `lean/02-momentum-in-a-collision-proved` | `collision-momentum-proved` | lean 2 | lean | F17 | none: beyond the baseline |
| `lean/03-what-symplectic-euler-conserves` | `symplectic-euler-conserved-energy` | lean 3 | lean | F17 | none: beyond the baseline |
| `lean/04-lean-exercises-on-your-machine` | `lean-exercises-on-your-machine` | lean 4 | lean | F21 | none: beyond the baseline |
| `lean/05-the-chirp-law-proved` | `chirp-law-proved` | lean 5 | lean | F56 | none: beyond the baseline |

Three lessons (`counterexample-hunter`, `scientific-review`,
`experimental-design-agent`) declare no `format`; the format-2 default
flip of F28 is still pending for them and is not a concern of this change.

### Count reconciliation

| Count | Value |
|---|---|
| Reference curriculum (requirements decision 23) | 115 slots: 81 Part A, 33 Part B, 1 Lean |
| Published lessons at `0580b3a` | 22 |
| Published lessons that fill a slot | 18: M1 to M8, M16, T0, AI0, AI2, AI3, AI4, D6, D9, R1, L1; 17 carry `slot` from F62, T0 from F70 with its course |
| Published lessons beyond the baseline | 4 Lean lessons (F17, F21, F56); kept, mapped, never deleted or hidden |
| Slots to fill | 97, of which 6 belong to features that exist without an Issue (AI1 F45, AI5 F55, R4 F49, W7 F52, FL7 F53, EM7 F54) and 91 to the new features of Phase 4 |
| Lessons when the reference curriculum is complete | 119: 115 slots plus the 4 Lean lessons beyond the baseline, plus any further Lean lesson of F22 |
| Designated measured-data labs | 16 (M15, M16, T7, T8, W7, W8, EM7, EM8, FL7, FL8, Q7, Q8, AST8, AST9, MAT5, MAT6); 1 published (M16), 3 with existing features (W7, FL7, EM7), 12 new features |
| Datasets with a go decision | 3 (GW150914 strain, used; Aalborg wave flume, for W8; NPL S-parameters, for EM7) |

115 stays the reference structure (requirements decision 23). The
historical baseline of the change request (11 published, 104 future)
counted one Lean lesson and no agent, pipeline, lab, or inverse-physics
lesson; the actual inventory is reported above and no published lesson is
rebuilt to match a count.

### Features of the previous phases: state and role in the final curriculum

Every feature F01 to F60 keeps its block as approved; the blocks are
history. "Delivered" means the Issue is closed and the pull request
merged. The slot column is the mapping that section 9, point 3, of the
change request asks for; no feature's scope is duplicated.

| Feature, Issue | State at `0580b3a` | Role in the final curriculum |
|---|---|---|
| F01 to F09, #3 to #25 | Delivered | The site, the lesson format, M1 to M8, L1, AI0. |
| F10, #29 | Delivered; release tag still a human step | None. |
| F11, #30 | Delivered | T0 of the thermodynamics course, re-homed by front matter in F70, which sets `course` and `slot` together (ADR 013 decision 6); no slot before F70. |
| F12, #31 | Delivered | The content workflow every lesson feature uses. |
| F13, #89; F14, #94 | Delivered | Progress marks and recommendations that F64 keeps on the redesigned path. |
| F15, no Issue | Not started; **dropped by `final-curriculum`** (ADR 013 decision 7) | Its goal is delivered by F62 and the first lesson feature of each course (F70, F71, F72, F73, F89, F91, F94); its ID is never reused. |
| F16, #87 | Delivered | AI3. |
| F17, #61 | Delivered | Two Lean lessons beyond the baseline (L2, L3). |
| F18, #88 | Delivered | AI4; its reviewers are reused by F110 and F111. |
| F19, #111 | Delivered | The evidence map page; the R2 lesson that teaches it is F109. |
| F20, #128 | Delivered | D9, with the revision-2 enhancement (hypothesis-discriminating information gain) already in its design and judging; no new feature. |
| F21, #90 | Delivered | A Lean lesson beyond the baseline (L4). |
| F22, no Issue | Not started; unchanged | A Lean strand lesson outside the 115 slots; kept as approved. |
| F23, #120 | Delivered | D6, with the revision-2 enhancement (identifiability, parameter correlations, held-out uncertainty) delivered by its fitting helpers and page; no new feature. |
| F25 to F44, Issues #41 to #60, #83 to #86, #99 to #112, and #121 | Delivered | The visual system, metadata, graph, cards, format 2, search, diagrams, and components that F62 to F64 build on without reopening. |
| F45, no Issue | Not started; unchanged | AI1; coordinates with M12 of F68 on the resonance reference solution. |
| F46, #62 | Delivered | AI2 (a mechanics lesson without an agent, in the physics reasoning path). |
| F47, #123 | Delivered | R1. |
| F49, no Issue | Not started; unchanged | R4. |
| F50, #51 | Delivered | The gate every new lab and F88's comparison pass; its process is reused, the Issue is not reopened. |
| F51, #102 (follow-up #115) | Delivered | The shared analysis core of every lab. |
| F52, no Issue | Not started; unchanged | W7; its course is `waves`, created by F71 (reconciled note in its block). |
| F53, no Issue | Not started; unchanged | FL7; its course is `fluids`, created by F73. |
| F54, no Issue | Not started; unchanged | EM7; its course is `electromagnetism`, created by F72; its dataset has a go decision. |
| F55, no Issue | Not started; unchanged | AI5. |
| F56, #129 | Delivered | A Lean lesson beyond the baseline (L5). |
| F57, #49; F59, #101 | Delivered | Identity and the instructor pack; unchanged. |
| F58, #130 (follow-up #138 open) | Delivered | The parallel jobs F61 builds on. |
| F60, #122 | Delivered | M16. |

Retired IDs F24 and F48 stay retired. The seven enhancements of existing
slots named in revision 2 are recorded under "Slot mapping" below: two
are delivered (D6 by F23, D9 by F20), and five belong to the features that
create their slots (AI6 in F96, EV1 in F100, EV2 in F81, R5 in F110, and
the linked Q5/Q8 pair in F90 and F103); none adds a slot.

### Architecture decisions of this change cycle

- **ADR 013** allows all eight courses with fixed identifiers, makes every
  course a strand with the same identifier created by its first lesson
  feature, declares the reference curriculum as data that lessons fill by
  `slot`, derives the four method paths from the slot, validates the
  prerequisite graph as a graph while previous and next stay the reading
  route (a prerequisite may live in a later strand), and reconciles F15
  as dropped. It supersedes decision 4 of ADR 008 and amends its decisions
  1, 3, and 5; every published address, identifier, and link stays.
- **ADR 014** makes a pull request verify what it changed against the
  verified result of `main`, which is restored and never committed, with
  `main` verifying everything; the navigation and the commit a page shows
  are regenerated on every build, and a check is reused only from a base
  the same check implementation produced; a lesson whose inputs cannot be
  followed, a changed shared input, or changed checks make the run a full
  run, and a full run executes the lessons in same-machine lesson shards
  that one assembly turns into the one built site, so that every job fits
  the timeout at 110 lessons. It amends ADR 002 and ADR 012 and is the
  record that ADR 003 decision 6 and ADR 012 decision 8 require. F61
  delivers the selection, with F62, before the first lesson feature of
  this phase; F113 delivers the lesson shards before the lesson count
  passes the lesson-shard size.

  *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The timeout at 110
  lessons is superseded history: the one `build` job of a full run fits
  its timeout of 150 minutes up to 127 lessons, the complete planned
  curriculum (requirements question 23, Issue #543), and F113's lesson
  shards stay paused, a possible next step.

No accepted ADR conflicts with the re-approved requirements; ADR 008's
single-additional-course rule is the one decision the requirements asked
to supersede, and ADR 013 does it.

