# F160 assessment: Electromagnetism (9 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the two readers' full records (EM1 to EM5; EM6, EM7, EM8, EM9).

## 1. Compact triage summary

**Scientific escalations after the independent check** (12 checked: 6
confirmed errors, 4 wordings too wide, 2 unclear explanations, none
unfounded).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| EM9 (capstone) | The quantisation table's column "gain loss, expected" computes the coherent term μ² alone, while the caption says "against the exact expectation". The gap to μ² is 20 to 45 standard errors (systematic); the gap to the full expectation is at most 1.3. The claim presents the 0.071 dB gap as agreement and the next sentence calls it Monte Carlo scatter. The lesson's decision (6 bits, the 3 dB rule) does not depend on this column | confirmed error | **code, executed output, claim text** |
| EM9 | Caption of the channel-error table: "a negative change is a loss"; the positive values are the losses | confirmed error | caption (a code string) |
| EM9 | "A few hundredths of a decibel even at ten degrees" against 0.1224 dB in the table | confirmed error | prose |
| EM9 | The decision drops "in this realised array" from the pass result. Side observation of the check: with 6 bits, about one realised array in four has an update above the limit; whether the criterion applies to each array or to the one drawn is the owner's question | wording too wide | prose |
| EM9 | A claim span says "at least -31.4 dB below the receiver" (a sign slip) | confirmed on the page | **claim text** (wording only) |
| EM6 | The TE10 field is called E_z in the text, the colour bar and a displayed docstring, though the page defines z as the guide's axis and says TE has E_z = 0; the computation is right | confirmed error (notation) | prose, figure label, docstring |
| EM8 | Figure 2's legend states the model's largest \|Z\| lies at 1/(2π√LC); the page itself says it does not (1546.2 against 1546.9 Hz) | confirmed error | legend (a code string) |
| EM2 | Assumption: "(v/c)² below a part in ten million" does not cover the electron of exercise 2 | wording too wide | prose |
| EM3 | "On its wire the magnetic field is practically zero": about a tenth of the peak on one side | wording too wide | prose |
| EM4 | "7.2e-04 slower" holds for the dielectric; vacuum is 5.8e-4 | wording too wide | prose |
| EM8 | Exercise: "as it must if the model is right" does not follow from the argument | wording too wide | prose |
| EM2 | The helix exercise hides a 0.05 % effect by switching periods; the drift example needs one clause on how ω is measured | unclear explanation (the reader's "identity" and "circular" go too far) | prose |

**Plain errors, confirmed on the page:** EM4 "the next lesson uses a
simpler graded conductivity" means EM6; EM2 "the leapfrog method of the
mechanics course" (the course says velocity Verlet); EM4 the Yee pair
overflows at 1280 px.

**Recurring patterns:** table formatting in experiment listings in every
lesson; drawing functions shown whole (EM1 to EM3, EM7, EM8) or neither
shown nor linked (EM4, EM5, EM6, EM9); no closing paragraph in EM1 to EM4;
both labs show the first observation late, and EM8's data card gives the
fitted R, L, C before the lab fits them; data cards show internal words
("spike", "dossier"); EM7 and EM8 share an argument and a self-check and
do not name each other; figures in the older style, EM4's field plane
unreadable at 375 px. New diagrams proposed: the Yee grid (EM4), the
circuit (EM5), the swept strip (EM3). EM9, redesigned earlier, keeps its
brief before the method; its findings are about wording and the table.

**Site findings (central):** three disagreeing orders: the curriculum has
EM6, EM7, EM8, EM9, the pager goes EM6, capstone, RLC lab, S-parameter
lab; the header says "lesson N of 15" for a course of nine and counts
agent lessons, against the course page's own statement that no lesson of
the course uses an agent.

---

## 2. The independent scientific check

# Electromagnetism, EM1 to EM9: independent check of the scientific review findings

Second reader, read-only. Repository at `094f0c1` (main). Sources: the two reader
records (`scratchpad/f160-r04/electromagnetism-part1.md`, `scratchpad/f160-r05/electromagnetism-part2.md`),
the lesson sources `site/lessons/electromagnetism/<dir>/index.qmd`, the experiments in
`src/pbc/electromagnetism/experiments/`, the library modules, and the published pages
(fetched with curl on 2026-12-09, text extracted to `scratchpad/f160-science/pages/*.txt`).
Computations: scripts `em2.py`, `em3.py`, `em8.py`, `em9.py`, `em9b_check_seed302.py`,
`em9b_many.py` in `scratchpad/f160-science/`, each run with `uv run --locked python` (a few seconds each).

Findings checked: every finding marked SCIENTIFIC in the two records, and every row of the
two triage tables with a scientific mark (EM2 8.1, 7.1, 2.1; EM3 7.1; EM4 2.1 "fidelity";
EM8 6.1, 8.1; EM9 7.1, 7.2, 2.1, 7.3), plus EM6 2.1, which the caller listed (its record
marks it "no (notation)"). The list in the brief is complete; no further scientific mark was found.

## Summary

| Finding | Classification | What is affected | Changes claim / equation / value / output / code | Confidence |
|---|---|---|---|---|
| EM2 8.1 helix pitch | unclear explanation | exercise 3 solution prose; `helix()` | code and output only if the alternative comparison is chosen; prose otherwise. No claim span. | high |
| EM2 7.1 drift with expected drift in ω | unclear explanation (no scientific error) | prose of the drift example | no (one clause of prose) | high |
| EM2 2.1 (v/c)² bound | wording too wide | Assumption 2 prose | no | high |
| EM3 7.1 "practically zero" | wording too wide | interpretation prose after the tube claim (l. 355); opening l. 59 softer | no | high |
| EM4 2.1 "7.2e-04 slower" | wording too wide | prose after the wave-speed claim (l. 269) | no (prose; the number and its cell stay) | high |
| EM6 2.1 E_z for TE10 | confirmed error (notation; the computation is right) | prose l. 290, colour-bar label of Figure 2, docstring of `guide_run` (displayed) | code (label and docstring strings) and the figure image; no value, no claim span | high |
| EM8 6.1 legend | confirmed error | Figure 2 legend (`draw_resonance_detail`) | code (label string) and figure image; no value | high |
| EM8 8.1 "as it must" | wording too wide | exercise 2 solution prose (l. 496) | no | high |
| EM9 7.1 quantisation gain column | confirmed error | executed table column "gain loss, expected" and caption; inline number `quantisation-gap`; claim span text; the "scatter" sentence after the claim; front-matter outcome wording | yes: code, executed output (column values, inline number), claim span text | high |
| EM9 7.2 channel-table caption | confirmed error | executed table caption (and column name) | code (caption string) and output caption; no value | high |
| EM9 2.1 "a few hundredths ... at ten degrees" | confirmed error | prose after the channel-error claim (l. 552) | no | high |
| EM9 7.3 decision drops "one realised array" | wording too wide | decision item 4 (l. 709 to 711) | no | high (quantified below) |

---

## EM2, Charged particles in electric and magnetic fields

### EM2 8.1: the helix exercise ("an identity presented as a comparison")

**Evidence.** Exercise text (`02-charged-particles-in-fields/index.qmd` l. 452 to 455): "measure how
far it advances along the field per turn. Compare with the speed along the field times the period."
Solution (l. 468 to 470): "The proton advances 1.9688 mm ... and the speed along the field times the
period of the simulated turn gives 1.9688 mm." Code (`charged_particles_in_fields.py` l. 317 to 320):

```
omega = measured_angular_frequency(orbit.t, orbit.v)
turns_made = omega * orbit.t[-1] / (2 * np.pi)
pitch = (orbit.x[-1, 2] - orbit.x[0, 2]) / turns_made
expected_pitch = 3e4 * 2 * np.pi / omega
```

**Derivation.** pitch = Δz · 2π/(ω t_end); expected = v_z · 2π/ω. Their ratio is Δz/(v_z t_end): the
measured ω cancels. So the comparison is not an identity by construction, as the reader says ("cannot
fail"); it tests exactly one thing, that the motion along the field is uniform at 30 km/s (Δz = v_z t).
That is the physics the hint names ("the speed along it does not change"). It cannot fail for this
pusher with B along z and E = 0, because Boris leaves v_z untouched exactly.

**Numbers** (`em2.py`): pitch 1.96884538 mm, expected 1.96884538 mm, relative 1e-14; the spread of
v_z over the run is exactly 0. With the period of the physics 2π/ω_c, which the page states as
`period-ns` and which the exercise's "the period" most naturally means, v_z T = 1.96783 mm: the
pusher turns 0.051 % slowly at 80 steps per turn (boris_frequency/ω_c = 0.999486). A learner who
follows the question with the lesson's period finds a 0.05 % difference that the solution hides by
switching to "the period of the simulated turn".

**Classification: unclear explanation.** No number or statement is false; the solution does not say
that the turn count cancels and that the check reduces to "v_z stays 30 km/s", and the question's
"the period" is ambiguous. The reader's "cannot fail" is too strong (it would fail with a field
component along z or a pusher that couples z).

**Smallest correction.** One sentence in the solution: the count of turns cancels, so the equality
says that the speed along the field stays at 30 km/s; with the period 2π/ω_c of the physics the
expected pitch is 1.9678 mm, 0.05 % shorter, the pusher's slower turn of the first example.
(The reader's option E, comparing with 2π/ω_c in code, would mix the pusher's frequency error into a
helix check; not needed.) Changes prose; an extra inline number would change code and output.
No claim span (the exercise has none). **Confidence:** high.

### EM2 7.1: the expected drift enters the measurement of ω

**Evidence.** `drift_run` l. 218 to 219: `omega = measured_angular_frequency(orbit.t, orbit.v,
drift=expected)`, then `found = guiding_centre_velocity(orbit.t, orbit.x, omega)`. Prose (l. 300 to
301): "The velocity of the centre of each orbit is fitted and compared with E×B/B²." The claim
(l. 333 to 337) has tolerance 1e-8.

**Why the drift is used.** The particles start at rest, so the velocity is v_d + a vector of size v_d
turning at ω: it passes through zero once a turn and its angle is undefined there. Without the drift
the angle fit is meaningless (ω = 1.4e4 rad/s instead of 9.57e7, and the fitted drift is off by a
factor 7.7). Subtracting a drift is needed to measure ω from the velocity at all.

**Numbers** (`em2.py`, proton and electron alike):

| ω used in the centre fit | relative gap to E×B/B² |
|---|---|
| measured with the expected drift (as in the code) | 1.8e-15 |
| `boris_frequency(ω_c, Δt)`, no drift used | 1.1e-15 |
| ω_c of the physics | 8.7e-8 (fails 1e-8) |
| measured with the drift assumed 1 % wrong | 3.0e-9 |
| ... 5 % wrong | 1.5e-8 |
| ... 50 % wrong | 1.3e-7 |

The assumed drift only sets ω (to 1e-6 per per cent of error); the fitted centre velocity does not
move toward the assumed value (a 1 % wrong drift moves the result by 3e-9, not 1e-2). A wrong
formula would therefore make the check fail, never pass falsely. The ω used equals the pusher's own
frequency to round-off.

**Classification: unclear explanation (no scientific error).** The check is sound and not circular;
only the method is unstated. **Smallest correction:** one clause: "the frequency of the turn is
measured from the velocity relative to the drift, and the centre is fitted with it". Prose only.
**Confidence:** high.

### EM2 2.1: "below a part in ten million"

**Evidence.** l. 66 to 68: "At a speed v the relativistic correction is of order (v/c)²; for the
speeds of the lesson it is below a part in ten million."

**Numbers.** (v/c)² and γ − 1 ≈ (v/c)²/2:

| speed | where | (v/c)² | γ − 1 |
|---|---|---|---|
| 100 km/s | proton, examples | 1.11e-7 | 5.6e-8 |
| 50 km/s | ions, exercise 1 | 2.8e-8 | 1.4e-8 |
| 30 km/s | helix, exercise 3 | 1.0e-8 | 5.0e-9 |
| 10 km/s | drift E/B | 1.1e-9 | 5.6e-10 |
| 1000 km/s | electron, exercise 2 | 1.1e-5 | 5.6e-6 |

The cyclotron frequency and radius change by the factor γ, so "the correction" is γ − 1. It is below
1e-7 for every speed except the electron of exercise 2 (5.6e-6). (For the proton, (v/c)² itself is
1.11e-7, just above the bound; the bound holds for γ − 1.) The printed electron values (1.399 MHz to
three decimals, the radius to 0.1 cm) are unaffected: the shifts are 8e-6 MHz and 6e-5 cm.

**Classification: wording too wide.** **Smallest correction:** "for the proton of the examples below
a part in ten million; for the electron of exercise 2, a few parts in a million". Prose only.
**Confidence:** high.

## EM3, Induction

### EM3 7.1: "on its wire the magnetic field is practically zero"

**Evidence.** l. 354 to 356: "The loop around the tube picks up nearly all of that, though on its wire
the magnetic field is practically zero: the EMF counts the flux inside, not the field on the wire."
Same page, published text identical. Geometry (`faradays_law_and_induction.py` l. 202 to 203): the
loop "around" spans x from −5 to 4 cm and y from −4 to 3 cm; the tube is B = B₀ exp(−r²/a²) with
a = 2 cm (`induction.flux_tube_fields`).

**Derivation.** The nearest point of the wire to the axis is (0, 3 cm): r = 1.5a, B = B₀e^(−2.25) =
0.105 B₀.

**Numbers** (`em3.py`, 400 nodes per side):

| loop | largest B on the wire / B₀ | mean B on the wire / B₀ | EMF / rate of the tube's flux |
|---|---|---|---|
| around | 0.105 | 0.010 | 0.978 |
| beside | 0.018 | 0.005 | 0.0016 |
| across the edge | 0.939 | 0.408 | 0.409 |

A tenth of the peak on one side is small but not "practically zero"; the loop "beside", which the
sentence contrasts, has a smaller field on its wire (0.018) than the loop "around". The physical
point (EMF counts enclosed flux) stands; the opening (l. 59, "nearly zero") is milder and defensible
for the mean (1 %) but not for the upper side. The self-check (l. 385, 393, 425) speaks of a long coil
"far outside it", where the statement is correct; no change there.

**Classification: wording too wide.** **Smallest correction:** "though on its wire the magnetic
field is at most a tenth of its peak, and on most of it far less". Prose outside the claim span; the
claim span (l. 345 to 349) is unaffected. **Confidence:** high.

## EM4, The Maxwell equations and FDTD

### EM4 2.1: "With eighty cells per wavelength the pulse is still 7.2e-04 slower than light"

**Evidence.** l. 268 to 269, after the claim span (which ends at l. 268). The value is
`speed-gap-fine = max(1 − row[2] for row in finest)` (`maxwells_equations_and_fdtd.py` l. 157 to 158),
the larger of the two media. Published table: n = 1, 80 cells: 0.99942 (gap 5.8e-4); n = 2, 80 cells:
0.99928 (gap 7.2e-4).

**Derivation.** The group-velocity deficit (kΔx)²(1 − S²)/8: vacuum, S = 0.5, kΔx = 2π/80:
0.0061685 × 0.75/8 = 5.78e-4; dielectric, S_eff = S/n = 0.25: 0.0061685 × 0.9375/8 = 7.23e-4. Both
match the table. "Slower than light" means slower than c/n in the dielectric.

**Classification: wording too wide** (the number is the maximum, the sentence reads as the single
pulse, and "light" is c/n in the second medium). **Smallest correction:** "still up to 7.2e-04 slower
than light in its medium (5.8e-4 in vacuum)". Prose only (a second inline number would need code).
**Confidence:** high.

## EM6, Waveguides and antenna basics

### EM6 2.1: "the complex amplitude of E_z" for the TE10 field

**Evidence.** l. 97 to 100 define z as the guide's axis and say "TE modes have E_z = 0"; l. 125 to
126: TE10 has "E_y ∝ sin(πx/a)"; l. 130 to 133: the TE_m0 fields "are exactly the two-dimensional TM
fields of the FDTD lesson" (whose field out of its plane is E_z, EM4 l. 69). Then l. 290: "From the
steady state, the complex amplitude of E_z on the centre line gives the wavenumber ...". Colour bar of
Figure 2: "$E_z$ / its largest value" (`waveguides_and_antenna_basics.py` l. 396). Docstring of
`guide_run` (l. 146 to 147, shown on the page): "the complex amplitude of E_z on the centre line, a
snapshot of E_z".

**Physics.** In the guide's frame (z along the guide) TE10 has E_z ≡ 0; the field computed is the
guide's E_y, which is the solver's E_z of the plane (x, z_guide) it spans. The computation, the
wavenumbers and the figure's values are right; only the symbol is wrong in the page's own convention.

**Classification: confirmed error (notation).** A reader who follows the definitions reads that a TE
mode, whose E_z is zero, is measured by its E_z. **Smallest correction:** "the complex amplitude of
the field across the guide, E_y (the solver's E_z)" at l. 290; colour-bar label "E_y / its largest
value"; the same in the docstring. Changes code (two strings) and the rendered figure; no value, no
claim span, no equation. **Confidence:** high.

## EM8, RLC circuit measurements

### EM8 6.1: Figure 2 legend "largest |Z| of the model, at 1/(2 pi sqrt(LC))"

**Evidence.** `rlc_circuit_measurements.py` l. 454 to 458: the line is drawn at
`hz(impedance_peak(tank))` with the label "largest |Z| of the model, at 1/(2 pi sqrt(LC))". The
explanation (l. 132 to 133): "The largest |Z| is a third frequency, between ω_z and ω_0, which has no
short closed form". The claim after Figure 2 (published): "undamped resonance 1/(2π√LC) at 1546.9
Hz, its largest |Z| at 1546.3 Hz, and the zero of its phase at 1514.9 Hz".

**Numbers** (`em8.py`, rounded fitted values R = 9.537 Ω, L = 4.849 mH, C = 2.1832 µF): f₀ =
1546.85 Hz, peak 1546.22 Hz, phase zero 1514.84 Hz; f₀ − f_peak = 0.62 Hz (4e-4 relative). On the
1000 to 2400 Hz axis the two positions are indistinguishable, so the figure looks right; the label
asserts an identity the page denies two sections earlier.

**Classification: confirmed error** (legend text). **Smallest correction:** "largest |Z| of the
model". Changes code (one string) and the figure image; no value, no claim span. **Confidence:** high.

### EM8 8.1: "as it must if the model is right"

**Evidence.** Exercise 2 (l. 476 to 496) computes the largest distance of the nearest sample from a
peak: half a step, 2.9 %. The solution ends: "The highest measured sample of the lab lies within that
distance of the model's peak, as it must if the model is right." Limits (l. 421 to 423): known from
the samples "only to within one step, about six per cent".

**Argument.** For a unimodal peak the highest sample is one of the two samples that bracket it, so
it is within one step (5.9 %) of the true peak; it is within half a step only when it is also the
nearer of the two, which holds for a peak symmetric on the sampling axis. Numbers (`em8.py`): the
brackets of the model peak 1546.2 Hz are 1496.4 Hz (log distance 0.0328) and 1584.5 Hz (0.0245);
the highest measured sample 1584.5 Hz is the nearer one, 2.48 % above, within 2.92 %. So the
statement is true here, but "must" does not follow from the exercise; and even a right model does
not force it.

**Classification: wording too wide.** **Smallest correction:** "lies within that distance of the
model's peak; the highest sample need only be within one step, but here it is also the nearer one".
Prose only. **Confidence:** high.

## EM9, Adaptive phased-array beam steering (`07-adaptive-phased-array-beam-steering`)

### EM9 7.1: the quantisation table's "gain loss, expected" column (most important)

**Evidence.**
- Theory (l. 216 to 224): E|AF(ψ)|² = μ²|AF_ideal(ψ)|² + (s − μ²)Σ|w_n|², "exactly"; "The beam
  loses the factor μ², and a floor (s − μ²)Σ|w_n|² fills every null and sidelobe."
- Code, `degradation` (`adaptive_phased_array_beam_steering.py` l. 446 to 461): the row is
  `(bits, -db(m**2), -db(toward.mean() / main_power), db(expected_null / expected_main),
  db(away.mean() / toward.mean()))`. `expected_main = expected_power(sqrt(main_power), ideal, m)`
  is computed on l. 449 but not used for the gain column; it is used only for the null column.
- Header "gain loss, expected" (l. 468), caption (l. 472 to 476): "... the mean loss of power toward
  the receiver and the mean power toward the interferer relative to it, against the exact
  expectation."
- `quantisation-gap` = max |row[2] − row[1]| (l. 478 to 481).
- Claim span (l. 513 to 519): "Over 20000 realised arrays per row, the mean gain loss agrees with the
  expected μ² to 0.071 dB and the mean null depth with the exact expectation to 0.06 dB." Outside the
  span, next sentence: "The remaining gap is the scatter of a finite Monte Carlo average."
- The channel-error table (code l. 505 to 537) computes its gain column with the full
  expectation, `-db(expected_main / main_power)`; the two tables use different yardsticks.
- Published table (2 to 7 bits): expected 0.912, 0.224, 0.056, 0.014, 0.003, 0.001; mean 0.841, 0.208,
  0.052, 0.013, 0.003, 0.001.

**Derivation.** With g_n = e^{jδ_n}, δ_n independent and uniform on (−Δ/2, Δ/2) (which the random
insertion phases make true): E g_n = μ = sinc(Δ/2), E|g_n|² = s = 1. Then
E|Σ g_n w_n a_n|² = Σ_{m≠n} μ² w_m w_n* a_m a_n* + Σ_n |w_n|² = μ²|AF|² + (1 − μ²)Σ|w_n|².
Toward the receiver the expected power ratio is therefore
μ² + (1 − μ²) Σ|w_n|²/|AF_ideal|², not μ². μ² alone is the power of the mean (coherent) field,
|E AF|²/|AF|², not the mean power. For this design Σ|w_n|²/|AF_ideal(ψ_r)|² = 0.0726 (the inverse
of N times the taper-and-null efficiency, 1.16/16).

**Numbers** (`em9.py`, same seed and draw order as `degradation`; the published 0.912 and 0.841
are reproduced):

| bits | −dB(μ²) (column) | −dB(E P / P_ideal), full | Monte Carlo mean | SE of mean | gap to μ² (SE) | gap to full (SE) |
|---|---|---|---|---|---|---|
| 2 | 0.9121 | 0.8390 | 0.8408 | 0.0016 | 0.0713 (44.5) | −0.0017 (−1.1) |
| 3 | 0.2244 | 0.2077 | 0.2078 | 0.0004 | 0.0166 (42.4) | −0.0001 (−0.2) |
| 4 | 0.0559 | 0.0518 | 0.0517 | 0.0001 | 0.0041 (42.5) | 0.0001 (0.6) |
| 5 | 0.0140 | 0.0129 | 0.0130 | <0.0001 | 0.0010 (38) | (−0.4) |
| 6 | 0.0035 | 0.0032 | 0.0032 | <0.0001 | 0.0002 (31) | (−0.9) |
| 7 | 0.0009 | 0.0008 | 0.0008 | <0.0001 | 0.0001 (22) | (1.3) |

The gap to μ² is systematic in every row, 20 to 45 standard errors, about 8 % of the loss itself;
the gap to the full expectation is within 1.3 SE. The reader's figures (0.839 against 0.841; 0.224
against 0.208) are confirmed. The null columns are fine: their gaps (0.041, 0.055, 0.056, 0.005,
0.025, 0.001 dB) are 0.1 to 1.9 standard errors (delta-method SE about 0.03 dB), so for the null
"scatter" is the right explanation.

**What exactly is wrong.**
1. The executed table's column "gain loss, expected" computes −10 log10 μ², the loss of the coherent
   field, while its caption says "against the exact expectation" of "the mean loss of power". The
   column is mislabelled with respect to its caption, and it is not the exact expectation the page
   derives (that is the other table's yardstick).
2. The claim span's text: "agrees with the expected μ² to 0.071 dB" is literally a true difference,
   and it names μ², but "agrees" presents as agreement a systematic gap of 45 standard errors that the
   page's own formula explains. Read with the caption, it tells the reader the Monte Carlo confirms
   the exact expectation for the gain, which it does only to 0.002 dB if the right expectation is used.
3. The sentence after the span, "The remaining gap is the scatter of a finite Monte Carlo average", is
   wrong for the gain gap (it is the floor term (1 − μ²)Σ|w|² toward the receiver) and right for the
   null gap.
4. The front-matter outcome (l. 22, "compare the measurement with the exact expectation") is met for
   the null and the channel errors but not for this column.

**Does the decision depend on it? No.** The chosen number of bits comes from the "decision" table
(the 95th percentile of the null depth with channel errors and quantisation, code l. 539 to
560); the feasibility rule (3 dB) from `realised_gain` of the ideal weights; the decision's null
item from the decision table. No number of the gain column enters any of them; the decision claim
lists `quantisation` as evidence, but only for context. The physics of the lesson ("the beam loses
the factor μ², and a floor fills every null") is right; the error is in what the column is called
and how its gap is explained.

**Classification: confirmed error.** **Smallest correction (preferred):** compute the column as the
channel table does, `-db(expected_main / main_power)` (values become 0.839, 0.208, 0.052, 0.013,
0.003, 0.001), the inline `quantisation-gap` becomes 0.002 dB, the claim reads "the mean gain loss
agrees with the exact expectation to 0.002 dB", and the scatter sentence then holds for both. This
changes code, executed output (a column, an inline number) and the claim span's text; no equation.
Alternative (keeps the values): header "gain loss, μ² alone", caption "against μ² for the gain and
the exact expectation for the null", and replace the scatter sentence for the gain by "the gain gap
is the floor (1 − μ²)Σ|w_n|², which adds power toward the receiver as well"; this changes code
(header and caption strings), the executed table's header and caption, prose, and arguably the claim
span ("agrees" would need softening). **Confidence:** high; the only judgement is which of the two
corrections the owner prefers.

### EM9 7.2: channel-error caption "a negative change is a loss"

**Evidence.** Code l. 505 to 535: columns "gain change, expected" = `-db(expected_main / main_power)`
and "gain change, mean" = `-db(toward.mean() / main_power)`; caption "...; a negative change is a
loss." Published values 0.0011 to 0.1224, all positive.

**Derivation.** At 1° rms: μ² = e^(−σ²) = 0.999695, s = 1.0004, so E P/P = 0.999695 + (s − μ²) ×
0.0726 = 0.99975, below one: a loss, and −dB of it is +0.0011. Positive values are losses.

**Classification: confirmed error** (caption sign contradicts the values). **Smallest correction:**
"a positive value is a loss", or rename the columns "gain loss" as in the quantisation table. Code
(caption or header strings) and executed output (caption); no value. **Confidence:** high.

### EM9 2.1: "a few hundredths of a decibel even at ten degrees"

**Evidence.** l. 552 to 553, outside the channel claim span; the published table: 0.0011, 0.0048,
0.0305, 0.1224 dB at 1, 2, 5, 10° rms (expected and mean agree at 10°: 0.1224). 0.12 dB is twelve
hundredths, not a few.

**Classification: confirmed error** (a wrong number in words; the point "hardly suffers, the null
suffers first" stands, since the null fills by 16 dB over the same range). **Smallest correction:**
"a few hundredths of a decibel up to five degrees, about a tenth at ten". Prose only. **Confidence:**
high.

### EM9 7.3: the decision drops "one realised array"

**Evidence.** Tracking (l. 637 to 639): "(one realised array, fixed)"; the claim span (l. 670 to 679)
keeps the scope: "in this realised array", scope "one realised array of the design". Decision item 4
(l. 709 to 711): "wherever it was placed on the pass the interferer stayed below the requirement",
without the scope, beside item 3 which is stated for 95 % of realised arrays.

**Numbers.** `tracking` draws one realisation (seed SEED + 1) of insertion phases and channel errors
with 6-bit shifters; its worst placed level is −31.4 dB (reproduced by `em9b_check_seed302.py`),
1.4 dB inside the requirement. Repeating the pass with 2000 other realisations (`em9b_many.py`, the
same weights, rule and 121 updates, 113 with a null placed; seed 12345): in 23.6 % of realised arrays
at least one placed update has the interferer above −30 dB; the median worst level is −30.95 dB. So
"wherever placed, below the requirement" is a property of the one array drawn, not of the design.

**Classification: wording too wide** (scope dropped in the decision; the claim itself is correctly
scoped). **Smallest correction:** "... stayed below the requirement in the one realised array
tracked; other realisations can miss it at a few updates, as the 95 % criterion of item 3 allows".
Prose only. **Confidence:** high for the wording; the 23.6 % is a Monte Carlo estimate (SE about
1 %) under the lesson's own error model.

Side observation, not a reader finding: the brief's success criterion "on the pass, the null depth
met wherever a null is placed" is, by this estimate, met by about three realised arrays in four; the
decision calls item 4 "met by the rule" on the evidence of one realisation. Whether that criterion is
meant per realisation or for the drawn array is for the owner; a design change is not implied.

Related, not scientific-marked by the reader: EM9 2.2, "stayed at least -31.4 dB below the receiver"
(l. 670 to 671), is a sign slip in a claim span ("at least ... below" with a negative number);
confirmed on the page.

## What remains uncertain

- EM2 8.1: whether the author meant "the period" as 2π/ω_c (then the solution should show the 0.05 %
  difference) or as the simulated turn (then only an explanatory sentence is missing).
- EM9 7.1: which correction the owner prefers; both are right. The preferred one changes the claim
  span and an executed column.
- EM9 7.3: the per-array share depends on the error model of the lesson, which is the lesson's own.

---

## 3. The readers' records

# F160 assessment: Electromagnetism, part 1 (EM1 to EM5)

Draft records, 2026-12-09, written against the rubric of 2026-12-09 (sections
0 and 0b govern). Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages
`https://taspinar.github.io/physics-by-construction/lessons/electromagnetism/<directory>/`
(built from `094f0c1`, as their "Run this experiment" block states) were
fetched as HTML and read as rendered text (executed numbers, tables, claim
labels, captions, generated header and footer). Full-page screenshots were
taken with Playwright (Chromium) at 1280 px and 375 px and read in clipped
parts (the phone opening of EM1, every figure at 375 px, the old-form figures
at 1280 px); a probe measured page height, the height of all code listings and
figures, and every display equation or table that scrolls sideways; a second
probe recorded the position of every figure and heading. Sources: each
`index.qmd`; `src/pbc/electromagnetism/{fields,motion,induction,fdtd,circuits}.py`;
the experiment modules `src/pbc/electromagnetism/experiments/{electric_fields_and_potential,charged_particles_in_fields,faradays_law_and_induction,maxwells_equations_and_fdtd,rlc_circuits_and_resonance}.py`
(every displayed function, every drawing function, and the analysis functions
EM4 and EM5 do not display); the course introduction (rendered
`courses/electromagnetism/`); EM6 (`06-waveguides-and-antenna-basics`) as the
successor of EM5; M5 (`mechanics/05-numerical-integrators`) for a term EM2
borrows; the commit history of the five pages; the F171 commit message for
the figures it left in their old form.

**Measured page balance** (code = summed height of all listings; figures = summed image height):

| Lesson | Height 1280 px | Height 375 px | Code blocks / lines | Code share (desk) | Figures | Figure share (desk) | Sideways at 375 px (equations / tables) |
|---|---|---|---|---|---|---|---|
| EM1 | 16 175 | 21 940 | 17 / 213 | 39 % | 1 | 3.0 % | 1 / 1 |
| EM2 | 17 318 | 23 658 | 18 / 251 | 41 % | 2 | 3.1 % | 0 / 2 |
| EM3 | 18 921 | 25 294 | 22 / 285 | 48 % | 2 | 5.3 % | 0 / 3 |
| EM4 | 18 519 | 23 978 | 18 / 242 | 40 % | 4 | 7.7 % | 4 / 5 (one equation also at 1280 px) |
| EM5 | 17 724 | 23 303 | 15 / 276 | 43 % | 2 | 5.3 % | 2 / 5 |

## Group and site findings

Site findings already known, seen again here (one line each):

- **S1 Navigation.** Previous/Next follow the global path; inside EM1 to EM6 they coincide with the course order, but EM1's Previous is "Lycopodium diffraction lab", not the curriculum's predecessor W8 (wave flume measurements).
- **S2 Opening on a phone.** The first paragraph starts about 1 900 to 2 100 px down on all five (crop `c-EM1-phone-open.png`).
- **S3 Wide tables and equations at 375 px.** All five; worst instances under item 10 of each lesson.
- **S4 Older figure style.** Four figures are outside F171's tested types and keep the old form (`plt.subplots(figsize=(5.6, ...))` or `(7.2, 3.4)`, no `figure_style`): EM1 `fig-dipole-field`, EM2 `fig-gyration`, EM3 `fig-tube`, EM4 `fig-fdtd-plane`. At 375 px their tick labels and legends are a few pixels high; EM4's is unreadable (item 6 there).
- **S5 Course position in the header (confirmed).** Every header reads "Electromagnetism, lesson N of 15" while the course page says "9 of 9 lessons are published": the count takes every lesson whose front matter says `course: electromagnetism`, which adds the three Part B lessons under `electromagnetism/10` to `12` and three agent lessons under `agents-llm/25` to `27`. It also sits oddly beside the course page's "None of the lessons of this course uses an artificial-intelligence agent".
- **S6 Slot title beside the lesson title.** "EM1, Coulomb's law and electric fields" beside "Electric fields, superposition, and the potential"; "EM2, Lorentz force and charged particles" beside "Charged particles in electric and magnetic fields"; "EM3, Faraday's law and induction" beside "Induction: magnetic flux and the electromotive force". Optional, central (curriculum file). Confirmed.

Group findings (recorded once; lessons point here):

- **G1 Drawing code: shown whole in EM1 to EM3, missing altogether in EM4 and EM5.** EM1 to EM3 (F72) show every `draw_*` function whole before its figure (`draw_dipole_field` 43 lines, `draw_gyration` 31, `draw_drift` 31, `draw_moving_loop` 26, `draw_tube` 49). EM4 and EM5 (F78) show no drawing code and also give no Source link under any figure: `source_link` is used nowhere in the five pages, so the code of six figures is reachable only through the file list of "Run this experiment". Read first: no drawing function holds a calculation that must stay visible. `draw_dipole_field` and `draw_tube` evaluate the field on a grid by the same superposition or closed form the caption names; `draw_dipole_field` shifts the grid by 1e-6 m off the charges (a drawing guard); `draw_gyration` recentres on the Larmor circle; `draw_resonance` draws the impedance curve from `current_phasor`, which is on the page. Action for the group (B, desirable): `source_link(f, figure=True)` under each of the eleven figures, the listings in EM1 to EM3 removed. What stays: figures, captions, alt texts, statuses.
- **G2 Table formatting on the page.** In EM1, EM2, EM3 and EM5 every experiment function is shown whole, and a third to a half of each is the `experiment.table(...)` call with row tuples, formats and a caption string that the rendered table repeats directly below it (EM1 `gradient_run`, `dipole_run`, `gauss_run`; EM2 `cyclotron_run`, `energy_run`, `drift_run` 54 lines; EM3 `moving_loop_run`, `coil_run`, `tube_run`; EM5 `step_responses`, `resonance_measures`, `energy_per_cycle`; and most solutions). EM4 is the counter-example inside the group: it shows the run functions (`pulse_speed`, `interface_run`, `stability_run`) and keeps the table code in functions it does not display. Action (B, desirable): exact selections of the computing lines with their `assert` guards, the table part behind the "Full function" link. What stays: every guard and tolerance, the computing lines named per lesson.
- **G3 Stock closing sentence of a claim.** "The data are simulated, and the check is Gauss's law." (EM1), "... the drift formula." (EM2), "... the flux rule." (EM3, twice). It closes an interpretation by repeating what the claim label already says (status and evidence). Class A, optional: cut it.
- **G4 No closing paragraph.** The openings of all five are strong and concrete (balloon, aurora, dynamo, radar, radio dial). EM1 to EM4 end their worked examples on the interpretation of the last claim (EM1 to EM3 on the G3 sentence), not on an answer to the opening's questions. EM5's last paragraph, the three meanings of Q, does work as a conclusion. Class A; per lesson below.
- **G5 Revisions.** None of the five has a revision under the principles (F115/F116, F165 to F169, F175, F176): EM1 to EM3 come from F72 only, EM4 and EM5 from F78; F171 redrew EM2 `fig-drift`, EM3 `fig-moving-loop`, EM4's first three and EM5's two figures. The leftovers are G1 and G2; the prose is in good shape for an unrevised course.

---

## EM1, Electric fields, superposition, and the potential (`site/lessons/electromagnetism/01-electric-fields-and-potential/`)

- **Slot:** EM1, course lesson 1 (header "1 of 15", S5).
- **Archetype:** model or simulation.
- **Earlier revisions:** F72 only. None under the principles; no figure revised by F171.
- **Central question (reader's statement):** Is the field obtained by adding Coulomb's law charge by charge the same field that the potential, the dipole formula and Gauss's law describe?
- **Answer (reader's statement):** Yes: minus the numerical gradient of the summed potential meets the summed field with an error that falls as h² (order 2.000); a neutral pair approaches the dipole with a relative gap falling as (d/r)²; and the flux through any sphere counts the charge inside to 1e-8, with outside charges contributing nothing.

### 1. Introduction
No finding. The balloon and the wall, then the field as "an arrow at every point of space"; the second paragraph turns the plan into three real questions and states the kind of evidence once ("none of the closed forms is used to compute the field").

### 2. Language
**Finding 2.1**
- **Weakness:** Cryptic sentence.
- **Evidence:** Solution of exercise 2 (`index.qmd` l. 435): "The point is closer to the smaller charge, where its weaker field is not yet outweighed."
- **Action (A):** "The point lies nearer the smaller charge: only there is its weaker field as strong as the field of the larger one."
- **What stays:** The numbers 0.2000 m and the equation x/(0.3 − x) = 2.
- **Priority:** optional. **Status:** unconfirmed.

G3 instance: the last sentence of the Gauss interpretation.

### 3. Physical intuition
No finding. "From far away the field of one nearly cancels that of the other" before the dipole formula, and after the table "The dipole is not a different kind of object; it is what a neutral pair looks like from a distance at which its size no longer shows."

### 4. Mathematics
No finding. The non-trivial steps carry their reasons: the h² error of the central difference ("the terms of even order cancel"), the vanishing of the quadrupole term by symmetry, which turns the expansion into the testable prediction "falls as the square of d/r". The \qquad pairs are named under item 10.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_dipole_field` (43 lines) between the dipole claim and Figure 1.
- **Action (B):** `source_link(experiment.draw_dipole_field, figure=True)`; the caption already says "computed by superposition".
- **What stays:** Figure, caption, alt text, the sentence after the figure.
- **Priority:** desirable. **Status:** confirmed (rendered listing).

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `gradient_run` (26 lines, 8 of table), `dipole_run` (32, 13), `gauss_run` (32, 12), `near_the_sphere` in the solutions.
- **Action (B):** Exact selections: in `gradient_run` the `gaps` list, `fitted_order` and the `assert`; in `dipole_run` the gaps over the directions, the order and the `assert`; in `gauss_run` the loop and the `assert` (keep the comment on the sign of zero only if the selection keeps the line it explains).
- **What stays:** `coulomb_field`, `field_from_potential`, `sphere_flux` shown whole (they are the method and are well chosen), the module regions with the charges and `GAUSS_TOLERANCE`, `relative_gap`.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
No finding beyond S4. The one figure follows the table it illustrates and is read afterwards ("near the charges the lines are those of two separate charges, and further out the pattern takes the shape of a single dipole"); at 375 px (crop `c-EM1-phone-fig.png`) the axis labels and "+q", "−q" are a few pixels high.

### 7. Experiments and results
No finding. Each example has its prediction from the explanation (order two; (d/r)²; flux = enclosed charge), a guard that fails otherwise, and an interpretation that says what the number means ("the remaining difference is the error of the difference formula, not of the physics"). The Gauss example chooses a charge outside every sphere but the last, the case that shows the law's content.

**Finding 7.1**
- **Weakness:** Ends on the stock sentence, no conclusion (G4).
- **Evidence:** Last prose of the worked examples: "... and is counted only by the largest. The data are simulated, and the check is Gauss's law."
- **Action (A):** A short last paragraph: one law and one rule gave a field that is the slope of the potential, looks like a dipole from afar and obeys Gauss's law; what the lesson did not need (no closed form computed anything); the static assumption that the next lesson drops.
- **What stays:** All claims and numbers.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises
No finding. Three kinds: read the dipole formula (on axis and across, with the direction), locate a zero by computation and check it by hand, and find where a quadrature fails (a charge 1 cm inside the sphere needs 800 nodes). The third is the best exercise of the group: it shows why the example stays away from the charges.

### 9. Connections
No finding. The prerequisite (`newtons-laws`) is not invoked in the text, which is right for a first lesson; the Limits say what later lessons add ("Moving charges and changing fields need the magnetic field and the full Maxwell equations").

### 10. The rendered page
No further finding. Order on screen is the order of the argument. At 375 px the dipole pair (`E_dipole ... \qquad V_dipole`, 402 px in 318) and the dipole table (337 in 318) scroll (S3). Code 39 %, figure 3 % of the height.

**Reading pleasure:** high for the prose: short sections, three questions answered in turn, and interpretations with a point. It is lowered by the listings between each question and its answer (G1, G2), which make the worked examples feel like reading code.

**Keep:** the balloon opening; "none of the closed forms is used to compute the field"; the (d/r)² prediction from the symmetry of the pair; "The dipole is not a different kind of object"; the Gauss table with a charge outside all but the last sphere; exercise 3 and its last line "The law holds; the quadrature has to see it."

---

## EM2, Charged particles in electric and magnetic fields (`site/lessons/electromagnetism/02-charged-particles-in-fields/`)

- **Slot:** EM2, course lesson 2.
- **Archetype:** model or simulation (with a numerical method checked against its own closed form).
- **Earlier revisions:** F72; F171 redrew `fig-drift` (list B, direct labels). None under the principles.
- **Central question:** How does a charge move in given electric and magnetic fields, and how must the motion be computed so that the magnetic force, which does no work, also does none in the program?
- **Answer:** On a circle at qB/m of radius mv/(qB), drifting with E×B/B² in crossed fields whatever its charge or mass; the Boris pusher rotates the velocity exactly, keeps the energy to round-off and errs only by its known closed form (order two), while explicit Euler multiplies the energy by 1 + (ω_cΔt)² each step.

### 1. Introduction
No finding. Three concrete uses of one force (accelerator, aurora, mass spectrometer), then the hand-off from EM1 and three questions; "The formulas are not used to compute the orbit" states the evidence kind once.

### 2. Language
**Finding 2.1 (SCIENTIFIC, wording)**
- **Weakness:** Scope of a stated bound narrower than the lesson.
- **Evidence:** Assumption "Slow compared with light" (`index.qmd` l. 68): "for the speeds of the lesson it is below a part in ten million." It holds for the proton at 100 km/s ((v/c)²/2 ≈ 6e-8), not for the electron of exercise 2 at 1000 km/s (≈ 6e-6).
- **Action (A):** "for the proton of the examples it is below a part in ten million; for the electron of exercise 2, a few parts in a million". Check: (v/c)² at both speeds against the wording "relativistic correction".
- **What stays:** The assumption, its condition, the examples.
- **Priority:** optional. **Status:** unconfirmed.

G3 instance: the last sentence of the drift interpretation.

### 3. Physical intuition
No finding. "The magnetic part is at right angles to the velocity, so it does no work" before the circle; "a fast particle runs on a larger circle in the same time, which is why a cyclotron can accelerate with a voltage of a fixed frequency"; the drift by the frame in which E vanishes.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Step left to trust, at the place the lesson's second check rests on.
- **Evidence:** "The Boris pusher": "The angle of the rotation is not ω_cΔt but θ with tan(θ/2) = ω_cΔt/2". The table then checks the simulation against ω_B = θ/Δt to 1e-10, and the reader has no reason for the tangent.
- **Action (A):** One or two sentences: the two cross products with t and s = 2t/(1 + t²) are a rotation whose half-angle has the tangent |t| = ω_cΔt/2 (the half-angle identity for sin θ = 2 tan(θ/2)/(1 + tan²(θ/2))), so the angle is fixed by the step.
- **What stays:** The equations, ω_B, r_B, the order-two statement.
- **Priority:** desirable. **Status:** unconfirmed.

The Euler derivation by Pythagoras and the polygon radius r_B are shown and motivated.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Selection uses names it does not define, and stops before the step is complete.
- **Evidence:** `boris`, selected lines 94 to 98 under a generated header: `minus = v[n] + kick` and `turn = half * magnetic(x[n], t[n])` use `kick` and `half`, defined on lines 91 and 93, which are "not shown"; the second half kick and the drift (lines 100 and 101) are also left out, though the explanation lists all four parts of a step.
- **Action (B):** Select lines 91 to 101 (the loop body: the half kick, the rotation with its two annotations, the second kick and the drift), eleven lines.
- **What stays:** The generated header, the two line notes, the "Full function" link.
- **Priority:** desirable. **Status:** confirmed (rendered listing and `motion.py` l. 66 to 102).

**Finding 5.2**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_gyration` (31 lines) before Figure 1, `draw_drift` (31 lines) before Figure 2.
- **Action (B):** `source_link(..., figure=True)` under both.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `cyclotron_run` (43 lines, 15 of table), `energy_run` (48, 15), `drift_run` (54, 29 of rows and table).
- **Action (B):** Exact selections: the loop with `measured_angular_frequency`, `fitted_radius` and the two method `assert`s; the two energies, `predicted` and the two `assert`s; in `drift_run` the lines from `electric = ELECTRIC * b` to the `assert`.
- **What stays:** `boris_frequency` and `measured_angular_frequency` whole; the module regions with their tolerances.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
**Finding 6.1 (observation)**
- **Weakness:** Figure too flat to read the point on a phone.
- **Evidence:** `fig-drift` is 299 by 79 px at 375 px (crop `c-EM2-phone-fig2.png`): with the equal aspect and four turns of the proton along x, the electron's arcs are a dashed ripple a few pixels deep, and the label "electron" sits on its own curve. The caption's point (opposite senses, the same drift, arcs that touch the line) is hard to see.
- **Action (D):** Draw fewer turns (two of the proton, about four of the electron) at the same aspect, same data; record before and after.
- **What stays:** Equal aspect, the series, caption, alt text.
- **Priority:** optional. **Status:** confirmed (rendered size).

`fig-gyration` follows S4.

### 7. Experiments and results
No finding in the main examples: the first table puts the measured frequency beside the pusher's own closed form ("the error of the simulation is not noise, it is the known error of the method"); the energy example has a prediction from the derivation and a guard; the drift example scales the electron's fields to keep E/B so that the figure can compare like with like.

**Finding 7.1 (SCIENTIFIC, observation)**
- **Weakness:** The expected result enters the measurement unstated.
- **Evidence:** `drift_run`: `omega = measured_angular_frequency(orbit.t, orbit.v, drift=expected)`, then `found = guiding_centre_velocity(orbit.t, orbit.x, omega)`: the gyration frequency used in the fit of the drift is measured from the velocity less the expected drift E×B/B². The prose says only "The velocity of the centre of each orbit is fitted".
- **Action (A, then E if needed):** Check that the fitted drift is unchanged within 1e-8 when ω is taken without the expected drift (for example from `boris_frequency`); if so, say in one clause how the centre is fitted and that the frequency comes from the run; if not, the check is separately scoped (E).
- **What stays:** The claim, the tolerance, the table.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** No conclusion (G4).
- **Evidence:** The worked examples end on "... the drift depends on the fields alone, not on the charge or the mass. The data are simulated, and the check is the drift formula." The opening's third question (a simulation of millions of turns that "does not slowly invent energy") was answered two sections earlier.
- **Action (A):** End with two or three sentences that answer the three opening questions together, and say which assumption the next lesson relaxes (the field is no longer given and steady).
- **What stays:** The drift interpretation, its numbers.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises
**Finding 8.1 (SCIENTIFIC, observation)**
- **Weakness:** An identity presented as a comparison.
- **Evidence:** Exercise 3, "A helix": `helix` divides the advance along z by `turns_made = omega * t_end / (2 pi)` and compares it with `3e4 * 2 * pi / omega`, with the same `omega`. Since v_z stays exactly 3e4 m/s, the advance is 3e4·t_end and both numbers are 3e4·2π/ω by algebra. The page: "The proton advances 1.9688 mm ... and the speed along the field times the period of the simulated turn gives 1.9688 mm." The comparison cannot fail.
- **Action (E):** Separately scoped: compare with the period 2π/ω_c of the physics (1.9677 mm at this step, the 0.05 per cent of the pusher's slower turn), or count the turns from the orbit itself; the sentence and the numbers then change.
- **What stays:** The question, the hint, the aurora sentence.
- **Priority:** desirable. **Status:** unconfirmed.

Exercises 1 and 2 (mass spectrometer, electron in the Earth's field) apply the radius and the frequency well; the three differ in kind.

### 9. Connections
**Finding 9.1**
- **Weakness:** Terminology that does not match the neighbour.
- **Evidence:** "The Boris pusher" (`index.qmd` l. 132): "half a step later, as the leapfrog method of the mechanics course does". The mechanics course never says "leapfrog"; M5, the prerequisite `numerical-integrators`, names symplectic Euler and velocity Verlet (grep of `site/lessons/mechanics/`, no match for "leapfrog").
- **Action (A):** "as velocity Verlet of the numerical integrators lesson does, a scheme also called leapfrog".
- **What stays:** The sentence's point and the link.
- **Priority:** desirable. **Status:** confirmed (grep).

### 10. The rendered page
No further finding. Order on screen follows the argument. At 375 px the drift table is 605 px in 318: the columns "E over B" and the verdict "relative difference of the drift vectors" are off-screen (S3); the cyclotron table scrolls slightly (421). Code 41 %, figures 3.1 %.

**Reading pleasure:** good: the opening and the Boris-against-Euler section are the most vivid of the group ("what differs is that the rotation of Boris is a rotation, and the step of Euler is not"). Listings between results (G1, G2) and the flat drift figure on a phone hurt it most.

**Keep:** the three uses in the opening; the polygon picture of r_B; checking the simulation against the method's closed form to 1e-10; the Euler factor derived by Pythagoras and met by the run; scaling the electron's fields to keep E/B; the self-check with three well-made distractors.

---

## EM3, Induction: magnetic flux and the electromotive force (`site/lessons/electromagnetism/03-faradays-law-and-induction/`)

- **Slot:** EM3, course lesson 3.
- **Archetype:** model or simulation (a law tested by two independent computations).
- **Earlier revisions:** F72; F171 redrew `fig-moving-loop`. None under the principles.
- **Central question:** Is the voltage around a loop, computed from the force on the charges of the wire, equal to minus the rate of change of the flux through it, whether the loop moves or the field changes?
- **Answer:** Yes in all three cases (a loop through a non-uniform field, a turning coil, loops at rest beside a growing flux tube), to 1e-7 or better; the EMF counts the flux inside the loop, not the field on its wire, so a loop can have an EMF where B on its wire is small and almost none where the induced E on it is strong.

### 1. Introduction
No finding. Magnet and coil, dynamo, transformer; then the rule and the method in one paragraph ("This lesson does not assume the rule"), which ends on the stake: "The surprises are in the last case". (Its giving away of the surprise is item 7.)

### 2. Language
No finding beyond G3 (two instances: moving loop and tube interpretations). The prose is plain and exact ("it is the voltage a meter would read across a small gap in the loop").

### 3. Physical intuition
No finding. "Two ways for the flux to change, and each corresponds to one of the two terms of the force" is the idea of the lesson, given before the algebra; "Outside the tube the magnetic field is nearly zero, yet the electric field falls only as 1/r" prepares the third example.

### 4. Mathematics
No finding. The motional derivation is short and has its reason (∇·B = 0, so the flux gained is the flux through the swept strips); the vector potential of the tube is given with the check B_z = (1/r)∂(rA_φ)/∂r; "Neither statement is used to compute anything below" keeps the derivation apart from the test.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1).
- **Evidence:** `draw_moving_loop` (26 lines) before Figure 1; `draw_tube` (49 lines, the longest listing of the group) before Figure 2.
- **Action (B):** `source_link(..., figure=True)` under both.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G2), and very short helpers in separate listings.
- **Evidence:** `moving_loop_run` (39 lines, of which an eight-line list `shown = [0, 60, ...]` and the table), `coil_run` (48), `tube_run` (30), `further_out` (46) in the solutions; five one- to three-line helpers each in its own block (`uniform`, `bump`, `loop_at`, `tube_magnetic_at`, `tube_electric`), with a Source line each. Code is 48 % of the page, the highest of the group.
- **Action (B):** Exact selections of the computing lines (the `fluxes`, `motional`, `from_flux` arrays and the `assert`; the coil's three EMFs and the `assert`; the tube loop body); state `uniform` in the prose and drop its block.
- **What stays:** `emf`, `flux`, `flux_tube_fields` whole (they are the two independent computations and the model), `bump` and `loop_at` (they define the first example), the tolerance.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures
**Finding 6.1**
- **Weakness:** The non-trivial step has no picture.
- **Evidence:** "Why it holds": "a moving loop sweeps out a strip with each piece dℓ of its edge, of area u dt × dℓ". This is the step the motional term rests on, given in words and one equation only; the lesson has no sketch of a loop, its edge, and the strip it sweeps.
- **Action (D):** A conceptual diagram (`pbc.authoring.diagrams`, Diagram Design guidance): the loop at t and t + dt, one edge element dℓ, its velocity u, the swept strip shaded, B through it; status `conceptual`.
- **What stays:** The derivation and the text.
- **Priority:** desirable. **Status:** unconfirmed.

`fig-tube` follows S4 (legend and ticks a few pixels high at 375 px, crop `c-EM3-phone-fig2.png`); its content is good, and it shows the induced field circulating over all three loops.

### 7. Experiments and results
**Finding 7.1 (SCIENTIFIC, wording)**
- **Weakness:** Claim moved by wording: the field on the wire of the loop "around" is not practically zero.
- **Evidence:** Interpretation of the tube claim (`index.qmd` l. 355): "The loop around the tube picks up nearly all of that, though on its wire the magnetic field is practically zero". The loop "around" spans y from −4 to 3 cm; on its upper side at x = 0 the distance from the axis is 3 cm = 1.5 a, where B_z = B₀e^(−2.25) ≈ 0.105 B₀, a tenth of the peak. Figure 2 shows that side crossing the lightest shading (crop `c-EM3-desk-fig2.png`). The opening and the outcome say "a loop can have a voltage where the field on its wire is nearly zero, and none where the electric field on it is strong" (l. 21, 59); the loop beside has 0.16 per cent of the first EMF, "almost none".
- **Action (A):** Restore the scope: "though on its wire the field is at most a tenth of its peak, and its EMF is that of the flux inside, 98 per cent of the tube's"; "almost none" in the opening. Check: B on the edge of `loops["around"]` from `flux_tube_fields` at t = 0. (A loop drawn wider would change the run: E.)
- **What stays:** The table, the claim label, the loops, the self-check (a long coil, "far outside it", where the statement holds).
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Answer before the question (the deliberate moment is given away).
- **Evidence:** The opening states the counterintuitive result ("a loop can have a voltage where the field on its wire is nearly zero, and none where the electric field on it is strong"), and the tube example then shows the table without asking; the self-check tests the same point afterwards.
- **Action (C):** Move the surprise from the opening into a question just before the tube table ("Which loop has the largest EMF, and which sits in the strongest induced field?"), keeping a hint of it in the opening.
- **What stays:** The table, the claim, the self-check.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** No conclusion (G4).
- **Evidence:** The worked examples end on "The field pushes the charges forward on one side of that loop and back on the other. The data are simulated, and the check is the flux rule."
- **Action (A):** A last paragraph that ties the three cases to the two terms of "Why it holds" (motion: u×B; change: the induced E) and states the one rule they share.
- **What stays:** All claims and numbers.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises
No finding. A stretching loop (the case the examples did not cover), a generator of many turns, and how fast "beside" falls off, with the induced field on the wire falling only as 1/r; the last is a strong test of the central idea.

### 9. Connections
No finding. "the Lorentz force of the previous lesson and the induced electric field" names what is taken from EM2; the Limits point to waves ("the fields become waves"), which EM4 takes up.

### 10. The rendered page
No further finding. The order on screen is the order of the argument, but a learner scrolls through 9 000 px of code on a 19 000 px page (48 %). At 375 px three tables scroll slightly (360, 391 and 326 px in 318 or 297) (S3).

**Reading pleasure:** high in the explanation, which reads like a good textbook chapter; the worked examples are dense with code (items 5.1, 5.2), and the surprise has been told in advance (7.2).

**Keep:** "This lesson does not assume the rule"; the two ways for the flux to change and the two terms of the force; the flux tube with its 1/r induced field; the third example's last column (the strongest induced field on the wire); exercise 3 and its last sentence; the self-check.

---

## EM4, The Maxwell equations and the FDTD method (`site/lessons/electromagnetism/04-maxwells-equations-and-fdtd/`)

- **Slot:** EM4, course lesson 4.
- **Archetype:** model or simulation (a numerical method checked against the theory of its grid).
- **Earlier revisions:** F78; F171 redrew `fig-fdtd-dispersion`, `fig-pulse-at-interface`, `fig-fdtd-stability`. None under the principles.
- **Central question:** Can Maxwell's curl equations be solved step by step on a grid, and do the grid's waves travel at the right speed, reflect by the right amount, and stay bounded?
- **Answer:** Yee's staggered scheme does it; its pulses are slower than c/n by (kΔx)²(1 − S²)/8, exactly as the grid's dispersion relation predicts; reflection and transmission meet Fresnel as the pulse is resolved; the scheme is stable up to S_max = 1/(√d cos(π/2N)), and beyond it the highest mode grows at the predicted factor.

### 1. Introduction
No finding. Radar, oven door, window; "for a pulse in a room full of walls, dielectrics, and metal they cannot", then three questions any wave solver must answer.

### 2. Language
**Finding 2.1 (fidelity)**
- **Weakness:** A number stated without the case it belongs to.
- **Evidence:** After Figure 1: "With eighty cells per wavelength the pulse is still 7.2e-04 slower than light." The table gives 0.99942 (5.8e-4) in vacuum and 0.99928 (7.2e-4) in the dielectric; `speed-gap-fine` is the maximum of the two.
- **Action (A):** "... still up to 7.2e-04 slower than light in its medium (in the dielectric)".
- **What stays:** The number and its cell.
- **Priority:** optional. **Status:** confirmed (table and `maxwells_equations_and_fdtd.py` l. 157 to 158).

### 3. Physical intuition
No finding. The reflection result is told in physical terms twice where it matters: "the field turns over and nothing enters" at a conductor, and "carries the larger part of the energy although its field is smaller: the energy density there is four times that of vacuum".

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Step left to trust (the theory the whole lesson checks against).
- **Evidence:** "The dispersion relation of the grid": "A wave e^(i(kx − ωt)) solves the scheme only if sin(ωΔt/2) = S sin(kΔx/2)". The group-velocity deficit (kΔx)²(1 − S²)/8 and the stability limit are built on it, and the tables compare the runs with it to 1e-4.
- **Action (A):** Show the substitution in two lines: each centred difference of e^(ikx) over one cell gives a factor 2i sin(kΔx/2)/Δx, in time 2i sin(ωΔt/2)/Δt, and the two updates together give the relation.
- **What stays:** The relation, the deficit, the stability argument.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Figures and result tables with no way to their code from the page (G1).
- **Evidence:** No listing and no Source link for `draw_dispersion`, `draw_interface`, `draw_stability`, `draw_plane`, nor for `wave_speed`, `reflection`, `stability`, `plane`, which compute the tables (the reflected amplitude as the largest field left of the interface, the energy fractions, the growth fitted over the last 200 steps). The captions state these transformations in words, which the rules allow.
- **Action (B):** `source_link(..., figure=True)` under the four figures, and a Source link after each result table to the function that computes it.
- **What stays:** The run functions shown (`launch`, `pulse_speed`, `interface_run`, `stability_run`): they are the experiments without their formatting, the model of G2's action.
- **Priority:** desirable. **Status:** confirmed (no `source_link` in `index.qmd`).

**Finding 5.2 (observation)**
- **Weakness:** Long class listings before any result.
- **Evidence:** `Line` (58 lines) and `Plane` (55 lines) shown whole in "Code", with `nodes`, `x`, `run` and the argument checks; the update itself is two lines in `Line.step` and six in `Plane.step`.
- **Action (B):** Exact selections of each class: the docstring (it states the staggering), the coefficient lines of `__post_init__` (in `Plane` with the semi-implicit conductivity and its comment), `step`, and `Line.energy`.
- **What stays:** The docstrings, both `step` methods, the conductivity comment, `group_velocity`, `stability_limit`, `highest_mode_growth` whole.
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures
**Finding 6.1**
- **Weakness:** Figure not legible at phone width (S4, worst instance).
- **Evidence:** `fig-fdtd-plane` is two maps side by side at `figsize=(7.2, 3.4)` with a rotated colour-bar label; at 375 px it is 299 by 128 px and every label, tick and title is unreadable (crop `c-EM4-phone-fig4.png`). The caption does not say that the dashed rectangle is the block.
- **Action (D):** Redraw in the figure language with the two times stacked, same data and colour scale; add "dashed: the dielectric block" to the caption (B).
- **What stays:** Data, false-colour scale centred on zero, status, alt text.
- **Priority:** desirable. **Status:** confirmed (rendered size).

**Finding 6.2**
- **Weakness:** The staggered grid, the idea of the scheme, has no picture.
- **Evidence:** "Yee's scheme" describes in words and one wide equation pair where E and H sit in space and time; the class docstrings repeat it.
- **Action (D):** A conceptual diagram of the one-dimensional Yee grid: E at the nodes and H halfway, at whole and half time steps, with the two update arrows; status `conceptual`.
- **What stays:** The equations and the text.
- **Priority:** desirable. **Status:** unconfirmed.

### 7. Experiments and results
No finding in the experiments: each compares the run with the theory of the grid, not only with the physics (the measured speed against the group velocity to 1e-4, the measured growth against the highest mode to 3e-5), and explains the leftover ("comes from the width of the pulse's spectrum").

**Finding 7.1**
- **Weakness:** No conclusion (G4).
- **Evidence:** The worked examples end on "in two dimensions a pulse leaves a wake behind it, unlike a pulse on a line", an interesting aside after the divergence claim; the three opening questions are not brought together.
- **Action (A):** A short last paragraph answering the three questions together (slower by a known amount, Fresnel as the pulse is resolved, a limit that is a property of the grid) and what that means for trusting a solver.
- **What stays:** The wake sentence, the divergence claim.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises
**Finding 8.1 (observation)**
- **Weakness:** No exercise uses the scheme.
- **Evidence:** Exercise 1 computes the cost of a room from formulas; exercise 2 evaluates the Fresnel coefficients for glass. Both are good, but neither asks the learner to run the grid (for example to change the Courant number or the cells per wavelength and predict the speed).
- **Action (E):** Consider a third exercise that runs `pulse_speed` at S = 1 in one dimension and asks why the deficit vanishes.
- **What stays:** Both exercises.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections
**Finding 9.1**
- **Weakness:** Wrong pointer to a neighbour.
- **Evidence:** Limits, "No open boundaries" (`index.qmd` l. 405): "the next lesson uses a simpler graded conductivity". The next lesson in the course is EM5, RLC circuits; the graded absorber is in EM6 ("a conductivity that rises gradually over the last cells").
- **Action (A):** "the waveguide lesson uses a simpler graded conductivity".
- **What stays:** The limit.
- **Priority:** desirable. **Status:** confirmed.

Otherwise good: "Faraday's law of the induction lesson in differential form", "the wave equation of the wave equation lesson".

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Equations wider than the column.
- **Evidence:** The Yee pair joined by `\qquad` is 665 px in a 644 px column even at 1280 px; at 375 px it is 665 in 318, the four Maxwell equations joined by `\qquad` 546, the wave equation with v, c, n 522, and the Fresnel triple 477. Five tables also scroll (speed 536, interface 623 with the energy columns off-screen, stability 603).
- **Action (B):** `equation-pair` (or one equation per line) for the Yee updates, the Maxwell four, and the Fresnel coefficients.
- **What stays:** Every equation.
- **Priority:** desirable (necessary for the Yee pair at 1280 px is arguable). **Status:** confirmed (probe).

Code 40 %, figures 7.7 %, the best balance of the group.

**Reading pleasure:** good: three clear questions, each answered by a run against the theory of the grid; the page reads like a method chapter of a good numerical textbook. What hurts: the wide equations, two long class listings before the first result, and the unreadable plane figure on a phone.

**Keep:** "the three questions any wave solver must answer"; comparing each run with the grid's own theory and explaining the remainder; "The limit is not a rule of thumb"; the energy density argument after the reflection table; the self-check (lowering S makes it worse); exercise 1's cost table and its conclusion on clusters and simpler models.

---

## EM5, RLC circuits and resonance (`site/lessons/electromagnetism/05-rlc-circuits-and-resonance/`)

- **Slot:** EM5, course lesson 5.
- **Archetype:** model or simulation (a time-domain simulation checked against the frequency-domain model).
- **Earlier revisions:** F78; F171 redrew both figures. None under the principles.
- **Central question:** Why does a series RLC circuit answer strongly to one frequency and weakly to others, and does the impedance picture, which replaces the differential equation by algebra, describe what the circuit actually does in time?
- **Answer:** The reactances cancel at ω₀ = 1/√(LC), where the current is largest and in phase; the width is R/L and Q measures sharpness, capacitor gain and energy loss per cycle at once; a time-domain simulation that knows nothing of complex numbers reproduces amplitude, phase, peaks, width and Q to 1e-6 or better.

### 1. Introduction
No finding. The radio dial is the right question in the reader's terms; the second paragraph is a route ("twice over"), short, and ends on the stake ("the two must agree: in the peak, in the width, and in the phase").

### 2. Language
**Finding 2.1**
- **Weakness:** Pointer in place of the result.
- **Evidence:** After the tuning table (exercise 1): "its current is still the fraction in the last column of the tuned station's."
- **Action (A):** Give the value by an inline expression ("still 0.39 of the tuned station's") and keep the sentence.
- **What stays:** The table and its cell.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition
No finding. "The inductor keeps the current flowing after the capacitor has reached the source voltage" explains the overshoot; "the source only makes up what the resistor turns into heat" before the energy table.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Step left to trust, for a result the self-check uses.
- **Evidence:** "Width and quality": "The two positive roots satisfy ω₂ − ω₁ = R/L = ω₀/Q, ω₁ω₂ = ω₀², exactly, for any Q." The quadratic is not written.
- **Action (A):** One line: ωL − 1/(ωC) = ±R gives Lω² ∓ Rω − 1/C = 0, whose positive roots are (±R + √(R² + 4L/C))/(2L); their difference is R/L and their product 1/(LC).
- **What stays:** The results and "exactly, for any Q".
- **Priority:** optional. **Status:** unconfirmed.

The three step responses are quoted, not derived; they are references for the check and follow the damped oscillator of the mechanics course, which is acceptable.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Table formatting on the page (G2).
- **Evidence:** `step_responses` (38 lines, 21 of rows and table), `resonance_measures` (43, 20), `energy_per_cycle` (36, 22), `tuning` (31) in the solution.
- **Action (B):** Exact selections: the loop with `simulate`, `step_response` and the gap; the search (`peak`, the two `brentq` calls, the capacitor peak); the stored and lost energies.
- **What stays:** `simulate`, `step_response`, `steady_phasor`, `steady_state` whole (the method and the readout, well chosen).
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2 (observation)**
- **Weakness:** Long listing that repeats the explanation; two adjacent selections of one module.
- **Evidence:** `SeriesRLC` (62 lines) gives ω₀, α, Q, the critical resistance and the regime as properties whose docstrings restate the formulas just above; the frequency-domain model is the last three methods. Before the first example, two module regions stand back to back ("Lines 1 to 34 are not shown" ... "Lines 1 to 39 are not shown"), three and two lines long.
- **Action (B):** An exact selection of `SeriesRLC` (the fields, `impedance`, `current_phasor`, `capacitor_phasor`, `regime`); one region for the circuit and the step.
- **What stays:** The class, the guards in `__post_init__` if the selection keeps the fields.
- **Priority:** optional. **Status:** confirmed (rendered listings).

Figures: no drawing code and no Source link (G1, item 5.1 of EM4 applies the same way).

### 6. Figures
**Finding 6.1**
- **Weakness:** The circuit the lesson is about is never drawn.
- **Evidence:** No schematic of the series loop (source, R, L, C, the current and the capacitor voltage); "Going once around the loop" and Kirchhoff's law are given in words only.
- **Action (D):** A conceptual circuit diagram with the symbols of the text (V(t), R, L, C, i, v_C), status `conceptual`.
- **What stays:** The text and the two figures.
- **Priority:** desirable. **Status:** unconfirmed.

Both result figures are in the current figure language and legible at 375 px (crop `c-EM5-phone-fig1.png`).

### 7. Experiments and results
**Finding 7.1 (observation)**
- **Weakness:** A result shown before the step that produces it.
- **Evidence:** Figure 2, after `steady_state`, shades "the half-power band"; the band is the pair of frequencies `resonance_measures` finds by `brentq` on the simulation, which the page introduces two blocks later ("The peak and the half-power points are then searched on the simulation itself").
- **Action (C):** Move Figure 2 after the resonance-measures table, or say in its caption that the band is the one found below.
- **What stays:** The figure, its data and band.
- **Priority:** optional. **Status:** confirmed (page order and `run()`).

Otherwise no finding: the simulation is kept independent of the closed forms ("The simulation knows nothing of complex numbers"), and the last paragraph, the three meanings of Q and "rings for about Q/π cycles", is the conclusion G4 asks for.

### 8. Exercises
No finding. A design question with a judgement (would it separate two stations 9 kHz apart?), and a derivation with a safety consequence (the capacitor sees 52.7 V from 5 V). Both test the central idea.

### 9. Connections
No finding. It names what it takes ("by the induced electromotive force of the induction lesson"; "the damped, driven oscillator of the mechanics course") and what it leaves ("the waves of the previous lesson play no part"; "transmission lines, waveguides, and antennas, the next lesson"; the measured-data lab). The course introduction's sentence on this lesson holds.

### 10. The rendered page
No further finding. At 375 px the parameter triple (ω₀, α, Q joined by `\qquad`, 394 px in 318) and the underdamped v_C (322 in 284) scroll; four tables scroll (step 528, sweep 510, energy 450, tuning 350) (S3); `equation-pair` would fit the triple (B, optional). Code 43 %, figures 5.3 %.

**Reading pleasure:** good: the radio dial gives the lesson a purpose that returns in the first exercise, and the energy section ends the lesson on an idea. The table code in each example is what slows it.

**Keep:** the radio dial; "The simulation knows nothing of complex numbers"; the two peaks that differ and why; the three meanings of Q; exercise 1's honest answer that one tuned stage is not enough; exercise 2's warning.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific |
|---|---|---|---|---|
| Site | S5 header "lesson N of 15" against "9 of 9" (counts Part B and three agent lessons) | E (central) | desirable | no |
| Site | S4 four figures in the old form; EM4 `fig-fdtd-plane` unreadable at 375 px | D | desirable | no |
| Group | G1 drawing code whole in EM1 to EM3 (5 listings); no figure Source link anywhere (EM4, EM5) | B | desirable | no |
| Group | G2 table formatting in experiment listings (EM1, EM2, EM3, EM5); EM4 shows the pattern to follow | B | desirable | no |
| Group | G3 stock sentence "The data are simulated, and the check is ..." (4x) | A | optional | no |
| Group | G4 no closing paragraph (EM1 to EM4) | A | desirable / optional | no |
| EM1 | 7.1 no conclusion (G4) | A | desirable | no |
| EM1 | 2.1 cryptic sentence in solution 2 | A | optional | no |
| EM2 | 8.1 helix exercise compares a number with itself (pitch with the pusher's own period) | E | desirable | **yes**, unconfirmed |
| EM2 | 5.1 `boris` selection uses `kick`, `half` undefined; step incomplete | B | desirable | no |
| EM2 | 9.1 "leapfrog method of the mechanics course": the course says velocity Verlet | A | desirable | no |
| EM2 | 4.1 tan(θ/2) = ω_cΔt/2 unexplained; 7.1 expected drift used to measure ω (check); 2.1 (v/c)² bound scope | A / A→E / A | desirable / optional / optional | 7.1 and 2.1 **yes**, unconfirmed |
| EM3 | 7.1 "on its wire the magnetic field is practically zero": about 0.1 of the peak on the upper side of the loop "around" | A | desirable | **yes**, unconfirmed |
| EM3 | 7.2 surprise told in the opening, no prediction before the tube table | C | desirable | no |
| EM3 | 6.1 swept-strip diagram for the motional derivation | D | desirable | no |
| EM3 | 5.2 code 48 % of the page; five micro-listings | B | desirable | no |
| EM4 | 9.1 "the next lesson uses a simpler graded conductivity" (that is EM6) | A | desirable | no |
| EM4 | 10.1 Yee pair wider than the column at 1280 px; four equations and five tables scroll at 375 px | B | desirable | no |
| EM4 | 4.1 dispersion relation not derived; 6.2 Yee-grid diagram | A / D | desirable | no |
| EM4 | 2.1 "7.2e-04 slower" is the dielectric only | A | optional | fidelity, confirmed |
| EM5 | 6.1 no circuit diagram | D | desirable | no |
| EM5 | 7.1 Figure 2 shades the half-power band before it is found | C | optional | no |
| EM5 | 4.1 half-power quadratic not written; 2.1 "the fraction in the last column" | A | optional | no |

Recurring patterns: G1 and G2 are the bulk of the work and are mechanical; EM4 already shows the target form for experiment listings. Scientific escalations: EM2 8.1 (an identity offered as a check), EM3 7.1 (a scope statement contradicted by the lesson's own geometry), and two small checks in EM2 (7.1, 2.1). No formula or computed value of the five lessons was found wrong: the numbers checked by hand (cyclotron frequency and radius, Boris closed forms, the Euler growth 11.70, the motional EMF at −10 ms, the generator peak, the flux-tube EMF 12.566 mV, the grid's group-velocity deficit, the stability factor 1.3266, the Fresnel values, ω₀, Q, the overshoot, the stored and lost energy, the tuning values) all agree with the page.

---

# F160 assessment: Electromagnetism, part 2 (EM6 to EM9)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/electromagnetism/...`
(built from commit `094f0c1`, as the "Run this experiment" block states)
were fetched as HTML and read as rendered text (executed tables, claim
labels, captions, data cards, header and footer). Full-page screenshots
were taken with Playwright (Chromium) at 1280 px and 375 px, plus element
screenshots of every figure at both widths (375 px at device scale 2) and
of three claim paragraphs; a selection was viewed. A probe measured page
height, the height of all listings and figures, and every display equation
and table that scrolls sideways at 375 px. Sources: each `index.qmd`, the
experiment modules in `src/pbc/electromagnetism/experiments/` and the
library modules `waveguides.py`, `antennas.py`, `arrays.py`, `circuits.py`,
`two_port.py`; the registry cards `data/registry/bayreuth-rlc-impedance.yaml`
and `npl-onwafer-sparameters.yaml`; the course introduction (rendered) and
EM5 as the predecessor of EM6. One numerical check was run on the EM9
library code (the quantisation expectation, finding EM9 7.1), reading only;
nothing was built.

**Measured page balance** (code = height of all listings, including the
three short commands of "Run this experiment"):

| Lesson | Page height 1280 / 375 px | Code blocks / lines | Code share (1280) | Figures | Figure share (1280) | Scroll sideways at 375 px |
|---|---|---|---|---|---|---|
| EM6 | 21 109 / 26 943 | 21 / 301 | 39 % | 4 | 7.0 % | 2 equations, 4 tables |
| EM7 | 29 213 / 39 975 | 24 / 444 | 40 % | 3 | 5.0 % | 1 equation, 6 tables |
| EM8 | 23 867 / 32 642 | 17 / 369 | 40 % | 2 | 5.1 % | 2 equations, 4 tables |
| EM9 | 36 628 / 47 312 | 38 / 469 | 35 % | 6 | 6.9 % | 1 equation, 9 tables |

## Group and site findings

**G1. The order of the four lessons is not one order (site and curriculum; E).**
`site/curriculum.yaml` lists the slots EM6, EM7 (S-parameter lab, file
`09-`), EM8 (RLC lab, file `08-`), EM9 (capstone, file `07-`); the course
page lists them in that order and the header counts them so ("lesson 7 of
15" on the S-parameter lab, "lesson 9 of 15" on the capstone). The
Previous/Next rows follow the file order (`lesson.order` 6, 7, 8, 9): EM6
→ capstone → RLC lab → S-parameter lab → "Connecting simulators and
instruments" (SA3, Part B). A reader who follows Next meets the header
numbers 6, 9, 8, 7, reaches the capstone, which the course introduction
says "close[s] the course", second, and leaves the course from the
S-parameter lab into a Part B lesson. This is the known pager finding
(Previous/Next follow the global path); here it also reverses the two labs.
Which order is meant matters for the labs (EM7, item 9): EM8 is the direct
test of EM5's model (prerequisite EM5 only, difficulty 2), EM7 adds the
waveguide lesson and a harder uncertainty argument (prerequisites EM5 and
EM6), so EM8 before EM7 reads more naturally than the curriculum order.
Action (E): the owner decides one order of EM7 and EM8 and of the capstone,
and the curriculum file, the file order and the pager follow it.

**G2. Known site findings, seen again (one line each).**
- Previous/Next follow the global learning path, not the course (concrete instance in G1).
- On a phone the opening paragraph starts far down: at 2 229 px (EM6), 2 450 px (EM7), 2 234 px (EM8), 2 768 px (EM9).
- Wide tables and listings scroll sideways at 375 px (counts in the table above; every listing of the four pages scrolls).
- Older figures predate the current figure style: EM6 Figures 2 and 4, EM7 Figures 1 to 3, EM8 Figure 2, EM9 Figures 5 and 6 are drawn with fixed `figsize` and small legend fonts, not `figure_style`; their legends and tick labels are a few CSS pixels high at 375 px (e.g. EM7's legends at `fontsize=6.5`).
- The header's "lesson N of 15" counts every lesson whose front matter names the course, including SA3, SA4 and SA6 in this strand; the course page says "9 of 9 lessons".
- The slot row differs from the title: "EM6, Waveguides and electromagnetic resonances" above "Waveguides and antenna basics"; "Experimental: microwave S-parameters" and "Experimental: real RLC circuit measurements" above the two lab titles.

**G3. Data cards show internal process words and derived results (generated part; B, possibly E for the registry).**
The data card rendered on the two lab pages is the registry text. It says
"which this spike did not read" and "this spike's cross-check" (EM7, from
`data/registry/npl-onwafer-sparameters.yaml` l. 51, 62), and "the band
fits of the dossier", "Derived (dossier): a fit ... gives R = 9.537 +-
0.021 ohm, L = 4.849 ..." (EM8, `bayreuth-rlc-impedance.yaml` l. 52, 66).
"Spike" and "dossier" are project words a learner does not know (the
registry has "spike" in 3 cards and "dossier" in 23). On EM8 the card also
gives the lab's fitted values and its band-fit result in the "Uncertainty"
row, several screens before the lab fits them, so the learner reads
the answer, typed in the card, before the lineage produces it; EM7's card
gives the 0.042 dB of the two-instrument comparison likewise. Action: the
card on a lesson page shows the record's own uncertainty statement only
("none per point; factory tolerance 10 %"), and the derived results stay in
the dossier; "spike" and "dossier" are replaced by plain words in the
displayed text. Whether the registry text may change is the owner's
decision (the registry may be a protected path). What stays: every
attribution, licence, calibration and masks statement.

**G4. Recurring pattern: tool jargon in claim interpretations (A).**
Both labs say "The fit helper finds every value determined (its warnings:
none)" (EM7 `index.qmd` l. 414, EM8 l. 293), and EM7 "and the fit helper
warns of it". The reader learns what a helper printed, not what was
checked. Action: say what the check found ("every parameter is determined
by the data: no two are degenerate"). What stays: the inline value and its
source.

**G5. Long claim scope labels inside sentences (site pattern; A or B).**
A claim label renders its type and scope as a highlighted phrase before the
claim. Where the claim starts mid-sentence the label splits the sentence:
EM7 "its reduced chi-square, the last column of the residuals table, is
**Experimentally supported (the four-value model fitted to the coaxial
files, against a noise estimated from neighbouring residuals; no
calibration uncertainty)** : 18 to 33" (`index.qmd` l. 471 to 477; at
375 px the label takes four lines); EM9 "The null moves too.
**Numerically verified (the ideal weights of the design, ... at the
frequencies of the table)** : Exact at the carrier" (five lines at
375 px). Action (A, per lesson): start such a claim at a sentence boundary;
whether long scopes should render more quietly is a site question. What
stays: claim text, type, scope, evidence.

**G6. Drawing code: neither shown nor linked in EM6 and EM9; shown whole in EM7 and EM8 (B).**
EM6 and EM9 show no `draw_*` function and have no Figure source link under
any figure (no `source_link` in either `index.qmd`); EM7 and EM8 show every
drawing function whole (169 and 155 lines). Neither is the rule of
`docs/authoring.md` ("Link code that only draws or formats:
`source_link(f, figure=True)` under the figure"). Per-lesson instances are
in items 5 below.

---

## EM6, Waveguides and antenna basics (`site/lessons/electromagnetism/06-waveguides-and-antenna-basics/`)

- **Slot:** EM6 (curriculum title "Waveguides and electromagnetic resonances"), course lesson 6.
- **Archetype:** model or simulation (two models: a guided wave, then radiation by superposition).
- **Earlier revisions under the principles:** none. One content feature, F78 (2026-10-26); not revised by F115/F116, F165 to F169, F175, F176; no F171 figure revision (two of its four figures use the figure language, two do not).
- **Central question (reader's statement):** Why does a hollow metal pipe of 22.86 mm by 10.16 mm carry 10 GHz microwaves and nothing below about 6.6 GHz, and how does a wave that leaves it through a wire spread into space?
- **Answer (reader's statement):** The walls allow only modes whose transverse shape fits the cross-section; each has a cut-off c k_c / 2π below which β is imaginary and the field decays; WR-90's TE10 and TE20 cut-offs (6.557 and 13.11 GHz) bracket the X band, which therefore travels in one mode. A wire radiates the sum of its short elements' fields, which reproduces the dipole patterns, and identical elements multiply into element pattern times array factor.

### 1. Introduction

No finding. The opening starts from things the reader knows (radar, ground station, magnetron), states the puzzle ("below a frequency set by its width, nothing gets through"), and makes the question concrete with the WR-90 numbers: "this lesson finds out why those numbers, and what the pipe does to a wave inside it." The second paragraph motivates the antenna half ("At the end of the pipe the wave has to leave") instead of listing it.

### 2. Language

**Finding 2.1**
- **Weakness:** One symbol with two meanings (notation clash).
- **Evidence:** "Modes of a hollow guide" defines z as the guide's axis and says TE modes have E_z = 0 ("TE modes have $E_z = 0$ and $\partial H_z/\partial n = 0$", `index.qmd` l. 99) and that TE10 has "$E_y \propto \sin(\pi x/a)$" (l. 126). The time-domain section then measures "the complex amplitude of $E_z$ on the centre line" (l. 290) of the TE10 field, and Figure 2's colour bar reads "E_z / its largest value" (`draw_guide_field`, l. 395 of the module). The measured component is the guide's E_y, which is the FDTD lesson's E_z of the plane the computation spans (l. 130 to 132 say so, but not in symbols).
- **Action (A, and D for the colour-bar label):** Name it once: "the field across the guide, E_y, which the solver of the FDTD lesson calls E_z" and use E_y in the sentence and the colour bar.
- **What stays:** The solver, the figure's values and status, the table, the claim.
- **Priority:** necessary (a reader who follows the definitions reads that a TE mode, with E_z = 0, is measured by its E_z).
- **Status:** confirmed (directly observable on the page and in the source).

### 3. Physical intuition

No finding. "Above and below the cut-off" turns β² = k² − k_c² into a picture in words (a travelling mode with a longer guide wavelength, or a field that decays and "carries no power"), and the table after Figure 3 states the counterintuitive point plainly: "The wave crests in the guide move faster than light, but they carry nothing."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Essential step compressed (the outcome promises it).
- **Evidence:** The first outcome reads "Derive the modes and cut-off frequencies of a rectangular waveguide from the boundary conditions on its walls"; the page gives that step as "On a rectangle the equation separates, and" followed by the result for k_c (`index.qmd` l. 100 to 106). Neither the separated solution (sines for TM, cosines for TE) nor the way the walls quantise k_x = mπ/a and k_y = nπ/b appears, though it is the reason for "why those numbers" and for the TE/TM index rules (m + n > 0 against m, n ≥ 1) stated right after.
- **Action (A):** Two or three lines: the product solution, the wall condition that fixes k_x = mπ/a and k_y = nπ/b, and why a TE mode may have one index zero and a TM mode may not.
- **What stays:** The equations shown, the index rules, the eigenproblem section.
- **Priority:** desirable.
- **Status:** unconfirmed.

The `\qquad` joins of the Helmholtz equation with k_c² and of E_θ with η scroll at 375 px (435 and 334 px in 318 px); they are a definition beside an equation, so `equation-pair` is a fit (B, optional).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Hidden transformation (the wall conditions of the eigenproblem).
- **Evidence:** `cross_section_cutoffs` (33 lines) is shown, including six comment lines on ARPACK's start vector, but the boundary conditions that make the TE and TM problems differ live in `_second_difference` (`waveguides.py` l. 92 to 101: Dirichlet on interior nodes for TM, mirrored ends "the ghost value beyond a wall equals its neighbour" for TE), which is not shown. It is the discrete form of the wall conditions of "Modes of a hollow guide".
- **Action (B):** Show `_second_difference` (10 lines) before `cross_section_cutoffs`, or an exact selection of its two branches.
- **What stays:** `cross_section_cutoffs` and its guard; the closed form `cutoff_frequency`.
- **Priority:** desirable.
- **Status:** confirmed (the function is not on the page).

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `cutoffs` (55 lines): lines 534 to 566 of the rendered listing are the row tuples and two `experiment.table` calls with captions the rendered tables repeat directly below. `patterns` (53 lines): 16 lines of `experiment.table` and 9 of `experiment.number`. The exercise solutions `cavity` and `evanescent_length` are about half table.
- **Action (B):** Exact selections of the computing lines (in `cutoffs` the refinement loop and the worst relative error; in `patterns` the loop that builds each wire, its field, pattern, directivity and resistance), the table calls behind the "Full function" link.
- **What stays:** `guide_run` and `grid_wavenumber` whole (they are the method and the grid's dispersion relation), `two_elements` whole (the direct sum against the product is the point), the module regions.
- **Priority:** desirable.
- **Status:** confirmed (the listings are on the page).

No drawing function is shown or linked (G6); the four figures have no Figure source link (B, optional).

### 6. Figures

No finding beyond G2 (Figures 2 and 4 in the older form: at 375 px the polar legends of Figure 4 are a few pixels high). Figure 1 (log-log error with a slope-two reference) and Figure 3 (dispersion with the cut-off marked, wavenumber and attenuation by line style and marker) are the figure language at its best and each is read in the sentence after it.

### 7. Experiments and results

No finding. Each check has its reference fixed before it (the closed form, the grid's own dispersion relation), and the interpretations say what the result means: "The cut-off is thus measured twice over: in the eigenvalues of the cross-section and in the time-domain behaviour of the guide, with nothing in the simulation that knows the formula." The limits name real conditions (perfect walls, assumed current, no coupling, the 2D guide) once.

**Observation (A, optional):** the worked examples end on the hand-off "Steering an array, the subject of the capstone, changes only the weights of the array factor" (l. 406); no sentence returns to the opening's two questions (why WR-90's numbers, what a wire does with the wave). A two-sentence close before Limits would answer them; what stays is the hand-off.

### 8. Exercises

No finding on the two exercises: the cavity and the evanescent length both use the dispersion relation, the lesson's central idea, and their interpretations tie back to devices ("a hole in a metal box much smaller than half a wavelength leaks very little"). Observation (E, optional): the antenna half has no exercise.

### 9. Connections

No finding. It names what it takes from the FDTD lesson ("The solver of that lesson therefore simulates the guide without change"; the grid's dispersion relation "of the FDTD lesson") and from the interference lesson (superposition), and hands off to the capstone with what carries over. EM5 hands off to it explicitly ("That is the regime of transmission lines, waveguides, and antennas, the next lesson"), so no bridge is missing. The course introduction's sentence on EM6 holds. Navigation: Next is the capstone, not EM7 (G1).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the verdict column at phone width.
- **Evidence:** The FDTD table (seven columns, 609 px in a 318 px column) and the patterns table (689 px) at 375 px: "cut-off inferred" and "radiation resistance", the values the claims cite, are off-screen.
- **Action (C):** Split each table (values; then comparisons) or transpose, recording the executed-output diff.
- **What stays:** Every number.
- **Priority:** desirable.
- **Status:** confirmed (probe).

Balance: 21 109 px at 1280 px, code 39 %, figures 7 %. The order on screen is the order of the argument; the eight library functions of "Code" (about 3 400 px) come before any result, which is long but each teaches a formula of the explanation.

**Reading pleasure:** high where the physics speaks (the opening, "carry nothing", the cavity and the microwave-oven door), and the two halves each have a clear arc; the page is slowed by the table code inside the experiment listings and by the long Code section before the first result.

**Keep:** the opening with the WR-90 numbers; the cut-off measured twice ("with nothing in the simulation that knows the formula"); the explanation of why the grid errs low; faster-than-light crests that carry nothing; the short-dipole interpretation ("is physics, not error: a wire of finite length is not a point"); pattern multiplication verified to 1e-12 and stated with its condition; the self-check and its solution (the attenuator and the oven's door).

---

## EM7, Microwave S-parameter lab (`site/lessons/electromagnetism/09-microwave-sparameter-lab/`)

- **Slot:** EM7 ("Experimental: microwave S-parameters"), course lesson 7 in the curriculum; file `09-`, reached after EM8 by Next (G1).
- **Archetype:** measured-data investigation (with a lumped model built first).
- **Earlier revisions under the principles:** none. Written in EM7 (#507, 2026-11-13) after the principles existed; later only F174 (header) and the figure status and credit rollout. No F171 figure revision.
- **Central question (reader's statement):** Where does the power that enters a calibrated on-wafer attenuator go, does a lumped T network between matched lines describe its measured S-parameters, up to which frequency, and how well does the record itself say these numbers are known?
- **Answer (reader's statement):** The pads are passive with a wide margin, absorb most of what they do not pass and lose more than their labels; a four-value T network describes them to a few thousandths between 2.5 and 50 GHz and drifts away above (0.115 at 220 GHz, about 22 times the instruments' difference); the record bounds only what differs between its two instruments, not the calibration, and the fit's standard errors are too small because the residuals are correlated.

### 1. Introduction

No finding. It starts from what the two earlier lessons gave (impedances; a guided wave that only changes its phase), says what an analyser does, names who measured what, and ends on three questions in the reader's terms ("How much of the power that enters each pad comes out, how much is reflected, and how much stays in it?").

### 2. Language

**Finding 2.1**
- **Weakness:** Pointer that is wrong (and a figure read far from where it stands; see 7.1).
- **Evidence:** After Figure 1 (l. 343): "the bottom panel belongs to the fit and is read in the section after it." The section after it is "Two instruments on one pad"; the bottom panel is read five sections later, in "Beyond the fitted band".
- **Action (A):** Follows from 7.1; if the figure stays, "is read in 'Beyond the fitted band'".
- **What stays:** The figure and its caption.
- **Priority:** desirable.
- **Status:** confirmed.

Otherwise the prose is precise and varied; the uncertainty paragraphs ("It assumes that the pad did not change between the two measurements. It bounds the part of the error that differs between the two systems ...") are model hedges that each name a condition. G4 and G5 apply here.

### 3. Physical intuition

No finding. "Amplitude, power, and decibels" names the common slip before it happens ("The common slip is to take ten times the logarithm of the amplitude, which halves every loss"), and the measured table returns to it ("would give the 3 dB pad a loss of 1.95 dB, half the measured one"). The Smith chart is introduced by what a point means (inductive above, capacitive below, a delay turns it clockwise), then read with those words.

### 4. Mathematics

No finding. The S-parameters of the symmetric T, the matched-pad formulas and the line delay are given with their source (the RLC lesson's element impedances, the waveguide lesson's e^{−jβz} with β = ω/v); the reader's check of the formulas and of 58.6 Ω, 11.0/107.9 Ω and 1.2 rad found them consistent. The S11/S21 pair joined by `\qquad` scrolls at 375 px (496 px in 318 px): `equation-pair` (B, optional).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, with process notes.
- **Evidence:** `draw_wideband` (57 lines), `draw_transmission` (46), `draw_smith_chart` (66) are shown whole, 169 lines between the claims and their figures (about 4 100 px at 1280 px). `draw_wideband` carries comments for the maintainer, not the learner: "Computed from S11 and S21 of the record: processed (PR #540)", "A limit, drawn for comparison: a reference (Issue #531)". Read first: the only calculations in them are calls of `absorbed_fraction` and `misfit`, which are defined elsewhere and stated in words on the page.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** The figures, captions, alt texts, provenance blocks.
- **Priority:** desirable.
- **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page, while the analysis the lab's verdict rests on is not shown.
- **Evidence:** `power_table` (47 lines, of which about 30 are rows, columns and caption), `matched_pad_check` (29, half table), `sensitivity_table` (40, half table). Not shown: `misfit` (7 lines, the quantity of the claim "largest misfit 0.019" and of two figures), `neighbour_correlation` and the point-to-point noise (short functions behind "the residuals at neighbouring frequencies correlate at 0.85 to 0.88" and the reduced chi-square of 18 to 33, the lab's main argument about its uncertainty).
- **Action (B):** Exact selections of the computing lines of the three table functions, and show `misfit`, `neighbour_correlation` and the noise estimate in their place.
- **What stays:** The `TeeAttenuator`, `symmetric_s`, `matched_tee`, `absorbed_fraction`, `fit_pad`, `instruments` (with its `assert` on the shared frequency grid), `record_summary`; the prose formula for σ².
- **Priority:** desirable.
- **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure answers its question poorly at the scale drawn (Smith chart).
- **Evidence:** Figure 3 (375 px screenshot): the three coaxial pads and their fitted curves occupy a cluster about a tenth of the plot wide near (0.05 to 0.1, 0 to 0.05); the dashed model curves cannot be told from the data, and the legend takes about a quarter of the area. The caption's point, "moving into the inductive upper half with frequency", is visible only for the 10 dB pad.
- **Action (D):** Redraw with the figure language and an inset or a second panel for the coaxial band, same values; record before and after.
- **What stays:** Data, models, status, caption, credit.
- **Priority:** optional.
- **Status:** unconfirmed.

The three figures are in the older form (G2). Measurement solid, model dashed and apart, misfit below, fit window shaded: the comparison rules of the visualization skill are followed.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Lineage out of order (a fit result shown before the fit).
- **Evidence:** Figure 1 stands in "Energy and passivity on every frequency"; its bottom panel is "the misfit of the 3 dB fit against the single sweep", a result of "Fitting the T network" and "Beyond the fitted band", four and six sections later. The learner meets a residual of a model not yet built.
- **Action (C/D):** Split Figure 1 into its two panels (same values): the absorbed fraction stays under passivity, the misfit panel moves to "Beyond the fitted band", where it is read; or move the whole figure there and keep a sentence on the absorbed fraction.
- **What stays:** Both panels' values, status `processed`, caption conclusions, the claims.
- **Priority:** desirable.
- **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Observation after the processing (measured lab: first observation early).
- **Evidence:** The first statement about the measured files is the reciprocity claim in "The record" (about 15 800 px down at 375 px), after the explanation, the code, and the model check; the first plot of calibrated S-parameters is Figure 2, with the fitted models on it.
- **Action (C):** One sentence in the opening or in a short section before Assumptions with what the files show without a model (e.g. the average losses 3.89, 6.83, 10.53 dB, from the existing cell), or the calibrated |S21| and |S11| of the three pads as a small figure of status `calibrated` (D) before the model.
- **What stays:** The lineage order of model, fit, residuals and uncertainty.
- **Priority:** desirable.
- **Status:** unconfirmed (judgement against the rule of `docs/authoring.md`).

Otherwise strong: the kinds of result are kept apart in every label (Observational for the files, Experimentally supported for model fits with "calibration error not included"), the model is checked before the data ("The model before the measurement"), and "What the lab shows" answers the opening's three questions.

### 8. Exercises

**Observation (E, optional):** Both exercises practise the explanation's tools (the decibel slip; designing a matched pad); none touches the lab's central questions (where the lumped model fails; what the record bounds). The self-check does the latter. An exercise that refits a pad without the inductance or on a narrower band would test the central idea; it is a new exercise, so E.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (the two labs teach the same uncertainty lesson without naming each other).
- **Evidence:** EM7's "What the standard errors assume" and EM8's "What the residuals say" make the same argument (smooth residuals, standard errors too small, a fit on parts of the band as a sensitivity, not an interval), and the self-checks are nearly the same question: EM7 "a standard error of about a hundredth of an ohm, and the fit on the other instrument's file differs by almost five hundredths. Which number says more ...?"; EM8 "a standard error of about two hundredths of an ohm, yet the fits of the two halves of the band differ by almost one ohm. Which number describes ...?". Neither page names the other.
- **Action (A):** Once G1 fixes the order, the second lab names what it takes from the first in one clause and makes its self-check ask what it adds (in EM7: a second instrument, and a reduced chi-square against a noise estimated from the data).
- **What stays:** Both arguments, claims and numbers.
- **Priority:** desirable.
- **Status:** confirmed (both texts on the pages).

The opening names what it takes from EM5 and EM6 and uses it ("resistors and an inductance from the RLC lesson between matched lines from the waveguide lesson"). The course introduction's sentence on the labs holds.

### 10. The rendered page

No further finding. At 375 px six tables scroll; the power-balance table (634 px) hides "absorbed" and the loss in dB, which the claim cites (same action as EM6 10.1, C). The claim label splits a sentence (G5). Balance: 29 213 px at 1280 px, code 40 %, figures 5 %; the order on screen is the order of the argument except Figure 1 (7.1).

**Reading pleasure:** the lab reads like a careful investigation and its honesty is a pleasure (the labels are nominal, the instruments' difference bounds only what differs, the 220 GHz drift "consistent with that assumption failing, though these data do not show which part of the structure is responsible"); about 4 000 px of drawing code and table code between results, and the card's "spike", lower it.

**Keep:** the decibel slip named and then caught in the data; "Most of the power that is not transmitted is absorbed, not reflected"; the matched T computed before any data; the 58.6 Ω mismatch tied to the reflection seen from the lowest frequency; the reduced-chi-square paragraph, including what a value near one would and would not say; the two instruments as the record's own measure; the model tested beyond its fitted band against the instruments' difference; "What the lab shows".

---

## EM8, RLC circuit measurements lab (`site/lessons/electromagnetism/08-rlc-circuit-measurements/`)

- **Slot:** EM8 ("Experimental: real RLC circuit measurements"), course lesson 8.
- **Archetype:** measured-data investigation (model built from EM5 first).
- **Earlier revisions under the principles:** none. Written in EM8 (#478, 2026-11-11); F174 (header); Figure 1 drawn in the figure language (its code refers to F170/F171), Figure 2 not.
- **Central question (reader's statement):** Does the lumped model of the RLC lesson, with the values printed on a real coil and capacitor, describe their measured impedance; if not, which R, L and C do, how well are they known, and what does the unexplained part say about the model?
- **Answer (reader's statement):** The printed values give the right shape but miss by 3.8 % rms and 16 % at the peak; fitted values, all within the 10 % tolerance, bring the model to about 1 % over two decades; the remaining residual is smooth and largest at resonance, so the model is slightly wrong (frequency-dependent losses or an instrument effect), the standard errors only say how well this model's values are pinned, the band fits show the dependence on the band, and no number bounds the instrument error, which a common scale factor would leave invisible.

### 1. Introduction

No finding. One of the best openings of the course: it names the gap EM5 left ("Agreement there says that the algebra and the program are right. It says nothing about whether a real coil and a real capacitor on a bench behave like the model"), says who measured what, and asks three questions the lab answers in order.

### 2. Language

No finding beyond G3 and G4. The explanation sentences are short and concrete ("At high frequency the capacitor short-circuits the coil"), and the uncertainty paragraphs keep each hedge tied to a condition.

### 3. Physical intuition

No finding. "The same elements, connected the other way" gives the two limits and the cancellation of opposite-phase branch currents before the peak, and the current drive is explained as "the mirror of the series circuit of the RLC lesson, driven by a voltage, whose current peaks where its |Z| is smallest."

### 4. Mathematics

No finding. The phase-zero condition, ω_z = ω0 √(1 − 1/Q²) and Z(ω_z) = L/(RC) are derived in two shown steps (checked by the reader); the third frequency is honestly left to a search; the closing scaling identity Z(kR, kL, C/k) = k Z(R, L, C) is stated with its consequence. The `\qquad` pair 1/Z and Z scrolls at 375 px (398 px in 318 px): `equation-pair` (B, optional).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (the longest listing of the group), with process notes.
- **Evidence:** `draw_impedance_fit`, 95 lines (2 289 px at 1280 px, wider than the column even there), between the sentence that announces the figure and Figure 1; its docstring and comments address maintainers ("The figure declares its provenance (`IMPEDANCE_FIT`, Issue #524)", "Room above the peak (F170's limit, kept: F171 changes no limit)"). `draw_resonance_detail`, 60 lines, before Figure 2. Read first: the only calculation in the first is `relative_residual`, defined in words in "Fitting R, L, and C" ("The residual of a sample is the relative difference Z_model/Z_measured − 1"); the second selects 1000 to 2400 Hz, which its provenance block states.
- **Action (B):** `source_link(..., figure=True)` under both figures; show `relative_residual` (4 lines) with `fit_impedance`, where the residual is defined.
- **What stays:** Figures, captions, alt texts, provenance blocks; `CoilParallelCapacitor`, `impedance_peak`, `measured_extremes`, `fit_impedance` whole.
- **Priority:** desirable.
- **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `characteristic_frequencies` (51 lines, of which 35 are the table with f-strings formatted by hand) and `band_sensitivity` (53 lines, about 30 table).
- **Action (B):** Exact selections (the `brentq` root, `impedance_peak` and the gap; the three fits and the loop over them), the tables behind the link.
- **What stays:** The tables, the claims, the numbers.
- **Priority:** desirable.
- **Status:** confirmed.

### 6. Figures

**Finding 6.1 (SCIENTIFIC wording)**
- **Weakness:** A legend label states what the page's explanation and numbers deny.
- **Evidence:** Figure 2's legend (`draw_resonance_detail`): "largest |Z| of the model, at 1/(2 pi sqrt(LC))". The explanation says the largest |Z| "is a third frequency, between ω_z and ω_0, which has no short closed form", and the claim after the figure gives 1546.3 Hz for the largest |Z| against 1546.9 Hz for 1/(2π√LC). The line is drawn at `impedance_peak(tank)`, so only the label is wrong.
- **Action (D):** Label it "largest |Z| of the model" (same values; record before and after).
- **What stays:** The marked frequencies and all values.
- **Priority:** desirable.
- **Status:** unconfirmed (label and numbers are directly visible; the owner confirms it is not meant as "near").

Figure 1 (three panels, measured dots without bands, "no uncertainty per point given" in the legend, models dotted and dashed, residuals below) follows the measured-against-model rules well. Figure 2 is in the older form (G2).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (measured lab: first observation early).
- **Evidence:** The first statement about the measurement ("The highest measured |Z|, 223 Ω, is at the sample 1584.5 Hz") comes in the second worked example, after Assumptions, Explanation, Code, the model check and the data card (about 15 300 px down at 375 px); the card before it already gives the fitted values (G3).
- **Action (C):** Put the measured peak sample and the sign change of the phase, from the existing cell, in one sentence of the opening or a short section before Assumptions, with the status of the file (processed).
- **What stays:** The lineage order; the model check before the data.
- **Priority:** desirable.
- **Status:** unconfirmed (judgement against the rule).

Otherwise exemplary: a prediction before the data ("That is the prediction the measurement can test"), "not yet that the model is wrong" after the printed values, the three frequencies of the model kept apart from what the samples locate ("which the samples alone cannot do; it does so through the model, and only as well as the model holds"), and a conclusion that names what no number bounds.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC wording, optional)**
- **Weakness:** Interpretation stronger than the argument.
- **Evidence:** After exercise 2 (l. 496): "The highest measured sample of the lab lies within that distance of the model's peak, as it must if the model is right." The exercise bounds the distance of the *nearest* sample (half a step, 2.9 %); the highest sample is the nearest only for a peak symmetric on the log axis, and Limits says the peak is known from the samples "only to within one step, about six per cent".
- **Action (A):** "... lies within that distance of the model's peak, as expected for a peak this symmetric", or drop "as it must".
- **What stays:** The exercise, its numbers, Limits.
- **Priority:** optional.
- **Status:** unconfirmed.

The two exercises differ in kind (a circuit of one's own; the resolution of a sweep) and the second ties to a point of the lab.

### 9. Connections

No finding in the text: it names what it takes from EM5 (the element impedances, the module `pbc.electromagnetism.circuits`, the series circuit "driven by a voltage" as the mirror case) and EM5's Limits promised this lab ("the measured-data lab of this course compares the model with measurements"). The shared argument with EM7 is recorded under EM7, 9.1. Navigation: Previous is the capstone, Next the S-parameter lab (G1).

### 10. The rendered page

No further finding. At 375 px the band table (594 px) hides L, C and Q (C, as EM6 10.1). Balance: 23 867 px at 1280 px, code 40 %, figures 5 %; the 95-line drawing listing is the one block that dominates the page (5.1). The order on screen is the order of the argument.

**Reading pleasure:** high: a real question, a model that is right in shape and wrong in detail, and an investigation that tells the reader at each step what it does and does not know; the closing scale-invariance argument is a small delight. Two long listings and a card that gives away the fit lower it.

**Keep:** the opening's gap from EM5; the parallel circuit explained by its limits and the cancelling branch currents; "not yet that the model is wrong"; the "9.7 mΩ" typo resolved by the quality factor; the smooth residual as "the signature of a model that is not quite right, not of noise"; the resonance located "three ways" with the sampling caveat; the band fits as a sensitivity; Z(kR, kL, C/k) = k Z in "What the lab shows"; the self-check.

---

## EM9, Applied capstone: adaptive phased-array beam steering (`site/lessons/electromagnetism/07-adaptive-phased-array-beam-steering/`)

- **Slot:** EM9, course lesson 9 in the curriculum (the capstone of the course); file `07-`, reached second after EM6 by Next (G1).
- **Archetype:** engineering design or capstone. It is the archetype example of `docs/authoring.md` for "the credibility boundary stated before any derivation".
- **Earlier revisions under the principles:** F169 (#558, 2026-11-19): redesigned under the teaching skill, the brief before the method and the decision checked against it; F171 for its figure language (Figures 1 to 4; Figures 5 and 6 are still in the older form).
- **Central question (reader's statement):** Which array, with which phase shifters, keeps a beam on a passing receiver and a 30 dB null on a fixed interferer over 9.5 to 10.5 GHz, and where can no 16-element array do it?
- **Answer (reader's statement):** 16 elements at 15 mm, a 30 dB Chebyshev taper, 6-bit shifters with insertion phases, channels at 2° and 2 %, and a null only where it costs at most 3 dB: within the array-factor model this meets the band, scan and null criteria at the carrier, with the band-edge null shown only for ideal weights and the null infeasible while the receiver is within about 3.5° of the interferer (0.93 of the updates meet it).

### 1. Introduction

No finding. The opening is concrete and physical (radar, base station, ship terminal; "Where the delayed waves arrive in step, they add up to a beam"), the second paragraph states the design question, and the credibility boundary comes before any derivation, with the kind of evidence of every claim: "Every claim on this page is typed numerically verified ... none of it is physically validated by a measurement." The brief is in words, apart from the choices, as the capstone rule asks.

### 2. Language

**Finding 2.1 (SCIENTIFIC wording)**
- **Weakness:** Interpretation contradicts its own table.
- **Evidence:** "Errors of the channels", after the claim (l. 552): "The gain hardly suffers, a few hundredths of a decibel even at ten degrees". The table gives 0.1224 dB expected and mean at 10° rms, about a tenth of a decibel.
- **Action (A):** "a few hundredths of a decibel up to five degrees, about a tenth at ten".
- **What stays:** The table and claim.
- **Priority:** necessary (a wrong number in words).
- **Status:** confirmed (the sentence and the table are on the page).

**Finding 2.2**
- **Weakness:** Sign slip in words.
- **Evidence:** Claim after "The receiver passes" (l. 671): "the interferer stayed at least -31.4 dB below the receiver"; "at least ... below" with a negative number reads as 31.4 dB above.
- **Action (A):** "at least 31.4 dB below the receiver" or "at -31.4 dB or lower relative to the receiver" (the inline value is negative; the wording adapts to it).
- **What stays:** The value and its cell.
- **Priority:** desirable.
- **Status:** confirmed.

### 3. Physical intuition

No finding. Each formula is read physically right after it: the null cost "a null in the sidelobes is almost free, a null inside the main lobe costs almost everything"; the error floor "fills every null and sidelobe"; "A deep null is a cancellation of sixteen contributions, and any error in any of them is left over."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (two formulas the design rests on).
- **Evidence:** "For equal amplitudes the projection keeps the fraction G = 1 − r²" and "If the errors are independent ... then exactly E|AF|² = μ²|AF_ideal|² + (s − μ²)Σ|w_n|²" ("Amplitudes, nulls, and errors") are stated without their reasons; both are a few lines (the projection removes the component along the interferer's steering vector, whose share is r²; the cross terms of independent errors average to μ² w_m w_n*, the diagonal to s|w_n|²). The expectation formula is the yardstick of two studies and of Finding 7.1.
- **Action (A):** One short reason for each, in words with the one line of algebra.
- **What stays:** Both formulas and their numerical checks.
- **Priority:** desirable.
- **Status:** unconfirmed.

The geometric-series closed form and the grating-lobe condition are derived step by step; the onset-shift formula is given with its reason (the lobe's shape near its top). The expected-power equation scrolls at 375 px (382 px in 318 px); a line break in `aligned` would fit (B, optional).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Long listings whose subject is search precision, not physics.
- **Evidence:** In "Code", `peak_direction` (45 lines, of which 20 refine a bounded search by the root of d|AF|²/dψ to pin the peak "to round-off") and `grating_onset` (41 lines of grid search and bisection) stand before any result, about 2 100 px at 1280 px. They serve the checks "to nine decimals of a degree"; their method is stated in their docstrings.
- **Action (B):** Show the docstring and signature (generated signature with `interface=True`) or an exact selection of the search call, with the full function behind the link.
- **What stays:** `factor`, `uniform_factor`, `steering_weights`, `null_weights`, `quantise`, `expected_power`, `realised_gain` whole: the model, the null, the realisation and the yardstick.
- **Priority:** desirable.
- **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `tracking` (63 lines, of which about 30 are the table, its f-string caption and seven `experiment.number` calls), `band` (53, about 25 table and numbers), `grating_lobes` (42, the table and the curves for the figure), `bits_for_null` (half table).
- **Action (B):** Exact selections as the page already does for `model_checks`, `taper_and_null` and `degradation` (which are well chosen).
- **What stays:** In `band` the guard `if edge > -NULL_DEPTH: raise ValueError(...)`, the build's check of a requirement; in `tracking` the loop with the feasibility rule (`placed = cost <= FEASIBLE_LOSS`) and the realisation.
- **Priority:** desirable.
- **Status:** confirmed.

The four regions of "The brief in code" mirror the brief line by line and are a good use of exact source. No drawing code is shown or linked (G6).

### 6. Figures

No finding beyond G2: Figures 5 and 6 (the pass, the preview figure) are in the older form; at 375 px Figure 5 is six panels in 293 px with titles and ticks a few pixels high. Optional (B): Figure 5's alt text "In five panels the pattern dips at the dotted line; in the fifth, where the two lines nearly coincide, ... there is no dip" counts the fifth panel among the five; "in five of the six ...; in the fifth in time order" reads clearly. Optional (D): Figure 2's legend for the top panel (d = 0.5 and 1 wavelength) stands under the bottom panel.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A result attributed to Monte Carlo scatter that the page's own formula explains; a column labelled as the exact expectation that is not.
- **Evidence:** "Quantised phase shifters": the table caption says "against the exact expectation", and the claim says "the mean gain loss agrees with the expected μ² to 0.071 dB ... The remaining gap is the scatter of a finite Monte Carlo average" (l. 519). In `degradation` the column "gain loss, expected" is `-db(m**2)`, μ² alone, while the channel-error table and both null columns use `expected_power`, which adds the floor (s − μ²)Σ|w_n|² toward the receiver as well. The reader's computation with the library functions: for 2 bits the full expectation gives a loss of 0.839 dB, the Monte Carlo mean 0.841 dB, with a standard error of the mean of about 0.0016 dB; the 0.071 dB gap to μ² alone is about 45 standard errors and is the floor term, not scatter (3 bits: 0.224 against 0.208 full and 0.208 mean).
- **Action (E):** Separately scoped: compute the expected gain loss with `expected_power` as the channel-error table does (the column, the inline gap and the claim's number change), and replace the sentence on scatter by the reason; or keep μ² and label the column and claim as "the factor μ² alone, without the error floor".
- **What stays:** The Monte Carlo, its seed, the null columns, the figure, the bit decision (it uses the null depth, not this column).
- **What to check:** the column definition in `degradation` (`src/pbc/electromagnetism/experiments/adaptive_phased_array_beam_steering.py`, the row tuple after `null_statistics` in the quantisation loop), the expectation formula, and the rendered table and claim.
- **Priority:** necessary.
- **Status:** unconfirmed (supported by the reader's computation).

**Finding 7.2 (SCIENTIFIC wording)**
- **Weakness:** Caption states the opposite sign convention to its values.
- **Evidence:** Channel-error table caption: "a negative change is a loss"; its "gain change" columns hold 0.0011 to 0.1224, computed as `-db(expected_main / main_power)` and `-db(toward.mean() / main_power)`, so a positive value is a loss.
- **Action (B):** Caption "a positive value is a loss" and column "gain loss", as in the quantisation table (same values).
- **What stays:** Every value.
- **Priority:** necessary.
- **Status:** confirmed (caption, values and code on the page and in the source).

**Finding 7.3 (SCIENTIFIC wording)**
- **Weakness:** Scope dropped in the decision.
- **Evidence:** The pass is "one realised array, fixed" and its claim keeps that scope ("in this realised array"); the decision's "The price of the null" says "wherever it was placed on the pass the interferer stayed below the requirement" (l. 711) without it, beside a null criterion that is stated for 95 % of realised arrays.
- **Action (A):** "... stayed below the requirement in the one realised array tracked" and, if wanted, a clause that another realisation can miss at a few updates (the 95 % criterion).
- **What stays:** The claim, the rule, the numbers.
- **Priority:** desirable.
- **Status:** unconfirmed.

Optional (C, with output diff): the tracking table samples every twelfth update and so never shows a "no" in its "null placed" column; the one event the column exists for is only in Figure 6.

Otherwise the journey of a capstone is followed closely: the model is checked against closed forms before it decides anything ("Before the model decides anything it is checked against the closed form"), each study answers a line of the brief, and the decision walks the brief requirement by requirement with "met, with a margin, and one condition", "met at the carrier", "met by the rule, at a cost".

### 8. Exercises

No finding. Both test the central trade-offs (spacing against scan and frequency; bits against null depth) with a hint that opens one decision, and their interpretations generalise ("Wider scans and higher frequencies push the elements closer"; "in a real array the channel errors, not the bits, usually set the limit first").

### 9. Connections

No finding in the text: it names what it takes from the interference and antenna lessons ("the antenna lesson built a wire from short elements and showed that identical antennas in a row give the element pattern times an array factor"), reuses that lesson's `array_factor` in `factor`, and the course introduction's two paragraphs on the capstone hold. Navigation: the capstone is reached second of the four and is followed by the labs (G1).

### 10. The rendered page

No further finding. The longest page of the course: 36 628 px at 1280 px and 47 312 px at 375 px, code 35 %, figures 7 %; nine tables scroll at 375 px (the band table hides the null depth that the decision cites). The order on screen is the order of the brief; the Code section (about 5 200 px before the first result) is the part to shorten (5.1).

**Reading pleasure:** the opening and the decision are the most satisfying passages of the group: a real design question carried to a qualified answer, with the boundary of the model in view throughout. The middle is long, and the two pages of search code before the first result and the table code inside the studies make it feel more like a report than a textbook chapter in places.

**Keep:** the opening; the credibility boundary and its evidence typing; the brief with requirements, criteria, hardware and choices kept apart; "Is the model right?" before any decision; the null cost read physically; insertion phases and why they make the errors independent; "the channel errors set the floor"; the band-edge null stated honestly as ideal-only; scan loss as "the price of a wide scan"; the decision walked against the brief and called "qualified"; the self-check on squint.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 the order of EM7, EM8, EM9 differs between curriculum, file order and pager (header 6, 9, 8, 7 when following Next; capstone second) | E | necessary | no |
| Group | G3 data cards show "spike", "dossier" and, on EM8, the fit results before the lab derives them | B (registry text possibly E) | desirable | no |
| Group | G4 "the fit helper ... (its warnings: none)"; G5 claim labels splitting sentences; G6 drawing code neither linked (EM6, EM9) nor off the page (EM7, EM8) | A / B | desirable | no |
| EM6 | 2.1 E_z used for the TE10 field the explanation calls E_y (text and colour bar) | A, D | necessary | no (notation) |
| EM6 | 4.1 separation of the wall problem compressed although the outcome promises it | A | desirable | no |
| EM6 | 5.1 `_second_difference` (the TE/TM wall conditions) hidden; 5.2 table formatting in `cutoffs`, `patterns` | B | desirable | no |
| EM6 | 10.1 FDTD and patterns tables hide the cited columns at 375 px | C | desirable | no |
| EM7 | 7.1 Figure 1's misfit panel shows a fit result six sections before the fit (and 2.1 the pointer to it is wrong) | C/D, A | desirable | no |
| EM7 | 7.2 first observation late (measured-lab rule) | C (or D) | desirable | no |
| EM7 | 5.1 three drawing functions shown whole, with PR/Issue comments; 5.2 table code shown, `misfit` and the residual-correlation analysis hidden | B | desirable | no |
| EM7 | 9.1 same uncertainty argument and near-identical self-check as EM8, neither names the other | A | desirable | no |
| EM8 | 6.1 legend "largest \|Z\| of the model, at 1/(2 pi sqrt(LC))" contradicts the page | D | desirable | yes (wording, unconfirmed) |
| EM8 | 5.1 95-line `draw_impedance_fit` and 60-line `draw_resonance_detail` on the page | B | desirable | no |
| EM8 | 7.1 first observation late, and the card gives the fit first (G3) | C | desirable | no |
| EM8 | 8.1 "as it must if the model is right" stronger than the argument | A | optional | yes (wording, unconfirmed) |
| EM9 | 7.1 quantisation "expected" gain loss is μ² alone; the 0.071 dB gap called Monte Carlo scatter is the error floor of the page's own formula | E | necessary | **yes** (unconfirmed; reader's computation supports it) |
| EM9 | 7.2 channel-error caption "a negative change is a loss" while positive values are losses; 2.1 "a few hundredths of a decibel even at ten degrees" against 0.12 dB | B, A | necessary | yes (wording, confirmed on the page) |
| EM9 | 7.3 decision drops "one realised array" from the pass result | A | desirable | yes (wording, unconfirmed) |
| EM9 | 5.1 `peak_direction` and `grating_onset` (86 lines of search precision) before any result; 5.2 table code in `tracking`, `band` | B | desirable | no |

Recurring patterns across the four: table formatting inside experiment
listings (all four); drawing code either on the page whole or not linked
(G6); figures in the older form (all four); wide tables hiding the column a
claim cites at 375 px (all four); no lesson ends without a conclusion
(EM6's close is the weakest, an optional finding).
