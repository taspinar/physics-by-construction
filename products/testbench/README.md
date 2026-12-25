# The Scientific Agent Testbench

The product of the capstone AE7 (F151, Issue #667): an evaluation
instrument for agents on a small public task set. It runs a candidate on
existing task families, scores every run itself, puts non-agent baselines
beside the candidate on every task, reports the uncertainty of few repeats,
classifies the failures, runs one sealed final evaluation of the frozen
candidate, and finds a regression between two versions of a candidate from
the records.

**What is committed.** Two sets of traces in `fixtures/`, each replayed by
the build and never recorded by it. The 36 runs of the **live evaluation**
(`live-*.json`) are the default candidate's: the model `claude-opus-5-5`
through the physics lab's agent route, recorded once on 2026-12-07 by the
supervisor session, with their metering file `fixtures/live-metering.json` (tokens,
EUR, and the freeze). The 36 traces of the **scripted placeholder**
(`placeholder-*.json`) were written by a scripted policy, **not a model**:
every trace and every report of them says "placeholder: scripted policy,
not a model". The capstone page AE7 shows the live evaluation; the learner
material is `WORKFLOW.md`, `RUBRIC.md`, `ROUTES.md`, and the starter.

**What it is not.** Not a benchmark of record and not a leaderboard: one
candidate, a public task set a model may know, few repeats, wide
intervals, and no test of a difference between the candidate and a
baseline. **What is evaluated is the full agent configuration, not the
model alone.** No report shows a score combined over tasks.

## The brief

An evaluation instrument for agents that a learner runs on their own
machine: it evaluates a supplied agent configuration on conceptual,
picture, and experiment tasks of this path, beside non-agent comparisons,
and reports what the records show per task, with the uncertainty of few
repeats, the cost, and the failures, and one sealed final evaluation of the
frozen candidate.

## The scientific acceptance criteria

1. **Per task, never one number.** Every report shows per-task results with
   both comparisons, an interval, the cost, and the failures; no line, row,
   or figure combines the scores of different tasks.
2. **Scores are the evaluator's.** Every score is recomputed from the
   replayed run; the candidate's claims are shown apart, unverified.
3. **Invalid attempts detected.** A replay mismatch, a missing trace, and a
   sealed run not bound to the freeze are reported as such, never scored.
4. **The sealed run after a recorded freeze.** The freeze is written
   between the development and the sealed runs, and every final run is
   checked against it.
5. **A regression found from the records.** Two versions of a candidate are
   compared per task, and a comparison that is not meaningful is refused.
6. **Offline after the recording.** The evaluation, the report, and the
   tests run from the committed traces without a provider, a key, or a
   device.

## Run it

    uv run --locked python -m pbc.products.testbench tasks
    uv run --locked python -m pbc.products.testbench evaluate \
        --evaluation products/testbench/examples/evaluation-live.toml --out testbench-live
    uv run --locked python -m pbc.products.testbench evaluate --out testbench-run

`evaluate` replays the committed traces (with `evaluation-live.toml` the
live evaluation, by default the scripted placeholder) through the ADR 004
harness,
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
`examples/evaluation-live.toml`. It keeps the candidate, the sealed split,
the repeats, and the `[recording]` rules of `examples/evaluation.toml`, and
differs from it in two lines only: the prefix `live`, so that no live trace
is named like a placeholder, and under `[evaluation]` the metering file
`fixtures/live-metering.json`. The traces are in `fixtures/`, the product's
one replay location, and the metering file beside them (ADR 022 decision 8,
the amendment of 2026-12-07). Every command of the live evaluation names
the live file with `--evaluation`, and `--metering` is the same file as its
`[evaluation]` `metering`: the evaluator reads the cost and the freeze from
there only, and marks a sealed final it cannot bind to the freeze
`invalid`. Run from the repository's root:

    uv run --locked --extra anthropic python -m pbc.products.testbench record \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/fixtures/live-metering.json \
        --provider anthropic --split development \
        --price-in <EUR per Mtok> --price-out <EUR per Mtok> \
        --spend-ledger <file outside the repository>

The rules of `[recording]` hold: the ceiling of EUR 50, EUR 12 kept for
the sealed runs, the pilot first, and the cut order. After the development
runs, the freeze is recorded in the metering file:

    uv run --locked python -m pbc.products.testbench freeze \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/fixtures/live-metering.json

A sealed run is recorded only after it, with `--frozen-digest` equal to the
digest recorded under `freeze` in that file, while the candidate and the
development traces are those the freeze recorded:

    uv run --locked --extra anthropic python -m pbc.products.testbench record \
        --evaluation products/testbench/examples/evaluation-live.toml \
        --metering products/testbench/fixtures/live-metering.json \
        --provider anthropic --split sealed --frozen-digest <the digest> \
        --price-in <EUR per Mtok> --price-out <EUR per Mtok> \
        --spend-ledger <file outside the repository>

Its metering entry carries the frozen digest. No trace is overwritten: with
the live traces committed, `record` and `freeze` refuse to run again on this
file. A provider's error and a stop at the ceiling end the run, which is
saved and reported with its class.

### A recording of your own

The recording above is closed, so its commands refuse to run as written. A
recording of your own needs its own evaluation file, with its own trace
prefix and its own metering file:

1. Copy `examples/evaluation-live.toml` to a new file beside it, such as
   `examples/evaluation-own.toml`. Its paths are relative to the file, so a
   copy in the same directory finds the candidate and the sealed split.
2. In the copy, set `prefix` to a name of your own, such as `own`, and
   `metering` to a file that does not exist yet, such as
   `../fixtures/own-metering.json`. Your traces are then named
   `own-*.json`, and no trace of the closed recording is in their way.
3. Give both files to every `record` and `freeze` command above in place of
   the live ones: `--evaluation products/testbench/examples/evaluation-own.toml`
   and `--metering products/testbench/fixtures/own-metering.json`. The
   order stays the same: development, `freeze`, and then the sealed runs
   with the digest that your own freeze recorded.
4. Name the same evaluation file to `evaluate`, with `--evaluation`.

The calls are paid from your own account, under the ceiling of the copied
`[recording]` table. The file, the traces, and the metering stay on your
machine; they are not part of the published evaluation.

### The recording of 2026-12-07, as it happened

- **What was recorded.** The supervisor session, from the merged commit of
  part 1 with `examples/evaluation-live.toml` as shipped, recorded 28
  development runs, then the freeze (candidate digest `b44a12c369aa…`),
  then 8 sealed runs with `--frozen-digest`. No provider error and no stop.
  The model was `claude-opus-5-5` through the Anthropic API.
- **Prices.** EUR 4 and EUR 20 per million input and output tokens: the
  provider's list prices in USD on the day, taken at 1 USD = 1 EUR. The ECB
  reference rate of 2026-12-04 was 1.0801 USD per euro, so the metered cost
  (EUR 3.48 in all) is an upper bound.
- **A first attempt set aside.** A first attempt met an empty credit
  balance: three development runs of `questions-text` were saved with a
  provider error and no model call. On the owner's decision (2026-12-07)
  they were set aside outside the repository and recorded again; the
  recorder's spend ledger, outside the repository, keeps their three
  entries of EUR 0.
- **The pilot.** The pilot was the first run of `questions-text`, at EUR
  0.084 against the plan's estimate of EUR 0.3 to 0.6 for such a run, under
  1.5 times its estimate, so nothing was cut. The command has no single-run
  pilot: runs 2 and 3 of that task ran before the pilot was assessed.
- **Where the files were written.** The recording wrote the traces to
  the directory live of the product and the metering file beside it; part 2
  moved both unchanged into `fixtures/` (the freeze binds the traces by
  name and SHA-256, not by path).

## Limitations

- **One candidate, few repeats, public tasks.** Two or three development
  runs and one sealed run per task; every interval is wide, no difference
  between the candidate and a comparison is tested, and a model may have
  seen the public problems before.
- **The whole configuration.** The results are those of the candidate's
  configuration (client, harness, prompts, tools), not of the model alone.
- The scripted placeholder's numbers show the evaluator working, not a
  candidate's ability.
- The last digits of a recomputed number depend on the platform (the
  system's sine differs between macOS arm64 and Linux x86-64 at some
  arguments): the traces replay within a stated tolerance, the reported
  scores and verdicts are the same, and the baselines, fitted again on every
  run, can differ in their unreported digits. One point of a baseline's
  sample-efficiency curve at its fewest probes is a fit that can land in
  another minimum (the export's `run.json`, not the report).
- The lessons' earlier recorded runs (Claude Code sessions of other agent
  configurations) are shown in their own section, never as the candidate's.
- The harness refused some of the live candidate's tool calls; the records
  show which calls and that each run continued, not why the model made
  them.
