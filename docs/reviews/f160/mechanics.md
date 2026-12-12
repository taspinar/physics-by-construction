# F160 assessment: Classical mechanics (17 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the three readers' full records (M1 to M6; M7 to M11 and M16;
M12 to M15 and M17).

## 1. Compact triage summary

**Scientific escalations after the independent check** (22 checked: 14
confirmed errors, 3 unclear explanations, 3 wordings too wide, 2 unfounded;
2 new findings).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| M6 | Claim: the lag grows "in proportion for every method"; RK4's lag changes sign and grows with the square | confirmed error | **claim text** |
| M10 | The text describes a normal-mode check the cell does not make (it exists only in a unit test); the claim cites it | confirmed error | **claim text**, or code and a new output |
| M12 | Half-power width defined on A²Ω², measured on A²; part of the 2.7 % Q difference is the definition, not the sampling the claim names | confirmed error | **claim text**, or code and output |
| M7 | The "momentum constant" column is "yes" through an `else True` branch, without a comparison (the stated fact is true) | confirmed error in the check | code only; output unchanged |
| M16 | The fit's warning "the data do not determine chirp mass separately" is a numerical artefact of the Jacobian; the interval 40.8 to 42.0 holds | confirmed error | code and output, or prose only |
| M15 | Exercise uses 44°, the page measures 46° (release) and 43° (first swing) | confirmed error, minor | code and output |
| M6 | RK4's drift order explained as "one higher than the order"; it is two | confirmed error | prose |
| M8 | Opening: a distance-only force "could just as well send a planet spiralling in or out" | confirmed error | prose |
| M8 | RK4 "loses a fixed fraction at every step" (some steps gain) | confirmed error, minor | prose |
| M7 | Exercise solution: pass-through rows described as "emerging moving forward" | confirmed error, minor | prose |
| M11 | "The area is the product of the uncertainty…" | confirmed error | prose |
| M16 | "Inverted, and subtracted" (the code inverts and adds) | confirmed error | prose |
| M16 | "Good to within the spread of the table": the published 31.2 lies outside 36 to 42 | confirmed error | prose |
| M16 (new) | "A heavier chirp that coalesces later": it coalesces earlier, as the page's own table shows | confirmed error | prose |
| M15 | Caption "a millimetre or less" against 1.5 mm in the claim | confirmed error, minor | caption |
| M9 | Lyapunov estimates said to settle more cleanly than the table shows; (new) chaotic digits after about 30 s depend on round-off | wording too wide | prose; optionally one word of a claim |
| M15 | "What the lab shows" generalises the residual slope beyond the shortest length | wording too wide | prose |
| M16 | "Earlier than that" | wording too wide, minor | prose |
| M8 | Unexplained comb in Figure 3 (a sampling artefact) | unclear explanation | prose, alt text |
| M9 | Exercise hint's criterion | unclear explanation | hint |
| M12 | "1.571 rad" printed from π/2 (the simulation gives the same) | unclear explanation | prose |
| M8 7.2, M13 7.2 | | **unfounded: the page is right** | none |

**Plain errors, confirmed on the page (necessary):** M2 "the next lesson"
means M4; M9 caption and alt text swap the dashed and dotted lines; M9
"thirty seconds" for a fifty-second run; M11 "the previous lesson" means
M9; M11 Figure 1's alt text describes a region that is not drawn; M4 an
equation cut off at 1280 px; M6 an unreadable axis (offset notation); M17
legend and alt text of the axis path.

**Recurring patterns (group findings):**

- Drawing functions and table formatting shown whole in almost every
  lesson; no lesson uses a Source link. M7: thirteen listings before the
  first result, code 56 % of the page. Drawing functions that hold a
  calculation that must stay visible: M3 `draw_convergence_of_the_range`,
  M4 `draw_oscillator_energy_growth`, M6 `draw_pendulum_energy`, M14
  `draw_limit_cycle`, M15 (residual and excess-length lines).
- Worked examples that end on a hedge or a pointer, with no conclusion
  (M4, M8, M10, M11, M13).
- Equations joined by `\qquad` and long chains that scroll on a phone,
  some wider than the column at 1280 px (M2, M4, M8, M9, M12, M14).
- Numbers printed in e-notation in prose ("3e+05 times").
- The lessons revised earlier under the teaching skill (M1, M3, M5) need
  only small corrections; M3 has a deferred leftover (Source links).
- Measured labs show the first observation late (M15 at 40 %, M16).
- New diagrams proposed: M12 a phase figure, M17 the vectors L, τ, dL.

**Site findings (central, recorded once):** the header says "lesson N of
56" for a course of 17 or 18 lessons; M15's data card stands open in full
and shows "equivalent-permission" as its licence; the slot title of M15
names accelerometer data the lesson does not use; the course introduction
does not name M15; M16 is the last slot of the course though its file is
number 11.

---

## 2. The independent scientific check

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

---

## 3. The readers' records

# F160 assessment: Classical mechanics, part 1 (M1 to M6)

Draft records, 2026-12-09, written against the rubric of 2026-12-09 (sections
0 and 0b govern). Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages
`https://taspinar.github.io/physics-by-construction/lessons/mechanics/<directory>/`
(the repository was at `094f0c1`) were fetched as HTML and read as rendered
text (executed numbers, tables, claim labels, captions, header and footer).
Full-page screenshots were taken with Playwright (Chromium) at 1280 px and
375 px and read in clipped parts (openings on the phone, every figure at both
widths, the wide equations); a probe measured page height, the height of all
code listings and figures, and every display equation or table that scrolls
sideways. Sources: each `index.qmd`; the experiment modules
`src/pbc/mechanics/experiments/{kinematics,newtons_laws,projectile_with_drag,harmonic_oscillator,numerical_integrators,energy_conservation}.py`
and the drawing functions in them; the plans `.agents/plans/527-m3-didactic-pilot.md`
(for the drawing-code decisions of F166); the course introduction (rendered
`courses/mechanics/`, generated from `site/introductions/mechanics.yaml`);
M7 (`mechanics/07-momentum-and-collisions`) as the successor of M6;
`src/pbc/authoring/path.py` for the header.

**Measured page balance** (code = summed height of all listings; figures = summed image height):

| Lesson | Height 1280 px | Height 375 px | Code blocks | Code share (desk) | Figures | Figure share (desk) | Sideways at 375 px (equations / tables) |
|---|---|---|---|---|---|---|---|
| M1 | 16 811 | 24 402 | 28 | 22 % | 3 | 5.0 % | 2 / 4 |
| M2 | 22 389 | 30 564 | 26 | 39 % | 3 | 4.2 % | 2 / 2 |
| M3 | 26 341 | 37 079 | 24 | 41 % | 4 | 4.8 % | 1 / 4 |
| M4 | 19 859 | 26 727 | 23 | 39 % | 4 | 6.8 % | 6 / 3 (one equation also at 1280 px) |
| M5 | 32 327 | 47 110 | 34 | 26 % | 4 | 5.4 % | 2 / 12 |
| M6 | 31 479 | 42 786 | 37 | 41 % | 4 | 4.6 % | 6 / 7 |

## Group and site findings

Site findings already known from the first group, seen again here (one line each):

- **S1 Navigation.** Previous/Next follow the global path; for M1 to M7 they happen to coincide with the course order (checked), so no harm here.
- **S2 Opening on a phone.** The first paragraph starts about 1 600 px down on all six (screenshot `M1-phone-00/01`).
- **S3 Wide tables and listings at 375 px.** All six; worst instances are named per lesson.
- **S4 Older figure style.** All simulated figures of M1 to M6 use `plt.subplots(figsize=(6.4, ...))` with hex colours, not the figure language; at 375 px the figures are 299 px wide and the labels of the conceptual diagrams (M1, M2, M5, M6 sketches) are a few pixels high (crop `c-phone-figs1.png`).

New site finding:

- **S5 Course position in the header is wrong for this course (confirmed).**
  - **Weakness:** Generated header contradicts the course page.
  - **Evidence:** Every header reads "Classical mechanics, lesson N of 56" (M1 "lesson 1 of 56" ... M7 "lesson 7 of 56"), while the course page says "18 of 18 lessons are published". `path.py` l. 1113 counts every lesson whose front matter says `course: mechanics`: 26 under `mechanics/`, 24 under `agents-llm/`, 6 under `lean/`.
  - **Action (E, outside the lessons):** Count the lessons the course page lists (the curriculum slots of the course), or decide which front matter is wrong; solved centrally.
  - **What stays:** The lessons.
  - **Priority:** desirable. **Status:** confirmed (rendered header and the generator).
- **S6 Slot title beside the lesson title.** The "Slot" row shows the curriculum title ("M2, Newton's laws"; "M3, Projectile motion with drag"; "M4, Harmonic oscillator") beside the page titles "Newton's laws as a first-order system", "Projectile motion with quadratic drag", "The harmonic oscillator". Same pattern as T0; optional, central (curriculum file). Status: confirmed.

Group findings (record once; lessons point here):

- **G1 Drawing code on the page, where the source link is now available.** M1 and M5 use `source_link(..., figure=True)`; M2, M3, M4 and M6 still show every `draw_*` function whole (14 listings, most of them before their figure). For M3 this is a recorded leftover: the F166 plan decided "Exact full ... a Source link when F175's forms reach the lesson" (`527-m3-didactic-pilot.md` l. 113 to 125); the forms have reached the course. Three drawing functions hold a calculation that must stay visible: M3 `draw_convergence_of_the_range` (the error against the extrapolated limit), M4 `draw_oscillator_energy_growth` (it runs two further simulations, 32 and 128 steps per period, and normalises the energy), M6 `draw_pendulum_energy` (the relative energy per method). Class B, desirable; per lesson below.
- **G2 Table formatting on the page.** In M2, M3, M4 and M6 most experiment functions are shown whole, and about half of each is the `experiment.table(...)` call with row tuples, formats and a caption the rendered table repeats. M1 and M5 already show exact selections of the computing lines. Class B, desirable; per lesson below.
- **G3 Stock sentence in the self-checks.** "The first assumption of the lesson that fails is the fifth one" (M1), "The first assumption that fails is the one about what 'accurate' means" (M5), "The assumption that fails is the one about what the energy measures" (M6). In M5 and M6 no listed assumption is meant; the sentence is a template that does not fit. Class A, optional.
- **G4 Older lessons not yet revised under the principles.** M2 and M4 had only the F115 prose pass; M6 has had none (last content features F19, F62, F63, F117). Their leftovers are the ones G1 and G2 name, plus long assumption lists before the explanation (M2, M4, M6). That M1, M3, M5 put the explanation first and M2, M4, M6 the assumptions first is not itself a finding.

---

## M1, Kinematics as a program (`site/lessons/mechanics/01-kinematics-as-a-program/`)

- **Slot:** M1, course lesson 1 (header: "1 of 56", S5).
- **Archetype:** model or simulation.
- **Earlier revisions:** F115 (voice pilot), F165 (didactic pilot under the teaching skill). Named in the authoring guide and in the teaching skill as an archetype example.
- **Central question:** Where is a thrown ball after a given time, when all the program knows is the start and the rule for the change, and how wrong is the program's answer?
- **Answer:** Explicit Euler is right in the velocity and lags in the position by exactly $-\tfrac12 a t \Delta t$ under a constant acceleration; in general its error is proportional to the step (first order), which both the ball and the shaking cart show.

### 1. Introduction
No finding. The first paragraph puts a question in the reader's terms ("Where is a thrown ball one second after it leaves the hand ...?") and says why it matters (a braking car, a rocket, "almost none of them has a formula"). The third paragraph is a short route, which the voice guide allows when the reader needs it.

### 2. Language
**Finding 2.1**
- **Weakness:** Template sentence (G3).
- **Evidence:** Self-check solution: "The first assumption of the lesson that fails is the fifth one".
- **Action (A):** "That is the fifth assumption: round-off is negligible only for steps that are not too small."
- **What stays:** The choices, the feedback, the solution's argument.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "Freeze the ball at one instant" makes the state a consequence of an observation; "Why too high? The step moved the ball for the whole time step with the speed it had at the start" gives the reason in words before the general derivation.

### 4. Mathematics
No finding. The summation to $-\tfrac12 a t_n \Delta t$ is shown step by step, and the local-to-global counting ("One power of $\Delta t$ is lost in the adding") is the important non-trivial step, motivated.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Selection ends inside an expression.
- **Evidence:** "Halving the time step": `excerpt(experiment.halving, lines=[(3, 3), (12, 12)])` shows the line `ball_errors[i - 1] / ball_errors[i] if i else None,` alone, a tuple element inside the table call, with a trailing comma and an `i` defined nowhere in the selection.
- **Action (B):** Show only line 3 (the errors) and state the ratio in the sentence before the table, or select the whole row tuple.
- **What stays:** The table, the sentence "Every halving of the time step halves the error", `final_error` shown whole.
- **Priority:** desirable. **Status:** confirmed (rendered listing).

The solution of exercise 2 shows `constant_jerk` whole, table call included (G2); minor in a solution.

### 6. Figures
No finding beyond S4. The three figures answer stated questions and are interpreted after them; the reference line of slope one is labelled as a reference.

### 7. Experiments and results
No finding. A prediction before the first step ("is the computed ball above or below the real one, and does its velocity differ?") and before the whole flight; every table is followed by its meaning; the round-off assumption is given a number where it is used.

### 8. Exercises
No finding. Three kinds: use the error formula for a design choice, break the exact-velocity property, keep one more term and see the error vanish. Each tests the central idea.

### 9. Connections
No finding. It hands off with the reason ("The next lesson lets the acceleration depend on the state ... then an exact answer to compare with is the exception").

### 10. The rendered page
No further finding. Order on screen is the order of the argument. At 375 px the Taylor pair and the cart pair (`\qquad`, 414 px in 318) scroll, as do the four tables slightly (365 to 376 px in 318), first columns visible (S3). Code share 22 %, the lowest of the group.

**Reading pleasure:** high: short sections, a hand calculation before the general case, and a conclusion that returns to the opening question. Nothing in particular hurts it.

**Keep:** the one step by hand with its prediction; "The velocities agree. The computed ball is 0.049 m too high."; the local/global counting; round-off given a number where the assumption is used; the closing paragraph "We can now say how wrong the program is".

---

## M2, Newton's laws as a first-order system (`site/lessons/mechanics/02-newtons-laws/`)

- **Slot:** M2.
- **Archetype:** model or simulation.
- **Earlier revisions:** F115 (prose only). Not redesigned under the teaching skill.
- **Central question:** How does a program compute a motion when the acceleration depends on the state, and how can such a simulation fail?
- **Answer:** Forces as functions of the state, summed by Newton's law into an acceleration, stepped by a fixed interface; on linear drag explicit Euler converges to first order but becomes oscillatory for $\Delta t > \tau$ and unstable for $\Delta t > 2\tau$, a property of the method, not the physics.

### 1. Introduction
No finding. The gap with M1 first ("Mechanics rarely works that way"), the reason for the three-part design (the F115 version), then the stake: "not slowly, through accumulated error, but suddenly".

### 2. Language
**Finding 2.1**
- **Weakness:** Broken hand-off (two introducing colons).
- **Evidence:** "The program": "Explicit Euler is the only one so far:" followed by a new paragraph "The table gives the inputs, the output, and their units ...:" and only then the listing.
- **Action (A):** Join into one sentence: "Explicit Euler is the only one so far; the table gives its inputs, ..."
- **What stays:** The annotated `euler_step` and its notes.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition
No finding. The three-moment sketch of weight and drag before the exact solution, and "the distance from the terminal velocity" as the substitution that makes the solution obvious.

### 4. Mathematics
**Finding 4.1 (observation)**
- **Weakness:** Decorative prediction (answer before the question).
- **Evidence:** "What explicit Euler does to it": "Before reading on, predict ... On which side of the terminal velocity does each new value land ...? For $\Delta t > \tau$ the factor is negative ..." The answer follows in the same paragraph.
- **Action (C):** Ask the question there and answer it with the large-step table (see 7.1), so the prediction meets the evidence.
- **What stays:** The derivation of $(1-\Delta t/\tau)^n$, the claim and its scope.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_forces_on_a_falling_particle` (40 lines of arrows and labels) stands between the update rule and its sketch, the exact case the teaching skill names for M1; `draw_fall_with_linear_drag` (25 lines) and `draw_throw_with_linear_drag` (29 lines) stand before their figures. Read first: none computes anything (the drag-free path is computed in `throw`, which stays).
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** The figures, captions, alt texts; "The arrow lengths are drawn by eye".
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `falling_particle` (24 lines, 17 of them the table call), `convergence` (30 lines), `large_steps` in exercise 1.
- **Action (B):** Exact selections: the two simulation lines of `falling_particle`, the `errors` and `orders` lines of `convergence`, the `runs` line of `large_steps`; the rest behind "Full function".
- **What stays:** `formula_gap` and `final_errors` shown whole (they are the check), the setup region, `throw` whole.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
No finding beyond S4. The force sketch passes the diagram remove test (three moments, three kinds of arrow told apart by line style).

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** The failure the opening promises is shown only in an exercise solution.
- **Evidence:** Introduction: "The comparison also shows a new way for a simulation to fail ... and the lesson is about telling the two apart." The worked examples show only stable runs; the instability appears as a derivation, a claim whose evidence (`large-step-velocity`) is the table inside the solution of exercise 1, the self-check, and exercise 1: four statements of one point, with the only evidence hidden behind "Solution".
- **Action (C):** Move the large-step run (`large_steps` and its table) into the worked examples, after the convergence table, with the prediction of 4.1 before it; keep exercise 1 as the 5 s case or as the step for a given factor.
- **What stays:** The claim, its scope and evidence label, the table and its numbers, the self-check.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises
No finding beyond 7.1. Exercise 3 (the spring) is a good bridge: it produces the puzzle M4 opens with.

### 9. Connections
**Finding 9.1**
- **Weakness:** Wrong pointer to the next lesson.
- **Evidence:** Limits, last bullet: "The spring of the last exercise shows that explicit Euler misbehaves on an oscillation, but the lesson does not derive by how much; the next lesson does." The next lesson is M3, projectile motion with drag; the derivation is in M4, as the exercise's own solution says ("the harmonic oscillator lesson derives by how much").
- **Action (A):** "... the harmonic oscillator lesson does."
- **What stays:** The bullet's content.
- **Priority:** necessary (a factual error on the page). **Status:** confirmed.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Equation that scrolls at phone width.
- **Evidence:** The Euler factor equation (`\qquad\text{so}\qquad`, 617 px in 318) and the position formula (333 px) scroll at 375 px; the convergence table is 466 px.
- **Action (B):** Split the factor equation into an `equation-pair` (the one-step relation; the $n$-step result).
- **What stays:** Both equations.
- **Priority:** desirable. **Status:** confirmed.

Balance: code is 39 % of the desktop height, figures 4.2 % (items 5.1, 5.2). Seven assumptions (about 1 250 px desktop, 2 450 px phone) come before any physics; assumption 4 alone carries Reynolds number, Stokes' law and the drag coefficient. Not a separate finding: shortening its first reading to the condition (creeping flow; the numbers are chosen, not real) is the same move as T0, 7.1, and optional here.

**Reading pleasure:** good in the prose (the opening, "a stronger statement than 'the error is small'"); the page reads heavier than M1 because three drawing listings and two table calls stand between the reader and the results.

**Keep:** "Mechanics rarely works that way"; the substitution $\mathbf u = \mathbf v - \mathbf v_T$; the factor $1-\Delta t/\tau$ against $e^{-\Delta t/\tau}$; the formula check to round-off; "the simulation reports its own time step, not the motion"; the hand-off "the next lesson shows how to trust a simulation without it".

---

## M3, Projectile motion with quadratic drag (`site/lessons/mechanics/03-projectile-motion-with-drag/`)

- **Slot:** M3.
- **Archetype:** model or simulation.
- **Earlier revisions:** F115 (voice), F166 (didactic pilot). Archetype example in the authoring guide.
- **Central question:** At what angle should a ball be thrown to go furthest when drag grows with the square of the speed, and why should a simulation's answer be believed when no formula exists?
- **Answer:** For this tennis ball (launch at about its terminal speed) the best angle is 40.5°, below 45°; it is believed because the simulation reproduces the drag-free limit with the predicted error, approaches the terminal speed, and converges at first order (Richardson), which says the program solves its equations, not that they describe a real ball.

### 1. Introduction
**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Third paragraph: "So the lesson keeps that question in view and works towards it in three steps. It first throws one tennis ball ... It then checks ... Only then does it ask ..." followed by the model's assumptions and pointers to Assumptions and Limits. The first two paragraphs already carry the question and the stake ("only worth as much as our reason to trust the simulation").
- **Action (A):** Keep one sentence of it (first a look, then the checks, then the answer) and the sentence on the model; cut the rest, which "Two questions now stand ..." and "How to trust a simulation without one" say again in place.
- **What stays:** Paragraphs one and two; the pointers to Assumptions and Limits as a clause.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language
**Finding 2.1**
- **Weakness:** Mechanics of the cell in the prose (before the question's result).
- **Evidence:** "The range against the launch angle", second paragraph (about 15 lines): `scan_dt`, `minimize_scalar`, "gives it the range with the opposite sign", `bounds`, `xatol`, the grid spacing.
- **Action (A):** Keep the error of the scan step (about 1 cm) and that a minimiser places the angle to a tenth of a degree; move the description of `minimize_scalar`'s arguments into a note on the `best_angle` listing (annotated excerpt).
- **What stays:** The prediction paragraph before it, the error estimate, the listings.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "A ball thrown much more slowly than its terminal speed hardly notices the air" makes $v_T$ the natural scale before any run, and the prediction weighs two effects in words ("a steeper throw flies longer, ... but a flatter throw also climbs less").

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Derivation placed in the assumption list, reached by a forward pointer.
- **Evidence:** "A first look": "That bound is $m/(c\,v)$, derived under Assumptions (below, item five)"; assumption 5 holds the linearisation $c(v+\delta v)^2 \approx cv^2 + 2cv\,\delta v$ and the time constant $m/(2cv)$.
- **Action (C):** Move the four-line linearisation to the first look where the bound is used (or to "How to trust a simulation"); leave assumption 5 as its condition with a pointer.
- **What stays:** The derivation, the bound, the number "2.2 s".
- **Priority:** optional. **Status:** unconfirmed.

"Finding the ground" (the interpolation remainder) is optional depth on the main route; it is short and supports the "small interpolation error" of the first check, so it is not a finding.

### 5. Displayed code
**Finding 5.1 (leftover of F166)**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_drag_against_speed` (34 lines), `draw_throw_with_and_without_drag`, `draw_range_against_angle` (31 lines) shown whole, each introduced by a sentence that says it computes nothing ("it draws the two shapes and computes nothing the lesson uses"). The plan of F166 deferred the link until the forms were available.
- **Action (B):** `source_link(..., figure=True)` under these three, and drop the three introducing sentences; for `draw_convergence_of_the_range` keep an exact selection of the `np.abs(ranges - best_estimate)` line and the reference line.
- **What stays:** All figures and captions; the transformation in the convergence figure; "the dashed line marks 45° and is not a result" as a clause after the figure.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `throws` (27 lines), `drag_free_convergence`, `richardson` (34 lines; the computing lines are 5), `longest_throws`, `refine`, `steel_and_tennis`.
- **Action (B):** Exact selections of the computing lines (`richardson`: `ranges`, `differences`, `orders`, `limits`, `best_estimate`, `error_estimate`).
- **What stays:** The program section (force, launch, fly, landing, range), `best_angle` whole.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
No finding beyond S4. The convergence figure states that only the slope of the reference line counts; the range-against-angle figure is read after it ("lopsided").

### 7. Experiments and results
No finding. The first look before the checks, the checks in order with their predictions ("about $v_x\,\Delta t$"), a deliberate prediction before the angle scan, and a conclusion that answers the opening question and names its scope ("the answer belongs to a model without spin or wind").

### 8. Exercises
No finding. The other limit, the cost of a digit, and the steel ball that makes $(v_0/v_T)^2$ the one number that matters: three kinds, all on the central idea.

### 9. Connections
No finding. "Everything the previous lessons compared their simulations with is gone" and the pointer to the integrators lesson in exercise 2.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Richardson pair scrolls at phone width.
- **Evidence:** The two Richardson formulas joined by `\qquad` inside the list item: 489 px in a 284 px column. The Richardson table is 503 px wide in 318.
- **Action (B):** `equation-pair` for the two formulas.
- **What stays:** Both formulas.
- **Priority:** desirable. **Status:** confirmed.

Balance: the longest explanation of the group (about 8 500 px desktop before Assumptions); code 41 %, figures 4.8 %. Order on screen is the order of the argument.

**Reading pleasure:** the most engaging question of the group and a real conclusion; what hurts is length: four drawing listings and the cell-mechanics paragraph slow the walk to the answer.

**Keep:** "it is only worth as much as our reason to trust the simulation"; the predicted drag-free error from M1's lag; the two questions (does the program solve the equations; do they describe a ball); the prediction weighed both ways; the final paragraph; the self-check on what convergence shows.

---

## M4, The harmonic oscillator (`site/lessons/mechanics/04-harmonic-oscillator/`)

- **Slot:** M4.
- **Archetype:** model or simulation (derivation first, then the check).
- **Earlier revisions:** F115 (prose only). Not redesigned under the teaching skill.
- **Central question:** Where does the extra energy come from when explicit Euler simulates a frictionless spring?
- **Answer:** From the step: it moves along the tangent of the energy ellipse and so lands on a larger one; exactly, $E_{n+1} = (1+\omega^2\Delta t^2)E_n$ for every state and step, which the program reproduces to round-off; a finer step slows the growth but never removes it.

### 1. Introduction
**Finding 1.1**
- **Weakness:** Result stated before the question can be felt (noted in the voice audit, partly remaining).
- **Evidence:** Second paragraph asks the right question ("Where does the extra energy come from?") and answers it at once: "From the update rule alone, one step multiplies the energy of the oscillator by $1 + \omega^2\Delta t^2$ ... We derive that factor, see the program reproduce it to round-off, and measure ...".
- **Action (A):** End the paragraph on the question and the promise that the amount can be computed exactly; let the factor appear first in the derivation.
- **What stays:** The first paragraph; the pointer to the Lean proof.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language
**Finding 2.1**
- **Weakness:** Repetition and needlessly defensive hedge in the conclusion; ends on pointers to exercises.
- **Evidence:** Last paragraph of the worked examples: "Here the energy, which the physics conserves, could be checked at every step. Here, for explicit Euler on a linear spring, the drift changes with the time step ... Whether the same check would serve for another method or another force is a possibility that needs further checks; this lesson does not show it. And a method that feeds energy in can hide a real loss, as the second exercise shows. What it costs to hold the growth to one per cent is the first exercise."
- **Action (A):** End on the answer (the tangent step, the factor, "the physics does not know the time step, so the drift belongs to the method") and a hand-off with its reason: the next lesson asks which method keeps the energy; drop the hedge without a condition and the exercise pointers.
- **What stays:** The first two sentences of the paragraph; the Limits bullets.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 2.2**
- **Weakness:** Cryptic sentence.
- **Evidence:** Assumption 6: "the longest run on this page stays far above it, so that the deviations shown are round-off and the growth shown is the method." It is not clear what stays above what.
- **Action (A):** Say it plainly: the growth after the longest run is many orders above the round-off, so the deviations of the ratios are round-off and the growth is the method.
- **What stays:** The assumption.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "A straight line that touches an ellipse lies outside it everywhere else, so wherever the step starts, it ends on a larger ellipse": the picture before the algebra, then the algebra "says how much".

### 4. Mathematics
No finding. The expansion with the cancelling cross terms is shown, and their cancellation is given a reason; the rotation-and-stretch form adds the phase lag. In exercise 2 the damped solution is "as substitution ... confirms"; acceptable in a solution.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1), with one hidden calculation.
- **Evidence:** `draw_oscillator_energy_ellipse` before the conceptual sketch; `draw_oscillator_position`, `draw_oscillator_phase_space` (its only transformation, `set_aspect(1 / omega)`, is stated in the prose) and `draw_oscillator_energy_growth`, which runs two further simulations (32 and 128 steps per period) and divides the energy by the initial energy.
- **Action (B):** Source links for the first three; for `draw_oscillator_energy_growth` an exact selection of the loop's `run = simulate(...)` and `growth = energy(...) / initial_energy` lines.
- **What stays:** Figures and captions; "The axes are scaled so that the exact orbit is a circle".
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `three_periods`, `energy_growth`, `damped_excursions` shown whole with their table calls.
- **Action (B):** Exact selections of the computing lines.
- **What stays:** `energy_ratios` whole (it is the evidence of the claim), the program section.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
No finding beyond S4. Four figures, each answering a stated question (growth in time, the spiral, the straight line on a log axis).

### 7. Experiments and results
No finding. The derivation gives a prediction that can fail before the first cell ("the amplitude should grow at every swing, never shrink"); a prediction before the halving table; the claim is stated as stronger than "a small error" and earns it.

### 8. Exercises
**Finding 8.1**
- **Weakness:** Solution prose heavier than its question.
- **Evidence:** Exercise 2 solution, about 25 lines on the envelope $\sqrt{1+(\gamma/\omega_d)^2}e^{-\gamma t}$ and where the peak falls in each window, before the table that makes the point ("Nothing in the output gives it away").
- **Action (A):** Keep the cancelling rates, the exact solution and one sentence on how the real amplitude is measured; move the envelope discussion into a note under the table or cut it.
- **What stays:** The exercise, the table, its numbers, the conclusion "the only way to catch it is to change the step and look again".
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections
No finding. It opens from M2's last exercise and hands off to the method change; the Limits pointer "other forces, such as the pendulum at large amplitude ... the numerical integrators lesson measures them" places the pendulum in M5 where it is M6; a clause, optional, not recorded separately.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Equation cut at desktop width and six equations that scroll on a phone.
- **Evidence:** The rotation-matrix equation is 675 px in a 644 px column at 1280 px: "tan φ = h" is cut at the right edge (screenshot `M4-desk-03`). At 375 px also the equation of motion (473 px), the exact solution pair (539 px), the Euler pair (367 px) and the energy expansion (639 px) scroll.
- **Action (B):** Put "with $\tan\varphi = h$" in the sentence after the matrix equation; `equation-pair` for the three `\qquad` pairs.
- **What stays:** Every equation.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 39 %, figures 6.8 %; order on screen follows the argument.

**Reading pleasure:** the tangent picture is one of the best passages of the course; the page is lowered by the ending (2.1) and by the listings before each figure.

**Keep:** "The particle that came back further out is the puzzle of this lesson"; the tangent argument; the rotation-and-stretch form; "a stronger statement than a small error"; exercise 2, a simulation that hides the damping.

---

## M5, Numerical integrators (`site/lessons/mechanics/05-numerical-integrators/`)

- **Slot:** M5.
- **Archetype:** model or simulation.
- **Earlier revisions:** F115 (voice), F167 (didactic pilot). Archetype example; cited in the visualization skill.
- **Central question:** Which integrator should a simulation use, given how fast its error shrinks, what it does to the energy over a long run, and what a step costs?
- **Answer:** Order 1, 1, 2, 4 for explicit Euler, symplectic Euler, Verlet, RK4; the symplectic methods keep the energy in a band that does not widen, RK4 drains it slowly, explicit Euler grows it; hence RK4 for an accurate state over a short run, Verlet for the energy over a long run, never explicit Euler on an oscillation.

### 1. Introduction
**Finding 1.1**
- **Weakness:** Roadmap paragraph (fourth paragraph of the opening).
- **Evidence:** "The lesson takes the shortest route to that rule. The four update rules come first, ... The integrator explorer then lets you ... The worked examples measure ... The derivations ... are in a section of their own". Four paragraphs before the first heading; the third already frames the lesson with three questions.
- **Action (A):** Keep the sentence that sends the complex-number derivations to the depth section (it tells the reader which prerequisite is only for the depth); cut the rest.
- **What stays:** Paragraphs one to three.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language
**Finding 2.1**
- **Weakness:** Template sentence (G3).
- **Evidence:** Self-check solution: "The first assumption that fails is the one about what 'accurate' means". No assumption of the list is about it.
- **Action (A):** Cut the sentence; the next clause ("bounded energy error and small position error are different properties") says it.
- **What stays:** The solution and its numbers.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "Each rule below answers one question: where should the rates of change be taken"; the ordering diagram makes the one arrow that differs the point.

### 4. Mathematics
No finding. The main route gives the results; the depth section derives the factors, the determinant-one matrices and the modified energies, each checked against the runs. The RK4 general order is honestly measured, not derived ("several pages of algebra").

### 5. Displayed code
**Finding 5.1 (observation)**
- **Weakness:** Block without a purpose.
- **Evidence:** "The runs behind the figure ... come from the cell below": the region of `run` shows `explorer = explorer_data(mass=mass, k=k)` and `experiment.widget(...)`, orchestration; the runs are in `pbc.mechanics.explorer`.
- **Action (B):** Replace by a source link to `explorer_data`, or keep the sentence alone.
- **What stays:** The sentence that the script computes no physics; the three tables.
- **Priority:** optional. **Status:** confirmed.

The steppers with notes are exemplary code display.

### 6. Figures
No finding beyond S4 (hex colours, no figure language). The convergence figure is the skill's own good example.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Prediction moment buried in a paragraph of numbers.
- **Evidence:** "Energy over a long run", the paragraph after the energy-formula table: band limits, RK4 drain, the thousand-period set-up, then "Before reading the table, consider whether staying within an energy band also keeps a method in time with the exact oscillation" as its eighth sentence.
- **Action (C):** End the paragraph after the RK4 drain; give the long run its own short paragraph that opens with the question.
- **What stays:** All numbers and the claim.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises
No finding. At the limit, a velocity-dependent force, equal cost: three kinds, all on the three questions.

### 9. Connections
No finding. It names M4's factor and M2's interface and instability; M6 is prepared in assumption 1 and Limits ("the next lesson looks at a pendulum").

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Wide claim table hidden at phone width (S3, worst instance of the group).
- **Evidence:** `error-orders` has nine columns: 778 px in 318 px at 375 px; the RK4 column and its order, which the claim "one, one, two, and four" reports, are off-screen. Twelve tables scroll at 375 px in all.
- **Action (C):** Split `error-orders` by method pair or transpose it (rows = method), recording the executed-output diff.
- **What stays:** Every number.
- **Priority:** desirable. **Status:** confirmed.

Balance: the longest page of the group (32 327 px desktop, 47 110 px phone), but code is only 26 %: the length is prose, tables and the depth section, which is labelled and linked. A reader does feel the length.

**Reading pleasure:** high for a long page: the million-orbit opening, the single-arrow diagram and the rule in bold give it a shape; the dense middle of the long-run example is the slow part.

**Keep:** the three questions "not a ranking"; the annotated steppers; the ordering diagram; "Surviving is not the same as being accurate"; the rule of the lesson; the self-check on bounded energy and phase.

---

## M6, Energy conservation (`site/lessons/mechanics/06-energy-conservation/`)

- **Slot:** M6.
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the principles (F19, F62, F63, F117).
- **Central question:** How can a simulation of a motion without a closed form (the pendulum at large amplitude) be trusted?
- **Answer:** By the drift of the energy, which needs no solution, shrinks at (at least) the order of the method, and catches a change in the kind of motion (explicit Euler over the top); but it cannot see a phase error, which only a comparison in time shows.

### 1. Introduction
**Finding 1.1**
- **Weakness:** The opening misstates what came before.
- **Evidence:** First paragraph: "Every check so far did that: the parabola of the first lesson, the fall with linear drag, the cosine of the oscillator. ... The question of the lesson is how to trust a simulation of a motion that nothing can be compared with." M3's whole subject was trusting a simulation with no closed form (limiting cases, convergence, Richardson); the course introduction says so.
- **Action (A):** Name M3's checks and say what the energy adds: a check during the run, needing no reference run, that sees a change of the kind of motion.
- **What stays:** The pendulum as the simplest force with no solution; the question.
- **Priority:** desirable. **Status:** confirmed (M3's text).

### 2. Language
**Finding 2.1**
- **Weakness:** Needlessly defensive wording (a run of hedges).
- **Evidence:** "Energy drift as a diagnostic" (explanation): "whether the pendulum behaves alike is a question for the measurement, and the lesson claims the band only for the runs it makes. The theory that predicts such a band ... holds for times that are long but not infinite, and is outside this lesson." and "Whether the observed order equals the order of the method is something the table shows, not something the lesson assumes." The same scope is in Limits.
- **Action (A):** State the expectation once with its condition ("on the oscillator the band does not grow; the runs test whether the pendulum's does") and leave the scope to Limits.
- **What stays:** The backward-error-analysis remark as a clause, the Limits bullets.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 2.2**
- **Weakness:** Template sentence (G3).
- **Evidence:** Self-check solution: "The assumption that fails is the one about what the energy measures".
- **Action (A):** Cut; the following clause carries the point.
- **What stays:** The solution.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "The sine is smaller than its argument, the force is weaker than the linear one, and the bob takes longer to come back" before the elliptic integral; the separatrix explained as a change of kind of motion.

### 4. Mathematics
**Finding 4.1 (SCIENTIFIC)**
- **Weakness:** An explanation that does not give the observed power for the method it explains.
- **Evidence:** After the drift-orders table (observed RK4 order 4.85 to 4.95, "falls by about 30"): "For the oscillator the previous lesson derived that one step multiplies the energy by a factor that differs from one by a power of the step one higher than the order of the method, and a number of steps proportional to the inverse step then gives the power the table shows." M5 derives $|R(iz)|^2 = 1 - z^6/72 + \dots$ for RK4: two powers above the order 4, which gives $\Delta t^5$ over a run. "One higher" fits explicit Euler ($1+z^2$, order 1) but would give $\Delta t^4$ for RK4, not the table's 5.
- **Action (E):** Check against M5's depth section; if confirmed, the reason sentence changes (for RK4 the factor differs from one by $\Delta t^{6}$, two above the order). Separately scoped, as it changes a stated reason.
- **What stays:** The claim label and its numbers; the Limits bullet "Why it is about five, not four, is derived for the oscillator only".
- **Priority:** necessary. **Status:** unconfirmed.

The elliptic-integral derivation and the one-step energy formula show their non-trivial steps; both are good.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1), one with a calculation.
- **Evidence:** `draw_energy_bands` (before the sketch), `draw_pendulum_swings` (reruns three simulations; normalises angle by amplitude and time by $T_0$, both stated in the caption), `draw_pendulum_energy` (computes the relative energy per method), `draw_pendulum_over_the_top`.
- **Action (B):** Source links for the sketch, the swings and the over-the-top figure; an exact selection of the `energies = mechanical_energy(...)` and `energies / energies[0]` lines of `draw_pendulum_energy`.
- **What stays:** Figures, captions.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2) and region snippets of `run`.
- **Evidence:** `period_table`, `twenty_swings`, `drift_orders`, `step_energy_gain`, `period_lag`, `near_the_top` and exercise functions shown whole with their table calls; three one- or two-line regions of `run` (`euler-ratio`, `bottom-speed`, `over-the-top`) each with a header, two "not shown" notes and a link. 37 blocks, the most of the group.
- **Action (B):** Exact selections of the computing lines; replace the `run` regions by the formula in the sentence (the bottom speed is $\sqrt{2gL(1-\cos\theta_0)}$) or keep them only where the number is a transformation the reader needs (the Euler ratio).
- **What stays:** The energy module and the pendulum module, shown whole with their notes.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
**Finding 6.1**
- **Weakness:** Unreadable axis in the RK4 panel.
- **Evidence:** Figure of the energy over twenty swings, RK4 panel: offset notation "1e−6+9.9999e−1" with ticks 8.75 to 10.00 (crop `c-desk-figs.png`); the reader cannot read the slow loss the caption names.
- **Action (D):** Plot the energy relative to the start minus one (or switch off the offset), same values.
- **What stays:** Data, panels, caption.
- **Priority:** desirable. **Status:** confirmed.

**Finding 6.2**
- **Weakness:** Legend over the data; the point squeezed by the scale.
- **Evidence:** Over-the-top figure: the legend covers the first seconds of both curves; with a vertical range of −3 300° the Verlet swing and the ±180° lines are a thin band at the top, so "passes the dotted line" is hard to see.
- **Action (D):** Legend outside the data; a second panel or an inset limited to ±200° for the first swing, same values.
- **What stays:** The runs, caption, alt text.
- **Priority:** optional. **Status:** confirmed.

### 7. Experiments and results
**Finding 7.1 (SCIENTIFIC, observation)**
- **Weakness:** Claim wider than the displayed evidence for one method.
- **Evidence:** Claim "The lag grows in proportion to the number of swings for every method" (scope: the three stable methods); the RK4 row of `period-lag` reads 0.00, −0.01, −0.02 ms after 5, 10, 19 swings, at the resolution of the table.
- **Action (E):** Check the unrounded RK4 lags (or the test behind the claim); if proportionality holds, show the RK4 row in µs; otherwise narrow the scope to the two symplectic methods.
- **What stays:** The table and the other two rows; the interpretation that the energy band does not see the lag.
- **Priority:** desirable. **Status:** unconfirmed.

The examples are otherwise well framed: a prediction at "What the energy does not see" ("Is the simulated motion right to that accuracy?"), and "The error is not a digit; it is the kind of motion."

### 8. Exercises
No finding. The one-per-cent amplitude, the energy balance with drag, the step for a stated drift: three kinds, all on the diagnostic.

### 9. Connections
Finding 1.1 covers the predecessor. M7 takes over the drift ("its drift is the diagnostic of the previous lesson"); no link needs forcing from M6.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Wide tables and equations at phone width (S3).
- **Evidence:** At 375 px the drift-orders table is 759 px and the step-energy-gain table 771 px wide in 318 (the RK4 order of the claim off-screen); six equations scroll, e.g. the period with $K(m)$ (568 px) and the potential/energy pair (498 px).
- **Action (C/B):** Transpose or split the two tables (executed-output diff recorded); `equation-pair` for the `\qquad` pairs.
- **What stays:** Every number and equation.
- **Priority:** desirable. **Status:** confirmed.

Balance: 31 479 px desktop, code 41 %, figures 4.6 %; seven worked examples follow each other without a closing paragraph that returns to the opening question: the last words are about the cheaper of two signals. Adding one sentence there (class A) is part of 1.1's correction.

**Reading pleasure:** the physics is rich (the elliptic integral, the separatrix, the over-the-top failure) and the over-the-top example is a memorable ending; the 37 listings and the hedged diagnostic section make it the heaviest page of the group to read.

**Keep:** the separatrix paragraph ("has not made a small error but changed the kind of motion"); the one-step energy formula and its check; "What the drift cannot see"; "The error is not a digit; it is the kind of motion"; the energy balance with drag.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific |
|---|---|---|---|---|
| Site | S5 header "lesson N of 56" against 18 course lessons | E (central) | desirable | no |
| Group | G1 drawing listings → source links (keep the three calculations) | B | desirable | no |
| Group | G2 table formatting → exact selections | B | desirable | no |
| Group | G3 stock "the assumption that fails" sentence | A | optional | no |
| M1 | 5.1 selection ends inside a tuple (`halving`) | B | desirable | no |
| M1 | 2.1 G3 instance | A | optional | no |
| M2 | 9.1 Limits points to "the next lesson" for M4's derivation | A | necessary | no |
| M2 | 7.1 instability shown only in an exercise solution; move the run up | C | desirable | no |
| M2 | 5.1/5.2 three drawing listings, table calls | B | desirable | no |
| M2 | 10.1 factor equation 617 px at phone | B | desirable | no |
| M3 | 5.1 F166 leftover: three drawing listings to links | B | desirable | no |
| M3 | 1.1 roadmap paragraph; 2.1 cell mechanics in prose | A | optional | no |
| M3 | 4.1 stability derivation inside assumption 5 | C | optional | no |
| M4 | 10.1 matrix equation cut at 1280 px; six pairs scroll at 375 px | B | desirable | no |
| M4 | 2.1 ending: repetition, hedge, exercise pointers | A | desirable | no |
| M4 | 5.1 drawing listings; keep the energy-growth simulation lines | B | desirable | no |
| M5 | 10.1 `error-orders` 778 px at phone, claim column hidden | C | desirable | no |
| M5 | 1.1 roadmap paragraph; 7.1 buried prediction; 5.1 orchestration block | A/C/B | optional | no |
| M6 | 4.1 "one power higher than the order" does not give RK4's observed 5 | E | necessary | **yes** |
| M6 | 7.1 lag claim for RK4 not resolved by the table's digits | E | desirable | **yes** |
| M6 | 1.1 opening says every earlier check used an exact solution (M3 did not) | A | desirable | no |
| M6 | 6.1 RK4 panel offset axis unreadable; 5.1/5.2 listings | D/B | desirable | no |

Recurring pattern: M1, M3 and M5 (revised under the teaching skill) need only small corrections; M2, M4 and M6 carry the drawing and table listings and the long assumption lists that the revised lessons have already removed.

---

# F160 assessment: Classical mechanics, part 2 (M7, M8, M9, M10, M11, M16)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**Reading order.** The course order of `site/curriculum.yaml` is M6, M7,
M8, M9, M10, M11, M12, ..., M15, M16: M16 (`mechanics/11-gravitational-wave-strain`)
is the last slot of the course, after the pendulum lab M15, not between M8
and M9 as its file number suggests. The records follow the curriculum
order, so M16 comes last; its course neighbours are M15 (before) and none
(after).

**How the pages were read.** The published pages
(`https://taspinar.github.io/physics-by-construction/lessons/mechanics/...`,
built from commit `094f0c1`) were fetched as HTML and read as rendered text
(executed tables, claim labels, captions, header and footer). Full-page
screenshots were taken with Playwright (Chromium) at 1280 px and 375 px and
read in clipped parts (every figure at desktop width, several figures,
listings and tables at phone width). A probe measured page height, the
height of all listings and figures, and every display equation or table
wider than its column at both widths. Sources: each `index.qmd`, the
excerpted functions in `src/pbc/mechanics/` (`particles`, `orbit`,
`integrators`, `chaos`, `lagrangian`, `hamiltonian`, `chirp`) and in
`src/pbc/mechanics/experiments/`, the course introduction
`site/courses/mechanics/index.qmd` (rendered), M6 and M12 as context, M15
and the Lean lesson `lean/05-the-chirp-law-proved` where M16 points to
them.

**Measured page balance** (code = height of all listings; figures = height
of all images):

| Lesson | Page height 1280 / 375 px | Listings / lines | Code share (1280) | Figures | Figure share (1280) | "The program" section (1280) | Scrolls sideways at 375 px |
|---|---|---|---|---|---|---|---|
| M7 | 32 892 / 43 270 | 38 / 581 | 56 % | 4 | 5.0 % | 6 946 px | 2 equations, 6 tables |
| M8 | 35 135 / 46 383 | 36 / 592 | 50 % | 4 | 4.4 % | 6 091 px | 10 equations, 4 tables (2 equations and 2 tables also at 1280) |
| M9 | 21 155 / 29 425 | 26 / 328 | 44 % | 1 | 1.5 % | 3 552 px | 4 equations (1 also at 1280) |
| M10 | 19 158 / 27 256 | 22 / 281 | 43 % | 1 | 1.7 % | 3 390 px | 1 equation, 3 tables |
| M11 | 22 159 / 30 817 | 27 / 323 | 45 % | 2 | 2.9 % | 2 986 px | 1 equation, 2 tables |
| M16 | 28 678 / 39 533 | 31 / 373 | 34 % | 4 | 7.1 % | 884 px | 1 equation, 3 tables |

At 375 px nearly every listing scrolls sideways (M7: 37 of 38).

## Group and site findings

Recorded once; a lesson's record names only the instance that hurts there.

**S1. The course position in the header counts 56 lessons (new; site; confirmed).**
- **Weakness:** Generated fact that contradicts the course page.
- **Evidence:** Every header of this group reads "Classical mechanics, lesson N of 56" (M7 "lesson 7 of 56", M16 "lesson 17 of 56"), while the course introduction says "18 of 18 lessons are published" and lists M16 as the 18th and last. `src/pbc/authoring/path.py` l. 1113 counts every lesson whose front matter says `course: mechanics`: 26 in `mechanics/`, 24 in `agents-llm/`, 6 in `lean/` (56). The thermodynamics pages of the first group read "of 12", so the count is wrong only where Part B lessons carry `course: mechanics`.
- **Action (E, central):** Count the course's slots from `site/curriculum.yaml` (or the course list of the introduction) in `lesson_header`, so the header and the course page agree.
- **What stays:** The lessons; the front matter.
- **Priority:** necessary. **Status:** confirmed (rendered headers of all six pages; the count of front matter).

**S2. Previous/Next follow the global learning path, not the course (known).** Here: M8 → "Verifying scientific code" (course next is M9); M9 ← "Inverse physics: parameters from observations"; M16 ← "Automated analysis pipelines", → "Inverse physics" (M16 is the last of the course). Priority as triaged for group 1.

**S3. On a phone the opening starts far down (known).** First paragraph at 1 539 to 1 851 px at 375 px on all six pages.

**S4. Wide tables, equations and listings scroll sideways at 375 px (known).** Counts in the table above; the instance that hurts is named per lesson.

**S5. Older figures predate the current figure style (known).** Here: M7 Figures 1 and 2, M8 Figures 1 and 4, M10 Figure 1, M11 Figure 2 (`figsize=(6.4, ...)`, hex colours, legend boxes); M16 Figures 1, 2, 4 use their own sizes and titles inside the axes. M7 Figures 3 and 4, M8 Figures 2 and 3, M9 Figure 1, M11 Figure 1 use `figure_style`.

**G1. Every drawing and every experiment function is shown whole (pattern; item 5 of each lesson).**
- No page of the six uses `source_link`; there are 19 to 34 `excerpt(...)` calls per page. Every `draw_*` function stands whole between its result and its figure (M7 four, 34 to 50 lines; M8 four, up to 68 lines), and every function that records a table is shown whole, of which 7 to 25 lines are the `experiment.table(...)` call with its row tuples, formats and a caption string the rendered table repeats below ("table formatting on the page", 0b.3). Each lesson's item 5 names the instances, says which drawing functions hold a calculation, and what must stay visible.
- **Action (B):** per lesson, as there.

**G2. Runs of small helper listings before the first result (pattern; pointer).** Several worked examples open with five to eight listings before the first table: M8 "One orbit, four methods" (setup region, `at_perihelion`, example region, `shown`, `run_orbits`, `position_error`, `four_methods_two_orbits`), M9 "Two checks of the equations" (five), M11 "The modified energy, exact on the oscillator" (setup, `potential`, `gradient`, `spread`, `conserved`, `modified_oscillator`). Several are one- or two-line helpers or display helpers (`shown`, `spread`, `conserved` format a value as "below 1e-12"). Decided per lesson in item 5.

**G3. Numbers in computer notation in running prose (pattern).**
- **Weakness:** Display of numbers (a number that reads as program output in a sentence).
- **Evidence:** M9 "the drift is 3e+05 times larger"; M9 "the starts began 1e-08 apart"; M7 "a bound of 1e-12"; M10 "it changes by a relative 2e-08", which at 375 px breaks across lines as "2e-" / "08" (screenshot `M10-phone-14`).
- **Action (B):** Format inline numbers in prose as words or powers of ten (a format for `result[...]` in prose, or `\times 10^{-8}` in the formats of the experiment), keeping the value; tables may keep their e-format.
- **What stays:** Every value and its number of digits.
- **Priority:** desirable. **Status:** confirmed (rendered text; the phone break observed).

**G4. Equations joined by `\qquad`, and long derivation chains, scroll on a phone (pattern; pointer).** No page uses `equation-pair`; M7 has 3, M8 5 `\qquad` joins. The instances that hurt are in M7, M8 and M9 (item 4 or 10 there). The chains of M8 (the triple product, the two angular-momentum identities) and the double-pendulum energy of M9 are wider than the column even at 1280 px.

---

## M7, Momentum and collisions (`site/lessons/mechanics/07-momentum-and-collisions/`)

- **Slot:** M7, course lesson 7 of 18 (header: "lesson 7 of 56", S1).
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the counted principles. F171 for Figures 3 and 4 (figure language); before that F06, F30 (editorial pass), F33 (diagrams), F63, F117.
- **Central question (reader's statement):** What must a program of several interacting bodies do to get a collision right, and which of its conservation checks can tell whether it did?
- **Answer (reader's statement):** With every pair force given once, the total momentum is conserved exactly by every integrator, so it cannot see an unresolved contact; a soft-sphere contact resolved by a step that is a small fraction of the contact time π√(μ/k) reproduces the hard-sphere outcome, and approaches it off centre as the stiffness grows, at the cost of proportionally more steps.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph (l. 50 to 61): "This lesson puts several particles on the stepping interface ..., and shows that ... The outcome of an elastic collision between hard spheres is derived ..., and the lesson measures how, and how fast, ...". The first paragraph (the cue ball and the rack, "two halves") already states the question well.
- **Action (A):** Keep the one surprising claim as the stake ("the conservation of the total momentum is then not an approximation of the simulation but an identity of it") and the soft-sphere idea in a clause; cut the list of what is derived and measured.
- **What stays:** The first paragraph; the sentence on the identity; the link to the agent-based gas.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Mechanics before question.
- **Evidence:** "A head-on collision" opens "A sphere meets a heavier one moving towards it; the numbers are set in the cell, and the paragraph after it states them. The table the cell builds shows ..."; "Two masses on a spring" says "The setup is given in the cell"; "Off centre" opens with a verbless sentence ("Two equal spheres with the combined diameter of the head-on collision.").
- **Action (A):** Open each example with what is expected (head on: the formulas predict the exchange of the reversed relative velocity; will soft spheres reproduce it?), and say the setup in one clause.
- **What stays:** The numbers, the setup regions, the claims.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. The cue ball and the two halves of the question come first; "A collision is then not a new kind of interaction but a brief, strong force" is the idea the whole page then uses, and the contact as "half a period of a harmonic oscillator with the reduced mass" turns an unfamiliar object into a known one.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Paired equations joined by `\qquad` (G4).
- **Evidence:** The outgoing velocities v₁′, v₂′ (l. 199 to 203) are 633 px wide in a 318 px column at 375 px, the reduced-mass line (l. 128 to 135) 467 px; both scroll, and the second formula is off-screen.
- **Action (B):** `equation-pair` for both.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (probe at 375 px).

Otherwise no finding: "The discrete third law" is the best passage of the group, a short structural argument with its consequence stated sharply ("explicit Euler, which cannot hold the energy of an oscillator for a single period, holds the total momentum forever"); the impulse derivation (ΔT = −jw + j²/2μ, two roots) is shown step by step.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_collision_geometry` (41 lines of `diagrams.*` calls) between the paragraph that introduces the two sketches and Figure 1 (screenshot `M7-desk-03`); `draw_pair_on_a_spring` (34), `draw_head_on_collision` (50), `draw_glancing_collision` (43). Read first: `draw_head_on_collision` computes the kinetic and contact energies, `draw_pair_on_a_spring` the centre of mass, `draw_glancing_collision` the straight hard-sphere paths; each is stated where the figure is read ("The energies are the kinetic energy of the simulated velocities and the potential ½kδ² of the contact").
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts, the sentence on the energies.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G1).
- **Evidence:** `pair_conservation` (41 lines, 13 of them `experiment.table`), `head_on` (24/14), `steps_per_contact` (54/16), and in the solutions `energy_transfer` (32/11), `pass_through` (41/13), `cradle` (23/13), `centre_of_mass_frame` (50/14).
- **Action (B):** Exact selections of the computing lines, the table call behind the "Full function" link.
- **What stays:** In `pair_conservation` the two `kept` and `straight` comparisons with the bound; in `steps_per_contact` the error, the drift, the band and the momentum check (see 7.1, which depends on that line being visible); the "The program" listings of `interacting` (with its annotations) and `hard_sphere_collision`, which are the method.

**Finding 5.3**
- **Weakness:** Long run of module listings before any result (balance).
- **Evidence:** "The program" shows 13 listings in a row (`stack`, `unstack`, `interacting`, `centre_of_mass`, `total_momentum`, `kinetic_energy`, `reduced_mass`, `spring_pair`, `soft_sphere`, `soft_sphere_potential`, `pair_potential_energy`, `hard_sphere_collision`, `first_contact`), 6 946 px at 1280 px, before the first worked example. `stack`, `unstack` and `first_contact` are housekeeping or geometry the text does not use; the one-line quantities repeat formulas of the explanation.
- **Action (B):** Keep `interacting` and `hard_sphere_collision` (annotated) and `soft_sphere`; give the one-line quantities as one region or leave them to their Source links; link `stack`, `unstack`, `first_contact`.
- **What stays:** The annotations on `interacting` and `hard_sphere_collision`.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Caption that says the opposite of what the reader sees.
- **Evidence:** Figure 4: "A stiffer contact bends the paths less, so they leave closer to the straight hard-sphere paths". In the figure (screenshot `M7-desk-18`) the stiffer contact turns the paths sharply and by more (deflection 59.5° at 10⁵ N/m against 9.5° at 10 N/m in the table); it is the soft contact whose paths curve gently and leave at shallower angles. The legend names the stiffnesses but not which colour is the moving sphere and which the target.
- **Action (B):** "A softer contact turns the paths more gradually and less far; the stiffer the contact, the closer the paths come to the straight hard-sphere ones"; name the colours (moving sphere, target) in the caption.
- **What stays:** Figure, data, the alt text's facts.
- **Priority:** desirable. **Status:** unconfirmed.

Figure 2 is unreadable at 375 px (S5; `M7-phone-18`). Figure 1 follows the diagram guidance: two ideas, labelled, the sentence after it says what question each answers.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A check reported as passed that is not performed.
- **Evidence:** The head-on collision has m₁v₁ + m₂v₂ = 1·1 + 2·(−0.5) = 0 (setup region l. 61 to 70). `steps_per_contact` computes `kept = (... < tolerance * abs(momentum[0, 0]) if momentum[0, 0] else True)`, so with zero total momentum every row of the column "momentum constant within the bound" is "yes" by construction. The page builds on it: "The momentum is constant within the bound in every row, even where the outgoing speeds are badly wrong, which the self-check below uses", and the self-check opens "The total momentum is constant, within the bound, in every row of the table of the head-on collision".
- **Action (E):** Separately scoped: an absolute bound when the total momentum is zero (or a head-on case with non-zero momentum), so the column is a measurement; until then (A) the sentence and the self-check rest on the pair example and the discrete third law, not on this column.
- **What stays:** The table's velocities, errors, drifts, bands; the discrete-third-law argument; the self-check's question.
- **Check:** implementation (`steps_per_contact`, l. 304 to 357 of the experiment) and the rendered column.
- **Priority:** necessary. **Status:** unconfirmed (the code and the setup are directly observed; the reading is for the owner).

**Finding 7.2**
- **Weakness:** Pointer to the wrong table.
- **Evidence:** Assumption 5: "wrong by a large factor, as the table of the head-on collision shows"; self-check: "in every row of the table of the head-on collision, even with one step per contact". The table titled for the head-on collision has two rows and no momentum column; the rows per step are the steps-per-contact table.
- **Action (A):** "the table of steps per contact".
- **What stays:** Both passages otherwise.
- **Priority:** desirable. **Status:** confirmed (rendered tables).

No finding on the ending: "The hard-sphere result is a limit, approached at a cost, and a simulation that needs it to a given accuracy chooses its stiffness from this table and its step from the contact time" answers the opening's second half.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Exercise numbers in the displayed docstrings do not match the page.
- **Evidence:** Under Exercise 1 the listing of `pass_through` begins """Exercise 2: ...", under Exercise 2 `cradle` begins """Exercise 3: ...", under Exercise 3 `centre_of_mass_frame` begins """Exercise 4: ..." (the source counts the soft-sphere energy transfer and the pass-through as two exercises).
- **Action (B):** Renumber the docstrings (or drop the numbers from them), or show the solutions as selections without the docstrings.
- **What stays:** The exercises and solutions.
- **Priority:** desirable. **Status:** confirmed (rendered listings).

**Finding 8.2 (SCIENTIFIC, observation)**
- **Weakness:** Interpretation that the table does not show.
- **Evidence:** Pass-through table: above the bound the final velocities are (+1.012, −0.012) at 1.1 and (+0.982, +0.018) at 1.5 times the bound; the text says "they emerge moving forward" (the second sphere at −0.012 does not), and the exact pass-through of equal spheres would give (1, 0). From the displayed values the kinetic energy after is 1.024 and 0.965 of the start, so the rows are a few per cent off a conservative pass-through and the page does not say why (the step is fixed at τ/40 of the turning contact; the force direction r/r flips where the centres cross).
- **Action (E) and (A):** Check the energy of the above-bound runs and the step against the crossing time; until then say "swap order, the first sphere keeping nearly all of its speed".
- **What stays:** The bound |u|√(μ/k) < D, the rows below the bound, the table.
- **Priority:** optional. **Status:** unconfirmed.

The three exercises differ in kind (a formula with a measurement, a failure of the model, a change of frame) and test the central ideas; the cradle is a good surprise.

### 9. Connections

**Finding 9.1**
- **Weakness:** Pointer without a name.
- **Evidence:** "the capstone lesson keeps the model" (assumption 2), "the capstone lesson turns two bodies under gravity into one body" (l. 139), "This is the frame in which the capstone lesson looks at two bodies" (exercise 3). The course introduction says "The curriculum has no separate capstone project for this course"; the site has capstones elsewhere. The reader at M7 cannot tell which lesson is meant.
- **Action (A):** "the Kepler orbit lesson" (or a `{slot:M8}` reference) in the three places.
- **What stays:** The hand-offs themselves.
- **Priority:** desirable. **Status:** confirmed (rendered text and course page).

It names what it takes from M6 (the drift as a diagnostic) and M5 (the band ω²Δt²/4); the opening names what changes ("Every lesson so far simulated one particle").

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Results far from their question (balance).
- **Evidence:** Code is 56 % of the page height at 1280 px, the highest of the group; the first result table appears after about 15 800 px, behind the 6 946 px of "The program" (5.3) and the setup listings; the steps-per-contact table is 689 px wide at 375 px, so the drift, band and momentum columns that the two claims read are off-screen (S4).
- **Action:** Follows from 5.1 to 5.3 (B); for the table (C) split it into velocities and errors, then drift, band and momentum.
- **What stays:** Every number.
- **Priority:** desirable. **Status:** confirmed (probe).

Reading pleasure: The explanation reads like a good textbook chapter, with a clear question and a surprising structural result; the worked examples are buried under listings, so the reader meets the best moment (momentum conserved while the speeds are off by 219 per cent) only after a long scroll through code.

**Keep:** the cue-ball opening; "The discrete third law" and its explicit-Euler sentence; the contact as half an oscillation with the reduced mass; the steps-per-contact table with its honest "not smoothly"; the measured √10 scaling stated as a measurement, "not derived"; the self-check's question; the cradle exercise and its admission that real cradles need a nonlinear contact.

---

## M8, The Kepler orbit (`site/lessons/mechanics/08-kepler-orbit/`)

- **Slot:** M8, course lesson 8 of 18 (header "8 of 56", S1); the course introduction and the page's own description call it the physics capstone of the course.
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the counted principles. F170 (figure-language pilot) for Figures 2 and 3; F06, F30 (editorial pass), F33 (diagram), F46, F60, F117.
- **Central question:** Why does a planet's path close, and for how many orbits does a simulation keep it on its ellipse?
- **Answer:** The energy and the angular momentum fix the size and the shape; for the inverse-square force a third constant, the eccentricity vector, fixes the direction, so the ellipse closes. Velocity Verlet keeps the energy in a band and the angular momentum exactly but lets the eccentricity vector turn (by about 0.87° per orbit here, falling with Δt²); Runge-Kutta 4 holds the direction but loses energy, so its ellipse shrinks by 2.9 per cent in a thousand orbits.

### 1. Introduction

**Finding 1.1 (SCIENTIFIC)**
- **Weakness:** Opening question built on a wrong alternative.
- **Evidence:** l. 43 to 45: "Why does the path close at all? A force that depends on the distance alone could just as well send a planet spiralling in or out." A central force that depends on the distance alone conserves energy and angular momentum, so a bound orbit stays between two radii and cannot spiral in or out; what such a force generally does is not close (a rosette). The page's own answer agrees with the correct picture (the third constant, "A third constant gives the shape"; M10: "The radial period of the Kepler orbit equals the angular one, which is the statement that the orbit does not precess"), but the opening then says "The two constants fix the size and the shape of the orbit", which does not explain the closing.
- **Action (A):** State the alternative as a rosette that never closes, and say in the opening that the answer is a third conserved quantity special to the inverse square.
- **What stays:** The question "Why does the path close at all?"; the derivations.
- **Check:** mathematics (Bertrand's theorem; any text on central-force orbits).
- **Priority:** necessary. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Ambiguous word in a lesson that counts orbits.
- **Evidence:** Assumption 7, "One orbit and one step for the long-run results", and l. 690, "The figure and the tables are one run of one orbit", where "orbit" means one set of orbital elements, in the paragraph after "a thousand orbits".
- **Action (A):** "one ellipse (a = 1 AU, e = 0.5) and one step".
- **What stays:** The scope.
- **Priority:** optional. **Status:** confirmed (rendered text).

### 3. Physical intuition

No finding. The constants are each given a picture before the algebra (the swept area for h; "a circle of radius a squeezed in one direction" for the area; the eccentricity vector pointing to the perihelion), and the conserved-vectors sketch says what the precession measurement measures.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Long chains that scroll even on a desktop (G4).
- **Evidence:** The triple-product chain (l. 182 to 188) and the angular-momentum chain of symplectic Euler (l. 321 to 327) are 658 and 674 px in a 644 px column at 1280 px; at 375 px ten display equations scroll, among them the `\qquad` triples for a, e, T (l. 233 to 239), the eccentric anomaly (l. 268 to 272) and Kepler's equation with n (l. 282 to 286).
- **Action (B):** Break the chains over lines (`aligned` at the equals signs); `equation-pair` for the joined pairs and the triple.
- **What stays:** Every equation.
- **Priority:** desirable. **Status:** confirmed (probe).

**Finding 4.2 (SCIENTIFIC, optional)**
- **Weakness:** A rate stated per step that the table shows per orbit.
- **Evidence:** l. 360 to 362: the Runge-Kutta energy "decreases by a small fixed fraction at every step (the factor of the integrators lesson)". On an eccentric orbit the loss per step is concentrated at the perihelion passage; what the table shows is a loss proportional to the number of orbits (3.0e-3 after a hundred, 3.0e-2 after a thousand).
- **Action (A):** "by a nearly fixed fraction every orbit".
- **What stays:** The argument from a to the period.
- **Check:** the energy per step over one orbit of the run.
- **Priority:** optional. **Status:** unconfirmed.

Otherwise no finding: the eccentricity-vector derivation and the two exact angular-momentum identities are each motivated and complete, and the Danby starting value is honestly sent to a depth link.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_orbit_conserved_vectors` (44 lines), `draw_orbit_four_methods` (68), `draw_orbit_thousand` (28), `draw_two_bodies` (17). Read first: `draw_orbit_four_methods` reruns the two-orbit runs, `draw_orbit_thousand` computes a and the perihelion direction once per orbit with functions already shown (`once_per_orbit`, `perihelion_direction`), `draw_two_bodies` scales the star's path by 1000, which the caption states.
- **Action (B):** Source links under the four figures.
- **What stays:** Figures, captions, the "magnified a thousandfold" statement.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page, and helper listings before the first result (G1, G2).
- **Evidence:** "One orbit, four methods" stacks seven listings (setup, `at_perihelion`, example region, `shown`, `run_orbits`, `position_error`, `four_methods_two_orbits`) before its table; `thousand_orbits` (58 lines, 18 of table), `two_body_simulation` (70/22), `sun_and_jupiter` (55/12), `escape` (38/14), `third_law` (29/11), `precession_against_step` (23/11), `observed_orders` (33/7).
- **Action (B):** Selections of the computing lines; `shown` behind its link; one region for the setup and the example start.
- **What stays:** `run_orbits`, `position_error`, `once_per_orbit`, `perihelion_direction` (short, they are the measurement); in `two_body_simulation` the comparison with the one-body run and its bound; the annotated `symplectic_euler_step` and `verlet_step`, which carry the exact-angular-momentum argument.

### 6. Figures

**Finding 6.1**
- **Weakness:** Feature of a figure left unexplained, and an alt text that omits it.
- **Evidence:** Figure 3, top panel (screenshot `M8-desk-16`): the Verlet semi-major axis sits near 1.011 AU with about twenty sharp dips to 1.000 over the run, a comb; the caption says "Velocity Verlet keeps the size of the ellipse", the alt text "The velocity Verlet curve stays close to one throughout", and the code carries a comment about "the spikes of the top panel". The text never says what the comb is (presumably the energy band of Verlet sampled once per orbit at a slowly drifting phase).
- **Action (A, B):** One sentence after the figure saying what the comb is and that the width 1.1 per cent is the energy band of Table 3; the alt text describes it.
- **What stays:** Figure and data.
- **Check:** whether the dips are the sampling phase (implementation, `once_per_orbit` against the perihelion passages).
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 6.2**
- **Weakness:** Conceptual sketch turns the other way from the measurement.
- **Evidence:** Figure 1 turns the simulated ellipse by +25° (`turn_simulated = np.radians(25.0)`, counter-clockwise, the direction of motion since h points out of the page); the measured Verlet precession is −0.872° per orbit and the perihelion direction falls in Figure 3. The text says the sketch exaggerates the size, not that the sense is arbitrary.
- **Action (D):** Turn the sketch clockwise; same elements.
- **What stays:** The two panels, the labels, the caption.
- **Priority:** optional. **Status:** confirmed (code and Table 3 observed).

At 375 px the direct label "two orbits" overlaps the panel title "explicit Euler" in Figure 2 (`M8-phone-20`); Figures 1 and 4 are older (S5).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** The worked examples end on a pointer and an aside, not on the answer.
- **Evidence:** Last prose before Limits: "The third exercise computes the speed for Jupiter and the Sun", after the exoplanet remark and the Go-deeper box. The page never returns to "Why does the path close at all?"; the answer (the third constant, which a symplectic method lets turn) is only in the self-check.
- **Action (A):** End "A thousand orbits" or "Two bodies" with a short paragraph: the exact orbit closes because the eccentricity vector is conserved; the simulations close their ellipses only as far as they keep it, and the two methods fail in opposite ways.
- **What stays:** The exoplanet passage, the claims, the self-check.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC, optional)**
- **Weakness:** A sentence in the opening with no result behind it, and one in an exercise that the run does not cover.
- **Evidence:** Opening: Runge-Kutta "follows the planet more closely for a year and loses it within a century"; no result gives its position after a hundred orbits (Table 3 gives the semi-major axis and the direction). Exercise 2: "The simulation of the bound case needs the whole orbit to confirm what the two conserved quantities said", while the run lasts thirty years of a 45-year orbit (it shows the turn at 24.6 AU, not the return).
- **Action (A):** Say what the table shows ("its ellipse has shrunk by 2.9 per cent after a thousand orbits"); "the simulation confirms the turn at aphelion".
- **What stays:** Numbers and tables.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises

No finding beyond 7.2. Three exercises of different kinds (a law checked by measurement, the boundary of bound motion, a real system against a quoted value), each on the central ideas.

### 9. Connections

**Finding 9.1**
- **Weakness:** Two names for one neighbour.
- **Evidence:** M6 is "the energy lesson" (l. 50, 502) and "the pendulum lesson" (l. 358: "the phase lag of the pendulum lesson"); the course also has a pendulum lab, M15.
- **Action (A):** "the phase lag of the energy lesson".
- **What stays:** The link of precession to the phase lag, which is a good synthesis.
- **Priority:** optional. **Status:** confirmed.

It names exactly what it takes from M6 (the energy and its drift) and M7 (the reduced mass, the two-particle code).

### 10. The rendered page

No further finding beyond 4.1 and 5.x. Code is 50 % of the height; the first worked-example table stands at about 18 000 px; two tables (observed orders, thousand orbits) are wider than the column even at 1280 px (846 and 807 px in 793) and at 375 px the per-method error and order columns are off-screen (S4).

Reading pleasure: The opening and the derivations are a pleasure, among the best physics writing of the course, and the "two methods fail in opposite ways" result is memorable; the long code stretches and the wide tables make the second half heavy going, and the page does not close on the question it opened with.

**Keep:** the derivation of the eccentricity vector and of Kepler's equation from the swept area; the two exact angular-momentum identities and their annotated steppers; the thousand-orbit comparison and "The two methods fail in opposite ways"; the precession-against-step table with its factor of four; the self-check ("which of the three constants is the one that fails"); the star's wobble tied to the radial-velocity method with the limit on the line of sight.

---

## M9, Double pendulum and chaos (`site/lessons/mechanics/13-double-pendulum-chaos/`)

- **Slot:** M9, course lesson 9 of 18 (header "9 of 56", S1).
- **Archetype:** model or simulation.
- **Earlier revisions:** F171 for Figure 1; F68 (first version), F117. None under the counted principles.
- **Central question:** How can one measure that a deterministic motion cannot be predicted for long, and tell a chaotic motion from one that is only complicated?
- **Answer:** By the largest Lyapunov exponent, the growth rate of a small separation estimated with rescaling: its finite-time estimate falls for a regular start and settles at a positive value (about 1.27 per second here) for a chaotic one; it sets a horizon that grows only with the logarithm of the initial accuracy, and a chaotic simulation can claim its first seconds as a trajectory and the exponent as a statistic.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph: "The lesson builds the double pendulum ..., trusts it for two independent reasons ..., watches the separation ..., and turns that into an estimate whose sign is checked in both. It ends with what the number does not say." The first paragraph is one of the best openings of the course ("for a while the two swings are the same and then they are not").
- **Action (A):** Keep the first sentence (the measure is the Lyapunov exponent) and replace the list by the stake (a number whose sign tells the two kinds of motion apart, and what it does not tell).
- **What stays:** The first paragraph; the bold term.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding beyond G3 ("3e+05 times larger", "1e-08 apart"). The prose is plain and lively; "a measurement a million times better buys only the same few extra 1/λ of useful prediction, once" is the kind of sentence the voice guide asks for.

### 3. Physical intuition

No finding. The cross term of the energy is explained by the velocity of the second bob, and the rescaling is motivated by the two things it prevents.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Equations wider than the column (G4).
- **Evidence:** The energy E (l. 107 to 112) is 702 px wide, also at 1280 px (644 px column); the two angular accelerations are 601 and 506 px at 375 px.
- **Action (B):** Break E after the kinetic terms and the accelerations after the numerator's first line (`aligned` or a `multline`).
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (probe).

The equations are stated without derivation, and the page says so and why ("two checks stand in for the derivation"; the next lesson derives them); that is honest and right for the main route.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code and table formatting on the page; helper listings before the first result (G1, G2).
- **Evidence:** `draw_separation` (48 lines) between the setup and Figure 1; it computes the reference line `offset * np.exp(rate * t_line)`, which the sentence after the figure states ("with the line drawn from the exponent"). "Two checks of the equations" stacks five listings (setup, `released`, `run_for`, `periods`, `modes_and_energy`) before its table; `energy_drift` (24 lines, 15 of table), `lyapunov_table` (23/12), `known_exponent` (22/11), `step_halved` (32/14), `energy_scan` (23/11).
- **Action (B):** Source link under Figure 1; selections of the computing lines; `released` and `run_for` in one region with the setup.
- **What stays:** `double_pendulum` and `lyapunov_exponent` with their annotations (the method); `periods` (the interpolated zero crossings) and `separation` (the equal-weight metric, which the text discusses).
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Caption and alt text name the wrong line style.
- **Evidence:** Caption: "The dashed line has the slope of the Lyapunov exponent estimated below"; alt text: "A dashed straight line ...". In the figure (screenshot `M9-desk-09`) the chaotic start is the dashed curve and the reference slope is a faint dotted line (`linestyle=":"` in `draw_separation`). The direct label "slope of the exponent" also overlaps the tick label 10⁰.
- **Action (B, D):** "The dotted line ..."; move the label clear of the axis.
- **What stays:** Figure, data.
- **Priority:** necessary (the caption misdirects the reader to the wrong curve). **Status:** confirmed (screenshot and code).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Text and run disagree on the duration.
- **Evidence:** "The cell starts a second pendulum ... and follows both for thirty seconds" (l. 338 to 339); `separations` runs both for 50 s (`run_for(..., 50.0)`) and Figure 1's time axis runs to 50 s.
- **Action (A):** "fifty seconds".
- **What stays:** The run.
- **Priority:** necessary. **Status:** confirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** Wording that asserts more regularity than the table shows.
- **Evidence:** Table "lyapunov-table": regular 0.022, 0.011, 0.010 per second at 25, 50, 100 s; chaotic 1.284, 1.156, 1.275. The explanation says a regular estimate "falls as the run lengthens, roughly as one over the time" (between 50 and 100 s it falls by 9 per cent, not by half); the prose quotes the chaotic value "from 1.28 to 1.27", passing over the 1.156 at 50 s; Limits say the chaotic estimate "settles to a few per cent between runs of different length", where the table spreads by about 10 per cent.
- **Action (A):** Quote all three chaotic values and "about ten per cent"; say that the regular value has nearly stopped falling at 100 s and is two orders below the chaotic one (or check, E, whether it falls further in a longer run).
- **What stays:** The claim's comparison of the two regimes, the table.
- **Check:** the regular estimate over a longer run; the mathematics of the finite-time estimate for quasi-periodic motion (ln t / t rather than 1/t).
- **Priority:** desirable. **Status:** unconfirmed.

No finding on the order: the estimator is checked on the hyperbolic point with a known exponent before it is trusted, and the last example ends on a real conclusion ("the first seconds as a trajectory, and the exponent as a statistic").

### 8. Exercises

**Finding 8.1 (SCIENTIFIC, observation)**
- **Weakness:** The hint's criterion and the solution read the table differently.
- **Evidence:** Hint: "A regular start has an estimate that falls; a chaotic one holds." Table "energy-scan": 2.5 rad falls from 1.891 to 1.448 (23 per cent), more than the 1.5 and 2.0 rad starts; the solution places the change "between the second and the third" from the size of the estimate (a factor of 8) and does not mention the 2.5 rad row.
- **Action (A):** In the solution, say that the size of the estimate separates the rows and that the fall at 2.5 rad is the fluctuation of a fifty-second estimate; or soften the hint to "falls towards zero".
- **What stays:** The table and the answer.
- **Priority:** desirable. **Status:** unconfirmed.

The two exercises test the central idea from two sides (the horizon, the onset), and the first gives a satisfying agreement (7.2 s predicted, 7.1 s measured).

### 9. Connections

**Finding 9.1 (optional)**
- **Weakness:** Forward pointer without a name, only partly kept.
- **Evidence:** Limits: "their sum says how a volume of starts contracts or expands; the lesson on phase space returns to it". M11 treats area preservation but never mentions Lyapunov exponents or their sum.
- **Action (A):** Name the lesson and say what it returns to ("the Hamiltonian lesson shows that the flow preserves area, so the exponents of such a system cannot all be positive"), or cut the pointer.
- **What stays:** The Limits item.
- **Priority:** optional. **Status:** confirmed (M11 text read).

It takes the pendulum layout from M6 and the stepper from M5 by name, and hands the derivation to M10 explicitly, which M10 picks up.

### 10. The rendered page

No further finding. Code is 44 % of the height; the only figure stands at 14 700 px of 21 200; the page reads in the order of the argument.

Reading pleasure: A pleasure to read: a vivid opening, a clear measure, an estimator that is itself checked, and an ending that says exactly what a chaotic simulation can claim; listings and the one mislabelled line in the figure are what slow it.

**Keep:** the opening ("deterministic and it cannot be predicted for long"); the horizon as a logarithm of the accuracy; the rescaling explained by what it prevents; the hyperbolic point as a check of the estimator; "What a finer step changes" and its last sentence; the self-check about the colleague who calls the simulation worthless.

---

## M10, Lagrangian mechanics (`site/lessons/mechanics/14-lagrangian-mechanics/`)

- **Slot:** M10, course lesson 10 of 18 (header "10 of 56", S1).
- **Archetype:** model or simulation.
- **Earlier revisions:** F68, F117. None under the principles.
- **Central question:** How can the equations of motion of a constrained or coupled system be had without the forces of constraint, and how is the result trusted?
- **Answer:** From one function, L = T − U, and the Euler-Lagrange equations, which the program solves numerically for the accelerations; in every case with a Newtonian form (pendulum, springs, planet, double pendulum) the two agree to the accuracy of the central differences, and a coordinate that L does not contain gives a conserved momentum.

### 1. Introduction

No finding. "Some of those are forces nobody chooses: the push of the wire on the bead, the tension in the rod" is a question in the reader's terms, and the second paragraph gives the stake ("This lesson replaces the geometry with a procedure") before a one-sentence list of checks.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence.
- **Evidence:** l. 49 to 51: "Doing that for a rod with a second rod hung from it, as the previous lesson did and only stated the result, is a page of geometry, and a slip in it is not visible." The previous lesson did not do the geometry; it stated the result.
- **Action (A):** "Doing that for a rod with a second rod hung from it is a page of geometry, which the previous lesson skipped by stating the result; a slip in it would not be visible."
- **What stays:** The point that a slip is invisible.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. The pendulum section turns the constraint into "a constraint that is not there", and the self-check makes the counterintuitive point (the tension still exists) explicit.

### 4. Mathematics

No finding. The one step the program rests on, the chain-rule expansion to the mass-matrix form, is shown; the Euler-Lagrange equations themselves are "taken as given" and the Limits repeat it with its scope, which is honest for this lesson.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code and table formatting on the page (G1).
- **Evidence:** `draw_planet_orbit` (28 lines; the polar-to-Cartesian conversion is stated in the caption); `pendulum_check` (25/13), `pendulum_period_check` (26/11), `planet` (48/18), `double_pendulum_check` (31/11), `atwood_machine` (17/11), `difference_steps` (32/10).
- **Action (B):** Source link under the figure; selections of the computing lines.
- **What stays:** `euler_lagrange` with its annotations, the three Lagrangians (the double pendulum's with its chain-rule annotation), `planet_lagrangian`; the comparison lines of each check.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding beyond S5 (Figure 1 is in the older form; its legend box sits on the ellipse). The figure answers the question the text raises (does the orbit close after the closed-form period?).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** The text describes a check the cell does not perform, and a claim whose evidence on the page is a code listing.
- **Evidence:** "Two coupled springs": "The cell starts the system in each of the two modes, compares the Lagrangian accelerations with the closed-form −ω²x, and then simulates a general start ..."; claim "The Lagrangian reproduces both normal-mode frequencies", evidence `coupled-springs`. The cell so labelled is the listing of `coupled_springs` (l. 331 to 335 of `index.qmd`), which only simulates one general start both ways and returns the path difference; no frequency, no mode and no table appear on the page. The mode check exists only in `tests/unit/test_lagrangian.py` (`test_coupled_springs_have_the_normal_mode_frequencies`).
- **Action (E) and (A):** Either show the mode comparison as a table (separately scoped, a new output), or narrow the sentence and the claim to what the cell shows (the two simulations agree to round-off) and name the unit test for the frequencies.
- **What stays:** The path comparison and its round-off explanation.
- **Check:** implementation and rendered page (the claim's evidence target).
- **Priority:** necessary. **Status:** unconfirmed (the code and the page are directly observed).

**Finding 7.2**
- **Weakness:** Ends on a hedge.
- **Evidence:** Last prose before Limits: "The agreement is to the accuracy of the central differences, so a mistake smaller than that would not show."
- **Action (A):** End with the answer to the opening: the procedure gave every system's equations without a force of constraint, and it caught nothing wrong in the double pendulum of the previous lesson; keep the hedge as a clause.
- **What stays:** The hedge's content, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** An outcome without an exercise.
- **Evidence:** Outcome 4, "Read a conserved momentum off a coordinate that the Lagrangian does not contain", is shown once (the planet) and asked in neither exercise; the exercises are the Atwood machine and the difference step.
- **Action (E):** Consider an exercise with a cyclic coordinate (a bead on a rotating hoop, a particle on a cone) that asks which momentum is conserved before the run.
- **What stays:** Both exercises; the Atwood machine is a good test of the procedure, and the difference-step exercise explains the module's accuracy.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

No finding. It picks up M9's caveat and closes it explicitly ("That removes the caveat of the previous lesson"), and its planet sentence ("The radial period of the Kepler orbit equals the angular one, which is the statement that the orbit does not precess") quietly answers M8's opening question.

### 10. The rendered page

No further finding. Code 43 % of the height, one figure at 1.7 %; the double-pendulum check, the strongest result, comes last and its table is small. At 375 px the "2e-08" breaks across lines (G3).

Reading pleasure: Short, clear and well motivated; the bead-on-a-wire opening makes the procedure feel needed, and the double-pendulum check gives the sequence a satisfying payoff, though the page ends on its weakest sentence.

**Keep:** the opening on forces nobody chooses; "a constraint that is not there" and the lost tension; the matrix form and the annotated `euler_lagrange`; the check of M9's equations and the sentence that removes its caveat; the self-check on the tension; the difference-step exercise with its two errors.

---

## M11, Hamiltonian mechanics (`site/lessons/mechanics/15-hamiltonian-mechanics/`)

- **Slot:** M11, course lesson 11 of 18 (header "11 of 56", S1).
- **Archetype:** model or simulation.
- **Earlier revisions:** F68, F117; F170 (figure-language pilot) for Figure 1; commit `fb6339b` corrected the opening (area preservation alone does not bound the energy). None under the counted principles.
- **Central question:** What, in general, makes a symplectic method keep the energy in a band?
- **Answer:** The Hamiltonian flow preserves phase-space area; a symplectic step preserves it exactly (a composition of shears) while explicit Euler expands it; the bounded energy itself comes from a modified energy that the step nearly conserves, exactly on the oscillator and to second order on the pendulum.

### 1. Introduction

**Finding 1.1 (optional)**
- **Weakness:** Roadmap sentence at the end of a strong paragraph.
- **Evidence:** "The lesson derives the flow from the Lagrangian of the previous lesson, measures the area ..., and checks the modified energy on two examples ..." (l. 61 to 66). The rest of the opening is good: a question ("does the energy stay where it should?"), what the earlier lessons found, and an honest statement of what area preservation does not do.
- **Action (A):** Cut the last sentence or reduce it to the two examples as a clause.
- **What stays:** The first paragraph; "Preserving area excludes one way of failing ... It does not by itself keep the energy bounded."
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

**Finding 2.1 (SCIENTIFIC wording)**
- **Weakness:** Cryptic and loose sentence.
- **Evidence:** "The flow preserves area" (l. 143 to 146): "The area is the product of the uncertainty in the position and in the momentum, so the flow cannot reduce both, and the oscillator's ellipse is a curve that the area of the blob cannot leave." The area of a region is not the product of its spreads (it is at most of that order; a sheared filament has small area and large spreads, as Figure 1 shows), and the last clause has no clear meaning.
- **Action (A):** "The area bounds the product of the spreads in position and momentum from below, so the flow cannot shrink both"; cut or explain the ellipse clause.
- **What stays:** Liouville's theorem and the divergence calculation.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. Each half of symplectic Euler as a shear is the picture that makes the determinant one obvious, and explicit Euler's 1 + U″Δt² is tied to "the growth of the energy that the earlier lessons found".

### 4. Mathematics

**Finding 4.1 (optional)**
- **Weakness:** Key formula quoted without saying so.
- **Evidence:** "For symplectic Euler as written, the first term is H₁ = −½ ∂H/∂q ∂H/∂p" is stated without derivation or source; for the oscillator the Lean lesson proves the resulting quantity, and the runs check it.
- **Action (A):** Say that the term is quoted (with the backward-error-analysis source of the Limits) and that on the oscillator a two-line check, or the Lean lesson, shows it is invariant.
- **What stays:** The formula and the checks.
- **Priority:** optional. **Status:** unconfirmed.

The other steps (the divergence, the Jacobian of a shear, the determinant of explicit Euler) are shown and motivated.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code, table formatting and helper listings on the page (G1, G2).
- **Evidence:** `draw_phase_blob` (31 lines), `draw_modified_energy_pendulum` (23); `determinants` (29/13), `blob` (31/11), `modified_oscillator` (41/15), `modified_pendulum` (41/14), `long_run` (53/25), `sign_of_the_correction` (23/12); the oscillator example opens with six listings, among them `potential`, `gradient`, `spread`, `conserved` (two to four lines each) and earlier `shown` and `closed_loop`. The drawing functions compute nothing beyond the deviation from the start, which the axis label states.
- **Action (B):** Source links under both figures; selections of the computing lines; the one-line helpers in one region or behind links.
- **What stays:** `legendre_hamiltonian`, `step_jacobian`, `symplectic_euler_modified_energy` with their annotations; `loop_area`; the `legendre` listing, whose `assert` is the evidence of its claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure that does not show what its caption and alt text say.
- **Evidence:** Figure 1 (the lesson's preview; screenshot `M11-desk-08`): both images appear as thin curves; the area each encloses cannot be seen, and the explicit-Euler image lies far from the start, not "around it". Alt text: "A dotted closed curve that encloses a much larger region around it"; caption: "the image under explicit Euler has been blown up and encloses a much larger area".
- **Action (D, B):** Fill the enclosed regions (with the same values) or add an inset at a common scale so the areas can be compared; correct the alt text to what is drawn.
- **What stays:** The data, the table "blob", the status.
- **Priority:** necessary (the alt text describes a figure that is not there). **Status:** confirmed (screenshot).

Figure 2 is in the older form (S5) and shows six periods of a twenty-period run; the caption says so.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** The worked examples end on a figure with no interpretation.
- **Evidence:** "The pendulum, where the series does not stop" ends with Figure 2; Limits follow directly. Nothing returns to the opening question (what, in general, keeps the energy in a band).
- **Action (A):** One closing paragraph after the figure: area preservation rules out the spiral; the band comes from the modified energy, exact for the oscillator and second-order for the pendulum; that is the general reason behind what M5 and the Lean lesson saw.
- **What stays:** The figure, the claims.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise the results are well kept apart and honestly scoped (the polygon area "cannot tell" Runge-Kutta from one; "the determinant above, not the area, is what shows that it is not exactly one").

### 8. Exercises

No finding. The first exercise answers a real design question (the crossing at about 130 periods), and the self-check prepares it; the second tests the meaning of the correction's sign.

### 9. Connections

**Finding 9.1**
- **Weakness:** Pointer to the wrong lesson.
- **Evidence:** After Figure 1: "the preserved area is stretched in one direction and squeezed in the other, as in the previous lesson, where the stretching had a positive exponent." The previous lesson in M11 is the Lagrangian lesson (l. 98: "The Lagrangian L(q, q̇) of the previous lesson"); the positive exponent is M9's.
- **Action (A):** "as in the double-pendulum lesson".
- **What stays:** The sentence's point.
- **Priority:** necessary (a wrong reference). **Status:** confirmed.

It names what it takes from M5, from the Lean lesson and from M10, and states its relation to each.

### 10. The rendered page

No further finding. Code 45 % of the height; at 375 px the band table of the pendulum (461 px) hides its ratio columns (S4).

Reading pleasure: The argument is elegant and the opening sets a real puzzle; the page reads as a sequence of checks that never quite says "so this is why", and its signature figure does not show the area it is about.

**Keep:** the opening and its corrected honesty about area and energy; the shear argument; the determinant table with explicit Euler's formula checked exactly; the polygon caveat; the oscillator table where the modified energies sit below round-off; the factor-two and factor-four ratios; the self-check and the crossing exercise.

---

## M16, Gravitational-wave strain lab (`site/lessons/mechanics/11-gravitational-wave-strain/`)

- **Slot:** M16, the last slot of the course (course lesson 18 of 18; header "lesson 17 of 56", S1); the course introduction places the labs last "on purpose".
- **Archetype:** measured-data investigation, with a model built first.
- **Earlier revisions:** F171 (figure language, credit line of measured figures); earlier F43, F56, F60, F174 (header), Issue 647 (multi-start fit variant). None under the counted principles. Its `fig-measured-vs-model` is the good example of the visualization skill (a calibration example, not revised for it).
- **Central question:** Can the masses of the two black holes be read from the LIGO strain with the mechanics of this course?
- **Answer:** Only one combination, the chirp mass, and only roughly: a Newtonian chirp fitted to the whitened strain of both detectors gives 41 solar masses in the detector frame, 32 per cent above the published 31.2, with a spread of 36 to 42 over the analysis choices; the leading-order model reproduces the rising tone but not a precise mass.

### 1. Introduction

**Finding 1.1 (optional)**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph: "The lesson goes in two directions and meets in the middle. From the orbit it derives ..., From the data it takes ..., The result is a number ..." The first paragraph asks the question well ("Can the masses be read from that record with the mechanics of this course?").
- **Action (A):** Keep "goes in two directions and meets in the middle" and the promise that every processing step is named; cut the list.
- **What stays:** The first paragraph; the statement of what each figure discloses.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

**Finding 2.1 (SCIENTIFIC wording)**
- **Weakness:** Processing step described with the wrong sign.
- **Evidence:** "Time and frequency": "the Livingston series is shifted by the measured delay and, given the negative correlation, inverted, and subtracted from the Hanford one". `spectrogram_data` computes `combined = white_big["H1"] + sign * np.roll(white_big["L1"], -shift)` with `sign = -1`: Livingston is inverted and added, which is the same as subtracted; inverted and subtracted would be added.
- **Action (A):** "inverted and added to the Hanford one (that is, subtracted)".
- **What stays:** The processing and the figure.
- **Check:** implementation.
- **Priority:** necessary (processing disclosure in a measured lab). **Status:** unconfirmed (code observed directly).

**Finding 2.2 (optional)**
- **Weakness:** Repetition of a caveat.
- **Evidence:** "Against the published value": "This discrepancy shows the limits of the model and of the analysis method. The published value comes from waveforms with higher-order terms ... The statistical interval and the spread ... do not capture the full systematic uncertainty. The lab demonstrates the underlying physics, and should not be read as a precision measurement." Limits then states the higher-order terms, the processing and the noise again in full.
- **Action (A):** Keep in this paragraph what the comparison shows and one sentence of scope with a pointer to Limits.
- **What stays:** Every condition (they are real), in Limits.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition

No finding. "The pair looks the same after half a turn", the chirp as an orbit that shrinks "ever faster as it shrinks", and the whitening explained by the noise spectrum ("the signal sits in the band where the noise is smallest") give the picture before each formula.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Essential step left to trust, while a proof exists elsewhere.
- **Evidence:** "Writing a as a function of f with the equation above and differentiating gives the rate of change of the frequency" leads straight to df/dt with the chirp mass, the lesson's central fact ("The masses enter only through the chirp mass"); the next section says "a chain of algebra can hide a slip" and checks it numerically. The Lean lesson "The chirp law, proved" proves exactly this chain, and the page names it only in the header's Related row.
- **Action (A):** Show the two lines in which the masses combine into 𝓜 (from da/dt and a ∝ f^(−2/3)), and add one clause pointing to the Lean proof.
- **What stays:** The equations and the numerical check.
- **Priority:** desirable. **Status:** unconfirmed.

The `\qquad` pair df/dt with 𝓜 (417 px at 375 px) is a G4 instance.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page (G1).
- **Evidence:** `inspiral_check` (37 lines, 12 of table), `ridge_table` (27/11), `sensitivity` (44/14).
- **Action (B):** Selections of the computing lines.
- **What stays:** For this archetype the processing must stay visible and is: `whitened`, `detector_correlation`, `spectrogram_data` (the combination and the excess power over the median), `analyse`, `primary_fit`, `measured_and_model`, the inversion check. `draw_calibrated_strain` (24 lines) holds the Welch spectrum of the lower panel, which the text states; it may move to a Source link with that sentence kept. `draw_spectrogram`, `draw_profile` are pure drawing (B, Source links).
- **Priority:** optional. **Status:** unconfirmed.

Observation: `measured_and_model` passes the fitted chirp as `artifact="synthetic-test"`, visible in the listing; a reader of a measured lab will wonder why a fitted model is called a synthetic test (E, implementation; optional).

### 6. Figures

No finding beyond S5 (Figures 1, 2 and 4 in their own sizes, with titles inside). The figures follow the lineage (calibrated, processed, model apart with residuals, profile with the published value), each with its status and processing record, which is what the skill holds up as good.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A fit warning printed and not interpreted.
- **Evidence:** The output of `fit_diagnostics`: "fit warnings: the data do not determine chirp mass separately (a combination of them is not constrained)", with a singular-value ratio of 1.6e-05 below the helper's threshold of 1e-04. The prose before it explains that the chirp mass and the coalescence time are tied, then gives the statistical interval 40.8 to 42.0 from the profile, and the paragraph after the output moves to "the choice of analysis" without saying what the warning means for the interval.
- **Action (A):** One sentence after the output: the Jacobian sees the degeneracy of 𝓜 and t_c over this window; the profile, which minimises t_c at each mass, is what gives the interval, and the analysis spread is the larger uncertainty. (If the profile does not resolve it, E.)
- **What stays:** The output, the interval, the sensitivity table.
- **Check:** whether the profiled interval is meaningful given the warning (implementation and statistics of `primary_fit`).
- **Priority:** necessary. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** The plain-words conclusion claims more than the comparison shows.
- **Evidence:** After Limits: "The picture is good to within the spread of the table and fails where the bodies touch." The spread is 36 to 42 solar masses; the published detector-frame value, 31.2, lies outside it, and the claim above says "32 percent above the published value".
- **Action (A):** "The picture reproduces the rise of the tone; the mass it gives is 32 per cent above the published one, more than the spread of the table, and it fails where the bodies touch."
- **What stays:** The plain-words paragraph otherwise; the claim labels.
- **Priority:** necessary. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** First observation late (archetype rule for a measured lab).
- **Evidence:** The first look at the data (Figure 1, calibrated strain) stands at 10 180 px of 28 678 at 1280 px, after the derivation, the numerical inspiral check and the program; the first figure where the event is visible (the spectrogram) at 15 100 px. The design ("goes in two directions and meets in the middle") is deliberate, and the raw strain shows nothing by eye.
- **Action (C):** Show the spectrogram (or one sentence and a pointer to it) in the opening or right after it, labelled processed, with one sentence of what is visible without a model ("a rising tone in the last tenth of a second"); the lineage stays in order.
- **What stays:** The order of processing, model, fit, uncertainty.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.4 (SCIENTIFIC, optional)**
- **Weakness:** A statement about rows that are not in the table.
- **Evidence:** After the ridge table (six times, −0.06 to −0.01 s, all within 2 Hz of the model): "Earlier than that the signal is below the noise in a single cell and the strongest cell is a noise peak". No earlier row is shown.
- **Action (A):** Add the earlier times to the table (E, new output) or say "earlier times, not listed, ...".
- **What stays:** The six rows.
- **Priority:** optional. **Status:** unconfirmed.

The control windows for the correlation, the inversion check, the sensitivity table with the marked non-result, and the frank comparison with the published value are exemplary for the archetype.

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** Exercises of one kind, none on the lineage.
- **Evidence:** Exercise 1 applies the inversion formula; exercise 2 searches one function by bisection. Neither asks the learner to change a processing choice (band, window, noise estimate) and see the chirp mass move, which is what the lab is about.
- **Action (E):** Consider an exercise that refits with one other band or window and asks whether the result leaves the spread.
- **What stays:** Both exercises (exercise 2 justifies the window of the fit).
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

No finding. It names what it takes from M8 (Kepler's third law, the reduction) and states the one input from outside the course. As the last lesson of the course it hands off to nothing; the course introduction's pointer to the astrophysics chirp simulation is not repeated here, which is acceptable (no forced link).

### 10. The rendered page

No further finding. Code is 34 % of the height, figures 7.1 %, the best balance of the group; the data card, the processing records and the claim labels make the page long but each block has its place. At 375 px the artifact table of the data card (577 px) scrolls (S4).

Reading pleasure: The most gripping page of the group: a famous event, a question a reader wants answered, and an honest answer that the model is good but not good enough; the long repeated attribution blocks and the run of caveats after the result dampen the ending.

**Keep:** the opening ("less than a thousandth of the width of a proton"); the numerical check of the closed form and the separation against the horizon; the whitening paragraph ("a feature in it is only as real as the noise estimate"); the two-detector correlation with control windows and its statement of what it does not say; the time-frequency limit explained; the sensitivity table with the marked non-result; the comparison with the published value; the self-check on the two masses.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Site | S1: header "lesson N of 56" against "18 of 18" on the course page | E (central) | necessary | no |
| Group | G1: every drawing and table function shown whole, no `source_link` on any page | B | desirable | no |
| Group | G3: numbers in e-notation in prose ("3e+05 times", "2e-08" broken on phones) | B | desirable | no |
| Group | G4: `\qquad` pairs and long chains scroll; some even at 1280 px (M8, M9) | B | desirable | no |
| M7 | 7.1: momentum column "yes" by construction (head-on total momentum is zero; check skipped), the self-check rests on it | E (and A) | necessary | **yes**: implementation of `steps_per_contact` |
| M7 | 6.1: Figure 4 caption says the stiffer contact bends the paths less | B | desirable | no |
| M7 | 5.3 / 10.1: 13 module listings (6 946 px) before any result; code 56 % of the page | B | desirable | no |
| M7 | 8.1: docstrings number the exercises 2 to 4 under exercises 1 to 3; 8.2 pass-through rows off by a few per cent | B; E/A | desirable; optional | 8.2 yes (energy of above-bound runs) |
| M8 | 1.1: "spiralling in or out" as the alternative to a closed orbit; the opening's account of closing omits the third constant | A | necessary | **yes**: mathematics (central-force orbits) |
| M8 | 6.1: unexplained comb in Figure 3 (Verlet a), alt text omits it | A, B | desirable | yes (sampling phase) |
| M8 | 7.1: ends on a pointer, never returns to "why does the path close" | A | desirable | no |
| M8 | 4.1: equations and tables wider than the column also at 1280 px | B | desirable | no |
| M9 | 6.1: caption and alt text call the dotted reference line "dashed" (the dashed curve is the chaotic start) | B | necessary | no |
| M9 | 7.1: "thirty seconds" in the text, fifty in the run and figure | A | necessary | no |
| M9 | 7.2: "roughly as one over the time", "1.28 to 1.27", "a few per cent" against the table | A | desirable | yes (finite-time estimate) |
| M9 | 8.1: hint's falling criterion vs the 2.5 rad row | A | desirable | yes (reading) |
| M10 | 7.1: normal-mode check described and claimed, but the cell does no mode check; claim evidence is a listing | E and A | necessary | **yes**: implementation, claim evidence |
| M10 | 7.2: ends on a hedge | A | desirable | no |
| M10 | 2.1: cryptic sentence on the previous lesson | A | desirable | no |
| M11 | 6.1: Figure 1 (the preview) does not show the areas; alt text describes a region "around" the start that is not drawn | D, B | necessary | no |
| M11 | 9.1: "as in the previous lesson, where the stretching had a positive exponent" points to M10, means M9 | A | necessary | no |
| M11 | 7.1: no closing paragraph; ends on a figure | A | desirable | no |
| M11 | 2.1: "the area is the product of the uncertainty ..." | A | desirable | yes (wording) |
| M16 | 7.1: fit warning "chirp mass not determined" printed, not interpreted, before the interval is used | A (E if needed) | necessary | **yes**: statistics of the profile |
| M16 | 7.2: "good to within the spread of the table" while the published value lies outside it | A | necessary | **yes**: scope of the conclusion |
| M16 | 2.1: "inverted, and subtracted" where the code inverts and adds | A | necessary | yes (processing disclosure) |
| M16 | 7.3: first observation late for a measured lab | C | desirable | no |

**Recurring patterns.** Whole drawing and table functions (G1) and helper runs (G2) on every page; the code share is 34 to 56 per cent. Openings are strong in their first paragraph on every page; the second paragraph is a roadmap in M7, M9, M16 (and a sentence in M11). Endings: M7 and M9 conclude well; M8, M10 and M11 end on a pointer, a hedge or a figure. Cross-references by description ("the capstone lesson", "the pendulum lesson", "the previous lesson") go wrong or stay ambiguous in M7, M8 and M11. Three lessons (M7, M10, M16) display a check whose result is not what the prose says it is; these are the scientific escalations.

---

# F160 assessment: Classical mechanics, part 3 (M12, M13, M14, M17, M15)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
with its sections 0 and 0b. Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/mechanics/<directory>/`
(built from commit `094f0c1`) were fetched as HTML and read as rendered text
(executed tables, claim labels, captions, generated header, data card and
footer). Full-page screenshots were taken with Playwright (Chromium) at
1280 px and 375 px; every figure was also captured as an element at both
widths, and every table at 375 px; clipped parts were viewed (figures,
the long drawing listings, the scrolling equations and tables on the
phone, the data card). A probe measured page height, the height of all
listings and figures, every display equation or table that scrolls
sideways at 375 px, the position of headings and figures, and the height
of each listing. Sources: each `index.qmd`; `src/pbc/mechanics/resonance.py`,
`nbody.py` (via the page), `bifurcation.py`, `rigid_body.py`,
`damped_pendulum.py`, and the five experiment modules in
`src/pbc/mechanics/experiments/`. Context: the course introduction
(`site/courses/mechanics/index.qmd`, generated from
`site/introductions/mechanics.yaml`, read rendered), M11
(`15-hamiltonian-mechanics`) as predecessor of M12, and M16
(`11-gravitational-wave-strain`) as successor of M15. Two numerical checks
were made in the scratchpad with numpy alone (M12 half-power width); they
are marked where used.

Reading order (`site/curriculum.yaml`): M11 Hamiltonian, **M12 Resonance,
M13 Many-body gravitation, M14 Nonlinear dynamics, M17 Rotational motion,
M15 Pendulum measurements lab**, M16 Gravitational-wave strain lab.

**Measured page balance** (desktop 1280 px unless stated; code = height of
all listings; "sideways at 375 px" = display equations or captioned tables
whose content is wider than the 318 px column):

| Lesson | Page height (desk / phone) | Code blocks / lines | Code share | Figures, share | First figure at | Sideways at 375 px |
|---|---|---|---|---|---|---|
| M12 | 20 477 / 27 184 px | 20 / 304 | 43 % | 2, 3.2 % | 57 % of the page | 3 equations (427, 540, 409 px), 4 tables |
| M13 | 21 474 / 29 320 px | 18 / 304 | 40 % | 3, 6.3 % | 37 % | 0 equations, 2 tables |
| M14 | 24 307 / 31 799 px | 19 / 416 | 49 % | 3, 4.7 % | 51 % | 3 equations (363, 528, 404 px), 3 tables |
| M17 | 21 512 / 29 696 px | 21 / 325 | 44 % | 2, 3.3 % | 60 % | 1 equation (497 px), 5 tables |
| M15 | 33 872 / 47 871 px | 20 / 496 | 37 % | 4, 5.2 % | 40 % (after a 4 126 px data card) | 1 equation (352 px), 7 tables |

---

## Group and site findings

Recorded once here; each lesson record names only the instance that hurts
there.

**Already known from the first group (seen again, one line each):**

- **S-known-1. Pager follows the global path.** M15's "Next" is "From research question to experiment specification" (Part B), not M16, the course's next lesson; M16's "Previous" is "Automated analysis pipelines", not M15. M12 to M17 happen to chain correctly.
- **S-known-2. Opening far down on a phone.** The opening paragraph starts at 1 767 to 2 348 px on the phone (probe, `firstPara`).
- **S-known-3. Wide tables scroll at 375 px.** 21 captioned tables in the group; in several the verdict or comparison column is off-screen (e.g. M12's resonance-curve table hides both phase columns, screenshot `els/M12-phone-table1.png`).
- **S-known-4. Older figures predate the figure language.** M12 (both figures), M17 `fig-axis-path`, M15 (all four) use the older form (`figsize=(6.4, 3.6)` or similar, hex greys, `set_title`, legend fonts 6.2 to 7 pt); at 375 px M12's resonance curve and M15's damping figure are illegible (`els/M12-phone-img1.png`, `els/M15-phone-img3.png`). M13, M14 and M17 `fig-precession-rate` are in the F171 form and read on a phone.

**New in this group:**

**G1. The header counts the course wrongly (site, confirmed).**
- **Weakness:** Generated metadata contradicts the course introduction.
- **Evidence:** Header of every lesson: "Classical mechanics, lesson 12 of 56" (M12) to "lesson 16 of 56" (M15). The course introduction says "18 of 18 lessons are published". `src/pbc/authoring/path.py` l. 1113 counts every lesson whose front matter says `course: mechanics`, which includes the Part B method-path lessons and the Lean lessons (56 files).
- **Action (E, outside the lessons):** Count only the course's slots in `site/curriculum.yaml` for the position ("lesson 12 of 18").
- **What stays:** The lessons.
- **Priority:** necessary (a wrong number on every page of the course). **Status:** confirmed.

**G2. Slot labels and the M15 slot title (curriculum, confirmed).**
- **Weakness:** The reader meets the slots out of label order and one slot title that does not match its lesson.
- **Evidence:** Reading order M14, M17, M15, M16 (introduction list and headers). M15's slot row reads "M15, Experimental: real pendulum or accelerometer data", beside the title "Pendulum measurements lab"; the lesson has no accelerometer. M12's Limits echoes the slot title ("the pendulum and accelerometer lab", see M12 9.1).
- **Action (E):** Align the slot title with the lesson title; leave relabelling to the owner (labels are pinned by tests).
- **What stays:** The lessons.
- **Priority:** desirable. **Status:** confirmed.

**G3. The course introduction never names the pendulum lab in its prose (introduction page).**
- **Weakness:** Introduction sentence does not hold for the sequence.
- **Evidence:** `site/introductions/mechanics.yaml`, "learn": "compare a calculation with a real signal ({slot:M12}, {slot:M13}, {slot:M17}, {slot:M16})"; the order and capstone paragraphs name M16 and not M15. The only first contact with real measured data in the course, M15, appears only in the generated lesson list.
- **Action (A):** Add {slot:M15} to the "learn" line (measuring a pendulum against the models of M4, M6 and M12) and to the sentence "The labs on measured data come last on purpose".
- **What stays:** Everything else in the introduction.
- **Priority:** desirable. **Status:** confirmed.

**G4. Drawing code shown whole (pattern, all five lessons).**
No lesson of the group uses `source_link`; every `draw_*` function is shown
with `excerpt(f)`: M12 2 listings (42 lines), M13 2 (66), M14 3 (190),
M17 2 (64), M15 4 (269 lines, about 6 500 px). Several hold a calculation
that must stay visible (M14 `draw_limit_cycle`: the two runs; M15
`draw_period_amplitude`: the residual reference; M15 `draw_length`: the
conversion to an excess length). Decided per lesson under item 5.

**G5. Table formatting on the page (pattern, all five lessons).**
The experiment functions are shown whole, with the `experiment.table(...)`
call, row tuples, formats and caption string (repeated by the rendered
caption below). Decided per lesson under item 5.

**G6. "The program" section as one block before any result (pointer).**
Format 2 puts the library listings in one section between the explanation
and the worked examples: 4 800 px on M12, 2 400 to 3 600 px elsewhere at
desktop; the first figure stands at 37 to 60 % of the page height. The
listings themselves are mostly the method and well chosen; the pointer
becomes a finding only on M12 (10.1), where the block is longest.

**G7. The data card is open in full between the heading and the first observation (generated part, M15).**
- **Weakness:** Generated block that dominates the page.
- **Evidence:** M15, "The measurement": `data_card(...)` renders 4 126 px at desktop (source, attribution, calibration, masks, uncertainty, the artifact table of 649 px at 375 px) before the first figure of the measured data. Its "Licence" field reads "equivalent-permission", an internal category, while the prose two paragraphs later says "Apache-2.0".
- **Action (B, central):** Render the card collapsed after a one-line summary (dataset, who measured, licence by name), as the figures' "Full provenance" already is; show the licence's name in the card.
- **What stays:** Every field of the card and its content.
- **Priority:** desirable. **Status:** confirmed (measured).

**G8. Conclusions.** M12 and M15 end their worked examples on an answer to
the opening question; M13 and M17 end on a remark about a figure or a
check (see each record). Not a site finding; noted for the triage.

---

## M12, Resonance and driven oscillators (`site/lessons/mechanics/16-resonance/`)

- **Slot:** M12, course lesson 12 of 18 (the header says 12 of 56, G1).
- **Archetype:** model or simulation (closed form first, then the program validated against it).
- **Earlier revisions under the principles:** none (F68, F117).
- **Central question (reader's statement):** What does a damped oscillator driven at a steady rhythm do in the long run: how much does it move, how far behind the push, and how sharply does it prefer one rhythm?
- **Answer (reader's statement):** After the transient it moves at the driving frequency with A(Ω) and δ(Ω) from the complex amplitude; the peak lies just below ω0 with height Q F0/k and width 2γ, so Q sets both the sharpness and the settling time (a few decay times, growing with Q); the simulated curve agrees with the closed form to 4e-05.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph, with a code pointer.
- **Evidence:** Second paragraph: "The lesson solves the problem in closed form, ... then simulates ... and validates ...  The code lives in `pbc.mechanics.resonance`, the reference solution of the damped driven oscillator that the coding-agent exercise on simulation development, built on the same equation, reuses." The first paragraph (swing, wine glass, radio, the three-part question) is excellent; the second lists methods and ends on a reference to a Part B lesson the reader has not met, by description and without a link.
- **Action (A):** Keep one clause on why the check matters ("the resonance curve is a check of the program as much as a result of the physics"); move the sentence on reuse by the coding-agent lesson to "The program" or cut it.
- **What stays:** The first paragraph; the module name in "The program".
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. Plain and varied; "The sharpness of the resonance and the time it takes to reach it are bought together" is the voice the guide asks for.

### 3. Physical intuition

No finding. The slow and fast limits are put in words ("the mass follows the force", "pushed the wrong way for the whole swing") before the peak; Q is given its physical meaning twice (radians while the energy falls by e; peak over width), and the self-check supplies the energy-balance picture of the steady state.

### 4. Mathematics

No finding on the derivation: the complex-amplitude step, the peak frequency from the derivative in Ω², and the transient's two constants are shown or honestly delegated ("the program does it"), and the constants are annotated in `driven_motion`. For the width see 7.1 (a definition the code does not follow).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G4).
- **Evidence:** `draw_transient` (17 lines) between the claim and Figure 1, `draw_resonance_curve` (25 lines) between the claim and Figure 2 (screenshot `shots/M12-desk-07.png`). Read first: `draw_resonance_curve` evaluates the closed form on a dense grid, which the caption states; nothing else is computed.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed (listings observed).

**Finding 5.2**
- **Weakness:** Table formatting on the page (G5).
- **Evidence:** `closed_form_check` (23 lines, 12 of them the table), `resonance_curve` (36, 18 the table), `peak_and_width` (26), `settling` (29), and both solutions.
- **Action (B):** Exact selections of the computing lines: in `resonance_curve` the frequency grid and the call of `measured_resonance_curve`; in `peak_and_width` the four rows' sources (sampled maximum, `half_power_width`, `w0 / width`); in `settling` the leftover and the one-per-cent criterion.
- **What stays:** The library listings of "The program" (`driving_force`, the closed forms, `driven_motion` with its notes, `fit_amplitude` with the transient guard, `measured_resonance_curve`, `half_power_width`): they are the method and the place where 7.1 can be read.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (S-known-4).
- **Evidence:** `els/M12-phone-img1.png`: tick labels and legend a few pixels high.
- **Action (D):** Redraw both with the figure language, same values.
- **What stays:** Data, captions, alt texts, status.
- **Priority:** desirable. **Status:** confirmed.

**Finding 6.2**
- **Weakness:** The phase, half of the lesson's question, has no figure.
- **Evidence:** The opening asks "at what delay behind the push"; the explanation derives δ(Ω) with its three limits; the claim reports the phase difference; but the only figure of the curve is the amplitude, and the phase columns are off-screen in the table on a phone (`els/M12-phone-table1.png`).
- **Action (D):** A second panel of the same figure, the phase lag of the simulation (markers) and the closed form (line) against Ω on the shared axis, with the quarter turn at ω0 marked; optionally the half-power width marked on the amplitude panel. A new visualisation of existing results.
- **What stays:** The amplitude panel, its caption's conclusion, the table.
- **Priority:** desirable. **Status:** unconfirmed.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** The width is measured on another quantity than the one the page defines.
- **Evidence:** Explanation, "The peak and the width": "Power is what the system absorbs ... proportional to A²Ω² ... falls to half its peak value at Ω ≈ ω0 ± γ". `half_power_width` (`resonance.py`, docstring and code) takes "the power ... proportional to the amplitude squared" and measures the width of A². Rendered: width 0.411 rad/s against b/m = 0.400, Q 4.865 against 5.000, "a difference of 3%", and the claim attributes it to "the accuracy of the sampling of the curve". A scratchpad check with numpy (closed form, ω0 = 2, γ = 0.2) gives the exact full width at half maximum 0.4041 for A² and 0.4000 for Ω²A²; with the lesson's samples the A² width is 0.4111. So about a third of the 3 % comes from the definition, not from the sampling.
- **Action (E, or A if the code stays):** Either measure the width of Ω²A² as the explanation defines it (a change of an output, separately scoped), or say in the explanation and in the claim's sentence that the width is read off the squared amplitude, whose width equals 2γ only for weak damping, and that this adds to the sampling error.
- **What to check:** the explanation's definition, `half_power_width`, the rendered "q-difference", and the claim's scope.
- **What stays:** The table and its values until the check.
- **Priority:** desirable. **Status:** unconfirmed (supported by the scratchpad calculation).

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** A constant presented as a result of the simulation.
- **Evidence:** After the resonance-curve claim: "The delay passes through a quarter of a turn, 1.571 rad, at the natural frequency, as derived." The number is `experiment.number("quarter-turn", np.pi / 2, ".3f")`, the constant π/2, not a simulated phase; the printed rows skip Ω = 2.00 (1.90 gives 1.097, 2.05 gives 1.813). The sentence reads as an observation.
- **Action (A):** Word it as the derived value that the simulation's phases agree with within the stated 3e-05 rad; or (E) print the simulated phase at ω0.
- **What stays:** The claim and its two numbers.
- **Priority:** desirable. **Status:** confirmed (source and rendered table observed).

Otherwise the experiments are well led: each has its setup in words, the transient figure is interpreted for what the rest must avoid, and the settling section ends on a conclusion that answers the opening ("bought together").

### 8. Exercises

No finding. Ring-down reads Q from the decay (Q's other meaning); "Halving the peak" asks for a prediction from the closed form before the program, and its solution explains why the ratio is not exactly one half.

### 9. Connections

**Finding 9.1**
- **Weakness:** Pointers to neighbours that do not hold.
- **Evidence:** Assumption 1: a stiffening spring "can make it jump between two amplitudes; that belongs to the lesson on nonlinear dynamics". M14 treats a bead on a hoop and a self-excited oscillator, and its Limits say a jump with hysteresis "is not treated here". Limits: "the pendulum and accelerometer lab of the measured-data strand returns to it" (to a measured resonance with noise, background, non-linear damping); M15 measures the free decay of a pendulum (it uses Q and the linear drag of this lesson, not a driven resonance), has no accelerometer, and is a lesson of this course (G2).
- **Action (A):** Say that the jump of a stiffening spring is not treated in the course (or point to where it is); say that the pendulum lab tests this lesson's damping and quality factor on a measured free decay.
- **What stays:** The assumptions and limits themselves.
- **Priority:** desirable. **Status:** confirmed (M14 and M15 read).

No link to M11 is needed: M12 builds on M4, M3 and M5, which it names; M11 ends without a hand-off and none is forced here.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Equations scroll sideways at phone width; long method block before the first result.
- **Evidence:** At 375 px the three `\qquad` pairs scroll (complex amplitude 427 px, A and δ 540 px, the transient 409 px, in 318 px; screenshot `shots/M12-phone-03.png`, the right half of Ã cut off). "The program" runs 4 800 px at desktop (nine listings) before the first worked example; the first figure is at 57 % of the page.
- **Action (B):** `equation-pair` for the two pairs (equation and solution; A and δ); a line break in the transient. For the block, no order change is proposed beyond 5.1 and 5.2, which shorten the worked examples; the library listings stay.
- **What stays:** Every equation.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 43 % of the height, figures 3.2 %.

**Reading pleasure:** high in the opening and the explanation, which read like a good textbook chapter; it drops in the worked examples, where each result is followed by a listing (G4, G5) and the reader scrolls through drawing code to reach the curve the lesson is named after.

**Keep:** the opening's swing, glass and radio and the three-part question; the slow, fast and resonant limits in words; Q as both the ringing and the sharpness; the transient figure read as "what the rest of the lesson must avoid"; "bought together"; the self-check on infinite growth without damping.

---

## M13, Many-body gravitation (`site/lessons/mechanics/17-many-body-gravitation/`)

- **Slot:** M13, course lesson 13 of 18 (header: 13 of 56, G1).
- **Archetype:** model or simulation (validation without a closed form).
- **Earlier revisions under the principles:** none for the text (F69); F171 for its three figures.
- **Central question:** How can a simulation of several bodies be trusted when nothing exact exists to compare it with?
- **Answer:** By three references that survive: the two-body limit (the code follows Kepler with order 2.00), the conserved quantities (the symplectic methods keep L to round-off by the kick-and-drift argument and E in a band; RK4 and explicit Euler drift), and a known periodic orbit (the figure-eight closes to 1e-09). Over a long run a bounded error beats a small one.

### 1. Introduction

No finding. It starts from the gap left by the Kepler lesson ("Add a third body and the reduction is gone"), names the stake (ephemerides, spacecraft), and the second paragraph is not a roadmap but the answer's structure in three references, each motivated.

### 2. Language

No finding.

### 3. Physical intuition

No finding. "What a step does to them" turns the conservation laws into a prediction per integrator before any run, and the Sun's wobble ("the sum of its answers to both planets") makes the many-body nature visible.

### 4. Mathematics

No finding. The kick-and-drift argument for L is shown term by term, including the Δt² term of explicit Euler; the modified-energy orders are taken from the Hamiltonian lesson and named as such.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G4).
- **Evidence:** `draw_energy_drift` (23 lines) and `draw_figure_eight` (43 lines). Read first: neither computes anything; the envelope per five years is computed in `drift_per_integrator` and is commented there.
- **Action (B):** Source links under the figures.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G5).
- **Evidence:** `two_body_check` (45 lines, 13 table), `drift_per_integrator` (42, 18 table), `figure_eight` (59 lines, about 25 table; 1 428 px, the longest block of the page).
- **Action (B):** Exact selections: the start in the barycentric frame and the comparison with `kepler_motion`; the loop over integrators with the envelope comment; in `figure_eight` the scan, the parabola, the closure and the permutation search.
- **What stays:** `gravity` with its notes, `total_energy`, `angular_momentum`, `barycentric`, the setup and figure-eight regions.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** The figure does not show what the sentence after it says it shows.
- **Evidence:** After Figure 3: "The figure is the check made visible: the three paths are drawn separately and fall on one curve." `draw_figure_eight` draws the three paths in one colour, one style and one legend entry ("the path of every body"), so the reader sees one curve and cannot tell that three were drawn (`els/M13-desk-img2.png`). The figure is also low (the plot is about a third of the image; the legend takes the rest).
- **Action (D or A):** Draw the three paths in the three body colours with different dash patterns, so their overlap is visible; or change the sentence to what the figure shows (one path with the bodies a third of a period apart).
- **What stays:** The run, markers, caption's conclusion.
- **Priority:** optional. **Status:** confirmed (figure and code observed).

Figures 1 and 2 work: the Sun's path a thousand times enlarged is the many-body point made visible, and Figure 2 tells band from trend in one look.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends without a conclusion (G8).
- **Evidence:** The last prose before Limits: "The figure is the check made visible: the three paths are drawn separately and fall on one curve." The opening asked how to trust a simulation with nothing exact; the three answers are given section by section but never brought together.
- **Action (A):** A closing paragraph: the code passed the two-body limit, kept what the physics keeps in the way the step argument predicted, and closed a known orbit; for a long run, a method whose error does not grow is the one to trust (the sentence already in the drift section can move here).
- **What stays:** All claims and numbers.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC, observation)**
- **Weakness:** An attribution stated as fact without a test that separates the causes.
- **Evidence:** After the figure-eight claim: "The closure is limited by the eight digits of the start, not by the integrator, whose energy error over the period is below the bound in the table." No run varies the step or the digits; an energy error below 1e-10 bounds the energy, not the positions.
- **Action (A, or E):** Word it as the expected cause (the start is given to 5e-9; the integrator's energy error is far smaller), or test it with a second step (E).
- **What to check:** whether the closure 1e-09 changes with the step at 3 000 and 6 000 steps per period.
- **What stays:** The claim and its numbers.
- **Priority:** optional. **Status:** unconfirmed.

**Observation (order, optional, class C):** Figure 1 (the three-body system) comes before "The two-body limit", which opens "Before the code is trusted with three bodies, it is run with two". The figure is an orientation, not a result, so this is minor; moving the two-body limit first would make the sentence true.

### 8. Exercises

No finding. One exercise tests the method (the Δt² band, with an honest reading of 4.76 and 4.20), the other the physics (Jupiter's pull on Saturn, with the osculating orbit explained).

### 9. Connections

No finding. It names what it takes (the Kepler reduction, the stacked state of the collisions lesson, the modified energy of the Hamiltonian lesson), and the course introduction's sentence on this lesson holds ("removes the exact solution and keeps only the conserved quantities as a check").

### 10. The rendered page

No further finding. Code 40 %, figures 6.3 % (the highest figure share of the group); no equation scrolls at 375 px; the drift table (524 px) hides the angular-momentum column on a phone (S-known-3). The order on screen is the order of the argument.

**Reading pleasure:** the most even page of the group: a real question, a step-by-step argument that predicts the table, and three figures that each carry a point; the listings in the worked examples (5.2) are the main drag.

**Keep:** the opening from the lost two-body reduction; the kick-and-drift derivation of L for each integrator; "not because its error is small at every instant, but because its error does not grow"; the Sun's path enlarged; "The lesson does not take the period from the literature: it measures it"; the self-check with its feedback per wrong answer.

---

## M14, Nonlinear dynamics and bifurcations (`site/lessons/mechanics/18-nonlinear-dynamics-and-bifurcations/`)

- **Slot:** M14, course lesson 14 of 18 (header: 14 of 56, G1).
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none for the text (F69); F171 for its three figures.
- **Central question:** What does a nonlinear system settle into, how does that change with a parameter, and how far can linear analysis be trusted?
- **Answer:** The bead on a spinning hoop leaves the bottom at Ωc = √(g/R) in a supercritical pitchfork, and the self-excited oscillator grows a limit cycle of amplitude 2√μ in a Hopf bifurcation; linearisation predicts the stability and the slow rate away from the threshold, but at the threshold the cubic term decides (algebraic decay, t^(-1/2)) and near it the linear range shrinks to nothing.

### 1. Introduction

No finding. Ruler, governor, violin and wing: four situations before the two terms are defined, and the second paragraph says why the linear lessons cannot answer and why these two systems (known thresholds) are chosen.

### 2. Language

No finding.

### 3. Physical intuition

No finding. Each equation is followed by its meaning ("The first term is the outward pull of the rotation, the second the weight"; "a small motion is pumped up, a large one is damped"), and the limit cycle is tied back to energy balance.

### 4. Mathematics

No finding. The non-trivial steps are shown with their reasons: the stiffness of each equilibrium, the slow root, the cubic term at the threshold and its integration, and the averaging that gives 2√μ. (Checked: f′(θ*) = −Ω² sin²θ*, the creep law and ⟨x²ẋ²⟩ = A⁴/8 are right.)

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, one listing with a calculation inside (G4).
- **Evidence:** `draw_bifurcation` (63 lines), `draw_critical_slowing` (46), `draw_limit_cycle` (81 lines, 1 954 px, the longest listing outside M15; screenshot `shots/M14-desk-12.png`). Read first: `draw_limit_cycle` runs the two simulations it draws (starts 0.05 and 2.5 at μ = 0.2, sixty time units, RK4), the only evidence on the page that the cycle attracts from both sides; `draw_critical_slowing` draws the reference line from the formula, which the text states ("drawn from the formula of the explanation, not fitted"); `draw_bifurcation` draws the closed-form branches. The listing also carries an internal design reference ("(S5)") meaningless to a learner.
- **Action (B):** Source links for `draw_bifurcation` and `draw_critical_slowing`; for `draw_limit_cycle`, an exact selection of `mu = 0.2` and the `simulate(...)` call, the plotting behind the link.
- **What stays:** The two runs on the page; figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G5).
- **Evidence:** `bifurcation_diagram` (49 lines), `near_threshold` (44), `limit_cycle` (46, including 15 lines that format rows).
- **Action (B):** Exact selections. Keep in `bifurcation_diagram` the guard against a signed zero and the `held` bracket of the threshold (the claim's "between 6.202 and 6.327 rad/s" rests on them) and the gap "of the angles as computed, not as shown"; in `near_threshold` the two fits; in `limit_cycle` the run, `final_amplitude` and the fit of A².
- **What stays:** `hoop`, `hoop_equilibrium`, `hoop_linear_rate` with its note, `self_excited`, `limit_cycle_amplitude`, the regions.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. All three are in the figure language and read on a phone (`els/M14-phone-img*.png`); the log-log figure with the unfitted reference line is the clearest picture in the group of where linearisation fails. (Minor: on the left of Figure 1 the round markers are hidden under the squares, which the alt text describes as visible; optional.)

### 7. Experiments and results

No finding. Every worked example states what is expected before the cell (the threshold, the slow rate, 2√μ), each claim names its scope, and the deviations are interpreted (larger difference at large μ because averaging is exact only as μ → 0; at the smallest μ because the run has not finished the approach). The closing sentence of the worked examples answers the question in its own terms ("Its amplitude is set by the balance of energy, not by the initial condition").

### 8. Exercises

No finding. Two exercises of different kinds probe the two failures of linearisation named in the explanation (accurate away from the threshold, failing near it at a modest amplitude).

### 9. Connections

No finding in the text: it names the Lagrangian lesson's Euler-Lagrange equation and the damped oscillator of the earlier lessons. The reverse pointer from M12 (a stiffening spring "belongs to the lesson on nonlinear dynamics") does not hold; recorded under M12, 9.1.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Equations scroll sideways at phone width.
- **Evidence:** At 375 px: the equation of motion with "\qquad Ωc² = g/R" (363 px), the linearised equation with f′(0) and f′(θ*) (528 px), and the creep solution with its long-time form (404 px), in 318 px.
- **Action (B):** `equation-pair` (or a separate line) for each: the definition of Ωc, the two values of f′, the long-time form.
- **What stays:** Every equation.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 49 % of the height, the highest of the group, almost all of it from 5.1 and 5.2.

**Reading pleasure:** the best-written page of the group; the physics is vivid and each result surprises a little (a bead that does not come back exponentially). What hurts is weight: the page is 24 300 px, and about 190 lines of drawing code separate the three figures from the claims they illustrate.

**Keep:** the opening's four situations; "That is wrong, because the restoring force does not vanish; only its linear part does"; the creep law and its log-log check against an unfitted line; "the run must last longer than 1/λ, which has no bound"; the energy-balance derivation of 2√μ; the self-check on what a zero stiffness predicts.

---

## M17, Rotational motion, torque, and angular momentum (`site/lessons/mechanics/19-rotational-motion/`)

- **Slot:** M17, course lesson 15 of 18 (header: 15 of 56, G1; the label M17 sits between M14 and M15, G2).
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none for the text (F69); F171 for `fig-precession-rate` only (`fig-axis-path` is in the older form).
- **Central question:** How does a rigid body turn, and why and how fast does a spinning gyroscope precess instead of falling?
- **Answer:** L = Iω with the inertia tensor and dL/dt = τ; for a fast top the horizontal torque turns the large spin angular momentum about the vertical at Ωp = mgl/(I3ω3), independent of the tilt; the simulation keeps L_z to round-off, E and L·e3 to the method's accuracy, and its mean precession approaches Ωp with a correction falling as the inverse square of the spin.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph: "The lesson builds the inertia tensor ..., simulates a toy gyroscope in three dimensions, checks the simulation by the quantities the exact motion keeps and by its units, and checks the precession rate against the analytic limit of a fast top." The first paragraph (top, bicycle wheel, the Earth's axis, "a torque that would tip a body at rest instead turns the axis of a spinning one sideways") already carries the question.
- **Action (A):** Keep the question sentence; replace the method list by what the reader will be able to answer (why the axis moves sideways and how fast), with at most one clause on the checks.
- **What stays:** The first paragraph.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding.

### 3. Physical intuition

**Finding 3.1**
- **Weakness:** The central picture is only in words.
- **Evidence:** "Gyroscopic precession" and the self-check describe a vector picture (L along the axis, τ horizontal and perpendicular to it, dL turning the horizontal part of L about the vertical); the page has no diagram of it. The two figures are simulation outputs (the path from above; the convergence of the rate).
- **Action (D):** A conceptual diagram (Diagram Design; `pbc.authoring.diagrams`, `conceptual`): the top on its pivot with the weight at the centre of mass, L along the axis, τ horizontal, and dL turning L's horizontal part, with Ωp named; placed beside "Gyroscopic precession".
- **What stays:** The derivation and both figures.
- **Priority:** desirable. **Status:** unconfirmed.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust; prerequisites that the page does not use.
- **Evidence:** "The exact top can precess steadily at a constant tilt only at the rates that solve the equation of the tilt with θ̈ = θ̇ = 0, I1 cosθ Ω² − I3ω3 Ω + mgl = 0". The equation of the tilt is never written; the steady-precession quadratic carries the correction's power two (the claim of Figure 2) and the steady-precession check. The front matter lists `lagrangian-mechanics` and `hamiltonian-mechanics` as prerequisites, which the page never names. The quaternion equation dq/dt = ½(0, ω)q is also given without a word on the product; quaternions are in no prerequisite.
- **Action (A, or C):** Derive the quadratic in a few lines from the lesson's own dL/dt = τ for steady precession (the horizontal part of L rotating at Ω), or name the Lagrangian of the top as its source and keep the prerequisite for that reason; add one sentence on what the quaternion product does, or mark it as a tool the lesson uses without teaching.
- **What stays:** The quadratic, its slow root and correction, the program.
- **Priority:** desirable. **Status:** unconfirmed (prerequisite list confirmed).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code and table formatting on the page (G4, G5).
- **Evidence:** `draw_axis_path` (34 lines) and `draw_precession` (30; it draws the reference line through the first point, which the text states); `inertia_of_a_disc` (31), `conservation` (34), `precession` (31), `steady` (24), `other_units` (31), each about half table.
- **Action (B):** Source links for both drawing functions; exact selections that keep the central-difference check of dL/dt against the torque in `conservation`, the loop with `mean_precession_rate`, the limit and the slow root in `precession`, and the conversion to grams and centimetres in `other_units`.
- **What stays:** `inertia_tensor`, `parallel_axis`, the `top-equations` region with its notes, `simulate_top` with the renormalisation note, `steady_precession_rates`, `fast_top_rate`.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Labels that contradict each other, and an alt text that describes the cusps on the wrong side.
- **Evidence:** `fig-axis-path` (`els/M17-desk-img0.png`, zoom `els/M17-cusp-zoom.png`): the legend says "tip of the axis", the axis labels and the caption say "centre of mass" (the code plots `100 * arm * axes`, the centre of mass). The cusps point inward, towards the pivot (the axis at its highest point, as the text says), while the alt text says "a chain of small arcs that meet the outer edge in sharp points". The figure is in the older form (S-known-4).
- **Action (D, with B for the alt text):** Redraw in the figure language with the legend "centre of mass"; correct the alt text to cusps on the inner side of the path.
- **What stays:** The run, the caption's conclusion.
- **Priority:** desirable (the alt text is wrong for a reader who cannot see the figure). **Status:** confirmed.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a procedure, not on the answer (G8).
- **Evidence:** The last prose before Limits closes the unit check: "every formula of the program combines its inputs in dimensionally consistent ways, as the units of the fast-top limit in the explanation do." The answer to the opening (the axis turns sideways because dL/dt = τ, at mgl/(I3ω3)) was stated sections earlier.
- **Action (A, or C):** A short closing paragraph after the unit check that returns to the top and the bicycle wheel with what the reader can now say; or move the unit check before the precession sections, so that the lesson ends on the precession.
- **What stays:** All claims and numbers.
- **Priority:** optional. **Status:** unconfirmed.

The checks themselves are a model of the archetype: the conservation table with the reason why L_z is exact, the approach to the limit with a power that the theory predicts, the steady release as a second test, and a unit check with an honest limit.

### 8. Exercises

No finding. "A longer arm" makes the learner predict a factor and explain why the measured one differs; "Spin about a tilted axis" tests the inertia tensor (checked: α − arctan(½ tan α) is right for a flat disc).

### 9. Connections

No separate finding (see 4.1 on the prerequisites). It names the many-body lesson for the cancellation of internal forces.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Equation scrolls sideways at phone width.
- **Evidence:** At 375 px, L = Σ m r × (ω × r) = Iω joined to the definition of I by `\qquad`: 497 px in 318 px.
- **Action (B):** `equation-pair`.
- **What stays:** The equation.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 44 %, figures 3.3 %; the first figure stands at 60 % of the page, after 3 600 px of "The program" (G6). The precession table (481 px) hides the limit and difference columns on a phone (S-known-3).

**Reading pleasure:** strong opening ("the strangest result of elementary mechanics") and a clear physical argument; the page then becomes a chain of verified checks with a listing before each, and the lesson's most memorable fact, the sideways turn, never gets the picture it deserves (3.1).

**Keep:** the opening's top, wheel and Earth; the derivation of Ωp with its unit check; "This is a limit" and the slow root with its correction; the cusps read as "the release condition repeated"; the self-check with the "upward force" misconception; the limit of the unit check ("it does not check a quantity entered in a wrong unit in both").

---

## M15, Pendulum measurements lab (`site/lessons/mechanics/20-pendulum-measurements/`)

- **Slot:** M15, course lesson 16 of 18 (header: 16 of 56, G1; slot row "Experimental: real pendulum or accelerometer data", G2).
- **Archetype:** measured-data investigation (with a model and a simulated check of the analysis first).
- **Earlier revisions under the principles:** none (history: the lab's own feature for Issue #437, F174 for the header, and the figure-status rollout `0cdde75`; none of them under the principles).
- **Central question:** Does a real pendulum, recorded by others, behave as the models of M4, M6 and M12 say: the exact period against amplitude, 2π√(L/g) against length, and an exponential decay?
- **Answer:** The exact period removes nearly all of the amplitude dependence (a slight rise is left); every pendulum swings like a simple pendulum 4 to 10 mm longer than stated, and the lengths, not the periods, limit the test; the decay is not exponential: a quadratic drag explains a third to a half of the misfit on held-out trials, and the honest uncertainty of a period or a rate is the spread of the trials.

### 1. Introduction

No finding. "Three lessons of this course described the pendulum ... Each model was checked against its own simulations, and none against a pendulum." is the best opening of the group: it names what the course has not yet done, who measured, and three questions with checkable answers.

### 2. Language

**Finding 2.1**
- **Weakness:** Housekeeping prose in the narrative.
- **Evidence:** After the data card, before the first observation: "The card labels the angle a raw measurement and the cleaned files processed measurements; every figure here selects part of the angle or derives from it, so every figure says processed. The record's licence, Apache-2.0, permits redistribution and derived figures; the card gives the attribution, which every figure carries, and the files are unchanged."
- **Action (A):** Keep the first sentence of the paragraph (which runs and which window); reduce the status and licence sentences to one clause, or move them into the card's summary (G7).
- **What stays:** The window, the selection of runs, the status of every figure.
- **Priority:** optional. **Status:** unconfirmed.

Otherwise the prose is precise and readable for a dense lab; "these periods measure the pendulum more precisely than its lengths are known" is a sentence a learner remembers.

### 3. Physical intuition

No finding. The effective length is built from the torque on a body, with the two directions in which parts of the pendulum move it; the quadratic drag is introduced by what it would do (a large swing dies faster) and what test can catch it.

### 4. Mathematics

No finding. The inversion of the exact period, L_eff = I/(md) with the parallel-axis theorem, and the averaged envelope with κ = 4βω0/(3π) are stated with their reasons (checked: the coefficient and the solution are right); the averaging is a stated approximation whose bias the simulated check measures.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, with two calculations inside (G4).
- **Evidence:** `draw_record` (37 lines), `draw_period_amplitude` (91 lines, 2 193 px), `draw_length` (69), `draw_damping` (72): 269 lines, about 6 500 px at desktop. Read first: `draw_period_amplitude` defines the residual panel's reference, the exact period at the mean T0 pooled over the three trials (`common = float(all_t0.mean())`, `model = ...`, `1000 * (c.period - model)`); the claim's "slight rise" is read in that panel. `draw_length` converts each T0 into L_eff − L in mm, the quantity of Figure 3 (stated in its caption and the prose formula).
- **Action (B):** Source links for `draw_record` and `draw_damping`; exact selections of the residual lines of `draw_period_amplitude` and of the excess-length lines of `draw_length`, the formatting behind the links.
- **What stays:** Those calculations on the page; all figures, captions, provenance.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting inside an analysis listing (G5).
- **Evidence:** `length_models` (94 lines, 2 265 px, the longest listing of the group): the three fits and the scaling of the errors by √χ²_red (with its comment, which the claim's "with the error scaled for the misfit" rests on) are followed by about 40 lines of row strings, formats and caption.
- **Action (B):** Exact selection from the start to the scaled errors; the table behind the link.
- **What stays:** The fits, the comment on scaled errors, `simulated_record`, `small_amplitude_period`, `damped_pendulum`, `amplitude_envelope`, the `choices` region (the decisions before the data, well placed).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figures not legible at phone width (S-known-4).
- **Evidence:** All four in the older form; on the phone the four-panel damping figure is unreadable (`els/M15-phone-img3.png`), and the period-amplitude legend (6.2 pt) cannot be read.
- **Action (D):** Redraw in the figure language (the measured-data rules of the visualization skill: residual panels kept, status and credit unchanged); the damping figure may need two figures or a taller form.
- **What stays:** Data, series, panels, captions, status, credit.
- **Priority:** desirable. **Status:** confirmed.

**Finding 6.2 (SCIENTIFIC, caption)**
- **Weakness:** Caption slightly smaller than its numbers.
- **Evidence:** Figure 3 caption: "both miss them by about a millimetre or less"; the claim below gives the line's largest residual as 1.5 mm.
- **Action (A):** "by up to one and a half millimetres" (or "about a millimetre"), from the executed number.
- **What stays:** The figure and the claim.
- **Priority:** optional. **Status:** confirmed (caption and rendered number observed).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (archetype order).
- **Evidence:** The first look at the measured record (Figure 1) stands at 13 417 px of 33 872 at desktop (22 471 of 47 871 on the phone), after the assumptions, the explanation, the code, the simulated check and the 4 126 px data card (G7). `docs/authoring.md`: "A measured-data lab shows its first observation early".
- **Action (C):** Move Figure 1 with its observational claim (or a short version of it) to a short section before "Assumptions", as the guide asks; the simulated check and the lineage keep their order.
- **What stays:** The lineage; the simulated check before the analysis of the data.
- **Priority:** desirable. **Status:** confirmed (positions measured).

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** A conclusion wider than the scope of its claim.
- **Evidence:** "What the lab shows": "The exact period removes nearly all of the amplitude dependence of the measured period ... and leaves a slight rise with amplitude, a few per cent of the slope". The claim's scope is "the three air-only trials of the shortest length". The data card on the same page (Uncertainty) says: "The corrected period still varies with amplitude by -0.17 to +0.41 ms per degree, without a common sign", for the first trials of the lengths; the lesson's slopes at the shortest length are 0.06 to 0.10 ms per degree.
- **Action (A):** Restore the scope in "What the lab shows" ("for the shortest pendulum"), and, if the dossier confirms the card, say in one clause that other lengths leave a residual slope of either sign.
- **What to check:** the slopes after correction for every length (the dossier and `amplitude_slope` on the first trial of each length) against the card's sentence.
- **What stays:** The claim and its numbers.
- **Priority:** desirable. **Status:** unconfirmed.

The rest is exemplary for the archetype: the analysis checked on a simulated record before any data (with the bias it will carry), repeated trials that turn a standard error into a spread, three models judged by χ² with an honest "That is not a measurement of g", held-out trials for the damping laws, and a closing section "What the lab shows" that answers the three opening questions and names what is left.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC, value)**
- **Weakness:** A stated value that differs from the page's measurement.
- **Evidence:** Exercise 1: "The shortest pendulum was released at about 44°" (`amplitude_exercise` uses 44.0); the observational claim says it "is released at 3.06 s from 46°" and the analysed window starts at 43°.
- **Action (E):** Decide which angle the exercise means (the release, 46°, or the first analysed amplitude, 43°) and align text and code.
- **What stays:** The exercise and its point (the exact correction, not its first term).
- **Priority:** optional. **Status:** confirmed (both numbers observed).

Both exercises test the lab's central ideas (why the exact correction, what an effective length can and cannot say) and differ in kind.

### 9. Connections

No finding in the text: the opening names exactly what it takes from M4, M6 and M12, and "What the lab shows" returns to them. Outside the text: the pager does not lead to M16 (S-known-1), the slot row (G2) and the course introduction (G3).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A very long page whose results are far apart.
- **Evidence:** 33 872 px at desktop and 47 871 px on the phone, the longest of the group: the data card 4 126 px (G7), 269 lines of drawing code (5.1), the 94-line `length_models` (5.2), and seven wide tables (649 to 701 px at 375 px; S-known-3). One equation scrolls at 375 px (T(A) with both forms joined, 352 px).
- **Action (B):** No new action beyond G7, 5.1 and 5.2, which together remove about 10 000 px at desktop without touching a result; break T(A) after the first equality.
- **What stays:** Every section, table, claim and figure.
- **Priority:** desirable. **Status:** confirmed (measured).

Balance: code 37 %, figures 5.2 %.

**Reading pleasure:** intellectually the richest page of the group, a real investigation with real surprises (the pendulum is longer than stated; the decay is not exponential; trials disagree), told honestly. The pleasure is buried by length: the reader crosses a data card, a housekeeping paragraph and long drawing listings before seeing the pendulum swing.

**Keep:** the opening ("none against a pendulum"); the simulated record checked first, with its stated bias; "So the uncertainty of a period is the spread of the trials"; "That is not a measurement of g"; "these periods measure the pendulum more precisely than its lengths are known"; held-out trials for the damping laws; "What the lab shows"; the self-check on a standard error read as an uncertainty.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Site | G1 header "lesson N of 56" for an 18-lesson course | E (generator) | necessary | no |
| Site | G7 data card open in full (4 126 px) before the first observation; licence shown as "equivalent-permission" | B (central) | desirable | no |
| Curriculum / intro | G2 M15 slot title "real pendulum or accelerometer data"; G3 introduction never names M15 | E / A | desirable | no |
| Group | G4 drawing code shown whole in all five (631 lines); G5 table formatting in experiment listings | B | desirable | no |
| M12 | 7.1 half-power width measured on A², defined on A²Ω² in the text (part of the 3 % Q difference) | E or A | desirable | **yes**: check definition, `half_power_width`, claim scope |
| M12 | 7.2 "1.571 rad" is the constant π/2, presented as observed | A (or E) | desirable | **yes** (wording of a result) |
| M12 | 9.1 pointers to M14 (stiffening spring) and to the "pendulum and accelerometer lab" do not hold | A | desirable | no |
| M12 | 6.2 no phase figure; 10.1 three equations scroll at 375 px; 1.1 roadmap opening | D / B / A | desirable | no |
| M13 | 7.1 ends without a conclusion; 6.1 figure-eight "drawn separately" not visible | A / D | desirable / optional | no |
| M13 | 7.2 closure attributed to the eight digits without a test | A (or E) | optional | **yes** (observation) |
| M14 | 5.1 `draw_limit_cycle` (81 lines) holds the two runs: select them, link the rest | B | desirable | no |
| M14 | 10.1 three `\qquad` equations scroll at 375 px | B | desirable | no |
| M17 | 6.1 legend "tip of the axis" vs "centre of mass"; alt text puts the cusps on the outer edge | D + B | desirable | no |
| M17 | 3.1 no conceptual diagram of L, τ and dL for precession | D | desirable | no |
| M17 | 4.1 steady-precession quadratic quoted without its equation of the tilt; unused prerequisites; quaternion unexplained | A / C | desirable | no |
| M15 | 7.1 first observation at 40 % of the page | C | desirable | no |
| M15 | 7.2 "What the lab shows" generalises the residual slope beyond the shortest length; the card says other lengths differ in sign | A | desirable | **yes**: check slopes per length |
| M15 | 5.1/5.2 269 lines of drawing code (keep the residual and excess-length lines), 94-line `length_models` | B | desirable | no |
| M15 | 8.1 exercise "released at about 44°" vs measured 46°; 6.2 caption "a millimetre or less" vs 1.5 mm | E / A | optional | yes (values, minor) |

**Recurring patterns:** drawing and table code shown whole (all five);
`\qquad` pairs that scroll on a phone (M12, M14, M17); older figures (M12,
M17 one, M15 all); roadmap second paragraphs (M12, M17); conclusions missing
in M13 and M17. **Lessons with no finding on most items:** M13 and M14 (both
in the figure language, both with strong derivations). **No lesson needs a
change of a claim; the four scientific escalations are checks of wording or
of a definition against the code.**
