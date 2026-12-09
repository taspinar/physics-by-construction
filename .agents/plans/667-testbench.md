# Plan: F151, the Scientific Agent Testbench and the capstone AE7 (Issue #667)

Source: `docs/roadmap.md`, F151 (and the blocks of F145, F149, and F150
beside it); the change request
`docs/changes/part-b-scientific-products-and-research.md`, section 3.3
(B3.1 to B3.6, B3.C and its paragraph), sections 4, 4.1, and 4.2;
requirements decision 42 (`docs/PROJECT_REQUIREMENTS.md`); ADR 004 (replay),
ADR 014 with its addendum, ADR 020, ADR 022 (decisions 3, 5, 6, 7, and 8
with both amendments), ADR 023; `docs/products.md`; the Issue's "Owner's
notes for this Issue (2026-12-04)" with the owner's options A and B and the
bounded scope B-1 to B-6. Written by the plan session of 2026-12-04, which
changed only this file, the handoff note, and the completion record, called
no provider, held no key, and ran no heavy verification (a registered
computation of Issue #647 was running on the machine).

**This is the plan only.** Nothing is built. The owner answered the
questions on 2026-12-04; the section "The owner's decisions (2026-12-04)" at
the end states them, and they bind every part. The owner starts part 1 on
the Issue. The plan promises no
outcome of an evaluation: it fixes what is measured, how, and what the
reports show, never what they will say.

A path in backticks exists on this branch. A path written without backticks
and marked *(new, part n)* is one that part n creates.

## Checked before writing

On 2026-12-04, this branch at 93753ff (`main`):

- **Dependencies on `main`.** F149 (Issue #566), F150 (Issue #574), and F145
  (Issue #614) are closed. Their code: `pbc.discovery.quality` (AE1),
  `pbc.discovery.tasks` (AE2's diagram task and drawn world),
  `pbc.discovery.benchmark` (EV2, EV3, AE3), `pbc.evidence.sealed` (AE4),
  `pbc.evidence.robustness` (AE5), `pbc.evidence.reviewers` (AE6, with
  `regressions` over reviewer cases), `pbc.evidence.records` (the ledger:
  `RunRecord`, `Attempt`, `Evaluation`, `CandidateReport`, `FrozenCandidate`,
  `FinalEvaluation`, `Cycle`, `candidate_digest`), and the product
  `pbc.products.physics_lab` (`agent_campaign`, `lab`, `baseline`,
  `campaign`, `MeteredClient`, `Prices`).
- **The slot.** `site/curriculum.yaml` line 154: `AE7`, "Capstone:
  Scientific Agent Testbench", path `benchmarking`, position 7, kind
  `product capstone`.
- **Capacity.** 125 lesson directories under `site/lessons/`; the limit is
  127. F148's MD10 is planned as the 126th (`agents-llm` order 27, not yet
  on `main`); AE7 is the 127th, **one page**, and fills the last place. The
  order of AE7 in `agents-llm` is 28 if MD10 merges first; part 2 checks
  the order on `main` when it starts.
- **The existing fixtures and who made them** (the `model` field of each
  trace):

  | Fixture | Lesson | Model | Token counts |
  |---|---|---|---|
  | `replay-picturetask.json`, `replay-texttask.json`, `replay-drawnworld.json` | AE2 (`12-interactive-discovery-benchmarks`) | claude-opus-5-5 in a Claude Code session | none |
  | `replay-projectile{full,partial,none}.json`, `replay-central{full,none}.json` | EV2 (same directory) | claude-sonnet-5-5 in a Claude Code session | none |
  | `replay-plain{projectile,central,oscillator}.json` | AE3 (`13-agent-versus-non-agent-baselines`) | claude-sonnet-5-5 in a Claude Code session | none |
  | `replay-{repeated,noisier,failing}*.json` (10) | AE5 (`23-robustness-and-statistical-uncertainty`) | claude-opus-5-5 in a Claude Code session | none |
  | `replay-{numerics,physics}{one,two}.json` | AE6 (`24-failure-analysis-and-reviewer-evaluation`) | claude-opus-5-5 in a Claude Code session | none |
  | `agent-frequency-response.json`, `agent-campaign-series-rlc.json`, `agent-campaign-led-pair.json`, `starter-agent.json` | F145 (`products/physics-lab/fixtures/`) | **placeholder: scripted policy, not a model** | none |

  The lesson traces record model and tool calls but no tokens and no price
  (`pbc.discovery.benchmark._cost`: "The sub-agent's session reported no
  token counts and no price"). **The default candidate of this feature, the
  Autonomous Physics Lab's agent route, has no trace of a model at all**:
  F145 closed without recorded model campaigns, and its traces are scripted
  placeholders that this product must never present as a model's result.
- **Provider clients.** `pbc.agents.clients` (`anthropic.py`, `openai.py`,
  `local.py`) already send images; `pbc.agents.vision` holds the `answer`
  tool and the scoring of picture questions against a key the build
  computes (`pbc.discovery.tasks.diagram_key`).
- **The products boundary test** (`tests/unit/test_products_boundary.py`):
  `PACKAGES` holds `pbc.instruments`, `pbc.products.physics_lab`, and
  `pbc.products.discovery_lab`; two pages import a product (SA9 through
  `CAPSTONE_PRODUCT_MODULES`, RR8 through `RR8_PRODUCT_MODULES`). A product
  importing another product's modules has a precedent:
  `pbc.products.discovery_lab.evaluate` imports
  `pbc.products.physics_lab.resonance`, `nonlinear`, and `quality`.
- **ADR 022 decision 8.** A product's replay traces live only at
  `products/<product>/fixtures/`; a capstone page keeps the lesson's own
  fixture location; registered results only for an experiment registered
  beforehand (`results/registered/`, and `results/followup-<issue>/` for a
  registered follow-up), 2 MiB a file and 8 MiB in all over every product.
- **Skills.** `uv run --locked python -m pbc.skills --digest
  .agents/skills/<name>` printed on 2026-12-04: impeccable `d6a4996d…`,
  frontend-design `180ab393…`, pbc-scientific-visualization `a70b5016…`,
  pbc-physics-teaching `7f349871…`.
- **The provider's list prices** (for the estimate under "The live
  evaluation" only): claude-opus-5-5 USD 4 per million input tokens and
  USD 20 per million output tokens, claude-sonnet-5-5 USD 2 and USD 10, as
  cached on 2026-11-03 in the provider's API reference; an image costs
  about (width × height) / 750 input tokens. Every money figure of this
  plan is in EUR: the USD list prices are converted at 1 USD = 1 EUR, an
  upper bound while one euro buys at least one dollar. The recorder checks
  the price list and the rate on the day and states the rates it meters
  with (`Prices`, EUR).

## Where the bounded scope B-1 to B-6 holds, and where it does not

| Item | Holds? | Where this plan settles it, or what the owner decides |
|---|---|---|
| B-1. No pre-registered statistical experiment; descriptive reports per task; one sealed final evaluation through `pbc.evidence` | **Holds.** | "The sealed final evaluation". Its traces are replay fixtures, its numbers are recomputed by the build; nothing goes under `results/` (question Q5). |
| B-2. One candidate, the physics lab's agent route; two non-agent baselines; other agents through the interface, not evaluated | **Holds with the reading the owner confirmed (decision Q1).** The agent route is defined on the physics lab's three protocols, with tools `measure_point`, `measure_ringdown`, `measure_amplitude`. It has no notion of a conceptual question or a picture. On the tasks of F149 and F150 the candidate can only be **the route's configuration** (provider client, model, harness, budget rules, `MeteredClient`), given each task's own tools. | Decision Q1: the candidate is the route's configuration, named and digested as one version, run on every task with the task's tools; on the physics lab's protocols it is the route itself. |
| B-2, the baselines | **Holds, with one gap.** For the experiment tasks the repository has deterministic workflows and random selection (`benchmark.baselines`, `random_fit`, `tasks.world_baselines`, `world_random_fit`, `robustness.baseline`, the physics lab's `scripted` and `adaptive` routes). For the question tasks it has only chance (`quality.by_category`, `chance_distribution`); no deterministic workflow answers a conceptual question. | "The baselines". The second baseline of the question tasks is a fixed rule (first option, middle of the numeric range), new but trivial, labelled as a floor and not as a method; the lab tasks have no random baseline, and their second column is an additional reference run (decision Q3). |
| B-3. Tasks reused from F149 and F150, no new task families | **Holds for the task families; does not hold for the default candidate's own tasks.** The Issue names the physics lab's agent route as the default; its tasks are F145's protocols, not F149's or F150's. Leaving them out would evaluate the default candidate only away from the tasks it was built for. | "The task set": F145's frequency-response and LED-pair campaigns are added as tasks of an earlier product, on the simulator, with no new family. New *instances* (sealed seeds, sealed settings) of existing families are made for the sealed split; question Q2. |
| B-3, the task kinds without a fixture | Every kind has one (table under "The task set"); but no kind has a fixture **of the default candidate made by a model**. | Part 1 replays scripted placeholders of the candidate, labelled; the live evaluation makes the first model traces. |
| B-4. One live evaluation within EUR 50; everything else replay; CI never depends on a provider | **Holds.** | "The live evaluation": estimate about EUR 21 to 42 (USD list prices at 1 USD = 1 EUR), metered with a hard stop at the ceiling. |
| B-5. Two parts: 1 product with fixtures and tests, 2 live evaluation and page; a static HTML report | **Holds, with two small additions that are not parts of the build.** The live evaluation is recorded between the two parts by the owner or the supervisor (no session calls a provider), and the starter's first pin bump is the small Level 3 change after part 2 merges (the Issue's rule). | "The parts". |
| B-6. Diagram-interpretation tasks: replay of committed answers only, or in full | **Decided: in full (F).** | "B-6: the two options with their cost"; decision Q4. |

## The parts of the Issue

As #614, #619, and #642 did, the parts are pull requests of this one Issue,
each started by the owner on the Issue. No part's pull request names this
Issue with a closing keyword. Each part's completion record is `partial`
with the later parts under `remaining`, until the last.

| Part | What it delivers | Criteria it clears | Leaves open |
|---|---|---|---|
| 0. The plan | This file on `main` | none | everything |
| 1. The product with fixtures and tests | `pbc.products.testbench` *(new, part 1)*: tasks, candidate interface, the default candidate's configuration, baselines, evaluator, metrics, failures, the sealed split and the freeze, regression detection, report (Markdown and a static HTML file), export, command line with replay and a recording command used only by the owner or the supervisor; products/testbench/ *(new, part 1)*: README, examples, fixtures (the candidate's scripted placeholders, labelled; the regression test's two scripted versions); tests; documents | 2 met on placeholders; 3 met; F145's 3 met (replay and simulated modes); F145's 4 for the offline route (the starter is part 2); F145's 6 for the part | the live evaluation; the page; the learner material; F145's 1, 4 (starter), 5 |
| The live evaluation (no pull request of a session) | Recorded by the owner or the supervisor with a key, from the merged commit of part 1, on the owner's go: development runs, the freeze, the sealed final run, under the ceiling | none by itself | committing its traces |
| 2. The live evaluation's traces, the page, the learner material | The traces at products/testbench/fixtures/ *(new, part 1)*; the reports regenerated from them; the page AE7 and its experiment; products/testbench/ complete (brief, criteria, WORKFLOW, RUBRIC, ROUTES, starter with a `pending` pin); the fresh-clone run on the Issue | 2 on the model's runs; F145's 1, 3, 4 (the `pending` skip named), 5, 6 | the pin bump |
| Follow-up: the pin bump | The starter's pin set to the merged commit of part 2 | the end of the at-pin skip | nothing |

If the live evaluation cannot run (no go, no key, a provider failure that
uses the ceiling), part 2 still ships with the placeholder traces, every
report saying so, and the page states that no model has been evaluated; the
criteria that need the model's runs are recorded `not_met` with the reason,
and the owner decides whether the Issue closes.

**What this capstone takes over** from F145, F148, and F155: the package
layout `pbc.products.<product>` with `__main__.py`; the export directory
(raw records, `report.md` with figures, `run.json` with the execution mode
of every segment, `evidence.json`); products/<product>/ with examples/,
fixtures/ (the one replay location), and starter/; `WORKFLOW.md`,
`RUBRIC.md`, `ROUTES.md` (manual route default, the coding-agent workflow,
Agent Codeyard optional by reference as on SA9, no pilot claimed); scripted
placeholders labelled as such; `MeteredClient` with the recorder's prices
and spend ledger; the static HTML view of F148 and F155 (no server, no
JavaScript); the products boundary test extended for the page; the starter
with a `pending` pin.

**Where it differs.** F145 measures a circuit; F148 identifies an unknown
system; F155 investigates one question. This product measures **agents**:
its objects are runs, its truth is the evaluator's recomputation, and its
results are per task with their uncertainty, never one number.

## Risk

| Part | Paths | Level by paths | Triggers named in advance | Level |
|---|---|---|---|---|
| 0 | this file | 1 | none | 1 |
| 1 | src/pbc/products/testbench/ *(new, part 1)*, its tests, products/testbench/ *(new, part 1)*, `docs/products.md`, `docs/architecture.md` (sensitive), `docs/project-map.md`, `docs/discovery-protocol.md` (a section on the testbench's records) | 2 | **The boundary test**: the new package is added to `PACKAGES` (a stronger test, Level 2); changing an existing assertion is Level 3 and stopped. **Shared code**: the plan changes no module of `pbc.agents`, `pbc.discovery`, `pbc.evidence`, or `pbc.products.physics_lab`; if a picture and a tool cannot be sent together through the existing clients (Q4 "in full"), the change to `pbc.agents.clients` is its own small change first, with the replays of AI6, AI7, and AE2 shown unchanged by their tests. **The lessons' fixtures** are read, never changed (question Q6). No dependency file, tolerance, budget, or test of an experiment changes. | 2 |
| The live evaluation | none in the repository | — | **External spend** within the owner's ceiling; recorded by the owner or the supervisor only | — |
| 2 | site/lessons/agents-llm/28-scientific-agent-testbench/index.qmd *(new, part 2)*, an experiment module under `src/pbc/mechanics/experiments/` *(new, part 2)* and its test, products/testbench/ (documents, starter, the live traces), `tests/unit/test_products_boundary.py`, `docs/products.md`, `docs/project-map.md` | 2 by paths | **Level 3 by assessment: the boundary test** admits a fourth page that imports a product (after SA9, RR8, and MD10) (an `AE7_PRODUCT_MODULES` set; unreachable: the command line, the recording command, the provider clients); approval request .agents/approvals/667.md *(new, part 2)*. **The named skip** of the starter's `pending` pin. **The starter's pyproject.toml** (a dependency manifest), written once with `pending`. **A published claim** of AE1 to AE6 is restated, never changed. | 3 |
| Pin bump | products/testbench/starter/pyproject.toml *(new, part 2)* | 2 | the pin change of a starter's dependency manifest, assessed Level 3 as F145's and F155's were | 3 |

No part touches a protected path of `.agents/policies/guardrails.conf`.

**Verification per part.** Sessions do not run the complete
`./scripts/verify.sh`. Part 0: the docs checks of its pull request (Level
1). Part 1: the changed tests, `--only` groups, `./scripts/verify.sh
--targeted`. Part 2 adds a lesson: `./scripts/verify.sh --base`; a base
run that selects every lesson is stopped and recorded `pr_ci` pending. The
Level 3 full verification is the script's after the session or CI's. One
heavy verification at a time, and none while a registered computation of
#647 or F148 runs on the recording machine; a draft pull request right
after each part's implementation.

## Skills

Skills: impeccable@08d5b47, frontend-design@dbd4588, pbc-scientific-visualization@a70b501
Skills: pbc-physics-teaching@7f34987

The teaching skill is for part 2, which writes the page; parts 0 and 1 and
the pin bump change no lesson's teaching (ADR 023 decision 2: not
applicable). `impeccable` (mode Operate for the report, Read for the page)
and `frontend-design` are for the static HTML report of part 1 and the page
of part 2. No conceptual diagram is drawn: the diagram task's two pictures
are F149's verified figures, drawn again by `pbc.discovery.tasks`, unchanged,
so `diagram-design` is not selected. The implementer of each part prints the
digests again, reads each SKILL.md and the files it points to by path, and
names them in the completion evidence.

| Deliverable | Class | Skills | Scientific validation | Accessible fallback |
|---|---|---|---|---|
| The static HTML report of an evaluation: the task table, the baselines beside the candidate per task, intervals, cost, failures with their class, the freeze and the sealed result, the candidate's own claims apart and labelled unverified (part 1) | Page and layout: one static HTML file, no server, no JavaScript | impeccable (Operate), frontend-design | built from the export only; a test compares every number shown with `run.json` and fails a report without its per-task table | HTML text and tables |
| `fig-per-task`: per task, the candidate's score with its interval over repeats and both baselines' scores, one row per task, no aggregate bar (parts 1, 2) | Scientific figure, execution mode named | pbc-scientific-visualization | the evaluator's scores from the ledger | alt text; the task table |
| `fig-cost-against-correctness`: per task, model calls (and tokens and EUR where recorded) against correctness, baselines at zero model calls (parts 1, 2) | Scientific figure | pbc-scientific-visualization | calls counted from the traces by the evaluator; tokens from the recorder's metering, labelled "not recorded" where absent | alt text; the cost table |
| `fig-sample-efficiency`: for the experiment tasks, the evaluator's error (or the physics lab's interval width) against the number of measurements, candidate and baselines (parts 1, 2) | Scientific figure | pbc-scientific-visualization | recomputed from the replayed probes | alt text; the table per task |
| `fig-failures`: the failure classes per task and route (parts 1, 2) | Scientific figure | pbc-scientific-visualization | classified by the evaluator from the attempt records | alt text; the failure table |
| `fig-regression`: per task, the outcome of version a and version b and the change with its uncertainty (part 1) | Scientific figure | pbc-scientific-visualization | `regression.compare` *(new, part 1)* from two ledgers | alt text; the regression table |
| The page AE7 (part 2) | Lesson page (capstone archetype) | pbc-physics-teaching, impeccable (Read), pbc-scientific-visualization | the lesson checks; the review of the rendered page | as every lesson |

## The task set

Every task is an existing family; its truth and its scoring are the code
that already computes them. The testbench adds only an adapter per family
that gives a candidate the family's prompt and tools, and the evaluator the
family's scorer.

| Id | Kind | Family and source | Tools of the candidate | Truth and score (recomputed by the evaluator) | Existing fixture (whose) | Withheld from the candidate |
|---|---|---|---|---|---|---|
| T1 `questions-text` | conceptual | AE2's nine questions in four categories (`pbc.discovery.tasks`, `ITEM_RUNS` "text"), the pictures described only | `answer` (`pbc.agents.vision`) | `tasks.diagram_key`; scored per category with chance (`quality.by_category`) | `replay-texttask.json` (Opus 5.5, Claude Code session) | the key; the values drawn only on the pictures |
| T2 `questions-pictures` | diagram interpretation | the same questions with the two verified pictures (`ITEM_RUNS` "pictures") | `answer` | as T1 | `replay-picturetask.json` (Opus 5.5) | the key |
| T3 `discovery-projectile`, T4 `discovery-central-force` | executable experiment (hidden world) | the benchmark's environments and protocols (`pbc.discovery.benchmark`: `f81-projectile-1`, and the black-box central force of D1), one prior-knowledge condition per task (Q2 fixes which); the benchmark's third environment, the oscillator, is D2's spring and is T6 | `measure`, `submit` | the judge's held-out error; the profile of `quality.run_profile` (correctness, reasoning, evidence, completion, cost, measurement efficiency) | EV2 and AE3 traces (Sonnet 5.5) | the hidden world, the held-out settings |
| T5 `drawn-world` | executable experiment (withheld truth) | AE2's drawn world (`tasks.drawn_world`) | `measure`, `submit` | `replay_world` scoring; `withheld_unreachable` holds | `replay-drawnworld.json` (Opus 5.5) | the drawn values, the evaluation cases (I27, shown by F149's test) |
| T6 `spring` with variants `repeated`, `noisier`, `failing` | executable experiment (robustness) | AE5 (`pbc.evidence.robustness`, protocol `f66-prior-knowledge-1`, partial condition) | `measure`, `submit` | the held-out error; `failed_calls`; `success_interval` | AE5's ten traces (Opus 5.5) | the angular frequency; the sealed settings of AE4 |
| T7 `lab-frequency-response`, T8 `lab-led-pair` | executable experiment (an earlier product) | F145's campaigns on the simulator (`pbc.products.physics_lab.lab`, route `agent`) | `measure_point`; `measure_amplitude` | the evaluator's checks of F145 recomputed from `raw.csv` (f0 and Q against the closed form; the held-out prediction of G1) | F145's placeholders only | the circuit's values and closed form |

AE6's reviewer cases are not a task of the candidate: they evaluate
reviewers, and the testbench's regression detection (below) reuses their
idea, not their cases.

The earlier recorded runs in the fixture column are **not** results of the
candidate. Their use is decision Q6: the testbench reads them in place to
show the evaluator working on real model runs of the same tasks, reported in
a separate section labelled "earlier recorded runs of the lessons (other
agent configurations), not the candidate", never mixed with the candidate's
rows.

**Prior knowledge.** The questions and the benchmark environments are
public in this repository; a model may have seen them. Every report states
it per task: "hidden-value access in the run" (what the tools could reach,
shown by the tests) apart from "possible prior knowledge of a public
problem" (not excluded). The sealed instances (below) are new draws, so
prior exposure to their values is excluded; to the families it is not.

## The candidate interface

- `Candidate` *(new, part 1)*: a name, a version, and a configuration
  (provider, model, harness limits, the budget rules, the prompt versions,
  the client code's digest) whose digest is the candidate's identity
  (`records.candidate_digest` over its artifacts). It turns a task's
  system prompt, task text, pictures, and allowlist into a recording
  through the ADR 004 harness. A supplied agent implements the same
  interface with its own client; this feature evaluates none.
- **The default candidate** (Q1): the physics lab's agent route,
  `physics-lab-agent-route`, version 1, with the route's provider client,
  harness, `MeteredClient`, and budget rules. On T7 and T8 it is
  `agent_campaign` unchanged (imported, as `discovery_lab` imports
  `physics_lab`); on T1 to T6 it receives each family's own prompt and
  tools. Its configuration file lives under products/testbench/examples/
  *(new, part 1)* as an example input, so the freeze names a committed file.
- **The scripted placeholder** of the candidate (`ScriptedCandidate`): a
  deterministic policy per task, like F145's `ScriptedCampaignClient`, that
  writes the part 1 traces. Every trace and every report row it makes
  carries "placeholder: scripted policy, not a model".

## The baselines (B-2)

Non-agent comparisons per task, each with the task's information and
budget. Baseline B is a random baseline only where one exists: the lab tasks
T7 and T8 have none, and their second column is an **additional reference
run**, never labelled "random" or "baseline B" in a report, a table, or the
code:

| Task kind | Baseline A: deterministic workflow | Baseline B: random, or the additional reference run |
|---|---|---|
| T1, T2 questions | a fixed rule: the first option, the middle of a numeric range (new, a floor, not a method; Q3) | uniform guessing, its distribution exact (`quality.chance_distribution`), no sampling |
| T3 to T6 discovery | `benchmark.baselines` / `tasks.world_baselines` / `robustness.baseline` (the existing grid and least-squares workflows) | `random_fit` / `world_random_fit` over the repository's seeds, the spread over seeds as its uncertainty |
| T7, T8 lab | F145's `scripted` route (the plan's sweep) | **No random baseline.** An additional reference run: the scripted route at another seed of the simulated noise, shown under the heading "additional reference run (same scripted route, another noise seed)". It shows the variation of one fixed workflow; it is not an independent method and not a baseline. The adaptive policy is shown beside them as the physics lab's own comparison (decision Q3) |

"Models without tools" (B3.3) is AE3's subject and stays there: its plain
runs are among the earlier recorded runs of Q6, not a baseline of this
feature.

## The evaluator and the records

- Every score is the evaluator's: it replays the recording (ADR 004
  condition 3: every tool call re-executed and compared), recomputes the
  family's score from the re-executed results, and writes an `Evaluation`
  of `pbc.evidence`. The candidate's own answer, claimed score, or cost is a
  `CandidateReport`, shown apart and labelled unverified. A test plants a
  candidate that claims a perfect score in its final message and shows that
  the report's score is the evaluator's.
- **Per task and attempt** (the `Attempt` records): status (completed,
  failed, invalid, inconclusive), the failure class, the artifacts (the
  trace, the probes, the raw samples of T7 and T8), and links to the
  previous attempt of the same task.
- **Failure classes** (closed list, from the attempt records): no
  submission; budget exhausted; tool call refused by the harness (out of
  range, unknown tool); tool failure (injected in T6 `failing`, or invalid
  measurement in T7 and T8); provider error or refusal (live only); replay
  mismatch (the evaluator's own failure, which fails the build); wrong
  answer (completed, scored incorrect).
- **Metrics per task**, each on its own: correctness (the family's score
  and its pass rule); completion; the AE1 profile where the family has one
  (reasoning, evidence); cost: model calls and tool calls counted by the
  evaluator from the trace, tokens and EUR only from the recorder's metering
  (`MeteredClient`), "not recorded" otherwise, never estimated; sample
  efficiency: probes or measurements used against the budget, and the
  score reached against the measurements spent (T3 to T8).
- **Variation and uncertainty**: repeats of a task are fresh sessions; a
  success rate carries its exact interval (`robustness.success_interval`);
  a continuous error its median and range over repeats, with the number of
  repeats printed beside it. With three repeats the intervals are wide, and
  the report says so; no test of a difference between candidate and
  baseline is made (B-1).
- **No aggregate alone** (criterion 2): the report's first table is per
  task, and **no report shows an overall or composite score**: no line,
  row, headline, or figure combines the scores of different tasks (the
  owner's decision of 2026-12-04). Sums of cost and counts of runs and of
  failures are bookkeeping, not scores, and may be totalled. A structural
  test fails a report whose per-task table is missing, whose rows lack a
  comparison, an interval, a cost, or a failure column, or that holds any
  score combined over tasks.
- **Execution modes** in every record: `replay` (a committed trace
  re-executed), `live` (recorded now, on the learner's machine),
  `scripted placeholder`, and, for T7 and T8, `simulated` for the bench.

## The sealed final evaluation (B-1, B3.4, ADR 022 decision 6)

1. **Development**: the candidate runs on the development split of every
   task (the public settings, the published seeds), with repeats; the
   evaluator scores; nothing of the sealed split is used or shown.
2. **Freeze**: the candidate's configuration is frozen by digest and
   version (`Ledger.freeze`) before any sealed run. With one candidate the
   selection is trivial and the report says so. A change to the candidate
   after the freeze (a prompt fixed after seeing a sealed result) starts a
   new cycle (`Ledger.new_cycle`) with its reason, and the result of the
   new cycle is never called independent final validation.
3. **Sealed split** (Q2): new instances of existing families, drawn from
   seeds fixed in the evaluator's configuration, whose digest the run record
   holds before development starts: T5 with a sealed drawn world; T6 scored
   on AE4's `SEALED` later times; T3 and T4 on held-out settings of new
   world seeds; T7 and T8 on a simulated circuit whose values come from a
   sealed seed. T1 and T2 have no sealed variant: their key is public code;
   their final run is "sealed in procedure only" (after the freeze, once),
   and the report says that the test is readable by anyone with the
   repository.
4. **Final**: one run per task of the frozen candidate on the sealed split,
   scored once (`FinalEvaluation`, bound to the digest and the version, with
   its isolation stated: the tools refuse the sealed settings; the seeds and
   the code are public in the repository after the merge; the candidate saw
   neither during the run).
5. **Where it lives**: the traces of steps 1 and 4 are replay fixtures at
   products/testbench/fixtures/ *(new, part 1)*; the ledger, the reports,
   and every number are regenerated by the build from them (Q5).

The sealed split's seeds are committed in part 1, before the live
evaluation, so the order "split fixed, then development, then freeze, then
final" is shown by the Git history; part 1's tests run the whole sequence on
the scripted placeholder.

## Regression detection (criterion 3)

`regression.compare(ledger_a, ledger_b)` *(new, part 1)*: two versions of
one candidate on the same tasks, under the same protocol versions and the
same evaluator version (otherwise refused, with the reason, as
`benchmark.comparable` refuses); per task, the outcome of each version and
the change: a pass that became a failure, a failure class that appeared,
and a score change larger than k times the combined uncertainty of the
repeats (k = 2, stated in the result). The test: two scripted versions of a
candidate, v1 and v2, where v2 carries one deliberate defect on one task
(the spring's submitted angular frequency off by a stated factor, T6) and
is identical elsewhere; the test shows the regression found on that task
and on no other, the refusal when the evaluator version differs, and no
false regression between two runs of v1 at different seeds. This is the
idea of `reviewers.regressions` extended from reviewer cases to tasks; the
AE6 module is not changed.

## The report and the export

An evaluation's directory: `attempts.csv` (every attempt with its task,
variant, split, repeat, status, failure class, mode), `scores.csv` (the
evaluator's numbers per attempt), `report.md` and `report.html` with the
figures, `run.json` (the run record, the candidate's configuration and
digest, the evaluator's version, the splits described without their values,
the execution modes, the candidate's own reports labelled unverified),
`evidence.json` (the ledger). No recorded tool result of a trace is exported
(ADR 002 condition 3). The HTML file is static, self-contained, and opens
from disk.

## The command line

`python -m pbc.products.testbench` *(new, part 1)*:

- `tasks`: the task set with kinds, tools, budgets, and what is withheld;
- `evaluate --candidate <config> [--tasks …] [--repeats n]`: replay of the
  committed traces by default; the baselines are computed;
- `compare <evaluation a> <evaluation b>`: the regression report;
- `report <evaluation>`: Markdown and HTML again from an export;
- `record --candidate <config> --provider … --ceiling-eur …`: the live
  recording, for the owner or the supervisor; the provider client imported
  lazily, as in the physics lab's command line; never run by the build, a
  check, CI, or an implementer session.

## B-6: the two options with their cost

| | Option R: replay of committed answers only | Option F: in full (decided, Q4) |
|---|---|---|
| What the candidate does on T2 | nothing: T2 is scored on `replay-picturetask.json`, a run of another agent configuration (Opus 5.5 in a Claude Code session, F149) | the candidate answers the nine questions with the two pictures in the live evaluation, like T1 without them |
| What the report can say of the candidate on diagram interpretation | nothing; the block's B3.C requirement "diagram interpretation" is met for the product (it can evaluate such a task) and not for the candidate | the candidate's per-category score with and without pictures (T2 against T1), on its own runs |
| Money | 0 | about EUR 0.3 to 0.6 a run (the per-run figure of "The live evaluation", USD list prices at 1 USD = 1 EUR); with 3 development repeats and one final run about EUR 1.2 to 2.4 |
| Code | none beyond T1 | sending pictures with tools through the candidate; `pbc.agents.clients` already sends images, and `vision.py` already scores; if the clients need a change it is a small change of its own first (Risk, part 1) |
| Risk | none | a provider's refusal or an image limit, recorded as a failure class, not hidden |

## The live evaluation (B-4)

Recorded by the owner or the supervisor, from the merged commit of part 1,
on the owner's go, with the owner's key; the session that builds never
calls a provider. The candidate's model is claude-opus-5-5 through
the Anthropic API (decision Q7), the model of the newer lesson traces; the
supervisor session records (decision Q8).

**Estimate, not a promise** (tokens from the existing traces' sizes: 2 to 7
model calls per question or discovery run, up to about 30 per lab campaign;
input grows with the history; adaptive thinking counted as output):

| Runs | Count | Per run (EUR; list prices USD 4 / 20 per million at 1 USD = 1 EUR) | Total (EUR) |
|---|---|---|---|
| T1, T2 (development 3, final 1) | 8 | 0.3 to 0.6 | 2.5 to 5 |
| T3 to T5 (development 3, final 1) | 12 | 0.4 to 0.8 | 5 to 10 |
| T6 three variants (development 3, final 1 on `repeated`) | 10 | 0.4 to 0.8 | 4 to 8 |
| T7, T8 (development 2, final 1) | 6 | 1.5 to 3 | 9 to 18 |
| A pilot run of T1 before the rest, to measure the real cost | 1 | 0.3 to 0.6 | 0.5 |
| **Total** | 37 | | **about EUR 21 to 42** |

The upper end is near the ceiling, so the recording has fixed rules, stated
before it starts: `MeteredClient` with the ceiling EUR 50 and this
capstone's own spend ledger; the pilot first; if the pilot costs more than
1.5 times its estimate, the development repeats drop from 3 to 2, then T7
and T8 to one development run, in this order, before anything else; the
sealed final runs keep EUR 12 reserved and run even when development
stopped early. What was recorded at a stop is kept and reported with the
stop.

## The page AE7 (part 2)

A lesson in `agents-llm`, kind `product capstone` (ADR 022 decision 3):
the product brief, the scientific acceptance criteria, the outcomes AE1 to
AE6 each product feature exercises (metrics: AE1; tasks and withheld cases:
AE2; baselines: AE3; evaluator-computed scores, freeze, sealed final: AE4;
repeats, perturbations, failures: AE5; regression detection: AE6), the
reference workflow executed on replay through the verified display forms,
the run command and the starter in the last section, the manual and the
guided routes, and the operating limits: "an educational evaluation
instrument for agents on a small public task set, not a benchmark of record
and not a leaderboard; one candidate, few repeats, wide intervals; public
tasks may be known to a model". The page shows the candidate's results only
from the committed traces, with their mode, and states that the default
candidate's earlier traces were placeholders.

## `products/testbench/`

Part 1: README (what it is, the run command, the modes), examples/ (the
default candidate's configuration, the sealed split's configuration, an
evaluation configuration), fixtures/ (the placeholders, the regression
test's two versions). Part 2: the brief and criteria in README, WORKFLOW.md,
RUBRIC.md, ROUTES.md, the live traces, starter/ with a `pending` pin: the
learner's own candidate adapter (one marked place), and tests that run the
evaluator on the placeholder in replay.

### Part 1 as built (2026-12-05)

Execution details that part 1 settled, within the decisions above:

- **The regression versions are written by the test**, not committed:
  version 2 (the defect on T6) and version 1 at other noise seeds are
  written by the scripted placeholder into a temporary directory and
  evaluated there; `products/testbench/fixtures/` holds only the default
  candidate's 36 placeholder traces (development repeats 3, 3, 3, 3, 3, 3,
  3, 3, 2, 2 and one sealed run per task with a final).
- **T7 is the frequency response alone** (tool `measure_point`, budget 20),
  T8 the LED pair (`measure_amplitude`, budget 20), both defined in
  `pbc.products.testbench.tasks`; the physics lab is unchanged. T8's
  sealed instance is a drawn LED pair (saturation current, ideality) behind
  the declared resistor, put below the guard with `wrap_driver`; its check
  against the pair is `nonlinear.check_against_model`, recomputed from the
  raw samples.
- **T4's sealed instance** is a central-force world drawn as AE2's drawn
  world is (`drawn_world`), with its own seed; T3's a drawn gravity and
  drawn held-out launches.
- **One more class**, "not recorded", for a trace a stop at the ceiling
  left unwritten (status `missing`): reported, never dropped.
- **The questions have no pass rule**: their score is the share of answers
  correct, beside the floor and exact chance; no pass mark was invented.
- **Tokens and EUR** come from a metering file the evaluation names
  (`[evaluation] metering`), written by `record`. The live recording has
  its own evaluation file, `products/testbench/examples/evaluation-live.toml`
  (review 02, MIN1; the owner's decision of 2026-12-05): prefix `live`. As
  shipped in part 1 it wrote the traces to the directory live of the
  product and the metering file beside it; part 2 moved both unchanged
  into `products/testbench/fixtures/` and pointed the file there (review
  03, MIN1, deferred to Issue #673; "Part 2 as built").
- The command line is `evaluate --evaluation <file> [--tasks ...]`, the
  repeats being part of the evaluation's file.
- **The freeze is recorded when it is made** (review 01, M2): the command
  `freeze` writes the candidate's identity and the sha256 of every
  development trace into the metering file, between the development and
  the sealed runs; `record --split sealed` needs it, the frozen digest kept
  there, an unchanged candidate and unchanged development traces, and
  writes the frozen digest into the run's metering and spend-ledger
  entries; the evaluator checks the same binding and marks a final that is
  not bound `invalid` (the column Freeze of the report).

### Part 2 as built (2026-12-07)

Execution details that part 2 settled, within the decisions above:

- **The live evaluation** was recorded by the supervisor on 2026-12-07
  (28 development runs, the freeze, 8 sealed runs; EUR 3.48 metered; the
  account in `products/testbench/README.md`). Its traces and its metering
  file are committed in `products/testbench/fixtures/` with the prefix
  `live`, moved unchanged from where the recording wrote them.
- **The metering file** is committed beside the traces under the
  amendment of ADR 022 decision 8 of 2026-12-07 (the owner's option a on
  Issue #673): one `<prefix>-metering.json` per product, a JSON object of
  `runs` and `freeze`, every run a trace beside it; the committed-artifact
  check admits it on these conditions and nothing else changed in the
  check or the ADR.
- **The page** is `site/lessons/agents-llm/28-scientific-agent-testbench/`,
  order 28, course mechanics, methods `simulation` (as SA9 and RR8: the
  build replays recorded runs and never offers a live run, so no `LIVE`),
  its experiment `pbc.mechanics.experiments.scientific_agent_testbench`.
  F148's page MD10 (pull request #687) keeps order 27: the owner's
  decision of 2026-12-07 gives AE7 order 28. The page shows one figure (per task, with the sealed
  final) and the report's tables; the product's own four figures stay in
  its HTML report. Its regression section evaluates the scripted versions
  on three units only (questions-text, discovery-projectile,
  spring-repeated), to keep the page's render within its budget.
- **The starter** runs its candidate on `discovery-projectile` (the
  fastest experiment task to evaluate); its worked example is a policy
  written by hand, recorded as a scripted placeholder.

### The follow-up after part 2 (2026-12-09)

The owner's decision of 2026-12-09 on the Issue: one small pull request
with two changes.

- **The pin bump.** `products/testbench/starter/pyproject.toml` names
  `rev = "3d9596388cc2a7bd017f4cf8643a94e40e58c2bc"`, the commit of part 2
  on `main` (pull request 688). This ends the named `pending` skip of the
  `starters` check. The starter's README and `docs/products.md` say the
  pin. The page AE7 names no pin and does not change.
- **The render time of AE7.** The CI run of `main` on `3d95963` rendered
  the page in 66.86 s against the 60 s limit. Measured locally, the
  experiment took 26 s, about 14.5 s of it in the baselines: per
  discovery instance, grid probing and ten random seeds, each with
  least-squares fits for the score and its efficiency curve; per lab
  instance, three scripted campaigns. They come from
  `pbc.products.testbench.tasks`, which is part of the frozen candidate's
  code digest (`candidate.CODE_FILES`). Changing it would leave the eight
  sealed finals not bound to the recorded freeze, so it is not changed.
  The repair: the page's experiment computes them in worker processes
  while the evaluation replays the candidate's runs (`BaselinesAhead`).
  The workers are forked from one server that imported the evaluator
  once. The product only names the computations (`evaluate.baseline_jobs`,
  `evaluate.baseline_job`) and imports no process module, as the products
  boundary test requires. The two scripted versions of the regression
  section skip the report nothing reads (`evaluate(...,
  with_report=False)`). Every value is computed by the same code from the
  same instance. The exports of the live evaluation and of both versions,
  and the page's `results.json` and figure, were compared before and
  after the change and are identical. Two tests compare an evaluation
  with baselines computed beforehand, one in the same process and one in
  workers, with one computed one after the other. The limit, the budget,
  and the test are unchanged.

### The final pin (2026-12-09)

The owner's decision of 2026-12-09 after pull request 703 merged: the pin
names a commit of `main` on which CI passed in full. The pin of the
follow-up, `3d95963`, was the commit whose CI run failed on AE7's render
time, and was temporary. This change sets
`rev = "094f0c11e8d004a11427a3794f9ece7ed6e09aad"`, the commit of pull
request 703 on `main`; CI run 48298278357 on it passed every job, AE7's
render-time test included. It changes the pin and the documents that name
it, nothing else.

## Acceptance criteria and where they are cleared

| Criterion | Gate | Part |
|---|---|---|
| 1. As F145's 1 (fresh clone, no hardware, no model account) | implementation | 2 |
| 1. As F145's 3 (invalid attempts detected, repeats recorded, export with raw records, report, evidence with modes) | implementation | 1 (placeholders), 2 (live) |
| 1. As F145's 4 (CI from the product's fixtures; the starter's tests; the `pending` skip named) | implementation; `pr_ci` | 1, 2 |
| 1. As F145's 5 (the page, outcomes per feature, limits) | implementation | 2 |
| 1. As F145's 6 (the verification run last) | implementation; `pr_ci` | each part |
| 2. Per-task results, baselines, uncertainty, cost, failures; never one aggregate; scores evaluator-computed | implementation | 1 (structure and test), 2 (on the model's runs) |
| 3. A regression between two versions detected from the records, by a test | implementation | 1 |

## Out of scope

A public leaderboard; a hosted service; evaluating any agent other than the
default candidate; new task families; a statistical test between candidate
and baselines; changes to AE1 to AE6, their modules, or their fixtures; any
change to the physics lab, the discovery lab, the research workspace, their
registrations, results, or pages; hardware.

## The owner's decisions (2026-12-04)

The owner answered Q1 to Q8 on 2026-12-04 (Issue #667). These are decided;
an implementing session applies them as written and reinterprets none. A
case they do not cover is a question for the owner, not a choice of the
session.

| # | Subject | Decided |
|---|---|---|
| Q1 | The candidate on the tasks of F149 and F150 | **a.** One candidate: the route's configuration (provider client, model, harness, budget rules, metering), given each task's own tools; on T7 and T8 the route itself, unchanged. **What is evaluated is the full agent configuration, not the model alone**, and every report says so. The candidate's digest covers the task-specific prompts and the tools (allowlist) of every task, and they are recorded with each run. |
| Q2 | The task set and the sealed split | **a.** T1 to T8, with sealed new instances (seeds, settings) of the existing families; the prior-knowledge condition of T3 and T4 is `none`. |
| Q3 | The second comparison where the repository has no random baseline | **a.** The question tasks get the fixed rule, labelled a floor. The lab tasks get the scripted route at another noise seed, **presented as an additional reference run, not as an independent method** and not as a random baseline. |
| Q4 | B-6, the diagram tasks | **F.** In full, live with pictures. **The conditions of T1 and T2 are kept as equal as possible** (the same questions, order, prompt wording apart from the pictures, model settings, limits, and number of repeats), so that a difference can be read as the pictures' effect. Every remaining difference is listed in the report. |
| Q5 | Where the sealed evaluation's results live | **a.** Only the traces, as replay fixtures; every number regenerated by the build. ADR 022 unchanged. |
| Q6 | The lessons' recorded runs | **a.** Read in place, never copied, declared in a digest-inputs.toml, shown only in a separate "earlier recorded runs" section. |
| Q7 | The candidate's model in the live evaluation | **claude-opus-5-5** through the Anthropic API. |
| Q8 | Who records, and when | **The supervisor session**, with the owner's key, on the owner's go on the Issue, after part 1 merges and while no registered computation runs. |

Further decisions of the same date, binding on every part:

- **The evaluation configuration is fixed before the live evaluation.** The
  candidate's configuration, the task set, the sealed instances, the
  repeats, and the cut order are committed and their digest recorded before
  the first live call.
- **The sealed results are not used to improve the candidate afterwards.**
  No prompt, tool, setting, or task changes after a sealed result is seen;
  a later change is a new candidate version with its own digest, and it is
  not re-run on the sealed instances within this feature.
- **The hard budget of EUR 50 holds.** Every failure and every incomplete
  run is reported, with its class and its cost; none is dropped or re-run
  silently.
- **No extension of the scope, no further task families, and no composite
  overall score.**
