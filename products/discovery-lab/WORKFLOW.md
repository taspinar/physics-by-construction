# The reference workflow

The steps a learner takes to install the System Discovery Lab and run it
end to end, with no bench, no model account, and no network after the
install: one session from an example with its export, the underdetermined
case and the internal node that decides it, the replay of the scripted
placeholder, the registered commands into a results directory of your
own, and the starter. The capstone page MD10 runs the same product in its
experiment (`src/pbc/electromagnetism/experiments/system_discovery_lab.py`),
one session of each kind, and reads the committed results. Every command
is run from the root of a clone of the repository.

Prerequisites: `git` and `uv` (`docs/development.md`, "One-time setup",
has the installer). Nothing else: no key in the environment, no device.

## 1. Install

```bash
git clone https://github.com/taspinar/physics-by-construction.git
cd physics-by-construction
uv sync --locked --no-dev
```

No optional group is needed for any step here.

## 2. A decided session and its export

```bash
uv run --locked --no-dev python -m pbc.products.discovery_lab discover \
    products/discovery-lab/examples/c2a-transfer-f2.toml --out c2a
```

About three seconds. The box holds a series RLC circuit read at its
transfer port; the candidates are the RC low-pass (F1) and the series RLC
circuit (F2); the strategy is the adaptive one (S3). It prints
`C2a, seed 1: decided (F2)` and writes the export `c2a/`:

- `raw.csv`: every capture's samples, as the simulated bench returned them;
- `development.json`: the readings, the candidate's tool calls with their
  results (the trace), and every look of the rule;
- `candidate-F2.json`: the frozen candidate, written before the evaluator's
  bench existed;
- `withheld.json`: the withheld measurements and their scores;
- `run.json`, `evidence.json`: the execution mode of every segment and the
  evidence ledger with the freeze;
- `report.md` with `fig-candidates.svg` and `fig-withheld.svg`, and
  `view.html`, a static page (open it in a browser: no server, no
  JavaScript).

What to read: in `report.md`, the last look (each candidate's chi-square,
its p-value, and whether it is accepted and in contention), the outcome,
the frozen candidate's identified parameters and those its port does not
identify, the withheld scores against their limits, and the line that no
withheld setting was probed. Every look of the rule, with its rejections
and the reasons a candidate was not accepted, is in `development.json`.

## 3. Two networks that the terminal cannot tell apart

```bash
uv run --locked --no-dev python -m pbc.products.discovery_lab discover \
    products/discovery-lab/examples/u1.toml --out u1
uv run --locked --no-dev python -m pbc.products.discovery_lab discover \
    products/discovery-lab/examples/c1-two-node.toml --out c1
```

`U1` ends `not distinguishable by the allowed measurements` with the tie
group F5a and F5b, and both are frozen and scored; its report gives the
structural measure of the pair against its limit. `C1` reads the internal
node as well and decides F5a. Every example of `examples/` is one
registered run at one seed; change the seed in a copy of the file to see
another session of the same run.

## 4. The agent route: the replay of a placeholder

```bash
uv run --locked --no-dev python -m pbc.products.discovery_lab replay --out placeholder
```

It re-executes the calls of `fixtures/placeholder-u1-seed-1.json` against
the seeded bench through the same tool and rule, and fails if a result
differs. The fixture is a **scripted placeholder**, a policy equal to the
fixed strategy S1, not a model run; no model's selection is compared with
anything.

## 5. The registered commands, into a directory of your own

The registered results are committed in `results/registered/`,
`results/registered-2a/`, and `results/registered-2b/`, each with a
`manifest.yaml` naming the SHA-256 of every file. Never write into them;
pass `--results` with a directory of your own:

```bash
uv run --locked --no-dev python -m pbc.products.discovery_lab calibrate --results mine
uv run --locked --no-dev python -m pbc.products.discovery_lab controls --results mine --only U1 C2a
uv run --locked --no-dev python -m pbc.products.discovery_lab thermal-calibrate --results mine
```

The calibration comes first, because every run that uses a threshold reads
it. The full calibration, controls, and comparison take minutes to an hour
on a laptop (the product's `README.md`, "Run it"); `--only` runs some of
the controls. The recorded track and the thermal scenarios follow their own
calibrations, in the order of the `README.md`, "Parts 2a and 2b". On
another processor the sessions of the runs with the coupled resonators can
differ from the committed ones (the `README.md`, "Limitations of the
registered results of part 1").

## 6. The starter

```bash
cd products/discovery-lab/starter
PYTHONPATH=. uv run --locked --project ../../.. python -m pytest -c pyproject.toml
```

Ten tests pass on the worked example. `starter/README.md` says how to copy
it and where your work goes; `ROUTES.md` gives the routes.
