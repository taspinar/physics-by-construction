# The reference workflow

The steps a learner takes to install the Scientific Research Workspace and
run both tracks end to end, with no bench, no model account, and no
network after the install: the reproduction of the COBE FIRAS spectrum
fit, and the coil-loss question with the registered follow-up applied to
the owner's bench session of 2026-11-28. The capstone page RR8 runs the
same steps in its experiment
(`src/pbc/electromagnetism/experiments/scientific_research_workspace.py`).
Every command is run from the root of a clone of the repository.

Prerequisites: `git` and `uv` (`docs/development.md`, "One-time setup",
has the installer). Nothing else: no key in the environment, no device.

## 1. Install

```bash
git clone https://github.com/taspinar/physics-by-construction.git
cd physics-by-construction
uv sync --locked --no-dev
```

No optional group is needed for any step here.

## 2. The reproduction track

```bash
uv run --locked --no-dev python -m pbc.products.research_workspace run \
    --example products/research-workspace/examples/firas --project firas
uv run --locked --no-dev python -m pbc.products.research_workspace verify --project firas
```

`run` writes the project directory `firas/` with `report.md` and
`view.html` (a static page; open it in a browser, no server, no
JavaScript). `verify` checks every chain and digest and prints the
problems it finds; on a fresh run it finds none. What to read:

- `report.md`, its first lines: the claims counted by evidence status, and
  the sentence that a report is a summary of records, not a proof;
- the questions considered and the decision on each, the run graph with
  the branch decisions and the failed branch `b6`, the positive control,
  and the typed rows of the reproduction;
- the open finding `review-covariance-weighting`: it asks for a fit with
  the paper's covariance between frequencies, so no revision of the words
  resolves it.

## 3. The review and a decision (reproduction track)

```bash
uv run --locked --no-dev python -m pbc.products.research_workspace review --project firas
uv run --locked --no-dev python -m pbc.products.research_workspace decide --project firas \
    --subject b2 --decision stop --reason "adding y lowers chi-square by less than 4" \
    --revisit "a fit with the frequency covariance"
```

`review` replays the agent reviewer from its fixture,
`fixtures/reproduction-reviewer.json`, a **placeholder** written by a
scripted policy, not by a model; a finding it proposes is accepted only
through its recomputed check. `decide` appends the human's decision to the
project's log and writes the view again.

## 4. The original track, before the bench session

```bash
uv run --locked --no-dev python -m pbc.products.research_workspace run \
    --example products/research-workspace/examples/coil-loss --project coil
```

About ten seconds. The registration is the frozen text
(`examples/coil-loss/registration.md`, its digest in `freeze.toml`); the
run holds the exploratory analysis of the pilot's sweeps, the simulated
positive controls under each explanation, the boundary cases of every
threshold, and the follow-up as `not evaluated`.

## 5. The original track with the owner's bench session

The repository's part of the dataset `ad3-rlc-coil-followup` holds the
session in the form the workspace reads. Copy it beside the example:

```bash
cp -R products/research-workspace/examples/coil-loss coil-example
mkdir coil-example/session
S=data/samples/ad3-rlc-coil-followup/exports/2026-11-28-coil-loss
cp $S/session.toml $S/readings.toml coil-example/session/
cp -R $S/M0 $S/M0-repeat $S/M1 $S/M2 $S/M3 $S/M5 coil-example/session/
uv run --locked --no-dev python -m pbc.products.research_workspace run \
    --example coil-example --project coil-followup
uv run --locked --no-dev python -m pbc.products.research_workspace verify --project coil-followup
```

The registered rules, applied by the pinned outcome code, give: G1
`inconclusive`, G2 `inconclusive`, the precondition not met, the deviation
that M0 started 4 minutes after the plug-in, and R_s_bb reported at 3.08
ohm, outside 97.9 to 102.1 ohm. The multimeter did not measure resistance
correctly in this session; the cause is not established.

## 6. The verdicts and the revised claim

Each `[[decision]]` of `examples/coil-loss/followup-2026-11-28.toml`
enters the project's log with `decide`, for example:

```bash
uv run --locked --no-dev python -m pbc.products.research_workspace decide \
    --project coil-followup --subject "coil-loss claim" --decision revised \
    --reason "<the reason of the record>" --revisit "<its revisit>" --by "<its by>"
```

A decision is not evidence: G1 and G2 stay `inconclusive` in the log.

## 7. The starter

```bash
cd products/research-workspace/starter
PYTHONPATH=. uv run --locked --project ../../.. python -m pytest -c pyproject.toml
```

Ten tests pass on the worked example. `starter/README.md` says how to copy
it and where your work goes; `ROUTES.md` gives the routes.
