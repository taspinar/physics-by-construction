# Batch C4: astrophysics and materials (Issue #794)

What the batch changed in the two courses, with the calculation or the source
of each added step, and every executed output that differs from `main` at
70d2471d. The 16 experiments of the two courses were run on both trees and
their `results.json` and figures compared.

**No number, table cell with a value, or verdict of `main` changes.** The
outputs that differ are four texts of two tables, two new figures, and
pictures drawn again. No published statement was wrong: the rows add steps,
names and pictures. Issue #785 assigns none of its X rows to this batch.

## Added steps

| Row | Old | New | Calculation or source |
|---|---|---|---|
| AST3-4.1 (AST3) | "adding the two gives" A(u) | the area ratio of each image, A± = \|(x±/u)(dx±/du)\| = x±²/(u√(u² + 4)), then the sum | From u = x − 1/x, dx±/du = ±x±/√(u² + 4). The solutions have the sum u and the product −1, so x₊² + x₋² = u² + 2. Held by `test_the_magnification_is_the_ratio_of_the_two_patches` |
| AST5-4.1 (AST5) | the integral with 1/E, without a reason | c dt stretched to c dt/a today, equal to c dz/H | dt = da/(aH) and a = 1/(1 + z), so \|da\|/a² = dz. The lesson's ray integration of c dt/a gives the same distances (table `distance-checks`) |
| AST5-4.2 (AST5) | D_M in one run-on sentence | what D_M is (two points θ apart are D_M θ apart today) and its three cases | Open, flat, closed: sinh, the distance itself, sin. Held against the lesson's code by `test_the_transverse_distance_has_the_three_cases_of_the_page` |
| AST6-4.1 (AST6) | "so the bracket is ..." | the three ratios −ε², −2ε and ¾ε | a² ∝ s^(1/2) and ω ∝ s^(−3/8) of the time s left, with εω = 1/(4s): (a²)¨/a² = −1/(4s²), (a²)˙/a² = −1/(2s), ω˙/ω = 3/(8s). Held by `test_the_three_dropped_ratios_are_those_of_the_page` |
| MAT1-4.1 (MAT1) | "the small-k expansion gives" v_s | the expansion | √(S² − x) ≈ S − x/(2S) with x = (ka)²/(m₁m₂), and m₁m₂S = m₁ + m₂. Held by `test_the_acoustic_branch_starts_at_the_sound_speed_of_the_page` |
| MAT2-4.1 (MAT2) | "in the Heisenberg picture", with T(t) an operator | the rate of an expectation value, d⟨T⟩/dt = (i/ħ)⟨[H, T]⟩ = −(iFa/ħ)⟨T⟩, and the line of the conserved energy | [−Fx, T] = −FaT, because T moves a site by a. Held on a chain of 121 sites, for ⟨T⟩ and for the centre, by `test_the_translation_turns_at_a_constant_rate_and_carries_the_centre` |
| MAT2-5.1 (MAT2) | the dotted parabola without its formula | x = Ft²/(2m*) before `fig-bloch` | uniform acceleration F/m* from rest, the curve the figure draws |
| MAT3-4.1 (MAT3) | why linear elements are exact at the nodes, in one sentence | two facts: reciprocity, u(x_i) = ∫ q g_i dx + F g_i(L), and the piecewise straight g_i | g_i(x) = min(x, x_i)/(EA), which gives the closed form of the lesson. Held by `test_the_work_on_the_response_to_a_unit_force_is_the_displacement` |
| MAT3-7.2 (MAT3) | self-check: where the stress of a hanging rod is largest, which the text says | why only the clamped of two plates is disturbed near its support | Uniform tension needs u_y = −νσ₀y/E at the edge: the rollers leave u_y free, the clamp sets it to zero. The meshes of `fig-plate` agree on the disturbance |
| MAT-G7 (MAT6) | self-check: is the modulus known to one GPa? The X-ray lab's asks the same | the slope of the unloading chord, 142 GPa against 196.3 GPa: the same, smaller or larger if it ends at half the stress? | Larger: from the record 143 GPa down to the first row below zero stress, 162 GPa to half the stress. Held by `test_a_chord_that_ends_earlier_is_steeper` |

No claim (`.claim`) changes its text. One changes its evidence: the claim of
AST6 about the two first corrections now also names `fig-corrections`.

AST1-N1 needs no change of the page. The number stands in the executed table
only (59.4 in the run of this batch, 56.9 on the published page); the prose
states no crossing time, and none as exact.

## Executed outputs that differ

| Lesson | Output | Old | New |
|---|---|---|---|
| MAT4 | table `walk`, two row names | "T1's walk, random directions, fixed time tau"; "T1's prediction a^2 / (2 d tau)" | "walker of the thermodynamics course, fixed time tau"; "prediction of the random-walk law, a^2 / (2 d tau)" |
| MAT4 | captions of the tables `walk` and `arrhenius` | "T1's estimator", "T1's prediction" | "the estimator", "the random-walk law" |
| AST6, MAT1 | `fig-corrections`, `fig-cells` | — | new figures |

## The new figures

- **`fig-corrections`** draws the two arrays of `chirp_check`, the run of the
  table beside it, at twelve moments, over 57/32 and 5/4.
- **`fig-cells`** places the atoms half a cell apart, as the chain does, and
  draws the two springs of the first equation heavier. Its status is
  conceptual, and the text beside it says that it is a sketch.

**AST5 `fig-distances`** shows the same distances divided by cz/H₀. The
Hubble law is the horizontal line at one, so the departures can be read.

## Figures redrawn with the same data

AST8 `fig-light-curve`, `fig-detrending`, `fig-transit-fit`, `fig-mid-times`;
AST9 `fig-curves`, `fig-mass-models`, `fig-degeneracy`; MAT6
`fig-stress-strain`, `fig-elastic-regime`, `fig-unloading`; MAT5
`fig-pattern`, `fig-specimens`. All stand in `DATA_FIGURES`, whose tests hold
the text at 11 CSS px or more at 375 px, one column, contrast 3:1 for every
line, and no label on data.

**Limits that changed**, all of them height kept free for a legend that now
stands below the figure:

| Figure | Old | New |
|---|---|---|
| AST8 `fig-light-curve`, whole sector, top | 48450 | 48250 |
| AST8 `fig-light-curve`, two days, bottom | 47100 | 47300 |
| AST8 `fig-detrending`, folded flux | −700 to 800 | −450 to 450 |
| AST8 `fig-detrending`, one transit, bottom | 46500 | 47250 |
| AST8 `fig-detrending`, normalised, bottom | 0.980 | 0.986 |
| AST8 `fig-transit-fit`, flux, bottom | 0.9805 | 0.987 |
| AST8 `fig-transit-fit`, residual, bottom | −1400 | −650 |
| AST9 `fig-mass-models`, NGC 3198, top | 2.0 times the largest speed | 1.15 times |
| AST9 `fig-degeneracy`, speeds, top | 1.8 times the largest speed | 1.15 times |
| AST9 `fig-degeneracy`, reduced χ² | 0.2 to 3000 | 0.3 to 150 |
| MAT5 `fig-pattern`, intensity | 0.06 times the smallest, 6 times the mark | 0.6 times, 8 times |

`test_the_limits_of_a_data_figure_keep_its_points_in_view` holds that no
point of a series is cut by these limits, apart from the cases it names: four
single cadences of 4,819 above 1.002 in `fig-transit-fit` (cut on `main` as
well), the negative speeds of the gas in `fig-mass-models`, the first rows
below zero stress in `fig-elastic-regime`, and the later part of the lag in
`fig-unloading`, whose title says that the panel shows its first 0.6 %. The
test also reads the data figures of C2 and C3, and names three curves there,
none of them a measurement: the dark rings of the single disk in
`fig-halo-model`, the start of Roshko's fit in `fig-strouhal`, and in
`fig-smith-chart` the grid and, in its enlarged part, the fitted curves, which
the panel above it shows whole.

**Other changes of form.**

- AST9 `fig-curves` stays one figure of five panels, one more than the "about
  four" of `docs/authoring.md`: a second legend and credit line would take
  the lab past its byte limit. The distances left its titles; the table
  `sample` gives them.
- AST9 `fig-degeneracy` puts the residuals of its two fits, which share one
  radius axis, in one panel; the values of χ² left the titles and stand in
  the claim below the figure.
- MAT5 `fig-specimens` has the specimens in rows and a on the horizontal
  axis. Every specimen has a tick and every bottle its name. The row asks for
  the label "specimen (bottle and letter)"; it is "specimen [bottle and
  letter]", because the check of the data figures reads what stands in square
  brackets on each axis.
- MAT5 `fig-pattern` names every fourth reflection and not every third, so
  that the names do not touch.
- The cadences of AST8 `fig-transit-fit` are a darker grey, for contrast 3:1.
  The lines of AST9 and of two MAT5 figures are drawn without antialiasing,
  which saves bytes.

**Exact first, computed second** (BR-V-06): AST6 `fig-waveform`, MAT4
`fig-msd`; the new `fig-corrections` follows it.

AST5 `fig-distances` runs from 0.91 to 12.4 where it ran from 0.07 to 156,
because the distances are now divided by the Hubble law. MAT5 `fig-specimens`
has the same limits with its axes exchanged.

**Words that changed in the redrawn figures** (the units, the signs and the
symbols apart):

| Figure | Old | New |
|---|---|---|
| AST8 `fig-detrending` | "measured flux divided by the parabola"; "measured, quality 0, …"; "measured outside the transits, …" | the same without "measured" |
| AST8 `fig-light-curve` | "PDCSAP flux with the pipeline's one-sigma error" | "with the pipeline's one-sigma error" |
| AST8 `fig-mid-times` | "one standard error" | "1 std. error" |
| AST8 `fig-transit-fit` | "Measured minus model, 6-minute bins", with a legend entry for each star | "bins minus the limb-darkened star (circles), the uniform star (squares)" |
| AST9, all three | "Vobs, measured"; "circular speed" | "measured ± errV"; "speed" |
| AST9 `fig-curves` | "gas, Vgas (SPARC model)"; "stars, Vdisk and Vbul at Y = 1 (SPARC model)" | "gas (SPARC)"; "stars, ϒ = 1 (SPARC)" |
| AST9 `fig-mass-models` | titles "NGC 3198: the stars and gas fall, the curve stays flat", "DDO 154: the gas dominates the baryons"; "measured minus each fit (markers as in the key), bars ± errV" | "NGC 3198"; "DDO 154"; "measured minus fits" |
| AST9 `fig-degeneracy` | "isothermal halo"; "NFW halo"; "halo-dominated disk"; "near-maximum disk"; title "NGC 2403: chi2/dof against Y"; "residual, chi2/dof 10.7" and "12.0" | "core"; "NFW"; "halo-dominated"; "near-maximum"; "the best halo at each ϒ"; "first fit ▲, second fit ○" |
| MAT6 `fig-elastic-regime` | title "Residuals against stress: scatter in the window, then a bend", with a legend entry for each line | "measured minus the fitted line (dots), the lesson's line (crosses)" |
| MAT6 `fig-unloading` | "Inelastic strain of the reversal: its first 0.6 %"; a legend entry for the lag | "The strain by which the measurement lies behind: its first 0.6 %" |
| MAT5 `fig-pattern` | "LaB6, specimen 100a: 24 scan windows, every third hkl named" | "LaB₆, every fourth hkl named" |
| MAT5 `fig-specimens` | "NIST's model, same method"; "displacement s refined by NIST"; "the slope follows the displacement"; "(CIF)" after the refined a | "NIST's model"; "NIST's displacement s"; "slope against displacement"; without "(CIF)" |

**Two exceptions to "the measurement takes the first colour"**, kept because
the colour there follows a series from one figure to the next:

- MAT6 `fig-unloading` draws the measured unloading in the second colour, the
  colour of that part of the test in `fig-stress-strain`, and the elastic line
  in the first.
- AST9 draws the measured speeds in ink in all three figures. The four colours
  name the parts and the models of the galaxy, up to seven curves in a panel.

The markers, the line styles and the legend tell the series apart in both.

**Labels only** (BR-V-02), in every other figure of the two courses: q, 27β,
ω, x, y, t and powers of ten (AST1); δ, e, α, λ/a (AST2); 4m/b, 15π/4, M☉
(AST3); t, x, mγv, mv, β, c (AST10); m/p, 6πm/p, h/m, r = 6m, GM/c² (AST4);
a, z, H₀, Ω_Λ (AST5); h₊, M☉ (AST6); b, 1 − p² (AST7); k, ω, m₁, m₂, √(K/m) (MAT1); E, k, Δ, m*, ħ/t (MAT2); u, σ, ν (MAT3); n, G,
E_f, D, Γ, c_v, nm², cm²/s (MAT4).

**Slot names** (BR-V-03, MAT-G6): "T1's walk" and "T1's prediction" are
"walker of the thermodynamics course" and "random-walk law" (MAT4); "E of the
MAT3 lesson" is "E of the elasticity lesson", also in the figure's provenance
(MAT6).

**Carried over from batch C3** (#793, review 02, S1): the Figure source link
of Q7's `draw_balmer_fits` also stands under its second figure,
`fig-balmer-fits-blue`. No value, claim or figure of Q7 changes.

## Tests

The tests of the four labs read the names of a legend inside a panel only.
With the legend below the figure they would have checked nothing, so they
now read every panel's named series.
`test_excerpt_selections.py` expects `return finish(fig)` as the last line of
the listing of `draw_elastic_regime`, where it expected `return fig`.

## The size of the type on a phone

By the measure of `docs/authoring.md` the smallest text of every redrawn or
new figure is 11.1 CSS px on a 375 px phone. On the rendered page the figure
is 299 px wide and not 306, so the same text stands at about 10.8 px; the
cause is the page's margin, as the record of C1 says.

## The byte limits of the labs' figures

No limit of `tests/support/figure_bounds.py` changed. The totals of a local
build, in bytes:

| Lab | Before | Now | Limit, local and Linux | Room for a larger Linux build |
|---|---|---|---|---|
| `exoplanet_light_curves` | 504,586 | 501,424 | 750,000 | 50% |
| `galaxy_rotation_curves` | 414,612 | 458,520 | 525,000 | 14% |
| `stress_strain_measurements` | 449,752 | 435,025 | 750,000 | 72% |
| `xray_diffraction_lab` | 467,923 | 518,765 | 525,000 local, 750,000 Linux | 45% |

The largest difference between a Linux and a local build seen so far is 17 %,
the usual one 8 to 15 %; CI on the pull request shows whether the galaxies
stay below. If not, the lab needs a smaller figure, not a higher limit.
