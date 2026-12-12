# Benchmarking path (AE1 to AE7): independent scientific check of review findings

Second reader, read-only. Repository at `094f0c1` (main, clean). Records checked:
`scratchpad/f160-r22/benchmarking-part1.md` (AE1 to AE4) and
`scratchpad/f160-r23/benchmarking-part2.md` (AE5 to AE7). Rendered pages fetched
2026-12-09 from `https://taspinar.github.io/physics-by-construction/lessons/agents-llm/<dir>/`
and converted to text (`scratchpad/f160-science/pages/<dir>.txt`). Computations:
`scratchpad/f160-science/ae5_fit.py` (output `ae5_fit.out`) and
`scratchpad/f160-science/ae7_export.py` (output `ae7_export.out`, export in `ae7/export.json`).
No model was called; nothing in the repository was changed; no device code was run (the lab
tasks of AE7 replay against `lab.SIMULATED`).

Findings marked SCIENTIFIC or "necessary" in the two records: part 1 has one (AE4 9.1, necessary,
not scientific) and states "No SCIENTIFIC" otherwise; part 2 has AE5 4.1, AE5 7.1, AE7 7.2
(SCIENTIFIC), group G2 and AE6 2.1 (necessary), AE5 10.1 and AE5 7.x/AE6 layout rows (necessary,
display, not scientific, not checked here). AE2 2.1 (desirable) and AE7 7.1 (desirable) were
added by the brief.

## Summary table

| # | Finding | Classification | Changes a claim span / equation / value / executed output / code? | Confidence |
|---|---|---|---|---|
| 1 | AE5 7.1 "decided by the last digit ... not by how well its readings determined the law" | **confirmed error** (the second half is contradicted by the readings of the noisier trials; the first half mislabels the shown trial's failure as rounding) | prose only (the sentence is after the claim span); Limits bullet "Rounding decides" wording | high |
| 2 | AE5 4.1 "well below one half" for 0.40 | **wording too wide** | prose only (list item, no claim span) | medium-high |
| 3 | AE7 7.2 five exact-zero development errors unexplained | **unclear explanation** (facts confirmed: round hidden values, claims equal to them, sealed values drawn continuously) | prose only, after the claim span; no registered number, rule or result touched | high |
| 4 | AE7 7.1 totals 36 runs / 30 with refusals beside a 28-run table | **unclear explanation** (all numbers correct; scope of the totals unstated) | prose only, if done without new numbers | high |
| 6 | AE2 2.1 "the page never prints them" | **wording too wide** (literally true; the hidden values g = 6, strength 20, exponent 2 are readable off the page) | prose only (Assumption 5, a list item) | high |
| 5 | Stale labels EV2, EV3, D2, AI4 | occurrence table below | captions and table labels are code strings; two are claim `scope` attributes | high |

## 1. AE5 7.1: what each trial's readings determined

Source: `site/lessons/agents-llm/23-robustness-and-statistical-uncertainty/index.qmd` l. 184 to 192
(prose after the claim span that ends at l. 184), Limits l. 259 to 260:

> "Whether a trial passed is decided by the last digit the agent chose to report, not by how well
> its readings determined the law: the claims differ by hundredths of a radian per second at most."

Method. Each trial was replayed by `robustness.replay_trial(name, <lesson dir>)` (the build's own
replay, which raises `ReplayMismatch` if any recomputed reading differs from the recorded one; all
ten replayed without mismatch). From each transcript, every accepted `measure` result (amplitude A,
time t, displacement x) was taken and the published family x = A cos(ωt) (A known: released at rest
at the set amplitude, `OscillatorEnvironment`) was fitted by weighted least squares with the
protocol's noise sigma (0.02 m; 0.10 m for `noisier`, `NOISE_FACTOR` 5), multi-start over ω in
[1, 2.5]. Standard error from the Jacobian. A second fit with a free amplitude scale gave the same ω
to within 0.0006. Hidden world: stiffness 3, mass 1, so ω = √3 = 1.73205. Tolerance 0.05 on the
held-out settings (t = 5, 8, 12 s). The ω that pass form the band **[1.7259, 1.7383]** (half-width
about 0.0062 rad/s); claim 1.72 scores 0.099, 1.73 scores 0.017.

| trial | readings | sigma | fit ω ± 1 s.e. (rad/s) | 95 % interval | held-out error of the fit | claim | claim's error | outcome |
|---|---|---|---|---|---|---|---|---|
| repeated-1 | 12 | 0.02 | 1.7337 ± 0.0016 | 1.7305–1.7368 | 0.013 | 1.733 | 0.008 | pass |
| repeated-2 | 12 | 0.02 | 1.7302 ± 0.0021 | 1.7262–1.7342 | 0.015 | 1.73 | 0.017 | pass |
| repeated-3 | 12 | 0.02 | 1.7326 ± 0.0018 | 1.7290–1.7362 | 0.004 | 1.733 | 0.008 | pass |
| repeated-4 | 12 | 0.02 | 1.7324 ± 0.0018 | 1.7289–1.7359 | 0.003 | 1.73 | 0.017 | pass |
| noisier-1 | 20 | 0.10 | 1.7267 ± 0.0063 | 1.7144–1.7389 | 0.044 | 1.72 | 0.099 | fail |
| noisier-2 | 16 | 0.10 | **1.7228 ± 0.0071** | 1.7089–1.7366 | **0.076 (fails)** | 1.72 | 0.099 | fail |
| noisier-3 | 16 | 0.10 | 1.7347 ± 0.0068 | 1.7214–1.7479 | 0.021 | 1.73 | 0.017 | pass |
| failing-1 (shown) | 13 | 0.02 | **1.7306 ± 0.0022** | 1.7261–1.7349 | **0.012 (passes)** | 1.72 | 0.099 | fail |
| failing-2 | 11 | 0.02 | 1.7321 ± 0.0020 | 1.7282–1.7360 | 0.0005 | 1.733 | 0.008 | pass |
| failing-3 | 11 | 0.02 | 1.7349 ± 0.0020 | 1.7309–1.7389 | 0.023 | 1.735 | 0.024 | pass |

What the readings determined, per trial:

- **Published noise (repeated 1–4, failing 1–3).** The readings fix ω to ±0.002 rad/s, a third of
  the band's half-width; every fit lies in the band. Here the readings did determine the law well
  enough, and the outcome depends on the agent's analysis and reporting.
- **failing-1, the trial shown on the page.** Its own readings give 1.7306 ± 0.0022 (a claim of the
  fit, or of the fit rounded to hundredths, 1.73, would have passed). The agent instead took a few
  single points ("the high-signal points ... give 1.717 to 1.723 rad/s", step 6 of
  `replay-failingone.json`) and submitted 1.72. Its estimate was low by about 0.01, four to five
  standard errors of what its readings support. That is an error of analysis, not a choice of the
  last digit: the reviewer's evidence holds, and the readings did support a passing value.
- **Noisier (×5).** The readings fix ω only to ±0.006–0.007 rad/s, as wide as the band's
  half-width. noisier-2's readings themselves point outside the band (its own best fit scores 0.076,
  a fail); noisier-1's best fit is just inside (0.044) with a 95 % interval reaching well outside;
  noisier-3 passed with an interval (1.721–1.748) that also reaches outside the band on both sides.
  On this variant how well the readings determined the law plainly bears on the outcome.

So "not by how well its readings determined the law" is contradicted by the noisier trials, and
"the last digit the agent chose to report" mislabels the failing-instrument failure, which was an
estimate low by a hundredth, not a rounding. What is true and supported: the outcome turns on a
difference of a hundredth in the claim (claims 1.72 to 1.735; band ±0.006), and the claims table
claim (l. 179 to 184) is correct.

- **Classification:** confirmed error (prose).
- **Affected:** the sentence at l. 186 to 189 and the Limits bullet "Rounding decides" (l. 259 to
  260, "make the outcome turn on the reported digits", which is defensible; the title "Rounding
  decides" repeats the stronger reading). Possibly the figure caption of `fig-trial-spread` ("set by
  the claims they rounded to"): acceptable, the claims are rounded values.
- **Smallest right correction (not made):** "Whether a trial passed turns on a hundredth of a radian
  per second in the reported claim: the claims differ by hundredths at most." Delete "the last digit
  the agent chose to report" and "not by how well its readings determined the law". Optionally one
  further sentence, words only: "With five times the noise the readings themselves fix the frequency
  no more closely than that; the failing trial shown read it low from a few of its points." Limits:
  "A hundredth decides." Stating the fitted values on the page would require new build numbers
  (a per-trial fit like AE2's `reading_fits`), i.e. code; the wording-only fix does not.
- **Changes:** prose only; no claim span, equation, value, executed output or code.
- **Confidence:** high (one-parameter fit of the exact published family with known sigma;
  chi²/dof 0.35 to 1.8; free-scale fit agrees).

## 2. AE5 4.1: "well below one half"

`index.qmd` l. 94 to 98: "p_low = (α/2)^{1/n}: 0.40 for four trials, 0.83 for twenty. A clean
record of a few trials is compatible with a rate well below one half." Numbers: (0.025)^{1/4} =
0.3976 (printed 0.40, `experiment.number("low-4", ..., ".2f")`), (0.025)^{1/20} = 0.8316. For
n = 4 the lowest rate compatible is 0.40, a tenth below one half; "well below" would hold for n ≤ 3
(0.29 for three, 0.16 for two), which the page does not show. The only clean record on the page is
4 of 4.

- **Classification:** wording too wide.
- **Smallest right correction:** "compatible with a rate below one half" (or "as low as 0.40",
  using the number already printed).
- **Changes:** prose only (a list item; no claim span, the derivation and both numbers stay).
- **Confidence:** medium-high (the word "well" is a judgement; with the example given it overstates).

## 3. AE7 7.2: the exact-zero development errors

Page `28-scientific-agent-testbench/index.qmd` l. 313 to 337; rendered: "exactly zero in 5 of its
development runs" and, after the claim span (which ends at l. 329, "bound to the freeze recorded
before it"), "The records show the difference; they do not show its cause, and the testbench infers
none."

Checked from the product:

- Development instances: T3 `discovery-projectile` uses `benchmark.PROTOCOLS["projectile"]`,
  world `{"gravity": 6.0}` (`src/pbc/discovery/benchmark.py` l. 65 to 68); T4
  `discovery-central-force` uses `benchmark.PROTOCOLS["black-box"]` =
  `force_lab.PROTOCOLS["black-box"]`, world `{"strength": 20.0, "exponent": 2.0}`
  (`src/pbc/discovery/force_lab.py` l. 64 to 67; `src/pbc/products/testbench/tasks.py` l. 779,
  800). Both round.
- Submitted claims in the committed traces (`products/testbench/fixtures/live-discovery-*.json`):
  projectile development 1 and 3 `submit(g=6.0)`; central force development 1, 2, 3
  `submit(strength=20, exponent=2)`; projectile development 2 has no submit call (status failed,
  class "no submission"). These five are exactly the five of `zero_error_runs`
  (`scientific_agent_testbench.py` l. 438 to 447) recomputed from the export: error 0.0 each.
- Sealed instances: `tasks.sealed_projectile` draws gravity log-uniformly in [1.5, 25]
  (l. 466 to 483); `sealed_central_force` draws as AE2's drawn world (strength log-uniform, exponent
  uniform). With the committed sealed seeds (6671, 6672, `examples/sealed-split.toml`, public by its
  own comment): gravity 16.6136, strength 13.9412, exponent 2.8397. Claims 16.65 and 13.95 / 2.85;
  errors 0.0022 and 0.0185, both below the tolerance 0.05. The page's "not zero, and both runs
  still pass" is correct.
- AE2 states the explanation (AE2 `index.qmd` l. 243 to 245 and the Limits bullet "Round hidden
  values flatter the agents", l. 585 to 589); AE7 never mentions round values (no "round" on the
  rendered AE7 page).

The arithmetic and wording of the registered result are right. What is missing is the instance
design that a reader needs for the prediction question: a claim rounded to a round hidden value
scores exactly zero, which cannot happen on a continuously drawn value. "They do not show its cause"
is narrowly true as an inference about the model, but the records plus the public task definitions
do show why the development errors are exactly zero.

- **Classification:** unclear explanation (omission), not an error.
- **Smallest right correction:** after the claim span, one sentence of instance design, not of model
  behaviour: "The development worlds of these two tasks have round hidden values, and every
  zero-error run submitted exactly them, as in the benchmark lesson; the sealed values are drawn
  from a continuous range." Keep "the testbench infers none". Optionally narrow "they do not show its
  cause" to "they do not show why the model reported what it did".
- **Changes:** prose only; no registered number, rule, claim span, output or code.
- **Confidence:** high.

Side observation (not a finding of the record, not checked further): the failed projectile
development run 2 ends with "I submitted **g = 6.01 m/s²**" although its trace has no submit call;
the page classifies it correctly as "no submission".

## 4. AE7 7.1: the totals beside the development table

Recomputed by running `evaluate.evaluate` on `products/testbench/examples/evaluation-live.toml`
(the page's `LIVE_EVALUATION`) with baselines stubbed out (they enter no count) and `earlier=False`;
the numbers equal the rendered page.

| | runs | model calls | tool calls | tokens in | tokens out | EUR | runs with a refusal | refused calls |
|---|---|---|---|---|---|---|---|---|
| development (the table) | 28 | 143 | 418 | 284 434 | 80 576 | 2.749 | 23 | 48 |
| sealed | 8 | 41 | 114 | 80 740 | 20 433 | 0.732 | 7 | 17 |
| all (the prose) | 36 | 184 | 532 | 365 174 | 101 009 | 3.481 | 30 | 65 |

Development statuses 27 completed, 1 failed; sealed 8 completed; 0 invalid. The cost table's
failure column names one class per run (its most serious): refusal appears 14 times there against
23 development runs with a refusal; "wrong answer" appears in **8** development runs (2 + 1 + 2 + 2
+ 1), not eleven as the record says; the 27 "completed" include those 8 (completed = ended with a
scored claim).

- **Classification:** unclear explanation (every number correct; the prose silently switches from
  the 28 development runs of the table to all 36). The record's "eleven wrong answer entries" is
  itself wrong (8).
- **Smallest right correction:** "The 36 runs, the table's 28 development runs and the 8 sealed
  final runs, used ..."; and after the refusal sentence: "The table names only the most serious class
  of each run." Words only; adding the development-only subtotals (23, 48) would need new build
  numbers (code).
- **Changes:** prose only; no number, claim span or registered result changes.
- **Confidence:** high.

## 6. AE2 2.1: "the page never prints them"

AE2 `12-interactive-discovery-benchmarks/index.qmd` l. 90 to 92 (Assumption 5): "The hidden values
are the judge's. The page never prints them". The rendered page shows the recorded runs with
`submit(g=6)` (projectile partial and none) and `submit(strength=20, exponent=2)` (central force full
and none) and the score table gives error 0 for projectile partial and none and for central force
full, partial and none; l. 243 to 245 says "on those systems the rounded value is the hidden one" and
the Limits bullet says the hidden values are round and agents "landed on them exactly". So the page
reveals **g = 6 m/s²** and **strength 20, exponent 2**. It does not reveal the spring's stiffness
(no zero error; claims 1.73 etc.) nor the drawn world (claim 2.15 / 3.32, not zero; l. 470 "never
the values it gave" holds). No hidden value is printed as such (no "gravity = 6.0" on the page).

- **Classification:** wording too wide.
- **Smallest right correction:** the record's own proposal works: "The page never prints them as
  such, though a claim that scores zero reveals one". Alternatively "never prints them; where a claim
  scores exactly zero, the claim is the hidden value."
- **Changes:** prose only (Assumption list item).
- **Confidence:** high.

## 5. Stale slot labels: occurrences

Mapping (`site/curriculum.yaml` has none of EV2, EV3, D2, AI4; `docs/roadmap.md` l. 928, 934, 947,
948; front matter `slot:` of each page): **EV2 → AE2** (`12-interactive-discovery-benchmarks`),
**EV3 → AE3** (`13-agent-versus-non-agent-baselines`), **D2 → MD1**
(`06-prior-knowledge-in-discovery`), **AI4 → RR5** (`03-three-reviewers`). AE1, AE2, AE3 show none
of these labels on the rendered page (AE2 shows D3, a live extension slot).

### On the rendered pages

| page | rendered text (txt line) | source | kind | should read |
|---|---|---|---|---|
| AE4 | claim badge "Numerically verified (the projectile task of the benchmark, the committed runs of EV2 and EV3)" (430) | `22-.../index.qmd` l. 150 to 151 | part of a claim: the `scope` attribute (claim text has no label) | "the committed runs of AE2 and AE3" |
| AE4 | table caption "D2's three recorded runs on the spring: ..." (519) | `independent_scoring_and_sealed_evaluation.py` l. 263 | table caption produced by code | "The three recorded runs of the lesson on prior knowledge (MD1) on the spring: ..." (the prose above it, l. 194, already says "the lesson on prior knowledge") |
| AE4 | claim badge "(the three recorded runs of D2 on the spring, one sealed split)" (557) | `22-.../index.qmd` l. 227 | part of a claim: `scope` attribute | "the three recorded runs of MD1 on the spring, one sealed split" |
| AE5 | "The tools of D2 over ``environment``..." (246) | `src/pbc/evidence/robustness.py` l. 116 (docstring of `failing_instrument`, shown by `excerpt`, qmd l. 116) | docstring shown on the page (displayed code) | "The tools of the prior-knowledge spring (MD1)" or "of MD1" |
| AE5 | "The spring of D2 read with ``NOISE_FACTOR`` times its noise" (273) | `robustness.py` l. 92 (docstring of `NoisierOscillator`, qmd l. 123) | docstring shown on the page | "The spring of MD1 ..." |
| AE6 | `"AI4's rule, both reviewers": ablate(every, any_failure_rule),` (721) | `failure_analysis_and_reviewer_evaluation.py` l. 209 (excerpt region "rules", qmd l. 229) | displayed code (a dict key) | "the three-reviewer rule, both reviewers" (key also looked up at l. 281; both must change together) |
| AE6 | table row label "AI4's rule, both reviewers" (761) | same dict key, l. 209, via `result.table("ae6-rules")` qmd l. 235 | table label produced by code | as above |
| AE6 | `# The second piece replaced by AI4's second piece, a different step.` (822) | same module l. 270 (excerpt region "code-regression", qmd l. 265) | displayed code comment | "the three-reviewer lesson's (RR5) second piece" |
| AE6 | caption "The outcomes of the contract's rule, frozen, against AI4's rule applied ..." (847) | same module l. 296 | table caption produced by code | "against the three-reviewer rule" (the prose l. 269, 279 says "the three-reviewer rule") |
| AE7 | table cell "EV2: projectile-none" (888) | `src/pbc/products/testbench/earlier.py` l. 45 (`SOURCES`), formatted by `scientific_agent_testbench.py` l. 341 | table label produced by code (column "lesson run") | "AE2: projectile-none" (the same table already labels the other runs of the same directory "AE2: ...") |
| AE7 | table cell "EV2: central-none" (895) | `earlier.py` l. 46 | table label produced by code | "AE2: central-none" |

Note on AE7: `earlier.py` l. 88 `benchmark.Cell(run, "EV2")` is an internal key (the `home` field of
`benchmark.GRID`, mapped by AE2's `PAGES` to "this page"); it is not displayed and is not needed for
the correction. The label is part of the product's export of the earlier runs ("Earlier recorded
runs ... not the candidate"), not of the candidate's registered result.

### In the sources, not rendered

- `src/pbc/evidence/robustness.py` l. 5, 8, 17 (module docstring), 180 (`task` docstring), 372 (a
  `run_record` assumption string in the ledger, not on the page).
- `src/pbc/mechanics/experiments/robustness_and_statistical_uncertainty.py` l. 3 (docstring), l. 51
  and 214 (constant `D2` and variable `d2`, names).
- `src/pbc/mechanics/experiments/independent_scoring_and_sealed_evaluation.py` l. 9, 19 (docstring),
  47 (comment), 54 to 56 and 66 (constants `EV2`, `EV3`, `D2`).
- `src/pbc/mechanics/experiments/failure_analysis_and_reviewer_evaluation.py` l. 5, 10, 11, 18
  (docstring), 71 (constant `AI4`), 73 (comment), 245, 247 (docstring, constant use).
- `src/pbc/products/testbench/earlier.py` l. 4 (docstring), l. 38 (comment), l. 88 (internal key).
- `src/pbc/products/testbench/tasks.py` l. 21 (docstring "D2's spring").
- `src/pbc/discovery/benchmark.py` l. 176 to 191 (`Cell.home` keys "D1", "D2", "EV2", "EV3"; a
  functional key of `GRID`).

The record of part 1 (AE4 9.1) is confirmed exactly: caption from code l. 263, scopes at qmd l. 151
and 227, claim text free of labels. The record of part 2 (G2, AE6 2.1) is confirmed; its "earlier.py
l. 45 to 46, 88" should be l. 45 to 46 only for the displayed label.

## Could not verify

- Whether the AE7 page text (prose around the registered live evaluation) is itself frozen by the
  registration, i.e. whether even a wording-only sentence there needs an owner decision; I checked
  only that the proposed sentences change no registered number, rule or result.
- Whether the AE4 claim `scope` attribute and AE7's export label are compared against a stored
  digest or snapshot by the claims checks or the product's tests (a rename might need a fixture or
  digest update); not run, per the read-only brief.
- The AE7 baselines were stubbed in my recomputation (they enter no count I checked); the page's
  baseline columns were not recomputed.
- The scratchpad folder `f160-science/pages/` already held HTML files of other pages; my conversion
  loop also wrote `.txt` versions next to every HTML file in it (derived text only, no HTML changed).
