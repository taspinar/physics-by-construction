# Roadmap history: State at the change cycle `part-b-scientific-products-and-research`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 871 to 1071.
## State at the change cycle `part-b-scientific-products-and-research`

Checked on 2026-11-01 at the base commit `cd69524` of the planning branch
`planning/part-b-scientific-products-and-research`, against the
repository, `gh issue list --state all`, `gh pr list`, and `git worktree
list`. The files are the truth, this section is their summary at that
commit. The change request reorganises Part B into four method paths that
end in local scientific software products (requirements decision 42, with
amendments of decisions 23, 25, 26, 28, and 31); its decision record is
ADR 022, and its features are F136 to F155 (the roadmap's last identifier
before this cycle is F135). This section is the Stage A inventory of the
change request's section 8.

The status claims of the change request, refreshed against `main`:
`site/curriculum.yaml` still declares the 33 old Part B slots; F98 (Issue
#345) was merged by pull request #350 (`cd69524`), so D10 to D12 are
published and its Issue closes normally as delivered; F100 (Issue #352,
EV1) has a worktree and branch `feature/352-physics-reasoning-benchmarks-ev1`
with no commit beyond `main` and no plan, so it has not started; pull
request #351 (F133, head `831ab24`) is open and changes `site/atlas.yaml`
(the four method-path sequence entries and the concepts' slot lists),
`tests/unit/test_curriculum.py`, and `docs/architecture.md`; the capacity
Issues #150 (F113, paused) and #278 (the owner's decision of 2026-10-24:
the `build` job at 90 minutes for up to 110 lessons, re-measured at 75 and
95) are open.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound of #278 (the `build` job at 90 minutes for up to 110 lessons) is history: the limit is 127 lessons with the `build` timeout at 150 minutes (requirements question 23, Issue #543).

### Published lessons

Ninety-four lesson directories in eleven strands at `cd69524` (mechanics
19, agents-llm 20, thermodynamics 9, astrophysics 8, waves 8,
electromagnetism 7, fluids 7, quantum 6, lean 5, materials 4, agents-abm
1). Twenty-two fill a Part B slot, and one Part B lesson has no slot
(`equations-from-noisy-trajectories`, agents-llm 10, F67). Nothing of this
planning changes a lesson.

### Inventory: every old Part B slot and every published Part B lesson

"Lesson" names the lesson `id` and its directory under `site/lessons/`;
its address is the directory's page and never changes. The destinations
are the change request's B-codes, with the proposed labels of ADR 022
decision 1. The actions are those of the change request: *reuse* (the
lesson fills the new slot as it is), *extend* (it fills the new slot, and
the named feature adds what the new outcome needs, by new dependent work,
never by rewriting its delivered feature), *link* (the destination's
lesson links to it), *retain as extension* (an extension slot outside the
core, label and meaning unchanged), *replace unimplemented scope* (the old
slot had no lesson; the label retires and the named features carry its
outcome).

| Old slot | Lesson | Feature, Issue | State at `cd69524` | Destination | Action |
|---|---|---|---|---|---|
| AI0 | `agent-experiment`, agents-llm/01-an-agent-runs-an-experiment | F09, #24 | Published | B1.5 = SA5 (the projectile experiment kept as its introductory exercise); linked from B1.1 = SA1 | Extend (F143); AI0 retires |
| AI1 | none | F45, no Issue | Not started | B1.2 = SA2; the coding-agent workflow of the products' guided route | Replace unimplemented scope (F141, F139); AI1 retires, F45 dropped |
| AI2 | `verifying-scientific-code`, mechanics/09-verifying-scientific-code | F46, #62 | Published | B1.2 = SA2; linked from B1.7 = SA7 | Extend (F141); AI2 retires |
| AI3 | `counterexample-hunter`, agents-llm/02-a-counterexample-hunter | F16, #87 | Published | B1.7 = SA7 | Extend (F144); AI3 retires |
| AI4 | `scientific-review`, agents-llm/03-three-reviewers | F18, #88 | Published | B4.5 = RR5; its faulty-integrator review lab reused by B3.6 = AE6 | Extend (F153); AI4 retires |
| AI5 | none | F55, no Issue | Not started | B1.3 to B1.6 and B1.C = SA3, SA4, SA6, SA9 | Replace unimplemented scope (F142, F143, F145); AI5 retires, F55 dropped |
| AI6 | `multimodal-physics-reasoning`, agents-llm/16-multimodal-physics-reasoning | F96, #335 | Published | Extension slot AI6 of `reasoning` (the lesson is optional depth); its outcome is core: images, diagrams, affordances, and counterfactual interpretation are acceptance criteria of B1.4 = SA4 (F142) and B3.2 = AE2 (F149), which link the lesson as depth | Retain as extension (lesson); outcome carried by F142 and F149 |
| AI7 | `interpretable-physics-explanations`, agents-llm/17-interpretable-physics-explanations | F96, #335 | Published | B1.8 = SA8; its physical-constraint checks linked from B1.7 = SA7 and B2.3 = MD3 | Extend (F144); AI7 retires |
| AI8 | none | F97, no Issue | Not started | Extension slot AI8 (planned); the video exercise of B1.4 = SA4 is core | Retain as extension (F97 optional); F142 carries the core exercise |
| D1 | `black-box-force-law`, agents-llm/05-discovering-a-force-law | F66, #189 | Published | Extension slot D1 of `law-discovery` (the lesson is optional depth); its outcome is core: a black-box force-law exercise outside electronics is an acceptance criterion of B2.1 = MD1 (F146), its functional form recovered with the transparent grammar of B2.3 = MD3; the lesson is linked from MD1 and MD3 as depth | Retain as extension (lesson); outcome carried by F146 |
| D2 | `prior-knowledge-in-discovery`, agents-llm/06-prior-knowledge-in-discovery | F66, #189 | Published | B2.1 = MD1; its prior-knowledge comparison linked from B3.3 = AE3 | Extend (F146); D2 retires |
| D3 | `modified-force-law`, agents-llm/07-a-modified-force-law | F66, #189 | Published | Extension slot D3 (the lesson is optional depth); its outcome is core: challenging and extending a known law, with genuinely distinguishable extensions compared, is an acceptance criterion of B2.6 = MD6 (F147), which links the lesson as depth | Retain as extension (lesson); outcome carried by F147 |
| D4 | `discovering-gravity`, agents-llm/14-discovering-gravity | F99, #336 | Published | Extension slot D4 (gravity discovery, a deliberate extension); linked from B2.2 = MD2 and B2.3 = MD3 | Retain as extension |
| D5 | `unknown-physical-worlds`, agents-llm/15-unknown-physical-worlds | F99, #336 | Published | Extension slot D5 (the lesson is optional depth); its outcome is core: unknown simulated worlds with withheld truth are acceptance criteria of B2.1 = MD1 (F146) and B3.2 = AE2 (F149), which link the lesson as depth | Retain as extension (lesson); outcome carried by F146 and F149 |
| D6 | `inverse-physics`, mechanics/12-inverse-physics-parameter-discovery | F23, #120 | Published | B2.2 = MD2 (time and frequency domains); its correlations linked from B2.5 = MD5 | Extend (F146); D6 retires |
| D7 | `symbolic-regression`, agents-llm/08-symbolic-regression | F67, #190 | Published | B2.3 = MD3 | Extend (F146), by F136's outcome check: complexity, units, and withheld prediction met, operator choices not; D7 retires (an optional broader engine only through an integration a feature chooses) |
| D8 | `discovering-differential-equations`, agents-llm/09-discovering-differential-equations | F67, #190 | Published | B2.4 = MD4 | Extend (F147), by F136's outcome check: derivatives and new trajectories met, state selection not; D8 retires (weak forms or PySINDy only through a chosen integration) |
| D9 | `experimental-design-agent`, agents-llm/04-an-experimental-design-agent | F20, #128 | Published | B2.8 = MD8 (scripted, classical adaptive, LLM, and hybrid strategies under equal budgets) | Extend (F147); D9 retires |
| D10 | `discovery-under-noise`, agents-llm/18-discovery-under-noise | F98, #345 (merged by #350) | Published | B2.5 = MD5; its measurement-noise part linked from B1.4 = SA4 | Extend (F146); D10 retires |
| D11 | `hidden-variables`, agents-llm/19-hidden-variables | F98, #345 | Published | B2.6 = MD6 | Extend (F147); D11 retires |
| D12 | `generalisation-to-unseen-systems`, agents-llm/20-generalisation-to-unseen-systems | F98, #345 | Published | B2.9 = MD9 (with structurally different systems) | Extend (F147); D12 retires |
| D13 | `discovering-conservation-laws`, agents-llm/11-discovering-conservation-laws | F82, #294 | Published | B2.7 = MD7 | Reuse, by F136's outcome check (every part met); D13 retires |
| EV1 | none | F100, #352 | Issue open, not started (a worktree without commits) | B3.1 = AE1 and B3.2 = AE2 (conceptual reasoning and physical-tool understanding kept) | Replace unimplemented scope (F149); EV1 retires, F100 dropped, #352 updated with the successor link |
| EV2 | `interactive-discovery-benchmarks`, agents-llm/12-interactive-discovery-benchmarks | F81, #295 | Published | B3.2 = AE2 | Extend (F149); EV2 retires |
| EV3 | `agent-versus-non-agent-baselines`, agents-llm/13-agent-versus-non-agent-baselines | F81, #295 | Published | B3.3 = AE3 (with prior-knowledge control) | Extend (F149); EV3 retires |
| EV4 | none | F101, no Issue | Not started | B3.1 = AE1 and B3.5 = AE5 (robustness, cost, sample efficiency) | Replace unimplemented scope (F149, F150); EV4 retires, F101 dropped |
| EV5 | none | F101, no Issue | Not started | B3.6 = AE6 | Replace unimplemented scope (F150); EV5 retires |
| R1 | `automated-analysis-pipelines`, mechanics/10-automated-analysis-pipelines | F47, #123 | Published | B4.4 = RR4 | Extend (F153); R1 retires |
| R2 | none (the evidence map page of F19 is not a lesson) | F109, no Issue | Not started | B4.3 = RR3 | Replace unimplemented scope (F152); R2 retires, F109 dropped |
| R3 | none | F109, no Issue | Not started | B4.3 = RR3 and B4.7 = RR7 | Replace unimplemented scope (F152, F154); R3 retires |
| R4 | none | F49, no Issue | Not started | B4.5 = RR5 and the reproduction track of B4.C = RR8 | Replace unimplemented scope (F153, F155); R4 retires, F49 dropped |
| R5 | none | F110, no Issue | Not started | Extension slot R5 (planned); the optional materials track of B4.C = RR8 | Retain as extension (F110 optional); F155 designs the track |
| R6 | none | F111, no Issue | Not started | The original-investigation track of B4.C = RR8 | Replace unimplemented scope (F155); R6 retires, F111 dropped |
| none | `equations-from-noisy-trajectories`, agents-llm/10-equations-from-noisy-trajectories | F67, #190 | Published, no slot | Stays without a slot (a legacy extra, shown in its course and method views); linked from B2.4 = MD4 and B2.5 = MD5 | Link |

Result: 17 published lessons fill core slots (4 in `reasoning`, 9 in
`law-discovery`, 2 in `benchmarking`, 2 in `autonomous-research`), of
which 3 were to be reused as they are (D7, D8, D13), each after F136
checks it against its new outcome, and 14 are extended. F136's check (the
plan of #370, "The outcome check of criterion 6") reuses D13 and moves D7
and D8 to *extend* (F146 and F147), so 1 is reused and 16 are extended; 5 published lessons are
extension slots, of which only D4 (gravity discovery) is a deliberate
extension of the requirements, while the outcomes of AI6, D1, D3, and D5
stay core and are carried by acceptance criteria of F142, F146, F147, and
F149 (a link to the extension lesson is depth, never the coverage); 1
published lesson stays without a slot; 13 taught slots and the 4 capstones have no lesson. Every published
address stays. No in-flight work is duplicated: F100 is the only Part B
feature with an Issue that is not delivered, and it has not started.

### Features: state

| Feature, Issue | State at `cd69524` | This cycle |
|---|---|---|
| F45, F55, F49 (Phase 3) | No Issue; not started | Dropped by this change request; their scope moves to F141, F139, F142, F143, F145, F153, and F155 (the notes on their blocks). |
| F97 (AI8), F110 (R5) | No Issue; not started | Kept unchanged as optional extension features of the extension slots AI8 and R5; scheduled only when the owner asks; never a dependency of the core (the notes on their blocks). |
| F100, #352 | Issue open, not started | Dropped by this change request; F149 succeeds it. #352 is updated with the successor link and closed as not planned by the planner right after this planning is approved (reconciliation notes). |
| F101, F109, F111 | No Issue; not started | Dropped by this change request; their scope moves to F149, F150, F152, F154, and F155. |
| F98, #345 | Merged by pull request #350; Issue open | Closes normally as delivered; D10 to D12 are reused by F146 and F147. |
| F112, #151 | Issue open; not started | Kept; counts against the curriculum file of its time (116 core slots since decision 42); its Issue is brought in line as a pre-start gate (the note on its block and the reconciliation notes). |
| F22 | No Issue | Kept; its dependency on F45's coding-agent workflow is met by F141 (the note on its block). |
| F133, #338, pull request #351 | Open | Continues unchanged; F136 starts after it is merged and adapts its four sequence descriptions and the concepts' slot lists (reconciliation notes). |
| F113, #150; #278 | Open (F113 paused) | Unchanged; the owner's next capacity decision is a gate of Phase 9 before the lesson count passes 110 ("Phase 9", rules). |

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The row of F113
above: the gate "before the lesson count passes 110" is superseded
history. The capacity decision is taken (requirements question 23): the
`build` timeout at 150 minutes up to 127 lessons; F113 stays paused and
open as a possible next step.

### Architecture decisions of this change cycle

- **ADR 022** records the new per-path labels (SA, MD, AE, RR), the
  extension slots outside the 116 core slots, the kind `product capstone`,
  the migration by front matter and data only, the products as
  learner-run local applications in `pbc.products` and `products/` with a
  pinned starter, the instrument contract `pbc.instruments` with its
  safety envelope outside the model and the three execution modes, the
  evaluator-owned evidence contract `pbc.evidence`, and the offline route
  verified in CI. It amends ADR 013 decisions 3 and 5 and, in the one
  rule that the curriculum file gains no field, ADR 021 decision 3 (a
  slot gains the key `extension` and the kind `product capstone`, still
  no description field; the statuses of ADR 013 and ADR 021 say so), and
  extends ADR 004, 007, and 010. It adds the invariants
  I33 and I34 and restates I24, I27, and I28 in `docs/architecture.md`.
- No other accepted ADR conflicts with the re-approved requirements: ADR
  013 decision 6 (front-matter migration) is the precedent F136 follows;
  ADR 014's selection treats the product packages as ordinary inputs;
  ADR 016's last section carries a product's run command; ADR 019 and
  ADR 020 apply unchanged.

### Reconciliation notes

- **Labels** (unresolved question 20). ADR 022 decision 1 proposes the
  labels; the owner approves them, with the rest of the curriculum file,
  in F136. A different choice there changes the labels in this roadmap's
  Phase 9 by a planning correction, not the features' scope.
- **Issue edits after approval.** As in the change cycle
  `site-navigation-and-atlas`, the planning may edit only the planning
  documents; the planner applies these edits right after this planning is
  approved: (a) **#352 (F100)**: a comment that F100 is dropped by
  `part-b-scientific-products-and-research`, that F149 (AE1 to AE3)
  succeeds it and keeps its conceptual-reasoning and physical-tool
  outcomes, and that the worktree `feature/352-...` holds no commit;
  then closed as not planned. (b) **#151 (F112)**: the count 115 in its
  goal and criteria reads "the core slots of the curriculum file (116
  since requirements decision 42)", the extension slots are listed apart
  from the core with their state, and its dependencies gain F136 and the
  Phase 9 lesson and product features and lose the features this cycle
  drops (F45, F49, F55, F100, F101, F109, F111), with F97 and F110
  dependencies only if the owner schedules them. This edit is a **pre-start gate**
  of F112. (c) **#345 (F98)** closes as delivered by its own workflow;
  nothing of this planning changes it.
- **The atlas** (pull request #351, F133). F133 continues as approved.
  Its manifest names the old Part B labels in concepts' slot lists and
  gives the four method paths their one-line descriptions; F136 replaces
  the retired labels in those lists, adds one concept per product
  capstone, and rewrites the four descriptions for the new path outcomes,
  with the owner's approval of the text, keeping the four illustrations
  unless the owner asks otherwise (decision 42: the site's visual design
  is unchanged). F136 therefore starts after F133 is merged, and F136 and
  F134 are never in flight together (both change Home's capstone choice
  and `pbc.authoring`).
- **Prerequisites.** The change request asks the planner to map each
  lesson's prerequisites to published lessons and to validate the graph.
  The front matter is that map, and the lesson source check validates it
  as a graph (ADR 013 decision 8). Each Phase 9 lesson feature states its
  prerequisites in its plan from the lessons published when it starts;
  the recommended order Path 1 to 2 to 3 to 4 is never a prerequisite, a
  planned lesson is never named as one, and a path's independent-entry
  starter replaces an earlier product. The first exercises use mechanics
  and numerical methods (published), the lab product the RLC circuit of
  EM5 (published) and the waves course, and the transfer exercises a
  thermal or other context (the published thermodynamics lessons).
- **Capacity.** Ninety-four lessons at `cd69524`; the curriculum is about
  127 lessons when complete (`docs/architecture.md`, "Assumptions and
  risks"), past the 110 lessons of the owner's decision on #278. The
  projection is the architecture's, labelled so; the gate is in "Phase 9".

  *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound of the
  decision on #278 (110 lessons) is superseded history: the limit is
  127 lessons, the complete curriculum, with the `build` timeout at 150
  minutes (requirements question 23, Issue #543).
- **Requirements questions 17 to 22** are open; each is settled where
  `docs/architecture.md`, "Requirements coverage of open choices", says,
  and none blocks this planning.

  *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Since then questions 17 and 18 are decided on #508 on 2026-11-13: the Analog Discovery 3 Pro Bundle, at most EUR 1,000; F140's physical pilot starts when the owner confirms that the device is available.

