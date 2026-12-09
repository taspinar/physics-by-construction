# `pbc.agents`

The agent harness of [ADR
004](../decisions/004-agent-lessons-verified-by-replay.md) and the experiment
modules of the agent lessons: the loop, the allowlist, the replay, the
provider clients, and the lesson modules of the method paths. How a coding
agent's task is specified and reviewed is in [the coding-agent
workflow](../coding-agent-workflow.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.agents`: The agent harness: an LLM runs an experiment over an explicit allowlist of simulation functions (ADR 004).
- `pbc.agents.bounded_lab`: Lesson SA5, second part: a bounded experiment agent (F143).
- `pbc.agents.clients`: Model clients: one module per provider.
- `pbc.agents.clients.anthropic`: The live client for Claude (the Messages API of Anthropic).
- `pbc.agents.clients.local`: The live client for an open-weights model on the learner's own machine.
- `pbc.agents.clients.openai`: The live client for the default provider, OpenAI (chat completions).
- `pbc.agents.design`: Autonomous experimental design: the build scores the agent's design and decides what its measurements show (Issue #128, on the harness of ADR 004).
- `pbc.agents.design_lab`: Lesson A4: an agent designs the measurements that tell two models of drag apart.
- `pbc.agents.display`: Show an agent run and its allowlist on a lesson page.
- `pbc.agents.explanation_lab`: Lesson AI7: a prediction, and the explanation offered for it, tested apart.
- `pbc.agents.hunter`: The counterexample hunter: a claim, a budget, and a verdict the build computes (Issue #87, on the harness of ADR 004).
- `pbc.agents.hunter_lab`: Lesson A2: an agent hunts for a counterexample to a claim about an integrator.
- `pbc.agents.investigation`: Lesson RR5 (F153): the roles of an investigation, a human step, and checks instead of votes.
- `pbc.agents.loop`: The run loop: ask the model, validate and run its tool calls, repeat.
- `pbc.agents.messages`: The data that crosses the provider interface.
- `pbc.agents.multimodal_lab`: Lesson AI6: a model answers questions about four still pictures.
- `pbc.agents.multimodal_questions`: Lesson AI6, the part without measured data: the questions, the prompts, the three simulated pictures, their part of the key, and the replay.
- `pbc.agents.origin`: The origin of a replay fixture's messages, read from its own record.
- `pbc.agents.projectile_lab`: Lesson A1: an agent finds the best launch angle of a ball with drag.
- `pbc.agents.proof_lab`: The search of the lesson "A proof an agent proposed": an agent hunts for a counterexample to a conjecture about the kinetic energy of a collision, before anyone tries to prove it (Issue #609, on the hunter of `pbc.agents.hunter`).
- `pbc.agents.providers`: Provider selection: the one configuration value, and how to switch it.
- `pbc.agents.replay`: Record a run, and replay it without a model (ADR 004).
- `pbc.agents.review_lab`: Lesson A2: three review agents check a stepper and a faulty variant.
- `pbc.agents.secrets`: Credentials: read from the environment, never shown.
- `pbc.agents.specification`: An experiment specification, and a scripted route that executes it.
- `pbc.agents.strategy_lab`: Lesson MD8: four ways of choosing the readings, under one budget, scored by the evaluator of the evidence contract (F147; `pbc.evidence`, F137).
- `pbc.agents.tools`: The tool allowlist: the whole of what a model can make the harness do.
- `pbc.agents.vision`: Questions about still pictures, answered through one tool and scored by the build (lessons AI6 and AI7).
<!-- end generated: modules -->
