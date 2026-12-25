# Batch C3: fluid dynamics and quantum physics (Issue #793)

What the batch changed in the two courses, with the calculation or the source
of each corrected statement and each added step, and every executed output
that differs from `main` at 70d2471d. The 18 experiments of the two courses
were run on both trees and their `results.json` and figures compared.

**No physical value, table cell, or verdict of `main` changes.** The outputs
that differ are one column's name, the numbers of one replaced exercise, new
numbers and figures, and pictures drawn again.

## Corrected statements and added steps

| Row | Old | New | Calculation or source |
|---|---|---|---|
| X6 (FL5) | five seconds is "long enough for a wave to cross the lake several times"; "over many crossings" | 1.5 times; "through all of its 697 steps on the finest grid" | One crossing is ∫ dx/√(gh) over the lake's own depth, 3.39 s, so 5 s is 1.47 crossings. Held by `test_the_lake_runs_for_one_and_a_half_crossings_and_many_steps`. The run is unchanged |
| X8 (FL9) | self-check: a budget that closes shows that the scheme is in flux form | the flux form is the premise, the closed budget and the shock speed what follows | The shared fluxes cancel in the sum over the cells; the Lax-Wendroff theorem needs the form, consistency and convergence. The reverse does not hold: an update without the form can keep the total in one run |
| X10 (Q5) | noise gives a pair "that a local model can imitate" | "... imitate at these four settings" | The exercise computes \|S\| at the four standard settings only; for a Werner state a local model for all projective settings is a stricter condition |
| FL1-4.1 (FL1) | the growth factors of the central and Lax-Wendroff schemes only | the line for upwind, \|G\|² = 1 − 2x(C + 2r − C²) + x²((C + 2r)² − C²), and what the long waves ask, C(1 − C) + 2r ≥ 0 | From G = 1 − C(1 − e^(−iθ)) − 2r x: with a = C + 2r, Re G = 1 − a x and Im G = −C sin θ, sin²θ = x(2 − x). Held against the scheme's G to 1e-12 by `test_the_growth_factor_of_upwind_is_the_line_of_the_page` |
| FL2-4.1 (FL2) | the 1/4 stood without a reason | a choice, half of the forward step's 1/2, which leaves room for the advection | The third-order Runge-Kutta polynomial has \|R(z)\| ≤ 1 for real z down to −2.513; with z = −4 × the diffusion number the limit is 0.628. \|R\| ≤ 1 holds on the whole rectangle \|Re z\| ≤ 1, \|Im z\| ≤ 1. Held by `test_the_quarter_leaves_a_margin_to_the_runge_kutta_limit` |
| FL5-4.1 (FL5) | u + 2c keeps its value, not said why | derived from the two equations | With h = c²/g over a flat bed: mass 2c_t + 2u c_x + c u_x = 0, momentum u_t + u u_x + 2c c_x = 0; the sum is (∂_t + (u + c)∂_x)(u + 2c) = 0. The fan has x/t = u − c = 2c_u − 3c. Held on the exact solution by `test_the_two_waves_carry_u_plus_and_minus_2c` |
| FL9-7.2 (FL9) | no question before the table | faster or slower than the Rankine-Hugoniot shock? Answered after it | The step uses the cell's own speed u_j, ahead of the shock the lower of the two; the recorded speed is below the exact one |
| Q4-8.1 (Q4) | exercise 1, a slower beam | a magnet tilted 60° between two along z | cos²(30°) = 3/4 at each, 9/16 = 0.5625 in all. Sampled 0.747, 0.747 and 0.558, standard error 0.0035 |

No claim (`.claim`) changes its text. One changes its evidence: the claim of Q7
about the runs in the residuals of Hδ now names `fig-balmer-fits-blue`, the
figure that shows them.

## Executed outputs that differ

| Lesson | Output | Old | New |
|---|---|---|---|
| Q4 | table `screen`, last column | "predicted" | "predicted fraction within half a deflection"; the cells 0.0 and 0.5 as before |
| Q4 | number `slow-ratio` | 4.0 | gone with its exercise |
| Q4 | numbers `tilted-middle`, `-last`, `-both`, `-predicted`, `-error` | — | 0.747, 0.747, 0.558, 0.5625, 0.0035 |
| FL5 | numbers `lake-crossings`, `lake-steps` | — | 1.5, 697 |
| FL7 | number `keyframes`, the frames shown | — | 0, 6 and 11 |
| FL1, FL2, FL5, FL6 | `fig-front`, `fig-staggered-cell`, `fig-face-reconstruction`, `fig-kernel-neighbours` | — | new figures |
| Q7 | `fig-balmer-fits` | eight panels, four lines | Hα and Hβ; Hγ and Hδ in the new `fig-balmer-fits-blue` |

FL10's table `linear-wave` keeps "first order (FL5)" in its headers: BR-V-03
names the figure's legend only.

## The new figures

- **`fig-front`** draws `front_profile`, the run of the table beside it, at 40
  and 160 cells.
- **`fig-staggered-cell`** places its symbols at `Grid.points`, the grid the
  lesson computes with.
- **`fig-face-reconstruction`** rebuilds the depths over the higher of two
  beds, as the formula above it does; the beds are chosen for sight.
- **`fig-kernel-neighbours`** takes disordered particles of the lesson's own
  start and fills those nearer than 2h; the two forces are equal, opposite,
  and along the line of the pair.

The three sketches have the status conceptual, and the text beside each says
that it is a sketch.

## Figures redrawn with the same data

FL8 `fig-outer-profiles`, `fig-wall-units`, `fig-turbulence-intensity`; FL7
`fig-wake-keyframes`, `fig-vorticity-stencils`, `fig-shedding`,
`fig-strouhal`; FL10 `fig-tsunami-map`, `fig-tsunami-comparison`; Q8 `fig-run`,
`fig-correlators`, `fig-running-s`; Q7 `fig-spectrum`, `fig-balmer-fits` (now
two), `fig-calibration`, `fig-rydberg-law`. All stand in `DATA_FIGURES`, whose
tests hold the text at 11 CSS px or more at 375 px, one column, contrast 3:1
for every line, and no label on data.

**Limits that changed.** All but one are height kept free for a legend that
now stands below the figure. The spectra of FL7 had their axis end below the
highest peak of the spectrum of v, also on `main`; the owner decided on
2026-12-25 that the whole peak shows (Issue #793):

| Figure | Old | New |
|---|---|---|
| FL8 `fig-wall-units`, velocity, top | 40 | 32 |
| FL8 `fig-wall-units`, residual, bottom | −0.6 | −0.3 |
| FL7 `fig-shedding`, velocity, top | 75 | 60 |
| FL7 `fig-shedding`, spectra, top | 0.005 | 0.02 |
| Q7 `fig-balmer-fits`, flux, top | 1.4 times the largest pixel | the extent of the data |
| Q7 `fig-rydberg-law`, offsets, bottom | −34 | −20 |

**Other changes of form.** The hot wire of FL8 is grey and not orange, whose
contrast was 2.3. The contours of the tsunami map and the mean streamlines of
the wake have a casing, so that they stand out from every colour of the field.
The map's contour labels are bare numbers; its title says minutes. In Q8 the
two markers of a setting stand 0.3 apart and not 0.22. The curves with many
points are drawn without antialiasing, which saves a tenth to a third of a file.

**Exact first, computed second** (BR-V-06): FL1 `fig-advected-pulse`, FL9
`fig-conservative-and-not`, FL5 `fig-dam-break`, FL6 `fig-elliptical-drop`, Q4
`fig-angles` and `fig-screen` (the predicted deflection). Q5 keeps one colour
per model, for its curve and its samples.

**One legend below** in FL5 `fig-dam-break` and FL2 `fig-energy-budget`.

**Labels only** (BR-V-02): u, x, y and t in math in FL1 to FL6 and FL9; "U/D"
and "D/U" (FL3); "E / V0", T, R, a (Q2); "x^2 / 2", "sqrt(hbar / m omega)",
"hbar omega", h, n (Q3); "hbar = m = 1", h, k (Q1); "1 / Delta", "rho", "dt",
"exp(-t / T2)" (Q6); "theta" (Q4, Q5); "-cos", E, |S| (Q5); "Psi-", "Psi+",
"alpha", "beta", "1/sqrt(2)" (Q8); "H alpha", "1/4 - 1/n^2", "z(lambda)",
"R_H", "1e-17 erg/s/cm2/A" (Q7). The new "-cos(α − β)" is the prose's.

**Slot names** (BR-V-03): "first order (FL5)" is "first order" (FL10); "Roshko,
stable range (FL3)" is "Roshko, stable" (FL7).

## The size of the type on a phone

By the measure of `docs/authoring.md` the smallest text of every redrawn or
new figure is 11.1 CSS px on a 375 px phone. On the rendered page the figure
is 299 px wide and not 306, so the same text stands at about 10.8 px; the
cause is the page's margin, as the record of C1 says.

## The byte limits of the labs' figures

No limit of `tests/support/figure_bounds.py` changed. The totals of a local
build, in bytes, of 525,000 each:

| Lab | Before | Now | Room for a larger Linux build |
|---|---|---|---|
| `turbulent_boundary_layer_measurements` | 406,367 | 427,056 | 23% |
| `cylinder_wake_piv_lab` | 403,892 | 458,555 | 14% |
| `reconstructing_the_2025_kamchatka_tsunami` | 451,020 | 445,718 | 18% |
| `atomic_spectroscopy` | 390,404 | 458,973 | 14% |

The largest difference between a Linux and a local build seen so far is 17 %,
the usual one 8 to 15 %; CI on the pull request shows whether the two tightest
labs, the wake and the spectroscopy, stay below. If one does not, it needs a
smaller figure, not a higher limit.
