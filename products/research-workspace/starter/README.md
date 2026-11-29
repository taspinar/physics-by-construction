# Starter: my registered question

The project you copy to run an investigation of your own with the
Scientific Research Workspace. It imports only components that Physics by
Construction verified: the registration's rules
(`pbc.products.research_workspace.registration`: no outcome predicted by
two explanations, a withheld part, stopping conditions), the weighted fit
of the reproduction track (`pbc.products.research_workspace.firas`), and
the reader of the COBE FIRAS file (`pbc.data.reference.cobe_firas`).

It comes with a worked example, so that its tests pass from the start: a
registered question on the FIRAS monopole (does it ask for a
chemical-potential distortion?), its two explanations, its rule, and the
analysis that computes what the rule reads. The places for your work are
marked `YOUR WORK`:

- `my_workspace/registration.toml`: your question, written before the
  analysis runs: at least two explanations, each predicting an outcome of
  the rule that no other explanation predicts, the rule in words, a
  withheld part, and stopping conditions;
- `my_workspace/analysis.py`: the rule (`rule`), the constructed boundary
  cases with the outcome your registration's words give for each
  (`BOUNDARY_CASES`), and the analysis (`evaluate`).

What both must satisfy is `SPECIFICATION.md`; the tests in
`tests/test_starter.py` hold any question to it, yours as well as the
example. Change your files, not the tests. One requirement of the
specification the tests cannot check, because they do not know your
thresholds: that each appears in a boundary case exactly at its value and
just past it. That one is yours to check.

## The pin

`pyproject.toml` installs `pbc` from the repository by its Git address, at
the `rev` it names. Until the starter's first pin bump (a small change after
its feature merged into `main`) the `rev` is `pending`, which uv cannot
install: in a copy, set it to the commit of `main` you want to build on, or
work inside the repository (below). The repository's `starters` check runs
these tests against its current tree and names the skip of the check at the
pin (`docs/products.md`, "The starter and its pin").

## Copy it

Copy this directory and the data file the analysis reads:

```bash
cp -R products/research-workspace/starter my-workspace
mkdir my-workspace/data
cp data/samples/cobe-firas-monopole/firas_monopole_spec_v1.txt my-workspace/data/
cd my-workspace
# set rev in pyproject.toml to a commit of main first (see "The pin")
uv sync
uv run pytest
```

The data file is public domain under NASA's policy for mission data; credit
it as the dataset's card asks (`docs/datasets/cobe-firas-monopole.md` in the
repository).

## Inside the repository

```bash
cd products/research-workspace/starter
PYTHONPATH=. uv run --locked --project ../../.. python -m pytest -c pyproject.toml
```

## Your own question

Write the registration first and commit it before you run the analysis on
the data: the commit is what shows that the rule came before the result. A
question on another dataset needs a reader for it; the repository's
declared datasets (`data/registry/`) have readers in
`pbc.data.reference`. The routes to the work, by hand or with a coding
agent, are in `products/research-workspace/ROUTES.md` of the repository.
