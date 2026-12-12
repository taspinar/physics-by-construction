# Roadmap history: Overview
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 1386 to 1767.
## Overview

Phases: Phase 1 is the MVP; Phase 2 is the work the requirements placed
after the MVP; Phase 3 is the change cycle `physics-next-phase`, ordered in
waves R0 to R5 by dependency; Phase 4 is the change cycle
`final-curriculum`, ordered in waves C0 to C4; Phase 5 is the change cycle
`pbc-planning-change-four-workstreams`, the four workstreams F114 to F121;
Phase 6 is the change cycle `scientific-atelier-atlas`, the atelier, the
atlas, and the governed visual skills F122 to F129; Phase 7 is the change
cycle `risk-proportionate-workflow`, the two workflow features F130 and
F131, strictly one after the other; Phase 8 is the change cycle
`site-navigation-and-atlas`, the quieter site F132 to F135; Phase 9 is
the change cycle `part-b-scientific-products-and-research`, the four
method paths that end in local scientific products, F136 to F155;
Phase 10 is the change cycle `textbook-layer`, the textbook layer F156 to
F163; Phase 11 is the change cycle `teaching-by-construction`, the
teaching skill, the didactic pilots, the figure work, the reading
experience, and the selective interactions F164 to F178, with the
conditional verification feature F179
(see "Execution order"). A wave is a suggested grouping, not a gate: a
feature may start when its
dependencies are done. The gates of Phase 4 (F61 and F62 before every
lesson feature of the phase, F64 before the lesson features of waves C2 to
C4) are dependencies, listed in the table and in each block.

| ID | Feature | Phase | Depends on | Risk |
|---|---|---|---|---|
| F01 | Published site skeleton with the full verification pipeline | 1, delivered | none | High |
| F02 | Lesson format and the first mechanics lesson | 1, delivered | F01 | Medium |
| F03 | Learning path | 1, delivered | F02 | Medium |
| F04 | Mechanics lessons: Newton's laws and projectile motion with drag | 1, delivered | F02 | Medium |
| F05 | Mechanics lessons: the harmonic oscillator and numerical integrators | 1, delivered | F04 | Medium |
| F06 | Mechanics lessons: energy, momentum, and a capstone orbit | 1, delivered | F03, F05 | Medium |
| F07 | Interactive visualizations | 1, delivered | F05 | Medium |
| F08 | Formal proofs strand: first Lean lesson | 1, delivered | F03, F05 | Medium |
| F09 | LLM agents strand: first agent-driven experiment lesson | 1, delivered | F03, F04 | High |
| F10 | MVP release readiness and launch | 1, delivered (release tag pending) | F01 to F09 | Medium |
| F11 | Agent-based modelling strand: first lesson | 2, delivered | F03, F06 | Medium |
| F12 | Content proposal workflow through GitHub Issues | 2, delivered | F10 | High |
| F13 | Self-check quizzes and browser-local progress | 2 | F03, F07, F10 | Medium |
| F14 | Adaptive recommendations | 2 | F13 | Medium |
| F15 | Second course on the three-pillar path | 2, dropped by `final-curriculum` (ADR 013) | F10 | Medium |
| F58 | Parallel verification jobs behind one required check | 3, R0 | F10 | High |
| F44 | Visual design and accessibility system | 3, R1 | F10 | Medium |
| F57 | Open-source identity, attribution, and citation | 3, R1 | F10, F12 | Medium |
| F25 | Homepage narrative: Construct, Investigate, Verify | 3, R1 | F57 | Low |
| F37 | Lesson metadata and course navigation | 3, R1 | F10, F12 | Medium |
| F26 | Generated prerequisite graph | 3, R1 | F37 | Medium |
| F27 | Learning path cards and the difficulty scale | 3, R1 | F37, F44 | Low |
| F35 | Code explanation: annotated excerpts | 3, R1 | F10 | Low |
| F36 | Numeric results as semantic tables | 3, R1 | F10 | Low |
| F28 | Lesson format 2, the reference register, and the M1 pilot | 3, R1 | F37, F44, F35, F36 | Medium |
| F30 | Editorial pass M5 to M8, with M5 as the research-backed pilot | 3, R1 | F28 | Medium |
| F29 | Editorial pass M1 to M4 | 3, R1 | F28, F30 (the M5 pilot reviewed) | Medium |
| F39 | Unified local setup, run recipes, and the link maintenance check | 3, R1 | F10 | Low |
| F50 | Experimental dataset registry and feasibility gate | 3, R3 (may start beside R1) | F10 | Medium |
| F42 | Before you begin, and the glossary | 3, R2 | F37, F28 | Low |
| F38 | Progressive hints in exercises | 3, R2 | F28 | Low |
| F40 | Reproducibility UX | 3, R2 | F28 | Low |
| F41 | Self-hosted search | 3, R2 | F37 | Medium |
| F31 | Agent and Lean editorial pass | 3, R2 | F28, F30 | Medium |
| F32 | Mechanics diagrams M1 to M4 | 3, R2 | F29 | Low |
| F33 | Mechanics diagrams M5 to M8 | 3, R2 | F30 | Low |
| F34 | Agent and Lean diagrams | 3, R2 | F31 | Low |
| F45 | Agent-assisted simulation development | 3, R2, dropped by `part-b-scientific-products-and-research` (F141) | F10 | High |
| F46 | Scientific code verification and debugging | 3, R2 | F10 | Medium |
| F16 | Counterexample hunter | 3, R2 | F09, F46, F28 | Medium |
| F17 | Further Lean mechanics proofs | 3, R2 | F08, F28 | Medium |
| F59 | Instructor pack for one published lesson | 3, R2 | F57, F30 | Low |
| F51 | Experimental methods and visualization foundations | 3, R3 | F50 (a go decision), F28 | Medium |
| F60 | Gravitational-wave strain lab: from Kepler's orbit to a chirp | 3, R3 | F51, F06 | Medium |
| F43 | Science-first visualization components | 3, R3 | F07, F51 | Medium |
| F54 | Microwave S-parameter lab | 3, R4 | F51, a course for the lab (F72 since `final-curriculum`; see the block) | Medium |
| F53 | Flow measurement lab with PIV fields | 3, R4 | F51, F43, a course for the lab (F73 since `final-curriculum`; see the block) | Medium |
| F52 | Optical diffraction lab | 3, R4 | F51, F43, a course for the lab (F71 since `final-curriculum`; see the block) | Medium |
| F55 | Agent-assisted experimental physics | 3, R4, dropped by `part-b-scientific-products-and-research` (F142, F143, F145) | F45, one of F60 or F54 | Medium |
| F23 | Inverse physics: parameter discovery with uncertainty | 3, R4 | F51, one of F60 or F54 | Medium |
| F47 | Automated analysis pipelines | 3, R4 | F51 | Medium |
| F18 | Multi-agent scientific review | 3, R4 | F09, F46 | Medium |
| F19 | Scientific evidence map | 3, R4 | F28, F29, F30, F31, F37 | Low |
| F56 | Lean proofs for the models of measured-data labs | 3, R4 | F17, F54 | Medium |
| F20 | Autonomous experimental design | 3, R5 | F16, F23 | Medium |
| F21 | Interactive Lean exercises | 3, R5 | F17 | Medium |
| F22 | Agent-assisted theorem proving | 3, R5 | F21, F45 (since `part-b-scientific-products-and-research`, F141, which carries F45's workflow) | High |
| F49 | Research capstone: reproduce an open physics paper with a multi-agent team | 3, R5, dropped by `part-b-scientific-products-and-research` (F153, F155) | F18, F45, F46, F47 | High |

Retired candidate numbers: F24 (optional local tutor, deferred) and F48
(paper reproduction, absorbed into F49). See "Candidate mapping".

Phase 4, the change cycle `final-curriculum` (2026-10-12). The slots are
the curriculum labels of `docs/changes/final-curriculum.md`; the full
mapping is under "Slot mapping".

| ID | Feature | Wave | Slots | Depends on | Risk |
|---|---|---|---|---|---|
| F61 | Verification proportional to the change | C0 | none | F58 | High |
| F113 | Bounded full verification: same-machine lesson shards of the build (paused by `pbc-planning-change-four-workstreams`, requirements decision 35; superseded or resumed by the owner's decision on ADR 017) | C0 | none | F61, F58 | High |
| F62 | Eight courses and the reference curriculum | C0 | none (migrates 17 published lessons; T0 by F70) | F03, F37, F26, F27, F25 | Medium |
| F63 | Verified lesson previews | C0 | none | F62, F28, F44 | Medium |
| F64 | Learning Path redesign: course-first, compact, accessible | C0 | none | F62, F63, F26, F27, F37, F41, F44, F13, F14 | Medium |
| F65 | Physics environments and the discovery evaluation protocol | C1 | none | F09, F16, F20, F23, F46 | Medium |
| F66 | Law discovery lessons: black-box force laws | C1 | D1, D2, D3 | F61, F62, F113 by the lesson-shard rule, F65 | Medium |
| F67 | Symbolic regression and equation discovery | C1 | D7, D8 | F61, F62, F113 by the lesson-shard rule, F65, F23 | Medium |
| F68 | Advanced mechanics: chaos, Lagrangian and Hamiltonian mechanics, resonance | C1 | M9, M10, M11, M12 | F61, F62, F113 by the lesson-shard rule, F05, F06 | Medium |
| F69 | Mechanics: many-body gravitation, nonlinear dynamics, rotational motion | C1 | M13, M14, M17 | F61, F62, F113 by the lesson-shard rule, F68, F06 | Medium |
| F70 | Thermodynamics: random walks, kinetic theory, entropy | C1 | T1, T2, T3 (and T0 re-homed) | F61, F62, F113 by the lesson-shard rule, F11, F06 | Medium |
| F71 | Waves and optics: the wave equation, interference, sound | C1 | W1, W2, W9 | F61, F62, F113 by the lesson-shard rule, F05 | Medium |
| F72 | Electromagnetism: fields, charged particles, induction | C1 | EM1, EM2, EM3 | F61, F62, F113 by the lesson-shard rule, F06 | Medium |
| F73 | Fluid dynamics: advection, Burgers, finite volumes, shallow water | C1 | FL1, FL4, FL9, FL5 | F61, F62, F113 by the lesson-shard rule, F05, F06 | Medium |
| F74 | Wave flume lab | C1 | W8 | F61, F62, F113 by the lesson-shard rule, F71, F51, F43 | Medium |
| F75 | Thermodynamics: Ising model, molecular dynamics, heat engines | C2 | T4, T5, T9 | F61, F62, F64, F113, F70 | Medium |
| F76 | Heat conduction and the finite-element bridge | C2 | T6, T10 | F61, F62, F64, F113, F70 | Medium |
| F77 | Optics: refraction, polarisation, diffraction, inverse optics | C2 | W3, W4, W5, W6 | F61, F62, F64, F113, F71 | Medium |
| F78 | Electromagnetism: Maxwell's equations and FDTD, RLC circuits, waveguides | C2 | EM4, EM5, EM6 | F61, F62, F64, F113, F72, F71 | Medium |
| F79 | Fluid dynamics: Navier-Stokes, vortex shedding, particle-based fluids | C2 | FL2, FL3, FL6 | F61, F62, F64, F113, F73 | Medium |
| F80 | Applied capstone: adaptive phased-array beam steering | C2 | EM9 | F61, F62, F64, F113, F78, F71 | Medium |
| F81 | Interactive discovery benchmarks and non-agent baselines | C2 | EV2, EV3 | F61, F62, F64, F113, F65, F66, F67 | Medium |
| F82 | Discovering conservation laws and invariants | C2 | D13 | F61, F62, F64, F113, F65, F67, F69 | Medium |
| F83 | Pendulum and accelerometer data lab | C2 | M15 | F61, F62, F64, F113, F51, F68 | Medium |
| F84 | Heat transfer measurements lab | C2 | T7 | F61, F62, F64, F113, F76, F51 | Medium |
| F85 | Brownian motion tracking lab | C2 | T8 | F61, F62, F64, F113, F70, F51 | Medium |
| F86 | RLC circuit measurements lab | C2 | EM8 | F61, F62, F64, F113, F78, F51 | Medium |
| F87 | Applied capstone: thermal engineering of a hypothetical AI accelerator | C3 | T11 | F61, F62, F64, F113, F76 | Medium |
| F88 | Applied capstone: reconstructing the 2025 Kamchatka tsunami | C3 | FL10 | F61, F62, F64, F113, F73, F51 | High |
| F89 | Quantum physics: the Schrödinger equation, tunnelling, the harmonic oscillator | C3 | Q1, Q2, Q3 | F61, F62, F64, F113, F05, F71 | Medium |
| F90 | Quantum physics: spin, entanglement and Bell inequalities, open systems | C3 | Q4, Q5, Q6 | F61, F62, F64, F113, F89 | Medium |
| F91 | Astrophysics: the three-body problem, modified gravity, lensing | C3 | AST1, AST2, AST3 | F61, F62, F64, F113, F69 | Medium |
| F92 | Relativity and cosmology: special relativity, relativistic orbits, cosmic expansion | C3 | AST10, AST4, AST5 | F61, F62, F64, F113, F91 | Medium |
| F93 | Gravitational-wave chirp and exoplanet transit simulations | C3 | AST6, AST7 | F61, F62, F64, F113, F91, F60 | Medium |
| F94 | Materials physics: crystal lattices and phonons, electronic band structure | C3 | MAT1, MAT2 | F61, F62, F64, F113, F71, F89 | Medium |
| F95 | Materials physics: elasticity and deformation, defects | C3 | MAT3, MAT4 | F61, F62, F64, F113, F94, F76 | Medium |
| F96 | Multimodal physics reasoning and interpretable explanations | C3 | AI6, AI7 | F61, F62, F64, F113, F09, F46, F65 | Medium |
| F97 | Physical reasoning from video | C3; since `part-b-scientific-products-and-research` an optional extension, scheduled only when the owner asks | AI8 (an extension slot) | F61, F62, F64, F113, F96, F06; since `part-b-scientific-products-and-research` also F142 | Medium |
| F98 | Discovery under noise, hidden variables, and generalisation | C3 | D10, D11, D12 | F61, F62, F64, F113, F66, F81 | Medium |
| F99 | Discovering gravity and unknown physical worlds | C3 | D4, D5 | F61, F62, F64, F113, F66, F69, F91 | Medium |
| F100 | Physics reasoning benchmarks | C3, dropped by `part-b-scientific-products-and-research` (F149; #352 closed with the successor link) | EV1 | F61, F62, F64, F113, F96, F65 | Medium |
| F101 | Robustness, cost, and scientific failure analysis | C3, dropped by `part-b-scientific-products-and-research` (F149, F150) | EV4, EV5 | F61, F62, F64, F113, F81, F98 | Medium |
| F102 | Atomic spectroscopy lab | C3 | Q7 | F61, F62, F64, F113, F89, F51 | Medium |
| F103 | Quantum measurement statistics lab | C3 | Q8 | F61, F62, F64, F113, F90, F51 | Medium |
| F104 | Exoplanet light curves lab | C3 | AST8 | F61, F62, F64, F113, F93, F51 | Medium |
| F105 | Galaxy rotation curves lab | C3 | AST9 | F61, F62, F64, F113, F91, F51 | Medium |
| F106 | X-ray diffraction data lab | C3 | MAT5 | F61, F62, F64, F113, F94, F51 | Medium |
| F107 | Stress-strain measurements lab | C3 | MAT6 | F61, F62, F64, F113, F95, F51 | Medium |
| F108 | Turbulence and flow measurements lab | C3 | FL8 | F61, F62, F64, F113, F79, F53, F51 | Medium |
| F109 | Evidence maps and reproducible literature evidence | C4, dropped by `part-b-scientific-products-and-research` (F152, F154) | R2, R3 | F61, F62, F64, F113, F19, F39, F28 | Medium |
| F110 | Agent-driven materials discovery | C4; since `part-b-scientific-products-and-research` an optional extension, scheduled only when the owner asks | R5 (an extension slot) | F61, F62, F64, F113, F95, F18, F20 | Medium |
| F111 | Autonomous physics research challenge | C4, dropped by `part-b-scientific-products-and-research` (F155) | R6 | F61, F62, F64, F113, F49, F101, F98, F65 | High |
| F112 | Curriculum completion audit | C4 | none | every scheduled lesson feature, F64; since `part-b-scientific-products-and-research` also F136 and the Phase 9 features, not the features that cycle drops (F45, F49, F55, F100, F101, F109, F111), and F97 and F110 only if the owner schedules them, with #151 brought in line (pre-start gate) | Low |

The features of the previous phase without an Issue keep their IDs and
blocks and fill these slots when their dependencies are met: F45 (AI1),
F55 (AI5), F49 (R4), F52 (W7, after F71), F53 (FL7, after F73), F54 (EM7,
after F72); F22 stays a Lean strand feature outside the slots. Each of
them publishes a lesson in this phase and therefore starts after F61 and
F62, and after F113 under the full-run gate, like every lesson feature of
the phase (the gates under "Phase 4"); their blocks are not rewritten, the
gate is this rule. F15 is dropped. Since the change cycle
`part-b-scientific-products-and-research` (2026-11-01), F45, F55, and F49
are dropped, and their slots retire (see "Slot mapping (change cycle
`part-b-scientific-products-and-research`)").

Phase 5, the change cycle `pbc-planning-change-four-workstreams`
(2026-10-15): four independently reviewable workstreams (requirements
decisions 32 to 35). The risky verification work is never combined with
the editorial pilot in one feature.

| ID | Feature | Workstream | Depends on | Risk |
|---|---|---|---|---|
| F114 | Editorial voice: the style guide with before-and-after examples | Editorial (change 1) | F28, F29, F30, F31 | Low |
| F115 | Editorial pilot on mechanics lessons 01 to 05, with the human approval gate | Editorial (change 1) | F114, F29, F30, F32 | Medium |
| F116 | Editorial principles in the authoring guide, the lesson template, and the review rubric | Editorial (change 1) | F115 (the pilot approved); since `teaching-by-construction` also F164, F165 to F167 and the owner's decision on the pilots, F168 and its decision, F175 | Low |
| F117 | "Run this experiment": learner instructions without a website build | Learner instructions (change 2) | F39, F40, F61 (the switch: F118's record under question 10, or F119) | Medium |
| F118 | Verification audit and the record of the full run | Verification (change 4) | F61 | Low |
| F119 | Remove redundant verification and blanket local build obligations | Verification (change 4) | F118, the owner's acceptance of ADR 017 decisions 7 and 8 | High |
| F120 | Incremental `main`: the staged evidence and the decision record | Verification (change 4) | F61, F118 | Medium |
| F121 | Incremental `main` and the exceptional full run, if ADR 017 is accepted | Verification (change 4) | F120, F119, the owner's acceptance of ADR 017 | High |

The budget of change 3 (ADR 015) is no feature: it changes the statements
of the typical-pull-request budget in this roadmap, the architecture, and
the requirements, and the acceptance criterion 1 of F61.

Phase 6, the change cycle `scientific-atelier-atlas` (2026-10-17): the
scientific atelier, the course atlas, and the governed visual agent skills
(requirements decisions 36 to 38; ADR 018 and ADR 019). The slice letters
are those of section 8 of the change request. The preview gate (the
owner's review of the home page, the atlas, and one lesson before the
rollout) is a dependency of F127, recorded on the Issues of F124 and
F126.

| ID | Feature | Slice | Depends on | Risk |
|---|---|---|---|---|
| F122 | Governed visual agent skills: the audit, the pinned skills, the PBC Scientific Visualization skill, and the workflow contract | A (the skill audit), A2 | F119 (the targeted tier and the `verify.conf` groups the check joins); the owner's approval of each candidate's outcome (question 13) | High |
| F123 | The atelier foundations: the design specification, tokens, typography and fonts, the shared header and footer, and the lesson template on one existing lesson | A (the design specification), B | F122, F44, F57, F63, F64, F117 (the merged pull request #205, not the closure of Issue #202) | Medium |
| F124 | The home page of the atelier, with a static verified opening figure | C | F123, F125 (the curated, owner-approved map manifest, which the capstone highlights read), F25, F62, F68, F117 (the merged pull request #205, not the closure of Issue #202), F57 | Medium |
| F125 | The map manifest and the static atlas: curated concepts and connections, the generated map with its textual equivalent | A (the map data contract), D | F122, F62, F63, F64, F26, F37, F41 | Medium |
| F126 | The atlas interaction: the switch, selection, zoom, filters, and the phone's region selector | E | F123, F125, F64, F13, F14, F41 | Medium |
| F127 | The rollout: every lesson in the reading-column template, the capstone and supporting-page templates, and the final visual acceptance | F, G (the polish) | F123, F124, F126, the owner's review of the preview; since `site-navigation-and-atlas` also F132 to F135, with the preview gate on F133 and F134; since `teaching-by-construction` also F174 and F175 | Medium |
| F128 | The validated interactive pendulum on the home page (since `site-navigation-and-atlas` no longer tied to Home; its page is the owner's decision) | G | F124, F68, F07, F43, the owner's decision (question 14) | Medium |
| F129 | The scientific-figure and conceptual-diagram skill pilots, and the owner's decision on authoring integration (since `teaching-by-construction` the conceptual-diagram pilot only; the figure pilot is F170's) | H | F122, F32, F33, F05; coordinated with F114 to F116 and F170 | Medium |

Phase 7, the change cycle `risk-proportionate-workflow` (2026-10-19): the
two deliverables of `docs/changes/risk-proportionate-workflow.md`
(requirements decision 39; ADR 020), which change the development
workflow and no page of the site. Both are Level 3 under ADR 020
decision 1 and never in flight together (see "Phase 7").

| ID | Feature | Deliverable | Depends on | Risk |
|---|---|---|---|---|
| F130 | Risk-proportionate workflow, part 1: the evidence lifecycle, the risk level, the merge-gate verification, intermediate Level 3 verification, the budget policy, and the time log | 1 | This planning and ADR 020 approved; F119; F61; F122 | High |
| F131 | Risk-proportionate workflow, part 2: the review chain, the review fingerprint of the completion record and the handoff, and mechanical triage | 2 | F130 merged, and two features run under it with their effect observed | High |

Phase 8, the change cycle `site-navigation-and-atlas` (2026-10-30): the
quieter site of requirements decisions 40 and 41 (ADR 021). The four
Issues existed before the planning; each changes shared inputs and is a
full run.

| ID | Feature | Issue | Depends on | Risk |
|---|---|---|---|---|
| F132 | Quieter navigation: a four-item menu, the secondary pages in the footer, About brought up to date | #337 | F123, F57 | High (Level 3 by trigger: the header test's assertions change) |
| F133 | The Course Atlas as a two-layer navigation page: twelve sequence cards and the lessons of the selected one, with generated illustrations | #338 | F132, F123, F125, F126, F64, F13, F14, the owner's approval of the illustrations; #338 brought in line (pre-start gate) | High (Level 3) |
| F134 | Home as a landing page, Set up as Run the code, and a readable How we verify the science page | #339 | F132, F133, F124, F19, F117; #339 brought in line (pre-start gate) | High (Level 3 by trigger: tests removed or replaced) |
| F135 | The glossary in context and a Suggest an improvement link on every lesson, through pre-filled issue forms | #340 | F132, F117, F42, F12, F57; never in flight with F133 | Medium (Level 2; Level 3 if an existing assertion changes) |

Phase 9, the change cycle `part-b-scientific-products-and-research`
(2026-11-01): requirements decision 42 (ADR 022). The stages are those of
the change request's section 8; Stage A's inventory is this planning
("State at the change cycle `part-b-scientific-products-and-research`").
"Slots" names the proposed labels with the change request's B-codes.

| ID | Feature | Stage | Slots | Depends on | Risk |
|---|---|---|---|---|---|
| F136 | Part B curriculum migration: four method paths, 34 core slots with product capstones, extension slots, and the published lessons re-slotted | A | every Part B slot | F133 merged (pull request #351), F62, F64, F125; never in flight with F134 | High (Level 3 by trigger: the curriculum count assertions change) |
| F137 | The capstone evidence contract and the final-evaluation pilot on one existing task | B | none | F65, F81, F20 | Medium (Level 2) |
| F138 | The instrument contract and the simulator vertical slice of the Autonomous Physics Lab | B | none (part of SA9) | F137, F78, F09 | High (Level 3 by trigger: a dependency file changes) |
| F139 | The guided ACT route piloted on one real capstone feature, with the manual route verified | B | none | F138 | Medium (Level 2) |
| F140 | One-instrument feasibility spike and physical pilot | B (gates live hardware only) | none | F138 for the desk spike; the owner's decisions on questions 17 and 18, taken on the spike, for the physical pilot | High (Level 3 by assessment: the safety boundary of a physical device) |
| F141 | Path 1 foundations: from research question to experiment specification; building and verifying scientific simulation tools | C | SA1 (B1.1), SA2 (B1.2, extends AI2's lesson) | F136, F46, F05, F68 | High (Level 3 by assessment: it extends the coding-agent boundary test of I24) |
| F142 | Path 1: connecting simulators and instruments; measurement quality and multimodal observations | C | SA3 (B1.3), SA4 (B1.4) | F136, F138, F141, F96, F51 | Medium |
| F143 | Path 1: a bounded experiment agent; adaptive and resumable measurement campaigns | C | SA5 (B1.5, extends AI0's lesson), SA6 (B1.6) | F136, F137, F138, F142 | Medium |
| F144 | Path 1: counterexamples, physical constraints, and falsification; traceable explanations and experiment reports | C | SA7 (B1.7, extends AI3's lesson), SA8 (B1.8, extends AI7's lesson) | F136, F137, F141 | Medium |
| F145 | Capstone: the Autonomous Physics Lab | C | SA9 (B1.C) | F138, F139, F141 to F144; F140's go for its live adapter only | High (scope) |
| F146 | Path 2: unknown systems and competing models; system identification; noise, uncertainty, and identifiability | C | MD1 (B2.1, extends D2's lesson), MD2 (B2.2, extends D6's lesson), MD3 (B2.3, extends D7's lesson; correction of #370), MD5 (B2.5, extends D10's lesson) | F136, F98, F23, F78 | Medium |
| F147 | Path 2: hidden variables and failures of known laws; active experimental design; generalisation across systems | C | MD4 (B2.4, extends D8's lesson; correction of #370), MD6 (B2.6, extends D11's lesson), MD8 (B2.8, extends D9's lesson), MD9 (B2.9, extends D12's lesson) | F136, F137, F98, F20 | Medium |
| F148 | Capstone: the System Discovery Lab | C | MD10 (B2.C) | F145, F146, F147, F137; F140's go for its live adapter only | High (scope) |
| F149 | Path 3: defining scientific quality; tasks and hidden test worlds; fair baselines and comparison protocols | D | AE1 (B3.1), AE2 (B3.2, extends EV2's lesson), AE3 (B3.3, extends EV3's lesson) | F136, F137, F81, F96 | Medium |
| F150 | Path 3: independent scoring and sealed evaluation; robustness and statistical uncertainty; failure analysis, reviewer evaluation, and regressions | D | AE4 (B3.4), AE5 (B3.5), AE6 (B3.6) | F149, F137, F18 | Medium |
| F151 | Capstone: the Scientific Agent Testbench | D | AE7 (B3.C) | F149, F150, F145 | High (scope) |
| F152 | Path 4: generating and selecting research ideas; from a question or publication to a research plan; literature, novelty, and evidence maps | D (may start after F136, beside Stage C) | RR1 (B4.1), RR2 (B4.2), RR3 (B4.3) | F136, F19, F28 | Medium |
| F153 | Path 4: reproducible and resumable research pipelines; multi-agent investigation and scientific review | D | RR4 (B4.4, extends R1's lesson), RR5 (B4.5, extends AI4's lesson) | F136, F137, F47, F18, F150 (the owner of `pbc.agents.review_lab`; never in flight with it) | Medium |
| F154 | Path 4: discrepancies, ablations, and follow-up experiments; independently checkable reports and research memory | D | RR6 (B4.6), RR7 (B4.7) | F152, F153 | Medium |
| F155 | Capstone: the Scientific Research Workspace | D | RR8 (B4.C) | F152, F153, F154, F137 | High (scope) |

Every Phase 9 feature that adds a lesson also waits for the capacity gate
(the rules of "Phase 9"); each product capstone is Level 2 by its paths
and Level 3 when a dependency file or another trigger fires, and its scope
is the reason for its High.

Phase 10, the change cycle `textbook-layer` (2026-11-04): requirements
decision 43, inside ADR 018 and ADR 021 (ADR 021 decision 4 amended by a
dated note; no new ADR). Phase 1 of the change request's phases is F114
(delivered), F115, F116, and F156; phase 2 is F159, F161, F162, and F163
beside the lesson features; phase 3 is F160.

| ID | Feature | Depends on | Risk |
|---|---|---|---|
| F156 | Course introductions: the source, the generator, and the pilot on Classical mechanics and the law-discovery path | This planning; F136 merged (never in flight together); F135, F133, F64, F62, F42 | Medium (Level 2; Level 3 if an existing assertion changes) |
| F157 | The learning journey: the Course Atlas introduction and About | F156, F132, F133, F57 | Medium (Level 2; Level 3 if an existing assertion changes) |
| F158 | Home: orientation, the hero image from four Part A illustrations, and the first step | F157, F134, F132, F133; the owner's four masters of the hero illustrations supplied before the start; the owner's approval of the hero on the rendered page | High (Level 3 by trigger: tests removed or replaced) |
| F159 | Introductions, batch 1: thermodynamics, waves and optics, electromagnetism | F156; each course content-stable; F116 when a lesson is revised | Medium (Level 2) |
| F160 | The book review: the whole material read as one book | F156 to F159, F161 to F163, F115, F116, F127 | Medium (Level 2; Level 3 for a changed published claim) |
| F161 | Introductions, batch 2: fluid dynamics, quantum physics | F156; each course content-stable; F116 when a lesson is revised | Medium (Level 2) |
| F162 | Introductions, batch 3: astrophysics, condensed matter and materials | F156; each course content-stable; F116 when a lesson is revised | Medium (Level 2) |
| F163 | Introductions, batch 4: the three other method paths | F156, F136; F145, F151, F155, and F148 (each path content-stable); F116 when a lesson is revised | Medium (Level 2) |

Phase 11, the change cycle `teaching-by-construction` (2026-11-13):
requirements decision 44, with ADR 023 (amending ADR 002 and ADR 019).
Lessons are named by slot label and path ("State at the change cycle
`teaching-by-construction`"). Conditional features start only on the
owner's recorded decision named in their block. The Risk column gives
the planning risk, not the ADR 020 level: the level is computed from each
feature's paths and triggers when it runs (ADR 020 decision 1), and none
is pre-assigned here. One rule applies to every row: a feature expected
to touch a protected path of `.agents/policies/guardrails.conf` (F164,
F179) is labelled High, as other phases label protected-path features,
because the path minimum is then Level 3; a feature whose change reaches
every figure or the shared figure checks (F171, F173) is labelled High
for its breadth, its ADR 020 level still computed when it runs; every
other label is the planning effort alone. The risk line of each block
reads the same way.

| ID | Feature | Depends on | Risk |
|---|---|---|---|
| F164 | The PBC Physics Teaching skill and its selection rule | This planning | High (`.agents/skills` and `AGENTS.md` are protected paths: Level 3 by path) |
| F165 | Didactic pilot on M1, `mechanics/01-kinematics-as-a-program` | F164, F175 | Medium |
| F166 | Didactic pilot on M3, `mechanics/03-projectile-motion-with-drag` | F164 | Medium |
| F167 | Didactic pilot on M5, `mechanics/05-numerical-integrators`, and the review of the M1 to M5 sequence | F164, F175, F165, F166 | Medium |
| F168 | Cross-course teaching calibration on four lesson archetypes | F164, F167 and the owner's decision on the pilots | Low |
| F169 | One cross-course teaching redesign (conditional) | F168 and the owner's approval of its scope | Medium |
| F170 | Figure language: the six-class audit and the bounded style pilot | This planning; F122 | Medium |
| F171 | Figure language rollout (conditional) | F170 and the owner's decision | High (planning risk: every figure; a full run; the ADR 020 level computed when it runs) |
| F172 | Figure status, credits, and portable provenance: the pilot on AST8, MAT6, and one mixed figure of another course | This planning; F50 | Medium |
| F173 | Figure status and credit rollout (conditional) | F172 and the owner's decision | High (planning risk: shared figure checks; a full run; the ADR 020 level computed when it runs) |
| F174 | Reading experience: the compact lesson header and the reproduction disclosure | This planning | Medium (every lesson page; a full run) |
| F175 | Code presentation: exact selections, the generated signature, executed teaching code, the Source link, and annotated highlighting | This planning; F164 (the skill it selects); F35; never in flight with F174 | Medium (shared authoring; a full run) |
| F176 | Code-selection pilot on MAT6, W7, FL2, SA5, and one Lean lesson | F175, F164 | Medium |
| F177 | First selected lesson interaction (conditional) | F167, F168, the owner's choice; F07 | Medium |
| F178 | Second selected lesson interaction (conditional) | F177, the owner's choice; F07 | Medium |
| F179 | Reuse of a passed verification group (conditional, question 24, #385) | The owner's yes to question 24 | High (`scripts/verify.sh` and the workflow scripts are protected paths: Level 3 by path) |

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* F128 (question 14) and F179
(question 24, #385) are parked; for F140 the owner decided questions 17
and 18 on #508 on 2026-11-13 (the Analog Discovery 3 Pro Bundle, at most
EUR 1,000), and its physical pilot waits for the owner's confirmation
that the device is available (the notes on their blocks).

Risk levels follow `.agents/policies/autonomy.md` and, since
`risk-proportionate-workflow`, ADR 020 decision 1. Every feature that adds
a lesson is Level 2 (Medium) under ADR 020 decision 1, with independent
scientific review by a different model, because physics and proof content
needs independent review, not only passing checks; the claims a new
lesson introduces are not the "changed scientific claim" trigger, and the
feature is Level 3 (High) when it changes or removes a published claim or
hits another trigger. Features that change CI, repository settings, legal
text, or let an agent write code are High.

## Product structure

From the requirements (decision 15) and ADR 008. The site has three facets,
all derived from lesson front matter; there is no second list.

| Facet | Content | Today | Next phase |
|---|---|---|---|
| **Physics courses** (by subject) | Mechanics. Later candidates: waves and optics (bridged by the wave-flume and optics datasets), Lagrangian and Hamiltonian mechanics, statistical physics, electromagnetism, fluid dynamics. | One course, implicit | `course` in every lesson (F37); a second course only through F15 with the human's explicit choice. F15 yields one course. A measured-data lab whose subject F15 does not choose waits for a later course feature, which takes the next unused ID when the human asks for it; the only other route is a `mechanics` framing its Issue justifies under ADR 008 decision 3. **Since `final-curriculum` (ADR 013):** the eight courses `mechanics`, `thermodynamics`, `waves`, `electromagnetism`, `fluids`, `quantum`, `astrophysics`, `materials` with fixed identifiers, each a strand with the same identifier created by its first lesson feature (F70, F71, F72, F73, F89, F91, F94); the reference curriculum in the curriculum file, filled by `slot` (F62); F15 dropped; a lab's home is its subject's course, and the `mechanics` framing of a lab of another subject is no longer a route. |
| **Methods** (cross-cutting, not subjects) | Simulation, LLM agents in the harness, agent-based modelling, formal verification in Lean, measured data, coding agents on the learner's machine. | Four strands in one linear path | `methods` tags, one method path per method on the learning-path page, related-lesson links (F37); no method becomes a course. |
| **Strands** (URL groups and ordering) | `mechanics`, `agents-llm`, `agents-abm`, `lean`. | Unchanged | Unchanged identifiers and addresses; display titles may be refined (for example "AI-assisted research" for `agents-llm`). A measured-data lab of the mechanics course takes the next order in the `mechanics` strand; a lesson about a method lives in that method's strand. No lesson is placed by a method tag alone (ADR 008 decision 4). **Since `final-curriculum` (ADR 013):** one strand per course in curriculum order, then the three method strands; the lessons of the four method paths live in `agents-llm`. |
| **Method paths** (since `final-curriculum`, ADR 013) | Physics reasoning and scientific agents (AI0 to AI8), scientific law discovery (D1 to D13), physics agent benchmarking (EV1 to EV5), autonomous scientific research (R1 to R6). | Not shown; six published lessons belong to them | A facet of the slot: a secondary view of the path page over the same canonical pages (F62, F64); never a course, a strand, or a page of its own. **Since `part-b-scientific-products-and-research` (ADR 022):** under the same keys, reliable scientific agents and experiment automation (SA1 to SA9), physical model discovery through active experiments (MD1 to MD10), scientific agent evaluation and improvement (AE1 to AE7), and reproducible research with agents (RR1 to RR8), each ending in a product capstone; extension slots (AI6, AI8, D1, D3, D4, D5, R5) as optional depth outside the core (F136). |

Rules that follow: a lab belongs to one primary course and links to its
agent, measured-data, and Lean extensions instead of being duplicated; no
lesson asserts that every experiment has an LLM or Lean counterpart; the
dataset survey (Appendix A of the change request) adds no course and no
strand; a web gallery of verified experiments (F43, F51) is a presentation,
not a strand.

## MVP lesson list

The requirements leave the exact lesson list to planning. The MVP has ten
lessons: eight in the mechanics strand, one LLM agent lesson, and one Lean
lesson. Changing this list is a roadmap change.

| # | Strand | Lesson | Feature |
|---|---|---|---|
| M1 | mechanics | Kinematics as a program: state, time step, explicit Euler, comparison with the closed form, error convergence | F02 |
| M2 | mechanics | Newton's laws as a first-order system: force models, a generic stepper, falling with linear drag against its analytic solution | F04 |
| M3 | mechanics | Projectile motion with quadratic drag: no closed form, validation by limiting cases and convergence, range against launch angle | F04 |
| M4 | mechanics | The harmonic oscillator: exact solution, phase space, what explicit Euler does to its energy | F05 |
| M5 | mechanics | Numerical integrators: explicit Euler, symplectic Euler, velocity Verlet, Runge-Kutta 4; order, stability, cost | F05 |
| M6 | mechanics | Energy conservation: work and energy, energy drift as a diagnostic, the pendulum at large amplitude | F06 |
| M7 | mechanics | Momentum conservation and collisions: pairwise forces, centre of mass, elastic collisions | F06 |
| M8 | mechanics | Capstone, the Kepler orbit: a two-body central force, conserved energy and angular momentum, long-time behaviour | F06 |
| A1 | agents-llm | An LLM agent designs and runs an experiment on the projectile-with-drag simulation | F09 |
| L1 | lean | Proving what the simulation showed: a kinematic identity and the energy growth of explicit Euler on the harmonic oscillator | F08 |

The agent-based modelling lesson was not in the MVP list; F11 delivered it
as the first follow-up, and the first release includes it (eleven lessons).

## MVP requirements coverage

| MVP requirement | Delivered by |
|---|---|
| Mechanics course of 6 to 10 lessons with numerical simulations | F02, F04, F05, F06 |
| At least one LLM agent lesson, run locally with the learner's key | F09 |
| Agent-based modelling lesson, or an explicit roadmap slot | F11 |
| At least one Lean 4 and Mathlib lesson, CI running `lake build` | F01 (pipeline), F08 (lesson) |
| Every lesson has explanation, assumptions, worked examples, reproducible code, exercises or interactives | F02 (format and checks), F07 (interactives), every lesson feature |
| Static site on GitHub Pages rebuilt from `main` by CI | F01 |
| CI executes all Python and builds all proofs; failing lessons cannot merge | F01 |
| Documented authoring workflow: lesson template, local verification command | F02 |
| Public repository with MIT and CC BY 4.0 licences | F01 |
| Visible learning path with ordering, difficulty, prerequisites | F03 |
| WCAG 2.1 AA, responsive, works without JavaScript | F01 (automated checks), F10 (manual audit) |

