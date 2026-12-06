# `pbc.abm`

The agent-based modelling course's models. The course and its lessons are in
the curriculum (`site/curriculum.yaml`) and [ADR
013](../decisions/013-eight-courses-and-the-reference-curriculum.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.abm`: Models of the agent-based modelling course: many simple agents with local rules, and the behaviour of the whole that follows.
- `pbc.abm.acceptance`: The acceptance rule of a statistical check of a random model against a theory: a fixed number of independent seeded runs, and a tolerance stated before the runs are made.
- `pbc.abm.gas`: A gas of hard discs in a square box: many agents, one local rule.
<!-- end generated: modules -->
