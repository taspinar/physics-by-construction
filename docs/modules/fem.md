# `pbc.fem`

The small triangular finite-element solver that the heat-conduction and
materials lessons share.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.fem`: A small triangular finite-element solver for scalar heat problems.
- `pbc.fem.assembly`: Piecewise-linear finite elements for -div(k grad u) = f on a triangular mesh.
- `pbc.fem.mesh`: Triangular meshes: generation, boundary edges, and quality.
- `pbc.fem.transient`: Time stepping of the finite-element heat equation by the theta method.
<!-- end generated: modules -->
