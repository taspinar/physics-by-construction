# The Scientific Agent Testbench

The product of the capstone AE7 (F151, Issue #667): an evaluation
instrument for agents on a small public task set. It runs a candidate on
existing task families, scores every run itself, puts non-agent baselines
beside the candidate on every task, reports the uncertainty of few repeats,
classifies the failures, runs one sealed final evaluation of the frozen
candidate, and finds a regression between two versions of a candidate from
the records.

**Part 1 of the Issue.** This is the product with its fixtures and tests.
The traces under `fixtures/` were written by a scripted policy, **not a
model**: every trace says "placeholder: scripted policy, not a model", and
every report says that no model has been evaluated. The live evaluation of
the default candidate, the capstone page, the remaining learner documents,
and the starter follow in part 2.

**What it is not.** Not a benchmark of record and not a leaderboard: one
candidate, a public task set a model may know, few repeats, wide
intervals, and no test of a difference between the candidate and a
baseline. **What is evaluated is the full agent configuration, not the
model alone.** No report shows a score combined over tasks.

## Run it

    uv run --locked python -m pbc.products.testbench tasks
    uv run --locked python -m pbc.products.testbench evaluate --out testbench-run

`evaluate` replays the committed traces through the ADR 004 harness,
recomputes every score, computes the baselines, and writes the export to
`testbench-run/`: `report.html` (static, opens from disk, no script),
`report.md` with the figures, `run.json`, `attempts.csv`, `scores.csv`,
`evidence.json` with one ledger of `pbc.evidence` per task under
`evidence/`, what the candidate is frozen by (`candidate/`), and every
attempt's calls with the recomputed results (and the raw samples of a lab
run) under `attempts/`. No recorded tool result of a trace is exported.
`--tasks` evaluates some tasks only; `--no-earlier` leaves out the lessons'
earlier recorded runs.

    uv run --locked python -m pbc.products.testbench placeholders --out v1-other --seed 1
    uv run --locked python -m pbc.products.testbench compare testbench-run other-run --out regression

`compare` reads two exports of the same candidate and writes
`regression.md`, `regression.json`, and `fig-regression.svg`; it refuses
two evaluations under different evaluator or protocol versions, or of
different candidates. `report <export>` writes the report again from its
`run.json`.

## The task set

Every task is an existing family, its truth and its scorer the code that
already computes them; the testbench adds an adapter per family.

| Task | Unit | Kind | Tools | Family |
|---|---|---|---|---|
| T1 | `questions-text` | conceptual | `answer` | AE2's nine questions, the pictures described only |
| T2 | `questions-pictures` | diagram interpretation | `answer` | the same questions with the two verified pictures |
| T3 | `discovery-projectile` | executable experiment | `measure`, `submit` | the benchmark's projectile, condition `none` |
| T4 | `discovery-central-force` | executable experiment | `measure`, `submit` | the benchmark's black-box central force, condition `none` |
| T5 | `drawn-world` | executable experiment | `measure`, `submit` | AE2's drawn world |
| T6 | `spring-repeated`, `spring-noisier`, `spring-failing` | executable experiment | `measure`, `submit` | AE5's variants of D2's spring |
| T7 | `lab-frequency-response` | executable experiment | `measure_point` | F145's frequency response, simulated |
| T8 | `lab-led-pair` | executable experiment | `measure_amplitude` | F145's LED pair, simulated |

The baselines: on the questions a fixed rule (the first option, the middle
of a range: a floor, not a method) and uniform guessing with its exact
distribution; on T3 to T6 the grid with least squares and random selection
with least squares over ten seeds; on T7 and T8 the physics lab's scripted
route, with an **additional reference run** of the same route at another
noise seed (not a random baseline, not an independent method) and the
physics lab's adaptive policy beside them.

## The candidate

`examples/candidate.toml` names the default candidate, the Autonomous
Physics Lab's agent route (`physics-lab-agent-route`, version 1): on T7 and
T8 the route itself, on T1 to T6 the route's configuration given each
task's own prompt and tools. Its digest covers that file, its interface on
every task (the prompts, the tools' specifications, the pictures, the step
limit), and the code of the client and the harness. A supplied agent is
another configuration with its own client; this feature evaluates none.

## The sealed split

`examples/sealed-split.toml` fixes the seeds of the sealed instances: new
draws of the same families (a projectile world, two central-force worlds,
AE4's later times of the spring, an RLC circuit, an LED pair). The run
record of every task holds its digest before the first development
attempt. The candidate is frozen by its digest after development; each
sealed instance is replayed and scored once. The questions have no sealed
variant: their key is public code, and their final run is sealed in
procedure only. The seeds are public in the repository: withheld from the
candidate's tools, not secret.

## The live evaluation

Recorded by the owner or the supervisor session with a key, never by the
build, a check, CI, or an implementer session; the provider is imported
only by the command line's `record`.

The live recording has its own evaluation file,
`examples/evaluation-live.toml`, recorded from the merged commit of part 1.
It keeps the candidate, the sealed split, the repeats, and the
`[recording]` rules of `examples/evaluation.toml`, and differs from it in
three lines only: the prefix `live`, the fixtures directory live (beside
fixtures, so that no live trace is named or written where the 36
placeholder traces are), and under `[evaluation]` the metering file
live-metering.json beside it. The placeholders' file is not for the live
recording: `record` would refuse its first run ("exists: a recorded run is
never re-run silently") and `freeze` would refuse because the placeholder
sealed traces exist. Every command of the live evaluation names the live
file with `--evaluation`, and `--metering` is the same file as its
`[evaluation]` `metering`: the evaluator reads the cost and the freeze from
there only, and marks a sealed final it cannot bind to the freeze
`invalid`. Run from the repository's root:

    uv run --locked --extra anthropic python -m pbc.products.testbench record \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/live-metering.json \
        --provider anthropic --split development \
        --price-in <EUR per Mtok> --price-out <EUR per Mtok> \
        --spend-ledger <file outside the repository>

The rules of `[recording]` hold: the ceiling of EUR 50, EUR 12 kept for
the sealed runs, the pilot first, and the cut order. After the development
runs, the freeze is recorded in the metering file:

    uv run --locked python -m pbc.products.testbench freeze \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/live-metering.json

A sealed run is recorded only after it, with `--frozen-digest` equal to the
digest recorded under `freeze` in that file, while the candidate and the
development traces are those the freeze recorded:

    uv run --locked --extra anthropic python -m pbc.products.testbench record \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/live-metering.json \
        --provider anthropic --split sealed --frozen-digest <the digest> \
        --price-in <EUR per Mtok> --price-out <EUR per Mtok> \
        --spend-ledger <file outside the repository>

Its metering entry carries the frozen digest, and the evaluator marks a
final that is not bound to the freeze `invalid`. No trace is overwritten. A
provider's error and a stop at the ceiling end the run, which is saved and
reported with its class. The live traces and the metering file stay where
they were written; part 2 commits them, and the evaluation of the live runs
is `evaluate --evaluation products/testbench/examples/evaluation-live.toml`.

## Limitations of part 1

- Every trace is a scripted placeholder: the numbers show the evaluator
  working, not a candidate's ability.
- Tokens and EUR are "not recorded" until the live evaluation's metering.
- The last digits of a recomputed number depend on the platform (the
  system's sine differs between macOS arm64 and Linux x86-64 at some
  arguments): the traces replay within a stated tolerance, the reported
  scores and verdicts are the same, and the baselines, fitted again on every
  run, can differ in their unreported digits. One point of a baseline's
  sample-efficiency curve at its fewest probes is a fit that can land in
  another minimum (the export's `run.json`, not the report).
- The lessons' earlier recorded runs (Claude Code sessions of other agent
  configurations) are shown in their own section, never as the candidate's.
