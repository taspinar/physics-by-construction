# Plan: multi-start least squares against the registered fit, separately registered (Issue #647)

Source: Issue #647 (summary, the owner's decisions of 2026-11-30, the
binding constraints, "What the registration of the follow-up must fix
before any run", the acceptance criteria; the owner's comment of
2026-11-30 "timing and scope changed"; the owner's comment of 2026-12-02
"Start of the work: step 1 is the plan with the registration, nothing
computed"); the plan of F148, `.agents/plans/642-system-discovery-lab.md`
(registrations 2 to 14, the addenda to registrations 14, 5, and 8.2, the
"Discoveries during the work" of part 1); the plan of Issue #648,
`.agents/plans/648-withheld-score-not-evaluable.md` (sections 8 and 11.3
of its proposal, and "Steps 4 and 5"); the code of the fits,
`src/pbc/products/discovery_lab/identify.py` (`fit`, `minimum_misfit`,
`with_accuracy`), `src/pbc/products/discovery_lab/family.py`
(`Member.starts`), and `src/pbc/products/discovery_lab/rule.py` (`misfit`,
`delta_struct`, `discriminability`, `sign_test`); the read-only platform
and score analysis of 2026-11-30, archived on the branch
analysis/642-platform under the tag f148-part1-platform-analysis-v1.1
(https://doi.org/10.5281/zenodo.24711287), never merged: the report
analysis/platform/archive/F148-platform-and-score-report.md, the script
analysis/platform/archive/compare_diag.py, and the diagnostic files
analysis/platform/archive/mac/diag.jsonl.gz,
analysis/platform/archive/linux/diag-x86-default/diag.jsonl.gz, and
analysis/platform/archive/linux/diag-arm-default/diag.jsonl.gz (these
paths are on that branch, not on this one).

Written by the implementer session of 2026-12-02 (step 1 only). The
session changed only this file, the handoff note, and the completion
record; it changed no code, no test, no registration, no addendum, no
calibration, and no results file. Its only computation was reading: the
archive's own script `compare_diag.py --list` run on the archived
diagnostic files (copied into the session's scratch directory), and a
count of its printed lines. It ran no fit, no session, and no
calibration, read no recorded (real) data, and read nothing of part 2a.
Nothing it counted is a registered result, replaces one, or is
committed.

A later implementer session of 2026-12-02 worked in the triage of review
round 1 and then the owner's choices of 2026-12-02 (Issue #647, comment
7358910804): every `[O-n: ...]` placeholder of the draft is replaced by
the chosen text with the owner's precisions, and each options table below
is kept as the record of what was offered, marked with the choice. That
session also changed only this file and the workflow records; it computed
nothing.

A path in backticks exists on this branch. A path without backticks that
a later step creates is marked *(new, step n)*.

## Status of this plan

**Steps 1 to 3 are done: the registration is frozen on `main` (pull
request 659, merge commit 4728863, 2026-12-03) with the digest
`e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd`
(criterion 1).** Step 4, the code and the tests, is in its own pull
request (the implementer session of 2026-12-03; see "Discoveries during
the work", "Step 4"). Nothing registered is computed: no MS5 calibration,
no session campaign, no results file, no run on another processor
environment. The pull requests before the last do not name the Issue with
a closing keyword.

Step 4 is merged (pull request 661, 2026-12-03). The owner split step 5
in two pull requests: 5a, the two review points of step 4 and the
orchestration of F.10 (code and tests only; the implementer session of
2026-12-03, see "Discoveries during the work", "Step 5a"), and 5b, the
registered computations, started only after the owner has seen 5a.

Step 5a is merged (pull request 663, 2026-12-04), and Issue #662
admitted the follow-up's location `products/<product>/results/followup-<issue>/`
(pull request 665). By the owner's decisions of 2026-12-03 a small pull
request comes before step 5b: the archive directory for the per-fit
records, the command that records the archive's DOI, the limits checked
before anything is committed, Issue #664 (the manifest against the
committed-artifact check), and the small case with F4-truth runs (see
"Discoveries during the work", "Before step 5b").

That pull request is merged (pull request 666, 2026-12-04). Step 5b
started and stopped at the limits after `identity`; by the owner's decision
of 2026-12-04 a pull request commits the session files compressed (see
"Discoveries during the work", "The compressed session files").

That pull request is merged (pull request 668, 2026-12-04). Step 5b is
computed: the thirteen registered parts ran once each, in the registered
order, on 2026-12-04 and 2026-12-05, and the owner published the archive
(https://doi.org/10.5281/zenodo.24854562, 2026-12-05); see "Discoveries
during the work", "Step 5b".

The owner decided the method of part 2a on 2026-12-05 (Issue #642, comment
7439010461: SS primary, MS5 secondary with its own calibration). Step 6 is
the report of the follow-up, `products/discovery-lab/followup-647-report.md`,
and, in the same pull request, the addendum to registration 12 for part
2a, with its own digest (see "Discoveries during the work", "Step 6"). The
report explains the two points of "Discoveries during the work", "Step 6:
what the report must explain". The page that shows both results side by
side stays part 3 of Issue #642 (criterion 4); this Issue delivers the
files and the report.

## Checked before writing

On 2026-12-02, this branch at e52263a, equal to `main`:

- **The registered fit.** `identify.fit` evaluates the member's whole
  registered start grid (`Member.starts`: 5 values per parameter, evenly
  spaced in the fitted coordinates with the box ends included, at most
  625 combinations, the first in lexicographic order), takes the point
  with the smallest finite sum of squares (`_best_start`, the first on a
  tie), and refines it once by `scipy.optimize.least_squares` within the
  box, with SciPy's default tolerances in sessions and calibration
  (`strict=False`) and ftol = xtol = gtol = 1e-12 where `strict=True`.
  The `Fit` keeps u, chi^2, the convergence flag (`solution.success` and
  finite residuals), the covariance (J'J inverted, or pseudo-inverted on
  failure), J'J, J, and the residual autocorrelation.
- **The second optimisation.** `identify.minimum_misfit` (registration
  6.1 to 6.3: Delta_struct, D(n), and through D the design choice of S3,
  6.4) does the same with its own target: the best point of the other
  member's start grid, one `least_squares` refinement at the strict
  tolerances. `rule.misfit` calls it for every direction of every design
  of every look.
- **Where the fit is called.** `session.py` (every candidate at every
  look) and `calibrate.py` (A and B on each null data set). The recorded
  track of part 2a will call the same `fit`.
- **Members with one parameter** (F0, F1, Th1) have a start grid of 5
  points; five best points are then the whole grid. F2, F2', F3, Th-res
  have 25; F2dp, F5a, F5b, F6' 125; F6 and Th2 25; F4 625 (5^4).
- **The digests of part 1** (constraint 2 of the Issue, criterion 2),
  computed now by `shasum -a 256` and to be shown again after the
  follow-up: `products/discovery-lab/registration.md`
  06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0;
  `products/discovery-lab/registration-addendum-14.md`
  fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660;
  `products/discovery-lab/registration-addendum-5.md`
  47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d;
  `products/discovery-lab/registration-addendum-8-2.md`
  ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786;
  `products/discovery-lab/results/registered/calibration.json`
  15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799;
  `products/discovery-lab/results/registered/controls.json`
  20722a172929e1a2d7a0466d54de8a75a3fb0b5f46f340465cdd1ddfe5ebdb12;
  `products/discovery-lab/results/registered/comparison.json`
  1d30c6115047fc00ff8de78c12c74df89aca43c2ce62d9d6616c1c6bfc6cd04f;
  `products/discovery-lab/results/registered/manifest.yaml`
  8fd88cc27036f4cc1f042e159c90256f2efbba978f32ea9a172dcb3f4c622eb3
  (it records the package digest of the code of part 1,
  da868c803f03a550c362fcc6ff27998c72d037838ea41837bfbeaf6fb4483216). The
  constants in `registration.py` (`DIGEST`, `ADDENDUM_14_DIGEST`,
  `ADDENDUM_5_DIGEST`, `ADDENDUM_8_2_DIGEST`) equal the first four.
- **Seeds in use** (registration 14 and its readings): sessions and
  controls 1 to 40; C5 1001 to 1200; S2 500000 + the noise seed; the
  evaluator 1000000 + the noise seed; the calibration's null points
  default_rng(7) and its data sets 900001 to 903000. Seeds 41 to 1000 and
  1201 to 499999 are unused; a new session seed s in 41 to 1000 gives S2
  seeds 500041 to 501000 and evaluator seeds 1000041 to 1001000, which
  collide with nothing registered.
- **Measured run times of part 1** (one Apple M1, one computation at a
  time): calibration 480 s; U1 and the controls 976 s; the comparison
  with its bisection 422 s; the CI subset about 72 s.

**What the archive shows about the first divergences** (a reading of the
archived diagnostic files by the archive's own `compare_diag.py --list`,
the Mac's recording run against each Linux run, 1,880 sessions each; the
classification is the script's, the counts below of its printed lines
are this session's; nothing was recomputed):

| Mac against | Sessions that differ | First divergence: the refinement of F4 | of which chi^2 equal to 1e-4 relative / 1e-4 to 1e-2 / above 1e-2 | at 4 / 5 / 6 readings / later | First divergence: the adaptive choice | at reading | strategy |
|---|---|---|---|---|---|---|---|
| Linux x86-64, AVX-512 (diag-x86-default) | 104 | 66 | 61 / 1 / 4 | 52 / 11 / 3 / 0 | 38 | 7 (37), 8 (1) | S3 in all 38 |
| Linux arm64, Neoverse-N2 (diag-arm-default) | 121 | 120 | 100 / 6 / 14 | 66 / 11 / 4 / 39 | 1 | 11 | S2 |

No first divergence is at a start-grid point (the same grid point won on
both sides in every session) or at a decision threshold. Three readings
follow from this, each to be tested, none established:

1. **Most refinement divergences are not different minima.** In 61 of 66
   (x86-64) and 100 of 120 (arm64) the two platforms end at the same chi^2
   to 1e-4 relative but at different parameters, after a different number
   of function evaluations: a flat valley of F4's fit at 4 to 6 readings
   (8 to 12 observables for 4 parameters), where the end point along the
   valley depends on rounding. A multi-start that picks the smallest chi^2
   among five such ends picks among numerically equal values; it is not
   expected to remove this platform dependence by itself, and the tie rule
   (O-5) decides how it behaves there. In 5 (x86-64) and 20 (arm64) the
   chi^2 differ by more than 1e-4 relative: different minima, the case
   multi-start addresses.
2. **The 38 adaptive-choice divergences are all S3, all at reading 7 or
   8**, the third or fourth reading S3 chooses, while every fit agrees to
   1e-6. The choice is the argmax of D(n) over the registered designs
   (6.3, 6.4), each D a minimum by `minimum_misfit` from one start. Two
   mechanisms are possible and not separated: (a) a `minimum_misfit` that
   ends in a different local minimum on the two platforms; (b) two designs
   whose D values are equal to rounding, so that the argmax flips. Only
   (a) is something multi-start in the discriminability measure could
   change. Against arm64 the case occurs once (S2, reading 11, where the
   setting is drawn, not optimised, so it follows an earlier difference
   the classifier does not see).
3. **The platform dependence and the missed minimum are related but not
   the same.** The 28 sessions of part 1 ending "outside the family" with
   F4 the truth (C3 at k = 0.0064 and comparison (b) at 1.5 T) are a
   missed minimum on the recording platform itself (F4's chi^2 82 to 205
   on 44 degrees of freedom); the platform divergences are mostly a flat
   valley. The follow-up measures both, apart.

## Steps

As for Issue #648, the steps are pull requests of this one Issue; none
names it with a closing keyword until the last.

1. **The plan with the registration as a draft** (this session): this
   file. No code, no run, no results file, no calibration.
2. **The independent plan review** (the supervisor runs it) and its
   findings worked in.
3. **The owner's choices** O-1 to O-11, written into the registration's
   placeholders (done 2026-12-02, before review round 2); the findings
   of review round 2 repaired and the digest recorded after the end
   marker (done 2026-12-03, the owner's option A); the suggestions of
   review round 3 repaired and the digest recomputed (done 2026-12-03,
   the owner's option A); the registration
   frozen on `main` by its own pull request with that digest
   (criterion 1). Nothing is
   computed before this merge.
4. **The code and the tests**, in its own pull request: the named variant
   of the fit (and, by O-7, of `minimum_misfit`), the default unchanged;
   the registration's byte copy products/discovery-lab/registration-647.md
   *(new, step 4)* with `registration.FOLLOWUP_647_DIGEST` *(new, step 4)*;
   tests (below). No registered computation in this step beyond the tests'
   own small cases.
5. **The registered computations in the registered order**
   (registration F.10 of the draft), one heavy computation at a time, on
   the recording platform; the processor-environment runs on GitHub
   runners through an analysis branch, as Issue #648 did; the results
   files products/discovery-lab/results/followup-647/ *(new, step 5)* with
   their own manifest; the report of every registered quantity, failures
   included (criterion 3); the digests of part 1's files shown unchanged
   (criterion 2). Steps 4 and 5 may share one pull request if the owner
   prefers; the freeze of step 3 is always its own.
6. **The page.** Part 3 of Issue #642 reads both results from the
   committed files (criterion 4); this Issue delivers the files and a
   statement of their fields, not the page.

## Risk

| Step | Paths | Level by paths | Triggers named in advance | Level |
|---|---|---|---|---|
| 1, 3 | this file (the handoff note and the completion record are ignored by Git) | 1 | none | 1 |
| 4 | `src/pbc/products/discovery_lab/identify.py`, `src/pbc/products/discovery_lab/registration.py`, `session.py`, `calibrate.py`, `controls.py`, `compare.py` (a keyword for the method, the default unchanged), a new module for the follow-up's runs, new tests, the registration copy | 2 | **A changed scientific rule** is not made: the registered fit stays the default and part 1's route computes the same bytes (a test). Assessed **Level 3** if the code changes a default, a registered constant, or part 1's route; then stopped and put to the owner. | 2 |
| 5 | the follow-up's results files and manifest, `products/discovery-lab/README.md`, `docs/products.md` | 2 | **A changed published claim**: the README and part 1's limitations will state the follow-up's result beside part 1's; part 1's statements stay. If the owner later lifts the temporary limitation of the addendum to registration 14, that is a new addendum (Level 3 by assessment), not part of this Issue unless the owner adds it. | 2, or 3 by that assessment |

No step touches a protected path of `.agents/policies/guardrails.conf`.
No new dependency (SciPy's `least_squares` and NumPy suffice).
Verification: step 1 and 3, the docs checks of the pull request; step 4,
the changed tests, `--only` groups, and `./scripts/verify.sh --targeted`;
no full `verify.sh` in a session. A draft pull request right after each
step's implementation.

## Skills

Skills: none (no visual deliverable in this Issue: the follow-up delivers results files and their report; the figures that show both results side by side are part 3 of Issue #642, which selects pbc-scientific-visualization there)
Skills: none (no lesson's teaching changes; ADR 023 decision 2: not applicable)

## What the follow-up tests

**The question.** Does the registered fit's single start, rather than the
registered rules, explain the two negative results of part 1: control C3
failing at k = 0.0064 (32 of 40 decided for F4, 38 required) and the
comparison's hypothesis not supported (S3 cheaper in 10 seeds, S1 in 19,
p = 0.97)? And does it explain the platform dependence of the F4
sessions?

**What is compared.** Two named methods of every candidate's fit:

- **SS, the registered fit** (registration 2): the best point of the
  registered start grid, refined once. The default, unchanged.
- **MS5, the multi-start fit** (the owner's decision 1): the five best
  points of the same grid, by the same sum of squares, each refined by
  the same `least_squares` call with the same box and tolerances; the
  refinement with the smallest chi^2 is the fit, the first in the order
  of the five starts on a tie (the owner's wording; O-5 settles "a tie"
  in practice). Every member (decision 2), every route that fits a
  candidate: sessions, calibration, and, under MS5, the recorded track
  when part 2a uses it (O-9 says whether part 2a does).

**What does not change** (the binding constraints and the owner's comment
of 2026-12-02): the start grid, the boxes, the tolerances, the rule
(`rule.py` stays the one source of every statistical decision for every
route), the thresholds and alpha, the candidate family, the scenarios,
the seeds 1 to 40 and their derived seeds, the original method as the
comparison basis, part 1's registration, addenda, calibration, results
files, and code identity. No threshold is adjusted to make a result pass;
a control that fails under MS5 is kept and shown. No hardware, no live
measurement, no model call, no new dependency. No promise that MS5 solves
anything.

**Post hoc.** MS5 was conceived after seeds 1 to 40 were seen; every
result on them is labelled exploratory, and the confirmatory results are
those on the new seeds (O-3).

## The relation to the addenda

- **Addendum to registration 8.2** (digest
  ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786),
  rule K-3. Under MS5 the frozen fit is the winning start's refinement;
  its J is that refinement's optimiser Jacobian, "the Jacobian of the
  fit's weighted residuals at the frozen parameters as the optimiser
  returns it" (item 3), and R5, C6, a5, a6, conv, tau, the unresolved
  directions, b, rho_g, rho_f, and C-1 are computed from it exactly as the
  addendum states. Nothing of the addendum is read differently, and no
  value of it changes. One consequence to report, not to decide: the
  addendum's item 9 names the platform dependence of the fits; whether
  MS5 reduces the platform dependence of the N-i category (section 8 of
  the plan of Issue #648: 2.3 to 3.2 % of sessions) is measured under O-4,
  not assumed.
- **Addendum to registration 5** (digest
  47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d)
  applies unchanged to every look under either method; the case it
  governs is counted per run under both.
- **Addendum to registration 14** (digest
  fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660): its
  item 5 names this Issue as the way to restore a strict check. The
  follow-up reports whether the registered CI subset is identical across
  the examined environments under MS5 (O-10 defines "identical"). It does
  not lift the limitation: lifting it is a later addendum, the owner's
  decision, and it would change the default method of the registered CI
  subset only if the owner also adopts MS5 as a method of record, which
  this Issue does not ask for.

## Options for the owner

Each choice below is the owner's (the comment of 2026-12-02 names the
first five; O-6 to O-10 follow from the Issue's list and O-11 from the
plan review, and are put here so that nothing is fixed silently). **The
owner chose on 2026-12-02 (Issue #647, comment 7358910804): every
recommendation, with precisions.** The tables stay as the record of what
was offered; each is marked with the choice, and the precisions are
listed under it and written into the registration.

### O-1. The paired test for the primary outcome, and its level

The Issue proposes the primary outcome "the number of 'outside the family'
outcomes where F4 is the truth, paired by seed". The registered runs with
F4 the truth and F4 a candidate are C3 at its 12 couplings and comparison
(b) at its three couplings under S1, S2, and S3: 21 runs, 40 sessions
each per seed set (C6a has F4(0.2) as the truth but not as a candidate,
and "outside the family" is its correct outcome; C7a has F2 as the truth).

| Option | The unit and the statistic | For | Against |
|---|---|---|---|
| **1a (recommended)** | Per noise seed s: X_s and Y_s, the number of the 21 runs that end "outside the family" under SS and under MS5. Exact one-sided sign test on the seeds with X_s != Y_s, ties dropped: p = P(Binomial(n_plus + n_minus, 1/2) >= n_plus), n_plus the seeds with Y_s < X_s. Supported iff p <= 0.05. | The seeds are the independent units (the runs of one seed share its noise stream); the same form and code as registration 11 (`rule.sign_test`), so one central source; the reverse direction (MS5 worse) is reported as n_minus. | Uses only the sign per seed, not its size. |
| 1b | As 1a, Wilcoxon signed-rank on X_s - Y_s (exact, ties dropped) | More power where the effect is several runs per seed | A new statistic in `rule`; ties and zeros need a registered treatment |
| 1c | Exact one-sided McNemar on the 840 (run, seed) pairs | Most power | Treats the 21 sessions of one seed as independent, which they are not |
| Level | 0.05 (as registration 11), or 0.01, or alpha = 0.0027 | 0.05 matches the one registered hypothesis of part 1 | A stricter level lowers power at 40 seeds |

**Recommendation: 1a at 0.05, one-sided, on the new seeds only**
(confirmatory); the same test on seeds 1 to 40 reported as exploratory.
The direction is registered beforehand (MS5 fewer "outside the family");
n_minus is always reported, so a harmful effect is shown, not tested.

**Chosen: 1a at 0.05** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions: the one-sided
paired sign test at seed level; the 21 runs aggregated per seed, never
treated as independent observations; reported: the numbers of better,
worse, and equal seeds, the p-value, an effect size, and an uncertainty
interval that accounts for the grouping per seed (F.6 registers them as
the mean per-seed difference with a seed-level bootstrap interval, and
the share of discordant seeds favouring MS5 with its exact interval); a
non-significant outcome is no evidence that multi-start does not help.

### O-2. Which runs form the primary outcome

| Option | Runs | Note |
|---|---|---|
| **2a (recommended)** | All 21 F4-truth runs with F4 a candidate (C3 x 12, (b) x 3 couplings x 3 strategies) | Fixed by the scenarios' truths and candidates, never by an observed outcome |
| 2b | C3 only (12 runs, S3) | Excludes the strategy effect from the primary; (b) becomes secondary |
| 2c | Only the two failures of part 1 (C3 at k = 0.0064; (b) at 1.5 T under S1 and S3) | Chosen because they failed: an outcome-based selection; not recommended |

**Chosen: 2a** (owner, Issue #647 comment 7358910804, 2026-12-02).

### O-3. The new seeds: number and range

The controls' criteria ("correct in at least 38 of 40, wrong in at most 1
of 40") and C5's range (176 to 198 of 200) are registered for 40 seeds
and 200 trials; on another number of seeds they would need new numbers,
which would be a threshold choice.

| Option | Seeds | Effect |
|---|---|---|
| **3a (recommended)** | 40 new seeds, 41 to 80, for every session run; C5 200 new trials, 1201 to 1400; derived seeds as registered (S2 500000 + s, evaluator 1000000 + s) | Every registered criterion applies on the new seeds as written; no threshold is chosen; no collision |
| 3b | As 3a for the controls and the hypothesis; the primary outcome on 100 seeds, 41 to 140 | More power for O-1; the extra 60 seeds run only the 21 F4-truth runs under both methods; about 2.5 times the cost of those runs |
| 3c | 200 seeds for the primary | As 3b, larger; probably beyond the estimated computing time |

Power at 40 seeds is not known beforehand. In part 1 (exploratory, read
from the committed `controls.json` and `comparison.json`), 88 of the 840
sessions of the 21 runs of O-2's 2a ended "outside the family", in 33 of
the 40 seeds (X_s from 1 to 6: 7, 12, 5, 4, 4, and 1 seeds), most in C3
at k = 0.0047 (16) and in (b) (63 over its nine runs); C3 at k = 0.0064
and (b) at 1.5 T under S1 and S3 alone have them in 22 seeds. So X_s is
rarely zero under SS on seeds 1 to 40; how many seeds are discordant
depends on MS5. The follow-up reports the number of discordant seeds, so
an unsupported result can be told apart from a test without data.

**Chosen: 3a, 40 new seeds 41 to 80** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions:
seeds 1 to 40 exploratory only, 41 to 80 confirmatory; no extension of
the number of seeds on the basis of the p-value found (F.4).

### O-4. The processor environments

| Option | Environments | Note |
|---|---|---|
| **4a (recommended)** | The recording platform (Apple arm64, Accelerate) for every registered computation; GitHub-hosted runners through an analysis branch for the reproducibility comparison: Linux x86-64 with AVX-512, Linux x86-64 EPYC 7763 (OpenBLAS kernel Haswell), Linux arm64 (Neoverse); each runner's lscpu and env recorded; a job re-run until each of the three groups is reached once, at most 6 attempts, a group not reached named as not examined | The groups the analysis of 2026-11-30 found; GitHub chooses the processor, so a group is reached by repetition, not by request |
| 4b | 4a and the pinned OpenBLAS kernel (three x86 groups) | The archive shows pinning does not make the groups agree under SS; adds runs for a known negative |
| 4c | The recording platform only; the platform comparison left out | Leaves the owner's added question unanswered |

What is compared per environment and method: the CI subset of
registration 14 (seeds 1 and 2 of every control, the comparison, and,
when part 2b exists, the thermal scenarios: not yet) and the sessions of
the 21 F4-truth runs plus C7a on seeds 1 to 40 (both methods); per
session identical or not (O-10), and the class of the first divergence
by the archive's classification (refinement, adaptive choice, threshold,
start choice).

**Chosen: 4a** (owner, Issue #647 comment 7358910804, 2026-12-02).

### O-5. The tie rule in practice

"The smallest chi^2 wins, the first on a tie." Exact equality of two
floating-point chi^2 values is rare; the archive shows two refinements
ending at chi^2 equal to 1e-5 relative at different points.

| Option | Rule | Effect |
|---|---|---|
| 5a | Exact comparison (`<`): the strictly smallest chi^2 wins; equal values to the bit, the earlier start | Literal; the choice between numerically equal minima then follows rounding and can differ between platforms |
| **5b (recommended)** | A tie is chi^2 within 1e-9 max(1, chi^2_min) of the smallest; among tied starts the earliest in the order of the five (the best grid point first) wins | Keeps the owner's rule; a choice between minima that differ by less than any statistical quantity (thresholds are at least 14.66; p-values are unaffected at 1e-9) no longer depends on rounding; the order of the five starts follows the grid's sums of squares, which differ between platforms only near ties (the archive: no start-choice divergence in 1,880 sessions) |
| 5c | As 5b with 1e-6 | Wider; a real but tiny improvement could lose to an earlier start |

The tolerance is a numerical rule, not a statistical one; the report
counts the fits where it decided (a tie with a different winner than 5a
would give).

**Chosen: 5b** (owner, Issue #647 comment 7358910804, 2026-12-02). Precision: the tie is fixed exactly
against the lowest final chi^2 found, chi^2_min, without chaining of
nearly equal values: a refinement is tied iff its chi^2 - chi^2_min <=
1e-9 max(1, chi^2_min) (F.1).

### O-6. What counts as "different minima"

Reported per fit (the Issue: "whether the five starts end in different
minima"), never used in a decision.

| Option | Definition |
|---|---|
| 6a | Different chi^2 level only: two ends are different minima iff their chi^2 differ by more than the tie tolerance of O-5 |
| **6b (recommended)** | Two counts per fit: (i) the number of distinct chi^2 levels among the five ends (by O-5's tolerance, each level anchored to its lowest end, not chained; F.7); (ii) among ends at the winner's level, those whose parameters lie at a Euclidean distance above 1e-3 from the winner's in the fitted coordinates ("same level, another point": a flat valley). Reported for each such end as context, not counted: its distance scaled by the box widths (each coordinate's difference divided by its box's width) and its Mahalanobis distance under the winner's unscaled covariance. Plus the rank of the winning start among the five and chi^2_SS - chi^2_MS5 |
| 6c | 6b with count (ii) by the Mahalanobis distance above 1 under the winner's unscaled covariance instead of the Euclidean distance. Not recommended: it cannot detect the valley it is meant to find (below) |

6b separates the two mechanisms of "What the archive shows" (missed
minimum against flat valley): the distance along the valley is measured
in the fitted coordinates, which do not depend on the covariance. The
Mahalanobis distance under the winner's unscaled covariance (J'J)^-1 is
d^2 = du' J'J du, to second order the chi^2 difference between the two
ends; for ends at the same level it is near 0 by construction, and in a
flat valley the covariance is largest along the valley, so 6c would
report "no other point at the same level" exactly where the archive
found the flat valley (F4, condition numbers to 1e10). Checked on a
constructed straight valley (residuals (u1 + u2 - 2)/0.01 and
1e-6 (u1 - 1), two ends 1.23 apart at chi^2 within 1e-12): Mahalanobis
distance 1.2e-6, Euclidean 1.23. It is therefore context in 6b, never
the count.

**Chosen: 6b** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions: the Euclidean distance
in the registered fitted coordinates for different points at the same
chi^2 level; different minima (more than one level) told apart from
different points in the same flat valley (same level, distance above
1e-3); as O-5's "no chaining" also governs the levels, each level is
anchored to its lowest chi^2 (F.7 states the grouping); if all five
refinements have a non-finite chi^2, the first refinement is returned
with converged False, as on the registered route (F.1), with a
regression test in step 4.

### O-7. Multi-start in the discriminability measure

The owner asked whether the optimisation of the discriminability measure
(`minimum_misfit`, for Delta_struct and D(n), and through D for S3's
choice) also needs multi-start. Evidence now: the 38 adaptive-choice
divergences (all S3, at reading 7 or 8, fits equal to 1e-6); the
structural test of part 1, whose minimisation from the start grid ends in
a local minimum at two corners of F5a's box. Not established: whether
(a) a different local minimum or (b) a near-tie of designs causes the 38.

| Option | What MS5 covers | Effect |
|---|---|---|
| **7a (recommended)** | The candidates' fits only (decision 1 as written). Registered as a diagnostic: for the 38 sessions, at their first diverging look, every design's D under SS's `minimum_misfit` and under a five-start `minimum_misfit`, on the Mac and on the x86-64 group, the cause classed as (a), (b), or other (thresholds in the registration) | The registered comparison changes one thing, so the effect of the fit is not mixed with the effect of the design; the assessment answers the owner's question with evidence; a further registration can extend MS5 if (a) dominates |
| 7b | The fits and `minimum_misfit` (one rule for every optimisation) | Closest to "one rule"; the effect of the fit and of the design are confounded in every S3 result; cost: D is computed for 25 + 3 + 1 designs in two directions at every look, five times the refinements |
| 7c | A third method MS5+D beside SS and MS5, on the 21 F4-truth runs | Separates the two effects; about 1.5 times the cost of 7a's session runs |

**Chosen: 7a** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions: multi-start in the fits
only; the registered diagnosis of the 38 sessions with a diverging
measurement choice kept (F.9 iii). Precisions of the owner's decision of 2026-12-03 on
review round 2 (Issue #647): the diagnosis covers exactly the 38
sessions of the archive (branch analysis/642-platform), identified under
SS and named by a rule checkable from the archive: the sessions (run,
strategy, seed) that the archive's `compare_diag.py --list` classes as
"adaptive choice" between the Mac's diagnostic file and the x86-64
default file, both named with their SHA-256. Each is obtained without a
new campaign: the readings before the diverging reading are taken from
the two archived files, and the look that chose it is recomputed on each
environment from that environment's readings. If the x86-64 AVX-512
group is not reached within O-4's six attempts, the diagnosis is
reported as "not examined", and nothing replaces it (F.9 iii).

### O-8. Calibration and couplings of the MS5 runs

MS5 gets its own calibration (constraint of the Issue): the same
registered procedure (registration 4.2), the same generator, null points,
and data sets, every fit by MS5. The couplings of comparison (b) are
found by bisection on T(F4, F2), which the calibration sets.

| Option | Couplings of (b) under MS5 | Effect |
|---|---|---|
| **8a (recommended)** | The registered couplings of part 1 (0.004204, 0.005507, 0.006995; to the digits of the results file) for both methods; MS5's own bisection computed and reported beside them | The pairs of O-1 then share the true system; a change of T is reported, not mixed into the truth |
| 8b | Each method its own bisection | Literal per registration 11 for each method; the paired comparison then compares different truths in (b) |

Thresholds: each method uses its own calibration in its sessions
(recommended, as the Issue asks), and the report shows every T of both
calibrations side by side. A sensitivity run of MS5 under the registered
calibration is not recommended (cost) and is an option; it is the run that
would separate the effect of the fit from the effect of MS5's thresholds
on the outcomes, which the primary does not (F.6 names the method under
test as the MS5 fit with its own calibration). The T that sets C3's bands
and names the couplings of (b) is O-11.

**Chosen: 8a** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions: the primary comparison
is MS5 with its own calibration against SS with the original
calibration; suggestion R01-S1 is taken along: on identical measurement
data, the outcomes of both methods with the same original calibration
are reported, from the fits that F.7 computes anyway (additional
diagnostics, no new full campaign; F.7). The full sensitivity run of MS5
under the registered calibration is not part of the registration.

### O-9. The withheld evaluation, and part 2a

| Option | Withheld route of the follow-up's sessions | Note |
|---|---|---|
| **9a (recommended)** | Both methods under the addendum to registration 8.2 (the rule for every computation after part 1); SS on seeds 1 to 40 is recomputed under it and its terminal outcomes and readings checked equal to part 1's files (an identity check, not a replacement) | One withheld rule for every new number; the withheld counts are descriptive only (no outcome of the follow-up uses them) |
| 9b | Both under part 1's route (registered 8.2 as part 1 computed it) | Comparable with part 1's withheld rates; but it repeats the scoring the addendum replaced |

Part 2a: the follow-up does not change part 2a's method. Part 2a runs SS
as registered; whether part 2a also reports MS5 beside it (a secondary,
labelled) is the owner's decision after this follow-up's results, not
part of this registration. Recommended: decide after step 5.

**Chosen: 9a; part 2a's use of MS5 decided only after the results of
this Issue** (owner, Issue #647 comment 7358910804, 2026-12-02). The recorded data of part 2a is not
looked at.

### O-10. "Identical" for the strict reproducibility check

| Option | Two sessions are identical iff |
|---|---|
| **10a (recommended)** | Every field the registered CI subset compares (`tests/unit/test_discovery_lab_results.py`, as part 1 runs it strictly) is equal | The criterion addendum 14 suspends, so a result can say directly whether a strict check could be restored |
| 10b | The terminal outcome, the decided member, the tie group, the label, the number of readings, and the withheld category are equal | Coarser: what a reader of the results sees |

Both are reported; the registration names the one that answers "strict
check restorable".

**Chosen: 10a** (owner, Issue #647 comment 7358910804, 2026-12-02). Restoring strict platform
reproducibility is a research goal, not an outcome guaranteed
beforehand.

### O-11. Which calibration's T sets the criteria that read T

Two registered criteria read T(F4, F2) beyond the sessions' own
thresholds: control C3's bands (F148 registration 10: the upper band
D_truth(N, k) >= lambda_up, lambda_up from T(F4, F2); the lower band
D_truth(N, k) < T(F4, F2)/2), which decide the criterion of each of C3's
12 couplings; and comparison (b) (registration 11), whose couplings are
named 0.5 T, 1.5 T, and 4 T, whose correct outcome at 0.5 T includes
"inconclusive within the budget, F2 suffices", and whose 1.5 T coupling
carries the hypothesis. Under F.3 each method has its own calibration,
so under MS5 two values of T(F4, F2) exist. Without a choice made now,
the bands of C3 under MS5 (and with them the criterion at k = 0.0064)
would be settled after the results are seen.

| Option | The T that sets C3's bands and band membership, and names the couplings of (b) | For | Against |
|---|---|---|---|
| **11a (recommended)** | The registered calibration of part 1 for both methods: lambda_up and T/2 from part 1's T(F4, F2), so each of C3's 12 couplings is in the same band, with the same criterion, under SS and MS5; "0.5 T", "1.5 T", "4 T" are the names of the registered couplings of 8a, and the 0.5 T coupling has its widened correct outcome under both methods. Beside them, reported and not used: MS5's T(F4, F2), lambda_up, and T/2, the band of each coupling under them, the C3 criterion evaluated under those bands, and the multiples of MS5's T at which the three registered couplings lie | One criterion per coupling for both methods, so a difference in C3 is a difference in outcomes, not in what is required; consistent with 8a (one truth per coupling); the criterion at k = 0.0064 is the one part 1 failed (38 of 40) | Under MS5 the sessions decide with MS5's thresholds while the bands come from SS's T; if MS5's T is larger, a coupling in the upper band may require a decision MS5's own threshold makes harder |
| 11b | Each method its own calibration: under MS5, lambda_up and T/2 from MS5's T(F4, F2), each coupling's band and criterion from those; (b)'s couplings keep the names of 8a (their truths are fixed), and the 0.5 T outcome rule goes with the registered coupling. Beside them, the bands under the registered T | Literal application of registration 10 to each method's calibration | The criterion at k = 0.0064 under MS5 is known only after MS5's calibration is computed; a coupling can change band between methods, so C3's results of SS and MS5 compare different requirements |

Under either option the choice applies to every criterion of F.5 that
reads T (C3's bands and (b)'s couplings, outcomes, and the hypothesis at
1.5 T; no other registered control or comparison reads T outside the
sessions' thresholds) and to F.8's secondary. Under 8b (each method its
own bisection) the names of (b)'s couplings follow each method's own T by
construction, and O-11 settles C3's bands alone.

**Chosen: 11a** (owner, Issue #647 comment 7358910804, 2026-12-02). Precisions: the original T for the
common control criteria and the band membership of C3; the original
couplings and the labels 0.5 T, 1.5 T, and 4 T kept; the criteria and
band membership under MS5's own calibration reported beside them as
additional diagnostics; fixed consistently for every criterion that uses
T (F.5).

## Cost

Not measured; an estimate from part 1's times. Under SS one seed set
costs about 1,400 s (controls 976 s, comparison 422 s). MS5 refines five
starts instead of one; the grid evaluation is shared. If the
refinements dominated, MS5 would cost at most five times SS: about
7,000 s per seed set, and its calibration at most 2,400 s. The registered
runs (F.10): SS on the new seeds (about 1,400 s); MS5 calibration (at
most 2,400 s); the same-data refits (below 600 s); MS5 on seeds 1 to 40
and on the new seeds (at most 14,000 s); the 7a diagnostic (minutes).
Total on the Mac at most about 5 hours, one heavy computation at a time,
in line with the Issue's 3 to 5 hours; 3b adds about 1.5 hours. The
processor-environment runs run on GitHub runners in parallel with
nothing on the Mac. The measured times are reported.

## What is not established, and is not promised

- That the start grid is the mechanism of either negative result.
- That MS5 removes the platform dependence: the archive's readings above
  suggest most platform divergences are flat valleys at equal chi^2,
  which MS5 does not by itself address.
- That C3 would pass or the hypothesis be supported under MS5 (in part 1,
  2 of C3's 8 failures at k = 0.0064 have F4 accepted and F2 not
  rejected; S3 missed the minimum in 16 sessions, S1 in 6, which may also
  come from the adaptive choice).
- What causes the 38 adaptive-choice divergences (O-7's diagnostic).
- That a supported primary is an effect of the fit alone: MS5's sessions
  use MS5's own thresholds (F.3), so the primary tests the MS5 fit with its
  own calibration (F.6); F.7 shows the fit's effect on the same data,
  including the S1 outcomes of both methods under the original
  calibration, as diagnostics.
- That a non-significant primary shows that multi-start does not help
  (F.6).

## Part F: the follow-up's registration (draft, not frozen)

The text between the two markers is the follow-up's registration. It is a
draft with the owner's choices of 2026-12-02 and the repairs of review
rounds 2 and 3 (the owner's decisions of 2026-12-03) written in; it
holds no placeholder and is not yet frozen (a later review round may
still change it, and then its digest is recomputed).
It is frozen when this plan is on `main` after the owner merges that pull
request, and its sha256 is recorded after the end marker. Step 4 copies
it byte for byte into products/discovery-lab/registration-647.md
*(new, step 4)*, and a test compares the copy's sha256 with the digest.

<!-- registration-647:begin -->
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
<!-- registration-647:end -->

Registration digest (sha256 of the bytes from the line after the begin
marker to the line before the end marker, both included, with their final
newline): `e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd` (computed on 2026-12-03 after review round 3 of the plan;
any edit between the markers before the freeze requires a new digest on
this line). It replaces the earlier digest
`ea1ab841379fe2eb3e59978de2e1d9c474aa524a393eaf43fe1a3949e95e5375`
(computed after review round 2, never merged), because the owner's
decision of 2026-12-03 on review round 3 (option A) repaired two places
of the text: F.7 (each distinct set of S1 readings counted once, 15 per
seed, not comparable with F.6's X_s and Y_s) and F.9 (iii) (the
thresholds of classes (a) and (b) in the form of F.1's tie rule, and the
classification stated as descriptive). Recompute it with
`awk '/^<!-- registration-647:begin -->$/{f=1;next}/^<!-- registration-647:end -->$/{f=0}f' .agents/plans/647-multi-start.md | shasum -a 256`.

## The tests of step 4 (planned)

- The registration's copy equals the digest; the markers hold no
  placeholder.
- SS by default: every route (sessions, calibration, controls,
  comparison, the CI subset) computes part 1's bytes; MS5 only by name.
- MS5 on constructed cases: a two-minimum objective where the best grid
  point leads to the higher minimum and another of the five to the lower
  (MS5 finds the lower, SS not); fewer than five finite grid points; the
  tie rule (a winner by 1e-9 tolerance against the exact comparison, and
  no chaining: three ends spaced just under the tolerance apart, of which
  only those within it of chi^2_min are tied); a
  non-finite refinement never wins while another is finite; no finite
  refinement (a regression test: the fit is the first start's refinement
  with converged False, equal to SS's fit); no finite grid point (SS's start alone, equal to SS's
  fit); the winning refinement's J, covariance,
  and convergence carried; one-parameter members use the whole grid.
- The order of the five starts (by sum of squares, the lexicographic order
  on equal sums).
- The different-minima report of O-6 on a constructed straight valley:
  two ends at the same level are counted by the Euclidean distance while
  their Mahalanobis distance (reported as context) is near 0; the
  grouping of chi^2 levels anchored to each level's lowest end, not
  chained.
- The primary test through `rule.sign_test`, with the counts per seed
  (better, worse, equal), the effect size with its seed-level bootstrap
  interval (F.6's single call rng.integers(0, 40, size=(10000, 40)) under
  default_rng(647) and numpy's linear quantile, compared with an
  independent computation of the same definition), and the
  Clopper-Pearson interval, each on a constructed table of X_s and Y_s;
  a table with no discordant seed gives p = 1 and the share and its
  interval "not defined, no discordant seed".
- The S1 outcomes of F.7 under both methods with the original calibration
  computed from the refits, equal to an S1 session run directly on a
  small case; the per-seed counts take each distinct set of S1 readings
  once (15 per seed: comparison (b)'s three strategy runs at one
  coupling counted once).
- F.9 (iii)'s classes on constructed values of D: the threshold
  1e-6 max(1, D) at D = 0, just below, and just above it.
- The digests of part 1's eight files unchanged
  (`tests/unit/test_discovery_lab_evaluability.py` checks the
  registration, the three addenda, and the three results files, and that
  the manifest names the results' digests; extended to the manifest's own
  SHA-256).
- `minimum_misfit` unchanged (O-7 7a).

## Open questions for the owner

**All answered by the owner on 2026-12-02 (Issue #647, comment
7358910804): every recommendation below was chosen, with the precisions
recorded under each option above.** Kept as the record:

1. **O-1** the paired test and its level [1a: sign test per seed, one-sided, 0.05, new seeds].
2. **O-2** the runs of the primary [2a: the 21 F4-truth runs].
3. **O-3** the new seeds [3a: 41 to 80, C5 1201 to 1400].
4. **O-4** the processor environments [4a: Mac plus three GitHub runner groups].
5. **O-5** the tie rule in practice [5b: 1e-9 max(1, chi^2_min), earliest start].
6. **O-6** "different minima" [6b: chi^2 levels and same-level other points by Euclidean distance].
7. **O-7** multi-start in the discriminability measure [7a: fits only, a registered diagnostic of the 38 sessions].
8. **O-8** the couplings of (b) [8a: the registered couplings for both].
9. **O-9** the withheld route [9a: the addendum to registration 8.2 for both]; part 2a's use of MS5 decided after step 5.
10. **O-10** "identical" [10a: the fields of the strict CI subset].
11. **O-11** the T of C3's bands and of the names of (b)'s couplings
    [11a: the registered T(F4, F2) for both methods, MS5's beside it].

Still open, of form only and blocking nothing before the freeze: whether
steps 4 and 5 are one pull request or two (recommended: two, the code
before any computation).

## Discoveries during the work

### Step 1 (2026-12-02)

- The archive's own classification read on the arm64 diagnostic: 121
  sessions differ from the Mac (the report gives 1,759 identical, 121
  differing, consistent), 120 of them first at a refinement of F4 (39 of
  those after the sixth reading), one at an adaptive choice (S2). The
  report gave the first-divergence classes for x86-64 only.
- Every first divergence at a refinement started from the same grid
  point on both platforms; the start-grid evaluation was never the first
  divergence. The order of MS5's five starts is therefore expected to be
  as stable as SS's one start, which the follow-up measures (F.7's rank of
  the winner, F.9's start-choice class).

### The owner's choices worked in (2026-12-02)

- Every `[O-n: ...]` placeholder replaced (F.1, F.4 to F.7, F.9); no
  registered value of the recommendations changed. Added by the
  precisions: the seed-level effect size and its intervals and the
  "no evidence of no effect" sentence (F.6); no seed extension (F.4); the
  anchored, unchained tie and level grouping (F.1, F.7); the S1 outcomes
  under the original calibration from the refits (F.7); the stopping
  rules split into (A) the identity check, stopping the follow-up, and
  (B) MS5's calibration, stopping the steps that depend on it, with
  negative results kept (F.10); strict reproducibility named a research
  goal (F.9 ii).
- The registered choice of the effect size (the mean of X_s - Y_s with a
  seed-level percentile bootstrap, 10,000 resamples, default_rng(647))
  and of the exact interval of the share is this session's reading of
  the owner's "an effect size and an uncertainty interval that accounts
  for the grouping per seed"; review round 2 can question it before the
  freeze. Neither enters the decision.

### Review round 2 worked in (2026-12-03, the owner's option A)

- MIN1 (F.9 iii, O-7): the 38 sessions are named by a rule checkable
  from the archive (the archive's `compare_diag.py --list`, Mac file
  against the x86-64 default file, each with its SHA-256), identified
  under SS. Re-read on 2026-12-03 from the archived files (copied to the
  session's scratch directory; nothing computed beyond the script's
  listing): 38 sessions, all S3, 30 in C3, 7 in comparison (b), 1 in
  C7a, k = 7 in 37 and 8 in 1, matching the report. All 38 lie in the
  F4-truth runs and C7a, so they are within the sessions (ii) reruns; the
  registration nevertheless takes each one's readings from the two
  archived files, so the diagnosis needs no new campaign and does not
  depend on whether (ii)'s runner reproduces the divergence. Not
  reached: "not examined", nothing replaces it.
- S1 (F.6): the share and its interval "not defined, no discordant
  seed" (p = 1 by `rule.sign_test`); the bootstrap fixed exactly (the
  generator, the single draw call, the number, numpy's linear quantile,
  the seed order); the Clopper-Pearson call named; the counts listed
  once.
- The digest recorded after the end marker.

### Review round 3 worked in (2026-12-03, the owner's option A)

- S1 (F.7): in the per-seed counts of "outside the family" of the
  same-data diagnostic each distinct set of S1 readings counts once.
  The number 15 was checked against the registration of F148: C3 runs
  at 12 couplings (registration 10, under S3, its S1 readings one set
  each); comparison (b) runs S1, S2, and S3 at three couplings paired by
  the noise seed (registration 11), so its three strategy runs at one
  coupling share one set of S1 readings; the couplings of (b)
  (0.0042, 0.0055, 0.0070) are none of C3's twelve log-spaced values
  (the nearest are 0.0047 and 0.0064), so no set of (b) repeats one of
  C3. 12 + 3 = 15 distinct sets among the 21 F4-truth runs; C7a and C2a
  are not F4-truth runs and are not in these counts. The text states
  that the counts are not comparable with F.6's X_s and Y_s.
- S2 (F.9 iii): class (a) is a difference above 1e-6 max(1, D), with D
  the smaller of the two environments' values, so it is defined at
  D = 0; the same form replaces "1e-6 relative" in class (b), which had
  the same undefined case (what must follow from the repair), and (b)'s
  "two largest D" now says "on either environment", the reading the
  earlier text left implicit. The text states that the classification
  is descriptive and that differences of the fitted parameters between
  the environments can contribute to class (a).
- The digest recomputed and recorded with the earlier one and the
  reason. Nothing computed; only this file changed.

### Step 4 (2026-12-03, the code and the tests)

- **The registration's copy.** products/discovery-lab/registration-647.md
  is the byte copy of the text between the markers;
  `registration.FOLLOWUP_647_DIGEST` and the test
  `tests/unit/test_discovery_lab_followup.py` check it against the digest
  and against this plan. The plan's text between the markers is
  unchanged.
- **The fit.** `identify.fit` keeps SS as the default (`method="SS"`); its
  problem set-up and its one refinement are factored into `_problem` and
  `_refine` with the same operations in the same order, and the registered
  CI subset (`tests/unit/test_discovery_lab_results.py`, 51 tests) still
  recomputes part 1 as before. MS5 is `identify.multi_start` (every
  refinement kept, `refinements[0]` is SS's fit), reached by
  `fit(method="MS5")`; `start_order` and `winner` are F.1's order of the
  starts and its tie rule. The registered constants of the follow-up are in
  `registration.py`.
- **A detail found:** SS's `converged` is a NumPy bool when the optimiser
  succeeds (`bool(success) and np.all(...)`); it is left as it is (part 1's
  route). MS5's case of no finite refinement sets it to Python `False`;
  the two are equal by value.
- **The minimisation of registration 6** (`identify.minimum_misfit`) is
  not changed (O-7, 7a). The five-start minimisation of F.9 (iii) is a
  separate function, `identify.minimum_misfit_multi_start`; `rule.misfit`
  and `rule.discriminability` take it through an optional `minimiser`
  whose default is the registered one, and `rule.Decision.larger_only`
  records the nested pair's larger member, so that F.9 (iii) can recompute
  every design's D at the same look. A test shows a session under MS5
  never calls the five-start minimisation.
- **The routes.** `session.run_session`, `calibrate` (its own file, which
  names its method and the follow-up's digest; a file of the other method
  is refused), `controls.run` (`bands`: the calibration whose T(F4, F2)
  sets C3's bands, 11a; the bands under the sessions' own T reported
  beside them), and `compare.run` (`fixed_couplings`: part 1's couplings,
  8a; the own bisection reported as `own_couplings`) take `method`. Under
  SS every record is part 1's; under MS5 the run record's configuration
  also holds the method and the follow-up's digest.
- **The reports** (`followup.py`): `levels` and `minima` (F.7, 6b),
  `primary` and `bootstrap_interval` (F.6), `s1_measurements`, `replay`,
  `outside_per_seed`, and `distinct_sets` (F.7; 15 distinct sets among the
  21 F4-truth runs, checked from the registered runs), and
  `divergence_class` (F.9 iii). They decide nothing `rule` decides.
- **Not in step 4, for step 5:** the orchestration of F.10 (a command
  line that writes the follow-up's results files under
  products/discovery-lab/results/followup-647/ *(new, step 5)* with their
  manifest, the per-fit timing of F.7, and the analysis branch with the
  runner workflow of F.9 ii and iii). It calls the code above and changes
  no rule; it is written before the first registered computation.

### Step 5a (2026-12-03, the review points and the orchestration; code only)

Nothing registered is computed: no MS5 calibration, no session of seeds 1
to 80 under the registered configuration, no file under
products/discovery-lab/results/followup-647/ *(new, step 5b)*, no run on
another processor environment. The registration between its markers is
unchanged.

- **MIN1 (Issue #660).** `controls.run` and `compare.run` refuse a
  `calibration` whose `calibrate.method_of` is not the sessions' `method`
  (`controls.refuse_another_method`), before anything is written; `bands`
  and `fixed_couplings` stay exempt (O-11, O-8). Under SS with part 1's
  calibration nothing changes. The step-4 test that ran MS5 sessions with
  part 1's calibration now gives MS5's own file.
- **S1 of round 1: the per-fit records of full sessions.** Chosen: a
  returned record that only the follow-up's routes read.
  `session.run_session(..., log_fits=None)` keeps, by default under MS5
  only, one record per fit at every look in `SessionResult.fit_log`
  (`session.logged_fit`): member, chi^2, the fitted coordinates,
  convergence, the grid index of the start, the wall-clock seconds of the
  fit (grid included), and under MS5 chi^2 of SS's refinement, the rank,
  the tie flag, and the chi^2 levels (`followup.minima`). Reason: the fit
  is the same call (`identify.multi_start(...).fit` is what
  `fit(method="MS5")` returns), and the record is in no summary, no ledger,
  no configuration digest, and no decision, so part 1's route and its
  records stay byte-identical (tests: an SS session keeps part 1's
  registered fields and logs nothing; with `log_fits=True` its summary,
  looks, and configuration digest are unchanged). Under SS with
  `log_fits=True` (F.9 ii) the start index is computed after the timing by
  `identify.start_index`, the same grid choice. `controls.run` and
  `compare.run` take `on_session` (the orchestration writes the records to
  `fits-ms5-<label>.jsonl.gz`), `evaluability` (9a), and `header` (code,
  platform, seeds); `compare.run` takes `keys` (tests). Each default is
  part 1's. The total computing time per run and method is the entries'
  `seconds`, as in part 1.
- **The orchestration of F.10**, `followup_runs.py` and the command
  `python -m pbc.products.discovery_lab followup PART`. The parts in
  F.10's order: (3) `calibration`; (4) `identity`; (5)
  `same-data-exploratory`, `same-data-confirmatory`; (6)
  `runs-ss-confirmatory`, `runs-ms5-exploratory`, `runs-ms5-confirmatory`;
  (7) `primary`; (8) `secondary`; (9) `environment` and `divergence` on
  the recording platform, then `environments` and `divergences` with the
  runners' files. A part runs only when every earlier part is recorded in
  the manifest (completed, failed, or stopped); a recorded part is refused;
  a results file is never overwritten; the command line knows only the
  registered configuration (a test configuration may not write the
  registered directory). A part computes in `results/followup-647/.work/
  <part>/` and its files are moved into the results directory when it
  ends; the sessions' parts resume after an interruption (the entries
  already written are not run again; the sessions are deterministic, so a
  resumed part computes what an uninterrupted one would). A failure is
  recorded with its error as the part's result and the next part runs;
  (A) a failed identity check makes every later part refuse; (B) a failed
  or unusable MS5 calibration (ends without every planned calibration, or
  a T not finite) records the parts that need it (`runs-ms5-*`, `primary`,
  `secondary`) as stopped, and the third outcome of F.7 and the MS5 half
  of F.9 (ii) as stopped inside their parts. Part 1's eight files are
  checked against their registered SHA-256 before every part (a part
  refuses to start otherwise) and recorded before and after (criterion
  2). The manifest, `manifest.yaml`, records the registration's digest and
  part 1's, and per part its status, reason or error, seconds, code
  identity, commit, platform, seeds, files, and part 1's digests; per file
  its SHA-256, size, and part. The platform record is the form of part
  1's platform analysis (its env.py: Python, machine, processor, NumPy and
  SciPy with their build configuration, threads, thread pools, processor
  features); the files carry a summary of it. A runner job calls
  `followup environment --out DIR --runner RUNNER --attempt N` or
  `followup divergence --archive DIR --readings x86 --out DIR --runner
  linux-x86-64 --attempt N`: it writes only to that empty directory,
  records its platform and its group, and records nothing in the manifest.
  The runner workflow and the analysis branch are step 5b's (the
  supervisor's).
- **Interpretations for the review** (where the registration's words leave
  a detail open; none changes a rule or a threshold):
  1. 9a: every session of the follow-up evaluates the withheld settings
     by the addendum to registration 8.2, the identity check's included
     (its compared fields do not read the withheld evaluation). In F.9
     (ii) the CI subset runs as registration 14 defines it, under part
     1's withheld route; the sessions of the F4-truth runs and C7a on
     seeds 1 to 40 under 9a.
  2. F.9 (i): C5 has no terminal outcome; its coverage per trial is
     compared and reported in `identity.json`, deciding nothing.
  3. F.9 (ii), the class of a first divergence, in the way of the
     archive's compare_diag.py (walking the fits in time): "adaptive
     choice", "start choice" (its "start-grid point"; under MS5 the
     winning start's grid index), "refinement" (chi^2 or a fitted
     coordinate more than 1e-6 relative apart, the script's gap),
     "threshold" (its "decision rule at equal fits"), and, reported when
     they occur, "structure", "withheld evaluation", "none found". The
     calibration subset counts as equal by the CI test's own tolerance
     (relative 1e-7, absolute 1e-6). A runner's group: Linux arm64; Linux
     x86-64 on an AMD EPYC 7763; Linux x86-64 with AVX512F on another
     processor; per group the first job that reached it within six
     attempts of its runner (see 8).
  4. F.9 (iii): the setting the look would choose is S3's (the
     maximising design's setting, or S1's next unmeasured setting where
     the rule says so); "reproduced" compares it with the archived k-th
     setting by the settings' keys. The part on the recording platform is
     recorded "failed" when the script lists another number than the 38.
  5. F.10 (B) names "the secondary (8)" as a whole: it is stopped
     entirely, its SS half included.
  6. (Review 01, M1.) F.6's X_s and Y_s count exactly the 21 F4-truth
     runs on every seed of the label: a label of the primary, and a
     method and seed set of the secondary (every control, U1, every
     comparison run on every seed, and the hypothesis), is computed only
     when the runs part it reads is recorded as completed and its files
     are complete; otherwise it is recorded as not computed, with the
     reasons, and the part as failed (a registered quantity not computed,
     F.12). The same holds for `environments` and `divergences`, which
     read the recording platform's parts.
  7. (Review 01, M2.) F.10's per-file record: every results file holds
     the registration's digest, the code identity, the digests of the
     calibrations the part computes with (`calibration_digests`, keyed by
     file: part 1's `calibration.json` always, MS5's when the part uses it
     and it is usable; empty for MS5's calibration file itself, whose
     digest the manifest records), the platform, and the seeds (the
     configuration). A `.jsonl.gz` file holds this record in its first
     line, `{"header": ...}`; `platform.json` under `header`. The manifest
     records the calibrations' digests per part.
  8. (Review 01, MIN1.) F.9 (ii)'s attempts: a job cannot choose between
     the two x86-64 groups, so the attempts are counted per runner (x86-64
     or arm64), not per landed group. A runner job names its runner and
     its attempt, 1 to 6 (`--runner`, `--attempt`, recorded in its files);
     a job's attempt is the larger of its number and its place among its
     runner's jobs, so a missing or repeated number hides no attempt. A
     group is reached by the first job of its runner that lands in it
     within six attempts; a later job, or one without a runner and
     attempt, is rejected and listed. F.9 (iii) takes its x86-64 AVX-512
     job by the same rule.
- **Tests** (`tests/unit/test_discovery_lab_followup_runs.py`, 20): the
  method refusals in both routes and both directions, with the exempt
  `bands` and `fixed_couplings`; the SS and MS5 per-fit records; the order,
  the no-repeat and no-overwrite rules, a recorded failure, F.10 (A) and
  (B), a changed file of part 1 or of the registration, the registered
  directory refused to a test configuration, the runner directory, the
  command line without a seed option; the runner groups, the archive's
  list, the classes of a first divergence; and every part on one small
  case (C2a and comparison (a), seed 1 and 41, the MS5 calibration and the
  calibration subset stood in for by part 1's values, a stand-in archive
  with one C7a session).
- **Timing** (an estimate from the tests' small cases only, not a
  measurement of the registered computation): one C7a session under SS
  takes about 2 s on the recording platform, one C2a session 0.05 s; the
  whole small case of every part takes about 12 s.
- **Open for step 5b (the owner):** ADR 022 decision 8 as amended on
  2026-11-30 and the committed-artifact check
  (`tests/support/lesson_checks.py`, `_registered_results`) admit committed
  results only directly in `products/<product>/results/registered/`, at
  most 2 MiB per file and 8 MiB in all (part 1 holds 1.3 MB), and the
  repository's .gitignore ignores the rest of `results/`. The follow-up's
  files under `results/followup-647/` would be reported, and their size
  exceeds those limits (an estimate: the per-fit records of F.7 alone are
  some 28,000 rows per seed set, several MB compressed). Committing them
  needs the owner's decision: an amendment of ADR 022 decision 8 and of the
  check for a second registered location and its budget, or another
  place for the bulky per-fit records (an archive with a DOI, as for the
  platform analysis). The orchestration takes the directory as
  `--results` and changes nothing of this.

### Before step 5b (2026-12-04, the archive, the DOI, the limits; code only)

Nothing registered is computed: no MS5 calibration, no session of seeds 1
to 80 under the registered configuration, no file under
products/discovery-lab/results/followup-647/ *(new, step 5b)*, no run on
another processor environment, no upload. The registration between its
markers, ADR 022, the committed-artifact check, and the dataset budget are
unchanged.

- **The archive directory (the owner's option 2).** `run_part` moves the
  per-fit and per-reading row files to `<results>/archive/`, which the
  repository's .gitignore already ignores (a subdirectory of a follow-up
  location). Which files: `followup_runs.ARCHIVED_KINDS`, a fixed list by
  kind (`fits-<tag>.jsonl.gz`, `same-data-<label>-fits.jsonl.gz`,
  `<name>-environment.jsonl.gz`), never by size or result; every other
  file stays beside the manifest. The manifest names an archived file with
  its SHA-256, size, part, and `archived: null`; `Context.earlier` reads
  an archived kind from the archive directory (the `environments` part
  reads the recording platform's rows there). The manifest gets a
  descriptive field `archive`.
- **The DOI.** `followup record-doi --doi DOI` (`record_doi`) writes the
  DOI into the `archived` field of every archived entry and changes no
  other field; it refuses a DOI in another form than the check's, a part
  that can still run (`remaining_parts`: not recorded and not stopped by
  F.10 A), a manifest without archived files, a DOI recorded already (no
  second DOI), and an archived file missing or differing in size or
  SHA-256 from the manifest. Before the DOI the manifest is not
  committable: the check reports `archived is not a DOI` (the README's run
  order says so).
- **The limits.** `commit_limits` (also `followup limits`, exit 1 above a
  limit) sums every file meant for commit: the follow-up's files beside
  its manifest that are not archived, and every other results location of
  every product under the root (part 1's `results/registered/` included),
  as the check sums them (no manifest counted), against 2 MiB per file and
  8 MiB in all (`FILE_LIMIT`, `TOTAL_LIMIT`, equal to the check's numbers,
  a test). Every part's manifest entry records `limits` (the total,
  whether within, the files above); a part above a limit stops every later
  part (`RULE_LIMITS`), and nothing is moved, split, or dropped.
- **Issue #664: the manifest against the check, field by field** (the
  writer is `followup_runs.load_manifest` and `run_part`; the check is
  `_FOLLOWUP_MANIFEST_FIELDS` and `_manifest_problems` in
  `tests/support/lesson_checks.py`; ADR 022 decision 8, the amendment of
  2026-12-03):
  - `registration`: written (the follow-up's digest, a SHA-256); required
    and checked as a SHA-256. Agrees.
  - `provenance`: written (a sentence); required non-empty. Agrees.
  - `files`: written as a mapping of bare file names to `sha256`, `bytes`,
    `part`; required a mapping, each with a SHA-256 and no `/`. Agrees.
  - `parts`: written as a list of mappings, each with `code` (the package
    digest of `session._code_identity`, a string) and `commit` beside it,
    also for a stopped or failed part; required a list whose every entry
    has a non-empty `code`. Agrees; the ADR's "each part with its code
    identity" holds.
  - `archived` entries: written with `sha256`, `bytes` (> 0, a gzip file
    is never empty), and `archived` null until `record-doi`; the check
    requires a DOI of the form `https://doi.org/10.<4 to 9 digits>/...`
    and an integer size. Agrees after the DOI; before it the manifest is
    reported, as intended. `record-doi` uses the check's DOI pattern.
  - Fields the writer adds that the check does not read: `experiment`,
    `registration_file`, `part1_registration`, `archive`, and per part its
    status, timing, platform, seeds, calibration digests, part 1's digests,
    and limits. The check ignores them.
  - The ADR says a file "too large to commit, such as the per-fit records"
    is archived; the writer archives by kind (the owner's rule of
    2026-12-04), and the per-fit records are exactly those kinds. No
    conflict.
  - The integration fixture `followup_manifest` had `code` as a mapping,
    no `bytes`, and a stale `registration_file`; it now has the writer's
    shape (the part's other records left out, which the check does not
    read). No change on the check's or the ADR's side is needed. A unit
    test runs `_registered_results` on the manifest the small case wrote:
    reported before the DOI, clean after it.
- **S1 of review round 2 of step 5a.** The small case runs C2a, C3 at
  k = 0.00639297, and (b) 1.5 T under S1 to S3, so that the primary and
  the secondary are computed from files the orchestration wrote; the test
  asserts both parts `completed`, the primary's counts against the runs
  parts' files (and part 1's for X_s on the exploratory seed), and the
  secondary's C3, hypothesis, and controls for each method and seed set.
  It runs once per module (a fixture) for the DOI, check, and limits tests;
  the file's 23 tests take about 55 s on the recording platform, as before.

### The compressed session files (2026-12-04, the owner's option 1; code only)

Step 5b stopped at the limits after `identity` (Issue #647, comment of
2026-12-04): its session files `controls-identity-ss.json` (2,784,226
bytes) and `comparison-identity-ss.json` (2,142,533 bytes) are above 2 MiB.
Nothing registered is computed in this pull request, and the results
worktree is not touched; the registration between its markers, the fit, the
rule, the calibration, the seeds, part 1's files, the limits, ADR 022, and
the committed-artifact check are unchanged.

- **The kinds (by kind, never by size or result).**
  `followup_runs.COMPRESSED_KINDS`: `controls-<tag>.json` and
  `comparison-<tag>.json`, the session files of the identity part and the
  three runs parts, committed as `<name>.gz`. The scaled estimate of every
  other kind, from the sizes the small case of
  `tests/unit/test_discovery_lab_followup_runs.py` writes (one seed per
  label, three runs) scaled to the registered seeds and runs:
  `same-data-<label>.json` about 0.4 MB (about 540 bytes per session, 17
  runs times 40 seeds, plus about 30 kB of summaries); `divergence-mac.json`
  and `divergence-x86.json` about 0.14 MB each (38 sessions of about 3.7
  kB); `secondary.json` some tens of kB (its controls per method);
  `primary.json`, `environments.json`, `divergences.json`, the platform
  files a few kB; `calibration-ms5.json` the size of part 1's
  `calibration.json` (149,630 bytes); `identity.json` small (its
  differences; at most about 0.7 MB if all 1,680 sessions differed). None
  comes near 2 MiB, so every other kind stays plain JSON. The total with
  part 1's 1.3 MB and eight compressed session files (about 30 to 50 kB
  each by the gzip -9 measurement of the identity part's two) stays near
  3 MB of the 8 MiB.
- **The stream.** `compress`: gzip with no file name, modification time 0,
  level 9 (`GZIP_LEVEL`), so the same content gives the same file (with the
  same zlib); `write_compressed` refuses an existing file and checks that
  the file decompresses to exactly the writer's bytes. `run_part` writes a
  compressed kind this way when it moves the part's files, and the
  manifest entry holds `sha256` and `bytes` of the committed file (as the
  check requires) and `content_sha256` and `content_bytes` of the content;
  the part's `files` list names the committed files. The manifest's new
  descriptive field `compressed` states this (`COMPRESSED_STATEMENT`).
- **The readers.** `Context.load` reads a compressed kind through
  `located` (`<name>.gz`) and `read_json`; the primary and the secondary
  read the runs parts' files this way. The environment parts and the runner
  jobs read only the calibrations and the row files, none of a compressed
  kind. `commit_limits` and `followup limits` count the files on disk, the
  compressed ones.
- **The conversion.** `followup compress` (`compress_files`): for each
  plain file of a compressed kind beside the manifest, it checks the file
  against the manifest's SHA-256 and size, writes `<name>.gz`, checks the
  decompression, renames the entry to the committed file with its SHA-256
  and size, the plain file's moved to `content_sha256` and
  `content_bytes`, its part kept, records the conversion under
  `conversions` (the files, when, the code identity, the commit, a
  statement), writes the manifest, and only then removes the plain files.
  It refuses with nothing changed: no manifest, no plain file to convert, a
  file not named or differing from its entry, a compressed file that exists
  already. The parts' own records, with the identity part's limits reading,
  stay as written.
- **The stop lifted by the state only.** `limits_stop`: a part recorded
  above a limit stops every later part until a recorded conversion exists
  for every file in its `above` and `commit_limits` is within both limits
  at that moment; `in_order` asks it before every part (also a runner
  job's). No option overrides it.
- **The check.** ADR 022 decision 8 admits a file beside the manifest
  named with the SHA-256 of the committed file; a `.json.gz` there is such
  a file, and the check skips the stored-output rule inside a results
  location. No change to the ADR or the check. The test of Issue #664 now
  runs the check on a manifest with compressed files and shows a changed
  compressed file reported by its SHA-256.
- **Tests.** The small case asserts the eight compressed files, their
  entries, and that each is the deterministic gzip of its content, and
  reads the session files through `located`; new tests: the kinds as a
  fixed list, the stream's determinism and exactness, and the conversion
  on the stopped state (refusals that change nothing, the command line,
  the entry and the conversion record, no other field changed, still
  stopped while the total is above, the next part running once the state
  holds, the limits counting the compressed file). Three existing reads
  of the small case changed from the plain file to `located`, so the
  change is Level 3 by the trigger of a changed test assertion.

### Step 5b (2026-12-04 and 2026-12-05, the registered computations)

The supervisor ran the parts with `followup PART` in the registered order
on the recording platform (macOS 15.7.7, arm64). Every part completed
once; none was repeated, adjusted, or left out. The results are reported
here as computed; the report of step 6 reads them from the committed
files.

- **Two code identities.** `calibration` and `identity` ran before pull
  request 668 and record the code identity
  `d9a24c62c9be58064e4853aed0e423f6a793cef2fd52e40ac1f9aea97b24b135`; the
  eleven parts after it record
  `5109db21b78bf450ca8c714166391ce050bb188a3b50e36caa3407d467a448f5`.
  Each file holds its own. Pull request 668 changed how session files are
  written (compressed), the readers, and the limits stop; the identity
  part's two session files were converted by `followup compress`, which
  the manifest records with the content's SHA-256 and size.
- **Identity.** 1,680 sessions under SS, 0 differences from part 1.
- **Primary** (one-sided paired sign test, p <= 0.05). Confirmatory seeds
  41 to 80: 25 better, 9 worse, 6 ties, "outside the family" 120 under SS
  and 80 under MS5, p = 0.0045, supported. Exploratory seeds 1 to 40: 20
  better, 15 worse, 5 ties, 88 and 72, p = 0.25, not supported.
- **Secondary.** Controls passed: SS confirmatory 23 of 24, MS5
  confirmatory 20 of 24, MS5 exploratory 21 of 24. C3 at k = 0.0064 is
  passed in none of the three (31, 31, and 26 of 40; 38 needed). Under MS5
  C3 also fails at k = 0.0087, 0.0119, and (confirmatory only) 0.0162. The
  cost hypothesis (S3 against S1 at 1.5 T) is not supported in any of the
  three (p = 0.999, 0.066, 0.155).
- **Environments** (966 sessions per method against the recording
  platform). Strictly identical under SS and under MS5: Linux x86-64 with
  AVX-512 875 and 621; Linux x86-64 EPYC 7763 877 and 639; Linux arm64 867
  and 627. The strict check is restorable under neither method; the
  calibration subset is equal on every platform.
- **The runners.** The jobs ran on GitHub-hosted runners from the branch
  analysis/647-runners (never merged; workflow runs 47437471667 and
  47450326780). Of the six x86-64 attempts, 1 to 3 and 6 landed on AVX-512
  machines and 4 and 5 on EPYC 7763; the first job of each group is used,
  as registered; no attempt was rejected.
- **Divergences.** All 38 archived sessions are class (b); (a) 0, (c) 0.
- **The limits.** `followup limits`: within, 3,339,422 bytes of the 8 MiB
  in total, no file above 2 MiB.
- **The archive.** The eight row files (40 MB) are published by the owner
  at https://doi.org/10.5281/zenodo.24854562 with a README and a checksum
  file. The supervisor downloaded the published files and found each
  byte-identical to the local one before `followup record-doi` recorded
  the DOI in the manifest.

### Step 6: what the report must explain (review round 01 of step 5b, findings S1 and S2)

The report of step 6 reads the committed files as they are; no file is
changed for these points. Besides every registered quantity, it must
explain two things a reader would otherwise take for errors:

- **SS's threshold for F2|F4 (S1).** In secondary.json,
  `thresholds_side_by_side`, the key `F2|F4|transfer|5f872252fbfdcac5`
  has SS 66,809,070.1 against MS5 17.918. The report states that the SS
  value is the `threshold` of that key in part 1's calibration file,
  products/discovery-lab/results/registered/calibration.json (SHA-256
  `15e6c00804b53eab39b505300fa5c5594871760c49c53628388e26b1bd180799`,
  unchanged), where it is `t_cal`, the larger of `t_seq` (17.918) and
  `t_cal`. It comes from the first null point alone: its `q_j` is
  30,231,398.1 against about 1e-4 for the other two, and its kept Deltas
  (`deltas_null_point_1_first_200`) are all near 3.02e7. Since Delta =
  chi^2_B - chi^2_A with B = F4, the null member that generated the
  data, the fit of F4 in part 1's calibration ended far above that of F2
  at that null point on every kept dataset. (Correction of step 6's
  review, finding M1: the two calibration files also differ in their
  recorded code identity, 28e136ee... against d9a24c62..., and SS's
  calibration was not recomputed under the follow-up's code, so the files
  do not establish that the single-start fit is the cause.) Under MS5 the same null point gives
  `q_j` = -0.213 (calibration-ms5.json), so the MS5 threshold is `t_seq`,
  17.918. The report states these facts from the two files and nothing
  beyond them: no registered analysis establishes the cause, and the
  report names none as established. The page shows the value with this
  account, never bare.
- **Coarse counts below strict counts (S2).** In environments.json the
  count `identical_coarse` is below `identical_strict` for MS5 on all
  three platforms (AVX-512 604 against 621, EPYC 7763 614 against 639,
  arm64 603 against 627) and for SS on EPYC 7763 (871 against 877) and
  arm64 (862 against 867). The two comparisons are not nested:
  `compare_environments` (src/pbc/products/discovery_lab/followup_runs.py)
  compares `strict_fields` (10a) and `coarse_fields` (F.9 (ii), 10b)
  separately, and the coarse fields include fields the strict set does
  not hold: `withheld_category` for every session, and for comparison
  sessions also `decided`, `tie_group`, and `label` (the strict set of a
  comparison is outcome, readings, category, cost, and the addendum 5
  case); for C5 the strict set is the coverage alone. A session can thus
  agree strictly and differ coarsely. The report says so beside the
  counts.

### Step 6 (2026-12-05, the report and the addendum to registration 12)

The owner's task on Issue #647 of 2026-12-05 and the decisions on Issue
#642 of the same date. The implementer session read the committed results
files and part 1's files and computed nothing registered; it read no
recorded data of part 2a and no file of the published datasets.

- **The report** is `products/discovery-lab/followup-647-report.md`, not a
  file under `results/followup-647/`: the committed-artifact check (ADR 022
  decision 8) admits there only the files the manifest names, and the
  manifest is not rewritten. It gives every registered quantity as
  computed (the identity check, MS5's calibration and every T side by
  side, F.7, the primary on both seed sets, the secondary, F.9 ii and
  iii), the two points of the next section, the two code identities, the
  archive's DOI, the empty summary of the part `secondary` (Issue #672),
  the disadvantages of MS5 the owner named, part 1's digests unchanged,
  and what it does not claim. The F2|F4 threshold is named with the facts
  of the two calibration files and no cause.
- **A fact of F.9 (iii) the report states without explaining it.** In all
  38 sessions, `divergence-mac.json` and `divergence-x86.json` record the
  same archived k-th setting, the replay reproduces it on both
  environments, the replayed look takes the next setting by the rule
  `s1-unmeasured`, and the five-start minimisation's design would give
  another setting. What the archive's script classes as the adaptive
  choice at reading k is therefore not visible in these two fields; the
  report says so and examines it no further (the owner's "no explanation
  that the files do not establish"). Put to the owner in the handoff note.
- **The addendum to registration 12** is in the plan of Issue #642 between
  `<!-- addendum-12:begin -->` and `<!-- addendum-12:end -->`, with its
  byte copy `products/discovery-lab/registration-addendum-12.md` and
  `registration.ADDENDUM_12_DIGEST`. It names registration 12, the
  recorded track, because that is the registration it amends: SS stays
  the primary; MS5 is a labelled secondary with its own calibration of
  the recorded designs (F.3); the Birge-ratio secondary is computed under
  each method from that method's fits, and the four combinations are
  shown side by side with the effect of the fit and the effect of the
  widening presented only between matching combinations; MS5's limits are
  shown beside its results; parts 2a and 2b may share a pull request. It
  states that part 2b (registration 13) keeps SS only, since the owner's
  decision concerns part 2a. No code computes with it yet; part 2a
  implements it.
- **Tests.** `tests/unit/test_discovery_lab_report_647.py`: the
  addendum's copy against its digest and the plan's markers, its quoted
  limits against the committed files, and the report's primary,
  controls, environments, divergences, code identities, DOI, and part 1
  digests against the committed files.
- **Risk: Level 3** by assessment: a registration addendum that changes
  how part 2a is computed and reported (a changed scientific rule), and
  the README's published statement of the follow-up's result. No
  protected path is touched.
