# Starter: my candidate and my selection strategy

The project you copy to try a candidate structure and a selection strategy
of your own with the System Discovery Lab. It imports only components that
Physics by Construction verified: the family's form and its parameters
(`pbc.products.discovery_lab.family`), the registered scenarios and runs
(`pbc.products.discovery_lab.registration`), the split and the candidate's
one tool (`pbc.products.discovery_lab.space`), the session with its freeze
and its evaluator (`pbc.products.discovery_lab.session`), the fit
(`pbc.products.discovery_lab.identify`), and the registered rule
(`pbc.products.discovery_lab.rule`). Everything runs on the simulated
benches: no device, no model, and no key.

It comes with a worked example, so that its tests pass from the start: the
series RLC circuit read at its transfer port, fitted in its resonance
frequency and quality factor, and a strategy that opens with the
registered opening settings and then spreads its readings over the
development band, the widest gaps first. The places for your work are
marked `YOUR WORK`:

- `my_lab/candidate.py`: your candidate, a member of the family's form (a
  transfer function at one node of a passive network behind the declared
  series resistor), in the parameters its port identifies, with a box for
  each and the element values it does not identify named;
- `my_lab/strategy.py`: the registered run your work is tried on (`RUN`)
  and your selection strategy (`plan`, read by `choose`).

What both must satisfy is `SPECIFICATION.md`; the tests in
`tests/test_starter.py` hold any candidate and any strategy to it, yours as
well as the example: the strategy reaches the box only through the lab's
one tool, which refuses a withheld setting; the answer is frozen before
the evaluator's bench exists; the outcome is the lab's registered rule's.
Change your files, not the tests.

## The pin

`pyproject.toml` installs `pbc` from the repository by its Git address, at
the `rev` it names: a commit of `main` whose verification passed, so a copy
installs what was verified. Until the starter's first pin bump the `rev` is
`pending`; set it to a commit of `main` in your copy (the latest one, or
the one that merged this starter). The repository's `starters` check runs
these tests against its current tree and at the pin (`docs/products.md`,
"The starter and its pin").

## Copy it

Copy this directory and the registered calibration the rule's thresholds
come from, and set the pin (above) while the `rev` is still `pending`; run
these lines from the root of a clone of the repository:

```bash
cp -R products/discovery-lab/starter my-discovery-lab
mkdir my-discovery-lab/data
cp products/discovery-lab/results/registered/calibration.json my-discovery-lab/data/
sed -i.bak "s/rev = \"pending\"/rev = \"$(git rev-parse origin/main)\"/" my-discovery-lab/pyproject.toml
cd my-discovery-lab
uv sync
uv run pytest
```

## Inside the repository

```bash
cd products/discovery-lab/starter
PYTHONPATH=. uv run --locked --project ../../.. python -m pytest -c pyproject.toml
```

## Your own candidate and strategy

A candidate of your own is tried on a registered run whose box its
structure describes, read at its port: `RUN` names it (the runs are those
of the lab's registration 10 and its underdetermined case `U1`). The
calibration holds the thresholds of the registered candidates of each run;
your candidate is tested with the lab's acceptance test, and the session's
decision is the registered rule's over the run's registered candidates. A
new run, a new box, or a new member of the family is a registration of its
own, not a change in a copy. The routes to the work, by hand or with a
coding agent, are in `products/discovery-lab/ROUTES.md` of the repository.
