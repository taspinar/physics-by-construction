# Products history: The System Discovery Lab, part 3: the capstone page MD10 (F148, Issue #642, 2026-12-07)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1842 to 1908.
## The System Discovery Lab, part 3: the capstone page MD10 and the learner material (F148, Issue #642, 2026-12-07)

Part 3 of F148 delivers the capstone page MD10,
`site/lessons/agents-llm/27-system-discovery-lab/index.qmd` (id
`system-discovery-lab`, slot MD10, the last core slot of the path
`law-discovery`), its experiment
`pbc.electromagnetism.experiments.system_discovery_lab` with its test, and
the rest of `products/discovery-lab/`. The starter's pin follows in part 4.

**What the page runs and what it reads.** The experiment runs one session
of each kind at seed 1 with the registered thresholds: the decided case
C2a, the underdetermined case U1 and the control C1 with the internal
node, the coupled pair C3 at its largest coupling but one, the recorded
track on R2 under SS (both analyses), and the thermal scenarios TH-a and
TH-b. It reads the counts of the controls, the comparison, the recorded
track under both fit methods, and the thermal scenarios from the committed
results files and recomputes none of them; its test checks that every
committed file is byte-identical after the run and equal to its manifest.
The sessions of C2a, U1, and C1, whose candidates exclude F4, are compared
with the registered session of the same seed; those with F4 are shown
beside it without a claim of agreement (limitation 1 of the product's
README). The page states every registered outcome as computed: C3's
failure at k = 0.0064 (with the follow-up's finding that MS5 does not
reverse it), the comparison's hypothesis not supported, every recorded
record outside the family under the outcome of record, and in the thermal
transfer TH-a's withheld oscillation of 240 s failing in 2 of 40 sessions
and its hot start in every session; it gives no cause of any misfit. Its two
figures are simulated: `fig-equivalent-networks` (the two RC networks at
the terminal and at the internal node, their difference in units of one
SE) and `fig-discriminability` (C3's D_truth against k with T and
lambda_up, and the outcome counts per k from `controls.json`).

`products/discovery-lab/` is complete: `WORKFLOW.md` (the reference
workflow: a decided session and its export, the underdetermined case and
the internal node, the replay of the scripted placeholder, the registered
commands into a results directory of the reader's own, the starter),
`RUBRIC.md`, `ROUTES.md` (the manual route, the default; the coding agent
workflow of `docs/coding-agent-workflow.md`; Agent Codeyard as optional, by
reference to `products/physics-lab/ROUTES.md`, with no pilot on this
product), and `starter/`. The starter carries a worked example, the series
RLC circuit at the transfer port fitted in f0 and Q and a coarse-to-fine
strategy over the development band, which the learner replaces by a
candidate and a strategy of their own; its ten tests run the strategy as
the policy of the lab's own session, so the split, the freeze before the
evaluator's bench, and the registered rule are the product's, and they
hold the candidate to the lab's acceptance test on the run's box. The
thresholds come from the registered calibration, which a copy takes into
its `data/`. Its pin was `pending` until part 4 (2026-12-08), which set it
to 59ef7d7d44b9965ff666a85c081fdb09006c8648, the commit of part 3 on `main`, and
ended the skip of the check at the pin.

**The boundary of the products.** The MD10 page is the third page that
runs a product: `tests/unit/test_products_boundary.py` admits it and its
experiment with the named modules of `MD10_PRODUCT_MODULES` (the lab's
calibration, controls, family, recorded track, registration, rule, session,
split, and transfer; never its command line), and follows every import of
those modules, lazy ones included, through the lab and the physics lab's
modules it uses, to show that none reaches either command line, a local
server, the physics lab's agent, a provider client, or the live adapter.
This admission is the Level 3 part of this step (by assessment).

**What the page does not claim.** The agent route is the replay of a
scripted placeholder and is not run on the page; no route with a coding
agent was piloted on this product; live support is claimed only for F2 and
F6; the recorded track is a replay, not a blind test; the thermal transfer
supports no claim about real thermal data.

