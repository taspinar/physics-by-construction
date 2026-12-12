# Roadmap history: Candidate mapping
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 12924 to 13835.
## Candidate mapping

Every candidate of the change request and its outcome. "Kept" means a
feature with the candidate's number; "extends" means the work is an
obligation of an existing feature; "absorbed" means another feature
carries it; "deferred" means no feature until a trigger (see "Deferred
research candidates").

| Candidate | Outcome | Final ID | Consolidation decision |
|---|---|---|---|
| F16 Counterexample hunter | Kept | F16 | Inside the ADR 004 harness; depends on the F46 contract for what counts as a counterexample. |
| F17 Additional Lean mechanics proofs | Kept | F17 | Also the source material for F56 and F22. |
| F18 Multi-agent scientific review | Kept | F18 | Shares the validation contract with F46; harness loop run per reviewer, no new framework. |
| F19 Scientific evidence map | Kept | F19 | Generated from the claim markup of F28 (its reserved `evidence` attribute); waits for all lessons in format 2. |
| F20 Autonomous experimental design | Kept | F20 | Built on F16 and F23 rather than separate tools. |
| F21 Interactive Lean exercises | Kept | F21 | Needs an ADR for exercise stubs outside the checked library. |
| F22 Agent-assisted formal theorem proving | Kept | F22 | Under the F45 workflow and ADR 010. |
| F23 Inverse physics / parameter discovery | Kept | F23 | Shares `pbc.data` fitting with F51; teaches a different question than F20. |
| F24 Optional local AI physics tutor | Deferred | retired | Not selected: an expensive optional workflow that must not block the deterministic F13 and F14; trigger below. |
| F25 Homepage narrative | Kept | F25 | Consumes the F57 attribution text; coordinated with F44 styles. |
| F26 Generated prerequisite graph | Kept | F26 | Consumer of the F37 metadata. |
| F27 Learning path cards and difficulty scale | Kept | F27 | Consumer of the F37 metadata and F44 styles. |
| F28 Reusable lesson introduction/template | Kept, widened to format 2 | F28 | Carries the Section 11 standard, the reference register, claim and figure labels, the self-check, and the M1 pilot. |
| F29 Mechanics editorial pass M1 to M4 | Kept | F29 | M1 as the beginner pilot of the standard, after the M5 pilot. |
| F30 Mechanics editorial pass M5 to M8 | Kept | F30 | M5 first as the research-backed pilot, reviewed before M6 to M8. |
| F31 Agent/Lean editorial pass | Kept | F31 | |
| F32 Mechanics diagrams M1 to M4 | Kept | F32 | Diagrams drawn by code, labelled conceptual; no image files. |
| F33 Mechanics diagrams M5 to M8 | Kept | F33 | |
| F34 Agent/Lean diagrams | Kept | F34 | |
| F35 Code explanation and snippets | Kept, as tooling | F35 | Annotated excerpts; the prose work is in the editorial passes. |
| F36 Numeric tables/output | Kept, as tooling | F36 | The table helper; applied by the editorial passes. |
| F37 Course navigation | Kept, widened | F37 | Owns the metadata extension (course, methods, outcomes, related) as the single source of truth for F26 and F27. |
| F38 Progressive hints and solutions | Kept | F38 | Markup only, no quiz or progress; F13 may wrap it. |
| F39 Unified local setup and run recipes | Kept, plus link check | F39 | Also carries `scripts/check-links.sh` (Section 11.4, F39 row). |
| F40 Reproducibility UX | Kept | F40 | |
| F41 Self-hosted search | Kept | F41 | |
| F42 Before you begin and glossary | Kept | F42 | |
| F43 More interactive physics widgets | Kept, as science-first components | F43 | At most four components, one per lab that needs it (Section 8.3). |
| F44 Visual design and accessibility system | Kept | F44 | Includes the footer slot for F57 and the payload check. |
| F45 Agent-assisted simulation development | Kept, plus the shared workflow | F45 | The one coding-agent workflow (Section 12: F45 + F55). |
| F46 Scientific code verification and debugging | Kept | F46 | Owns the validation contract F18 and F45 reuse. |
| F47 Automated scientific analysis pipelines | Kept, as a lesson | F47 | Its analysis core is F51's (Section 12: F47 + F51). |
| F48 Reproduce an open physics paper | Absorbed | retired, into F49 | One capstone whose subject is a paper reproduction (Section 12: F48 + F49). |
| F49 Multi-agent computational research capstone | Kept, merged with F48 | F49 | |
| F50 Experimental dataset registry + feasibility | Kept, includes the spike of Section 8.2 | F50 | The spike is its first deliverable, not a new feature. |
| F51 Experimental methods and visualization foundations | Kept, merged with F47's core | F51 | |
| F52 Optical diffraction lab | Kept, conditional | F52 | The record page shows a CC BY 4.0 licence field next to a copyright line; the change request flags redistribution as unclear; the gate decides. Needs a waves-and-optics course (F15 if the human chooses it, else a later course feature). |
| F53 Flow measurements / PIV lab | Kept, conditional | F53 | Needs a compact subset and a course that exists (F15 if the human chooses fluid dynamics, a later course feature, or a `mechanics` framing its Issue justifies under ADR 008). |
| F54 Electromagnetic wave measurement lab | Kept | F54 | The compact fallback first lab if F60 is deferred, once F15 or a later course feature has given it a course; no placement by method tag (ADR 008). |
| F55 Agent-assisted experimental physics | Kept, as a lesson | F55 | Uses the F45 workflow; no second workflow. |
| F56 Experimental model formal verification | Kept | F56 | Lessons in the `lean` strand tied to a lab; no new strand. |
| Section 8.2 feasibility spike | Extends | F50 | |
| Section 8.3 visualization system | Extends | F43, F51, F44 | |
| Section 8.5 long-term dataset candidates | Deferred | none | Cards as `survey-only` in F50; triggers below. |
| Section 9 Instructor packs | New feature | F59 | Independently testable; reuses F28, F57, F12. |
| Section 10 JIDAI identity and community (repository surfaces) | New feature | F57 | One small feature; F25 and F44 consume its text. |
| Section 10 JIDAI.nl portfolio page | Not selected | none | A company-site task outside this repository. |
| Section 10 `jidai-nl` organization profile link | Not selected | none | A human action on GitHub outside this repository; no transfer. |
| Section 10 repository transfer or subdomain | Not selected | none | A separate migration decision; excluded by the requirements. |
| Section 11 research-backed editorial standard | Extends | F28, F29, F30, F31, F35, F36, F42, F39; ADR 009 | No new numbered feature for the standard (Section 3H). |
| Section 11.4 F12 research stage | Extends | F12 (delivered) by F28's protocol | The protocol in `docs/authoring.md` applies to agent-drafted content; no workflow change. |
| Section 13 R0 "finish active work" | Done | F10, F11, F12 delivered | Remaining human steps in `docs/release-readiness.md`. |
| CI budget overrun (release readiness) | New feature | F58 | The second response of ADR 003. |
| Gravitational-wave lab (Section 8.1, 13) | New feature | F60 | The planner's recommended first lab, conditional on F50. |

## Slot mapping (change cycle `final-curriculum`)

Every slot of the reference curriculum (requirements decision 23) with the
lesson that fills it or the feature that will. "Published" names a lesson
`id`. A lab is published only after its dataset's go decision; a capstone's
historical comparison (FL10) is gated separately and is not a lab. The
teaching order inside a course may differ from the label order, as the
change request states (T6, T10, T11; EM4 and EM6 to EM9; FL1, FL4, FL9,
FL5, FL10; AST10 before AST4).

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
| mechanics | M9 | Double pendulum and chaos | lesson | F68 |
| mechanics | M10 | Lagrangian mechanics | lesson | F68 |
| mechanics | M11 | Hamiltonian mechanics | lesson | F68 |
| mechanics | M12 | Resonance and driven oscillators | lesson | F68 (coordinated with F45) |
| mechanics | M13 | Many-body gravitation | lesson | F69 |
| mechanics | M14 | Nonlinear dynamics and bifurcations | lesson | F69 |
| mechanics | M17 | Rotational motion, torque, and angular momentum | lesson, revision 2 | F69 |
| mechanics | M15 | Experimental: real pendulum or accelerometer data | lab | F83, gated |
| mechanics | M16 | Experimental: GW150914 gravitational-wave strain | lab | Published, `gravitational-wave-strain` (F60) |
| thermodynamics | T0 | Gas from simple agents | lesson | Published, `particles-in-a-box` (F11); `course` and `slot` set together by F70, no slot before |
| thermodynamics | T1 | Random walks and diffusion | lesson | F70 |
| thermodynamics | T2 | Kinetic theory of gases | lesson | F70 |
| thermodynamics | T3 | Entropy and thermodynamic equilibrium | lesson | F70 |
| thermodynamics | T4 | Ising model and phase transitions | lesson | F75 |
| thermodynamics | T5 | Molecular dynamics | lesson | F75 |
| thermodynamics | T6 | Heat conduction and diffusion | lesson, enhanced in revision 3 | F76 |
| thermodynamics | T9 | Heat engines and thermodynamic cycles | lesson, revision 2 | F75 |
| thermodynamics | T10 | From finite differences to finite elements and meshes | lesson, revision 3 | F76 |
| thermodynamics | T11 | Applied capstone: thermal engineering of an AI accelerator | capstone, revision 3 | F87 |
| thermodynamics | T7 | Experimental: heat transfer measurements | lab | F84, gated |
| thermodynamics | T8 | Experimental: Brownian motion tracking | lab | F85, gated |
| waves | W1 | The wave equation | lesson | F71 |
| waves | W2 | Interference and resonance | lesson | F71 |
| waves | W3 | Refraction and Snell's law | lesson | F77 |
| waves | W4 | Polarisation and Malus's law | lesson | F77 |
| waves | W5 | Diffraction and imaging | lesson | F77 |
| waves | W6 | Inverse optics | lesson | F77 |
| waves | W9 | Sound waves, resonance, and the Doppler effect | lesson, revision 2 | F71 |
| waves | W7 | Experimental: real optical diffraction images | lab | F52, gated (unchanged feature; home `waves`) |
| waves | W8 | Experimental: wave flume measurements | lab | F74 (go decision exists) |
| electromagnetism | EM1 | Coulomb's law and electric fields | lesson | F72 |
| electromagnetism | EM2 | Lorentz force and charged particles | lesson | F72 |
| electromagnetism | EM3 | Faraday's law and induction | lesson | F72 |
| electromagnetism | EM4 | Maxwell's equations and FDTD | lesson | F78 |
| electromagnetism | EM5 | RLC circuits and resonance | lesson | F78 |
| electromagnetism | EM6 | Waveguides and electromagnetic resonances | lesson, enhanced in revision 3 | F78 |
| electromagnetism | EM7 | Experimental: microwave S-parameters | lab | F54 (go decision exists; unchanged feature; home `electromagnetism`) |
| electromagnetism | EM8 | Experimental: real RLC circuit measurements | lab | F86, gated |
| electromagnetism | EM9 | Applied capstone: adaptive phased-array beam steering | capstone, revision 3 | F80 |
| fluids | FL1 | Advection and diffusion | lesson | F73 |
| fluids | FL2 | Navier-Stokes fundamentals | lesson | F79 |
| fluids | FL3 | Vortex formation and flow around obstacles | lesson | F79 |
| fluids | FL4 | Shock waves and Burgers' equation | lesson | F73 |
| fluids | FL5 | Shallow-water equations | lesson, enhanced in revision 3 | F73 |
| fluids | FL6 | Particle-based fluid simulation | lesson | F79 |
| fluids | FL9 | Finite-volume methods and conservation laws | lesson, revision 2 | F73 |
| fluids | FL7 | Experimental: particle image velocimetry | lab | F53, gated (unchanged feature; home `fluids`) |
| fluids | FL8 | Experimental: real turbulence or flow measurements | lab | F108, gated |
| fluids | FL10 | Applied capstone: reconstructing the 2025 Kamchatka tsunami | capstone, revision 3 | F88 (comparison gated) |
| quantum | Q1 | Schrödinger equation | lesson | F89 |
| quantum | Q2 | Quantum tunnelling | lesson | F89 |
| quantum | Q3 | Quantum harmonic oscillator | lesson | F89 |
| quantum | Q4 | Spin and Stern-Gerlach measurements | lesson | F90 |
| quantum | Q5 | Quantum entanglement, Bell and CHSH | lesson, enhanced in revision 2 | F90 |
| quantum | Q6 | Open quantum systems and decoherence | lesson | F90 |
| quantum | Q7 | Experimental: atomic spectroscopy | lab | F102, gated |
| quantum | Q8 | Experimental: quantum measurement statistics | lab, enhanced in revision 2 | F103, gated |
| astrophysics | AST1 | Three-body problem | lesson | F91 |
| astrophysics | AST2 | Modified gravity | lesson | F91 |
| astrophysics | AST3 | Gravitational lensing | lesson | F91 |
| astrophysics | AST10 | Special relativity and spacetime | lesson, revision 2 | F92 |
| astrophysics | AST4 | Relativistic orbits | lesson | F92 |
| astrophysics | AST5 | Cosmic expansion and redshift | lesson | F92 |
| astrophysics | AST6 | Gravitational-wave chirp simulation | lesson | F93 (cross-links M16, L5) |
| astrophysics | AST7 | Exoplanet transit simulation | lesson | F93 |
| astrophysics | AST8 | Experimental: real exoplanet light curves | lab | F104, gated |
| astrophysics | AST9 | Experimental: galaxy rotation curves | lab | F105, gated |
| materials | MAT1 | Crystal lattices and phonons | lesson | F94 |
| materials | MAT2 | Electronic band structure | lesson | F94 |
| materials | MAT3 | Elasticity and deformation | lesson | F95 |
| materials | MAT4 | Defects and material properties | lesson | F95 |
| materials | MAT5 | Experimental: X-ray diffraction data | lab | F106, gated |
| materials | MAT6 | Experimental: stress-strain measurements | lab | F107, gated |

Count: 17 + 12 + 9 + 9 + 10 + 8 + 10 + 6 = 81, of which 16 labs and 3
capstones.

### Part B, 33 slots

| Path | Slot | Working title | Status, feature |
|---|---|---|---|
| physics reasoning and scientific agents | AI0 | LLM agent designs a projectile experiment | Published, `agent-experiment` (F09) |
| physics reasoning and scientific agents | AI1 | Agent-assisted physics simulation development | F45 (unchanged feature) |
| physics reasoning and scientific agents | AI2 | Scientific code verification and debugging | Published, `verifying-scientific-code` (F46) |
| physics reasoning and scientific agents | AI3 | Counterexample hunting | Published, `counterexample-hunter` (F16) |
| physics reasoning and scientific agents | AI4 | Multi-agent scientific review | Published, `scientific-review` (F18) |
| physics reasoning and scientific agents | AI5 | Agent-assisted real experimental physics | F55 (unchanged feature) |
| physics reasoning and scientific agents | AI6 | Multimodal physics reasoning (still images; enhanced in revision 2) | F96 |
| physics reasoning and scientific agents | AI7 | Interpretable physics explanations and constraints | F96 |
| physics reasoning and scientific agents | AI8 | Physical reasoning from video (revision 2) | F97 |
| scientific law discovery | D1 | Black-box physics: discovering force laws | F66 |
| scientific law discovery | D2 | Physics without prior knowledge | F66 |
| scientific law discovery | D3 | Discovering modified physical laws | F66 |
| scientific law discovery | D4 | Discovering gravity from experiments | F99 |
| scientific law discovery | D5 | Unknown physical worlds | F99 |
| scientific law discovery | D6 | Inverse physics: parameter discovery and uncertainty (enhanced in revision 2) | Published, `inverse-physics` (F23) |
| scientific law discovery | D7 | Symbolic regression for physical laws | F67 |
| scientific law discovery | D8 | Discovering differential equations | F67 |
| scientific law discovery | D9 | Active experimental design (enhanced in revision 2) | Published, `experimental-design-agent` (F20) |
| scientific law discovery | D10 | Scientific discovery under measurement noise | F98 |
| scientific law discovery | D11 | Hidden forces and unobserved variables | F98 |
| scientific law discovery | D12 | Generalisation to unseen physical systems | F98 |
| scientific law discovery | D13 | Discovering conservation laws and physical invariants (revision 2) | F82 |
| physics agent benchmarking | EV1 | Physics reasoning benchmarks (enhanced in revision 2) | F100 |
| physics agent benchmarking | EV2 | Interactive discovery benchmarks (enhanced in revision 2) | F81 |
| physics agent benchmarking | EV3 | Agent versus non-agent baselines | F81 |
| physics agent benchmarking | EV4 | Robustness, cost, and sample efficiency | F101 |
| physics agent benchmarking | EV5 | Scientific failure analysis | F101 |
| autonomous scientific research | R1 | Automated physics analysis pipelines | Published, `automated-analysis-pipelines` (F47) |
| autonomous scientific research | R2 | Scientific evidence maps | F109 (the page is F19, delivered) |
| autonomous scientific research | R3 | Scientific literature and reproducible evidence | F109 |
| autonomous scientific research | R4 | Reproducing a physics paper with multiple agents | F49 (unchanged feature) |
| autonomous scientific research | R5 | Agent-driven materials discovery (enhanced in revision 2) | F110 |
| autonomous scientific research | R6 | Autonomous physics research challenge | F111 |

Count: 9 + 13 + 5 + 6 = 33.

### The Lean slot and the lessons beyond the baseline

| Slot | Working title | Status |
|---|---|---|
| L1 | Proving what the simulation showed | Published, `proving-what-the-simulation-showed` (F08) |
| none | Momentum in a collision, proved | Published, `collision-momentum-proved` (F17) |
| none | What symplectic Euler conserves | Published, `symplectic-euler-conserved-energy` (F17) |
| none | Lean exercises on your machine | Published, `lean-exercises-on-your-machine` (F21) |
| none | The chirp law, proved | Published, `chirp-law-proved` (F56) |
| none | Agent-assisted theorem proving | F22 (unchanged feature) |

Total: 81 + 33 + 1 = 115 slots; 119 lessons and more when complete, the
Lean lessons beyond the baseline included and never hidden.

### Enhancements of existing slots (revision 2), no new slot

| Enhancement | Where it is delivered |
|---|---|
| D6 identifiability, parameter correlations, held-out uncertainty | Delivered by F23 (`pbc.data.fit` and `pbc.data.inverse`) |
| D9 hypothesis-discriminating information gain under a budget, simulated only | Delivered by F20 (`pbc.agents.design`) |
| AI6 still-image affordances and counterfactuals | F96 |
| EV1 physical-tool understanding separated from software interfaces | F100 |
| EV2 full, partial, and no prior-knowledge comparisons under one protocol | F81, on F65's protocol |
| R5 physical multi-objective constraints | F110 |
| Q5 Bell and CHSH inequalities, with Q8 using eligible data only if the gate approves it | F90 (Q5) and F103 (Q8) |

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
| SA1 | B1.1 | `reasoning` | From research question to experiment specification | lesson | F141 |
| SA2 | B1.2 | `reasoning` | Building and verifying scientific simulation tools | lesson | Published, `verifying-scientific-code` (was AI2); extended by F141 |
| SA3 | B1.3 | `reasoning` | Connecting simulators and instruments | lesson | F142 |
| SA4 | B1.4 | `reasoning` | Measurement quality and multimodal observations | lesson | F142 |
| SA5 | B1.5 | `reasoning` | Building a bounded experiment agent | lesson | Published, `agent-experiment` (was AI0); extended by F143 |
| SA6 | B1.6 | `reasoning` | Running adaptive and resumable measurement campaigns | lesson | F143 |
| SA7 | B1.7 | `reasoning` | Counterexamples, physical constraints, and falsification | lesson | Published, `counterexample-hunter` (was AI3); extended by F144 |
| SA8 | B1.8 | `reasoning` | Traceable explanations and experiment reports | lesson | Published, `interpretable-physics-explanations` (was AI7); extended by F144 |
| SA9 | B1.C | `reasoning` | Capstone: Autonomous Physics Lab | product capstone | F145 (on F138's slice) |
| MD1 | B2.1 | `law-discovery` | Unknown systems, priors, and competing models | lesson | Published, `prior-knowledge-in-discovery` (was D2); extended by F146 |
| MD2 | B2.2 | `law-discovery` | Parameter discovery and system identification | lesson | Published, `inverse-physics` (was D6); extended by F146 |
| MD3 | B2.3 | `law-discovery` | Discovering functional forms with symbolic regression | lesson | Published, `symbolic-regression` (was D7); extended by F146 (operator choices) |
| MD4 | B2.4 | `law-discovery` | Discovering differential equations | lesson | Published, `discovering-differential-equations` (was D8); extended by F147 (state selection) |
| MD5 | B2.5 | `law-discovery` | Noise, uncertainty, and identifiability | lesson | Published, `discovery-under-noise` (was D10); extended by F146 |
| MD6 | B2.6 | `law-discovery` | Hidden variables and failures of known laws | lesson | Published, `hidden-variables` (was D11); extended by F147 |
| MD7 | B2.7 | `law-discovery` | Discovering conservation laws and invariants | lesson | Published, `discovering-conservation-laws` (was D13); reused |
| MD8 | B2.8 | `law-discovery` | Active experimental design | lesson | Published, `experimental-design-agent` (was D9); extended by F147 |
| MD9 | B2.9 | `law-discovery` | Generalisation across signals, regimes, and systems | lesson | Published, `generalisation-to-unseen-systems` (was D12); extended by F147 |
| MD10 | B2.C | `law-discovery` | Capstone: System Discovery Lab | product capstone | F148 |
| AE1 | B3.1 | `benchmarking` | Defining scientific quality | lesson | F149 |
| AE2 | B3.2 | `benchmarking` | Building tasks and hidden test worlds | lesson | Published, `interactive-discovery-benchmarks` (was EV2); extended by F149 |
| AE3 | B3.3 | `benchmarking` | Fair baselines and comparison protocols | lesson | Published, `agent-versus-non-agent-baselines` (was EV3); extended by F149 |
| AE4 | B3.4 | `benchmarking` | Independent scoring, sealed evaluation, and provenance | lesson | F150 |
| AE5 | B3.5 | `benchmarking` | Robustness and statistical uncertainty | lesson | F150 |
| AE6 | B3.6 | `benchmarking` | Failure analysis, reviewer evaluation, and regressions | lesson | F150 |
| AE7 | B3.C | `benchmarking` | Capstone: Scientific Agent Testbench | product capstone | F151 |
| RR1 | B4.1 | `autonomous-research` | Generating and selecting research ideas | lesson | F152 |
| RR2 | B4.2 | `autonomous-research` | From a question or publication to a research plan | lesson | F152 |
| RR3 | B4.3 | `autonomous-research` | Literature, novelty assessment, and evidence maps | lesson | F152 |
| RR4 | B4.4 | `autonomous-research` | Reproducible and resumable research pipelines | lesson | Published, `automated-analysis-pipelines` (was R1); extended by F153 |
| RR5 | B4.5 | `autonomous-research` | Multi-agent investigation and scientific review | lesson | Published, `scientific-review` (was AI4); extended by F153 |
| RR6 | B4.6 | `autonomous-research` | Discrepancies, ablations, and follow-up experiments | lesson | F154 |
| RR7 | B4.7 | `autonomous-research` | Independently checkable reports and research memory | lesson | F154 |
| RR8 | B4.C | `autonomous-research` | Capstone: Scientific Research Workspace | product capstone | F155 |

Count: 9 + 10 + 7 + 8 = 34 (30 taught, 4 capstones); 17 published at
`cd69524`, 16 of them awaiting their extension (14, and MD3 and MD4 by F136's
outcome check). Total: 81 + 34 + 1 = 116
core slots.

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

The lesson `equations-from-noisy-trajectories` (F67) stays without a slot
and is counted with the lessons beyond the core.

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

## Experimental data choice

Planner's recommendation for the first measured-data lab, to be confirmed
or overturned by the evidence of the F50 spike:

1. **First lab: GW150914 strain (F60), as a mechanics-course extension of
   M8.** Reasons: the data is small (about 1 MB per detector for 32 s at
   4096 Hz), calibrated, CC BY 4.0 with a stated acknowledgement, in HDF5
   and plain text (readers that lock as ordinary Python dependencies); the
   physics connects to the published course through the two-body orbit of
   M8 and a Newtonian-order chirp model, so it belongs to a course that
   exists instead of waiting for a second course; the measurement-to-model
   loop is complete (measured strain, disclosed filtering, model, residuals,
   a typed claim); the visual is immediately understandable. Risk to
   verify in the spike: the processing steps must be explained so that a
   whitened signal is never presented as the measurement, and the model's
   scope must be stated honestly.
2. **Fallback: NPL S-parameters (F54), after F15.** (Since
   `final-curriculum`: F15 is dropped and F54's course is `electromagnetism`,
   created by F72; the rest of this item is history.) The most compact and
   technically robust dataset (3.1 MB, Touchstone, CC BY 4.0), but it needs
   RF background the course does not teach and has no published course to
   belong to, and ADR 008 allows no lesson without a primary course. It
   becomes the first lab only if F60 is deferred or rejected by the spike
   and F15 has chosen an electromagnetism or waves-and-optics course for it;
   the fallback path therefore runs through F15 before F54, and the F50
   dossiers are the evidence for that choice.
3. **Bridge for F15: the Aalborg wave flume.** (Since `final-curriculum`:
   F15 is dropped; the flume is W8 of the `waves` course created by F71, and
   F52's home is the same course; the rest of this item is history.) The strongest
   measured-versus-modelled set (CC BY 4.0, measured and CFD series), but
   78.6 MB and a waves subject; it is the natural first lab of a waves and
   optics course if the human chooses that topic for F15, and the spike's
   dossier is the evidence for that choice. Once F15 chooses waves, the
   flume is the bridge: its course is the home F54 publishes in, and the
   fallback of item 2 no longer waits.
4. **Not first:** optical diffraction (RAR archives, 46 MB and more,
   photographs), cylinder-wake PIV (1.1 GB MAT), and every Section 8.5
   candidate, for size, format, or course reasons recorded in their cards.

Permissions, sample-file evidence, plotting approach, visual accessibility,
and the size and CI budgets are the spike's deliverables (F50 acceptance
criteria 3 and 5), not assumptions of this roadmap.

## Lesson editorial decision

The Section 11 standard is adopted as written into the requirements and
the architecture (format 2), with ADR 009 for the references. The audit of
the eleven published lessons on 2026-10-09, from their sources at `2f011ea`,
found these evidence-backed improvements, which the pilots and passes
address:

- **No external reference anywhere.** No lesson body contains a URL; M5's
  "Further reading" names two books without a section, a URL, or a reason.
  The standard asks for curated depth paths at the relevant concept, with a
  reason, from the register.
- **Console tables everywhere.** More than forty fixed-width `print()`
  tables carry the numeric results; none is a semantic table with header
  cells (F36).
- **Descriptive captions.** Every figure has a caption and alt text, but
  the interpretation sits in the prose after it, and captions do not
  state the figure's status (F28 figure status, interpretive captions).
- **Hand-typed numbers.** M8 has no inline expression and types every
  number in prose; M2, M3, M4, M6, M7, and A1 type approximate values
  ("about one per cent", "about forty thousand steps") and some alt texts
  carry digits (M6 line 376, M8 line 458, A1 line 339) (F28 check).
- **Unmotivated statements.** The exponential drag solution and the
  Reynolds regimes in M2, the drag law and interpolation bound in M3, the
  "same algebra shows" rotation in M4, the period series and the symplectic
  bound in M6, the elastic-collision formulas in M7, the orbital elements
  and Kepler's equation in M8, the virial correction and the Rayleigh
  distribution in the gas lesson, the residual claim in L1 (editorial
  passes).
- **Limits.** Only L1 has a dedicated "What the proofs do not cover"
  section; M6 and the gas lesson have a subsection; the others state limits
  only inside the assumptions (format 2 `limits`).
- **Openings.** Most lessons open with a physical question or a link to an
  earlier result; A1 and the gas lesson open with the technique (F31).
- **Code sections.** M6, M7, and M8 show four or more excerpts under one
  sentence; no excerpt points at the physically important line (F35).
- **Method distinctions are correct today.** M5 states and implements
  velocity-first symplectic Euler, velocity Verlet with a predicted
  velocity, and classical fixed-step Runge-Kutta 4, and nothing uses
  SciPy's adaptive solver; the passes must keep it so when sources are
  added.

The change cycle `pbc-planning-change-four-workstreams` (requirements
decision 32) adds the editorial voice on top of this standard: F114 (the
style guide), F115 (the pilot on mechanics 01 to 05, human-approved
before expansion), and F116 (the principles in the authoring workflow),
under "Phase 5" below. They change how a lesson reads, never what it
claims.

Candidate sources for M5 (Section 11.3) enter the F30 research as inputs
with documented fitness to check, not as links to insert: each is reopened,
compared with at least one alternative, and recorded in the register only
if it adds a derivation, intuition, or figure the lesson lacks and matches
the exact variant the lesson implements.

## Deferred research candidates

Not features. Each has a trigger for revisiting; until then no Issue.

| Candidate | Why deferred | Trigger to revisit |
|---|---|---|
| F24 Optional local AI physics tutor | Optional, expensive, and must not block the deterministic F13 and F14; the requirements forbid a hosted tutor | F13 and F14 delivered and a learner need recorded in Issues that hints (F38) and recommendations (F14) do not meet |
| CERN CMS event displays (Section 8.1) | A showcase, not a course commitment; CC0 on record | A particle-physics course chosen for F15 or a later course, and F43's 3D viewer justified by it |
| Solar, stellar, and exoplanet observations (SDO, Gaia, TESS) | Observational labs with calibration and selection effects beyond mechanics | A course that needs them; F51 readers for FITS justified by a go decision |
| Rostock PIV + fluorescence | Phase-averaged data; advanced fluid visualization | F53 delivered and a demand for a second fluid lab |
| ALMA DSHARP, ALMA HL Tau, Euclid Q1 | Large files, specialist calibration | An astrophysics course under F15 |
| Electron diffraction, UKAEA MAST, superconducting-qubit tomography, IR interferograms, NIST IR spectra, LenslessPiCam, Haidinger rings, shock-tube schlieren | Size, specialism, rights, or provenance questions recorded in their `survey-only` cards | A course or lab that needs them and a feasibility spike with a go decision |
| JIDAI.nl portfolio page | Outside this repository | A company-site task, tracked there |
| `jidai-nl` organization profile link, repository transfer, project subdomain | Outside this repository; transfer excluded by the requirements | A separate migration decision with its own review |
| A scheduled link-check workflow | Would add a workflow trigger | Link rot found faster than quarterly manual runs catch it, and a review of the trigger |

Deferred by the change cycle `final-curriculum` (2026-10-12), with no
feature and no Issue (change request sections 1, 4.1, and 12, decision 11;
requirements non-goals):

| Candidate | Why deferred | Trigger to revisit |
|---|---|---|
| Nuclear and particle physics (4 slots), plasma physics (3), geophysics and climate physics (4): the 126-slot extension | Outside the core curriculum by the requirements | A separate planning decision after the reference curriculum is substantially published |
| Battery thermal runaway, Formula 1 aerodynamics | Inspiration for T11 and FL2/FL3 only; not selected | A separate planning decision; never an implicit capstone |
| JWST atmospheric retrieval for A7 | Discussed, not selected; A7's exoplanet lessons stay as enumerated | A separate planning decision |
| Any capstone for A1, A3, A6, A7, or A8 | The requirements limit capstones to T11, EM9, and FL10 | A requirements change |
| Physics-informed machine learning, a mathematics curriculum, a generic AI or machine-learning curriculum | Excluded by the requirements | A requirements change |
| Embedding external benchmark assets (NewtonBench, PhysGym, DiscoverPhysics, GravityBench, PhysBench, PhysToolBench, ...) | Inspiration for original contained tasks; licences and assumptions unchecked | A licence and assumption review recorded on a card, lesson by lesson |
| Selecting the Lean build with ADR 014 | Requirements, unresolved question 8 | The human's decision with or after F61 |

## Execution order and first-wave release plan

By dependency, not by number. A wave is a grouping for planning; the human
picks the next feature among those whose dependencies are done.

| Wave | Order within the wave | Outcome |
|---|---|---|
| R0 | F58 | CI within budget, recommended before pages are added but not a gate for R1 (the per-check budgets and ADR 003 decision 6 stay the guard); the release of the MVP tagged by the human (`docs/release-readiness.md`) |
| R1 | F44, F57, F37, F35, F36, F39 in parallel worktrees; then F25 (after F57), F26 and F27 (after F37); then F28 (M1 template pilot); then F30's M5 pilot; then F29 (M1 editorial), F30 (M6 to M8), F29 (M2 to M4) | A clear, honest, identified site with the editorial standard proven on both pilots and the mechanics course migrated; a release "clarity" tagged after it |
| R1, beside | F50 spike (no page) | The go, defer, or reject decisions and the first-lab confirmation |
| R2 | F42, F38, F40, F41, F31, F32, F33, F34, F59; F46, F45, F16, F17 | All lessons in format 2 with diagrams, hints, glossary, search, one instructor pack; trustworthy scientific coding with one counterexample lesson and further proofs |
| R3 | F51, then F60 (or F54 as the fallback, after F15 has chosen its course; since `final-curriculum`, F15 is dropped and F54 waits for F72), F43's first component | The first measured-data lab published after its gate |
| R4 | F54, F53, F52 as their courses exist (F15 gives at most one of them a course; the others wait for a later course feature, or for F53 a justified `mechanics` framing; since `final-curriculum`, F15 is dropped and the courses are F72, F73, and F71, with no `mechanics` framing); F55, F23, F47, F18, F19, F56 | Evidence and advanced labs |
| R5 | F20, F21, F22, F49 | Research capstones |

Phase 4, by dependency; the first wave stays reviewable because every
feature in it is a tooling change with tests (F61, F113, F62, F63) or one
page with accuracy checks (F64). No lesson of the phase is drafted before
F61 and F62 have landed, no lesson that takes the count past 32 before
F113 has [since 2026-10-15: past 45 before the owner's further decision,
under the interim full-run gate that replaced this sentence; F113 stays
paused], and no lesson of waves C2 to C4 before F64 and F113 have (the
gates under "Phase 4"); there is no cost exception.

| Wave | Order within the wave | Outcome |
|---|---|---|
| C0 | F61 and F62 in parallel worktrees; F113 after F61 (paused since 2026-10-15); then F63; then F64 | Verification proportional to a change within the typical-pull-request budget (12 minutes when planned, 20 minutes since ADR 015); a full run that fits the timeout at 110 lessons (open: F113 paused, ADR 017 proposed, the interim gate under question 10); eight courses, the reference curriculum, and the slots; verified previews; the course-first Learning Path, before the bulk of the lessons |
| C1 | F65 (may start during C0); after F61 and F62, and after F113 once the lesson count would pass 32: F66 and F67; F68, F70, F71, F72, F73 in parallel worktrees; F69 after F68; F74 after F71; F52, F53, F54, F45, F55 as their dependencies are met | The discovery foundation and its first lessons; the first lessons of thermodynamics, waves, electromagnetism, and fluids; advanced mechanics; the second measured-data lab (W8, go decision in hand) and the already planned labs as their courses exist |
| C2 | After F64 and F113: F75, F76 after F70; F77 after F71; F78 after F72; F79 after F73; F80 after F78; F81, F82 after the discovery lessons; F83 to F86 through their gates | Core subject expansion, the finite-difference to finite-element bridge, conservative fluid methods, the phased-array capstone, the first benchmarks, invariant discovery, and gated labs |
| C3 | After F64 and F113: F87 after F76; F88 after F73; F89 to F95 by dependency; F96, F97, F98, F99, F100, F101; F102 to F108 through their gates | The thermal and tsunami capstones (the tsunami comparison only after its gate), quantum, astrophysics with relativity, materials, the remaining reasoning, discovery, and benchmarking lessons, and gated labs |
| C4 | After F64 and F113: F109, F110, F111; F49 and F22 as their dependencies are met; F112 after every lesson feature of the phase | The research capstone, the last path lessons, and the completion audit, which declares completion only when no core slot is outstanding |


*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The outcome of wave C0 above, "a full run that fits the timeout at 110 lessons (open: F113 paused, ADR 017 proposed, the interim gate under question 10)", is superseded history: the full run fits the one `build` job's timeout of 150 minutes up to 127 lessons, the complete planned curriculum (requirements question 23, Issue #543). F113 stays paused, a possible next step, and ADR 017 is not approved; the waves' order is unchanged.
Phase 5, the change cycle `pbc-planning-change-four-workstreams`
(2026-10-15), as four workstreams that run beside each other in separate
worktrees. The budget and documentation work does not wait for the
approval that expands the editorial pilot; the verification work never
shares a feature with the editorial pilot. Where F117, F118, and F120
depend on F61, "F61" means its delivered selection, base, and regenerated
context (pull requests #152 to #166), not the closure of Issue #147: F61's
criterion 9 is recorded by F118 under unresolved question 10 and its F113
clause is paused, so the rule that a feature starts when its dependencies
are done is met for them by the delivered pull requests.

| Workstream | Order within it | Outcome |
|---|---|---|
| Editorial (change 1) | F114; then F115 (one pull request per lesson or per pair, the human's choice), reviewed individually and as a sequence; the human's approval of the pilot recorded on F115's Issue; then F116 | A documented, reusable editorial voice, proven on mechanics 01 to 05, inherited by future lessons through the authoring workflow; expansion beyond the pilot is a later decision, not a feature of this roadmap |
| Learner instructions (change 2) | F117 in reviewed steps: the entry-point contract and the setup page, the entry points of the published lessons behind the unchanged footer, then the switch of the footer and the check | Every published lesson runs its experiment from a clone with Git and uv alone; no maintained document instructs anyone to rebuild or preview the website |
| Verification (change 4) | F118 first and quickly (its record of the measured full run at the current lesson count is what the owner's interim full-run gate rests on); then F119 and F120 in parallel worktrees; F121 only after the owner accepts ADR 017 | The audit with coverage evidence, the measured full run and the interim gate, the removals with regression evidence, the staged evidence and the decision record; incremental `main` only if accepted |

Every lesson feature of waves C1 to C4 that takes the count past 32
waits for the interim gate F118 records and the owner approves, for
F121, or for F113 resumed (the amended full-run gate under "Phase 4");
since 2026-10-15 that gate is recorded (60 minutes for the one `build`
job, up to 45 lessons).

Phase 6, the change cycle `scientific-atelier-atlas` (2026-10-17), by
dependency. The skills come first; the preview (the foundations with one
lesson, the home page, the static atlas, the interaction) is inspected by
the owner before the rollout; the pilots run beside the preview once the
skills exist; the pendulum waits for the owner's decision. Every feature
of the phase that changes a shared input is a full run on each pull
request and adds no lesson.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Atelier 0 | F122, with the owner's approval of each candidate's outcome; nothing else of the phase before it | The audited, pinned skills, the project-owned visualization skill, the skills configuration check, and the contract |
| Atelier 1, the preview | F123 and F125 in parallel worktrees after F122; F124 after F123 and F125 (its capstone highlights read the manifest); F126 after F123 and F125; the owner's review of the preview (home, atlas, one lesson) at desktop, tablet, and phone widths recorded on the Issues of F124 and F126, with the display label and the navigation wording decided | The atelier's foundations on every page, the home page with its verified opening figure, the atlas with its manifest and its interaction, one lesson in the reading column: the end-to-end preview, inspected before any broad rollout |
| Atelier 2 | F127 after the preview gate, by its migration plan, sequenced with F115 and the lesson features in flight; F129 after F122, beside the preview, with its figure pilot outside mechanics 01 to 05 or sequenced with F115 | The rollout to every course, lesson, and supporting page with the owner's final visual acceptance; the two skill pilots and the owner's decision on authoring integration |
| Atelier 3, optional | F128 when the owner decides unresolved question 14 | The validated interactive pendulum on the home page |

Beside the atelier, the order the change request suggests (section 11)
for the rest of the roadmap: the fix of Issue #206 and F117's post-merge
evidence (criteria 7 and 8, the follow-ups #203 and #204), because no run
on `main` passes until #206 merges and every feature needs a passing
`main`; F114's tracking reconciled and the editorial pilot F115 and the
integration F116; the runner-equivalence evidence and the owner's decision
on F120 and F121, with F113 paused unless resumed; the eligible lesson
features within the interim capacity, reassessed before 45 lessons; and
F112 for completion reporting only when the slots and the checks support
it. This is a scheduling recommendation, not a gate: nothing of the
atelier requires the verification work to finish first, and no lesson
waits for the atelier.

Phase 7, the change cycle `risk-proportionate-workflow` (2026-10-19):
two features, strictly one after the other, never beside another change
to the workflow scripts, each Level 3 with the owner's approval of its
diff. Nothing of it starts before this planning and ADR 020 are approved;
features in progress (F123) finish under the contracts they started with,
except that the protected list of `guardrails.conf` and the code-owner
rule apply at the merge gate to every pull request finished after F130's
merge (ADR 020, Status; "Phase 7"). On 2026-10-19 the owner accepted, by
approving the round 4 revision of this planning's review (11:42 UTC),
that the merge approval gate is the one exception to the rule of
requirements decision 39 that a feature in progress finishes under the
contracts it started with; the requirements are not edited for it.
Lesson features and the atelier are not blocked by it and run beside it
in their own worktrees, under the workflow of the day they started.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Workflow 1 | F130, after the approval of this planning; then two features of any kind run under its rules and their effect is recorded on its Issue | Pending later-gate evidence committed and published without an owner exception; the risk level derived and refused to lower; the merge-gate verification that refuses every forgeable approval; quick partial feedback for Level 3 with an unchanged final acceptance; the budget policy where the checks read it; the time log |
| Workflow 2 | F131, after F130 is merged and the two features are observed; then the pilot of five features and the six measurements recorded on its Issue | The traceable chain of delta reviews for Level 2 with every finding's disposition, the fingerprint closed, mechanical triage of minor and suggestion findings, Level 3 full in every round |

The owner's actions of mechanism A (ADR 020 decision 3) are performed by
the owner at any time; from the day they exist the merge gate is GitHub's,
and until then the present practice continues.

Phase 8, the change cycle `site-navigation-and-atlas` (2026-10-30), by
dependency. Each feature changes shared inputs and is a full run; F133 and
F135 change the same lesson template and CSS and are never in flight
together; lesson features run beside the phase in their own worktrees and
rebase on what merged before them. F127 (the rollout) waits for the
phase.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Navigation 1 | F132 | The four-item menu, the footer with the secondary pages, About up to date |
| Navigation 2 | F133 after F132, once #338 matches its block (the pre-start gate of the reconciliation notes), with the owner's approval of the twelve illustrations; F135 after F132, before F133 starts or after it is merged | The two-layer Course Atlas with its registered illustrations and the relationships on the lesson pages; the glossary on demand and the improvement links |
| Navigation 3 | F134 after F133, once #339 matches its block (the pre-start gate); then the owner's rendered pass on F133 and F134, the new preview gate of F127 | Home as a landing page with the hero, Run the code with three routes, How we verify the science |

Phase 9, the change cycle `part-b-scientific-products-and-research`
(2026-11-01), by dependency (the rules under "Phase 9"). F136 is a full
run that waits for F133 and is never in flight with F134; the lesson
features of Stage C and D run in their own worktrees and rebase on what
merged before them; every feature that adds a lesson waits for the
capacity gate once the count would pass 110.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Part B, Stage A | This planning (the inventory), then F136 after F133 is merged | The four paths, 34 core slots, the extension slots, and the product capstones declared and shown, with every published address intact |
| Part B, Stage B | F137; then F138; then F139 and F140's desk spike (after F138, no purchase); F140's physical pilot after the owner's decisions on questions 17 and 18, taken on the spike (gating live hardware only) | The evidence contract proven, the simulator vertical slice with the instrument contract, the guided and manual routes measured, and a go or no-go for one instrument |
| Part B, Stage C | F141; then F142 and F144; then F143; then F145. Beside them, F146 and F147; then F148 after F145 | Path 1 with the Autonomous Physics Lab, then Path 2 with the System Discovery Lab |
| Part B, Stage D | F152 (may start after F136); F153 after F150; F154 after both; then F155. F149, then F150, then F151 (after F145) | Path 3 with the Scientific Agent Testbench, Path 4 with the Scientific Research Workspace |

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The capacity gate of these
waves is 127 lessons, not 110 (requirements question 23): the gate
"once the count would pass 110" in the paragraph above is superseded
history, and a lesson feature waits for the owner's reassessment only
when it would take the count past 127; F140's
physical pilot also waits for the owner's confirmation that the device
is available (questions 17 and 18, decided on #508 on 2026-11-13).

Phase 10, the change cycle `textbook-layer` (2026-11-04), by dependency
(the rules under "Phase 10"). F156 waits for F136 and is never in flight
with it; F156, F157, and F158 run one after the other, since all three
change `pbc.authoring` and the shared CSS; the batches follow content
stability, not a calendar.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Textbook 1 (set the standard) | This planning; F115 and F116 on their own course; F156 after F136 is merged | The source, the generator, and the two pilot introductions approved by the owner as the standard; the rubric's two additions |
| Textbook 2 (the journey and Home) | F157 after F156; then F158, the hero last, with the owner's approval on the rendered page | The atlas opens with the learning journey, About states the mission and philosophy, Home orients a first-time visitor |
| Textbook 3 (during development) | F159, F161, and F162, each when its courses are content-stable, in any order; F163 after F136 and the capstones of its paths | Every course and method path opens with an introduction |
| Textbook 4 (at the end) | F160 after the batches, F115, F116, and F127 | The whole material read and corrected as one book |

Phase 11, the change cycle `teaching-by-construction` (2026-11-13), by
dependency (the rules under "Phase 11"). F174 and F175 change shared
inputs and are never in flight with each other or with F127; the figure
rollouts F171 and F173 likewise. The pilots run beside the lesson
features of Part B, which they do not block. Conditional features start
on the owner's recorded decision.

| Wave | Order within the wave | Outcome |
|---|---|---|
| Teaching 1 (guidance and shared presentation) | This planning; F164 (before F175, which selects its skill); F174 and F175 one after the other, in either order; F170 and F172 in parallel, on different lessons | The teaching skill and its selection rule; the compact header and reproduction disclosure; the display forms, Source link, and highlighting of ADR 023; the figure-language and provenance pilots with the owner's decisions |
| Teaching 2 (pilots) | F166 after F164; F165 after F164 and F175; F167 after F165 and F166, with the M1 to M5 sequence review and the owner's decision on the approach; F176 after F175 | The didactic pilots on M1, M3, and M5; the code-selection pilot on MAT6, W7, FL2, SA5, and a Lean lesson |
| Teaching 3 (calibration and integration) | F168 after F167's decision; F169 if the owner approves; F116 after F168's decision; then F127 (after F174 and F175, as its block says) | Four archetype maps; at most one further redesign; the authoring guide, template, and rubric carry the approved principles |
| Teaching 4 (conditional rollouts) | F171 after F170's decision; F173 after F172's decision; F177 and then F178 after the owner's choices on F167 or F168 | Figure language and provenance across the site, as decided; at most two purposeful interactions |
| Capacity (questions 23 and 24) | The owner's decision at the review of this planning; then F113, F121, or the workflow's timeout as chosen; F179 only on a yes to question 24 | A full run that fits before Part B stages C and D pass 110 lessons |

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Questions 23 and 24 are
decided: the workflow's `build` timeout at 150 minutes and the lesson
limit at 127; F113 a possible next step, F121 not approved; F179 and the
proposal #385 parked. The Capacity row's outcome "before Part B stages C
and D pass 110 lessons" is superseded history: the 150-minute timeout
covers the full run up to the 127 lessons of the complete curriculum,
stages C and D included.

Features F13 (#89) and F14 (#94) are delivered with their approved scope;
F64 keeps their progress marks and recommendations on the redesigned path.
F15 is dropped by `final-curriculum` (ADR 013 decision 7) and is never
scheduled: the courses of the labs F54, F53, and F52 are created by F72,
F73, and F71, and each lab starts when its course feature and its other
dependencies are delivered (the Phase 4 waves above). F12's workflow is
unchanged; the reference protocol of F28 applies to agent-drafted content
through `docs/authoring.md`.

The first wave stays reviewable because every feature in it is one of:
a tooling change with tests (F58, F35, F36, F37, F44, F39), a page with
accuracy checks (F25, F57, F26, F27), or one lesson at a time with two
independent reviews (F28, F30, F29). No feature in R1 implements a lab,
sends outreach, or creates content for the JIDAI website.

## Verification strategy for the next phase

What each new kind of artifact is checked by, extending `docs/architecture.md`
("Inside one verification run"). Every check is an entry in
`scripts/verify.conf`, runs identically locally and in CI, and fails on a
violating input shown by a test; the one deliberate exception is named.

| Artifact | Check | Feature |
|---|---|---|
| Lesson metadata (course, methods, outcomes, related, format) | Lesson source check: vocabulary, counts, existence; path page and header generated from it | F37, F28 |
| Format 2 parts: limits, self-check, claim labels, figure status, "Go deeper" keys, tables, computed numbers | Lesson source check for lessons that declare format 2; the default flips when every lesson has migrated | F28 |
| Reference register | Schema; every key used or reserved; no raw URL typed in a lesson source, with the helper-generated structural links of I22 exempt | F28 |
| External link validity | `scripts/check-links.sh`, on demand, never in `verify.conf` and never a merge gate (ADR 009) | F39 |
| Dataset cards and samples | Schema; caps; checksum; rights; a parsing test per sample; the build passes with data portals and external web hosts blocked | F50 |
| Measured-data figures | Status label from the sample's artifact type; measured-versus-model helpers; review | F51 |
| Diagrams | Executed cells, `conceptual` label, byte-stable | F32 to F34 |
| Page payload | Built-site check: initial 3 MB (raised from 1.5 MB by the project owner on 2026-10-10; the F44 block above is the historical record of the 1.5 MB that feature delivered and measured), on demand 3 MB, 5 MB in all; the budget table of `docs/architecture.md` is authoritative | F44, F43 |
| Widgets and components | The F07 checks plus the observed-value test and the keyframe | F43 |
| Coding-agent exercises | A test that no workflow, script, or check invokes an agent; the produced reference code and tests verified like any code (ADR 010) | F45 |
| Harness lessons | Replay without credentials; the ADR 004 boundary tests on every allowlist | F16, F18, F20 |
| Identity text | Built-site check that the canonical text is where it must be and nowhere else; `CITATION.cff` schema | F57 |
| CI structure | Every check in exactly one group; one aggregate required check; permissions | F58 |
| Local execution | `./scripts/verify.sh` unchanged in meaning; the setup page's required commands equal CI's (superseded by ADR 016 decision 5 and F117 on 2026-10-15: the page's Python-only commands are performed from its text in a fresh clone and the equality with `ci.yml` is dropped; see the row "The experiment entry point of a lesson" under the change cycle `pbc-planning-change-four-workstreams` below); optional workflows "not verified" | F39 |

Added by the change cycle `final-curriculum`:

| Artifact | Check | Feature |
|---|---|---|
| Lesson input digests and the selection | The digest changes for every input kind and is absent for an unfollowable lesson; the selection equals the changed lessons, or every lesson when a lesson has no digest or a shared input changed; a run on `main` and a run without a base verify everything; the published site is the fully verified one | F61 |
| The base of a pull request run | Published only after `verify` passed; retrieved read-only and accepted only when the run that produced it is a `push` run on `refs/heads/main` whose `verify` concluded with success, established from that run's recorded event, branch, and conclusion and never from the artifact's name or recency; its contents are data, nothing in it executed or read as configuration; complete and of the current format; an artifact of a pull request run or of a failed `main` run is rejected, and a missing or rejected base runs everything | F61 |
| The context of a page on a run with a base | An inserted or retitled lesson, or a changed prerequisite or related link, updates the unchanged pages that show it; every page names the commit of the run; the pages that are not lessons are never restored | F61 |
| The identity of the checks | A change to any input of the identity makes the run a full run that restores nothing from the base; no reproduction compares bytes with a result of the base; a base without an identity runs everything | F61 |
| The lesson shards and the assembly of a full run | The lesson shards (shares of the lessons derived from their count, not the division of `tests/e2e/shards.json`) cover every lesson exactly once within the lesson-shard size and equal the workflow's; every comparison of bytes is on the machine that computed them; the assembled site's lesson pages equal the shards' reproduced pages; a failing shard or an incomplete assembly fails `verify`; every job of a full run within 35 minutes at the measured size and in the projection to 110 lessons | F113 |
| The curriculum file and the `slot` field | Schema; 115 slots in the agreed counts; every slot known; no slot filled twice; a planned slot never linked or counted; the home page's planned list derived from it | F62 |
| The prerequisite graph across strands | A prerequisite in a later strand is accepted (the T0 to T2 progression, a mechanics lesson on a Lean lesson); a later prerequisite in the same strand and a cycle are rejected; the course view orders by the slot order of the curriculum file; every previous address resolves | F62 |
| Lesson previews | Exactly one per lesson, traced to its figure cell or the fallback, byte-stable, with alt text, within the path page's payload | F63 |
| The Learning Path page | Equals front matter and the curriculum file; every lesson reachable without scripts through its course and each path; every previous address and graph node resolves; accessibility, keyboard, payload, and width checks | F64 |
| Discovery environments and benchmark scores | The hidden truth unreachable through the allowlist; scores recomputed from frozen traces; baselines on the same environment and budget; no live call in CI | F65 and every path lesson |
| Capstone and finite-element lessons | The credibility claim and figure labels present; the reference comparison and the refinement figures generated by the build; the required path within the page budget on the pinned stack; an optional tool's artifact carries a card | F76, F80, F87, F88 |
| Generated motion clips | Reproduced by the build, labelled generated, within the on-demand budget, loaded after a user action | F97 |
| Curriculum completion | Every slot classified as filled, gated, removed by a recorded decision, or outstanding, adding up to 115; "complete" only with no outstanding slot; gated labs listed apart with their dossiers; sampled reproductions from a fresh clone; the manual passes recorded | F112 |

Added by the change cycle `pbc-planning-change-four-workstreams`:

| Artifact | Check | Feature |
|---|---|---|
| The editorial style guide and the rubric | Reviewed documents, not checks: the guide's examples name their source lessons and articles; the rubric names a weakness with evidence and an action, never only a score; the existing lesson source checks, claim and figure checks, and reproduction checks pass unchanged on every piloted lesson, and no scientific claim, result, formula, or verified artifact changed for style (independent review per lesson) | F114, F115, F116 |
| The experiment entry point of a lesson | Every lesson declares one; it is an input of the lesson's digest and has a unit test; run in a fresh clone with the learner's `--no-dev` commands, it regenerates the lesson's figure files byte for byte (one figure-writing function per figure serves the entry point and the page's cell, which shows the written file; a figure kind documented as unable to reach byte identity is compared as an image at the page's rendered size) and its numbers at displayed precision within 30 seconds, against what the run computed on the same machine, for every lesson on a full run and for the selected lessons on a selective run; the footer lists its commands and no render or preview command; the setup page's Python-only commands run from the page's text, produce an environment without the `dev` group, and run one experiment of each non-Lean lesson kind; no maintained document instructs a reader to rebuild or preview the site (a test over the maintained guides, the home page, the instructor packs, and the generated footers) | F117 |
| The verification call graph and its removals | Each removed or consolidated check has a coverage argument and a regression test that the violation it caught still fails `verify`; the check identity is split only with a test per domain that its inputs are complete; the `integration` division runs every test exactly once; the targeted run builds no site and reports the selection CI will make (a test); the agent workflow's local obligation per change type is tested where a script enforces it | F118, F119 |
| The full run and the interim gate | The measured `build` job of a full run at the lesson count of the day, recorded with the run identifiers and the cache state, and the lesson count the approved timeout covers; a projection is labelled as one | F118 |
| Inherited results on `main` (only if ADR 017 is accepted) | A full and a selective verification of the same commit produce the same publishable site except the documented provenance fields; a missing, expired, invalid, stale, or incompatible base, a changed shared input, a changed check, and a changed environment identity each fail closed to execution, a test per case; every inherited result carries its origin and no pull request artifact or unverified run is accepted as a base; `deploy` publishes the verified artifact and builds nothing; the exceptional full run is invocable and finishes under its approved timeout | F120 (evidence), F121 (delivery) |

Added by the change cycle `scientific-atelier-atlas`:

| Artifact | Check | Feature |
|---|---|---|
| The agent skills | The skills configuration check, the one check that reads `.agents/skills/` (as data to validate; an ungrouped entry of `scripts/verify.conf` in the group `default`, run by the `workflow` job in CI and by the targeted run locally): every directory under it has a `SKILL.md` and a provenance record with the required fields and a matching digest, and every skill a committed feature plan names exists; the boundary test: no workflow, script, check, build step, or CI job invokes, installs, or fetches a skill, and the build and every check except the skills configuration check pass with the directory absent from a scratch copy; a test per case. Discovery per role, profile, and provider is a recorded demonstration, not a check | F122 |
| The map manifest | Schema (course, path, slot, and concept references only: no illustration reference, no lesson reference); every course, path, slot, and concept reference resolves (the requirements' lesson-reference rule holds vacuously); every concept names at least one slot; every capstone slot of the curriculum file represented by exactly one concept; no field the curriculum file or the front matter holds; no prerequisite written; an unknown field rejected; a failing test per rule | F125 |
| The atlas | All eight courses, the four paths, and the Lean and method views present, the views listing every published lesson by its method tags; the published counts equal the lessons; the prerequisite edges equal the front matter and none belongs to a planned lesson; every conceptual edge has its type and rationale; a capstone link only for a published capstone; no planned slot linked or counted, and planned content distinguishable without colour alone; a capstone's planned description is the manifest's explanation of its concept and nothing else; every published lesson reachable without scripts through the map (the lessons without a slot through the Lean and method views) and through the index; every previous address, anchor, and graph node address resolving; the textual equivalent naming every concept and edge; the accessibility scan, the keyboard pass, the reflow at 320 CSS px; the payload of the page and of the enhancement; the modules making no request, cookie, or storage while every control is operated, and `progress.js` the only storing script; the map's labels at or above the minimum size at desktop and tablet widths; the search index unchanged in meaning; byte-stable rebuilds | F125, F126 |
| Visual assets and their sources | Every SVG under `site/assets/` has a provenance entry (author and licence, or the generating module); the committed-artifact check exempts a tracked `.svg` under `site/assets/` only when the register names it with an author and a licence, and rejects an unregistered SVG, every raster, every other image type, and every image file outside `site/assets/` as before (ADR 018 decision 2 amending ADR 002; a failing test per case); no raster committed; no other-origin resource; every figure cell carries its status; an illustration in an opening has its class and source recorded; a conceptual illustration in a lesson is an executed cell, never a committed file; no image presents artwork or a mockup as a result (review) | F123, F127 |
| The home page | Counts and names from the metadata and the curriculum file; every planned item labelled and never linked; the opening figure drawn by an executed cell of a verified module with its status, alt text, and provenance, byte-stable, computed by no script; the heading "From a question to a working model" absent; every sentence true (review) | F124 |
| Fonts and payload | Every font served from the site's origin with its licence text; the initial payload of every page within 3 MB with the sizes recorded; every new colour pair passing the contrast test | F123 |
| The lesson template | On every lesson it reaches, the executed cells, numbers, figures, claims, section identifiers, references, and footer commands unchanged: the diff of the executed outputs, the reproduction check, and the experiment check in a full run | F123, F127 |
| Rendered review | Three parts on every feature that changes a user-facing visual surface: the implementer's screenshots at desktop, tablet, and phone widths as evidence artifacts (never committed site assets); the independent reviewer's assessment with the built HTML and the sources; the owner's manual pass, which is the final visual acceptance. Never a pixel comparison or a full render on an ordinary lesson change | F123 to F128 |
| The interactive pendulum, if decided | The browser trajectory equal to the Python reference within the stated tolerance at the reference parameters (a built-site test); starts paused; reduced motion; the controls by keyboard; the static fallback; no request, cookie, or storage; the payload | F128 |
| The skill pilots | The piloted lesson's values at displayed precision, commands, claims, and references unchanged (the experiment and reproduction checks); the diagram's science reviewed independently; the record with before and after artifacts, cost, limitations, and the owner's decision | F129 |

Added by the change cycle `risk-proportionate-workflow`:

| Artifact | Check | Feature |
|---|---|---|
| The completion record with criterion gates | A record whose only unmet criteria are pending for a later gate is committed and published without an owner exception and without closing the Issue; `complete` only when every criterion is met; `pending` refused for the `implementation` gate; the record and the handoff note in the review fingerprint (a test per rule) | F130, F131 |
| The risk level of a change | The highest of the paths' minimum (the approval request's own path not counted), the mechanical triggers on the diff, and the recorded assessment; a level below the path minimum refused, and below a trigger reading refused unless the approval request names the lowering; a lowering accepted only as a request for the owner's authorization at the merge gate, of a trigger reading or an assessed level and never of the path minimum, with the required level kept until the owner's word and the required level, the requested level, and the head recorded; no script accepts an agent's assertion, a comment or review by the agent's own login, a file, a flag, or a chat statement as the owner's approval; a forged assertion refused (a test per form) | F130 |
| Level 3 verification | Intermediate `--only` runs recorded as feedback, never evidence; the final review made on a complete verification of the final tree and never with `--unverified`; the targeted tier refused when the check identity differs (tests) | F130 |
| The time log and the base re-fetch | Five fields per run, read by no gate (a test); the base not re-fetched when the latest accepted run is the one recorded, with the provenance rule unchanged (the F61 tests) | F130 |
| The review chain | A Level 2 chain accepted only when it begins with a full review, is contiguous, ends at the current tree, and every finding has a disposition; a delta whose reach is not certain (a Level 3 path, a trigger, a shared input, an exported interface, an unresolved finding, an undecidable search) requires a full review; no line-count threshold; Level 3 full in every round; Level 1 without a review (a test per rule) | F131 |
| Mechanical triage | Minor and suggestion findings at Levels 1 and 2 accepted or deferred with a reason, published once, a follow-up Issue per DEFER; critical and major, and everything at Level 3, triaged in full (tests) | F131 |
| The guarantees that stay | The complete CI run, the required check `verify`, the deployment of the verified artifact, the digest, the selection, the base provenance, the check identity, the determinism check, and independent review unchanged: the F58, F61, F119, and F122 tests pass unchanged on both features | F130, F131 |

Added by the change cycle `site-navigation-and-atlas`:

| Artifact | Check | Feature |
|---|---|---|
| Navigation | Exactly four menu items and the search in the header; the secondary pages in the footer; no link twice; every page reachable and every address resolving; the F57 identity check unchanged | F132 |
| The two-layer atlas | Twelve sequences and the Lean entry; one open at a time without a script; every published lesson reachable without scripts and by keyboard; the existing anchors opening their sequence; the counts equal to the lessons; no planned slot linked or counted, and planned content distinguishable without colour; the three engines and the accordion fallback with the wide rule disabled; no request, cookie, or storage from the module; the search index unchanged in meaning; byte-stable rebuilds; the progress marks, the progress explanation and controls, and the recommendations of F13 and F14 on the page, with the learning path data `recommend.js` reads (their tests unchanged or replaced by equivalent ones) | F133 |
| The manifest's sequence entries and the relationships | One entry per course and path with a description and a registered illustration, a failing test per rule; the concept rules of F125 kept; the conceptual connections and capstone membership on a published lesson's page equal to the manifest, none on a planned lesson | F133 |
| Raster interface artwork | Every WebP or PNG under `site/assets/` registered with origin, licence or terms, and master hash; the committed-artifact check admitting it only through its entry and rejecting an unregistered raster, an incomplete entry, every other image type, and every image outside `site/assets/` (a failing test per case); no text, number, or formula in the pixels and the visual check recorded (review); a regeneration check on demand where a script exists, never in CI | F133, F134 |
| The hero | One default pair and one `<h1>` in the HTML; each of the eight pairs 1a, 1b, 1c, 2a, 2b, 2c, 3a, and 3b present in the data file and rendered through the `hero` parameter; no layout shift; no storage or request; the copy only in its data file, validated. Since round 2 of F158 (2026-11-10): one fixed headline and subtext in the HTML, the same with and without scripts and after a reload, the pairs kept in the data file as an unused reference, no `hero` parameter | F134, F158 |
| How we verify the science | Every worked example's target checked by the build, a missing target failing it; the Evidence map reachable from the page and the footer | F134 |
| The improvement links | Every link names an existing form and a parameter that is an `id` of a field of that form (a unit test); one manual check on github.com recorded | F135 |

Added by the change cycle `textbook-layer` (I35):

| Artifact | Check | Feature |
|---|---|---|
| The prose sources of the layer (an introduction file per sequence, the journey file, the Home copy file) | Read through the validated reader the other sources use: prose (inline Markdown) and references only; every reference to a sequence, a slot, or a glossary term resolves or the build fails; a lesson list, title, count, prerequisite, outcome, capstone identity, or publication state in a file rejected, and any other field rejected; the page sources and the introduction files one to one (a page source without its file and the reverse fail); a failing test per rule, written before the change | F156, F157, F158 |
| The introduction page | Every section of decision 43 present; the lesson list, the published and planned counts, the prerequisites from outside the sequence, and the capstone derived from the curriculum file and the front matter and equal to the atlas; a planned lesson shown with its label and working title, never a link, never counted; complete without scripts and holding no state; in the search index, with the index unchanged in meaning for every other page; the accessibility scan, the keyboard pass, the reflow at 320 CSS px, the payload; byte-stable rebuilds | F156; F159, F161 to F163 for their pages |
| The links to an introduction | The atlas panel of a sequence with an introduction and the header of each of its lessons link to it; no link for a sequence without one; every lesson address, anchor, bookmark, and graph node resolving and the learner state unchanged: the test over the previous addresses and the F13, F14, and F133 tests, unchanged or replaced by equivalent ones with the reason recorded | F156; the batches |
| The journey on the atlas and About | The same Part A and Part B text on both pages from the one source (a test; *since Issue #483, recorded 2026-11-13:* the atlas no longer shows the journey, About alone uses the source, and the atlas tests of #483 replace the atlas half of this check); the cards, panels, anchors, address module, and learner state of F133 unchanged (its tests); the attribution unchanged (the F57 check); every existing anchor of About resolving; no sentence presenting an AI result as a discovery and the three kinds of evidence distinguished (review, recorded in the completion evidence) | F157 |
| The hero image | Since Issues #482 and #487: one illustration (the owner's double pendulum) as three derived WebP files under `site/assets/hero/` (1200, 1480, and 1774 px wide), each admitted by the committed-artifact check only through its register entry (origin, master, and master hash, and no licence or terms, as ADR 021 decision 2 as amended on 2026-11-12 states for the files the hero data file declares; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), with its alternative text; the unit tests on the committed bytes (the floor under the copy, the plateau, the faded edges, the composition); no text, number, or formula in the pixels (the visual check of ADR 021 decision 1); one `<img>` with `srcset`, `sizes`, its intrinsic size, and the priority hint in the HTML; no hero script, no `<noscript>`, no parameter, the page the same with and without scripts; exactly one hero file requested per load, the one sized for the viewport (the browser test, with the payload measured); on the render, the WCAG contrast of the text against the darkest pixel behind it at the five sizes and at 200 % text, and the paper at the four edges of the image's box; no storage, no request beyond the image; no layout shift, the 2:1 box reserved with the files blocked and loaded; *history (F158 rounds 1 and 2, until Issue #482):* four derived WebP files from the atlas masters, each with its own test and a licence or terms in its entry, the default image in the HTML, with scripts exactly one hero image requested per load and the query parameter `hero-image` forcing each one, the scan of I16 extended to the hero script; the layout rule of "Home page" at 1280 by 800, 768 by 1024, 390 by 844 (at least 40 % of the image above the fold), 360 by 640, and 320 CSS px (the primary action at least 24 px above the fold) and at 200 % text scaling; the compact header below 640 CSS px with its native menu (the F132 header test unchanged; the keyboard and navigation checks opening the menu; the header's own tests) | F158 |
| The copy of Home | The sections from the copy file in the order identity, educational philosophy, curriculum, integrity, validated like the hero data file; "What you can learn" from the journey source with at most one owner-chosen published lesson per part, named by slot and checked against the published lessons at build time, or none; no code chooses example lessons or a capstone (the tests of the removed code replaced, the Level 3 path); Home and the header giving the same two destinations (the F132 header test) | F158 |
| A lesson revised by a batch | A rubric finding with its evidence and action as the reason; no equation, value, output, or claim changed (the experiment and reproduction checks of F117, the diff of the executed outputs), or the Level 3 path of ADR 020 followed; no transition added to an unrevised lesson and no lesson rewritten (review); an introduction whose sentence no longer holds corrected in the same pull request as the lesson change (review) | F159, F161 to F163; F160 |

Manual gates that stay manual: independent physics and pedagogy reviews per
lesson (through the existing review workflow); the human's approval of
identity copy, of the sandbox profile, of any CI or ruleset change, of
every go decision on a dataset, of each course's lesson list in its
Issues, and of the curriculum file; a screen-reader pass per release;
since `pbc-planning-change-four-workstreams`, also the human's approval of
the editorial pilot before the voice reaches another lesson, the owner's
decision on the interim full-run gate (unresolved question 10), and the
owner's acceptance or rejection of ADR 017 (question 9); since
`scientific-atelier-atlas`, also the owner's approval of each skill
candidate's outcome and of the workflow contract (question 13, F122), the
owner's review of the map manifest as a curriculum artifact (F125), the
owner's review of the preview before the rollout and the final visual
acceptance (decision 36, F126, F127), the owner's decision on the
interactive pendulum (question 14, F128), the owner's naming of an
explanation for a Manim pilot (question 15), and the owner's decision
after the skill pilots (F129); since `risk-proportionate-workflow`, also
the owner's approval of the diff of F130 and of F131 before their merges,
the owner's actions of mechanism A (the second identity, the ruleset,
`CODEOWNERS`, the test pull request; ADR 020 decision 3), the owner's
authorization of every lowered risk level and approval of every Level 3
change as a GitHub review by that identity, the owner's decisions at the
re-assessment points (42 lessons measured, 44 decided, or a complete run
on `main` above 45 minutes), and the owner's decision after a
`process-miss` in an escalation-trigger category; since
`site-navigation-and-atlas`, also the owner's approval of the atlas
illustrations and the hero image (F133, F134), the owner's rendered pass
on the new atlas and Home as the preview gate of F127, the owner's
decision on where the interactive pendulum belongs, if anywhere (question
14, F128), and the owner's decision on a contribution form without a
GitHub account (question 16); since `textbook-layer`, also the owner's
approval of the two pilot introductions as the standard the batches
follow (F156), the owner's confirmation on each batch's Issue that each
of its sequences is content-stable before its introduction is written
(F159, F161 to F163), and the owner's approval of the hero on the
rendered Home, last (F158), together with the owner's supply of the four
masters before F158 starts and any change of the hero set at that time.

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
