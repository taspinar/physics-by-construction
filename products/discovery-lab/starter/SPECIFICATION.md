# Specification: a candidate and a selection strategy

Written before the work starts, with the parts of
`docs/coding-agent-workflow.md`, section 1. The same text serves the manual
route: it is what you build, with or without an agent.

## The run (`my_lab/strategy.py`, `RUN`)

The key of a registered run of the lab (`registration.controls()` and
`registration.u1()`): its scenario gives the port, the nodes, the
development space, the withheld settings, the budget, and the registered
candidates; its truth stays with the simulated bench and the evaluator.
Choose a run whose box your candidate's structure describes, at your
candidate's port.

## The candidate (`my_lab/candidate.py`)

- `candidate() -> Member`: a member of the family's form
  (`pbc.products.discovery_lab.family.Member`): its name, a structure in
  words, the ports it is read at (the run's port among them), its
  parameters, and `response`.
- Its parameters are the ones its port identifies, each a
  `family.Parameter` with a unit and a box `0 < low < high`, fitted as its
  logarithm unless the parameter says otherwise. A parameter the port
  cannot fix (an element value that only a combination of others enters)
  is not a parameter: it is named in `not_identified`.
- `response(x, node)`: the coefficients of the transfer function at `node`
  for a batch of natural values `x` (one row each), numerator and
  denominator, lowest power of $s$ first. It returns finite coefficients
  for every value in the boxes and refuses a node it does not have.

## The strategy (`my_lab/strategy.py`)

- `plan(scenario) -> list[Setting]`: the settings in the order you will
  measure them, decided before any reading.
- `choose(scenario, measured) -> Setting`: the next setting, the first of
  the plan not yet measured.
- Every setting is a development setting of the scenario: a sine at one of
  its nodes, the varied quantity inside its band, the other fixed. The
  plan holds at least as many settings as the budget.

## What is not your work

The tests, the lab's modules (the split, the tool, the session, the fit,
the rule, the evaluator), and the registered calibration. The thresholds
of the rule come from the calibration; a candidate does not choose its
own. A failing test of a verified part is a finding to report, not to
work around.

## Claim

The tests show that the strategy asked only for development settings and
probed no withheld one, that the answer was frozen before the evaluator's
bench existed, that the session ended with an outcome of the registered
rule, and that the candidate, fitted to the strategy's readings, passes
the lab's acceptance test on the run's box. They do not show that the
strategy is a good one (the lab's registered comparison of strategies did
not support its own hypothesis), that the candidate is the structure in
any other box, or that an accepted candidate is the only one that could
have produced the readings: acceptance is not a decision.
