# `pbc`

The package root and the modules every course shares: the experiment contract
of a lesson (ADR 016 decision 2), the figure language and its audit, the
dataset sample helper, and the agent-skills check. A lesson's experiment and
how a learner runs it are described in [the authoring guide](../authoring.md);
the figure language in its section "Figure language"; the skills, which the
check reads from `.agents/skills/`, in ADR 019.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc`: Reusable lesson code for Physics by Construction.
- `pbc.experiment`: The experiment of a lesson: its numbers, tables, and figures, outside the page.
- `pbc.figure_audit`: The audit of a lesson figure at desktop and phone widths (F170).
- `pbc.figure_language`: The figure language (F170, revised by F171): one style for a lesson figure.
- `pbc.fixture_origins`: The origin of a replay fixture's messages, from the registry of origins.
- `pbc.number_format`: How a number reads on a page (Issue #783): one rule for every lesson.
- `pbc.sample`: Sample curve for the rendering-check page of the site.
- `pbc.skills`: The skills configuration check (ADR 019 decision 3, F122).
<!-- end generated: modules -->
