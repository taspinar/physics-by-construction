# Waves: independent scientific check of the review findings (F160)

Second reader, read-only. Repository at `094f0c1` (main). Published pages fetched
with curl on 2026-12-09 from `https://taspinar.github.io/physics-by-construction/lessons/waves/<dir>/`;
figure images downloaded to `scratchpad/f160-science/web/` and inspected.
Small computations in `scratchpad/f160-science/py/` (run with
`uv run --locked python -I`; no device code imported).

Records checked: `f160-r06/waves-part1.md` (marked SCIENTIFIC: W2 6.1, 7.1, 8.1;
W3 2.1; W4 4.1, 4.2) and `f160-r07/waves-part2.md` (marked SCIENTIFIC: W5 8.1;
W8 7.1; W8 7.2 in the triage table as "wording of a direction"). Also checked
at the caller's request: W1 6.1 (Figure 3), W6 6.1 (empty Figure 3), W7 5.1 / G2
(drifted selection). No further scientific finding was found in the two records
beyond these.

Classes: confirmed error / unclear explanation / wording too wide / unfounded
review finding.

## Summary

| # | Finding | Classification | Affected | Changes claim / equation / value / output / code | Confidence |
|---|---|---|---|---|---|
| 1 | W1 6.1 Fig. 3 "four Courant numbers", alt "one half" | confirmed error | caption, alt text | no | high |
| 2 | W2 6.1 pulses "heading for the middle", "moment they overlap" | confirmed error | setup prose, caption, alt text (and one sentence after the claim, loosely) | no (text fix); yes if the figure is redrawn at 3 ms (code + figure) | high |
| 3 | W2 8.1 "a string half as long" | confirmed error | exercise solution prose | no | high |
| 4 | W2 7.1 Limits "a tenth of a per cent ... not the accuracy of the scheme" | confirmed error | Limits bullet (prose) | no | high |
| 5 | W3 2.1 "never meets the surface more steeply" | confirmed error (reversed direction) | prose after the claim span | no | medium-high |
| 6 | W4 4.2 multi-order plate "changes m times faster" | confirmed error | theory prose | no | high |
| 7 | W4 4.1 "Put N polarisers between them" | unclear explanation (the reviewer's arithmetic premise is unfounded) | theory prose | no | high |
| 8 | W5 8.1 retina "matched to this diffraction limit" | wording too wide | exercise solution prose | no | medium-high |
| 9 | W6 6.1 Figure 3 empty | confirmed error | code (`draw_degeneracy`), executed figure; caption/alt describe what is not shown | yes: code and executed figure | high |
| 10 | W7 5.1 / G2 drifted `draw_scaling` selection | confirmed error | displayed code selection (an executed excerpt; the `lines=` argument in the qmd) | yes: the qmd cell's argument and the displayed listing; no claim, value or experiment code | high |
| 11 | W8 7.1 "too early, by a quarter of a period" | confirmed error | prose (typed value) | no for a prose fix (yes, an executed number, if replaced by one) | high |
| 12 | W8 7.2 "The wave equation falls behind gauge after gauge" | unclear explanation | prose after Figure 3 (phase) | no | medium |

---

## 1. W1 Figure 3: "four Courant numbers", alt "one half"

- Source: `site/lessons/waves/01-the-wave-equation/index.qmd:385` caption "...for four
  Courant numbers..."; `:386` alt "Lines for the Courant numbers one half and one are
  flat. Lines for one point zero two, one point one and one point five rise...".
- Code: `src/pbc/waves/experiments/wave_equation.py:233-257`, `draw_cfl` plots
  `(0.9, 1.0, 1.02, 1.1, 1.5)` (docstring: "five Courant numbers"). The run list
  `courants = [0.5, 0.9, 1.0, 1.02, 1.1, 1.5]` (l. 196) includes 0.5, which is in the
  table `cfl-run` but not in the figure.
- Published image (`web/w1-fig-cfl.png`): five lines, legend C = 0.9, 1.0, 1.02, 1.1,
  1.5; two flat lines (0.9 and 1.0), three straight rising lines. No 0.5.
- History: the figure has drawn 0.9..1.5 since F71 (`63c2f46`); the caption and alt were
  wrong from the first version.
- Classification: **confirmed error** (caption and alt text).
- Smallest correction: caption "for five Courant numbers"; alt "Lines for the Courant
  numbers nought point nine and one are flat". Changes no claim, equation, value,
  output or code.
- Confidence: high.

## 2. W2 superposition: "heading for the middle", "the moment they overlap"

- Source: `site/lessons/waves/02-interference-and-resonance/index.qmd:216-218`
  "one near each end and heading for the middle"; caption `:245` "Two pulses of opposite
  sign run towards each other. At the moment they overlap, the field is the sum and
  nearly cancels; afterwards each continues..."; alt `:246` "In the second they are
  closer. In the third they overlap in the middle and the sum is small."; after the claim
  `:256` "after they overlap, each pulse continues with its own shape and sign".
- Code: `src/pbc/waves/experiments/interference_and_resonance.py:59-81`: pulses
  centred at 0.2 and 0.8 m, `solve(up + down, np.zeros_like(x), ...)`, i.e. initial
  velocity zero; fixed ends (default of `solve`, `src/pbc/waves/wave.py:81-82`);
  c = 100 m/s. `draw_superposition` (l. 84-96) draws t = 0, 2.5, 4.0, 4.5 ms.
- Physics: a pulse released at rest is d'Alembert's u = ½[f(x−ct) + f(x+ct)]: it splits
  into two half-height halves. The inward halves meet at the middle after
  (0.5 − 0.2)/100 = 3.0 ms; the outward halves reflect inverted at the fixed ends
  (at 2 ms).
- Computation (`py/w2_super.py`, the lesson's own function):

  | t (ms) | extrema (position m, value) | max abs u in 0.35..0.65 |
  |---|---|---|
  | 0.0 | (0.2, +1.0), (0.8, −1.0) | 0.000 |
  | 2.5 | (0.05, −0.5), (0.45, +0.5), (0.55, −0.5), (0.95, +0.5) | 0.499 |
  | 3.0 | (0.1, −0.5), (0.9, +0.5) | **0.004** |
  | 4.0 | (0.2, −0.5), (0.4, −0.5), (0.6, +0.5), (0.8, +0.5) | 0.500 |
  | 4.5 | pairs at 0.25/0.35 (−) and 0.65/0.75 (+) | 0.501 |

- Published figure (`web/w2-fig-sup.png`) agrees: at 2.5 ms four half-pulses, two of
  them already reflected and inverted at the ends; at 4.0 ms four separated
  half-pulses; no curve at the overlap. The cancellation (0.004 at 3.0 ms) happens
  between the drawn times and is not shown. The fourth curve shows two negative and two
  positive half-pulses, so the alt text's "the positive bump has moved to the right
  half" describes the right signs for a different reason (a transmitted plus a reflected
  half on each side).
- Classification: **confirmed error** (setup sentence, caption and alt text describe a
  motion and a moment the run does not make or draw).
- What stays: the claim span (`:251-253`, "The field of two pulses released together
  equals the sum ...") and its 1e-12 bound hold for any initial condition (linearity).
- Smallest correction (text only): setup "placed at rest, one near each end";
  caption "Two pulses of opposite sign, released at rest, each split into two halves;
  the halves that meet in the middle at about 3 ms cancel there and pass through each
  other, and the outer halves return inverted from the fixed ends"; alt text to describe
  the four drawn curves as they are; `:256` "each half continues with its own shape and
  sign". No claim, equation, value, output or code changes. The alternative (draw
  3.0 ms, or give the pulses initial velocities ∓c f′ so each travels one way) changes
  code and the executed figure.
- Confidence: high.

## 3. W2 exercise 1: "the fundamental of a string half as long"

- Source: `index.qmd:529-532` "They are the odd multiples of the fundamental of a string
  half as long: the free end is an antinode, and a quarter of a wavelength fits in the
  length for the first mode."
- Derivation: fixed–free string of length L, modes sin((2n−1)πx/2L), frequencies
  f_n = (2n−1)c/4L. A fixed–fixed string of length L′ has fundamental c/2L′; c/2L′ = c/4L
  gives L′ = 2L. A string half as long (L/2) has fundamental c/L, four times too high.
  The same holds if "string" is read as fixed–free: its fundamental c/4L′ equals c/4L
  only for L′ = L.
- Classification: **confirmed error** (exercise solution prose).
- Smallest correction: "of a string twice as long" (with both ends fixed). No claim,
  equation, value, output or code changes.
- Confidence: high.

## 4. W2 Limits: "of the order of a tenth of a per cent ... not the accuracy of the scheme"

- Source: `index.qmd:458-460` (Limits, "Frequencies from a finite record"). Against it,
  `:302-311` (prose after the claim): largest difference 0.019 per cent; "The grid
  accounts for it: the frequencies of the scheme itself differ from the analytic ones by
  up to 0.019 per cent ... and the peaks of the record agree with those". Published table:
  0.001, 0.006, 0.013, 0.019 %.
- Code: `modes_run` asserts `abs(found − scheme)/scheme < 1e-4`; `spectrum_peaks`
  (`src/pbc/waves/modes.py:51-77`) uses a Hann window, eight-fold zero padding and a
  parabolic fit on the log magnitude.
- Derivation: the scheme's relation sin(ωΔt/2) = C sin(kΔx/2) gives
  ω_num/ω ≈ 1 − (kΔx)²(1 − C²)/24. For mode 5, kΔx = 5π/200 = 0.0785, C = 0.5:
  0.00617·0.75/24 = 1.93e-4 = 0.019 %.
- Computation (`py/w2_modes.py`): record 0.400 s, bin 2.50 Hz, padded bin 0.31 Hz.

  | mode | analytic | scheme | found | (found−analytic)/a | (scheme−a)/a | (found−scheme)/s |
  |---|---|---|---|---|---|---|
  | 1 | 50.0000 | 49.9996 | 49.9996 | −0.0008 % | −0.0008 % | −0.00002 % |
  | 2 | 100.0000 | 99.9969 | 99.9938 | −0.0062 % | −0.0031 % | −0.0032 % |
  | 4 | 200.0000 | 199.9753 | 199.9748 | −0.0126 % | −0.0123 % | −0.0003 % |
  | 5 | 250.0000 | 249.9518 | 249.9523 | −0.0191 % | −0.0193 % | +0.0002 % |

  The difference to the analytic frequencies is the scheme's dispersion (0.019 % at
  most); the finite record and the fit add at most 0.003 %.
- The Limits sentence is wrong twice: the size (0.019 %, a fiftieth of a per cent, not a
  tenth; 0.2 % is the chosen tolerance, not the agreement) and the attribution (the
  difference is the accuracy of the scheme). It has stood unchanged since F71.
- Classification: **confirmed error** (Limits bullet, prose).
- Smallest correction: "The peak is refined by a fit, which places it to about a
  thousandth of a per cent here, fine enough to see the scheme's own frequencies; the
  tolerance of 0.2 per cent is a chosen one." No claim, equation, value, output or code
  changes.
- Confidence: high.

## 5. W3: "never meets the surface more steeply than that"

- Source: `site/lessons/waves/04-refraction-and-snells-law/index.qmd:281-283`: "Going from
  glass into air no path has an angle of incidence beyond [critical] degrees, the
  critical angle: a path of least time to a target in the air never meets the surface
  more steeply than that." Outside the claim span (`:270-276`).
- Geometry: the angle of incidence is measured from the normal. Transmitted least-time
  paths have θ₁ ≤ θ_c, i.e. they are closer to the normal, which is *more* steep against
  the surface. What they never do is meet it more obliquely (more grazingly) than θ_c.
  The sentence states the reverse of the first half of the same sentence, under the usual
  reading of "steep" (close to perpendicular to a horizontal surface).
- Classification: **confirmed error** (reversed direction in prose). If "steeply" is read
  as "at a steeper angle of incidence", it would be right, but that reading is unusual
  and the sentence is at best ambiguous; either way it needs the fix.
- Smallest correction: "never meets the surface at a larger angle from the normal than
  that" (or "more obliquely"). No claim, equation, value, output or code changes.
- Confidence: medium-high (only the reading of "steeply" is open).

## 6. W4: multi-order plate "changes m times faster with the wavelength"

- Source: `site/lessons/waves/05-polarisation-and-maluss-law/index.qmd:166-172`:
  Γ(λ) = Γ₀λ₀/λ; zero-order Γ₀ = π/2; multi-order Γ₀ = 2πm + π/2, "which is the same
  phase at λ₀ and changes m times faster with the wavelength."
- Derivation: dΓ/dλ = −Γ₀λ₀/λ². The ratio of the rates at any λ is the ratio of the Γ₀:
  (2πm + π/2)/(π/2) = 4m + 1. Code: `ORDER = 5`
  (`src/pbc/waves/experiments/polarisation_and_maluss_law.py:45`), multi-order
  retardance `(2*np.pi*ORDER + np.pi/2) * DESIGN / wavelengths` (l. 310, 352, 376): 21 times
  faster, not 5. Check against the figure: from 450 to 750 nm the multi-order Γ goes
  from 46.4 to 27.9 rad, about three cycles, which matches the caption's "swings".
- Classification: **confirmed error** (theory prose).
- Smallest correction: "changes 4m + 1 times faster with the wavelength" (21 times for
  the plate of the example). No claim, equation, value, output or code changes.
- Confidence: high.

## 7. W4: "Put N polarisers between them, each turned by π/(2N)"

- Source: `index.qmd:150-157`: "Crossed polarisers block everything. Put N polarisers
  between them, each turned by π/(2N) from the one before. Each passes cos²(π/2N) of the
  light that reaches it, so the chain passes T_N = cos^{2N}(π/2N)". Example `:305-306`:
  "Light polarised along x passes N ideal polarisers, the last at a right angle to the
  light"; `:333`: "One polariser at a right angle blocks everything; two pass 0.25".
- Code: `chain_run` (`polarisation_and_maluss_law.py:191-219`): light along x, then
  polarisers at kπ/2N for k = 1..N; `chain_transmission` (`src/pbc/waves/polarisation.py:156`)
  cos^{2n}(π/2n).
- Check of the reviewer's premise ("with N polarisers between a crossed pair there are
  N + 1 turns of π/(2(N+1))"): that holds only for the optimal spacing. The text fixes
  the step at π/2N. Read literally (entrance polariser at 0, N between at kπ/2N, exit at
  π/2), the N-th inner polariser stands at π/2, parallel to the exit one, which then
  passes everything: T = cos^{2N}(π/2N), the stated formula. So the formula is
  consistent with the literal text, and with the run (the run's N counts the polarisers
  after the light's own direction, the last crossed). The reviewer's arithmetic charge
  is unfounded.
- What is wrong is the picture: the arrangement described wastes the last inner
  polariser (it duplicates the exit one), so "N between" in the text corresponds to
  N − 1 useful ones; "two pass 0.25" is one polariser between a crossed pair; and the
  natural reading of "between" with equal steps over the right angle is N + 1 steps,
  which gives another number. A learner who builds what the words suggest will not get
  T_N.
- Classification: **unclear explanation** (not a confirmed error; the reviewer's stated
  reason is unfounded, the action it proposes is still a good one).
- Smallest correction: "Behind a first polariser, put N more, each turned by π/(2N) from
  the one before, so that the last is crossed with the first." No claim, equation, value,
  output or code changes.
- Confidence: high.

## 8. W5 exercise 2: "The spacing of the receptors in the retina is matched to this diffraction limit"

- Source: `site/lessons/waves/06-diffraction-and-imaging/index.qmd:544-547`; published
  value 0.77 minutes of arc (`eye()`, `diffraction_and_imaging.py:454-457`:
  1.22 × GREEN / 3 mm, green 550 nm: 2.24e-4 rad).
- Physics (standard values, not from the repository; no reference is cited on the page or
  in the register): foveal cones are about 2 to 2.5 µm apart at the foveola (peak density
  of the order of 2e5 per mm², Curcio et al. 1990); with a posterior nodal distance of
  about 16.7 mm that is 0.4 to 0.5 arcmin. The Rayleigh angle 0.77′ is 3.7 µm on the
  retina, about 1.5 to 2 cone spacings: roughly Nyquist sampling. In spatial-frequency
  terms the optical cut-off D/λ is about 95 cycles/degree for 3 mm, the cone Nyquist
  limit about 60. "Of the same order, near Nyquist sampling, in the fovea" is the
  textbook statement; "matched" without scope or source says more (exact, everywhere in
  the retina; outside the fovea the receptors are far coarser).
- Classification: **wording too wide** (the inference is broadly right, the word
  "matched" and the missing scope and source overstate it).
- Smallest correction: "In the fovea the cones are about 2.5 µm apart, about half a
  minute of arc: of the same order as this limit." or "is close to this diffraction
  limit", with a source if a number is given. No claim, equation, value, output or code
  changes (the sentence is solution prose, not a claim span).
- Confidence: medium-high (the anatomical numbers are from general knowledge; I did not
  fetch a reference).

## 9. W6 Figure 3 empty: `ax.set_ylim(seps[0], seps[-1])`

- Code: `src/pbc/waves/experiments/inverse_optics.py:260-293`. `pcolormesh(lams*1e9,
  seps*1e6, ...)` and the dashed line in µm; `ax.set_ylim(seps[0], seps[-1])` (l. 290)
  sets 180e-6 to 220e-6 on an axis whose data lie at 180 to 220. Present since F77
  (`e48e02c`).
- Published image (`web/w6-fig-degeneracy.png`): an empty white axes box, y ticks
  0.000180 to 0.000220 labelled "separation d (µm)", the colour bar (0 to about 6.4), and
  a legend entry "d / lambda as fitted"; no false-colour map and no dashed line. The
  caption (`site/lessons/waves/07-inverse-optics/index.qmd:307`) and alt text (`:308`)
  describe a valley that cannot be seen.
- What stays: the claim span (`:313-318`) rests on `degeneracy-run` (the singular values
  of the scaled Jacobian), not on the figure; its values are unaffected.
- Classification: **confirmed error** (code, executed figure).
- Smallest correction: `ax.set_ylim(seps[0] * 1e6, seps[-1] * 1e6)`; then check that the
  rendered map matches the alt text ("valley ... dashed line along its bottom"). Changes
  code and an executed output (the figure); no claim, equation or value.
- Confidence: high.

## 10. W7 drifted selection of `draw_scaling`

- Source: `site/lessons/waves/09-lycopodium-diffraction-lab/index.qmd:385-399`: the
  sentence promises "the fold about the centre ...; a moving average ...; the radius divided
  by the wavelength, for the profile and for its dark ring; the ratio of the two radii at
  each width; and that ratio minus the prediction", followed by
  `excerpt(experiment.draw_scaling, lines=[(12, 31), (37, 37), (45, 46), (72, 74)])`.
- Line numbers count from 1 at the `def` line (`src/pbc/authoring/excerpt.py`, docstring
  of `excerpt` and `select`, l. 561-596). `draw_scaling` starts at
  `src/pbc/waves/experiments/lycopodium_diffraction_lab.py:463`. Today:
  - 12–31 (file 474–493): `nominal = ...` to `smoothed.y[keep],`, ending inside
    `(line,) = ax_fold.plot(` (it also ended inside the call at F176);
  - 37 (499): `role(line, smoothed.status)`;
  - 45–46 (507–508): a blank line and `widths = np.array(WIDTHS)`;
  - 72–74 (534–536): `ax_ratio.legend(...)`, `ax_ratio.tick_params(labelbottom=False)`,
    `ax_res.axhline(0, ...)`.
  Not shown: the dark ring `radii[w][nominal] / w` (relative 38), `ratios =
  radii[VIOLET] / radii[RED]` (47), `ratios - predicted` (77).
- At F176 (`3cef0c3`, 2026-11-15 07:54) the same ranges held exactly the promised lines
  (37 = `axvline(radii[w][nominal] / w ...)`, 45–46 = `widths`, `ratios`, 72–74 =
  `ax_res.plot(widths, ratios - predicted`). Commit `0cdde75` (2026-11-15 22:53, #531)
  turned `ax_fold.plot(` into `(line,) = ax_fold.plot(` and inserted `role(...)` lines,
  shifting the later lines by 1, 1 and 3.
- Published page (`web/09-lycopodium-diffraction-lab.html`, `data-lines="12-31,37-37,45-46,72-74"`)
  shows exactly the drifted lines listed above.
- Was a check supposed to catch it? No. ADR 023 decision 7
  (`docs/decisions/023-teaching-skill-and-derived-code-display-forms.md:136-145`)
  requires that a selection match the pinned source byte for byte, that omission markers
  and line numbers be accurate, and leaves "a guard or assumption the displayed
  conclusion depends on is not among the omitted lines" as a review question. `select`
  only refuses ranges out of bounds, ending on a blank line, or touching. Because the
  listing is generated from the current source, it is always "exact"; nothing compares
  the selected lines with the prose. No test in `tests/` pins the content of this
  selection. The drift passes every designed check; it is a gap in the design (G2), not
  a check that failed.
- Classification: **confirmed error** (displayed code does not show what the sentence
  says it shows).
- Smallest correction: `lines=[(12, 31), (38, 38), (46, 47), (75, 77)]` (the F176
  selection shifted by the inserted lines; it keeps the first range's mid-call end of
  the pilot). Changes the qmd cell's argument and the displayed listing (an executed
  output); no claim, equation, value or experiment code. A content-anchored check (G2) is
  a separate change to the checks, outside this finding.
- Confidence: high.

## 11. W8: "arrives too early, by a quarter of a period"

- Source: `site/lessons/waves/08-wave-flume-lab/index.qmd:472-473` (typed prose, not a
  claim span, not executed).
- Page numbers: period 1.5 s; flat bed k = 2.683 rad/m (linear), 2.442 rad/m (long
  wave); phase speed 1.561 m/s, long-wave speed 1.716 m/s; gauge 1 at 0.830 m, gauge 5 at
  2.608 m, distance 1.778 m; stated delay of the wave equation 1036 ms.
- Derivation: phase difference (k − k_long) d = 0.241 × 1.778 = 0.428 rad =
  0.068 cycle ≈ 1/15 of a period. In time: d/c_long = 1.036 s, d/c_phase = 1.139 s,
  difference 0.103 s ≈ 0.069 T. The phase table at gauge 5: minus linear 0.056, minus
  long-wave 0.485 rad, a difference of 0.43 rad. A quarter period would be 0.375 s,
  π/2 rad.
- Consistency with the RMS: a pure shift δφ of a sine of amplitude A (12 mm, the first
  harmonic at gauges 1 to 5) leaves an RMS residual √2 A sin(δφ/2): 3.6 mm for 0.43 rad
  (≈ 3.9 mm with the 1.45 mm of the dispersive prediction added in quadrature, against
  4.22 mm on the page), 12 mm for a quarter period. Published Figure 4
  (`web/w8-fig-waveform.png`): the green no-dispersion curve leads the measurement by
  about 0.1 s; its residual swings about ±6 mm.
- Direction: "too early" is right (the long-wave prediction leads).
- Classification: **confirmed error** (typed value in prose).
- Smallest correction: "arrives too early, by about a tenth of a second, a fifteenth of a
  period (0.43 rad)". Prose only, no claim, equation, value, output or code; an executed
  number (e.g. `result["shift-long"]`) would be better and would change code and add an
  executed value.
- Confidence: high.

## 12. W8: "The wave equation falls behind gauge after gauge"

- Source: `index.qmd:322-325`: "The wave equation falls behind gauge after gauge: its
  difference grows with distance to [3.13] radians at the last gauge, almost half a
  cycle."
- Sign: `gauge_phases` defines the phase as a lag (`lag = -np.angle(...)`); the table's
  "minus long-wave limit" column is positive and grows (0.209 ... 2.348 rad at gauge 19;
  −3.129 at gauge 20 is the same growth wrapped). Measured lag > long-wave lag: the
  wave equation accumulates *less* phase, i.e. its crests arrive earlier, as the page
  itself says at `:472` ("arrives too early") and Figure 4 shows.
- "Falls behind" can be read as "falls short of the measured phase" (true) or as "arrives
  later" (false); in a lesson about arrival times the second reading is the natural one
  and contradicts `:472`.
- Classification: **unclear explanation** (direction word open to the wrong reading; the
  numbers are right).
- Smallest correction: "The wave equation runs ahead gauge after gauge: it accumulates
  too little phase, and its difference grows with distance to ...". No claim, equation,
  value, output or code changes.
- Confidence: medium (the classification between "unclear" and "error" depends on the
  reading of "falls behind"; the physics is certain).
