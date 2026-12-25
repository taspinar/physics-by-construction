# Batch C1: classical mechanics and thermodynamics (Issue #791)

What the batch changed in the two courses, with the calculation or the source
of each corrected statement and each added step, and every executed output
that differs from `main` at 6ee80d26. The 29 experiments of the two courses
were run on both trees and their `results.json` and figures compared.

**No recorded number, table cell, or verdict of `main` changes.** The outputs
that differ are new, or one table split in two, or pictures.

## Corrected statements and added steps

| Row | Old | New | Calculation or source |
|---|---|---|---|
| X1 (T1) | "A smell crosses a room faster than the air moves", as an example of diffusion | dropped; the ink stays | In three dimensions the mean squared distance is 6Dt. A small molecule in air has D of 1 to 2 × 10⁻⁵ m²/s, so 3 m takes 9/(6D) = 21 to 42 hours: a smell that crosses a room is carried by the air |
| X3 (M16) | "less than a thousandth of the width of a proton" | "a few thousandths of the width of a proton" | Peak strain 1.0 × 10⁻²¹ (Abbott et al. 2016, doi 10.1103/PhysRevLett.116.061102) over 4 km is 4 × 10⁻¹⁸ m; the proton is 2 × 0.841 × 10⁻¹⁵ m wide, a share of 2.4 thousandths. Held by `test_the_change_of_the_arms_is_a_few_thousandths_of_a_proton` |
| X9 (T8), in a claim | "that intercept predicts a correlation of successive steps of +0.40" | "that intercept fixes the covariance of successive steps. Divided by the measured variance of a step it predicts a correlation of +0.40, and divided by the variance that the formula itself gives, from the fitted line, one of +0.56" | With MSD(τ) = 4Dτ + c for two coordinates, successive steps of one coordinate have the covariance −c/4. The variance of a step is MSD(1 frame)/2: measured, or (4Dτ₁ + c)/2 from the line. The measured correlation, +0.14, lies further from the second |
| X12 (M12) | "For weak damping the power falls to half its peak at Ω ≈ ω₀ ± γ", "Δω ≈ 2γ", "the peak frequency divided by its width" | the power peaks exactly at ω₀, and Δω = 2γ for any damping; Q is that frequency divided by that width | A²Ω² ∝ 1/((ω₀² − Ω²)²/Ω² + 4γ²): largest where the first term vanishes, half where it equals 4γ², so \|ω₀² − Ω²\| = 2γΩ and Ω± = √(ω₀² + γ²) ± γ. Held at γ = 1.5 s⁻¹, ω₀ = 2 s⁻¹ by `test_the_power_peaks_at_the_natural_frequency_and_its_width_is_exact` |
| M16-8.1 (M16) | the spread of the table is "the honest size of the uncertainty of this method" | "the more honest size of the uncertainty of this method, and still not a bound: it holds only the choices that were tried" | The new exercise: the band 50 to 350 Hz gives 33.9 solar masses, outside 36.4 to 41.6. "By more than the spread over the analysis choices" now says "of the table". The claim itself keeps its text |
| BR-R2-05 (T11) | thickness t beside the time t; M = ∫ c φφ dA beside the specific heat c | thickness b; M = ∫ m φφ dA with m = ρcb or 1/R_base; ρ and c defined | letters only; every equation has the same terms |
| M10-8.1 (M10) | "is not tested for other systems" | names the cone as a second system that illustrates and does not prove | At a turning point, with v₀ horizontal at s₀: ½v₀² + g s₀ cos α = ½v₀² s₀²/s² + g s cos α; divided by (s₀ − s) this is 2g cos α s² − v₀² s − v₀² s₀ = 0. Root 0.4362 m, simulated 0.4362 m |

The other two exercises and figures use physics the lessons already have:

- **T0-8.1.** One disc in ten starts six times as fast, with the momentum
  removed and the energy of the lesson. The ratio goes from 6.06 to 1.99, the
  one-speed start from 1.05 to 1.98; the final difference 0.01 is within the
  tolerance 0.24.
- **M17-3.1.** The torque in `fig-precession-vectors` is the cross product of
  the axis and the weight, computed and projected. The later L is the first
  one turned 28° about the vertical, so its tip stays on the ring and it keeps
  its tilt and its length; dL is the chord between the two tips, along the
  torque in the limit of a small turn.
- **T5-3.1.** `fig-potential` draws `lennard_jones` and `shifted_force`, the
  functions of the simulation.
- **T11-6.2.** The plan in `fig-package` is `dies()` and `inserts()` at
  their size; the cut is a sketch and says so.
- **M12-6.2.** The phase panel shows the lags the table already had. The
  text beside it: tan δ = 2γΩ/(ω₀² − Ω²) is ±1 at the frequencies of half
  power, where |ω₀² − Ω²| = 2γΩ, so the lag there is π/4 and 3π/4, an eighth
  and three eighths of a turn. Held by
  `test_the_phase_lag_turns_a_quarter_turn_across_the_half_power_width`.

## Changes in the claims and their evidence

- T8, the claim about the correlation of the steps: text as in row X9.
- M7, the claim about the energy drift from twenty steps per contact: the
  text is unchanged; its evidence is `result-steps-per-contact-kept`, the
  table that now holds the drift. The claim about the error keeps
  `result-steps-per-contact`.

## Executed outputs that differ

| Lesson | Output | Old | New |
|---|---|---|---|
| M7 | table `steps-per-contact` | seven columns | the first four: steps, the two velocities, the error |
| M7 | table `steps-per-contact-kept` | — | the steps with the other three columns: drift, band, momentum. All cells as before |
| M10 | table `cone`, numbers `cone-closest`, `cone-predicted` | — | new exercise; 0.4362 and 0.4362 |
| M16 | output `another-band`, number `another-band-mass` | — | new exercise; 33.9 solar masses |
| T0 | table `another-start`, numbers `another-difference`, `another-tolerance` | — | new exercise; 0.01 and 0.24 |
| T8 | number `rho-formula` | — | +0.56 |
| T5, T11, M17 | `fig-potential`, `fig-package`, `fig-precession-vectors` | — | new figures |

## Figures redrawn with the same data

M7 `fig-pair-on-a-spring`, M8 `fig-two-bodies`, M10 `fig-planet-orbit`, M11
`fig-modified-energy-pendulum` (BR-V-05); M12 `fig-resonance-curve` (with the
new panel); T8 `fig-frame`, `fig-tracks`, `fig-msd`, `fig-steps`; M15
`fig-record`, `fig-period-amplitude`, `fig-length`, `fig-damping`; M16
`fig-calibrated-strain`, `fig-spectrogram`, `fig-measured-vs-model`,
`fig-profile` (BR-V-01). The tests of `ROLLOUT_F160_C1` and `DATA_FIGURES`
hold their text at 11 CSS px or more at 375 px and that no label of a data
figure lies on data.

**Limits that changed**, all of them height kept free for a legend that now
stands below the figure:

| Figure | Old | New |
|---|---|---|
| T8 `fig-msd`, upper panel, top | 1.3 | 0.86 |
| T8 `fig-tracks`, upper panel, bottom | 40 px below the corner shown | the corner's edge, 119.5 px |
| M15 `fig-record`, top | 1.45 | 1.1 |
| M15 `fig-period-amplitude`, top | 1.095 | 1.06 |
| M15 `fig-damping`, air, amplitude | 20 to 70 | the extent of the data |

**Exact first, computed second** (BR-V-06): the colours change places in M12
`fig-transient`, T0 `fig-speeds` and `fig-relaxation`, and T1 `fig-msd`.

**Labels only** (BR-V-02): x and y in italics in M7, M8, M10, M13, M14, M17,
T6, T10 and T11; "4 D t" to 4Dt (T1); "N ln 2" (T3); "L = " (T4); "Bi",
"dx", "dt" to Δx, Δt, "degrees C" to °C (T6); "degC", "exp(-z/d)", "lag z/d",
"depth z", "ln A" (T7); "compression ratio r" (T9); "L2 error", "H1 error",
"h" (T10); "h" and a power of ten (T11).

**A model input that stays.** The multimodal-reasoning lesson showed M16's old
`fig-calibrated-strain` to a model in its recorded runs. That drawing now
stands in `pbc.agents.multimodal_lab` (`draw_strain`); every output of that
lesson is byte-identical to `main`'s.

**Kept as they are:** the conceptual diagrams of M7 and M8 follow
`pbc.authoring.diagrams`, whose drawings have no axes; the two colours of the
spheres in M7's collision figures name the spheres. The three data figures of
T7 are not among the rows of this batch and keep their form.

## The size of the type on a phone

By the measure of `docs/authoring.md` (a figure is 306 CSS px wide on a 375 px
phone) the smallest text of every redrawn figure is 11.1 px or more. On the
pages rendered for this batch the figure is 299 px wide, and 293 px on the
capstone page T11, so the same text stands at about 10.8 px and 10.6 px. The
cause is not a figure: the page's side margins are 1.5 em of a body type that
is now 19.1 px, so the column is 318 px and not the 324 px that the measure
was taken at. It holds for every figure of the site and is left to a change of
the shared style or of the measure.

## The byte limits of the labs' figures

`tests/support/figure_bounds.py` holds the limit of each lab, for a local and
a Linux build, in place of a number in each of sixteen tests. No limit
changed (`tests/unit/test_figure_bounds.py`), and no redrawn figure needed
another.
