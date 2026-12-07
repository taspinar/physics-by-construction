# `pbc.verification`

The checks of the scientific validation contract ([the validation
contract](../validation-contract.md)), the gallery of faulty steppers and
simulations that the verification lessons catch, and the physical-constraint
checks of a closed form.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.verification`: Showing that scientific code is right, with evidence a reader can rerun.
- `pbc.verification.checks`: The named checks of the scientific validation contract, applied to a stepper of the mechanics course.
- `pbc.verification.constraints`: Physical constraints as hunts for a counterexample (lesson SA7).
- `pbc.verification.driven`: The checks of the scientific validation contract on a model: a simulation of the damped driven oscillator, m x'' + b x' + k x = F₀ cos(Ω t).
- `pbc.verification.estimates`: Estimates a verifier computes from the output of a simulation.
- `pbc.verification.faulty`: A gallery of steppers with one deliberate fault each.
- `pbc.verification.faulty_driven`: Simulations of the damped driven oscillator with one deliberate fault each.
- `pbc.verification.faulty_motion`: Closed forms of the oscillator's motion with one deliberate fault each.
<!-- end generated: modules -->
