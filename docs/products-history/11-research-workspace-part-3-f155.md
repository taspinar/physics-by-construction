# Products history: The Scientific Research Workspace, part 3: the capstone page RR8 (F155, Issue #619, 2026-11-28)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1513 to 1569.
## The Scientific Research Workspace, part 3: the capstone page RR8 (F155, Issue #619, 2026-11-28)

Part 3 completes the capstone. The page
`site/lessons/agents-llm/26-scientific-research-workspace/index.qmd` (slot
RR8, kind `product capstone`, methods measured data and simulation) teaches
the product in four parts: why a report is not a proof, the two tracks, the
evidence statuses, and the lesson outcomes each product feature exercises;
the essential code as excerpts of the real modules (the explanations that
can lose, the admission of evidence only after the freeze, a discrepancy
and its type, the weighted fit, the branch decision, the registered rule
`G1`, a finding's state, and the report's first lines); both tracks run by
its experiment
`src/pbc/electromagnetism/experiments/scientific_research_workspace.py` on
the committed samples (the FIRAS reproduction with its rows, its branches,
its positive control, and its open finding; the coil-loss follow-up with its
controls, every attempt and reading of the session of 2026-11-28, and the
registered outcomes); and what to build next. The modules of the pinned
outcome code are excerpted by object or by line range, with no marker
added, so the pin is unchanged and the page's outcomes are not
exploratory.

**What the page shows of the follow-up.** The outcomes part 2b recorded,
recomputed by the build from the repository's part of
`ad3-rlc-coil-followup`: G1 and G2 `inconclusive`, the precondition not met,
the deviation of the early M0, and the meter's reading of the series
resistor outside its band, with the cause not established. It is taught as
a registered experiment that did not decide its question, reported in full;
the two observations that need no meter are scoped to the session. The
build reads the repository's part only, never Zenodo.

`products/research-workspace/` is complete: `WORKFLOW.md` (the reference
workflow, the commands of the fresh-clone run of both tracks), `RUBRIC.md`
(the assessment rubric), `ROUTES.md` (the manual route, the default; the
coding agent workflow of `docs/coding-agent-workflow.md`; Agent Codeyard as
optional, by reference to `products/physics-lab/ROUTES.md` and its pinned
commit, with no pilot on this product), `materials-track.md` (the optional
materials track as a design only, criterion 5), and `starter/`. The
starter carries a worked example question (does the FIRAS monopole ask for a
chemical-potential distortion?) that the learner replaces by their own; its
ten tests hold any registration and rule to the workspace's rules, so they
pass from the start and need no skip (the coverage of each threshold by a
boundary case is the specification's requirement and the learner's to
check; the tests do not know the thresholds). Its pin was `pending` until part 4
(2026-11-29), which set it to 0e293d65f4d1399fd5f1977f992ac5c37103ade2, the commit of part 3 on `main`, and
ended the skip of the check at the pin.

**The boundary of the products.** The RR8 page is the second page that runs
a product: `tests/unit/test_products_boundary.py` admits it and its
experiment with the named modules of `RR8_PRODUCT_MODULES` (never the
workspace's command line or its agent reviewer, nothing of the physics lab),
and follows every import of those modules to show that none reaches a
command line, an agent recording, a provider client, or an instrument.

**What the page does not claim.** The agent reviewer's fixture is a
placeholder of a scripted policy and is not run on the page; no route with
a coding agent was piloted on this product.

