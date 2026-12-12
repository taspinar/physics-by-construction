# Classical mechanics: independent scientific check of the F160 review findings

Date: 2026-12-09. Repository state: `main` at 094f0c1, clean. Read-only: nothing in
the repository was changed, built or rendered. Rendered pages fetched with curl
into `pages/` of this directory (`*.html`, text extracts `*.txt`). Every number
marked "computed" below comes from a script in this directory (`m6_lag.py`,
`m6_lag2.py`, `m7_mom.py`, `m7_pass.py`, `m8_comb.py`, `m8_rk4.py`,
`m8_pos.py`, `m9_lyap.py`, `m9_lyap2.py`, `m12.py`, `m13.py`, `m15.py`,
`m16_fit.py`, `m16_jac.py`, `m16_ridge.py`), run with `uv run --locked python`
against the repository's own modules and committed data samples. No device
code was imported.

Findings checked: the list of the brief, verified against the three records,
plus three findings that the records also mark SCIENTIFIC but the brief did
not list: **M8 4.2**, **M8 7.2**, **M16 7.4**. Two further problems found
during the check are reported as new (N1 in M16, N2 in M9).

Classes: **confirmed error**, **unclear explanation**, **wording too wide**,
**unfounded review finding**.

---

## Summary table

| # | Finding | Classification | What is affected | Changes claim / equation / value / output / code? | Confidence |
|---|---|---|---|---|---|
| 1 | M6 4.1 RK4 "one higher than the order" | confirmed error | prose after a claim span | no (prose only) | high |
| 2 | M6 7.1 lag "in proportion for every method" | confirmed error | claim span text and scope | yes: claim span (or, if shown in µs, executed output and code) | high |
| 3 | M7 7.1 momentum column `else True` | confirmed error (in the check; the stated fact is true) | code (`steps_per_contact`), the table column as evidence | yes: code; no change to the displayed output | high |
| 4 | M7 8.2 pass-through rows | confirmed error (minor) | exercise solution prose | no | high |
| 5 | M8 1.1 "spiralling in or out" | confirmed error | opening prose | no | high (Cotes-spiral caveat below) |
| 6 | M8 4.2 RK4 "fixed fraction at every step" | confirmed error (minor) | explanation prose | no | high |
| 7 | M8 6.1 comb in Figure 3 | unclear explanation | prose after the figure, alt text | no | high |
| 8 | M8 7.2 opening "loses it within a century"; exercise 2 | unfounded review finding (statement true; evidence just not shown) | none needed; optional prose | no | high |
| 9 | M9 7.2 Lyapunov wording | wording too wide | explanation, prose after a claim, Limits; the word "steady" in the claim span | optional claim-span word; no value change | high |
| 10 | M9 8.1 hint criterion | unclear explanation | exercise hint and solution | no | medium-high |
| 11 | M10 7.1 normal-mode check not made | confirmed error | prose; claim span and its evidence | yes: claim span, or code and a new executed output | high |
| 12 | M11 2.1 "area is the product of the uncertainty" | confirmed error | explanation prose | no | high |
| 13 | M16 2.1 "inverted, and subtracted" | confirmed error | processing-disclosure prose | no | high |
| 14 | M16 7.1 fit warning not interpreted | confirmed error (worse than the reader saw: the warning is a numerical artefact) | the printed output, the prose that explains it, code of the Jacobian | yes: code and executed output, or prose only | high on the artefact; medium on the best repair |
| 15 | M16 7.2 "good to within the spread of the table" | confirmed error | closing plain-words prose | no | high |
| 16 | M16 7.4 "earlier than that" | wording too wide (minor) | prose after the ridge table | no | medium |
| 17 | M12 7.1 half-power width on A² | confirmed error | claim span (its attribution), explanation or code | yes: claim span text, or code and executed output | high |
| 18 | M12 7.2 "1.571 rad" is π/2 | unclear explanation (value also true for the simulation) | prose after a claim span | no | high |
| 19 | M13 7.2 closure from the eight digits | unfounded review finding | none needed; optional clause | no | high |
| 20 | M15 7.2 residual slope generalised | wording too wide | "What the lab shows" prose | no | high (sign and size), medium (exact card range) |
| 21 | M15 8.1 44° vs 46° | confirmed error (minor) | exercise text and its code | yes if aligned to 46°: code and executed output | high |
| 22 | M15 6.2 "a millimetre or less" vs 1.5 mm | confirmed error (minor) | figure caption | no | high |
| N1 | M16 "a heavier chirp that coalesces later" | confirmed error (new) | explanation prose | no | high |
| N2 | M9 chaotic estimates past ~30 s depend on round-off | observation (new), supports 9 | the digits of the chaotic rows (50 s, 100 s) and of energy-scan 2.0 and 2.5 rad | no change needed beyond the wording of 9 | high |

---

## 1. M6 4.1: RK4 drift order "one higher than the order"

**Text.** `site/lessons/mechanics/06-energy-conservation/index.qmd:614-617`,
just after the claim span that ends at line 612: "For the oscillator the
previous lesson derived that one step multiplies the energy by a factor that
differs from one by a power of the step one higher than the order of the
method, and a number of steps proportional to the inverse step then gives the
power the table shows." The sentence is not inside the claim span.

**Rendered table (drift-orders).** RK4 observed orders 4.95, 4.91, 4.85; ratio
about 30; "about 4.9, more than its order".

**Derivation.** For the oscillator the step multiplies the complex amplitude
by R(iz), z = ωΔt. A method of order p has R(iz) = e^{iz} + C (iz)^{p+1} + O(z^{p+2})
with C real for an explicit Runge-Kutta method. Then

|R|² = 1 + 2 Re[ e^{-iz} C (iz)^{p+1} ] + … = 1 + 2C z^{p+1} Re[i^{p+1}] + O(z^{p+2}).

Re[i^{p+1}] = 0 when p+1 is odd, that is when p is even. So for odd p
(explicit Euler, p = 1) the energy factor differs from one by z^{p+1} = z²,
"one higher than the order"; for even p it differs by z^{p+2} at least. For
RK4 M5 shows it exactly: `05-numerical-integrators/index.qmd:788`,
|R(iz)|² = 1 − z⁶/72 + z⁸/576: two powers above the order. Over N ∝ 1/Δt steps
the drift is Δt^{6−1} = Δt⁵, which is the 4.85-4.95 of the table. "One higher"
would give Δt⁵ per step and Δt⁴ over the run, the method's order, and would
contradict the very sentence before it ("more than its order"). The symplectic
methods do not fit the sentence at all (their "drift" is a band, not a
secular change), but the sentence follows the RK4 result, so it is read for RK4.

**Classification: confirmed error.** **Affected:** prose (one sentence).
**Smallest correction:** "…differs from one by a power of the step two higher
than the order of Runge-Kutta 4 (z⁶/72), and a number of steps proportional to
the inverse step then gives the fifth power the table shows." (For explicit
Euler it is one higher; the sentence is about RK4.) **Changes** claim span,
equation, value, output or code: **no**. **Confidence:** high.

---

## 2. M6 7.1: "The lag grows in proportion to the number of swings for every method"

**Text.** `06-energy-conservation/index.qmd:678-681`: claim span "The lag
grows in proportion to the number of swings for every method", scope "the
three stable methods, the amplitude and the step of the example", evidence
`period-lag`; followed by "the simulated period differs from the exact one by
a fixed fraction, and the error accumulates".

**Rendered table.** RK4 row 0.00, −0.01, −0.02 ms after 5, 10, 19 swings (two
decimals); symplectic Euler 1.13, 2.27, 4.31; Verlet −0.98, −1.97, −3.74.

**Code.** `src/pbc/mechanics/experiments/energy_conservation.py:297-325`
(`period_lag`): forward bottom crossings by linear interpolation, lag measured
from the first crossing; step T0/100, 120°.

**Computed (unrounded, `m6_lag.py`, `m6_lag2.py`).**

| method | after 1 | 5 | 10 | 19 swings (ms) |
|---|---|---|---|---|
| symplectic Euler | 0.225 | 1.132 | 2.266 | 4.306 |
| velocity Verlet | −0.195 | −0.984 | −1.971 | −3.741 |
| RK4, as the page computes (linear interpolation) | +0.00167 | +0.00013 | −0.0051 | −0.0162 |
| RK4, cubic Hermite crossing | +0.00003 | −0.00087 | −0.0043 | −0.0170 |

The symplectic lags are proportional (0.2266 and −0.1969 ms per swing). The
RK4 lag is not: it changes sign and then grows faster than linearly; lag/n
is 3e-5, −1.7e-4, −4.3e-4, −9.0e-4 ms. A fit lag = a n + b n² gives
b = −5.153e-5 ms. Physical prediction: RK4 loses relative energy
6.00e-8 per swing; at 120° that shrinks the amplitude and shortens the period
by 1.031e-4 ms per swing, which accumulates to a lag (1/2)(dT/swing) n², b =
−5.153e-5 ms, the same to four digits. So the RK4 lag is quadratic in the
number of swings, caused by its energy loss, not a fixed period error. Also
the linear interpolation of the crossing contributes errors of about
0.4 µs per crossing for RK4, the same size as its lag in the first swings.

**Classification: confirmed error** (the claim span states something false
for one of the three methods in its scope; the table's two decimals hide it).
**Affected:** claim span text and scope; the following sentence ("by a fixed
fraction").
**Smallest correction:** restrict the claim span and its scope to the two
symplectic methods, and add a sentence that the RK4 lag is a few µs and grows
with the square of the swings because its energy, hence its amplitude and
period, falls steadily. (Alternative: print the RK4 row in µs, which would
show the quadratic growth, a code and output change; the claim text must
change either way.)
**Changes:** **yes**, the claim span (scope and text); optionally the code and
the executed table. **Confidence:** high.

---

## 3. M7 7.1: the column "momentum constant within the bound" is "yes" by construction

**Code.** `src/pbc/mechanics/experiments/momentum_and_collisions.py:322-326`:

```python
kept = (
    np.max(np.abs(momentum - momentum[0])) < tolerance * abs(momentum[0, 0])
    if momentum[0, 0]
    else True
)
```

Setup lines 61-62: m1 = 1, v1 = 1; m2 = 2, v2 = −0.5; total momentum
1 − 1 = 0.0 exactly, so `momentum[0, 0]` is falsy and every row is "yes"
without a comparison. (The pair example at line 139 uses a relative bound
against a non-zero norm and is a real check.)

**Computed (`m7_mom.py`).** p0 = 0.0; the largest |Δp| over the run is
exactly 0.0 in all eight rows (1 to 160 steps per contact). With any sensible
absolute bound (for example `tolerance * (m1|v1| + m2|v2|)` = 2e-12) every
row is still "yes".

**Page.** l. 567-568: "The momentum is constant within the bound in every
row, even where the outgoing speeds are badly wrong, which the self-check
below uses"; self-check l. 675. Neither is inside a claim span.

**Classification: confirmed error, in the check, not in the physics.** The
page's statement is true (computed: zero deviation), and the discrete-third-law
argument predicts it; but the column the page cites as the evidence performs
no comparison for this collision.
**Affected:** code; the table column as evidence of the prose and the
self-check.
**Smallest correction:** an absolute bound when the total momentum is zero
(scale by Σ m|v|); the displayed column stays "yes" in every row.
**Changes:** **yes, code**; executed output unchanged (verified by
computation); no claim span. **Confidence:** high.

---

## 4. M7 8.2: the pass-through rows

**Text.** `07-momentum-and-collisions/index.qmd:747-751` (exercise solution):
"above it the order of the spheres is swapped and they emerge moving forward,
which is the barrier of the contact potential being crossed."

**Physics.** The soft-sphere potential in one dimension is U = ½k(D − |x|)²
for |x| < D: a cusp of height ½kD² where the centres coincide. Above the
bound, |u|√(μ/k) > D, the relative motion crosses the cusp and leaves on the
other side; the force is conservative, so the relative speed after
separation equals the initial one, in the same direction. For equal masses
with the target at rest the exact final velocities are (1, 0) in units of the
initial speed: the first sphere ends ahead with all of the speed, the second
at rest. It does not "emerge moving forward".

**Computed (`m7_pass.py`).** Rendered rows reproduced at 40 steps per
contact: (+1.012, −0.012), KE ratio 1.025, at 1.1; (+0.982, +0.018), KE ratio
0.964, at 1.5. With 400 and 4000 steps per contact: (1.0012, −0.0012) and
(0.9999, 0.0001) at 1.1; (0.9990, 0.0010) and (0.99994, 0.00006) at 1.5. The
deviation falls about tenfold per tenfold step: a first-order step error from
the force's jump of 2kD where the centres cross (Verlet is second order only
for smooth forces). Momentum is kept exactly; energy is not.

**Classification: confirmed error (minor).** "They emerge moving forward" is
false for the model (second sphere at rest) and for the 1.1 row (second
sphere backward). The per-cent residue is a timestep error, which the text
just before denies for the pass-through as a whole (true for the swap itself,
not for these digits).
**Affected:** exercise-solution prose.
**Smallest correction:** "above it the spheres pass through each other: the
first ends ahead with its whole speed and the second at rest, which the rows
show to about two per cent; that remainder is the step crossing the jump of the
force where the centres meet, and it falls with the step."
**Changes:** **no**. **Confidence:** high.

---

## 5. M8 1.1: "could just as well send a planet spiralling in or out"

**Text.** `08-kepler-orbit/index.qmd:43-45`: "Why does the path close at all?
A force that depends on the distance alone could just as well send a planet
spiralling in or out." Lines 49-53: "…so the angular momentum is conserved
too. The two constants fix the size and the shape of the orbit…"

**Physics.** A force F(r) r̂ is conservative and central, so E and L are
conserved and the radial motion is one-dimensional in the effective potential
U(r) + L²/(2mr²). A bound orbit oscillates periodically between two turning
radii r_min and r_max; it cannot spiral in or out. What a generic F(r) does
is not close: the angle advanced per radial period, Δφ = 2∫ L dr /(r² √(2m(E − U_eff))),
is in general not a rational multiple of 2π, giving a rosette. Only the
inverse square and the linear force close every bound orbit (Bertrand). The
lesson's own body agrees: l. 179 "A third constant gives the shape" (the
eccentricity vector, whose conservation fixes the direction of the perihelion)
and l. 350-353 ("the direction of e is free"); M10 states the equality of the
radial and angular periods. Caveat: some distance-only laws do have spiral
solutions (Cotes's spirals for F ∝ 1/r³, or a fall to the centre for forces
steeper than 1/r³ at low L), but these are not orbits that keep returning, so
they are not the alternative to "the Earth returns to the same point".

The second sentence ("The two constants fix the size and the shape") is true
for the Kepler problem (E fixes a, then L fixes e) but does not explain the
closing: for a generic F(r) the same two constants fix r_min and r_max
and the path still does not close.

**Classification: confirmed error** (the stated alternative is not a
possible outcome for a bound orbit), with an unclear account of why the path
closes in the opening.
**Affected:** opening prose (no claim span).
**Smallest correction:** "A force that depends on the distance alone keeps a
planet between two distances, but in general the path turns a little on every
return and never closes, a rosette. For gravity a third conserved quantity
fixes the direction of the ellipse, so the path closes." **Changes:** **no**.
**Confidence:** high.

---

## 6. M8 4.2: the RK4 energy "decreases by a small fixed fraction at every step"

**Text.** `08-kepler-orbit/index.qmd:359-361`.

**Computed (`m8_rk4.py`, 100 steps per orbit, e = 0.5).** The relative energy
change per step ranges from −7.1e-6 to +1.5e-6 over one orbit (some steps near
aphelion gain energy); 87 % of the loss of an orbit comes from the ten steps
around perihelion; the loss per orbit is 2.947e-5, 2.949e-5, 2.950e-5: nearly
fixed per orbit, not per step. The oscillator's factor 1 − z⁶/72 of M5 holds
for constant z = ωΔt; on an eccentric orbit the local frequency varies along
the orbit.

**Classification: confirmed error (minor).** **Affected:** explanation prose.
**Smallest correction:** "Its energy decreases by a nearly fixed fraction
every orbit, most of it near the perihelion, where the step is coarsest
compared with the motion." **Changes:** **no** (the table already shows 3.0e-3
after 100 and 3.0e-2 after 1000 orbits). **Confidence:** high.

---

## 7. M8 6.1: the comb in the Verlet semi-major axis (Figure 3)

**Code.** `kepler_orbit.py:279-284` (`once_per_orbit`) samples the state at
t = kT of the exact period; `draw_orbit_thousand` plots the osculating a at
those samples; the comment at l. 375 mentions "the spikes of the top panel".

**Computed (`m8_comb.py`).** Within one orbit the osculating a of Verlet is
1.0000 at the perihelion and rises to about 1.0107-1.0110 within a few steps,
staying there for the rest of the orbit: its energy error is a band that
returns to zero at the perihelion (the energy is exact at the start state)
and is largest away from it. The once-per-orbit samples drift in true anomaly
relative to the precessing perihelion (−20°, −39°, −55° … in the first
samples) and pass the perihelion again every 64 orbits (samples 0-2, 62-65,
126-129, 190-193, …: 64 samples with a < 1.005, in 16 dips). So the dips to
1.000 are the samples that fall near the perihelion, a sampling artefact of
the energy band; the width, 1.1 %, equals the Verlet energy band of the table
(1.1e-2), since δa/a = −δE/E.

**Page.** Caption "Velocity Verlet keeps the size of the ellipse" (true, to
1.1 %); alt text "The velocity Verlet curve stays close to one throughout" (it
sits at 1.011 with sharp dips to 1.000); no sentence explains the dips.

**Classification: unclear explanation.** **Affected:** prose after the
figure, alt text. **Smallest correction:** one sentence: "The Verlet curve sits
1.1 % above the truth, the width of its energy band, and dips to the truth
whenever the once-per-orbit sample falls near the perihelion, where the band
closes; the dips are the sampling, not the orbit." Alt text: "stays about one
per cent above one, with short dips to one about every sixty orbits".
**Changes:** **no**. **Confidence:** high.

---

## 8. M8 7.2: "follows the planet more closely for a year and loses it within a century"; exercise 2 "needs the whole orbit"

**Computed (`m8_pos.py`, distance to the exact Kepler position, AU).**

| orbits | 1 | 10 | 30 | 100 | 300 | 1000 |
|---|---|---|---|---|---|---|
| velocity Verlet | 0.18 | 1.32 | 1.99 | 1.53 | 1.60 | 0.92 |
| RK4 | 0.0005 | 0.027 | 0.22 | 1.54 | 0.05 | 1.91 |

RK4 is 360 times closer after a year and has lost the planet (1.5 AU, the
size of the orbit) after a hundred orbits; the 0.05 at 300 orbits is a chance
re-alignment of a planet that is several orbits ahead. The opening sentence
is true. It is not a claim span, and the table gives the semi-major axis, not
the position, so its evidence is not on the page.

Exercise 2 (rendered l. 1072): "The simulation of the bound case needs the
whole orbit to confirm what the two conserved quantities said from the first
state." The run lasts 30 years of a 45-year orbit and reaches the farthest
distance 24.6 AU = 2a − r_p (a = 12.56 AU, r_p = 0.5 AU): it confirms the turn
at aphelion. The sentence says what a confirmation would need; it does not
claim that the run gave it.

**Classification: unfounded review finding** (both sentences are correct;
only optional: name the evidence, for example "the position error of RK4
reaches the size of the orbit within a hundred orbits", or say "the run of
thirty years shows the turn at aphelion").
**Changes:** **no**. **Confidence:** high.

---

## 9. M9 7.2: the Lyapunov estimates and their wording

**Text.** Explanation `13-double-pendulum-chaos/index.qmd:197-199` ("its value
falls as the run lengthens, roughly as one over the time, towards zero"; the
chaotic one "settles near a positive value"); claim span l. 407-410 ("…the
estimate for the chaotic start is positive and steady"); prose l. 412-415
("the chaotic one from 1.28 to 1.27"); Limits l. 469-471 ("settles to a few
per cent between runs of different length and between steps").

**Rendered table.** Regular 0.022, 0.011, 0.010 /s at 25, 50, 100 s; chaotic
1.284, 1.156, 1.275.

**Theory.** With rescaling along the grown direction, the sum of the
logarithms telescopes: the estimate at time t is ln(|δ(t)|/d0)/t, with δ the
linearised separation. In a regular (quasi-periodic) motion |δ| grows about
linearly in t (shear between nearby tori), so the estimate falls as
ln(c t)/t, more slowly than 1/t, with plateaus where |δ| oscillates.

**Computed (`m9_lyap.py`, same estimator, same start, dt = 0.01).** Regular:
0.0222, 0.0110, 0.0102, 0.0063, 0.0034, 0.0035 at 25, 50, 100, 200, 400,
800 s; ln(d/d0) = 0.55, 0.55, 1.02, 1.27, 1.36, 2.78: falls to zero, with
plateaus, roughly as ln t / t. Chaotic on this machine: 1.284 (25 s), 1.358
(50), 1.332 (75), 1.370 (100), 1.415 (150), 1.415 (200), 1.370 (300), 1.298
(400). The spread over run lengths is about ±10 %, not "a few per cent".

**Classification: wording too wide.** "Roughly as one over the time" is not
what the table shows between 50 and 100 s (a 9 % fall); "from 1.28 to 1.27"
passes over the 1.156; "a few per cent" understates a ten per cent spread.
The claim's comparison (two orders of magnitude between the regimes) holds.
**Affected:** explanation, prose after the claim, Limits; the word "steady" in
the claim span is generous.
**Smallest correction:** "falls towards zero as the run lengthens, about as
the logarithm of the time over the time, with pauses"; quote all three
chaotic values; "varies by about ten per cent between runs of different length"
in Limits; optionally "steady to about ten per cent" in the claim span.
**Changes:** claim span only if "steady" is qualified; **no** value, output or
code. **Confidence:** high.

### N2 (new observation): the chaotic digits past about 30 s depend on round-off

The page's chaotic values at 50 and 100 s (1.156, 1.275) differ from this
machine's (1.358, 1.370) with identical code and inputs, while the 25 s value
agrees (1.284). A perturbation of the start by 1e-15 rad gives 1.129 and 1.170
(`m9_lyap2.py`). With λ ≈ 1.3 /s, a difference of 1e-16 grows to order one in
about 28 s, so beyond that the reference trajectory itself depends on the
platform's floating point. The same holds for the energy-scan rows at 2.0 and
2.5 rad (page 1.156/1.448 and 1.891/1.448 vs here 1.358 and 1.763/1.614).
Limits already says "not to the digits shown"; the correction of 9 is enough,
but the figure "1.28 to 1.27" and any per-cent statement should be read as one
sample of a fluctuating statistic.

---

## 10. M9 8.1: the hint "a regular start has an estimate that falls; a chaotic one holds"

**Rendered energy-scan table.** 0.5 rad 0.056 → 0.032; 1.0 rad 0.091 →
0.059; 1.5 rad 0.764 → 0.720; 2.0 rad 1.284 → 1.156; 2.5 rad 1.891 → 1.448.
The solution: falls by 43 % and 35 % at the two smallest angles; at 1.5 rad
"a factor of 8 larger, and nearly steady (6 % change)"; change "between the
second and the third". 2.5 rad falls by 23 %, which by the hint's criterion
alone could read as regular.

**Check.** The 2.5 rad and 2.0 rad starts are chaotic (estimates of order one,
far above the regular ones); the fall at 2.5 rad is the fluctuation of a
50-second finite-time estimate, of the size computed in 9 and N2 (on this
machine 2.5 rad gives 1.763 → 1.614, an 8 % fall; on the page 23 %). A
regular estimate falls toward zero, roughly halving per doubling of time
early on; a chaotic one fluctuates about a value of order λ.

**Classification: unclear explanation.** The answer is right, but the hint's
one criterion misclassifies a row of the table, and the solution relies on
the size (factor 8) without saying so or mentioning 2.5 rad.
**Affected:** hint and solution prose.
**Smallest correction:** hint "A regular start has an estimate that falls
towards zero, by about a half when the time doubles; a chaotic one stays near
a value of order one per second, within a fluctuation of ten or twenty per
cent"; one clause in the solution on the 2.5 rad row.
**Changes:** **no**. **Confidence:** medium-high.

---

## 11. M10 7.1: the normal-mode check described but not made

**Text.** `14-lagrangian-mechanics/index.qmd:324-329`: "The cell starts the
system in each of the two modes, compares the Lagrangian accelerations with the
closed-form −ω²x, and then simulates a general start…"; claim span l. 337-339
"The Lagrangian reproduces both normal-mode frequencies", evidence
`coupled-springs`.

**Code.** The cell `coupled-springs` (l. 331-335) only shows the listing of
`coupled_springs` (`src/pbc/mechanics/experiments/lagrangian_mechanics.py:102-117`),
which simulates one start [0.3, −0.1], [0.2, 0.5] with the Lagrangian and with
Newton's law for ten seconds and returns the largest path difference
(`path-gap`). No mode, no frequency, no table. The mode check exists only in
`tests/unit/test_lagrangian.py:57-64`
(`test_coupled_springs_have_the_normal_mode_frequencies`: in-phase stiffness
k, out-of-phase k + 2k_c, rel 1e-6).

**Physics.** The claim is true: the Lagrangian is quadratic, the
Euler-Lagrange accelerations equal the Newtonian ones for every state (the
unit test and the path agreement to round-off show it), so ω₁ = √(k/m) =
2.828 rad/s and ω₂ = √((k + 2k_c)/m) = 3.742 rad/s follow. But the page
describes a measurement it does not make, and the claim's evidence target is
a listing whose output is a path gap.

**Classification: confirmed error** (the page's description of its own cell
is false; the claim's evidence does not show the claimed quantity).
**Affected:** prose; claim span and its evidence.
**Smallest correction:** either (a) narrow the sentence to "simulates a general
start with the Lagrangian and with Newton's law and compares the paths", and
the claim span to "The Lagrangian gives Newton's equations for the coupled
springs", naming the unit test for the two frequencies; or (b) add the mode
comparison to `coupled_springs` with a small table (a code change and a new
executed output).
**Changes:** **yes**: the claim span in (a); code and executed output in (b).
**Confidence:** high.

---

## 12. M11 2.1: "The area is the product of the uncertainty in the position and in the momentum"

**Text.** `15-hamiltonian-mechanics/index.qmd:143-146`: "The area is the
product of the uncertainty in the position and in the momentum, so the flow
cannot reduce both, and the oscillator's ellipse is a curve that the area of
the blob cannot leave."

**Mathematics.** A region of area A lies inside its bounding box, so A ≤
(range of q)(range of p); for spreads as standard deviations of a uniform
blob, σ_q σ_p ≥ √det Σ ≥ A/(4π), with equality for an ellipse. The area is a
lower bound on the product, never equal to it in general; a sheared filament
(Figure 1 of the page) has the original area and a much larger product. The
conclusion "cannot reduce both" follows from the bound, not from an equality.
The last clause is not a consequence of area preservation: that a blob between
two energy curves of the oscillator stays between them is energy conservation
(each point stays on its ellipse).

**Classification: confirmed error** (a false equality; an unclear clause).
**Affected:** explanation prose. **Smallest correction:** "The area bounds the
product of the spreads in position and momentum from below, so the flow cannot
shrink both; it can only trade one for the other, as the filament shows." Cut
the ellipse clause, or say "each point stays on its energy ellipse, so the blob
stays in the band between them, which is energy conservation, not area".
**Changes:** **no**. **Confidence:** high.

---

## 13. M16 2.1: "inverted, and subtracted"

**Text.** `11-gravitational-wave-strain/index.qmd:308-310`: "the Livingston
series is shifted by the measured delay and, given the negative correlation,
inverted, and subtracted from the Hanford one, so that the signal adds".

**Code.** `gravitational_wave_strain.py:209-210`: `sign = -1.0 if
corr["correlation"] < 0 else 1.0`; `combined = white_big["H1"] + sign *
np.roll(white_big["L1"], -shift)`. With the negative correlation this is
H1 − L1: L1 inverted and added, which is the same as subtracted. Inverting
and then subtracting gives H1 + L1, which would cancel the signal (L1 ≈ −H1).

**Classification: confirmed error** (the disclosed processing describes the
opposite operation of the code). **Affected:** processing-disclosure prose.
**Smallest correction:** "inverted and added to the Hanford one (that is,
subtracted from it)". **Changes:** **no**. **Confidence:** high.

---

## 14. M16 7.1: the fit warning "the data do not determine chirp mass separately"

**Text.** l. 463-474: the profile interval 40.8 to 42.0; "The chirp mass and
the coalescence time are tied, because a heavier chirp that coalesces later
looks similar over a short window, and the printed ratio of the smallest to the
largest singular value of the scaled Jacobian measures how tied". Output:
"fit warnings: the data do not determine chirp mass separately (a combination
of them is not constrained)"; "smallest over largest singular value of the
scaled Jacobian: 1.6e-05". The next paragraph moves on without interpreting.

**Code.** `src/pbc/data/gwstrain.py:233-330` (`fit_chirp`): a profile over a
1-solar-mass grid with t_c minimised (bounded search), then `fit_curve`
(`src/pbc/data/fit.py:56-150`), which calls `scipy.optimize.least_squares`
with the default 2-point finite-difference Jacobian and flags a direction
whose scaled singular value is below 1e-4. The model `chirp_waveform`
(`src/pbc/mechanics/chirp.py:153-167`) is zero from t_c on, and the frequency
diverges at t_c; the whitening filter acts on the whole 1.5 s segment, so the
samples just before t_c, where the phase changes infinitely fast, leak into
the fit window.

**Computed (`m16_fit.py`, `m16_jac.py`, committed GW150914 sample).** The
local fit reproduces the page: Mc = 41.004, t_c = 18.70 ms, the same warning,
ratio 1.636e-5, reduced chi-square 0.85. Its covariance is absurd
(stderr of t_c 2.9e-9 s; Mc variance 1.5e-35, stderr set to inf). The
derivative with respect to t_c does not converge with the step: |∂m/∂t_c| =
3.0e3, 3.0e8, 1.6e7, 8.8e5, 4.6e4 for steps 1e-9 to 1e-5 s, and settles only at
2.3e3 for steps of 0.1 to 1 ms; χ²(t_c) at fixed Mc is rugged at the 0.1 ms
scale (1394.86, 1393.89, 1393.57, 1394.67, 1394.24 at t_c = 18.5 … 18.9 ms).
The derivative with respect to Mc is stable (2.648 for steps 1e-6 to 0.1). With
the Jacobian on the 0.1-1 ms scale: scaled singular ratio 0.20-0.22 (far above
1e-4), σ(Mc) = 0.61, σ(t_c) = 0.7 ms, correlation −0.79. A fine profile
(0.25 Msun steps) has its minimum near 41.5 and Δχ² ≤ 1 from about 40.7 to
42.0, the page's interval within its grid resolution; the Fisher σ of 0.61
gives a ±1σ width of 1.2, the same width.

So the warning is a numerical artefact of a model that is not smooth in t_c
at the scale of the default finite-difference step: the t_c column is
inflated by many orders of magnitude, and the scaled Mc direction looks
"undetermined" in comparison. Mc and t_c are correlated (−0.8), not degenerate.
The reader's concern (the interval used without interpreting the warning) is
founded; the right interpretation is that the warning is wrong, and the page's
sentence that the ratio "measures how tied" they are is wrong too.

**Classification: confirmed error.** **Affected:** the executed output (a
false diagnostic), the sentence that explains it, and the code that produces
the Jacobian.
**Smallest correction:** (a) give the Jacobian a physical scale for t_c
(`least_squares(..., diff_step=...)` of order 1e-2 relative for t_c, or a
tapered waveform before t_c so that the model is smooth), which removes the
warning and changes the printed ratio to about 0.2; or (b) keep the code and
say after the output that the warning comes from the finite-difference
derivative across the model's singular end, not from the data, and that the
profile is the statistic. (b) leaves a known-false diagnostic on a measured
lab; (a) is better but is a separately scoped change.
**Changes:** **yes** for (a): code and executed output (the interval should not
move beyond its grid resolution; to be verified). (b): prose only.
**Confidence:** high that the warning is an artefact; medium on the exact
repair.

### N1 (new): "a heavier chirp that coalesces later looks similar"

f(t) ∝ Mc^{−5/8}(t_c − t)^{−3/8}. Keeping the frequency at a time t while Mc
rises requires a smaller t_c − t: an earlier coalescence. The page's own
sensitivity table shows it (Mc 36.4 → t_c 27 ms; 37.8 → 25; 41.0 → 19; 41.4 →
19; 41.6 → 18), and so does the computed profile (t_c falls from 19.7 ms at
39.5 Msun to 17.4 ms at 43) and the correlation −0.79. **Confirmed error**
in the explanation (l. 470-471). Correction: "a heavier chirp that coalesces
earlier". No claim, value or output changes. Confidence: high.

---

## 15. M16 7.2: "The picture is good to within the spread of the table"

**Text.** l. 583-584 (plain words, after Limits): "The picture is good to
within the spread of the table and fails where the bodies touch." The claim
span (l. 536-541) gives 41 Msun, spread 36 to 42 over the analysis choices,
"32 percent above the published value", 31.2 Msun in the detector frame.

**Check.** 31.2 lies 4.8 Msun below the lowest usable row (36.4) of the
sensitivity table. The picture's mass is not good to within the spread; the
spread measures the dependence on processing choices, and the comparison
shows a bias larger than it (which the page itself discusses at l. 542-551).

**Classification: confirmed error** (the closing sentence contradicts the
page's own comparison). **Affected:** closing prose. **Smallest correction:**
"The picture reproduces the rise of the tone; the mass it gives is a third
above the published one, more than the spread of the table, and it fails where
the bodies touch." **Changes:** **no**. **Confidence:** high.

---

## 16. M16 7.4: "Earlier than that the signal is below the noise in a single cell"

**Rendered ridge table.** −0.06 … −0.01 s: strongest cell 40, 42, 44, 48, 52,
58 Hz; model 38, 40, 43, 46, 50, 56 Hz.

**Computed (`m16_ridge.py`, same spectrogram, reproduces −0.06 and −0.05).**
−0.07 s: 38 Hz (model 37), peak/median 10.4; −0.08: 38 (35), 8.0; −0.09: 40
(34), 3.6; −0.10: 102 (33), 3.0; −0.12: 96 (31); −0.14: 130 (30); −0.16: 98
(28). The track continues to about −0.08 s and is lost from −0.10 s.

**Classification: wording too wide (minor).** The statement is right from
about −0.1 s, not right after the earliest listed row. **Affected:** prose.
**Smallest correction:** "From about a tenth of a second before the event,
earlier times not listed, the strongest cell is a noise peak…" (or add the
rows, a code and output change). **Changes:** **no** for the wording.
**Confidence:** medium (the −0.07 and −0.08 cells sit near the lower band edge
and could partly be edge noise).

---

## 17. M12 7.1: half-power width defined on A²Ω², measured on A²

**Text.** `16-resonance/index.qmd:165-169`: absorbed power ∝ A²Ω², "falls to
half its peak value at Ω ≈ ω0 ± γ", Δω ≈ 2γ = b/m. Prose l. 408-413: width
0.411 against b/m = 0.400, Q 4.86 against 5.00, "a difference of 3%"; claim
span l. 414-417: "The quality factor read from the width of the simulated curve
is the one that the parameters give, to the accuracy of the sampling of the
curve".

**Code.** `src/pbc/mechanics/resonance.py:227-247` (`half_power_width`):
"the power is proportional to the amplitude squared"; it uses A².

**Mathematics.** For the power P ∝ Ω²A² = Ω²/((ω0² − Ω²)² + 4γ²Ω²), half power
is at |ω0² − Ω²| = 2γΩ, so Ω± = √(ω0² + γ²) ± γ and the width is exactly 2γ =
b/m (not an approximation). For A² the width differs at finite γ.

**Computed (`m12.py`, ω0 = 2, b/m = 0.4, the 43 samples).** Exact FWHM of
A²: 0.40415; of Ω²A²: 0.40000. Sampled A² (as the page): 0.41110, Q 4.865,
2.70 %; sampled Ω²A²: 0.40192, Q 4.976, 0.48 %. Of the 2.7 %, about 1.0 point
is the definition (A² instead of the power), 1.7 points the sampling; with the
power as defined, the sampling error alone is 0.5 %.

**Classification: confirmed error** (code measures another quantity than the
text defines; the claim attributes the whole difference to sampling).
**Affected:** the claim span's attribution; the explanation's definition or
the code.
**Smallest correction:** either measure the width on Ω²A² (code; the width
becomes 0.402, Q 4.98, "a difference of 0%" at the page's `.0%` format), or say
in the explanation and in the claim that the width is read off A², whose width
is 2γ only for weak damping (0.404 here), and that the rest is sampling.
**Changes:** **yes**: code and executed output in the first option; the claim
span text in the second. **Confidence:** high.

---

## 18. M12 7.2: "a quarter of a turn, 1.571 rad" is the constant π/2

**Text.** l. 364-366: "The delay passes through a quarter of a turn,
`quarter-turn` rad, at the natural frequency, as derived." Code
`resonance.py` (experiment) l. 286: `experiment.number("quarter-turn", np.pi / 2, ".3f")`.

**Check.** Ω = 2.0 = ω0 is one of the 43 sampled frequencies (computed), but
not among the printed third. The largest phase difference over all 43,
including ω0, is 3e-05 rad (rendered l. 458), so the simulated phase at ω0 is
1.5708 ± 3e-5 and rounds to 1.571 as well. The sentence is true for the
simulation; the number shown is the derived constant.

**Classification: unclear explanation** (the reader may take the printed
number as a simulated reading; it is not, though the simulated value agrees).
**Smallest correction:** "…the simulated delay at the natural frequency is a
quarter of a turn, π/2, within the 3e-05 rad above, as derived." (or print the
simulated phase at ω0: code and output). **Changes:** **no** for the wording.
**Confidence:** high.

---

## 19. M13 7.2: the closure "limited by the eight digits of the start"

**Code.** `many_body_gravitation.py:235-293`: period from a 0.002 scan and a
parabola; closure after 3000 RK4 steps; start from Simó's 8-digit values
(l. 56-61).

**Computed (`m13.py`).** Period 6.3259140112. Closure (largest coordinate
difference) at the page's period: 8.5e-10, 1.01e-9, 1.03e-9, 1.03e-9, 1.03e-9
for 1500, 3000, 6000, 12000, 24000 steps; full-state distance 2.4-2.5e-9 in
all. Minimising over the return time with 12000 steps: 1.98e-9. Perturbing the
start by 1e-9 raises the minimal return distance to 2.0e-8, by 1e-8 to 1.8e-7.
The closure does not depend on the step over a factor of sixteen and is not
limited by the period estimate; it moves with the start. The attribution is
right.

**Classification: unfounded review finding.** The reason the page gives (the
energy error) is indirect, as the reader says; optional: add "and the closure
does not change when the step is halved" (an output change if shown).
**Changes:** **no**. **Confidence:** high.

---

## 20. M15 7.2: "What the lab shows" generalises the residual slope

**Text.** `20-pendulum-measurements/index.qmd:542-546`: "The exact period
removes nearly all of the amplitude dependence … and leaves a slight rise with
amplitude, a few per cent of the slope". The claim (l. 325-332) is scoped to
the three air trials of the shortest length: slopes after correction 0.06 to
0.10 ms/deg. The data card (rendered l. 214): "The corrected period still
varies with amplitude by -0.17 to +0.41 ms per degree, without a common sign."

**Computed (`m15.py`, the committed sample, `amplitude_slope`).** After
correction, in ms/deg (and as a share of the slope before): len1 +0.096,
+0.086, +0.062 (3-7 %); len2 −0.071, +0.096, +0.042 (−13 to +11 %); len3
−0.188, +0.006, +0.098 (−21 to +6 %); len4 +0.138, +0.091, +0.071 (3-7 %);
len5 +0.345, −0.106, +0.171 (−7 to +22 %). Outside the shortest length the
residual has either sign and reaches a fifth of the slope; several first
trials cover only 11-24°, where a slope is poorly defined. (The card's
−0.17 to +0.41 comes from the dossier; my range on the sample is −0.19 to
+0.35, the same picture.)

**Classification: wording too wide.** **Affected:** "What the lab shows"
prose. **Smallest correction:** "…and, for the shortest pendulum, leaves a
slight rise with amplitude, a few per cent of the slope; at the other lengths
the remainder has either sign". **Changes:** **no**. **Confidence:** high for
the sign and size; medium for the exact range.

---

## 21. M15 8.1: "released at about 44°" vs 46°

**Text.** Exercise l. 600-601 and `amplitude_exercise`
(`pendulum_measurements.py:1006-1014`, `np.radians(44.0)`); the observational
claim (rendered l. 285): "released at 3.06 s from 46°, … amplitude falls from
43° to 26°".

**Computed.** Exact ratio and ms (T0 = 0.995 s): 43° 1.0364, 36 ms; 44°
1.0382, 38 ms (the page's output); 46° 1.0418, 42 ms. The conclusion ("tens of
milliseconds", the exact correction needed) holds for each.

**Classification: confirmed error (minor):** the exercise's angle matches
neither the release (46°) nor the first analysed amplitude (43°).
**Affected:** exercise text and its code. **Smallest correction:** "released at
46°" in the text and `46.0` in the code (output becomes 1.0418, 1.0403, 42
ms), or "its first analysed swing is 43°" with 43.0. **Changes:** **yes**:
code and executed output (and a value in the text). **Confidence:** high.

---

## 22. M15 6.2: caption "about a millimetre or less" vs 1.5 mm

**Text.** fig-length caption (l. 404): "both miss them by about a millimetre
or less"; the claim (rendered l. 676): largest residuals 1.5 mm (line) and
0.9 mm (physical pendulum), error bars at most 0.38 mm.

**Classification: confirmed error (minor):** the caption understates the
line's miss by half. **Affected:** caption. **Smallest correction:** "by up to
one and a half millimetres". **Changes:** **no**. **Confidence:** high.

---

## Notes on scope and uncertainty

- The M9 and M16 numbers beyond ~30 s of a chaotic run, and the M16 fit
  internals, were recomputed on this machine; the M16 fit reproduces the page
  to the printed digits (Mc 41.0, ratio 1.6e-05, the same warning). The M9
  chaotic rows past 30 s do not reproduce (N2), which is itself the point.
- No claim span's scope was found wrong in M8, M13, M15 (the claims are
  scoped correctly; the prose around them generalises).
- Findings that change a claim span: 2 (M6 7.1), 11 (M10 7.1, option a), 17
  (M12 7.1, option b), optionally 9. Findings that change code and executed
  output: 3 (code only, output unchanged), 14 (option a), 17 (option a), 21,
  and optionally 2, 11 (option b), 16, 18.
