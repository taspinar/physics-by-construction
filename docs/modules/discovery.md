# `pbc.discovery`

Physics environments for law discovery, the baselines without an agent, and
the protocols and run records of the discovery lessons. The evaluation
protocol is written in [the discovery protocol](../discovery-protocol.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.discovery`: Physics environments for law discovery, with the hidden truth kept apart from the agent, baselines without an agent, and the evaluation protocol (F65; `docs/discovery-protocol.md`).
- `pbc.discovery.baselines`: Baselines without an agent, on the same environment with the same budget.
- `pbc.discovery.benchmark`: Lessons EV2 and EV3: an interactive discovery benchmark and the agent against methods without one (F81; `docs/discovery-protocol.md`).
- `pbc.discovery.environment`: A physics environment with a hidden truth (F65, ADR 004).
- `pbc.discovery.equations`: Equations of motion from trajectories, without a model or an agent (F67, lessons D8).
- `pbc.discovery.force_lab`: Lessons D1 to D3: black-box force laws (F66; `docs/discovery-protocol.md`).
- `pbc.discovery.generalisation_lab`: Lesson D12: generalisation to unseen physical systems (F98; `docs/discovery-protocol.md`, "Generalisation").
- `pbc.discovery.gravity`: Gravity in a laboratory, scored on orbits nobody probed (lesson D4, F99).
- `pbc.discovery.gravity_lab`: Lesson D4: discovering gravity from experiments (F99; `docs/discovery-protocol.md`, "Transfer").
- `pbc.discovery.invariant_lab`: Lesson D13: discovering conservation laws (F82; `docs/discovery-protocol.md`, "Invariants").
- `pbc.discovery.invariants`: Conserved quantities from trajectories, and the build's verdict on them (F82, lesson D13; `docs/discovery-protocol.md`, "Invariants").
- `pbc.discovery.latent_lab`: Lesson D11: hidden forces and unobserved variables (F98; `docs/discovery-protocol.md`, "Latent effects").
- `pbc.discovery.noise_lab`: Lesson D10: scientific discovery under measurement noise (F98; `docs/discovery-protocol.md`, "Noise, calibration, and faulty readings").
- `pbc.discovery.protocol`: The evaluation protocol, in code (`docs/discovery-protocol.md`).
- `pbc.discovery.quality`: Lesson AE1: what a discovery run did well, measured apart (F149).
- `pbc.discovery.state_selection`: The choice of state variables in equation discovery (F147, lesson MD4).
- `pbc.discovery.symbolic`: Symbolic regression over a grammar of power laws, without a model or an agent (F67, lesson D7).
- `pbc.discovery.tasks`: Lesson AE2's tasks beyond a number: a diagram task and a drawn world (F149; `docs/discovery-protocol.md`).
- `pbc.discovery.thermal_transfer`: A thermal discovery and the levels of transfer of what it found (F147, lesson MD9).
- `pbc.discovery.tools`: The harness tools over an environment: what an agent may do, and nothing else (ADR 004).
- `pbc.discovery.towing_tank`: A towing tank: an unknown drag law, its boundary, and competing models (lesson MD1, F146; `docs/discovery-protocol.md`, "Unknown systems and competing models").
- `pbc.discovery.world_lab`: Lesson D5: an unknown physical world of three bodies (F99; `docs/discovery-protocol.md`, "Unknown worlds").
- `pbc.discovery.worlds`: An unknown physical world of three bodies (lesson D5, F99).
<!-- end generated: modules -->
