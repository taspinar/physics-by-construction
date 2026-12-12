# Astrophysics: independent scientific check of review findings

Repository state: `main` at 094f0c1. Read-only check; nothing in the
repository was changed. Published pages fetched with curl on 2026-12-09.
Scripts of the small computations are beside this file
(`ast1_escape.py`, `ast3_lens.py`, `ast10_coll.py`, `ast9_maxdisk.py`), run
with `uv run --locked python` (each a few seconds).

Findings checked: the "SCIENTIFIC" findings and the plain-error rows of the
two readers' records (`f160-r12/astrophysics-part1.md`: AST1 2.1, AST1 7.2,
AST3 7.1; `f160-r13/astrophysics-part2.md`: AST9 2.1) and the two AST10
findings named by the caller (AST10 1.1, AST10 6.1). No further scientific
or plain-error finding was marked in either record; one additional point
found during the check is listed under AST10 6.1 (the claim's scope).

## Summary

| # | Finding | Classification | Affected | Changes claim / equation / value / output / code | Confidence |
|---|---|---|---|---|---|
| 1 | AST1 `divergence` docstring 1e-6, 1e-3, 0.1 | confirmed error | docstring of displayed code | code (docstring text only); no claim, value or output | high |
| 2 | AST1 self-check "the kind of outcome both runs agree on can be [trusted]" | wording too wide | self-check correct choice and its feedback / solution | no (prose of the self-check only) | medium-high |
| 3 | AST3 three lens light curves "Numerically verified" | unclear explanation | prose around the claim; the claim's evidence; (reader's "derived property" type does not exist) | no for the smallest correction; yes (code, output) if the curves are recomputed from each lens's track | high |
| 4 | AST10 "every later lesson ..., from orbits to cosmology, relies on" Newton | confirmed error | introduction prose | no | high |
| 5 | AST10 conserved momentum drawn as `axhline(0)` | wording too wide | figure series and legend, claim scope ("observers from -0.95 c to 0.95 c") | yes either way: code + figure, or the claim's scope attribute | high |
| 6 | AST9 "Υ at 1.09, at the galaxy's maximum disk of 1.07" | unclear explanation | claim span text | yes: claim text (one word or a clause); no value, output or code for the smallest form | high |

---

## 1. AST1: the `divergence` docstring

**Evidence.** `src/pbc/astrophysics/experiments/three_body_problem.py`
l. 258 to 260, shown whole on the page (cell `divergence-run`, via
`excerpt(experiment.divergence)`):

> "first differ from the reference run by 1e-6, 1e-3, and 0.1"

l. 263: `thresholds = [1e-4, 1e-2, 1e-1]`. The published table shows rows
1e-04, 1e-02, 1e-01 (46.0 / 33.7, 56.9 / 45.8, 60.6 / 47.4). The published
page shows the wrong docstring verbatim (checked by curl).

**Classification: confirmed error.** The docstring contradicts the code two
lines below it and the table it produces.

**Affected:** the docstring of displayed code (rendered on the page).

**Smallest correction:** "by 1e-4, 1e-2, and 0.1" in the docstring.

**Changes:** code text (a docstring) only; no claim span, equation, value or
executed output (the excerpt cell's text changes, its results do not).

**Confidence:** high.

---

## 2. AST1: scope of the self-check "the kind of outcome that both runs agree on can be [trusted]"

**Text.** `site/lessons/astrophysics/01-the-three-body-problem/index.qmd`
l. 418 to 426 (correct choice and feedback): "the final positions cannot be
trusted, but the kind of outcome that both runs agree on can be" /
"Agreement between tolerances on the outcome is the evidence for the
outcome"; solution l. 445 to 446: "What the runs can support is what they
agree on across tolerances: here, which body escapes." Claim l. 324 to 329
(numerically verified): at both tolerances the lightest body escapes.

**The question the reader asked:** is the escape established in both
tolerance runs before they part?

**Computation** (`ast1_escape.py`, the lesson's own functions `adaptive`,
`escaper`, `pythagorean_start`; same times grid, tolerances 1e-12 / 1e-13,
moved start 1e-6). For each saved time I applied `escaper` and found the
time from which "body 1 (mass 3) outside the tightest pair with positive
energy, pair bound" holds without interruption to t = 70:

| run | escape state holds from | final state |
|---|---|---|
| tolerance 1e-12 | t = 59.52 | body 1 escaping |
| tolerance 1e-13 | t = 59.53 | body 1 escaping |
| moved by 1e-6 | never (to t = 70) | body 2 outside a pair, energy -5.5, not escaping |

Separation of the tolerance runs (largest coordinate difference): 2.8e-4 at
t = 50, 2.5e-3 at 58, 1.35e-2 at 60, 4.4e-2 at 62, 0.21 at 70; first above
0.1 at t = 60.6 (identical to the published table). On this machine the
1e-2 crossing is at 59.4, on the published page at 56.9: the crossing times
themselves differ between platforms at the 1e-2 level, as expected near a
horizon; the 1e-4 (46.0) and 1e-1 (60.6) crossings agree.

**Reading.** The escape is fixed at t ≈ 59.5, when the two tolerance runs
differ by about 1e-2 of the unit of length, before they part by 0.1
(t = 60.6), in a system several units across. So the page's own example
supports its conclusion: the outcome is decided while the runs still agree
on the trajectory to about a per cent. The reader's worry that the outcome
rests on runs already past their horizon is not borne out for this page.
The moved-start run shows something else: the outcome itself is sensitive to
the initial condition (a physical property of the problem), not that the
numerical outcome for the given start is untrustworthy; the page's last
paragraph says this correctly ("what kinds of outcome occur and how often,
not which one will").

What is too wide is the general rule as worded in the self-check: "the kind
of outcome that both runs agree on can be [trusted]" and "Agreement between
tolerances on the outcome is the evidence" omit the condition that makes it
true here, that the outcome is reached while the runs still agree. Two runs
that are both past their horizon can agree on a coarse outcome by chance
(with three bodies and one escaper there are only three possible
escapers).

Minor, not a finding: the fig-divergence alt text says the solid curve
rises "to order one by the end"; the computed end value is 0.21.

**Classification: wording too wide** (the page's evidence supports the
outcome; the self-check's generalisation lacks its condition).

**Affected:** the self-check's correct choice and its feedback, possibly the
solution sentence. Not the claim spans, not the tables.

**Smallest correction:** in the feedback, one clause: agreement between
tolerances is evidence for an outcome that both runs reach before they part
(here the escape is decided near t = 59.5, before the runs differ by 0.1 at
t = 60.6). If the escape time is to be stated as a number on the page, it
would need a new computed value (new output); the smallest correction does
not need it.

**Changes:** no claim, equation, value, output or code for the smallest
form; a new number would add an executed output.

**Confidence:** medium-high. Uncertain: the escape time was computed on this
machine (x86_64 under Rosetta); on CI the escape time is expected within a
few hundredths of 59.5 since the runs agree to ~1e-2 there too, but I did
not run it on the CI platform.

---

## 3. AST3: "Three lenses, one light curve" labelled numerically verified

**Text.** `site/lessons/astrophysics/03-gravitational-lensing/index.qmd`
l. 363 to 367:

> "[Point lenses of different mass, distance, and speed with the same
> Einstein time and the same closest approach produce the same light curve;
> the curve alone does not determine the mass.]{.claim
> type="numerically-verified" ...}"

then l. 368 "The three curves differ by below 1e-12". Caption l. 357 gives
the reason correctly ("because the curve depends on them only through the
Einstein time").

**Implementation.** `src/pbc/astrophysics/experiments/gravitational_lensing.py`
l. 246 to 261: `speed = ring / (einstein_days * day)`, the table's Einstein
time is `ring / speed / day`, and the curves are
`light_curve(t, 0.0, row[-1], u0)`; `light_curve`
(`src/pbc/astrophysics/lensing.py` l. 156 to 161) takes only t_E and u0.

**Computation** (`ast3_lens.py`): the three Einstein times are
bit-identical to 30 (difference 0.0), and the spread of the three code
curves is exactly 0.0. The test `spread < 1e-12` cannot fail unless
`ring / (ring / T)` were not T in floating point. Recomputed from each
lens's own track (angular offset β(t) = sqrt((u0 θ_E)² + (μ t)²) with
μ = v / D_l, divided by its own θ_E), the curves agree to 2.2e-15 and agree
with the code's to 1.8e-15: the physics statement is right.

**Reading.** The claim is true and standard (a point-lens light curve depends
on M, D_l, D_s, v only through t_E, given u0). What the build computes for it
is a tautology: the "difference below 1e-12" is zero by construction. The
reader's proposed remedy "claim type: derived property" does not exist:
`pbc.authoring.design.CLAIM_TYPES` has only `observational`,
`experimentally-supported`, `numerically-verified`, `formal-theorem`
(`docs/authoring.md` l. 1532 to 1537). The claim is about the model and the
build recomputes the table behind it (θ_E, the ring, the speed), so the label
is the closest available; the weakness is that the page presents the zero
spread as a finding without saying it is by construction.

**Classification: unclear explanation** (claim correct, label tolerable,
the evidence's nature not stated; the reader's "derived property" type is
unfounded).

**Affected:** the prose around the claim (the sentence before the figure
and "The three curves differ by ..."); indirectly the claim's evidence.

**Smallest correction:** say before the figure or in the sentence after the
claim that the three curves are equal by construction once t_E and u0 are
equal (the function takes nothing else), and that the run's content is the
table: three very different θ_E, rings and speeds that all give 30 days.
Alternative, larger: compute each curve from the lens's own angular track
(as in `ast3_lens.py`), which makes the agreement a check of t_E = θ_E D_l / v
rather than an identity (code and executed output change; values stay at
the same level).

**Changes:** smallest form: prose only, no claim text, type, value, output
or code. Larger form: code and executed output.

**Confidence:** high.

---

## 4. AST10: "Newton's mechanics, which every later lesson of the course, from orbits to cosmology, relies on"

**Text.** `site/lessons/astrophysics/04-special-relativity/index.qmd`
l. 53 to 58 (published unchanged).

**Against the course.** The later lessons (order 5 to 10) are AST4
Relativistic orbits, AST5 Cosmic expansion, AST6 chirp, AST7 transit, AST8
transit lab, AST9 rotation curves.
- Cosmology: AST5 (`06-cosmic-expansion/index.qmd` l. 64) states
  "The Friedmann equation is taken from general relativity", and l. 46 to 48
  that the redshift is not a Doppler shift of galaxies moving through space.
  It does not mention Newton at all. "Cosmology relies on Newton's
  mechanics" is false for this course.
- Orbits: AST4 is general relativity, with Newton as the limit it departs
  from ("post-Newtonian").
- The course introduction (`site/introductions/astrophysics.yaml` l. 97 to
  99): AST10 "sets up the spacetime that AST4 and AST5 need ... with
  Newton's mechanics as the slow limit". The lesson's own closing
  (l. 396 to 398): "that is why the earlier lessons of the course could use
  Newton's mechanics".
- AST6 to AST9 do use Newtonian orbits (AST8 l. 64, AST9 l. 61), so a
  narrower statement would be true.

**Classification: confirmed error.** The sentence names cosmology and
orbits as examples, and those are precisely the two later lessons that rest
on relativity and that the course says need this lesson's spacetime.

**Affected:** introduction prose (not a claim span).

**Smallest correction:** replace the relative clause by what is true: the
low-speed limit is why the Newtonian lessons (before, and the transit and
rotation-curve lessons after) may use Newton, while the spacetime and
invariants are what the relativistic orbits and the expansion build on.

**Changes:** no claim, equation, value, output or code.

**Confidence:** high.

---

## 5. AST10: conserved relativistic momentum drawn as `axhline(0)`

**Implementation.** `src/pbc/astrophysics/experiments/special_relativity.py`
l. 293 to 324: `draw_collision` draws `ax.axhline(0.0, ...,
label="relativistic momentum m gamma v\n(conserved)")` and computes only
the Newtonian change, at 191 observers in -0.95 to 0.95 c
(`newtonian_change`). The relativistic change is computed in `collision`
(l. 255 to 259) only for `frames = [-0.6, -0.3, 0.0, 0.3, 0.6, 0.9]`.

**Additional point.** The claim (`index.qmd` l. 336 to 341) has
`scope="... observers from -0.95 c to 0.95 c"` and cites `fig-collision` as
evidence for "conserved to round-off for every observer and its invariant
mass is the same for all". Over that range the build computes the
four-momentum change and the invariant mass only at six observers inside
-0.6 to 0.9; the rest of the range is the hand-drawn line.

**Computation** (`ast10_coll.py`): for the 191 observers of the figure the
largest change of the total four-momentum is 3.6e-15 and the invariant mass
spreads by 1.5e-14 (value 4.9399). The drawn zero is therefore right at the
figure's scale, and it also follows exactly from the linearity of the boost
(the page says so at l. 143).

**Classification: wording too wide.** The drawn line is not wrong, but a
`simulated` figure and a numerically-verified claim scope present as
computed, over -0.95 to 0.95 c, what was computed at six observers.

**Affected:** the figure's relativistic series and legend; the claim's
scope attribute.

**Smallest correction:** either compute the dashed series with the same
boost loop for the 191 observers (code; figure output changes invisibly),
or narrow the claim's scope to the six observers of the table and say in
the legend or caption that the zero line is the theorem (conservation in
one frame implies every frame), not a computation.

**Changes:** yes in either form: code and the figure output, or the claim's
scope attribute (claim metadata) plus caption/legend text. No numeric value
on the page changes.

**Confidence:** high.

---

## 6. AST9: "the core fit puts Υ at 1.09, at the galaxy's maximum disk of 1.07"

**Text.** `site/lessons/astrophysics/10-galaxy-rotation-curves/index.qmd`
l. 513 to 518 (experimentally-supported claim); definition l. 141 to 147:
"The stars can be heavier only up to a point ... The **maximum disk** is the
largest Υ for which they exceed no point's V_obs + errV. Any Υ below it
leaves room for a halo." Exercise 1 solution l. 605 to 611: "Υ falls by
about 1/k, both in the fit and at the maximum disk."

**Implementation.** `src/pbc/data/reference/sparc_rotmod.py` l. 159 to 163:
`maximum_disk = min over points with stars of ((Vobs + errV)² - Vgas|Vgas|)
/ (Vdisk² + Vbul²)`, as the page defines it. `fit_mass_model` (l. 261 to
303) bounds Υ to (0, 5) and does not use the maximum disk, so a fit may
exceed it.

**Computation** (`ast9_maxdisk.py`, the lesson's `load_sample`,
`at_distance`, `fit_mass_model`, `maximum_disk`):

| distance | fitted Υ (core) | std. error | maximum disk | fit / max | reduced χ² |
|---|---|---|---|---|---|
| 14.1 Mpc (adopted) | 1.0949 | 0.027 | 1.0664 | 1.027 | 1.34 |
| 17.6 Mpc (×1.25) | 0.8792 | | 0.8531 | 1.031 | 1.39 |

The maximum disk is set by the innermost point (r = 3.44 kpc, Vobs = 285.0,
errV = 14.4 km/s), and it is the only point exceeded: at the fitted Υ the
stars and gas alone give 303.4 km/s there, 4.0 km/s above Vobs + errV
(1.28 errV above Vobs). The full model (with the halo) lies 23.7 km/s above
that point (residual -23.7, the largest of the 50). At 17.6 Mpc the same
point is exceeded by 4.5 km/s. Published values match (1.09, 1.07; 0.88,
0.85, ratio 0.80).

**Reading.** The fit is above the defined upper limit, by 0.03 in Υ, which is
about one standard error of the fit; the baryons alone overshoot the first
point beyond its error bar, and the halo adds to the overshoot. "At" hides
exactly the fact the page's own definition makes significant ("can be
heavier only up to a point"). Within the fit's uncertainty "at" is
defensible, but the reader is not told that. Exercise 1's sentence is about
the 1/k scaling of both quantities and is right as written (both ratios
0.80); it needs no change.

**Classification: unclear explanation** (numbers right; the word "at"
blurs an exceedance that the page's definition makes meaningful).

**Affected:** the claim span text.

**Smallest correction:** "at 1.09, just above the galaxy's maximum disk of
1.07" (optionally: the stars and gas alone then pass the innermost point's
V_obs + errV, by less than one standard error of Υ). Adding the 4 km/s or
the standard error as numbers would add executed values.

**Changes:** yes: claim span text. No value, output or code for the
smallest form; exercise 1 unchanged.

**Confidence:** high. Uncertain only whether the author intended "at"
statistically (1.09 ± 0.03 against 1.07); either way the sentence should
say which.
