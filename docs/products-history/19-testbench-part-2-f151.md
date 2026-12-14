# Products history: The Scientific Agent Testbench, part 2 (F151, Issue #667, 2026-12-07)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 2086 to 2160.
## The Scientific Agent Testbench, part 2: the live evaluation and the capstone page AE7 (F151, Issue #667, 2026-12-07)

Part 2 of F151 commits the live evaluation, the capstone page AE7, the
learner documents, and the starter, under the plan
`.agents/plans/667-testbench.md` ("The page AE7 (part 2)" and "Part 2 as
built") and the owner's decision of 2026-12-07 on Issue #673.

**The live evaluation.** The supervisor session recorded it on 2026-12-07
from the merged commit of part 1 with
`products/testbench/examples/evaluation-live.toml` as shipped: 28
development runs, the freeze (candidate digest `b44a12c369aa…`), and 8
sealed runs of `claude-opus-5-5` through the Anthropic API, metered at EUR 4
and EUR 20 per million input and output tokens (the list prices in USD at 1
USD = 1 EUR, an upper bound), EUR 3.48 in all, with no provider error and
no stop. Its account, including a first attempt set aside on the owner's
decision after an empty credit balance, is in
`products/testbench/README.md`, "The recording of 2026-12-07, as it
happened". The 36 traces and the metering file were moved unchanged into
`products/testbench/fixtures/`: the freeze binds the traces by name and
SHA-256, and `tests/unit/test_testbench.py` shows the sealed runs bound to
it after the move and pins the metering file's SHA-256.

**The metering file beside the traces** (ADR 022 decision 8, the amendment
of 2026-12-07, the owner's option a on Issue #673). A product's fixture
location admits one metering file, `<prefix>-metering.json`: a JSON object
of `runs` and `freeze` only, every run a trace beside it. The
committed-artifact check (`tests/support/lesson_checks.py`) admits it on
these conditions and reports a second metering file, another key, a run
without a trace, and a metering file anywhere else.

**The page AE7** (`site/lessons/agents-llm/28-scientific-agent-testbench/`,
its experiment `pbc.mechanics.experiments.scientific_agent_testbench`)
replays the live evaluation in the build, calls no model, shows one run
with its recorded messages labelled, the per-task tables, the sealed
finals with their binding, the earlier recorded runs apart, and a
regression found between two scripted versions (which are not models). It
is the fourth page that runs a product (after SA9, RR8, and MD10): the
products boundary test holds it
and its experiment to `AE7_PRODUCT_MODULES`, and follows every import of
those, at any depth, to show that neither command line, no local server, no
provider client, and no live adapter is reached. Its lesson order in
`agents-llm` is 28, after F148's page MD10 at 27 (the owner's decision of
2026-12-07).

**The learner material.** `products/testbench/README.md` (the brief and the
scientific acceptance criteria), `WORKFLOW.md`, `RUBRIC.md`, `ROUTES.md`,
and the starter `products/testbench/starter/`: one marked place, the
candidate's client, and five tests that record its runs through the
harness offline and evaluate them. The `starters` check runs them against
the current tree and at the pin. Its pin was `pending` until the first pin
bump after part 2 (2026-12-09), which set it to
3d9596388cc2a7bd017f4cf8643a94e40e58c2bc, the commit of part 2 on `main`,
and ended the skip of the check at the pin.
CI on that commit failed on the render time of the page (below), so a
second pin bump (2026-12-09) set the pin to
094f0c11e8d004a11427a3794f9ece7ed6e09aad, the commit of the repair on
`main` (pull request 703), on which every job of CI passed (run
48298278357).

**The render time of the page** (the follow-up of part 2, 2026-12-09). The
CI run of `main` on the commit of part 2 rendered AE7 in 66.9 s against the
60 s limit of a lesson page. About half of the experiment's time went to
the baselines: grid and random probing with least-squares fits on every
discovery instance, and whole scripted campaigns on the lab tasks. They
are computed by `pbc.products.testbench.tasks`, which is part of the
frozen candidate's code digest and does not change. The page's experiment
now computes them in worker processes while the evaluation replays the
candidate's runs (`BaselinesAhead`). The product only names the
computations (`evaluate.baseline_jobs`, `evaluate.baseline_job`) and still
imports no process module (`tests/unit/test_products_boundary.py`). Each
baseline is a function of its instance alone, so the values are the ones
computed one after the other, and tests compare the two. The two scripted
versions of the regression no longer write a report that nothing reads
(`with_report=False`). No number, table, figure, or sentence of the page
changed, and the limit, the budget, and the test are unchanged.
