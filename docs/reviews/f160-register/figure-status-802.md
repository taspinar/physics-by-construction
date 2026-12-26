# The figure status `computed` (Issue #802)

The decision on every figure that carried `simulated` in the lessons of the
four method paths, read at `main` 86d70c40, for the row RESEARCH-P1-G8.
`docs/authoring.md`, "Figure status", defines the statuses.

**The question asked of each figure:** what would move a plotted point?
Another physical system in the simulation: `simulated`. Another record alone
(a text, a label, a rating, a decision): `computed`. A figure that holds both
kinds of point keeps `simulated`.

**Result:** four figures are `computed`; the other 69 stay `simulated`. No
plotted value, claim, result, or method changes.

## The five candidates

| Figure | What its data are | Decision |
|---|---|---|
| RR1 `fig-idea-assessment` | The drafts of seven ideas, checked as text against the declared laboratory, a count of the runs each would need, and the archive of answers; the proposers' ratings. "Nothing is simulated to assess an idea", as the page says | `computed` |
| RR3 `fig-retrieval-ranks` | The TF-IDF score of each quoted passage against a claim, and the annotator's labels | `computed` |
| RR7 `fig-report-checks` | The numbers and citations typed in a report, each marked by whether it resolves to a record or a passage. The records come from simulated throws, but no value of one is plotted, only the outcome of the comparison | `computed` |
| AE4 `fig-evaluator-scores` | The error of each claim on held-out settings, which the evaluator computes against the noise-free law of the simulated projectile and spring (`Environment.score_predictor`). The claims were recorded; the values they are compared with come from the simulated system, and the page's Limits say so ("Simulated, not measured"). One point of eight, the score a candidate reports for itself, is a record | stays `simulated` |
| AE6 `fig-review-outcomes` | The recorded accept or reject decisions of four sessions, classified against the known label, faulty or correct, of eight pieces of code. The checks are run again on the page, but no value of theirs is in the figure | `computed` |

## The words around the four figures

No caption, alternative text, or sentence of prose calls one of the four
figures simulated, so no sentence is changed. All four are the preview of their
lesson, so the alternative text of the preview on the learning path begins
with "Preview, computed:" where it began with "Preview, simulated:"; the build
writes it from the status. The header field "Simulation" is the method of the
lesson, not a figure status, and stays (the owner's decision of 2026-12-25 adds
no method).

## The other figures looked at

All stay `simulated`. "Closed form" is a formula of a physical model, which
`simulated` includes.

**Reproducible research with agents**

| Figure | What its data are |
|---|---|
| RR2 `fig-plan-results` | ranges of simulated throws |
| RR4 `fig-range-sweep` | ranges of simulated throws |
| RR5 `fig-review-evidence` | errors of two integrated oscillators |
| RR6 `fig-ablation-brackets` | best angles of simulated throws |

RR8 has no `simulated` figure.

**Scientific agent evaluation and improvement**

| Figure | What its data are |
|---|---|
| AE1 `fig-probe-information` | where recorded runs probed the simulated spring, over a bound from its closed form |
| AE1 and AE2 `fig-task-launcher`, AE2 `fig-task-spring` | trajectories and oscillations in closed form |
| AE2 `fig-benchmark-errors`, `fig-drawn-world` | errors against the laws of simulated systems |
| AE3 `fig-agent-versus-baselines`, `fig-knowledge-control` | the same errors, for more methods |
| AE5 `fig-success-intervals` | the share of runs on the simulated instrument that recovered its law; the baselines draw new simulated readings for each seed |
| AE5 `fig-trial-spread` | errors against the law of the simulated system |
| AE7 `fig-testbench-per-task` | ten panels: two hold shares of right answers, which alone would be `computed`; eight hold errors against simulated worlds and the simulated bench. Both kinds of point, so it stays |

**Reliable scientific agents and experiment automation**

| Figure | What its data are |
|---|---|
| AI6 `fig-picture-b`, `fig-picture-c` | an integrated fall; a field in closed form |
| AI6 `fig-multimodal-readings` | recorded answers, as distances from values of the simulated fall |
| SA1 `fig-specified-search` | ranges of simulated throws |
| SA2 `fig-verification-convergence`, `fig-driven-limits`, `fig-driven-convergence` | integrated oscillators and their closed forms |
| SA3 `fig-response-through-the-contract` | the simulated circuit, live and as a recording of the same simulation |
| SA4 `fig-imperfect-capture`, `fig-noise-and-length`, `fig-needle-frames`, `fig-needle-tracks` | simulated captures and generated frames |
| SA5 `fig-agent-evidence` | ranges of simulated throws |
| SA5 `fig-two-routes` | the log of two routes of runs on the simulated throw; the ranges found decide the next angle |
| SA6 `fig-campaign-steps`, `fig-adaptive-against-sweep` | runs on the simulated bench; the readings decide the next frequency |
| SA7 `fig-hunt`, `fig-constraint-witnesses` | integrated oscillators |
| SA8 `fig-explanation-picture` | an integrated fall |
| SA8 `fig-explanation-intervals` | recorded predictions, as ratios to the exact solution of the fall |
| SA9 `fig-frequency-response`, `fig-ringdown`, `fig-amplitude-response`, `fig-routes` | the simulated bench |

**Physical model discovery through active experiments**

| Figure | What its data are |
|---|---|
| D1 `fig-force-probes`, D3 `fig-unlearning` | readings of a simulated force, and fits to them |
| D4 `fig-transfer`, D5 `fig-predictive-test` | errors against simulated worlds |
| D14 `fig-step-errors`, `fig-sweep` | derivatives and fits of simulated trajectories |
| MD1 `fig-condition-errors`, `fig-tank-conditions` | errors against simulated systems |
| MD2 `fig-profiles`, `fig-residuals`, `fig-rlc-impedance` | fits to simulated noisy data |
| MD3 `fig-pareto`, `fig-noise-sweep`, `fig-grammars` | searches over simulated periods of a pendulum |
| MD4 `fig-held-out`, `fig-singular-values`, `fig-missing-state` | integrated oscillators |
| MD5 `fig-degradation`, `fig-equivalent-explanations` | simulated noisy readings, and errors against their law |
| MD6 `fig-disambiguation`, `fig-extensions` | simulated falling spheres |
| MD7 `fig-verdicts`, `fig-burgers-totals` | conserved quantities along simulated motion |
| MD8 `fig-design`, `fig-strategies` | simulated readings, and the fits to them |
| MD9 `fig-generalisation`, `fig-thermal-transfer` | errors against simulated worlds |
| MD10 `fig-equivalent-networks` | two circuits in closed form |
| MD10 `fig-discriminability` | the distance of two circuit models, and the outcomes of sessions on their simulated readings |

The six Lean figures (L1 to L6) compare a formula with integrated or sampled
motion and stay `simulated`. The courses were not part of this Issue.
