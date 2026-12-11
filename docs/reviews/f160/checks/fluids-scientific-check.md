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
