# The reference workflow

The steps a learner takes to install the Scientific Agent Testbench and
evaluate its default candidate from the committed traces, with no model
account, no key, and no network after the install: the task set, the
evaluation of the live runs recorded on 2026-12-07, the report, the
scripted placeholder beside it, and a regression between two versions. The
capstone page AE7 runs the same evaluation in its experiment
(`src/pbc/mechanics/experiments/scientific_agent_testbench.py`). Every
command is run from the root of a clone of the repository.

Prerequisites: `git` and `uv` (`docs/development.md`, "One-time setup",
has the installer). Nothing else: no key in the environment, no device.

## 1. Install

```bash
git clone https://github.com/taspinar/physics-by-construction.git
cd physics-by-construction
uv sync --locked --no-dev
```

No optional group is needed for any step here.

## 2. The task set

```bash
uv run --locked --no-dev python -m pbc.products.testbench tasks
```

prints the ten task units of the eight tasks with their kind, tools,
budget, and what each withholds from the candidate.

## 3. The live evaluation, replayed

```bash
uv run --locked --no-dev python -m pbc.products.testbench evaluate \
    --evaluation products/testbench/examples/evaluation-live.toml \
    --out testbench-live
```

replays the 36 committed runs of the default candidate
(`products/testbench/fixtures/live-*.json`) through the harness, runs every
tool call again, recomputes every score, computes the baselines, reads the
tokens, the cost, and the freeze from `fixtures/live-metering.json`, and
writes the export to `testbench-live/`. What to read, in this order:

- `report.html` (static; open it in a browser, no server, no script) or
  `report.md`: the per-task table of the development runs, each row with
  its two comparisons, interval, cost, and failures; no row combines tasks;
- the sealed final evaluation: one run per task, its column Freeze saying
  whether the run is bound to the freeze recorded before it;
- "What the candidate could reach": what each task withholds, and that the
  tasks are public;
- "T1 and T2: the conditions": what is the same and every remaining
  difference between the questions with and without the pictures;
- "The candidate's own words (unverified)": what the model said about its
  results, which no score uses;
- the earlier recorded runs of the lessons, scored by the same evaluator,
  never the candidate's;
- `run.json`, `attempts.csv`, `scores.csv`, `evidence.json`, and
  `attempts/` with every call's recomputed result.

## 4. The scripted placeholder

```bash
uv run --locked --no-dev python -m pbc.products.testbench evaluate --out testbench-placeholder
```

evaluates the 36 traces a scripted policy wrote
(`fixtures/placeholder-*.json`). Every row and the report's banner say that
no model was evaluated: the numbers show the evaluator working, not a
candidate's ability.

## 5. A regression between two versions

`compare` reads two exports of two versions of one candidate under the
same evaluator and protocol versions, and writes `regression.md`,
`regression.json`, and `fig-regression.svg`:

```bash
uv run --locked --no-dev python -m pbc.products.testbench compare \
    <export of version 1> <export of version 2> --out regression
```

It refuses two evaluations of different candidates or under different
evaluator or protocol versions. The page's experiment (`versions`) writes
version 2 of the scripted placeholder, with one deliberate defect on the
spring, beside version 1 and compares them; `placeholders --defect --out
<directory>` writes those traces from the command line.

## 6. The report again

```bash
uv run --locked --no-dev python -m pbc.products.testbench report testbench-live
```

writes `report.md` and `report.html` again from the export's `run.json`.

## 7. Your own candidate

The starter, `products/testbench/starter/`, with its `README.md`: one
marked place, your candidate's client, and tests that record its runs
through the harness, offline, and evaluate them. The routes to the work
are in `ROUTES.md`.

## Optional: a live recording of your own

`record` and `freeze` record a model through a provider's API with a key,
metered under a spend ceiling (`README.md`, "The live evaluation"). They
need an evaluation file of your own, with its own trace prefix and metering
file (`README.md`, "A recording of your own"): on the published one they
refuse to run. They
are for the owner or a learner's own account, never for the build, a
check, or CI; a recording of your own stays on your machine.
