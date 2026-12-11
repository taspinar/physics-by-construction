# F160 assessment: Waves (9 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the two readers' full records (W1, W2, W9, W3, W4; W5, W6, W7,
W8).

## 1. Compact triage summary

**After the independent check** (12 checked: 9 confirmed errors, 2 unclear
explanations, 1 wording too wide; one reader's premise was wrong).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| W6 | **Figure 3 is an empty box**: the y limits are set in metres on an axis plotted in µm (`inverse_optics.py:290`). The claim rests on the run, not the figure; its values are unaffected | confirmed error | **code and the executed figure** |
| W7 | **The displayed selection of `draw_scaling` has drifted**: a later commit shifted the source lines, so the page shows legend and tick lines and hides the calculation the sentence above names; one range ends inside a call. No check was meant to catch this: ADR 023 decision 7 checks that a listing matches the source, not that the lines match the prose | confirmed error | the `lines=` argument in the lesson |
| W2 | The setup says the pulses are "heading for the middle" and the caption shows "the moment they overlap"; the code releases them at rest, each splits, the halves meet at 3.0 ms, and the figure is drawn at 0, 2.5, 4.0, 4.5 ms. The claim (linearity) holds | confirmed error | prose, caption, alt text; code and figure only if a 3 ms snapshot is drawn |
| W2 | Exercise 1: "a string half as long"; it is twice as long | confirmed error | prose |
| W2 | Limits: "a tenth of a per cent … not the accuracy of the scheme"; it is 0.019 % and it is the scheme's own dispersion error | confirmed error | prose |
| W4 | A multi-order plate "changes m times faster" with wavelength; it is 4m + 1 times (21 for order 5) | confirmed error | prose |
| W8 | "Arrives too early, by a quarter of a period"; the page's numbers give about 1/15 of a period (0.10 s against 0.375 s) | confirmed error | a typed value in prose |
| W3 | "Never meets the surface more steeply": the direction is reversed | confirmed error | prose |
| W1 | Figure 3: caption "four Courant numbers", alt text names 0.5; the figure shows five lines and no 0.5 | confirmed error | caption, alt text |
| W5 | Exercise: the retina's receptor spacing "matched" to the diffraction limit, without scope or source | wording too wide | prose |
| W4 | "Put N polarisers between them": correct as arithmetic (the reader was wrong there), but the picture misleads | unclear explanation | prose |
| W8 | "The wave equation falls behind": its crests run ahead | unclear explanation | prose |

**Plain errors, confirmed on the page:** W5 and W6 say a measured lab is
"planned" that is published (W7), and W5 expects a grating where W7 uses a
spore halo; W5 "the previous lesson added the waves of two sources" means
W2; W3 says calcite is "a subject of the next lesson", which never covers
it; W9's alt text gives an axis to 900 Hz that ends near 800.

**Recurring patterns:** every drawing function and run function shown
whole with its table call (W1 to W5, W6, W8), code 40 to 46 % of the page;
W7, revised earlier, has 14 %. `draw_degeneracy` in W6 holds the only
calculation of the χ² map and must stay visible. No conclusion before
Limits in W2, W9, W3, W4, W5, W6. Both labs show the first observation
late, behind an open data card; the cards carry developer wording ("this
spike did not read"). The stock sentence "The data are simulated, and the
check is …" follows 14 claims. New diagram proposed: the least-time
geometry in W3.

**A central question raised here:** selections by line numbers drift
silently when the source changes (W7). A check, or a selection anchored by
content, would be a change of the authoring tools and is not an F160
correction.

**Site findings (central):** the course has two orders: front matter,
pager and introduction read W9 third, the curriculum puts it seventh; the
two labs are swapped; listings are cut off at 1280 px for lines longer
than about 78 characters.

---

## 2. The independent scientific check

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

---

## 3. The readers' records

# F160 assessment: Waves and optics, part 1 (W1, W2, W9, W3, W4)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages
(`https://taspinar.github.io/physics-by-construction/lessons/waves/...`,
built from commit `094f0c1`, as the "Run this experiment" block states) were
fetched as HTML and read as rendered text (executed tables, claim labels,
captions, header and footer). Full-page screenshots were taken with
Playwright (Chromium) at 1280 px and 375 px and read in clipped parts (every
figure of W1, W2, W9 at both widths; the first screen of the opening on a
phone; one long listing with its table on the desktop). A probe measured
page height, the height of all listings and all figures, the position of the
first figure and of every listing taller than 500 px, and every display
equation or table that scrolls sideways at 375 px. Sources: each
`index.qmd`; `src/pbc/waves/wave.py`, `modes.py`, `sound.py`,
`refraction.py`, `polarisation.py` and the five experiment modules in
`src/pbc/waves/experiments/`. Neighbours: the course introduction
`site/courses/waves/` (rendered) and W5, `waves/06-diffraction-and-imaging`
(rendered, opening only), the next lesson after W4.

**Reading order.** The lessons are read in the order the pager, the front
matter (`lesson.order` 1 to 5) and the course introduction's "Why the
lessons come in this order" give: W1, W2, W9, W3, W4. `site/curriculum.yaml`
lists W9 seventh (after W6); see group finding G1.

## Group and site findings

Recorded once; a lesson's record names only its instance.

**Known site findings, seen again (one line each).**

- S1. Previous/Next follow the global learning path, not the course: W1's
  Previous is "Brownian motion tracking lab". Inside W1 to W4 the pager
  follows the course.
- S2. On a phone the opening paragraph starts 1 580 to 1 860 px down, below
  the metadata and the completion box (W1 1 583, W2 1 706, W9 1 719, W3
  1 797, W4 1 859 px; screenshot crop `crop-W1-phone-1150.png`).
- S3. Wide tables scroll sideways at 375 px (instances per lesson under
  item 10; the widest is W2's dispersion table, 615 px in a 318 px column).
- S4. Older figures predate the current figure style: two figures in this
  group were missed by F171 (G5).
- S5. The header's "lesson N of M" counts every lesson whose front matter
  names the course, and here it also numbers by `site/curriculum.yaml`, not
  by the reading order (G1).

**G1. The course has two orders (confirmed; class E; necessary).**
Weakness: *sequence not connected* at the level of the site. Evidence: W9's
header reads "Waves and optics, lesson 7 of 9", while its pager sits it
between W2 ("lesson 2 of 9") and W3 ("lesson 3 of 9"), its front matter has
`order: 3`, and the course introduction says "Sound, resonance, and the
Doppler effect carries the same equation into air ... it needs only the
string lessons" before "The course then turns to light". The course page's
lesson list ("The lessons") follows `site/curriculum.yaml`: W9 seventh, and
W7 (Lycopodium) before W8 (Wave flume), while the front matter orders the
flume lab 8 and the Lycopodium lab 9 and the introduction names the flume
first. A reader who follows the pager sees lesson 2, lesson 7, lesson 3.
The slot row of W9 reads "W9, Sound waves, resonance, and the Doppler
effect" beside the title "Sound, resonance, and the Doppler effect".
Action (E): decide one order for the course and make `site/curriculum.yaml`
and the front matter agree (a curriculum change is a reviewed change); align
the slot title with the lesson title. What stays: the lessons.

**G2. Listings are clipped at desktop width (confirmed; site; class B;
desirable).** At 1280 px, source lines longer than about 78 characters run
past the right edge of the listing and need a sideways scroll inside it,
for example in W2's `dispersion_run` ("formula = numerical_angular_frequency(k,
c=SPEED, dx=dx, dt=dt) / (2 * np." is cut there; screenshot
`crop-W2-desk-15900.png`) and `packet_run`. The prose column, not the
lesson, decides this; solved centrally (a wider code column, wrapping, or a
shorter line length in the source), never lesson by lesson.

**G3. A stock sentence after almost every claim (confirmed; class A;
desirable).** Weakness: *repetition*. Fourteen claims of the five lessons end
on a variant of "The data are simulated, and the check is the closed forms"
(W1 1, W2 3, W9 2, W3 3, W4 5). The figure status already says
"simulated", and the claim label says what it was checked against. Action
(A): say it once per lesson where the kind of evidence is first stated (W9's
opening already does: "the lesson is numerical, and its checks are the
analytic limits"), and drop the repeats; keep a variant only where it adds
a condition ("with a fixed seed", W4). What stays: every claim label, scope
and number.

**G4. Code on the page: drawing listings and table formatting (pattern;
class B; desirable).** No lesson uses `source_link`. Every `draw_*`
function is shown whole (W1 3, W2 4, W9 2, W3 3, W4 2), except
`draw_polariser_chain` in W4, which is neither shown nor linked. Every
`*_run` function is shown whole, and 13 to 31 of its lines are the
`experiment.table(...)` call with its column formats and a caption string
that the rendered table repeats directly below ("table formatting on the
page"). Read first, as section 0b.8 asks: no drawing function in the group
holds a calculation the conclusion rests on. `draw_modes_spectrum` (W2)
recomputes the windowed spectrum that `spectrum_peaks` already shows;
`draw_convergence` (W1) anchors the slope-one and slope-two guides at the
finest error of the mode (guides, not fits); `draw_malus` and
`draw_wave_plate` (W4) recompute their markers with the same functions the
runs use. All can go behind `source_link(..., figure=True)`. The computing
lines of the `*_run` functions (loops, `assert` guards, tolerances,
transformations) stay as exact selections. Instances under item 5.

**G5. Two figures missed by the figure-language rollout (confirmed; class
D; desirable).** `draw_superposition` (W2, Figure 1) and `draw_sweep` (W9,
Figure 1) use `plt.subplots(figsize=(6.4, 4.2))` or `(6.4, 3.6)`, hex colours
(`"#00429d"`, `"#93003a"`) and no `figure_style()`/`finish()`, while every
other figure of the five modules uses them. At 375 px their tick and axis
labels are a few pixels high (`crop-W2-phone-11650.png`,
`crop-W9-phone-16100.png`). W1's `draw_cfl` uses the figure style but two
hex colours (`"#4a7ab5"`, `"#d9622b"`), against "never new hex values in a
lesson" (visualization skill).

**G6. The second paragraph of the opening lists the lesson's parts
(pattern; class A).** W1 (already Example 1.2 of the voice guide, unchanged)
and W2 are plain method lists; W9, W3 and W4 also list, but each carries the
stake ("the program does not use either formula", "computes both without
using them", "the program does not use it"), which keeps them readable.
Instances under item 1.

**G7. No conclusion before Limits (pattern; class A; desirable).** W2, W9,
W3 and W4 end their worked examples on a claim and its stock sentence (G3);
none returns to the opening's question or situations. W1 ends on an
interpretation of the limit, which works.

**G8. `\qquad`-joined display equations scroll at 375 px (pointer, a
finding where it scrolls; class B; desirable).** W2 three, W3 four, W4 two
(the Stokes definitions, 502 px). Each is a pair that `equation-pair`
handles. W1's are already broken by `aligned` and fit.

**G9. Code notation in figure legends and table headers (pattern; class D
for figures, B for headers; optional).** "R_s", "R_p", "cos^2 + leak
sin^2", "1 - pi^2 / (4N), large N", "cos^(2N)(pi / 2N)", "analytic n c /
2L", "Brewster angle, zero of r_p", while the prose typesets $R_s$,
$\cos^{2N}(\pi/2N)$. The visualization skill asks for "the symbols of the
prose".

**G10. No conceptual diagram in the group (observation; class D;
desirable where named).** The first figure stands at 8 244 to 12 859 px on
the desktop (W2 to W3), after every explanation; every figure is a result.
Section 0b.6 puts a new conceptual diagram inside F160 when it makes
existing physics easier; the candidates that would teach more than a
sentence are named per lesson (W1 the string element and the mirror image at
an end, W3 the least-time geometry). Not a required number.

**Context for the next reader (outside my lessons).** W5's opening says the
program "adds the wavelets with their phases, as the previous lesson added
the waves of two sources"; its previous lesson in every order is W4
(polarisation), and two sources are W2.

**Revisions under the principles.** None of the five lessons has a revision
under F115, F116, F165 to F169, F175 or F176. W1 is the voice guide's
calibration example (Example 1.2 and the audit table of "Audit of openings
and conclusions") without being revised. F171 (commit `93cf071`) restyled
the figures of all five experiment modules (except the two of G5). Content
features: F71 (W1, W2, W9), F77 (W3, W4), F117 (Run this experiment).

**Measured page balance** (desktop, 1280 px; code = height of all
listings, including the three or four shell blocks of "Run this
experiment"):

| Lesson | Page height (desktop / phone) | Code blocks / lines | Code share | Figures | Figure share | First figure (desktop) |
|---|---|---|---|---|---|---|
| W1 | 20 578 / 26 807 px | 24 / 320 | 44 % | 3 | 5.6 % | 10 294 px |
| W2 | 23 074 / 29 778 px | 24 / 367 | 43 % | 4 | 5.8 % | 8 244 px |
| W9 | 18 975 / 25 949 px | 20 / 292 | 43 % | 2 | 4.1 % | 11 449 px |
| W3 | 24 223 / 30 091 px | 22 / 427 | 46 % | 3 | 6.2 % | 12 859 px |
| W4 | 23 259 / 29 922 px | 24 / 361 | 40 % | 3 | 6.1 % | 10 138 px |

---

## W1, The wave equation (`site/lessons/waves/01-the-wave-equation/`)

- **Slot:** W1, course lesson 1 of 9.
- **Archetype:** model or simulation (a numerical method checked against
  exact solutions).
- **Earlier revisions:** none under the principles; used as the voice
  guide's calibration example (Example 1.2, audit table) without revision;
  F171 for its three figures.
- **Central question (reader's statement):** Which equation makes a shape
  travel along a string and come back inverted from a fixed end, and when
  can a program that knows only grid values follow it?
- **Answer (reader's statement):** The wave equation $u_{tt} = c^2 u_{xx}$,
  whose solutions are shapes moving at $c$ (d'Alembert, with a mirror image
  at each end); the leapfrog scheme follows them with an error that falls as
  the square of the spacing, but only while the Courant number is at most
  one, above which the zigzag mode grows by the predicted factor per step.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (G6; the voice guide's Example 1.2,
  unchanged).
- **Evidence:** Second paragraph: "The lesson derives the wave equation for
  a string, turns it into a program with centred differences, and then
  checks the program ... Two checks come out of that."
- **Action (A):** Replace it with the stake, as Example 1.2's "after" does
  (the same program, at a slightly longer step, fills the string with a
  zigzag that grows until nothing else is visible; where that happens can be
  predicted).
- **What stays:** The first paragraph (the plucked string, "the string only
  moves up and down, and the shape travels"), the terms "wave equation" and
  "CFL limit" with their glossary links.
- **Priority:** desirable. **Status:** confirmed (the paragraph is as quoted).

### 2. Language

No finding. Plain, varied and exact: "The speed $c$ is the only scale of the
equation. It is a speed because of what the solutions look like." and "A
run past the limit does not degrade gracefully, it ends." The developer
comment in `draw_cfl` is recorded under item 5.

### 3. Physical intuition

No finding. The travelling shape is given in words before the equation, the
mirror image explains the inverted reflection before the code uses it, and
the CFL limit is first an argument about information ("information crosses
at most one cell per step") before it is a calculation.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the physical heart of the derivation).
- **Evidence:** "From a string to a program": "When the slope ∂u/∂x is
  small, the vertical components of the two pulls differ by
  $T\,\partial^2 u/\partial x^2\,\mathrm{d}x$". Why (each vertical
  component is $T\sin\theta \approx T\,\partial u/\partial x$, and the
  difference of the slope across $\mathrm{d}x$ is the second derivative times
  $\mathrm{d}x$) is the one non-trivial step of the derivation and is not
  said.
- **Action (A):** One clause with the reason (small angle, so the vertical
  pull at each end is the tension times the slope there; the net force is
  the tension times the change of the slope over the piece).
- **What stays:** Both displayed equations and $c = \sqrt{T/\mu}$.
- **Priority:** desirable. **Status:** unconfirmed.

The stability argument is complete except that "both roots of the quadratic
have modulus one" for $|2 - 4C^2s^2| < 2$ is not given its reason (the
roots are complex conjugates with product one); optional, not a separate
finding.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Long listing whose control flow is partly another lesson's.
- **Evidence:** "Code": `solve` is shown whole (78 lines, 1 882 px). About a
  third is the `forcing` machinery (the parameter, its docstring paragraph,
  the closure `pushed` and its two calls), which W1 never uses; W2 and W9,
  which do use it, do not show it.
- **Action (B):** An exact selection of `solve` for W1: the guards on the
  ends, the first Taylor step, the loop and the record (without the
  `forcing` lines); and in W2's "A push at a mode" an exact selection of the
  `pushed` lines where the force is first used.
- **What stays:** `reflected_pulse` and `growth_factor` whole (the exact
  reference and the formula the claims compare with); the docstring
  sentence "A Courant number above one is not refused: lesson W1 shows what
  happens then."
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Seven blocks before one result; table formatting on the page
  (G4).
- **Evidence:** "The error falls as the square of the spacing" shows the
  region of `cell_counts`, `final_error`, `pulse_reference`, `mode_shape`,
  `mode_reference` (three two-line wrappers), `convergence` (30 lines, 13 of
  them `experiment.table`) and `draw_convergence` (32 lines) before the
  reader reaches the figure. `cfl_run` likewise carries 13 lines of table
  call; `draw_pulse_reflections`, `draw_convergence`, `draw_cfl` are drawing
  code.
- **Action (B):** Keep `final_error` and an exact selection of
  `convergence` (the two error loops, the comment "The coarsest grid of the
  pulse resolves its width badly, so the order is fitted on the three finest
  grids", the two `observed_order` calls and the `assert`); link the three
  wrappers and the table call; replace the three drawing listings by
  `source_link(..., figure=True)`. This also removes from the page the
  maintenance comment in `draw_cfl`, "The yellow of before (#c9a227, 2.4:1
  against the plate) is the next palette colour not used here (S3)."
- **What stays:** The comment about the three finest grids (it is the reason
  the pulse's order is fitted where it is), both `assert` guards of
  `cfl_run`, the `courants` region, the exercise solutions.
- **Priority:** desirable. **Status:** confirmed (blocks and line counts
  observed on the page).

### 6. Figures

**Finding 6.1**
- **Weakness:** Caption and alt text do not describe the figure.
- **Evidence:** Figure 3 caption: "for four Courant numbers"; its alt text:
  "Lines for the Courant numbers one half and one are flat". `draw_cfl` draws
  five lines (0.9, 1.0, 1.02, 1.1, 1.5; its docstring says "five"), the
  legend shows five, and 0.5 is not drawn (`crop-W1-phone-22050.png`).
- **Action (B):** "for five Courant numbers"; "Lines for the Courant numbers
  0.9 and one are flat".
- **What stays:** The figure, its status, the claim and its numbers.
- **Priority:** necessary. **Status:** confirmed.

**Finding 6.2**
- **Weakness:** Colour the only encoding.
- **Evidence:** Figure 3: five solid lines told apart only by colour; the
  two flat lines (0.9 and 1.0) are two shades of blue that lie on each other
  (screenshot as above); two of the colours are new hex values (G5).
- **Action (D):** Redraw with the same values: line styles or direct labels
  at the line ends, palette colours only.
- **What stays:** Data, caption conclusion, status.
- **Priority:** desirable. **Status:** confirmed.

Figures 1 and 2 work: each answers the question just asked and is
interpreted in the claim after it. A conceptual sketch of the string
element with the two pulls, or of the mirror image behind a fixed end, would
be a candidate under G10 (optional).

### 7. Experiments and results

No finding. Each example opens with its reason ("A single picture cannot
tell a first-order method from a second-order one. The order is measured"),
the claims keep simulation and exact reference apart ("the order is a
measured one: it is the slope of a fitted line, with the finite range of
grids it was fitted on"), and the last paragraph interprets the limit ("A
Courant number only two per cent above the limit multiplies the zigzag by
1.49 at every step, so a start of the size of round-off reaches the size of
the pulse after 58 steps").

### 8. Exercises

No finding. Three kinds: a run with another boundary condition, the
counterintuitive exact result at $C = 1$, and a calculation of the growth.
The solution of exercise 1 prints "its smallest -0.00" (a negative zero from
the format); optional class B, confirmed.

### 9. Connections

No finding in the text. The Limits hand off with a reason: "At a Courant
number below one the scheme does not blow up, and still shifts the phase of
every wave a little; the next lesson measures that", and W2 does. Navigation
(S1): Previous is "Brownian motion tracking lab".

### 10. The rendered page

Balance (measured): 20 578 px on the desktop, code 44 % of the height,
figures 5.6 %; the first figure at 10 294 px, after a 1 882 px listing of
`solve`. At 375 px the convergence table (335 px) and the CFL table
(409 px) scroll slightly; every display equation fits. The order on screen
is the order of the argument; what lowers the reading is the code before
each figure (item 5), not the layout. No further finding.

**Reading pleasure:** high in the prose: the opening, the information
argument for the CFL limit and the 58-step sentence are a pleasure to read.
It drops in the worked examples, where seven listings stand between the
question and the figure that answers it.

**Keep:** the plucked-string opening; d'Alembert with the mirror image as the
reason for the inverted reflection; the CFL limit as an argument about
information before the calculation; "The limit is therefore the edge of
stability, not a safe interior point"; the zigzag seeded at the size of
round-off; the 58 steps; exercise 2 (exact at $C = 1$); the self-check on
halving the cell with the step kept.

---

## W2, Interference and resonance (`site/lessons/waves/02-interference-and-resonance/`)

- **Slot:** W2, course lesson 2 of 9.
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the principles; F171 for three of its
  four figures (Figure 1 missed, G5).
- **Central question:** What follows from the fact that solutions of the
  wave equation add: why do strings sound at certain frequencies, why does a
  push at one of them build up, and why do two sources make a pattern?
- **Answer:** Superposition gives standing waves with modes $f_n = nc/2L$
  (a pluck excites the modes in proportion to its shape), a drive at a mode
  frequency grows linearly in time without loss, two coherent sources give
  $4I_1\cos^2(\pi d\sin\theta/\lambda)$, and the grid adds its own
  dispersion, which is a property of a chain of beads.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (G6).
- **Evidence:** Second paragraph: "It builds a standing wave from two
  travelling ones, finds the notes of a plucked string in the spectrum of a
  simulation and compares them with the analytic frequencies, drives the
  string at a mode and away from it, and measures what the grid does to the
  frequencies ... It ends with two sources".
- **Action (A):** Keep the first sentence ("The lesson uses the program of
  that lesson as the instrument") and the one surprise worth announcing (the
  grid's dispersion is an error here and a physical effect in a chain of
  beads); cut the list.
- **What stays:** The first paragraph (ripples, the guitar, the wine glass,
  "its solutions add").
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** A given value that contradicts its own sentence.
- **Evidence:** "Two sources": "added at each of many points of a screen 20
  km away, in units of the wavelength". The code uses `wavelength = 1.0` and
  `distance = 20000.0 * wavelength`, dimensionless; the claim's scope says
  "a screen twenty thousand wavelengths away". "20 km" is typed as
  `[20 km]{.given}`.
- **Action (A):** "a screen twenty thousand wavelengths away".
- **What stays:** The claim, its scope and numbers.
- **Priority:** desirable. **Status:** confirmed.

**Finding 2.2**
- **Weakness:** Wrong description of a setup.
- **Evidence:** "A packet with a carrier of 1.2 radians per cell is released
  at rest on a longer string"; `packet_run` uses the same 1 m string with
  400 cells instead of 100.
- **Action (A):** "on a finer grid of the same string, four hundred cells".
- **What stays:** The numbers of the sentence after it.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The pond, the guitar and the wine glass come first; resonance is
given its reason in words ("every cycle adds a push in the direction the
string is moving"); the grid's dispersion is tied to a physical system ("a
wave shorter than a few spacings is not a wave of a continuous string").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust.
- **Evidence:** "Dispersion from the grid": "A mode of the grid ...
  oscillates, by the calculation of the previous lesson, at the angular
  frequency $\omega(k) = (2/\Delta t)\arcsin(C\sin(k\Delta x/2))$". W1
  derived $\lambda + 1/\lambda = 2 - 4C^2s^2$, not $\omega(k)$; the two-line
  step (put $\lambda = e^{-\mathrm{i}\omega\Delta t}$, so $\cos\omega\Delta t =
  1 - 2C^2s^2$, so $\sin(\omega\Delta t/2) = Cs$) is where the dispersion
  comes from.
- **Action (A):** Show the two lines.
- **What stays:** The displayed formula, the chain-of-beads limit.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.2**
- **Weakness:** Joined equations scroll at phone width (G8).
- **Evidence:** At 375 px the sum-to-product identity (384 px), the mode
  pair $k_n$, $f_n$ (379 px) and the driven-oscillator equation with its
  solution (385 px) scroll in a 318 px column.
- **Action (B):** `equation-pair` for the two pairs; break the identity.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code and table formatting on the page (G4).
- **Evidence:** `draw_superposition`, `draw_modes_spectrum`,
  `draw_resonance` (29 lines), `draw_interference` (25 lines) shown whole;
  `modes_run` (51 lines, 15 of table call), `resonance_run` (51 lines, 14),
  `dispersion_run` (42 lines, 15).
- **Action (B):** Source links for the four drawing functions; exact
  selections of the three runs (the run, the projection
  `amplitude = result.u @ shape / (shape @ shape)`, the `present = [1, 2, 4,
  5]` line with its comment, every `assert`, the growth ratio).
- **What stays:** `spectrum_peaks`, `two_source_amplitude`,
  `numerical_angular_frequency` whole (the analysis and the two models the
  claims test); `superposition` and `packet_run` whole (short, and every
  line computes).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1 (SCIENTIFIC)**
- **Weakness:** The prose, caption and alt text describe a motion the run
  does not make (claim moved by wording).
- **Evidence:** Setup: "Two pulses ... one near each end and heading for the
  middle"; caption: "At the moment they overlap, the field is the sum and
  nearly cancels"; alt text: "In the third they overlap in the middle and
  the sum is small". `superposition` releases both pulses at rest
  (`solve(up + down, np.zeros_like(x), ...)`), so each splits into two
  half-pulses, one running to its end and reflecting; the drawn times are 0,
  2.5, 4.0, 4.5 ms, while the halves meet in the middle at about 3 ms, which
  is not drawn. The rendered Figure 1 shows four separated half-pulses at
  4.0 ms (`crop-W2-desk-8150.png`). W1 says of the same start "The bump
  splits into two halves".
- **Action (A/B, with E for the run):** Correct the setup sentence, caption
  and alt text to what is drawn (pulses at rest split; the halves that meet
  in the middle pass through each other); whether to draw the moment of
  overlap (a snapshot near 3 ms) or to give the pulses an initial velocity
  changes the figure and is class E.
- **What stays:** The claim ("The field of two pulses released together
  equals the sum of the fields of each released alone") and its bound
  1e-12, which hold whatever the start.
- **Priority:** necessary. **Status:** unconfirmed (the code line and the
  rendered figure are observed; to check: the velocity argument of
  `superposition`, the times in `draw_superposition`, and the figure).

**Finding 6.2**
- **Weakness:** Older figure form (G5).
- **Evidence:** Figure 1, `draw_superposition`: `figsize=(6.4, 4.2)`,
  `"#00429d"`, no figure style; at 375 px its labels are a few pixels high
  (`crop-W2-phone-11650.png`).
- **Action (D):** Redraw with the figure language, same values (with 6.1).
- **What stays:** Data, status.
- **Priority:** desirable. **Status:** confirmed.

Figures 2 to 4 work: the spectrum with the missing third mode is the
strongest picture of the lesson.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A limit that contradicts the result it qualifies.
- **Evidence:** Limits: "The agreement is of the order of a tenth of a per
  cent here and is not the accuracy of the scheme." The claim on the
  plucked string reports a largest difference of 0.019 per cent and says
  "The grid accounts for it: the frequencies of the scheme itself differ from
  the analytic ones by up to 0.019 per cent ... and the peaks of the record
  agree with those" (`modes_run` asserts agreement with the scheme to 1e-4).
  The difference is the scheme's, and it is a fiftieth, not a tenth, of a
  per cent.
- **Action (A):** Restate the limit to match the claim (the peak finder's
  resolution is fine enough to see the scheme's own frequencies; the
  tolerance of 0.2 per cent is a chosen one).
- **What stays:** The claim, the tolerance, the table.
- **Priority:** desirable. **Status:** unconfirmed (to check: the
  resolution of `spectrum_peaks` for this record against the stated limit).

**Finding 7.2**
- **Weakness:** Ends on a claim, no conclusion (G7).
- **Evidence:** The last prose before Limits is the two-source claim ending
  "The data are simulated; the check is the formula." The wine glass of the
  opening is not returned to.
- **Action (A):** A short closing paragraph: one property, that solutions
  add, gave the notes, the build-up and the pattern; what loss would change
  (the glass breaks only if the build-up outruns the loss).
- **What stays:** All claims.
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC)**
- **Weakness:** Wrong statement in a solution.
- **Evidence:** Solution to exercise 1: "They are the odd multiples of the
  fundamental of a string half as long". The peaks are $(2n-1)\,c/4L$; the
  string whose fundamental is $c/4L$ is twice as long ($c/2L'$ with
  $L' = 2L$), and a string half as long has the fundamental $c/L$.
- **Action (A):** "of a string twice as long".
- **What stays:** The peaks, the formula, "the free end is an antinode, and
  a quarter of a wavelength fits in the length".
- **Priority:** necessary. **Status:** unconfirmed (to check: the
  arithmetic above).

**Finding 8.2 (observation)**
- **Weakness:** The exercises skip the lesson's two counterintuitive points.
- **Evidence:** Exercise 1 is the free end, 2 beats, 3 the first dark
  fringe (a formula the explanation states). None touches resonance or the
  grid's dispersion.
- **Action (E):** Consider replacing exercise 3 by one on the dispersion
  (how many cells per wavelength keep the frequency error below one per
  cent).
- **What stays:** Exercises 1 and 2.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

No finding. The lesson takes the program of W1 "as the instrument", names
the harmonic oscillator for the driven mode, and answers W1's hand-off on
phase errors with the dispersion example. The self-check (a pluck at the
middle) prepares W9's exercise 3 (recorded there).

### 10. The rendered page

Balance (measured): 23 074 px, code 43 %, figures 5.8 %. At 375 px three
equations (4.2) and three tables scroll, the dispersion table most (615 px
in 318 px), so "measured over analytic", the column the claim reads, is
off-screen. The order on screen is the order of the argument. No further
finding beyond S3 and 4.2.

**Reading pleasure:** inviting: the opening's three pictures and the chain
of beads give the lesson a sense of discovery. The broken first figure (6.1)
and four drawing listings take some of it away.

**Keep:** the pond, guitar and wine-glass opening; "Plucked at a third of
its length, a string has no third mode" and the spectrum that shows it; the
limit of the driven amplitude as $\Omega \to \omega_n$; "whether the
dispersion is a defect of a method or a property of a medium depends on what
the grid stands for"; the self-check on the middle pluck with its symmetry
solution.

---

## W9, Sound, resonance, and the Doppler effect (`site/lessons/waves/03-sound-and-the-doppler-effect/`)

- **Slot:** W9 ("Sound waves, resonance, and the Doppler effect" in the
  curriculum), third in the reading order, header "lesson 7 of 9" (G1).
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the principles; F171 for Figure 2
  (Figure 1 missed, G5).
- **Central question:** Which frequencies does a pipe answer to, depending
  on its ends, and what does a listener hear when the source or the listener
  moves?
- **Answer:** Small pressure disturbances obey the wave equation, an open
  end is a fixed end of the field and a closed end a free one, so an open
  pipe has $nc/2L$ and a closed pipe the odd multiples of $c/4L$; computed
  from the moment of emission, a moving source gives $f_0c/(c-v_s)$ and a
  moving listener $f_0(c+v_o)/c$, which differ because the air is the
  reference.

### 1. Introduction

No finding. The flute, the organ pipe and the siren come first; the second
paragraph asks the two questions and names the kind of evidence at once
("Nothing here records a sound or needs a microphone; the lesson is
numerical, and its checks are the analytic limits"). Its list of methods is
short and carries the stake ("which does not use the formula of the
shift"). One awkward sentence, "The formulas are in the lesson to be
compared with.", is optional class A.

### 2. Language

No finding. "The medium decides which of the two moves." and "What sound
adds is the meaning of the ends." are the voice the guide asks for.

### 3. Physical intuition

No finding. The ends are given their physical meaning before the formulas
("At a closed end the gas cannot flow through the wall ... At an open end
the gas is free to move"), and the Doppler shift is built from crests and
their spacing before either formula.

### 4. Mathematics

No finding. The acoustic wave equation is derived from the two laws with the
adiabatic relation named; the two Doppler formulas follow from one picture;
"They agree to first order in $v/c$ ... and differ in the second order" is
stated and then seen in the figure.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting and drawing code on the page; four
  one-line helpers as separate blocks (G4).
- **Evidence:** `pipe_run` (59 lines, 1 428 px, 14 of table call),
  `sweep_run` (66 lines, 1 595 px, 16), `doppler_run` (36 lines, 23),
  `draw_sweep`, `draw_doppler` (40 lines); `at_rest`, `source_moving`,
  `observer_moving`, `heard` as four blocks of two to four lines each.
- **Action (B):** Source links for the drawing functions; exact selections
  of the runs (the pipe setups with their probes, the peak search of the
  sweep with "a peak, not a ripple", the `assert`s); the four helpers as
  one exact region or in the sentence before the Doppler table (the source
  starts 300 m away and moves at constant speed).
- **What stays:** `pipe_frequency`, `emission_time` and
  `measured_frequency` whole: they are the lesson's method (the bisection
  for the moment of emission is the reason the check is independent of the
  formulas).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Older figure form; alt text that does not match the axis
  (G5).
- **Evidence:** Figure 1, `draw_sweep`: `figsize=(6.4, 3.6)`, hex colours,
  no figure style; labels a few pixels high at 375 px
  (`crop-W9-phone-16100.png`). The alt text says "from sixty to nine hundred
  hertz"; the sweep is `np.arange(60.0, 820.0, 8.0)` and the axis ends near
  800 Hz.
- **Action (D, with B for the alt text):** Redraw with the figure language,
  same values; "from sixty to about eight hundred hertz".
- **What stays:** Data, caption, status.
- **Priority:** desirable. **Status:** confirmed.

**Finding 6.2**
- **Weakness:** Ambiguous caption sentence; series named by colour.
- **Evidence:** Figure 2: "against the speed of the source (blue) or of the
  listener (red) ... The curves are the formulas and the markers are
  computed from the moment of emission. They coincide at small speeds and
  part at large ones." "They" reads as curves and markers, which coincide
  everywhere; it means the two cases.
- **Action (B):** "The two cases coincide at small speeds and part at large
  ones"; name the series by line and marker, not by colour.
- **What stays:** The figure.
- **Priority:** optional. **Status:** confirmed.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** No conclusion (G7).
- **Evidence:** The worked examples end on the Doppler claim and "The data
  are simulated, and the check is the two formulas." The opening's flute and
  siren come back only in Limits ("The jump in pitch of a passing siren is
  then a curve, not a step").
- **Action (A):** A short closing paragraph that answers the two questions
  of the opening in words (the ends decide the notes; the air decides
  whether the source or the listener moved).
- **What stays:** The claims; the Limits text.
- **Priority:** desirable. **Status:** confirmed.

The sweep is honest about what it can say ("within one step of the sweep,
8 Hz, of the analytic resonance, which is all that a sweep with steps of
that size can say") and gives the width its cause (the length of the drive).

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** Repetition across lessons.
- **Evidence:** Exercise 3, "A resonance that the profile does not excite"
  (a profile at the middle of the open pipe, the even modes missing), is
  W2's self-check ("Plucked at its middle, why does a string sound only the
  odd modes?") in a pipe; its solution repeats W2's reason.
- **Action (E):** Consider an exercise on the closed pipe's missing even
  multiples, or on the sweep (what a longer drive does to the width of a
  peak).
- **What stays:** Exercises 1 and 2.
- **Priority:** optional. **Status:** confirmed.

### 9. Connections

No finding in the text: it names what it takes ("the wave equation of the
first lesson of this course, if the field of the equation is read as the
pressure of the air"; "its modes are those of the previous lesson"). The
course order around it is G1. The lesson has no hand-off to light; the
course introduction carries that turn, which is enough.

### 10. The rendered page

Balance (measured): 18 975 px, code 43 %, figures 4.1 %; the first figure
at 11 449 px. Between the end of "Code" and Figure 1 stand two listings of
1 428 and 1 595 px. At 375 px all three tables scroll (503, 396, 503 px);
the Doppler table's two listener columns are off-screen. No further finding.

**Reading pleasure:** the most pleasant prose of the group (the siren, the
meaning of the ends, "The medium decides"); the page reads heavier than the
prose because two 60-line listings sit before the first figure.

**Keep:** the derivation of the acoustic wave equation from mass and
momentum; open end as a fixed end of the field and closed end as a free end;
the clarinet and the flute; the computation from the moment of emission that
uses neither formula; "At the largest speed shown the two cases differ ...
though the relative speed of the two is the same"; the self-check on source
and listener both moving.

---

## W3, Refraction and Snell's law (`site/lessons/waves/04-refraction-and-snells-law/`)

- **Slot:** W3, course lesson 3 of 9 (fourth in the reading order, G1).
- **Archetype:** model or simulation (three independent computations checked
  against closed forms).
- **Earlier revisions:** none under the principles; F171 and the polish of
  #349 for figures and alt text.
- **Central question:** How much does light bend at a boundary between two
  media, and how much of it is reflected?
- **Answer:** The path of least time obeys $n_1\sin\theta_1 = n_2\sin\theta_2$;
  the boundary conditions give the Fresnel amplitudes, with $R_p = 0$ at the
  Brewster angle, total reflection beyond the critical angle, and 4 per cent
  reflection from glass at normal incidence; a pulse on a grid splits into
  exactly the Fresnel parts.

### 1. Introduction

No finding that needs action. The straw, the pool and the window come first;
the second paragraph names the question and lists three computations, but
with the stake ("the lesson computes both without using them"). Optional
(G6): the last two sentences of the list could go.

### 2. Language

**Finding 2.1 (SCIENTIFIC, wording)**
- **Weakness:** A word that says the opposite of the geometry.
- **Evidence:** Claim on the least-time paths: "a path of least time to a
  target in the air never meets the surface more steeply than that." Angles
  of incidence beyond the critical angle are more oblique, that is less
  steep against the surface.
- **Action (A):** "never meets the surface at a larger angle from the normal
  than that".
- **What stays:** The claim and the critical angle.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. Fermat's principle is introduced as a search the reader can
picture, and the results are tied back to the opening ("At normal incidence
glass reflects 4.0 per cent of the light, the faint reflection of a
window"; "which is why an optical fibre keeps its light").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust, at the turn from strings to light.
- **Evidence:** "The Fresnel equations from the boundary conditions": "The
  fields of light obey Maxwell's equations, which at an interface ...
  require that the components of E and of H along the surface are the same
  on both sides. In a non-magnetic medium the magnetic field of a plane wave
  is proportional to $n$ times its electric field." The learner arrives from
  strings and sound (prerequisites: the wave equation only); Maxwell's
  equations come in a later course. The minus sign of the reflected wave in
  the H conditions, $n_1\cos\theta_1(1 - r_s)$, is not explained (the
  reflected wave travels the other way, so its H is reversed against its E).
- **Action (A):** Say that the two conditions are taken from
  electromagnetism (the course that follows derives them) and give the
  reason for the minus sign in one clause.
- **What stays:** The four boundary equations, the closed forms, the sign
  convention paragraph.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.2**
- **Weakness:** Joined equations scroll at phone width (G8).
- **Evidence:** At 375 px: $T(x)$ (378 px), the two s conditions (358 px),
  the two p conditions (386 px), $r_s$ and $r_p$ (427 px).
- **Action (B):** `equation-pair` for the three pairs; break $T(x)$.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code and table formatting on the page (G4); the
  heaviest page of the group.
- **Evidence:** `draw_refraction` (55 lines, 1 332 px), `draw_fresnel` (46
  lines), `draw_interface_pulse` (24 lines); `least_time_run` (41 lines, 15
  of table call), `fresnel_run` (66 lines, 1 595 px, with nested
  `np.max(np.abs(...))` and 15 lines of table call), `pulse_run` (37 lines).
- **Action (B):** Source links for the three drawing functions; exact
  selections of the runs (the loop over pairs and distances, the energy
  balance, the Brewster bisection, the two-line reading of the reflected and
  transmitted areas with its comment "the transmitted pulse is narrower by
  c2 / c1 = n1 / n2", every `assert`).
- **What stays:** `travel_time`, `golden_minimum`, `least_time_path`,
  `fresnel_solved`, `transmittance`, `node_speeds`, `solve_varying` whole:
  each is the method, and `golden_minimum` shows the point the lesson makes
  ("compares values of $T$ and never computes a derivative").
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding on the three figures: each answers its question and the claim
interprets it; Figure 1 tells its three pairs apart by colour, line style
and marker. Its seven-entry legend stands below the plot
(`crop-W3-phone-16330.png`); direct labels would be lighter (optional, G9).
A sketch of the least-time geometry (source at height $h_1$, target at depth
$h_2$, the crossing point $x$, the two angles) is the strongest diagram
candidate of the group (G10, class D, desirable): the derivation of
$T(x)$ uses five symbols with no picture.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Conclusion that does not interpret a visible pattern.
- **Evidence:** The least-time table (18 rows): the six "glass to air" rows
  are the six "air to glass" rows with the two angles exchanged (6.8536 and
  4.5630, 16.8556 and 11.1458, ...). The page does not say why (light paths
  are reversible, and with the source height equal to the target depth the
  reversed path is the same path); a reader who notices it is left to
  wonder.
- **Action (A):** One sentence after the table on the reversibility of the
  path.
- **What stays:** The table and the claim.
- **Priority:** optional. **Status:** confirmed (the rows are as quoted).

**Finding 7.2**
- **Weakness:** No conclusion (G7).
- **Evidence:** The last prose before Limits is the pulse claim ending "The
  data are simulated, and the check is the exact solution."
- **Action (A):** A closing paragraph that answers "how much the light
  bends, and how much of it is reflected" from the three computations, and
  returns to the straw and the window.
- **What stays:** The claims.
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

No finding. Three kinds and three real situations (a glass slab, Snell's
window, glare from a lake), each solved with the lesson's functions; the
third hands off to W4 with a reason ("which is why sunglasses with a
vertical polarising axis remove it; the next lesson computes what such a
polariser does").

### 9. Connections

**Finding 9.1**
- **Weakness:** A promise the next lesson does not keep.
- **Evidence:** Assumptions: "A crystal such as calcite has two indices,
  which is a subject of the next lesson." W4 mentions birefringence only in
  an assumption ("The small change of the birefringence of the crystal with
  the colour is left out") and a limit; it never says that a wave plate is a
  crystal with two indices.
- **Action (A):** Either "which the wave plates of the next lesson rely on",
  with one sentence in W4 (its finding 3.1), or drop the pointer.
- **What stays:** The assumption.
- **Priority:** desirable. **Status:** confirmed.

The turn from sound to light has no bridge in either lesson; W3's 4.1 covers
the one place where it hurts.

### 10. The rendered page

Balance (measured): 24 223 px, code 46 % (the highest of the group), figures
6.2 %; the first figure at 12 859 px, after nine listings. At 375 px four
display equations (4.2) and both tables (486 and 520 px) scroll. The
18-row least-time table is about 1 000 px on the desktop for a check the
figure shows at a glance; it stays (an output), but the reversibility
sentence (7.1) would give it a reason. No further finding.

**Reading pleasure:** the opening and the exercises are inviting, and the
claims tie each number to something seen (the window, the fibre). The
middle of the page is the hardest reading of the group: half of it is code,
and the first figure comes after twelve thousand pixels.

**Keep:** the straw, the pool and the window; Snell's law found by a search
that "never computes a derivative"; the Brewster angle as the zero of the
solved $r_p$; "the faint reflection of a window"; the half-cell mean of
$1/c^2$ as the discrete continuity of the slope; the power balance
$r^2 + (n_2/n_1)t^2 = 1$; the self-check with the drop of water; Snell's
window.

---

## W4, Polarisation and Malus's law (`site/lessons/waves/05-polarisation-and-maluss-law/`)

- **Slot:** W4, course lesson 4 of 9.
- **Archetype:** model or simulation.
- **Earlier revisions:** none under the principles; F171 and #349 for
  figures.
- **Central question:** How much light passes a polariser, and why do three
  polarisers pass light where two crossed ones pass none?
- **Answer:** The intensity is the time average of the squared field; for
  linear light behind a polariser at $\theta$ it is $I_0\cos^2\theta$
  (plus $\varepsilon\sin^2\theta$ for a leaky one); unpolarised light loses
  half at the first polariser; a chain of small turns passes
  $\cos^{2N}(\pi/2N) \to 1$; six analysers measure the Stokes parameters of
  any beam; a multi-order wave plate works only near its design wavelength.

### 1. Introduction

No finding that needs action. The two pairs of sunglasses and the third pair
between them are the best opening of the group: a puzzle the lesson
resolves (the chain of polarisers and the self-check return to it). The
second paragraph lists the parts, with the stake ("the program does not use
it"); optional (G6).

### 2. Language

No finding. Plain and exact: "an ideal polariser only removes light. The
order matters". The Limits paragraph "The Malus check is exact by
construction of the measurement" is a hedge with its condition, and it
stays.

### 3. Physical intuition

**Finding 3.1**
- **Weakness:** An element used without its physical idea.
- **Evidence:** "A wave plate with its fast axis along $x$ is
  $\mathrm{diag}(1, e^{i\Gamma})$, which delays the $y$ component by the
  phase $\Gamma$"; "Wave plates and their wavelength": "The phase is a path
  difference divided by the wavelength". Why a plate delays one component
  (a crystal with two refractive indices along two axes, W3's "calcite has
  two indices") is not said; "fast axis" is undefined.
- **Action (A):** One or two sentences: the plate is a birefringent crystal,
  light polarised along one axis meets a smaller index (the fast axis), and
  the difference of the indices times the thickness is the path difference.
- **What stays:** The matrices, the retardance law, the assumption on
  dispersion of the birefringence.
- **Priority:** desirable. **Status:** confirmed.

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC, wording)**
- **Weakness:** The setup in words does not match the formula and the run.
- **Evidence:** "A chain of polarisers": "Crossed polarisers block
  everything. Put $N$ polarisers between them, each turned by $\pi/(2N)$
  from the one before ... the chain passes $\cos^{2N}(\pi/2N)$". With $N$
  polarisers between a crossed pair there are $N+1$ turns of $\pi/(2(N+1))$.
  The formula and `chain_run` count $N$ polarisers after the light's own
  direction, the last at a right angle (the example says so: "passes $N$
  ideal polarisers, the last at a right angle to the light"); "two pass
  0.25" is one polariser between a crossed pair.
- **Action (A):** "Turn the polarisation by a right angle in $N$ equal
  steps, with $N$ polarisers after the first, the last crossed with it".
- **What stays:** $T_N$, its approximation, the table and the claim.
- **Priority:** desirable. **Status:** unconfirmed (to check: the count in
  `chain_run` and the sentence).

**Finding 4.2 (SCIENTIFIC)**
- **Weakness:** A factor that looks wrong.
- **Evidence:** "a cheaper, thicker multi-order plate has
  $\Gamma_0 = 2\pi m + \pi/2$, which is the same phase at $\lambda_0$ and
  changes $m$ times faster with the wavelength." With
  $\Gamma(\lambda) = \Gamma_0\lambda_0/\lambda$, the rate of change scales
  with $\Gamma_0$, so the multi-order plate changes $(2\pi m + \pi/2)/(\pi/2)
  = 4m + 1$ times faster (21 times for the lesson's `ORDER = 5`), not $m$
  times.
- **Action (A):** "$4m + 1$ times faster" (or "about $4m$ times"), after the
  check.
- **What stays:** The formulas, the table, the claim.
- **Priority:** necessary. **Status:** unconfirmed (to check: the
  derivative of $\Gamma(\lambda)$).

**Finding 4.3**
- **Weakness:** Joined equations scroll at phone width (G8).
- **Evidence:** The Stokes definitions (four equations joined by `\quad`,
  502 px in 318 px) and $T_N$ with its approximation (331 px).
- **Action (B):** Two `equation-pair` blocks for the Stokes definitions.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting and drawing code on the page (G4);
  inconsistent treatment of the drawing functions.
- **Evidence:** `malus_run`, `unpolarised_run` (43 lines), `chain_run`,
  `stokes_run`, `wave_plate_run` (40 lines, 24 of them `zip(...)` and table
  call); `draw_malus` (44 lines, 1 070 px), `draw_wave_plate` (47 lines,
  1 141 px) shown whole, while `draw_polariser_chain` is neither shown nor
  linked (Figure 2 has no source).
- **Action (B):** Source links for all three drawing functions (including
  the chain's); exact selections of the runs (the ensemble loop with its
  standard error and the four-standard-error `assert`, the chain loop, the
  two retardance lines of `wave_plate_run`).
- **What stays:** The seven functions of "Code" (`polariser`, `retarder`,
  `field`, `intensity`, `analysers`, `stokes_measured`, `unpolarised`)
  whole: they are the model and the measurement, and short.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. The two-panel Malus figure answers a stated question ("On a
linear scale the two analysers look the same; the leak shows only near the
crossing") with a log panel chosen for it (`crop-W4-phone-13580.png`); the
chain and wave-plate figures are interpreted in their claims. Legends use
code notation (G9).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** No conclusion (G7).
- **Evidence:** The worked examples end on "A multi-order plate works only
  near its design wavelength. The data are simulated, and the check is the
  sine of the retardance." The sunglasses return only in the self-check.
- **Action (A):** A short closing paragraph that answers the opening's
  puzzle (the third pair turns the polarisation in two steps; many steps
  lose almost nothing) and names what real elements limit (the leak, the
  colour).
- **What stays:** The claims, the self-check.
- **Priority:** optional. **Status:** confirmed.

The kinds of result are kept apart honestly: "The Malus check is exact by
construction of the measurement ... it shows that the matrices and the time
average are consistent, not that a real polariser follows the law." The
word "measured" for values computed from the sampled field is defined in the
opening ("which is what a detector measures") and the figures are
`simulated`; no finding.

### 8. Exercises

No finding. Three kinds, each with a use: how wide the dark position is
under a leak (and why it is a poor reference), where Malus's law is
steepest (and why an instrument sets its analyser there), and a half-wave
plate.

### 9. Connections

No finding in the text. W3's last exercise hands over the lake glare, and
W4's opening picks it up ("the glare from a lake disappears"); prerequisites
name W1 and W3. W4 does not hand off to W5, and needs no forced link; W5's
opening misnames its predecessor (group block, context). W3's promise on
calcite is W3's 9.1 and W4's 3.1.

### 10. The rendered page

Balance (measured): 23 259 px, code 40 %, figures 6.1 %. At 375 px two
display equations (4.3) and all five tables scroll (482, 407, 335, 510, 568
px). The 13-row Malus table repeats its first seven rows in reverse
(15 and 165 degrees, 30 and 150, ...) and agrees with the closed form to six
decimals in every cell, which the figure and the claim ("below 1e-12")
already say; with the 13-row wave-plate table it makes about 1 400 px of
numbers on the desktop. The tables are outputs and stay (changing them is
class E); optional: say after the Malus table that the second half mirrors
the first. No further finding.

**Reading pleasure:** inviting: the sunglasses puzzle carries the reader
through the chain of polarisers to the self-check. The long tables and two
1 100 px drawing listings make the second half a slog.

**Keep:** the three pairs of sunglasses; intensity "measured" as the time
average of the real field, with the honest limit that the check is exact by
construction; unpolarised light as an incoherent ensemble with a degree of
polarisation of the order of one over the square root of its size; the
chain of polarisers and the liquid crystal; the zero-order against the
multi-order plate; the self-check on the third polariser placed after the
crossed pair; exercise 1 on the dark position.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 two course orders (header "lesson 7 of 9" for the third lesson; course list against front matter and introduction; labs also swapped) | E | necessary | no |
| Group | G4 drawing listings and table formatting on every page (code 40 to 46 % of the height); `draw_polariser_chain` neither shown nor linked | B | desirable | no |
| Group | G3 stock sentence "The data are simulated, and the check is ..." after 14 claims | A | desirable | no |
| Group | G5 two figures missed by F171 (W2 Fig. 1, W9 Fig. 1), hex colours in W1 `draw_cfl` | D | desirable | no |
| Group | G7 no conclusion before Limits (W2, W9, W3, W4); G6 roadmap second paragraphs (W1, W2) | A | desirable | no |
| Group | G8 `\qquad` pairs scroll at 375 px (W2, W3, W4); G2 listings clipped at 1280 px (site) | B | desirable | no |
| W1 | 6.1 Figure 3 caption "four Courant numbers" and alt "one half" for a figure of five lines from 0.9 | B | necessary | no |
| W1 | 5.1 `solve` shown whole with the unused forcing machinery; 5.2 seven blocks before the convergence result | B | desirable | no |
| W1 | 4.1 the vertical-force step of the string derivation not given its reason | A | desirable | no |
| W1 | 6.2 Figure 3 colour-only encoding | D | desirable | no |
| W2 | 6.1 superposition: "heading for the middle" and "the moment they overlap" for pulses released at rest whose overlap is not drawn | A/B (E for the run) | necessary | **yes**: check `superposition`'s initial velocity and the drawn times |
| W2 | 8.1 exercise 1 solution "a string half as long" (should be twice as long) | A | necessary | **yes**: check the arithmetic |
| W2 | 7.1 Limits "a tenth of a per cent ... not the accuracy of the scheme" against the claim (0.019 %, the scheme's own) | A | desirable | **yes**: check the peak finder's resolution |
| W2 | 4.1 the step from W1's $\lambda$ to $\omega(k)$ not shown; 2.1 "20 km away, in units of the wavelength" | A | desirable | no |
| W9 | 6.1 Figure 1 old form, alt text "nine hundred hertz" for an axis to 800 | D/B | desirable | no |
| W9 | 5.1 two 60-line runs before the first figure, four one-line helpers | B | desirable | no |
| W9 | 7.1 no conclusion returning to the pipe and the siren | A | desirable | no |
| W9 | 8.1 exercise 3 repeats W2's self-check | E | optional | no |
| W3 | 4.1 Maxwell boundary conditions and the sign of the reflected H taken on trust by a learner from strings and sound | A | desirable | no |
| W3 | 5.1 heaviest page (46 % code; first figure at 12 859 px) | B | desirable | no |
| W3 | 9.1 "calcite ... a subject of the next lesson", not kept by W4 | A | desirable | no |
| W3 | 2.1 "never meets the surface more steeply" for angles that are more oblique | A | desirable | **yes** (wording) |
| W3 | G10 a least-time geometry diagram | D | desirable | no |
| W4 | 4.2 multi-order plate "changes $m$ times faster" (by $\Gamma(\lambda)$, $4m + 1$ times) | A | necessary | **yes**: check the derivative |
| W4 | 4.1 "Put $N$ polarisers between them" against the formula and the run ($N$ turns, the last polariser crossed) | A | desirable | **yes** (wording) |
| W4 | 3.1 wave plate without its physical idea (birefringence, fast axis) | A | desirable | no |
| W4 | 5.1 drawing and table code; chain figure with no source | B | desirable | no |

---

# F160 assessment: Waves and optics, part 2 (W5, W6, W7, W8)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was changed.

**Reading order.** By `site/curriculum.yaml` the course reads W1, W2, W3, W4,
**W5** Diffraction and imaging (`waves/06-...`), **W6** Inverse optics
(`waves/07-...`), W9 Sound (`waves/03-...`), **W7** Lycopodium diffraction lab
(`waves/09-...`), **W8** Wave flume lab (`waves/08-...`). The records follow
that order. Neighbours read: W4 (`05-polarisation-and-maluss-law`, before W5),
W9 (`03-sound-and-the-doppler-effect`, after W6 and before W7), and the course
introduction `site/courses/waves/index.qmd` (rendered).

**How the pages were read.** The published pages (built from commit
`094f0c1`) were fetched as HTML and read as rendered text (executed tables,
claim labels, captions, header, data cards, footer). Full-page screenshots were
taken with Playwright (Chromium) at 1280 px and 375 px, plus element
screenshots of every figure at both widths (phone at device scale 2), and read
in clipped parts. A probe measured page height, the height of all code
listings and figures, and every display equation and table that scrolls
sideways at 375 px; a second probe gave the vertical position of every heading,
figure and data card. Sources: each `index.qmd`; the excerpted and drawing
functions in `src/pbc/waves/diffraction.py`, `inverse.py`, `halo.py`,
`water.py`, `src/pbc/waves/experiments/*.py`, `src/pbc/data/reference/lycopodium.py`;
the git history of each lesson and of the W7 experiment module.

**Measured page balance** (desktop, 1280 px; code = height of all `pre`
blocks, which includes the five or six one-line command blocks of "Run this
experiment" and printed exercise outputs):

| Lesson | Page height (desk / phone) | Code blocks / lines | Code share | Figures | Figure share | Scrolls sideways at 375 px |
|---|---|---|---|---|---|---|
| W5 | 26 425 / 32 949 px | 27 / 465 | 45 % | 4 | 7.0 % | 2 tables (395, 366 px in 318) |
| W6 | 21 191 / 27 094 px | 20 / 373 | 46 % | 3 | 5.4 % | 1 equation (449 px); 3 tables (504, 474, 523 px) |
| W7 | 20 896 / 31 319 px | 18 / 92 | 14 % | 4 | 6.3 % | 7 tables, the widest the card's (963 px) and the diameters (751 px) |
| W8 | 27 896 / 37 642 px | 23 / 336 | 33 % | 4 | 7.0 % | 1 equation (325 px); 6 tables, the widest 983 px |

Drawing functions shown whole take 170 lines and about 4 100 px (16 % of the
page) in W5, 104 lines and 2 540 px (12 %) in W6, 100 lines and 2 430 px (9 %)
in W8, and none in W7.

---

## Group and site findings

Known site findings, seen again here (one line each; solved centrally):

- **Header count.** "lesson N of 9" counts the lessons whose front matter
  names the course; here it agrees with the course page (W5 5, W6 6, W7 8,
  W8 9 of 9). No instance that hurts.
- **Previous/Next follow the global path, not the course.** W6 Next is "Wave
  flume lab" (course: Sound, W9); W8 Next is "Lycopodium diffraction lab"
  and W7 Previous is "Wave flume lab", the reverse of the course order (W7
  before W8); W7 Next is "Electric fields, superposition, and the potential".
- **The opening on a phone** starts 2 000 to 2 550 px down (first long
  paragraph at 2 047, 1 996, 2 544 and 2 185 px for W5, W6, W7, W8).
- **Wide tables and listings scroll sideways at 375 px**; every code listing
  of the four pages scrolls. The instances that hide the column a claim reads
  are named in the lessons (W6 10.1, W7 10.1, W8 10.1).
- **Older figures predate the current figure style.** W5's four figures are
  in the F171 figure language. W6 Figures 2 and 3 (`plt.subplots(figsize=(7.2,
  3.0))`, `(6.4, 3.8)`, legend `fontsize=7`), all four W7 figures and all four
  W8 figures (hand-set `figsize`, `fontsize` 6.5 to 9) are not; their legends
  and titles are 5 to 7 px high on a phone (`figs/W8-phone-fig4.png`,
  `figs/W7-phone-fig6.png`).
- **A measured-data lab's data card stands open in full before the first
  observation:** 3 110 px (desk) and 4 578 px (phone) in W7, 2 219 and
  3 718 px in W8.

New group findings:

**G1. A published lab described as planned, with another subject (W5, W6).**
W5 says twice that "a planned measured-data lab of this course" will
"infer a grating from a photograph of its pattern" (opening, `index.qmd`
l. 57; Limits, l. 461), and W6 that "A measured diffraction image takes the
place of the synthetic one in a planned measured-data lab of this course"
(l. 58). The course page shows "9 of 9 lessons are published"; the lab of
light is W7, published 2026-11-13, and it photographs a halo of spores, not a
grating, and fits no image. Recorded in the lesson records as W5 9.1 and
W6 9.1 (class A, necessary, confirmed).

**G2. An exact selection by line numbers drifts when the source changes
(site and process).** W7's `draw_scaling` selection was set by F176
(`lines=[(12, 31), (37, 37), (45, 46), (72, 74)]`); the later rollout of
figure provenance (commit `0cdde75`, #531) inserted `role(...)` lines and
`(line,) =` assignments in the function, and the selection now shows
formatting lines instead of the calculations the sentence before it names
(W7 5.1). Nothing failed. Action (E): a check, or a selection anchored by
content, so that a selection whose lines no longer hold what the page says
fails the build; outside F160.

**G3. Data-card text written for the developer.** The card of W8
(`data/registry/aalborg-submerged-bar.yaml`) says "the source paper, which
this spike did not read" and "the i-VoF and D-SPH input files were read by
F74"; the same phrase "this spike did not read" stands in
`data/registry/npl-onwafer-sparameters.yaml` (another group). A learner meets
"spike" and a feature number as unexplained jargon. Action (A, on the card
text; E if the owner counts card text as part of the registration): "which
was not read for this lesson", "read when the lab was built". Desirable,
confirmed.

**G4. Pointers (not findings by themselves).** W5, W6 and W8 show drawing
functions whole and experiment functions whose second half is the
`experiment.table(...)` call ("table formatting on the page"); W7, revised by
F176, links every drawing function and shows only the analysis. Each lesson's
item 5 decides.

---

## W5, Diffraction and imaging (`site/lessons/waves/06-diffraction-and-imaging/`)

- **Slot:** W5, course lesson 5 of 9.
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** F171 for its four figures
  (figure language). None under the voice and teaching principles (content
  F77).
- **Central question (reader's statement):** Why does light that passes an
  opening spread into a pattern of bright and dark, and what does that
  spreading cost an instrument?
- **Answer (reader's statement):** Every piece of the opening sends a
  wavelet, and their phased sum (in the far field the Fourier transform of
  the aperture) has zeros where pieces cancel in pairs; a round aperture
  images a point as an Airy disc of angular radius 1.22 λ/D, which sets the
  Rayleigh limit of a telescope; a grating separates two lines when mN
  reaches λ/Δλ; and the far-field picture holds when the Fresnel number is
  small, the departure falling as its square.

### 1. Introduction

No finding. Three everyday observations before any method ("Shine a laser
pointer through a narrow slit ... And no telescope, however well made, shows a
star as a point. All three are diffraction"), then one paragraph on how the
lesson answers them, with the honest method statement "No formula of a
pattern is used; the formulas for the zeros and the maxima are compared with
afterwards." Its last sentence is stale (G1, recorded under 9.1).

### 2. Language

No finding. Plain and varied; "It is a convention: the dip between the two
peaks is then about a quarter, which an eye can see" and "The resolving power
grows with the number of lit slits, not with their density" say the point in
one sentence each.

### 3. Physical intuition

No finding. The zeros of one slit are given their reason before the formula
("it vanishes when the slit can be split into pairs of pieces half a
wavelength apart in path"), and "When the far field holds" says why the
departure should fall as the square of the Fresnel number before the example
measures it.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (a short, non-trivial step).
- **Evidence:** "The resolving power of a grating" (l. 163): "separated when
  the maximum of one falls on the first zero beside the maximum of the other,
  which gives λ/Δλ = mN." The two facts needed (width λ/(Nd) of a maximum in
  sin θ, and d sin θ = mλ) are on the page, but not combined.
- **Action (A):** Show the line: a change Δλ moves the order m by mΔλ/d in
  sin θ; setting that equal to the half-width λ/(Nd) gives λ/Δλ = mN.
- **What stays:** The displayed equation and the doublet example.
- **Priority:** desirable. **Status:** unconfirmed.

The other steps are motivated; the J₀ integral of a round aperture is quoted
with its use, which suffices on the main route.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_slits` (51 lines), `draw_airy_rayleigh` (67 lines, of
  which 25 place leader lines for labels), `draw_doublet` (25),
  `draw_fraunhofer_limit` (27), each between its table and its figure
  (screenshot `W5-desk-09`, `W5-desk-10`). Read first: they normalise each
  curve to its peak (stated in every caption) and draw a slope-two reference
  line (labelled "reference, drawn above"); none holds a calculation the page
  needs.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** The four figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed (the listings are on the
  page).

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `slits_run` (46 lines, 14 of them `experiment.table`),
  `spacing_run` (22), `airy_run` (29, 13 of table), `doublet_run` (28, 12),
  `fraunhofer_run` (44, 12); each caption string is repeated by the rendered
  table directly below.
- **Action (B):** Exact selections of the computing lines with the table
  calls behind the link.
- **What stays:** In `slits_run` the search loops, the comment on the
  envelope pulling the maxima, and both `assert`s; in `fraunhofer_run` the
  loop over Fresnel numbers, the fitted order and its `assert`; the module
  regions with the constants; the seven model functions of "Code" and
  `located`, shown whole (they are the method).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. All four are in the figure language, each caption states its
conclusion ("At the Rayleigh separation the dip between the two points is
about a quarter of the peak"), series are told apart by line style as well as
colour, and the dotted closed forms in Figure 1 make the check visible. On a
phone the title "two points" of Figure 2 is crowded by the two direct labels
above the curves (`figs/W5-phone-fig2.png`); readable, not a finding.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Kind of result unclear (what an exact agreement checks).
- **Evidence:** First claim: "The relative difference of the zeros is below
  1e-11". The zeros of a sum of equal pieces of a slit are exactly mλ/a for
  any number of pieces (the geometric series of "Slits and gratings"), so the
  agreement checks the program and the search, not that the sum of pieces
  approaches the continuous aperture. A learner may read 1e-11 as a
  convergence result.
- **Action (A):** One clause after the claim: the agreement is exact by the
  geometric series whatever the number of pieces, so it checks the program
  and the search; the shift of the grating maxima is where the physics of the
  envelope shows.
- **What stays:** The claim, its tolerance, the table.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** No conclusion; the opening is not answered at the end.
- **Evidence:** Last prose before Limits: "A laser and a slit on a desk are
  therefore in the far field only for narrow slits or a distant wall. The
  data are simulated, and the check is the far-field pattern." The opening's
  three observations (the slit, the curtain, the star) are not returned to.
- **Action (A):** A short closing paragraph: the slit's spot widens because a
  narrower aperture has a wider transform; the curtain is a grating; the star
  is an Airy disc 1.22 λ/D wide, the limit no polishing removes; and the far
  field is the condition for all three.
- **What stays:** The Fresnel claim and its numbers.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Exercises of one kind; a statement beyond the evidence.
- **Evidence:** Exercise 2, "The eye. Do the same for the pupil of an eye"
  (l. 533) repeats exercise 1 with another diameter; no exercise touches the
  grating or the Fresnel number. Its solution ends (l. 547) "The spacing of
  the receptors in the retina is matched to this diffraction limit", an
  inference about reality that nothing on the page or in the register
  supports. **SCIENTIFIC** for that sentence.
- **Action (A for the sentence; E for an exercise):** Scope or source the
  retina sentence (check against a reference on foveal cone spacing, or say
  "is close to"); consider, outside F160, replacing exercise 2 by one on the
  grating or the far field.
- **What stays:** Exercises 1 and 3 and their solutions; the numbers of
  exercise 2.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

**Finding 9.1** (instance of G1)
- **Weakness:** Stale reference to a lab that is published and does
  something else.
- **Evidence:** Opening (l. 57): "Gratings return in a planned measured-data
  lab of this course, which is to infer a grating from a photograph of its
  pattern"; Limits (l. 461): "A planned measured-data lab of this course is to
  compare a photographed grating pattern with this model." W7 is published
  and tests the wavelength scaling of a spore halo's rings, with the Airy
  result of this lesson.
- **Action (A):** Name W7 by reference with what it does (the Airy pattern
  of this lesson, carried to a photographed halo of spores); drop the grating
  promise.
- **What stays:** "Nothing here is measured."
- **Priority:** necessary. **Status:** confirmed.

**Finding 9.2**
- **Weakness:** Wrong neighbour named.
- **Evidence:** Opening (l. 53) "as the previous lesson added the waves of two
  sources", and l. 116 "the pattern of two sources of the previous lesson".
  The previous lesson is W4, polarisation, which has no two sources; the two
  sources are W2's (Interference and resonance, a listed prerequisite).
- **Action (A):** "as the interference lesson added ..." in both places.
- **What stays:** Everything else.
- **Priority:** desirable. **Status:** confirmed.

**Finding 9.3**
- **Weakness:** Hand-off that promises more than the next lesson does.
- **Evidence:** Limits, "The criteria are conventions": "A fit of a model to
  a measured image can separate closer points, if the noise allows it: that is
  the subject of the next lesson." W6 fits the width and separation of two
  slits; it never resolves two points closer than Rayleigh's limit.
- **Action (A):** "... can do better than a criterion read by eye; the next
  lesson fits a model to a pattern and asks what it can and cannot tell".
- **What stays:** The limit itself.
- **Priority:** optional. **Status:** unconfirmed.

### 10. The rendered page

No further finding. The order on screen is the order of the argument. Code is
45 % of the height and figures 7 %, the cause being 5.1 and 5.2; at 375 px
two tables scroll slightly (the last column of the slits table half visible),
and no equation scrolls.

**Reading pleasure:** The explanation is a pleasure (the three observations,
the pairs of pieces half a wavelength apart, Rayleigh as a convention); the
worked examples are not, because each result sits behind a 25- to 67-line
listing of table or drawing code.

**Keep:** the three-observation opening; the derivation of the zeros by
pairing pieces; "It is a convention"; the shift of the grating maxima stated
as a real effect a measurement must allow for; the Fresnel example that
measures how far "far" is; the self-check with the pinhole-camera solution;
exercise 3 (a hair by Babinet).

---

## W6, Inverse optics (`site/lessons/waves/07-inverse-optics/`)

- **Slot:** W6, course lesson 6 of 9.
- **Archetype:** model or simulation (inference tested on synthetic data).
- **Earlier revisions under the principles:** none (content F77, polish
  #349).
- **Central question:** Given a recorded diffraction pattern, what can be
  inferred about the aperture, how sure can we be, and what can the pattern
  not tell at all?
- **Answer:** A Poisson-weighted fit of the Fraunhofer model recovers the
  width and separation of two slits with errors that match their scatter over
  1000 data sets (the fringes fix the separation better than the envelope
  fixes the width); but the intensity fixes only a/λ and d/λ, so size and
  wavelength cannot be fitted together, and it cannot tell an aperture from
  its mirror image, because the phase is lost.

### 1. Introduction

No finding. "A laboratory usually needs the opposite" and the three questions
("How wide are the slits ...? How sure can we be? And are there things ...
that the pattern cannot tell at all?") are the lesson's questions; the second
paragraph states the evidence kind at once ("The 'measurement' is synthetic
... so the model is not the generator"). Its last sentence is stale (G1, 9.1).

### 2. Language

No finding. "One fit that lands near the truth shows little" opens the best
section of the page.

### 3. Physical intuition

No finding. Each limit is given its physical reason before its number: the
scaling of all three lengths leaves every μᵢ unchanged; the mirror image gives
the complex conjugate far field; "The fringes fix the separation more
precisely than the envelope fixes the width."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined equations that scroll on a phone.
- **Evidence:** The forward model μ(s) and the definition of sinc joined by
  `\qquad` (l. 90 to 91): 449 px wide in a 318 px column at 375 px.
- **Action (B):** An `equation-pair`, or the definition of sinc in the
  sentence after.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed.

The covariance from the curvature and the degeneracy argument (the λ column
as minus the sum of the a and d columns) are stated with their reasons.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, one of them holding the only
  calculation of a figure.
- **Evidence:** `draw_fit` (41 lines) and `draw_pulls` (29) compute nothing
  the page needs (the residuals are `residuals(...)`, already shown).
  `draw_degeneracy` (34) computes the χ² map that Figure 3 is the only
  display of: the loop over wavelength and separation with `w = width * lam /
  WAVELENGTH` and the amplitude and background held at the fit; the caption
  states the scaled width but not the held amplitude and background.
- **Action (B):** `source_link(..., figure=True)` for `draw_fit` and
  `draw_pulls`; for `draw_degeneracy` an exact selection of the grid loop
  (eight lines) with the rest behind the link, or the two held parameters
  stated in the caption.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `fit_run` (29 lines, 14 of table), `pulls_run` (42, 14),
  `degeneracy_run` (38, 13), `mirror_run` (28, 9).
- **Action (B):** Exact selections of the computing lines.
- **What stays:** The `assert`s of `fit_run` and `pulls_run` with the comment
  on the standard errors of a mean and a spread (the claim's rule); the
  wavelength loop and `assert` of `degeneracy_run`; `double_slit_model`,
  `residuals`, `start` (with its comment on the autocorrelation), `fit`,
  `scaled_jacobian`, `expected_counts`, `model_bias` shown whole.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Broken figure: the plot area is empty.
- **Evidence:** Figure 3 (`figs/W6-desk-fig4.png`, `figs/W6-phone-fig4.png`)
  shows a blank axes box with a separation axis labelled "0.000180" to
  "0.000220" µm, the colour bar and a legend; no false-colour map and no
  dashed line. `draw_degeneracy` plots `seps * 1e6` (µm) but sets
  `ax.set_ylim(seps[0], seps[-1])` in metres
  (`src/pbc/waves/experiments/inverse_optics.py` l. 290). The caption and alt
  text describe "a narrow dark valley" the reader cannot see.
- **Action (D):** Set the limits in µm (same values), check the rendered
  figure, and redraw in the figure language at the same time; record before
  and after.
- **What stays:** The χ² values, the caption's conclusion, the claim.
- **Priority:** necessary. **Status:** confirmed.

Figures 2 and 3 are in the older form (group finding). Figure 1 is in the
figure language and good: residuals below on the same axis.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** No conclusion; the three opening questions are answered in
  three separate claims and never together.
- **Evidence:** Last prose before Limits, after the mirror claim: "In
  principle a fit with a near-field model could use that; in practice so
  small a difference is buried under the noise and under the errors of a real
  setup. The data are simulated, and the check is the symmetry."
- **Action (A):** A closing paragraph that answers the three questions in
  order (the slits, to a fraction of a per cent; errors checked by the pulls;
  never the size without the wavelength, never the side of the wider slit),
  and what a real image would add (Limits).
- **What stays:** All claims and numbers.
- **Priority:** desirable. **Status:** unconfirmed.

The experiments otherwise are a model of the archetype: the generator is not
the model, the procedure is checked over 1000 data sets, and the model's own
bias is measured separately (`model_bias`).

### 8. Exercises

No finding. A narrower window (identifiability), less light (the background,
"Why not by the square root of ten?") and an uncertain wavelength (a
systematic that dominates) test three different central points.

### 9. Connections

**Finding 9.1** (instance of G1)
- **Weakness:** Stale reference to a planned lab.
- **Evidence:** Opening (l. 58): "A measured diffraction image takes the place
  of the synthetic one in a planned measured-data lab of this course." W7 is
  published; it fits no image and says why it cannot ("the record lacks two
  numbers").
- **Action (A):** Name W7 by reference and what it shows: a measured halo
  whose missing calibration leaves only a ratio, the wavelength-size
  degeneracy of this lesson met in a real record.
- **What stays:** The rest of the paragraph.
- **Priority:** necessary. **Status:** confirmed.

What it takes from W5 is named well ("drawn from the exact sum of wavelets of
the previous lesson at a finite distance").

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the column that carries the point, at phone
  width (instance of the site finding).
- **Evidence:** At 375 px the degeneracy table is 523 px in 318: "chi^2",
  the column that shows the fit is equally good at all three wavelengths, is
  off-screen; the fit table (504 px) hides the pull column.
- **Action (C):** Put the ratio and χ² columns first in the degeneracy table
  (or drop the width and separation into a second table), recording the
  executed-output diff.
- **What stays:** All values.
- **Priority:** optional. **Status:** confirmed.

Balance: code 46 % of the height, figures 5.4 % (items 5, 6).

**Reading pleasure:** The question and the limits make this an interesting
page, a real "what can we know" lesson; the empty Figure 3 at the climax and
the long listings between the results lower it.

**Keep:** the three opening questions; the synthetic measurement whose
generator is not the model; the pulls as the test of a procedure; the measured
model bias; the λ-degeneracy shown three ways (Jacobian, refits, map); the
mirror argument and the honest near-field remark; the self-check on a
mistaken laser; exercise 2's "Why not by the square root of ten?".

---

## W7, Lycopodium diffraction lab (`site/lessons/waves/09-lycopodium-diffraction-lab/`)

- **Slot:** W7 ("Experimental: real optical diffraction images"), course
  lesson 8 of 9.
- **Archetype:** measured-data investigation (with a model built first).
- **Earlier revisions under the principles:** F176 (code-selection pilot,
  2026-11-15). Content: #440, #496.
- **Central question:** Can a photographed halo of Lycopodium spores test the
  diffraction of the Airy pattern when the record lacks the distance to the
  screen and the unit of its profiles?
- **Answer:** Only through a ratio that needs no calibration: the dark ring of
  the violet halo lies at 0.642 to 0.685 of the red one over the smoothing
  widths, against 0.640 from the wavelengths, so the rings scale with the
  wavelength to a few per cent; the record gives no diameter, does not settle
  which ring it is, and the violet ring rests on one side of its profile.

### 1. Introduction

No finding. The club moss, the colours, and the corona around the Moon give
the phenomenon in the reader's terms; the second paragraph names what is
measured and by whom and, unusually and well, what the record lacks ("The
answer it can give is narrower than 'the diameter of a spore', and the page
says why").

### 2. Language

**Finding 2.1**
- **Weakness:** Precision that contradicts its hedge; a pointer to the wrong
  table.
- **Evidence:** Assumption "The far field" (l. 74): "With spores of about
  29.91 µm diameter". "The test without a calibration" (l. 383): "the ratio at
  each width, the last column of the table above", while the table directly
  above is the left/right table; the ratio column is in the table before it.
- **Action (A):** "about 30 µm" (as given text) or drop "about"; "the last
  column of the table of the ring radii".
- **What stays:** The executed value elsewhere; both tables.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. Babinet's principle, random phases that make intensities add, and
"A ring of the halo has one value of q whatever the light" give the physical
idea before each equation, and the speckle is named where it shows.

### 4. Mathematics

No finding. The d⁴ weight is derived from the field proportional to the area,
and the cancellation of L, the unit and the diameter in the ratio is shown
(and tested again by the self-check).

### 5. Displayed code

**Finding 5.1** (instance of G2)
- **Weakness:** Selection that no longer shows what the page says it shows;
  selection ends inside a call.
- **Evidence:** The sentence before the listing promises "the radius divided
  by the wavelength, for the profile and for its dark ring; the ratio of the
  two radii at each width; and that ratio minus the prediction". The rendered
  selection (screenshot `W7-desk-09`) shows lines 474 to 493, ending inside
  `ax_fold.plot(` on `smoothed.y[keep],`; then line 499 `role(line,
  smoothed.status)`; lines 507 to 508 (a blank line and `widths =
  np.array(WIDTHS)`); and lines 534 to 536 (`ax_ratio.legend(...)`,
  `tick_params`, `axhline`). The dark-ring line (`radii[w][nominal] / w`,
  l. 500), `ratios = radii[VIOLET] / radii[RED]` (l. 509) and `ratios -
  predicted` (l. 539) are not shown. At F176 the same ranges held exactly
  these lines; commit `0cdde75` (#531) shifted them.
- **Action (B):** Reset the ranges to the lines the sentence names (474 to
  500 or a whole-statement end, 508 to 509, 538 to 539).
- **What stays:** The sentence, the figure, the Source link.
- **Priority:** necessary. **Status:** confirmed.

The rest of the code display works: `halo` and the two analysis functions
`centre` and `dark_ring` are shown whole, every drawing function is a Figure
source link, and the page code share is 14 %.

### 6. Figures

No finding of the lesson's own. All four are in the older form (group
finding): on a phone the legends of Figures 3 and 4 are a few pixels high.
Captions state conclusions, the sensitivity bands are explained as "a
sensitivity of the analysis, not a statistical error", and the prediction
line is labelled "no fit".

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** First observation late; a processed result shown before the
  step that produces it.
- **Evidence:** The halo itself (Figure 3, the two line profiles) appears at
  56 % of the desktop page (y 11 660 of 20 896), after the 3 110 px data card,
  the microscope table and Figure 1, and the model halo (Figure 2). Figure 3
  already carries the dark rings and their bands over the smoothing widths,
  which "The dark ring and how far to trust it" computes afterwards.
- **Action (C):** Move "The two line profiles" to directly after the data
  card, before the microscope, with one sentence on what is visible without a
  model (a saturated centre, one dim ring, smaller for violet); keep the
  forward pointer for the markers, or (D) draw the first view without them.
- **What stays:** The lineage after it (diameters, model, ring analysis,
  ratio), all claims and numbers.
- **Priority:** desirable. **Status:** unconfirmed.

The rest is exemplary for the archetype: "Is that uncertainty honest?" tests
the sensitivity range on the data and finds the violet bias and the missing
right-side dip; the distances "confirm nothing new" is said plainly; the
closing "In plain words" answers the opening.

### 8. Exercises

No finding. Exercise 1 (a calibrated screen, two orders, neither matches the
microscope) tests the central point that the missing calibration decides;
exercise 2 (a green laser) tests the scaling. They differ in kind.

### 9. Connections

No finding. It names what it takes from W5 and how ("the Airy pattern, whose
first dark ring lies at sin θ ≈ 1.22 λ/D. This lab takes that model to a
measurement"). The stale promises of W5 and W6 about this lab are recorded
there (G1). A link to W9, its course predecessor, would be forced.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the claim's columns at phone width
  (instance of the site finding).
- **Evidence:** The microscope table is 751 px in 318 at 375 px; the mean
  diameter and its standard error, which the claim reports, are off-screen.
- **Action (C):** Split it (counts; then mean, error, spread, range).
- **What stays:** All values.
- **Priority:** optional. **Status:** confirmed.

Balance: code 14 %, figures 6.3 %; the data card (15 % of the desktop page,
open) is the largest block (site finding).

**Reading pleasure:** The most inviting page of the four: a beautiful
phenomenon, a record with a missing piece, and a page that reasons openly
about what that piece forbids. The long open card and the late first view of
the halo are what most lower it.

**Keep:** the corona opening; "What the record lacks"; the test without a
calibration as the one test the record allows; "Is that uncertainty honest?"
and the left/right table; "Which dark ring is it?" with its honest verdict;
the distances that "confirm nothing new"; "In plain words"; exercise 1.

---

## W8, Wave flume lab (`site/lessons/waves/08-wave-flume-lab/`)

- **Slot:** W8 ("Experimental: wave flume measurements"), course lesson 9
  of 9.
- **Archetype:** measured-data investigation (with models and modelled
  references). Named in `docs/authoring.md`, "Measured data", as the lab that
  keeps measurement, predictions and solvers apart; not revised under the
  principles.
- **Earlier revisions under the principles:** none (content F74; F174 header).
- **Central question:** Does a regular wave in a real flume travel as the
  linear dispersion relation says, rather than as the dispersion-free wave
  equation, and where does linear theory stop?
- **Answer:** Yes on the flat bed: the phase of the fundamental stays within
  0.08 rad of linear theory over 39 rad, the local wavenumbers before and
  behind the bar agree within two standard uncertainties while the wave
  equation is 7 and 34 away, and the front travels at the group speed; on the
  crest of the bar the wavenumber exceeds the linear one and the second
  harmonic grows to 5.6 mm, a nonlinear effect the model does not contain.

### 1. Introduction

No finding. It starts from what the course has established ("The wave
equation of the first lesson ... sends every wave at the same speed. The second
lesson showed that a grid does not") and turns it into the question ("Water is
dispersive by nature"); the second paragraph says what was measured, where,
and which curves are measurement, prediction, and modelled reference.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence (elided unit and an unexplained referent).
- **Evidence:** After the cluster table (l. 380): "the gravity of the other
  solver changes the wavenumber of the flat bed by -1.6 milliradians per
  metre, a depth wrong by three millimetres by 10.9, and the two solvers'
  bars change the phase ...". "The other solver" (which one, and why does its
  gravity differ?) and the unit of 10.9 are left to guess.
- **Action (A):** Name the solver and its value of g, and repeat the unit
  ("by 10.9 milliradians per metre").
- **What stays:** The three executed values.
- **Priority:** desirable. **Status:** confirmed.

The card's "this spike did not read" and "read by F74" are G3.

### 3. Physical intuition

**Finding 3.1**
- **Weakness:** Equation without its picture.
- **Evidence:** "The dispersion relation": "It follows from the equations of
  an incompressible, irrotational flow with a free surface, linearised in the
  height of the wave." The two limits are explained by the tanh, but not why
  depth matters for a long wave and not a short one.
- **Action (A):** One sentence: the motion under a wave reaches down about a
  wavelength over 2π; a short wave never feels the bed, a long one moves the
  whole column, and the bed slows it.
- **What stays:** The relation and its limits.
- **Priority:** optional. **Status:** unconfirmed.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust, against a stated outcome; joined
  equations.
- **Evidence:** The first outcome is "Derive the phase and the group speed
  ... from the linear dispersion relation"; the page gives c_g = dω/dk =
  (c/2)(1 + 2kh/sinh 2kh) (l. 103) without the differentiation. The display
  joins c and c_g by `\qquad` (325 px in 318 at 375 px).
- **Action (A, B):** Show the two lines (differentiate ω² = gk tanh kh, use
  sech²/tanh = 2/sinh 2kh), and put c and c_g in an `equation-pair`.
- **What stays:** The equations.
- **Priority:** optional. **Status:** confirmed (the missing step and the
  overflow).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, inconsistently.
- **Evidence:** `draw_records` (39 lines) and `draw_phase` (61 lines) are
  shown whole; `draw_arrival` and `draw_waveform`, for Figures 2 and 4, have
  neither a listing nor a source link. Read first: `draw_records` plots the
  band from `series.sigma` (the conversion to a standard uncertainty is
  stated in the prose); `draw_phase` computes the solvers' `wrap(shown -
  measured)`, which the caption states.
- **Action (B):** `source_link(..., figure=True)` under all four figures.
- **What stays:** Figures, captions, the prose on the coverage factor.
- **Priority:** desirable. **Status:** confirmed.

`wavenumber`, `harmonics`, `arrival_time`, `gauge_phases`, `cluster_fit` and
`propagate` show the method and the guards and are well chosen;
`propagation_run` (36 lines) is half orchestration (Series objects, solver
filtering) and could be an exact selection of the two `propagate` calls
(optional, not recorded as a finding).

### 6. Figures

**Finding 6.1**
- **Weakness:** Captions that state content, not the conclusion.
- **Evidence:** Figure 2: "The arrival of the front at every gauge against
  position, with the travel times ... each shifted by its best offset, and the
  residuals below." Figure 3: "... the three solvers' phases minus the
  measured one; and the bed with the gauges." Figures 1 and 4 do state theirs
  ("Only the dispersive prediction keeps the crests in place").
- **Action (B):** Add the conclusion: only the group speed follows the whole
  flume; the measured phase stays on linear dispersion while the wave
  equation drifts away gauge after gauge.
- **What stays:** The descriptions, the claims.
- **Priority:** desirable. **Status:** confirmed.

Figure 4 mixes units with its page (axes and legend in m, "RMS 0.00145 m",
while the table and prose use mm) and its legend reads "measurement
(selected 6 to 11.9967 s)"; with the older form of all four figures this
belongs to their redraw (D, optional; group finding).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A typed value that contradicts the page's own numbers.
- **Evidence:** "A waveform carried along the flume" (l. 472): "The prediction
  without dispersion arrives too early, by a quarter of a period". The page
  gives k = 2.683 and 2.442 rad/m over 1.778 m from gauge 1 to 5, a phase
  difference of about 0.43 rad (the phase table: 0.485 − 0.056 rad at gauge
  5), i.e. about 0.10 s or one fifteenth of the 1.5 s period; the delays
  1036 ms (stated) and about 1139 ms (k d/ω) differ by the same 0.10 s, and
  Figure 4 shows a shift of about 0.1 s (`figs/W8-phone-fig6.png`). A quarter
  period (0.375 s) would give an RMS residual near the amplitude, not
  4.22 mm. The phrase is typed, not executed.
- **Action (E):** Check the shift from the executed phases and replace the
  phrase by an executed value (or "by about a tenth of a second").
- **What stays:** The RMS residuals, the table, the figure.
- **Priority:** necessary. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Direction of the lag stated backwards (claim moved by
  wording).
- **Evidence:** After Figure 3 (l. 323): "The wave equation falls behind gauge
  after gauge". The wave equation's crests run ahead (its phase speed is the
  larger, and the page later says it "arrives too early"); what falls behind
  is its accumulated phase.
- **Action (A):** "The wave equation runs ahead gauge after gauge: its
  difference grows ...".
- **What stays:** The numbers 3.13 and 39.3 rad.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** First observation late.
- **Evidence:** Figure 1, the measured records, appears at 38 % of the
  desktop page (y 10 620 of 27 896; 15 514 of 37 642 on a phone), after the
  theory, the program, the 2 219 px data card, `depth_at`, the window region,
  `arrival_time` and the 39-line `draw_records` listing.
- **Action (C):** Move Figure 1 and its paragraph ("The shape tells the first
  part of the story") to directly after the data card, before the geometry and
  the windows, with a pointer for the shaded window; or (D) a first view of
  the records without the analysis markers.
- **What stays:** The lineage after it; the figure, its caption, the
  paragraph.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise the experiments are well framed: a prediction before each ("The
front of a wave train carries its energy, so it should travel at the group
speed"), the reflection found in a reduced χ² of 5217 and turned into the
choice of uncertainty, the kinds kept apart throughout, and "In plain words"
answers the opening.

### 8. Exercises

No finding. Exercise 1 (a longer wave nearer the long-wave limit) and
exercise 2 (the cycles in the gap) test the dispersion and the cycle
ambiguity; exercise 2 overlaps the self-check but quantifies it (1.38 against
1.26 cycles), which earns its place.

### 9. Connections

No finding. It names what it takes from W1 and W2 and what changes (the grid's
dispersion against water's). Navigation is the site finding.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide tables hide the verdict columns at phone width; a raw
  "nan" in a table.
- **Evidence:** At 375 px the cluster table is 983 px in 318: "measured k",
  the predictions and both "(measured − ...)/error" columns are off-screen,
  and its caption is cut at the right edge (screenshot `W8-phone-18`). The
  phase table is 951 px. The cluster table shows "nan" for the scatter error
  on the crest.
- **Action (C, B):** Split the cluster table (measured k and its two errors;
  then predictions and the two verdicts), recording the executed-output diff;
  show "none (two gauges)" instead of "nan", as the caption says.
- **What stays:** All values.
- **Priority:** desirable. **Status:** confirmed.

Balance: the longest page of the group (27 896 px, 37 642 on a phone); code
33 %, figures 7 %.

**Reading pleasure:** A real experiment read with care, with good surprises
(the front at the group speed, the reflection found in a χ² of 5217); the
long run of theory, code, card and listings before the first sight of a wave
and the dense phone tables are what most lower it.

**Keep:** the opening from the grid's dispersion to water's; the table of the
three speeds that "the measurement can tell apart"; the front at the group
speed; the cycle ambiguity explained and tested (self-check, exercise 2);
the reduced χ² of 5217 read as reflection; the honest crest paragraph; the
solvers kept apart and unranked; "Where linear theory stops"; "In plain
words".

---

## Triage table

| Lesson | Finding | Class | Priority | Status | Scientific |
|---|---|---|---|---|---|
| W5 | 9.1 Stale "planned" grating lab, twice (G1) | A | necessary | confirmed | |
| W5 | 9.2 "the previous lesson" means W2, not W4 | A | desirable | confirmed | |
| W5 | 5.1, 5.2 Four drawing listings (170 lines) and table formatting on the page | B | desirable | confirmed | |
| W5 | 7.2 No conclusion back to the slit, the curtain and the star | A | desirable | unconfirmed | |
| W5 | 8.1 Retina sentence beyond the evidence; exercises 1 and 2 of one kind | A / E | optional | unconfirmed | yes (retina sentence: source or scope) |
| W6 | 6.1 Figure 3 empty: y limits in metres on a µm axis | D | necessary | confirmed | |
| W6 | 9.1 Stale "planned" lab (G1) | A | necessary | confirmed | |
| W6 | 5.1 Drawing listings; the χ² map computed only in `draw_degeneracy` | B | desirable | confirmed | |
| W6 | 7.1 No conclusion answering the three questions | A | desirable | unconfirmed | |
| W7 | 5.1 `draw_scaling` selection drifted: shows formatting, hides the ratio and residual (G2) | B (+E check) | necessary | confirmed | |
| W7 | 7.1 Halo profiles at 56 % of the page, with rings before their analysis | C | desirable | unconfirmed | |
| W7 | 10.1 Microscope table hides mean and error on a phone | C | optional | confirmed | |
| W7 | 2.1 "about 29.91 µm"; "the table above" points to the wrong table | A | optional | confirmed | |
| W8 | 7.1 "by a quarter of a period" contradicts the page (about 0.1 s) | E | necessary | unconfirmed | yes (check against the executed phases) |
| W8 | 7.2 "falls behind" where the wave equation runs ahead | A | desirable | unconfirmed | wording of a direction |
| W8 | 7.3 First observation at 38 % of the page | C | desirable | unconfirmed | |
| W8 | 5.1, 6.1, 10.1 Drawing listings; content-only captions; wide cluster table and "nan" | B / C | desirable | confirmed | |
| Group | G2 Line-number selections drift silently | E | desirable | confirmed | |
| Group | G3 "spike" and "F74" in the data cards | A (E if registry) | desirable | confirmed | |

Recurring patterns: drawing code and table formatting on the page in the
three lessons not revised by F176 (W5, W6, W8); no closing paragraph in the
two simulation lessons (W5, W6), while both labs close well ("In plain
words"); late first observation behind an open data card in both labs;
older figure form in W6, W7, W8.
