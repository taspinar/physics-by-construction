Registration: F148 (Issue #642), the System Discovery Lab. Frozen when this
text is on `main` after the owner merges the pull request of part 0. Every
number below is fixed before any registered result is computed. Where a
number is the result of a registered procedure (a calibrated threshold, a
coupling found by bisection), the procedure is registered, not the number.
A failed control or hypothesis is kept and shown, never retuned.

1. Observables and noise.
1.1 Sine setting (transfer and driving-point ports): the observables are
ln|H| and arg H (radians, wrapped to (-pi, pi]) of one capture, read by
`pbc.products.physics_lab.resonance.analyse_point`, each with its capture
SE. Capture: 8 periods, 64 samples per period, 513 samples. Simulated
amplitude 1 V on every sine and square-wave setting of the linear scenarios.
1.2 Square-wave setting: the complex transfer at harmonic orders 1, 3, 5
(ln-gain and phase of each, 6 numbers), from one least-squares fit of
cosines and sines of orders 1, 3, 5, 7 and a constant to each channel of
one capture (8 periods, 64 samples per period), with SEs from the residual
variance as `nonlinear.fit_harmonics` computes them. The simulated square
wave runs from 0 to the amplitude, as `pbc.instruments.simulated.square_wave`.
1.3 Amplitude setting (LED port): G1 and h3 of one capture at 1 kHz, read
by `pbc.products.physics_lab.nonlinear.analyse_amplitude`, each with its
capture SE.
1.4 Thermal setting: the air temperature 20 + 5 sin(2 pi t / P) degC; the
body read every 10 s over 3 periods after 3 periods of settling; the
observables ln|H| and arg H of the body's oscillation relative to the air's,
from a least-squares sine fit at P with a constant, with their SEs from the
residual variance.
1.5 sigma model, used only for settings not yet measured (the design and
the calibration): sine, sigma_ln = sigma_phase = sigma_v sqrt(2/513)
sqrt(1/A^2 + 1/(|H| A)^2), sigma_v = 0.002 V; LED, sigma_G1 = (sigma_v/A)
sqrt(2/513) sqrt(1 + G1^2), sigma_h3 = sigma_v sqrt(2/513)/(G1 A); thermal,
sigma_ln = sigma_phase = 0.05 K sqrt(2/M)/(5 K |H|), M = 3P/(10 s). The chi^2
of a fit uses the measured SEs; the recorded track uses each record's SEs
recomputed from raw where raw exists.
1.6 Envelope: every simulated electrical scenario runs under
`live_envelope(100 ohm)`, unchanged.

2. The family, its ports, the fit boxes, and the nesting. Every member is
fitted in its identifiable parameters, in logarithms of positive
parameters, within these boxes:
F0 resistor (driving point, amplitude): R 10 ohm to 1 Mohm.
F1 (transfer): tau 0.796 us to 159 us.
F2 (transfer): f0 1 kHz to 200 kHz, Q 0.5 to 10.
F2' (transfer, C4 only): F2 with the parameters named (w0, d), w0 = 2 pi f0,
d = 1/Q, the same box.
F2dp, F2 at the driving-point port (the same series R_L, L, C circuit, not a
new structure; driving point): R_L 0 to 300 ohm (fitted as R_L + 1 ohm in logarithm),
L 0.1 mH to 1 mH, C 1 nF to 100 nF.
F3 (driving point): L 0.1 mH to 1 mH, C 1 nF to 100 nF.
F4 (transfer): f1 and f2 1 kHz to 200 kHz, Q1 0.5 to 10, k 0.0003 to 0.3.
F5a (driving point, internal node in C1): R1 and R2 0.47 to 10 kohm, C 1 nF
to 100 nF.
F5b (as F5a): Ra 0.94 to 20 kohm, Rb 0.4921 to 222.8 kohm, Cb 2.015 pF to
91.22 nF (the bounding box of F5a's image).
F6 (amplitude): n 1 to 4, ln(I_s / 1 A) ln(1e-22) to ln(1e-12).
F6' (amplitude): F6 and R_d 0 to 50 ohm (fitted as R_d + 1 ohm in logarithm).
Th1: tau 30 s to 3000 s. Th2: tau_a and tau_b 10 s to 3000 s, tau_a >= tau_b.
Th-res: w0 2 pi/7200 to 2 pi/60 rad/s, Q 0.5 to 10.
Element values not identified at a port (F1's R1 and C; F2's R_L, L, C;
F4's elements; F6''s R_d) are reported as not identified, with the profile
of `pbc.data.inverse.profile` along the unidentified direction.
Declared nesting: F2 within F4 (k -> 0); F6 within F6' (R_d = 0); Th1 within
Th2 (tau_b -> 0). Every other pair is non-nested.
The start of every fit: the best of the registered start grid of the
member (5 log-spaced values per parameter across its box, at most 625
combinations, the first 625 in lexicographic order for F4), refined by
`scipy.optimize.least_squares`; the fits of registration 6 (Delta_struct and
D) with ftol = xtol = gtol = 1e-12.

3. Acceptance. After every reading, each candidate is fitted to all
development readings. It is accepted iff (i) the optimiser converged;
(ii) chi^2 has p >= 0.001 for dof = (number of real observables) - (number
of identifiable parameters); and (iii) when there are at least 8 settings,
the lag-1 residual autocorrelation of each observable's residual sequence
(settings ordered by node, then frequency, period, or amplitude, repeats in
measurement order), from `pbc.data.inverse.residual_autocorrelation`, is
within 3 standard deviations; with fewer than 8 settings (iii) is not
assessed and the report says so. `fit_curve`'s warnings and its reduced-chi^2
window are reported, not used. The ranking of the accepted candidates is
by AICc with n = the number of real observables and k = the number of
identifiable parameters; it is a list, never a choice. A candidate with
min(alpha/L, 0.001) <= p < 0.001 (registration 4) is not accepted (it cannot
be decided or frozen as accepted) but stays in contention and blocks a
decision (registration 5).

4. Thresholds. alpha = 0.0027. L = the number of looks of the session's
design (simulated: N - 3; recorded: 1).
4.1 T_seq(dk) = the chi^2 quantile with dk degrees of freedom at
1 - alpha/L, with dk = max(1, k_ident(larger) - k_ident(smaller)).
4.2 Calibration, for every ordered pair (A, B) with null member B (B being
the member tested for rejection against A) of every non-nested pair and
every nested pair except F6 within F6', per (ordered pair, port, design),
where the design is the scenario's S1 design (registration 7) or the
recorded development settings: draw 3 null points j = 1, 2, 3 of B
uniformly in the fitted coordinates of registration 2 within its box (the
logarithm of each positive parameter; ln I_s itself; R_L + 1 ohm and R_d +
1 ohm in logarithm; for Th2 two draws of ln tau, the larger taken as tau_a).
One generator, numpy default_rng(7), serves all calibrations: for each
calibration the null points j = 1, 2, 3 in turn, and for each null point
the parameters in the order of registration 2. The calibrations are taken
in this order: the scenarios in the order in which they first appear in
registrations 9 to 13; within a scenario its ports in the order written,
then its designs (the S1 design before recorded settings), then its pairs
in candidate-list order (the first candidate ascending, then the second),
and of each pair the calibrated ordered pair whose null member is listed
earlier first. A calibration with the same (ordered pair, port, design) as
an earlier one is not repeated and draws nothing. At null point j, simulate 1,000 data sets (noise
seeds 900001 + 1000(j - 1) to 901000 + 1000(j - 1)) at the design with the
sigma model (recorded: the record's SEs); fit A and B to each; Delta =
chi^2_B - chi^2_A. q_j = the empirical 0.99 quantile of Delta over the 1,000
data sets of null point j; q = max_j q_j. T_cal = q chi^2_1^-1(1 - alpha/L) /
chi^2_1^-1(0.99) (= 2.210 q for L = 21) when q > 0, else T_seq(dk). The
family-wise level per look is at most (c - 1) alpha/L for c candidates.
4.3 T(A, B) = max(T_seq(dk), T_cal(A, B)) where calibrated, else T_seq(dk).
Each calibration is computed by `calibrate` before any run that uses it
(scenario, control, comparison, recorded, or thermal), and its file's
digest is recorded in the ledger of every run that uses it.

5. The decision after every look. The contention set C: the candidates
whose chi^2 has p >= min(alpha/L, 0.001) at this look (registration 3); the
accepted set S lies within C. When S is empty, 5.7 applies.
5.1 Nested pairs (A within B, both in C): A is rejected iff chi^2_A -
chi^2_B >= T(B, A); otherwise B stays in R marked "not required (contains
A)"; 5.4 does not apply to a nested pair. While a nested pair remains in R,
the session does not stop through 5.5 or 5.6 before n_left = 0: it continues
with the strategy's next setting (S3: the maximising design of 6.4 with D
from the larger member's fit, 6.3; S1's next setting not yet measured when
that D is below 1e-6 T(B, A)).
5.2 Non-nested pairs among the remaining candidates of C: B is rejected
against A iff chi^2_B - chi^2_A >= T(A, B).
5.3 Decided: a candidate A of S is decided only if every other candidate of
the scenario is rejected against it by 5.1 or 5.2 at this look, or has a
goodness-of-fit p-value below min(alpha/L, 0.001) at this look. A candidate
with alpha/L <= p < 0.001 is not accepted (it cannot be decided or frozen as
accepted) but stays in contention and blocks a decision. On a decided
outcome the session stops.
5.4 Otherwise let R be the candidates of C not rejected, and A the candidate
of R within S with the smallest AICc (when R holds no accepted candidate,
5.7 applies). For each other B in R: structural iff Delta_struct(A, B) <
1e-6 T(A, B). A pair whose smaller direction of 6.2 is below 1e-6 T(A, B)
but whose larger is not is treated as a nested pair under 5.1 (the member
whose fit the other reproduces is the contained one, which suffices). If R
holds no nested pair and every other B in R is structural: "not
distinguishable by the allowed measurements" (the tie group R), and the
session stops.
5.5 Otherwise, if D(n_left) >= T(A, B) for the non-structural B of R with
the smallest chi^2_B - chi^2_A: continue with the strategy's next setting
(S3: the maximising design's, 6.4).
5.6 Otherwise, or when n_left = 0: "inconclusive within the budget", with
the smallest n in N 2^j (j = 1 to 10) for which D(n - n_used) >= T(A, B),
or "beyond 1024 N". Where R holds a nested pair whose smaller member A was
not rejected, the outcome carries the label "A suffices for the data; B is
not excluded" (B the larger member). On this outcome the session stops.
5.7 No candidate accepted: the session continues with the strategy's next
setting (S3: S1's next setting not yet measured); at the end of the budget
the outcome is "outside the family".
5.8 Outcomes, four only: decided; not distinguishable by the allowed
measurements; inconclusive within the budget (with the label of 5.6 where it
applies, never a decided outcome); outside the family.

6. Distinguishability.
6.1 For a member M at its current fit and another member B, the misfit of
B on a set of settings X with counts n_x is min over B's box of sum_x n_x
|o_M(x) - o_B(x; theta_B)|^2 / sigma(x)^2 over the real observables o,
with sigma from the sigma model at M's fit.
6.2 Delta_struct(A, B) = the larger of the two directions (A's fit against
B; B's fit against A) of the misfit with n_x = 1 on the structural grid G,
without the development data. Each minimum over a box in 6.2 and 6.3 is
found by `scipy.optimize.least_squares` with ftol = xtol = gtol = 1e-12 from
the best point of the member's registered start grid (registration 2).
6.3 D(n) = max over the designs xi in Xi of the min of the two directions
of the misfit on the development settings (counts as measured) together
with xi; the other member is refitted to both. For a nested pair only the
direction from the larger member's fit counts. Xi, on the development grid
G_dev: (a) all n at one setting of G_dev (each setting a design); (b) n
spread evenly over the m settings of G_dev with the largest one-reading
discrepancy at the current fits, m = 2, 4, 8, the remainder to the most
discrepant; (c) n spread evenly over all of G_dev, the remainder to the
lowest settings.
6.4 The next setting of S3: the setting with the most readings in the
maximising design, ties to the larger one-reading discrepancy, then the
lower setting. When the maximising D is 0 to 1e-6 T (a nested pair with
the larger member's fit on the smaller), S1's next setting not yet
measured.

7. Selection. Every simulated session starts with the same opening of 4
settings, then N - 4 settings by its strategy, at most N readings.
S1 fixed: the registered fixed sequence of the scenario (registration 9),
fixed before any reading.
S2 random: N - 4 settings drawn before any reading, log-uniformly over the
development band (LED: uniformly over G_dev; nodes uniformly where there are
two), numpy default_rng seed 500000 + the noise seed.
S3 adaptive: registration 6.4.
The agent's placeholder: a scripted policy equal to S1, through the same
tool, labelled as a scripted placeholder.
Controls and scenarios run S3 unless stated.

8. The freeze and the withheld evaluation.
8.1 Frozen: the decided candidate; or the tie group (each member); or, when
inconclusive, the top of R and each member of R; or, when outside the
family, the candidate with the smallest chi^2, labelled "not accepted (the
best member, outside the family)". Each with its parameters, covariance,
and the development data's digest.
8.2 For each frozen candidate and each withheld setting w with d_w real
observables: r = measured - predicted, Sigma = Sigma_pred + Sigma_meas
(Sigma_pred by propagating the parameter covariance through the prediction
by finite differences; Sigma_meas diagonal from the SEs). d^2 = r'
Sigma^-1 r. The setting passes iff d^2 is at most the chi^2 quantile with
d_w degrees of freedom at (1 - alpha)^(1/m), m the number of withheld
settings of the scenario. The withheld evaluation passes iff every setting
passes. Per-observable z and the sample-wise residual RMS / sigma of square
waves and thermal steps are reported, not scored.
8.3 The evaluator's simulated bench uses noise seed 1000000 + the session's
noise seed. A candidate that predicts no oscillation where the scored
observable is a ring-down's f0 and Q fails that setting with the reason.

9. Simulated scenarios. Common to the transfer and driving-point scenarios:
amplitude 1 V; development band 1 kHz to 80 kHz; G_dev 25 log-spaced
frequencies from 1 to 80 kHz at every allowed node; G 41 log-spaced frequencies from 1 to 200 kHz
at every allowed node; opening 1, 4.309, 18.566, 80 kHz (log-spaced, at the
first node); N = 24, L = 21; S1 after the opening: 20 log-spaced
frequencies from 1 to 80 kHz (at the first node; for C1, alternating nodes
starting with the internal node); withheld: sines at 6 log-spaced
frequencies from 90 to 200 kHz at every allowed node, and square waves at 5
kHz and 12.5 kHz at the first node.
transfer-f2: truth F2 with R_L = 20 ohm, L = 1 mH, C = 10 nF (f0 = 50.33 kHz,
Q = 2.635).
transfer-f1: truth F1 with R1 = 1 kohm, C = 10 nF.
transfer-f4(k): truth F4 with R1 = 20 ohm, L1 = 1 mH, C1 = C2 = 10 nF, L2 =
0.9 mH, Cc = k C1/(1 - k).
transfer-ladder (not a member): R_s, R1 = 1 kohm, C1 = 10 nF to ground, R2 =
1 kohm, C2 = 10 nF to ground, out at C2.
driving-f2dp: truth F2 at the driving-point port (F2dp) with R_L = 20 ohm, L = 1 mH, C = 10 nF.
driving-f3: truth F3 with L = 1 mH, C = 10 nF.
driving-f5a: truth F5a with R1 = 1 kohm, R2 = 4.7 kohm, C = 10 nF.
two-node-f5a: driving-f5a with the nodes driving point and internal (F5a:
between R1 and R2 parallel C; F5b: between Rb and Cb).
led-f6: truth F6 as `LED_BENCH_PAIR` (100 ohm, I_s = 1e-17 A, n = 2); the
amplitude port at 1 kHz; G_dev the amplitudes 0.2, 0.5, 1.0, 1.2, 1.4, 1.5,
1.6 V (A_dev = 1.6 V); G the amplitudes 0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6,
1.7, 1.8, 1.9, 2.0 V; opening 0.2, 1.0, 1.4, 1.6 V; N = 14, L = 11; S1 after
the opening: 1.6, 1.5, 1.4, 1.2, 1.0, 0.5, 0.2, 1.6, 1.5, 1.4 V; withheld:
1.7, 1.8, 1.9, 2.0 V.
U1, the underdetermined case: driving-f5a with candidates F2dp, F3, F5a, F5b;
noise seeds 1 to 40. Correct: "not distinguishable by the allowed
measurements" with a tie group holding F5a and F5b, in at least 38 of 40;
wrong (any decided outcome) in at most 1 of 40.

10. Controls, noise seeds 1 to 40 each unless stated. For each control:
correct in at least 38 of 40 and wrong in at most 1 of 40 (choice B), both
counts shown, unless stated. These counts are regression and
scenario-acceptance criteria for these scenarios, not estimates of a
general error rate.
C1 two-node-f5a, candidates F5a, F5b. Correct: decided for F5a. Wrong:
decided for F5b, or "not distinguishable".
C2a transfer-f2, candidates F1, F2: correct decided for F2. C2b
transfer-f1, candidates F1, F2: correct decided for F1. C2c driving-f2dp,
candidates F2dp, F3: correct decided for F2dp. C2d driving-f3, candidates
F2dp, F3: correct decided for F3. C2e led-f6, candidates F0, F6: correct
decided for F6. In each, wrong: decided for the other member, or "not
distinguishable".
C3 transfer-f4(k), k at the 12 log-spaced values from 0.001 to 0.03,
candidates F2, F4. D_truth(N, k) = the misfit of F2 against F4's truth on
the S1 design (opening and S1, N readings), noise-free. lambda_up = the
noncentrality at which the noncentral chi^2 with dk = 2 degrees of freedom
exceeds T(F4, F2) with probability 0.99. Upper band, D_truth(N, k) >=
lambda_up: correct decided for F4 in at least 38 of 40. Lower band,
D_truth(N, k) < T(F4, F2)/2: "not distinguishable" in at most 1 of 40; the
counts of decided for F4, of "inconclusive within the budget, F2 suffices",
and of other inconclusive outcomes are reported. Between
the bands: shown only.
C4 transfer-f2, candidates F2, F2': correct "not distinguishable by the
allowed measurements"; wrong any decided outcome.
C5 transfer-f2, candidate F2 alone, the S1 design without stopping, noise
seeds 1001 to 1200: the 95 % intervals (estimate plus or minus 1.96 SE,
from the fit's unscaled covariance) of f0 and of Q each cover the truth in
176 to 198 of all 200 trials, failed or unconverged trials counted as
misses; R_L, L, C reported as not identified in every trial (a property of
the port).
C6a transfer-f4(0.2), candidates F1, F2. C6b transfer-ladder, candidates F1,
F2. Correct: "outside the family"; wrong: any decided outcome. C6b passes
only because F2's box stops at Q = 0.5 (the ladder's Q is 0.33); the report
says so.
C7a transfer-f2, candidates F2, F4. C7b led-f6, candidates F6, F6'. Correct:
"inconclusive within the budget, the smaller member suffices" (registration
5.6); wrong: the smaller member rejected (decided for the larger).
Registered cases in which each outcome is the correct one: decided (C1, C2,
C3 upper band); not distinguishable (U1, C4); inconclusive within the budget
(C7a, C7b); outside the family (C6a, C6b).

11. The comparison of strategies. Strategies S1, S2, S3 with the same
opening and N, paired by noise seeds 1 to 40.
Scenarios: (a) transfer-f2 with F1, F2; (b) transfer-f4(k) with F2, F4 at
the three couplings k at which D_truth(N, k) = 0.5, 1.5, and 4 times T(F4,
F2), each found by bisection in ln k over [ln 0.001, ln 0.03] to a relative
tolerance of 1e-3 after the calibration and before any comparison run; (c)
driving-f5a with F5a, F5b; (d) transfer-ladder with F1, F2.
Correct outcome: (a) decided for F2; (b) decided for F4, and at 0.5 T also
"inconclusive within the budget, F2 suffices"; (c) "not distinguishable";
(d) "outside the family".
Wrong: decided for a member that is not the truth (in (b), F4 rejected),
"not distinguishable" for (a), (b), (d), "outside the family" for (a), (b),
(c). Inconclusive (where it is not the correct outcome) and the end of the
budget without a correct outcome are neither correct nor wrong and are
counted apart.
Cost of a run: the number of readings at the look where the correct outcome
was reached; N + 1 when the run ends without a correct outcome and not
wrong; N + 2 when it ends wrong. A strategy is never rewarded for
stopping without a correct outcome.
The one registered hypothesis: on (b) at 1.5 T, S3 reaches the correct
outcome with a lower cost than S1 in more seeds than the reverse. Test: the
exact one-sided sign test on the 40 paired costs, ties dropped, p =
P(Binomial(n_plus + n_minus, 1/2) >= n_plus) with n_plus the seeds in which
S3's cost is lower; supported iff p <= 0.05. A failed hypothesis is shown.
Descriptive, per strategy and scenario, with Wilson 95 % intervals: the
rates of correct, wrong, inconclusive, and budget-ended outcomes; the median
readings to a terminal outcome; the withheld pass rate. S2 against S3, and
every other difference, are descriptive only.

12. The recorded track. Ports and candidates: R1 and R2 transfer at the
capacitor, candidates F1, F2, F4; R3 amplitude, candidates F0, F6, F6'. One
look on the whole development set (L = 1), no selection, no claim about
selection. The candidate's sample: the `raw.csv` rows of the development
record ids and each capture's frequency, amplitude, sample rate, sample
count, and declared series resistance; nothing else.
R1 `data/samples/ad3-rlc-pilot/capacitor`: development the 15 frequencies
below 60 kHz; withheld the 4 above it (79.5, 108.1, 147.1, 200 kHz).
R2 `data/samples/ad3-bench-2026-11/exports/2026-11-26-series-rlc`:
development records m001 to m031; withheld the ring-down m032 to m036 as
one setting: their f0 and Q from `measurements.csv`, combined by
`pbc.products.physics_lab.estimates.combine`, scored with d_w = 2 and a
diagonal Sigma_meas, labelled "derived record, not recomputed from raw";
the frozen candidate's prediction is its simulated square-wave response at
the record's square-wave setting read by `ringdown.fit_ringdown`.
R3 `data/samples/ad3-bench-2026-11/exports/2026-11-26-led-pair` and
`-run2`, each separately: development records m001 to m007 and m012 (0.2 to
1.6 V, and 0.35 V); withheld m008 to m011 and m013 (1.7, 1.8, 1.9, 2.0, 1.95
V).
Primary: the registered rule as computed, with its outcome, whatever it is.
Secondary, labelled "secondary, conditional on the family": B = chi^2 / dof
of the candidate with the smallest primary chi^2; when B > 1 every SE of the
development data and of withheld data of the same protocol and record (R1's
withheld sweep points, R3's withheld amplitudes), and Sigma_pred through the
scaled covariance, are multiplied by sqrt(B). The SEs of R2's ring-down
record are not scaled. Acceptance is not applied (the best member's reduced
chi^2 is 1 by construction; every candidate is in contention, and 5.3 does
not require A in S); the ranking, registrations 5.1 to 5.4 with the same T, the parameter intervals, and the
withheld scores are recomputed and reported after the primary. In the
secondary, S is taken as C for 5.1 to 5.4 only; no candidate is called
"accepted". When 5.1 to
5.4 do not decide, the secondary outcome is "inconclusive (secondary)". The
secondary never changes the primary outcome and never makes a candidate
"accepted".

13. The thermal scenarios (part 2b). The thermal bench over
`pbc.discovery.thermal_transfer`: TH-a the bare sphere (`bare`), TH-b the
sheathed sphere (`sheathed`), both starting at 20 degC in the air of
registration 1.4. Candidates Th1, Th2, Th-res. Development periods 600 s
to 3600 s; G_dev 13 log-spaced periods from 600 to 3600 s; G 25 log-spaced
periods from 120 to 7200 s; opening 600, 1090.3, 1981.2, 3600 s; N = 16,
L = 13; S1 after the opening: 12 log-spaced periods from 600 to 3600 s.
Withheld: oscillations at 120, 240, and 7200 s; the air stepping from 20 to
30 degC at t = 0 with the body at 20 degC, read every 30 s for 1800 s (one
setting, 60 observables, sigma 0.05 K each); TH-a only, the hot start: the
bare sphere at 600 degC in still air at 20 degC, read every 30 s for 1800 s
(one setting, 60 observables). The linear frozen model predicts the step
and the hot start from its step response. Noise seeds 1 to 40; the counts
of each outcome and of each withheld setting's pass are reported; no count
is a requirement. The report states for each scenario where the
identification succeeds and where it fails.

14. Seeds and the CI subset. Noise seeds: sessions and controls 1 to 40,
C5 1001 to 1200; evaluator 1000000 + the noise seed; S2 500000 + the noise
seed; calibration null points seed 7, data sets 900001 to 903000 (1,000 per
null point, registration 4.2). CI
recomputes, and compares with the committed results files: the calibration
of one pair (F1 against F2 at the transfer design) on its first 200 data
sets of its first null point, against the same subset in the file; and
noise seeds 1 and 2 of every control, of the comparison, and of the thermal
scenarios.

15. Known before the freeze. The plan's numbers were chosen with these in
view, and none of them is a registered result: the published values of the
datasets (the RLC exports' reduced chi^2 of 3,450 to 5,490 in F145's fit,
their Q from the frequency response 1.47 to 1.49 and from the ring-down 1.63
to 1.68, the LED fits n = 50.9 and 2.32, SA9's and RR8's statements); the
review's computations; and this plan's scratch computations: F4's rank 4 of
6; the LED Fisher standard deviations that set A_dev = 1.6 V; and the
noise-free D_truth(24, k) of F2 against F4 on a 24-point log grid from 1 to
80 kHz (about 1.2 at k = 0.002, 42 at 0.005, 1,340 at 0.0124), which set the
k range of C3. The recorded splits were fixed after the outcomes of SA9 and
RR8 were published; the recorded track is a replay, not a blind test.

16. Success. Each part succeeds when every registered quantity is computed
by this procedure, whatever its value; a failed control, a failed
hypothesis, a failed withheld setting, and "outside the family" are
results, reported as computed.
