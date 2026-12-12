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
