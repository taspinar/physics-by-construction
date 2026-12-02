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
has chosen (Issue 648, comment 7312670036): Q-g++, C-1 under further
validation, N-i with partly and wholly not-evaluable sessions apart, and a
substantiated proposal for the bounds first.** Review rounds 1 to 4 were
made and their findings worked in (rounds 3 and 4 passed with minor
findings). **Step 3a, the proposal for the bounds, is written** (section
"Proposal for the bounds (step 3a)" at the end, with its archive on the
branch analysis/648-evaluability, pushed; the comparison
across processor environments is made, its section 8). **The owner
approved the proposal on 2026-12-01 with precisions** (Issue 648, comment
7320338046); **step 3b, the precisions, is written** (section 11 of the
proposal, with `study3.py` in the archive). The sixth review round passed
with no findings, and **the owner chose K-3** (comment 7321591750).
**Steps 4 and 5 are written** (section "Steps 4 and 5: the addendum and
the implementation" at the end): the addendum to registration 8.2 with
its own digest (ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786, after its supplement of 2026-12-02 for an
unavailable withheld measurement; before it 9ccd9cf87fb26b41b7d24bb81cdd29ccd18d8a6790715a009614e603d3633769;
see "Review round 8, M1" at the end), the code, and the tests. They wait for the full Level 3 verification,
the independent review of the implementation, and the owner's approval at
the merge. The registration (digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0), the
addenda to registrations 14 and 5, the thresholds, the calibration, and
the three registered results files under
`products/discovery-lab/results/registered/` are unchanged (byte for
byte; a test checks their SHA-256).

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

Steps 1 to 3b changed the plan, the handoff note, and the completion
record only (Level 2 by the completion record's path, no trigger).

Steps 4 and 5 (the addendum to registration 8.2 with its own digest, the
amended withheld evaluation and its counting in `src/`, tests) are
**Level 3**: the trigger is a changed scientific claim's rule, the
withheld evaluation that the product reports and the registration
governs, from part 2a on; the approval request `.agents/approvals/648.md`
names it. They need the full `./scripts/verify.sh`, a full review after
it, and the owner's approval of the exact head.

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
   the computation; the counting). *Done* (2026-12-01): Q-g++, C-1 under
   further validation, N-i; a substantiated proposal for the bounds first.
3a. **The proposal for the bounds** (δ*, the power, τ, the second flag,
   unreachable power, unreliable scores, the counting detail), with the
   archive of every script and number on the analysis branch. *Done*:
   written, the comparison across processor environments made (section
   8), independently checked, and approved by the owner on 2026-12-01
   with precisions (comment 7320338046).
3b. **The precisions** (section 11 of the proposal): δ* and the power as
   operational choices, the factor-3 sensitivity of τ, the convergence
   check of the Jacobian, the definition of the flag "unresolved parameter
   direction", check (iv) near zero with its regression tests, the
   limitations to report. *Written*; waits for the sixth, targeted review
   round and the owner's choice between K-3 and K-4.
   *Done*: reviewed (sixth round, no findings); the owner chose K-3.
4. **The addendum to registration 8.2** in the form of the addendum to
   registration 5: its own text between markers in the plan of F148, a
   byte copy beside `products/discovery-lab/registration-addendum-5.md`,
   its digest in `registration.py`, written before part 2a computes
   anything; with a check that the registration's digest, both earlier
   addenda, and the three results files are byte-identical. *Written*
   (section "Steps 4 and 5" below).
5. **The code and the tests**: the amended evaluation and the counting as
   the addendum states; tests against exact rational references for
   evaluable and not-evaluable cases; part 1's registered files unchanged
   (checksums), no recomputation replacing them; the README and manifest
   of the product state the addendum. *Written* (section "Steps 4 and 5"
   below); waits for the full verification and the implementation review.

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
  model's curvature is a candidate, not examined. *Step 3a (section 5 of
  the proposal): the tail is the error of the reference at step 1e-4, not
  of the fit's Jacobian; against the Richardson difference at 1e-5 the
  fit's Jacobian is accurate to about 1e-6 at the median there.* The gap was measured in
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

## Proposal for the bounds (step 3a)

Written 2026-12-01 after the owner's decisions on Issue 648 (comment
7312670036: rule Q-g++, computation C-1 under further validation, counting
N-i with partly and wholly not-evaluable sessions apart, a substantiated
proposal before any addendum).

**Approved by the owner on 2026-12-01** (Issue 648, comment 7320338046,
on commit 7f6ff31), with precisions that step 3b works in (section 11):

1. δ* = 10 measurement standard errors;
2. power P = 0.8;
3. τ = max(1e-6, a(J)) per fit, in the spectral norm (the convergence
   check of a(J) in section 11.3);
4. the registered logarithmic fitted coordinates;
5. the second flag D, named "unresolved parameter direction" (definition
   in section 11.4);
6. C-1 by Cholesky with one step of iterative refinement and the
   reliability bound 1e-6 (check (iv); its scale near zero in section
   11.5), an explicit outcome "not computable", never a fallback to
   `lstsq`;
7. U-a and U-b for unreachable power;
8. N-i, failure first, with partly and wholly not-evaluable sessions
   reported apart.

This section stays a plan text, not the addendum: nothing is frozen until
the addendum to registration 8.2 is written with its own digest (step 4),
after a sixth, targeted review round. No addendum or digest is written,
and `src/`, `tests/`, the registration, the earlier addenda, the
calibration, and the registered results are unchanged. The tables below
keep the wording of the proposal ("proposed") where they record what step
3a compared; a value the owner approved is marked so. Post hoc: every number of part 1 below was computed
after its registered results were seen; the counts of part 1 illustrate,
and no bound was chosen by the pass rates it gives. No recorded data of
part 2a were read.

**The archive.** The numbers here and in the assessment above come from
the scripts, inputs, and outputs under `analysis/evaluability/` on the
branch analysis/648-evaluability (never merged; cut from `main` at
88a3468, whose product code equals 2a3bf07): a replay of **all** 1,880
registered sessions of part 1 (1,680 with withheld scores; 18,416 scores;
every replayed d² equal to the archived registered one bit for bit, every
session's withheld outcome equal), recording each score's float inputs and,
per frozen fit (2,332), the optimiser's Jacobian and five finite-difference
estimates (Richardson central at relative steps 1e-3, 1e-4, 1e-5 = "R3",
"R4", "R5"; plain central at 1e-6; backward at 1.5e-8). R4 is the archived
study's central Jacobian (its entrywise gap is reproduced to the last
digit). The scripts of step 1 and of review rounds 1 and 2 are in `step1/`
and reproduce the assessment's numbers (2,976 weak scores, 265 flips, 233 /
357 / 124 for Q-c, the floor rule's 88 and 0). The archive has a README
(post hoc label, files, how to rerun), `env.json` (Python 3.14.7, NumPy
2.5.5, SciPy 1.18.1, Apple M1 arm64, Accelerate BLAS/LAPACK), and
`SHA256SUMS`. Paths below are relative to it; the tables are in
`mac/study.txt`, `mac/study2.txt`, `mac/bounds.txt`, and `linux/compare/`. An
independent check (2026-12-01, a separate Opus session without write
access to the branches) verified the checksums, reran the scripts
(outputs identical), compared every table of sections 1 and 3 to 10 with
the outputs, and recomputed a sample of 241 exact d² and 13 cells of b by
its own code (all equal); its scripts and outputs, including the few
numbers the committed outputs did not print, are in `check/`. Its findings
are worked in below. It also found that the heading "The proposed rule" in
`mac/study2.txt` is computed with τ = a(J) without the lower limit (417 /
749 / 2,911); the numbers of section 9 are those of `mac/study.txt`, with
the proposed τ. Flag D is defined by n_u ≥ 1 (section 11.4; the code of
the archive computes it so); ρ_g > 0 equals it on part 1 (2,976 either
way) but is not its definition. The own a(J) of the estimate R5 is
measured against the central difference at 1e-6; a "relative step" h is
h · max(1, |u_k|).

**Reading the archive from this worktree, without a checkout.** The
README: `git show analysis/648-evaluability:analysis/evaluability/README.md`;
the list of files: `git ls-tree -r --name-only analysis/648-evaluability
analysis/evaluability`; the tables, by the same `git show` with the path
after the colon: `analysis/evaluability/mac/study.txt`, `mac/study2.txt`,
`mac/study3.txt`, `mac/bounds.txt`, `linux/compare/*.txt`, and
`check/*.txt` under the same directory (the exact names from the
`git ls-tree` listing). Where only the remote branch is present, fetch
it first (`git fetch origin analysis/648-evaluability`) and write
`origin/analysis/648-evaluability`. Step 3b's `study3.py` and
`mac/study3.txt` reach the branch when the supervisor commits and pushes
the analysis worktree.

### 1. C-1 validated on all 18,416 scores

d² by registration 8.2 computed exactly in rationals from each score's float
inputs (`c1.py`; computable for all 18,416), against the registered code
(`lstsq`) and C-1 (the same Woodbury form, solved by LU and by Cholesky).
Classes: "weak" is s_rel of the fit's Jacobian < 1e-7, ρ the total
eigenvalue ρ in floating point.

| Class | n | registered code: largest relative gap, flips | C-1 (LU): largest relative gap, largest absolute gap, flips | problems (LU, Cholesky) |
|---|---|---|---|---|
| regular, ρ ≤ 10 | 15,009 | 1.1e-8, 0 | 3.1e-9, 3.6e-9, 0 | none |
| regular, ρ > 10 | 479 | 2.9e-7, 0 | 1.6e-9, 1.9e-7, 0 | none |
| weak, ρ ≤ 1 | 1,051 | 0.94, 0 | 5.6e-9, 5.3e-9, 0 | none |
| weak, 1 < ρ ≤ 10 | 602 | 0.99, 0 | 6.6e-9, 7.2e-8, 0 | none |
| weak, 10 < ρ ≤ 1e3 | 168 | 0.99, 0 | 3.2e-9, 1.9e-9, 0 | none |
| weak, ρ > 1e3 | 1,107 | 1, **265** | 1, 0.012, 0 | one negative d² |

By setting type the C-1 gap is at most 1.8e-12 at the square-wave settings
and 2.7e-10 at the LED settings. C-1 never changes a pass or fail against
the exact formula. Its gap exceeds 1e-6 in 272 scores, all with ρ ≥ 3.2e12;
the one negative d² (C3 at k = 0.001, seed 31, 200 kHz at the output; LU
−1.9e-9, Cholesky −9.3e-10, exact 1.3e-12; ρ 2.4e13) is one of them. No
solve failed, no value was non-finite, and the inner matrix factorised by
Cholesky in every score (no loss of positive definiteness in floating
point). Every one of the 272 is not evaluable under the proposed rule
(section 3; smallest ρ_g/b among them 5.1e9 under the proposed τ).

**Detecting an unreliable C-1 value before any comparison.** Three checks
were measured against the exact gap (`study2.py`):

| Check (known without the exact reference) | marked | of them not evaluable (Q-g) | largest C-1 gap among the unmarked |
|---|---|---|---|
| one step of iterative refinement: \|b'(c_refined − c)\| / d², at 1e-6 | 271 | 271 | 1.8e-6 |
| the same at 1e-9 | 295 | 278 | 5.6e-9 |
| the refinement step by Cholesky instead of LU, at 1e-6 | 271 | 271 | 1.8e-6 |
| the same at 1e-9 | 310 | 281 | 5.6e-9 |
| LU and Cholesky differ by ≥ 1e-6 relative | 271 | 271 | 1.8e-6 |
| the condition bound eps · cond(inner) · r'Wr / d², at 1e6 | 273 | 273 | 3.3e-8 |

The condition bound is very pessimistic (at 1 it marks 2,303 scores, the
272 large gaps among them; the unmarked ones have gaps of at most 6.6e-9).
The refinement check is cheap (one more solve) and tracks the actual gap.
At 1e-9 it sits at the rounding level: which scores it marks depends on
the factorisation (LU 295, of which 17 evaluable; Cholesky 310, of which
29 evaluable; the evaluable ones all passed and have exact gaps of at most
6.6e-9). At 1e-6 both routes mark the same number, 271, all not evaluable.
(The rows by LU are in `mac/study2.txt`; the rows by Cholesky and the
session counts below are from the independent check, `check/my_extra.txt`
and `check/my_chol_ni.txt`. "Relative gap" in this section is
\|a − b\| / max(\|a\|, \|b\|), which cannot exceed 1: the registered
code's 0.94 to 1 at the weak classes are ratios of up to 38, 88, and
5.8e6 between the registered and the exact value in the check's sample.)

**The handling (approved on 2026-12-01; for the addendum and step 5):** d² by C-1 with a
Cholesky factorisation of the inner matrix; the setting's outcome becomes
an explicit **"not computable"** with its reason, and is never passed or
failed, when (i) the Cholesky factorisation fails (the inner matrix not
positive definite in floating point), (ii) d² is non-finite, (iii) d² is
negative, or (iv) one step of iterative refinement (by the same Cholesky
factor) changes d² by more than 1e-6 · max(|d²|, d_w) (numerically
unreliable; the scale near zero and its reason in section 11.5; step 3a
wrote "1e-6 relative").
There is no fallback to `lstsq` or to any truncating solve. Q-g is applied
first, so in part 1 these outcomes fall on the not-evaluable side: the
scores (iv) marks (271 in the purely relative form, 265 with the scale of
section 11.5) are all not evaluable under Q-g, and no session's category
changes. The stricter bound 1e-9 is the
alternative (section 10): it would mark 29 evaluable, accurate, passed
scores by Cholesky (17 by LU) and move 16 (10) passed sessions of part 1
to partly not evaluable (N-i 1,135 / 336 / 0 / 209 by Cholesky, 1,141 /
330 / 0 / 209 by LU), and its marks depend on the factorisation. This
proposal first named 1e-9; the independent check of the numbers showed
that dependence, and 1e-6 was proposed, and approved, for that reason,
not for the counts.
In N-i a "not computable" setting is counted
with the not-evaluable ones and reported apart by its reason. **The test:**
fixtures from the replay with the exact d² as a stored fraction:
(a) regular and weak evaluable scores equal to the exact value to 1e-7
relative with the same pass/fail; (b) the negative case above, scored
"not computable: negative" when the rule is bypassed in the test (it is
not evaluable under Q-g); (c) a constructed inner matrix that is not
positive definite, "not computable: not positive definite"; (d) a non-finite
input, "not computable: non-finite"; (e) every case with `np.linalg.lstsq`
replaced by a function that raises, so a silent fallback cannot pass;
(f) the cases near zero of section 11.5.

### 2. The scientific meaning of δ*

The measurement SE of the withheld readings of part 1 (sigma model of
registration 6.1, measured per capture; `study.py`) and what 10 SE is in
physical units, at the median:

| Setting type | Observable | SE: 10th pct / median / 90th pct | 10 SE at the median |
|---|---|---|---|
| sine | ln\|H\| | 1.9e-4 / 6.6e-4 / 1.9e-3 | 0.67 % in amplitude |
| sine | phase | 1.9e-4 / 6.7e-4 / 1.9e-3 rad | 0.38° |
| square | ln\|H1\|, phase 1 | 0.011 / 0.015 / 0.019 | 16 %, 8.5° |
| square | ln\|H3\|, phase 3 | 0.033 / 0.045 / 0.055 | 57 %, 26° |
| square | ln\|H5\|, phase 5 | 0.054 / 0.075 / 0.083 | > 100 %, 43° |
| LED | G1, h3 (dimensionless) | 1.4e-4, 1.2e-4 | 1.4e-3, 1.2e-3 |

A physical anchor: a 1 % change of one fitted parameter (the fitted
coordinates are logarithms) moves the withheld prediction, at the median
over the frozen fits, by 4 to 35 SE at the sine settings (F5a 4.7, F2 24,
F4 35), 22 to 24 SE at the LED settings, and 0.02 to 0.7 SE at the
square-wave settings (`study2.py`). So **one δ* in SE means very different
things by observable**: at the sine and LED settings 10 SE is a fraction of
a percent of a parameter, smaller than a 1 % component tolerance, so δ* =
10 SE asks the test to see small discrepancies; at the square-wave
settings 10 SE is 16 % to over 100 % in a harmonic's amplitude, so those
settings can only detect gross discrepancies whatever b is. Where the SE is
small against the effects one would care about (sine, LED), δ* in SE is a
strict requirement; where it is large (the square-wave harmonics), it is a
lenient one. A δ* stated in physical units (for example a relative
amplitude) and converted per setting would remove this, at the cost of one
more choice per observable type; it is offered as an alternative in
section 10, not proposed. Which discrepancies matter for part 2a's bench is
not examined here (it would need the recorded data).

### 3. Sensitivity of b, and b per setting type

b = √(δ*²/λ(P) − 1), λ(P) the noncentrality at which the noncentral χ²
with d_w degrees of freedom exceeds the registered limit (α = 0.0027 at
(1 − α)^(1/m)) with probability P (`bounds.py`; the assessment's B(a)
values for P = 0.5 are reproduced). m is the registered number of withheld
settings of the scenario: part 1 from the registration in code; part 2a
from registration 12 (R1 four sine settings; R2 the ring-down as one
setting; R3 five amplitudes); part 2b illustrative (registration 13; its m
and the hot start's d_w not examined). "none": not reachable (below).

| Setting type | d_w | m | limit | δ* = 6: P 0.5 / 0.8 / 0.9 / 0.95 | δ* = 10 | δ* = 15 | δ* = 20 |
|---|---|---|---|---|---|---|---|
| part 1 LED (C2e, C7a, C7b) | 2 | 4 | 14.60 | 1.28 / 0.86 / 0.67 / 0.51 | 2.52 / **1.96** / 1.74 / 1.58 | 3.94 / 3.15 / 2.84 / 2.62 | 5.33 / 4.29 / 3.88 / 3.60 |
| part 1 one-node sine | 2 | 8 | 15.99 | 1.18 / 0.78 / 0.59 / 0.42 | 2.38 / **1.87** / 1.66 / 1.50 | 3.75 / 3.01 / 2.72 / 2.52 | 5.07 / 4.11 / 3.74 / 3.47 |
| part 1 one-node square | 6 | 8 | 25.03 | 0.90 / 0.50 / 0.25 / none | 2.00 / **1.58** / 1.40 / 1.27 | 3.20 / 2.61 / 2.38 / 2.20 | 4.36 / 3.60 / 3.29 / 3.07 |
| part 1 two-node sine (C1) | 2 | 14 | 17.11 | 1.11 / 0.72 / 0.53 / 0.34 | 2.28 / **1.80** / 1.60 / 1.45 | 3.60 / 2.92 / 2.64 / 2.45 | 4.88 / 3.99 / 3.63 / 3.38 |
| part 1 two-node square (C1) | 6 | 14 | 26.33 | 0.83 / 0.44 / 0.12 / none | 1.92 / **1.52** / 1.35 / 1.22 | 3.09 / 2.54 / 2.31 / 2.15 | 4.22 / 3.50 / 3.20 / 2.99 |
| part 2a R1 (sine, capacitor) | 2 | 4 | 14.60 | as part 1 LED | 2.52 / **1.96** / 1.74 / 1.58 | as part 1 LED | as part 1 LED |
| part 2a R2 (ring-down f0, Q) | 2 | 1 | 11.83 | 1.53 / 1.05 / 0.84 / 0.68 | 2.87 / **2.19** / 1.93 / 1.75 | 4.45 / 3.48 / 3.11 / 2.85 | 6.00 / 4.72 / 4.24 / 3.90 |
| part 2a R3 (LED) | 2 | 5 | 15.05 | 1.25 / 0.84 / 0.64 / 0.48 | 2.48 / **1.93** / 1.71 / 1.55 | 3.88 / 3.10 / 2.80 / 2.58 | 5.24 / 4.23 / 3.83 / 3.56 |
| part 2b step (60 obs., illustrative) | 60 | 4 / 5 | 101.4 / 102.4 | none | 1.17–1.15 / **0.86–0.84** / 0.72–0.70 / 0.61–0.59 | 2.08–2.05 / 1.71–1.69 / 1.56–1.54 / 1.44–1.42 | 2.91–2.87 / 2.45–2.42 / 2.25–2.23 / 2.11–2.09 |

At the provisional reference (δ* = 10 SE, power 0.8, bold) b lies between
1.52 and 2.19 over every registered setting type of parts 1 and 2a. b grows
roughly in proportion to δ* and falls slowly with the power; the choice of
δ* moves b about four times as much as the choice between powers 0.5 and
0.95. At ρ = b the setting keeps power 0.155 against 6 SE and 0.999 against
15 SE (d_w 2, m 8): b is a statement about one δ*, not about every
discrepancy.

### 4. When the wanted power is not reachable

λ(P) > δ*² means that even an exact prediction (ρ = 0) does not reach
power P against δ*: b does not exist. The smallest δ that reaches P at
ρ = 0 is 3.3 to 5.7 SE at d_w = 2 and 4.5 to 6.3 SE at d_w = 6 over the
powers 0.5 to 0.95, and 6.5 to 8.6 SE at the 60-observable setting
(`bounds.txt`). In parts 1 and 2a this happens only at δ* = 6 with power
0.95 at the square-wave settings; at δ* = 6 it happens for every power at
part 2b's 60-observable setting. Options:

- **U-a (proposed): the addendum checks reachability for every registered
  setting type before it is frozen**, and states the rule for a type where
  b does not exist as U-b. At δ* = 10 SE and power 0.8 every setting type
  of parts 1 and 2a, and the illustrative part 2b setting, has a b.
- **U-b (the fallback written into the rule): b := 0 for that setting.**
  Q-g then reads "not evaluable iff ρ_g > 0" (any component along an
  unresolved direction makes the setting not evaluable, since even the
  resolved width alone already falls short of P), and the low-power flag
  is set at every evaluable score of the setting, reported as "low power by
  design (P not reachable against δ*)". It keeps Q-g's scope: a setting
  with no unresolved direction stays evaluable and is scored as registered.
- U-c: the whole setting not evaluable. It applies Q-a's logic to the
  design, beyond the Issue's scope (the owner set Q-a apart); advised
  against.
- U-d: b from the highest reachable power. It changes the stated power per
  setting silently; advised against.

### 5. τ per fit: definition, cost, reliability

**Definition.** The accuracy of the classified Jacobian J (the optimiser's
own, which the product would store) in the spectral norm:
a(J) = ‖J − J_R‖₂ / ‖J_R‖₂, with J_R the Richardson central difference at
relative step 1e-5 (a step that would leave the box is cut at the bound).
**Cost:** 4k residual evaluations for J_R (16 for F4) plus 2k for the
convergence check below, against the tens to hundreds the fit itself takes
(`nfev` is recorded in the replay); negligible.

**Reliability of the reference** (`study2.py`, F4 fits; spectral gaps
relative):

| F4 fits | n | a(J) against R5: median, 90th pct | against central 1e-6 | against R4 | against R3 | R5 against central 1e-6 (convergence) |
|---|---|---|---|---|---|---|
| unresolved (s_rel < 1e-7), at a bound | 287 | 3.4e-7, 3.7e-7 | 3.4e-7, 3.7e-7 | 3.4e-7, 3.7e-7 | 5.6e-6, 5.9e-6 | 7.9e-10, 8.6e-10 |
| unresolved, interior | 79 | 1.2e-6, 2.0e-3 | 6.0e-7, 1.4e-4 | **3.4e-2**, 0.36 | 1.2e-2, 0.16 | 1.6e-6, 2.1e-3 |
| regular, interior | 414 | 3.8e-7, 8.8e-7 | 3.8e-7, 9.4e-7 | 3.8e-7, 1.1e-4 | 4.1e-4, 6.1e-2 | 1.2e-9, 8.0e-8 |

This **corrects fact A3**: the heavy tail of the Jacobian's measured
accuracy at the interior F4 fits (median 3.6e-2 entrywise over the 656
interior weak scores in A3, 3.4e-2 spectral over the 79 interior
unresolved fits here) is the error of the reference at step 1e-4, not of the fit's
Jacobian: against R5 and the central difference at 1e-6 the fit's Jacobian
is accurate to about 1e-6 at the median there, and R4 itself differs from
R5 as much as the fit does. The step 1e-4 is too large against the model's
curvature at those fits (the candidate cause named in G, now with
evidence); 1e-3 is worse everywhere. Over all 2,332 fits a(J) against R5
has median 3.4e-7, 90th percentile 1.3e-6; 293 fits (154 F2, 90 F4, 25 F3,
21 F2dp, 3 F6) have a(J) > 1e-6, and in 296 the two references R5 and
central 1e-6 differ by more than half of a(J), so there a(J) is known only
within a factor of about two.

**The classification against τ** (`study2.py`, Q-g with b = b(10 SE, 0.8),
the low-power flag; "differs" counts scores whose class changes):

| τ | Q-g not evaluable when classifying J_fit / R3 / R4 / R5 / central 1e-6 / backward | class differs: any two estimates; J_fit vs backward; R5 vs central | low-power flag differs: any two |
|---|---|---|---|
| fixed 1e-7 | 451 / 435 / 440 / 459 / 467 / 449 | 56 | 33 |
| fixed 1e-6 | 418 / 414 / 417 / 418 / 418 / 418 | 4; 0; 0 | 2 |
| fixed 1e-5 | 490 (all six) | 0; 0; 0 | 0 |
| own a(J) per fit | 417 / 383 / 872 / 874 / 874 / 417 | 818; 0; 0 | 396 |
| **max(1e-6, own a(J))** | 416 / 382 / 415 / 416 / 416 / 416 | 62 (1 without R3); 0; 0 | 25 |

With τ equal to each estimate's own accuracy, Q-g is reproducible only
among estimates of equal accuracy: a more accurate Jacobian (R4, R5) has a
lower floor and calls twice as many scores not evaluable (874 against
417). That is the floor working as defined, but it makes the outcome
depend on which Jacobian is classified. A fixed lower limit on τ above the
accuracy of the estimates in use removes this: at max(1e-6, a(J)) the
class agrees between J_fit, R4, R5, the central and the backward estimate
except for one score (415 or 416 not evaluable); the other 61 changes
involve R3, itself inaccurate. With τ = a(J) alone, changing the reference (R4, R5, or central 1e-6)
changes Q-g for 0 to 2 scores, and τ three times larger changes it for 66
(of 417); with the proposed τ ten times larger, Q-g calls 490 not
evaluable instead of 416.

**At the interior F4 fits whose Jacobian was "inaccurate"** in A3: against
R5 most are not; where a(J) is large (90th percentile 2e-3), τ rises with
it, the floor rises, more directions count as unresolved, and ρ_g, which
divides by τ · s_max, falls. A poor Jacobian therefore makes Q-g lenient
(fewer not evaluable), not strict, and the second flag (section 7) is then
what marks the setting. This is a limitation of the floor form: its lower
bound on the unresolved width is only as tight as the Jacobian is
accurate.

### 6. Parametrisation and numerical differentiation

The exact d², the total Σ_pred, and the total ρ without a floor are
invariant under a reparametrisation of the same model (to first order);
the split into resolved and unresolved directions is not, and the
low-power flag, which uses ρ with the unresolved singular values raised
to the floor (ρ_f), follows the split. With the
proposed τ (`study.py`):

| Rule | fitted coordinates (log) | box-scaled | physical (exp u) | differs: log vs box | log vs physical |
|---|---|---|---|---|---|
| Q-g not evaluable | 416 | 421 | 311 | 9 | 111 |
| low-power flag | 708 | 709 | 524 | 5 | 378 |
| some direction unresolved | 3,392 | 3,368 | 10,304 | 24 | 6,912 |

The log coordinates and the box-scaled ones agree closely (the logs
already put the parameters on comparable scales); the physical scale
(farads, henries, hertz) makes s_rel meaningless (10,304 of the 18,416
scores then have a direction below the floor) and changes Q-g for 111
scores. **The
addendum therefore has to fix the parametrisation: the registered fitted
coordinates** (registration 2, the logarithm of each positive parameter),
in which the fit is defined and its box stated. The numerical
differentiation enters through the classified Jacobian and through τ;
section 5 gives its effect (none between the converged estimates at the
proposed τ). The withheld prediction's own Jacobian J_w (central, step
1e-6 in the product) is common to every variant here; its accuracy was not
varied.

### 7. The second flag, "unresolved parameter direction" (step 3a: "unresolved width above the floor")

The owner approved candidate D under the name "unresolved parameter
direction", defined by n_u ≥ 1 alone (section 11.4). The comparison below
is step 3a's, made against the target "unresolved width above b".

Target: an evaluable setting (ρ_g ≤ b) whose unresolved width, if the
unresolved singular values are as the Jacobian estimates them, exceeds b
(Q-c: ρ_u > b). Reference sets over all 18,000 evaluable scores (proposed
τ, b = b(10 SE, 0.8)): T_fit (ρ_u > b with the fit's Jacobian) 968, T_R4
1,389, T_any (by any of the six estimates) 1,446, T_all 905. The
unresolved singular values lie below the floor by a factor with median
0.011, 10th percentile 1e-3, smallest 1.6e-8 (`study2.py`, taken with
τ = a(J) without the lower limit 1e-6; not recomputed with it): they are not
determined below the floor, so the target sets themselves are not
reproducible (the reason Q-c was not advised).

| Candidate (at Q-g-evaluable settings) | basis | flagged | misses T_fit / T_R4 / T_any | flagged outside T_any | class differs J_fit vs R4 |
|---|---|---|---|---|---|
| A(0.1): ρ_g > 0.1 b | unresolved width above b if the unresolved values were 10× below the floor | 113 | 873 / 1,295 / 1,350 | 17 | 33 |
| A(0.01): ρ_g > 0.01 b | the same at 100× | 598 | 523 / 934 / 973 | 125 | 282 |
| A(0.001): ρ_g > 0.001 b | the same at 1,000× | 1,907 | 28 / 37 / 65 | 526 | 462 |
| B: box-limited shift (Q-f) > 1 SE | the prediction can move 1 SE along an unresolved direction within the box | 128 | 961 / 1,380 / 1,424 | 106 | 446 |
| **D: an unresolved parameter direction (n_u ≥ 1; approved)** | the fit has a direction the development data do not resolve at τ; no factor assumed (on part 1 every flagged setting also has ρ_g > 0) | 2,976 | **0 / 0** / 16 | 1,546 | 96 |

On the 145 settings of the assessment (three runs, τ = 1e-7, b = 2.4), D
and A(0.01) find all 145, A(0.1) 48, B none. A(c) misses whatever lies
further below the floor than c, and the spread of that factor (eight
orders) leaves no c with a basis beyond part 1's own distribution. B is
neither reproducible nor aimed at the target. **D was proposed, and is
approved**: it misses
no score of T_fit or T_R4, 16 of T_any (scores where another estimate sees
an unresolved direction the fit's Jacobian does not), it changes for 96
scores between J_fit and R4, and it over-flags (1,546 flagged settings whose estimated
unresolved width is below b). Being reported and not counted, an
over-flag costs the reader attention; a miss hides exactly the case the
owner named. A(0.001) is the alternative with fewer flags (1,907) and 28
misses of T_fit. **Neither is a guarantee that every problematic score is
found**: D marks only what the classified Jacobian resolves as unresolved
at τ, and every candidate inherits the linearisation of the prediction.

### 8. Reproducibility across processor environments

`compact.py` writes, per score, the proposed outcome, both flags, τ, ρ_g,
ρ_f, the C-1 d², and the registered d² (`mac/compact.csv.gz` on the Mac).
The workflow .github/workflows/analysis-648-evaluability.yml on the
analysis branch ran `classify.py` and `compact.py` on Linux x86-64 (Intel
Xeon 6975P-C) and Linux arm64 (Neoverse-N2), both with Python 3.14.10,
NumPy 2.5.5, SciPy 1.18.1, OpenBLAS (run 46670082143 of 2026-12-01, by the
supervisor; outputs in `linux/`, the comparisons by `compare.py` and
`sessions.py` in `linux/compare/`). Two modes per runner.

**The same inputs (the Mac's recorded replay classified on the runner):
the rule and both flags are reproduced exactly.** On both runners the
outcome, the low-power flag, the unresolved-direction flag (D; the column
`flag_unresolved_width` of the compact output, named in step 3a), and the number of
unresolved directions are equal to the Mac's for 18,416 of 18,416 scores,
and every session has the same N-i category (1,151 / 320 / 0 / 209). τ
agrees to 1e-15, ρ_g to 7e-9, ρ_f to 2e-11 relative. The C-1 d² differs by
more than 1e-6 relative in 268 (x86-64) and 267 (arm64) scores (largest
0.026 and 0.5); every one of them is not evaluable on both sides, the
class of section 1 where C-1 itself is not accurate.

**The whole chain (a replay made on the runner, with its own fits): the
classification inherits the platform dependence of the fits.** The platform
analysis of Issue 642 found that fits and adaptive courses differ between
platforms; here that reaches the rule.

| Mac against | scores matched (of 18,416), other fitted member | sessions with unmatched scores or another fitted member | outcome differs (same member) | of them: not evaluable → passed / passed → not evaluable / pass ↔ fail | low-power flag differs | unresolved-direction flag differs | sessions whose N-i category differs (of 1,680) | N-i: passed / partly / wholly / failed |
|---|---|---|---|---|---|---|---|---|
| Linux x86-64 | 18,344, 200 | 27 | 44 | 25 / 18 / 1 | 54 | 221 | 38 | 1,157 / 315 / 0 / 208 |
| Linux arm64 | 18,328, 304 | 39 | 54 | 31 / 19 / 4 | 58 | 221 | 54 | 1,165 / 305 / 0 / 210 |
| (x86-64 against arm64) | 18,344, 264 | 32 | 53 | 29 / 21 / 3 | 59 | 221 | 50 | — |

(The Mac: 1,151 / 320 / 0 / 209.) The changes of outcome are almost all
between "not evaluable" and "passed", most of them in C3 at k ≤ 0.0034
and C7a (a few in C3 at k = 0.0064 and 0.0162 and in comparison (b)), at fits
of F4 whose number of directions below the floor differs between the
platforms (it differs in 464 to 496 matched scores of the same member).
The flag differences that are not a change of outcome: 11 (low power) and
178 (unresolved direction) against x86-64. Between any two of the three
platforms, 2.3 to 3.2 % of the sessions change their N-i category, the two
Linux platforms among themselves as much as either against the Mac.

So the rule is a deterministic function of the fit (first mode), and where
the registered fit of F4 ends at a different point on another platform,
the class of the setting can differ (second mode). This is the dependence
Issue 642 reported for the registered withheld outcome itself, not a new
one, and the rule does not remove it; whether the multi-start fit of Issue
647 reduces it is not examined. A reported result therefore has to name
the platform it was computed on, as the registered results do. Not
examined: other processors, other BLAS builds, other library versions.

### 9. The approved rule on part 1 (illustration only)

J_fit, fitted coordinates, τ = max(1e-6, a(J_fit)), b = b(10 SE, 0.8) per
setting, flag 2 = D, evaluable settings scored by C-1 (`study.py`, which
solves by LU and applies no "not computable" check; with check (iv) at the
approved 1e-6 the counts are the same, section 1; the convergence rule of
section 11.3 is not applied here, its effect is stated there): 416
scores not evaluable (all F4, in C3 at k ≤ 0.0064, C7a, and comparison (b)),
18,000 evaluable, 708 with the low-power flag, 2,976 with the
unresolved-direction flag, 4 with both. Sessions (N-i, failure first): 1,151
passed, 320 partly not evaluable (passed on their evaluable settings), 0
wholly not evaluable, 209 failed; 135 sessions carry a low-power flag
(128 of them passed) and 424 an unresolved-direction flag (102 passed, 320
partly not evaluable). Registered: 1,177 passed. These are post hoc counts
of part 1 and replace nothing.

### 10. What I proposed (approved by the owner on 2026-12-01)

Every row's proposal was approved (Issue 648, comment 7320338046), with
the precisions of section 11.

| Item | Proposal (approved) | Alternatives | Consequence | Risk |
|---|---|---|---|---|
| δ* | 10 measurement SEs | 6, 15, 20 SE; or a δ* in physical units per observable type (section 2) | b 1.52–2.19 over parts 1 and 2a at P 0.8 | One SE scale means a fraction of a percent of a parameter at sine and LED settings and up to over 100 % of a harmonic at square-wave settings: strict at the first, lenient at the second |
| Power P | 0.8 | 0.5 (b about 30 % larger), 0.9, 0.95 | b varies less with P than with δ* | At 0.95 and δ* = 6 b does not exist at square-wave settings |
| b | computed per setting from d_w and the registered m (`bounds.py`), never one number | — | — | assumes the discrepancy along the widest prediction direction (B(a)) |
| τ | max(1e-6, a(J)): a(J) the spectral accuracy of the fit's Jacobian against the Richardson central difference at step 1e-5, checked against the central difference at 1e-6 | fixed 1e-6 (reproducible across all estimates, 418 not evaluable; not tied to each fit); own a(J) alone (not reproducible across estimates of different accuracy: 417 against 874) | 416 not evaluable in part 1; the class agrees across five estimates except for one score | where a(J) is large the floor rises and Q-g becomes lenient (section 5); a(J) known within about 2 in 296 fits (the rule for that case: section 11.3); a factor 3 on the approved τ changes 72 (×1/3) or 159 (×3) classes, through the lower limit (section 11.2) |
| Parametrisation | the registered fitted coordinates (logarithms) | box-scaled (9 changes); physical (111 changes, advised against) | stated in the addendum | the classification is not invariant; any later change of the coordinates changes it |
| Flag 2 | D, "unresolved parameter direction": an otherwise evaluable setting of a fit with at least one singular value below the floor (n_u ≥ 1; section 11.4) | A(0.001) (fewer flags, 28 misses of T_fit); A(0.01), A(0.1), B (advised against) | 2,976 flagged scores in part 1; misses none of T_fit or T_R4 | over-flags; not a guarantee; changes for 96 scores between J_fit and R4 |
| Unreachable power | U-a: check every registered setting type when freezing; U-b as the written fallback (b := 0, flag "low power by design") | U-c (beyond the Issue), U-d (silent) | none in parts 1 and 2a at δ* 10, P 0.8 | part 2b's 60-observable setting at δ* = 6 |
| Unreliable scores | C-1 by Cholesky; explicit outcome "not computable" with its reason for a failed factorisation, non-finite, negative, or refinement change > 1e-6 · max(\|d²\|, d_w) (section 11.5); never `lstsq` | refinement bound 1e-9 (310 marked by Cholesky, 29 of them evaluable, accurate, and passed; 16 passed sessions of part 1 become partly not evaluable; the marks depend on the factorisation); the condition bound (very pessimistic) | in part 1 the 271 marked at 1e-6 are all not evaluable already; no count changes | an evaluable score with a C-1 error between 1e-9 and 1e-6 is scored (none in part 1: the largest gap among evaluable scores is 6.6e-9); the reproducibility of "not computable" across platforms was not examined |
| Counting (N-i) | passed, failed, not evaluable; failure first; within not evaluable, partly and wholly not-evaluable sessions apart; "not computable" counted with not evaluable and reported by reason; both flags reported apart, per setting and per session; denominator, registered m, and thresholds unchanged | — | part 1 illustration: 1,151 / 320 / 0 / 209 | no influence on the terminal outcomes, the controls, or the hypothesis |

**What is not established.** (1) The values themselves: δ*, P, the lower
limit 1e-6 on τ, and flag 2's form are operational choices, approved by
the owner (section 11.1); this proposal informed them and does not prove
them. (2) The reproducibility across processor environments
beyond the three examined, and whether another fit (Issue 647) reduces the
2.3 to 3.2 % of sessions whose category differs between platforms (section 8). (3) Whether the 1e-6 lower limit stays above the Jacobian's
accuracy at the fits of part 2a (on the bench data the fit's accuracy is
not examined). (4) The accuracy of J_w (the withheld prediction's Jacobian,
central at 1e-6), not varied here. (5) The linearisation of every
quantity: a box-aware or profile-likelihood interval may judge some
not-evaluable settings informative (the uncertainty problem the owner set
apart). (6) Which physical discrepancies matter at part 2a's bench
(section 2). (7) Whether a 1e-9 refinement bound marks evaluable scores in
part 2a that are in fact accurate (17 in part 1). (8) That the replay's
inputs equal those the product will see after the change of `Fit` (it
must store the fit's Jacobian and a(J); step 5).
(9) The threshold of the convergence check (section 11.3) and the
absolute scale of check (iv) (section 11.5) are judgements stated with
their basis in part 1; part 2a's fits may sit elsewhere in either
distribution.

### 11. The precisions of step 3b (the owner's approval of 2026-12-01)

The owner's precisions (Issue 648, comment 7320338046), worked in so that
the addendum can be written from this section without a further choice.
The numbers are from `study3.py` on the Mac's replay (`mac/study3.txt` in
the archive); the counts of part 1 illustrate, and none of the eight
approved values is reopened or chosen by them.

#### 11.1 δ* and the power are operational scientific choices

δ* = 10 SE and P = 0.8 are not derived from the physics of the bench or
from a property of the data. They state which discrepancy a withheld
evaluation is required to be able to see (δ*, in measurement SEs) and how
often (P). Other values are defensible: section 3 gives b over δ* = 6 to
20 SE and P = 0.5 to 0.95, and section 2 shows that one δ* in SEs is a
different physical discrepancy for each observable (11.6).

**An evaluable setting under Q-g is not guaranteed to have 80 % power
against δ*.** b bounds ρ_g, which counts the prediction's width along the
unresolved directions only as if their singular values were at the floor
τ · s_max. The true unresolved singular values lie below the floor by a
factor the data do not determine (section 7, measured with τ = a(J):
median 0.011, smallest 1.6e-8), and the resolved directions add their own width. ρ_g is therefore
a lower bound of the setting's prediction width, and the true width can
exceed b at an evaluable setting; the power against δ* is then below 0.8.
The low-power flag (ρ_f > b: the total width with the unresolved singular
values raised to the floor) marks the cases this estimate sees; it is a
lower bound too. The unresolved-parameter-direction flag (11.4) marks the
settings where the estimate is known to rest on the floor. The power also
rests on the linear covariance approximation (11.6).

#### 11.2 Sensitivity to a factor 3 around the approved τ

τ = max(L, a(J)) with L = 1e-6 and a(J) the spectral gap between the
fit's Jacobian and R5; the fit's Jacobian classified in the fitted
coordinates, b = b(10 SE, 0.8) per setting, check (iv) as in 11.5. "c"
scales both parts; "L" the lower limit alone; "a" a(J) alone. Class and
flag changes are counted against the approved τ, per score; flags at the
evaluable settings.

| τ | not evaluable | low-power flag | unresolved-direction flag | class changes | low-power flag changes | unresolved-direction flag changes | N-i: passed / partly / wholly / failed | sessions with low-power / unresolved-direction flag | sessions whose N-i category changes (of 1,680) |
|---|---|---|---|---|---|---|---|---|---|
| **approved: max(1e-6, a)** | 416 | 708 | 2,976 | — | — | — | 1,151 / 320 / 0 / 209 | 135 / 424 | — |
| c = 1/3: max(1e-6/3, a/3) | 422 | 748 | 2,882 | 72 | 48 | 94 | 1,150 / 315 / 0 / 215 | 143 / 413 | 11 |
| c = 3: max(3e-6, 3a) | 501 | 582 | 3,043 | 159 | 130 | 67 | 1,121 / 350 / 0 / 209 | 131 / 428 | 32 |
| L/3: max(1e-6/3, a) | 421 | 744 | 2,915 | 63 | 44 | 61 | 1,153 / 313 / 0 / 214 | 143 / 417 | 7 |
| 3L: max(3e-6, a) | 501 | 582 | 3,035 | 159 | 130 | 59 | 1,121 / 350 / 0 / 209 | 131 / 427 | 32 |
| a/3: max(1e-6, a/3) | 416 | 708 | 2,960 | 0 | 0 | 16 | 1,151 / 320 / 0 / 209 | 135 / 422 | 0 |
| 3a: max(1e-6, 3a) | 415 | 706 | 2,993 | 1 | 2 | 17 | 1,151 / 320 / 0 / 209 | 133 / 426 | 0 |

The lower limit carries the sensitivity: at most fits a(J) is below 1e-6
(median 3.4e-7, section 5), so τ = L there, and a factor 3 on L moves 63
or 159 classes, while a factor 3 on a(J) alone moves at most one class.
Scaling both up by 3 gives the same classes as scaling L up by 3;
scaling down, a/3 adds 9 class changes (72 against 63). The changes are at fits of F4 and
F6'. The class does not move monotonically with τ: both c = 1/3 and c = 3
call more settings not evaluable than the approved τ (422 and 501 against
416), because a higher floor counts more directions as unresolved but each
with a smaller width, and a lower floor counts fewer directions as
unresolved but each with a larger width (the width is in proportion to
1 / (τ · s_max)). Under c = 1/3, 39 settings move from passed to not
evaluable, 27 from not evaluable to passed, and 6 from not evaluable to
failed (so 6 more sessions fail); under c = 3, 122 move from passed to not
evaluable and 37 back. 11 (c = 1/3) and 32 (c = 3) of the 1,680 sessions
change their N-i category. This documents the sensitivity of the approved
rule; it is not used to choose anything, and the approved τ stays.

#### 11.3 The convergence check of the Jacobian

Definitions (spectral norm, relative): a5 = ‖J − R5‖ / ‖R5‖ (the approved
a(J)), a6 = ‖J − C6‖ / ‖C6‖ against the central difference at 1e-6, and
conv = ‖R5 − C6‖ / ‖C6‖, the disagreement of the two references.

**The data of part 1.** In 296 of the 2,332 frozen fits conv > a5/2 (154
F2, 91 F4, 27 F3, 21 F2dp, 3 F6; 96 interior, 52 with s_rel < 1e-7):
there a5 is known only within about a factor two. At most of them the
references still agree at the level of the lower limit (conv median
1.2e-6), so the floor is not in doubt. In 65 fits conv exceeds the
approved τ (60 F4, 4 F3, 1 F2dp; 520 withheld settings in 65 sessions;
conv from 1e-6 to 3.3, median 3.8e-4): there the two references differ by
more than the floor they are used to set. The ratio conv / τ shows no
natural break at 1 (with τ as in K-1 below: 2,028 fits below 0.1, 14 in
0.1 to 0.5, 235 in 0.5 to 1, 52 in 1 to 3, 3 in 3 to 10, none above), so
the threshold is a choice, stated with its meaning.

**Options** (consequences on part 1 as illustration; `study3.py`):

- **K-1:** a(J) := max(a5, a6), the larger of the two gaps; τ =
  max(1e-6, a(J)). τ rises at a few fits (by up to 6.1, 90th percentile
  1). Part 1: no class changes, 8 more settings with the
  unresolved-direction flag (2,984), N-i unchanged. The remaining
  disagreement of the references is not reported.
- **K-2:** a(J) := a5 + conv (by the triangle inequality, a bound on the
  error of J if C6 were exact). τ rises by up to 7.1 (90th percentile
  1.9); part 1 as K-1 (no class changes, 8 flags). Because then τ ≥ conv
  always, a disagreement of the references is absorbed into τ and never
  shown; advised against for that reason.
- **K-3 (proposed, the more conservative):** K-1, and the fit's Jacobian
  is **"not converged" when conv > τ** (τ = max(1e-6, a5, a6)): the two
  references differ by more than the floor, so neither the floor nor which
  directions lie below it is established. Every withheld setting of that
  fit gets the outcome **"not evaluable" with the reason "Jacobian
  accuracy not established (references not converged)"**: never passed or
  failed, never silently classified; counted with the not-evaluable
  settings in N-i and reported apart by its reason, like "not computable".
  The check comes before Q-g. Part 1: 55 fits (50 F4, 4 F3, 1 F2dp), 440
  settings in 55 sessions, of which under K-1 439 passed and 1 failed; N-i
  1,097 / 346 / 29 / 208 (against 1,151 / 320 / 0 / 209). In 50 of the 55
  fits the smallest relative singular value is at most ten times conv
  (s_rel ≤ 10 conv), within reach of a floor as uncertain as the
  references, so the classification could change within their
  disagreement; 23 of them have s_rel < 1e-7. The one failed
  setting becomes not evaluable: K-3 can hide a failure whose computation
  rests on an unverified Jacobian, and the report names it by its reason.
- **K-4 (the alternative for the owner):** K-1, and a third reported flag
  "Jacobian references not converged" at the same 440 settings, which are
  classified and counted as under K-1 (N-i unchanged). Less strict: it
  keeps the outcome of settings whose floor is not established.

K-3 is proposed because, of the defensible options (K-3, K-4), it does not
report as passed a setting whose classification is not established; K-4
is the alternative. **This is a precision the owner asked to be fixed;
the choice between K-3 and K-4 is the owner's.** At a threshold of 2 τ
instead of τ, K-3 would mark 5 fits. The check costs the 2k residual
evaluations of C6 that the approved rule already makes.

**Chosen by the owner on 2026-12-01: K-3** (Issue 648, comment
7321591750, on commit e831223; the sixth review round passed with no
findings). Fixed for the addendum:

- τ = max(1e-6, a5, a6) per fit (K-1's τ, which replaces max(1e-6, a5)
  of the step-3a proposal; in part 1 it changes no class and sets the
  unresolved-direction flag at 8 more settings, above).
- When conv > τ, every withheld setting of that fit is **not evaluable,
  with the reason "Jacobian accuracy not established (references not
  converged)"**. The check comes before Q-g; the N-i counting, failure
  first, stays for the remaining evaluable settings; the reason is
  reported apart from Q-g's, and the numerical diagnostics (a5, a6, conv,
  τ, ρ_g, ρ_f, n_u, d² where computed) are kept with the setting.
- **Sensitivity τ against 2 τ** (`study3.py`, part 1, illustration; the
  chosen threshold stays τ): at τ, 55 fits (50 F4, 4 F3, 1 F2dp), 440
  withheld settings in 55 sessions, N-i 1,097 / 346 / 29 / 208, sessions
  with the low-power / unresolved-direction flag 135 / 375; at 2 τ, 5
  fits (all F4; 2 with s_rel < 1e-7, all interior), 40 settings in 5
  sessions (under K-1 39 passed, 1 failed), N-i 1,147 / 320 / 5 / 208,
  flagged sessions 135 / 420. (K-1 alone: 1,151 / 320 / 0 / 209.)
- **K-3 can make an otherwise failed setting not evaluable**: one setting
  of part 1 (failed under K-1, at a fit marked at τ and at 2 τ); its
  session moves from failed to a not-evaluable category (209 → 208
  failed). The report names it by its reason, so the failure is not
  hidden as a pass; it rests on a Jacobian whose accuracy is not
  established.

#### 11.4 The second flag, "unresolved parameter direction"

**Definition:** at a setting that is otherwise evaluable (computable,
Jacobian converged, evaluable under Q-g), the flag is set iff the frozen
fit has at least one singular value of its Jacobian, in the registered
fitted coordinates, below the floor τ · s_max (n_u ≥ 1). It depends on the
fit, not on the setting's prediction.

It states that the development data do not resolve some parameter
direction at the floor. **It does not prove that the prediction at this
setting is too wide**: the prediction's width along that direction can be
negligible (ρ_g / b at the flagged settings of part 1: median 0.0023,
smallest 8.5e-10, largest 0.96), and an unflagged setting is not thereby
shown to be accurate (section 7).

ρ_g > 0 is not its definition. ρ_g > 0 holds iff the prediction has a
non-zero component along an unresolved direction. On part 1 the two agree
at every score (2,976 of the 18,000 evaluable scores, 3,392 of all scores
with a fit; none differ), but they differ where the prediction has no
component along the unresolved direction (J_w v_u = 0, for example an
observable that does not depend on the unresolved combination of
parameters): there the flag is set and ρ_g = 0. The step-3a column
`flag_unresolved_width` of the compact output computes n_u > 0, this
definition.

#### 11.5 Check (iv) near zero

**Definition.** c solves the inner system by its Cholesky factor, c₂ = c
+ one refinement step by the same factor, d² = r'Wr − b'c, and Δd² =
b'(c₂ − c). The score is **"not computable: numerically unreliable"**
when |Δd²| > 1e-6 · max(|d²|, d_w), with d_w the setting's number of
observables.

**The reason for the scale d_w.** A purely relative test is undefined at
d² = 0 and marks rounding-level changes at a tiny d², which cannot affect
the decision. The decision compares d² with the limit, and under the
registered model d² is χ² with d_w degrees of freedom (mean d_w; the
limit is several d_w: 11.83 to 26.33 at d_w = 2 to 6, 101 to 102 at 60).
An absolute change below 1e-6 · d_w can move a decision only for a d²
within that distance of the limit. Above d² = d_w the test is the
relative one approved.

**On all 18,416 scores** (`study3.py`, Cholesky):

| scale S in max(\|d²\|, S) | marked | of them not evaluable (Q-g) | in the 271 of the purely relative form |
|---|---|---|---|
| 0 (purely relative, step 3a) | 271 | 271 | 271 |
| 1 | 265 | 265 | 265 |
| **d_w (proposed)** | 265 | 265 | 265 |
| the limit | 265 | 265 | 265 |
| r'Wr | 0 | 0 | 0 |

The 6 scores the purely relative form marks and the scale d_w does not
have d² between −9.3e-10 and 2.1e-5 and |Δd²| ≤ 6.5e-7 (limit 15.99), all
not evaluable; one of them is the negative case of section 1 (d²
−9.3e-10, exact 1.3e-12), which check (iii) marks "not computable:
negative" whatever (iv) says. The largest exact relative gap among the
unmarked evaluable scores is 1.0e-8. The scale r'Wr is rejected: at the
not-evaluable scores it is up to 5e7 times max(|d²|, d_w) (median
6.6e6), so it would mark none of the 265 inaccurate values. The limit is
an alternative with the same marks in part 1; d_w is proposed because it
does not depend on m. The counts of the purely relative form sit at the
rounding level (another Cholesky call path marks 272, not 271; second
independent check, 2026-12-01); with the scale d_w both paths mark 265.

**1e-6 is a numerical check, not a guaranteed bound of the true error.**
One refinement step estimates the error of the solve for the inner matrix
and right-hand side as formed in floating point; it does not see the
error of forming them or the rounding of r'Wr − b'c. In part 1 the
unmarked evaluable scores agree with the exact reference to 1.0e-8
relative: an observation, not a guarantee.

**Regression tests (step 5):** (a) d² = 0 exactly (r = 0): scored passed,
not "not computable", with no division by zero; (b) d² tiny and positive
(of the order of 1e-12 at d_w = 2, a rounding-level Δd²): scored, not
marked; (c) d² negative (the replay's C3 fixture, Q-g bypassed in the
test, or a constructed case): "not computable: negative" by (iii); (d)
an ordinary score (replay fixtures, regular and weak, evaluable): equal
to the exact rational reference to 1e-7 relative, not marked; (e) an
unreliable solve (a replay fixture marked by (iv), Q-g bypassed):
"not computable: numerically unreliable"; (f) the boundary, with the
refinement step replaced by a stub that returns a set Δd² just below and
just above 1e-6 · max(|d²|, d_w), for d² below and above d_w.

#### 11.6 Limitations to be reported

For the addendum and the product's README:

- **The linear covariance approximation.** The prediction's covariance
  J_w C J_w' with C from the fit's information J'J is a linearisation:
  it ignores the box (parameters at a bound), the model's curvature across
  the parameters' uncertainty, and the unresolved singular values below
  the floor. ρ_g, ρ_f, the power behind b, and both flags inherit it
  (11.1; section G). A box-aware or profile-likelihood interval may judge
  some settings differently; that is the uncertainty problem the owner set
  apart.
- **The platform dependence of the fits.** Classifying the same inputs
  gives identical outcomes and flags on the three platforms examined;
  with each platform's own fits, 38 and 54 of the 1,680 sessions change
  their N-i category against the Mac (50 between the two Linux runners),
  almost all between "not evaluable" and "passed" (section 8). A reported
  result names the platform it was computed on.
- **The physical meaning of δ* differs by observable.** 10 SE at the
  median is 0.67 % in amplitude and 0.38° in phase at the sine settings,
  1.4e-3 in G1 at the LED settings, and 16 % to over 100 % in a harmonic's
  amplitude at the square-wave settings (section 2): strict at the first,
  lenient at the second.

## Steps 4 and 5: the addendum and the implementation

Written 2026-12-01 after the owner's choice of K-3 (comment 7321591750)
and the passed sixth review round. Every value is the approved one; no
value was chosen here.

**The addendum** is the section "Addendum to registration 8.2 (the
withheld score, "not evaluable", 2026-12-01)" of
`.agents/plans/642-system-discovery-lab.md`, between the markers
`<!-- addendum-8-2:begin -->` and `<!-- addendum-8-2:end -->`, after the
addendum to registration 5; its byte copy is
`products/discovery-lab/registration-addendum-8-2.md` and its digest
`registration.ADDENDUM_8_2_DIGEST` =
ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786 (supplemented on 2026-12-02; the
digest of the text first frozen was
9ccd9cf87fb26b41b7d24bb81cdd29ccd18d8a6790715a009614e603d3633769; see "Review round 8, M1"
below). Items: 1
what 8.2 says; 2 why it is amended and its scope; 3 the resolution of a
fit (J, R5, C6, a5, a6, conv, τ = max(1e-6, a5, a6), unresolved
directions, converged iff conv ≤ τ; the registered logarithmic
coordinates); 4 b per setting (δ* = 10 SE, P = 0.8), U-a with b for every
registered setting type of parts 1, 2a, and 2b, U-b as the fallback; 5
the outcome in order ((0) an unavailable withheld measurement, added on
2026-12-02; K-3, Q-g, C-1 with the four "not computable"
reasons and the scale max(|d²|, d_w), pass or fail), the diagnostics
kept; 6 both flags (low power ρ_f > b; unresolved parameter direction
n_u ≥ 1, not ρ_g > 0); 7 N-i; 8 the statements of 11.1 and 11.5; 9 the
limitations of 11.6; 10 the post hoc status. It applies from part 2a on;
part 1's registered results stay the registered record. One reading the
addendum states without a new choice: ρ_g, ρ_f, and d² use the same
covariance and SEs as the score, so in a secondary score of registration
12 the scaled ones (section E's statement on R2).

**The code.**

- `identify.Fit` stores the optimiser's Jacobian (`jacobian`) and, after
  `identify.with_accuracy`, a5, a6, and conv (nan until computed).
  `identify.difference_jacobian` is the replay's finite difference
  (central; Richardson). The references are computed only for frozen fits
  of a session run under the addendum, not at every look.
- `rule.assess` returns an `Assessment` (outcome, reason, d², b, both
  flags, and the diagnostics); `rule.power_bound` computes b (None when P
  is not reachable); `rule.resolution` gives τ, the convergence, and the
  SVD; `rule._c1` the Cholesky solve with the four checks;
  `rule.withheld_category` N-i; `rule.unavailable` the assessment of a
withheld setting whose measurement is unavailable (item 5 (0), added on
2026-12-02). No least-squares solve is used; `rule.score`
  is unchanged.
- `session.run_session(..., evaluability=False)`: the default is part 1's
  registered scoring by `rule.score`, untouched, so every route that
  regenerates or checks part 1 (calibration, controls, comparison, the CI
  subset) computes the same bytes. With `evaluability=True` (which part
  2a's sessions will pass, as the recorded keyword of addendum 5) the
  frozen fit gets its accuracy, every withheld setting is assessed,
  `Frozen.assessments` replaces `scores`, the session's
  `withheld_category` and `withheld_passed` follow N-i, the summary adds
  the category and each setting's outcome, reason, and flags (part 1's
  summary keys are unchanged), and the final evaluation names the
  evaluator "version 2 (the addendum to registration 8.2)" with `correct`
  None for a partly or wholly not-evaluable candidate.
- `compare.describe` adds `withheld_counting` (categories with Wilson
  intervals over all sessions, settings by outcome and reason, the
  unavailable withheld measurements, both flags per setting and per
  session) only when a session is amended.

**The tests** (`tests/unit/test_discovery_lab_evaluability.py`, 63 cases after review round 8;
every one with `np.linalg.lstsq` and `scipy.linalg.lstsq` replaced by a
function that raises, within the amended evaluation for the session
test): the addendum's copy, digest, and markers; the SHA-256 of the
registration, both earlier addenda, and the three results files (equal to
the manifest's); b per setting type against `mac/bounds.txt` and the
power at ρ = b; U-a over every scenario of part 1; U-b; ten replayed
fixtures of part 1 (`tests/support/data/discovery-lab-withheld-648.json`,
written by `analysis/evaluability/fixtures.py` on the analysis branch
with the archive's own code; regular passed, failed, square, low power,
weak evaluable, a flip, the negative case, an unreliable case, and the
two kinds of not-converged fit) against the archive's outcome and flags
and, where evaluable, against the exact rational d² to 1e-7 with the same
pass or fail; section 1's cases (a) to (e); section 11.5's cases (a) to
(f); the convergence check (τ from its three parts, conv at τ and just
above, the check before Q-g, the failure it hides named by its reason,
the diagnostics kept); flag D against ρ_g > 0; N-i (failure first, partly
and wholly, not computable with not evaluable, a not-converged fit beside
a failure fails); the counting of categories, reasons, and flags apart;
one session (C1 seed 1, no F4) under the addendum, whose a5 and a6 equal
the replay's and whose settings equal the fixtures; and the default
session route with `with_accuracy` and `assess` refused. A mutation
check (C-1 solved by `lstsq`) fails 26 of them.

**Part 1 unchanged.** The registration, the addenda to registrations 14
and 5, and the three results files keep their SHA-256 (the test above);
nothing was recomputed into them. The registered CI subset
(`tests/unit/test_discovery_lab_results.py`) runs the default route,
whose code is unchanged.

**Observations for the review, not choices.** (1) A session with no
scored withheld setting counts as failed under N-i, as `Frozen.passed`
treats it in part 1's code; in part 1 every one of the 1,680 sessions
with a frozen candidate has scored withheld settings (the replay). A
withheld capture that cannot be read is skipped on part 1's registered
route only; under the addendum it is "not evaluable" with its reason
(review round 8, M1, below). (2) The export of an amended session (`report.py`: `run.json` and
`report.md`, review 07 M1) carries the session's and each candidate's
category and every assessment with the diagnostics of the addendum's item
5 (null where not computed); part 1's export keeps its shape. The static
view (`view.py`, outside this feature's files) still shows part 1's
scores only; an amended session's view is part 2a's work.
(3) The archive's `study3.py` now also prints K-3 at 2 τ, and
`fixtures.py` writes the test fixtures; both are in the analysis worktree,
for the supervisor to commit.

## Review round 8, M1: an unavailable withheld measurement (2026-12-02)

Finding M1 of review round 8: `session.run_session` with
`evaluability=True` skipped a withheld measurement with no values or no
SEs, so the session's category was taken from the remaining settings and
could be "passed" with a registered withheld setting never evaluated.
Reproduced before the change: C1 seed 1 with the fourth withheld capture
read as rejected gave 13 assessments and the category "passed".

**The owner's decision of 2026-12-02 (option A)**, recorded in the
handoff note: such a setting is "not evaluable", reason "withheld
measurement unavailable"; every registered withheld setting of every
frozen candidate is evaluated; failure first stays; unavailable
measurements are reported apart, also in failed sessions; denominator,
registered m, and thresholds unchanged; no imputation and no silent
skipping; the addendum supplemented for this alone and frozen again.

**The addendum.** Item 5 (0) added (before K-3: the checks need the
measurement), the diagnostics sentence of item 5 and item 7 (every
registered setting counted; the unavailable measurements reported apart)
supplemented, and the head says when and for what it was supplemented.
Nothing else changed. Digest before: 9ccd9cf87fb26b41b7d24bb81cdd29ccd18d8a6790715a009614e603d3633769;
after: ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786. The registration, both earlier
addenda, the calibration, and the three registered results files are
unchanged (their test).

**The code.** `rule.UNAVAILABLE` and `rule.unavailable` (outcome not
evaluable with the reason; d_w of the prediction, the registered limit
and b with the registered m, and the fit's own diagnostics kept; d²,
ρ_g, ρ_f, and the refinement change nan; no flag); `session.run_session`
appends it for each unavailable measurement on the amended route; part
1's route (`evaluability=False`) skips it as registered.
`compare.withheld_counting` reports `unavailable` (settings and sessions)
apart; the reason is also counted with the other reasons. The export and
the report carry the setting with its reason (null where not computed).

**The tests** (`tests/unit/test_discovery_lab_evaluability.py`, the
section "an unavailable withheld measurement"; C1 seed 1 with the chosen
withheld captures read as rejected after the freeze): one unavailable
with the others passed (partly not evaluable, 14 assessments, `correct`
None); all unavailable (wholly not evaluable, counted apart); one
unavailable beside a failed setting (failed, the unavailable one counted
apart in the failed session); the export and the report; part 1's route
still skipping it (13 scores).

**Does the case occur in part 1?** No. `analysis/evaluability/unavailable.py`
(output `mac/unavailable.txt`, in the analysis worktree for the
supervisor to commit) compares, for every replayed session of part 1,
each frozen candidate's number of withheld scores with the registered m
of its scenario: all 2,332 frozen candidates of the 1,680 sessions with
withheld scores carry exactly m scores (14, 8, or 4); no session has a
frozen candidate without a score. The replay's scores are bit-equal to the
registered study's (section on the archive), so no withheld measurement of
part 1 was unavailable, and the supplement changes no illustrative count
of part 1.

