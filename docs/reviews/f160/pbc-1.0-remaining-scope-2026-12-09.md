# Physics by Construction: remaining scope up to 1.0

Analysis and proposal, 2026-12-09, `main` at `094f0c1`. Nothing was changed
in the repository. Three read-only investigations (roadmap inventory, F160
against the pilots, documentation D2/D3) are combined here. **[fact]** is
verified in files, git or GitHub; **[heuristic]** is a measurement with a
stated method; **[judgement]** is a recommendation.

## 1. Summary

1. **Extend F160; do not create a second feature.** F160 is already the
   one "read everything once" feature, with the finding → evidence → action
   record your wish needs, and your decision B4 (2026-12-05) already made
   the teaching rules and the relevance of displayed code its review
   criteria. A separate feature would read all 127 lessons twice.
2. **The extension is a real planning change, not a note.** Requirements
   decisions 43 and 44 say "no rewrite of the published lessons" and "no
   mass migration"; the F160 block excludes "a rewrite" and selects no
   skill. These lines must change, through a change request and a planning
   cycle. That cycle already exists in the plan of the documentation work
   (D2b), which rewrites the same F160 block: do both in one cycle.
3. **F127 cannot be merged into the pass, and does not need to be.** Its
   per-lesson part is done (pull request 684 put every lesson in the
   reading column through CSS; it changed no lesson). Only the supporting
   pages and your visual acceptance remain.
4. **Nothing defines "PBC 1.0" today.** No document, milestone, version
   policy or release criterion names it. The only release with criteria is
   the MVP (F10), whose tag was never made. A definition is proposed in
   section 5 for your decision.
5. **Documentation can shrink from about 34,300 to about 19,000
   hand-maintained lines (−45 %)** with history kept verbatim in history
   folders. About 85 % of that gain is already inside D2 as planned; the
   rest are three additions that need your word.

## 2. F160: one integrated lesson review

### 2.1 What is inside F160 today and what is not [fact]

| Your wish | Inside F160 today? |
|---|---|
| Every lesson read and assessed | Yes (criterion 1: every published page in reading order) |
| Findings recorded as weakness, evidence, action; correct only what needs it | Yes |
| Transitions, terminology, links between lessons, figures, progression | Yes (the block's goal) |
| Teaching rules and didactic relevance of displayed code as criteria | Yes by B4, but not yet written into any document |
| Openings rewritten, stock phrases removed, equation pairs, drawing code as link, pointless elisions removed | Yes, as corrections a finding justifies |
| The teaching skill selected | **No**: the block says "Skills: none"; ADR 023 decision 2 requires `pbc-physics-teaching` once teaching or displayed code is revised |
| A planned improvement of all lessons where needed | **Conflict** with decision 43 ("not a rewrite"), decision 44 T3 ("no mass migration"), `docs/authoring.md` 1448–1453 ("no published lesson is edited to meet the rubric"), roadmap row 13672 ("no lesson rewritten"), and B4's own "no separate large migration" |
| Reordering a lesson's teaching sequence, new figures, experiments or exercises | **No**: decision 44 allows sequence changes only in the pilots; the block excludes new material |

### 2.2 Baseline over the 127 lessons [heuristic]

Counts from scripts over the `.qmd` sources; they indicate where to look,
they are not findings.

| Signal | Count |
|---|---|
| Openings with a "this lesson shows/builds/derives" roadmap phrase | 39 lessons |
| Openings with a roadmap phrase and no question | 22 lessons (e.g. quantum 02/03/05/07, fluids 03/04/07, astrophysics 03/05/07) |
| Openings with neither a question mark nor a motivation cue | 42 (overstates: quantum/02 opens with a vivid puzzle and no "?") |
| Code excerpts | 1,950; 1,572 are whole functions or classes (median 19 lines; 244 of 40 lines or more) |
| Whole `draw_*` listings (the rule says: link them) | 195 in 90 lessons |
| Elided short functions (under 25 lines) | 7 in 5 lessons (M1 three, M2, agents-llm/02, MAT6, mechanics/09) |
| `\qquad` equation pairs (the rule says: `equation-pair`) | 134 in 76 lessons; 2 lessons use `equation-pair` |
| Lessons without exercises | 0 |
| Lessons with no sentence that refers to another lesson | 49 (agents-llm 13, astrophysics 7, thermodynamics 6) |
| Repeated stock sentences | e.g. "The build does not run it, so the commands are marked." (17 lessons), "Each one names what goes wrong when it does not hold." (16), "The model and the program rest on these assumptions." (15) |
| Defensive negatives ("says nothing about", "does not show/say/prove", "nothing here is") | 58 + 89 + 47 occurrences in about 40–50 lessons each |

Two readings follow. The "pointless elisions in short functions" problem is
small (7 cases); the larger code question is the opposite one, long whole
listings and drawing code that teach no physics. And the mechanical,
repetitive tone has a measurable core: copied sentences and defensive
negatives, the fault "needlessly defensive wording" of the voice guide.

Already revised under the principles [fact]: mechanics 01, 03, 05 and
electromagnetism 07 (teaching redesign); mechanics 02, 04 (voice only);
materials 05, waves 09, fluids 05, agents-llm 01, lean 01 (code display);
18 lessons written new under the skill (mechanics 21–26, agents-llm 21–28,
electromagnetism 10–12, lean 06). They are assessed too; even the pilots
show leftovers (M1 and M3 keep `\qquad` pairs; M3 shows four whole
`draw_*` listings because the link form came later).

### 2.3 What protects the science during a revision [fact]

- The built-site check re-runs every experiment and compares figures byte
  for byte and numbers at the shown precision.
- No hand-typed number is allowed in prose or alt text (format 2; the four
  format-1 lessons agents-llm 02–04 and mechanics 09 are not covered).
- Any changed or removed claim text (603 claim spans) raises the change to
  Level 3 automatically.
- Exact code selections must match the source.
- **Not protected mechanically:** the meaning of sentences around a claim;
  a scope limit lost while removing defensive wording (overclaiming); the
  kind of a result (prediction, simulation, measurement) blurred when text
  moves; stale "the previous lesson" statements; introduction sentences.
  The diff of executed outputs is not a committed check (F115 recorded it
  per pull request).

### 2.4 Proposed structure [judgement]

One Issue, in parts, each lesson read once for the assessment.

| Part | Content | Level | Lessons changed |
|---|---|---|---|
| 0. Plan | The fixed rubric: the three rubric tables of the authoring guide, the book items (terminology, references, figures, progression, links to neighbours), and the signals of 2.2 as evidence only, never as automatic findings. Every item: weakness, evidence, action, what must not change. No score. | 3 (planning files) | none |
| A. Assessment | One record per lesson, in reading order, per course. Read by one reviewer with the whole course in view, so transitions are judged in the same reading. | 1 | none |
| Triage | You decide per course: correct, leave, or escalate. Escalate = a change of the teaching sequence or new content, which becomes its own scoped Issue (as F169 was). | — | none |
| B. Corrections | Batches of 4 to 6 lessons of one course per pull request. Prose, openings, transitions, `equation-pair`, display-only code changes. Claim spans, equations, values, outputs untouched, so Level 2 and the targeted tier; the executed-output diff recorded in each pull request; an introduction sentence that stops holding corrected in the same pull request. | 2 | only those with accepted findings |
| C. Book read | A short last pass over the transitions between courses, after the corrections, the final layout (F127 part 2) and the last introductions (F163 part 2). | 2 | few |

Order of courses: mechanics M6–M20 first (the foundation; most equation
pairs and drawing listings), then thermodynamics, waves, electromagnetism,
fluids, quantum, astrophysics, materials, Lean, the older agents-llm
lessons, and the recent Part B lessons last.

Guard rails that keep your constraints: a lesson without an accepted
finding is not touched; no template of sections is imposed (the authoring
guide already says no lesson is rewritten to match another); every
correction names its finding; anything that would change a claim, an
equation, a value or a registration is not a correction of this feature.

### 2.5 Cost [fact for the measurements, judgement for the estimate]

Measured: a targeted verification takes about 38 minutes locally (mean of
172 runs); the earlier single-lesson voice revisions needed 1 to 7 review
rounds, the five-lesson code-display batch 1 round. If 60 to 80 lessons
get corrections, that is 12 to 18 batches. With one heavy verification at
a time, expect one batch per working day: three to four weeks for part B,
after about a week for the plan and the assessment.

## 3. Unfinished roadmap features [fact unless marked]

All 116 core curriculum slots are filled; 127 lessons, exactly the
capacity limit. Corrections to what I told you earlier: F155 (Issue 619)
is closed complete since 2026-11-29, and Issue 647 has no work left but is
still open.

| Item | Issue | State | Size | Needed for 1.0? [judgement] |
|---|---|---|---|---|
| F151 Scientific Agent Testbench | 667 | All merged; final pin pull request 704 in CI and review; then your approval | S | Yes |
| Second blind run | 699 | Pull request 701 reviewed clean (round 3), CI running; then your approval, the lot, the run **before 2026-12-15** | S | Yes (registered) |
| Loudspeaker measurement | 691 | Bench measurement **before 2026-12-15**; then dataset | S | Optional (bonus) |
| LED measurement | 633 | Measured; dataset, licence confirmation, close | S | Yes |
| Blind run 1, part 3 | 644 | Dataset, Zenodo, report | S–M | Yes |
| Machine-dependent test | 702 | Not started; approach is your decision | S–M | Yes (green CI must not depend on the runner) |
| F163 introductions batch 4, part 2 | 674 | Benchmarking introduction (after F151); re-read of the law-discovery introduction | S | Yes |
| D2a, D2b, D3a, D3b documentation | 676 | D1 merged; its ADR 020 addendum awaits your acceptance; rest not started | L | Yes |
| F127 part 2 | 675 | Supporting pages; your visual acceptance at three widths | M | Yes |
| F160 book review (extended) | none | Not started | L | Yes |
| F112 curriculum completion audit | 151 | Not started; the Issue body still says 115 slots and must be aligned first. It is the only document-defined "complete" gate | M | Yes |
| MVP release leftovers | none | Tag and release never made; screen-reader audit and two "human" rows open; two follow-up Issues never filed; Ubuntu cold-start reproduction open | S–M | Fold into the 1.0 release |
| Review follow-ups | 672, 673, 681, 682 | Minor; 681 looks closable (its rewording is in the plan) | S each | Close or fix |
| Issue 647 | 647 | No work left | — | Close |
| F129 conceptual-diagram pilot | none | Not started; probably overtaken by F116, F164, F170, but no document retires it | S–M | Decide: retire |
| F177, F178 lesson interactions | none | Conditional on your choice | M each | No (after 1.0) |
| F128 interactive pendulum | none | Parked by you 2026-11-15 | M | No |
| F97, F110 extension lessons (AI8, R5) | none | Optional; each would exceed the 127-lesson capacity | M each | No |
| F113 shards, F121 incremental main, F179 / 385 reuse of passed groups | 150, —, 385 | Paused / not approved / parked | L | No |
| Dependabot | PR 700 | CI green, unreviewed | S | Your choice |

Stale in the roadmap (shown open, in fact done or retired): the Part B
slot table ("99 of 116"), F140, F22, F116, F13, F14, F139, F141–F150,
F152–F155, F159, F161, F162, F164–F176, F124–F126. D2 removes this class
of error.

## 4. Documentation: D2/D3 with a reduction goal

### 4.1 Where the volume is [fact]

- Hand-maintained today: about 34,300 lines (top-level `docs/`, README,
  AGENTS, the ADR status sections; not counted: datasets, plans, skills,
  product registrations, change requests).
- `docs/roadmap.md`: 13,818 lines, of which about 12,100 (88 %) are
  history: nine "State at" snapshots (1,353 lines) and 9,209 lines of
  blocks of delivered features.
- The same fact in many files: the build budget in 11, "45 minutes" in 18,
  the lesson count in 11 (and the stale "110 lessons" in 15), the triage
  rule in 10. The recent change of one CI limit had to be edited into five
  documents.
- `docs/products.md` (2,088 lines) is now the conflict hotspot: 8 of the
  last 10 merges touched it; lines 801–2088 are dated delivery records.

### 4.2 Proposal per file [judgement]

| File | Action | Lines before → after |
|---|---|---|
| roadmap.md | D2 as planned: current state only; one heading line per delivered feature; full blocks only for open features. **Addition 1:** the six dropped or retired blocks and the closing sections no longer in force also go to history | 13,818 → about 1,800 |
| docs/roadmap-history/ (new) | Verbatim copies with source commit and line range; never corrected afterwards | about 12,000, not maintained |
| PROJECT_REQUIREMENTS.md | As planned: decision log untouched; "Rules in force" and an open-questions table added | about 2,750 |
| architecture.md | As planned: the state snapshot archived. **Addition 2:** the three verification sections (490 lines) reduced to the invariants with pointers to `process.md` and ADR 017. Every boundary, interface, invariant and cited section title stays | 3,546 → about 2,750 |
| products.md | **Addition 3:** keep the instrument contract, the starter and its pin, and about 30 lines of current state per product; move the decision records and dated part records unchanged to `docs/products-history/` | 2,088 → about 400 |
| ADR status sections | One fixed status line with the acceptance date; numbers live only in `process.md`; the accumulated notes stay as frozen history inside each ADR | 1,282 maintained → about 50 |
| release-readiness, verification-audit, incremental-main-evidence | Keep (tests read them); a one-line header "record as of <date>" instead of correcting old numbers | +3 |
| development, workflow, repository-setup, AGENTS, project-map | Not shrunk: they are owned by the template and local cuts would conflict at every template sync. Factual fixes of D3 only | — |
| authoring, editorial-voice, teaching skill | D3 corrections only, plus the F160 alignment of section 2 | — |

Result: about 22,000 lines with D2/D3 exactly as planned (−36 %); about
19,000 with the three additions (−45 %).

Never lost: every ADR decision and addendum; requirements decisions 1–44;
the change requests; the dated owner decisions (those in force are cited
from the current state with date and link); every feature heading; the
registrations. Rule: move first, then correct only what stays current.

### 4.3 Points that need your word

- The three additions widen the plan you closed on 2026-12-05 ("no further
  scope expansion"); they need a dated decision on Issue 676.
- History moved out of the protected roadmap becomes Level 1, editable
  without you. Protecting the history folders needs one line in the
  guardrails file (Level 3). Recommended.
- The plan is stale in one place: the CI limit of job `code` is 60 minutes
  since pull request 695.

## 5. Proposed definition of PBC 1.0 [judgement, for your decision]

1.0 is declared when: (1) F112 has run and declares the curriculum
complete; (2) F160 is closed, every lesson assessed and every accepted
finding corrected; (3) F127 part 2 has your visual acceptance; (4) the
documentation shows one current state (D2, D3); (5) CI on `main` is green
without a rerun (Issue 702 solved); (6) the measured datasets are
published with a DOI; (7) the accessibility audit of the MVP is completed;
(8) a tag `v1.0.0`, a release note and the DOI policy (open question 7 of
the requirements) exist. Not part of 1.0: F177, F178, F128, F97, F110,
F113, F121, F179.

## 6. Proposed sequence [judgement]

Durations are estimates under the rule of one heavy verification at a
time; they are not commitments.

| Step | Work | Why here |
|---|---|---|
| 1. Until 2026-12-15 | Pull requests 701 and 704 approved and merged; second blind run (699); loudspeaker (691) | The only hard date |
| 2. Right after | Close F151 and Issue 647; F163 part 2; datasets and Zenodo (633, 644, 699, 691); Issue 702 | F163 part 2 waits only for F151; the datasets close the hardware work and end the edits of `products.md` |
| 3. One planning cycle | D2a, then D2b **with the F160 extension in the same change request**: decisions 43/44 amended, the F160 block rewritten, the definition of 1.0 recorded, F129 retired | One cycle instead of two on the same protected files; quiet window on roadmap and requirements |
| 4. Beside step 3 | F160 part 0 (plan) and part A (assessment): reading only, no lesson edited; F127 part 2 | Reading conflicts with nothing |
| 5. After your triage | F160 part B, the correction batches per course; D3a (with the `products.md` split) and D3b beside it, since they touch other files | The long step: three to four weeks |
| 6. After the batches | F160 part C; F112 (the completion audit, with its sampled reproductions and the screen-reader pass) | F112 should audit the final text |
| 7. Release | MVP leftovers, tag, release note, DOI | — |

## 7. Decisions asked from you

1. F160 extended as in section 2.4, replacing B4's "no separate large
   migration", with the condition that every change still needs an
   accepted finding?
2. Changes of a lesson's teaching sequence and new content: always a
   separate scoped Issue (recommended), or allowed inside F160?
3. The F160 extension in the same planning cycle as D2b (recommended)?
4. Batch size 4 to 6 lessons per course, and do you want to see rendered
   pages per batch or per course?
5. The three documentation additions of section 4.2, and protection of
   the history folders?
6. The definition of 1.0 in section 5, and which items you move in or out
   (the loudspeaker dataset, the extension lessons, F177/F178)?
7. F129: retire?
8. Should the executed-output diff become a committed check for lesson
   revisions (Level 3, touches the verification configuration), or stay a
   recorded step per pull request (recommended for now)?

## 8. Not verified

- Time per review round is not recorded anywhere; "about two hours" is
  this session's experience.
- The opening and transition counts are heuristics; the assessment will
  differ.
- Whether the capstone pages MD10 and AE7 render correctly in the F127
  capstone template was not inspected.
- Whether you have defined 1.0 anywhere outside the repository.

---

# Part 2. The plan after the owner's decisions of 2026-12-09

The decisions are recorded on Issue 676 (comment 7554878624). Where they
differ from part 1, this part holds.

## 9. What changed against the proposal

- **F160** also covers restructuring: existing figures, experiments,
  explanations and derivations may move, the order may improve, conceptual
  bridges may be added, with the science and the results unchanged. Only
  new experiments, models, lessons, registration changes and changed
  claims are scoped apart. The "escalate" outcome of the triage is
  therefore rare.
- **Skills of F160:** `pbc-physics-teaching` for every lesson,
  `pbc-scientific-visualization` where a figure is assessed or moved.
- **Batches:** 4 to 10 lessons per pull request, by complexity.
- **Acceptance by the owner:** per course or method path (12 moments:
  eight courses, four method paths), not per batch.
- **The diff of executed outputs:** required and recorded in every
  revision pull request; no new gate.
- **Documentation:** the three additions and the protection of the
  history folders are in.
- **1.0:** the eight criteria, plus every lesson assessed, every lesson
  with a fitting introduction, all four products usable. The loudspeaker
  and a negative or inconclusive outcome block nothing.

A consequence of decision 2 to keep in view: a lesson whose sections move
is a larger diff than a prose correction, and the review must check that
no claim span, equation, value or output changed. The recorded
executed-output diff is what shows it; a moved claim span whose text is
unchanged does not raise the level, a changed one does (Level 3).

## 10. F129: the check for the retirement

F129 kept two goals after its figure pilot moved to F170.

| Goal of F129 | Covered elsewhere? |
|---|---|
| The owner's decision on how the skills reach the authoring | **Yes.** `AGENTS.md` ("Visual deliverables and skills") and `.agents/skills/README.md` make the diagram skill required whenever a conceptual diagram is produced, and the planner, implementer and reviewer duties are fixed (ADR 019, ADR 023). |
| Whether the Diagram Design guidance improves real material, at what cost | **In practice, not as a pilot.** Eleven merged features selected `diagram-design` in their plans (the atlas and home pages, the route diagram, and the Part B paths 1 to 4), each reviewed against the rendered result. No before-and-after redraw of one existing mechanics diagram with a cost record was made. |
| The scientific-figure pilot | **Yes**, F170 (closed complete). |

Proposed reason to record: the question the pilot was to answer (should
the guidance reach the lessons) was decided and applied in eleven
features; and the extended F160 assesses every existing diagram under the
visualization and diagram guidance, which is a wider test than one
redraw. The one thing not produced is the formal before-and-after record
of a single diagram. If that record matters to you, F160 can keep it for
the first diagram it changes; otherwise F129 is retired in the planning
cycle with this reason.

## 11. The remaining work in order

| Phase | Work | Owner's part |
|---|---|---|
| **A. Until 2026-12-15** | Pull request 701 (second blind run) and 704 (final pin); the lot, the box, the blind run (699); the loudspeaker (691) | Approve and merge 701 and 704; draw the lot and build the box outside the repository; the bench sessions |
| **B. Closing the hardware and capstone work** | F151 closed; Issue 647 closed; F163 part 2; the datasets with DOI (633, 644, 699, 691); Issue 702 | Zenodo uploads; the approach for 702 |
| **C. The planning cycle** | D2a (history copies, status words), then D2b with the F160 extension, the definition of 1.0, F129 retired, Issue 151 (F112) aligned | The change request assessed; the Grill session; approval of the planning |
| **D. Assessment** | F160 plan and the assessment of all 127 lessons; F127 part 2 | Triage per course; visual acceptance of F127 |
| **E. Corrections** | F160 batches per course; D3a (with the `products.md` split) and D3b | Acceptance per course or path; approvals of Level 3 parts |
| **F. Closing** | F160 book read; F112; the MVP leftovers; tag, release note, DOI policy | The accessibility audit; the release |

## 12. What can safely run in parallel

The limit is not the files alone: one heavy local verification at a time
(your rule), and one writer per worktree. Reading, planning text and CI
do not count as heavy local runs.

| Work | Can run beside | Must not run beside | Reason |
|---|---|---|---|
| Bench sessions (699, 691) | Everything | — | Your time and the device, no repository edits during a run |
| F151 final pin (704) | Everything | — | Three small files |
| F163 part 2 | Datasets, D2a, F160 assessment | F160 corrections of the same method path | It writes introductions the corrections may have to adjust |
| Datasets (633, 644, 699, 691) | F163 part 2, D2a, D2b, F160 assessment | D3a | They edit `docs/products.md`, which D3a splits |
| Issue 702 | Everything except a change of the same test file | — | Isolated; it removes the reruns for everything after it |
| D2a | F163 part 2, datasets, F160 assessment | A pull request that amends an ADR | It touches every ADR status line |
| D2b + F160 extension (the cycle) | F160 assessment as reading, datasets | Any other change of roadmap, requirements or `docs/changes`; F127 part 2's merge | A planning cycle needs these files quiet; F127 rebases on it |
| F160 assessment (reading only) | Everything | — | Changes no lesson; its records are Level 1 files |
| F127 part 2 | F160 assessment, datasets | F160 correction batches | Shared CSS means a full run in CI; the corrections should see the final layout |
| F160 correction batches | D3a, D3b, datasets; two batches of **different** courses may be prepared in parallel worktrees | Each other's verification (queued one at a time); F127 part 2 | Disjoint lesson files; the verification queue is the bottleneck |
| D3a (with the products split) | F160 batches | Datasets and any Discovery Lab pull request | Needs `docs/products.md` quiet |
| D3b | F160 batches | A change of the teaching skill by F160's plan | Both touch protected guidance |
| F112 | F160 book read | F160 correction batches | It audits the final text and reproductions |

Two practical consequences:

1. **The F160 assessment can start as soon as the rubric is agreed**, in
   parallel with phases B and C, because it only reads. The formal
   extension (phase C) must be approved before the first correction
   merges, not before the first lesson is read. This is the largest gain
   in calendar time.
2. **The verification queue decides the length of phase E.** With 4 to 10
   lessons per pull request and perhaps 60 to 80 lessons changed, that is
   8 to 15 pull requests; D3a and D3b add two. Preparing batches in
   parallel worktrees keeps the queue filled, so about one pull request
   per working day is realistic: three weeks, estimated, not measured.

## 13. Scope closed

No new large feature enters outside this list. An idea that comes up
during the work is noted for after 1.0 and not started.
