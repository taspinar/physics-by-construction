# `pbc.instruments`

The instrument contract of the Part B products and its adapters: simulated,
recorded, and live. The contract, the instrument, and its safety envelope are
specified in [the products document](../products.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.instruments`: The instrument contract of the Part B products (F138; ADR 022 decision 5; invariant I34; `docs/products.md`).
- `pbc.instruments.analog_discovery`: The live adapter: a Digilent Analog Discovery 3 through the vendor's WaveForms SDK (execution mode *live*; F140's physical pilot, `docs/products.md`).
- `pbc.instruments.channels`: The acquisition chain between a probe tip and a number (F142, the lesson "Measurement quality and multimodal observations").
- `pbc.instruments.conformance`: The contract tests that every adapter passes, whatever its execution mode (F142, the lesson "Connecting simulators and instruments"; ADR 022 decision 5, invariant I34).
- `pbc.instruments.contract`: The instrument contract: the one object a caller gets, and the safety envelope it enforces before anything reaches a device (ADR 022 decision 5, invariant I34).
- `pbc.instruments.recorded`: The recorded adapter: a declared sample replayed capture by capture (execution mode *recorded*).
- `pbc.instruments.simulated`: The simulated adapter: a bench with a series RLC circuit (execution mode *simulated*).
<!-- end generated: modules -->
