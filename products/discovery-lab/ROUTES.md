# Your own candidate and strategy: the routes

How you build a candidate structure and a selection strategy of your own
from the starter: by hand (the manual route, the default), or with a
coding agent (the guided routes, optional). No route was piloted on this
product. What the routes cost was measured once, on a feature of the
Autonomous Physics Lab (`products/physics-lab/ROUTES.md`); nothing here
promises a workload.

## The work

Your candidate in `starter/my_lab/candidate.py` and your strategy in
`starter/my_lab/strategy.py`, as `starter/SPECIFICATION.md` describes
them. The ten tests of `starter/tests/test_starter.py` hold any candidate
and any strategy to the lab's split, its freeze before the evaluation, its
registered rule, and its acceptance test; they pass on the worked example
and must pass, unchanged, on yours. They do not know whether each of your
parameters is one the port fixes (step 2 below): that is yours to check.

## The manual route (the default)

No coding agent and no model account.

1. Copy the starter, as in `starter/README.md` ("Copy it"), and run its
   tests: they pass on the example.
2. Choose the run (`RUN`) and write your candidate's transfer function at
   its port. Before you write the parameters, ask which combinations of
   the element values the transfer function depends on: those, and only
   those, are your parameters; name the rest as not identified.
3. Write your strategy's plan before you look at any reading: the order of
   the settings, within the development band.
4. Run `uv run pytest`. A refused call means your plan asked for a setting
   outside the development space; a candidate that is not accepted on its
   box means its structure, its boxes, or its port is not the box's.
5. Read the session's outcome as the rule gives it. "Not distinguishable"
   and "outside the family" are results, not failures of your work.

## A coding agent under the workflow document (optional)

A coding agent on your own machine under the sandbox profile, the budget,
and the review of `docs/coding-agent-workflow.md` in the repository of
Physics by Construction (ADR 010). Give it `SPECIFICATION.md` and the run
you chose as its task; its allowlist holds reading, editing, and the test
command. Decide the identifiable parameters yourself, or check the agent's
choice by step 2 above: the tests show that the candidate is accepted on
its box, not that its parameters are the ones the port fixes. Review what
it wrote with the rubric of that document before you keep it. Confine its
file tool to your working directory, as the physics lab's pilot found
necessary.

## The guided route with Agent Codeyard (optional)

Agent Codeyard is a plan, act, and evaluate workflow for a whole project.
Its pinned revision, its conditions (accounts with two providers, about
two hours of active time for one small function in its one pilot, a
planning that makes the work larger than the task), and the commands that
ran are those of `products/physics-lab/ROUTES.md`, "The guided route with
Agent Codeyard", for the pinned commit named there. It was piloted on the
physics lab's ring-down fit only, never on this product; what it would
take here is not known.
