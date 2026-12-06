# Report of the follow-up of F148 (Issue #647): multi-start least squares against the registered fit

Written on 2026-12-05, step 6 of Issue #647, after every registered part of
the follow-up was computed. The report reads the committed results files
in `results/followup-647/` as they are and changes none of them. Every
registered quantity is given as computed. That includes the failed
controls and the hypotheses that are not supported. Nothing here was
recomputed. No recorded data of part 2a, no file of the published bench
datasets, and nothing that reveals their fitted values was read.

- **The method.** SS is the registered fit of F148: the best point of the
  start grid, refined once. MS5 is the multi-start fit: the five best
  points of the same grid, each refined, and the smallest chi^2 wins.
  Both are defined in F.1 of the follow-up's registration,
  `registration-647.md` (SHA-256
  `e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd`,
  frozen on `main` on 2026-12-03 before anything was computed).
- **Post hoc.** MS5 was conceived after the results of seeds 1 to 40 were
  seen. Everything on seeds 1 to 40 is exploratory. The confirmatory
  results are those on seeds 41 to 80 (C5: 1201 to 1400).
- **Simulated only.** Every session in this report is a simulated session
  of part 1's scenarios. Nothing here is a result about the recorded
  track of part 2a.
- **Part 1 stays the primary record of part 1.** The follow-up's results
  are reported beside part 1's results and never replace them.

## Records

- **Manifest:** `results/followup-647/manifest.yaml` (SHA-256
  `91fd6de2ebea1509ec9ba9424e940b8f42fe590328488df5955c36f47e7836b0`). It
  holds every part, its status, its code identity, its commit, its
  platform, and the SHA-256 of each file.
- **Recording platform:** macOS 15.7.7 arm64, Python 3.14.7, NumPy 2.5.5,
  SciPy 1.18.1, Accelerate, one computation at a time. The parts ran on
  2026-12-04 and 2026-12-05.
- **Two code identities.** The parts `calibration` and `identity` ran
  before pull request 668 and record the code identity
  `d9a24c62c9be58064e4853aed0e423f6a793cef2fd52e40ac1f9aea97b24b135`
  (commit 93753ff). The eleven later parts record
  `5109db21b78bf450ca8c714166391ce050bb188a3b50e36caa3407d467a448f5`
  (commit 10cd867): `same-data-exploratory`, `same-data-confirmatory`,
  `runs-ss-confirmatory`, `runs-ms5-exploratory`, `runs-ms5-confirmatory`,
  `primary`, `secondary`, `environment`, `divergence`, `environments`, and
  `divergences`.
  Pull request 668 changed three things: how session files are written
  (gzip-compressed), their readers, and the stop at the limits. The two
  session files of the identity part were written plain and converted
  afterwards by `followup compress`. The manifest records that conversion
  under `conversions`, with each file's content SHA-256 and size, and
  nothing in it was recomputed.
- **The archive.** The eight per-fit and per-reading row files (the
  `.jsonl.gz` files the manifest marks `archived`, 40 MB) are published
  at <https://doi.org/10.5281/zenodo.24854562>. Before the DOI was
  recorded, every published file was checked against the SHA-256 and the
  size in the manifest.
- **The empty summary of the part `secondary`.** In the manifest, the
  part `secondary` has `summary: {}`. Its results are complete in
  `secondary.json`, which section 6 reports. Filling in the summary would
  take a code change to the orchestration. That change is Issue #672.
  This manifest is not rewritten.
- **Every part completed once, in the order of F.10.** None was repeated,
  adjusted, or left out. No identity failure and no MS5 calibration
  failure occurred, so no stop of F.10 (A) or (B) applied.

| Part | F.10 step | Status | Seconds |
|---|---|---|---|
| calibration | 3 | completed | 2,236.9 |
| identity | 4 | completed | 1,401.7 |
| same-data-exploratory | 5 | completed | 2,051.5 |
| same-data-confirmatory | 5 | completed | 1,840.5 |
| runs-ss-confirmatory | 6 | completed | 1,411.8 |
| runs-ms5-exploratory | 6 | completed | 1,961.0 |
| runs-ms5-confirmatory | 6 | completed | 1,912.9 |
| primary | 7 | completed | 0.1 |
| secondary | 8 | completed | 0.1 |
| environment | 9 | completed | 2,889.8 |
| divergence | 9 | completed | 17.1 |
| environments | 9 | completed | 4.1 |
| divergences | 9 | completed | 0.0 |

## Summary

- **Identity (F.9 i).** SS on seeds 1 to 40, recomputed under the
  follow-up's code, agrees with part 1's registered files in every one of
  the 1,680 sessions. There are 0 differences.
- **Primary (F.6), confirmatory, seeds 41 to 80: supported.** Under SS,
  120 F4-truth runs end "outside the family"; under MS5, 80. Per seed,
  MS5 is better in 25 seeds, worse in 9, and equal in 6. The one-sided
  sign test gives p = 0.0045. The method under test is MS5 with its own
  calibration, and the primary does not separate the effect of the fit
  from the effect of the thresholds (F.6).
- **Primary, exploratory, seeds 1 to 40: not supported at the registered
  level.** The counts are 88 under SS and 72 under MS5. Per seed, MS5 is
  better in 20, worse in 15, and equal in 5, with p = 0.25.
- **Secondary (F.8).** Control C3 at k = 0.0064 fails under every method
  and on every seed set: 31, 31, and 26 of 40 are decided for F4, where
  38 are required. Under MS5 with its own calibration, C3 also fails at
  three further couplings:
  k = 0.0087 and 0.0119 on both seed sets, and k = 0.0162 on the
  confirmatory seeds only. Under SS on seeds 41 to 80 those couplings
  pass. The comparison's hypothesis (S3 cheaper than S1 on (b) at 1.5 T)
  is not supported under any of the three: p = 0.999, 0.066, and 0.155.
  Every other control passes under both methods.
- **Same data (F.7).** On the same readings, SS misses a lower minimum of
  F4 in 5,421 of 13,440 F4 fits on the confirmatory seeds and in 6,041 of
  13,440 on the exploratory seeds. It never misses one of F1 or F2. MS5
  takes 3.7 to 5.1 times SS's computing time per fit.
- **Processor environments (F.9 ii).** MS5 is less reproducible across
  processor environments than SS. Of 966 sessions per environment, the
  numbers identical to the recording platform in the strict sense are 875,
  877, and 867 under SS, and 621, 639, and 627 under MS5. The strict
  check of the registered CI subset is restorable under neither method.
- **Divergences (F.9 iii).** All 38 archived adaptive-choice divergences
  are class (b), a near tie. None is class (a) or (c).
- **The question of the follow-up.** The follow-up was opened to test
  whether the single start of the registered fit alone explains both
  negative results of part 1: C3 failing at k = 0.0064, and the
  comparison's hypothesis not being supported. MS5 with its own
  calibration reduces the registered primary count on seeds 41 to 80.
  Under MS5, however, neither negative result of part 1 is reversed. C3
  at k = 0.0064 still fails: 31 and 26 of 40 are decided for F4, against
  32 under SS in part 1, where 38 are required. The comparison's
  hypothesis is still not supported: p = 0.066 and 0.155. The follow-up
  therefore does not support that the start grid alone explains both
  negative results. This report names no other cause.

## 1. The identity check (F.9 i)

`identity.json` compares SS on seeds 1 to 40, recomputed under the
follow-up's code, with part 1's registered files. It compares five fields
of every session: outcome, decided member, tie group, label, and number
of readings. All 1,680 sessions compare equal, with 0 differences. C5's
coverage is also reported. It is f0 190 and Q 189 of 200, equal to part
1's, and no trial has a different coverage. The identity part ran under
the earlier code identity (see "Records").

## 2. MS5's calibration (F.3) and the thresholds side by side

`calibration-ms5.json` (SHA-256
`ac7d913f38df7f712e35da3be2e3ea01043fff5cd266008c5e03392533c0179d`) is
F148 registration 4.2 computed with every fit by MS5. It uses the same 22
calibrations, null points, and data sets as part 1's calibration
(`results/registered/calibration.json`, SHA-256
`15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799`). Every
T it yields is finite.

The calibration times differ. The 22 calibrations take 477.3 s in part
1's file and 2,236.6 s in MS5's file, both summed from each file's
`seconds`.

`secondary.json`, `thresholds_side_by_side`, lists every T of both
calibrations. Twenty of the 22 are equal under both methods: 14.6626 for
the transfer and driving-point pairs and 13.4466 for F6 and F0. In five
of those twenty, some q_j differ between the two files, but every q_j
there is negative, so both thresholds are T_seq. Two thresholds differ:

| Key (A, B; B the null member) | T under SS (part 1's file) | T under MS5 |
|---|---|---|
| F4\|F2, transfer | 18.3289 | 22.8321 |
| F2\|F4, transfer | 66,809,070.1 | 17.9181 |

**T(F4, F2)** is the T that sets C3's bands and names the couplings of
comparison (b) (F.5). It is 18.33 under SS and 22.83 under MS5. Its q_j
are 7.99, 8.29, and 5.83 under SS, and 10.33, 9.82, and 9.94 under MS5.

**T(F2, F4): an extreme difference.** This is the threshold for rejecting
F4 against F2 at the transfer design. Its value under SS is
66,809,070.1, against 17.918 under MS5, a factor of about 3.7 million.
Both values are in the files as follows:

- In part 1's calibration file, the key `F2|F4|transfer|5f872252fbfdcac5`
  has `threshold` 66,809,070.1. That is `t_cal`, the larger of `t_seq`
  (17.918) and `t_cal`.
- `t_cal` comes from the first null point alone. Its `q_j` is
  30,231,398.1, against 0.000148 and 0.0000621 for the other two null
  points. The kept Deltas of that null point
  (`deltas_null_point_1_first_200`) all lie near 3.02e7.
- In MS5's calibration, the same null point gives `q_j` = -0.213, so q is
  0.000148, `t_cal` is 0.000326, and the threshold is `t_seq`, 17.918.
- The data sets and the null points are the same in both files. The two
  calibrations differ in two things: the fit method, and the recorded
  code identity. Part 1's file records the code
  `28e136eed6f21387b0f646f1af338c1d8143a675505a32c5089d70195107d8fd`
  (part 1's manifest notes that it predates part 1's commit and was kept
  across a later code change). MS5's file records
  `d9a24c62c9be58064e4853aed0e423f6a793cef2fd52e40ac1f9aea97b24b135`.
- SS's calibration was not recomputed under the follow-up's code. The
  identity check (section 1) compares five fields of the sessions, not
  the calibration's Deltas or q_j. The files therefore do not establish
  whether the difference comes from the fits.
- **No registered analysis establishes why the SS fits at that null point
  give these Deltas.** This report names no cause, and no investigation
  of the cause is part of this Issue.
- Sessions under SS use part 1's calibration, this value included, as F148
  registers and F.3 keeps. Where this value is shown, it is shown with
  this account, never bare.

## 3. The same measured data (F.7)

These are diagnostics. They enter no test and change no registered
outcome. The data are, for every F4-truth run, C7a, and C2a, on both
seed sets, the readings of the S1 session without stopping. Each set of
readings is refitted at every look 4 to 24 by both methods, for every
candidate. Each (run, member) gives 840 fits: 40 seeds times 21 looks.

The table below covers both seed sets: each cell gives seeds 41 to 80
first, then seeds 1 to 40.

- **missed:** chi^2_SS - chi^2_MS5 > 1e-6 max(1, chi^2_MS5), that is, SS
  missed a lower minimum.
- **largest:** the largest such difference.
- **several levels:** the five ends of MS5 lie at more than one chi^2
  level.
- **same-level ends:** ends at the winner's level whose parameters lie
  more than 1e-3 from the winner's.
- **tie:** the tie rule decided which refinement won.
- **time:** the ratio of MS5's to SS's wall-clock seconds.

| Run | Member | Missed | Largest | Several levels | Same-level ends | Tie | Time |
|---|---|---|---|---|---|---|---|
| C2a | F1 | 0 / 0 | – | 701 / 702 | 0 / 0 | 492 / 471 | 5.07 / 5.08 |
| C2a | F2 | 0 / 0 | – | 0 / 0 | 0 / 0 | 581 / 612 | 5.08 / 5.08 |
| C3 k=0.001 | F4 | 328 / 414 | 7.52 / 9.93 | 529 / 604 | 6 / 3 | 365 / 290 | 4.07 / 3.88 |
| C3 k=0.00136233 | F4 | 361 / 429 | 7.48 / 10.0 | 544 / 618 | 4 / 2 | 326 / 264 | 4.04 / 3.94 |
| C3 k=0.00185596 | F4 | 365 / 427 | 7.97 / 10.1 | 550 / 624 | 3 / 0 | 326 / 256 | 4.02 / 3.94 |
| C3 k=0.00252843 | F4 | 350 / 413 | 10.5 / 9.84 | 551 / 624 | 4 / 3 | 346 / 268 | 4.08 / 3.87 |
| C3 k=0.00344457 | F4 | 383 / 433 | 17.4 / 16.4 | 596 / 636 | 1 / 3 | 303 / 262 | 3.95 / 3.74 |
| C3 k=0.00469266 | F4 | 503 / 504 | 35.2 / 33.9 | 706 / 701 | 5 / 1 | 211 / 186 | 4.44 / 4.07 |
| C3 k=0.00639297 | F4 | 435 / 447 | 85.7 / 84.2 | 637 / 647 | 1 / 1 | 261 / 258 | 4.93 / 4.23 |
| C3 k=0.00870936 | F4 | 322 / 377 | 243 / 242 | 518 / 577 | 1 / 2 | 363 / 311 | 4.11 / 4.07 |
| C3 k=0.0118651 | F4 | 280 / 322 | 774 / 776 | 447 / 530 | 1 / 1 | 404 / 345 | 4.11 / 4.01 |
| C3 k=0.0161642 | F4 | 208 / 237 | 2,737 / 2,692 | 352 / 427 | 1 / 2 | 457 / 410 | 3.95 / 3.98 |
| C3 k=0.022021 | F4 | 129 / 163 | 10,282 / 10,130 | 252 / 316 | 0 / 2 | 525 / 485 | 4.10 / 4.12 |
| C3 k=0.03 | F4 | 87 / 82 | 40,930 / 40,356 | 191 / 200 | 0 / 0 | 590 / 572 | 3.84 / 3.80 |
| C7a | F4 | 342 / 405 | 10.4 / 11.5 | 541 / 613 | 6 / 2 | 333 / 293 | 3.95 / 3.88 |
| (b) 0.5 T | F4 | 476 / 496 | 26.8 / 25.6 | 668 / 692 | 1 / 1 | 231 / 199 | 4.19 / 3.88 |
| (b) 1.5 T | F4 | 479 / 494 | 54.6 / 53.1 | 685 / 698 | 4 / 1 | 227 / 202 | 5.00 / 4.34 |
| (b) 4 T | F4 | 373 / 398 | 114 / 113 | 581 / 609 | 3 / 3 | 333 / 282 | 4.41 / 4.15 |

The F2 fits of every C3 coupling, of C7a, and of (b) are not listed in
the table. In all of them SS misses no minimum, the ends lie at one level,
and no other end lies at the winner's level. Their time ratios are 5.05
to 5.14. The full rows are in `same-data-<label>.json`, `summaries`, and
every fit is in the archived `same-data-<label>-fits.jsonl.gz`.

Totals over all 28,560 fits of each seed set:

| | Seeds 41 to 80 | Seeds 1 to 40 |
|---|---|---|
| SS missed a lower minimum | 5,421 | 6,041 |
| SS computing time | 181.4 s | 233.4 s |
| MS5 computing time | 782.8 s | 955.6 s |
| Time ratio MS5/SS | 4.32 | 4.09 |

The per-(run, member) time ratios range from 3.84 to 5.11 on seeds 41 to
80 and from 3.74 to 5.14 on seeds 1 to 40.

**Outcomes on the same readings.** The rule is applied look by look to
these readings, stopping as F148 registers it. The counts below are of
the F4-truth runs that end "outside the family", summed over seeds. A
seed holds 15 distinct sets of S1 readings, so each total is out of 600
(40 seeds times 15). These counts are not comparable with X_s and Y_s of
the primary, which count 21 actual sessions per seed.

| Fit and calibration | Seeds 41 to 80 | Seeds 1 to 40 |
|---|---|---|
| SS, part 1's calibration | 13 (in 12 seeds: C3 5, (b) 8) | 22 (in 16 seeds: C3 13, (b) 9) |
| MS5, part 1's calibration | 0 | 0 |
| MS5, MS5's calibration | 0 | 0 |

On the same S1 readings, then, MS5 ends "outside the family" in none of
these sessions, under either calibration. This is a diagnostic on the S1
readings. The primary test is on the actual sessions, whose readings
depend on the fits (S3) and on the strategy.

**Full sessions (F.5): total computing time per run file.** These are
summed from the `seconds` of each run's entries. They include the
minimisations of F148 registration 6, which are the same under both
methods.

| Runs | Controls | Comparison | Total |
|---|---|---|---|
| SS, seeds 1 to 40 (identity) | 976.9 s | 424.4 s | 1,401.3 s |
| SS, seeds 41 to 80 | 994.4 s | 417.3 s | 1,411.7 s |
| MS5, seeds 1 to 40 | 1,259.1 s | 700.0 s | 1,959.1 s |
| MS5, seeds 41 to 80 | 1,260.5 s | 651.1 s | 1,911.6 s |

## 4. The primary outcome (F.6)

The primary counts F4-truth runs, 21 per seed: C3 at its 12 couplings,
and comparison (b) at its three couplings under S1, S2, and S3. X_s and
Y_s are, for each seed s, the number of those runs ending "outside the
family" under SS and under MS5. The test is the exact one-sided paired
sign test at seed level. The hypothesis is supported if and only if
p <= 0.05.

| | Seeds 41 to 80 (confirmatory) | Seeds 1 to 40 (exploratory) |
|---|---|---|
| n_plus (MS5 better) | 25 | 20 |
| n_minus (MS5 worse) | 9 | 15 |
| n_0 (equal) | 6 | 5 |
| Total X (SS) | 120 | 88 |
| Total Y (MS5) | 80 | 72 |
| p | 0.00452 | 0.250 |
| Verdict | **supported** | **not supported at the registered level** |
| Effect: mean of X_s - Y_s per seed (of 21) | 1.0, 95 % bootstrap interval [0.45, 1.55] | 0.4, 95 % bootstrap interval [-0.225, 1.05] |
| Share n_plus / (n_plus + n_minus) | 0.735, exact 95 % interval [0.556, 0.871] | 0.571, exact 95 % interval [0.394, 0.737] |
| Harmful (n_minus > n_plus) | no | no |

On seeds 1 to 40, a p-value above 0.05 is no evidence that MS5 does not
help. It is reported as "not supported at the registered level", with the
effect and its interval. The exploratory result is on the seeds whose
results led to MS5 being conceived.

Each run's count of "outside the family" sessions, out of 40:

| Run | Seeds 41 to 80, SS | Seeds 41 to 80, MS5 | Seeds 1 to 40, SS | Seeds 1 to 40, MS5 |
|---|---|---|---|---|
| C3 k=0.001 | 0 | 0 | 0 | 0 |
| C3 k=0.00136233 | 0 | 0 | 0 | 0 |
| C3 k=0.00185596 | 0 | 0 | 0 | 0 |
| C3 k=0.00252843 | 0 | 0 | 1 | 0 |
| C3 k=0.00344457 | 5 | 0 | 1 | 0 |
| C3 k=0.00469266 | 22 | 7 | 16 | 3 |
| C3 k=0.00639297 | 8 | 7 | 6 | 11 |
| C3 k=0.00870936 | 1 | 13 | 1 | 12 |
| C3 k=0.0118651 | 1 | 4 | 0 | 7 |
| C3 k=0.0161642 | 1 | 4 | 0 | 1 |
| C3 k=0.022021 | 0 | 0 | 0 | 0 |
| C3 k=0.03 | 0 | 0 | 0 | 0 |
| (b) 0.5 T S1 | 1 | 0 | 1 | 0 |
| (b) 0.5 T S2 | 8 | 3 | 5 | 2 |
| (b) 0.5 T S3 | 10 | 4 | 9 | 2 |
| (b) 1.5 T S1 | 4 | 0 | 6 | 0 |
| (b) 1.5 T S2 | 11 | 5 | 9 | 5 |
| (b) 1.5 T S3 | 23 | 9 | 16 | 11 |
| (b) 4 T S1 | 3 | 0 | 2 | 0 |
| (b) 4 T S2 | 21 | 10 | 14 | 4 |
| (b) 4 T S3 | 1 | 14 | 1 | 14 |
| Total | 120 | 80 | 88 | 72 |

At three places MS5 has more "outside the family" outcomes than SS. Here,
as in the whole primary, MS5 is the MS5 fit together with its own
calibration, and the counts do not separate the effect of the fit from
the effect of the thresholds (F.6):

- C3 at k = 0.0087, 0.0119, and 0.0162;
- C3 at k = 0.0064 on seeds 1 to 40;
- (b) at 4 T under S3 on both seed sets.

The counts per seed (X_s and Y_s) are in `primary.json`, `per_seed`.

## 5. The secondary results (F.8)

Every criterion that reads T uses T(F4, F2) of part 1's calibration,
18.33, for both methods (F.5). The secondary results are computed on
seeds 41 to 80 under SS and under MS5, and on seeds 1 to 40 under MS5,
which is labelled exploratory. SS on seeds 1 to 40 is part 1's registered
record (section 1). No secondary result changes the primary or a
registered result of part 1.

**Control C3 at k = 0.0064** (the registered coupling 0.00639297; the
upper band, lambda_up = 42.42; "decided for F4 in at least 38 of 40"):

| | Decided F4 | Inconclusive, F2 suffices | Outside the family | Criterion |
|---|---|---|---|---|
| SS, seeds 41 to 80 | 31 | 1 | 8 | **failed** |
| MS5, seeds 41 to 80 | 31 | 2 | 7 | **failed** |
| MS5, seeds 1 to 40 (exploratory) | 26 | 3 | 11 | **failed** |
| Part 1: SS, seeds 1 to 40 (registered) | 32 | | | failed |

There is also a diagnostic that decides nothing (F.5). Under MS5's own
T(F4, F2) = 22.83, lambda_up is 49.26 and T/2 is 11.42. The coupling
k = 0.0064 is still in the upper band, and C3 fails there on both seed
sets.

The same diagnostic for every C3 coupling is in the run files,
`controls-ms5-<label>.json.gz`, field `bands_under_the_sessions_T` of each
C3 entry (`secondary.json` repeats it for k = 0.0064 only). On both seed
sets, every coupling lies in the same band under MS5's T as under part
1's T, and every verdict is the same:

| C3 coupling | Band under part 1's T and under MS5's T | MS5, seeds 41 to 80 | MS5, seeds 1 to 40 |
|---|---|---|---|
| k = 0.001 to 0.00344 (five couplings) | lower | passed | passed |
| k = 0.00469 | between, shown only | – | – |
| k = 0.0064 | upper | failed | failed |
| k = 0.0087 | upper | failed | failed |
| k = 0.0119 | upper | failed | failed |
| k = 0.0162 | upper | failed | passed |
| k = 0.022 and 0.03 | upper | passed | passed |

MS5's additional C3 failures at k = 0.0087, 0.0119, and 0.0162 therefore
lie in the upper band under either T(F4, F2).

**The comparison's hypothesis** is registration 11: on (b) at 1.5 T, S3
reaches the correct outcome at a lower cost than S1 in more seeds than
the reverse, by the exact one-sided sign test.

| | S3 cheaper | S1 cheaper | Ties | p | Verdict |
|---|---|---|---|---|---|
| SS, seeds 41 to 80 | 7 | 23 | 10 | 0.999 | not supported |
| MS5, seeds 41 to 80 | 23 | 13 | 4 | 0.066 | not supported |
| MS5, seeds 1 to 40 (exploratory) | 21 | 14 | 5 | 0.155 | not supported |
| Part 1: SS, seeds 1 to 40 (registered) | 10 | 19 | | 0.97 | not supported |

**Every control.** Each cell gives the verdict and the counts of the
outcomes. C3 at k = 0.00469 lies between the bands and is shown only, as
registered.

| Control | Criterion | SS, seeds 41 to 80 | MS5, seeds 41 to 80 | MS5, seeds 1 to 40 (exploratory) |
|---|---|---|---|---|
| U1 | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C1 | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C2a | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C2b | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C2c | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C2d | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C2e | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C3 k=0.001 | "not distinguishable" ≤ 1 | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) |
| C3 k=0.00136233 | "not distinguishable" ≤ 1 | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) |
| C3 k=0.00185596 | "not distinguishable" ≤ 1 | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) |
| C3 k=0.00252843 | "not distinguishable" ≤ 1 | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) | passed (inconclusive, F2 suffices 40) |
| C3 k=0.00344457 | "not distinguishable" ≤ 1 | passed (inconclusive, F2 suffices 35; outside 5) | passed (decided F4 2; inconclusive, F2 suffices 38) | passed (decided F4 4; inconclusive, F2 suffices 36) |
| C3 k=0.00469266 | between the bands, shown only | decided F4 5; inconclusive, F2 suffices 13; outside 22 | decided F4 11; inconclusive, F2 suffices 22; outside 7 | decided F4 13; inconclusive, F2 suffices 24; outside 3 |
| C3 k=0.00639297 | decided F4 ≥ 38 | **failed** (decided F4 31; inconclusive 1; outside 8) | **failed** (decided F4 31; inconclusive 2; outside 7) | **failed** (decided F4 26; inconclusive 3; outside 11) |
| C3 k=0.00870936 | decided F4 ≥ 38 | passed (decided F4 39; outside 1) | **failed** (decided F4 26; inconclusive 1; outside 13) | **failed** (decided F4 28; outside 12) |
| C3 k=0.0118651 | decided F4 ≥ 38 | passed (decided F4 39; outside 1) | **failed** (decided F4 36; outside 4) | **failed** (decided F4 33; outside 7) |
| C3 k=0.0161642 | decided F4 ≥ 38 | passed (decided F4 39; outside 1) | **failed** (decided F4 33; inconclusive 3; outside 4) | passed (decided F4 38; inconclusive 1; outside 1) |
| C3 k=0.022021 | decided F4 ≥ 38 | passed (decided F4 40) | passed (decided F4 40) | passed (decided F4 39; inconclusive 1) |
| C3 k=0.03 | decided F4 ≥ 38 | passed (decided F4 40) | passed (decided F4 40) | passed (decided F4 40) |
| C4 | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C5 | covered in 176 to 198 of 200 | passed (f0 190, Q 190) | passed (f0 190, Q 190) | passed (f0 190, Q 189) |
| C6a | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C6b | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C7a | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |
| C7b | correct ≥ 38, wrong ≤ 1 | passed (correct 40) | passed (correct 40) | passed (correct 40) |

Assessed criteria passed, out of 24 (C3 at k = 0.00469 is shown only):

- SS, seeds 41 to 80: 23. Only C3 at k = 0.0064 fails.
- MS5, seeds 41 to 80: 20. C3 fails at k = 0.0064, 0.0087, 0.0119, and
  0.0162.
- MS5, seeds 1 to 40: 21. C3 fails at k = 0.0064, 0.0087, and 0.0119.

**Diagnostics of F.5, which decide nothing:**

- MS5's T(F4, F2) is 22.83. The registered couplings of (b) are the
  multiples 0.401, 1.205, and 3.210 of it, where they are 0.5, 1.5, and 4
  of part 1's T.
- MS5's own bisection, computed and not used, gives the couplings
  k = 0.004438, 0.005812, and 0.007376 for 0.5, 1.5, and 4 of its T. The
  couplings used are part 1's: 0.004204, 0.005507, and 0.006995.
- Both are in `comparison-ms5-<label>.json.gz`, `couplings` and
  `own_couplings`.

## 6. Processor environments (F.9 ii)

Each environment ran 966 sessions per method:

- the registered CI subset;
- the sessions of the F4-truth runs and of C7a on seeds 1 to 40.

Both ran under each method's recording-platform calibration. Each
environment is compared with the recording platform.

| Environment (job) | Method | Identical, strict | Identical, coarse | First divergence | CI subset identical | Calibration subset equal |
|---|---|---|---|---|---|---|
| Linux x86-64, AVX-512 (attempt 1) | SS | 875 | 877 | refinement 92 | no | yes |
| | MS5 | 621 | 604 | start choice 211, refinement 158 | no | yes |
| Linux x86-64, EPYC 7763 (attempt 4) | SS | 877 | 871 | refinement 98 | no | yes |
| | MS5 | 639 | 614 | start choice 218, refinement 140 | no | yes |
| Linux arm64 (attempt 1) | SS | 867 | 862 | refinement 106 | no | yes |
| | MS5 | 627 | 603 | start choice 216, refinement 153 | no | yes |

- **The strict check is restorable under neither method.**
  `strict_check_restorable` holds `SS: false, MS5: false`. The CI-subset
  sessions listed as divergent (different in the strict or in the coarse
  fields) number 7, 8, and 5 under SS, and 17, 17, and 15 under MS5, for
  the three environments in the order of the table.
- **Whether the strict check is restored is the owner's decision in a
  later addendum.** Restoring it was a research goal, not a promised
  outcome. The temporary limitation of the addendum to registration 14
  stays as it is.
- **The runners.** The jobs ran on GitHub-hosted runners from the branch
  analysis/647-runners, which was never merged (workflow runs 47437471667
  and 47450326780). Of the six x86-64 attempts, 1 to 3 and 6 landed on
  AVX-512 machines and 4 and 5 on EPYC 7763. The first job of each group
  is used, as registered. No job was rejected. Each job's processor and
  libraries are in `<group>-platform.json`.
- **The class "start choice"** is a first divergence at a fit whose
  recorded start-grid point differs between the two environments
  (`first_divergence` in `followup_runs.py`). It occurs only under MS5.
  Under SS every first divergence is a refinement: the same start, but
  a chi^2 or a fitted coordinate that differs by more than 1e-6 relative.

**Why the coarse count can be below the strict count** (review finding
S2 of step 5b):

- The count `identical_coarse` is below `identical_strict` for MS5 on all
  three environments (604 against 621, 614 against 639, 603 against 627)
  and for SS on EPYC 7763 (871 against 877) and arm64 (862 against 867).
- This is no error. The two comparisons are not nested.
  `compare_environments` (`src/pbc/products/discovery_lab/followup_runs.py`)
  compares the strict fields (registration 10a) and the coarse fields
  (F.9 ii, 10b) separately.
- The coarse fields include fields the strict set does not hold: the
  withheld category of every session, and for comparison sessions also
  the decided member, the tie group, and the label.
- The strict set of a comparison session is its outcome, readings,
  category, cost, and the addendum-5 case. For C5 the strict set is the
  coverage alone.
- A session can therefore agree strictly and differ coarsely.

## 7. The archived adaptive-choice divergences (F.9 iii)

`divergences.json` covers exactly the 38 sessions listed by the archive's
`compare_diag.py --list`. Of these, 30 are in C3, 7 in comparison (b), and
1 in C7a. All are S3, with k = 7 in 37 and k = 8 in 1. They were replayed
on the archived readings of each environment:

- the Mac's readings on the recording platform (`divergence-mac.json`);
- the x86-64 file's readings on an AVX-512 runner, attempt 1
  (`divergence-x86.json`).

The classes are (a) 0, **(b) 38**, and (c) 0. In every session, no
design's D differs between the environments by more than 1e-6 max(1, D)
under the registered minimisation, and on at least one environment the
two largest D are equal to that tolerance.

Reported per session, the same in all 38:

- **Reproduced.** The setting chosen in the replay is the archived k-th
  setting on both environments.
- **Same design.** Both environments choose the same design of largest D
  under the registered minimisation and under the five-start one. That
  design is (b) m = 8 in 37 sessions and (b) m = 4 in 1.

The two files also record, in all 38 sessions:

- the archived k-th setting is the same in the Mac's file and in the
  x86-64 file;
- the replayed look sets the next setting by the rule `s1-unmeasured`;
- the setting the five-start minimisation's design would give
  (`next_five_start`) differs from the registered one.

This report states these fields as recorded. It does not establish what
in the archived sessions the archive's script classes as the adaptive
choice at reading k, and this report examines that no further.

## 8. The disadvantages of MS5

These are reported beside its results, as the owner asked (Issue #642,
2026-12-05):

- **More C3 failures under MS5 with its own calibration.** Under SS on
  seeds 41 to 80, only C3 at k = 0.0064 fails. Under MS5 with its own
  calibration, C3 also fails at k = 0.0087 and 0.0119 on both seed sets,
  and at k = 0.0162 on seeds 41 to 80 (section 5). In the primary's runs,
  MS5 has more "outside the family" outcomes than SS at those couplings
  and at (b) 4 T under S3 (section 4).
  - These are results of the MS5 fit tested together with its own
    calibration (F.6). The primary and the secondary do not separate the
    effect of the fit from the effect of the thresholds.
  - The one diagnostic that compares the fits on the same readings
    (section 3) finds 0 "outside the family" outcomes under MS5 with
    either calibration, for every C3 coupling.
  - No cause of these failures is established (section 10).
- **Lower reproducibility across processor environments.** Of 966
  sessions, the strictly identical counts are 621, 639, and 627 under MS5
  against 875, 877, and 867 under SS. In the CI subset, 17, 17, and 15
  sessions are listed as divergent, against 7, 8, and 5. Under MS5 a first divergence can also
  be the start choice (section 6).
- **Higher computing time.**
  - Per fit, on the same data, MS5 takes 3.74 to 5.14 times SS's time,
    and 4.32 and 4.09 times over all fits of the two seed sets.
  - Per run file of full sessions, it takes about 1.35 to 1.40 times.
  - The calibration takes 2,236.6 s against 477.3 s (sections 2 and 3).
- **Its own calibration has other thresholds.** Two thresholds differ
  (section 2). T(F4, F2) is 22.83 under MS5 and 18.33 under SS. T(F2, F4)
  at the transfer design is 17.918 under MS5 and 66,809,070.1 under SS;
  section 2 gives the account of that value, and the files do not
  establish whether the difference comes from the fits. The primary tests
  MS5 together with its thresholds and does not separate their effects
  (F.6). Only the same-data diagnostic of section 3 compares the fits
  under one calibration.
- **Post hoc, and supported only on the confirmatory seeds.** On the
  seeds whose results led to MS5, the primary is not supported at the
  registered level.

## 9. Part 1 unchanged (F.11)

Every part recorded the SHA-256 of part 1's eight files before and after
it ran, and every part records `part1_unchanged: true`. The files are
also unchanged on this branch, by `shasum -a 256` on 2026-12-05:

| File | SHA-256 |
|---|---|
| `registration.md` | `06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0` |
| `registration-addendum-14.md` | `fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660` |
| `registration-addendum-5.md` | `47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d` |
| `registration-addendum-8-2.md` | `ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786` |
| `results/registered/calibration.json` | `15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799` |
| `results/registered/controls.json` | `20722a172929e1a2d7a0466d54de8a75a3fb0b5f46f340465cdd1ddfe5ebdb12` |
| `results/registered/comparison.json` | `1d30c6115047fc00ff8de78c12c74df89aca43c2ce62d9d6616c1c6bfc6cd04f` |
| `results/registered/manifest.yaml` | `8fd88cc27036f4cc1f042e159c90256f2efbba978f32ea9a172dcb3f4c622eb3` |

The follow-up's registration, `registration-647.md`, is unchanged as
well: `e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd`.

## 10. What this report does not claim

- **No claim about the recorded track of part 2a.** Every session here is
  simulated, and no recorded data of part 2a was read. How part 2a uses
  both methods is registered in the addendum to registration 12
  (`registration-addendum-12.md`), written after these results and
  before any session of part 2a. That addendum makes SS the primary
  method and MS5 a secondary one.
- **No answer that the start grid alone explains part 1.** Under MS5
  with its own calibration, neither negative result of part 1 is
  reversed: C3 at k = 0.0064 still fails (31 and 26 of 40 decided for F4;
  38 required), and the comparison's hypothesis is still not supported
  (p = 0.066 and 0.155). The supported primary on seeds 41 to 80 does not
  show that the single start explains both negative results, and the
  follow-up does not support that it does. No other cause is named.
- **No cause.** No cause of any difference reported here is established:
  not of the F2|F4 threshold, not of the platform dependence, and not of
  MS5's additional C3 failures.
- **No general claim.** MS5's supported primary is a result on these
  simulated scenarios, these seeds, and this recording platform. It is
  not a claim that multi-start solves the problems of the registered fit
  in general. The controls' counts are regression and scenario-acceptance
  criteria for the registered scenarios, not estimates of a general error
  rate.
