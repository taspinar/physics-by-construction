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
| `site/curriculum.yaml` | The reference curriculum (ADR 013): the courses, the method paths, and their slots, which the lessons fill; the learning path, the atlas, and the slot counts are derived from it |
| `site/path/index.qmd` | The learning path page, generated from the lesson front matter when the site is built |
| `site/_site/` | The built site. Written by `scripts/build-site.sh`, ignored by Git |
| `src/pbc/` | The Python package with the reusable lesson code, one subpackage per course or method. [The module map](modules/README.md) lists every module with the first sentence of its docstring, one file per package, generated from the sources (`uv run python -m pbc.authoring.modules --write`); the package root's own modules are in [`docs/modules/pbc.md`](modules/pbc.md) |
| `src/pbc/experiment.py`, `src/pbc/<course>/experiments/` | The experiment of each lesson (ADR 016 decision 2): `experiment.py` is the contract, the one encoder of a figure file and the record of the numbers and tables as the page shows them; `<course>/experiments/<name>.py` is one lesson's experiment, which its page's cells call and a learner runs with `uv run --locked --no-dev python -m pbc.<course>.experiments.<name> <directory>` |
| `src/pbc/mechanics/` | The mechanics course's models and integrators; its modules: [`docs/modules/mechanics.md`](modules/mechanics.md) |
| `src/pbc/thermodynamics/` | The thermodynamics and statistical physics course's models; its modules: [`docs/modules/thermodynamics.md`](modules/thermodynamics.md) |
| `src/pbc/waves/` | The waves and optics course's models; its modules: [`docs/modules/waves.md`](modules/waves.md) |
| `src/pbc/electromagnetism/` | The electromagnetism course's models, and the experiments of the Part B capstone pages; its modules: [`docs/modules/electromagnetism.md`](modules/electromagnetism.md) |
| `src/pbc/fluids/` | The fluids course's models; its modules: [`docs/modules/fluids.md`](modules/fluids.md) |
| `src/pbc/quantum/` | The quantum physics course's models; its modules: [`docs/modules/quantum.md`](modules/quantum.md) |
| `src/pbc/astrophysics/` | The astrophysics course's models; its modules: [`docs/modules/astrophysics.md`](modules/astrophysics.md) |
| `src/pbc/materials/` | The materials course's models; its modules: [`docs/modules/materials.md`](modules/materials.md) |
| `src/pbc/abm/` | The agent-based modelling course's models; its modules: [`docs/modules/abm.md`](modules/abm.md) |
| `src/pbc/fem/` | The small finite-element solver that several lessons share; its modules: [`docs/modules/fem.md`](modules/fem.md) |
| `src/pbc/verification/` | The checks of the scientific validation contract (`docs/validation-contract.md`) and the faulty code the verification lessons catch; its modules: [`docs/modules/verification.md`](modules/verification.md) |
| `src/pbc/authoring/` | The helpers pages use to show code, proofs, tables, and figures by reference, and the generators of the path page, the atlas, the lesson headers, the evidence map, the glossary, and Home; its modules: [`docs/modules/authoring.md`](modules/authoring.md) |
| `src/pbc/agents/` | The agent harness of ADR 004 and the experiment modules of the agent lessons; its modules: [`docs/modules/agents.md`](modules/agents.md) |
| `src/pbc/discovery/` | The law-discovery environments, baselines, and protocols of the discovery lessons (`docs/discovery-protocol.md`); its modules: [`docs/modules/discovery.md`](modules/discovery.md) |
| `src/pbc/evidence/` | The minimal capstone evidence contract of ADR 022 decision 6 and the lessons built on it; its modules: [`docs/modules/evidence.md`](modules/evidence.md) |
| `src/pbc/instruments/` | The instrument contract of the Part B products and its simulated, recorded, and live adapters (`docs/products.md`); its modules: [`docs/modules/instruments.md`](modules/instruments.md) |
| `src/pbc/research/` | The records of research with bounded assistance, path 4 of Part B; its modules: [`docs/modules/research.md`](modules/research.md) |
| `src/pbc/products/` | The reference code of the Part B capstone products, one subpackage each, and the starter checks (`docs/products.md`); its modules: [`docs/modules/products.md`](modules/products.md) |
| `src/pbc/data/` | Real datasets as declared inputs (ADR 007): the card schema and check, the readers, the analysis core of the measured-data labs, the reference figures, and the packager of a measured dataset; its modules: [`docs/modules/data.md`](modules/data.md) |
| `products/<product>/` | The learner material of a Part B product (ADR 022 decision 5), one directory per product (`products/physics-lab/`, `products/discovery-lab/`, `products/testbench/`, `products/research-workspace/`): its brief, scientific acceptance criteria, run command, and limits (`README.md`), example inputs (`examples/`), the reference workflow (`WORKFLOW.md`), the assessment rubric (`RUBRIC.md`), the manual and the guided routes (`ROUTES.md`), the product's one replay-fixture location (`fixtures/`, ADR 022 decision 8, with at most one metering file of a live recording beside the traces), the registered results of a registered experiment or follow-up with their manifest (`results/`), and the starter a learner copies (`starter/`, with its pin in its `pyproject.toml`). The capstone page of each product is a lesson under `site/lessons/agents-llm/` |
| `data/registry/<dataset>.yaml` | One card per surveyed dataset: source, rights, artifact types, schema, estimates, and the go, defer, reject, or survey-only decision |
| `data/publish/<dataset>.toml` | The declaration of a measured dataset for its packager (`python -m pbc.data.publish`) |
| `reports/expected/` | The committed expectations of the reports that the pipeline lesson regenerates at build time (`python -m pbc.data.reports`, with `--update` to write them on purpose) |
| `data/samples/<dataset>/` | The committed samples of datasets with a go decision, under the caps of 2 MB per file, 8 MB per dataset, 32 MB in all; `data/downloads/` is the ignored target of `scripts/fetch-data.sh` |
| `docs/datasets/` | The feasibility dossier of each spiked dataset and `README.md` with the decision table and the recommendation for the first lab |
| `docs/roadmap-history/` | The history of the roadmap: verbatim copies of `docs/roadmap.md` at one commit, kept as they were written and frozen by `tests/unit/test_roadmap_history.py`; [its README](roadmap-history/README.md) lists the files and the commands that made them |
| `docs/products-history/` | The history of the products document: verbatim copies of `docs/products.md` at one commit (the decision records of F138, F140, and F139 and the dated record of every part of the four products), kept as they were written and frozen by `tests/unit/test_products_history.py`; [its README](products-history/README.md) lists the files and the command that made them |
| `docs/reviews/f160/` | The records of the read-only F160 assessment of 2026-12-09 and the findings register of that day, kept as they were written and frozen by `tests/unit/test_f160_records.py` ([README](reviews/f160/README.md)) |
| `docs/reviews/f160-register/` | The working register of the F160 findings and the records of its batches ([README](reviews/f160-register/README.md)) |
| `docs/reviews/f112/` | The evidence of the curriculum completion audit: the generated class of every slot, the additions, the levels, the navigation, the reproduction on another machine, and the screen-reader checklist ([README](reviews/f112/README.md)) |
| `docs/reviews/f180/` | The scripted accessibility audit of PBC 1.0: the [failures and observations](reviews/f180/accessibility.md), and the summary per page |
| `tools/audit/` | The audits' commands, run by hand and never by CI: `walk_site.py` follows Next and Previous through a built site, and `reproduce_lessons.py` compares lessons reproduced on this machine with the site CI built, and `accessibility.py` looks on every page of a built site for what the site checks do not cover (F180) |
| `lean/` | The Lean project: `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` pin Lean and Mathlib; proofs live in `PhysicsByConstruction/`; exercise stubs with `sorry` live in `Exercises/`, outside the library (ADR 011); `AxiomAudit.lean` is the audit run by `scripts/check-lean.sh` |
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
| `tests/support/` | Helpers of the tests: the lesson source checks, the runs of a lesson's experiment for its unit test (`experiments.py`), the byte limits of the labs' figures (`figure_bounds.py`), the built-site checks, the analysis of which cells are made from a dataset, the sub-path test server, the `verify.conf` reader, the division of the built-site checks over parts (`shards.py`, with `tests/e2e/shards.json`) |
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
| `.agents/skills/` | The audited, pinned agent skills, each with its provenance record (ADR 019); `README.md` lists them and when each is required |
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
| `docs/modules/` | The module map: one file per package of `src/pbc/`, a paragraph by hand and a generated line per module; descriptions only: the text by hand states no decision, and a generated line that restates a docstring citing one is not the authoritative statement (ADR 020, the addendum of Issue #676 to decision 1) | `python -m pbc.authoring.modules --write` and you |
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
| `docs/release-readiness.md` | The record of the release checks that CI cannot make: the MVP, the curriculum audit, and PBC 1.0 | You |
| `docs/releases/` | The release notes, one file per version | You |
| `docs/coding-agent-workflow.md` | The coding-agent workflow (F141, ADR 010): the specification format of a coding task, the sandbox profile, the budget, the review rubric, what the site verifies, the example task of SA2, and the boundary test of I24; reused by F22 and by the products' guided route; its section 11 holds the profile for Lean, the review rubric for a formal statement, and the security review of F22 | The implementer of F141; you |
| `docs/products.md` | The current state of the Part B products: the decisions in force from their records (questions 17 to 19 and 21, F140's go, F139's narrower go), the instrument contract, the first protocol of the Autonomous Physics Lab, the starters and their pins, and one section per product; the records themselves are in `docs/products-history/` | You |
| `docs/verification-audit.md` | The audit of what verification executes and compares, the check identity, `integration`, and local build obligations, with the proposal for the full-run timeout | You |
| `docs/incremental-main-evidence.md` | The staged evidence for incremental `main` (F120, ADR 017): the same-commit comparison, the fail-closed cases by test, the chain's provenance format, the environment identity with the byte comparison across runners, and the costs | You |

## Workflow scripts

| Script | Purpose |
|---|---|
| `scripts/check-docs.sh` | Checks that the tracked Markdown files, the docstrings and comments of the Python and JavaScript files, and the prose of the page sources name files that exist: relative links, and paths in backticks into a tracked directory. `--later` names paths that come later. Every verification runs it as the check `docs-references` of `scripts/verify.conf` |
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
