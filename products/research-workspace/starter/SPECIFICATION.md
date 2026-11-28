# Specification: a registered question and its analysis

Written before the work starts, with the parts of
`docs/coding-agent-workflow.md`, section 1. The same text serves the manual
route: it is what you build, with or without an agent.

## The registration (`my_workspace/registration.toml`)

The fields that `pbc.products.research_workspace.registration.load` reads:

- `key`, `kind` (`original` for your own question), `question`,
  `hypotheses`;
- `outcomes`: every outcome the rule can return, at least two, one of them
  the outcome for a result that decides nothing (in the example,
  `inconclusive`);
- `rule`: the rule in words, with its thresholds;
- `[[explanation]]`, at least two: `name`, `statement`, and `predicts`,
  the outcomes of the rule it predicts. No outcome is predicted by two
  explanations, and every prediction is an outcome of the rule;
- `withheld`: what is kept back until the analysis runs once;
- `stopping`: the conditions under which the analysis stops;
- `[[criterion]]`, at least one: the quantity, its source, its rule, and
  what follows otherwise.

`registration.check` refuses a registration that breaks one of these.

## The rule and the analysis (`my_workspace/analysis.py`)

- `OUTCOMES`: the registration's outcomes, the same set.
- `rule(...) -> str`: the registered rule as code. It returns one of
  `OUTCOMES` for every input, and it reads nothing but its arguments.
- `BOUNDARY_CASES`: tuples `(inputs, expected)`, with `expected` the
  outcome your registration's words give for `inputs`, written by hand from
  the words, not by running `rule`. Together they reach every outcome, and
  each threshold appears once exactly at its value and once just past it.
- `evaluate(sample) -> Result`: computes the quantities the rule reads
  from the data file at `sample`, with the verified parts of `pbc`, and
  applies `rule` to them. `Result.outcome` is that outcome.

## What is not your work

The tests, the readers of `pbc.data.reference`, and the workspace's
modules. A failing test of a verified part is a finding to report, not to
work around.

## Claim

The tests show that the registration is accepted by the workspace's
rules, that the rule returns the outcome its words give at its boundaries,
and that the analysis reaches a registered outcome on the data. They do not
show that the question is worth asking, that the rule is the right one, or
that the outcome is true of the world: an inconclusive outcome is a result,
and a report of it is not a proof.
