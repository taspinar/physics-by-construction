# Project map

What each part of the repository is for. The product is described in
`docs/architecture.md`; the development workflow that connects the scripts is
in `docs/workflow.md`.

## Product

| Path | Purpose |
|---|---|
| `site/` | The website source, a Quarto project. `_quarto.yml` configures it, including the public address in `website.site-url`; `_filters/` holds its Pandoc Lua filters; `assets/` its stylesheet, self-hosted font, and Lean syntax definition; `learner/` the script that keeps progress in the browser; `lesson-previews.py` writes the preview of every lesson and `learning-path-export.py` writes `path.json`, which names them, after the render |
| `site/lessons/<strand>/<nn>-<slug>/index.qmd` | One lesson per directory, in the format of `docs/authoring.md`. An agent lesson may also hold its replay fixtures `replay.json` or `replay-<name>.json`; nothing else is committed there |
| `site/references.yaml` | The reference register: the selection evidence of every curated external link a lesson renders (ADR 009); lessons name its keys in "Go deeper" blocks |
| `site/path/index.qmd` | The learning path page, generated from the lesson front matter when the site is built |
| `site/_site/` | The built site. Written by `scripts/build-site.sh`, ignored by Git |
| `src/pbc/` | The Python package with the reusable lesson code: `mechanics/` for the mechanics course (`chirp.py` holds the Newtonian-order chirp of two bodies that spiral together, for the gravitational-wave lab, F60), `verification/` for the checks of the scientific validation contract (`docs/validation-contract.md`) and the gallery of faulty steppers the verification lesson catches, with the contract's checks on a model, the damped driven oscillator (`driven.py`, the tests a coding agent's result must pass under `docs/coding-agent-workflow.md`), and its faulty simulations (`faulty_driven.py`, F141), and the physical-constraint checks of a closed form of the oscillator's motion (`constraints.py`) with deliberately wrong closed forms (`faulty_motion.py`, F144), `authoring/` for the helpers pages use to show Python and Lean code by reference, to show numeric results as tables, to write the last section (the experiment commands), and to generate the learning path page and lesson headers; `authoring/path.py` defines the strands and the difficulty scale; `authoring/graph.py` lays out the prerequisite graph of the path page as inline SVG; `authoring/route.py` draws the route of a change on "How we verify the science" as inline SVG and reads the counts it states (the checks, the CI jobs, the workflow self-tests, the dataset cards, the review rounds), the roles, and whether the owner's reviewing identity is set up from their files (Issue #469); `authoring/provenance.py` specifies and prototypes the chain's provenance of ADR 017 (F120), and nothing calls it |
| `src/pbc/experiment.py`, `src/pbc/<course>/experiments/` | The experiment of each lesson (ADR 016 decision 2): `experiment.py` is the contract, the one encoder of a figure file and the record of the numbers and tables as the page shows them; `<course>/experiments/<name>.py` is one lesson's experiment, which its page's cells call and a learner runs with `uv run --locked --no-dev python -m pbc.<course>.experiments.<name> <directory>` |
| `src/pbc/agents/` | The agent harness of ADR 004: the loop, the allowlist, the replay, and the provider clients (`clients/`: OpenAI, Claude, and a local model behind an OpenAI-compatible server, #615); the experiment specification in seven parts, its check against a laboratory, and the scripted route that executes it without a model (`specification.py`, SA1, F141); a still picture given with the task (`Picture`, F96); the experiment modules of the agent lessons; questions about pictures, the answer tool, and scoring from the transcript (`vision.py`), the lesson AI6 split into the part that reads no data (`multimodal_questions.py`) and the measured picture with the live run (`multimodal_lab.py`), and the prediction and explanation tests of AI7 (`explanation_lab.py`, F96); four strategies of design (scripted, classical adaptive, a language model, a hybrid) under one budget, scored by the evaluator of the evidence contract over seeds (`strategy_lab.py`, lesson MD8, F147); the bounded run of SA5: a written protocol, a budget of runs, an injected tool failure, the protocol check from the runs, and the scripted route through the same allowlist (`bounded_lab.py`, F143); the roles of an investigation with bounded interfaces, the human step, and the vote of the recorded panel against the recomputed checks (`investigation.py`, lesson RR5, F153); the counterexample search before a Lean proof, two claims about the energy of a collision judged by the hunter (`proof_lab.py`, lesson `lean/06`, F22) |
| `src/pbc/discovery/` | Physics environments for law discovery with the hidden truth kept apart from the agent (`environment.py`), the two tools over an environment (`tools.py`), baselines without an agent (`baselines.py`), and the evaluation protocol with its scoring and frozen traces (`protocol.py`), written in `docs/discovery-protocol.md` (F65); the protocols, run records, and familiar-law baseline of the lessons D1 to D3 (`force_lab.py`, F66); symbolic regression over power laws (`symbolic.py`) and equations of motion from trajectories (`equations.py`), the baselines of the lessons D7 and D8 (F67); the benchmark grid of the lessons EV2 and EV3, its runs, the plain model without a `measure` tool, and the comparability check (`benchmark.py`, F81); conserved quantities from trajectories, the boxes, tools, and verdicts of the lesson D13 (`invariants.py`) and its protocol, run record, and score (`invariant_lab.py`, F82); the gravity laboratory scored on orbits (`gravity.py`) and its protocol and run record (`gravity_lab.py`), lesson D4, and the three-body world with hidden pair forces, its tools, predictive test, and baselines (`worlds.py`) and its protocol and run record (`world_lab.py`), lesson D5 (F99); the faulty gauge, the calibrated robust fit, the failure analysis, and the degradation under noise (`noise_lab.py`, lesson D10), the fall with latent effects, its hypotheses, rivals, and disambiguating experiment (`latent_lab.py`, lesson D11), and the force with a short-range term, its suite of held-out worlds, and the reach of a trace (`generalisation_lab.py`, lesson D12), each with its protocol and run record (F98); the towing tank with a hidden drag law, its designs, and the knowledge-informed and restricted-prior searches, without a model (`towing_tank.py`, lesson MD1, F146); the search on a named state and the state test (`state_selection.py`, lesson MD4, F147); a cooling box, its scripted discoverer, and held-out worlds of five levels of transfer (`thermal_transfer.py`, lesson MD9, F147) |
| `src/pbc/evidence/` | The minimal capstone evidence contract of ADR 022 decision 6, written in `docs/discovery-protocol.md`, "The evidence contract" (F137): the records, the evaluator's ledger with its refusals, the check that a changed artifact invalidates what depended on it, the derived evidence status of a claim, and the summary (`records.py`); the pilot on the projectile task of EV3, which replays the committed fixtures and scores them with the existing judge (`pilot.py`); the final evaluation on a sealed split (`sealed.py`, AE4), the repeated trials under perturbations with exact intervals (`robustness.py`, AE5), and the evaluation of reviewers on controlled cases (`reviewers.py`, AE6), F150; the experiment report whose statements are observed, computed, or proposed, each traced to a claim of the ledger or marked proposed (`report.py`, F144); a pipeline whose stages record their states, resume only from a valid state, and branch with a recorded lineage (`resumable.py`, lesson RR4, F153) |
| `src/pbc/instruments/` | The instrument contract of the Part B products (ADR 022 decision 5, invariant I34; `docs/products.md`, F138): the guarded `Instrument` with its safety envelope (ranges with units, interlocks, timeout, stop), the `Driver` protocol, and the run record that names the execution mode (`contract.py`); the simulated bench over the series RLC circuit (`simulated.py`); the recorded adapter over a declared sample, never a new experiment (`recorded.py`); the contract tests every adapter passes, with a call log of what reached it (`conformance.py`, F142); an acquisition chain of gain, offset, rails, quantisation, and lost samples as an adapter over another (`channels.py`, F142); the live adapter of the Analog Discovery 3 over the vendor's SDK, with its watchdog (`analog_discovery.py`, F140). The adaptive and resumable measurement campaign of SA6 runs on the contract from `src/pbc/electromagnetism/campaign.py` (F143). F145 adds the square wave between 0 V and the amplitude, permitted only where an envelope names it, on every adapter and in the conformance suite, and the simulated LED-pair bench over `src/pbc/electromagnetism/led_pair.py`. F148 part 1 adds the simulated network bench `SimulatedNetworkBench` over the closed-form networks of `src/pbc/electromagnetism/networks.py` (sine and square wave, one probe node) |
| `src/pbc/research/` | Research with bounded assistance, path 4 of Part B (F152): candidate questions with their checks before any run, the declared selection rule that reads no self-rating, and the append-only idea archive chained by digest (`ideas.py`, RR1); the research plan in seven parts, refused without withheld tests or stopping conditions, frozen by its digest, and executed by the scripted route of `pbc.agents.specification` with a positive control, a grid baseline, and withheld tests (`plan.py`, RR2); the local corpus of passages quoted from the site's own lessons, each checked against its page by a test, with the annotator's readings and labels, one reading by the coding agent of F152 that no person or second annotator has checked (`corpus.py`), and the label rule, the TF-IDF retrieval baseline, the review log of proposed sources, and the statement of an empty search (`literature.py`, RR3); since F154, review findings with the kind of answer they ask for, declared tests refused unless their explanations predict different outcomes, the follow-up log chained by digest, and the status of a finding that only new evidence resolves (`followup.py`, RR6), the report check that resolves every number to a record field and every citation to a quoted passage in its role, the bundle of records computed again by digest (`report.py`), and the research memory that hands a result over only with its limitations and to a matching reuse (`memory.py`, RR7) |
| `src/pbc/products/` | The reference products of the Part B capstones: `physics_lab/`, the Autonomous Physics Lab slice of F138 (the frequency-response protocol, the scripted baseline, the bounded agent route with its replay, the run with its evidence ledger and export, the report and its figure, the loopback-only local interface, and the command line `python -m pbc.products.physics_lab`); `starters.py`, the starter checks of ADR 022 decision 5 (current tree and at the pin, the check `starters`). F145 part 1 grows `physics_lab/` into the product: three protocols with intervals (`resonance.py`, `transient.py` with `ringdown.py`, `nonlinear.py`), the quality gate (`quality.py`), estimates and the consistency check (`estimates.py`), campaigns with checkpoints and resume (`campaign.py`, `bench.py`), the agent's campaign tools with the spend count (`agent_campaign.py`), the run, export, and evaluator (`lab.py`), the report (`campaign_report.py`), and the campaign section of the interface (`campaign_interface.py`). F155 part 1 adds `research_workspace/`, the Scientific Research Workspace: the reproduction track of the COBE FIRAS spectrum fit (`firas.py`, `reproduction.py`), the project and its chains (`project.py`, `questions.py`, `registration.py`, `sources.py`, `graph.py`, `discrepancy.py`, `log.py`), the scripted and the agent reviewer (`review.py`, `agent.py`), the report and the static view (`report.py`, `view.py`), and the command line `python -m pbc.products.research_workspace`; the experiment of the Autonomous Physics Lab's capstone page is `src/pbc/electromagnetism/experiments/autonomous_physics_lab.py`, with the pilot's record shown by `src/pbc/electromagnetism/pilot_record.py` (F145 part 2); the experiment of the Scientific Research Workspace's capstone page RR8 is `src/pbc/electromagnetism/experiments/scientific_research_workspace.py`, which runs both tracks on their committed samples (F155 part 3); F148 part 1 adds `discovery_lab/`, the System Discovery Lab on the simulator: the registration as data and the one implementation of its rules (`registration.py`, `rule.py`), the family and the fits (`family.py`, `identify.py`), the split and the candidate's one tool (`space.py`), the strategies (`select.py`), the observables and predictions (`evaluate.py`), the session with its freeze and withheld evaluation (`session.py`), the registered calibration, controls, and comparison (`calibrate.py`, `controls.py`, `compare.py`), the scripted placeholder's replay (`agent.py`), the export and the static view (`report.py`, `view.py`), and the command line `python -m pbc.products.discovery_lab`; F151 part 1 adds `testbench/`, the Scientific Agent Testbench: the task set over existing families (`tasks.py`), the candidate's configuration, identity, and scripted placeholder (`candidate.py`), the evaluator and the export (`evaluate.py`), the lessons' earlier recorded runs read in place (`earlier.py`, with `digest-inputs.toml`), regression detection (`regression.py`), the report (`report.py`), the placeholders and the live recording (`record.py`), and the command line `python -m pbc.products.testbench` |
| `src/pbc/data/` | Real datasets as declared inputs (ADR 007): `card.py` is the card schema, `check.py` the dataset check, `gwosc.py`, `touchstone.py`, and `flume.py` the readers, `adapters.py` their results as `Series`, `status.py`, `series.py`, `uncertainty.py`, `calibration.py`, `fit.py`, and `plotting.py` the analysis and figure core of measured-data labs (F51), `pipeline.py` the sweep, the repeated-result estimate, and the report with its comparison against a committed expectation, `gwstrain.py` the processing of the gravitational-wave strain (noise spectrum, whitening, the delay between the detectors, the fit of the chirp, the best chirp at fixed masses) for the lab of F60, `comparison.py` the data of the waveform comparator of F43, `inverse.py` the recovery of known parameters, the profile of the chi-square, and the verdict on a fit (F23; a computing tool, not a reader), `gwinjection.py` the injection of a known chirp into off-source strain (F23), `flume_analysis.py` and `reports.py` the measured problem and the registry of the reports of the pipeline lesson (F47; the simulated problem is `mechanics/analysis.py`), `tracking.py` the location and linking of particles in video frames and their drift and mean squared displacement (the project's own tracking of the T8 dataset, F85), `reference/` the reference figure of each spiked dataset (`python -m pbc.data.reference`), `registry.py` the lists derived from the cards: the modules of the figures, the generated regions of `docs/datasets/README.md` and `tools/datasets/README.md`, and their check (`python -m pbc.data.registry readme`, Issue #456); `flume_stages.py` the flume analysis as the four stages of a resumable pipeline with the branches of lesson RR4 (F153); `publish.py` the packager of a measured dataset for its archive and the repository's part (`python -m pbc.data.publish`, F145 part 3; one export's file list and replaced fields by pattern, F155 part 2b) |
| `products/<product>/` | The learner material of a Part B product (ADR 022 decision 5): its brief, scientific acceptance criteria, run command, and limits (`README.md`), example inputs (`examples/`), the manual and the guided routes to a feature of the starter (`products/physics-lab/ROUTES.md`, F139), the product's one replay-fixture location (`fixtures/`, the traces of the product's and the starter's agent route and nothing else, ADR 022 decision 8), and the starter a learner copies (`starter/`, with its pin in its `pyproject.toml`). First: `products/physics-lab/` (F138); `products/research-workspace/` (F155 part 1: the README, the example inputs of the reproduction track, the placeholder fixture of the agent reviewer); F145 completes `products/physics-lab/` with the reference workflow (`products/physics-lab/WORKFLOW.md`) and the assessment rubric (`products/physics-lab/RUBRIC.md`), and its capstone page is `site/lessons/agents-llm/25-autonomous-physics-lab/index.qmd`; F155 part 2b adds the verdicts and the revised claim of the follow-up's session (`products/research-workspace/examples/coil-loss/followup-2026-11-28.toml`); F155 part 3 completes `products/research-workspace/` with the reference workflow (`products/research-workspace/WORKFLOW.md`), the assessment rubric (`products/research-workspace/RUBRIC.md`), the manual and the guided routes (`products/research-workspace/ROUTES.md`), the design of the optional materials track (`products/research-workspace/materials-track.md`), and the starter (`products/research-workspace/starter/`, its pin `pending` until part 4, which set it to 0e293d65f4d1399fd5f1977f992ac5c37103ade2), and its capstone page is `site/lessons/agents-llm/26-scientific-research-workspace/index.qmd`; `products/discovery-lab/` (F148 part 1: the README, the copy of the frozen registration `products/discovery-lab/registration.md`, one example input per registered scenario, the scripted placeholder's fixture, and the registered results of the calibration, the controls, and the comparison in `products/discovery-lab/results/registered/` with their manifest, the fourth category of committed files a build does not regenerate, ADR 022 decision 8 as amended on 2026-11-30); `products/testbench/` (F151 part 1: the README, the candidate's configuration, the sealed split, and the evaluation in `products/testbench/examples/`, and the scripted placeholder's traces in `products/testbench/fixtures/`) |
| `data/registry/<dataset>.yaml` | One card per surveyed dataset: source, rights, artifact types, schema, estimates, and the go, defer, reject, or survey-only decision; `data/publish/<dataset>.toml` the declaration of a measured dataset for the packager (F145 part 3; `ad3-rlc-coil-followup`, the coil-loss follow-up's session, F155 part 2b) |
| `reports/expected/` | The committed expectations of the reports that the pipeline lesson regenerates at build time (`python -m pbc.data.reports`, with `--update` to write them on purpose) |
| `data/samples/<dataset>/` | The committed samples of datasets with a go decision, under the caps of 2 MB per file, 8 MB per dataset, 32 MB in all; `data/downloads/` is the ignored target of `scripts/fetch-data.sh` |
| `docs/datasets/` | The feasibility dossier of each spiked dataset and `README.md` with the decision table and the recommendation for the first lab |
| `lean/` | The Lean project: `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` pin Lean and Mathlib; proofs live in `PhysicsByConstruction/`; exercise stubs with `sorry` live in `Exercises/`, outside the library (ADR 011); `AxiomAudit.lean` is the audit run by `scripts/check-lean.sh`; `PhysicsByConstruction/Mechanics/CollisionEnergy.lean` proves the kinetic energy of the collision rule, the theorem of lesson `lean/06`, whose coding agent ran on the author's machine (F22) |
| `pyproject.toml`, `uv.lock`, `.python-version` | The Python toolchain pins, including Quarto and the browser for the site checks |
| `LICENSE`, `LICENSE-CONTENT` | MIT for code, CC BY 4.0 for lesson text and figures |

## Verification

| Path | Purpose |
|---|---|
| `scripts/verify.sh` | Runs the checks in `scripts/verify.conf`, and the workflow self-tests when a workflow file changed or with `--all`; records a pass and skips a repeated run with `--reuse`; used by humans, agents, and CI. `--only <group>` runs the checks of named groups for a CI with parallel jobs; such a partial run records nothing |
| `scripts/verify.conf` | The required verification checks of the project |
| `scripts/verify-workflow.conf` | The self-tests of the workflow scripts and the workflow files they guard |
| `scripts/preflight.sh` | First check: reports every missing prerequisite of the one-time setup with a fix hint |
| `scripts/check-lean.sh` | Builds every Lean module against Mathlib from its build cache, fails on `sorry` and project axioms, pairs every exercise stub with its checked solution, and records what compiled the proofs for the pages that show them |
| `scripts/build-site.sh` | Builds the site with Quarto; fails on a failing cell or an equation that is not MathML |
| `scripts/check-determinism.sh` | Builds the site a second time and requires byte-identical output |
| `scripts/check-lesson-pages.sh` | Renders each lesson the targeted run selected alone, in a clone of the working tree with its own locked environment, with the Lean build in the clone for a lesson that displays Lean and the Lean build of the checkout for changed proofs, and runs the lesson's experiment in a learner environment of the clone and compares it with the rendered page; it never builds the site, and in a run that builds the site it has nothing to do (ADR 017 decision 7) |
| `scripts/ci-aggregate.sh` | Decides the required CI check `verify` from the results of the jobs: passes only when every expected job succeeded (ADR 012) |
| `scripts/fetch-built-site.sh` | Hands the site of the CI `build` job to the jobs that check it: records the checksum of every file, and in the other jobs unpacks the artifact and requires exactly those files (ADR 012) |
| `scripts/fetch-base.sh` | Retrieves the verified base of a pull request run from the artifacts of earlier runs, accepting it only by the record of the producing run (a successful `push` run on `main` whose `verify` succeeded), the digest of the download, and a safe, complete archive; otherwise no base (ADR 014) |
| `scripts/collect-base.sh` | Gathers what a full build left (digests, page checksums, executed results) and the full ref, commit and run of the collecting run (`provenance.json`) into the base that a run on `main` uploads (ADR 014) |
| `scripts/fetch-data.sh` | Learner-side download of a full dataset by its card's URLs and checksums; never run by verification, the build, or CI, and refuses to run when `CI` is set |
| `scripts/check-links.sh`, `scripts/lib/check_links.py` | On-demand check of the external links in the reference register; reports a dead link or a missing anchor. Not in `verify.conf`, no CI job (ADR 009) |
| `scripts/compare-lessons.sh` | Builds a base revision and the working tree and requires the built lesson pages to be identical apart from the footer and the embedded commit |
| `scripts/doctor.sh` | Read-only check of the local prerequisites, including those of the development workflow |
| `scripts/lib/prerequisites.sh`, `scripts/lib/check_browser.py` | The prerequisite checks shared by `preflight.sh` and `doctor.sh` |
| `tests/unit/` | pytest: behaviour of `src/pbc` |
| `tests/integration/` | pytest: every check fails on a violating input, among them the dataset check and `fetch-data.sh`; a lesson made from the template passes; boundaries of the CI workflow and the two scripts that hold its jobs together |
| `tests/lessons/` | pytest: the required checks on the lesson sources |
| `tests/e2e/` | pytest with a headless browser: the required checks on the built site and its lesson pages |
| `tests/support/` | Helpers of the tests: the lesson source checks, the runs of a lesson's experiment for its unit test (`experiments.py`), the built-site checks, the analysis of which cells are made from a dataset, the sub-path test server, the `verify.conf` reader, the division of the built-site checks over parts (`shards.py`, with `tests/e2e/shards.json`) |
| `tests/*.sh` | Shell tests of the workflow scripts, of `doctor.sh`, and of `preflight.sh` |
| `.github/workflows/ci.yml` | CI: parallel jobs that each run groups of checks with `./scripts/verify.sh --all --only`, the required check `verify` that passes only when all succeeded, and on `main` the deploy of the verified site |
| `.github/actions/prepare/` | The preparation of a CI runner, shared by the jobs: uv, elan, and on request the Lean packages and the browser. Runs no check |
| `.github/dependabot.yml` | Update proposals for Python packages and GitHub Actions |
| `.github/ISSUE_TEMPLATE/lesson-proposal.yml` | The Issue form for lesson proposals |

## Where each topic is described

One place is authoritative for each topic; the others summarize it and link
to it. When a script changes, change the authoritative place, and check the
summaries. The files in the repository describe the version a project has;
the website describes the current template.

| Topic | Authoritative | Summarized in |
|---|---|---|
| What the template is, in short | `README.md` | The introduction of the website |
| GitHub settings: rulesets, required checks, code owners, permissions | `docs/repository-setup.md` | "Getting started" and "Configuration and security" on the website |
| Commands, options, and how to resume or recover | `docs/development.md` and the usage text of each script | Selected commands on the website and in the README |
| Steps, artifacts, approvals, and what stops a step | `docs/workflow.md` | The workflow page of the website |
| Principles: where state lives, roadmap versus Issues, plans versus Issues | "Principles" in `docs/workflow.md` | `AGENTS.md`, briefly |
| What makes a check or a review worth having | `docs/evaluation.md` | "Configuration and security" on the website |
| What each file is for | This file | The repository tree on the website |
| A complete run | `docs/example.md` | Linked, not repeated |
| Rules and boundaries for agents | `AGENTS.md`, `.agents/policies/`, `.agents/prompts/` | Never replaced by a page of the website |
| Reporting a security problem | `SECURITY.md` | Linked from the website |
| Research, history, and proposals | The website (`documentation/`) | Not repeated in `docs/` |
| Requirements, architecture, roadmap, and decisions of a project | The project's own `docs/` | The website explains only how they come about |

## Rules and configuration

| Path | Purpose |
|---|---|
| `AGENTS.md` | Durable working rules for every agent: source precedence, Definition of Done, boundaries, branch policy |
| `.agents/agents.conf` | Provider and model per workflow role |
| `.agents/template.conf` | Where the workflow comes from, which files belong to it, and the template version the project has |
| `.agents/policies/` | Risk-based autonomy, execution limits, recovery, conflict resolution, and tool permissions |
| `.github/` | CI workflow, Dependabot configuration, Issue templates, PR template, and code owners |
| `CONTRIBUTING.md`, `SECURITY.md` | How to contribute and how to handle security-sensitive findings |

## Project documents

| Path | Purpose | Written by |
|---|---|---|
| `README.md` | What the project is and how to build it | You |
| `docs/PROJECT_DESCRIPTION.md` | Your original project idea, unchanged | `start-planning.sh --description` |
| `docs/changes/` | One change request per later change to the approved planning, unchanged | `start-planning.sh <name> --change` |
| `docs/PROJECT_REQUIREMENTS.md` | The requirements you approved | Project Grill, approved by you |
| `docs/architecture.md` | The current system design | Project planner |
| `docs/roadmap.md` | Roadmap features with stable IDs (F01, F02, …) | Project planner |
| `docs/decisions/` | Architecture decision records | Project planner |
| `docs/PLANNING_APPROVAL.md` | Your approval of the reviewed planning, with its fingerprint | `finish-planning.sh` |
| `docs/repository-setup.md` | GitHub settings for a new repository | You |
| `docs/development.md` | The one-time setup, verification, and every workflow command | Template and you |
| `docs/process.md` | The rules of the development process in force: the verification tiers, the CI jobs, the budgets, the risk levels, review, triage, and the owner's approval, each with its ADR decision and the script that carries it out (Issue #404) | You |
| `docs/authoring.md`, `docs/lesson-template.qmd` | How to write a lesson, and the page a new lesson starts from | You |
| `docs/atelier.md` | The design specification of the scientific atelier (F123): the direction, the tokens, the components, the asset classes, the mobile and accessibility rules, and what the agent skills changed | You |
| `docs/teaching-calibration.md` | The teaching calibration of F168: the teaching maps of four lesson archetypes (measured data, engineering capstone, AI evidence, formal proof) with their good practice and gaps, where the mechanics pilots' method does not transfer, the skill rows found under-specified, and the proposal for F169 with the owner's decision | You |
| `docs/content-proposals.md` | How a lesson is proposed, assessed, drafted, and merged, for contributors and the maintainer | You |
| `docs/workflow.md` | The workflow in flow, artifact, reference, and principles views | Template |
| `docs/example.md` | A complete run with a sample project | Template |
| `docs/evaluation.md` | Review criteria, finding severities, and the testing principle | Template |
| `docs/deployment.md`, `docs/operations.md` | Deployment and operations of the project | You |
| `docs/release-readiness.md` | The record of the MVP release checks that CI cannot make | You |
| `docs/coding-agent-workflow.md` | The coding-agent workflow (F141, ADR 010): the specification format of a coding task, the sandbox profile, the budget, the review rubric, what the site verifies, the example task of SA2, and the boundary test of I24; reused by F22 and by the products' guided route; its section 11 holds the profile for Lean, the review rubric for a formal statement, and the security review of F22 | The implementer of F141; you |
| `docs/products.md` | The Part B products: the instrument contract, the Autonomous Physics Lab slice, the starter and its pin, the decision record of F138 (questions 19 and 21), the record of F140's desk spike (a recommendation on questions 17 and 18, the conditions of use, the purchase options, the first experimental phase, and possible extensions), and the record of F140's physical pilot (the go, the evidence, failure handling, operating limits, the comparison with Bluesky and QCoDeS, and the cost) | You |
| `docs/verification-audit.md` | The audit of what verification executes and compares, the check identity, `integration`, and local build obligations, with the proposal for the full-run timeout | You |
| `docs/incremental-main-evidence.md` | The staged evidence for incremental `main` (F120, ADR 017): the same-commit comparison, the fail-closed cases by test, the chain's provenance format, the environment identity with the byte comparison across runners, and the costs | You |

## Workflow scripts

| Script | Purpose |
|---|---|
| `scripts/check-docs.sh` | Checks that the tracked Markdown files name files that exist: relative links, and paths in backticks into a tracked directory. `--later` names paths that come later. The template runs it in its verification; a project can add it to `scripts/verify.conf` |
| `scripts/start-planning.sh` | Project Grill, requirements approval, and project planning in a planning worktree |
| `scripts/review-planning.sh` | Independent, read-only review of the planning documents |
| `scripts/revise-planning.sh` | The planner's decision per planning finding, then the revision |
| `scripts/finish-planning.sh` | Checks and records your approval of the planning; `--check` tests it; `--amend` approves an architecture or ADR change, or dated notes of your decisions, without a review |
| `scripts/create-feature-issue.sh` | Creates the Issue of one roadmap feature |
| `scripts/start-feature.sh` | Creates the feature worktree and starts the implementer |
| `scripts/review-feature.sh` | Independent, read-only review of the complete feature diff, or with `--changes` of what changed since the previous round; records the risk level and tells the reviewer the verification state of the round; a Level 3 change is reviewed on the full run, or with `--feedback` in an intermediate round, which takes a recorded full pass when there is one |
| `scripts/triage-review.sh` | Classifies review findings, creates follow-up Issues, and publishes the reports on the Issue; a major finding is deferred or accepted only in a triage the owner approves |
| `scripts/apply-triage.sh` | Lets an implementer resolve only the `FIX_NOW` findings; refreshes the line `Tree:` of the approval request after the session |
| `scripts/finish-feature.sh` | Checks the feature, including the completion gate, the risk level, and a review of the complete feature, and creates the commit; a feature whose only unmet criteria are pending for later gates is committed as ready for a pull request; `--partial` commits other unfinished work as your choice |
| `scripts/run-feature.sh` | Runs a feature from `start-feature.sh` to `publish-feature.sh` without questions: resumes the implementer until the completion gate passes, then at most five review rounds, the last of the complete feature (at Level 3 on the feedback of a partial run until one is clean, then one on the full verification); repeats a failed verification in the tier the step ran; records the start, the end, and the duration of every step; never merges and never removes a worktree |
| `scripts/publish-feature.sh` | Pushes the feature branch and opens its pull request, which closes the Issue only for a complete feature, is ready for review but keeps the Issue open while criteria are pending for later gates, and is a draft otherwise; with `--wait` stays until CI finishes; never merges |
| `scripts/merge-feature.sh` | The merge step: merges a feature's pull request only on GitHub's decision, and one that needs the owner only with the approving review of exactly its head by the owner's identity (ADR 020 decision 3) |
| `scripts/check-guardrails.sh` | The merge approval gate: reports which changes of a feature need the owner's approval, by the rules of its base; `--planning` is the check `planning-drift` |
| `scripts/check-review.sh` | Reports whether a review still matches what it covers |
| `scripts/update-issue-with-plan.sh` | Links an optional feature plan to its Issue |
| `scripts/cleanup-worktree.sh` | Removes a merged worktree and its branch and updates `main` |
| `scripts/sync-template.sh` | Takes over the template's changes since the version the project has; never commits |
| `scripts/worktree-setup.sh` | Prepares a new feature worktree before the agent starts: copies `lean/.lake/` from the primary checkout |

## Script libraries

| Path | Purpose |
|---|---|
| `scripts/lib/agent.sh` | Role configuration, `--agent`/`--model` overrides, and starting agents with the `write`, `unattended`, or `read-only` profile |
| `scripts/lib/review-data.sh` | Validation and rendering of review, triage, and revision JSON |
| `scripts/lib/review-run.sh` | Running a read-only agent with one retry, and storing a review |
| `scripts/lib/github.sh` | Questions about the repository on GitHub, such as whether a branch requires a status check |
| `scripts/lib/fingerprint.sh` | Content fingerprints of a working tree or a set of files, and of a working tree with the Git-ignored completion record and handoff note a review covers |
| `scripts/lib/verification.sh` | The record of the last passed verification of a working tree |
| `scripts/lib/completion.sh` | The completion gate: validation of the implementer's completion record (with the gate per criterion and `pending`), the remaining work a handoff note lists, and the decision the scripts act on |
| `scripts/lib/risk.sh` | The risk level of a change (ADR 020 decision 1): the path minimum, the escalation triggers detected on the diff, the stated and assessed levels, the approval request, and the refusals |
| `scripts/lib/review-chain.sh` | The chain of reviews (ADR 020 decision 4): the open findings by their stable identifiers, their dispositions, the bounded-impact rule that allows a review of changes, and the chain `finish-feature.sh` accepts |
| `scripts/lib/scope.sh` | File-scope enforcement for write sessions |
| `scripts/lib/planning.sh` | The planning scope and the planning approval check |

## Agent contracts and schemas

| Path | Used by |
|---|---|
| `.agents/prompts/project-grill.md` | Project Grill in `start-planning.sh` |
| `.agents/prompts/project-planner.md` | The project planner in `start-planning.sh` |
| `.agents/prompts/planning-reviewer.md` | `review-planning.sh` |
| `.agents/prompts/planning-reviser.md` | `revise-planning.sh` |
| `.agents/prompts/planner.md` | Optional feature plans in `.agents/plans/` |
| `.agents/prompts/implementer.md` | `start-feature.sh` |
| `.agents/prompts/reviewer.md` | `review-feature.sh` |
| `.agents/prompts/triage-reviewer.md` | `triage-review.sh` |
| `.agents/prompts/triage-implementer.md` | `apply-triage.sh` |
| `.agents/schemas/review.schema.json` | Results of planning reviews |
| `.agents/schemas/feature-review.schema.json` | Results of feature reviews: the same, with the reviewer's classification of the impact on the architecture |
| `.agents/schemas/triage.schema.json` | Triage decisions |
| `.agents/schemas/revision.schema.json` | Planning revision decisions |

## Working directories

| Path | Contents | Committed |
|---|---|---|
| `.agents/reviews/` | Review and revision results (JSON and generated reports) | No |
| `.agents/triage/` | Approved triage results (JSON and generated reports) | No |
| `.agents/verification/` | The record of the last passed verification, written by `verify.sh`; the base `fetch-base.sh` retrieved, with `base.fetched` naming its run | No |
| `.agents/manual-steps/` | Per Issue, the steps a feature needs from you, written by the implementer; copied into the commit message and the pull request | No |
| `.agents/summaries/` | Per Issue, the implementer's summary of the changes; becomes the list of changes in the commit message | No |
| `.agents/completion/` | Per Issue, the implementer's completion record: `complete`, `partial`, or `blocked`, the risk level, and per acceptance criterion its gate, status, and evidence. The gate before the commit and before a pull request that closes the Issue | No |
| `.agents/approvals/` | Per Issue, the approval request of a Level 3 change by trigger or assessment, or of a lowering (ADR 020 decision 3): a request for the owner's review, never an approval | Yes |
| `.agents/run/` | The final messages, and for Codex the session logs, of agents that ran with `--unattended`; the mark of `run-feature.sh` that the implementation was completed, its log of the interruptions and of the start, end, and duration of every step and agent session (`<issue>-log`), and the output of a failed verification | No |
| `.agents/plans/` | Optional feature plans | Yes |
| `.agents/handoffs/` | Per Issue, the implementer's continuation note for a session that resumes the work (`start-feature.sh <issue> --resume`) | No |
| `.agents/lessons/` | Recurring agent failures and the rules learned from them | Yes |
