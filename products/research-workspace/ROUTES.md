# Your own question: the routes

How you build your own registered question and its analysis from the
starter: by hand (the manual route, the default), or with a coding agent
(the guided routes, optional). No route was piloted on this product. What
the routes cost was measured once, on a feature of the Autonomous Physics
Lab (`products/physics-lab/ROUTES.md`); nothing here promises a workload.

## The work

Your question, registered in `starter/my_workspace/registration.toml`
before the analysis runs, and its rule and analysis in
`starter/my_workspace/analysis.py`, as `starter/SPECIFICATION.md`
describes them. The ten tests of `starter/tests/test_starter.py` hold any
question to the workspace's rules; they pass on the worked example and
must pass, unchanged, on yours. They do not know your thresholds: that
each appears in a boundary case exactly at its value and just past it
(step 3 below) is yours to check. Commit the registration before you run
`evaluate` on the data: the order of the commits is what shows that the
rule came first.

## The manual route (the default)

No coding agent and no model account.

1. Copy the starter, as in `starter/README.md` ("Copy it"), and run its
   tests: they pass on the example.
2. Write your question, at least two explanations, and the rule with its
   thresholds in `registration.toml`. Ask of each outcome: which
   explanation predicts it, and does any other predict it too?
3. Write `BOUNDARY_CASES` from the registration's words, by hand, before
   `rule`: each threshold exactly at its value and just past it.
4. Commit. Then write `rule` and `evaluate`, and run `uv run pytest`.
5. Run `evaluate` on the data once and read the outcome. An inconclusive
   outcome is a result; a threshold changed after this point is a post-hoc
   rule and is said to be one wherever it is shown.

## A coding agent under the workflow document (optional)

A coding agent on your own machine under the sandbox profile, the budget,
and the review of `docs/coding-agent-workflow.md` in the repository of
Physics by Construction (ADR 010). Write the registration yourself and
commit it first: it is the scientific decision, and an agent that writes
the rule after seeing the data makes it post-hoc. Then give the agent
`SPECIFICATION.md` and your committed registration as its task; its
allowlist holds reading, editing, and the test command. Review what it
wrote with the rubric of that document before you keep it; the tests are
evidence that it meets the specification on those cases, not that the
analysis is right. Confine its file tool to your working directory, as the
physics lab's pilot found necessary.

## The guided route with Agent Codeyard (optional)

Agent Codeyard is a plan, act, and evaluate workflow for a whole project.
Its pinned revision, its conditions (accounts with two providers, about
two hours of active time for one small function in its one pilot, a
planning that makes the work larger than the task), and the commands that
ran are those of `products/physics-lab/ROUTES.md`, "The guided route with
Agent Codeyard", for the pinned commit named there. It was piloted on the
physics lab's ring-down fit only, never on this product; what it would
take here is not known. Keep the registration out of the agent's plan:
commit it before the feature starts.
