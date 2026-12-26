# Batch C5: the four method paths and Lean (Issue #795)

What the batch changed in the lessons on scientific method, law discovery,
autonomous research, benchmarking, and Lean, with the calculation or the
source of each corrected statement and each added step, and every executed
output that differs from `main` at 70d2471d. The 46 experiments of these
lessons were run on both trees and their `results.json` and figures compared.

**No physical value and no verdict of `main` changes.** The outputs that
differ are new, moved to another place, written with other digits, or carry
the lesson's own word for a system. Two claims name another piece of evidence;
no claim changes its text.

## Corrected statements and added steps

| Row | Old | New | Calculation or source |
|---|---|---|---|
| X7 (L3) | the docstring says that x and v cannot grow without limit | it says that the statement alone sets no bound on x and v, for which the form must also be zero only at x = v = 0 | The Lean statement is `0 ≤ …`; a form that is not negative can still be zero along a line, and there the motion could grow. Only the docstring changed, and `scripts/check-lean.sh` passes |
| MD2-4.1 (MD2) | the step response stands only in the code | v_C(t)/(1 V) = 1 − e^(−αt)(cos ω_d t + (α/ω_d) sin ω_d t), ω_d = √(ω₀² − α²), before the listing | `step_by_rates`, term for term. It solves v″ + 2αv′ + ω₀²v = ω₀² with v(0) = v′(0) = 0: v(0) = 1 − 1, and v′ = e^(−αt)(α²/ω_d + ω_d) sin ω_d t, zero at the start |
| D1-7.1 (D1) | strength "20" in the table beside "does not land exactly on the round numbers"; the held-out error as a third row | "20.00"; the error, 0.0058, in the sentence that reads it | the same fit, two more figures |
| LAWDISC-P3-G10 (D3, D4, D5) | the baselines in two tables | one table, with the column of probes or configurations; the agent's error in the prose | The errors: D3, the agent 0.00417, least squares 0.00295 and 0.00127, sparse identification 0.158, the inverse square 1.91. D5, the agent 0.00025, least squares 0.00018, the two that failed 0.1 and 0.17, "hundreds of times" the agent's: 400 and 680 |
| review 01, MIN1 (SA2) | the solution of "A fault of your own": "The three failures are one fault seen three ways" | "The two failures are one fault seen two ways" | The table `one-acceleration` above it: only `convergence-order` and `bounded-energy` fail. Held by `test_one_acceleration_fails_the_two_checks_the_solution_names` |
| review 02, MIN1 (RR4) | the new exercise on the tangent says of its table that the difference is negative | in the first row the two agree to a tenth of a per cent; in every row below it the difference is negative | +0.05 per cent at 0.5 m/s, shown as 0.1, and −0.2 to −6.0 below it. Held by `test_the_tangent_overestimates_the_spread_of_large_uncertainties` |
| L5-6.1 (L5) | two series on each other | a second panel with the circles minus the line, in nanoseconds; "What is left between the two … is the error of the numerical integration" | The largest difference is 5.6 × 10⁻⁹ s. The theorem gives the equality for the exact solution, so what is left comes from the integration |
| MD10, RR8, AE7, SA9 (Y3) | "The lessons of this path built …" | the decision the reader must make, then one sentence of recap | words only |

## New exercises

**RR4-8.1, how far the tangent reaches.** The 200 launches of the page, their
speed draws scaled to larger uncertainties. The simulated spread minus the
tangent's, in per cent of the tangent's: +0.1 at 0.5 m/s, −0.2 at 2, −1.0 at 4, −2.3 at 6,
−3.9 at 8, −6.0 at 10. The range is simulated at 100 speeds and read between them;
simulating all 1,200 launches gives the same table to every digit shown and takes
ten times as long. The scatter of a standard deviation from 200 draws is
100/√(2 · 199) = 5.0 per cent, so only 10 m/s, 33 per cent of the speed,
passes it. The solution says that the range climbs most steeply near the
lesson's own speed; the slope dR/dv at 42.5°, in m per m/s:

| v (m/s) | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| dR/dv | 0.99 | 1.83 | 2.43 | 2.79 | 2.94 | 2.95 | 2.87 | 2.75 | 2.44 | 2.14 |

**MD4-8.1, when one mass is enough.** The state test of the page at the
couplings 1.5, 0.5, 0.1, and 0 per second squared, with the first mass alone:
largest differences 1.46, 0.46, 0.104, and 0.0999 of the rms acceleration,
against the limit 0.2. It fails, fails, passes, and passes; the equation found
at 0.1 is a = −4.11 x₁, and without a coupling a = −4 x₁, the true spring.

**The self-checks of SA2, SA7, MD8, and RR5** use what the pages show: the
stopped clock that only `clock` catches, the hunt that ends without a
counterexample, the design whose score is below the threshold, and the failed
check that stands against two passes.

## Changes in the claims and their evidence

- AE6, the claim on the missed errors and false alarms: the text is unchanged;
  its evidence is `ae6-sessions fig-review-outcomes`, because the decisions
  stand in the figure and no longer in the table `ae6-cases`.
- D5, the evidence attribute that named `d5-comparison` names `fig-predictive-test`,
  `d5-score`, and `d5-baselines`, which hold the same values.

## Executed outputs that differ

| Lesson | Output | Old | New |
|---|---|---|---|
| D1 | table `d1-probe-fit` | strength 20; a row for the held-out error | strength 20.00; the error is the number `fit-error`, 0.0058 |
| D3 | table `d3-comparison`; `d3-baselines` | two tables | one, with the column "probes" (20); number `agent-error` 0.00417 |
| D4 | table `d4-comparison`; `d4-baselines` | two tables | one, with the column "probes" (20) |
| D5 | table `d5-comparison`; `d5-baselines` | two tables | one, with the column "configurations" (12); number `agent-error` 0.00025 |
| SA6 | tables `campaign-result`, `resumed-vs-uninterrupted` | 0.062354, 0.0628294, 7.12908e-06, 1.40222e-05; "f0" | 0.062, 0.063, 7.1e-06, 1.4e-05; "f₀" |
| SA6 | tables `adaptive-vs-sweep`, `more-repeats` | "f0" in the headers and a caption | "f₀" |
| SA5, MD2 | tables `two-routes`, `rlc-correlation` | an empty header cell | "quantity", "estimate" |
| RR3 | table `review-log` | ten rows; annotator, date, and status in columns | nine rows of claim, passage, and label; the constant cells once in the caption; the entry that waits for a person in the numbers `waiting-…` |
| AE1, EV2, EV3 | tables `ae1-profiles`, `ev2-…` (5), `ev3-…` (5) | "oscillator" | "spring"; the identifier of the environment, the protocol, and the recordings keep "oscillator" |
| AE5 | table `ae5-rates` | the caption ends with the caveat on the failing instrument | without that sentence, which the page says after the claim |
| AE6 | table `ae6-cases` | the 32 decisions in letters | piece, what it is, and its truth |
| RR4 | table `large-uncertainties`, numbers `parting-sigma`, `parting-share` | — | new exercise |
| MD4 | table `weaker-coupling` | — | new exercise |
| SA2 | tables `verlet-findings`, `verlet-convergence`, `one-acceleration`, `report-findings`, `submission-findings` | printed blocks | tables with the same cells; the reports keep their other lines, with one line per call that reproduces a finding. In `verlet-findings` and `one-acceleration` the claim of each check stands beside its evidence |
| SA7 | tables `bounds`, `smallest-counterexample` | printed blocks | tables with the same values; "refused:" before each reason; whether each drift is within the limit |
| SA7 | number `coarsest-drift` | "about 3.86" typed by hand | 3.86 |
| RR5 | table `every-check` | a printed block | a table with the same cells |

SA2, SA7, and RR5 are in this list because a page of format 2 prints no block
of numbers.

## Figures

**New:** RR4 `fig-flume-record`, the committed sample of the flume at gauge
five.

**New panel, same values:** RR2 `fig-plan-results` (one per plan, around the
maximum); RR8 `fig-firas-spectrum` (the residuals without the two highest
wavenumbers); L5 `fig-countdown` (the difference).

**Redrawn in one column** (RESEARCH-P2-G3): RR5 `fig-investigation-roles`, RR6
`fig-follow-up-chain`, RR7 `fig-report-trace`; the same boxes and arrows, on
the new canvas `pbc.authoring.diagrams.column`.

**Redrawn in the figure language, same values** (BR-V-01, BR-V-05): RR3
`fig-retrieval-ranks`; RR4 `fig-branch-shifts`; RR6 `fig-ablation-brackets`;
RR7 `fig-report-checks`; SA6 `fig-adaptive-against-sweep`,
`fig-campaign-steps`; MD4 `fig-missing-state`; AE1 `fig-probe-information`;
AE2 `fig-benchmark-errors`; AE3 `fig-agent-versus-baselines`,
`fig-knowledge-control`; AE4 `fig-evaluator-scores`; AE7
`fig-testbench-per-task`; L4 `fig-two-sides`; L6 `fig-energy-change`; SA5
`fig-two-routes`; SA9 `fig-routes`, `fig-amplitude-response`,
`fig-pilot-discrepancy`.

**Words and limits that changed in them** (symbols in place of ASCII maths
apart): "spring" for "oscillator" in AE2 `fig-benchmark-errors` and AE3
`fig-agent-versus-baselines`, and for "spring (oscillator)" in AE3
`fig-knowledge-control`; "error 0: claim equals hidden value" for "error 0:
the claim equals the hidden value" (AE3); the title "spring: development, then
sealed" for "spring: development, then one sealed evaluation" (AE4); "direction
length" for "length of the direction" (L6); "Gain residual, model − measured"
for "Residual of the gain, model - measured" (SA9 `fig-pilot-discrepancy`);
"blackbody at the fitted T₀" for "blackbody, fitted T" (RR8). Two figures have
wider limits, for a label off the data: RR4 `fig-branch-shifts` ends at 45 s and
not at 42 s; AE3 `fig-agent-versus-baselines` ends at 20 and not at 10 on the
error axis, with a little more room beside the first and last environment.

**Exact first, computed second** (BR-V-06): in L5 `fig-countdown` the line of
the theorem and the zero line under it take the first colour and the circles
of the integrated inspiral the second, where the line had the second and the
circles were black; in L6 `fig-energy-change` the curve of the Lean identity
takes the first and the sampled collisions the second, the reverse of `main`;
in SA6 `fig-campaign-steps` f₀ of the closed form takes the first and the
stages the next three. RR8 `fig-firas-spectrum` gives both measured series,
the monopole and the paper's residuals, the colour of the measurement; the
marker, a circle or a diamond, tells them apart. The other redrawn figures
compare no exact result with a computed one. No colours
change places in a figure that is not redrawn.

**Labels only** (BR-V-02): symbols in place of ASCII maths in MD10
`fig-equivalent-networks` and `fig-discriminability` (whose two titles are also
shorter: "Coupled pair against RLC circuit" and "Outcomes of the 40 sessions at
each k"), SA5 `fig-agent-evidence`, L2
`fig-momentum-residual`, D4 `fig-transfer`, MD3 `fig-pareto`, D14
`fig-step-errors`, MD4 `fig-singular-values`.

`fig-driven-convergence` (SA2) was corrected on `main` by #782, label test
included; nothing was left to do.

**Kept as they are:**

- The pictures shown to a model in recorded runs: AI6 `fig-picture-a` to `-d`,
  AE2 `fig-task-launcher` and `fig-task-spring`. They are inputs of those runs.
- The other conceptual diagrams, such as RR2 `fig-plan-stages`, RR3
  `fig-evidence-chain`, and SA6 `fig-checkpoint-and-resume`. They follow
  `pbc.authoring.diagrams` on its wide canvas, and no row names them.
- L2 `fig-momentum-residual` and MD3 `fig-grammars`: the lessons are not in
  the tables of the Issue, and their text is as small on a phone as on `main`
  (7.3 and 8.4 px).

**The size of the type.** By the measure of `docs/authoring.md` (a figure 306
CSS px wide on a 375 px phone) the smallest text of every redrawn or new
figure is 11.1 px. On the rendered page a figure is 299 px wide, and the same
text stands at about 10.8 px, as batch C1 found for every figure of the site.
The tests of `ROLLOUT_F160_C5` and `DATA_FIGURES` hold the first number. No
limit of `tests/support/figure_bounds.py` changed.

## The rows of the second review (#785)

- **Y4:** SA2, SA7, MD8, and RR5 are in format 2. The Limits of SA2 and RR5
  are made of sentences the pages had. Numbers typed by hand are computed,
  written as words, or marked as given; the captions and the alternative
  texts of `fig-hunt`, `fig-design`, and `fig-review-evidence` describe the
  shape without computed numbers. No claim was added to the pages that have
  none.
- **Y5:** AE1's heading "The runs measured here" is of the second level; L4
  links to "Run the code"; the three empty header cells have a word. W7 is
  another batch's.
