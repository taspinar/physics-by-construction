# F160 assessment: the method path Benchmarking (7 lessons), with the independent check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent check, (3) the two readers' full records. The capstone AE7 reports a sealed, registered live evaluation; nothing is proposed that touches a registered result, rule or number.

## 1. Compact triage summary

**After the independent check:** one confirmed error, two unclear explanations (numbers correct), two wordings too wide. All are prose.

| Lesson | Finding | Verdict |
|---|---|---|
| AE5 | "Decided by the last digit … not by how well its readings determined the law": fits to each trial's recorded readings show the shown failing trial's readings determine a passing value (1.7306 ± 0.0022); it submitted 1.72 from a few single points. With five times the noise the readings no longer fix the frequency closely enough. The prose names the wrong cause | confirmed error |
| AE7 | Totals (36 runs, 30 with a refusal) are 28 development plus 8 sealed runs; the table shows the 28. One clause | unclear, numbers correct |
| AE7 | Five exact-zero development errors unexplained: the development worlds have round values (6.0; 20, 2) and the agent submitted exactly those; the sealed values are drawn continuously | unclear, numbers correct |
| AE5 | "Well below one half" for 0.40 | wording too wide |
| AE2 | "The page never prints them" (hidden values): two can be read off zero-error submissions | wording too wide |

**Stale slot labels on the rendered pages** (EV2 → AE2, EV3 → AE3, D2 → MD1, AI4 → RR5): eleven occurrences: AE4 three (two in the scope attribute of a claim, one table caption), AE5 two displayed docstrings, AE6 four (displayed code, a row label, a comment, a caption), AE7 two table labels from code. Before any correction: establish whether AE4's claim scopes or AE7's labels are pinned by a digest, a snapshot or a test.

**Central:** the path has no introduction page (planned: F163 part 2), so its pages link to "Introduction: Classical mechanics"; the generated "live run" box offers OpenAI while every recorded trial is a Claude session; the replay shows "recorded = 1" unexplained.

**Other findings:** AE1's twelve-column profile table and AE5's ten-column trial table are cut off even at 1280 px, hiding the columns the claims rely on; AE2 is 40 000 px long, a quarter of it transcripts without a label of the condition; one system is called both "spring" and "oscillator"; AE7's ten-panel figure is unreadable at 375 px and the page carries project-internal words ("owner's decision", "pilot", "supervisor session"); AE4 promises that the next lesson collects a gap that AE5 does not collect; worked examples that end without answering the opening (AE1, AE3, AE6).

---

## 2. The independent check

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

---

## 3. The readers' records

---

# F160 assessment: the method path "Scientific agent evaluation and improvement" (benchmarking), part 1 (AE1 to AE4)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern) and the reader brief with its addendum.
Read-only: nothing in the repository was changed.

**Lessons assessed, in path order.** `site/curriculum.yaml` (path
`benchmarking`, positions 1 to 7) gives AE1, AE2, AE3, AE4, AE5, AE6, AE7.
The file numbers do not follow it (21, 12, 13, 22, 23, 24, 28). This part
covers the first four:

| Slot | Position | Directory (`site/lessons/agents-llm/`) | Page title |
|---|---|---|---|
| AE1 | 1 | `21-defining-scientific-quality` | Defining scientific quality |
| AE2 | 2 | `12-interactive-discovery-benchmarks` | An interactive discovery benchmark |
| AE3 | 3 | `13-agent-versus-non-agent-baselines` | The agent against methods without one |
| AE4 | 4 | `22-independent-scoring-and-sealed-evaluation` | Independent scoring, sealed evaluation, and provenance |

AE5 (`23-robustness-and-statistical-uncertainty`) was read as the
successor of AE4 (its opening and its references back).

**How the pages were read.** The published pages
(`https://taspinar.github.io/physics-by-construction/lessons/agents-llm/<directory>/`,
built from commit `094f0c1`, as their "Replay this experiment" box says)
were fetched with curl and read as rendered text (executed tables, claim
labels, captions, recorded transcripts, header and footer). Full-page
screenshots were taken with Playwright (Chromium) at 1280 px and 375 px and
read in clipped parts (the profile table and Figure 1 of AE1, the
transcripts and Figure 1 of AE2, Figure 2 of AE3, the sealed table and
Figure 1 of AE4, phone views of the AE2 transcripts). A probe measured page
height, listings, figures and sideways-scrolling tables; a second probe
measured the height of the recorded transcripts (`.agent-run`) apart from
the listings. Sources: each `index.qmd`, the experiment modules in
`src/pbc/mechanics/experiments/` and the excerpted functions of
`src/pbc/discovery/` and `src/pbc/evidence/`; `docs/teaching-calibration.md`
for AE3. `https://taspinar.github.io/physics-by-construction/courses/benchmarking/`
returns 404 and `site/courses/benchmarking` does not exist (planned).

**Measured page balance** (desktop 1280 px; "code" = all `pre` blocks,
which on these pages include the recorded model messages):

| Lesson | Page height (1280 / 375) | Code blocks / lines | Code share | of which transcripts | Figures | Figure share | Tables scrolling at 375 px |
|---|---|---|---|---|---|---|---|
| AE1 | 14 790 / 22 165 px | 10 / 91 | 17 % | none | 2 | 4.9 % | 2 (one also at 1280 px) |
| AE2 | 40 074 / 60 459 px | 57 / 425 | 35 % | 8 runs, 9 912 px (25 % of the page) | 4 | 3.8 % | 9 (one also at 1280 px) |
| AE3 | 20 565 / 29 413 px | 22 / 201 | 30 % | 3 runs, 1 452 px | 2 | 4.4 % | 5 |
| AE4 | 11 939 / 18 426 px | 11 / 85 | 19 % | none | 1 | 4.9 % | 2 |

No display equation on any of the four (inline mathematics only); nothing
overflows the page at either width (every wide element scrolls in its own
box).

**Earlier revisions under the principles** (rubric 0b.10): none of the four
was revised under F115, F116, F165 to F169, F175, F176 or F171. AE2 and AE3
come from F81 (#303), were re-slotted in the Part B migration (#379) and
edited in F149 (#567), which also wrote AE1; AE4 is from F150 (#577). AE3
was the AI-evidence calibration example of F168 (`docs/teaching-calibration.md`,
"AI evidence: AE3"), diagnosed and not revised.

---

## Group and site findings

Known site findings, seen again (one line each):

- **S1, header count.** Every page says "Course: Classical mechanics, lesson
  36 (37, 38, 39) of 56" above the slot row "AE1, number 1 of the 7 slots of
  the path": a path lesson shows a course count.
- **S2, Previous/Next follow the strand order, not the path.** AE1: Previous
  "Generalisation to unseen physical systems" (MD9), Next AE4, so AE2 and
  AE3 are skipped, while AE1's own text says, correctly by the curriculum,
  "The two lessons that follow this one on the path build these runs".
  AE2: Next AE3 (coincides with the path). AE3: Next "Discovering gravity
  from experiments", not AE4. AE4: Previous AE1, not AE3; Next AE5 (correct).
- **S3, opening far down on a phone.** The first paragraph starts at about
  2 200 to 2 300 px at 375 px (about 1 250 px on desktop).
- **S4, wide tables scroll sideways at 375 px**, captions inside the box are
  cut (18 tables over the four pages; listings also scroll, e.g. the
  one-line selection of `replay_grid` in AE2, screenshot `AE2-phone-08`).
- **S5, older figure form.** AE2 Figure 1 (`draw_benchmark_errors`,
  `plt.subplots(figsize=(6.4, 4.6))`, 7 pt legend and floor label).

New group findings:

**G1. The path has no introduction page (confirmed).**
- **Weakness:** Sequence without its frame.
- **Evidence:** `site/courses/benchmarking` does not exist and the published
  URL returns 404; the slot row of every lesson names the path
  "Scientific agent evaluation and improvement" with nothing behind it. AE1
  carries the frame alone: its subsection "The runs measured here" exists
  because the reader meets runs that AE2 and AE3 build later.
- **Action (E):** Write the planned path introduction under the rules of
  `docs/editorial-voice.md`, "Pages that are not lessons": the question of
  the path (when may a reader believe a score of a scientific agent?), why
  AE1 measures runs before AE2 builds them, and a pointer to AE7.
- **What stays:** The lessons. **Priority:** desirable (planned). **Status:**
  confirmed.

**G2. One system, two names (confirmed; the F168 calibration gap, still
present across the group).**
- **Weakness:** Terminology that does not match within and across pages.
- **Evidence:** The prose and captions say "spring"; tables, axes and the
  environment id say "oscillator". AE1 and AE3 patch it in prose ("a spring
  (the tables call it the oscillator)", "the spring, which the tables call
  the oscillator environment"); AE2's Figure 1 caption says "two claims on
  the spring" under an axis labelled "oscillator"; AE3's Figure 1 alt text
  says "oscillator", Figure 2's axis "spring (oscillator)"; AE4 says only
  "spring".
- **Action (B, central):** One display name for the environment in tables,
  axes and alt texts (e.g. "spring"), set where the environment's label is
  produced; then drop the two parenthetical patches.
- **What stays:** The environment id in code, every number and row.
- **Priority:** desirable. **Status:** confirmed.

**G3. The generated live-run box promises more than it runs (unconfirmed).**
- **Weakness:** Stated kind does not match the page (provenance of an AI
  lesson).
- **Evidence:** "Optional: the live run. It asks a language model to run the
  experiment again, with your own account. It needs an OpenAI account ..."
  (footer of AE1, AE2, AE3, AE4). Every recording on these pages is a Claude
  Code session (AE2, Limits: "The recordings are not API runs"). In AE1 the
  command is `python -m pbc.discovery.tasks world`, which reruns only the
  drawn-world task, not "the experiment" of the page; in AE2 the box repeats
  the lesson's own "Run the agents yourself" command.
- **Action (E, central; wording in the generator):** Say that the live run
  asks another provider's model, that its runs are new runs and not the
  recorded ones, and which task the command reruns.
- **What stays:** The commands, the "not verified" marker, the key handling.
- **Priority:** desirable. **Status:** unconfirmed (the generator was not
  read beyond the rendered text).

**G4. Selections whose names are not defined in the fragment.**
- **Weakness:** Selection that does not read as a fragment
  (`docs/authoring.md`, "A selection reads as a fragment").
- **Evidence:** AE1 `profiles` (`cell`, `name`, `condition`, `p`), AE2
  `drawn_world(experiment)` (`p`), AE3 `knowledge_pairs` (`cells`, `p`,
  `protocol`, `name`), AE4 `tampering` (`root`, `ledger`): each uses names
  set in the lines left out, and the sentence above does not name them.
- **Action (B):** Widen each selection to the line that defines the name, or
  name it in the sentence before.
- **What stays:** The selected lines. **Priority:** optional. **Status:**
  confirmed.

**G5. "Figure source" stands above its figure, and its first letter is
clipped.**
- **Evidence:** AE1 Figure 1, AE3 Figures 1 and 2, AE4 Figure 1: the
  `source_link(..., figure=True)` cell precedes the figure cell, so the link
  sits between the prose and the figure; at 1280 px the top of the "F" is cut
  (screenshot `AE1-desk-06`, crop `zoom-figsource.png`). The authoring rule
  places the link under the figure.
- **Action (B per lesson; the clipping E, central):** Move the link cell
  after the figure cell.
- **What stays:** The links and figures. **Priority:** optional. **Status:**
  confirmed.

**G6. Three names for the thing evaluated.** "contestant" (AE1), "method"
(AE3), "candidate" (AE4), "entry" (the code of AE2 and AE3). AE4 needs
"candidate" for its contract; AE1's "contestant" is used nowhere else.
Action (A): AE1 says "method" or "candidate"; or AE4 says once that a
candidate is what AE1 to AE3 called a method. Priority: optional. Status:
confirmed.

**G7. Worked examples end on a pointer or a procedure (pattern).** AE1 ends
on "The benchmark lesson shows the answers question by question."; AE2 and
AE3 on their "Run ... yourself" boxes. Recorded per lesson below.

---

## AE1, Defining scientific quality (`site/lessons/agents-llm/21-defining-scientific-quality/`)

- **Slot:** AE1, path position 1 of 7.
- **Archetype:** AI agent or evaluation (a measurement method applied to
  recorded runs and baselines).
- **Earlier revisions:** F149 (#567, written). None under the principles.
- **Central question (reader's statement):** When an agent "solves" a
  discovery task, what exactly did it do well, and how can a benchmark tell
  a sound inference from a lucky guess, an unfinished run or a well-chosen
  experiment?
- **Answer (reader's statement):** Only by measuring each quality apart from
  the replayed trace (correctness, consistency with the run's own readings,
  whether the readings held the answer, completion, cost, efficiency,
  interface errors, informativeness of the chosen settings, understanding
  by kind), never added into one number; the spring's two failures then sit
  between consistency with the data and accuracy far away, where one score
  cannot place them.

### 1. Introduction

No finding. The first paragraph is a real puzzle ("It may also have guessed
a round number that happened to be right, or finished with a wrong claim
after collecting everything it needed. One score cannot tell these apart"),
and the second states the evidence kind at once (recorded, replayed runs;
the model's words never read by a measure; two baselines the build runs),
as an agent lesson must. "The runs measured here" honestly handles the
forward dependency on AE2 and AE3. The missing path introduction is G1.

### 2. Language

**Finding 2.1**
- **Weakness:** Count that does not match the list (cryptic sentence).
- **Evidence:** "Measures of a run": "From the trace alone the build computes
  nine measures, each answering one question". The ninth, "Understanding on
  pictures", is not computed from a discovery trace; the lesson later says it
  "needs a different task".
- **Action (A):** "From the trace the build computes eight measures; a ninth
  needs a task of its own".
- **What stays:** The nine definitions and their order.
- **Priority:** optional. **Status:** confirmed.

Otherwise the prose is direct and varied ("A claim that contradicts the
run's own data was not inferred from it.").

### 3. Physical intuition

No finding. The one physical idea is given before its use and tied to the
figure: "how much a reading at time t can say about the frequency is
bounded by the amplitude times the time, |∂x/∂ω| = A t |sin ωt| ≤ A t ...
late readings at large amplitudes are the informative ones", and the claim
after Figure 1 says the same for the projectile ("the range depends on
gravity most at large speeds").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Unmotivated step (a formula stated without its reason).
- **Evidence:** "Physical-tool use": "the information is det(JᵀJ)^{1/p} for p
  parameters". Why the determinant (the inverse volume of the parameters'
  confidence region under least squares) and why the power 1/p (a scale per
  parameter, so that a ratio with a grid is comparable for one and two
  parameters) is not said; the reader is left to trust it.
- **Action (A):** One sentence before the formula: JᵀJ is what least squares
  inverts to give the parameters' uncertainty, its determinant measures how
  small the region of plausible parameters is, and the p-th root makes it a
  value per parameter.
- **What stays:** The formula, `information`, the ratio to the grid.
- **Priority:** desirable. **Status:** confirmed (absence observed).

### 5. Displayed code

**Finding 5.1 (optional)** The `profiles` selection uses names from the
lines left out (G4).

Otherwise no finding: `reasoning`, `probes_to_evidence` and `information`
are the three new measures, short and shown whole, with the degrees-of-freedom
rule explained in the sentence above; `disagreements` is mostly the
definitions of what is counted (its table call is seven lines);
`draw_probe_information` is a Source link and computes nothing the text
does not state (checked: contours of A t and the plotted settings; the
legend's information values come from `information`).

### 6. Figures

No finding. Figure 1 answers the question just asked (where did each run
measure, against the A t bound), in the current figure style, with marker
shapes and a legend that names each run's information; the caption states
the conclusion. Figure 2 is the launcher picture the next table is about.
Link placement: G5.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a pointer, no conclusion (G7).
- **Evidence:** The last prose before Limits: "The benchmark lesson shows
  the answers question by question."
- **Action (A):** Close "Worked examples" with a short paragraph that
  answers the opening: the runs that "solved" the projectile did so with
  supporting readings and informative settings; the spring's failures had
  the evidence and missed far away; a single score would have hidden both.
- **What stays:** Every claim and table.
- **Priority:** desirable. **Status:** confirmed.

The deliberate moment works: "Before reading the table, decide which of the
other measures it fails. Did it collect too little, or conclude badly from
enough?" stands directly before the profile table, and the claim after it
answers it. Kinds of result are kept apart throughout.

### 8. Exercises

No finding. Exercise 1 makes the learner compute the one-number average and
see what it hides (including that the rule for an undefined measure would
decide the ranking); exercise 2 asks why the grid has the same size and why
the derivatives are taken at the run's own fit. Different kinds, both on
the central idea. The self-check's wrong answers are the two tempting
readings (comparing systems, blaming refusals).

### 9. Connections

No finding in the text: it names what it takes (the prior-knowledge
conditions, the benchmark's protocols) and what AE2 and AE3 add, and "which
the next lesson on the path builds" is correct by the curriculum. The pager
contradicts it (S2). Terminology "contestant": G6.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the columns the claims read, even on desktop.
- **Evidence:** The profile table has twelve columns; at 1280 px it is
  1 195 px wide in a 793 px column (screenshot `AE1-desk-04`): "probes",
  "probes to evidence", "refused calls" and "information against a grid"
  are off-screen, and the claims after the table and after Figure 1 rest on
  exactly those columns. At 375 px only three columns are visible.
- **Action (C):** Split it into two tables (outcome measures: correct,
  reasoning, evidence, completed; resource and design measures: messages,
  calls, probes, probes to evidence, refused, information), recording the
  executed-output diff.
- **What stays:** Every row, value and dash.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 17 %, figures 4.9 %; the order on screen is the order of the
argument.

**Reading pleasure:** a pleasure to read where it argues (the opening, the
"What one score hides" interpretation, "a metric of efficiency that rewarded
stopping there would reward luck"); the twelve-column table that scrolls on
desktop and the abrupt end on a pointer are what hurt it most.

**Keep:** the opening puzzle; the evidence kind in the second paragraph;
"None of these is added to another"; the degrees-of-freedom distinction
between an agent's and a fitted claim; the A t bound and Figure 1; the
interpretation of the last row of the disagreement table; exercise 1.

---

## AE2, An interactive discovery benchmark (`site/lessons/agents-llm/12-interactive-discovery-benchmarks/`)

- **Slot:** AE2, path position 2 ("Building tasks and hidden test worlds").
- **Archetype:** AI agent or evaluation (benchmark construction with recorded
  runs, replay, baselines and a comparability check).
- **Earlier revisions:** F81 (#303), Part B migration (#379), F149 (#567:
  the diagram task and the drawn world). None under the principles.
- **Central question:** How do you build a benchmark of discovery whose
  results can be read side by side and checked by someone else, and which
  comparisons does it actually allow?
- **Answer:** Fix tasks, conditions and judge before any run, one protocol
  per system; replay and rescore every run, fit each run's own readings, set
  baselines with the same budget beside it, and let `comparable` refuse any
  pair whose protocols differ; with one run per cell the grid supports
  statements about its runs, not rankings. New task kinds keep the two
  properties: the build computes the answer and the tools cannot reach it.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (partly), and no acknowledgement of where
  the reader has just been (see 9.1).
- **Evidence:** Fourth paragraph: "The last part of the page adds two tasks
  of a kind the grid lacks: questions about pictures ... and a world whose
  law the judge draws at random". The first paragraph is a good question
  ("One system is one data point."), the third asks two real questions.
- **Action (A):** Keep the evidence-kind sentence of the fourth paragraph;
  replace the announcement of the last part by the reason (a grid of
  parameter recoveries cannot test reading a picture or a truth drawn after
  the design), or cut it.
- **What stays:** The first three paragraphs; the three kinds of result.
- **Priority:** optional. **Status:** confirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** A statement the page itself undoes.
- **Evidence:** Assumptions: "The hidden values are the judge's. The page
  never prints them". The score table shows error 0 for claims printed in the
  transcripts (projectile partial `submit(g=6)`, central force
  `submit(strength=20, exponent=2)`), and the claim below says "on those
  systems the rounded value is the hidden one": the reader can read the
  hidden values off the page.
- **Action (A):** "The page never prints them as such, though a claim that
  scores zero reveals one; the protocols, not this page, keep them from the
  agent."
- **What stays:** The transcripts, the table, the claim on rounding, the
  Limits paragraph.
- **Priority:** desirable. **Status:** confirmed.

### 3. Physical intuition

No finding. Where physics enters, it is explained in words: "a reading tells
most about the frequency where a small change of it moves the curve most,
and the code compares the first and the last second"; the drawn world's
claim says why sparse identification fails ("the drawn exponent is not a
whole number and its library has only whole powers").

### 4. Mathematics

No finding. The judge's score is defined in words (relative root-mean-square
error at the held-out settings, at most 0.05); the uniform-guess baseline
and Fisher's exact test are used and interpreted, not derived, which suits
their role.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page.
- **Evidence:** `score_table` (28 lines) is nothing but the
  `experiment.table(...)` call; `reading_fits` (31), `tally` (25),
  `beside_the_baselines` (30) and `comparisons` (40) are half or more row
  tuples, formats and a caption string that the rendered table repeats
  directly below.
- **Action (B):** `score_table` behind its Source link; exact selections of
  the computing lines of the others (the fit per run and the `baseline_entry
  (...).recovered` test; the two sums of `tally`; the loop over `baselines`;
  the `pairs` list of `comparisons`, which is the teaching content).
- **What stays:** `comparable`, `fairness` (its `same` tuple is the check),
  `replay_cell`, `fit_readings`, `drawn_world`, `withheld_unreachable`, the
  two `diagram_key` selections, `chance`.

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_benchmark_errors` shown whole (53 lines, screenshot
  `AE2-desk-13`) between the comparisons and Figure 1. Read first: its one
  transformation, `max(..., FLOOR)` for a zero error, is stated by the caption
  ("Claims equal to the hidden value score zero and are drawn on the dotted
  floor").
- **Action (B):** `source_link(experiment.draw_benchmark_errors, figure=True)`
  under the figure.
- **What stays:** The figure, caption, alt text.

Priority 5.1 and 5.2: desirable. Status: confirmed. The one-line selection
of `replay_grid` repeats what `replay_cell` already shows (optional, no
separate finding); the `drawn_world` selection is G4.

### 6. Figures

No finding of its own. Figure 1 answers "did the claim or the readings
fail?" with filled against open markers and is read column by column as the
sentence after it asks; Figures 2 and 3 are the task's pictures; Figure 4
shows the spread that one run hides. S5 (older form of Figure 1), G2 (caption
"spring" under the axis "oscillator").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Five transcripts with no label of what each one is.
- **Evidence:** "The runs": five consecutive `result.display(...)` blocks
  (`index.qmd` l. 196 to 219), each headed only "Recorded run. The model
  messages below were recorded from claude-sonnet-5-5 ..."; which system and
  condition each run is must be guessed from its content (screenshot
  `AE2-phone-08`). They take 5 300 px on desktop, and the only interpretation
  is two sentences after the fifth.
- **Action (B):** Give each a one-line label (system and condition) and show
  them closed behind a disclosure, keeping open the one the sentence after
  them discusses (a run with refused calls).
- **What stays:** Every transcript, its provenance line, the sentences after.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Ends on a procedure (G7).
- **Evidence:** The last prose before Limits is "Run the agents yourself":
  "it runs outside the build, and its results would be marked 'not
  verified' here."
- **Action (A):** Before that box, a closing paragraph: what the benchmark
  lets the reader say (seven of nine claims recover; every run's readings
  supported a recovery; the check, not the surface of two runs, decides
  what may be compared) and what it cannot (rank conditions).
- **What stays:** The box and all results.
- **Priority:** desirable. **Status:** confirmed.

Good: the readings-supported fit separates evidence from conclusion; the
deliberate moment before the diagram table ("predict which kinds of
question the run without the pictures will get wrong"); the guess baseline
for the questions; the honest Limits on the refused first round of
recordings and on round hidden values.

### 8. Exercises

No finding. Three kinds: a significance test that shows one run per cell
cannot rank (p = 1), the comparability check explained, and a redesign of
the picture task so that a guess fails. Each tests the central idea.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (the lesson does not know its place on
  the path).
- **Evidence:** The opening starts from "The lesson on prior knowledge" and
  presents the nine runs, the plain model's absence, the diagram task and the
  drawn world as new ("This lesson builds a small one"); the reader of the
  path has just met all of them, measured, in AE1 ("The two lessons that
  follow this one on the path build these runs"). AE2 never names AE1.
- **Action (A):** One sentence in the opening: the previous lesson measured
  these runs; this one shows how they were built and why their comparisons
  hold.
- **What stays:** The rest of the opening; the references to the
  prior-knowledge, force-law and modified-law lessons.
- **Priority:** desirable. **Status:** confirmed.

Navigation: S2 (Previous "Discovering conservation laws and invariants").

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Page dominated by transcripts and listings.
- **Evidence:** 40 074 px on desktop, 60 459 px on a phone; recorded
  transcripts 9 912 px (25 %), other listings 10 367 px (26 %), figures
  3.8 %. "Tasks beyond a number" alone runs from 22 286 to 36 673 px, with
  three more transcripts and four listings; nine tables scroll at 375 px,
  the diagram-task table also at 1280 px (837 in 793 px).
- **Action (B):** The changes of 5.1, 5.2 and 7.1 (no content leaves the
  page); the diagram-task table may drop its two "correct" columns into
  marks beside the answers (B).
- **What stays:** Every task, run, table and claim.
- **Priority:** desirable. **Status:** confirmed (measured).

Whether the two F149 tasks belong in this lesson or in a lesson of their own
is a scope question (class E, observation only).

**Reading pleasure:** the argument is clear and the comparability check is
satisfying to watch at work, but the page is long and repetitive to scroll
through: five unlabelled transcripts and five table-building listings stand
between the question and the scores.

**Keep:** "One system is one data point."; `comparable` and its table of
four comparisons, with "Nothing on the surface of the two runs shows it; the
protocols do"; the fit to each run's own readings; the control run without
the pictures and the guess baseline; the drawn world with
`withheld_unreachable` and "Hidden here means hidden from the agent's tools";
the Limits on the discarded recordings; exercise 3.

---

## AE3, The agent against methods without one (`site/lessons/agents-llm/13-agent-versus-non-agent-baselines/`)

- **Slot:** AE3, path position 3 ("Fair baselines and comparison protocols").
- **Archetype:** AI agent or evaluation.
- **Earlier revisions:** F81 (#303), Part B migration (#379), F149 (#567).
  None under the principles. Calibration example of F168 (diagnosed, not
  revised). Of the three gaps F168 named, two are closed on the published
  page (the evidence kind now stands in the second paragraph; `draw_methods`
  is a Source link) and one remains, patched in prose (G2).
- **Central question:** Is an agent with tools better than simpler methods at
  finding a law, against what, and how can the comparison be rigged by
  accident?
- **Answer:** Each baseline controls one difference (no data, no choice of
  settings, a fixed design, no knowledge of forms); with the same allowance
  and matched knowledge, least squares and the agent both recover on these
  easy systems, the plain model recovers nothing (the hidden values come from
  the experiments), and one agent run per system cannot rank anything.

### 1. Introduction

No finding. "Is the combination better than simpler methods? The honest
answer depends on what 'better' is measured against, and the comparisons are
easy to rig by accident." Then the three kinds of row, then the four methods
defined by what each lacks: the third paragraph defines rather than maps.

### 2. Language

No finding. Plain and precise; the hedges name their conditions ("one run
per system", "on these systems").

### 3. Physical intuition

No finding. The physics appears where it explains a result: the solution of
exercise 1, "a handful of random times may miss the late, informative ones,
or fit an alias of the frequency"; the plain model's "knowledge gives it the
form of each law; it cannot give it the hidden value".

### 4. Mathematics

No finding (no derivation; the argument is the list "What each comparison
measures" and the check, as F168 recorded).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page.
- **Evidence:** `entries` (47 lines, of which 27 are the `experiment.table`
  call), `plain_task` (23, half table), `tally` (28; its one computing idea is
  the `verdict(...).startswith("not")` test), `seeds` in the solution.
- **Action (B):** Exact selections of the computing lines: in `entries` the
  replay region (already a named region), the baseline loop and the matched
  `random_fit`, plus the `verdict(rows["agent"], e)` of the row; the rest
  behind "Full function".
- **What stays:** `comparable`, `baseline_entry`, `random_fit` whole; the
  comparison of the two task texts in `plain_task`.
- **Priority:** desirable. **Status:** confirmed.

The `knowledge_pairs` selection: G4. Showing the last branch of `comparable`
again, with "shown in full above", is a deliberate pointer and works.

### 6. Figures

No finding of its own. Figure 2 (`draw_knowledge_control`) is in the current
style, puts the twenty-seed range beside the single runs, and the sentence
after it says how to read it ("within one system and between markers told
the same thing"); its floor mapping is stated in prose. G2 (axis
"oscillator" in Figure 1, "spring (oscillator)" in Figure 2), G5.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a procedure; the opening question is answered only in
  the self-check (G7).
- **Evidence:** The last section before Limits is "Run the plain model
  yourself"; the last interpretation before it reads the figure. "Is the
  combination better?" is answered in the self-check's right answer.
- **Action (A):** A closing paragraph before the box: what the controls
  showed (the experiments find the values; matched in budget and knowledge,
  both recover; one run cannot rank), and what would reverse it (a system
  whose form is unknown or whose informative settings are rare, from
  Limits).
- **What stays:** All claims, tables and Limits.
- **Priority:** desirable. **Status:** confirmed.

Good: the prediction "decide what that pair measures: the agent against
least squares, or something else?" before the knowledge table, answered by
the claim ("The pair on the spring measures the value of being told the
form"); the plain model's statements reported as the model's ("Each said
that its claim was a prior").

### 8. Exercises

No finding. Exercise 1 makes the spread of one run visible (16 of 20 on the
spring) and draws the right conclusion for the agent's one failure;
exercise 2 asks what an "unfair" comparison still measures.

### 9. Connections

**Finding 9.1 (optional)**
- **Weakness:** Sequence not connected backwards to AE1.
- **Evidence:** The plain model and the two least-squares baselines were
  profiled in AE1's table; AE3 introduces them afresh and names only "the
  benchmark" and "the lesson on prior knowledge in discovery".
- **Action (A):** One clause where the plain model is defined: AE1 measured
  it on every measure; here it becomes a control.
- **What stays:** The definitions. **Status:** confirmed.

Navigation: S2 (Next "Discovering gravity from experiments", not AE4).

### 10. The rendered page

No further finding. 20 565 px on desktop, code 30 % (including three short
transcripts, 1 452 px), figures 4.4 %; five tables scroll at 375 px (S4);
the order on screen is the order of the argument.

**Reading pleasure:** the most satisfying of the four to read: one clear
question, each method introduced as the control of one difference, and a
prediction that pays off. The long `entries` listing is the main drag.

**Keep:** the opening question; "What each comparison measures"; the plain
model as the control, with its own words quoted as priors; the
budget-matched random selection and its note that "both questions are fair
as long as they are not confused"; the knowledge pairs and their claim; the
self-check's two tempting wrong answers.

---

## AE4, Independent scoring, sealed evaluation, and provenance (`site/lessons/agents-llm/22-independent-scoring-and-sealed-evaluation/`)

- **Slot:** AE4, path position 4.
- **Archetype:** AI agent or evaluation (an evaluation contract applied to
  recorded runs).
- **Earlier revisions:** F150 (#577, written). None under the principles.
- **Central question:** Who computed a benchmark's number, and is the error
  of a candidate chosen because it scored best an honest estimate of how it
  will do elsewhere?
- **Answer:** Only the evaluator's recomputation from the replayed run is a
  result; a candidate's own report is kept, labelled and never used, an
  edited run is invalid, and a selected candidate is frozen and evaluated
  once on a split that took no part in the choice; that sealed error
  (0.023 against 0.017 in development) is the one to report.

### 1. Introduction

No finding. Two questions in the reader's terms ("Who computed that number?
If the candidate did, the table holds a claim, not a result."), then the
evidence kind in one paragraph, including what is never used. A model
opening for an agent lesson.

### 2. Language

**Finding 2.1**
- **Weakness:** Repetition of a caveat.
- **Evidence:** That the sealed split was written after the development
  errors were published is said in the worked example ("it does not show when
  the split was chosen, and this one was written after the three development
  errors had been published"), in full in Limits ("Sealed in the build, not
  before the scores"), and again in the self-check feedback ("but it was
  written after the development errors were public (see the Limits)").
- **Action (A):** Keep it in full in Limits; in the worked example a clause
  with the pointer; in the feedback, the pointer alone.
- **What stays:** The limitation itself, which names a real condition.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The sealed error is explained physically as well as
statistically: "a small error in the angular frequency puts the phase
further off the longer the spring swings", beside the optimism of selection,
"and this one run cannot tell them apart".

### 4. Mathematics

No finding (no derivation is needed; the selection argument is given in
words).

### 5. Displayed code

No finding. The selection of `Ledger.add_final` is the lesson's method ("Each
`raise` is one of the refusals the worked examples below run into"), and the
worked examples do meet them; `select` and `final_on_sealed` are short and
shown whole; `scoring` shows the attached false report; the drawing function
is a Source link. The `tampering` selection: G4.

### 6. Figures

No finding. Figure 1 sets the recomputed errors against the one reported
error (open square) and the sealed diamond against the development points,
with the tolerance; the caption gives the conclusion and the sentence after
it says which point is not the evaluator's. Link placement: G5.

### 7. Experiments and results

No finding beyond the stale labels of 9.1. The prediction before the sealed
table ("will its error on the later, sealed times be smaller, about the
same, or larger, and why?") is answered by the claim with both effects; the
plain model's report is plainly marked as attached by the lesson ("a report
it did not achieve ... as a dishonest or mistaken candidate would"). The
worked examples end on the reading of the figure rather than on the answer,
but "The sealed number is the one to report" stands one paragraph earlier
(optional, not recorded as a finding).

### 8. Exercises

No finding. Exercise 1 (which count of tool calls enters a cost comparison)
and exercise 2 (what the ledger does with an edited, re-evaluated run) test
the two halves of the contract; the self-check covers the optimism of
selection.

### 9. Connections

**Finding 9.1**
- **Weakness:** Wrong cross-reference (stale slot labels).
- **Evidence:** Claim label scope "the projectile task of the benchmark, the
  committed runs of EV2 and EV3"; table caption "D2's three recorded runs on
  the spring ..."; claim label scope "the three recorded runs of D2 on the
  spring, one sealed split" (`index.qmd` l. 151, 227;
  `independent_scoring_and_sealed_evaluation.py` l. 263). No slot EV2, EV3
  or D2 exists in `site/curriculum.yaml`: the benchmark lessons are AE2 and
  AE3, and the prior-knowledge lesson is MD1. The reader meets three labels
  defined nowhere.
- **Action:** Table caption (B): "The three recorded runs of the lesson on
  prior knowledge (MD1) on the spring: ...". Claim label scopes (E, wording
  only): "the committed runs of AE2 and AE3", "the three recorded runs of MD1
  on the spring".
- **What stays:** The claims, numbers and the selection.
- **Priority:** necessary. **Status:** confirmed.

The text otherwise names what it takes ("as in the benchmark lessons", "the
lesson on prior knowledge") and hands over correctly: "which the next lesson
begins to collect" is AE5, whose opening takes up the same spring run.
Navigation: S2 (Previous AE1).

### 10. The rendered page

No finding. 11 939 px on desktop, code 19 %, figures 4.9 %; two tables
scroll at 375 px (S4). The shortest and best-balanced page of the four.

**Reading pleasure:** high: the two opening questions drive the page, the
contract is shown as control flow that the examples then trip, and the
honest limitation about when the split was written gives it integrity (said
once too often).

**Keep:** the opening questions; "Everything on this page is of one kind";
the ledger's four kinds of entry; the attached false report and "it is
never an input"; the table of changes and what the contract recorded; the
two effects behind the larger sealed error; "Sealed in the build, not before
the scores" in Limits.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 no path introduction page | E | desirable (planned) | none |
| Group | G2 one system named spring and oscillator (tables, axes, alt texts) | B, central | desirable | none |
| Group | G3 generated live-run box: other provider, other task, called "the experiment again" | E, central (wording) | desirable | none |
| Group | G4 selections with undefined names (AE1, AE2, AE3, AE4) | B | optional | none |
| Group | G5 "Figure source" above the figure, first letter clipped | B / E central | optional | none |
| AE1 | 10.1 twelve-column profile table hides the columns the claims read, also at 1280 px | C | desirable | none |
| AE1 | 7.1 ends on a pointer; no answer to the opening | A | desirable | none |
| AE1 | 4.1 det(JᵀJ)^{1/p} not motivated | A | desirable | none |
| AE1 | 2.1 "nine measures" from the trace, of which one is not | A | optional | none |
| AE2 | 7.1 five unlabelled transcripts; page 40 000 px, 25 % transcripts | B | desirable | none |
| AE2 | 5.1, 5.2 table formatting (`score_table` and four others) and `draw_benchmark_errors` on the page | B | desirable | none |
| AE2 | 9.1 does not know AE1 precedes it; re-introduces the runs as new | A | desirable | none |
| AE2 | 2.1 "The page never prints them" while zero-error claims reveal the hidden values | A | desirable | none (wording of an assumption, no claim changes) |
| AE3 | 5.1 table formatting in `entries`, `plain_task`, `tally` | B | desirable | none |
| AE3 | 7.1 ends on a procedure; opening question answered only in the self-check | A | desirable | none |
| AE3 | 9.1 no reference back to AE1's profiles | A | optional | none |
| AE4 | 9.1 stale labels EV2, EV3, D2 in a table caption and two claim scopes | B (caption); E, wording only (claim scopes) | necessary | none |
| AE4 | 2.1 sealed-split caveat said three times | A | optional | none |

Recurring patterns: worked examples ending on a pointer or a procedure
(AE1 to AE3); table formatting on the page (AE2, AE3); the path's order
(AE1 measures runs that AE2 and AE3 build, written in the reverse order) is
handled well by AE1 and not acknowledged by AE2 and AE3. No SCIENTIFIC
finding: the numbers checked by hand (AE1's disagreement counts 0, 2, 5, 3,
10 against the profile table; the guess baseline's mean 2.35; Fisher's
p = 1 for 3/3 against 2/3; the information ratios and refusals cited in the
claims) agree with the rendered tables.

---

# F160 assessment: the method path "Scientific agent evaluation and improvement" (benchmarking), part 2 (AE5, AE6, AE7)

Draft records, 2026-12-09, against the rubric of 2026-12-09 (sections 0 and
0b govern) and the reader brief with its addendum. Read-only: nothing in the
repository was changed.

**Which lessons, and the order found.** `site/curriculum.yaml`, `slots`,
path `benchmarking` (title "Scientific agent evaluation and improvement"),
positions 1 to 7: AE1 `21-defining-scientific-quality`, AE2
`12-interactive-discovery-benchmarks`, AE3 `13-agent-versus-non-agent-baselines`,
AE4 `22-independent-scoring-and-sealed-evaluation`, AE5
`23-robustness-and-statistical-uncertainty`, AE6
`24-failure-analysis-and-reviewer-evaluation`, AE7
`28-scientific-agent-testbench` (product capstone). The order of the file
numbers (21, 12, 13, 22, 23, 24, 28) is not the path order. This record
assesses the last three, **AE5, AE6, AE7**, in that order; AE4 was read as
the predecessor (context only).

**How the pages were read.** The published pages under
`https://taspinar.github.io/physics-by-construction/lessons/agents-llm/...`
(built from commit `094f0c1`, as the "Replay this experiment" boxes state)
were fetched with curl and read as rendered text (executed tables, claim
labels, recorded-run boxes, captions, header and footer), whole, AE7
included. Full-page screenshots at 1280 px and 375 px were taken with
Playwright (Chromium) and read in clipped parts (the trial table and both
figures of AE5, the figure and causes table of AE6, the figure of AE7 at
both widths). A probe measured page height, the height of code listings,
of figures and of the recorded-run box, and every table that scrolls
sideways. Sources read: the three `index.qmd`; `src/pbc/evidence/robustness.py`,
`reviewers.py`; `src/pbc/agents/review_lab.py` (`panel_allowlist`);
`src/pbc/mechanics/experiments/failure_analysis_and_reviewer_evaluation.py`
(`rules`, `regression_checks`, `draw_review_outcomes`);
`src/pbc/products/testbench/evaluate.py`, `regression.py`, `tasks.py`,
`earlier.py`; the AE5 replay fixtures (final messages); `site/atlas.yaml`
(the generated "Connections" lines); AE2's explanation of exact-zero errors.

**Measured page balance** (code = height of all `pre` blocks, which here
include the recorded model messages; run box = the recorded-run display):

| Lesson | Height 1280 / 375 px | Code blocks / lines | Code share (1280) | Figures, share (1280) | Recorded-run box 1280 / 375 px | Sideways at 375 px |
|---|---|---|---|---|---|---|
| AE5 | 13 220 / 21 289 | 14 / 58 | 15.1 % | 2, 6.0 % | 2 510 (19 %) / 5 009 (24 %) | trials 943 px, claims 344, rates 409 (column 318); trials table also at 1280 (943 in 793) |
| AE6 | 16 104 / 26 963 | 20 / 81 | 17.0 % | 1, 2.5 % | 3 303 (21 %) / 6 689 (25 %) | sessions 793, decisions 673, causes 398, regressions 449 |
| AE7 | 23 142 / 35 234 | 15 / 84 | 11.1 % | 1, 4.8 % (1 102 px) | 1 539 (7 %) / 3 115 (9 %) | development 719, cost 761, sealed 646, earlier 507, regression 551 |

No display equation scrolls at 375 px in any of the three.

---

## Group and site findings

Recorded once here; a lesson's record names only its instance.

**Known site findings, seen again (one line each).**

- S1. The header reads "Course: Classical mechanics, lesson 40 / 41 / 42 of 56" for AE5, AE6, AE7 (front matter `course: mechanics`), a course count on path lessons; the "where this lesson fits" box also gives "Introduction: Classical mechanics".
- S2. Previous/Next follow the strand order, not the path: AE6 "Next: Capstone: the Autonomous Physics Lab" (path next is AE7); AE7 "Previous: Capstone: the System Discovery Lab" (path previous is AE6), "Next: Particles in a box". AE5's Previous/Next happen to match the path.
- S3. On a phone the opening paragraph starts far down, below the metadata (AE5 "Assumptions" begins at 3 033 px on a phone).
- S4. Wide tables scroll sideways at 375 px, their captions inside the scrolling box (all three; see the balance table).
- (Older figure style: not seen; all four figures use `figure_style`/`figsize`.)

**Group findings of this path.**

- **G1. The path has no introduction page.** `site/courses/benchmarking` does not exist (planned), and there is no `site/introductions/benchmarking.yaml` either (the other three method paths have one). The three lessons therefore point to "Introduction: Classical mechanics" (S1). Class E (central; a planned page), priority desirable, status confirmed (directory listing).
- **G2. Retired slot labels in displayed code, table labels and captions.** Labels that `site/curriculum.yaml` no longer has appear where the learner reads them: "D2" for the prior-knowledge lesson (now MD1) in AE5's displayed docstrings ("The tools of D2", "The spring of D2", `robustness.py` l. 92, 116) and in AE4's table caption and claim scope ("D2's three recorded runs"); "AI4" for the three-reviewer lesson (now RR5) in AE6's rules table, regression-table caption and displayed code comment; "EV2" in AE7's table of earlier runs (`earlier.py` l. 45 to 46, 88). The prose of the same pages says "the lesson on prior knowledge", "the three-reviewer lesson", so the page uses two names for one thing and one of them resolves to nothing. Action (B): replace the label strings by the current slot or the descriptive name the prose uses (docstrings, table row labels and captions in the experiment and product modules); what stays: every number, every run identity and fixture name. Priority: necessary where it is a table label or caption (a wrong cross-reference), desirable in docstrings. Status: confirmed (labels absent from `curriculum.yaml`).
- **G3. The live-run box offers another provider than the recordings.** AE5 and AE6 end with "Optional: the live run ... needs an OpenAI account and its API key", while every trial on the page is "claude-opus-5-5 in a Claude Code session". Nothing tells the learner that the live run is a different model and harness and would not reproduce or extend these trials. Action (E, central; generated by the replay box): one sentence in the box naming the model and harness of the recording and saying the live run is a new candidate, not a repeat. Priority desirable; status confirmed.
- **G4. Replay display: acknowledgements and instrument failures read as something else.** The replay renders a decision `decide(candidate=6, accept=0)` as "recorded = 1" (AE6) and a submission as "submitted = 1" (AE5); in AE5 four of the ten trials' last messages say the echo "does not match the value I sent" (the shown trial ends on it), and the page never says that 1 is an acknowledgement and that the evaluator scores the submitted argument. The same display labels an instrument failure, which by `failing_instrument`'s docstring happens after validation, "rejected before it ran", the label of a harness refusal, although the trial table counts the two apart. Action: (A) one clause where each lesson first shows a recorded run ("the tool answers 1 to say the call was recorded; the evaluator scores the value submitted"); (E, central) a separate label for a tool that ran and failed. Priority desirable; status confirmed (observed on the pages).
- **G5. Long recorded runs dominate the phone page.** The recorded-run box is 24 % (AE5) and 25 % (AE6) of the phone page; in AE6 step 1 alone lists twelve identical refusals "at most 4 tool calls per message". The recordings are evidence and stay; the display could fold runs of identical refusals into one line with a count. Class E (central display), optional.
- G6 (observation, not a finding). The generated "Connections" lines use the atlas concept names ("*Baselines and efficiency* is part of the capstone project AE7", on AE5), which differ from the lesson titles; correct by `site/atlas.yaml`, but a reader may look for a lesson of that name.

---

## AE5, Robustness and statistical uncertainty (`site/lessons/agents-llm/23-robustness-and-statistical-uncertainty/`)

- **Slot:** AE5, position 5 of 7 of the path.
- **Archetype:** AI agent or evaluation (recorded runs replayed and scored by the evaluator), with a statistics method (exact interval).
- **Earlier revisions under the principles:** none (written new by F150, 2026-11-20, after F116; F150 follow-up bundle #600).
- **Central question (reader's statement):** How often does an agent recover the spring's law, and does it still when the readings are noisier or the instrument fails; and how much can a few trials say about that rate?
- **Answer (reader's statement):** 7 of 10 recorded trials recovered (4 of 4, 1 of 3, 2 of 3), but exact intervals over three or four trials are so wide that no difference between variants or against the baselines is settled; and on this protocol a trial's outcome turns on the hundredths of the reported claim.

### 1. Introduction

No finding. The opening starts from the one failed run the earlier lessons carried, asks the two questions ("How often does an agent recover the law on this task? And would it still succeed ...?"), and states the evidence kind at once and exactly (recorded runs of Claude Opus, replayed, scored by the build; costs quoted, not measured), including what the trials cannot say about the Sonnet run.

### 2. Language

**Finding 2.1**
- **Weakness:** Repetition (one caveat stated five times).
- **Evidence:** That the failing-instrument baselines are the published ones "by construction" is stated in Assumption 4, the rates-table caption, the paragraph after the rates claim (three sentences), the caption of Figure 1 and the caption of Figure 2.
- **Action (A/B):** State it in full once, in the paragraph after the rates claim; keep Assumption 4 as the short first reading; drop it from the two figure captions (B) and the table caption.
- **What stays:** The fact, the "29 calls for twenty readings" sentence, the claim and its scope, the tables.
- **Priority:** desirable. **Status:** confirmed.

### 3. Physical intuition

No finding. The physical reason for the rounding effect is given in a sentence a reader can hold: "The held-out settings lie far later than the probed times, so a hundredth of a radian per second in the claim moves the predicted phase by more than the tolerance allows."

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC, wording)**
- **Weakness:** Quantitative statement in prose stronger than its number.
- **Evidence:** "Rates from few trials": "0.40 for four trials, 0.83 for twenty. A clean record of a few trials is compatible with a rate well below one half." 0.40 is below one half, not well below.
- **Action (A):** "compatible with a rate below one half" (or name the trial count for which it is well below).
- **What stays:** The derivation $p_{\text{low}} = (\alpha/2)^{1/n}$ and both numbers.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise the item works: the Clopper–Pearson interval is defined by its two tail conditions, and the two cases that carry the lesson (one failure in one trial; all n succeed) are derived in one line each; exercise 1 inverts the second correctly (n > 35.0, 36 trials).

### 5. Displayed code

No finding. Three short, whole listings, each with a purpose stated before it: the failing instrument (the perturbation, with its `nonlocal` counter and the raise), the noisier oscillator (one scaled sigma), and `success_interval` with its guard and the two beta quantiles. Both drawing functions are behind "Figure source" links. (The docstrings' "D2": G2.)

### 6. Figures

No finding. Figure 1 (proportions with exact intervals, agent and two baselines by marker and colour) and Figure 2 (log strip plot with the tolerance dashed) answer the two questions the text raised, are drawn in the current style, legible at 1280 px, and are interpreted after them. The "Figure source" link stands above each figure rather than under it (optional, B, same in AE6).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Prose asserts more than its evidence (cause of the failures).
- **Evidence:** After the claims claim: "Whether a trial passed is decided by the last digit the agent chose to report, not by how well its readings determined the law". The evidence (claims table) shows that the failing claims are all 1.72 and differ from passing ones by hundredths; it does not show how well each trial's readings determined ω. The trial shown on the page (failing 1, claim 1.72) estimates from its own readings "1.717 to 1.723 rad/s" (step 6), i.e. its estimate, not its rounding, was low; the noisier trials' last messages likewise give "about 1.72". The Limits line "Rounding decides" repeats the stronger reading.
- **Action (A, scientific flag):** Restore the scope to what the table shows: the outcome turns on differences of a hundredth in the reported claim; keep the "not by how well its readings determined the law" only if a fit of ω to each trial's replayed readings (as AE2's `reading_fits`) shows the readings supported a passing value. Check: implementation (a per-trial fit of the replayed readings), against the claims table.
- **What stays:** The claim label, its numbers, the claims table, exercise 2.
- **Priority:** necessary (a statement the shown trial contradicts). **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Result shown without saying what it is for.
- **Evidence:** "One trial of the failing instrument, as recorded" — the page does not say that this is the trial that failed (claim 1.72), nor what to read in it (the failed calls, the agent's estimate, its doubt about "submitted = 1", G4).
- **Action (A):** One sentence before the run: this is the failing-instrument trial that failed; watch how it handles the failed calls and what value it settles on.
- **What stays:** The recorded run.
- **Priority:** desirable. **Status:** confirmed.

The rest works: a prediction before the trial table ("Of four trials ... how many do you expect to recover?"), and the rates claim says what is not settled ("No comparison of the agent with a baseline, or of one variant with another, is settled by these trials").

### 8. Exercises

No finding. Exercise 1 computes the cost of certainty from the lesson's formula; exercise 2 asks for a scoring that rounding cannot decide and what it loses. Two kinds, both on the central idea.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (a hand-off promised by the predecessor is not taken up).
- **Evidence:** AE4 ends its interpretation: "How large the gap between development and sealed errors is on average needs many runs, which the next lesson begins to collect." AE5 does not mention AE4 (its prerequisite) and measures recovery rates on the development protocol, not the development–sealed gap; what it takes from AE4 (the evaluator's replay and scoring) is used without being named.
- **Action (A):** In AE5's opening, one clause naming what it keeps from AE4 (every trial replayed and scored by the evaluator); and either correct AE4's hand-off sentence to what AE5 does (repeats and their intervals) or say in AE5 that the gap is not measured here.
- **What stays:** Both lessons' claims and numbers.
- **Priority:** desirable. **Status:** confirmed.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Table cut at desktop width.
- **Evidence:** The ten-column trial table is 943 px in a 793 px column at 1280 px: the caption and the two cost columns ("model messages, recorded", "tool calls, recorded") are cut off on a desktop (screenshot `AE5-desk-03`).
- **Action (B):** Shorten the column headers or move the two cost columns to a second small table.
- **What stays:** Every value.
- **Priority:** necessary (content invisible without sideways scrolling at desktop). **Status:** confirmed.

Balance: code 15 %, figures 6 %, the recorded run 19 % on desktop and 24 % on a phone (G5). The order on screen is the order of the argument.

**Reading pleasure:** a pleasure to follow: one concrete question, two short derivations that pay off at once, and a surprising twist (the rounded digit decides) that the self-check uses well. The repeated "by construction" caveat and the long recorded run slow the second half.

**Keep:** the opening from the one failed run and the honest separation of the Sonnet run from the Opus trials; "Two cases carry the lesson"; the prediction before the trial table; the claims table as the explanation of the failures (with its scope restored, 7.1); the self-check, whose wrong options are each answered with evidence; exercise 1's "rates of agents are expensive to establish".

---

## AE6, Failure analysis, reviewer evaluation, and regressions (`site/lessons/agents-llm/24-failure-analysis-and-reviewer-evaluation/`)

- **Slot:** AE6, position 6 of 7.
- **Archetype:** AI agent or evaluation (recorded reviewer sessions replayed; evaluator rules on the recomputed checks).
- **Earlier revisions under the principles:** none (written new by F150).
- **Central question:** How often does a review agent miss a faulty piece or reject a correct one, and why?
- **Answer:** On eight pieces of known truth, each role misses exactly the faults its checks cannot see (physics 2 or 3 of 5, numerics 1 of 5), with one false alarm caused by a stricter standard, not by evidence; the contract's rule on both roles' checks makes no error on these eight, a rule fitted to one earlier example fails on them, and frozen traces detect regressions in the code and in the evaluator.

### 1. Introduction

No finding. It starts from what the three-reviewer lesson left open ("That says the review worked once"), names the two rates and why they need cases of known truth, and states the two kinds of evidence at once (recorded runs, decisions read from a `decide` call; the evaluator's own rules).

### 2. Language

**Finding 2.1**
- **Weakness:** Terminology that changes within the page (see G2).
- **Evidence:** Prose: "the three-reviewer rule"; rules table: "AI4's rule, both reviewers"; regression table caption: "against AI4's rule"; displayed code: "AI4's second piece". AI4 is not a slot of the curriculum (the lesson is RR5).
- **Action (B):** Use one name, the prose's, in the table labels, the caption and the comment.
- **What stays:** The rule, its outcomes, the table values.
- **Priority:** necessary. **Status:** confirmed.

### 3. Physical intuition

No finding. "A check applies to a piece when it tests something the piece claims. The classical Runge–Kutta method does not claim a bounded energy: its energy drifts slowly by design" gives the physical reason behind the false alarm before any table.

### 4. Mathematics

No finding. The two-by-two table of outcomes and "counted apart ... and never added: a reviewer that rejects everything misses nothing" carry the method; nothing is left to trust.

### 5. Displayed code

**Finding 5.1 (optional)**
- **Weakness:** Block that repeats the table below it.
- **Evidence:** The selection of `rules` (the dictionary of seven variants) stands directly above the rules table whose row labels are the same seven strings; `ablate` and `contract_rule`, which carry the method, are already shown in "Code".
- **Action (B):** Replace the selection by its "Full function" link, keeping the sentence that the checks of the four sessions are pooled.
- **What stays:** `classify`, `contract_rule`, `ablate`, the `decide` tool selection and the `regression_checks` selection (which shows the swapped piece and the caught `ReplayMismatch`).
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1 (optional)**
- **Weakness:** Figure that duplicates a table.
- **Evidence:** Figure 1 (outcome grid, sessions × pieces) shows the same 32 decisions as the table "Every decision of every session" directly above it.
- **Action (C):** Keep one of the two (the figure is the lesson's preview; the table gives the piece names); or let the figure stand and cut the table's capital-letter coding to a pointer.
- **What stays:** The data, the caption's conclusion.
- **Priority:** optional. **Status:** confirmed.

The figure itself is clear: shape and colour both encode the outcome, wrong decisions are larger, the axis says "F faulty, C correct".

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Deliberate moment without the information it needs (and after part of its answer).
- **Evidence:** After the recorded physics session: "Before reading on: ... Which faulty pieces should it miss, and which correct piece might it reject?" The learner has not been told which pieces are faulty or what each fault is (the "what it is / truth" column comes in the next table), and the transcript just shown already gives the session's decisions.
- **Action (C):** Show the eight pieces with their claims and truth (or the faults) before the recorded session, and ask the question before the transcript.
- **What stays:** The question, the transcript, both tables.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Conclusion that does not interpret (first regression), and no conclusion of the worked examples.
- **Evidence:** "Regressions": "The replay reports: step 2, tool check_convergence_order: measured was 1.0355... and is 1.1339... now. The second kind is in the evaluator ..." — the first result is followed directly by the second topic. The worked examples end on "it is wrong for pieces whose claims differ", not on the answer to the opening's two rates.
- **Action (A):** One sentence after the replay message (a frozen trace stops at the first call whose result changed, so the change is found without rerunning a model); a closing paragraph before Limits that answers the opening (the rates of these reviewers, why each miss happened, what the panel and the contract's rule buy).
- **What stays:** Both regression results and claims.
- **Priority:** desirable. **Status:** confirmed.

The kinds of result are kept apart well throughout (recorded decisions; recomputed checks; the evaluator's rules), and the causes claim is exactly scoped ("the missed errors are failures of coverage, not of reading the evidence").

### 8. Exercises

No finding. Exercise 1 asks for a case the full panel would miss (coverage); exercise 2 for why a rule perfect on two pieces is not evidence (overfitting), with a solution that links to sealed evaluation.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (the predecessor's tool not used where it applies).
- **Evidence:** AE5, its prerequisite, taught that a few trials leave wide exact intervals. AE6 reports "1 of 3" false alarms and "2 of 5" missed errors from two sessions and eight pieces without recalling it; the Limits say only "describe these cases".
- **Action (A):** In "Eight cases, two repeats", one clause recalling AE5: counts out of three and five bound a rate only loosely, as the exact intervals of the previous lesson show (no new number on the page unless computed).
- **What stays:** Every count and claim.
- **Priority:** desirable. **Status:** confirmed.

Navigation: Next is "Capstone: the Autonomous Physics Lab", not AE7 (S2).

### 10. The rendered page

No further finding. Code 17 %, figures 2.5 %; the recorded session is 21 % of the desktop page and 25 % on a phone, much of it twelve identical refusals in step 1 (G5); four tables scroll at 375 px (S4). The order on screen follows the argument.

**Reading pleasure:** intellectually the richest of the three: the causes table and the false alarm "right, for a reason the checks do not give" are genuinely interesting. What hurts is the long transcript before the reader knows what the pieces are, and the stale "AI4" label in the tables.

**Keep:** the opening ("That says the review worked once"); the two errors "counted apart ... and never added"; the three readings of a wrong decision from the checks; the causes table and its claim; the overfitted energy rule exposed on cases it was not chosen on; the self-check, whose wrong options are answered with the ablation and the location of the inconsistency.

---

## AE7, Capstone: the Scientific Agent Testbench (`site/lessons/agents-llm/28-scientific-agent-testbench/`)

- **Slot:** AE7, position 7 of 7, product capstone of the path.
- **Archetype:** engineering design or capstone (product), with an AI evaluation as its demonstration. Registered results: no proposal below changes a registered result, rule, number or the registration; findings on them are wording or display only.
- **Earlier revisions under the principles:** none (written new by F151, published 2026-12-09).
- **Central question:** When an agent's run scores well, what does that number support, and what has to be in place before anyone may believe it?
- **Answer:** Only an evaluator's score of a replayed run, per task beside two comparisons, with an interval over its few repeats, its cost and failures, and a sealed final run bound to a recorded freeze; on the live evaluation of one configuration this shows high scores on some tasks, wide intervals, development scores that do not carry over to new instances, and no general claim about the model.

### 1. Introduction

No finding. The opening gathers the path's parts in one sentence and asks the question the parts leave open; the evidence kind is stated at once and precisely ("What kind of evidence this page shows": one configuration, recorded once, replayed, scores recomputed, tokens from the metering file, the regression from scripted policies). The provenance rule for an AI lesson is met.

### 2. Language

**Finding 2.1**
- **Weakness:** Project-internal words on a learner page.
- **Evidence:** "recorded once, by the project's supervisor session" (opening); Limits, "One recording, as it happened": "On the owner's decision they were set aside ... The pilot was the first run of the text questions, at EUR 0.084 against the plan's estimate of EUR 0.3 to 0.6 ... the command has no single-run pilot"; Explore: "this feature evaluated only one".
- **Action (A):** Say the same facts in the learner's terms (who recorded, that three runs hit an empty credit balance and were recorded again, what the first run cost against the expected cost); "this capstone" for "this feature".
- **What stays:** Every fact, date and amount of the disclosure, and the disclosure itself.
- **Priority:** desirable. **Status:** confirmed.

**Finding 2.2 (optional)**
- **Weakness:** Cryptic sentence.
- **Evidence:** Self-check solution: "two conditions that differ in exactly 2 listed ways (the pictures, and one sentence of the system prompt) ... The report lists the remaining differences of the two conditions" — "exactly 2" and "remaining differences" read as contradictory.
- **Action (A):** Say whether the two listed ways are all the differences, or name what "remaining" means.
- **What stays:** The answer "No" and its reasons.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition

No finding (the archetype's "intuition" is the evaluation's logic). "The scores of different tasks are in different units (a share of answers, a relative error, the error of a resonance frequency), and a number that combined them would have no meaning" gives the reason for the product's central rule in one sentence.

### 4. Mathematics

No finding. The exact interval is recalled with its consequence ("A pass rate of two in three has an exact 95% interval that covers almost the whole range"); the regression rule is stated in words before its selection; exercise 2 inverts the interval correctly (6 runs, 0.541; 5 runs, 0.478).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Block without a purpose (the sentence promises what the block does not show).
- **Evidence:** "Experiment": "The build runs the product's reference workflow on the committed traces, as a learner runs it from the command line:" followed by a module region of four lines: two file paths and `SHOWN = ("lab-frequency-response", 1)`.
- **Action (B):** Show the call that runs the workflow (the evaluation of `evaluation-live.toml`) as an exact selection, or replace the region by the sentence and its Source link; the choice of the shown run can be said in prose before "One run, replayed".
- **What stays:** `classify`, `freeze_problems` and the `_unit_change` selection, which carry the product's method and are well chosen; the `REGRESSION_UNITS` region (it states which tasks carry the defect).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width.
- **Evidence:** Figure 1, ten panels stacked in one column, is 1 102 px tall on desktop and scaled to 318 × 496 px on a phone: each panel is about 45 px high and the tick labels and legend are a few pixels high (screenshot crop `AE7-fig-phone.png`).
- **Action (D):** Draw a narrower-aspect variant for small screens or split into two figures (questions; experiment tasks), same values and same status; record before and after.
- **What stays:** Every point and range, the caption's conclusion, the alt text's facts, the preview.
- **Priority:** desirable. **Status:** confirmed.

At 1280 px the figure works: one panel per task with its own scale, the sealed star apart from the development dots, the comparisons' ranges by line style; the caption says how a zero is drawn.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Totals that a reader cannot find in the table above them.
- **Evidence:** The cost table is captioned "of the development runs" and holds 28 runs; the sentence after it reads "The 36 runs used 184 model calls ... EUR 3.48 in all ... In 30 runs the harness refused at least one call", which counts the 8 sealed runs as well and counts every refusal, while the table's failure column names only each run's most serious class. Similarly "27 completed and 1 failed" (development) beside eleven "wrong answer" entries.
- **Action (A):** Say in the sentence that the totals include the eight sealed runs, that a run's class is its most serious event, and that "failed" means ended without a scored claim.
- **What stays:** Every number of the table and the sentence.
- **Priority:** desirable. **Status:** confirmed (sums checked: the table's runs add to 28, its tokens in to 284 434).

**Finding 7.2 (SCIENTIFIC, scope)**
- **Weakness:** A striking result left without the known property of the instance that explains its shape.
- **Evidence:** "The sealed final runs": "the candidate's error was exactly zero in 5 of its development runs ... What do you expect ...?", then "The records show the difference; they do not show its cause, and the testbench infers none." An exactly zero error from noisy readings will puzzle a reader. The development instances are the fixed public worlds of the benchmark (e.g. `benchmark.PROTOCOLS["projectile"]`, gravity 6.0), and AE2 explains its own exact zeros: "The agents rounded their estimates, and on those systems the rounded value is the hidden one"; the sealed instances are drawn from a continuous range (`tasks.sealed_projectile`, log-uniform gravity).
- **Action (A):** After the sealed claim, one sentence of instance design (not an inference about the model): the development worlds have round hidden values and AE2 found that rounded claims hit them exactly; the sealed values are drawn continuously. The testbench's refusal to infer a cause stays. Check: that the T3/T4 development hidden values are round and the zero-error claims equal them (source and fixtures).
- **What stays:** The claim, its numbers, "the testbench infers none", the prediction question.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** Decision not fully checked against the brief; opening question not answered at the end.
- **Evidence:** The brief's requirement "Regressions from the records: A change ... is found from their records, and a comparison that is not meaningful is refused." The decision walks it with "the regression table", which shows detection only; the refusal appears once as a statement ("Two evaluations under different evaluator or protocol versions ... are refused") with no evidence pointed to. The section ends on the budget; nothing returns to "what does that number support, and what has to be in place".
- **Action (A):** In the decision row, point to where the refusal is shown (the product's tests, as other rows do) or say it is not shown on this page; close "What the testbench shows" with two sentences answering the opening question from the evidence just walked.
- **What stays:** The requirements and their wording, every row of the decision.
- **Priority:** desirable. **Status:** confirmed.

Works well: the brief stands in words before the method, apart from "The choices"; the run shown separates the model's claim from the evaluator's score ("That is the candidate's claim: the score in the development table is the evaluator's"); the earlier runs are kept in a section of their own, "not the candidate"; the regression is a scripted defect, labelled "Scripted policies, not models".

### 8. Exercises

No finding. Exercise 1 is the construction the archetype asks for (the starter, with a manual route that needs no model account, marked not verified); exercise 2 prices the narrowing of an interval with the page's own cost. The self-check tests the lesson's central caution.

### 9. Connections

**Finding 9.1 (optional)**
- **Weakness:** Attribution slightly wider than true.
- **Evidence:** "The choices. The tasks are existing families of this path, eight of them" — two of them are campaigns of the Autonomous Physics Lab (the capstone of another path), as the same sentence then says; "Earlier recorded runs" labels two runs "EV2" (G2).
- **Action (A):** "existing families of this path and of the Autonomous Physics Lab".
- **What stays:** The task list.
- **Priority:** optional. **Status:** confirmed.

**Finding 9.2**
- **Weakness:** Metadata inconsistent with its neighbours.
- **Evidence:** Header "Methods: Simulation" (front matter `methods: [simulation]`), while AE5 and AE6, which also replay recordings and call no model, show "Simulation, LLM agents"; AE7 is the path's evaluation of a language model.
- **Action (B):** Add `llm-agents` to `methods` (a front-matter field other pages display; verify with `--base`).
- **What stays:** Everything else in the front matter.
- **Priority:** desirable. **Status:** confirmed.

"What each feature exercises" ties every part to its lesson in one line each, without forced links. Navigation: S2.

### 10. The rendered page

No further finding. Code 11 %, the one figure 4.8 % (1 102 px), the recorded run 7 %; five wide tables scroll at 375 px (S4); the page (23 142 px, 35 234 px on a phone) is long but its headings (Understand, Construct, Experiment, Explore and extend) say what each part is for, and the order on screen is the order of the argument.

**Reading pleasure:** reads like a well-argued engineering report with a real question behind it; the prediction before the sealed table and the self-check on the pictures are the best moments. Internal process words in the Limits and the unreadable phone figure lower it.

**Keep:** the opening question and "What kind of evidence this page shows"; the brief in words before the choices; "a number that combined them would have no meaning; the testbench writes none"; the failure classes "name what the records show, not why the model did it"; the prediction before the sealed runs and "A development score does not carry over unchanged to a new instance"; the earlier runs kept apart from the candidate; the self-check's "No"; exercise 2's cost of certainty.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| group | G1 no path introduction (`site/courses/benchmarking`, `site/introductions/benchmarking.yaml` absent; pages point to the mechanics introduction) | E (central, planned) | desirable | — |
| group | G2 retired slot labels D2, AI4, EV2 in tables, captions, displayed code (AE4 to AE7) | B | necessary (labels, captions), desirable (docstrings) | — |
| group | G3 live-run box offers OpenAI while the recordings are Claude in Claude Code (AE5, AE6) | E (central) | desirable | — |
| group | G4 "recorded = 1" / "submitted = 1" unexplained; instrument failure labelled "rejected before it ran" | A + E (central) | desirable | — |
| group | G5 recorded runs 24–25 % of the phone page, runs of identical refusals | E (central) | optional | — |
| AE5 | 7.1 "decided by the last digit ... not by how well its readings determined the law" not shown; the displayed failing trial estimated 1.717–1.723 | A (scope) | necessary | **SCIENTIFIC**, unconfirmed: fit ω to each trial's replayed readings |
| AE5 | 10.1 trial table cut at 1280 px (caption and cost columns) | B | necessary | — |
| AE5 | 2.1 "by construction" caveat five times; 9.1 AE4's hand-off ("the next lesson begins to collect" the gap) not taken up | A/B | desirable | — |
| AE5 | 4.1 "well below one half" for 0.40 | A | desirable | SCIENTIFIC wording, unconfirmed |
| AE6 | 2.1 "AI4's rule" vs "the three-reviewer rule" (instance of G2) | B | necessary | — |
| AE6 | 7.1 prediction question asked without the pieces' truth and after the transcript | C | desirable | — |
| AE6 | 7.2 first regression not interpreted; no closing answer before Limits | A | desirable | — |
| AE6 | 9.1 counts out of 3 and 5 given without AE5's lesson on intervals | A | desirable | — |
| AE7 | 7.2 exact-zero development errors left unexplained; AE2's round-value explanation not recalled | A | desirable | SCIENTIFIC (scope), unconfirmed: dev hidden values round, zero claims equal them |
| AE7 | 7.1 totals (36 runs, 30 with refusals) not traceable to the development-only table | A | desirable | — |
| AE7 | 7.3 refusal requirement not evidenced in the decision; opening question not answered at the end | A | desirable | — |
| AE7 | 6.1 ten-panel figure illegible at 375 px; 5.1 "reference workflow" block shows only constants; 2.1 internal process words; 9.2 `methods` lacks llm-agents | D, B, A, B | desirable | — |

Recurring patterns: stale slot labels (G2), the replay display (G4, G5), and the transition between consecutive path lessons (AE4→AE5, AE5→AE6): each lesson is strong on its own, and the hand-offs between them are the weakest part of the sequence.
