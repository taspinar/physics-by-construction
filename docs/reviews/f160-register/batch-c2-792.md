# Batch C2: waves and optics, electromagnetism (Issue #792)

What the batch changed in the two groups, with the calculation or the source
of each corrected statement and each added step, and every executed output
that differs from `main` at 70d2471d. The experiments of the two groups were
run on both trees and their `results.json` and figures compared.

**No recorded number, table cell, or verdict that stays on a page changes.**
The outputs that differ are new, belong to a replaced exercise, are column
headers, or are pictures.

## Corrected statements

| Row | Old | New | Calculation or source |
|---|---|---|---|
| X2 (W6), in a claim | the pulls of the width and the separation; "the fit is unbiased at that precision and its stated errors match its scatter" | the pulls of all four parameters; that sentence for the width, the separation and the amplitude, and "The pulls of the background have the spread but not the mean: its estimate is too high" | 1000 data sets of the lesson's own fit: mean pulls −0.076, −0.029, −0.014 and, for the background, +2.956, each ± 0.032; spreads 0.957 to 1.000. The bias is derived below |
| X4 (EM4) | "Every wave on the grid travels slower than in nature" | "The pulses simulated here travel slower than in nature", and "The one exact case is a line of one medium at S = 1". The closing paragraph says "The pulses of these runs" | At S = 1 the dispersion relation is sin(ωΔt/2) = sin(kΔx/2), so ω = ck. Run in the new third exercise |
| X5 (EM4) | the interface "lies between nodes by construction" | "lies on a node by construction, which takes the mean of the two permittivities" | `interface_run`: `eps[middle] = 0.5 * (1.0 + N_RIGHT**2)` |
| X11 (EM2) | "electrons from the Sun spiral down the field lines of the Earth" | "electrons, accelerated in the magnetosphere of the Earth, spiral down its magnetic field lines" | NASA, 29 January 2026: "auroral arcs form when electrons, accelerated by electric fields in space, slam into atoms in our atmosphere", energized by waves that travel along the field lines of the Earth (<https://science.nasa.gov/blogs/science-news/2026/01/29/nasa-missions-help-identify-what-powers-auroral-space-battery>, on a study in Nature Communications of 13 January 2026) |
| Y6 (EM1) | level 1 | level 2 | Its prerequisite, Newton's laws, is level 2. The level stands in the front matter; `site/curriculum.yaml` holds none for a lesson and is unchanged |
| W5-4.1 (W5) | the maxima of N slits are "of the width λ/(Nd)" | "each with its first zero λ/(Nd) away in sin θ" | The zero beside a maximum is where Nπd sin θ/λ has grown by π |

**The bias of the background (X2).** The fit takes the variance of a pixel from
the model μ, so a pixel contributes (n − μ)²/μ. Its derivative is
−2(n − μ)/μ − (n − μ)²/μ². At a model μ + δ, averaged over Poisson counts of
the mean μ, the first part is 2δ/μ and the second −1/μ to first order in 1/μ:
the sum vanishes at δ = ½, in every pixel. The background raises every pixel by
the same amount, so it takes the whole shift. Measured: 0.505 ± 0.005 photons.

## Added steps of a derivation

| Row | Step | Check |
|---|---|---|
| W2-4.1 | λ = e^(−iωΔt) in λ + 1/λ = 2 − 4C² sin²(kΔx/2) gives 2 − 4 sin²(ωΔt/2) on the left | the relation the lesson used before |
| W5-4.1 | mΔλ/d = λ/(Nd), so λ/Δλ = mN | the result the lesson had |
| W8-4.1 | 2ω dω/dk = g tanh kh + gkh/cosh² kh; with g tanh kh = ω²/k and sinh kh cosh kh = ½ sinh 2kh this is c_g = (c/2)(1 + 2kh/sinh 2kh) | the formula the lesson had. The bracket is 2 for kh → 0 and 1 for kh → ∞ |
| EM4-4.1 | the wave in the two updates: −sin(ωΔt/2) H₀ = (Δt/μ₀Δx) sin(kΔx/2) E₀, and the same with ε and the fields exchanged; the product is the dispersion relation | the relation the lesson had, held by `test_the_pulse_travels_at_the_group_velocity_of_the_grid` |
| EM5-4.1 | ω² ∓ (R/L)ω − ω₀² = 0, positive roots √(ω₀² + (R/2L)²) ± R/2L | their difference is R/L and their product ω₀², as the lesson had and its search finds |

## New and replaced exercises

- **W2-8.2.** Exercise 3 (the first dark fringe) is replaced: the cells per
  wavelength for a frequency at most one per cent too low. Taylor's third
  powers give ε = q²(1 − C²)/24 with q = 2π/N: 11.1 cells at C = ½ and 12.8
  for C → 0. The search with the full formula finds 12 and 13, and a run of
  the tenth mode counts the same shortfall to 0.01 percentage points.
- **W9-8.1.** Exercise 3 (the pipe plucked in the middle) is replaced: a drive
  of two and four times the length. The envelope sin(δT/2)/δ is T/2 on
  resonance; beside it the beat reaches 1/δ at most, half of T/2 at δ = 4/T, so
  the full width is 4/(πT) in hertz. Measured 13.0, 6.5 and 3.4 Hz against
  12.7, 6.4 and 3.2; heights 1.00, 2.01 and 4.02.
- **EM4-8.1.** `pulse_speed` at S = 1: the deficit is below 10⁻⁷, against 3.7 ×
  10⁻² and 9.3 × 10⁻³ at S = ½. What is left (3.9 × 10⁻⁸ and 1.6 × 10⁻⁸) comes
  from the tail of the pulse that the end of the line cuts off: with the start
  12 instead of 8 wavelengths from the end it is below 10⁻¹⁵.
- **EM6-8.1.** Two elements λ/4 apart, the second fed a quarter of a period
  late: the array factor over its largest value is 1 one way, 1/√2 across, and
  0 the other way.
- **EM7-8.1.** The T network without its inductance on each pad: rms residual
  0.0207, 0.0185 and 0.0217 against 0.0022, 0.0027 and 0.0032. A network of
  resistances behind a delay has the same |S₁₁| at every frequency (computed:
  constant to 2 × 10⁻¹⁸), and the measured one rises.

## New conceptual diagrams

Each is computed from its geometry and has the status `conceptual`:
`fig-string-element` (W1: the pulls are the tangents of a parabola),
`fig-least-time-path` (W3: the crossing point is that of `least_time_path`),
`fig-swept-strip` (EM3), `fig-yee-grid` (EM4), `fig-series-circuit` (EM5).

## Changes in the claims

- W6, the claim about the pulls: text and scope as in row X2.
- EM7, the claim about the reduced chi-square (EM-G10): it starts at the
  sentence "Its reduced chi-square, ...". The words of the page are the same
  but for a dropped "and"; the subject of the sentence now stands inside the claim. The EM9 claims already
  start at sentence boundaries.

## Executed outputs that differ

| Lesson | Output | Old | New |
|---|---|---|---|
| W2 | numbers `first-dark` 0.1002, `dark-value` 0.000 | in the replaced exercise | removed |
| W2 | table `cells-needed`; numbers `needed-half` 12, `needed-smallest` 13, `needed-estimate-half` 11.1, `needed-estimate-limit` 12.8 | none | new |
| W9 | numbers `middle-peaks` 214.4, 643.1, `open-first` 214.4, `second` 428.8, `nearest` 214 | in the replaced exercise | removed |
| W9 | table `longer-drive` | none | new |
| W6 | table `pulls-run` | width, separation | two more rows: amplitude −0.014, 0.032, 1.000, 0.022; background 2.956, 0.032, 0.957, 0.022; caption and first header say "four fitted parameters" and "parameter" |
| W6 | numbers `background-shift` 0.50, `background-pull` 3.0 | none | new |
| EM4 | table `exact-step`, number `exact-step` "below 1e-07" | none | new |
| EM6 | table `one-way-pair` | none | new |
| EM7 | table `without-inductance` | none | new |
| EM9 | table `tracking` | every twelfth update | one more row: 2.9 s, 19.7 degrees, "no", −0.66 dB, 0.0 dB; the caption names it |
| W1, W3, EM3, EM4, EM5 | the five diagrams above | none | new |

The list was checked after review 01 against a comparison of both trees: every
number, table (caption, headers and cells) and text and limit of every figure
of the 18 changed experiments.

**Column headers**, with every cell unchanged:

| Table | Old | New |
|---|---|---|
| W2 `modes-run` | analytic n c / 2L | analytic nc/(2L) |
| W3 `fresnel` | zero of r_p; arctan(n2 / n1) | zero of the p amplitude; arctan(n₂/n₁) |
| W4 `malus-run` | cos^2; cos^2 + leak sin^2 | cos² θ; cos² θ + ε sin² θ |
| W4 `chain-run` | cos^(2N)(pi / 2N) | closed form |
| W5 `slits-run`, `airy-run`, `fraunhofer-run` | sin(theta) found; lambda / D; Fresnel number a^2 / (lambda L) | sin θ found; λ/D; Fresnel number a²/(λL) |
| W6 `degeneracy-run` | chi^2 | χ² |
| W7 `rings` | zero of J1 / pi | zero of J₁, over π |
| W7 `ring-order` (Y5) | empty | source |
| W8 `dispersion-example` | k h; "sqrt(g h)" in the caption | kh; √(gh) |
| EM4 `light-crossing`, `glass` | dt; n1, n2 | Δt; n₁, n₂ |
| EM5 `step-response`, `resonance-curve`, `resonance-measures`, `energy-per-cycle` | alpha / omega_0; omega / omega_0; quantity, / omega_0; 2 pi stored / lost | α/ω₀; ω/ω₀; quantity, over ω₀; 2π stored / lost |
| EM6 `cutoff-convergence` | dx | Δx |
| EM7 `matched-pads` | R_series; R_shunt; \|S11\| of the network | series resistance; shunt resistance; \|S₁₁\| of the network |
| EM7 `fit`, `sensitivity` | R_series; R_shunt; tau | series resistance; shunt resistance; τ |
| EM7 `power-balance` | S21, S11, ^2, -20 log10 | S₂₁, S₁₁, ², −20 log₁₀ |
| EM8 `band-sensitivity` | 1/(2 pi sqrt(LC)) | 1/(2π√(LC)) |

## Figures

**Redrawn in the figure language** (BR-V-01, BR-V-05, WAVES-S10, EM-S10,
EM7-6.1, #790), same series, scales and roles, in one column:

- W7 `fig-profiles`, `fig-diameters`, `fig-halo-model`, `fig-scaling`;
- W8 `fig-records`, `fig-arrival`, `fig-phase`, `fig-waveform` (in mm; W8-6.2);
- EM8 `fig-impedance-fit` (its legend below through `legend_below`),
  `fig-resonance-detail`;
- EM7 `fig-transmission`, `fig-smith-chart` (a second panel enlarges the part
  with the coaxial pads), `fig-wideband`;
- EM1 `fig-dipole-field`, EM2 `fig-gyration`, EM3 `fig-tube`, EM6
  `fig-guide-field` and `fig-dipole-patterns`, EM9 `fig-tracking-sequence` and
  `fig-tracking-history`;
- W6 `fig-pulls` has four panels for four parameters.

**Limits that changed.** All but the phase panel and the pulls are height kept free for a
legend that now stands below the figure:

| Figure | Old | New |
|---|---|---|
| W7 `fig-profiles`, and the upper panel of `fig-scaling`, top | 300 | 270 |
| W6 `fig-pulls`, pulls | −4.4 to 4.4 | −4.55 to 7.55: the pulls of the background lie around 3 |
| W7 `fig-diameters`, top | 0.3 | the extent of the data |
| W7 `fig-halo-model`, top | 10 | 2 |
| W8 `fig-arrival`, upper panel, top; lower panel | 19; −1.6 to 3.2 | the extent of the data |
| W8 `fig-phase`, middle panel | −0.5 to 0.1 | the extent of the data |
| W8 `fig-phase`, upper panel | −π to π | −3.4 to 3.4: the last square, at −3.1, is whole |
| EM8 `fig-impedance-fit`, upper panel, top | five times the peak | the extent of the data |
| EM7 `fig-transmission`, upper panel, bottom | −17.5 | −11.5 |
| EM7 `fig-smith-chart`, bottom | −0.17 | −0.13 |

**Exact first, computed second** (BR-V-06): the colours change places in W1
`fig-pulse-reflections`, W2 `fig-interference` and EM9 `fig-steered-pattern`,
and follow the rule in EM2 `fig-gyration`.

**Labels only** (BR-V-02): C (W1); R_s, R_p (W3); cos² θ, ε, N, the closed form
and its limit for large N (W4); sin θ, λ/D, L, the Fresnel number (W5); sin θ, σ,
d (W6); x and
y (EM2 `fig-drift`); x and y, n, Δx, |E_z| (EM4); V/|Z| (EM5); Δx, f_c, TE₁₀ (EM6).

**Two captions** beside these figures: W2 `fig-interference` calls the line at
two dotted, as it is drawn (it said dashed), and W3 `fig-fresnel` typesets R_s
and R_p.

**The byte limits** of the labs hold without a change of a number
(`tests/support/figure_bounds.py`). The lines of six figures are drawn without
antialiasing (`SMALLER_PNG`), which makes the PNG up to half as large. The
totals on macOS: W7 396,512 of 467,500 bytes, W8 559,803 of 750,000, EM7
389,331 of 525,000, EM8 286,903 of 750,000. With the 17 % that Linux has added
at most, W7 comes to 463,900.

**No recorded model input changes.** No agent lesson shows a figure of these
groups to a model, and no recorded run or fixture was touched.

## The size of the type on a phone

By the measure of `docs/authoring.md` (a figure is 306 CSS px wide on a 375 px
phone) the smallest text of every redrawn or new figure is 11.1 px or more. On the
pages rendered for this batch the figure is 299 px wide, and 293 px on the
capstone page EM9, so the same text stands at 10.9 px and 10.6 px. The cause
is the page's column, as [batch-c1-791.md](batch-c1-791.md) records; it holds
for every figure of the site.

## A second level corrected

EM7 has the defect of Y6 too: the microwave lab was level 2 and needs
"Waveguides and antenna basics", which is level 3. The owner decided on
2026-12-25 that it becomes level 3 (Issue #792).

## Found and not changed

- The captions of some tables write formulas in ASCII ("m lambda / a" in W5).
  They are not labels of a figure or headers, which is what the rows name.
