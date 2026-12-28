# Roadmap

Project direction for Physics by Construction, derived from the approved
`docs/PROJECT_REQUIREMENTS.md` (last changed by the change cycle
`current-state-and-history`, requirements decision 45) and consistent with
`docs/architecture.md` and the ADRs listed with their status in
[`docs/decisions/README.md`](decisions/README.md).

This document states the **current state only** (change cycle
`current-state-and-history`, `docs/changes/current-state-and-history.md`):
what is delivered, what is open, what is left up to PBC 1.0, the open
decisions of the owner, and the gates in force. Its history is in
[`docs/roadmap-history/`](roadmap-history/README.md): the dated sections
"State at the change cycle ...", the overview, every delivered, dropped,
or retired feature block, and the closing sections no longer in force,
copied unchanged from this file at commit 953d714 and never corrected. The
history is not repeated here. The state below was taken from the
repository at `df57667` and the GitHub Issues on 2026-12-12.

Keep this high-level. GitHub Issues are the actionable backlog and the source
of truth for a feature once its Issue exists. Each feature has a stable ID
and exactly one heading below; `./scripts/create-feature-issue.sh <ID>`
copies the block of an open feature into an Issue. Detailed implementation
plans are written just in time under `.agents/plans/` when a feature becomes
active, not here.

This roadmap does not choose which feature is active. It records dependencies
and the order agreed for the work up to PBC 1.0; the owner picks the next
piece of work.

## Gates in force

Each gate is stated once here; the numbers are kept current in
[`docs/process.md`](process.md) ("CI: the jobs and the required check",
"Budgets", "Risk levels", "The owner's approval and the merge").

- **Scope until PBC 1.0**: no new large feature; the existing product is
  corrected and finished (requirements decision 45 (b), the scope freeze of
  2026-12-09). An idea that comes up during the work is noted for after 1.0.
- **Lesson limit**: 127 lessons, the complete planned curriculum
  (requirements question 23, 2026-11-15). The site holds 127 lesson
  directories (the counts below).
- **CI timeouts**: the `build` job 150 minutes (question 23); the `code`
  job 60 minutes (Issue #695, 2026-12-07); the other check jobs 45 minutes.

  *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  The limit of the CI job `code` is 90 minutes since 2026-12-26 (Issue #804),
  no longer 60.

- **Full verification on `main`**: every push to `main` executes and checks
  every lesson; incremental `main` (ADR 017, F121) is not approved
  (question 9), same-machine shards (F113) are paused, and the reuse of a
  passed group (F179, #385) is parked.
- **Verification tiers**: targeted, base, and full, run last (ADR 017
  decision 7; `docs/development.md`, "Verification").
- **Risk levels and evidence**: Levels 1 to 3 and the gate of every
  acceptance criterion (ADR 020); `complete` means every criterion `met` or
  `not_applicable` (requirements decision 39 as amended by decision 45).
- **Merges**: only the owner initiates and authorises a merge, possibly
  through `scripts/merge-feature.sh` (decision 39 as amended by decision
  45).
- **Lesson homes and addresses**: a Part B lesson lives in the strand of its
  primary subject, and every published URL is kept (Issue #676, decision B1
  of 2026-12-05).
- **Method paths**: read in the order of `site/curriculum.yaml`, reasoning,
  law discovery, autonomous research, benchmarking; recommended, never
  required (decision 42 as amended by decision 45; ADR 013, addendum to
  decision 8).

## Slot counts

Generated from `site/curriculum.yaml` and the lessons' front matter by
`uv run python -m pbc.authoring.roadmap --write`, never written by hand; the
feature that fills or adds a slot runs it.

<!-- generated: slot-counts -->
| Count | Number |
|---|---|
| Core slots of the reference curriculum | 116 |
| Core slots filled by a lesson | 116 |
| Core slots open | 0 |
| Lesson directories on the site | 127 |
<!-- end generated: slot-counts -->

Every core slot is filled, the four product capstones (SA9, MD10, RR8, AE7)
included. Outside the core are the eight extension slots of ADR 022 decision
2 and the owner's decision of 2026-12-09 (AI6, AI8, D1, D3, D4, D5, D14,
R5), of which AI8 (F97) and R5 (F110) are open and optional, and the five
Lean lessons beyond the baseline (the slot mappings below).

## PBC 1.0

PBC 1.0 is declared when every criterion of requirements decision 45 (b) is
met. Its state on 2026-12-12:

| # | Criterion | Met by | State |
|---|---|---|---|
| 1 | F112 has run and declares the curriculum complete | F112 (Issue #151) | Not started; runs after the F160 correction batches, with the book read |
| 2 | F160 is closed: every lesson assessed didactically and editorially, every accepted finding corrected, every lesson with a fitting introduction | F160 (Issue created after this change cycle merges) | Assessed read-only on 2026-12-09 (`docs/reviews/f160/`); corrections not started |
| 3 | F127 part 2 has the owner's visual acceptance, including the mobile presentation of #720 | F127 (Issue #675), Issue #720 | Desktop and tablet accepted on 2026-12-12 and #675 closed; #720 open |
| 4 | The documentation shows one current state | Issue #676 (D2b, this change cycle; D3a and D3b) | D2a merged; D2b in this cycle; D3 not started |
| 5 | CI on `main` is green without a rerun | F180, which records it | Not yet recorded |
| 6 | The measured datasets are published with a DOI | Issues #633, #644, #699 | Open; the owner publishes on Zenodo |
| 7 | The accessibility audit is completed | F180 | Not started |
| 8 | A tag, a release note, and a DOI policy exist (requirements question 7) | F180 | Not started |
| — | All four scientific products are usable | F145 (#614), F148 (#642), F151 (#667), F155 (#619) | Delivered; follow-ups #633, #644, #647, #672, #673 open |

*Note of the owner's decision of 2026-12-27 (https://github.com/taspinar/physics-by-construction/issues/151#issuecomment-8102173686).*
F112 has started. Its classification of 40ce78d3 finds 116 of 116 core slots
filled, none gated, removed, or outstanding, and all sixteen labs published.
The table above is the state of 2026-12-12; the current state of every
criterion is in `docs/release-readiness.md`, "PBC 1.0 (F180)".

Blocking nothing: the loudspeaker measurement (#691), a bonus; a negative or
inconclusive scientific outcome that is reported correctly.

Outside the required scope of 1.0: F177, F178, F128, F97, F110, F113, F121,
and F179. Their blocks stay under "Open features".

## The remaining work up to 1.0, in order

From the optimised pull-request plan of 2026-12-09
(`docs/reviews/f160/optimised-pr-plan-2026-12-09.md`), as delivered since,
and requirements decision 45. The order is a dependency order; no dates.

1. **The datasets**: #633, #644, #699 (each published on Zenodo by the
   owner, criterion 6) and #647; the bonus #691 (access to the AD3 ends on
   2026-12-15) blocks nothing.
2. **This change cycle** (`current-state-and-history`, Issue #676, D2b).
   F160's Issue is created from its block after it merges, and the owner
   aligns the text of Issue #151 (F112).
3. **The authoring guide and the teaching skill brought in line with
   decision 45 (a)**: a small Level 3 part of D3 (Issue #676) that merges
   before the first F160 batch (decision 45, "Routed outside this change").
4. **The F160 correction batches** (the eleven batches of the optimised plan
   as a starting point), each with its own review and verification, and the
   owner's acceptance per course or method path. The mobile presentation of
   #720 (criterion 3) changes a shared input: it is verified on its own,
   never beside a batch.
5. **D3a and D3b** (Issue #676), after the datasets: the audit's corrections
   toward about 19,000 maintained lines, the split of `docs/products.md`,
   the reduction of the verification sections of `docs/architecture.md` to
   the invariants with pointers, and the protection of
   `docs/roadmap-history/` and `docs/reviews/f160/`. D3a also brings the
   statements of `docs/architecture.md` that decision 45 (d) amended in
   line with it, after a search of the whole document for the class: the
   evidence lifecycle's "`complete` means every criterion met" (`met` or
   `not_applicable`), the present practice of "Owner approval at the merge
   gate" (only the owner initiates and authorises a merge), and the
   progression of the introduction of "Part B: method paths that end in
   local scientific products" (the order of `site/curriculum.yaml`:
   reasoning, law discovery, autonomous research, benchmarking). D3a
   likewise removes F129 as a pending pilot from `docs/architecture.md`,
   since decision 45 retired it: the coverage rows "Governed visual agent
   skills (decision 38)" ("F122, F129") and "Teaching by construction"
   ("the figure pilot absorbing F129's scientific-figure pilot"), the
   atelier section heading ("F122 to F129"), and the statements of the
   skill pilots and authoring integration in "Agent skills in the
   workflow" and "Verified display forms". This cycle leaves them, since
   change request P6 limits its edits of the architecture.
6. **The F160 book read with F112** (Issue #151).
7. **The release, F180**: the tag, the release note, the DOI policy, and the
   MVP leftovers with the accessibility audit.

## Open work outside the feature blocks

By Issue, on 2026-12-12:

- **#676**, documentation: D2b (this cycle), then D3a and D3b (above).
- **Datasets**: #633 (F145 follow-up, the LED measurement), #644 (F148
  follow-up, a live blind discovery experiment), #699 (the second live
  blind run), #647 (F148 follow-up, multi-start least squares).
- **Bonus**: #691 (the loudspeaker impedance on the AD3).
- **Follow-ups**: #672 (F148), #673 (F151), #681 (#676; settled by Annex A of
  the change request when this cycle merges), #682 (F127), #715 (to the
  F160 prose pass), #719 (F127), #720 (F127, for 1.0), #721 (#676, the
  status word of an ADR accepted in part, D3), #723 (the planning
  approval after a squash merge).
- **Dependabot**: pull request #700.

## Open decisions of the owner

- **Requirements questions still open** (the table under "Unresolved
  questions" of the requirements): 5 (JIDAI B.V. as copyright holder),
  7 (release citation and DOI: the DOI policy of F180), 8 (the Lean build
  under selective verification), 9 (incremental `main`), 11 (scheduled
  full audits), 12 (closing F113), 15 (a Manim pilot), 16 (a contribution
  form without a GitHub account), and 22 (the first reproduction paper and
  learner workload); 14 (F128) and 24 (F179) are parked.
- **Owner's actions in the remaining work**: the publication of the
  datasets on Zenodo (#633, #644, #699); the text of Issue #151 (F112); the
  acceptance of the thirteen F160 groups; the point 4 of #720 (where the
  completion button belongs); the addendum to ADR 020 decision 1 that the
  protection of the two history folders needs (D3b); an addendum to ADR 020
  (or a dated note), accepted with its own merge, that brings decision 3's
  present practice ("an agent merges a Level 3 change only after the
  owner's explicit word"; the same practice in its consequences) and
  decision 2's derived state *done* ("every criterion met") in line with
  decision 45 (d): only the owner initiates and authorises a merge, and
  `complete` means every criterion `met` or `not_applicable` (reported
  here, not written, under change request P7); the tag and the release
  (F180).
- **Optional work after the owner's word only**: F97, F110, F128, F177,
  F178, F179; F113 and F121 stay paused or not approved.

## Status of the features

Every feature ID keeps exactly one heading (Issue #676, decision Q3 (a) of
2026-12-06). A delivered, dropped, or retired feature has a heading line
only, naming its Issue, its state, and the history file that holds its block
as it was approved; the full blocks of the open features are under "Open
features".

### Phase 1 — MVP

#### F01 — Published site skeleton with the full verification pipeline (Issue #3, delivered; block in docs/roadmap-history/phase-01.md)

#### F02 — Lesson format and the first mechanics lesson (Issue #7, delivered; block in docs/roadmap-history/phase-01.md)

#### F03 — Learning path (Issue #12, delivered; block in docs/roadmap-history/phase-01.md)

#### F04 — Mechanics lessons: Newton's laws and projectile motion with drag (Issue #15, delivered; block in docs/roadmap-history/phase-01.md)

#### F05 — Mechanics lessons: the harmonic oscillator and numerical integrators (Issue #18, delivered; block in docs/roadmap-history/phase-01.md)

#### F06 — Mechanics lessons: energy, momentum, and a capstone orbit (Issue #21, delivered; block in docs/roadmap-history/phase-01.md)

#### F07 — Interactive visualizations (Issue #23, delivered; block in docs/roadmap-history/phase-01.md)

#### F08 — Formal proofs strand: first Lean lesson (Issue #25, delivered; block in docs/roadmap-history/phase-01.md)

#### F09 — LLM agents strand: first agent-driven experiment lesson (Issue #24, delivered; block in docs/roadmap-history/phase-01.md)

#### F10 — MVP release readiness and launch (Issue #29, delivered; block in docs/roadmap-history/phase-01.md)

### Phase 2 — After the MVP

#### F11 — Agent-based modelling strand: first lesson (Issue #30, delivered; block in docs/roadmap-history/phase-02.md)

#### F12 — Content proposal workflow through GitHub Issues (Issue #31, delivered; block in docs/roadmap-history/phase-02.md)

#### F13 — Self-check quizzes and browser-local progress (Issue #89, delivered; block in docs/roadmap-history/phase-02.md)

#### F14 — Adaptive recommendations (Issue #94, delivered; block in docs/roadmap-history/phase-02.md)

#### F15 — Second course on the three-pillar path (dropped by the change cycle `final-curriculum`, no Issue; block in docs/roadmap-history/phase-02.md)

### Phase 3 — Next phase (change cycle `physics-next-phase`)

#### F58 — Parallel verification jobs behind one required check (Issue #130, delivered; block in docs/roadmap-history/phase-03.md)

#### F44 — Visual design and accessibility system (Issue #45, delivered; block in docs/roadmap-history/phase-03.md)

#### F57 — Open-source identity, attribution, and citation (Issue #49, delivered; block in docs/roadmap-history/phase-03.md)

#### F25 — Homepage narrative: Construct, Investigate, Verify (Issue #56, delivered; block in docs/roadmap-history/phase-03.md)

#### F37 — Lesson metadata and course navigation (Issue #43, delivered; block in docs/roadmap-history/phase-03.md)

#### F26 — Generated prerequisite graph (Issue #53, delivered; block in docs/roadmap-history/phase-03.md)

#### F27 — Learning path cards and the difficulty scale (Issue #54, delivered; block in docs/roadmap-history/phase-03.md)

#### F35 — Code explanation: annotated excerpts (Issue #41, delivered; block in docs/roadmap-history/phase-03.md)

#### F36 — Numeric results as semantic tables (Issue #42, delivered; block in docs/roadmap-history/phase-03.md)

#### F28 — Lesson format 2, the reference register, and the M1 pilot (Issue #52, delivered; block in docs/roadmap-history/phase-03.md)

#### F30 — Editorial pass M5 to M8, with M5 as the research-backed pilot (Issue #57 with its parts #83 to #85, delivered; block in docs/roadmap-history/phase-03.md)

#### F29 — Editorial pass M1 to M4 (Issue #86, delivered; block in docs/roadmap-history/phase-03.md)

#### F39 — Unified local setup, run recipes, and the link maintenance check (Issue #50, delivered; block in docs/roadmap-history/phase-03.md)

#### F50 — Experimental dataset registry and feasibility gate (Issue #51, delivered; block in docs/roadmap-history/phase-03.md)

#### F42 — Before you begin, and the glossary (Issue #58, delivered; block in docs/roadmap-history/phase-03.md)

#### F38 — Progressive hints in exercises (Issue #59, delivered; block in docs/roadmap-history/phase-03.md)

#### F40 — Reproducibility UX (Issue #60, delivered; block in docs/roadmap-history/phase-03.md)

#### F41 — Self-hosted search (Issue #55, delivered; block in docs/roadmap-history/phase-03.md)

#### F31 — Agent and Lean editorial pass (Issue #99, delivered; block in docs/roadmap-history/phase-03.md)

#### F32 — Mechanics diagrams M1 to M4 (Issue #107, delivered; block in docs/roadmap-history/phase-03.md)

#### F33 — Mechanics diagrams M5 to M8 (Issue #100, delivered; block in docs/roadmap-history/phase-03.md)

#### F34 — Agent and Lean diagrams (Issue #112, delivered; block in docs/roadmap-history/phase-03.md)

#### F45 — Agent-assisted simulation development (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-03.md)

#### F46 — Scientific code verification and debugging (Issue #62, delivered; block in docs/roadmap-history/phase-03.md)

#### F16 — Counterexample hunter (Issue #87, delivered; block in docs/roadmap-history/phase-03.md)

#### F17 — Further Lean mechanics proofs (Issue #61, delivered; block in docs/roadmap-history/phase-03.md)

#### F59 — Instructor pack for one published lesson (Issue #101, delivered; block in docs/roadmap-history/phase-03.md)

#### F51 — Experimental methods and visualization foundations (Issue #102, delivered; block in docs/roadmap-history/phase-03.md)

#### F60 — Gravitational-wave strain lab: from Kepler's orbit to a chirp (Issue #122, delivered; block in docs/roadmap-history/phase-03.md)

#### F43 — Science-first visualization components (Issue #121, delivered; block in docs/roadmap-history/phase-03.md)

#### F54 — Microwave S-parameter lab (Issue #507, delivered; block in docs/roadmap-history/phase-03.md)

#### F53 — Flow measurement lab with PIV fields (Issue #454, delivered; block in docs/roadmap-history/phase-03.md)

#### F52 — Optical diffraction lab (Issue #440, delivered; block in docs/roadmap-history/phase-03.md)

#### F55 — Agent-assisted experimental physics (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-03.md)

#### F23 — Inverse physics: parameter discovery with uncertainty (Issue #120, delivered; block in docs/roadmap-history/phase-03.md)

#### F47 — Automated analysis pipelines (Issue #123, delivered; block in docs/roadmap-history/phase-03.md)

#### F18 — Multi-agent scientific review (Issue #88, delivered; block in docs/roadmap-history/phase-03.md)

#### F19 — Scientific evidence map (Issue #111, delivered; block in docs/roadmap-history/phase-03.md)

#### F56 — Lean proofs for the models of measured-data labs (Issue #129, delivered; block in docs/roadmap-history/phase-03.md)

#### F20 — Autonomous experimental design (Issue #128, delivered; block in docs/roadmap-history/phase-03.md)

#### F21 — Interactive Lean exercises (Issue #90, delivered; block in docs/roadmap-history/phase-03.md)

#### F22 — Agent-assisted theorem proving (Issue #609, delivered; block in docs/roadmap-history/phase-03.md)

#### F49 — Research capstone: reproduce an open physics paper with a multi-agent team (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-03.md)

### Phase 4 — Final curriculum (change cycle `final-curriculum`)

#### F61 — Verification proportional to the change (Issue #147, delivered; block in docs/roadmap-history/phase-04.md)

- F113: Issue #150 open, paused; outside 1.0; its full block under "Open features".

#### F62 — Eight courses and the reference curriculum (Issue #148, delivered; block in docs/roadmap-history/phase-04.md)

#### F63 — Verified lesson previews (Issue #153, delivered; block in docs/roadmap-history/phase-04.md)

#### F64 — Learning Path redesign: course-first, compact, accessible (Issue #167, delivered; block in docs/roadmap-history/phase-04.md)

#### F65 — Physics environments and the discovery evaluation protocol (Issue #154, delivered; block in docs/roadmap-history/phase-04.md)

#### F66 — Law discovery lessons: black-box force laws (D1, D2, D3) (Issue #189, delivered; block in docs/roadmap-history/phase-04.md)

#### F67 — Symbolic regression and equation discovery (D7, D8) (Issue #190, delivered; block in docs/roadmap-history/phase-04.md)

#### F68 — Advanced mechanics: chaos, Lagrangian and Hamiltonian mechanics, resonance (M9 to M12) (Issue #168, delivered; block in docs/roadmap-history/phase-04.md)

#### F69 — Mechanics: many-body gravitation, nonlinear dynamics, rotational motion (M13, M14, M17) (Issue #262, delivered; block in docs/roadmap-history/phase-04.md)

#### F70 — Thermodynamics and statistical physics: random walks, kinetic theory, entropy (T1, T2, T3) (Issue #169, delivered; block in docs/roadmap-history/phase-04.md)

#### F71 — Waves and optics: the wave equation, interference, sound (W1, W2, W9) (Issue #170, delivered; block in docs/roadmap-history/phase-04.md)

#### F72 — Electromagnetism: fields, charged particles, induction (EM1, EM2, EM3) (Issue #187, delivered; block in docs/roadmap-history/phase-04.md)

#### F73 — Fluid dynamics: advection, Burgers, finite volumes, shallow water (FL1, FL4, FL9, FL5) (Issue #188, delivered; block in docs/roadmap-history/phase-04.md)

#### F74 — Wave flume lab (W8) (Issue #307, delivered; block in docs/roadmap-history/phase-04.md)

#### F75 — Thermodynamics: Ising model, molecular dynamics, heat engines (T4, T5, T9) (Issue #263, delivered; block in docs/roadmap-history/phase-04.md)

#### F76 — Heat conduction and the finite-element bridge (T6, T10) (Issue #282, delivered; block in docs/roadmap-history/phase-04.md)

#### F77 — Optics: refraction, polarisation, diffraction, inverse optics (W3, W4, W5, W6) (Issue #283, delivered; block in docs/roadmap-history/phase-04.md)

#### F78 — Electromagnetism: Maxwell's equations and FDTD, RLC circuits, waveguides and antenna basics (EM4, EM5, EM6) (Issue #290, delivered; block in docs/roadmap-history/phase-04.md)

#### F79 — Fluid dynamics: Navier-Stokes, vortex shedding, particle-based fluids (FL2, FL3, FL6) (Issue #291, delivered; block in docs/roadmap-history/phase-04.md)

#### F80 — Applied capstone: adaptive phased-array beam steering (EM9) (Issue #301, delivered; block in docs/roadmap-history/phase-04.md)

#### F81 — Interactive discovery benchmarks and non-agent baselines (EV2, EV3) (Issue #295, delivered; block in docs/roadmap-history/phase-04.md)

#### F82 — Discovering conservation laws and invariants (D13) (Issue #294, delivered; block in docs/roadmap-history/phase-04.md)

#### F83 — Pendulum and accelerometer data lab (M15) (Issue #437, delivered; block in docs/roadmap-history/phase-04.md)

#### F84 — Heat transfer measurements lab (T7) (Issue #438, delivered; block in docs/roadmap-history/phase-04.md)

#### F85 — Brownian motion tracking lab (T8) (Issue #439, delivered; block in docs/roadmap-history/phase-04.md)

#### F86 — RLC circuit measurements lab (EM8) (Issue #418, delivered; block in docs/roadmap-history/phase-04.md)

#### F87 — Applied capstone: thermal engineering of a hypothetical AI accelerator (T11) (Issue #302, delivered; block in docs/roadmap-history/phase-04.md)

#### F88 — Applied capstone: reconstructing the 2025 Kamchatka tsunami (FL10) (Issue #444, delivered; block in docs/roadmap-history/phase-04.md)

#### F89 — Quantum physics: the Schrödinger equation, tunnelling, the harmonic oscillator (Q1, Q2, Q3) (Issue #308, delivered; block in docs/roadmap-history/phase-04.md)

#### F90 — Quantum physics: spin, entanglement and Bell inequalities, open systems (Q4, Q5, Q6) (Issue #311, delivered; block in docs/roadmap-history/phase-04.md)

#### F91 — Astrophysics: the three-body problem, modified gravity, lensing (AST1, AST2, AST3) (Issue #315, delivered; block in docs/roadmap-history/phase-04.md)

#### F92 — Relativity and cosmology: special relativity, relativistic orbits, cosmic expansion (AST10, AST4, AST5) (Issue #325, delivered; block in docs/roadmap-history/phase-04.md)

#### F93 — Gravitational-wave chirp and exoplanet transit simulations (AST6, AST7) (Issue #327, delivered; block in docs/roadmap-history/phase-04.md)

#### F94 — Materials physics: crystal lattices and phonons, electronic band structure (MAT1, MAT2) (Issue #328, delivered; block in docs/roadmap-history/phase-04.md)

#### F95 — Materials physics: elasticity and deformation, defects (MAT3, MAT4) (Issue #342, delivered; block in docs/roadmap-history/phase-04.md)

#### F96 — Multimodal physics reasoning and interpretable explanations (AI6, AI7) (Issue #335, delivered; block in docs/roadmap-history/phase-04.md)

- F97: optional extension AI8, no Issue, outside 1.0; its full block under "Open features".

#### F98 — Discovery under noise, hidden variables, and generalisation (D10, D11, D12) (Issue #345, delivered; block in docs/roadmap-history/phase-04.md)

#### F99 — Discovering gravity and unknown physical worlds (D4, D5) (Issue #336, delivered; block in docs/roadmap-history/phase-04.md)

#### F100 — Physics reasoning benchmarks (EV1) (Issue #352 closed as not planned; dropped by the change cycle `part-b-scientific-products-and-research`; block in docs/roadmap-history/phase-04.md)

#### F101 — Robustness, cost, and scientific failure analysis (EV4, EV5) (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-04.md)

#### F102 — Atomic spectroscopy lab (Q7) (Issue #442, delivered; block in docs/roadmap-history/phase-04.md)

#### F103 — Quantum measurement statistics lab (Q8) (Issue #419, delivered; block in docs/roadmap-history/phase-04.md)

#### F104 — Exoplanet light curves lab (AST8) (Issue #420, delivered; block in docs/roadmap-history/phase-04.md)

#### F105 — Galaxy rotation curves lab (AST9) (Issue #470, delivered; block in docs/roadmap-history/phase-04.md)

#### F106 — X-ray diffraction data lab (MAT5) (Issue #443, delivered; block in docs/roadmap-history/phase-04.md)

#### F107 — Stress-strain measurements lab (MAT6) (Issue #421, delivered; block in docs/roadmap-history/phase-04.md)

#### F108 — Turbulence and flow measurements lab (FL8) (Issue #441, delivered; block in docs/roadmap-history/phase-04.md)

#### F109 — Evidence maps and reproducible literature evidence (R2, R3) (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-04.md)

- F110: optional extension R5, no Issue, outside 1.0; its full block under "Open features".

#### F111 — Autonomous physics research challenge (R6) (dropped by the change cycle `part-b-scientific-products-and-research`, no Issue; block in docs/roadmap-history/phase-04.md)

- F112: Issue #151 open, not started; criterion 1 of PBC 1.0; its full block under "Open features".

### Phase 5 — Four workstreams (change cycle `pbc-planning-change-four-workstreams`)

#### F114 — Editorial voice: the style guide with before-and-after examples (Issue #181, delivered; block in docs/roadmap-history/phase-05.md)

#### F115 — Editorial pilot on mechanics lessons 01 to 05, with the human approval gate (Issue #375 with its parts #392 to #395, delivered; block in docs/roadmap-history/phase-05.md)

#### F116 — Editorial principles in the authoring guide, the lesson template, and the review rubric (Issue #562, delivered; block in docs/roadmap-history/phase-05.md)

#### F117 — "Run this experiment": learner instructions without a website build (Issue #202, delivered; block in docs/roadmap-history/phase-05.md)

#### F118 — Verification audit and the record of the full run (Issue #180, delivered; block in docs/roadmap-history/phase-05.md)

#### F119 — Remove redundant verification and blanket local build obligations (Issue #185, delivered; block in docs/roadmap-history/phase-05.md)

#### F120 — Incremental `main`: the staged evidence and the decision record (Issue #196, delivered; block in docs/roadmap-history/phase-05.md)

- F121: no Issue, not approved; outside 1.0; its full block under "Open features".

### Phase 6 — The scientific atelier and the course atlas (change cycle `scientific-atelier-atlas`)

#### F122 — Governed visual agent skills: the audit, the pinned skills, the PBC Scientific Visualization skill, and the workflow contract (Issue #215, delivered; block in docs/roadmap-history/phase-06.md)

#### F123 — The atelier foundations: the design specification, tokens, typography and fonts, the shared header and footer, and the lesson template on one existing lesson (Issue #217, delivered; block in docs/roadmap-history/phase-06.md)

#### F124 — The home page of the atelier, with a static verified opening figure (Issue #238, delivered by pull request #252, replaced by F134; block in docs/roadmap-history/phase-06.md)

#### F125 — The map manifest and the static atlas: curated concepts and connections, the generated map with its textual equivalent (Issue #239, delivered by pull request #247, replaced by F133; block in docs/roadmap-history/phase-06.md)

#### F126 — The atlas interaction: the switch, selection, zoom, filters, and the phone's region selector (Issue #244, delivered by pull request #255, replaced by F133; block in docs/roadmap-history/phase-06.md)

#### F127 — The rollout: every lesson in the reading-column template, the capstone and supporting-page templates, and the final visual acceptance (Issue #675, delivered; block in docs/roadmap-history/phase-06.md)

- F128: no Issue, parked; outside 1.0; its full block under "Open features".

#### F129 — The scientific-figure and conceptual-diagram skill pilots, and the owner's decision on authoring integration (retired by the change cycle `current-state-and-history`, no Issue; block in docs/roadmap-history/phase-06.md)

Retired by requirements decision 45 (c): the question its conceptual-diagram pilot was to answer was decided and applied (the Diagram Design guidance is required wherever a conceptual diagram is produced, ADR 019 and ADR 023, and eleven merged features selected it), its scientific-figure pilot went to F170 (closed complete), and the extended F160 assesses every existing diagram under that guidance.


### Phase 7 — The risk-proportionate workflow (change cycle `risk-proportionate-workflow`)

#### F130 — Risk-proportionate workflow, part 1: the evidence lifecycle, the risk level, the merge-gate verification, intermediate Level 3 verification, the budget policy, and the time log (Issue #236, delivered; block in docs/roadmap-history/phase-07.md)

#### F131 — Risk-proportionate workflow, part 2: the review chain, the review fingerprint of the completion record and the handoff, and mechanical triage (Issue #241, delivered; block in docs/roadmap-history/phase-07.md)

### Phase 8 — The quieter site and the two-layer atlas (change cycle `site-navigation-and-atlas`)

#### F132 — Quieter navigation: a four-item menu, the secondary pages in the footer, About brought up to date (Issue #337, delivered; block in docs/roadmap-history/phase-08.md)

#### F133 — The Course Atlas as a two-layer navigation page: twelve sequence cards and the lessons of the selected one, with generated illustrations (Issue #338, delivered; block in docs/roadmap-history/phase-08.md)

#### F134 — Home as a landing page, Set up as Run the code, and a readable How we verify the science page (Issue #339, delivered; block in docs/roadmap-history/phase-08.md)

#### F135 — The glossary in context and a Suggest an improvement link on every lesson, through pre-filled issue forms (Issue #340, delivered; block in docs/roadmap-history/phase-08.md)

### Phase 9 — Part B: method paths that end in local scientific products (change cycle `part-b-scientific-products-and-research`)

#### F136 — Part B curriculum migration: four method paths, 34 core slots with product capstones, extension slots, and the published lessons re-slotted (Issue #370, delivered; block in docs/roadmap-history/phase-09.md)

#### F137 — The capstone evidence contract and the final-evaluation pilot on one existing task (Issue #359, delivered; block in docs/roadmap-history/phase-09.md)

#### F138 — The instrument contract and the simulator vertical slice of the Autonomous Physics Lab (Issue #360, delivered; block in docs/roadmap-history/phase-09.md)

#### F139 — The guided ACT route piloted on one real capstone feature, with the manual route verified (Issue #613, delivered; block in docs/roadmap-history/phase-09.md)

#### F140 — One-instrument feasibility spike and physical pilot (Issue #508, delivered; block in docs/roadmap-history/phase-09.md)

#### F141 — Path 1 foundations: from research question to experiment specification; building and verifying scientific simulation tools (Issue #561, delivered; block in docs/roadmap-history/phase-09.md)

#### F142 — Path 1: connecting simulators and instruments; measurement quality and multimodal observations (Issue #570, delivered; block in docs/roadmap-history/phase-09.md)

#### F143 — Path 1: a bounded experiment agent; adaptive and resumable measurement campaigns (Issue #580, delivered; block in docs/roadmap-history/phase-09.md)

#### F144 — Path 1: counterexamples, physical constraints, and falsification; traceable explanations and experiment reports (Issue #575, delivered; block in docs/roadmap-history/phase-09.md)

#### F145 — Capstone: the Autonomous Physics Lab (Issue #614, delivered; block in docs/roadmap-history/phase-09.md)

#### F146 — Path 2: unknown systems and competing models; system identification; noise, uncertainty, and identifiability (Issue #571, delivered; block in docs/roadmap-history/phase-09.md)

#### F147 — Path 2: hidden variables and failures of known laws; active experimental design; generalisation across systems (Issue #581, delivered; block in docs/roadmap-history/phase-09.md)

#### F148 — Capstone: the System Discovery Lab (Issue #642, delivered; block in docs/roadmap-history/phase-09.md)

#### F149 — Path 3: defining scientific quality; tasks and hidden test worlds; fair baselines and comparison protocols (Issue #566, delivered; block in docs/roadmap-history/phase-09.md)

#### F150 — Path 3: independent scoring and sealed evaluation; robustness and statistical uncertainty; failure analysis, reviewer evaluation, and regressions (Issue #574, delivered; block in docs/roadmap-history/phase-09.md)

#### F151 — Capstone: the Scientific Agent Testbench (Issue #667, delivered; block in docs/roadmap-history/phase-09.md)

#### F152 — Path 4: generating and selecting research ideas; from a question or publication to a research plan; literature, novelty, and evidence maps (Issue #585, delivered; block in docs/roadmap-history/phase-09.md)

#### F153 — Path 4: reproducible and resumable research pipelines; multi-agent investigation and scientific review (Issue #586, delivered; block in docs/roadmap-history/phase-09.md)

#### F154 — Path 4: discrepancies, ablations, and follow-up experiments; independently checkable reports and research memory (Issue #594, delivered; block in docs/roadmap-history/phase-09.md)

#### F155 — Capstone: the Scientific Research Workspace (Issue #619, delivered; block in docs/roadmap-history/phase-09.md)

### Phase 10 — The textbook layer (change cycle `textbook-layer`)

#### F156 — Course introductions: the source, the generator, and the pilot on Classical mechanics and the law-discovery path (Issue #372, delivered; block in docs/roadmap-history/phase-10.md)

#### F157 — The learning journey: the Course Atlas introduction and About (Issue #436, delivered; block in docs/roadmap-history/phase-10.md)

#### F158 — Home: orientation, the hero image from four Part A illustrations, and the first step (Issue #462, delivered; block in docs/roadmap-history/phase-10.md)

#### F159 — Introductions, batch 1: thermodynamics, waves and optics, electromagnetism (Issue #519, delivered; block in docs/roadmap-history/phase-10.md)

- F160: no Issue yet; extended by decision 45, criterion 2 of PBC 1.0; its full block under "Open features".

#### F161 — Introductions, batch 2: fluid dynamics, quantum physics (Issue #537, delivered; block in docs/roadmap-history/phase-10.md)

#### F162 — Introductions, batch 3: astrophysics, condensed matter and materials (Issue #538, delivered; block in docs/roadmap-history/phase-10.md)

#### F163 — Introductions, batch 4: the three other method paths (Issue #674, delivered; block in docs/roadmap-history/phase-10.md)

### Phase 11 — Teaching by construction (change cycle `teaching-by-construction`)

#### F164 — The PBC Physics Teaching skill and its selection rule (Issue #517, delivered; block in docs/roadmap-history/phase-11.md)

#### F165 — Didactic pilot on M1, `mechanics/01-kinematics-as-a-program` (Issue #532, delivered; block in docs/roadmap-history/phase-11.md)

#### F166 — Didactic pilot on M3, `mechanics/03-projectile-motion-with-drag` (Issue #527, delivered; block in docs/roadmap-history/phase-11.md)

#### F167 — Didactic pilot on M5, `mechanics/05-numerical-integrators`, and the review of the M1 to M5 sequence (Issue #545, delivered; block in docs/roadmap-history/phase-11.md)

#### F168 — Cross-course teaching calibration on four lesson archetypes (Issue #553, delivered; block in docs/roadmap-history/phase-11.md)

#### F169 — One cross-course teaching redesign (conditional) (Issue #556, delivered; block in docs/roadmap-history/phase-11.md)

#### F170 — Figure language: the six-class audit and the bounded style pilot (Issue #523, delivered; block in docs/roadmap-history/phase-11.md)

#### F171 — Figure language rollout (conditional) (Issue #544, delivered; block in docs/roadmap-history/phase-11.md)

#### F172 — Figure status, credits, and portable provenance: the pilot on AST8, MAT6, and one mixed figure of another course (Issue #524, delivered; block in docs/roadmap-history/phase-11.md)

#### F173 — Figure status and credit rollout (conditional) (Issue #531, delivered; block in docs/roadmap-history/phase-11.md)

#### F174 — Reading experience: the compact lesson header and the reproduction disclosure (Issue #518, delivered; block in docs/roadmap-history/phase-11.md)

#### F175 — Code presentation: exact selections, the generated signature, executed teaching code, the Source link, and annotated highlighting (Issue #529, delivered; block in docs/roadmap-history/phase-11.md)

#### F176 — Code-selection pilot on MAT6, W7, FL2, SA5, and one Lean lesson (Issue #533, delivered; block in docs/roadmap-history/phase-11.md)

- F177: no Issue, conditional; outside 1.0; its full block under "Open features".

- F178: no Issue, conditional; outside 1.0; its full block under "Open features".

- F179: no Issue, parked (#385); outside 1.0; its full block under "Open features".

### Phase 12 — Finishing up to PBC 1.0 (change cycle `current-state-and-history`)

- F180: no Issue yet; criteria 5, 7, and 8 of PBC 1.0; its full block under "Open features".

## Open features

The full blocks of every feature whose Issue is open or not yet created and
that is still wanted (Issue #676, decision Q6 of 2026-12-06), in ID order.

### F97 — Physical reasoning from video (AI8)

**Changed by the change cycle `current-state-and-history` (2026-12-12; requirements decision 45), before any Issue exists:** F113 is no longer a dependency: the
lessons of this phase were delivered without it. Capacity is not settled
for this lesson: the site already holds 127 lesson directories, the limit
of the owner's interim full-run gate, which requirements question 23
derives without the extension lessons of F97 and F110, so F97 would take
the count past 127 and needs the owner's capacity reassessment (question
23, ADR 014's note of 2026-11-15) before it starts. The lesson lives in
the strand of its primary subject and keeps every URL (Issue #676,
decision B1). F97 is outside the required scope of PBC 1.0 (decision 45
(b)).

**Since the change cycle `part-b-scientific-products-and-research` (2026-11-01; ADR 022 decision 2):** an
optional extension. AI8 is an extension slot of the path `reasoning`,
outside the core; the core video exercise, with quantitative extraction,
validation, and limits, is part of SA4 (F142). F97 is scheduled only when
the owner asks, after F142, and is never a dependency of the core; F142
is added to its dependencies by this change cycle, in the Dependencies
line below and in the Phase 4 table. Its block is otherwise unchanged.

**Source.** Change request section 5 (B1: AI8, new in revision 2) and
section 7.3 ("Video reasoning"); requirements decision 28 and non-goals.
Slot AI8 of the physics reasoning path; lesson in the strand of its
primary subject with `course: mechanics`.

**Goal.** For short motion clips the repository generates from verified
simulations (a bounce, a pendulum, a collision), or approved existing clips
with recorded rights, compare the direct multimodal-model observation,
conventional tracking with derived velocity and acceleration, and
agent-assisted simulation and prediction against the independent ground
truth; report trajectory and prediction errors, false causal claims,
confidence, and the limits of frame and sample rates. No webcam, upload,
hosted processing, or build-time model call.

**Dependencies.** F61, F62, F64 (the gates of this phase), F96, F06; F142 (since the change cycle
`part-b-scientific-products-and-research`: SA4's core video exercise
comes first); a rights record for any clip that is not generated.

**Acceptance criteria.** The lesson and agent rules; generated clips
labelled as generated and reproduced by the build; the tracking's offline
output deterministic and compared with the ground truth by a test; clips
within the on-demand payload budget and loaded only after a user action;
no clip of a person.

**Risk.** Medium. **Detailed implementation plan expected.** Yes.

### F110 — Agent-driven materials discovery (R5)

**Changed by the change cycle `current-state-and-history` (2026-12-12; requirements decision 45), before any Issue exists:** F113 is no longer a dependency: the
lessons of this phase were delivered without it. Capacity is not settled
for this lesson: the site already holds 127 lesson directories, the limit
of the owner's interim full-run gate, which requirements question 23
derives without the extension lessons of F97 and F110, so F110 would take
the count past 127 and needs the owner's capacity reassessment (question
23, ADR 014's note of 2026-11-15) before it starts. The lesson lives in
the strand of its primary subject and keeps every URL (Issue #676,
decision B1). F110 is outside the required scope of PBC 1.0 (decision 45
(b)).

**Since the change cycle `part-b-scientific-products-and-research` (2026-11-01; ADR 022 decision 2):** an
optional extension. R5 is an extension slot of the path
`autonomous-research`, outside the core; materials discovery with its
physical multi-objective constraints is also the optional materials track
of the Scientific Research Workspace (F155, its optional acceptance
criterion 5), which may reuse this lesson if it exists. F110 is scheduled only when the owner asks and is never a
dependency of the core; its block is otherwise unchanged.

**Source.** Change request section 5 (B4: R5 enhanced in revision 2).
Slot R5 of the autonomous research path; lesson in the strand of its
primary subject with `course: materials`.

**Goal.** Agents coordinating bounded, reproducible material-property
simulations of MAT1 to MAT4, comparing candidates against explicit
multi-objective physical constraints, with uncertainty and validation
discussed and a model's preference never treated as evidence.

**Dependencies.** F61, F62, F64 (the gates of this phase), F95, F18, F20.

**Acceptance criteria.** The lesson and agent rules; the constraint checks
recomputed by the build; the agent's ranking compared with the recomputed
one.

**Risk.** Medium. **Detailed implementation plan expected.** Yes, short.

### F112 — Curriculum completion audit

**Change of the change cycle `current-state-and-history` (2026-12-12;
requirements decision 45).** The reference curriculum has 116 core slots,
every one filled on 2026-12-12 (the generated region "Slot counts" above;
the slot table this block names is the two slot mappings of this roadmap).
F112 is criterion 1 of PBC 1.0 (decision 45 (b)): it runs after the F160
correction batches, together with the F160 book read. The dropped features
and the optional extensions F97 and F110, which are outside 1.0, are not
dependencies. The section "State at the change cycle
`part-b-scientific-products-and-research`" that the note below cites is in
`docs/roadmap-history/state-7-part-b-scientific-products-and-research.md`.
The goal and acceptance criteria below are not rewritten (Issue #151 is
open); the owner aligns the Issue's text after this cycle.

**Note of the change cycle `part-b-scientific-products-and-research` (2026-11-01).** Requirements decision
23 is amended: the reference curriculum has 116 core slots (81, 34, 1),
and ADR 022 adds extension slots outside the core. The audit counts the
core slots of the curriculum file at its time and lists the extension
slots apart with their state; its dependencies include F136 and the
Phase 9 features. The features this change cycle drops (F45, F49, F55,
F100, F101, F109, and F111) are not dependencies, although the
Dependencies line below still names them; the optional extensions F97
and F110 are dependencies only if the owner schedules them. Its Issue
#151 is brought in line by the planner after this planning is approved,
as a pre-start gate that mirrors these dependencies ("State at the change
cycle `part-b-scientific-products-and-research`", reconciliation notes);
the block below is kept as approved.

**Source.** Change request section 11 ("Curriculum completion") and
section 10 (Wave 4, "quality consolidation"); requirements "Project goal"
(the long-term target).

**Goal.** Establish whether the published inventory reconciles to the
reference curriculum, and say so without rounding. The audit classifies
every one of the 115 slots as one of: filled by a substantive published
lesson (the definition of done of section 11); a designated lab whose
dataset gate recorded defer or reject, with its dossier (requirements
decision 27: a lab is a target that the gate decides); a slot the human
removed from the reference structure by a recorded decision that changed
the curriculum file and the requirements' decision 23 (none exists
today); or outstanding. A slot whose feature was not scheduled, not
started, or not finished is outstanding, never deferred: the audit
reports what is missing and makes no scope decision. Completion
(requirements "Project goal"; change request section 11) is declared
only when no slot is outstanding; otherwise the audit is a status report
that lists the outstanding slots with their features. The audit also
establishes: eight courses navigable; sixteen designated labs, with the
gated ones' outcomes recorded and qualified separately from the core
slots; the four paths with valid lessons; the eleven revision-2 and
revision-3 additions and the seven enhancements present and
non-duplicative; a reproducibility audit of a sample of lessons across
courses from a fresh clone; a screen-reader pass of the path and a lesson
of each course; no published address broken.

**Dependencies.** F64 and every lesson feature of this phase (F66 to
F111, and F45, F49, F52, F53, F54, and F55 of the previous phase, which
fill slots). The audit may be run earlier as a status report; such a run
declares no completion.

**Acceptance criteria.** The audit recorded in `docs/release-readiness.md`
with the slot table of this roadmap updated; a test that every slot of
the curriculum file is classified as filled, gated (with the dossier that
records the gate's decision), removed by a recorded decision, or
outstanding, that the four classes add up to 115, and that "complete" is
written only when the outstanding class is empty; the gated labs listed
apart from the core slots with their dossiers; the sampled reproductions
byte-identical at displayed precision; the manual passes recorded.

**Risk.** Low. **Detailed implementation plan expected.** No.

### F113 — Bounded full verification: same-machine lesson shards of the build

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* A possible next step
(requirements questions 12 and 23). Capacity up to the 127 lessons of
the complete curriculum is met by the `build` timeout of 150 minutes,
not by this feature. F113 stays paused and open as a possible follow-up
(#150 open, its branch preserved); question 12 (closing it) stays open.

**Still paused by the change cycle `risk-proportionate-workflow`
(requirements decision 39, ADR 020 decision 8, 2026-10-19):** not
justified by lead-time evidence; Issue #150 stays open and the branch
preserved; no work on it is scheduled; it is reopened only at the owner's
triggers (42 lessons measured, the capacity decided at 44 at the latest,
or a complete run on `main` above 45 minutes).

**Paused by the change cycle `pbc-planning-change-four-workstreams`
(requirements decision 35, 2026-10-15).** The pull request #175 of this
feature was closed on 2026-10-15 without a merge, by the owner's decision
not to merge it as designed; Issue #150 stays open and the branch
`feature/150-bounded-full-verification-same` is preserved so that the
work stays inspectable. The feature is not restarted, not duplicated, and
not merged before the owner decides on ADR 017 (proposed by that cycle):
if ADR 017 is accepted, F121 supersedes this feature and Issue #150 is
closed non-destructively with a comment naming the record; if ADR 017 is
rejected, the owner chooses between resuming this feature and the raised
full-run timeout of unresolved question 10. The block below is the record
of the feature as approved on 2026-10-12 and is not rewritten, except
that where it quotes the 12-minute budget of its day (the measurement item
of "In scope" and acceptance criterion 5) it carries the bracketed note
"20 minutes since ADR 015", as the blocks of F01 and F58 do.

**Source.** ADR 014 decisions 7 and 11; ADR 012 decisions 2, 3, 4, 6, and
9; requirements, "Runtime and deployment constraints" (every push to
`main` executes and checks every lesson; the site is served from a
verified build of `main`; the planner sets a concrete budget); change
request section 15 (the cost per lesson).

**Problem.** The `build` job of ADR 012 holds the three executions of
every lesson (the build, the second build for determinism, the
reproduction in a fresh clone), which compare bytes and have to run on one
machine. It took 20 min 27 s with cold caches at twenty-two lessons; at
about 41 seconds per lesson it leaves the full-run budget of 35 minutes
at about 40 lessons and needs about 80 at 110, against a timeout of 45.
F61 makes a pull request pay for what it changed, but a run on `main`
and a full-run pull request still execute every lesson, and a run on
`main` that times out publishes nothing.

**Goal.** Implement ADR 014 decision 11: a full run executes the lessons
in same-machine lesson shards of at most 32 lessons, each making its
comparisons of bytes on its own machine, and one assembly renders the one
built site from their results, so that every job of a full run fits the
timeout at 110 lessons without a tolerance, a dropped check, or a raised
timeout. A lesson shard is a share of the lessons that the script derives
from their count; it is not the division of the built-site tests in
`tests/e2e/shards.json` (F58, ADR 012), which this feature leaves as it
is. "Shard" alone in this block means a lesson shard.

**User-visible outcome.** A push to `main`, and a pull request that is a
full run, finish within the job timeout at any size of the curriculum up
to 110 lessons; a contributor still sees one required check, `verify`;
the published site is still one site verified in full. Locally,
`./scripts/verify.sh` without options is unchanged.

**In scope.**

- The lesson-shard and assembly modes of `./scripts/verify.sh`:
  `--shard k/N` runs the group `build` on the k-th lesson shard, which the
  script assigns from the lesson list in a stable order with at most `S`
  lessons per shard, `S = 32` declared in `scripts/verify.conf` and `N`
  the ceiling of the lesson count over `S`, never read from a file; the
  assembly mode names the parts to assemble. Both are partial runs like
  `--only` and verify nothing by themselves; a run without options
  executes everything in one build on one machine, as today.
- The shard run: the Lean build in full; the execution of the share and
  its second execution for determinism; the render of the share's pages;
  the reproduction of each lesson of the share in a fresh clone against
  the pages and figure files this shard rendered; the publication of the
  part (the share's entries of the store, its rendered pages and figure
  files) with the checksum of every file, as a job artifact.
- The assembly: retrieve the parts; require that every file is the
  recorded one and that the parts cover every lesson exactly once; render
  every page from the union of the parts (and, on a pull request, the
  base for the unchanged lessons) without executing a scientific cell of
  any lesson, with the context of ADR 014 decision 9 from the current
  tree (if F61 kept the header and provenance helpers as executed cells,
  the assembly runs those context cells and nothing else of a lesson);
  the assembly's runner prepares what those context cells read, in
  particular the Lean build record the Lean excerpt helper checks
  (architecture, "Formal proof lesson"), restored from a shard's part
  and required equal across every part, or recreated by the Lean build,
  which is cheap with Mathlib's cache, the plan stating which; the
  assembly's cost is then the render cost F61 measured on a build of
  the same shape; render a second
  time and compare the bytes on the same machine; require that each
  lesson page equals the page its shard rendered and reproduced; upload
  the one site with its checksums (ADR 012 decision 6); on `main`,
  publish the base of F61 from the assembled results.
- The workflow: `build` becomes a matrix of lesson shards and `assemble`
  a job after them; the `e2e` jobs download the assembled site and keep
  their division of `tests/e2e/shards.json`; `deploy` is unchanged. The
  number of lesson shards is derived from the lesson count by the
  script, and the workflow's lesson-shard count equals that derivation (`N` the
  ceiling of the lesson count over `S`, ADR 014 decision 11), never more
  and never fewer: either a job computes the matrix from the script's
  output, or the matrix is static and is bumped exactly when the lesson
  count crosses a multiple of `S`, and the test asserts equality between
  the workflow's shards and the script's, so that an over-covering matrix
  fails as an under-covering one does (an idle shard still prepares a
  runner, and the requirement is a bounded full run, not a padded one);
  the feature chooses the simpler one that needs no permission and tests
  it.
- Tests in `tests/integration`: the lesson shards cover every lesson
  exactly once and none exceeds `S`; the workflow's lesson shards equal
  the script's; a
  failing shard fails `verify`; a missing, extra, or altered part fails
  the assembly; a lesson page that differs from its shard's fails the
  assembly; no shard uploads a Pages artifact; the tests marked
  `same_machine` run on the machine that computed the bytes they compare
  with (ADR 012 decision 4, extended); a local run without options is
  unchanged in meaning; workflow permissions stay `contents: read` with
  write scopes only in `deploy`.
- The measurement: one full run on `main` with warm caches and one with
  cold caches (as F58 measured), the time of every shard and of the
  assembly, the cost per lesson on the slowest runner of those runs,
  recorded in the pull request and in `docs/release-readiness.md`, with
  the projection to 110 lessons (four shards) against the 35-minute
  budget of ADR 014 decision 7, and the shard size `S = 32` confirmed or
  lowered from that cost. And, by the protocol of F61 criterion 1, three
  consecutive warm-cache pull requests that each change one lesson on
  the sharded workflow: their wall clock, the assembly's time, and the
  projection to 110 lessons, recorded in `docs/release-readiness.md`,
  because the assembly is a second step on the longest path of every
  pull request and the 12-minute budget of requirements decision 30 (20
  minutes since ADR 015) must
  be established on the workflow shape that persists.
- `docs/architecture.md` ("CI pipeline and time budget", "Inside one
  verification run"), `docs/deployment.md`, and `docs/development.md`
  updated; the status of ADR 012 and ADR 014 records the delivery.

**Out of scope.** Changing what any check checks; selecting the Lean
build (requirements, unresolved question 8); a tolerance in any
comparison of bytes; raising the job timeout, which is the fallback of ADR
014 decision 11 and needs a revision of that record; self-hosted runners;
changing the pull request budget (F61 sets it; criterion 5 re-measures
it on the sharded workflow).

**Dependencies.** F61 (the store, the selection, the regenerated context,
and the base, which the shards and the assembly reuse), F58.

**Acceptance criteria.**

1. A full run on `main` at the lesson count of its day, with warm caches
   and with cold caches, finishes with every job within 35 minutes; the
   times per shard and for the assembly, the cost per lesson on the
   slowest runner of those runs, and the projection to 110 lessons with
   every job within 35 minutes are
   recorded in `docs/release-readiness.md`; that cost confirms the shard
   size of 32 lessons or the feature lowers it (ADR 014 decision 7).
2. The published site is one site rendered by the assembly; every lesson
   page of it is byte-identical to the page its shard reproduced; the
   `e2e` jobs check that site and `deploy` publishes it; a test shows
   that no shard uploads a Pages artifact.
3. The lesson shards cover every lesson exactly once, none exceeds 32
   lessons, their number is derived from the lesson count and read from
   no file, and the workflow's lesson shards equal the script's; a test
   per property.
4. A failing shard, a missing or altered part, and a lesson page that
   differs from its shard's each fail `verify`; a test per case.
5. A pull request with a base runs the same jobs; a shard with nothing
   to execute finishes in its fixed cost; three consecutive warm-cache
   pull requests that each change one lesson, measured as F61 criterion
   1 measures them, finish within 12 minutes wall clock (20 minutes since
   ADR 015) on the sharded
   workflow, with their times, the assembly's time, and the projection
   to 110 lessons recorded in `docs/release-readiness.md`.
6. `./scripts/verify.sh` without options runs every check in one process
   on one machine as before; `--shard` and the assembly verify nothing by
   themselves; a test covers both.
7. Every group runs in exactly one job or one shard matrix; the tests
   marked `same_machine` run on the machine of the bytes they compare
   with; permissions are unchanged (the tests of F58 and F61 still pass).
8. The status of ADR 012 and ADR 014 records the delivery.

**Risk.** High. The feature changes the CI workflow and the deploy chain,
which need explicit human approval and security-focused review.
Technical risk: the assembly's render of a page from a shard's results
must equal the shard's render of it on another machine; the store holds
the executed outputs and the figure files as bytes, so the render should
not depend on the machine, and criterion 2 proves it on the hosted
runners. If it does not hold, the feature records the evidence and stops,
and the fallback of ADR 014 decision 11 is decided by the human as a
revision of that record.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The projections to 110 lessons and the four shards at 110 in this block are the design of their day: the full run now fits the one `build` job's timeout of 150 minutes up to 127 lessons (requirements question 23, Issue #543), and F113 stays paused, a possible next step. If it resumes, its plan projects to 127 lessons against the timeout of that day.

**Detailed implementation plan expected.** Yes.

### F121 — Incremental `main` and the exceptional full run, if ADR 017 is accepted

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Not approved
(requirements questions 9, 23, and 24). Capacity is met by the `build`
timeout of 150 minutes up to 127 lessons; incremental `main` and ADR 017
are explicitly not approved by that decision, and question 9 stays
unresolved. Every push to `main` keeps executing every lesson.

**Not started, by the change cycle `risk-proportionate-workflow`
(requirements decision 39, ADR 020 decision 8, 2026-10-19):** ADR 017
decisions 1 to 6 and 9 stay proposed and paused, not justified by
lead-time evidence, and this feature waits for the owner's triggers (42
lessons measured, the capacity decided at 44 at the latest, or a complete
run on `main` above 45 minutes) and the owner's acceptance.

**Conditional.** This feature starts only when the status of ADR 017 says
the owner accepted it, with the mitigations the owner required. If ADR
017 is rejected, this feature is dropped by that decision (its ID is never
reused), and the owner decides between F113 resumed and the raised timeout
of question 10.

**Source.** ADR 017 as accepted; requirements decision 35, "Runtime and
deployment constraints" (verification simplification under review),
unresolved questions 9, 10, and 12; change 4, "A", "B", and evidence items
2, 3, 4, 8, and 10.

**Goal.** Implement ADR 017 decisions 1 to 6 and 9 as accepted: a push to
`main` retrieves the previous verified base of `main` under the same
provenance rule as a pull request, inherits a lesson's results only under
the conditions of decision 1 including the environment identity, records
per-result origins and the derivation of the chain, publishes the
provenance record beside the checksums, rebuilds and verifies the whole
site, deploys exactly the verified artifact, executes everything on the
listed events and on request in one job under the approved timeout, and
supersedes F113 non-destructively.

**User-visible outcome.** None on the pages; the site's provenance record
tells an auditor, per lesson, on which commit and run its results were
executed. A push to `main` that merges a one-lesson pull request finishes
in about the time the pull request took.

**In scope.**

- The workflow: the `build` job of a `push` run on `main` fetches the
  latest accepted base (the same `scripts/fetch-base.sh` rule: a `push`
  run on `refs/heads/main` whose `verify` succeeded, by the run's record;
  `actions: read` on that job for pushes; no other permission); the
  selection with the environment identity; the record of the run says it
  verified `main` against a chain and names the base; the base candidate
  carries the origins and the derivation link; the provenance record is
  part of the site artifact.
- The forced complete execution by event: a changed shared input, a
  changed check identity, a changed environment identity (pins, image
  label), a chain older than the approved maximum age or deeper than the
  approved depth, a missing or rejected base; and on request through a
  manual dispatch of the workflow that passes no base; one `build` job
  under the approved timeout, restated as the lesson count grows.
- `./scripts/verify.sh`: a run on `main` with a base is a verification of
  `main` against a chain; a run without options is unchanged and verifies
  everything; the store, the digests, and the identities as in F61,
  extended by the environment identity and the origins.
- Tests per decision: the conditions of decision 1 (a test per
  condition), the provenance and rejection cases of decision 2, the
  environment identity of decision 3, what always executes (decision 4),
  the expiry and the chain limits (decision 5), the dispatch and the
  automatic full run (decision 6), the permissions, and that `deploy`
  publishes the verified artifact and builds nothing.
- The same-commit comparison of F120 repeated once on the delivered
  workflow and recorded; the one-lesson merge and the full run measured
  with warm caches and recorded against the budgets.
- `docs/architecture.md` ("Inside one verification run", "CI pipeline and
  time budget", the invariants that name "`main` verifies everything"),
  `docs/deployment.md`, `docs/development.md`; the statuses of ADR 014
  and ADR 017 record the delivery; Issue #150 closed with a comment that
  names ADR 017 and this feature, the branch and the closed pull request
  #175 kept; the requirements' statement that every push to `main`
  executes every lesson is amended through the owner's acceptance
  recorded in ADR 017, as the requirements provide, and any further
  wording change of the requirements is a change cycle, not this feature.

**Out of scope.** Lesson shards or any assembly; a scheduled audit;
changing what any check checks; selecting the Lean build (question 8);
self-hosted runners; a tolerance in any comparison of bytes.

**Dependencies.** F120 (the evidence and the accepted record), F119 (the
proportional local run the agents use alongside), and the owner's
acceptance of ADR 017.

**Acceptance criteria.**

1. A push to `main` that changes one lesson executes that lesson and
   inherits the others only when every condition of ADR 017 decision 1
   holds, shown by the run's record and a test per condition; any
   condition that fails executes the lesson, and the listed cases execute
   every lesson.
2. Each fail-closed case of F120 holds on the delivered workflow (tests
   and one recorded run per kind), including the environment identity and
   the chain's age and depth.
3. The provenance record of the published site names, per lesson, the
   run and commit that executed its results; the base carries origins and
   its derivation; no pull request artifact or unverified run becomes a
   base (tests); an inherited result keeps its origin through the chain.
4. `deploy` publishes the artifact CI verified and builds nothing (the
   F58 tests still pass); no second production build exists.
5. The exceptional full run is invocable by dispatch and automatic on the
   listed events, is one job, and finished under the approved timeout at
   the lesson count of the day in a recorded run.
6. The same-commit comparison repeated on the delivered workflow shows the
   documented provenance-specific differences only.
7. Workflow permissions are unchanged except `actions: read` where the
   base is read; the F58, F61, and new workflow tests pass;
   `./scripts/verify.sh` without options verifies everything (a test).
8. The one-lesson merge and the full run are measured and recorded; the
   architecture, the deployment and development guides, and the ADR
   statuses record the delivery; Issue #150 is closed non-destructively
   with the branch and pull request #175 preserved.

**Risk.** High: it changes the CI workflow, a permission, the meaning of a
run on `main`, and the publication guarantee, which need the owner's
explicit approval and security-focused review.

**Detailed implementation plan expected.** Yes.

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

### F160 — The review of every lesson, its corrections, and the book read

**Rewritten by the change cycle `current-state-and-history` (2026-12-12;
requirements decision 45 (a)), before any Issue exists.** The block of
the change cycle `textbook-layer` (a reading review at the end) is in
`docs/roadmap-history/phase-10.md`. F160 is criterion 2 of PBC 1.0.

**Source.** Requirements decision 45 (a); the owner's decisions of
2026-12-09 on Issue #676 (decisions 1, 2, 4, and 8, the clarifications,
the rubric and its calibration, the outcome and routing) and of
2026-12-05 (B4); the records of the assessment in `docs/reviews/f160/`.

**Goal.** Every one of the 127 lessons assessed and corrected where an
accepted finding justifies it, so that each reads as a fitting part of
the book: an interesting, natural, fitting introduction; natural and
interesting language; physical intuition; mathematics a learner can
follow; displayed code that teaches; and a rendered page that reads well
and is visually coherent. Good passages and lessons stay. A last book
read across the courses and paths closes the feature.

**In scope.**

- *The assessment*: done read-only on 2026-12-09 for all 127 lessons, with
  the editorial voice guide (`docs/editorial-voice.md`), the
  `pbc-physics-teaching` skill, the `pbc-scientific-visualization` skill
  where a figure is concerned, and the code-presentation rules of
  `docs/authoring.md`, on the rendered pages as well as the sources; its
  records are in `docs/reviews/f160/` (the rubric
  `docs/reviews/f160/rubric.md`, the group files, the register of
  2026-12-11). The teaching rules are review criteria here, with specific
  attention to the didactic relevance of displayed source code (B4); F160
  is the one assessment and correction of the published lessons against
  them, and no other migration of lessons exists beside it.
- *The rules of the corrections*: the rubric as calibrated (a finding is a
  weakness, its evidence, an action, and what stays, with a priority,
  necessary, desirable, or optional, and a status; no numerical score);
  the triage rule of 2026-12-09 (confirmed errors, concrete didactic
  improvements, irrelevant code, missing conclusions, and demonstrable
  display problems are corrected; subjective preferences without clear
  added value and optional extensions may be rejected or deferred; the
  owner sees the exceptions, the scientific escalations, the architecture
  decisions, and the cases with several solutions); every finding gets a
  disposition in the register.
- *Restructuring*: moving existing figures, experiments, explanations, and
  derivations, a better teaching order, and necessary conceptual bridges,
  when the scientific content and results stay; a small restructuring
  needs no Issue or cycle of its own. New conceptual diagrams and new
  visualisations of existing results, when the science and the results do
  not change; no required number of diagrams and no fixed share of code. A
  diagram F160 improves may carry a before-and-after comparison (F129's
  retirement, decision 45 (c)).
- *Code*: code that shows physics, mathematics, numerical methods, or a
  relevant analysis stays; table formatting and purely graphical code may
  go behind Source links; short functions are not shortened needlessly.
- *Older material*: the older figure style and the retired labels the
  assessment found; the wording of #715 on the agent session pages.
- *Introductions*: the introduction of every lesson, and the length and
  wording of the course and path introductions (#720, "Out of scope").
- *The batches*: 4 to 10 lessons per pull request by complexity, grouped by
  course or method path; the eleven batches of
  `docs/reviews/f160/optimised-pr-plan-2026-12-09.md` are a starting point,
  not a rule. One pull request per working day is a planning assumption,
  not a limit. Batches are prepared in parallel worktrees; one heavy local
  verification runs at a time.
- *The register*: a tracked file outside the frozen `docs/reviews/f160/`,
  updated by each batch pull request; its path is set by F160's plan. The
  copy in `docs/reviews/f160/register/` stays the record of 2026-12-11.
- *Acceptance*: the owner's didactic and visual acceptance per course or
  method path, not per batch: thirteen groups, the eight courses, the four
  method paths, and the Lean lessons as a group of their own.
- *The book read*: a last read across the courses and paths, with F112.

**Out of scope.** A finding that needs a change of scientific content (a
changed claim, equation, value, or result) is routed out of F160 to its
own Issue under the existing risk procedures (Level 3, ADR 020), as #706
and #709 were; central corrections went to #707 and #708. New
experiments, models, or lessons and a changed registration stay
separately scoped. The mobile presentation of #720. A new permanent
verification gate. No new large feature (decision 45 (b)).

**Dependencies.** #706, #707, #708, #709 (closed) and F127 part 2 (#675,
closed); this change cycle, approved, before the first batch merges (the
preparation may run before); the small Level 3 part of D3 (Issue #676)
that brings the authoring guide and the teaching skill in line with
decision 45 (a), before the first batch merges.

**Visual deliverables and skills.** Revised lessons: their sequence,
explanations, exercises, displayed code, figures, and conceptual diagrams.
Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design.
`pbc-physics-teaching` for every lesson; `pbc-scientific-visualization`
where a figure is assessed, moved, or added; `diagram-design` where a
conceptual diagram is. Scientific validation: the executed-output diff of
every pull request shows that no claim, equation, value, or output changed;
accessible fallback: the alt text and the textual equivalents of every
moved or new figure and diagram, checked by the existing checks.

**Acceptance criteria.**

1. Every finding of the register is dispositioned and traced to its pull
   request.
2. Every correction names its finding.
3. Every revision pull request records the diff of the executed outputs; a
   changed claim span, equation, value, or output followed the Level 3
   path of ADR 020 outside F160.
4. The owner has accepted every one of the thirteen groups.
5. Every lesson has a fitting introduction.
6. The book read is recorded, with every finding dispositioned.
7. The verification tier of every pull request passes: the targeted tier,
   and `--base` where front matter shown on other pages changes.

**Risk.** Medium (Level 2 per batch; Level 3 for a changed published claim,
which leaves F160).

**Detailed implementation plan expected.** Yes: one plan that sets the
batches from the register, and a short plan per batch.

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

### F180 — The PBC 1.0 release: the tag, the release note, the DOI policy, and the MVP leftovers with the accessibility audit

**Source.** Requirements decision 45 (b) (the owner's answer of
2026-12-12: one new small feature with the next free ID, not part of F112)
and question 7 (release citation and DOI); change cycle
`current-state-and-history`.

**Goal.** PBC 1.0 is released when its criteria are met: a tag, a release
note, and a DOI policy exist, the accessibility audit is completed, and the
evidence of every criterion of decision 45 (b) is recorded in one place.

**In scope.**

- The record of the eight criteria of decision 45 (b) and of the usable
  scientific products, each with its evidence (an Issue, a pull request, a
  run, a DOI); criterion 5 (CI on `main` green without a rerun) shown on
  the run of the release commit.
- The DOI policy that question 7 asks for (how a release is cited and
  whether it gets a DOI), proposed for the owner's decision; `CITATION.cff`
  brought in line with it.
- The MVP leftovers of `docs/release-readiness.md`: the human items not yet
  recorded, the screen-reader rows of the manual accessibility audit
  included, extended to the 1.0 site (the page types and one lesson of each
  course and method path).
- The release note: what 1.0 contains (the courses, the method paths, the
  products, the datasets with their DOIs), the known limits with their
  Issues, and what is outside 1.0.
- The tag and the GitHub release, made by the owner.

**Out of scope.** Any lesson or product change (a finding of the audit
that needs one goes to its own Issue, or blocks 1.0 only if it is a WCAG
2.1 AA failure); a new feature; a custom domain (question 3); the
copyright holder (question 5).

**Dependencies.** F112 (criterion 1) and F160 (criterion 2); #720 and
F127 part 2 (criterion 3); #676 D3a and D3b (criterion 4); the datasets'
DOIs (#633, #644, #699; criterion 6).

**Visual deliverables and skills.** None. Skills: none (a release and an
audit record; no page, figure, or diagram is produced).

**Acceptance criteria.**

1. Every criterion of decision 45 (b) is recorded as met with its
   evidence, in `docs/release-readiness.md` or the record its plan names.
2. The DOI policy is decided by the owner and recorded; `CITATION.cff`
   follows it.
3. The accessibility audit of the 1.0 site is completed and recorded, with
   every WCAG 2.1 AA failure corrected or a follow-up Issue for every
   observation that is not one.
4. The release note is published with the tag, which the owner makes.
5. The verification tier of the change passes.

**Risk.** Low (Level 1 or 2; Level 3 if `CITATION.cff` or a protected path
changes).

**Detailed implementation plan expected.** Yes, short.

## Slot mapping (change cycle `final-curriculum`)

Every slot of the reference curriculum (requirements decision 23) with the
lesson that fills it or the feature that will. "Published" names a lesson
`id`. A lab is published only after its dataset's go decision; a capstone's
historical comparison (FL10) is gated separately and is not a lab. The
teaching order inside a course may differ from the label order, as the
change request states (T6, T10, T11; EM4 and EM6 to EM9; FL1, FL4, FL9,
FL5, FL10; AST10 before AST4).

*Change of the change cycle `current-state-and-history` (2026-12-12).* The
status cells of both slot mappings are those of `site/curriculum.yaml` and
the lessons' front matter at `df57667`; the headings and the label rows are
unchanged. "Published" names the lesson `id` and the feature that delivered
it; every lab's dataset gate decided go. The Part B table of this mapping
is replaced by the next mapping (requirements decision 42); its status
cells say where each old label went.

### Part A, 81 slots

| Course | Slot | Working title | Kind | Status, feature |
|---|---|---|---|---|
| mechanics | M1 | Kinematics as a program | lesson | Published, `kinematics` (F02) |
| mechanics | M2 | Newton's laws | lesson | Published, `newtons-laws` (F04) |
| mechanics | M3 | Projectile motion with drag | lesson | Published, `projectile-with-drag` (F04) |
| mechanics | M4 | Harmonic oscillator | lesson | Published, `harmonic-oscillator` (F05) |
| mechanics | M5 | Numerical integrators | lesson | Published, `numerical-integrators` (F05, F30) |
| mechanics | M6 | Energy conservation | lesson | Published, `energy-conservation` (F06) |
| mechanics | M7 | Momentum and collisions | lesson | Published, `momentum-and-collisions` (F06) |
| mechanics | M8 | Kepler orbits | lesson | Published, `kepler-orbit` (F06) |
| mechanics | M9 | Double pendulum and chaos | lesson | Published, `double-pendulum-chaos` (F68) |
| mechanics | M10 | Lagrangian mechanics | lesson | Published, `lagrangian-mechanics` (F68) |
| mechanics | M11 | Hamiltonian mechanics | lesson | Published, `hamiltonian-mechanics` (F68) |
| mechanics | M12 | Resonance and driven oscillators | lesson | Published, `resonance` (F68) |
| mechanics | M13 | Many-body gravitation | lesson | Published, `many-body-gravitation` (F69) |
| mechanics | M14 | Nonlinear dynamics and bifurcations | lesson | Published, `nonlinear-dynamics-and-bifurcations` (F69) |
| mechanics | M17 | Rotational motion, torque, and angular momentum | lesson, revision 2 | Published, `rotational-motion` (F69) |
| mechanics | M15 | Experimental: real pendulum or accelerometer data | lab | Published, `pendulum-measurements` (F83) |
| mechanics | M16 | Experimental: GW150914 gravitational-wave strain | lab | Published, `gravitational-wave-strain` (F60) |
| thermodynamics | T0 | Gas from simple agents | lesson | Published, `particles-in-a-box` (F11, F70) |
| thermodynamics | T1 | Random walks and diffusion | lesson | Published, `random-walks-and-diffusion` (F70) |
| thermodynamics | T2 | Kinetic theory of gases | lesson | Published, `kinetic-theory-of-gases` (F70) |
| thermodynamics | T3 | Entropy and thermodynamic equilibrium | lesson | Published, `entropy-from-ensembles` (F70) |
| thermodynamics | T4 | Ising model and phase transitions | lesson | Published, `ising-model-and-phase-transitions` (F75) |
| thermodynamics | T5 | Molecular dynamics | lesson | Published, `molecular-dynamics` (F75) |
| thermodynamics | T6 | Heat conduction and diffusion | lesson, enhanced in revision 3 | Published, `heat-conduction-and-diffusion` (F76) |
| thermodynamics | T9 | Heat engines and thermodynamic cycles | lesson, revision 2 | Published, `heat-engines-and-thermodynamic-cycles` (F75) |
| thermodynamics | T10 | From finite differences to finite elements and meshes | lesson, revision 3 | Published, `from-finite-differences-to-finite-elements` (F76) |
| thermodynamics | T11 | Applied capstone: thermal engineering of an AI accelerator | capstone, revision 3 | Published, `thermal-engineering-of-an-ai-accelerator` (F87) |
| thermodynamics | T7 | Experimental: heat transfer measurements | lab | Published, `soil-temperature-measurements` (F84) |
| thermodynamics | T8 | Experimental: Brownian motion tracking | lab | Published, `brownian-motion-tracking` (F85) |
| waves | W1 | The wave equation | lesson | Published, `wave-equation` (F71) |
| waves | W2 | Interference and resonance | lesson | Published, `interference-and-resonance` (F71) |
| waves | W3 | Refraction and Snell's law | lesson | Published, `refraction-and-snells-law` (F77) |
| waves | W4 | Polarisation and Malus's law | lesson | Published, `polarisation-and-maluss-law` (F77) |
| waves | W5 | Diffraction and imaging | lesson | Published, `diffraction-and-imaging` (F77) |
| waves | W6 | Inverse optics | lesson | Published, `inverse-optics` (F77) |
| waves | W9 | Sound waves, resonance, and the Doppler effect | lesson, revision 2 | Published, `sound-and-the-doppler-effect` (F71) |
| waves | W7 | Experimental: real optical diffraction images | lab | Published, `lycopodium-diffraction-lab` (F52) |
| waves | W8 | Experimental: wave flume measurements | lab | Published, `wave-flume-lab` (F74) |
| electromagnetism | EM1 | Coulomb's law and electric fields | lesson | Published, `electric-fields-and-potential` (F72) |
| electromagnetism | EM2 | Lorentz force and charged particles | lesson | Published, `charged-particles-in-fields` (F72) |
| electromagnetism | EM3 | Faraday's law and induction | lesson | Published, `faradays-law-and-induction` (F72) |
| electromagnetism | EM4 | Maxwell's equations and FDTD | lesson | Published, `maxwells-equations-and-fdtd` (F78) |
| electromagnetism | EM5 | RLC circuits and resonance | lesson | Published, `rlc-circuits-and-resonance` (F78) |
| electromagnetism | EM6 | Waveguides and electromagnetic resonances | lesson, enhanced in revision 3 | Published, `waveguides-and-antenna-basics` (F78) |
| electromagnetism | EM7 | Experimental: microwave S-parameters | lab | Published, `microwave-sparameter-lab` (F54) |
| electromagnetism | EM8 | Experimental: real RLC circuit measurements | lab | Published, `rlc-circuit-measurements` (F86) |
| electromagnetism | EM9 | Applied capstone: adaptive phased-array beam steering | capstone, revision 3 | Published, `adaptive-phased-array-beam-steering` (F80) |
| fluids | FL1 | Advection and diffusion | lesson | Published, `advection-and-diffusion` (F73) |
| fluids | FL2 | Navier-Stokes fundamentals | lesson | Published, `navier-stokes-fundamentals` (F79) |
| fluids | FL3 | Vortex formation and flow around obstacles | lesson | Published, `vortex-formation-and-flow-around-obstacles` (F79) |
| fluids | FL4 | Shock waves and Burgers' equation | lesson | Published, `shock-waves-and-burgers-equation` (F73) |
| fluids | FL5 | Shallow-water equations | lesson, enhanced in revision 3 | Published, `shallow-water-equations` (F73) |
| fluids | FL6 | Particle-based fluid simulation | lesson | Published, `particle-based-fluid-simulation` (F79) |
| fluids | FL9 | Finite-volume methods and conservation laws | lesson, revision 2 | Published, `finite-volume-methods-and-conservation-laws` (F73) |
| fluids | FL7 | Experimental: particle image velocimetry | lab | Published, `cylinder-wake-piv-lab` (F53) |
| fluids | FL8 | Experimental: real turbulence or flow measurements | lab | Published, `turbulent-boundary-layer-measurements` (F108) |
| fluids | FL10 | Applied capstone: reconstructing the 2025 Kamchatka tsunami | capstone, revision 3 | Published, `reconstructing-the-2025-kamchatka-tsunami` (F88) |
| quantum | Q1 | Schrödinger equation | lesson | Published, `schrodinger-equation` (F89) |
| quantum | Q2 | Quantum tunnelling | lesson | Published, `quantum-tunnelling` (F89) |
| quantum | Q3 | Quantum harmonic oscillator | lesson | Published, `quantum-harmonic-oscillator` (F89) |
| quantum | Q4 | Spin and Stern-Gerlach measurements | lesson | Published, `spin-and-stern-gerlach` (F90) |
| quantum | Q5 | Quantum entanglement, Bell and CHSH | lesson, enhanced in revision 2 | Published, `quantum-entanglement` (F90) |
| quantum | Q6 | Open quantum systems and decoherence | lesson | Published, `open-quantum-systems` (F90) |
| quantum | Q7 | Experimental: atomic spectroscopy | lab | Published, `atomic-spectroscopy` (F102) |
| quantum | Q8 | Experimental: quantum measurement statistics | lab, enhanced in revision 2 | Published, `quantum-measurement-statistics` (F103) |
| astrophysics | AST1 | Three-body problem | lesson | Published, `three-body-problem` (F91) |
| astrophysics | AST2 | Modified gravity | lesson | Published, `modified-gravity` (F91) |
| astrophysics | AST3 | Gravitational lensing | lesson | Published, `gravitational-lensing` (F91) |
| astrophysics | AST10 | Special relativity and spacetime | lesson, revision 2 | Published, `special-relativity` (F92) |
| astrophysics | AST4 | Relativistic orbits | lesson | Published, `relativistic-orbits` (F92) |
| astrophysics | AST5 | Cosmic expansion and redshift | lesson | Published, `cosmic-expansion` (F92) |
| astrophysics | AST6 | Gravitational-wave chirp simulation | lesson | Published, `gravitational-wave-chirp` (F93) |
| astrophysics | AST7 | Exoplanet transit simulation | lesson | Published, `exoplanet-transit` (F93) |
| astrophysics | AST8 | Experimental: real exoplanet light curves | lab | Published, `exoplanet-light-curves` (F104) |
| astrophysics | AST9 | Experimental: galaxy rotation curves | lab | Published, `galaxy-rotation-curves` (F105) |
| materials | MAT1 | Crystal lattices and phonons | lesson | Published, `crystal-lattices-and-phonons` (F94) |
| materials | MAT2 | Electronic band structure | lesson | Published, `electronic-band-structure` (F94) |
| materials | MAT3 | Elasticity and deformation | lesson | Published, `elasticity-and-deformation` (F95) |
| materials | MAT4 | Defects and material properties | lesson | Published, `defects-and-material-properties` (F95) |
| materials | MAT5 | Experimental: X-ray diffraction data | lab | Published, `xray-diffraction-lab` (F106) |
| materials | MAT6 | Experimental: stress-strain measurements | lab | Published, `stress-strain-measurements` (F107) |

Count: 17 + 12 + 9 + 9 + 10 + 8 + 10 + 6 = 81, of which 16 labs and 3
capstones.

### Part B, 33 slots

| Path | Slot | Working title | Status, feature |
|---|---|---|---|
| physics reasoning and scientific agents | AI0 | LLM agent designs a projectile experiment | Retired by F136; now SA5, `agent-experiment` |
| physics reasoning and scientific agents | AI1 | Agent-assisted physics simulation development | Retired by F136; scope in SA2 |
| physics reasoning and scientific agents | AI2 | Scientific code verification and debugging | Retired by F136; now SA2, `verifying-scientific-code` |
| physics reasoning and scientific agents | AI3 | Counterexample hunting | Retired by F136; now SA7, `counterexample-hunter` |
| physics reasoning and scientific agents | AI4 | Multi-agent scientific review | Retired by F136; now RR5, `scientific-review` |
| physics reasoning and scientific agents | AI5 | Agent-assisted real experimental physics | Retired by F136; scope in SA3, SA4, SA6, SA9 |
| physics reasoning and scientific agents | AI6 | Multimodal physics reasoning (still images; enhanced in revision 2) | Extension slot since F136; published, `multimodal-physics-reasoning` |
| physics reasoning and scientific agents | AI7 | Interpretable physics explanations and constraints | Retired by F136; now SA8, `interpretable-physics-explanations` |
| physics reasoning and scientific agents | AI8 | Physical reasoning from video (revision 2) | Extension slot since F136; open (optional) |
| scientific law discovery | D1 | Black-box physics: discovering force laws | Extension slot since F136; published, `black-box-force-law` |
| scientific law discovery | D2 | Physics without prior knowledge | Retired by F136; now MD1, `prior-knowledge-in-discovery` |
| scientific law discovery | D3 | Discovering modified physical laws | Extension slot since F136; published, `modified-force-law` |
| scientific law discovery | D4 | Discovering gravity from experiments | Extension slot since F136; published, `discovering-gravity` |
| scientific law discovery | D5 | Unknown physical worlds | Extension slot since F136; published, `unknown-physical-worlds` |
| scientific law discovery | D6 | Inverse physics: parameter discovery and uncertainty (enhanced in revision 2) | Retired by F136; now MD2, `inverse-physics` |
| scientific law discovery | D7 | Symbolic regression for physical laws | Retired by F136; now MD3, `symbolic-regression` |
| scientific law discovery | D8 | Discovering differential equations | Retired by F136; now MD4, `discovering-differential-equations` |
| scientific law discovery | D9 | Active experimental design (enhanced in revision 2) | Retired by F136; now MD8, `experimental-design-agent` |
| scientific law discovery | D10 | Scientific discovery under measurement noise | Retired by F136; now MD5, `discovery-under-noise` |
| scientific law discovery | D11 | Hidden forces and unobserved variables | Retired by F136; now MD6, `hidden-variables` |
| scientific law discovery | D12 | Generalisation to unseen physical systems | Retired by F136; now MD9, `generalisation-to-unseen-systems` |
| scientific law discovery | D13 | Discovering conservation laws and physical invariants (revision 2) | Retired by F136; now MD7, `discovering-conservation-laws` |
| physics agent benchmarking | EV1 | Physics reasoning benchmarks (enhanced in revision 2) | Retired by F136; scope in AE1, AE2 |
| physics agent benchmarking | EV2 | Interactive discovery benchmarks (enhanced in revision 2) | Retired by F136; now AE2, `interactive-discovery-benchmarks` |
| physics agent benchmarking | EV3 | Agent versus non-agent baselines | Retired by F136; now AE3, `agent-versus-non-agent-baselines` |
| physics agent benchmarking | EV4 | Robustness, cost, and sample efficiency | Retired by F136; scope in AE1, AE5 |
| physics agent benchmarking | EV5 | Scientific failure analysis | Retired by F136; scope in AE6 |
| autonomous scientific research | R1 | Automated physics analysis pipelines | Retired by F136; now RR4, `automated-analysis-pipelines` |
| autonomous scientific research | R2 | Scientific evidence maps | Retired by F136; scope in RR3 |
| autonomous scientific research | R3 | Scientific literature and reproducible evidence | Retired by F136; scope in RR3, RR7 |
| autonomous scientific research | R4 | Reproducing a physics paper with multiple agents | Retired by F136; scope in RR5, RR8 |
| autonomous scientific research | R5 | Agent-driven materials discovery (enhanced in revision 2) | Extension slot since F136; open (optional) |
| autonomous scientific research | R6 | Autonomous physics research challenge | Retired by F136; scope in RR8 |

Count: 9 + 13 + 5 + 6 = 33.

### The Lean slot and the lessons beyond the baseline

| Slot | Working title | Status |
|---|---|---|
| L1 | Proving what the simulation showed | Published, `proving-what-the-simulation-showed` (F08) |
| none | Momentum in a collision, proved | Published, `collision-momentum-proved` (F17) |
| none | What symplectic Euler conserves | Published, `symplectic-euler-conserved-energy` (F17) |
| none | Lean exercises on your machine | Published, `lean-exercises-on-your-machine` (F21) |
| none | The chirp law, proved | Published, `chirp-law-proved` (F56) |
| none | Agent-assisted theorem proving | Published, `agent-proposed-proof` (F22) |

Total: 81 + 33 + 1 = 115 slots; 119 lessons and more when complete, the
Lean lessons beyond the baseline included and never hidden. Since requirements
decision 42 the core has 116 slots (the next mapping); five Lean lessons
are beyond the baseline.

### Enhancements of existing slots (revision 2), no new slot

| Enhancement | Where it is delivered |
|---|---|
| D6 identifiability, parameter correlations, held-out uncertainty | Delivered by F23 (`pbc.data.fit` and `pbc.data.inverse`) |
| D9 hypothesis-discriminating information gain under a budget, simulated only | Delivered by F20 (`pbc.agents.design`) |
| AI6 still-image affordances and counterfactuals | Delivered by F96 |
| EV1 physical-tool understanding separated from software interfaces | F100 dropped; delivered in AE1 and AE2 by F149 |
| EV2 full, partial, and no prior-knowledge comparisons under one protocol | Delivered by F81, on F65's protocol |
| R5 physical multi-objective constraints | F110, an optional extension, not started |
| Q5 Bell and CHSH inequalities, with Q8 using eligible data only if the gate approves it | Delivered by F90 (Q5) and F103 (Q8) |

## Slot mapping (change cycle `part-b-scientific-products-and-research`)

Requirements decision 42 replaces the Part B part of the slot mapping
above; the Part A slots, the Lean slot, and the lessons beyond the
baseline are unchanged. The labels are ADR 022's proposal, approved with
the curriculum file in F136 (question 20). "Published" names a lesson
`id`; "extended by" names the feature that delivers the slot's new
outcome on that lesson. The curriculum file holds these slots since
F136 (#370).

### Part B core, 34 slots

| Slot | B-code | Path | Working title | Kind | Status, feature |
|---|---|---|---|---|---|
| SA1 | B1.1 | `reasoning` | From research question to experiment specification | lesson | Published, `experiment-specification` (F141) |
| SA2 | B1.2 | `reasoning` | Building and verifying scientific simulation tools | lesson | Published, `verifying-scientific-code` (was AI2); extended by F141 |
| SA3 | B1.3 | `reasoning` | Connecting simulators and instruments | lesson | Published, `simulators-and-instruments` (F142) |
| SA4 | B1.4 | `reasoning` | Measurement quality and multimodal observations | lesson | Published, `measurement-quality` (F142) |
| SA5 | B1.5 | `reasoning` | Building a bounded experiment agent | lesson | Published, `agent-experiment` (was AI0); extended by F143 |
| SA6 | B1.6 | `reasoning` | Running adaptive and resumable measurement campaigns | lesson | Published, `measurement-campaigns` (F143) |
| SA7 | B1.7 | `reasoning` | Counterexamples, physical constraints, and falsification | lesson | Published, `counterexample-hunter` (was AI3); extended by F144 |
| SA8 | B1.8 | `reasoning` | Traceable explanations and experiment reports | lesson | Published, `interpretable-physics-explanations` (was AI7); extended by F144 |
| SA9 | B1.C | `reasoning` | Capstone: Autonomous Physics Lab | product capstone | Published, `autonomous-physics-lab` (F145, F138) |
| MD1 | B2.1 | `law-discovery` | Unknown systems, priors, and competing models | lesson | Published, `prior-knowledge-in-discovery` (was D2); extended by F146 |
| MD2 | B2.2 | `law-discovery` | Parameter discovery and system identification | lesson | Published, `inverse-physics` (was D6); extended by F146 |
| MD3 | B2.3 | `law-discovery` | Discovering functional forms with symbolic regression | lesson | Published, `symbolic-regression` (was D7); extended by F146 (operator choices) |
| MD4 | B2.4 | `law-discovery` | Discovering differential equations | lesson | Published, `discovering-differential-equations` (was D8); extended by F147 (state selection) |
| MD5 | B2.5 | `law-discovery` | Noise, uncertainty, and identifiability | lesson | Published, `discovery-under-noise` (was D10); extended by F146 |
| MD6 | B2.6 | `law-discovery` | Hidden variables and failures of known laws | lesson | Published, `hidden-variables` (was D11); extended by F147 |
| MD7 | B2.7 | `law-discovery` | Discovering conservation laws and invariants | lesson | Published, `discovering-conservation-laws` (was D13); reused |
| MD8 | B2.8 | `law-discovery` | Active experimental design | lesson | Published, `experimental-design-agent` (was D9); extended by F147 |
| MD9 | B2.9 | `law-discovery` | Generalisation across signals, regimes, and systems | lesson | Published, `generalisation-to-unseen-systems` (was D12); extended by F147 |
| MD10 | B2.C | `law-discovery` | Capstone: System Discovery Lab | product capstone | Published, `system-discovery-lab` (F148) |
| AE1 | B3.1 | `benchmarking` | Defining scientific quality | lesson | Published, `defining-scientific-quality` (F149) |
| AE2 | B3.2 | `benchmarking` | Building tasks and hidden test worlds | lesson | Published, `interactive-discovery-benchmarks` (was EV2); extended by F149 |
| AE3 | B3.3 | `benchmarking` | Fair baselines and comparison protocols | lesson | Published, `agent-versus-non-agent-baselines` (was EV3); extended by F149 |
| AE4 | B3.4 | `benchmarking` | Independent scoring, sealed evaluation, and provenance | lesson | Published, `independent-scoring-and-sealed-evaluation` (F150) |
| AE5 | B3.5 | `benchmarking` | Robustness and statistical uncertainty | lesson | Published, `robustness-and-statistical-uncertainty` (F150) |
| AE6 | B3.6 | `benchmarking` | Failure analysis, reviewer evaluation, and regressions | lesson | Published, `failure-analysis-and-reviewer-evaluation` (F150) |
| AE7 | B3.C | `benchmarking` | Capstone: Scientific Agent Testbench | product capstone | Published, `scientific-agent-testbench` (F151) |
| RR1 | B4.1 | `autonomous-research` | Generating and selecting research ideas | lesson | Published, `generating-and-selecting-research-ideas` (F152) |
| RR2 | B4.2 | `autonomous-research` | From a question or publication to a research plan | lesson | Published, `from-question-to-research-plan` (F152) |
| RR3 | B4.3 | `autonomous-research` | Literature, novelty assessment, and evidence maps | lesson | Published, `literature-and-evidence-maps` (F152) |
| RR4 | B4.4 | `autonomous-research` | Reproducible and resumable research pipelines | lesson | Published, `automated-analysis-pipelines` (was R1); extended by F153 |
| RR5 | B4.5 | `autonomous-research` | Multi-agent investigation and scientific review | lesson | Published, `scientific-review` (was AI4); extended by F153 |
| RR6 | B4.6 | `autonomous-research` | Discrepancies, ablations, and follow-up experiments | lesson | Published, `discrepancies-and-follow-up-experiments` (F154) |
| RR7 | B4.7 | `autonomous-research` | Independently checkable reports and research memory | lesson | Published, `checkable-reports-and-research-memory` (F154) |
| RR8 | B4.C | `autonomous-research` | Capstone: Scientific Research Workspace | product capstone | Published, `scientific-research-workspace` (F155) |

Count: 9 + 10 + 7 + 8 = 34 (30 taught, 4 capstones), all 34 published on
2026-12-12; every feature this table names is delivered, the extensions of
the reused lessons included. Total: 81 + 34 + 1 = 116 core slots.

### Part B extension slots, outside the core

| Slot | Path | Working title (unchanged) | Status |
|---|---|---|---|
| AI6 | `reasoning` | Multimodal physics reasoning | Published, `multimodal-physics-reasoning` (F96) |
| AI8 | `reasoning` | Physical reasoning from video | Planned; F97, only when the owner asks |
| D1 | `law-discovery` | Black-box physics: discovering force laws | Published, `black-box-force-law` (F66) |
| D3 | `law-discovery` | Discovering modified physical laws | Published, `modified-force-law` (F66) |
| D4 | `law-discovery` | Discovering gravity from experiments | Published, `discovering-gravity` (F99) |
| D5 | `law-discovery` | Unknown physical worlds | Published, `unknown-physical-worlds` (F99) |
| R5 | `autonomous-research` | Agent-driven materials discovery | Planned; F110, only when the owner asks |

At this cycle the lesson `equations-from-noisy-trajectories` (F67) stayed
without a slot and was counted with the lessons beyond the core; since the
owner's decision of 2026-12-09 it fills D14 (the note below).

*Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* The lesson
`equations-from-noisy-trajectories` no longer stays without a slot: it
fills the new extension slot D14 of `law-discovery` ("Equations from noisy
trajectories", published), the first of its extensions: its one prerequisite is MD4,
whose sentences on measurement noise name it. Its address, identifier,
strand, order, and course are unchanged; the label D14 is new, never one of
the retired labels below. The same decision orders the method paths
`autonomous-research` before `benchmarking`, whose lessons build on it (AE6
on RR5), and makes the order of the curriculum file the one didactic order
that every page shows, Previous and Next included (Issue #708).

### Retired Part B labels

Never reused. AI0 (now SA5), AI1 (scope in SA2), AI2 (now SA2), AI3 (now
SA7), AI4 (now RR5), AI5 (scope in SA3, SA4, SA6, SA9), AI7 (now SA8), D2
(now MD1), D6 (now MD2), D7 (now MD3), D8 (now MD4), D9 (now MD8), D10
(now MD5), D11 (now MD6), D12 (now MD9), D13 (now MD7), EV1 (scope in
AE1, AE2), EV2 (now AE2), EV3 (now AE3), EV4 (scope in AE1, AE5), EV5
(scope in AE6), R1 (now RR4), R2 (scope in RR3), R3 (scope in RR3, RR7),
R4 (scope in RR5, RR8), R6 (scope in RR8): 26 labels. With the seven
extension slots, 33 old labels accounted for. "Now" means the published
lesson moved to that slot; "scope in" means the unpublished outcome moved.

The path titles of the rows above: `reasoning`, reliable scientific
agents and experiment automation; `law-discovery`, physical model
discovery through active experiments; `benchmarking`, scientific agent
evaluation and improvement; `autonomous-research`, reproducible research
with agents.

### Enhancements of existing slots and deliberate extensions (decision 26 as amended)

| Outcome | Where it is delivered |
|---|---|
| AI6 still-image affordances and counterfactuals | Published (F96, extension AI6); the core multimodal outcome in SA4 (F142) and AE2 (F149) |
| AI8 video inference | Core exercise in SA4 (F142); full video inference the optional extension AI8 (F97) |
| D13 invariant discovery | A dedicated core lesson, MD7 (published) |
| D4 gravity discovery | The extension D4 (published); linked from MD2 and MD3 |
| EV1 physical-tool understanding separated from software interfaces | AE1 (F149) |
| EV2 prior-knowledge comparisons | AE2 and AE3 (F149) |
| R5 physical multi-objective constraints | The optional materials track of RR8 (F155) and the extension R5 (F110) |

## Not on the roadmap

The requirements' non-goals stay excluded: accounts and server-side learner
data, any backend, analytics and tracking, in-browser Python and hosted
notebooks, formal verification of the Python code, certification or grading
that leaves the browser, languages other than English, a mobile app, hosted
or runtime LLM calls and any tutor or chat on the site, marketing surfaces
of any kind, outreach campaigns, a repository transfer or a changed Pages
URL, changed copyright or licence holders, bundled large or restricted
datasets, and any claim that a proof establishes a measurement or that
every experiment has an LLM or Lean counterpart. Since the change cycle
`final-curriculum`, also: lessons that build sensor experiments, record
audio, collect classroom or smartphone data, control instruments, or
operate a physical laboratory (since the change cycle
`part-b-scientific-products-and-research`, with one bounded exception:
the Autonomous Physics Lab and the System Discovery Lab may control a
learner's own low-voltage instrument locally, optionally, behind the
instrument contract of ADR 022, never in the site, the build, or CI); a
mathematics curriculum, a
physics-informed machine-learning track, or a generic AI or
machine-learning curriculum; the nuclear and particle, plasma, and
geophysics and climate expansions; a capstone presented as a calibrated
digital twin, a fabricated or validated device, or an operational
forecast, and any applied capstone beyond T11, EM9, and FL10 (the four
product capstones of the method paths are added by decision 42); a heavyweight
solver as a mandatory build or CI dependency; and stock, hand-copied, or
externally hosted images (the exclusion of decorative images and
animation that stood here until 2026-10-17 is superseded by the asset
classes of requirements decision 37 and ADR 018 since the change cycle
`scientific-atelier-atlas`: interface artwork, conceptual illustrations,
and accessible animation are allowed where that record says, nothing for
decoration's own sake). Since the change cycle
`pbc-planning-change-four-workstreams`, also: a uniform editorial register
forced on every lesson, a rewrite of the whole curriculum in one feature,
a mandatory editorial agent, optimisation against AI-content detectors;
any instruction in maintained documentation to rebuild or preview the
website locally, relocated or not; an automatic scheduled full
verification audit, a new sharding mechanism, or substantial verification
infrastructure without separate evidence and the owner's approval; and the
removal of the internal CI site build, the deployment of the verified
artifact, provenance, accessibility, scientific checks, or the ability to
run complete verification. Since the change cycle
`scientific-atelier-atlas`, also: a frontend framework, a Node or
JavaScript bundler, a second site generator, KaTeX or another equation
renderer in place of native MathML, a backend, authentication, a hosting
migration, a runtime service, or a paid model or API requirement for the
atelier, the atlas, or the skills; a CAD or parametric-modelling tool
(FreeCAD, OpenSCAD) as a skill or dependency; routine animation rendering
in CI; a generated raster image as the map's navigation surface; browser
storage for the map's controls; an experiment gallery before enough real
browser experiments exist, empty or linking to experiments that do not
exist; JavaScript physics or illustrative motion on the home page that
the build did not verify; a globally installed or run-time-fetched agent
skill, a third-party installer in CI, or a skill as a dependency of the
build, the deployment, or any CI job; an additional mandatory review agent or a change to the owner
approval hierarchy; a Manim pilot without the owner's named explanation;
a narrative structure imposed on every lesson by the redesign; and a
curriculum change by way of the map manifest. Since the change cycle
`risk-proportionate-workflow`, also: any weakening of the digest, the
selection, the base provenance, the build, the deployment, or the
determinism guarantees, of the complete CI run on every pull request and
push, or of independent review by a different model, for the sake of lead
time; a new mandatory agent or a new mandatory reporting gate in the
feature workflow; a workflow rule that an agent can satisfy with its own
assertion of the owner's approval, or an approval mechanism that rests on
the authorship of a comment or on a flag; a changed-lines threshold or a
general-purpose impact graph for delta reviews; mandatory optimisation
work started by an exceeded time budget, or any budget response that
changes scientific content; further work on ADR 017, F113, F120, or F121
before the owner's triggers; concurrent changes to the workflow scripts;
and an agent that changes repository settings, creates accounts, or sets
up the owner-approval mechanism. Since the change cycle
`site-navigation-and-atlas`, also: a form on the site that creates GitHub
issues for a visitor without an account, or any server, serverless
endpoint, or stored credential for it, until the owner decides question
16 through its own change; a measurement of which hero headline works
better, or any collector for it; browser storage of the open sequence or
the hero's variant; an image as the only navigation surface of the atlas
or the hero; text, numbers, or formulas in the pixels of interface
artwork; raster artwork in a lesson's body or presented as evidence;
rendering the illustrations in the build or in CI; and committed masters,
intermediates, or option boards. Since the change cycle
`part-b-scientific-products-and-research`, also: a hosted product, cloud
deployment, user management, billing, upload endpoint, or instrument
connection on the site; a paid model or hardware as a requirement of any
essential outcome; autonomous mains-voltage work, unrestricted
actuation, or automatic rewiring without separately scoped switching
hardware; a purchase without the owner's decision; a certified-instrument
claim; a public preprint platform; a guaranteed novelty claim;
microservices or a general scientific platform as a prerequisite; the
wholesale adoption of an external framework or a copied implementation
without a pinned version, a licence check, and recorded evidence; ACT
internals as a prerequisite, or a PBC dependency on an unimplemented ACT
capability; and a global reproducibility tolerance for live
measurements. Since the change cycle `textbook-layer`, also: a rewrite of
the published lessons or a boilerplate transition on every page; new
capstones or lessons, or a change of an equation or a verified output,
as part of the textbook layer; a CMS, a backend, or runtime AI content; a
lesson list, count, or publication state written in an introduction, the
journey, or the Home copy; new learner state or telemetry; a measurement
of which hero image works better, browser storage of the hero image, or
an animated hero; and the legacy-format migration of `agents-llm/02` to
`/04` and `mechanics/09`, which is its own Issue after F136. The exclusion of "a generated raster
image as the map's navigation surface" and "browser storage for the map's
controls" of the change cycle `scientific-atelier-atlas` is read for the
atlas and the hero as this sentence states it. Adding any of them is a
requirements change that returns to Project Grill.

*Change of the change cycle `current-state-and-history` (2026-12-12;
requirements decision 45 (a)).* "A rewrite of the published lessons" of the
change cycle `textbook-layer` does not exclude F160, which assesses every
lesson and corrects it where an accepted finding justifies it, in batches
and with the scientific content unchanged; "a uniform editorial register
forced on every lesson" and "a rewrite of the whole curriculum in one
feature" still hold. Until PBC 1.0 no new large feature starts (decision
45 (b)).
