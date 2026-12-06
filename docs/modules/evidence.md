# `pbc.evidence`

The minimal capstone evidence contract of [ADR
022](../decisions/022-part-b-method-paths-with-capstone-products.md) decision
6, and the lessons built on it. The contract is written in [the discovery
protocol](../discovery-protocol.md), "The evidence contract".

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.evidence`: The minimal capstone evidence contract (F137; ADR 022 decision 6; `docs/discovery-protocol.md`, "The evidence contract").
- `pbc.evidence.pilot`: The pilot of the evidence contract on one existing task (F137): the agent against the baseline of EV3 on the projectile environment (`pbc.discovery.benchmark`, protocol `f81-projectile-1`).
- `pbc.evidence.records`: The records of the evidence contract and the ledger that holds them (ADR 022 decision 6; `docs/discovery-protocol.md`, "The evidence contract").
- `pbc.evidence.report`: An experiment report whose every statement is traced (lesson SA8; `docs/discovery-protocol.md`, "The evidence contract").
- `pbc.evidence.resumable`: A research pipeline that can stop, resume, and branch, on the records of the evidence contract (F153, lesson RR4; `docs/discovery-protocol.md`, "Resumable runs and branches").
- `pbc.evidence.reviewers`: The evaluation of reviewers on controlled cases (F150, lesson AE6; `docs/discovery-protocol.md`, "Reviewer evaluation").
- `pbc.evidence.robustness`: Lesson AE5: repeated trials, perturbed observations, injected tool failures, and the uncertainty of a rate (F150; `docs/discovery-protocol.md`, "Repeated trials").
- `pbc.evidence.sealed`: A final evaluation on a withheld split (F150, lesson AE4; `docs/discovery-protocol.md`, "The sealed split").
<!-- end generated: modules -->
