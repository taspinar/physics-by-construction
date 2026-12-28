# Planning Approval

Status: Approved
Approved at: 2026-12-12T17:44:53Z
Planning branch: planning/current-state-and-history
Change request: docs/changes/current-state-and-history.md
Final review: round 4, PASS WITH MINOR FINDINGS, by claude (opus)
Planning fingerprint: 9c53ac8238aae213bd50e485c57f95774298f094

Recorded by `scripts/finish-planning.sh`. The approval covers these planning
documents. A change to the description, the requirements, a change request, or the
roadmap makes it stale; the architecture and the ADRs may be updated by features
(`./scripts/finish-planning.sh --check`):

- `docs/PROJECT_DESCRIPTION.md`
- `docs/changes`
- `docs/PROJECT_REQUIREMENTS.md`
- `docs/architecture.md`
- `docs/roadmap.md`
- `docs/decisions`

## Updates by merged work

These commits changed the architecture or the ADRs between approvals, each
under its own review. This approval covers the documents including them.

- 09a1050 F28 — Lesson format 2, the reference register, and the M1 pilot (Issue #52; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #52)
- 89647be F50 — Experimental dataset registry and feasibility gate (Issue #51; review: round 1, PASS WITH MINOR FINDINGS, by codex (gpt-6-luna); triage published on #51)
- 192ab2b F25 — Homepage narrative: Construct, Investigate, Verify (Issue #56; review: round 1, PASS, by codex (gpt-6-luna))
- 575441f F26 — Generated prerequisite graph (Issue #53; review: round 1, PASS WITH MINOR FINDINGS, by codex (gpt-6-luna); triage published on #53)
- 9dda90c F41 — Self-hosted search (Issue #55; review: round 1, PASS, by codex (gpt-6-luna))
- 51f4af7 F42 — Before you begin, and the glossary (Issue #58; review: round 1, PASS, by codex (gpt-6-luna))
- 49b227b F46 — Scientific code verification and debugging (Issue #62; review: round 3 (changes since round 2 only), PASS, by codex (gpt-6-luna); triage published on #62)
- 7ec0cd0 Leave code and printed output out of the search index
- e357f11 Measure the page payload reliably and raise its limit to 3 MB
- 7c97567 F13 — Self-check quizzes and browser-local progress (Issue #89; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #89)
- bcca871 F18 — Multi-agent scientific review (Issue #88; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #88)
- 704b905 F14 — Adaptive recommendations (Issue #94; review: round 1, PASS, by codex (gpt-6-luna))
- c8b7cbc F21 — Interactive Lean exercises (Issue #90; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #90)
- b0eb183 Raise the budget of the search index to 1 MB
- 3e41817 F51 — Experimental methods and visualization foundations (Issue #102; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #102)
- 787f1ad F51 follow-up — the dataset check of a figure cannot be bypassed (Issue #115; review: round 3 (changes since round 2 only), PASS, by codex (gpt-6-luna); triage published on #115)
- add23db F19 — Scientific evidence map (Issue #111; review: round 3 (changes since round 2 only), PASS, by codex (gpt-6-luna); triage published on #111)
- 2be53d4 Record the raised limit in the test and the architecture
- 48e95dc F43 — Science-first visualization components (Issue #121; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #121)
- 893320f F20 — Autonomous experimental design (Issue #128; review: round 1, PASS, by codex (gpt-6-luna))
- 42397f5 Run verification in parallel CI jobs behind one required check (F58, step 3) (Issue #130; review: round 4 (changes since round 3 only), PASS, by codex (gpt-6-astra); triage published on #130)
- d77d976 Record the measured run times of the parallel jobs (F58, step 4) (Issue #130)
- 8968711 Make the timeout and the measured state consistent across the records
- 7ae72f2 F62 — Eight courses and the reference curriculum (Issue #148; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #148)
- fd47641 F63 — Verified lesson previews (Issue #153; review: round 2 (changes since round 1 only), PASS, by codex (gpt-6-luna); triage published on #153)
- d9a2d9f CI workflow with a verified base artifact, and documentation (F61, steps 7 and 8 of 9, partial) (Issue #147; review: no independent review (low risk: partial delivery, steps 7 and 8 of 9, approved by the owner on 2026-10-14; independent review round 1 found only M1 (AC1, AC2, AC9 need the measurements of step 9) and M2 (AC4 and AC8 need the merged workflow and live evidence), both open by design, and no finding on the workflow itself; the complete feature gets the full independent review at the end))
- abef2a3 F70 — Thermodynamics and statistical physics: random walks, kinetic theory, entropy (T1, T2, T3) (Issue #169; review: round 5, PASS, by codex (gpt-6-luna); triage published on #169)
- 3121b52 F68 — Advanced mechanics: chaos, Lagrangian and Hamiltonian mechanics, resonance (M9 to M12) (Issue #168; review: round 6, PASS, by codex (gpt-6-luna); triage published on #168)
- 3743037 F64 — Learning Path redesign: course-first, compact, accessible (partial: criteria 6 and 8 are manual verifications) (Issue #167; review: no independent review (low risk: partial delivery of F64 (variant B of the owner, 2026-10-14): an independent review was run and its only open findings M1 (criterion 6, screen reader pass) and M2 (criterion 8, visual review) are the manual verifications the owner decided to keep open; M3 (what the reader builds) was fixed; the Issue stays open until both verifications are recorded on it))
- 18b5ecd Record the owner's decisions of 2026-10-15: interim full-run gate of 60 minutes, and ADR 017 decisions 7 and 8
- 2e0e24d Accept ADR 014 decisions 1 to 10; keep decision 11 paused and unaccepted
- 6825641 F119 — Remove redundant verification and blanket local build obligations (partial: the post-merge measurements of criteria 3, 5 and 6 follow the merge) (Issue #185; review: no independent review (low risk: partial delivery of F119, approved by the owner on 2026-10-16; an independent review ran in two rounds: round 1 found M4 (targeted reuse against the current base), fixed and covered by tests; round 2 has only the post-merge measurements and the live one-lesson finish and review evidence (criteria 3, 5 and 6) open, which need the merged workflow and a new base; the full ./scripts/verify.sh passed on this content; the measurements are made after the merge together with criterion 1 of F61 and recorded in docs/release-readiness.md))
- 1d4bf17 F117 - Run this experiment: an experiment entry point per lesson, learner instructions without a website build (partial: criteria 7 and 8 follow the merge) (Issue #202; review: no independent review (low risk: the only open major is process evidence for criteria 7 and 8 that can only exist after the pull request and the merge; two complete reviews were done and every real finding was resolved (owner's explicit word, 2026-10-17)))
- a660d90 F66 - Law discovery lessons: black-box force laws (D1, D2, D3), built to the F117 experiment contract (Issue #189; review: no independent review (low risk: the only major of review round 1 was the F117 experiment contract, which is now merged and applied; round 2 on the complete content had no findings; round 1 can no longer be triaged because it is stale (owner's explicit word, 2026-10-17)))
- a0c284f F122 - Governed visual agent skills: the audited, pinned skills (frontend-design vendored, impeccable as a project-owned SKILL.md over unmodified references, diagram-design as a thin adapter), the PBC Scientific Visualization skill, the skills-config check and the workflow contract (partial: criterion 7, the owner's approval of the contract and the diff, follows) (Issue #215; review: no independent review (low risk: the only open major finding is the owner's own pending approval of the contract and the diff (criterion 7); two review rounds were done and every other finding was resolved (owner's explicit word, 2026-10-18)))
- 1e86974 F61 M2: the lesson digest follows every real dependency (paths exported by pbc modules outside data/), and an exported constant it cannot resolve makes the lesson count as depending on everything (Issue #212; review: round 2, PASS, by codex (gpt-6-luna); triage published on #212)
- 6010f02 F120 - The staged evidence for incremental main: identical inputs give different numerical results on GitHub runners (two byte classes), the chain-provenance prototype, and the owner's decision to amend ADR 017 without accepting it (partial: the final acceptance is parked) (Issue #196; review: no independent review (low risk: review round 5: criterion 7 is the owner's final acceptance decision, pending by design, and the recorded runner facts are not validated by a prototype that nothing calls, which is recorded as a known limitation; five review rounds were done and every other finding resolved (owner's explicit word, 2026-10-19)))
- e1900cd Search index: one budget of 3.5 MB for the planned curriculum (derived from the measured size per lesson and the measured query times, with checkpoints at 60 and 90 lessons), and the Learning path page is no longer indexed (Issue #223; review: round 1, PASS, by codex (gpt-6-luna))
- 9b43ac2 F61 M1: a difference in any non-HTML file of the site record selects every page for the per-page checks (and no lesson for execution), with a dated amendment note in ADR 014 decision 3 (Issue #213; review: round 2, PASS, by codex (gpt-6-luna); triage published on #213)
- a17763f F67: three symbolic-regression lessons (agents-llm 08 to 10): symbolic regression, discovering differential equations, and equations from noisy trajectories, with their experiments and tests (Issue #190; review: round 2, PASS, by codex (gpt-6-luna); triage published on #190)
- 3e21eb3 Record the owner's capacity decision: the interim full-run capacity from 45 to 64 lessons, with the build timeout at 60 minutes and the re-measurement points (#258) (Issue #253; review: round 4, PASS, by codex (gpt-6-luna); triage published on #253)
- a2ebc9a Payload budget of the learning path page with its previews: from 3 MB to 4 MB (the owner's decision of 2026-10-23) (#265) (review: round 2, CHANGES REQUIRED with one major (the path page on its own still has the generic 3 MB limit, which it meets at about 1.9 MB; the 4 MB the owner decided is for the page with its previews), by codex. The review is not a PASS. Committed by hand with the owner's explicit exception (Issue #264) because finish-feature.sh refuses a latest review with a major finding.)
- f86cd65 Capacity decision: the interim full-run capacity from 64 to 110 lessons, with the build timeout at 90 minutes (the owner's decision of 2026-10-24) (#281)
- e084498 F82 - Discovering conservation laws and invariants (#300)
- 3e23775 Payload budget of the learning path page with its previews: temporarily from 4 MB to 4.5 MB (#323) (Issue #318)
- 1b9ae76 Learning path page: lighter previews, and the budget back to 4 MB (#330)
- 8428563 F137 - The capstone evidence contract and the final-evaluation pilot on one existing task (#366) (Issue #359; review: round 4, PASS, by claude (opus); triage published on #359)
- 0b345d9 Capacity: raise the timeout of the build job from 90 to 120 minutes (#386) (Issue #373; review: round 4, PASS, by claude (opus); triage published on #373)
- 255bb0e F138 - The instrument contract and the simulator vertical slice of the Autonomous Physics Lab (#387)
- db9ef96 Lesson time budgets as one rule: a warning from 30 s, a limit of 60 s, one exception (#383) (#398)
- 6ab0550 Process document: one current-state text for the verification, risk and review rules (#404, part of #396) (#413)
- 73c89b7 ADR 007 addendum: Apache-2.0 and CC BY-SA as equivalent permission, and the readers for MAT, XLSX, FITS and CIF (#417) (#427)
- d64bc1d Protected list and verification architecture: architecture.md at Level 2 by path, the prompts other than reviewer.md sensitive, F113 deferred (#412, points 1, 3 and 5 of #396) (#432)
- 76d9675 F157: the learning journey as one source for the Course Atlas and About (#436) (#445)
- 1a170aa Gates, PR 1 of 3 (D12): administrative findings stop costing review rounds; review and verification evidence stay blocking (#468)
- f8acb8e F158: Home orients a first-time visitor with one of four Part A hero images and the first step (#466)
- ad7f658 Gates PR 2 of 3 (D10, D11): a removed or changed scientific claim is a detected escalation trigger; a unit test pins execute freeze and cache (#464) (#474)
- 769a2bb Gates PR 3 of 3: the triage and check scripts, store.py and lean.py are protected, verify.conf is read by the builtin rule, and the paths a check rests on are sensitive; the lists and the tests agree (#465) (#476)
- ff9c3c3 Home: copy and structure (#481) (#484)
- d1be840 Home: the hero as one large fluid-dynamics illustration (#482) (#485)
- 3b6b5ab Course Atlas: inline expanding courses, simpler introduction, lesson rows and progress (#483) (#486)
- b2e5079 Home: the hero is the double-pendulum illustration, wider, with the left side faded into the page (#487) (#490)
- d1ac6a8 Planning teaching-by-construction: name the skills README as the README of .agents/skills/, so the structural checks pass without the skills (CI on 5d35ecf, test_skills_boundary)
- 6e784eb F174: the compact lesson header and the reproduction disclosure (#518) (#521)
- 9012619 F172: figure status, credits and portable provenance, the pilot on AST8, MAT6 and the RLC lab (#524) (#526)
- a53018c F175: code presentation, exact selections, the generated signature, the Source link, and annotated highlighting (#529) (#530)
- b361d89 Compact code display: one-line function header, a short label for a generated header, no Selected-lines paragraph, (...) for omitted lines, and a Full function on GitHub link (#536) (#541) (Issue #536; review: round 1, PASS, by codex (gpt-6-luna))
- 0cdde75 Figure status and credit rollout: every dataset figure declares its provenance, status and credit off the chart area, the subtle branding, and the declared checks (#531) (#540) (Issue #531; review: round 1, PASS, by codex (gpt-6-luna))
- Note: docs/PROJECT_REQUIREMENTS.md:2577: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Questions 10 and 23 are
- Note: docs/PROJECT_REQUIREMENTS.md:2621: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Not approved by the
- Note: docs/PROJECT_REQUIREMENTS.md:2630: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Answered with question
- Note: docs/PROJECT_REQUIREMENTS.md:2643: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Still open after the
- Note: docs/PROJECT_REQUIREMENTS.md:2660: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked: the interactive
- Note: docs/PROJECT_REQUIREMENTS.md:2687: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Decided on the desk
- Note: docs/PROJECT_REQUIREMENTS.md:2694: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* A maximum of EUR 1,000.
- Note: docs/PROJECT_REQUIREMENTS.md:2733: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The `build` timeout is
- Note: docs/PROJECT_REQUIREMENTS.md:2750: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked: #385 and F179
- Note: docs/roadmap.md:31: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Every statement in this roadmap that bounds the lesson count, a full run, or the `build` timeout at 110 lessons, or measures a full run against a projection to 110 lessons, is superseded history wherever it stands, with or without a note beside it: the limit is 127 lessons, the complete planned curriculum, with the one `build` job's timeout at 150 minutes (requirements question 23, Issue #543; `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes"). Same-machine lesson shards (F113) stay paused, a possible next step, and incremental `main` (ADR 017) is not approved. Those statements stay as the record of their day: among them the ADR 014 bullet of "Architecture decisions of this change cycle", the bound of #278, the criteria of F61 and F113, the capacity gate of Phase 9, the option "Keep the cap at 110", and the outcomes of wave C0 and of the Capacity row.
- Note: docs/roadmap.md:201: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The timeout at 110
- Note: docs/roadmap.md:897: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound of #278 (the `build` job at 90 minutes for up to 110 lessons) is history: the limit is 127 lessons with the `build` timeout at 150 minutes (requirements question 23, Issue #543).
- Note: docs/roadmap.md:987: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The row of F113
- Note: docs/roadmap.md:1062: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound of the
- Note: docs/roadmap.md:1070: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Since then questions 17 and 18 are decided on #508 on 2026-11-13: the Analog Discovery 3 Pro Bundle, at most EUR 1,000; F140's physical pilot starts when the owner confirms that the device is available.
- Note: docs/roadmap.md:1221: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* The Issue's wait is over for the decision:
- Note: docs/roadmap.md:1311: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Superseded
- Note: docs/roadmap.md:1326: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Questions 17 and 18
- Note: docs/roadmap.md:1337: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 14: F128 is
- Note: docs/roadmap.md:1343: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 23: a higher
- Note: docs/roadmap.md:1366: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* What question 23 means
- Note: docs/roadmap.md:1373: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Question 24: #385 and F179
- Note: docs/roadmap.md:1695: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* F128 (question 14) and F179
- Note: docs/roadmap.md:4945: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* A possible next step
- Note: docs/roadmap.md:5136: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The projections to 110 lessons and the four shards at 110 in this block are the design of their day: the full run now fits the one `build` job's timeout of 150 minutes up to 127 lessons (requirements question 23, Issue #543), and F113 stays paused, a possible next step. If it resumes, its plan projects to 127 lessons against the timeout of that day.
- Note: docs/roadmap.md:7691: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Not approved
- Note: docs/roadmap.md:8808: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked (requirements
- Note: docs/roadmap.md:10082: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Those decisions are taken:
- Note: docs/roadmap.md:10097: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The bound is 127 lessons
- Note: docs/roadmap.md:10156: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* That decision is taken:
- Note: docs/roadmap.md:10454: *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Questions 17 and 18 are
- Note: docs/roadmap.md:12865: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked (requirements
- Note: docs/roadmap.md:13409: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The outcome of wave C0 above, "a full run that fits the timeout at 110 lessons (open: F113 paused, ADR 017 proposed, the interim gate under question 10)", is superseded history: the full run fits the one `build` job's timeout of 150 minutes up to 127 lessons, the complete planned curriculum (requirements question 23, Issue #543). F113 stays paused, a possible next step, and ADR 017 is not approved; the waves' order is unchanged.
- Note: docs/roadmap.md:13512: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The capacity gate of these
- Note: docs/roadmap.md:13548: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Questions 23 and 24 are
- 4ae82a3 F171 follow-up: the credit line of a measured figure wraps within the figure width (#557)
- 973c687 F141: Path 1 foundations, SA1 the experiment specification and SA2 building and verifying scientific simulation tools (#564)
- f28e09d F150: Path 3, AE4 independent scoring and sealed evaluation, AE5 robustness and statistical uncertainty, AE6 failure analysis and reviewer evaluation (#577)
- 8f378ac F146: Path 2, unknown systems and competing models, system identification, noise and identifiability (MD1, MD2, MD3, MD5) (#573)
- b812666 F142: Path 1, SA3 connecting simulators and instruments, SA4 measurement quality and multimodal observations (#572)
- d424a41 F144: Path 1, SA7 counterexamples and physical constraints, SA8 traceable explanations and experiment reports (#576)
- d5ee9ec F147: Path 2, MD4 state selection, MD6 hidden variables and failures of known laws, MD8 active experimental design, MD9 generalisation across systems (#583)
- 4322d58 F143: Path 1, SA5 a bounded experiment agent, SA6 adaptive and resumable measurement campaigns (#582)
- 011522a F153: Path 4, RR4 reproducible and resumable research pipelines, RR5 multi-agent investigation and scientific review (#588)
- fa7be81 F152: Path 4, RR1 generating and selecting research ideas, RR2 from a question to a research plan, RR3 literature, novelty, and evidence maps (#587)
- 6c6d528 Follow-up bundle: the review follow-ups of F141, F142, F143, F150, F152 and F153 (#600)
- dcc9b5f F154: Path 4, RR6 discrepancies, ablations, and follow-up experiments, RR7 independently checkable reports and research memory (#599)
- 84d1477 F140: the physical pilot with the Analog Discovery 3: live adapter, current envelope, watchdog, dataset ad3-rlc-pilot, and a go (#607)
- b3bf1d7 F22: agent-assisted theorem proving (lean/06, A proof an agent proposed) (#612)
- 62ca436 Follow-up bundle 2: RR6 specification identity (#606), live-export replay processing (#608), starter pin, docstring units parser (#611)
- 802c4a9 F145 part 1: the Autonomous Physics Lab product (three protocols, campaigns, square wave in the instrument contract) (#616)
- f6859ae F155 part 1: the Research Workspace and the COBE-FIRAS reproduction track (#621)
- 0e293d6 F155 part 3: the capstone page RR8 and the learner material of the Scientific Research Workspace (#640)
- ebd6ee0 F148 part 1: the System Discovery Lab on the simulator, with the registered results as computed (#645)
- 30b79fa Issue 662: ADR 022 decision 8 admits a second location for the registered results of a follow-up, with the committed-artifact check, its tests, and the documents (one total of 8 MiB over all products and locations; no results file added) (#665)
- c9298d2 Issue 667, part 1: the Scientific Agent Testbench product (Level 3) (#670)
- a86c585 Issue 642, part 2: the recorded data sets and the transfer scenario of the Discovery Lab (F148), their registered results, and the ADR 022 amendment (Level 3) (#683)
- 2028d7e Issue 676, D1: the descriptive module map docs/modules/, its generator and checks, and the addendum to ADR 020 decision 1 (Level 3) (#685)
- 8bd6dcb Issue 695 (early draft): the time limit of CI job code from 45 to 60 minutes (Level 3) (#696)
- 3d95963 Issue 667, part 2: the live evaluation, the capstone page AE7 of the Scientific Agent Testbench (F151), the learner documents, and the starter with a pending pin (Level 3) (#688)
- Note: docs/roadmap.md:11959: *Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* F163's remaining
- Note: docs/roadmap.md:13223: *Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* The lesson

## Review rounds

- Round 1: PASS WITH MINOR FINDINGS, 3 finding(s), by claude (opus)
- Round 2: PASS WITH MINOR FINDINGS, 3 finding(s), by claude (opus)
- Round 3: PASS WITH MINOR FINDINGS, 2 finding(s), by claude (opus)
- Round 4: PASS WITH MINOR FINDINGS, 2 finding(s), by claude (opus)

## Escalations confirmed as resolved

- Round 1: S2 Requirements "Rules in force" cites ADR 017 decision 7 for the pull-request selection rule
- Round 2: S2 Approved requirements: the "Rules in force" list still cites ADR 017 decision 7 for the pull-request selection rule (escalated in round 1, still unresolved)

## Notes of owner decisions

Added in this cycle; each records a decision the owner had already taken, with
the URL of the comment, and changes no requirement.

- docs/roadmap.md:749: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* A possible next step
- docs/roadmap.md:940: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The projections to 110 lessons and the four shards at 110 in this block are the design of their day: the full run now fits the one `build` job's timeout of 150 minutes up to 127 lessons (requirements question 23, Issue #543), and F113 stays paused, a possible next step. If it resumes, its plan projects to 127 lessons against the timeout of that day.
- docs/roadmap.md:946: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Not approved
- docs/roadmap.md:1069: *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked (requirements

## Suggestions for the next cycle

Suggestions of the final review round; they needed no revision round.

- S1 Approved requirements: the "Rules in force" list still cites ADR 017 decision 7 for the pull-request selection rule (escalated in rounds 1 and 2, still open). The owner corrects the citation to "decision 30, ADR 014" in this cycle or carries it to the next cycle. The planning documents are not blocked.
- S2 Accepted ADRs, and one kept roadmap note, still point to roadmap sections that this cycle moved to docs/roadmap-history/. Leave the ADRs unchanged in this cycle, as P7 requires. Name this class in the D3a/D3b follow-up (roadmap item 5, or the owner's action list in "Open decisions of the owner"), so the references get a dated note or addendum when the history folders are protected.

## Findings that were not adopted

- Round 1, DEFER: S1 [suggestion] Architecture still treats F129 as an active pilot after its retirement by decision 45 (c). Valid. The architecture still refers to F129 as a pilot in the coverage rows (line 2857 and the 'Teaching by construction' row), in the atelier heading (line 1058), and in the asset-class and display-form text, but the roadmap and the decision 38 note record F129 as retired. P6 does not allow these edits in this cycle. The cleanup belongs to the D3a reduction of the architecture (#676). Because MIN1 is adopted, the D3a follow-up list in the roadmap will name the F129 references too, so they are not lost.
- Round 1, ESCALATE: S2 [suggestion] Requirements "Rules in force" cites ADR 017 decision 7 for the pull-request selection rule. The finding is right. A pull request choosing what to verify by content digest (what it changes and what depends on it) is ADR 014 decisions 1 to 4 (and 10). ADR 017 decision 7 covers the agent's local targeted run and the verification tiers. But the pointer sits in the "Rules in force" list of docs/PROJECT_REQUIREMENTS.md, and the planner may not change the approved requirements except to add notes of owner decisions. Correcting the citation (decision 30 and ADR 014, keeping ADR 017 decision 7 only for the tiers bullet) needs the owner to edit the requirements text in this change cycle.
- Round 2, ESCALATE: S2 [suggestion] Approved requirements: the "Rules in force" list still cites ADR 017 decision 7 for the pull-request selection rule (escalated in round 1, still unresolved). Fixing the citation means editing a line of docs/PROJECT_REQUIREMENTS.md (the Capacity bullet in "Rules in force"). The planning reviser may not change the requirements. It may only add notes of owner decisions, and no owner decision exists to cite here, because this is a wrong citation, not a stale requirement. Like S2 in round 1, this stays with the owner: they can correct the citation to decision 30 and ADR 014 (decisions 1 to 4 and 10) in this cycle, or carry it to the next cycle. The planning documents (architecture, ADRs) already cite ADR 014 for selection by content digest, so the planning work is not blocked.

## Amendments after the approval

The review rounds above cover the planning as it was first approved. Each
amendment below changed only the architecture or the ADRs, or added dated
notes of decisions the owner had already taken.

- 2026-12-25T02:12:57Z: before the amendment below, merged work had updated the architecture or the ADRs since the approval, each change under its own review:
  - cf5343fb Issue 676, D3a: budgets and timeouts in one place, products.md split into its current state and a frozen history, the architecture's verification sections cut to their invariants, and the Level 1-2 corrections of the docs audit (#731) (Issue #676; review: round 3, PASS, by codex (gpt-6-luna); triage published on #676)
  - adc900d6 F127 follow-up: the mobile presentation of lessons and introductions (version 1.0) (#777) (Issue #720; review: round 9, PASS, by codex (gpt-6-astra); triage published on #720)
  - 721c16d0 Documentation D3b: the protected documents show the current state (#676, #721) (#780)
  - 6ee80d26 F160 deferred rows, batch C0: number formats, data figures on a phone, figure conventions (#783) (#788)
- 2026-12-25T02:12:57Z, feature/786-one-skip-link-folded-outcomes: Decision 44: the learning outcomes in the header may be closed at every width, and the architecture describes that form (owner, 2026-12-25, Issue 786; the owner confirmed the note and the two architecture passages by phone in the session, and Claude entered the answer on the owner's instruction) (changed: docs/PROJECT_REQUIREMENTS.md, docs/architecture.md). Approved by the project owner with `finish-planning.sh --amend`, without an independent planning review.
  - Note: docs/PROJECT_REQUIREMENTS.md:2611: *Note of the owner's decision of 2026-12-25 (https://github.com/taspinar/physics-by-construction/issues/786#issuecomment-8051012810).* The key
- 2026-12-28T04:25:39Z: before the amendment below, merged work had updated the architecture or the ADRs since the approval, each change under its own review:
  - 246ce35d A figure status 'computed' for results computed from records (#802) (#803)
  - 3bde806f The scripts say that only the owner initiates and authorises a merge (#779) (#810)
- 2026-12-28T04:25:39Z, feature/151-curriculum-completion-audit: The 90 minutes of the CI job code (#806), the DOI policy (#816), and the state of F112 (#151) (changed: docs/PROJECT_REQUIREMENTS.md, docs/architecture.md, docs/decisions/012-parallel-verification-jobs-behind-one-required-check.md, docs/roadmap.md). Approved by the project owner with `finish-planning.sh --amend`, without an independent planning review.
  - Note: docs/PROJECT_REQUIREMENTS.md:54: *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  - Note: docs/PROJECT_REQUIREMENTS.md:1190: *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  - Note: docs/PROJECT_REQUIREMENTS.md:1608: *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  - Note: docs/PROJECT_REQUIREMENTS.md:2869: *Note of the owner's decision of 2026-12-28 (https://github.com/taspinar/physics-by-construction/issues/816#issuecomment-8123720849).*
  - Note: docs/roadmap.md:46: *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  - Note: docs/roadmap.md:108: *Note of the owner's decision of 2026-12-27 (https://github.com/taspinar/physics-by-construction/issues/151#issuecomment-8102173686).*
