Addendum to registration 8.2, written on 2026-12-01 after the results of
part 1 were seen and before any session of part 2a, and supplemented on
2026-12-02, also before any session of part 2a, for one case only: a
withheld measurement that is unavailable (item 5 (0) and item 7). It amends rule 8.2 of
the frozen registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and leaves the addendum to registration 14 (digest
fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660) and the
addendum to registration 5 (digest
47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d) as they
are. It applies from part 2a on. It does not change part 1: part 1's
registered results, computed by 8.2 as the code of part 1 computed it, stay
the registered record and are not recomputed or replaced. It changes no
threshold of the registration (alpha, the limits of 8.2, m), no other rule,
no outcome of 5.8, no control, and not the hypothesis.

1. What 8.2 says. For each frozen candidate and each withheld setting w
with d_w real observables, d^2 = r' (Sigma_pred + Sigma_meas)^-1 r; the
setting passes iff d^2 is at most the chi^2 quantile with d_w degrees of
freedom at (1 - alpha)^(1/m); the withheld evaluation passes iff every
setting passes.

2. Why it is amended. When a direction of the frozen fit is practically
unidentified, Sigma_pred is wider than any measurement could test against,
so d^2 says nothing about the candidate, and the solve that computed it in
part 1 truncated that direction. This addendum adds the outcomes "not
evaluable" and "not computable" for such settings, computes d^2 without
truncation, reports two flags, and counts sessions by N-i. It is limited to
unidentified directions: a wide prediction from identified parameters (an
extrapolation) stays evaluable and is scored as registered.

3. The resolution of a frozen fit. J is the Jacobian of the fit's weighted
residuals (registration 3) at the frozen parameters as the optimiser
returns it, in the registered fitted coordinates (registration 2: the
logarithm of each positive parameter, as listed there); J'J is the fit's
information. s_1 >= ... >= s_k are the singular values of J and v_i its
right singular vectors. Two references of the same Jacobian are computed
by finite differences at the frozen parameters, with relative step h,
h max(1, |u_i|) per coordinate, a step that would leave the box cut at its
bound: R5, one Richardson step from the central differences at 2h and h,
(4 D(h) - D(2h)) / 3, at h = 1e-5; C6, the central difference at h = 1e-6.
In the spectral norm, a5 = ||J - R5|| / ||R5||, a6 = ||J - C6|| / ||C6||,
and conv = ||R5 - C6|| / ||C6||. The resolution is tau = max(1e-6, a5,
a6). A direction v_i is unresolved iff s_i < tau s_1; n_u is their number.
The fit's Jacobian is converged iff conv <= tau.

4. The bound b of a setting. delta* = 10 measurement SEs and power
P = 0.8. lambda is the noncentrality at which the noncentral chi^2 with d_w
degrees of freedom exceeds the setting's registered limit (8.2, with the
registered m of its scenario) with probability P. b = sqrt(delta*^2 /
lambda - 1). b is computed per setting from d_w and m, never as one number.
U-a: b exists for every registered setting type: part 1, LED (d_w 2, m 4)
1.96, one-node sine (2, 8) 1.87, one-node square (6, 8) 1.58, two-node sine
(2, 14) 1.80, two-node square (6, 14) 1.52; part 2a, R1 (2, 4) 1.96, R2
(2, 1) 2.19, R3 (2, 5) 1.93; part 2b, the 60-observable step (60, 4 or 5)
0.86 or 0.84. U-b, the rule for a setting where b does not exist (delta*^2
<= lambda: P is not reached even with no prediction uncertainty): b := 0,
and the low-power flag of item 6 is set at every evaluable setting of that
type, reported as "low power by design (P not reachable against delta*)".

5. The outcome of a withheld setting, in this order. (0) The withheld
measurement is unavailable (missing or rejected: it holds no values or no
SEs): the setting is "not evaluable", reason "withheld measurement
unavailable". It is never skipped and nothing is imputed for it; it is
evaluated as a setting of every frozen candidate. The checks below need
the measurement and apply to an available one. M = diag(SE^2) and J_w
the prediction's Jacobian, as registered; A = M^-1/2 J_w V, with V the
right singular vectors of J. rho_g is the square root of the largest
eigenvalue of A_u A_u' / (tau s_1)^2, A_u the columns of A at the
unresolved directions (rho_g = 0 when n_u = 0): the prediction's width in
measurement SEs along the unresolved directions, their singular values
raised to the floor tau s_1. rho_f is the square root of the largest
eigenvalue of A S^-2 A', S = diag(s_i) with every unresolved s_i raised to
tau s_1: the whole width so floored. rho_g, rho_f, and d^2 use the same
covariance and SEs as the score (in a secondary score of registration 12,
the scaled ones).
(1) The fit's Jacobian is not converged (conv > tau): every withheld setting
of that fit is "not evaluable", reason "Jacobian accuracy not established
(references not converged)".
(2) rho_g > b: "not evaluable", reason "unresolved width above the bound".
(3) d^2 by C-1: the Woodbury form of 8.2, d^2 = r'M^-1 r - c'(J_w'M^-1 r),
c solving (J'J + J_w'M^-1 J_w) c = J_w'M^-1 r by a Cholesky factorisation
of that inner matrix, never by a least-squares or other truncating solve,
and never with such a solve as a fallback. The setting is "not computable",
with its reason, when (i) the Cholesky factorisation fails ("not positive
definite"); (ii) d^2 or an input of it is not finite ("non-finite"); (iii)
d^2 < 0 ("negative"); or (iv) one step of iterative refinement by the same
Cholesky factor, c2 = c + the solve of the residual of the inner system,
changes d^2 by |c2'b - c'b| > 1e-6 max(|d^2|, d_w), b = J_w'M^-1 r
("numerically unreliable"). The scale d_w makes the check defined at d^2 = 0
and blind to rounding-level changes of a tiny d^2, which cannot move the
decision; above d^2 = d_w it is relative.
(4) Otherwise the setting passes iff d^2 is at most its registered limit,
and fails otherwise.
The numerical diagnostics (a5, a6, conv, tau, n_u, rho_g, rho_f, d^2 where
computed, the refinement change) are kept with every setting, whatever its
outcome; at an unavailable measurement those that need it (rho_g, rho_f,
d^2, the refinement change) are not computed.

6. Two reported flags, at an evaluable setting (passed or failed) only;
neither changes an outcome or a count. Low power: rho_f > b (or always
under U-b). Unresolved parameter direction: the frozen fit has at least one
unresolved direction (n_u >= 1). The second flag states that the
development data do not resolve some parameter direction at the floor; it
does not prove that the prediction at the setting is too wide, and an
unflagged setting is not thereby shown to be accurate. rho_g > 0 is not its
definition: the two differ where the prediction has no component along the
unresolved directions.

7. The counting (N-i). A withheld setting is passed, failed, or not
evaluable; "not computable" is counted with the not-evaluable settings and
reported apart by its reason, as is each reason of item 5. A session's
withheld evaluation, over every registered withheld setting of every frozen
candidate, including those whose measurement is unavailable, failure first:
failed if any setting failed; passed if every setting passed; wholly not
evaluable if no setting passed or failed; partly not evaluable otherwise
(passed on its evaluable settings). A run reports the sessions of each of
the four categories over all its sessions (the registered denominator), the
settings by outcome and by reason, the unavailable withheld measurements
(settings and sessions, also in failed sessions), and both flags per
setting and per session, apart. The withheld pass rate of a run is the
passed sessions over all its sessions, with the Wilson interval, as
registered. A not-converged fit, or a not-evaluable setting, never turns a
session's failed evaluable setting into anything but a failed session.

8. What the values are and are not. delta* and P are operational
scientific choices: they state which discrepancy a withheld evaluation is
required to be able to see, and how often; they are not derived from the
physics of the bench. An evaluable setting is not guaranteed to have power
P against delta*: rho_g counts the unresolved directions as if their
singular values were at the floor, so it is a lower bound of the true
width, and the resolved directions add their own; the low-power flag marks
the cases this estimate sees, and is a lower bound too. The bound 1e-6 of
check (iv) is a numerical check, not a guaranteed bound of the true error:
one refinement step estimates the error of the solve, not the error of
forming its inputs.

9. Limitations, reported with every result under this addendum. The linear
covariance approximation: the prediction's covariance from the fit's
information is a linearisation that ignores the box, the model's curvature,
and the unresolved singular values below the floor; rho_g, rho_f, b's
power, and both flags inherit it. The platform dependence of the fits:
where a fit ends at a different point on another processor environment,
the class of a setting can differ, so a result names the platform it was
computed on. The physical meaning of delta*: 10 measurement SEs is a
fraction of a percent of a parameter at sine and LED settings and up to
more than 100 % of a harmonic's amplitude at square-wave settings, strict at
the first and lenient at the second.

10. Status. Post hoc: written after part 1's registered results were seen,
from a supplementary analysis of them (Issue #648; the evidence is recorded
beside this text, in that Issue's plan and the archive it names, not in
it). Its counts of part 1 illustrate and chose no value. No recorded data of
part 2a were read before it was written.
