# Roadmap history: Phase 9 — Part B: method paths that end in local scientific products (change cycle `part-b-scientific-products-and-research`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 10051 to 11261.
## Phase 9 — Part B: method paths that end in local scientific products (change cycle `part-b-scientific-products-and-research`)

Every feature in this phase comes from
`docs/changes/part-b-scientific-products-and-research.md` (2026-11-01) and
the requirements re-approved with it on 2026-11-01 (decision 42 and the
amendments of decisions 23, 25, 26, 28, and 31), with ADR 022 as their
decision record. The B-codes (B1.1 to B4.C) are the change request's
temporary references; the labels (SA, MD, AE, RR) are ADR 022's proposal,
approved with F136. What the features inherit without repeating it: the
invariants of `docs/architecture.md` (I24, I27, and I28 restated and I33
and I34 added by this cycle), the lesson model and the agent rules of the
earlier phases (the ADR 004 harness, replay, the discovery protocol, the
hidden truth unreachable), the risk levels of ADR 020, the verification
tiers of ADR 017 decision 7, the rendered review of ADR 018 decision 6,
and the skills contract of ADR 019.

Rules of this phase:

- **Stages and order.** Stage A is this planning and F136. Stage B is F137
  (first), then F138, then F139 and F140's desk spike (no purchase),
  which informs the owner's decisions on questions 17 and 18; F140's
  physical pilot starts only after those decisions; F137 and F138 are the only common
  prerequisites of the path features. Stage C delivers Path 1 (F141 to
  F144, then the capstone F145), then Path 2 (F146, F147, then F148).
  Stage D delivers Path 3 (F149, F150, then F151) and Path 4 (F152, F153,
  F154, then F155); F152 may start beside Stage C, since literature work
  is independent. F153 starts only after F150 merged and is never in
  flight with it: F150 is the only feature that changes
  `pbc.agents.review_lab`, and F153 uses the extended lab as it is. Issues are created just in time in this dependency
  order, and a slot is not a feature.

  *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Those decisions are taken:
  questions 17 and 18 are decided on #508 on 2026-11-13: the Analog Discovery 3 Pro Bundle, at most EUR 1,000; F140's physical pilot starts when the owner confirms that the device is available.
- **The capacity gate.** No lesson feature of any phase takes the number
  of published lessons past 110 before the owner's next capacity decision
  on #278 (with #150), the bound of the owner's decision of 2026-10-24,
  kept by the decision of 2026-11-04 (#373) that raised the `build`
  timeout from 90 to 120 minutes for up to 110 lessons (corrected by the
  change cycle `teaching-by-construction`, Appendix A1; that decision is
  now requirements question 23, "State at the change cycle
  `teaching-by-construction`").
  Phase 9 adds 17 lesson pages (13 taught lessons and the four capstone
  pages); the 17 extended lessons add none. The projection for the
  complete curriculum is in `docs/architecture.md`, "Assumptions and
  risks".

  *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound is 127 lessons
  in place of 110, the lessons needed to complete the planned
  curriculum, with the `build` timeout at 150 minutes (requirements
  question 23, Issue #543; the derivation and the measured runs in
  `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes").
- **Lessons stay lessons.** Every new or extended lesson is substantive
  and self-contained at its declared prerequisites: the physical argument,
  worked examples, runnable code, interpreted figures, exercises, and
  independent scientific review by a different model, in format 2; a
  README, an installation guide, or an external tutorial never replaces
  them. Each lesson declares the physics, mathematics, and code it needs
  as prerequisites of published lessons, validated as a graph; the
  recommended path order is never a prerequisite. A lesson in a new slot
  lives in `agents-llm` with the primary course its Issue names (question
  20; the defaults are in each block).
- **Extending a published lesson** is new dependent work under the
  extending feature: it adds sections, exercises, experiments, and tests
  to the lesson, keeps its address, identifier, strand, order, and course,
  and never rewrites the delivered feature's history. Changing or removing
  a published claim is the "changed scientific claim" trigger of ADR 020
  (Level 3). Until the extension merges, the lesson shows its own title
  and outcomes; the slot's new outcome is claimed only after it.
- **Agents are optional, the route without a model is complete.** Every
  lesson and product has a deterministic scripted baseline and recorded
  replay traces; a live provider and a local open-weights model are
  optional behind the provider interface. Agent hypotheses stay apart from
  measured evidence and withheld truth, and numerical claims are
  recomputed by the build.
- **Products** (ADR 022 decision 5 to 7). Each capstone is a usable local
  application, not a notebook with a product name: an end-to-end workflow,
  a thin local interface, a useful export, documented failures, a
  reproducible installation, a product brief, scientific acceptance
  criteria, example inputs, a local run command, a reference workflow, an
  assessment rubric, the manual route, the guided ACT route, and a
  version-pinned starter; its page names which lesson outcomes each
  product feature exercises. CI verifies the offline simulator route only;
  live hardware, models, heavy evaluations, and optional integrations are
  evidenced separately in the completion record and never weaken a check.
  Shared components are extracted only when two products actually use
  them.
- **Pilots and integrations.** Every pilot (F137, F138's slice, F139,
  F140) has explicit compute and time limits in its plan and ends in a go
  or no-go recommendation with its evidence, its dependency and runtime
  cost, and the simplest viable implementation; exhausting the limit ends
  it with an honest partial result and a decision, never automatic
  expansion. An integration of an external repository (PySR, PySINDy,
  PaperQA, Bluesky, Bluesky Adaptive, QCoDeS, Jobflow, Aviary, and the
  others of the change request's section 10) is chosen only by a feature
  with recorded evidence, pinned, licence-checked, attributed, and in an
  optional dependency group; it gets its own comparison (pilot 2 for the
  discovery engines, pilot 4 for literature retrieval) inside that
  feature, and engines that solve different tasks are never put on one
  leaderboard. The optional solver-optimisation exercise (pilot 5) has no
  feature until the owner asks for one and blocks nothing.
- **Hardware** (requirements decision 42, ADR 022, I34). Optional, local,
  low-voltage, bounded to the first two capstones, and called demonstrated
  only after F140's physical pilot; no purchase is made by any feature
  without the owner's decision on questions 17 and 18.

  *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* That decision is taken:
  questions 17 and 18 are decided on #508 on 2026-11-13: the Analog Discovery 3 Pro Bundle, at most EUR 1,000; F140's physical pilot starts when the owner confirms that the device is available. No feature buys the device without it.
- **Verification tier.** A feature that changes the curriculum file,
  `pbc.authoring`, or other shared inputs is a full run; a feature that
  changes a lesson's front matter fields of the path and the headers is
  at least a run with a base (`--base`); otherwise the targeted run
  decides (AGENTS.md, "Definition of Done").

### F136 — Part B curriculum migration: four method paths, 34 core slots with product capstones, extension slots, and the published lessons re-slotted

**Source.** Change request sections 3, 6, 7, 8 (Stage A), and 9
(planning acceptance 1, 2, and 5); requirements decision 42 and the
amendments of decisions 23, 25, and 26; ADR 022 decisions 1 to 4;
"State at the change cycle `part-b-scientific-products-and-research`"
(the inventory).

**Goal.** Make the declared curriculum, the generated pages, and the
tests express the four revised paths, 30 taught slots, four product
capstones, and the optional extensions consistently, with every published
address intact and no unfilled slot shown as published.

**User-visible outcome.** The Course Atlas, the path views, the lesson
headers, and Home show the four method paths under their new titles in
their new order; the published Part B lessons appear at their new
positions, the five optional extensions after each path's core and marked
as such, and the unfilled slots and the four product capstones as
planned.

**In scope.**
- `site/curriculum.yaml`: the four path titles of decision 42; the 34 core
  slots SA1 to SA9, MD1 to MD10, AE1 to AE7, RR1 to RR8 with the working
  titles of the change request's section 3 and their positions; the
  capstone slots SA9, MD10, AE7, RR8 of kind `product capstone`; the
  extension slots AI6 and AI8 (`reasoning`), D1, D3, D4, D5
  (`law-discovery`), and R5 (`autonomous-research`) with `extension:
  true`, after the core; the 26 retired labels removed. The owner
  approves the file (question 20).
- `pbc.authoring`: the `extension` key and the `product capstone` kind in
  the schema and the vocabularies; the path view, the atlas, the lesson
  header ("an optional extension of ..."), and Home's capstone choice and
  counts reading them; core and extension counted apart.
- Front matter only: `lesson.slot` of the seventeen moved lessons (AI0 to
  SA5, AI2 to SA2, AI3 to SA7, AI7 to SA8, D2 to MD1, D6 to MD2, D7 to
  MD3, D8 to MD4, D10 to MD5, D11 to MD6, D13 to MD7, D9 to MD8, D12 to
  MD9, EV2 to AE2, EV3 to AE3, R1 to RR4, AI4 to RR5).
- `site/atlas.yaml`: the retired labels replaced in the concepts' slot
  lists, one concept for each product capstone with its planned
  description, and the four sequence descriptions rewritten for the new
  outcomes with the owner's approval of the text; the four illustrations
  kept unless the owner asks otherwise.
- `tests/unit/test_curriculum.py` and the page tests: core counts 81, 34,
  1, and 116; the number of extension slots; the kinds; a retired label
  never present; the published-lesson and planned states. The test that
  compares the curriculum file with this roadmap reads the Part A and
  Lean rows of "Slot mapping (change cycle `final-curriculum`)" and the
  Part B rows of "Slot mapping (change cycle
  `part-b-scientific-products-and-research`)", whose rows begin with the
  label for that purpose.
- `docs/authoring.md`: the extension slot and the product capstone kind
  for authors.

**Out of scope.** Any lesson's text, code, results, or claims; new lesson
pages; the products; the illustrations; Part A and Lean slots.

**Dependencies.** F133 merged (pull request #351; the manifest's sequence
entries), F62, F64, F125; never in flight with F134 (Home's capstone
choice and `pbc.authoring`).

**Visual deliverables and skills.** Page and layout (the extension slots
set apart on the atlas and the path view by their placement after the
core rows under their own "Optional extension" wording or group label,
not by a fourth row mark, so that atlas rows keep only the three marks of
the requirements' Course atlas, measured-data lab, capstone, and Lean;
and the product capstones under the existing capstone mark; reusing the
existing components; ADR 022 decision 2). Skills: impeccable (a change of a major user-facing
surface's states), frontend-design. No figure or diagram.

**Acceptance criteria.**
1. The curriculum file declares 116 core slots (81, 34, 1) and seven
   extension slots; the curriculum test asserts both counts, the four
   capstones' kind, and that none of the 26 retired labels appears.
2. Every one of the twenty-two published Part B lessons fills the slot of
   the inventory (seventeen core, five extension); no address,
   identifier, strand, order, or course changes, shown by a test over the
   built site's lesson addresses against the base commit's.
3. The atlas, the path view, and the lesson headers show the core slots
   in teaching order, the extension slots after them under their own
   "Optional extension" wording or group label and with no fourth row
   mark,
   and every unfilled slot and the four product capstones as planned,
   never linked or counted; every published lesson stays reachable
   without scripts.
4. Every capstone slot of either kind is represented by exactly one
   concept; Home chooses a capstone only among published ones.
5. The four sequence descriptions match the new path outcomes and are
   approved by the owner on the Issue; no page holds a hand-written copy
   of the curriculum.
6. Each lesson reused as it is (D7 in MD3 against B2.3: operator choices,
   complexity, units, and withheld prediction; D8 in MD4 against B2.4:
   state selection, derivatives, and new trajectories; D13 in MD7 against
   B2.7) is checked against its slot's new outcome, part by part, with
   the lesson's sections or exercises named as evidence and the result
   recorded on the Issue. A part the lesson does not meet is not claimed:
   it is assigned by a planning correction to a named extending feature
   (F146 for MD3, F147 for MD4 and MD7), the inventory's action for that
   lesson becomes *extend*, and until that feature merges the lesson shows
   its own title and outcomes.
7. The full `./scripts/verify.sh` passes, run last.

**Risk.** High (Level 3 by trigger: the curriculum test's count
assertions change; a shared input, so a full run).

**Detailed implementation plan expected.** Yes.

### F137 — The capstone evidence contract and the final-evaluation pilot on one existing task

**Source.** Change request sections 4.2 and 10.1 (pilot 1, "first");
requirements decision 42 ("Evidence", "Pilots"), "Data and persistence"
(the evidence contract), "Security and privacy constraints" (isolation);
ADR 022 decision 6.

**Goal.** Prove on one existing simulated task that an evaluator-owned
record can tell a genuine result from a fabricated or stale one, before
any product depends on it, and record the minimal contract.

**In scope.** `pbc.evidence` with tests: the records of ADR 022 decision
6; the evaluator that recomputes correctness and resource use from the
records; candidate diagnostics stored apart and labelled unverified; the
frozen candidate by digest and a versioned final evaluation; claim links
with an evidence status. The pilot on one existing task of
`pbc.discovery` or `pbc.agents` (default: the agent-versus-baseline task
of EV3, or the design task of D9), reusing replay and the existing
judging, without changing any published lesson's output. The contract
written as a section of `docs/discovery-protocol.md` (or its own product
document, if the plan shows it is clearer, registered in
`docs/project-map.md`); the go or no-go decision record.

**Out of scope.** A product; a lesson page; a general provenance or
workflow platform; an external framework.

**Dependencies.** F65, F81, F20.

**Visual deliverables and skills.** None (a library and a document).
Skills: none (no visual deliverable).

**Acceptance criteria.**
1. A candidate that reports a high score it did not achieve fails the
   evaluation, shown by a test.
2. Changing a recorded artifact after evaluation invalidates the evidence
   that depends on it, and the invalidation is visible, shown by a test.
3. Invalid, missing, failed, and inconclusive outcomes stay visible in
   the record and the summary, never dropped from an aggregate.
4. A final evaluation is bound to the frozen candidate's digest and
   version; a change after it is recorded as a new development and
   evaluation cycle, shown by a test.
5. The contract states the isolation assumptions of the pilot task and
   that a digest establishes identity, not scientific truth.
6. The decision record gives go or no-go, the evidence, the cost, and the
   simplest viable implementation, within the plan's limits.
7. The targeted verification passes, run last.

**Risk.** Medium (Level 2: source, tests, a product document).

**Detailed implementation plan expected.** Yes, short, with the pilot's
compute and time limits.

### F138 — The instrument contract and the simulator vertical slice of the Autonomous Physics Lab

**Source.** Change request sections 3.1, 4, 5, 8 (Stage B), and 10.1
(the minimal simulator vertical slice); requirements decision 42
("Products", "Pilots"), "Security and privacy constraints" (local
instrument control), "Runtime and deployment constraints" (Part B
capstone products); ADR 022 decisions 5, 7, and 8; unresolved questions
19 and 21.

**Goal.** One simulated protocol of the Autonomous Physics Lab end to end
through the instrument contract, the evidence contract, a scripted
baseline, and a bounded agent route, with a report and a deterministic CI
fixture, so that every later product feature builds on a proven slice.

**In scope.** `pbc.instruments`: the contract, the safety envelope, the
simulated adapter over the RLC circuit of `pbc.electromagnetism` (EM5),
the recorded adapter over a declared dataset sample (the RLC data of EM8
when its gate grants it, or a synthetic sample declared as simulated),
and a fake live driver for tests only. `pbc.products.physics_lab`: the
frequency-response protocol, the scripted baseline, the bounded agent in
the ADR 004 harness with its replay traces at the product's one fixture
location `products/physics-lab/fixtures/` (ADR 022 decision 8, under ADR
002's replay-fixture conditions) and only allowlisted contract
operations as tools, records through `pbc.evidence`, the export of raw
data and a report. The thin local interface (question 21) and the
optional dependency group (question 19) chosen with evidence and
recorded. `products/physics-lab/` with the brief, one example input, and
the first starter skeleton, its pin declared `pending` (ADR 022 decision
5, bootstrap). The committed-artifact check extended to exempt
`products/<product>/fixtures/` and nothing more (I6). The starter checks
of ADR 022 decision 5: the current-tree check, and the at-pin check that
installs the pinned commit from the repository's own history without an
external fetch, skips a starter whose pin is `pending`, and names the
skip in its output; the CI workflow change it needs (a checkout with the
repository's history). The first pin bump, after this feature merged,
is recorded as the follow-up change that sets the pin to the merged
commit. The boundary test of I32 and I24 extended:
no build step, check, or CI job imports a driver, starts a product, or
contacts a model, an instrument, or the network.

**Out of scope.** The capstone page, the other protocols, live hardware
(F140), ACT (F139), the other products.

**Dependencies.** F137, F78 (the RLC model), F09 (the harness).

**Visual deliverables and skills.** Page and layout (the local interface,
outside the site); scientific figure (the frequency response in the
report). Skills: frontend-design (the local interface),
pbc-scientific-visualization (the report's figure).

**Acceptance criteria.**
1. The simulated protocol runs end to end from one documented command and
   exports raw data, a report, and an evidence record; a second run with
   the same seed produces the same results at displayed precision.
2. An out-of-envelope operation, a timeout, and a stop request are refused
   or honoured by the adapter layer whatever the caller, shown by tests
   with the fake driver that records every call (I34).
3. The agent route reaches the instrument only through allowlisted,
   validated operations, and replays deterministically in CI; the scripted
   baseline reaches the same protocol without a model.
4. Every run record names its execution mode; a recorded run is never
   labelled a new experiment, shown by a test.
5. The build and CI install no optional group and contact no model,
   instrument, or network, shown by the extended boundary test.
6. Questions 19 and 21 are settled in the decision record with the go or
   no-go of the slice, its cost, and its limits.
7. The replay traces of the product and the starter are committed only at
   `products/physics-lab/fixtures/` and hold no credential or provider
   request data; the committed-artifact check accepts them there and
   rejects the same file elsewhere, and a changed recorded tool result
   fails the replay, shown by tests (I6, ADR 022 decision 8).
8. The starter passes its tests against the current tree; the at-pin
   check exists and is wired into CI with the repository's history, a
   test shows it installing a pinned commit from that history and failing
   on a broken pin, and it skips this starter's `pending` pin with the
   skip named in its output and stated in the completion record; the
   first pin bump is recorded as the follow-up change.
9. The full `./scripts/verify.sh` passes, run last (a dependency file and
   shared code change).

**Risk.** High (Level 3 by trigger: `pyproject.toml` and `uv.lock`
change, and the CI workflow and the committed-artifact check change; the
instrument safety boundary).

**Detailed implementation plan expected.** Yes.

### F139 — The guided ACT route piloted on one real capstone feature, with the manual route verified

**Source.** Change request sections 1 and 4 (ACT and software-product
delivery), 8 (Stage B: "Pilot ACT on a small real capstone feature");
requirements decision 42 ("ACT and the manual route", "Pilots"),
"External integrations" (ACT); unresolved question 22.

**Goal.** Show that a learner can build one small real feature of the
Autonomous Physics Lab from its starter with a pinned, demonstrated ACT
revision and, separately, by the manual route, and measure what it costs,
before any workload is promised.

**In scope.** The pinned ACT revision and the commands a learner needs,
written in `products/physics-lab/`; the guided route and the manual route
for one feature of the starter (default: the transient-response protocol
skeleton, or input validation of the frequency-response protocol); a run
of each route recorded on the Issue with its time, its steps, and its
failures; the gaps ACT would need recorded as proposed work for ACT, not
made here; a learner-workload estimate for Path 1, labelled as an
estimate from one pilot.

**Out of scope.** Changes to ACT; a promise of workload for other paths;
the rest of the capstone.

**Dependencies.** F138.

**Visual deliverables and skills.** None. Skills: none (documentation and
a recorded pilot).

**Acceptance criteria.**
1. The guided route names a pinned ACT revision and only commands that
   the pilot ran successfully; no repository file of the build or checks
   depends on ACT.
2. The manual route reaches the same feature, passing the same starter
   tests, without ACT or a model account.
3. The pilot's record (time, steps, failures, gaps) is on the Issue, with
   a go or no-go for the guided route within the plan's limits.
4. The targeted verification passes, run last.

**Risk.** Medium (Level 2: documentation and starter files; a coding
agent runs only on the maintainer's machine under ADR 010).

**Detailed implementation plan expected.** Yes, short, with limits.

### F140 — One-instrument feasibility spike and physical pilot

*Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Questions 17 and 18 are
decided: the device is the Analog Discovery 3 Pro Bundle (DigiKey NL
471-060), with a maximum budget of EUR 1,000. The desk spike is
delivered (pull request #509). Recorded by Issue #543 on 2026-11-15 with
the owner's conditions of that day: the physical pilot starts only after
the owner confirms that the device is available; the current total price
including VAT, shipping, and the needed accessories is checked before
any purchase; the owner buys it, the project buys nothing. The desk
spike's budget proposal (EUR 500, or EUR 550 for the Pro Bundle) is
superseded history. The block below is kept as approved.

**Source.** Change request sections 5 and 10.1 (pilot 3); requirements
decision 42 ("Hardware", "Pilots"), the amendment of decision 28, the
non-goals' bounded exception, "Security and privacy constraints" (local
instrument control); unresolved questions 17 and 18.

**Goal.** Decide with evidence whether one low-voltage instrument (for
example Analog Discovery or Red Pitaya) can serve the first two products,
and if so add its live adapter behind the contract.

**In scope**, in this order within the one feature. *First, the desk
spike* (after F138 only; no purchase and no device): for each candidate
device, the supported operating systems and drivers, Python access,
acquisition and excitation limits, calibration needs, the equipment and
accessory bill of materials, total cost, realistic experiment duration,
and failure handling, from documentation and the fake driver; it ends in
a recommendation on which the owner decides questions 17 (device) and 18
(budget). *Then, only after those decisions, the physical pilot:* the
comparison of the minimal adapter with Bluesky and, where helpful,
QCoDeS on the frequency-response protocol with the chosen device:
physical operation, interruption, valid restart, state capture,
measurement identity. On a go: the live adapter in its optional group, the
captured traces of the pilot declared as a dataset with its card and
feasibility decision (ADR 007), a deterministic CI fixture from them (that
dataset sample under `data/samples/`, I6), and
the operating limits documented.

**Out of scope.** A purchase without the owner's decision; a second
device; thermal hardware or drones; mains voltage; automatic switching.

**Dependencies.** The desk spike: F138 only. The physical pilot and the
live adapter: the owner's decisions on questions 17 (device) and 18
(budget), taken on the desk spike's recommendation. If the owner decides
against a device, F140 ends after the spike with a no-go.

**Visual deliverables and skills.** Scientific figure (the measured
against the simulated response). Skills: pbc-scientific-visualization.

**Acceptance criteria.**
1. The desk spike's record answers every item of the spike with
   evidence, without a purchase, and gives a recommendation on questions
   17 and 18 with the cost and the simplest viable implementation, within
   the plan's limits; the physical pilot starts only after the owner's
   decisions on both are recorded on the Issue.
2. After the pilot, the decision record gives a go or no-go with its
   evidence and cost. On a go: a physical pilot run is recorded with device, calibration,
   configuration, timestamps, units, processing, and operating
   conditions; the envelope's refusal and the stop are shown on the real
   device and in tests with the fake driver; a security-focused review
   approves the envelope.
3. On a go: the captured trace passes the dataset gate before anything
   derived from it is published; the CI fixture replays it without the
   device.
4. On a no-go: the products stay complete without a live adapter, and no
   page or document claims hardware support.
5. The targeted verification passes, run last (the full run if a
   dependency file changes).

**Risk.** High (Level 3 by assessment: a physical device's safety
boundary; by trigger when a dependency file changes).

**Detailed implementation plan expected.** Yes, with limits.

### F141 — Path 1 foundations: from research question to experiment specification; building and verifying scientific simulation tools

**Source.** Change request section 3.1 (B1.1, B1.2), section 6 (AI0, AI1,
AI2); requirements decision 42; ADR 010 and ADR 022 decision 7; the
scope of the dropped F45.

**Goal.** SA1: define hypotheses, variables, observables, units, success
criteria, permitted actions, and stopping conditions before an experiment
runs. SA2: translate a physical model into tested numerical code, check
convergence, reference limits, units, and invariants, and verify a coding
agent's output.

**In scope.** SA1, a new lesson (default course: mechanics), with the
projectile experiment of AI0's lesson linked as the worked example and an
exercise that writes a specification the scripted route then executes.
SA2, an extension of the published lesson `verifying-scientific-code`
(mechanics/09): the model-to-code construction on a problem the course has
verified (default: the damped driven oscillator of M12), and the
verification of coding-agent output with the workflow, sandbox profile,
and review rubric F45 defined, an example transcript marked "not
verified" with the agent and date. The coding-agent workflow document and
the extension of the boundary test of I24, which F22 and the products'
guided route reuse.

**Out of scope.** Running a coding agent in CI or the build; instruments
(F142); a specific vendor.

**Dependencies.** F136, F46, F05, F68 (M12's damped driven oscillator, the
default SA2 model); the capacity gate.

**Visual deliverables and skills.** Scientific figures (convergence and
reference limits); a conceptual diagram (the specification's parts).
Skills: pbc-scientific-visualization, diagram-design.

**Acceptance criteria.**
1. Both lessons meet the lesson rule and the outcomes above, with
   prerequisites of published lessons.
2. The SA1 specification is executed by the scripted route in the build
   and rejected when it lacks a stopping condition or units, shown by a
   test.
3. SA2's reference solution passes its tests; the published claims of
   `verifying-scientific-code` are unchanged (or the feature is Level 3).
4. A test shows that CI and the build contain no coding-agent invocation
   and no credential; the security-focused review approves the sandbox
   profile.
5. The verification the targeted run reports passes, run last (at least
   `--base`).

**Risk.** High (Level 3 by assessment: the coding-agent boundary test of
I24 is extended).

**Detailed implementation plan expected.** Yes.

### F142 — Path 1: connecting simulators and instruments; measurement quality and multimodal observations

**Source.** Change request section 3.1 (B1.3, B1.4), section 6 (AI5,
AI6, AI8, D10); requirements decision 42 and the amendment of decision 26
(video inference as an exercise of B1.4).

**Goal.** SA3: a small common interface for configuration, excitation,
acquisition, units, validation, and instrument-state snapshots, with a
simulator adapter and an optional hardware adapter. SA4: calibration,
sampling, noise, clipping, and missing data; numerical measurements
connected to plots, diagrams, and selected image or video observations
with their uncertain interpretation made explicit.

**In scope.** SA3, a new lesson (default course: electromagnetism) built
on `pbc.instruments` as F138 delivered it, with the hardware adapter
explained and marked optional. SA4, a new lesson (default course:
electromagnetism or waves) on recorded and simulated measurements, with
the core video exercise (quantitative extraction from generated clips,
validation against the simulation, and the limits of frame and sample
rates) and a still-image observation; AI6's outcome (images, diagrams,
affordances, and counterfactual interpretation) carried by SA4's own
exercise; AI6's lesson and the noise part of D10's lesson linked as depth,
never as the coverage itself.

**Out of scope.** Live hardware results on the page; the optional video
extension F97; a new dataset without its gate.

**Dependencies.** F136, F138, F141, F96, F51; the capacity gate.

**Visual deliverables and skills.** Scientific figures; conceptual
diagrams (the interface's layers); generated clips under the rules of
F97's acceptance criteria. Skills: pbc-scientific-visualization,
diagram-design.

**Acceptance criteria.**
1. Both lessons meet the lesson rule and the outcomes above.
2. SA3's adapters pass the same contract tests; the page states that live
   hardware is optional and, until F140's go, not demonstrated.
3. SA4's video exercise is deterministic in the build, compares with the
   ground truth by a test, and loads its clips only on demand within the
   payload budget; uncertain interpretations are typed as such.
4. SA4 carries AI6's outcome as its own exercise: the learner reads a
   still image or diagram of a measurement set-up, states its physical
   affordances and a counterfactual ("what changes if ...") with the
   interpretation's uncertainty explicit, and checks the reading against
   the simulated measurement; the exercise does not rely on AI6's lesson,
   which is linked as depth.
5. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes.

### F143 — Path 1: a bounded experiment agent; adaptive and resumable measurement campaigns

**Source.** Change request section 3.1 (B1.5, B1.6; the path boundary
with B2.8), section 6 (AI0, AI5).

**Goal.** SA5: planning, validated tool calls, result inspection,
recovery, budgets, and stopping, compared with a scripted execution
route. SA6: sweeps, repeats, and local refinement of a known protocol;
suggestions linked to the measurements actually made; interruptions,
valid checkpoints, cleanup, and incomplete runs.

**In scope.** SA5, an extension of the published lesson `agent-experiment`
(agents-llm/01), whose projectile experiment stays as the introductory
exercise, with recovery, stopping, budgets, and the scripted comparison
added. SA6, a new lesson (default course: electromagnetism) on the
frequency-response protocol of F138 with a checkpoint and a valid resume
recorded through `pbc.evidence`; a classical adaptive baseline for local
refinement. The boundary with MD8 stated on both pages: SA6 refines a
known protocol, MD8 chooses an experiment between competing explanations.

**Out of scope.** Model discrimination (F147); live hardware.

**Dependencies.** F136, F137, F138, F142; the capacity gate.

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. Both lessons meet the lesson and agent rules and the outcomes above.
2. The agent's recovery and stopping are shown on a replayed trace with an
   injected tool failure; the scripted route reaches the same protocol.
3. An interrupted campaign resumes only from a valid checkpoint, and a
   resume from an invalid one is refused, shown by a test.
4. The published claims of `agent-experiment` are unchanged (or the
   feature is Level 3).
5. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes.

### F144 — Path 1: counterexamples, physical constraints, and falsification; traceable explanations and experiment reports

**Source.** Change request section 3.1 (B1.7, B1.8), section 6 (AI2,
AI3, AI7).

**Goal.** SA7: challenge conclusions and assumptions deliberately; use
dimensions, symmetries, limiting cases, and conservation to reject
plausible errors. SA8: link every quantitative claim to runs, data,
plots, assumptions, and uncertainty, and distinguish observed, computed,
and proposed statements.

**In scope.** SA7, an extension of the published lesson
`counterexample-hunter` (agents-llm/02) with the physical-constraint
checks and AI2's debugging cases linked. SA8, an extension of the
published lesson `interpretable-physics-explanations` (agents-llm/17)
with a report whose claims link to `pbc.evidence` records and carry an
evidence status.

**Out of scope.** Multi-agent review (F153); research reports (F154).

**Dependencies.** F136, F137, F141; the capacity gate does not apply (no
new page).

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. Both lessons meet the lesson and agent rules and the outcomes above.
2. Each constraint check rejects a deliberately wrong candidate in a
   test; each report claim resolves to a record or is marked.
3. The published claims of both lessons are unchanged (or the feature is
   Level 3).
4. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes, short.

### F145 — Capstone: the Autonomous Physics Lab

**Source.** Change request section 3.1 (B1.C and its capstone
requirements), sections 4 and 5; requirements decision 42 and use case
12; ADR 022.

**Goal.** A reusable local application that runs at least three distinct
experiment protocols on electronic circuits and signals, with independent
numerical checks and exportable evidence, and the capstone page SA9 that
teaches it.

**In scope.** `pbc.products.physics_lab` grown from F138's slice: the
frequency-response or resonance, the transient-response, and an
amplitude-dependent response of a bounded nonlinear example; campaign
planning and execution, invalid-measurement detection, sampling
refinement, comparison of repetitions, raw-data and report export; the
local interface for configuration, progress, results, and failures; the
instrument adapter separate from the models and the orchestration; manual
topology changes explicit. `products/physics-lab/` complete (brief,
criteria, example inputs, reference workflow, rubric, manual route,
guided route at the ACT revision of F139, starter). The capstone page in
`agents-llm` (kind `product capstone`), executing the simulator route,
naming the lesson outcomes each product feature exercises, and stating
the operating limits ("an educational and experimental tool, not a
certified laboratory instrument"). The live adapter only on F140's go.

**Out of scope.** Automatic rewiring; a second device; a hosted service;
any claim of physical operation without F140.

**Dependencies.** F138, F139, F141, F142, F143, F144; F140's go for the
live adapter only; the capacity gate.

**Visual deliverables and skills.** Page and layout (the capstone page;
the local interface); scientific figures. Skills: impeccable,
frontend-design, pbc-scientific-visualization.

**Acceptance criteria.**
1. A learner with the stated prerequisites installs the product from the
   documented command and completes the reference workflow on the
   simulator without hardware or a model account, shown by a fresh-clone
   run recorded on the Issue.
2. The three protocols are distinct in physics, not one demonstration
   with a parameter changed; each has an independent numerical check.
3. Invalid measurements are detected, refinement and repetition are
   recorded, and the export holds raw data, a report, and an evidence
   package with execution modes.
4. CI verifies the offline route from the replay traces at the product's
   fixture location and regenerated simulator inputs (I6, ADR 022
   decision 8); the starter's tests pass against the current tree, and
   at its pin once the pin is set: a new starter's `pending` pin is
   skipped by the at-pin check with the skip named and stated in the
   completion record, and its first pin bump is recorded as the follow-up
   change (ADR 022 decision 5).
5. The page meets the lesson rule, names the outcomes each feature
   exercises, and states the limits; live support is claimed only after
   F140's go and its recorded pilot.
6. The verification the targeted run reports passes, run last (the full
   run where a dependency file or shared code changes).

**Risk.** High (scope; Level 2 by its paths, Level 3 by trigger when a
dependency file changes).

**Detailed implementation plan expected.** Yes; likely several Issues
(the product, then the page).

### F146 — Path 2: unknown systems and competing models; system identification; noise, uncertainty, and identifiability

**Source.** Change request section 3.2 (B2.1, B2.2, B2.3, B2.5), section 6
(D1, D2, D5, D6, D7, D10); the enhancement of D6 delivered by F23; F136's
outcome check (Issue #370) for B2.3.

**Note of the change cycle `teaching-by-construction` (2026-11-13).** The
roadmap correction of #370 (Appendix A1) extended this feature's scope by
MD3 (B2.3, extending D7's lesson `symbolic-regression`: operator choices,
criterion 6). The title names the original three outcomes and is kept so
that the feature ID and any Issue title stay stable; MD3 is part of the
feature all the same.

**Goal.** MD1: system boundaries, accessible variables, candidate
structures, and priors, comparing knowledge-informed and restricted-prior
conditions. MD2: known model structures fitted in time and frequency
domains, with residuals and parameter sensitivity. MD5: uncertainty,
parameter correlations, noise sensitivity, and observationally
equivalent explanations.

**In scope.** Extensions of the published lessons
`prior-knowledge-in-discovery` (MD1: competing models and system
boundaries), `inverse-physics` (MD2: frequency-domain identification on
the RLC circuit beside the existing mechanics case), and
`discovery-under-noise` (MD5: identifiability and observationally
equivalent explanations, reusing `pbc.data.inverse`), and
`symbolic-regression` (MD3: operator choices, the part of B2.3 that F136's
outcome check found unmet; the grammar of its power laws varied and the
effect on what the search finds shown). MD1 carries the
core outcomes of D1 and D5 as its own exercises: a black-box force-law
exercise outside electronics (a mechanical force law probed through
controlled inputs, its functional form recovered with the transparent
grammar of MD3's lesson and tested on withheld probes) and an unknown
simulated world whose truth is withheld from the agent. D1's and D5's
lessons and the noisy-trajectory lesson are linked as depth, never as the
coverage itself.

**Out of scope.** New pages; external discovery engines without a chosen
integration.

**Dependencies.** F136, F98, F23, F78 (EM5's RLC model).

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. The four lessons meet the lesson and agent rules and the outcomes
   above.
2. MD2 recovers synthetic parameters in both domains within tolerance and
   reports a non-identifiable case as such; MD5 shows two observationally
   equivalent explanations that the data cannot separate.
3. MD1 contains a black-box force-law exercise on a system outside
   electronics, in which the learner or the agent probes an unknown force
   law through controlled inputs, recovers its functional form, and
   predicts withheld probes, with the answer recomputed by the build; and
   an exercise on an unknown simulated world whose truth is unreachable by
   the agent's tools, shown by a test (I27). Neither depends on D1's or
   D5's lesson, which are linked as depth.
4. The published claims of the four lessons are unchanged (or the
   feature is Level 3).
5. The verification the targeted run reports passes, run last.
6. MD3's lesson investigates operator choices: at least two grammars of
   the transparent search compared on the same data, with what each finds
   and why (F136's outcome check, planning correction of #370); its other
   parts, complexity, units, and withheld prediction, stay as published.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes, short.

### F147 — Path 2: hidden variables and failures of known laws; active experimental design; generalisation across systems

**Source.** Change request section 3.2 (B2.4, B2.6, B2.8, B2.9; the path
boundary with B1.6), section 6 (D3, D8, D9, D11, D12); the enhancement of
D9 delivered by F20; F136's outcome check (Issue #370) for B2.4.

**Note of the change cycle `teaching-by-construction` (2026-11-13).** The
roadmap correction of #370 (Appendix A1) extended this feature's scope by
MD4 (B2.4, extending D8's lesson `discovering-differential-equations`:
state selection, criterion 7). The title names the original three
outcomes and is kept so that the feature ID and any Issue title stay
stable; MD4 is part of the feature all the same.

**Goal.** MD6: missing states, forces, or inadequate models diagnosed;
genuinely distinguishable extensions of a known law compared; unresolved
ambiguity stated. MD8: experiments chosen to discriminate models or
reduce uncertainty, comparing scripted, classical adaptive, LLM, and
hybrid strategies under equal budgets. MD9: interpolation, new
excitation, new parameters, new regimes, and structurally different
systems separated, with transfer failures reported.

**In scope.** Extensions of the published lessons `hidden-variables`
(MD6, carrying D3's outcome of challenging and extending a known law as
its own exercise, with D3's lesson linked as depth), `experimental-design-agent` (MD8, the
four strategies under one budget, scored by the evaluator of F137), and
`generalisation-to-unseen-systems` (MD9, with a structurally different
system and a thermal or other non-mechanical transfer case), and
`discovering-differential-equations` (MD4: state selection, the part of
B2.4 that F136's outcome check found unmet; a choice of state variables,
and a missing one detected).

**Out of scope.** New pages; the discovery capstone.

**Dependencies.** F136, F137, F98, F20.

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. The four lessons meet the lesson and agent rules and the outcomes
   above.
2. MD8's strategies are compared under equal budgets with the scores
   recomputed by the evaluator and their uncertainty over seeds.
3. MD9's held-out systems are never probed by the agent, shown by the
   trace, and at least one transfer failure is reported as a result.
4. MD6 carries D3's outcome as its own exercise: data that a known law
   fails to explain, at least two genuinely distinguishable extensions of
   that law compared on the same data and on a discriminating
   experiment, and the ambiguity that remains stated; it does not rely on
   D3's lesson, which is linked as depth.
5. The published claims of the four lessons are unchanged (or the
   feature is Level 3).
6. The verification the targeted run reports passes, run last.
7. MD4's lesson tests state selection: the equation search run on a state
   that lacks a variable the dynamics need, the failure detected, and the
   state that removes it named (F136's outcome check, planning correction
   of #370); its derivatives and new trajectories stay as published. MD7's
   lesson met every part of B2.7 in F136's check and needs no extension.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes, short.

### F148 — Capstone: the System Discovery Lab

**Source.** Change request section 3.2 (B2.C and its capstone
requirements), sections 4 and 5; requirements decision 42.

**Goal.** A local application that actively characterises unknown systems
from a bounded family and validates an identified model on withheld
experiments, and the capstone page MD10 that teaches it.

**In scope.** `pbc.products.discovery_lab`: a bounded family of several
circuit structures, coupled resonances, and at least one nonlinear case;
measurement selection, ranking of candidate explanations, parameter and
uncertainty estimation, prediction tests on withheld excitation signals
and conditions; an underdetermined case whose correct outcome is that
the measurements do not distinguish the models; the instrument contract
reused, with starter adapters for independent entry; a transfer exercise
outside electronics (default: a thermal system in simulation). The
learner material and the starter under `products/discovery-lab/`; the
capstone page. Symbolic, equation, and invariant discovery stay assessed
in their lessons, not forced onto the product.

**Out of scope.** Unrestricted circuit reconstruction or arbitrary law
discovery; thermal hardware before its own feasibility work.

**Dependencies.** F145 (the shared contract and adapters), F146, F147,
F137; F140's go for the live adapter only; the capacity gate.

**Visual deliverables and skills.** Page and layout; scientific figures.
Skills: impeccable, frontend-design, pbc-scientific-visualization.

**Acceptance criteria.**
1. As F145's criteria 1, 3, 4, 5, and 6, for this product.
2. The withheld experiments are never available to the candidate, shown
   by the trace and a test; predictions are scored by the evaluator.
3. The underdetermined case ends with "not distinguishable" and the
   evidence for it, never a forced choice.
4. The transfer exercise reports where the identification succeeds and
   fails outside electronics.

**Risk.** High (scope).

**Detailed implementation plan expected.** Yes; likely several Issues.

### F149 — Path 3: defining scientific quality; tasks and hidden test worlds; fair baselines and comparison protocols

**Source.** Change request section 3.3 (B3.1, B3.2, B3.3), section 6
(EV1 to EV4, AI6, D2, D5); the outcomes of the dropped F100.

**Goal.** AE1: separate metrics for correctness, reasoning, evidence,
completion, cost, and measurement efficiency, including conceptual and
physical-tool understanding. AE2: numerical, conceptual, diagram-based,
and interactive tasks with truth and evaluation cases withheld. AE3:
deterministic workflows, models without tools, and agents compared with
equivalent information and budgets, prior knowledge controlled.

**In scope.** AE1, a new lesson (default course: mechanics), carrying
F100's physical-tool and counterfactual outcomes on verified figures.
AE2, an extension of `interactive-discovery-benchmarks` with conceptual
and diagram-based tasks, carrying the B3.2 parts of AI6's outcome (image
and diagram tasks on affordances and counterfactual interpretation) and of
D5's outcome (an unknown simulated world with withheld truth) as its own
tasks, with AI6's and D5's lessons linked as depth. AE3, an extension of
`agent-versus-non-agent-baselines` with the prior-knowledge control of
D2's lesson.

**Out of scope.** Sealed evaluation (F150); the testbench.

**Dependencies.** F136, F137, F81, F96; the capacity gate.

**Visual deliverables and skills.** Scientific figures; diagram-based
task figures (verified figures, never artwork). Skills:
pbc-scientific-visualization, diagram-design.

**Acceptance criteria.**
1. The three lessons meet the lesson and agent rules and the outcomes
   above.
2. Every task's answer is recomputed by the build; withheld cases are
   unreachable by the agent's tools, shown by a test (I27).
3. Comparisons use equal information and budgets, stated on the page,
   with uncertainty over seeds and per-task results, never only one
   aggregate.
4. AE2's task set includes an image or diagram task on physical
   affordances and a counterfactual, and a task on an unknown simulated
   world whose truth and evaluation cases are withheld from the agent,
   each with its answer recomputed by the build; neither relies on AI6's
   or D5's lesson, which are linked as depth.
5. The published claims of the extended lessons are unchanged (or the
   feature is Level 3).
6. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes.

### F150 — Path 3: independent scoring and sealed evaluation; robustness and statistical uncertainty; failure analysis, reviewer evaluation, and regressions

**Source.** Change request section 3.3 (B3.4, B3.5, B3.6), sections 4.1
and 4.2, section 6 (EV4, EV5, AI4).

**Goal.** AE4: scores and resource use computed by the evaluator, a
candidate frozen before a final withheld evaluation, version-bound
evidence. AE5: repeated trials, perturbed observations, injected tool
failures, and quantified variation. AE6: reviewers tested on controlled
correct and incorrect cases, missed errors and false alarms classified,
ablations, evaluator overfitting and regressions detected.

**In scope.** Three new lessons (default course: mechanics) on
`pbc.evidence`; AE6 extends the fault coverage of the published review
lab (`pbc.agents.review_lab`, the correct and faulty integrators) with
repeated assessment, without changing AI4's published results. F150 is the
only Phase 9 feature that changes `pbc.agents.review_lab`; F153 depends on
it and is never in flight with it.

**Out of scope.** The testbench product.

**Dependencies.** F149, F137, F18; the capacity gate.

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. The three lessons meet the lesson and agent rules and the outcomes
   above.
2. AE4 shows a fabricated score failing and a final evaluation bound to a
   frozen candidate, from F137's tests.
3. AE5's variation and uncertainty come from recorded runs; costs and
   call counts are recorded from the runs that produced the fixtures,
   never measured in CI.
4. AE6 reports missed errors and false alarms of the reviewers on
   controlled cases, reproduced from frozen traces; the replay of the
   published `scientific-review` lesson is unchanged, shown by its tests.
5. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes.

### F151 — Capstone: the Scientific Agent Testbench

**Source.** Change request section 3.3 (B3.C and its paragraph),
sections 4 and 4.2; requirements decision 42.

**Goal.** A reusable comparison and diagnostic application with
reproducible evaluation reports, and the capstone page AE7.

**In scope.** `pbc.products.testbench`: evaluation of supplied agents and
of earlier products (default: the Autonomous Physics Lab's agent route)
on conceptual, diagram-interpretation, and executable experiment tasks;
non-agent baselines; failures, cost, sample efficiency, variation, and
per-task performance exposed; sealed final evaluation through
`pbc.evidence`; heavy live evaluations outside CI with committed fixtures
and replay for the deterministic checks. Learner material and starter
under `products/testbench/`; the capstone page.

**Out of scope.** A public leaderboard; a hosted service.

**Dependencies.** F149, F150, F145; the capacity gate.

**Visual deliverables and skills.** Page and layout; scientific figures.
Skills: impeccable, frontend-design, pbc-scientific-visualization.

**Acceptance criteria.**
1. As F145's criteria 1, 3, 4, 5, and 6, for this product, without
   hardware.
2. Every report shows per-task results, baselines, uncertainty, cost, and
   failures, never one aggregate alone; scores are evaluator-computed.
3. A regression between two versions of a candidate is detected from the
   records, shown by a test.

**Risk.** High (scope).

**Detailed implementation plan expected.** Yes; likely several Issues.

### F152 — Path 4: generating and selecting research ideas; from a question or publication to a research plan; literature, novelty, and evidence maps

**Source.** Change request section 3.4 (B4.1, B4.2, B4.3), section 6
(R2, R3), section 10 (pilot 4 if an integration is chosen).

**Goal.** RR1: several candidate questions compared for interest,
feasibility, resources, falsifiability, and contribution, with an idea
archive and no self-rating taken as evidence. RR2: a replication or
original investigation scoped, with hypotheses, baselines, budgets,
stopping conditions, withheld tests, and success criteria declared before
execution. RR3: verified sources compared, supporting, contradicting, and
insufficient evidence distinguished, claims linked to passages and
assumptions; a limited search never certifies novelty.

**In scope.** Three new lessons (default course: the course of each
lesson's worked example); RR3 on a small rights-cleared local corpus with
a simple retrieval baseline and passages verified, using the reference
register and the evidence map of F19; an optional retrieval integration
only with its own comparison (pilot 4).

**Out of scope.** Live retrieval in the build; an agent that writes a
citation.

**Dependencies.** F136, F19, F28; the capacity gate.

**Visual deliverables and skills.** Conceptual diagrams; scientific
figures where results are shown. Skills: diagram-design,
pbc-scientific-visualization.

**Acceptance criteria.**
1. The three lessons meet the lesson and agent rules and the outcomes
   above.
2. RR3's support, contradiction, and insufficiency labels are checked
   against annotated passages by a test; no live retrieval; proposed
   sources are logged for human review.
3. RR2's plan template is executable by the scripted route and refuses a
   plan without withheld tests or stopping conditions.
4. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes.

### F153 — Path 4: reproducible and resumable research pipelines; multi-agent investigation and scientific review

**Source.** Change request section 3.4 (B4.4, B4.5), section 6 (R1, AI4,
R4).

**Goal.** RR4: data, code versions, configurations, run states, figures,
and claims connected; failed and negative results kept; resume only from
valid states; lineage of alternative branches. RR5: extraction,
implementation, and critical-review roles with bounded interfaces,
meaningful human steering, and independent checks rather than consensus.

**In scope.** Extensions of `automated-analysis-pipelines` (RR4, on
`pbc.evidence` records) and `scientific-review` (RR5, roles with bounded
interfaces and a human steering step), using `pbc.agents.review_lab` as
F150 extended it.

**Out of scope.** New pages; the workspace product; any change to
`pbc.agents.review_lab`, which F150 owns (a change it needs is raised as
scope of F150 or a follow-up of it, never made here).

**Dependencies.** F136, F137, F47, F18, F150 (merged; never in flight
with it, since both touch what the published `scientific-review` lesson
replays).

**Visual deliverables and skills.** Scientific figures; a conceptual
diagram of the roles. Skills: pbc-scientific-visualization,
diagram-design.

**Acceptance criteria.**
1. Both lessons meet the lesson and agent rules and the outcomes above.
2. A resume from an invalid state is refused and a branch's lineage is
   recorded, shown by tests.
3. A disagreement between reviewers is resolved by a recomputed check,
   not by a vote, on a replayed trace.
4. The published claims of both lessons are unchanged (or the feature is
   Level 3).
5. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes, short.

### F154 — Path 4: discrepancies, ablations, and follow-up experiments; independently checkable reports and research memory

**Source.** Change request section 3.4 (B4.6, B4.7), section 6 (R3, R5).

**Goal.** RR6: a review finding turned into a knowledge gap, a
discriminating experiment, new evidence, and a revised claim, with the
reason to continue or stop a branch. RR7: evidence-linked reports and
reproducible bundles, citations and quantitative statements validated,
and ideas, code, data, results, limitations, and open questions stored
for checked reuse.

**In scope.** Two new lessons (default course: the course of the worked
example).

**Out of scope.** The workspace product; a preprint platform.

**Dependencies.** F152, F153; the capacity gate.

**Visual deliverables and skills.** Scientific figures. Skills:
pbc-scientific-visualization.

**Acceptance criteria.**
1. Both lessons meet the lesson and agent rules and the outcomes above.
2. Revising prose never counts as resolving a request for new evidence,
   shown by a test of the report's evidence status.
3. Every citation and quantitative statement of RR7's report resolves to
   a source passage or a record, or is marked.
4. The verification the targeted run reports passes, run last.

**Risk.** Medium (Level 2).

**Detailed implementation plan expected.** Yes, short.

### F155 — Capstone: the Scientific Research Workspace

**Source.** Change request section 3.4 (B4.C and its paragraphs),
sections 4 and 4.2, section 6 (R4 to R6); requirements decision 42;
unresolved question 22 (the first reproduction paper).

**Goal.** A local research application supporting a reproduction track
and an original-investigation track, and one substantive investigation
completed with it; the capstone page RR8.

**In scope.** `pbc.products.research_workspace`: question and idea
selection, an executable plan, source evidence, experiment history,
review findings, follow-up decisions, report export; a small run graph
with a guided branch comparison (tree search optional, its extra cost
justified against a sequential baseline); rejected ideas and failed
attempts preserved with what would warrant revisiting them; the evidence
statuses visible. The reproduction track first, on a curated feasible
paper chosen in this feature (question 22) with its licence and data
rights recorded, then the original track on a prepared example question.
The optional materials track with its physical multi-objective
constraints designed as an extension (reusing F110 if it exists;
optional criterion 5).
Learner material and starter under `products/research-workspace/`; the
capstone page.

**Out of scope.** Unrestricted autonomy; a public preprint platform;
novelty guaranteed; materials discovery as a compulsory domain.

**Dependencies.** F152, F153, F154, F137; the capacity gate.

**Visual deliverables and skills.** Page and layout; scientific figures.
Skills: impeccable, frontend-design, pbc-scientific-visualization.

**Acceptance criteria.**
1. As F145's criteria 1, 3, 4, 5, and 6, for this product, without
   hardware.
2. The reproduced figures are regenerated from documented inputs under
   the dataset rules; discrepancies are reported, typed, and not
   explained away; a negative or non-reproduced result passes when its
   evidence and analysis justify it.
3. Every claim of the investigation's report has a source or run link and
   an evidence status; producing the report is never shown as proof of
   success.
4. Both tracks run end to end on the prepared examples without a model
   account.
5. *Optional (requirements decision 26 as amended, R5):* the design of
   the materials track is recorded in `products/research-workspace/` as
   an extension of RR8, not a core outcome: its example question over
   the materials course (MAT1 to MAT4), the explicit physical
   multi-objective constraints that every candidate is checked against
   by recomputation, the comparison of an agent's ranking with the
   recomputed one, and the extension lesson R5 (F110) it links to or
   reuses. The track is never a dependency of the core criteria above,
   is labelled optional on the capstone page, and is implemented only
   when the owner schedules F110 or asks for it.

**Risk.** High (scope).

**Detailed implementation plan expected.** Yes; likely several Issues
(the reproduction track first).

