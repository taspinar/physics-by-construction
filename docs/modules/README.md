# The module map

One file per top-level package of `src/pbc/`, and `pbc.md` for the package
root and its top-level modules. Each file has a paragraph written by hand that
says what the package is for and links the documents that specify it, and a
generated list with one line per module: its dotted name and the first sentence
of its docstring (Issue #676).

The lists are generated from the sources, never edited by hand:

```sh
uv run python -m pbc.authoring.modules          # show what differs
uv run python -m pbc.authoring.modules --write  # write the lists
```

`tests/unit/test_module_map.py` fails when a list differs from the sources,
when a module has no docstring or a first sentence longer than 300
characters, and when a package has no file. A feature that adds, removes, or
redescribes a module runs `--write` and commits the changed lines.

These files describe; they decide nothing. A decision, a module boundary, an
interface, or an invariant is stated in [the architecture](../architecture.md)
or an ADR. The text written by hand here states none; a generated line may
restate the first sentence of a module docstring that cites one, and the
architecture or the ADR stays the authoritative statement
([ADR 020](../decisions/020-risk-proportionate-verification-and-review.md),
the addendum of Issue #676 to decision 1). The repository as a whole is mapped
in [the project map](../project-map.md).

- [`pbc.abm`](abm.md)
- [`pbc.agents`](agents.md)
- [`pbc.astrophysics`](astrophysics.md)
- [`pbc.authoring`](authoring.md)
- [`pbc.data`](data.md)
- [`pbc.discovery`](discovery.md)
- [`pbc.electromagnetism`](electromagnetism.md)
- [`pbc.evidence`](evidence.md)
- [`pbc.fem`](fem.md)
- [`pbc.fluids`](fluids.md)
- [`pbc.instruments`](instruments.md)
- [`pbc.materials`](materials.md)
- [`pbc.mechanics`](mechanics.md)
- [`pbc`](pbc.md)
- [`pbc.products`](products.md)
- [`pbc.quantum`](quantum.md)
- [`pbc.research`](research.md)
- [`pbc.thermodynamics`](thermodynamics.md)
- [`pbc.verification`](verification.md)
- [`pbc.waves`](waves.md)
