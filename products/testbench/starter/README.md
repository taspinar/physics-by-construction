# Starter: my candidate on the Scientific Agent Testbench

The project you copy to evaluate a candidate of your own with the
Scientific Agent Testbench. It imports only components that Physics by
Construction verified: the task set (`pbc.products.testbench.tasks`), the
recording through the harness (`pbc.products.testbench.record`), the
evaluator (`pbc.products.testbench.evaluate`), and the report
(`pbc.products.testbench.report`). Everything runs offline: no model, no
key, and no network.

It comes with a worked example, so that its tests pass from the start: a
client written by hand for the projectile task (`discovery-projectile`),
which spends its budget of measurements on an even grid of speeds and
angles and submits the least-squares fit of the public family to its own
readings. It is not a model, and its runs are recorded as a scripted
placeholder. The place for your work is marked `YOUR WORK`:

- `my_testbench/candidate.py`: the task your candidate runs on (`UNIT`)
  and its client (`MyClient`), which the harness calls once a step with
  the conversation so far and the task's tools.

The tests in `tests/test_starter.py` hold any client to the testbench, yours
as well as the example: its runs, recorded through the harness, replay and
are scored by the evaluator; the score is the evaluator's whatever the
client says; its calls go to the task's tools and none is refused; what it
gets back never holds the hidden value; and the product's own evaluation of
the task runs and passes its report's structural check. Change your files,
not the tests.

## The pin

`pyproject.toml` installs `pbc` from the repository by its Git address, at
the `rev` it names: a commit of `main` whose verification passed, so a copy
installs what was verified. Until the starter's first pin bump the `rev` is
`pending`; set it to a commit of `main` in your copy (the latest one, or
the one that merged this starter). The repository's `starters` check runs
these tests against its current tree and at the pin (`docs/products.md`,
"The starter and its pin").

## Copy it

Copy this directory, the testbench's example inputs, and the placeholder
traces the last test evaluates:

```bash
cp -R products/testbench/starter my-testbench
mkdir my-testbench/data
cp -R products/testbench/examples my-testbench/data/examples
mkdir my-testbench/data/fixtures
cp products/testbench/fixtures/placeholder-*.json my-testbench/data/fixtures/
cd my-testbench
uv sync
uv run pytest
```

## Inside the repository

```bash
cd products/testbench/starter
PYTHONPATH=. uv run --locked --project ../../.. python -m pytest -c pyproject.toml
```

## Your own candidate

A client of your own runs on a unit of the task set (`UNIT`, one of
`pbc.products.testbench.tasks.UNITS`), with that unit's prompt, tools,
budget, and step limit; the tests record its development runs and its
sealed run with the evaluation's seeds and evaluate them as the testbench
evaluates its default candidate. A new task family is a change of the
testbench, not of a copy. A client that calls a model is recorded once,
outside the tests, and replayed from its traces; the routes to the work,
by hand or with a coding agent, are in `products/testbench/ROUTES.md` of
the repository.
