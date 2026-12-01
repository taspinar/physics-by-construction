# Plan: the withheld score at practically unidentified directions and the outcome "not evaluable" (Issue #648)

Source: Issue #648 (goal, background, the owner's decisions of 2026-11-30,
the four questions, the acceptance criteria); the plan of F148,
`.agents/plans/642-system-discovery-lab.md` (registration 8.2, 12 and 14,
the addenda to registrations 14 and 5, "Discoveries during the work"); the
code of the score, `src/pbc/products/discovery_lab/rule.py` (`score`), and
of the fit, `src/pbc/products/discovery_lab/identify.py` (`fit`); the
read-only platform and score analysis of 2026-11-30, archived on the branch
analysis/642-platform under the tag f148-part1-platform-analysis-v1.1
(https://doi.org/10.5281/zenodo.24711287), never merged: the report
analysis/platform/archive/F148-platform-and-score-report.md, the study
analysis/platform/archive/score_diag.py and its output
analysis/platform/archive/mac/score.jsonl.gz (these three paths are on that
branch, not on this one).

Written by the implementer session of 2026-12-01 (step 1 only). The session
changed only this file; it changed no code, no test, no registration, no
addendum, and no results file. Its computations were read-only: scripts in
the session's scratch directory read the archived score study, and one
replay of three registered runs of part 1 with the unchanged code of `main`
(2a3bf07) on the recording platform (Apple M1, macOS arm64) wrote only to
that directory. No recorded (real) data were read. Nothing it computed is a
registered result, replaces one, or is committed.

## Status of this plan

**Step 1 is written and independently reviewed (four rounds); the owner
has not chosen.** Review round 1 was made and its findings worked in (the
assessment revised); review round 2 was made and its findings worked in
(the robustness of the classification against the Jacobian estimate, the
counts of B(a), the options of D and F); review round 3 (pass with minor
findings) was made and its two findings worked in by hand (the side of b
of the 145 settings and the option Q-g++, also deferred mechanically to
Issue 652, now closed; the wording of the advice); review round 4 (pass
with one minor finding, this status) was made. Steps 3
to 5 wait for the review to close and for the owner's choice among the
options at the end of the assessment.
Nothing is fixed: the registration (digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0), the
addenda to registrations 14 and 5, the thresholds, the calibration, the
code, and the three registered results files under
`products/discovery-lab/results/registered/` are unchanged.

## Checked before writing

On 2026-12-01 (this branch at 2a3bf07, equal to `main`):

- `rule.score` computes d² by the Woodbury identity with
  `np.linalg.lstsq(inner, b, rcond=None)` (inner = J'J of the fit plus
  J_w' M^-1 J_w of the withheld prediction); its docstring already states
  the deviation at weak directions (the "Discoveries" of the plan of F148,
  limitation 2).
- `identify.fit` stores the information J'J and the covariance, not the
  fit's Jacobian itself, nor which parameters are at a bound
  (`least_squares` returns `active_mask`, which the `Fit` does not keep).
- A session's withheld evaluation passes iff every frozen candidate passes
  every withheld setting (`SessionResult.withheld_passed`); the reported
  withheld pass rate of a run counts those sessions over all sessions of
  the run, with a Wilson interval (`compare.describe`).
- No terminal outcome, control, or the registered hypothesis uses the
  score (the report of the analysis, question 7; registration 16).
- F4's fitted box: f1 and f2 from 1 kHz to 200 kHz, Q1 from 0.5 to 10, k
  from 0.0003 to 0.3 (`family.py`); F2 is nested in F4 on F4's boundary
  (registration 2).

## Risk

This step changes the plan, the handoff note, and the completion record
`.agents/completion/648.json`: **Level 2**, no trigger. The plan and the
handoff note alone would be Level 1, but the completion record is not on
the Level 1 paths of `scripts/lib/risk.sh` (`risk_level1_path`), so the
path minimum the scripts derive is 2; the change is never stated below it.

The later steps (an addendum to registration 8.2 with its own digest, a
change of `rule.score` and of the counting, tests) touch `src/` and tests
(Level 2 by path) and change how a registered statistic is computed and
counted from part 2a on. I assess them at **Level 3** (the trigger: a
scientific claim's rule, the withheld evaluation that the product reports),
with the full verification, a full review after it, and the owner's
approval of the exact head; the step that implements them confirms or
raises this.

## Skills

Skills: none (no visual deliverable: the assessment is text and tables in this plan)
Skills: none (no lesson's teaching changes; ADR 023 decision 2: not applicable)

## Steps

1. **The assessment** (this session): the section below, with its options
   and advice. Written, and revised after review rounds 1, 2, and 3.
2. **The independent review of the assessment** (the supervisor runs it),
   and its findings worked in. *Done:* rounds 1 to 4 made and their
   findings worked in; rounds 3 and 4 passed with minor findings.
3. **The owner's choice** among the options (the quantity and the bound;
   the computation; the counting). *Waits.*
4. **The addendum to registration 8.2** in the form of the addendum to
   registration 5: its own text between markers in the plan of F148, a
   byte copy beside `products/discovery-lab/registration-addendum-5.md`,
   its digest in `registration.py`, written before part 2a computes
   anything; with a check that the registration's digest, both earlier
   addenda, and the three results files are byte-identical. *Waits for 3.*
5. **The code and the tests**: `rule.score` and the counting as the
   addendum states; tests against exact rational references for evaluable
   and not-evaluable cases; part 1's registered files unchanged
   (checksums), no recomputation replacing them; the README and manifest
   of the product state the addendum. *Waits for 4.*

## Assessment of the evaluability bound (step 1)

Written 2026-12-01 for the owner; a supplementary analysis made after the
registered results of part 1 were seen. Every number of part 1 below is
computed from the archived score study (18,416 scores in 1,680 sessions,
the Mac) or from the replay named above; the definitions follow each
table so that the numbers can be recomputed.

### A. What the registered score does at the weak directions

Registration 8.2: d² = r' (Σ_pred + Σ_meas)^-1 r, Σ_pred = J_w C J_w' with
C the fit's covariance (the inverse of the information J'J) and J_w the
withheld prediction's Jacobian; the setting passes iff d² is at most the
χ² quantile with d_w degrees of freedom at (1 − α)^(1/m). This is a
predictive check with the linearised (Wald, delta-method) prediction
covariance.

Three facts that the assessment rests on:

1. **The deviation from 8.2 is caused by the cutoff of the solve, and by
   nothing else.** In the replay (C2e, C3 at k = 0.00136233, comparison
   (b) at 0.5 T with S1; 1,424 scores; the replayed d² equal to the
   registered ones to the last bit), the same Woodbury form with an
   ordinary LU solve (`np.linalg.solve`) instead of `lstsq` agrees with the
   exact rational reference of 8.2:

   | Scores (replay) | n | `lstsq` (registered code): largest relative gap, pass/fail flips | `solve`: largest relative gap, flips |
   |---|---|---|---|
   | regular (s_rel ≥ 1e-7) | 832 | 1.1e-8, 0 | 2.7e-10, 0 |
   | weak, ρ ≤ 1 | 251 | 0.48, 0 | 9.1e-11, 0 |
   | weak, 1 < ρ ≤ 10 | 191 | 0.96, 0 | 3.8e-11, 0 |
   | weak, 10 < ρ ≤ 1e3 | 81 | 0.99, 0 | 1.6e-12, 0 |
   | weak, ρ > 1e3 | 69 | 1.0, 62 | 1.0e-2, 0 |

   s_rel: the smallest singular value of the fit's Jacobian (as the
   optimiser returned it) over the largest. ρ: the square root of the
   largest eigenvalue of M^-1/2 Σ_pred M^-1/2, M = diag(SE²), with Σ_pred
   computed exactly; the reference is d² in rational arithmetic from the
   stored information and the float inputs, as in the archived study.
   Forming Σ_pred + M directly fails (a singular matrix) or turns negative
   at ρ > 1e3, and differs by up to 0.21 for regular scores with ρ > 10;
   the Woodbury form with an SVD of the fit's Jacobian differs by up to
   0.46. Neither is a candidate.

2. **Every one of the 265 flips is a score whose linearised prediction is
   empty.** All 265 (all at 200 kHz, all F4, all with a parameter at its
   bound) have ρ ≥ 7.5e12: the linearised prediction SD exceeds the
   measurement SE by more than twelve orders of magnitude. The exact
   formula passes them because a prediction that wide excludes nothing.
   Any bound between 1 and about 1e12 on ρ therefore classifies the same
   flips as not evaluable; the bound decides only how many other scores
   join them.

3. **At the weak directions the registered number itself is not
   reproducible from the data.** The fit's Jacobian is a finite-difference
   estimate; it differs from a central-difference estimate with one
   Richardson step (a one-sided step at a bound) by a median 4.2e-7
   relative over the weak scores. "Relative" is the archived study's
   `jac_fd_gap`: the largest absolute entry of the difference over the
   largest absolute entry of the central Jacobian (an entrywise maximum
   norm, not the spectral norm). For the fit Jacobians of part 1 (mostly
   48 × 4) the spectral relative error lies within a factor √(48·4) ≈ 14
   of it either way. By Weyl's inequality for singular values (Golub and
   Van Loan, *Matrix Computations*), a singular value below the spectral
   error is not resolved by the Jacobian: the two estimates give s_rel
   differing by a factor up to 81 (median about 4) in the 2,976 weak
   scores, and the exact d² from the two differs by a median 1 % and up to
   97 % (no pass/fail flip in part 1). The weak set (s_rel < 1e-7) lies at
   this resolution limit.

   The gap has a heavy tail, and it is **not** at the bound: split by
   whether a parameter is at its bound (the optimiser's `active_mask`),

   | Weak scores (s_rel < 1e-7) | n | gap: 10th pct | median | 90th pct | largest |
   |---|---|---|---|---|---|
   | a parameter at its bound | 2,320 | 3.1e-7 | 4.2e-7 | 4.3e-7 | 0.18 |
   | no parameter at a bound (interior) | 656 | 3.1e-7 | 3.6e-2 | 0.36 | 1.2 |

   The 504 weak scores with a gap above 1e-4 are 464 interior fits and 40
   at a bound; every one of the 265 flips has a gap of at most 4.3e-7. The
   one-sided step at a bound is therefore not the cause of the tail; the
   tail sits at interior F4 fits, and its cause (for example the step size
   against the model's curvature at those fits) is not examined (section
   G). Among the regular scores, 448 (all F4, s_rel from 1.0e-7 to
   1.4e-4) have s_rel below their own measured gap: by their own accuracy
   they are unresolved, though the bound 1e-7 calls them regular
   (section B(c)).

### B. Question 1: on what quantity can evaluability rest

The criterion must be fixed before the withheld measurement is compared:
it may use the frozen fit, the withheld prediction's Jacobian, and the
measurement SE, never the residual r. (Registration 8.2 takes the SEs from
the withheld measurement itself; a criterion that uses them does not use
whether the setting passes, but the SE comes from the same capture. The
alternative is the sigma model's SE at the setting, registration 6.1,
which is known before any withheld reading. This is option Q-e below.)

**(a) The prediction SD against the measurement SE (ρ).**

- *Measures:* how much wider the frozen candidate's prediction is than the
  measurement's error, in the least favourable direction of the d_w
  observables (the eigenvalue form is independent of the basis of the
  observables and, to first order, of the parametrisation; the per
  observable maximum that the analysis used is at most 1.7 times smaller
  in the replay).
- *Justification:* the power of the registered test. A discrepancy of δ
  measurement SEs in one observable, against a prediction SD of ρ SEs on
  it, gives d² a noncentral χ² with noncentrality δ²/(1 + ρ²). At the
  registered limit of a two-observable setting with m = 8 (15.99; α per
  setting 3.4e-4) the power is:

  | ρ | δ = 3 | δ = 6 | δ = 10 | δ = 20 |
  |---|---|---|---|---|
  | 0 | 0.197 | 0.982 | 1.000 | 1.000 |
  | 1 | 0.044 | 0.643 | 0.999 | 1.000 |
  | 2 | 0.007 | 0.123 | 0.724 | 1.000 |
  | 3 | 0.003 | 0.027 | 0.244 | 0.992 |
  | 5 | 0.001 | 0.005 | 0.032 | 0.521 |
  | 10 | 0.000 | 0.001 | 0.003 | 0.034 |

  At ρ = 10 the setting cannot detect a discrepancy of 20 SEs; at ρ = 3 it
  detects 10 SEs one time in four. A bound on ρ is thus justified as a
  bound on the smallest discrepancy the setting can detect with a stated
  power. **Statistics does not fix the bound**: it follows from two
  choices that are scientific, not statistical, the discrepancy that
  matters (δ*) and the power required (for example, δ* = 10 SE with power
  ≥ 0.5 gives ρ ≤ about 2.4 at this setting). The diagnostic bound of 10
  corresponds to no stated δ* and power; it is not justified by this
  argument.

  The table and the value 2.4 hold for **one setting type only**: d_w = 2
  with the registered m = 8 (α = 0.0027, `ALPHA` in `registration.py`;
  the limit is the χ² quantile at (1 − α)^(1/m)). The limit
  and the noncentrality needed for a given power change with d_w and m,
  so the same δ* and power give another bound b at every other setting
  type. For δ* = 10 SE and power 0.5, at the limits registered in part 1:

  | d_w | m | limit | b |
  |---|---|---|---|
  | 2 | 4 | 14.60 | 2.52 |
  | 2 | 8 | 15.99 | 2.38 |
  | 2 | 14 | 17.11 | 2.28 |
  | 6 (square wave) | 8 | 25.03 | 2.00 |
  | 6 (square wave) | 14 | 26.33 | 1.92 |
  | 60 (part 2b, one setting) | 1 / 8 | 94.98 / 104.4 | 1.34 / 1.10 |

  (the part 2b row is illustrative: its m is not examined.) An addendum
  should therefore fix **δ* and the power**, and compute b per setting
  from d_w and the registered m (by the noncentral χ² above); it should
  not copy one number. The argument also assumes that the discrepancy
  lies along the widest direction of the prediction (relative to the
  SEs): a discrepancy along a narrower direction keeps more power, so ρ is
  the worst case of the setting, not its power against every
  discrepancy.
- *On part 1* (ρ from the archived exact prediction variances, per
  observable maximum, strictly above the bound; "weak" as in the analysis,
  s_rel of the central Jacobian < 1e-7, the same definitions as the part 1
  table of B(e)):

  | Bound | Scores with ρ above it | of them weak (F4) | of them regular |
  |---|---|---|---|
  | 1 | 2,739 | 1,642 | 1,097 |
  | 3 | 1,713 | 1,054 | 659 |
  | 10 | 1,065 | 687 | 378 |
  | 100 | 487 | 340 | 147 |

  The regular scores with ρ > 10 are mainly the LED extrapolations (C7b,
  F6': 160; C2e, F6: 138; the withheld amplitudes 1.7 to 2.0 V above the
  development range) and 80 scores of F4 with s_rel between 1e-7 and
  1.6e-4. In those 378 the code equals the exact formula (361 pass, 17
  fail; 193 passes with the measurement more than six SEs from the
  prediction). By the power table these passes are of low power: at
  ρ > 10 a discrepancy of 20 SE is detected less than one time in 25.
  Only a rule on the total ρ (Q-a, Q-b) removes them; Q-c and the advised
  Q-g do not (section B(e)).
- *Weaknesses:* (1) ρ is linearised: it ignores the box and the model's
  nonlinearity. In 342 of the 687 weak scores with ρ > 10, moving along
  the weak directions across the whole box shifts the prediction by less
  than one SE (linearly along the direction), and ρ exceeds that
  box-limited shift by a factor of 19 to 16,000. There the score is "not
  evaluable" by the linear covariance, while a bounded analysis might
  find the setting informative; the linear covariance, not the setting,
  is then what fails (Bates and Watts, *Nonlinear Regression Analysis and
  Its Applications*, 1988, on the limits of the linear approximation).
  (2) ρ alone is not specific to the Issue's case: it also classifies
  wide but well-resolved predictions (extrapolation) as not evaluable,
  which changes the reported withheld pass rates of C2e and C7b (and part
  2a's R3), a scope larger than "practically unidentified directions".

**(b) The influence of the weak directions on the withheld prediction.**

- *Measures:* how far the prediction can move, in SEs, along the
  unresolved directions within the fit's box (the analysis: per direction
  |J_w v / SE| times the length of the box along v).
- *Justification:* practical identifiability by the extent of a direction
  over the admissible region, the idea of the profile likelihood (Raue et
  al., Bioinformatics 25, 2009, 1923–1929); it answers whether the
  unresolved direction matters for this setting, which conditioning alone
  does not.
- *On part 1:* 345 weak scores (302 sessions) can move by at least one SE;
  they hold all 265 flips; 329 of the 345 pass by the exact formula, 64 by
  the code.
- *Weaknesses:* linear along a straight line and one direction at a time;
  the box is a modelling choice, not data; the threshold "one SE" is as
  open as ρ's bound; it says whether the prediction is undetermined, not
  how wide the test is; it needs the fit's Jacobian and box, which the
  `Fit` does not store (a code change).
- *Against Q-c (B(e)):* it does not use the size of the unresolved
  singular values, only their directions and the box, and the directions
  are resolved where the values are not. In the replay its classification
  is the same with either Jacobian estimate at every bound tried (0 of
  1,424 scores change class at 1, 2.4 and 10 SE), where Q-c's changes for
  up to 124 (B(e), "Is Q-c's classification reproducible?"). But it sets
  the influence against the box, not against the score's width: a setting
  it leaves evaluable is still scored with the linearised Σ_pred, whose
  unresolved part may be far wider than the box allows (in the replay at
  b = 2.4, 158 of the 233 scores with ρ_u > 2.4 are evaluable under Q-f).

**(c) The conditioning of the fit's Jacobian (s_rel).**

- *Measures:* whether a direction of the parameters is resolved by the
  development data.
- *Justification:* numerical rank: a singular value below the Jacobian's
  own error is not determined by it (fact A3; Weyl's inequality). The
  bound 1e-7 used by the analysis sits below the median accuracy of the
  finite-difference Jacobian (4.2e-7), so a bound tied to that accuracy
  has a basis, unlike an arbitrary cutoff such as the default of `lstsq`.
  But the median is not the accuracy at every score (fact A3): at the 656
  interior weak fits the measured gap reaches 3.6e-2 at the median, and
  448 regular F4 scores have s_rel below their own gap. A τ fixed at the
  median would call those 448 resolved; the weak scores are unresolved
  under either reading (every one of the 2,976 has s_rel below its own
  gap). A τ with a basis is therefore tied to the accuracy **of the
  Jacobian being classified**: a per-fit estimate (for example the gap
  between the fit's Jacobian and a central difference at the frozen fit,
  taken in the spectral norm), or a fixed τ at a stated high percentile of
  that accuracy, examined over the fits it will classify; not the median
  of all of them.
- *On part 1:* 2,976 scores (central Jacobian; 2,928 with the fit's own
  Jacobian), all F4, 372 sessions; all 265 flips.
- *Weaknesses:* it is a property of the candidate, not of the setting: it
  marks every withheld setting of the candidate, also those the weak
  direction does not touch: 1,334 of the 2,976 have ρ ≤ 1, among them every
  square-wave setting (744). As the sole rule it would make 13 sessions
  wholly unevaluable that are informative at most settings. It depends on
  the parametrisation and on the Jacobian's accuracy, so its bound is
  numerical, not statistical.

**(d) A parameter at its bound.**

- *Measures:* whether the fit's minimum lies on the edge of the box.
- *Justification:* at a boundary the regular asymptotics of the maximum
  likelihood estimator, on which C = (J'J)^-1 rests, do not hold (Self and
  Liang, Journal of the American Statistical Association 82, 1987,
  605–610).
- *On part 1:* 4,120 scores in 534 sessions, of F4 (2,440), F2 (1,232),
  F2dp, F3, F6, F6'; all 265 flips.
- *Weaknesses:* far too broad: it covers well-determined predictions of
  F2, F3 and others whose scores agree with the exact formula; the `Fit`
  does not store the active set (a code change); it signals that the
  covariance is approximate, not that the test is empty.

**(e) A combination (option Q-c below; my advice is its resolution-floor
form Q-g with the flag of Q-g+, at the end of this section, because Q-c
itself is not reproducible).** Not evaluable iff the
part of Σ_pred that comes from the *unresolved* directions of the fit
(singular values below τ times the largest, τ tied to the accuracy of the
fit's Jacobian) makes the prediction wider than b measurement SEs (the
largest eigenvalue of M^-1/2 Σ_pred,unresolved M^-1/2 above b²). It is
specific to the Issue's case (an extrapolation with resolved parameters
stays evaluable and is scored as registered), per setting (squares and low
frequencies of a weak F4 stay evaluable), basis-free in the observables,
and rests on (c) for "unresolved" and on (a) for "too wide". It inherits
(a)'s open bound b and (a)'s linearisation, and it needs the fit's
Jacobian (its singular values and vectors) in the `Fit`.

**What Q-c does not do, plainly.** Q-c leaves every setting whose total
ρ exceeds the power-derived bound evaluable as long as the excess comes
from resolved directions. On part 1 that is the 378 regular scores with
total ρ > 10 of (a) (C7b F6' 160, C2e F6 138, 80 F4 with s_rel 1e-7 to
1.6e-4): they stay evaluable, 361 of them pass, and 193 pass with the
measurement more than 6 SE from the prediction, at a power that by the
table in (a) is near α for any discrepancy up to 20 SE. In the replay
(below), at b = 2.4, 172 scores are evaluable under Q-c with total ρ >
2.4 (160 of C2e, 12 of C3), 170 pass, 113 of them more than 6 SE off. Q-c
removes the empty passes **caused by unresolved directions**, not every
uninformative pass.

*Why the scope is limited to unresolved directions.* The Issue asks about
the withheld score at practically unidentified directions, where the
registered number is not reproducible from the data (fact A3) and the
code departs from 8.2 (fact A1). A wide prediction from resolved
parameters (an extrapolation) is computed reproducibly and exactly as
registered; its low power is a property of the registered test design
(which settings were withheld, and how far they lie outside the
development range), part of the separate uncertainty problem the owner
set apart. Classifying it "not evaluable" would change what C2e, C7b, R3
and R2's secondary score report, beyond the Issue.

*What b means under Q-c.* Σ_pred = Σ_resolved + Σ_unresolved, both
positive semidefinite, so the total ρ is at least the unresolved ρ_u. A
setting that Q-c marks not evaluable (ρ_u > b) therefore has, by the
unresolved directions alone, less than the stated power against δ*: the
power meaning of b holds exactly for the **not evaluable** side. For an
**evaluable** setting, ρ_u ≤ b says only that the unresolved directions
do not by themselves take the power below the target; the setting's
power is that of its total ρ, and it reaches the target only when the
resolved share is small too. b under Q-c is thus justified as "the
unidentified directions alone make the test uninformative against δ*",
not as "an evaluable setting has the stated power".

*A variant that shows both (Q-c+).* Q-c as the outcome, and beside each
evaluable setting a flag *low power* when its total ρ exceeds the
power-derived bound b of that setting (reported, not scored, like the per
observable z of 8.2). The pass/fail and the counting stay those of Q-c;
the owner and the reader see which passes exclude little. On part 1 the
flag would mark the 378 regular scores with ρ > 10 at b = 10, and more at
b ≈ 2.4.

**Q-c computed directly on the replay.** The archive does not hold the
unresolved share separately, but the replay of 1,424 scores holds the
fit's Jacobian (its J'J equals the stored information exactly). With
ρ_u from the SVD of that Jacobian, unresolved = s_rel < τ = 1e-7:

| b | Q-c, ρ_u > b: scores (sessions) | stand-in, weak and total ρ > b | both | total ρ > b, any candidate | Q-c at τ = 1e-5 / 1e-4 | flips left evaluable |
|---|---|---|---|---|---|---|
| 1 | 339 (74) | 341 | 339 | 517 | 354 / 367 | 0 |
| 2.4 | 233 (73) | 233 | 233 | 405 | 244 / 257 | 0 |
| 10 | 150 (70) | 150 | 150 | 311 | 156 / 168 | 0 |
| 100 | 75 (69) | 75 | 75 | 77 | 77 / 77 | 0 |

At weak scores the total ρ over ρ_u is 1.00 at the median, 1.24 at the
90th percentile, and at most 1.81: in the replay the stand-in (weak by
the fit's Jacobian, eigenvalue ρ of the whole Σ_pred) is an upper bound on
Q-c's count, and within two scores of it. The part 1 table below is a
looser proxy: it takes "weak" from the central Jacobian and ρ as the per
observable maximum (up to 1.7 times smaller than the eigenvalue form), so
it is neither strictly above nor below Q-c's count. The
counts grow with τ (the 448 regular F4 scores of fact A3 sit there),
which is why τ needs the basis of (c). The 62 flips of the replay all
have ρ_u ≥ 7.4e12.

**Is Q-c's classification reproducible? No.** ρ_u scales as 1/s along
each unresolved direction, and those s are the singular values fact A3
declares not resolved. On the replay, Q-c was computed with both Jacobian
estimates: the fit's own, and the central difference with one Richardson
step (one-sided at a bound) of the archived study, joined score by score
(its stored singular vectors give back the archived influence `per_unit`
to 6.9e-15). Both estimates call the same 592 scores unresolved at
τ = 1e-7 (520 with two unresolved directions, 72 with one), and the
unresolved subspaces agree (every cosine of their principal angles above
0.99999); only the singular values differ. ρ_u from the fit's Jacobian
over ρ_u from the central one is 0.32 at the median, from 0.12 to 1.04.

| Rule (replay, 1,424 scores, τ = 1e-7) | b | not evaluable: fit Jacobian | central Jacobian | change class | of them pass by the exact formula | sessions whose not-evaluable set changes |
|---|---|---|---|---|---|---|
| Q-c, ρ_u > b | 1 | 339 | 428 | 89 | 89 | 67 |
| | 2.4 | 233 | 357 | **124** | 124 | 66 |
| | 10 | 150 | 221 | 71 | 71 | 65 |
| | 100 | 75 | 82 | 7 | 7 | 7 |
| Q-g, ρ_u at the resolution floor > b | 1 | 93 | 92 | 1 | | |
| | 2.4 | 88 | 88 | 0 | | |
| | 10 | 82 | 82 | 0 | | |
| Q-f, box-limited influence of the unresolved directions > b SE | 1 | 78 | 78 | 0 | | |
| | 2.4 | 75 | 75 | 0 | | |
| | 10 | 72 | 72 | 0 | | |

At τ = 1e-5 Q-c changes class for the same 89, 124, 71 and 7 scores. So
at the advised b ≈ 2.4, a third of the scores Q-c would call not
evaluable under either estimate (124 of 357) change class with the
finite-difference scheme, in 66 of the 73 sessions concerned; every one of
them passes by the exact formula with either Jacobian (fact A3: no
pass/fail flip between the two). The outcome "not evaluable" under Q-c
is then not reproducible from the data, the defect the Issue raises
against the registered number. Q-c as defined above is therefore not
advised.

*Two rules that do not use the size of the unresolved singular values.*

- **Q-g, Q-c at the resolution floor.** As Q-c, but every unresolved
  singular value is replaced by the resolution τ · s_max: ρ_g is the
  square root of the largest eigenvalue of
  M^-1/2 J_w V_u V_u' J_w' M^-1/2 / (τ s_max)², with V_u the unresolved
  singular vectors. A singular value below the resolution is at most
  about τ · s_max, so ρ_g is a lower bound on the linearised width that
  the unresolved directions give: ρ_g > b says that **even the largest
  unresolved singular value the Jacobian allows** leaves the setting below
  the stated power against δ*. It uses only what is resolved (the
  subspace, s_max, and J_w) and τ. In the replay it is reproducible (the
  table; ρ_g from the two estimates within 0.86 to 1.11 of each other),
  and it classifies all 62 flips not evaluable (ρ_g ≥ 9.5e10). Its count
  depends on τ, which now sets a width and not only a class: at b = 2.4,
  88 scores at τ = 1e-7, 74 at τ = 1e-5, and 87 with each score's own
  measured accuracy (`jac_fd_gap`) as τ, the same with either estimate.
  Its weakness is the evaluable side: a setting with ρ_g ≤ b < ρ_u (at
  b = 2.4, 145 scores of the replay by the fit's Jacobian) is evaluable
  though its unresolved width may be much larger; its d² is the exact 8.2
  number on an input that is not reproducible (fact A3; in part 1 no
  pass/fail flip from it). "Not determined" holds for the size of that
  width only, not for its side of b: the 233 scores Q-c marks with the
  fit's Jacobian are all among the 357 it marks with the central one (the
  124 changes of class are exactly 357 − 233), so both estimates put every
  one of the 145 above b. Q-g thus buys its reproducibility by leaving
  evaluable 145 of the 233 scores (62 %) that Q-c would remove at b = 2.4
  with either estimate; under N-i they count as passed or failed by their
  d², and the *low power* flag of Q-g+ below does not mark them. A second
  reported flag would make them visible without counting them (Q-g++,
  section F): *unresolved width above the floor*, set at an evaluable
  setting whose prediction has a component along the unresolved subspace
  (ρ_g above a stated small fraction of b), or whose box-limited influence
  (Q-f) exceeds its threshold. Its counts and its reproducibility are not
  computed on the replay.
- **Q-f, box-limited influence (B(b)).** Reproducible in the replay at
  every bound; its weaknesses are those of B(b), above all that its
  evaluable settings keep a linearised Σ_pred wider than the box allows.

*The low-power flag in the floor form (Q-g+).* The flag of Q-c+ uses the
total ρ, which contains ρ_u and so inherits its irreproducibility. Its
floor form takes the total ρ of Σ_pred with every unresolved singular
value replaced by τ · s_max (the resolved ones as estimated). In the
replay it marks, among the settings evaluable under Q-g, 172 at b = 2.4
(161 at b = 10), and none of them changes with the Jacobian estimate, at
τ = 1e-7, 1e-5, or the per-fit accuracy.

What the choice of b does on part 1 (weak by the central Jacobian, ρ of
the whole Σ_pred as a stand-in for the unresolved part, which the archive
does not hold separately; a proxy for Q-c, not Q-c itself, see the
replay above):

| Rule | Not evaluable: scores (sessions) | of them pass by the exact formula | by the code | flips left among evaluable scores |
|---|---|---|---|---|
| weak and ρ > 1 | 1,642 (361) | 1,626 | 1,361 | 0 |
| weak and ρ > 10 | 687 (315) | 671 | 406 | 0 |
| weak, moves ≥ 1 SE in the box | 345 (302) | 329 | 64 | 0 |
| ρ > 10, any candidate | 1,065 (427) | 1,032 | 767 | 0 |
| weak (conditioning alone) | 2,976 (372) | 2,960 | 2,695 | 0 |

Every rule removes all 265 flips, because they lie at ρ ≥ 7.5e12; the
choice among them is not decided by part 1's flips, and it should not be
decided by what it does to part 1's pass rates (that would be a choice by
outcome).

### C. Question 2: the score for evaluable cases equal to 8.2

The registered formula is d² = r' (J_w C J_w' + M)^-1 r. For evaluable
scores the computation can stay the Woodbury form, with the cutoff
removed: solve the positive definite inner matrix (the fit's information
plus J_w' M^-1 J_w) by an ordinary solve (LU, or a Cholesky
factorisation), never by a truncating least-squares solve. In the replay
this equals the exact reference to 2.7e-10 relative over every regular
and every weak score with ρ ≤ 1e3, and with no flip anywhere (fact A1).
The per observable z of 8.2 (reported, not scored) keeps its present
computation.

The test of step 5 (the Issue's criterion 3): reference cases taken from
the replay of registered sessions, each with the float inputs (the
information, J_w, the SEs, r) and the exact d² as a rational number,
computed once by rational arithmetic in the test itself or stored as a
fraction; tolerance 1e-9 relative, and the pass/fail equal. At least: a
regular score; a weak score with ρ ≤ 1 (where the code now differs by up to
48 %); a weak score with 1 < ρ ≤ b; and the not-evaluable cases on both
sides of the bound, with the outcome "not evaluable" and no pass/fail.
The cases are chosen by their ρ and s_rel, not by whether they pass. The
registered files of part 1 are not recomputed into; the tests read
fixtures of their own.

What exactness does not give: in the weak cases the exact formula is exact
in its arithmetic, not in its input (fact A3); "equal to 8.2" means equal
on the stored inputs. The same holds for the evaluability outcome, and
there it matters more: under Q-c the class of 124 of 357 replayed scores
at b = 2.4 changes with the Jacobian estimate (B(e)); under Q-g and Q-f
it does not in the replay. The test of step 5 should therefore include a
not-evaluable case whose class is checked with both Jacobian estimates.

### D. Question 3: counting "not evaluable"

Per setting the outcome becomes one of passed, failed, not evaluable. For
a frozen candidate and a session the options are:

- **(i) Three categories, failure first (my advice).** A session's
  withheld evaluation is *failed* if any evaluable setting of any frozen
  candidate fails; *passed* if every setting is evaluable and passes;
  *passed on the evaluable settings, n not evaluable* otherwise; *not
  evaluable* if no setting is. The pass rates report every category over
  all sessions of the run (the denominator unchanged, a Wilson interval
  each); m in (1 − α)^(1/m) stays the registered number of withheld
  settings, so the thresholds do not depend on the evaluability.
- **(ii) Not evaluable counts as failed.** Conservative ("not shown to
  predict"), but it reports a failure that no measurement showed; it is
  the code's present behaviour at the flips, without its arbitrariness.
- **(iii) Not evaluable counts as passed.** The exact formula's behaviour;
  a pass that excludes nothing (fact A2).

- **(iv) Sessions with a not-evaluable setting leave the denominator.**
  A selection by a property that depends on the session's data; it biases
  the rate toward sessions with well-determined fits. Advised against.
- **(v) Reduce m to the evaluable settings.** Makes the threshold depend
  on the evaluability, so on the data; advised against.

Option (i) removes the empty passes only as far as the rule does: under
Q-c or Q-g a pass at an evaluable setting with a wide resolved prediction
(the 378 regular scores with total ρ > 10 of B(a), 193 of them passing
more than 6 SE off) is still counted *passed*, a pass of low power of the
same kind (iii) is criticised for; under Q-g also a setting whose
unresolved width lies between ρ_g and an undetermined ρ_u (B(e)). Option
(i) with Q-g+ (B(e)) reports the passes of low power with the flag *low
power*, beside the categories, without changing them; with Q-a they
become not evaluable.

Neither a terminal outcome, nor a control, nor the registered hypothesis
changes under any option.

On part 1, as an illustration only (computed after the results were seen;
the evaluable settings scored by the exact formula, which the corrected
computation equals), option (i) with the rule "weak and ρ > 10" gives over
the 1,680 sessions: passed 1,143, passed on the evaluable settings 315,
failed 222 (registered as computed: 1,177 passed; by the exact formula:
1,442 passed). With "weak and ρ > 1": 1,097, 361, 222. With "ρ > 10, any
candidate": 1,047, 406, failed 209, and 18 sessions of C2e with no
evaluable setting. Part 1's registered numbers stay those of its files; an
addendum applies from part 2a on, and these numbers can only be reported
as a supplementary analysis.

### E. Question 4: does the recorded track of part 2a meet the same cases

What is known:

- **R1** (transfer at the capacitor; candidates F1, F2, F4; development
  the 15 frequencies below 60 kHz; withheld 79.5, 108.1, 147.1, 200 kHz).
  The mechanism of part 1 can occur: F4 fitted to data that one resonance
  explains, with the second resonance not fixed inside the development
  band and a box edge at 200 kHz, a withheld frequency. F4 is scored only
  if it is frozen (decided, in the tie group, in R when inconclusive, or
  the smallest χ² when outside the family).
- **R2** (the ring-down as one setting, d_w = 2). In the secondary
  analysis Σ_pred is scaled by B and the ring-down's SEs are not
  (registration 12), so ρ grows by √B. If B is of the order of the reduced
  χ² F145 reported for these exports (3,450 to 5,490), that is a factor of
  59 to 74: under a rule on ρ alone, R2's secondary score can be not
  evaluable without any weak direction. Under rule (e) (Q-c, and its
  floor form Q-g) it is not.
- **R3** (the LED, F0, F6, F6'; withheld 1.7 to 2.0 V and 1.95 V above the
  development amplitudes). On the simulator the same extrapolation gave ρ
  > 10 in 298 regular scores (C2e, C7b). Under a rule on ρ alone R3's
  scores may be not evaluable; under rule (e), not unless a direction is
  unresolved.
- **Part 2b** (the thermal scenarios; one setting has 60 observables):
  not examined. The eigenvalue form of ρ applies to any d_w.

What is not known, and deliberately not examined: whether F4 is frozen in
R1 or R2, the s_rel and ρ of any recorded fit, and B. Computing them with
the frozen code on the recorded data before the addendum would be a look
at part 2a's data; the addendum is to be written without it.

### F. Options for the owner

| | Option | Consequence | Risk |
|---|---|---|---|
| Q-a | ρ alone, bound b per setting from a stated δ* and power (for example δ* = 10 SE, power 0.5: b ≈ 2.4 at d_w = 2, m = 8; 1.9 to 2.5 at the other setting types of part 1, B(a)) | One rule for every wide prediction; justified by power | Covers extrapolation (C2e, C7b, R3, R2 secondary): beyond the Issue's case; changes what a "not evaluable" LED or ring-down score means; linearised |
| Q-b | ρ alone with b = 10 | The analysis's diagnostic | No stated basis (the owner's condition); power at ρ = 10 is near α for any δ ≤ 20 SE; same scope as Q-a |
| Q-c | Unresolved directions (s_rel < τ, τ from the accuracy of the Jacobian classified) whose share of Σ_pred exceeds b SEs, b per setting from δ* and power (not advised: not reproducible) | Specific to the Issue; per setting; extrapolations scored as registered. In the replay: 233 scores not evaluable at b = 2.4, τ = 1e-7 (computed directly, B(e)); the part 1 counts of B(e) are a proxy (stand-in quantities), not Q-c's counts | Leaves settings with total ρ above the power-derived bound evaluable: the 378 regular scores of part 1 with ρ > 10 stay evaluable, 361 pass, 193 of them more than 6 SE off, at a power near α; b's power meaning holds for the not-evaluable side only. **The class is not reproducible:** ρ_u scales with the unresolved singular values (fact A3); in the replay at b = 2.4, 124 of the 357 scores that either Jacobian estimate calls not evaluable change class with the estimate (89 at b = 1, 71 at b = 10; 66 of 73 sessions; B(e)). Two bounds (τ, b), both to be justified in the addendum; τ is sensitive to the Jacobian's accuracy (448 regular F4 scores below their own gap); needs the fit's Jacobian in the `Fit`; linearised |
| Q-c+ | Q-c, and a reported (not scored) flag *low power* at evaluable settings whose total ρ exceeds the setting's b | As Q-c; the reader sees which passes exclude little | As Q-c, and the flag inherits ρ_u's irreproducibility; one more reported field |
| Q-g | Q-c at the resolution floor: the unresolved singular values replaced by τ · s_max, so ρ_g is a lower bound on the unresolved width; not evaluable iff ρ_g > b (my advice, as Q-g+) | Uses only resolved quantities and τ; reproducible in the replay (0 to 1 of 1,424 scores change class at b = 1, 2.4, 10); 88 not evaluable at b = 2.4, τ = 1e-7; all 62 flips not evaluable; extrapolations scored as registered; b's power meaning holds for the not-evaluable side | τ sets a width, not only a class (at b = 2.4: 88 at τ = 1e-7, 74 at 1e-5, 87 per fit); settings with ρ_g ≤ b < ρ_u stay evaluable (145 in the replay at b = 2.4, 62 % of what Q-c removes there; both Jacobian estimates put all of them above b, only the size of the width is undetermined) and are counted by their d²; the other risks of Q-c (resolved wide predictions evaluable, needs the fit's Jacobian in the `Fit`, linearised) |
| Q-g+ | Q-g, and the flag *low power* at evaluable settings whose total ρ, with the unresolved singular values at the floor, exceeds the setting's b | As Q-g; the flag is reproducible in the replay (172 flagged at b = 2.4, none changes with the estimate) | One more reported field; the flag needs the same δ*, power, and τ; it does not mark the 145 settings of the Q-g row |
| Q-g++ | Q-g+, and a second reported flag *unresolved width above the floor* at evaluable settings with a component along the unresolved subspace (ρ_g above a stated fraction of b, or Q-f's influence above its threshold) | Makes visible the settings Q-g leaves evaluable although every Jacobian estimate puts their unresolved width above b (145 in the replay at b = 2.4); what is counted stays that of Q-g | One more reported field and one more bound to justify; its counts and reproducibility are not computed on the replay |
| Q-d | Conditioning alone (s_rel < τ) | Simple; numerically founded | Per candidate: marks informative settings (1,334 weak scores with ρ ≤ 1 in part 1) |
| Q-e | Any of the above with the sigma model's SE (registration 6.1) in place of the measured SE | Decided entirely before the withheld reading | The scored d² still uses the measured SE; two SEs in one rule |
| Q-f | Box-limited influence (b) | Uses the admissible range, not the linear covariance; reproducible in the replay (0 of 1,424 scores change class with the Jacobian estimate at 1, 2.4, 10 SE) | Linear along a line, one direction at a time; the box is not data; its threshold is as open; settings it leaves evaluable are scored with a linearised Σ_pred wider than the box allows (158 of the 233 with ρ_u > 2.4 in the replay) |
| C-1 | Woodbury with an ordinary solve, no cutoff (my advice) | Equals 8.2 to 2.7e-10 in the replay where ρ ≤ 1e3; no flip | A not-evaluable rule is still needed: the exact score passes empty predictions |
| C-2 | Keep `lstsq` | No code change | Differs from 8.2 by up to 96 % at weak but evaluable settings |
| C-3 | Exact rational arithmetic in the product | Exact on the inputs | Slow for 60 observables; adds nothing over C-1 at the evaluable cases |
| N-i | Three categories, failure first, denominator unchanged, m registered (my advice) | Every session counted; no pass at a not-evaluable setting, no unmeasured failure; passes of low power at evaluable settings remain as far as the Q rule leaves them (under Q-g, the wide resolved predictions and the undetermined unresolved widths; flagged under Q-g+) | Reports one more category |
| N-ii | Not evaluable as failed | One pass rate as now | Reports failures no measurement showed |
| N-iii | Not evaluable as passed | One pass rate as now | Reports empty passes |
| N-iv | Drop from the denominator | — | Selection by a data-dependent property; advised against |
| N-v | Reduce m to the evaluable settings | — | The threshold then depends on the evaluability, so on the data; advised against |

**My advice: Q-g+ (Q-c at the resolution floor, with the low-power flag
in the same form) with C-1 and N-i**, with δ* and the power named in the
addendum (not from part 1's outcomes) and b computed from them per setting
from d_w and the registered m, and τ tied to the accuracy of the Jacobian
it classifies (a per-fit estimate, or a stated high percentile examined
over those fits; not the median of all fits, section B(c)). Reasons: the
Issue concerns unresolved directions; like Q-c, Q-g targets them per
setting and leaves well-resolved extrapolations scored as registered;
unlike Q-c, it does not use the unresolved singular values, so its
outcome is reproducible where Q-c's is not (B(e): 124 of 357 replayed scores change
class under Q-c at b = 2.4, none under Q-g); C-1 removes the only cause of
the deviation from 8.2 that part 1 shows; N-i neither invents a pass nor a
failure and keeps every session in the denominator. What it does not do:
Q-g keeps the passes of wide resolved predictions (on part 1, 378 regular
scores with ρ > 10, 193 passing more than 6 SE off) as evaluable passes of
low power, and leaves evaluable the settings whose unresolved width is
above b by both Jacobian estimates but only above its floor in size (145
in the replay at b = 2.4, 62 % of what Q-c removes there). The *low
power* flag makes the first visible without changing what is counted; it
does not mark the second. Q-g+ as advised accepts those as unflagged
evaluable scores; Q-g++ adds a second flag for them, at the cost of one
more bound, and is the owner's choice. Q-f is the
other reproducible rule; I place it second because it measures the
unresolved directions against the box, not against the width with which
the evaluable setting is then scored.
If the owner wants those passes out of the pass rate too, Q-a with a
stated δ* and power is the defensible form of the bound of ten SEs, at the
cost of a scope beyond the Issue; Q-b as it stands is not.

### G. What is not established

- The values of δ*, the power, and τ: they are choices for the owner,
  which this assessment informs but does not make.
- The cause of the heavy tail of the Jacobian's measured accuracy (fact
  A3): it sits at interior F4 fits (656 weak scores, median gap 3.6e-2),
  not at the one-sided step at a bound; the step size against the
  model's curvature is a candidate, not examined. The gap was measured in
  an entrywise maximum norm; the spectral norm that Weyl's inequality
  needs is known only within a factor of about 14 of it. Both bear on τ
  and on which scores are "weak".
- Q-c computed directly (ρ_u from the fit's Jacobian) beyond the 1,424
  replayed scores: the part 1 counts are the proxy of B(e).
- The reproducibility of Q-g and Q-f beyond the replay: measured on 1,424
  scores of three runs against one second Jacobian estimate (the archived
  central difference); the archive does not hold the fit's singular
  vectors for the other runs. Whether τ · s_max bounds the unresolved
  singular values also rests on τ being the Jacobian's accuracy in the
  spectral norm, known only within a factor of about 14 (fact A3).
- Whether a box-aware or profile-likelihood prediction interval would make
  part of the not-evaluable scores informative (342 of the 687 weak scores
  with ρ > 10 move less than one SE along the weak directions within the
  box, linearly). That is the uncertainty computation, a separate research
  problem by the owner's decision.
- Whether the multi-start of Issue #647 changes how often F4 ends with an
  unresolved direction; this assessment proposes no change to the fit.
- The accuracy of C-1 beyond the three replayed runs (1,424 of 18,416
  scores); step 5's tests and a replay of every run in a later session
  would show it. Above ρ = 1e3 its gap reached 1e-2 without a flip.
- The rule's effect on part 2a's recorded track (section E).
- That forming J'J explicitly is harmless for evaluable scores: the
  archive shows the exact d² from J'J and from J agree to 7.5e-9 relative
  on part 1; not shown beyond it.
