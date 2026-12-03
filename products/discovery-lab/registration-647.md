Registration of the follow-up of F148 (Issue #647): multi-start least
squares against the registered fit of the System Discovery Lab. Frozen when
this text is on `main` after the owner merges its pull request, before
anything of the follow-up is computed. It is separate from the
registration of F148 (digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0) and its
addenda to registrations 14 (fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660),
5 (47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d), and
8.2 (ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786),
and changes none of them, no registered result of part 1, and no rule,
threshold, scenario, seed, or start grid of F148. Post hoc: the method was
conceived after the results of seeds 1 to 40 were seen.

F.1 The two methods. SS, the registered fit (F148 registration 2): the
best point of the member's registered start grid by the sum of squared
weighted residuals (the first on a tie), refined once by
scipy.optimize.least_squares within the member's box with the registered
tolerances. SS is the default and the comparison basis. MS5, the
multi-start fit: the five points of the same grid with the smallest
finite sums of squares by the same criterion, in ascending order of that
sum (the earlier in the grid's lexicographic order on equal sums); all of
them when the grid holds fewer than five finite points, and SS's start
(the first point of the grid) alone when it holds none. The first of
these starts is SS's start. Each is refined by
the same call with the same box and tolerances. The fit is the refinement
with the smallest chi^2. Let chi^2_min be the smallest finite chi^2 among
the refinements; a refinement is tied iff its chi^2 - chi^2_min <= 1e-9
max(1, chi^2_min). The tie is anchored to chi^2_min and never chained: a
refinement within the tolerance of a tied refinement but not of
chi^2_min is not tied. Among tied refinements the one from the earliest
start in that order is the fit. A refinement with a non-finite chi^2 is
never the fit, except when no refinement has a finite chi^2: then the fit
is the refinement from the first start, with converged False, as SS's fit
is in that case. The fit's convergence, covariance,
information, Jacobian, and autocorrelation are those of the winning
refinement. MS5 applies to every candidate member, at every look, in
every route that fits a candidate (sessions and calibration). MS5 is
applied to the fits only: the minimisations of F148 registration 6
(Delta_struct, D, and through D the design of S3) stay as registered under
both methods.

F.2 What is kept. The start grid, the boxes, the tolerances, the rule
(acceptance, thresholds, decisions, Delta_struct, D, the design of S3,
the withheld evaluation, the cost and the sign test) as one source for
both methods, the candidate family, the scenarios, alpha, every
registered threshold and criterion, and the seeds of F148 registration
14. No threshold is adjusted for either method. A control or hypothesis
that fails under MS5 is kept and shown.

F.3 The calibration of MS5. F148 registration 4.2 computed with every fit
by MS5: the same pairs, designs, order, generator default_rng(7), null
points, and data sets 900001 to 903000. Its file is MS5's own. Sessions
under SS use the registered calibration of part 1, sessions under MS5
MS5's calibration. Every T of both is reported side by side.

F.4 Seeds. Exploratory: the registered seeds 1 to 40 (C5 1001 to 1200).
Confirmatory: the noise seeds 41 to 80 for every session run and 1201 to
1400 for C5, with the derived seeds as F148
registration 14 defines them (S2 500000 + the noise seed; the evaluator
1000000 + the noise seed). Both methods run on both seed sets; SS on seeds
1 to 40 is part 1's registered record, recomputed only as the identity
check of F.9. Seeds 1 to 40 are exploratory only. The number of seeds is
fixed here and is not extended, under either method, on the basis of any
p-value or other result found.

F.5 The runs. On each seed set and under each method: U1, the controls
C1 to C7b, and the comparison (a) to (d), as F148 registrations 9 to 11
define them, with F148's criteria. The couplings of comparison (b):
the registered couplings of part 1 (0.004204375215569871,
0.005506868320971534, 0.00699463054481164, as written in the registered
comparison file) for both methods; MS5's own bisection is computed and
reported, not used. The T that sets C3's bands and the band of each of
its couplings (the control criteria that read T outside the sessions'
thresholds), and the names of the
couplings of (b) (0.5 T, 1.5 T, 4 T, with the correct outcome of 0.5 T
and the hypothesis at 1.5 T), for every criterion here and in F.8 that
reads T, is T(F4, F2) of the registered calibration of part 1, for both
methods. Beside them, as diagnostics that decide nothing: MS5's T(F4,
F2), lambda_up, and T/2, the band of each C3 coupling under them, C3's
criterion evaluated under those bands, and the multiples of MS5's T at
the three couplings of (b).

F.6 The primary outcome and its test. The F4-truth runs: C3 at its 12
couplings and comparison (b) at its three couplings under S1, S2, and
S3, 21 runs. For each confirmatory seed s, X_s and Y_s are the numbers of
these runs whose session ends "outside the family" under SS and under
MS5. The seed is the unit: the 21 runs of one seed share its noise
stream, so they are aggregated per seed into X_s and Y_s and are never
treated as independent observations; no test or interval of the
follow-up uses the (run, seed) pairs as units. The test is the exact
one-sided paired sign test at seed level: n_plus = the seeds with Y_s <
X_s (MS5 better), n_minus = the seeds with Y_s > X_s (MS5 worse), n_0 =
the seeds with Y_s = X_s (equal, dropped from the test); p =
P(Binomial(n_plus + n_minus, 1/2) >= n_plus), computed by the rule's sign
test; the hypothesis "MS5 reduces the 'outside the family' outcomes where
F4 is the truth" is supported iff p <= 0.05; when n_plus + n_minus = 0,
p = 1 as `rule.sign_test` returns it. Reported with it, once: n_plus,
n_minus, and n_0; the totals of X and Y over the seeds; per run, the
counts under each method; the p-value; the effect size, the mean over the
40 seeds of D_s = X_s - Y_s (the reduction in such sessions per seed, of
21), with its 95 % percentile bootstrap interval over seeds; and the
share n_plus / (n_plus + n_minus) with its exact (Clopper-Pearson) 95 %
interval, scipy.stats.binomtest(n_plus, n_plus +
n_minus).proportion_ci(confidence_level=0.95, method="exact"). When no
seed is discordant (n_plus + n_minus = 0), the share and its interval
are reported as "not defined, no discordant seed". The bootstrap: d is
the array of the 40 values D_s in ascending order of the seed; rng =
numpy.random.default_rng(647); the resamples are drawn by the single
call idx = rng.integers(0, 40, size=(10000, 40)), 10,000 resamples of
the 40 seeds with replacement as units; the resampled means are
d[idx].mean(axis=1); the interval is numpy.quantile(means, [0.025,
0.975]) with numpy's default method "linear". A p-value above 0.05 is no
evidence that multi-start does not help: it is reported as "not
supported at the registered level", with the effect size and its
interval. A harmful effect (n_minus > n_plus) is reported as such. The
same test and the same quantities, each bootstrap with a new
default_rng(647), on seeds 1 to 40, labelled exploratory. The method
under test is the MS5 fit with its own calibration (F.3): X_s and Y_s
differ both in the fit and in the thresholds that each method's
calibration yields, and the primary does not separate the two effects.
F.7 measures the fit's effect alone, on the same data, and the
thresholds of both calibrations are reported side by side (F.3).

F.7 The same measured data. For every F4-truth run, C7a, and C2a, on both
seed sets: the readings of the S1 session without stopping (the opening
and S1's fixed sequence, N readings, which do not depend on the fits)
refitted at every look 4 to N by both methods, for every candidate of the
run. Reported per fit: chi^2 under SS and MS5 and their difference; the
real computing time of each method (wall clock of the fit, the grid
evaluation included, on the recording platform, one process); the rank
of MS5's winning start among the five; whether the tie rule decided; and
the different minima and the different points in one flat valley,
told apart. The chi^2 levels: the finite ends are grouped by F.1's
tolerance, each level anchored to its lowest member and never chained:
the first level is the ends within 1e-9 max(1, chi^2_min) of chi^2_min
(F.1's tied set, which holds the winner); of the ends not yet grouped,
the one with the smallest chi^2, c, anchors the next level, which holds
the ends within 1e-9 max(1, c) of c; and so on. Reported: the number of
levels (more than one: the starts end in different minima), and the
number of ends at the winner's level whose parameters lie at a Euclidean
distance above 1e-3 from the winner's in the registered fitted
coordinates (different points at the same chi^2 level: one flat valley,
or minima at a level equal to the tolerance, which this count does not
tell apart and does not call different minima); for each such end, as
context and not counted, its distance scaled by the box widths and its
Mahalanobis distance under the winner's unscaled covariance (not finite:
so stated). Summaries per run and member:
the fits where chi^2_SS - chi^2_MS5 > 1e-6 max(1, chi^2_MS5) (SS missed a
lower minimum), their largest value, and the time ratio. On the same
data, from these fits and without new sessions: the terminal outcome of
the S1 session these readings form (the rule applied look by look,
stopping as F148 registers it) under SS and under MS5, both with the
registered calibration of part 1, and under MS5 with MS5's calibration;
per run and seed, and for the F4-truth runs the per-seed counts of
"outside the family" under each of the three. In these counts each
distinct set of S1 readings counts once: of the 21 F4-truth runs of a
seed, the three strategy runs of comparison (b) at one coupling share
its scenario and noise seed and so the same S1 readings, so a seed holds
15 distinct sets (C3 at its 12 couplings, comparison (b) at its three
couplings once each), and each count is out of 15. These counts are not
comparable with X_s and Y_s of F.6, which count the actual S2 and S3
sessions of (b) and are out of 21. These outcomes separate
the effect of the fit from the effect of MS5's thresholds; they are
diagnostics, enter no test, and change no registered outcome. Beside
these, for the full sessions of F.5: the same per-fit quantities at every
look, and the total computing time per run and method.

F.8 Secondary, in this order, each as F148 registers it, under both
methods on the confirmatory seeds: control C3 at k = 0.0064 (the
registered coupling 0.00639297) with the criterion of its band under the
T that F.5 names (in the upper band: correct in at least 38 of 40); the
comparison's hypothesis (F148 registration 11, the sign test of S3
against S1 on (b) at the coupling F.5 names 1.5 T); every other control and U1 with its
criterion. The same on seeds 1 to 40 under MS5, labelled exploratory. No
secondary result changes the primary or a registered result of part 1.

F.9 Reproducibility and the identity check. (i) SS recomputed on seeds 1
to 40 on the recording platform under the code of the follow-up: every
terminal outcome, decided member, tie group, label, and number of
readings equal to part 1's registered files (a failure stops the
follow-up and goes to the owner, the exception named in F.10). (ii)
Processor environments: the recording platform (macOS arm64, Accelerate)
and GitHub-hosted runners of three groups, Linux x86-64 with AVX-512,
Linux x86-64 EPYC 7763, and Linux arm64, each job's processor and
libraries recorded, a job repeated until each group is reached once and
at most six times, a group not reached named as not examined. On each, under both
methods with the recording platform's calibration of that method: the CI
subset of F148 registration 14 and the sessions of the F4-truth runs and
C7a on seeds 1 to 40. Per environment and method: the sessions identical
to the recording platform's in every field the registered CI subset
compares strictly (this sense answers whether the strict check is
restorable), the sessions
identical by the coarser fields (outcome, decided member, tie group,
label, readings, withheld category), and the class of each first
divergence (refinement, adaptive choice, start choice, threshold). The
strict check counts as restorable under a method iff every session of the
CI subset is identical on every examined environment; whether it is
restored is the owner's decision in a later addendum. Restoring it is a
research goal, not an outcome this follow-up promises. (iii) The
adaptive-choice divergences of the archive. The sessions covered are
exactly the 38 of the read-only platform analysis of 2026-11-30 (branch
analysis/642-platform, tag f148-part1-platform-analysis-v1.1,
https://doi.org/10.5281/zenodo.24711287), named by this rule: the
sessions, each identified by (run, strategy, seed), that the archive's
script analysis/platform/archive/compare_diag.py (SHA-256
48cf539041fcdd47c3d2733f58dfa58894c9413b47b618927cd7803818f343f5), run
with --list on the recording platform's diagnostic file mac/diag.jsonl.gz
(22d776785b96322a9d94c9478393d1c05b2427d75cf4f31067bb50a9e9bbaab0)
against linux/diag-x86-default/diag.jsonl.gz
(e9703707fd183aefa768dd9384f6f108098ac9b8c1080a6738c3123907ece19b), both
under analysis/platform/archive, classes as "adaptive choice", with the
diverging reading k it names. The divergence is identified under SS, the
fit with which the archived files were computed. (Read from the archive
before this freeze, not a result: all 38 are S3, 30 in C3, 7 in
comparison (b), 1 in C7a; k = 7 in 37 and 8 in 1.) The list is fixed by
this rule and not by the reruns of (ii): each of the 38 is covered
whether or not it diverges again there, and a session that diverges by
the adaptive choice only in (ii) is counted by (ii)'s classes and not
added. Each is obtained without a new campaign and without running a
session: from each of the two archived files, the session's readings 1
to k - 1 (settings and values); on each environment, the session
replayed on that environment's own archived readings (the rule applied
look by look on fixed readings, as in F.7, with SS fits and the
registered calibration of part 1) up to the look made with those k - 1
readings, the one that chose reading k: the Mac's readings on the
recording platform, the x86-64 file's readings on a runner of the x86-64
AVX-512 group, reached as (ii) reaches it. At that look, every design's D(n) under the
registered minimisation and under a five-start minimisation (F.1's rule
applied to `minimum_misfit`), on both environments. Reported per session:
whether the design of largest D under the registered minimisation is the
archived k-th setting of that environment (the divergence reproduced or
not), and whether the two environments choose the same design under each
minimisation. Classed (a) a different minimum when some design's D
differs between the environments under the registered minimisation by
more than 1e-6 max(1, D), D the smaller of the two environments' values
(the form of F.1's tie rule, so defined at D = 0); (b) a near tie when no
D differs so but, on either environment, its two largest D differ by
at most 1e-6 max(1, D), D the smaller of the two; otherwise (c). The
classification is descriptive: each environment's D comes from its own
SS fits, so differences of the fitted parameters between the
environments can contribute to a class (a). If the x86-64
AVX-512 group is not reached within the six attempts of (ii), (iii) is
reported as "not examined", and nothing replaces it (no other group or
environment, no other source of readings). Diagnostic only; it changes
no session.

F.10 Order. (1) This registration frozen. (2) The code of the method,
with tests, merged or committed before any registered computation. (3)
MS5's calibration; its file's digest recorded in every MS5 run. (4) The
identity check F.9 (i). (5) F.7 on seeds 1 to 40, then on the new seeds.
(6) The runs of F.5 under SS on the new seeds, then under MS5 on seeds 1
to 40, then under MS5 on the new seeds. (7) The primary test F.6. (8) The
secondary F.8. (9) F.9 (ii) and (iii). Each results file is written as
computed, with the code identity, this registration's digest, the
calibration's digest, the platform, and the seeds, and committed as
computed with a manifest of their SHA-256. A step's failure is recorded
and the next steps run, with two exceptions, each recorded and put to the
owner. (A) A failure of the identity check F.9 (i) in step (4) stops the
follow-up: no later step runs. (B) An unusable or failed MS5 calibration
in step (3), meaning the computation of F148 registration 4.2 ends
without its file or a T it yields is not finite, stops every step that
depends on it: the MS5 runs of step (6), the primary (7), the secondary
(8), the MS5 part of (9), and the outcomes under MS5's calibration in
F.7; the steps and parts that do not depend on it run. A calibration that
completes is no failure, whatever its T values. A negative scientific
result (an unsupported hypothesis, a failed control, a harmful effect, an
unrestorable strict check) is no failure: it is kept, and it is no reason
to change this registration or to repeat a run. No step is repeated to
change its result.

F.11 What is kept unchanged and shown. The SHA-256 of F148's
registration, its three addenda, its calibration, controls, and
comparison files, and their manifest, before and after the follow-up,
are reported equal. The follow-up's results are reported beside part 1's,
never in their place; part 1's results stay the primary record of part 1.

F.12 Success. The follow-up succeeds when every registered quantity is
computed by this procedure, whatever its value. No result is promised: an
unsupported primary hypothesis, a failed control under MS5, and an
unrestorable strict check are results, reported as computed.
