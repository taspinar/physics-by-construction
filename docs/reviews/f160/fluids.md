# F160 assessment: Fluid dynamics (10 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the two readers' full records.

## 1. Compact triage summary

**After the independent check** (11 checked: 3 confirmed errors, 3 wordings
too wide, 4 unclear explanations, 1 unfounded).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| FL6 | **A code bug**: the grid column of the gradient-error comparison multiplies the relative error by k² where k is right (`particle_based_fluid_simulation.py:121`), so it is 2π too large: the page shows 0.646 / 0.162 / 0.041, a direct centred difference gives 0.100 / 0.026 / 0.0064. The lattice particles are 7 to 8 times less accurate than the grid; the alt text "fall together" is false and the caption "converge like a grid" reads as equal accuracy. The order claim (second order) holds; no test pins the values | confirmed error | **code, executed output, Figure 1**, alt text, caption (claim text no) |
| FL1 | "The largest difference shrinks very slowly": it rises 0.437 → 0.484 towards one half; what shrinks is the width of the smeared region | confirmed error | prose |
| FL5 | "The last metre of the rarefaction is a film thinner than the threshold": the depth one metre behind the tip is 11 mm; only the last 0.30 m is under 1 mm | confirmed error | prose |
| FL6 | Limits: "a grid is far more accurate for the same cost", with no run on the page that compares cost | wording too wide | prose |
| FL2 | Figure 3's caption says "exactly"; the claim says a small relative mismatch | wording too wide | caption |
| FL10 | "Recorded crests lose at most 0.4 min" holds for a 20-minute period; the records suggest 14 to 18 minutes (0.3 to 0.9 min). The conclusion holds | wording too wide | prose, a table caption |
| FL8 | A claim renders as "0.3 to 0.3 percentage points" (0.28 to 0.34 at two decimals) | unclear | a number format, shown inside a claim |
| FL5 | The front error in cells grows with refinement, uncommented | unclear | prose |
| FL10 | The grid share is a lower bound at 21415 too (and likely an underestimate at 21416); the verdict's tolerance was chosen after the runs and the Requirements do not name it. Neither verdict changes | unclear | prose; the Requirements are a registration (the owner's call) |
| FL3 | Strouhal number from two periods | **unfounded**: nine periods give the same 0.174 | none |

**Plain errors and patterns:** FL4 says "the previous lesson" three times
and means FL1; FL2's displayed selection of `draw_energy_budget` ends
inside an open call; table formatting and whole drawing functions in every
lesson except FL2 and FL10 (which are the models for the group); worked
examples that end on a caveat (FL1, FL2, FL3, FL5, FL9); both labs show
the first observation late (FL7 at half the page, FL8 at 62 %); multi-panel
data figures unreadable at 375 px. New diagrams proposed: a cell of the
staggered grid (FL2), the smeared front (FL1).

**Site findings (central):** the course has two orders. The curriculum
has FL1, FL2, FL3, FL4, FL9, FL5; the front matter, the pager and the
introduction's own explanation read FL1, FL4, FL9, FL5, then FL2, FL3.
FL2 names FL9 as a prerequisite, which the curriculum places three lessons
later. Aligning the curriculum with the front-matter order removes every
contradiction at once. The two labs are swapped in the pager.

---

## 2. The independent scientific check

# Fluid dynamics: independent scientific check of the review findings

Second, independent reader. Repository at `094f0c1` (main), read-only. Published
pages fetched with curl on 2026-12-09 (copies `fl1.html`, `fl2.html`, `fl5.html`,
`fl6.html`, `fl8.html`, `fl10.html`, `fl10.txt` in this folder). Scripts in
`scripts/` (each runs in under 6 s with `uv run --locked python`).

Lesson numbering of the readers (from the `slot` front-matter field and content):
FL1 = 01 advection-and-diffusion, FL2 = 05 navier-stokes-fundamentals,
FL3 = 06 vortex-formation, FL5 = 04 shallow-water-equations,
FL6 = 07 particle-based-fluid-simulation, FL8 = 08 turbulent-boundary-layer,
FL10 = 10 Kamchatka tsunami.

Findings covered: every row marked SCIENTIFIC in the two records and their
triage tables (FL1 7.1, FL2 6.1, FL3 7.2, FL3 7.3 not requested and not
assessed here, FL5 7.1, FL5 7.2, FL6 6.1, FL6 7.2, FL10 7.2, FL10 8.1) plus FL8
7.2 and FL10 7.1 as requested. FL3 7.3 (SCIENTIFIC wording in part 1) was not
in the brief; it is listed at the end as not checked.

## Summary

| Finding | Classification | Affected | Changes claim/equation/value/output/code | Confidence |
|---|---|---|---|---|
| FL6 6.1 grid column k² for k | **confirmed error** | code (`gradient_errors`), executed table column, Figure 1 (series and reference line), alt text, caption | yes: code, executed output, figure; claim text no | high |
| FL6 7.2 "grid far more accurate for the same cost" | **wording too wide** | Limits prose | no (prose only) | high |
| FL1 7.1 "largest difference ... shrinks very slowly" | **confirmed error** | prose after the front table | no | high |
| FL2 6.1 caption "exactly" | **wording too wide** | Figure 3 caption (`fig-cap`) | no | high |
| FL3 7.2 Strouhal from 2 periods | **unfounded review finding** (value), weak periodicity check noted | none needed; optional method sentence | no | high |
| FL5 7.1 "the last metre ... thinner than the threshold" | **confirmed error** | prose after the dry-run table | no | high |
| FL5 7.2 front error in cells grows | **unclear explanation** | prose "within a fraction of a cell" | no | high |
| FL8 7.2 "0.3 to 0.3 percentage points" | **unclear explanation** (precision of a range) | rendered claim span (via format of `ti-gap-low/high`) | yes: code (format string) and executed output inside a claim span; template text of the claim no | high |
| FL10 8.1 "lose at most 0.4 min" | **wording too wide** | exercise solution prose (and table caption) | yes if fixed with a new inline number (executed output/code); no if reworded only | medium-high |
| FL10 7.2 lower bound only for the crest | **unclear explanation** (caveat scoped too narrowly) | prose after the uncertainty table | no | high |
| FL10 7.1 verdict uses the model's spread | **unclear explanation** (procedure, not physics) | Requirements / verdict wording | no (unless the owner changes the claim's scope) | medium |

---

## FL6 6.1 — grid error column of the gradient comparison (most important)

**Source.** `src/pbc/fluids/experiments/particle_based_fluid_simulation.py:95-122`,
shown on the page via `excerpt(experiment.gradient_errors)` (index.qmd:238):

```python
# The central difference of sin(k x) has the relative error 1 - sin(k dx) / (k dx).
central = k**2 * (1.0 - np.sin(k * spacing) / (k * spacing))
```

**Derivation.** For f(x) = sin(kx), the centred difference with spacing d is

  [f(x+d) − f(x−d)]/(2d) = [2 cos(kx) sin(kd)]/(2d) = k cos(kx) · sin(kd)/(kd).

So the error is D − f' = −k cos(kx) [1 − sinc(kd)], with sinc(z) = sin z / z.
The relative error (normalised by the local derivative k cos kx) is
1 − sinc(kd) — the code comment is right. The largest absolute error is
k [1 − sinc(kd)] (1/m). For f = sin(kx) cos(ky), ∂f/∂x = k cos kx cos ky and the
x-difference gives the same factor: error = −k cos kx cos ky [1 − sinc(kd)],
largest k [1 − sinc(kd)] at x = y = 1/2, which lies in the "middle" region
(0.3, 0.7)²; the y-component's largest error in that region is smaller
(sin(2π·0.3) = 0.95).

The code multiplies the dimensionless relative error by **k²**, which has
units 1/m², not by k (1/m). The table's unit "1/m", the caption ("whose
largest value is k"), and the particle columns (which are
`max |estimate − exact|` in 1/m, `np.max(np.abs(...)[middle])`, i.e. the
largest component error) all imply the absolute error k [1 − sinc]. The code's
value is k times too large (k = 2π m⁻¹, so a factor 2π numerically), and is not
even dimensionally an error of the gradient.

**Numbers** (`scripts/fl6_grad.py`; the particle columns reproduce the page exactly):

| spacing | 1 − sinc | code k²(1−sinc) = page | k(1−sinc) | central difference measured on the same lattice points, middle, max component | lattice particles (page) | lattice / true grid |
|---|---|---|---|---|---|---|
| 0.0500 | 0.01637 | 0.646 | 0.103 | 0.1003 | 0.732 | 7.3 |
| 0.0250 | 0.00411 | 0.162 | 0.0258 | 0.0256 | 0.199 | 7.7 |
| 0.0125 | 0.00103 | 0.041 | 0.0065 | 0.0064 | 0.055 | 8.5 |

(The measured value is slightly below k(1−sinc) because the cell-centred
lattice has no point exactly at x = y = 1/2.) The reader's 0.100 / 0.026 /
0.0064 are confirmed.

**What is wrong:** the code (one factor k too many), and therefore the
executed table column, the plotted "grid, central difference" series, and the
reference-slope line, which is anchored at `found["central"][0]`
(`reference_slope(ax, h, found["central"][0], 2)`). The label and the comment
are right; the reader is right.

**Consequences on the page** (`site/lessons/fluids/07-particle-based-fluid-simulation/index.qmd`):
- Claim span l. 247-252 "On a lattice the particle estimate of the gradient
  converges at second order, like the central difference of a grid": still
  true (both columns fall at order ≈ 2; lattice fitted order 1.9 unchanged).
  The claim text need not change; its evidence table changes.
- Alt text l. 263 "The grid's central difference and the particles on a
  lattice fall together": false after the fix — the lattice lies 7-8× (almost a
  decade on the log axis) above the grid, parallel to it.
- Caption l. 262 "On a lattice, particles converge like a grid": true for the
  order, reads as equal accuracy; needs "at the same order as a grid, about
  seven times less accurate".
- Limits l. 376-378 (FL6 7.2) currently stands in tension with the (wrong)
  figure; after the fix the table would support "more accurate" for this one
  derivative.

**Tests.** `tests/unit/test_particle_based_fluid_simulation_experiment.py:25-33`
asserts only that `central` decreases (`central == sorted(central, reverse=True)`)
and the lattice order; it pins no grid value and does not compare grid with
lattice. `assert_the_page_and_the_results_agree` compares the page with a
fresh run, so it follows the fix. No test pins 0.646.

**Smallest correct fix (not made):** `central = k * (1.0 - np.sin(k * spacing) / (k * spacing))`;
re-render; change the alt text to say the lattice line runs parallel to the
grid's, about seven times higher, and the caption to "particles converge at
the order of a grid, at about seven times its error". Optionally add a test
that the grid column equals k(1 − sinc(kd)) to a few per cent of a direct
centred difference.

**Changes:** code yes, executed output (table column, figure) yes, alt text and
caption yes, claim span text no, equation no.

**Confidence:** high. The derivation is elementary and the direct computation
on the same points agrees with k(1 − sinc) to 3 %. Remaining uncertainty: none
on the arithmetic; the wording of the new caption is an editorial choice.

## FL6 7.2 — "a grid is far more accurate for the same cost"

**Text** (index.qmd:375-379): "The comparison with a grid is for one
derivative, not for a flow; on the shear layers and the wake of the previous
lessons a grid is far more accurate for the same cost, and a particle method
earns its place where surfaces fold and tear."

**Check.** No run on the page computes a shear layer or wake with particles, nor
any cost. The statement is a reasonable expectation and matches the SPH
literature (slow, neighbour-number-limited convergence of SPH for smooth flows),
but it is asserted as a result. Currently the page's own (wrong) Figure 1 even
shows grid and lattice equal. After the FL6 6.1 fix, the page would support a
narrower statement: for this derivative at the same spacing the grid is 7-8×
more accurate, and the particle sum touches about 50 neighbours (kernel reach
2h = 4 spacings, π·4² ≈ 50) against two for the centred difference — so for
one derivative "far more accurate for the same cost" would then be justified
by the page; for "the shear layers and the wake" it remains an expectation.

**Classification:** wording too wide. **Affected:** Limits prose only.
**Fix:** "For this derivative the grid is about seven times more accurate at
the same spacing, with far fewer neighbours; for smooth flows such as the shear
layers and the wake of the previous lessons a grid is expected to stay ahead
(not computed here) ..." — depends on the FL6 6.1 fix. **Changes:** no claim,
value, output, or code. **Confidence:** high.

## FL1 7.1 — "the largest difference from the sharp front shrinks very slowly"

**Text** (`01-advection-and-diffusion/index.qmd:357-362`): "the width of the
smeared front, √(ν_num t), falls only as the square root of the cell width, so
the largest difference from the sharp front shrinks very slowly, and at the
front itself never."

**Rendered table:** 0.437, 0.456, 0.469, 0.478, 0.484 for 40…640 cells.

**Derivation.** The front at x_f = 0.75 m is a cell edge for every grid
(0.75 n is an integer), so the nearest centres are at ±dx/2. The upwind profile
is close to ½ erfc((x − x_f)/(2√(ν t))) with ν = a dx (1 − C)/2 = dx/4
(a = 1 m/s, C = 0.5, `advection.py:120`), t = 0.5 s. The largest difference
from the sharp front is at the cell centre just behind (or ahead of) the front:
½ erfc(z), z = (dx/2)/(2√(dx/8)) = 0.707 √dx. For dx = 1/40: z = 0.112,
½ erfc = 0.437; for dx = 1/640: z = 0.028, 0.484 — the table exactly. As dx → 0,
the value → ½ − z/√π = ½ − 0.40 √dx: it **rises** towards one half.

What shrinks as √dx is the width of the smeared region (and with it an L1
norm of the error); the max norm does not shrink at all. The sentence is wrong
about the quantity the table shows. The claim span (l. 351-356, "nearly half
its height at every resolution") is right.

**Classification:** confirmed error (prose contradicts the table it
interprets). **Affected:** prose only; no test pins the sentence.
**Fix:** "so the largest difference from the sharp front does not shrink: it
tends to one half, because the cell centres next to the front sample the
smeared front ever closer to its middle; what shrinks, as the square root of
the cell width, is the width of the region where it is large." **Changes:** no.
**Confidence:** high.

## FL2 6.1 — Figure 3 caption "exactly"

**Text** (`05-navier-stokes-fundamentals/index.qmd:471`): fig-cap "The energy
that viscosity removes is exactly the energy the flow loses: the two curves
coincide, and their difference stays far below the energy itself." Claim span
l. 446-450: "to a small relative mismatch"; text l. 452-456 and the rendered
page: lost 1.6328, dissipated 1.6328, "differ by a relative 6e-08, which is the
error of the time stepping and of the trapezoidal sum".

**Check.** In the semi-discrete system the loss equals the discrete dissipation
exactly (l. 420 says so for the equations); the computed run does not — the
page itself gives 6e-8 of the loss (≈ 6e-8 × 0.13 ≈ 8e-9 of the starting
energy, matching the lower panel's "one in a billion" scale). The caption's
"exactly" contradicts its own second clause and the claim.

**Classification:** wording too wide. **Affected:** fig-cap only (not the
claim, not l. 420). **Fix:** "matches the energy the flow loses to within the
error of the time stepping". **Changes:** no. **Confidence:** high.

## FL3 7.2 — Strouhal number and periodicity from two periods

**Text** (`06-vortex-formation.../index.qmd:294-301`): "a Strouhal number of
0.174, measured over 2 full periods". Code
`vortex_formation_and_flow_around_obstacles.py:166-181`: window
`WINDOW = 20` D/U at the end of `DURATION = 50`; `periods = np.diff(crossings)`
(two values); periodicity `np.ptp(periods) < 0.01 * periods.mean()`; saturation
from the peak-to-peak swing in the two 10 D/U halves (each ≈ 1.7 periods,
enough for a peak-to-peak).

**Computation** (`scripts/fl3_wake.py`, the same `cylinder_wake(100, 10, 12)`,
run to 110 D/U, 4.8 s):

| window (D/U) | St | periods | spread of periods (D/U) |
|---|---|---|---|
| 30-50 (the page's) | 0.17391 | 2 | 0.010 |
| 50-70 | 0.17428 | 3 | 0.002 |
| 70-90 | 0.17431 | 2 | 0.000 |
| 50-110 | 0.17430 | 9 | 0.002 |

The page's value 0.174 is reproduced, and with nine periods it is 0.1743 —
still 0.174 to three digits; the excess over Roshko's fit (0.1671) is 4.1 %
against 4.3 %, both rendered "4". The swing is 1.162 against 1.166 U later, so
saturation holds to 0.3 %. The two-period window costs 0.2 % in the frequency,
below the last digit. The finding's concern (number and claim may change) is
not borne out. A valid side remark remains: a periodicity test on two period
values (one difference) is weak, and the run is still settling slightly in the
window (spread 0.010 D/U vs 0.002 later); the dominant uncertainty is the
model's (10 cells per diameter, blockage 1/12), which the page states.

**Classification:** unfounded review finding (the value and claim are robust to
a longer window; the stated "2 full periods" is accurate and transparent).
**Optional** improvement: a longer run (e.g. 80 D/U, window 40) for a stronger
periodicity check — would change executed output (`periods`), not the value.
**Changes:** none required. **Confidence:** high (same code, same grid).

## FL5 7.1 — "the last metre of the rarefaction is a film thinner than the threshold"

**Text** (`04-shallow-water-equations/index.qmd:331-336`): "The wet front, the
last cell deeper than a millimetre, lags behind the exact front: near the tip
the exact depth falls as the square of the distance to it, so the last metre of
the rarefaction is a film thinner than the threshold ..."

**Derivation.** Ritter's dry-bed solution: for −c₀t < x < 2c₀t,
h = (2c₀ − x/t)²/(9g), c₀ = √(g h₀). With h₀ = 1 m, t = 1 s the tip is at
2c₀ = 6.264 m. At distance s behind the tip, h = s²/(9g) = s²/88.3 m.
h(1 m) = 11.3 mm; h < 1 mm only for s < √(9g × 0.001) = 0.297 m.

**Computation** (`scripts/fl5_dry.py`, the module's `dam_break(1.0, 0.0).depth`):
depth 1 m behind the tip 11.33 mm, 0.5 m 2.83 mm, 0.3 m 1.02 mm; exact last
point deeper than 1 mm at 5.967 m, 0.297 m behind the tip.

Rendered dry-run column "last cell deeper than a millimetre": 4.850, 5.075,
5.312, 5.506 m. Lag behind the exact tip: 1.41, 1.19, 0.95, 0.76 m; of which
0.30 m is the threshold's by definition; lag behind the exact 1-mm point: 1.12,
0.89, 0.66, 0.46 m — the scheme's part, which dominates.

**Classification:** confirmed error (a stated length the exact solution gives
as 0.30 m, not 1 m). The quadratic fall-off is right. **Affected:** prose only;
`tests/unit/test_shallow_water_equations_experiment.py:72` checks the table,
not the sentence. **Fix:** "so the last 0.3 m of the rarefaction is a film
thinner than the threshold, and a first-order scheme spreads the thin water
behind it over many cells" (optionally: "the rest of the lag, 1.1 m down to
0.5 m, is the scheme's"). **Changes:** no. **Confidence:** high.

## FL5 7.2 — front error in cells grows with refinement

**Text** l. 281: "The front is captured within a fraction of a cell". Claim
l. 275-279: "within one cell of the exact front on every grid". Rendered:
front error 0.03, 0.09, 0.20, 0.26, 0.35 cells.

**Computation** (`scripts/fl5_front.py`, same `dam_profile`, extended):

| cells | front error | in cells |
|---|---|---|
| 100 | −5.6 mm | 0.03 |
| 200 | −9.2 mm | 0.09 |
| 400 | −9.8 mm | 0.20 |
| 800 | −6.4 mm | 0.26 |
| 1600 | −4.3 mm | 0.35 |
| 3200 | −2.9 mm | 0.46 |
| 6400 | −1.6 mm | 0.51 |

The front always lags, and its error in metres converges at order ≈ 0.6-0.85
(slower than the cell shrinks), in line with the depth error's order "a little
below one": the front's position is set by conservation, so the rarefaction
corners' error carries into it. In cells the error grows; it stays below one
cell for the claim's grids and beyond (0.51 at 6400 cells; a crude
extrapolation puts one cell near 10⁴-2·10⁴ cells). The claim is true within
its scope; the prose is literally true but hides the trend and invites the
reading that the front converges at first order.

**Classification:** unclear explanation. **Fix:** one clause, e.g. "within a
fraction of a cell, a fraction that grows slowly with refinement: the front
lags by 4 to 10 mm, and that lag shrinks more slowly than the cell".
**Changes:** no. **Confidence:** high.

## FL8 7.2 — "0.3 to 0.3 percentage points"

**Source.** Claim span `08-turbulent-boundary-layer-measurements/index.qmd:546-554`
with `result["ti-gap-low"]`, `result["ti-gap-high"]`; code
`turbulent_boundary_layer_measurements.py:925-927`, format `".1f"`. Rendered:
"exceeds that of the hot wire by 0.3 to 0.3 percentage points at each height".

**Check from the rendered intensity table:** TU Delft mean − hot-wire mean =
7.685 − 7.403 = 0.28 (0.1 δ99), 6.690 − 6.370 = 0.32 (0.3 δ99),
5.788 − 5.447 = 0.34 (0.5 δ99); relative 0.34/5.45 = 6.3 % → "at most 6" is
right. The statement is true at one decimal, but a range with equal ends reads
as an error and hides that the gap grows with height.

**Classification:** unclear explanation (precision of an executed range).
**Fix:** format `".2f"` for both numbers → "0.28 to 0.34 percentage points".
**Changes:** code (format string) and the executed output inside a claim span;
the claim's template text and scope no. `tests/.../test_turbulent_boundary_layer_measurements_experiment.py:269`
pins only `ti-gap-relative` ≤ 6, unaffected. **Confidence:** high.

## FL10 8.1 — "Waves of the long periods of the recorded crests lose at most 0.4 min"

**Source.** Exercise solution `10-reconstructing.../index.qmd:668-673`;
`dispersion()` (`reconstructing_the_2025_kamchatka_tsunami.py:916-957`):
`dispersion-long` = the largest delay of the **20-minute** row (0.2 min at
21416, 0.4 at 21415). The page never states the period of the recorded crests.
Rendered table: 10 min → 1.0 and 1.8 min; 20 min → 0.2 and 0.4 min.

**Records** (`scripts/fl10_period.py`, the committed NCEI series in the
Requirements windows):
- 21416: half-crest to crest 2.3 min (T ≈ 14 min for a sine), crest to trough
  8.0 min (T ≈ 16), positive half-wave 27.1 → 36.1 min (T ≈ 18).
- 21415: half-crest to crest 2.6 min (T ≈ 16); the leading wave sits on a broad
  base (crest to trough 18 min), so its "period" is ill defined.
Rough crest periods of 14-18 min, not 20.

**Delays at intermediate periods** (`scripts/fl10_disp.py`, the module's
`wavenumber`, station depths 5788 m and 4720 m, observed travel 29.8 and 66.5 min):

| T (min) | 21416 | 21415 |
|---|---|---|
| 14 | 0.50 | 0.90 |
| 16 | 0.38 | 0.69 |
| 18 | 0.30 | 0.54 |
| 20 | 0.24 | 0.44 |

For the crest periods the records suggest, the delay is up to ≈ 0.5-0.9 min,
not "at most 0.4". The conclusion "less than the model's other uncertainties"
(spreads 2.6 min) still holds, even for 10-minute waves (1.8 min). The table
caption "little for the long periods of the records" carries the same
unsupported identification.

**Classification:** wording too wide (an upper bound stated for "the recorded
crests" that holds only for 20-minute waves). **Fix:** either "Waves of
twenty minutes' period lose at most 0.4 min, and of ten minutes at most
1.8 min, both less than the model's other uncertainties" (needs an executed
number for the 10-minute row: code and output change, prose not a claim span),
or state the recorded crest period from the records with its method and quote
the matching delay. **Changes:** yes if a new inline number is added (code,
executed output); no if worded for the 20-minute row only. No claim span or
test (`dispersion-long` is not pinned in tests). **Confidence:** medium-high;
the crest-period estimate is rough (1-minute samples, non-sinusoidal wave), but
every reading gives < 20 min.

## FL10 7.2 — grid share as a lower bound for the arrival at 21415 too

**Text** (index.qmd:536-539): "the grid's share is a lower bound for the
crest, whose changes do not shrink". Rendered grid study: arrival changes at
21415 +2.10 then +1.91 min (ratio 0.91); at 21416 +2.08, +0.97, +0.72 (ratios
0.47, 0.74).

**Check.** Using the last change as the grid's remaining error assumes the
changes fall at least geometrically with ratio ≤ ½. With ratio r the remaining
change is about Δ·r/(1 − r): at 21415, 1.91 × 0.91/0.09 ≈ 19 min (no
meaningful bound — not converging); at 21416, 0.72 × 0.74/0.26 ≈ 2 min, three
times the 0.72 used. So the last refinement understates the grid error of the
arrival at 21415 (the reader's point) and, to a lesser degree, at 21416 (not
noted by the reader). The verdict for 21415 ("gap is not established") already
draws the right conclusion; the 21416 verdict ("agrees within 2.6 min") is
dominated by the source timing (2.41 min) and would still hold with a ≈ 2 min
grid share (√(2.41² + 2² + 0.5²) ≈ 3.2 min against a 1.5 min gap).

**Classification:** unclear explanation (a caveat scoped too narrowly; no
conclusion changes). **Fix:** "the grid's share is a lower bound for the crest,
whose changes do not shrink, and for the arrival at 21415, whose last two
changes are nearly equal; at 21416 it is likely an underestimate too".
**Changes:** no. **Confidence:** high on the arithmetic; the geometric
extrapolation is itself a heuristic with three grids.

## FL10 7.1 — verdict uses the model's spread, not named in the Requirements

**Text.** Requirements (l. 84-107): "the measure of agreement is fixed before
any model is run" — metric (arrival, crest, residual) and noise floor. Verdict
(l. 541-556): "agrees with the record within the spread of the model, 2.6
min"; the claim's scope names "the spreads of the uncertainty table as the
model's uncertainty".

**Check.** Judging a model–data difference against the combined model and data
uncertainty is the standard validation practice (comparison error against a
validation uncertainty), so the criterion is sound physics. The issue is
procedural: the tolerance for "agrees" was not among the registered items, and
the opening sentence suggests everything used in the verdict was fixed in
advance. The claim's scope discloses the criterion. The noise floor (the only
registered tolerance) would make every model–record difference significant —
which the page also says.

**Classification:** unclear explanation (registration completeness; not a
scientific error). **Fix:** one sentence in the verdict or after the
uncertainty table: "The Requirements fix the metric, not a tolerance; the
spread of the model is used as one here, chosen after the runs." Changing the
Requirements themselves would rewrite a registration and is the owner's
decision. **Changes:** no. **Confidence:** medium (depends on how the owner
reads "measure of agreement": metric only, or metric plus tolerance).

## Not checked

- FL3 7.3 (part 1, "SCIENTIFIC wording": "agrees with him in kind"; the
  shear-layer order from one ratio) was not in the brief and is not assessed.

---

## 3. The readers' records

# F160 assessment: Fluid dynamics, part 1 (FL1, FL2, FL3, FL4, FL5)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/fluids/...`
(built from commit `094f0c1`, which the "Run this experiment" block of each
page names) were fetched with curl and read as rendered text (executed
tables, claim labels, captions, header, footer). Full-page screenshots were
taken with Playwright (Chromium, `uv run --locked python`) at 1280 px and
375 px and read in clipped parts (every figure at 375 px, the long listings
and the stability table of FL1 at both widths, the wake listing of FL3 and
the energy figure of FL2 at 1280 px). A probe measured page height, code
and figure heights, and every display equation and table that scrolls
sideways at 375 px. Sources: each `index.qmd`; the excerpted functions in
`src/pbc/fluids/{advection,navier_stokes,vortices,burgers,shallow_water}.py`
and `src/pbc/fluids/experiments/*.py`; `site/curriculum.yaml`; the course
introduction (rendered, `/courses/fluids/`); FL9
(`03-finite-volume-methods-and-conservation-laws`, between FL4 and FL5 in
the curriculum) and FL6 (`07-particle-based-fluid-simulation`) as
neighbours, read for their references only. Scratch files (HTML, text,
screenshots, probe output) are in `f160-r08/fl/`.

**Reading order used.** `site/curriculum.yaml`: FL1, FL2, FL3, FL4, (FL9),
FL5, then FL6. The strand order (front matter `order`, which drives
Previous/Next) is FL1, FL4, FL9, FL5, FL2, FL3, FL6.

**Measured page balance** (desktop, 1280 px; code = height of all `pre`
blocks including the three short shell blocks of "Run this experiment";
listings inside collapsed exercise solutions are counted in blocks and
lines but take no height until opened):

| Lesson | Page height | Code blocks / lines | Code share | Figures | Figure share | Wider than the column at 375 px (318 px) |
|---|---|---|---|---|---|---|
| FL1 | 16 587 px | 16 / 146 | 29 % | 1 | 2.0 % | 3 equations (565, 420, 430 px), 3 tables (467, 431, 474 px) |
| FL2 | 18 782 px | 20 / 170 | 28 % | 3 | 6.9 % | 5 equations (up to 611 px), 3 tables (up to 523 px) |
| FL3 | 17 497 px | 16 / 229 | 35 % | 3 | 5.0 % | 1 equation (472 px), 2 tables (498, 480 px) |
| FL4 | 13 611 px | 14 / 154 | 34 % | 1 | 3.2 % | 2 equations (530, 340 px), 1 table (366 px) |
| FL5 | 17 931 px | 16 / 270 | 45 % | 1 | 3.2 % | 2 equations (426, 353 px), 4 tables (up to 430 px) |

---

## Group and site findings

Recorded once here; each lesson's record names only the instance that
hurts there.

**G1. The course has two reading orders, and the lessons follow the other
one (site/curriculum; necessary; confirmed).**
- **Weakness:** Sequence not connected (curriculum order contradicts the
  course introduction, the prerequisites and the lessons' own references).
- **Evidence:** `site/curriculum.yaml` (l. 82 to 87) and the course page's
  list "The lessons" put FL2 and FL3 directly after FL1; the header counts
  in that order ("lesson 2 of 10" on FL2, "lesson 4 of 10" on FL4, "lesson
  6 of 10" on FL5). The same course page, under "Why the lessons come in
  this order", says the opposite: FL1, then FL4, FL9, FL5, and "Only then
  does the course take on the incompressible Navier-Stokes equations". The
  front matter agrees with the introduction: FL2 lists
  `finite-volume-methods-and-conservation-laws` (FL9, fifth in the
  curriculum) as a prerequisite; FL4 says "The previous lesson carried a
  profile at one fixed speed" (FL1, while the curriculum's previous lesson
  is FL3); the Previous/Next links follow the strand order (FL1 Next: FL4;
  FL5 Next: FL2; FL2 Previous: FL5). The curriculum order dates from F62
  (2026-10-13), before the lessons were written in F73/F79.
- **Action (outside the lesson pages; owner decision):** choose one order.
  Every lesson text, the introduction and the prerequisites already agree
  with FL1, FL4, FL9, FL5, FL2, FL3; aligning the curriculum list (and so
  the header counts and the course list) with it removes every
  contradiction at once. The alternative, keeping the curriculum order,
  needs FL2's prerequisite, FL4's "previous lesson" sentences and the
  introduction's paragraph changed.
- **What stays:** the slot labels, the lessons, the introduction's
  reasoning.
- **Priority:** necessary (a learner who follows the course list meets FL2
  before its prerequisite and reads in FL4 that the previous lesson was
  about advection when it was about vortices). **Status:** confirmed (the
  three orders observed on the published pages and in the files).

**G2. Known site findings seen again (one line each).**
- Previous/Next follow the global learning path, not the course: FL1
  Previous is "Running adaptive and resumable measurement campaigns", FL1
  Next is FL4, FL2 Previous is FL5, FL5 Next is FL2 (see also G1).
- On a phone the opening starts far down, below the metadata (all five).
- Wide tables and listings scroll sideways at 375 px (counts in the table
  above). New detail, confirmed on FL1 (screenshot `FL1-phone-stabtable`):
  the table caption sits inside the scrolling box, wraps at the table's
  width and is cut at the right edge of the screen ("For each scheme,
  Courant number and diffusi..."), and the two verdict columns of the
  stability table ("largest factor per step", "largest value after the
  steps") are off-screen. The caption should wrap at the column width.
- Older figures predate the current figure style: `draw_advected_pulse`
  (FL1), `draw_projection` (FL2), `draw_shear_layer` and
  `draw_karman_street` (FL3) still use fixed `figsize` and no
  `figure_style`; at 375 px their tick labels and colour-bar labels are a
  few pixels high, worst in FL3's three-panel figure (112 px tall). FL4's
  and FL5's figures, and the convergence and energy figures of FL2, were
  redrawn in F171 and read well on a phone.

**G3. Connections box names atlas concepts as if they were lessons
(generated; optional; confirmed).** FL1 and FL2: "*Viscous flow* and
*Advection and diffusion* share their mathematics"; FL5: "*Wave
propagation* is a limit of *Shallow water waves*". These are atlas concept
names (`site/atlas.yaml`, `viscous-flow`) in italics; on FL1 one of them
has the lesson's own title, and "Viscous flow" is no lesson's title.
Action (B, template): mark them as concepts of the atlas, or link the
concept. What stays: the connection sentences.

**G4. Recurring pattern: table formatting and drawing code on the page
(pointer; decided per lesson under item 5).** Every lesson shows its
experiment functions whole with `excerpt(f)`; half or more of several of
them is `experiment.table(...)` with row tuples, formats and a caption
string that the rendered table repeats below it, and FL3's `wake_run` adds
fourteen `experiment.number(...)` lines. Four of the five lessons show a
`draw_*` function whole before its figure; only FL2 (after F176) uses
`source_link(..., figure=True)` and an exact selection. The module-region
excerpts (constants) are well chosen and short.

**G5. Recurring pattern: the worked examples end on a caveat, not on the
answer (pointer).** FL1 ends on the figure's two errors, FL2 on "not that
the equations describe a real fluid", FL3 on the staircase speckle of the
body, FL5 on "The lag shrinks with the cell width, slowly." FL4 is the
exception and the model ("At a shock it is physics: the grid only decides
over how many cells the energy is destroyed, not how much.").

**G6. Region markers visible in full listings (optional; confirmed).**
`# region: products` / `# endregion: products` (FL2, `advection`) and
`# region: constraint` / `# endregion: constraint` (FL3,
`wake_constraint`) appear in the displayed code; they are anchors for
`excerpt(region=...)`, not teaching comments. Action (B, template): strip
region markers from displayed listings. What stays: the code.

---

## FL1, Advection and diffusion (`site/lessons/fluids/01-advection-and-diffusion/`)

- **Slot:** FL1, course lesson 1 of 10 (curriculum and strand agree).
- **Archetype:** model or simulation (numerical method checked against a
  derived prediction).
- **Earlier revisions under the principles:** none (F73 only).
- **Central question (reader's statement):** What does a grid do to a
  quantity carried by a flow: how much does a scheme spread it on its own,
  when does a scheme blow up, and what does it need at the ends?
- **Answer (reader's statement):** The upwind scheme adds a diffusion
  a Δx (1 − C)/2, measured to second order; each scheme is stable inside a
  derived region in C and r (C + 2r ≤ 1, C² + 2r ≤ 1, C² ≤ 2r ≤ 1), and
  outside it the sawtooth or long waves grow; a scheme that reads
  downstream needs an outflow condition the physics does not give.

### 1. Introduction

No finding. The dye in a river is a situation, not a topic, and the second
paragraph turns the method into three questions ("How much does a scheme
spread the dye on its own ... When does a scheme blow up? And what does a
scheme need to know at the ends of the domain"), each of which the
worked examples answer. It reads as a promise, not a table of contents.

### 2. Language

No finding. Plain and varied; "The upwind scheme diffuses with the extra
coefficient ... whether the physics has any diffusion or not" and "A run on
this grid of a flow with that viscosity computes the diffusion of the grid
and calls it the flow" are sentences a reader remembers.

### 3. Physical intuition

No finding. "Short waves die fast, which is why sharp edges blur first"
gives the picture before the stability analysis, and the CFL condition is
put in words ("in one step the flow must not carry the quantity further
than the scheme looks, one cell").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (one of three cases not shown).
- **Evidence:** "Stability" (l. 144 to 184): |G|² is written out for the
  central and Lax-Wendroff schemes ("the last two give"), and the argument
  at the two ends x → 0 and x = 2 is made for them; the upwind result
  "stable for C + 2r ≤ 1: the worst mode is the sawtooth" is stated
  without its |G|², although upwind is the scheme the whole lesson runs.
- **Action (A):** One line giving the upwind |G|² in the same form
  (1 + x times a linear function), so that the reader sees the end x = 2
  give C + 2r ≤ 1 and the end x → 0 give C² ≤ C + 2r, which always holds.
- **What stays:** The three G, the two |G|², the conditions, the claim.
- **Priority:** optional. **Status:** unconfirmed.

The `\qquad` join of C and r (l. 96) and the `aligned` blocks scroll at
375 px (565, 420, 430 px); the update rules are three lines of one block,
which `equation-pair` does not fit; not a separate finding.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, with the run that the figure
  shows inside it.
- **Evidence:** `draw_advected_pulse`, 41 lines, 998 px on desktop, before
  Figure 1. Lines 3 to 8 of its body compute what the figure shows (a
  square pulse, `advect(..., "upwind", steps)` and
  `advect(..., "Lax-Wendroff", steps)`); the other 30 lines are plot calls.
- **Action (B):** An exact selection of the pulse and the two `advect`
  calls, with the rest behind `source_link(experiment.draw_advected_pulse,
  figure=True)`.
- **What stays:** The figure, its caption and alt text, the sentence that
  the run is on one hundred cells.
- **Priority:** desirable. **Status:** confirmed (listing observed).

**Finding 5.2**
- **Weakness:** Table formatting on the page (small instance).
- **Evidence:** Exercise 3 solution `outflow_run`: 8 of 25 lines are the
  `experiment.table` call whose caption the rendered table repeats.
- **Action (B):** Exact selection ending after the two `assert`s.
- **What stays:** The two `assert`s (the upwind difference exactly zero;
  Lax-Wendroff above 1e-6), which carry the conclusion.
- **Priority:** optional. **Status:** confirmed.

The `runs` region of the stability example (17 lines) repeats the first
three columns of the table that follows; a pointer only, since it is where
the reader sees which runs were chosen. `step`, `amplification`,
`modified_diffusion`, `measured_diffusion`, `front_profile` and `grid_for`
are well chosen: each is the method or the check, and `grid_for` keeps its
two guards and the comments that derive the cell width and the step.

### 6. Figures

**Finding 6.1**
- **Weakness:** A result computed and checked but never shown (missing
  visualisation of an existing result).
- **Evidence:** "A front fed through the inflow": `front_profile` returns
  the centres, the computed profile and the error-function front, and the
  table reports only their largest differences; the reader never sees the
  smeared front against the sharp one, which is the picture of "the
  diffusion a grid adds" in the lesson's title.
- **Action (D):** A figure of the computed front on two grids against the
  sharp front and the erfc front of the modified equation, drawn from
  `front_profile` with the figure language.
- **What stays:** The table, the claim, the values.
- **Priority:** desirable. **Status:** unconfirmed.

Figure 1 is of the older form (G2).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Interpretation contradicts the table it interprets.
- **Evidence:** After the front table (l. 360): "the width of the smeared
  front ... falls only as the square root of the cell width, so the largest
  difference from the sharp front shrinks very slowly, and at the front
  itself never." The column "largest difference from the sharp front" rises
  with refinement: 0.437, 0.456, 0.469, 0.478, 0.484, towards one half.
  The claim label itself ("differs from the sharp front by nearly half its
  height at every resolution") is consistent with the table.
- **Action (A):** Say what the column shows: the largest difference does
  not shrink but tends to one half, because the grid samples the smeared
  front ever closer to its middle; what shrinks with the cell width is the
  width of the region where it is large.
- **What stays:** The table, the claim label, the fitted order 1.00, the
  sentence on the inflow keeping the domain fed.
- **What would have to be checked:** the rendered column (observed) against
  the sentence; whether the author meant the L1 error or the width.
- **Priority:** necessary (the sentence states the opposite of the
  numbers). **Status:** unconfirmed as to the intended meaning; the rise of
  the column is confirmed.

**Finding 7.2**
- **Weakness:** Ends on the figure, not on the answer (G5).
- **Evidence:** The last prose before Limits is the figure paragraph ("The
  figure shows the two errors a scheme can make ...").
- **Action (A):** After it, a short paragraph that answers the three
  opening questions in turn (how much: a Δx (1 − C)/2, measured; when it
  blows up: the derived limits, measured; the ends: only schemes that read
  downstream need an outflow value), and what remains open (implicit
  schemes, variable flows, Limits).
- **What stays:** The figure paragraph, which is a good synthesis of
  diffusion against dispersion.
- **Priority:** desirable. **Status:** unconfirmed.

Predictions stand before each run ("That is the first prediction the lesson
tests"; the closed forms of |G| before the stability table), and the kind of
each result is stated ("The data are simulated, and the reference is the
modified equation, derived before the run").

### 8. Exercises

No finding. Three exercises of three kinds: design a grid that respects
both the numerical diffusion and the stability limit (the central idea,
with the surprise that diffusion, not advection, sets the step), the exact
case C = 1 with its fragility, and which scheme reads the outflow. The
self-check tests the counterintuitive point (a smaller step adds
diffusion).

### 9. Connections

**Finding 9.1**
- **Weakness:** An introduction sentence about this lesson does not hold in
  the lesson (prerequisite not used by name).
- **Evidence:** The course introduction: FL1 "is where the random walk of
  Random walks and diffusion meets a flow"; the prerequisites list that
  lesson. The lesson's text never names the random walk or its coefficient;
  diffusion arrives as "molecules wander across the edges of the patch".
- **Action (A):** One clause in "Advection and diffusion" that the
  coefficient ν is the diffusion coefficient of the random-walk lesson,
  now carried by a flow.
- **What stays:** The equation and its solutions.
- **Priority:** optional. **Status:** confirmed (no mention found in the
  source).

Navigation: Previous is outside the course, Next is FL4, not FL2 (G1, G2).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Figure far from the text that uses it.
- **Evidence:** The stability claim ends "stability bounds the growth of
  the modes, not the overshoot at an edge, which the figure below shows"
  (l. 320); Figure 1 comes after the whole front example (l. 370), about
  2 000 px further on desktop, under the heading "A front fed through the
  inflow", which it has nothing to do with (it is a periodic pulse).
- **Action (C):** Move the figure and its paragraph to the end of
  "Stability and the Courant number", directly after that sentence.
- **What stays:** The figure, caption, alt text, paragraph, and the
  `lesson.preview`.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 29 % of the height, one figure (2 %), four result tables;
at 375 px the stability table hides its verdict columns and its caption is
cut (G2). The page reads as tables more than pictures; 6.1 and 10.1 address
it.

**Reading pleasure:** The river opening and the three questions draw the
reader in, and the stability section rewards the effort; the lesson feels
like a careful methods chapter. What lowers it is that every answer
arrives as a table and the only picture sits under the wrong heading.

**Keep:** the dye-in-a-river opening and its three questions; the modified
equation with "whether the physics has any diffusion or not"; "At the
smallest viscosity the grid adds 25 times more diffusion than the physics"
and its consequence; the measured |G| matched to the closed forms; the
self-check on halving the time step; the exercise in which diffusion sets
the step.

---

## FL2, Navier-Stokes fundamentals (`site/lessons/fluids/05-navier-stokes-fundamentals/`)

- **Slot:** FL2, course lesson 2 of 10 by the curriculum; fifth in the
  strand (G1).
- **Archetype:** model or simulation (a solver built and verified).
- **Earlier revisions under the principles:** F176 (code selection: the
  `source_link` of `draw_projection`, the selection of
  `draw_energy_budget`, the annotated `advection`); F171 for two figures.
- **Central question (reader's statement):** If an incompressible fluid has
  no equation for its pressure, what is the pressure, and how can a solver
  enforce a constraint that holds everywhere at once?
- **Answer (reader's statement):** The pressure is the field whose gradient
  removes the compressive part of the other forces (a Poisson equation);
  the projection does exactly that on a staggered grid, removes divergence
  to round-off and never adds energy, and the solver converges at second
  order and closes its energy budget.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph (l. 51 to 58): "This lesson writes the
  momentum balance ... and builds a solver ... The solver is then checked
  as every solver must be: against an exact solution, against a
  manufactured solution ..., and against its own energy budget." The first
  paragraph is excellent ("the pressure is whatever it has to be, at every
  instant and everywhere at once").
- **Action (A):** Keep the sentence on the projection (it is the central
  idea) and turn the list of checks into the stake: a solver that leaves a
  little divergence behind computes a fluid that can be squeezed, and the
  checks are how we find out.
- **What stays:** The first paragraph; the hand-off "The next lesson uses
  it to form vortices".
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. "The pressure appears as the price of the constraint" and "A
Poisson equation has no speed of propagation; the pressure answers a change
anywhere in the flow at once" are the voice at its best.

### 3. Physical intuition

No finding. The parcel before the material derivative; the pressure
explained as what it does before the Poisson equation; the self-check
answer "the Lagrange multiplier of the constraint".

**Finding 3.1 (a picture for an existing idea)**
- **Weakness:** Spatial arrangement described only in words.
- **Evidence:** "The staggered grid" (l. 160 to 180): "The pressure sits at
  the centre of a cell, the velocity u on the middle of its left and right
  faces, and v on the middle of its bottom and top faces"; the corners
  (where `uv` lives, annotated in `advection`) and the dual cell of FL3's
  vorticity rest on the same arrangement.
- **Action (D):** A conceptual diagram of one cell of the marker-and-cell
  grid (p at the centre, u and v on the faces, the corner point), drawn with
  `pbc.authoring.diagrams` under the Diagram Design guidance, status
  `conceptual`.
- **What stays:** The text, the divergence formula, the eigenvalue.
- **Priority:** desirable. **Status:** unconfirmed.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Unmotivated constant.
- **Evidence:** "Time step and stability" (l. 205 to 211): "ν Δt (1/Δx² +
  1/Δy²) ≤ 1/4". The reader of FL1 has learnt r ≤ 1/2 for one dimension and
  explicit Euler; the page does not say where 1/4 comes from (the code uses
  it as a safe limit, `navier_stokes.py` l. 276).
- **Action (A):** Half a sentence: a safe margin inside the limit of the
  Runge-Kutta method, or the derivation of the limit.
- **What stays:** The condition and the code.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 4.2**
- **Weakness:** Paired equations joined by `\qquad` scroll on a phone.
- **Evidence:** At 375 px: the manufactured u, v, p line (611 px in a 318 px
  column), the momentum equation with ∇·u = 0 (390 px), and the two step
  limits (382 px).
- **Action (B):** `equation-pair` for the three (u and v with p on its own
  line for the manufactured solution).
- **What stays:** Every equation.
- **Priority:** desirable. **Status:** confirmed.

The derivations themselves need no change: the orthogonality by
integration by parts, the energy equation with its reason ("The pressure
does no work on a flow without divergence, and neither does advection"),
and the manufactured force (checked: both components follow from the
stated u, v, p).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Selection ends inside a call.
- **Evidence:** The selection of `draw_energy_budget` (`lines=[(5, 6),
  (27, 29)]`) ends with `bottom.plot(` / `t,` /
  `(found["energy"] - balance) / found["energy"][0],` and then "(...)": the
  call is left open. The authoring guide: a selection "begins and ends on
  whole statements, never inside an expression, a call, or a bracket".
- **Action (B):** Keep only lines 5 and 6 (`t`, `balance`), since the
  sentence before the listing already states the relative difference ("their
  difference divided by the energy at the start"); or extend the selection
  to the closing parenthesis of the call.
- **What stays:** The `balance` line, the Full function link, the sentence.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (exercise solution).
- **Evidence:** `reynolds_run` (15 lines) is the `experiment.table` call
  alone; its only computation is `u * length / nu` inside the row list, and
  the data (`flows`) are not shown. `unprojected_run`: 10 of 26 lines.
- **Action (B):** Replace `reynolds_run` by its Source link (the formula is
  in the exercise); select the computing lines and the `assert` of
  `unprojected_run`.
- **What stays:** Both result tables and their interpretations.
- **Priority:** optional. **Status:** confirmed.

The Code section is the model of the group: six listings, each introduced
by what it does (divergence, advection with two annotated lines, the
Poisson solve with the dropped mean, projection, step, pressure), and each
is the method.

### 6. Figures

**Finding 6.1 (SCIENTIFIC wording)**
- **Weakness:** Caption claims more than the claim label.
- **Evidence:** Figure 3 caption: "The energy that viscosity removes is
  exactly the energy the flow loses"; the claim label says "to a small
  relative mismatch", the text gives "a relative 6e-08", and the lower
  panel shows the difference rising to about 8e-9 of the starting energy.
- **Action (B):** "matches the energy the flow loses to within the time
  stepping", or drop "exactly".
- **What stays:** The figure, the claim, the numbers.
- **Priority:** desirable. **Status:** unconfirmed.

Figure 1 is of the older form (G2); at 375 px its arrows in the right-hand
panel, which carry "the arrows circle four cells", are barely visible
(screenshot `FL2-phone-projection`).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Two normalisations of one mismatch side by side.
- **Evidence:** The budget claim: "they differ by a relative 6e-08"
  (relative to the energy lost, 1.6328); Figure 3's lower panel: the same
  difference relative to the energy at the start (up to about 8.5e-9). A
  reader comparing the two sees numbers a factor of seven apart.
- **Action (A):** Name the denominator in the sentence ("relative to the
  energy lost").
- **What stays:** Both numbers.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Ends on a hedge, no conclusion (G5).
- **Evidence:** Last prose before Limits: "The budget is that of the
  discrete equations. It checks that the solver does what its equations say,
  not that the equations describe a real fluid."
- **Action (A):** Before that sentence (which names a real condition and
  stays), a short paragraph returning to the opening: the pressure was
  never given an equation of state, yet the projection kept the divergence
  at round-off, the solver converged at second order in velocity and
  pressure, and the energy budget closed, so the next lesson can trust it
  with vortices.
- **What stays:** The hedge sentence, the claims.
- **Priority:** desirable. **Status:** unconfirmed.

Predictions before each run are good ("The projection should return the
vortex and remove everything else"; "Without viscosity its energy should
not change; with viscosity it should lose exactly what it dissipates").

### 8. Exercises

**Finding 8.1**
- **Weakness:** Solution does not answer its question for one case.
- **Evidence:** Exercise 1 asks "Which of them could the solver of this
  lesson resolve on a grid of a few hundred cells?"; the solution answers
  for honey (yes) and for the swimmer and the car (no), and for blood says
  only that it "sits in the thousands, near the transition".
- **Action (A):** One clause for blood with the hint's estimate (a layer of
  about L/√Re, some fifty times smaller than the aorta).
- **What stays:** The table and the other answers.
- **Priority:** optional. **Status:** unconfirmed.

Exercise 2 (one step without the projection) tests the central idea and
its solution's last point ("the divergence is not reduced by refining") is
the lesson's.

### 9. Connections

**Finding 9.1**
- **Weakness:** False prerequisite note.
- **Evidence:** "Before you begin": "Complex numbers: the discrete Fourier
  transform of a sampled signal, its spectrum, and what a window does to
  it". The lesson uses the Fourier modes of a periodic grid as eigenvectors
  of the Laplacian; no spectrum or window appears.
- **Action (A):** "the Fourier modes of a periodic grid".
- **What stays:** The calculus note.
- **Priority:** optional. **Status:** confirmed (no window or spectrum in
  the source).

**Finding 9.2**
- **Weakness:** Forward reference that the next lesson does not keep.
- **Evidence:** Limits, "Resolution" (l. 492): "on a grid that cannot
  resolve them the central differences produce oscillations, as the next
  lesson shows". FL3 shows the coarsest shear layer differing most from the
  finer one and its budget worst, but no oscillations, and its figure shows
  only the finest grid.
- **Action (A):** "... and the next lesson shows what an under-resolved
  shear layer does to the budget and the vorticity".
- **What stays:** The limit.
- **Priority:** optional. **Status:** unconfirmed.

The prerequisite FL9 comes three lessons later in the curriculum (G1).
"The advection lesson" is named where it is used, which works in both
orders.

### 10. The rendered page

No further finding. The order on screen is the order of the argument;
code is 28 % of the height, figures 6.9 %, the best figure share of the
group. The six listings of the Code section stand together (about 3 000 px
on desktop) and are each introduced; the long `step` is the method.

**Reading pleasure:** The best-written explanation of the group: the
pressure "whatever it has to be", the projection that can only remove
energy, the checkerboard a collocated grid lets through. It loses some
pull in the block of six listings and in an ending that hedges instead of
concluding.

**Keep:** the opening paragraph; "What the pressure is"; the orthogonality
argument; "It is a weak test of the nonlinear term, because its advection
is a pure gradient" as the reason for the manufactured solution; the
annotated `advection`; the paragraph after Figure 1 that says what the
drawing computes; the self-check on removing the pressure.

---

## FL3, Vortex formation and flow around obstacles (`site/lessons/fluids/06-vortex-formation-and-flow-around-obstacles/`)

- **Slot:** FL3, course lesson 3 of 10 by the curriculum; sixth in the
  strand (G1).
- **Archetype:** model or simulation, with a comparison against a published
  fit to measurements.
- **Earlier revisions under the principles:** none (F79; F171 redrew
  `draw_wake_signal` only).
- **Central question (reader's statement):** Where do the vortices behind a
  body come from, and how far can a computed vortex street be trusted?
- **Answer (reader's statement):** In two dimensions vorticity is only
  carried and diffused, so vortices come from vorticity made at boundaries
  and gathered by the shear-layer instability; the computation conserves
  circulation, closes its budget, sheds at Re = 100 and not at 40, and its
  Strouhal number lies 4 per cent above Roshko's fit, high in the direction
  blockage predicts.

### 1. Introduction

No finding. The singing wire, the swaying chimney and the cloud streets
behind an island are the strongest opening of the group, and the second
paragraph asks the question ("where vortices come from and how a
computation can be trusted to produce them") before naming the two cases.

### 2. Language

No finding. "The computation is a correct answer to a question that the
real flow does not ask" (self-check solution) is exemplary.

### 3. Physical intuition

No finding. The paddle wheel for vorticity, the bunching of a wavy sheet
for the Kelvin-Helmholtz instability, and "the only sources are
boundaries" before the cylinder.

### 4. Mathematics

No finding. The vorticity equation is obtained by one stated move ("Taking
the curl of the momentum equation removes the pressure"), and the zero
total circulation by Stokes' theorem and telescoping, both reasoned in
words. The double shear layer (`cases` joined by `\qquad` to v) scrolls at
375 px (472 px); `equation-pair` would fix it (B, optional).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Block without a purpose (five listings with no sentence).
- **Evidence:** The Code section (rendered and `index.qmd` l. 183 to 208)
  is five `excerpt` cells in a row with no prose; the reader is not told
  that the first builds the start, the second and third impose the body
  and the fringe, the fourth measures the frequency, the fifth is the
  reference. FL2 introduces each of its listings.
- **Action (A):** One sentence before each pair of listings saying what it
  is for, as FL2 does.
- **What stays:** The five listings, which are well chosen.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (the largest instance of the
  group).
- **Evidence:** `wake_run`, 64 lines, 1 548 px on desktop (screenshot
  `FL3-desk-wakerun`), between the run's setup and Figure 2: 20 lines of
  `experiment.table` (rows, formats, a six-line caption the rendered table
  repeats) and 14 lines of `experiment.number(...)`.
- **Action (B):** Exact selection of the computing part (the two runs, the
  window, `shedding_frequency`, the amplitude windows, the four `assert`s,
  the reference and the span), the table and number calls behind the
  Full function link.
- **What stays:** The four `assert`s (periodicity, settling at 40,
  saturation at 100, within Roshko's span), which are the acceptance of
  the claims.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_shear_layer` (19 lines) before Figure 1 and
  `draw_karman_street` (32 lines) before Figure 3. Read first:
  `draw_karman_street` computes the vorticity (`vorticity(wake.u, wake.v,
  grid)`), leaves out the fringe and clips at three units; all three are
  stated in the sentence after the figure and the vorticity on the corners
  in the Explanation. `draw_shear_layer` computes nothing.
- **Action (B):** `source_link(..., figure=True)` under both figures.
- **What stays:** The figures, captions, alt texts, and the sentence after
  Figure 3 (clipping, fringe, staircase).
- **Priority:** desirable. **Status:** confirmed.

`shedding_frequency` is a good choice: it is the measurement, with its
guard. `shear_layer` shows the trapezoidal dissipation sum the budget claim
rests on.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (older form, G2).
- **Evidence:** Figure 1, three panels in 318 px, 112 px tall; panel titles
  and colour-bar label unreadable (screenshot `FL3-phone-shear`). Figure 3
  is 134 px tall with most of its height empty above and below the street
  (`set_ylim` ± 4 diameters around a street about 2 diameters wide).
- **Action (D):** Redraw both with the figure language; for Figure 1 stack
  the three snapshots or use two rows on a phone; for Figure 3 crop to the
  street.
- **What stays:** The data, the colour scale centred on zero, captions, alt
  texts, status.
- **Priority:** desirable. **Status:** confirmed.

The caption of Figure 1 says the braids are "stretched out between them",
a few paragraphs after "vortex stretching ... in two dimensions it vanishes
identically". The two are different things (strain thinning a filament,
not amplifying vorticity), but a reader may stumble; "drawn out" would
avoid it (A, optional).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Mechanics before question.
- **Evidence:** "Two shear layers roll up" opens with "The double shear
  layer on three grids, from 64 to 256 cells per side, up to the times 0.4,
  0.8, and 1.2 s." and "The wake of a cylinder" with the box and grid. What
  should be seen (zero circulation, an energy loss that the dissipation
  accounts for, convergence; a steady wake at 40 and a street at 100) is
  said only in the claims after the tables.
- **Action (A):** One sentence before each run: what must hold if the
  computation is right, and what would count against it.
- **What stays:** The runs, tables, claims.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC, observation)**
- **Weakness:** A frequency to three digits and a periodicity check from
  two periods.
- **Evidence:** The claim: "a Strouhal number of 0.174, measured over 2 full
  periods"; `wake_run` asserts periodicity from the spread of the
  `np.diff(crossings)`, two values; the two amplitude windows for
  saturation are 10 D/U each, under two periods (Figure 2 shows about three
  and a half cycles in the window).
- **Action (E):** Separately scoped: a longer window (more periods) for the
  frequency and the saturation check; the number and the claim may then
  change.
- **What stays:** The comparison with Roshko's fit and its stated biases.
- **What would have to be checked:** the implementation (window length
  against the period) and the rendered value of `periods`.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3 (SCIENTIFIC wording)**
- **Weakness:** Agreement stated more broadly than shown.
- **Evidence:** l. 304 to 307: "Roshko's regular streets begin at about
  forty; in the model the wake there still settles ... The computation
  agrees with him in kind, and puts the onset of its own shedding a little
  above forty." At Re = 40 Roshko reports regular streets and the model is
  steady; what agrees is that the onset is near forty. Also the shear-layer
  claim reads "converges under refinement at an order near two" from one
  ratio (fitted order 1.7, two differences).
- **Action (A):** "agrees with him that the onset lies near forty" (prose,
  not the claim label); the shear-layer label is class E if changed.
- **What stays:** The claim labels, numbers, the slow-decay explanation.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.4**
- **Weakness:** Ends on a caveat (G5).
- **Evidence:** The last prose before Go deeper and Limits: "The speckle at
  the front of the disc is the staircase of the body on the grid, not a
  feature of the flow."
- **Action (A):** A closing paragraph that answers the opening: the
  vortices of the street were made at the cylinder's surface and gathered
  by the same instability as the shear layers; the computation can be
  trusted for the frequency within the stable range, to a few per cent with
  a known sign of bias.
- **What stays:** The speckle sentence, Go deeper.
- **Priority:** desirable. **Status:** unconfirmed.

The second claim's interpretation is a model of honest comparison ("The
comparison is between a model with stated biases and a fit to measurements
with their own scatter").

### 8. Exercises

**Finding 8.1**
- **Weakness:** Hint and solution disagree on what "once" means.
- **Evidence:** Exercise 2 hint (l. 452): "the wire is pushed sideways once
  for every vortex, at that frequency"; a period of the street has two
  vortices, and the solution says "the force that pushes the wire sideways
  alternates once per period of the street".
- **Action (A):** "the sideways force changes sign with every vortex, so it
  completes one cycle per period of the street, at that frequency".
- **What stays:** The numbers (Re 100, 251 Hz, 261 Hz) and the octave
  remark.
- **Priority:** optional. **Status:** unconfirmed.

Exercise 1 (blockage) tests the lesson's central caution and is well
chosen.

### 9. Connections

No finding in the text: "the solver of the previous lesson" and "as in the
previous lesson" mean FL2 in both orders; the PIV lab is named as the
lesson that will measure the street. Navigation and course position: G1,
G2.

### 10. The rendered page

No further finding beyond 5.2 and 6.1. Code 35 % of the height; the 64-line
`wake_run` listing puts about 1 550 px of code between the question of the
wake section and its figure.

**Reading pleasure:** The most inviting opening and the most memorable
self-check of the group, and the physics (vorticity that can only be
carried, Roshko's ranges) is told with real interest. The middle of the
page reads less like a book: five silent listings, then the longest
listing of the group before the wake figure.

**Keep:** the opening; "So a two-dimensional flow cannot create vorticity
in its interior"; the paragraph on the push that starts the shedding;
"The computation runs high, and the model says why it may"; the
self-check and its solution; the Go deeper note on what Roshko's report
adds.

---

## FL4, Shock waves and the Burgers equation (`site/lessons/fluids/02-shock-waves-and-burgers-equation/`)

- **Slot:** FL4, course lesson 4 of 10 by the curriculum; second in the
  strand (G1).
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none (F73; F171 redrew its
  figure).
- **Central question (reader's statement):** When does a wave whose speed
  depends on its height break, how fast does the shock then move, and what
  happens to the energy there?
- **Answer (reader's statement):** It breaks at t_b = −1/min u₀′; the shock
  moves at the mean of the two states, from conservation alone; and it
  destroys energy at (u_L − u_R)³/12 however fine the grid, unlike the
  numerical dissipation of smooth flow, which a finer grid removes.

### 1. Introduction

No finding. Beach wave, traffic queue, aircraft: three situations and one
mechanism, then three questions, each "predicted on paper and measured
from a computation that knows nothing of the prediction".

### 2. Language

No finding. "A shock is a wave, not a parcel of fluid" and "At a shock it is
physics: the grid only decides over how many cells the energy is
destroyed, not how much" are the kind of sentence the voice guide asks
for.

### 3. Physical intuition

No finding. "The faster parts catch up with the slower parts ahead" before
the characteristics; the Rankine-Hugoniot step told as trading u_L for u_R.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (short algebra).
- **Evidence:** "Energy at a shock": "with the shock speed above, the
  difference is (u_L − u_R)³/12". The factorisation (take out u_L − u_R,
  the bracket becomes (u_L − u_R)²/12) is two lines and is the lesson's
  third result.
- **Action (A):** Show the factored middle line, or say "factor out
  u_L − u_R".
- **What stays:** The result and the reasoning around it.
- **Priority:** optional. **Status:** unconfirmed (checked: the identity
  holds).

**Finding 4.2**
- **Weakness:** Equation scrolls on a phone.
- **Evidence:** The two forms of the Burgers equation joined by `\qquad`
  and text (530 px at 375 px).
- **Action (B):** `equation-pair`, the text "or, where u is smooth" as the
  sentence between them.
- **What stays:** Both forms.
- **Priority:** desirable. **Status:** confirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_steepening`, 51 lines, 1 237 px on desktop, before the
  only figure. It runs the same `evolve` as the experiment and the same
  `characteristic_solution` already shown; nothing in it is a new
  calculation.
- **Action (B):** `source_link(experiment.draw_steepening, figure=True)`.
- **What stays:** Figure, caption, alt text.
- **Priority:** desirable. **Status:** confirmed.

`steepening_run` and `rarefaction_run` carry an 8-line table call each
(pointer, G4; optional). `godunov_flux` and `characteristic_solution` are
the method and read well beside the explanation (the names `shock`,
`fan_flux`, `speed` match the prose).

### 6. Figures

No finding. Figure 1 follows the figure language, the four times are told
apart by line style and marker as well as colour, the characteristic
crosses sit on the curve, and at 375 px it reads well (screenshot
`FL4-phone-steep`). The paragraph after it says what it shows ("the
sawtooth that every periodic wave of this equation ends as").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** A number formatted so that it reads as zero.
- **Evidence:** Under the energy table: "On the finest grid the shock rate
  differs from the closed form by 0.0 per cent." The table gives 0.6669
  against 0.6667, about 0.03 per cent.
- **Action (B):** Format `dissipation-gap` to two decimals (the value is
  unchanged), or word it "to within 0.1 per cent".
- **What stays:** The value and the claim.
- **Priority:** optional. **Status:** confirmed.

Each example states its prediction first (t_b = 1/π before the run; the
mean of the two states; (u_L − u_R)³/12 = 0.6667 before the table), and the
conclusion closes the worked examples (G5, the exception).

### 8. Exercises

No finding. A fan (order below one, explained by its corners) and a
standing shock: two kinds, both on the central idea. Exercise 2 is easy
once the hint is read; its solution adds the point that the energy
brought by the characteristics is destroyed there.

### 9. Connections

**Finding 9.1**
- **Weakness:** "The previous lesson" means a different lesson in the
  course's reading order (G1).
- **Evidence:** l. 48 "The previous lesson carried a profile at one fixed
  speed"; l. 85 "the advection of the previous lesson"; l. 293 "the
  numerical diffusion of the previous lesson". All mean FL1; in the
  curriculum the previous lesson is FL3 (vortices). The Previous link says
  FL1.
- **Action (A):** "the advection lesson" in all three places (as FL2
  already writes), whichever order G1 settles on.
- **What stays:** The sentences otherwise.
- **Priority:** desirable (necessary if the curriculum order is kept).
  **Status:** confirmed.

"The next lesson builds this method in full" and "(the next lesson shows
how much that matters)" mean FL9, which is next in both orders.

### 10. The rendered page

No further finding. The shortest page of the group (13 611 px); code 34 %,
of which the drawing listing is a quarter.

**Reading pleasure:** The most pleasant page of the five: three questions,
three predictions, three checks, and a last sentence that answers the
hardest of them. Only the 51-line drawing listing before the figure
interrupts the flow.

**Keep:** the opening's three situations; the Rankine-Hugoniot derivation
in words; "Nothing in the derivation uses the smooth form of the equation:
it is conservation, and only conservation"; the shock that moves left while
the fluid moves right; the two kinds of dissipation in one table and its
closing paragraph; the self-check.

---

## FL5, Shallow-water equations (`site/lessons/fluids/04-shallow-water-equations/`)

- **Slot:** FL5, course lesson 6 of 10 (after FL9); fourth in the strand.
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none (F73; F171 redrew its
  figure).
- **Central question (reader's statement):** What happens when a dam
  fails, and what must a scheme for shallow water get right before its
  answer can be believed?
- **Answer (reader's statement):** Two waves, a rarefaction back into the
  reservoir and a shock front downstream, which the HLL scheme reproduces
  within a cell of the exact front; and a scheme must keep a lake at rest
  still (hydrostatic reconstruction does, to round-off; a pointwise source
  drives currents of order Δx), keep depths non-negative on a dry bed, and
  conserve the volume of a closed tank.

### 1. Introduction

No finding. The failing dam and the bore are vivid, and the second
paragraph, although it lists four tests, gives each its reason ("a scheme
that sets a lake in motion will invent currents in every computation over
real terrain").

### 2. Language

No finding.

### 3. Physical intuition

No finding. The column of water before each equation; "Long waves in
shallow water travel at a speed set by the depth alone: a tsunami ... moves
at the speed of an aircraft".

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the key relation of the reference
  solution).
- **Evidence:** "The dam break" (l. 151): "a rarefaction ... in which
  u + 2c keeps its upstream value 2c_u and the depth falls as
  h = (2c_u − x/t)²/(9g)". Why u + 2c is constant there (it is carried
  unchanged along the right-going characteristics, which all come from the
  still water) is not said, and both the rarefaction and the middle state
  of the exact solution rest on it.
- **Action (A):** One or two sentences with that reason, or a labelled
  depth section with the characteristic form of the equations.
- **What stays:** The formulas, the root equation for h_m, `dam_break`.
- **Priority:** desirable. **Status:** unconfirmed.

The shock relation is stated with its reason ("Mass and momentum conserved
across it"), which is enough on the main route.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page (four experiment functions).
- **Evidence:** `lake_run` (37 lines, 16 of them the table call), `dam_run`
  (33 lines, 15), `dry_run` (39 lines, 14), `tank_run` (40 lines, 18 plus a
  rounding line for the table). The first three take about 2 650 px on
  desktop; `tank_run` sits in a collapsed exercise solution.
- **Action (B):** Exact selections of the computing lines and guards, the
  table calls behind the Full function link.
- **What stays:** The `assert`s (the lake did not move; the spurious
  current falls with order above 0.9; the front within a cell; the
  convergence order above 0.7; no negative depth; the tank budgets), and in
  `dry_run` the explicit step loop with `smallest`, which is the point of
  that example.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_dam_break`, 51 lines, 1 237 px, between the dam-break
  claim and the figure; it computes nothing that `dam_profile` and
  `dam_break` do not.
- **Action (B):** `source_link(experiment.draw_dam_break, figure=True)`.
- **What stays:** Figure, caption, alt text.
- **Priority:** desirable. **Status:** confirmed.

The Code section is well chosen and introduced ("the shallow-water parts;
the update, the steps, and the budgets are those of the shared
finite-volume interface"); `well_balanced` shown whole is right: its
docstring and the comment on which side of a face belongs to a cell carry
the idea.

### 6. Figures

**Finding 6.1 (a picture for an existing idea)**
- **Weakness:** The central construction of the lesson is described only
  in words.
- **Evidence:** "Water at rest over a bump": "rebuilds the depth on each
  side of a face over the higher of the two beds, h* = max(0, h + b −
  max(b_L, b_R))". Why the rebuilt states are equal for a lake at rest is
  a geometric fact that a sketch of two cells with a step in the bed and a
  flat surface shows at once.
- **Action (D):** A conceptual diagram of one face: two bed heights, the
  flat surface, the two rebuilt depths h*, drawn with
  `pbc.authoring.diagrams`, status `conceptual`.
- **What stays:** The text and formula.
- **Priority:** optional. **Status:** unconfirmed.

The dam-break figure reads well at both widths (screenshot `FL5-phone-dam`).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A stated length that the exact solution does not give.
- **Evidence:** After the dry-bed table (l. 333 to 336): "near the tip the
  exact depth falls as the square of the distance to it, so the last metre
  of the rarefaction is a film thinner than the threshold". With the page's
  formula h = (2c_u − x/t)²/(9g), the exact depth one metre behind the tip
  is 1/(9 × 9.81) ≈ 11 mm, above the 1 mm threshold; the exact depth falls
  below 1 mm only in the last ≈ 0.30 m (exact "last point deeper than a
  millimetre" ≈ 5.97 m against the tip at 6.264 m).
- **Action (A, wording, if confirmed):** State the definitional offset
  correctly (about 0.3 m of the comparison is the threshold, the rest of
  the lag is the scheme's), so that the reader can tell the two parts of
  the lag apart.
- **What stays:** The table, the claim label, WET = 1e-3.
- **What would have to be checked:** `ShallowWater.DamBreak.depth` for
  h_d = 0 at x = 6.264 − 1 and at the threshold; whether the table's
  "lag" is meant against the exact tip or against the exact threshold
  point.
- **Priority:** necessary (a wrong quantitative statement). **Status:**
  unconfirmed.

**Finding 7.2 (observation)**
- **Weakness:** A trend in a table left without a word.
- **Evidence:** Dam-break table, "front error (cells)": 0.03, 0.09, 0.20,
  0.26, 0.35 as the grid is refined: the error in metres stays between
  about 4 and 10 mm while the cell shrinks. The claim "within one cell of
  the exact front on every grid" holds for the grids run; the sentence
  "The front is captured within a fraction of a cell" does not say that
  the fraction grows.
- **Action (A):** One clause on the trend (the front converges in metres
  more slowly than the cell shrinks), or, if the trend says more, class E
  for a check on finer grids.
- **What stays:** The claim and the table.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** Ends on a caveat (G5).
- **Evidence:** Last prose before Limits: "The lag shrinks with the cell
  width, slowly."
- **Action (A):** A closing paragraph back to the failing dam: the wall of
  water runs at the speed the jump conditions give, the lake that must not
  move does not, and the depth never goes negative, which are the three
  things a model of real terrain needs before its flood can be believed.
- **What stays:** The lag sentence, as a clause.
- **Priority:** desirable. **Status:** unconfirmed.

The comparison is fixed before the run ("The comparison, fixed in
advance"), with the error measures named: a model for the archetype.

### 8. Exercises

No finding. The long-wave speed (with an honest account of the 3.140
against 3.132 m/s) and the closed tank (volume kept, momentum not, because
the walls push) differ in kind and both test the lesson's ideas.

### 9. Connections

No finding. "The finite-volume interface of the previous lesson" and "the
HLL flux of the previous lesson" mean FL9 in both orders; "as the fan of
the Burgers lesson showed" names FL4. Navigation: Next is FL2 by the strand,
FL6 by the curriculum (G1, G2).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Code dominates the worked examples.
- **Evidence:** Code is 45 % of the page height on desktop, the highest of
  the group; between "Worked examples" and "Limits" (8 270 px) the reader
  passes three experiment listings, one drawing listing and three module
  regions (about 4 400 px) for one figure (566 px) and three tables.
- **Action:** Covered by 5.1 and 5.2 (B); no separate change.
- **What stays:** —
- **Priority:** desirable. **Status:** confirmed (measured).

**Reading pleasure:** The physics story is good (the dam, the lake that
must stay still, the tsunami at the speed of an aircraft), and the
well-balanced idea is one of the most satisfying in the course. The page
reads heavy: the worked examples are listing after listing with the
results between them.

**Keep:** the dam opening; the column derivation of the momentum flux with
g h²/2; the lake at rest as a test "a scheme that sets a lake in motion
will invent currents in every computation over real terrain"; "The
comparison, fixed in advance"; the self-check on the harbour; the tank
exercise's account of the walls' push.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 curriculum order (FL1, FL2, FL3, FL4, FL9, FL5) contradicts the course introduction, FL2's prerequisite, FL4's "previous lesson" and the Previous/Next links | outside the pages (owner decision on `site/curriculum.yaml`) | necessary | — |
| Group | G2 wide-table caption cut at 375 px (new detail of a known site finding); four older-form figures | template; D | desirable | — |
| Group | G4 table formatting and drawing code shown whole (all but FL2) | B | desirable | — |
| Group | G5 worked examples end on a caveat (FL1, FL2, FL3, FL5) | A | desirable | — |
| FL1 | 7.1 front interpretation says "shrinks" where the column rises to one half | A | necessary | yes: sentence against the rendered column |
| FL1 | 10.1 Figure 1 placed under the front example, two thousand px after "the figure below" | C | desirable | — |
| FL1 | 6.1 no figure of the smeared front, the result the title promises | D | desirable | — |
| FL1 | 5.1 `draw_advected_pulse` whole; keep the two `advect` calls | B | desirable | — |
| FL2 | 5.1 `draw_energy_budget` selection ends inside a call | B | desirable | — |
| FL2 | 6.1 Figure 3 caption "exactly" against "small relative mismatch" | B | desirable | yes (wording) |
| FL2 | 3.1 staggered-grid cell diagram | D | desirable | — |
| FL2 | 4.2 three `\qquad` pairs scroll at 375 px (one 611 px) | B | desirable | — |
| FL3 | 5.2 `wake_run` 64 lines, a third table and number calls | B | desirable | — |
| FL3 | 5.1 Code section of five listings with no sentence | A | desirable | — |
| FL3 | 7.2 Strouhal number and periodicity from two periods | E | desirable | yes: window length against period |
| FL3 | 6.1 three-panel shear-layer figure 112 px tall on a phone | D | desirable | — |
| FL4 | 9.1 "previous lesson" (three times) means FL1, curriculum previous is FL3 | A | desirable (necessary if G1 keeps the curriculum order) | — |
| FL4 | 5.1 `draw_steepening` 51 lines before the only figure | B | desirable | — |
| FL4 | 4.2 two forms of the equation joined by `\qquad`, 530 px | B | desirable | — |
| FL5 | 7.1 "the last metre ... thinner than the threshold": exact formula gives ≈ 0.3 m | A (if confirmed) | necessary | yes: `DamBreak.depth` near the dry tip |
| FL5 | 5.1 and 5.2 four experiment functions with table calls, `draw_dam_break` whole; code 45 % | B | desirable | — |
| FL5 | 4.1 u + 2c constancy left to trust | A | desirable | — |
| FL5 | 7.2 front error in cells grows with refinement, not commented | A or E | optional | yes (observation) |

Recurring patterns: G4 (code display) and G5 (no conclusion) cover most
desirable findings; the conceptual-diagram proposals (FL2 grid cell, FL5
rebuilt face) and the front figure (FL1) are class D inside F160. Lessons
with no finding on several items: FL4 (introduction, language, intuition,
figures, exercises) and FL2 (language, intuition, a Code section that is
the group's model).

---

# F160 assessment: Fluid dynamics, part 2 (FL9, FL6, FL7, FL8, FL10)

Records of 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was changed.

**Reading order.** `site/curriculum.yaml` orders the course FL1, FL2, FL3,
FL4, **FL9**, FL5, **FL6**, **FL7**, **FL8**, **FL10**. The lessons of this
group are read in that order: FL9 (file `03-...`), FL6 (`07-...`), FL7
(`09-...`), FL8 (`08-...`), FL10 (`10-...`). FL5, the shallow-water lesson,
lies between FL9 and FL6 and is not part of this group; it and FL4 (the
Burgers lesson, FL9's predecessor) were read as neighbours only.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/fluids/<directory>/`
(built from commit `094f0c1`, the page's own "Run this experiment" names it)
were fetched with curl and read as rendered text (executed tables, claim
labels, captions, data cards, header and footer). Full-page screenshots were
taken with Playwright (Chromium) at 1280 px and 375 px and read in clipped
parts (every figure at both widths for FL6, FL7, FL10; the FL9 figure and the
equations of FL9 at 375 px; FL8 figure 1). A probe measured page height, the
height of all listings and figures, the vertical place of headings, figures,
data cards and the first paragraph, and every display equation or table wider
than its column. Sources: each `index.qmd`; the excerpted functions in
`src/pbc/fluids/` (`finite_volume`, `burgers`, `shallow_water`, `sph`, `piv`,
`vortices`, `boundary_layer`, `tsunami`) and the five experiment modules in
`src/pbc/fluids/experiments/`; the course introduction
`site/courses/fluids/index.qmd` (rendered); FL4 and FL5 as neighbours. One
independent arithmetic check was run in the scratchpad (FL6, finding 6.1), on
my own code, not the repository's.

**Measured page balance** (desktop 1280 px; phone 375 px; code = height of
all listings, the "Run this experiment" commands included):

| Lesson | Page height desk / phone | Code blocks / lines | Code share (desk) | Figures, share | Open data cards (desk / phone) | Sideways scroll at 375 px |
|---|---|---|---|---|---|---|
| FL9 | 15 857 / 22 250 px | 16 / 183 | 37 % | 1, 2.1 % | none | 5 equations, 3 tables |
| FL6 | 18 782 / 25 488 px | 17 / 282 | 47 % | 2, 3.6 % | none | 2 equations, 5 tables |
| FL7 | 33 319 / 46 134 px | 20 / 456 | 35 % | 4, 4.1 % | 5 657 / 9 066 px | 3 equations (1 also at 1280), 4 tables |
| FL8 | 33 498 / 47 216 px | 21 / 370 | 29 % | 3, 3.6 % | 4 906 / 7 369 px | 3 equations, 8 tables (3 also at 1280) |
| FL10 | 27 978 / 42 280 px | 11 / 110 | 16 % | 3, 4.5 % | 3 727 / 5 623 px | 3 equations, 10 tables (1 also at 1280) |

---

## Group and site findings

Recorded once; a lesson's record names only the instance that hurts there.

**G1. Three reading orders that disagree (site and curriculum; E).**
`site/curriculum.yaml` gives FL1 FL2 FL3 FL4 FL9 FL5 FL6 FL7 FL8 FL10. The
front-matter `order`, which drives the Previous/Next links, gives FL1 FL4 FL9
FL5 FL2 FL3 FL6 **FL8 FL7** FL10, and the course introduction's "Why the
lessons come in this order" follows the front-matter order. The header's
"lesson N of 10" counts the curriculum position. In this group: FL6 says
"lesson 7 of 10", Previous "Vortex formation and flow around obstacles"
(curriculum FL3), Next "Turbulent boundary layer measurements lab" (FL8); FL8
says "lesson 9 of 10" with Next "Cylinder wake PIV lab"; FL7 says "lesson 8
of 10" with Previous "Turbulent boundary layer measurements lab". A reader
who follows Next reads FL8 before FL7 while the header numbers them the other
way. Checked against both orders: the prose of the five lessons survives
either, because it names neighbours by subject ("the vortex lesson", "the
shallow-water lesson"); FL9's "the Burgers equation of the previous lesson"
and "the shallow-water equations of the next" hold in both orders. Action:
decide one order for the course and align `curriculum.yaml`, the front
matter and the introduction (outside the lessons). **Priority:** desirable.
**Status:** confirmed (rendered headers and pagers).

**G2. Known site findings seen again (one line each).**
- Previous/Next follow the global path, not the course: FL10's Next is "The
  Schrödinger equation".
- On a phone the opening paragraph starts 1 987 (FL9) to 2 661 px (FL10)
  down, below the metadata.
- Wide tables and listings scroll sideways at 375 px (counts in the table
  above); in FL8 three tables and in FL7 and FL10 one table each are wider
  than the column even at 1280 px.
- Older figure form: FL9 figure 1 and FL6 figure 2 are drawn with
  `plt.subplots(figsize=...)` outside `pbc.figure_language` (FL6 figure 1
  already uses `figure_style`).
- Data cards stand open in full before the first observation: FL7 two cards
  (5 657 px desk, 9 066 px phone), FL8 two (4 906 / 7 369 px), FL10 one
  (3 727 / 5 623 px), which in FL10 sits between the Requirements and the
  model.

**G3. Data figures unreadable on a phone (site, figure style; D).** The
figures of the labs and the capstone (FL7 four, FL8 three, FL10 two, drawn
for `pbc.data.plotting`-style provenance) use legend and tick text of 5.5 to
7 pt, legends below the axes, and two to four panels in about 6 inches. At
375 px they render 293 to 299 px wide; legends, tick labels and the credit
line cannot be read (screenshots `c-FL7-f4-phone.png`, `c-FL10-map-phone.png`).
This is the current data-figure style, not the older form of G2. Action:
decide centrally a phone rendering for multi-panel data figures (stacked
panels or a larger minimum text size), then redraw with the same values.
**Priority:** desirable. **Status:** confirmed.

**G4. "Connections" box with an unrelated relation (generated; E,
optional).** FL7 and FL8 both show "Viscous flow and Advection and diffusion
share their mathematics ...: The Navier-Stokes equations carry momentum ...".
Neither lab is about that relation; the box comes from course-level
relations. Action: let the box show only relations that name the lesson's own
terms, or none. **Status:** confirmed.

**Patterns (pointers, decided per lesson):**
- *Table formatting on the page*: `budget_run`, `rusanov_run` (FL9);
  `drop_run`, `conservation_run`, both exercise solutions (FL6);
  `stencil_check` (FL7); `laminar_comparison`, `hot_wire_log_law`,
  `intensity_table` (FL8); `dispersion` (FL10). In each, 30 to 45 % of the
  function is the `experiment.table(...)` call, whose caption the rendered
  table repeats.
- *Whole drawing functions on the page*: FL9 (34 lines), FL6 (47), FL7 (11,
  92, 64, 103), FL8 (107). FL10 shows none, and FL6's and FL8's other figures
  show none either: the group already has the target form.
- *Roadmap second paragraph*: FL9, FL6 (and FL10's third paragraph, kept,
  see there).
- *No closing conclusion* in the two simulation lessons (FL9, FL6); the two
  labs ("What the lab shows") and the capstone ("What the comparison
  supports") close with one, and those closings are good.
- *Earlier revisions*: none of the five lessons has been revised under the
  principles. FL9 is from F73 (2026-10-19), FL6 from F79 (2026-10-26), FL7,
  FL8 and FL10 from 2026-11-13 (Issues #454, #441, #444), all before F175
  (2026-11-14) and F116 (2026-11-19). Later commits to FL7 and FL8 (F174
  header, figure status and credit, #500) are not revisions under the
  principles.

---

## FL9, Finite-volume methods and conservation laws (`site/lessons/fluids/03-finite-volume-methods-and-conservation-laws/`)

- **Slot:** FL9, course lesson 5 of 10 (curriculum); front-matter order 3.
- **Archetype:** model or simulation (a numerical method checked against
  exact solutions).
- **Earlier revisions under the principles:** none (F73).
- **Central question:** How can a program that moves mass and momentum
  between grid cells conserve them by construction, and what does that
  guarantee and what not?
- **Answer:** Writing each cell's update as the difference of fluxes through
  its faces, one flux per face shared by both cells, makes the sum over the
  cells telescope, so every budget closes to round-off on any grid; by
  Lax-Wendroff this fixes the shock speed of a converging scheme (1.2500 m/s,
  where the non-conservative upwind scheme converges to 0.966 m/s), but it
  guarantees neither stability (the CFL runs blow up and still close their
  budgets) nor accuracy.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (second half of the second paragraph).
- **Evidence:** Introduction, second paragraph: "This lesson builds the
  method once, as an interface ... It then checks three things: that the
  budgets close to the last digits, that the step must obey the CFL
  condition, and that a scheme which is not written as a difference of fluxes
  gets the speed of a shock wrong, on every grid." The first paragraph (the
  flood model that loses water) and the first sentences of the second ("It
  does not approximate derivatives; it keeps the amount ... so what leaves one
  cell enters the next") already carry the question and the idea.
- **Action (A):** Keep the idea and the last clause as the stake (a scheme
  that is not a difference of fluxes puts a shock in the wrong place on every
  grid); cut the list of three checks.
- **What stays:** The first paragraph; the sentence on the shared interface;
  the names of the previous and next lessons.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

No finding. Plain, varied and precise; the lesson's best lines carry its
point: "conservation is not stability", "a conservative scheme can be
perfectly conservative and worthless", "a clean jump between the right
states, in the wrong place".

### 3. Physical intuition

No finding. "Why the budget closes" gives the picture (each interior face
appears twice and cancels) before and after the summed equation, and the
Riemann problem is introduced by the question "What flux crosses a face
during a step?".

### 4. Mathematics

No finding. The integral form is derived from the fundamental theorem with
the one approximation named ("approximates only the time integral of the
flux"); the telescoping sum is shown; the non-trivial results that are only
quoted (the TVD property, the Lax-Wendroff theorem, the HLL formula) are
named as such and used for what they say.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_conservative_and_not` (34 lines) between the claim on
  the comparison and Figure 1 ("Conservative and non-conservative schemes",
  830 px at 1280). Read first: it calls `riemann_solution`, `conservative`
  and `nonconservative`, all stated in the caption and the sentence after the
  figure ("the reference is the exact solution of the Riemann problem"); it
  computes nothing else.
- **Action (B):** `source_link(experiment.draw_conservative_and_not,
  figure=True)` under the figure.
- **What stays:** Figure, caption, alt text, the sentence after it.
- **Priority:** desirable. **Status:** confirmed (listing on the page).

**Finding 5.2**
- **Weakness:** Table formatting on the page (group pattern).
- **Evidence:** `budget_run` (33 lines): after the loop that computes the
  relative residual and the `assert worst < BUDGET_BOUND`, 15 lines of
  `experiment.table(...)` with a caption that the rendered table repeats word
  for word below it. Same in the solution `rusanov_run` (45 lines).
- **Action (B):** An exact selection of `budget_run` from the loop to the
  `assert`, the table behind "Full function"; in `rusanov_run`, the loop over
  the two fluxes.
- **What stays:** The `assert` (the claim rests on it), the scaling
  `np.abs(totals[0]) + 1.0` that defines "relative", `interface_fluxes`,
  `conservative_update`, `evolve`, `nonconservative_step` and `nonconservative`
  shown whole (they are the method and the measured mass creation).
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3 (observation)**
- **Weakness:** Block whose details the page does not read.
- **Evidence:** `hll_flux` (27 lines, Code section) uses the Roe average and
  Einfeldt speeds and guards dry states; the prose says only "with the wave
  speeds of Einfeldt; its equations are derived in the next lesson". The point
  here, that a system plugs into the shared interface by a function of a left
  and a right state, is made by its signature and its last statement.
- **Action (B):** An exact selection of the header and the final
  `np.where(...)` (the three cases of the HLL formula in the prose), with the
  speeds behind "Full function"; or leave it whole for FL5.
- **What stays:** The HLL formula in the prose; the listing in FL5 if it is
  shown there.
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures

No finding at lesson level (older figure form: G2). Figure 1 answers the
question it follows and is read after it ("nothing in the picture of the
non-conservative one looks wrong").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends without a conclusion (on a provenance sentence).
- **Evidence:** Last prose before Limits: "The data are simulated on two
  hundred cells, and the reference is the exact solution of the Riemann
  problem." The answer to the opening (a model that loses water gives wrong
  answers however fine its grid) is spread over the claims and the
  self-check.
- **Action (A):** End the worked examples with a short paragraph that returns
  to the flood model: written as fluxes, the scheme cannot lose water and puts
  shocks at the speed conservation fixes; whether it is stable and accurate
  are the two questions the CFL run and the grids answer separately. Keep the
  provenance sentence before it.
- **What stays:** All claims, numbers, the figure.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** No deliberate moment before the result that carries the
  counterintuitive point.
- **Evidence:** "Conservative and non-conservative" (Explanation) already
  says the non-conservative scheme converges "to a shock at another speed";
  the table and figure then show it. The learner is never asked which way.
- **Action (A):** One question before the comparison table: faster or slower
  than the Rankine-Hugoniot shock, given that the scheme does not conserve
  u across the jump? The claim then answers it.
- **What stays:** The explanation and the claim.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises

No finding. Two exercises of different kinds, both on the central idea:
another Riemann solver keeps the shock speed because the speed "is not theirs
to choose", and the same upwind difference written as a flux recovers 1.2500
m/s.

### 9. Connections

No finding. It names what it takes (the Riemann problem and the Godunov flux
of the Burgers lesson) and what the next lesson does with it (the
shallow-water equations, positivity of the depth). Both hold in either
reading order (G1).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The lesson's central equation cut off at phone width.
- **Evidence:** At 375 px the exact integral update ("The integral form") is
  588 px wide in a 318 px column: only the integral over the right face is
  visible, the minus sign and the left face are off-screen; the budget
  equation ("Why the budget closes") is cut after "F_left end −" (screenshot
  `c-FL9-phone-eq.png`).
- **Action (B):** Write both as two-line aligned equations (the two face
  integrals on separate lines; the budget with the boundary term on a second
  line).
- **What stays:** Both equations as they read.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 37 % of the desktop height, one figure; the order on screen is
the order of the argument.

**Reading pleasure:** High for its length: a short, tight argument from a
flood model to a theorem, with sentences that land the point. What hurts is
the listing of table formatting and the drawing code between the last result
and its figure, and the end on a provenance line.

**Keep:** the flood-model opening; the telescoping argument in words;
"conservation is not stability"; the CFL table with its blow-up and the
sentence on "perfectly conservative and worthless"; the measured mass
creation equal to the speed difference times the jump, which explains why the
shock is slow; the self-check that separates conservation, stability and
accuracy.

---

## FL6, Particle-based fluid simulation (`site/lessons/fluids/07-particle-based-fluid-simulation/`)

- **Slot:** FL6, course lesson 7 of 10; front-matter order 7.
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none (F79).
- **Central question:** Can a fluid with a free surface be computed as
  particles that carry its mass, so that the surface takes care of itself,
  and what does that cost against a grid?
- **Answer:** Yes: SPH with a smoothing kernel and a symmetric pair force
  follows the exact semi-axes of the elliptical drop within one per cent with
  no surface tracked, keeps momentum to round-off and angular momentum and
  energy to the order of the time step; but particle sums converge only on
  ordered particles, so at a fixed number of neighbours the error stops
  falling with the spacing.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph that gives the answer before the question
  is felt.
- **Evidence:** Second paragraph: "It reads fields from the particles with a
  smoothing kernel, writes the pressure force ..., and runs a drop ... Then it
  measures what the method conserves exactly and what only approximately, and
  where it falls behind the grid of the previous lessons: a particle estimate
  of a derivative converges only while the particles stay orderly."
- **Action (A):** Keep one sentence of what the lesson gives the reader (a
  method with no surface to track, and a check against an exact drop), and
  leave the result on disordered particles to the first worked example.
- **What stays:** The first paragraph ("Where there are particles there is
  fluid ... the free surface takes care of itself").
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

No finding. "A particle method remembers its initial arrangement, a grid does
not have one" is the kind of interpretation the voice guide asks for.

### 3. Physical intuition

No finding in the text: the opening gives the picture (fluid as a crowd of
particles), and the pair force is explained by its geometry ("both lie on the
line between them") before its consequence.

**Finding 3.1 (observation)**
- **Weakness:** No picture of the method's one new object.
- **Evidence:** "Fields from particles" and "The equations of motion" describe
  a kernel of reach 2h, the neighbours within it, and a pair force along the
  line between two particles, in words and sums only.
- **Action (D):** A conceptual diagram (Diagram Design): one particle, its
  kernel circle of radius 2h, a few neighbours, and one pair with equal and
  opposite forces on the line between them.
- **What stays:** The equations and the text.
- **Priority:** optional. **Status:** unconfirmed.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the reference solution of the main
  check).
- **Evidence:** "The elliptical drop": "The momentum balance along each axis
  at the surface gives the exact motion," followed by
  dA/dt = A²(b² − a²)/(a² + b²). The step is short and non-trivial: with
  u = Ax, v = −Ay and P = P0(1 − x²/a² − y²/b²), Euler's equation gives
  A' + A² = 2P0/(ρa²) and −A' + A² = 2P0/(ρb²), and eliminating P0 gives the
  equation (I checked it). Everything in the drop's claim rests on it.
- **Action (A):** Show these two lines, or cite the source of the solution.
- **What stays:** The equation, the code of `elliptical_drop`, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_elliptical_drop` (47 lines, 1 141 px at 1280) between
  the drop's claim and Figure 2. Read first: its only calculation is
  `elliptical_drop(drop_snapshots[1:], ...)` for the dashed outlines, stated
  in the caption ("the exact ellipse at each time").
- **Action (B):** `source_link(experiment.draw_elliptical_drop, figure=True)`.
- **What stays:** Figure, caption, alt text.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page; the lesson's code share is the
  highest of the group (47 %).
- **Evidence:** `drop_run` (44 lines) and `conservation_run` (46 lines), each
  about 40 % `experiment.table(...)` and `experiment.number(...)`; the same in
  the two exercise solutions.
- **Action (B):** Exact selections of the computing lines.
- **What stays:** In `drop_run`, the rescaling `a, b = a / a0 * RADIUS, b /
  b0 * RADIUS` (a transformation the semi-axes depend on; the table caption
  states it, the prose does not) and the `assert` with its 1 % and 2 %
  bounds; in `conservation_run`, the momentum `assert`, the relative changes
  and the heat; `kernel`, the annotated selection of `accelerations`, and
  `step` as they are (they are the method, and the notes on the pair force are
  exemplary).
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3 (observation)**
- **Weakness:** Long listing of a reference integrator whose method is not the
  point.
- **Evidence:** `elliptical_drop` (37 lines): a docstring that repeats the
  prose equations, then a hand-written classical RK4 loop.
- **Action (B):** An exact selection of the inner `rate` function (the
  equation and the code side by side), the loop behind "Full function".
- **What stays:** The function and its docstring in the source.
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1 (SCIENTIFIC)**
- **Weakness:** The grid reference of the derivative comparison looks a
  factor 2π too large, so "the grid and the lattice fall together" may be an
  artefact.
- **Evidence:** `gradient_errors` (shown on the page, line 121):
  `central = k**2 * (1.0 - np.sin(k * spacing) / (k * spacing))`, beside the
  comment "The central difference of sin(k x) has the relative error 1 −
  sin(k dx)/(k dx)". The largest value of the gradient is k (the table
  caption says so), so the largest absolute error should be k times the
  relative error, not k². The table gives 0.646, 0.162, 0.041 for the grid;
  an independent check (central differences of sin(kx)cos(ky) on a lattice,
  largest error in the middle square, my own script) gives 0.100, 0.026,
  0.0064, which is k(1 − sinc), and k² gives the page's values. If so, the
  particles on a lattice (0.732, 0.199, 0.055) are about seven times less
  accurate than the grid at the same spacing: the order statement of the
  claim ("converges at second order, like the central difference of a grid")
  holds, but Figure 1 and its alt text ("The grid's central difference and the
  particles on a lattice fall together") and the caption's "particles converge
  like a grid" read as equal accuracy.
- **Action (E):** Separately scoped: check the formula against the
  derivation, correct it if wrong, and re-read the table, the figure, the alt
  text and the caption; the Limits sentence on grid and particles depends on
  it too (7.2).
- **What stays:** The three particle columns, the lattice order 1.9, the
  claim's statement about disordered particles.
- **Priority:** necessary. **Status:** unconfirmed (the code line is
  observed; the arithmetic is mine and needs the owner's check).

**Finding 6.2**
- **Weakness:** Figure not legible at phone width (older figure form, G2).
- **Evidence:** Figure 2 (three panels, `figsize=(7.6, 2.6)`) is 299 × 107
  px at 375: the dashed exact outlines, on which the caption's conclusion
  rests, and the columns of particles cannot be seen (screenshot
  `FL6-phone-13.png`).
- **Action (D):** Redraw with the figure language, panels stacked or larger
  on a narrow screen; same values.
- **What stays:** Snapshots, outlines, caption, alt text, status.
- **Priority:** desirable. **Status:** confirmed.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a detail; the conclusion stands in Limits.
- **Evidence:** Last prose before Limits: "The viscosity turned a fraction
  0.050 of the energy into heat, the same for every step: it is a property of
  the equations, not of the step." The answer to the opening question (where a
  particle method earns its place) is the last clause of the Limits bullet
  "Nothing here is measured": "a particle method earns its place where
  surfaces fold and tear."
- **Action (A):** A closing paragraph before Limits: the drop's surface came
  for free and the drop matched its exact shape; conservation holds by
  structure; the price is convergence that needs orderly particles.
- **What stays:** The Limits bullets.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** A comparison asserted beyond the lesson's evidence.
- **Evidence:** Limits, "Nothing here is measured": "The comparison with a
  grid is for one derivative, not for a flow; on the shear layers and the wake
  of the previous lessons a grid is far more accurate for the same cost". No
  run of the page compares cost or accuracy on a flow.
- **Action (A):** Restore the scope: mark it as an expectation with a source
  or a not-verified span, or cut "far more accurate for the same cost".
- **What stays:** The first sentence and "a particle method earns its place
  where surfaces fold and tear".
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

No finding. Two exercises of different kinds, each on a stated limit
(compressibility against the Mach number; a longer stretch and the kernel's
reach), and both solutions interpret the numbers.

### 9. Connections

No finding. It names what it takes: the incompressibility of the grid
lessons, the leapfrog of the mechanics lessons and why the midpoint method is
used instead. Pager: Previous and Next point to FL3 and FL8 (G1).

### 10. The rendered page

No further finding. Code is 47 % of the desktop height (items 5.1, 5.2):
each of the two drop results sits between a long experiment function and, for
the figure, a long drawing function. Three tables scroll at 375 px (538 to
583 px in 318).

**Reading pleasure:** The opening is one of the best of the course (a wave on
a beach, a knocked-over glass, "the free surface takes care of itself"), and
the drop figure is a pleasure. The middle reads like a code walk-through: four
listings in a row before the first example and two long functions per
result.

**Keep:** the opening; the pair force explained by its line of action; the
time-stepping paragraph that says why RK keeps momentum and not angular
momentum; the annotated selection of `accelerations`; the drop figure and "a
particle method remembers its initial arrangement"; the self-check on what
conservation shows.

---

## FL7, Cylinder wake PIV lab (`site/lessons/fluids/09-cylinder-wake-piv-lab/`)

- **Slot:** FL7 ("Experimental: particle image velocimetry"), course lesson 8
  of 10; front-matter order 9.
- **Archetype:** measured-data investigation, with a numerical check of the
  method (stencils) first.
- **Earlier revisions under the principles:** none (#454; later the F174
  header and the figure-status rollout).
- **Central question:** Does a measured cylinder wake shed the street of
  alternating vortices that the vortex lesson computed, at what frequency and
  how well known, and what do the Strouhal numbers of two experiments say
  about that lesson's expectations?
- **Answer:** Yes: the vorticity half a period later, reflected and
  sign-flipped, correlates at 0.68 (as a whole period later, 0.67), v
  oscillates at f and u at 2f, and f = 0.8887 ± 0.0028 Hz against the
  published 0.889 Hz; St = 0.194 lies between the stable-range and the
  irregular-range fits, with the unknown free-stream speed the larger
  uncertainty; the hot-wire runs show that blockage raises St, and the simple
  continuity correction over-corrects.

### 1. Introduction

No finding. It starts from where the reader was (the computed street and the
biases the vortex lesson named), says what PIV is in one sentence of physics,
and ends on three real questions.

### 2. Language

**Finding 2.1**
- **Weakness:** Vague reference.
- **Evidence:** "The Strouhal number", end: "The measured St lies above the
  top of the stable-range fit ... and below the irregular-range fit; the data
  do not decide between the explanations." Which explanations is left to the
  reader (the unknown D and U, the finite cylinder in water, or the regime).
- **Action (A):** Name them in the clause.
- **What stays:** The claim and its numbers.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition

No finding. "The street and its frequency" turns the picture of the street
into three predictions for a probe (v at f, u at 2f, the reflection
symmetry) before any data; the lab then tests each.

### 4. Mathematics

No finding. The truncation coefficient 17/30 and the noise gains 1 and
√(1/5) follow from the stated rule s√(Σc²)/d and are checked numerically on a
Lamb-Oseen vortex and on seeded noise.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (three long functions).
- **Evidence:** `draw_wake_keyframes` (92 lines, 2 217 px at 1280),
  `draw_shedding` (64 lines, 1 548 px) and `draw_strouhal` (103 lines, 2 480
  px), each directly before its figure: about 6 200 px, a fifth of the page.
  Read first: `draw_shedding` calls `cylinder_wake.spectrum` (stated: "The
  spectra are of the whole unfiltered series"); `draw_strouhal` computes
  `St (1 − D/W)` (also the table's last column) and draws the fitted line
  (stated in the claim); `draw_wake_keyframes` draws the mean and its
  streamlines (stated after the figure). Nothing a conclusion rests on would
  be hidden.
- **Action (B):** `source_link(..., figure=True)` for the three; the 11-line
  `draw_vorticity_stencils` may stay or go the same way.
- **What stays:** The four figures, captions, alt texts, credits; the
  sentences after each figure that state the processing.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2 (observation)**
- **Weakness:** Table formatting on the page (group pattern).
- **Evidence:** `stencil_check` (44 lines), 12 of them the table.
- **Action (B):** Exact selection of the two loops and the noise gains.
- **What stays:** The stencils region, `vorticity`, `shedding_frequency`,
  `block_peaks`, the choices region, `street_symmetry`,
  `crossing_frequency` (the analysis the claims rest on, well chosen).
- **Priority:** optional. **Status:** confirmed.

### 6. Figures

No finding at lesson level (phone legibility: G3). Each figure follows its
question and is read after it; the vorticity colour maps say "false colour",
the mask is grey and named, the models are dashed and labelled as such.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (archetype).
- **Evidence:** The first picture of the measured wake is Figure 1 at 15 859
  of 33 319 px (desktop) and 23 922 of 46 134 px (phone), after the
  Assumptions, four Explanation sections, five listings, the stencil check
  and two data cards opened in full; and it is a comparison of two stencils,
  a processing choice, before the reader has seen the street.
- **Action (C):** Show one observation as the record gives it near the
  opening (for example the raw v trace at the 2 D probe, already the grey
  curve of Figure 3, or one frame of the velocity vectors), with one sentence
  on what is visible without any model; the lineage after it stays in order.
  If no existing figure fits, a first-look panel of the record's v is class
  D.
- **What stays:** The order of the processing (stencil check, vorticity,
  symmetry, frequency, St); every claim.
- **Priority:** desirable. **Status:** confirmed (positions measured).

### 8. Exercises

No finding. Two kinds: a scaling with the reason St might not stay (blockage
and end effects, both from the lab), and aliasing, a processing pitfall of the
frequency measurement itself.

### 9. Connections

No finding. It names what it takes from the vortex lesson (the street, the
crossing method reused "as it is", Roshko's stable-range fit, the blockage
bias) and tests each. On the shared PIV ground with FL8, see FL8, 9.1.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Display equation wider than the column on desktop.
- **Evidence:** The five-point least-squares stencil ("Vorticity from a
  grid") is 662 px in a 644 px column at 1280 px and 662 in 318 at 375.
- **Action (B):** Split it after the fraction (the stencil, then "= f′(x) +
  17h²/30 f‴(x) + …" on a second line).
- **What stays:** The equation.
- **Priority:** optional. **Status:** confirmed.

Balance: the longest page of the group with FL8 (33 319 px desktop, 46 134
phone); code 35 %, data cards 17 % of the desktop height, figures 4 %. The
order on screen is the lineage, but the reader reaches the wake halfway down.

**Reading pleasure:** A real investigation that reads like one: three
predictions, each tested, an honest look at whether the error bars are honest,
and a closing that says exactly what the lab shows. What hurts is the length
before the first look at the wake, and the claim sentences that pack six to
eight numbers each (the vorticity and Strouhal claims), which are hard to
read but are claim text and stay.

**Keep:** the explanation of what PIV is and that the mask is "a mask and not
data"; the three predictions of the street; the stencil trade "stated, not
chosen here"; the reflection-symmetry test with its two controls (+0.06,
+0.03); "Are the blocks independent?", which tests its own error bar; the
partly-blockage reading of the hot-wire runs and the over-correcting
continuity model; "What the lab shows"; the aliasing exercise.

---

## FL8, Turbulent boundary layer measurements lab (`site/lessons/fluids/08-turbulent-boundary-layer-measurements/`)

- **Slot:** FL8 ("Experimental: real turbulence or flow measurements"),
  course lesson 9 of 10; front-matter order 8.
- **Archetype:** measured-data investigation, with a model (the Blasius
  layer) built and checked first.
- **Earlier revisions under the principles:** none (#441; #500 for a
  figure's uncertainty; the F174 header).
- **Central question:** How far is a real turbulent boundary layer from the
  laminar layer that the course's equations predict, what replaces the laminar
  profile, and do two facilities agree on that law?
- **Answer:** Far: 4 to 7 times thicker, 7 to 11 times the skin friction, a
  shape factor near 1.35 against 2.59; in wall units the profiles collapse
  onto the viscous sublayer and the log law, with κ about 0.4 and an
  uncertainty of a few hundredths set by the fit window, not by the number of
  points; the second record agrees partly because its processing makes it
  agree, and the outer-layer turbulence intensities agree to a few per cent.

### 1. Introduction

No finding. It names what the earlier lessons could not show (vortex
stretching, the thin wall layer), turns it into a physical situation (air at
rest on the wall, the stream's speed a short distance away) and asks three
questions that the lab answers in order.

### 2. Language

No finding. The register suits a careful lab ("This agreement is partly
imposed, and the lab does not count it as a second test of the law"); the
not-verified spans are used for general statements, as the rules ask.

### 3. Physical intuition

No finding. The log law is reached by a scale argument in words ("where
neither the viscous length nor the layer thickness can matter, the velocity
gradient can only scale as u_τ/y"), and the turbulent result is tied to the
mechanism ("eddies carry momentum towards the wall far faster than viscosity
can").

### 4. Mathematics

No finding. The boundary-layer approximation, the similarity variable and the
scaling that removes the shooting search are motivated; the Blasius
substitution itself is quoted, which is acceptable for a lab whose question is
the comparison.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_outer_profiles` (107 lines, 2 576 px at 1280) between
  "The profile shows the same thing in its shape." and Figure 1. Read first:
  its calculations are the scaling by each profile's own δ99
  (`y / tudelft_delta99(piv)`, `series.x * s.delta / hot_wire_delta99(s)`)
  and the PTV-PIV splice; both are stated in the prose ("The lab therefore
  scales both records by a δ99 it reads from each profile", "the TU Delft PTV
  points below the first PIV point, then PIV").
- **Action (B):** `source_link(..., figure=True)`; optionally a four-line
  exact selection of the two scaling statements, since the outer collapse
  depends on them.
- **What stays:** Figure, caption, alt text, the two sentences that state the
  scaling and the splice.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (group pattern).
- **Evidence:** `laminar_comparison` (42 lines), `hot_wire_log_law` (46),
  `intensity_table` (37): 13 to 17 lines each of `experiment.table(...)`.
- **Action (B):** Exact selections of the computing lines.
- **What stays:** In `laminar_comparison`, `cf = 2.0 * (piv.Utau /
  piv.Uinf) ** 2` and the three ratios; `tudelft_log_law` and
  `neighbour_correlation` shown whole (the fit and the test of its error, the
  heart of "Are the errors honest?"); the model functions of
  `pbc.fluids.boundary_layer`.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding at lesson level (phone legibility: G3). Figure 2 puts the
residuals of each fit below the profiles on the same axis, which is what the
next section reads; Figure 3's caption says why the statistical bounds are
not drawn.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (archetype).
- **Evidence:** The first figure of a measured layer is at 20 650 of 33 498
  px (desktop, 62 %) and 28 661 of 47 216 px (phone); before it come the
  Assumptions, five Explanation sections, seven listings, the Blasius check,
  two open data cards and two tables. The opening's question (how far is a
  real layer from the laminar one?) waits half the page for its first
  picture.
- **Action (C):** One measured TU Delft profile, U/U∞ against y as the file
  gives it, with a sentence on what it shows without any model (steep at the
  wall, flat over most of the layer), near the opening; the lineage after it
  unchanged. If no existing figure fits, the first-look panel is class D.
- **What stays:** The model check before the comparison; every claim.
- **Priority:** desirable. **Status:** confirmed (positions measured).

**Finding 7.2**
- **Weakness:** A rendered range with equal ends.
- **Evidence:** Claim in "Turbulence intensity": "the mean of the TU Delft
  PIV profiles exceeds that of the hot wire by 0.3 to 0.3 percentage points
  at each height". (The table gives gaps of 0.28, 0.32 and 0.34.)
- **Action (B):** Show the range with one more digit, or a single value when
  both ends round alike; the executed numbers and the claim's content do not
  change (the owner may class it E because it touches the claim's text).
- **What stays:** The numbers, the scope, "at most 6 per cent".
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

No finding. Both turn a number of the lab into physical sense: the viscous
sublayer thinner than one PIV spacing (why PTV is added), and a laminar plate
of 70 m against the turbulent 6.8 m.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected where it matters (the PIV lab).
- **Evidence:** "Are the errors honest?" finds neighbouring residuals
  correlated by 0.88 or more and explains it with a not-verified span: "The
  PIV averages the velocity over an interrogation window ..., and points
  spaced more closely than such a window share part of it". The cylinder-wake
  PIV lab (FL7, its curriculum predecessor) explains interrogation windows
  that "overlap by half" and measures exactly this, "neighbouring fluctuations
  of u correlate at 0.85". FL8 does not name it; it introduces PIV from
  scratch.
- **Action (A):** One clause pointing to the PIV lab's measurement of
  correlated neighbouring vectors where the mechanism is named (the span stays
  not verified for this record). Which lab comes first must be settled with
  G1.
- **What stays:** The not-verified marking and the claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the columns the next claim uses.
- **Evidence:** The log-law table (nine columns) is 891 px wide, wider than
  the column even at 1280 (793 px) and at 375 (318 px); its last columns,
  "correlation of neighbouring residuals" and "independent points they are
  worth", which "Are the errors honest?" reads, are off-screen on a phone.
  The records table (873 px, ten columns) behaves the same.
- **Action (C):** Split the log-law table into the fit (κ, B, the window
  range) and the error check (standard error, correlation, independent
  points), recording the executed-output diff.
- **What stays:** Every number.
- **Priority:** desirable. **Status:** confirmed.

Balance: 33 498 px desktop, 47 216 phone; code 29 %, data cards 15 %, figures
3.6 %. Eight tables scroll on a phone (G2).

**Reading pleasure:** The strongest arc of the group: the laminar prediction
fails by factors, a law of scales replaces it, the lab then asks whether its
own error bars are honest and refuses to count an agreement it partly made.
What lowers the pleasure is the long road to the first measured profile and
the very wide tables.

**Keep:** the opening that starts from what the 2-D solvers cannot show; "The
equations of the Navier-Stokes lesson are not wrong here; their laminar
solution is"; the shape-factor comparison across two facilities; "Are the
errors honest?" with the effective number of points; the **partly imposed**
paragraph and the self-check built on it; "What the lab shows".

---

## FL10, Applied capstone: reconstructing the 2025 Kamchatka tsunami (`site/lessons/fluids/10-reconstructing-the-2025-kamchatka-tsunami/`)

- **Slot:** FL10, course lesson 10 of 10 (applied capstone); front-matter
  order 10.
- **Archetype:** engineering design or capstone (an applied model compared
  with measurements).
- **Earlier revisions under the principles:** none (#444).
- **Central question:** Can the course's shallow-water equations, on the real
  ocean floor and started from a published fault model, say when the 2025
  Kamchatka tsunami reached two deep-ocean stations and how high it was, and
  how would we know?
- **Answer:** After still water, exact linear waves, the budget, the step
  limit, the boundaries and the grid study, the model reproduces the order of
  the waves and the arrival to within minutes (within its spread at 21416,
  early at 21415 with the gap not established), but its crest does not
  converge and does not agree, and the residuals are many times the records'
  noise: the missing dispersion and the source dominate.

### 1. Introduction

No finding. A concrete event, a question in the reader's terms ("say when the
wave reached the two stations and how high it was? And how would we know
whether the answer is right?"), and the credibility boundary at once in a
labelled box. The third paragraph lists the checks, but for a capstone it
states the order of trust the page keeps; it is not a fault here.

### 2. Language

**Finding 2.1**
- **Weakness:** A reason the reader cannot reconstruct.
- **Evidence:** "Grid refinement": "(the whole domain at that resolution would
  take about a minute)", and Limits: "A run of the whole domain at 4′ takes
  about a minute and is not part of the page or its checks". A reader
  wonders why a one-minute run is left out.
- **Action (A):** Give the reason (the page's render budget) once, in
  Limits, and drop the parenthesis.
- **What stays:** The 4′ run on the smaller domain; the not-verified block.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition

No finding. "Water at rest on unequal faces" explains the second imbalance on
a sphere by the pressure on faces of different lengths before the source term;
"Second order" says what the limiters do to a crest in words.

### 4. Mathematics

No finding. The steps that carry the capstone are shown (cell areas and face
lengths, the face-length source, the 2-D step condition, the Hankel transform
of the radial benchmark); the limit of the step is measured, and said to be.

### 5. Displayed code

No finding. Four blocks in the Code section, each the method (`sphere_grid`,
`fluxes_and_source`, the limiter, the timing of the source); no drawing code;
code is 16 % of the page. The solution `dispersion` (42 lines) carries table
formatting (group pattern), optional.

### 6. Figures

No finding at lesson level (phone legibility: G3). The map says "A computed
field, not a map of observed heights"; the comparison puts the record solid,
the models dashed, the window shaded and the residuals below.

### 7. Experiments and results

**Finding 7.1 (observation)**
- **Weakness:** Decision checked against a criterion the brief does not
  name.
- **Evidence:** The Requirements fix the metric (arrival, crest, residual)
  and the noise floor. The verdict on the arrival ("What the comparison
  supports": "agrees with the record within the spread of the model, 2.6
  min") uses the model's spread from the uncertainty table, which appears
  only after the comparison table and is not named in the Requirements.
- **Action (E):** Separately scoped, since the Requirements are a
  registration: decide whether the spread was part of the plan and, if so,
  name it there for a later revision; otherwise keep the verdict's wording.
- **What stays:** The Requirements as registered, the tables and the claim.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** A lower bound stated for the crest only.
- **Evidence:** After the uncertainty table: "the grid's share is a lower
  bound for the crest, whose changes do not shrink". At 21415 the arrival's
  changes hardly shrink either (+2.10, then +1.91 min, grid-study table), and
  the model's arrival there moves towards the record with each refinement;
  the claim then says the 21415 gap "is not established", which is the right
  reading but rests on that.
- **Action (A):** Extend the scope of the sentence to the arrival at 21415.
- **What stays:** The table, the claim, its verdict.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC)**
- **Weakness:** An interpretation that rests on a period the page does not
  give.
- **Evidence:** Solution of "How much does dispersion matter?": "Waves of the
  long periods of the recorded crests lose at most 0.4 min". 0.4 min is the
  20-minute row; the 10-minute row gives 1.0 and 1.8 min. The page does not
  state the period of the recorded crests. A rough reading of the records'
  half-crest-to-crest times (2.3 and 2.6 min, a sixth of a period for a sine)
  suggests periods of about 14 to 16 min, between the two rows.
- **Action (A or E):** State the period on which "long" rests (from the
  records), or word the sentence for the 20-minute row; check the period
  first.
- **What stays:** The table and the conclusion that short waves of a narrow
  source fall minutes behind.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

No finding. It names exactly what it takes: the finite volumes of FL9, the
hydrostatic reconstruction and the first-order scheme of FL5 (as the baseline
in the benchmark table), and extends each. Next leaves the course (G2).

### 10. The rendered page

No further finding beyond the site findings. The data card (3 727 px
desktop, 5 623 phone) and the inputs table stand between the Requirements and
the model, so on a phone 8 160 px separate the brief from the model (G2);
ten tables scroll at 375 px. Code is 16 %, the lightest page of the group.

**Reading pleasure:** Gripping: a real event, a model built in the open, and
a verdict that says where the model fails and why. The page invites reading
to the end. It is long, and the open data card breaks the brief on a phone.

**Keep:** the opening on the event and the double question; the credibility
box; the Requirements fixed before any run; the copied-ghost-cell boundary
that drains 1 728 km³ while the budget still closes ("The boundary is a choice
that can fail"); the grid study that shows the crest has not converged; "What
the comparison supports", walked against the metric; the self-check on
verification and validation ("A match on a coarse grid is two errors
cancelling").

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| FL9 | 7.1 No closing conclusion; ends on a provenance line | A | desirable | |
| FL9 | 10.1 Integral-form and budget equations cut off at 375 px | B | desirable | |
| FL9 | 5.1 / 5.2 Drawing function and table formatting on the page | B | desirable | |
| FL9 | 1.1 Roadmap list in the second paragraph | A | optional | |
| FL6 | 6.1 Grid error column a factor 2π too large (k² for k); "grid and lattice fall together" | E | necessary | **Yes**: check `gradient_errors` line 121, table, figure, alt text, caption |
| FL6 | 7.2 Limits: "a grid is far more accurate for the same cost", not shown | A | desirable | **Yes** (scope) |
| FL6 | 4.1 Exact elliptical-drop equation left to trust | A | desirable | |
| FL6 | 5.1 / 5.2 / 6.2 Drawing and table code (47 % code); drop figure illegible on a phone | B, D | desirable | |
| FL7 | 7.1 First view of the wake halfway down, and it is a stencil comparison | C (D) | desirable | |
| FL7 | 5.1 Three drawing functions, 259 lines, a fifth of the page | B | desirable | |
| FL7 | 2.1 "the explanations" unnamed | A | optional | |
| FL8 | 7.1 First measured profile at 62 % of the page | C (D) | desirable | |
| FL8 | 7.2 "0.3 to 0.3 percentage points" | B (or E) | desirable | |
| FL8 | 9.1 PIV window correlation not tied to the PIV lab's measurement | A | desirable | |
| FL8 | 5.1 / 10.1 107-line drawing function; log-law table hides its error columns | B, C | desirable | |
| FL10 | 8.1 "long periods of the recorded crests lose at most 0.4 min": period not given | A or E | optional | **Yes** (check the records' crest period) |
| FL10 | 7.2 Grid share a lower bound also for the arrival at 21415 | A | optional | **Yes** (scope) |
| FL10 | 7.1 Verdict uses the model's spread, not named in the Requirements | E | optional | |
| Group | G1 Three disagreeing orders (curriculum, front matter and introduction, header count); FL8 before FL7 by Next | E | desirable | |
| Group | G3 Multi-panel data figures unreadable at 375 px | D | desirable | |
| Group | G4 Unrelated generated "Connections" relation (FL7, FL8) | E | optional | |

Recurring patterns for central decisions: table formatting on the page (all
five), whole drawing functions (FL9, FL6, FL7, FL8; FL10 is the model to
follow), the late first observation in both labs, and the missing closing
conclusion in the two simulation lessons.
