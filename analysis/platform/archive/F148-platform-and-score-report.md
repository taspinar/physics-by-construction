# F148 part 1 — platform dependence and the withheld score (2026-11-30)

*English translation of the report written in Dutch for the project's owner
(`F148-platform-en-score-rapport.md`, kept beside it as the original). A
supplementary analysis made after the registered results were seen. "I" is
the analyst, "you" the owner.*

Everything below was done read-only. The registration, the code of pull
request 645, and the three results files were not changed (digest and
checksums unchanged). The Linux computations ran on GitHub-hosted runners
through the analysis branch `analysis/642-platform`, which is never merged.
At the time of writing the recomputation in CI was still strict, so the job
`code` of pull request 645 was still failing.

## Summary

1. **The negative results of part 1 do not depend on the platform.** On
   every platform C3 fails at k = 0.0064, every other control passes, and the
   hypothesis about adaptive selection is not supported.
2. **Individual sessions with candidate F4 are not reproducible between
   platforms** (5 to 6 % of all sessions). All sessions without F4 are
   identical everywhere.
3. **"Linux" is not one platform.** GitHub runners with different processors
   give sessions that differ among themselves. Reference files per operating
   system are therefore not stable.
4. **The withheld score is ill-posed for 16 % of the scores**, always with
   F4. There the code deviates from the registered formula; in 265 sessions
   it says "failed" where the registered formula computed exactly gives
   "passed". No control, terminal outcome, or hypothesis depends on it; the
   reported pass rates do.

## Part 1 — Platform dependence

### Environments

| | Mac (recording) | Linux x86, AVX-512 | Linux x86, EPYC 7763 | Linux arm64 |
|---|---|---|---|---|
| Processor | Apple arm64 | Intel Xeon 6975P-C / Platinum 8573C, AMD EPYC 9V74 | AMD EPYC 7763 | Neoverse-N2 |
| Python | 3.14.7 | 3.14.10 | 3.14.10 | 3.14.10 |
| NumPy / SciPy | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 | 2.5.5 / 1.18.1 |
| BLAS/LAPACK | Apple Accelerate | OpenBLAS 0.3.34, kernel SkylakeX | OpenBLAS 0.3.34, kernel Haswell | OpenBLAS 0.3.34, kernel neoversev2 |
| Threads | default (no variable set) | 4 | 4 | 4 |

Threads play no role: on the Mac and on Linux one thread gives bit-identical
results to the default, over all 1,880 sessions.

### Analysis A — Linux with the Mac calibration, same seeds

Linux x86 (AVX-512) against the registered Mac results, 1,880 sessions
(1,680 with an outcome, 200 coverage trials of C5):

| Measure | Result |
|---|---|
| Identical sessions | 1,776 (94.5 %) |
| Different terminal outcome or identification | 25 |
| Same outcome, different number of readings or different tie group | 35 (difference −16 to +17 readings) |
| Only the withheld score differs | 44 |
| Couplings of the bisection | identical |

The 25 changed terminal outcomes: 9 from "outside the family" to
"inconclusive within the budget", 7 the other way, 4 from "decided F4" to
"outside the family", 3 the other way, 2 from "inconclusive" to "decided
F4". No session decides for a different member.

All 104 deviations are in C3 (11 of the 12 couplings), C7a, and comparison
(b). U1, C1, C2a–e, C4, C5, C6a/b, C7b and the comparisons (a), (c), (d):
0 deviations.

Linux arm64 against the Mac: 1,759 identical (93.6 %). Linux x86 against
Linux arm64: 1,772 identical (94.3 %).

### Analysis B — full recomputation on Linux with its own calibration

This job happened to get an EPYC 7763 (kernel Haswell), so a different kind
of Linux machine from analysis A.

| Measure | Result |
|---|---|
| Calibration | Nearly all thresholds equal up to rounding. One differs materially: T(F4, F2) 18.33 → 19.00 (+3.7 %) |
| Couplings | +0.9 % (0.004204 → 0.004243; 0.005507 → 0.005557; 0.006995 → 0.007059) |
| Identical sessions against the Mac | 1,782 (94.8 %) |
| Identical against analysis A | 1,771 (94.2 %) |

### Impact on the registered controls and the hypothesis

| | Mac (registered) | Linux A | Linux B |
|---|---|---|---|
| U1, C1, C2a–e, C4, C6a/b, C7a/b | passed | passed | passed |
| C5 (coverage f0 / Q of 200) | 190 / 189 | 190 / 189 | 190 / 189 |
| C3, k = 0.0064 (decided / F2 suffices / outside) | 32 / 2 / 6, **failed** | 31 / 2 / 7, **failed** | 31 / 2 / 7, **failed** |
| C3, other couplings | passed | passed | passed |
| Hypothesis: S3 cheaper / S1 cheaper / equal | 10 / 19 / 11, p = 0.97 | 10 / 17 / 13, p = 0.94 | 11 / 18 / 11, p = 0.93 |
| Hypothesis supported | no | no | no |

The 40-seed controls remain what they were: scenario acceptance, not an
estimate of a general error rate.

### Linux is not uniform

I ran the CI test six times separately. The runners fell into two groups:

| Runner | Failed runs in the CI test |
|---|---|
| 4 × AVX-512 (Xeon 6975P-C, Platinum 8573C, EPYC 9V74) | 7, identical among themselves |
| 2 × EPYC 7763 | 6, identical among themselves, but a different set |

The original CI failure of pull request 645 matched the EPYC 7763 group.
GitHub decides which processor a job gets. Within one group the results are
stable.

### Cause of the deviations

The simulated raw readings already differ between platforms in the ninth
digit (largest relative difference 2.4·10⁻⁹), in every session. In 94 % of
the sessions that has no consequence. Where it does propagate, the first
material divergence is (Mac against Linux x86, 104 sessions):

| First divergence | Count |
|---|---|
| Optimisation: the refinement of the F4 fit ends elsewhere | 66 |
| Adaptive choice of measurement: a different next reading while all fits agree to 10⁻⁶ | 38 |
| Decision thresholds at equal fits | 0 |
| Covariance or score after an equal development phase | 0 |

The F2 fit is never the first divergence. The difference in the withheld
score (44 sessions) is always a consequence of an F4 fit that ends at a
different point along its undetermined directions, not of the score
computation itself.

The six known deviations:

| Run, seed | Mac → Linux | Cause |
|---|---|---|
| C3 k = 0.0014, seed 2 | score failed → passed | F4 fit at 4 readings: same χ² to 6 digits, different end point (241 against 269 function evaluations); then an ill-posed score |
| C7a, seed 2 (AVX-512) and seed 1 (EPYC 7763) | score flips | same mechanism; F4 is the candidate not chosen here |
| C3 k = 0.0162, seed 2 | 5 → 22 readings | F4 fit at 4 readings: χ² 3.24658 against 3.24657 |
| C3 k = 0.0220, seed 2 | 22 → 21 readings | adaptive choice at reading 7 |
| Comparison (b) 0.5 T, S3, seed 1 | outside the family → decided F4 | adaptive choice at reading 7 |
| C3 k = 0.0064, seed 1 | 21 → 22 readings, only on EPYC 7763 | F4 fit at 15 readings: χ² 41.78 against 40.55 (23 against 65 evaluations) |

I did not examine further why the adaptive choice diverges first in 38
sessions; the choice rests on its own optimisation of the discriminability
measure.

This fits the earlier finding: the registered F4 fit does not reach its
minimum reliably. The platform dependence is a symptom of that, not a
separate problem.

## Part 2 — The withheld score

Measured on the Mac, 18,416 scores in 1,680 sessions. As the reference I
computed the registered formula exactly (rationals, no rounding) from the
same inputs.

### Your seven questions

**1. Is it caused by forming JᵀJ explicitly?** No, not mainly. The exact
result from the stored JᵀJ and from the Jacobian itself differ by at most
7.5·10⁻⁹ relative. The Jacobian is itself already ill-conditioned (condition
number 7·10⁵ to 9·10⁹, median 1.8·10⁹); squaring brings that to about 10¹⁸,
beyond double precision. But the difference in the result arises when
solving, not when forming: the solver in the code (least squares with the
default cutoff) drops a direction with a relative singular value around
10⁻⁹. That amounts to "no uncertainty" in that direction, while the formula
assigns it an enormous uncertainty.

**2. Can the covariance be computed more reliably through an SVD of the
Jacobian?** SVD does not solve it, but makes it visible. An SVD variant gave
the same number as the code in the weak cases (275 of the 276 deviations
remain). The value of SVD is diagnostic: per fit it gives the weak
directions and their influence on the prediction, and with that a testable
criterion for "not evaluable".

**3. Structural, practical, or numerical?**

| Kind | Number of scores | Note |
|---|---|---|
| Structurally unidentifiable (exactly singular) | 0 | In exact arithmetic the matrix is always invertible; the fit's pseudo-inverse fallback is never reached |
| Practically unidentifiable (relative singular value 10⁻⁷ to 10⁻¹³) | 2,976 (16 %), all F4, in 372 sessions | F4 fitted to data that F2 already explains: the second resonance and the coupling are not fixed within the development band. In 283 of the 372 fits a parameter sits at the edge of its range; the second resonance is then at 200 kHz, exactly a withheld frequency |
| Pure loss of precision (well determined, still deviating) | 0 material | In the 15,440 ordinary scores the code deviates from exact by at most 2.9·10⁻⁷; not a single pass/fail flip |

**4. How often do the weak directions influence the prediction?** Of the
2,976 weak scores:

- in 345 (12 %) the weak direction can shift the prediction by more than one
  measurement error within the parameter range;
- in 687 (23 %) the prediction uncertainty is more than ten times the
  measurement error, so that the score no longer discriminates anything.
  Almost all of that is at 170 kHz (301) and 200 kHz (302).

**5. Should a score be able to be "not evaluable"?** Yes, that is my
judgement. In those 687 cases neither answer is meaningful:

- the exact registered formula gives "passed" 671 times, also in 276 cases
  where the reading lies more than six measurement errors from the
  prediction. That pass is empty: the prediction excludes nothing;
- the code gives "failed" 281 times, as a side effect of the cutoff, not by
  the registered criterion.

**6. Equivalent repair or change of substance?**

| Case | Judgement |
|---|---|
| Woodbury form at a well-determined fit (15,440 scores) | Mathematically equivalent numerical repair; confirmed to 2.9·10⁻⁷ |
| Woodbury form with cutoff at a weak direction (2,976 scores) | In substance a different statistic from the registered one; not registered and not intended |
| A bound "not evaluable" | Change of substance; belongs in a registration addendum |
| The original direct form | Follows the formula better (5 deviations), but gives a negative d² 5 times, which is impossible |

The note in the code and my earlier message ("the same number") are
therefore not right for 16 % of the scores.

**7. What is affected?**

| | Count |
|---|---|
| Sessions where "withheld score passed" differs from the exact formula | 265 of 1,680 (code: failed; exact: passed); 0 the other way |
| Terminal outcomes and identifications | 0 (the score follows after the freeze) |
| Controls (passed/failed) | 0 (no criterion uses the score) |
| The registered hypothesis | 0 (costs follow from outcome and number of readings) |
| Reported pass rates | C3 at k ≤ 0.0064, C7a, and comparison (b). Example C3 k = 0.0014: 8 of 40 registered, 35 of 40 by the exact formula |

All 265 sessions depend on one setting (200 kHz) and one candidate (F4,
mostly as the member of the tie group that was not chosen).

### Two separate problems

| Problem | What it affects | Relation |
|---|---|---|
| Optimisation: the F4 fit does not reach its minimum reliably | Terminal outcomes, number of readings, platform differences | Issue 647 (multi-start), not started |
| Uncertainty: the score of a practically unidentifiable candidate | Only the reported score | New; no Issue yet (later Issue 648) |

They touch at one point: an F4 fit that ends elsewhere gives a different
ill-posed score.

## Options (no choice asked yet)

### For the verification in CI

| | Option | Assessment |
|---|---|---|
| 1 | Recomputation only on the recording platform; CI checks checksums and manifest | Simple, but CI then no longer recomputes the F4 sessions |
| 2 | Reference files per platform | Not stable as things are: two Linux groups on the same kind of runner. Would need a set per processor group |
| 3 | Pinned reference environment (fixed BLAS kernel and SIMD level) | Tested and **not sufficient**: with the OpenBLAS kernel pinned to Haswell and AVX-512 disabled in NumPy, six runners gave three different results (EPYC 9V74/9V45; Intel Xeon; EPYC 7763), one group more than without pinning. A container does not fix the processor. What would suffice was not examined |
| 4 | CI strictly recomputes all sessions without F4 (identical everywhere) and reports the F4 sessions without enforcing them | Reduces the enforced check; defensible only as a deliberate, recorded limitation |
| 5 | Remove the cause in the follow-up (Issue 647), and record the limitation until then | Solves the problem where it arises; takes longest |

The original Mac results stay byte-identical under every option.

### For the score

| | Option | Assessment |
|---|---|---|
| a | Change nothing; record the limitation in the report and the plan | Fits "keep the results, with their limitations"; the deviation from the formula remains |
| b | Registration addendum before part 2a with a rule "not evaluable" | Change of substance with its own digest; part 1 stays as it is |
| c | Report the score of part 1 exactly beside the registered one, as a supplementary analysis | Changes no file; makes the difference visible |

## What I did not establish

- Why the adaptive choice diverges first in 38 sessions.
- Whether removing the upper bound at 200 kHz removes the weak directions.
- Whether part 2a (real data) meets the same score problem; F4 is a
  candidate there too.
- The influence of the Python patch version (3.14.7 against 3.14.10); not
  tested separately.

## Files

All output is in this directory, `analysis/platform/archive/` (the
directories `mac` and `linux`, plus the scripts).

## Decisions taken afterwards (not part of the analysis)

On 2026-11-30 the owner chose option 4 as a temporary rule (an addendum to
registration 14) with option 5 as the structural aim, and options b and c
for the score.
