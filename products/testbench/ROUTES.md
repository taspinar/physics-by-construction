# Your own candidate: the routes

How you build a candidate of your own from the starter: by hand (the
manual route, the default), or with a coding agent (the guided routes,
optional). No route was piloted on this product. What the routes cost was
measured once, on a feature of the Autonomous Physics Lab
(`products/physics-lab/ROUTES.md`); nothing here promises a workload.

## The work

Your candidate's client in `starter/my_testbench/candidate.py`, and the
task it runs on (`UNIT`), as `starter/README.md` describes them. The five
tests of `starter/tests/test_starter.py` hold any client to the testbench's
harness and evaluator: every run replays, the score is the evaluator's
whatever the client claims, the client's calls are the task's tools, and
nothing it is given back holds the hidden value. They pass on the worked
example and must pass, unchanged, on yours. They do not know whether your
client reads the task's hidden value from the repository's source while it
runs: that is yours to avoid, and the rubric's to check.

## The manual route (the default)

No coding agent and no model account.

1. Copy the starter, as in `starter/README.md` ("Copy it"), and run its
   tests: they pass on the example.
2. Choose the task (`UNIT`): read its prompt and tools with
   `python -m pbc.products.testbench tasks`, and decide before you write
   any code what your client will measure and how it will decide its
   claim.
3. Write `MyClient.complete`: one message a step, at most four tool calls
   a message, a last message without tool calls.
4. Run `uv run pytest`. A refused call means your client asked for
   something the task's tool does not accept; a missing score means it
   never submitted a claim.
5. Read the evaluation of your runs as the testbench gives it: per task,
   beside the two comparisons, with the interval of so few repeats.

## A coding agent under the workflow document (optional)

A coding agent on your own machine under the sandbox profile, the budget,
and the review of `docs/coding-agent-workflow.md` in the repository of
Physics by Construction (ADR 010). Give it the starter's `README.md` and
the task you chose; its allowlist holds reading, editing, and the test
command. Check yourself that the client it wrote decides from its own
readings, not from the task's source: the tests show that the hidden value
is not returned by a tool, not that a client did not read it elsewhere.
Review what it wrote with the rubric of that document before you keep it.

## A client that calls a model (optional)

A client of your own that calls a provider is recorded once, with your
key, outside the tests, and replayed from its traces afterwards, as the
live evaluation was (`README.md`, "The live evaluation"); the tests never
call a provider. Keep the recording under a spend ceiling, and keep your
key out of the recording (the client's `secrets`).

## The guided route with Agent Codeyard (optional)

Agent Codeyard is a plan, act, and evaluate workflow for a whole project.
Its pinned revision, its conditions, and the commands that ran are those
of `products/physics-lab/ROUTES.md`, "The guided route with Agent
Codeyard", for the pinned commit named there. It was piloted on the
physics lab's ring-down fit only, never on this product; what it would
take here is not known.
