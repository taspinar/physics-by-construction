# F160 assessment: Astrophysics (10 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the two readers' full records.

## 1. Compact triage summary

The calmest group so far: the readers recomputed the key formulas and a
sample of numbers and found no wrong value; AST2, AST4, AST8 and AST9 have
"No finding" on most items.

**After the independent check** (6 checked: 2 confirmed errors, 2 wordings
too wide, 2 unclear explanations; one remedy a reader proposed does not
exist).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| AST1 | The displayed docstring of `divergence` names thresholds 1e-6, 1e-3, 0.1; the code and the table use 1e-4, 1e-2, 0.1 | confirmed error | a docstring (code text only) |
| AST10 | The opening says Newton's mechanics is what "every later lesson of the course, from orbits to cosmology, relies on"; AST4 and AST5 rest on general relativity | confirmed error | prose |
| AST10 | The conserved momentum in the figure is a hand-drawn zero line; the check covers 6 observers while the claim's scope names −0.95 c to 0.95 c. Computed for all 191 observers the line is right (3.6e-15) | wording too wide | code and figure, or the claim's scope |
| AST9 | Claim: "Υ at 1.09, at the galaxy's maximum disk of 1.07": the fit is about one standard error above the limit the page defines as an upper bound | unclear | **claim text** (wording only: "just above") |
| AST3 | The three-lens light curves are equal by construction (the comparison cannot fail), though the physics is right; there is no "derived property" claim type to switch to | unclear | prose around the claim |
| AST1 | The self-check's rule leaves out "reached before the runs part"; the page's own outcome is supported | wording too wide | the self-check's feedback |

Side observation of the check: in AST1 a crossing time differs between the
published page (CI, 56.9) and the development machine (59.4): another
instance of platform dependence in a chaotic run, without consequence for
the page's outcome.

**Recurring patterns:** every drawing function shown whole (111 to 147
lines per lesson) and table formatting in every experiment listing; code
42 to 49 % of the page, the highest measured; roadmap second paragraphs
(AST3, AST10, AST4, AST6, AST7); AST9 shows 190 lines of drawing code
while the short analysis functions behind its conclusions are not shown;
in the labs AST8 and AST9 the data card stands open before the first
observation and already gives the fit results. New figure proposed: AST6's
main result exists only as an eight-column table.

**Site findings (central):** on a phone, numbers such as 5.6549e-01 break
at the exponent; the pager and the curriculum agree inside this course.

---

## 2. The independent scientific check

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

---

## 3. The readers' records

# F160 assessment: Astrophysics, part 1 (AST1, AST2, AST3, AST10, AST4)

Reader's records, 2026-12-09, against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**Reading order.** `site/curriculum.yaml`: AST1 The three-body problem
(`astrophysics/01-the-three-body-problem`), AST2 Modified gravity (`02`),
AST3 Gravitational lensing (`03`), AST10 Special relativity and spacetime
(`04`), AST4 Relativistic orbits (`05`); the next lesson is AST5 Cosmic
expansion and redshift (`06`, context only). Here the front-matter `order`
(1 to 6) is the same as the curriculum order, so Previous/Next inside the
group match the course; only AST1's Previous leaves the course.

**How the pages were read.** The published pages
(`https://taspinar.github.io/physics-by-construction/lessons/astrophysics/<dir>/`,
built from `094f0c1`) were fetched with curl and read as rendered text
(executed tables, claim labels, captions, header and footer). Full-page
screenshots at 1280 px and 375 px with Playwright (Chromium), plus element
screenshots of every figure at both widths and of every table at 375 px,
viewed in part with the Read tool (all figures of AST1, AST3 fig. 3, AST10
figs. 1 and 2, tables of AST1, AST3, AST4, AST10 on the phone, one
code-heavy desktop stretch of AST10). A probe measured page height, code
and figure heights, and every display equation or table wider than the
column at 375 px. Sources: each `index.qmd`, the excerpted functions in
`src/pbc/astrophysics/{three_body,central_force,lensing,special_relativity,relativistic_orbits}.py`
and `src/pbc/astrophysics/experiments/`, the course introduction
(`site/courses/astrophysics/index.qmd`, rendered) and AST5's opening.

**Measured page balance** (desktop 1280 px; code = height of all listings):

| Lesson | Page height | Code blocks / lines | Code share | Of which `draw_*` lines | Figures | Figure share | Sideways at 375 px |
|---|---|---|---|---|---|---|---|
| AST1 | 22 261 px | 22 / 371 | 47 % | 113 (3 functions) | 3 | 5.6 % | 2 equations, 3 tables |
| AST2 | 19 539 px | 22 / 317 | 43 % | 111 (3) | 3 | 5.6 % | 1 equation (6 px), 3 tables |
| AST3 | 20 629 px | 23 / 321 | 42 % | 125 (3) | 3 | 6.2 % | 3 tables |
| AST10 | 23 495 px | 25 / 410 | 46 % | 142 (3) | 3 | 5.3 % | 2 equations, 4 tables |
| AST4 | 21 562 px | 23 / 358 | 45 % | 147 (3) | 3 | 7.3 % | 3 equations, 2 tables |

## Group and site findings

Recorded once; each lesson's record names only its concrete instance.

**Already known (one line each, seen again here):**

- *Previous/Next follow the global path*: AST1's Previous is "Atomic
  spectroscopy lab" (header and footer); AST2 to AST4 happen to match the
  course.
- *Header count*: the header says "lesson N of 11", the course page "10 of
  10 lessons are published"; the eleventh is
  `agents-llm/15-unknown-physical-worlds`, whose front matter names the
  course (confirmed by grep).
- *Opening far down on a phone*: as in the first group (title, metadata,
  prerequisites and glossary boxes come first).
- *Wide tables scroll sideways at 375 px*: every experiment table of the
  five lessons (450 to 712 px in a 318 px column).
- *Older figure form*: one instance, AST1 `fig-pythagorean`.

**G1. Numbers in scientific notation break at the exponent on a phone (site,
new).** *Weakness:* broken rendering of a number. *Evidence:* at 375 px the
cells of AST3's deflection table and AST4's precession table wrap
"5.903958e-" / "01" and "5.6549e-" / "01" over two lines (element
screenshots `el/AST3-phone-table1.png`, `el/AST4-phone-table1.png`); a reader
can take the second line for a separate value. *Action (E, central):* keep
numeric cells unbroken (`white-space: nowrap` on numeric cells, or format the
exponent so it cannot wrap) in the shared table template. *What stays:* every
value and format. *Priority:* necessary. *Status:* confirmed (observed).

**G2. A table's caption scrolls with the table (site, new).** *Evidence:* the
caption of every wide table is as wide as the table and is cut at the right
edge at 375 px; it can be read only by scrolling the table sideways (same
screenshots, and `el/AST10-phone-table3.png`). *Action (E, central):* put the
caption outside the horizontal scroll container, at the column width.
*What stays:* the caption text. *Priority:* desirable. *Status:* confirmed.

**G3. Drawing code on the page (all five lessons).** *Weakness:* drawing
code on the page. *Evidence:* no lesson of the group uses `source_link`;
every `draw_*` function is shown whole, 111 to 147 lines per lesson, about a
third of the code lines (table above). Read first: none computes a result the
conclusion depends on that is not shown elsewhere, with one exception
(AST10 `draw_spacetime`, see there); the prediction curves inside
`draw_stability` (AST1), `draw_yukawa` (AST2), `draw_precession` (AST4)
call or repeat functions that are shown or stated in the prose.
*Action (B):* `source_link(experiment.draw_..., figure=True)` under each
figure; the AST10 exception keeps an exact selection. *What stays:* the
figures, captions, alt texts. *Priority:* desirable. *Status:* unconfirmed.

**G4. Table formatting on the page (all five lessons).** *Evidence:* every
experiment function is shown whole and ends in an `experiment.table(...)`
call of 15 to 30 lines (row tuples, column formats and a caption string that
the rendered table repeats directly below): `triangle_run`,
`pythagorean_runs`, `divergence` (AST1), `diagnostics`, `power_law_scan`,
`yukawa_scan` (AST2), `deflection_scan`, `images_run`, `degeneracy` (AST3),
`invariants`, `dilation`, `collision`, `low_speed` (AST10), `precession_scan`,
`circular` (AST4). *Action (B):* exact selections of the computing lines,
ending before `experiment.table`, with the whole function behind the "Full
function" link; the guards (`assert`s), the fit windows and the fitted orders
stay on the page. *What stays:* the tables, claims, guards. *Priority:*
desirable. *Status:* unconfirmed.

**G5. Roadmap sentence in the second opening paragraph (AST3, AST10, AST4;
milder in AST1).** The first paragraphs of all five are strong; the second
turns into "This lesson computes ..., builds ..., and then shows ..." (AST3,
AST10) or "This lesson computes ... and uses ... It ends where ..." (AST4).
Recorded per lesson under item 1 with one action each (class A).

**G6. Equations joined by `\qquad` scroll on a phone.** AST1 (Routh's
quartic and β, 457 px), AST10 (the boost, 598 px), AST4 (the second-order
expansion with "in SI units", 586 px; the elliptic integral, 369 px).
*Action (B):* `equation-pair` per lesson (recorded under item 4 there).

---

## AST1, The three-body problem (`site/lessons/astrophysics/01-the-three-body-problem/`)

- **Slot:** AST1, course lesson 1 (header "1 of 11", see the group block).
- **Archetype:** model or simulation (three checks against something known: an exact solution, a linear prediction, a tolerance study).
- **Earlier revisions under the principles:** none; F91 (first version), F171 (figure language for two of its three figures; `fig-pythagorean` failed the F171 gate and kept its old form).
- **Central question (reader's statement):** Which configurations of three gravitating bodies can last, how does one that cannot come apart, and how far ahead can a simulation of a close encounter be believed?
- **Answer (reader's statement):** Lagrange's triangle exists for any masses but survives a push only for 27β < 1, and a disturbance grows at Routh's rate above it (simulation within 1.1 %); in a close-encounter problem the energy is kept to 1e-9 while runs differing in the last digits part by more than the size of the system, so a simulation predicts kinds of outcome up to a horizon, not a trajectory.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph that gives the answer before the question is felt (group G5, mild form).
- **Evidence:** Introduction, second paragraph (l. 50): "Three examples answer them. ... shows motion in which the conserved quantities are kept to many digits while two runs that differ in the last digits end in different places." The counterintuitive point of the lesson (a kept energy, a wrong trajectory), which the self-check tests later, is told in the opening.
- **Action (A):** Keep the three examples as the three questions they answer, and leave out the answer of the third ("kept to many digits while ... different places"), so that the divergence figure and the self-check carry it.
- **What stays:** The first paragraph and its link to the many-body lesson; the three examples named.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Displayed docstring that contradicts its code (a plain error).
- **Evidence:** "How far the runs agree", listing of `divergence` (`three_body_problem.py` l. 258 to 260): the docstring says the runs "first differ from the reference run by 1e-6, 1e-3, and 0.1", the code two lines lower sets `thresholds = [1e-4, 1e-2, 1e-1]`, and the table shows 1e-04, 1e-02, 1e-01.
- **Action (A):** Correct the docstring to "1e-4, 1e-2, and 0.1" (wording of the source only; no output changes).
- **What stays:** The thresholds, the table, the claim.
- **Priority:** necessary. **Status:** confirmed (read in source and on the page).

Otherwise the prose is plain and varied ("Two bodies under gravity move on ellipses that repeat forever. Three bodies almost never do.").

### 3. Physical intuition

No finding. "Close encounters and sensitivity" gives the picture before any number (bodies released from rest fall together, pass close, are flung apart) and states the key idea in words: "The total energy cannot see this: it measures the error that the method makes along the trajectory, not how far the trajectory has moved from the true one."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the one non-trivial step of Lagrange's solution).
- **Evidence:** "Lagrange's triangle" (l. 84 to 99): "The pull on each body from the other two adds up to a force that points exactly at the centre of mass and is proportional to the body's distance from it", then "the code checks it in its unit tests". The step is two lines with equal side lengths (the sum of m_j(x_j − x_i)/a³ is M(x_cm − x_i)/a³) and it is the reason the inverse square acts here like a linear spring.
- **Action (A):** Show the two-line sum in the prose, with the equal sides as the reason; keep the pointer to the unit test as the check.
- **What stays:** The equation for ẍ_i and ω², the closed-form solution.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.2**
- **Weakness:** A quoted result not marked as quoted.
- **Evidence:** "Stability: Routh's criterion" (l. 105 to 107): "linearise the equations about the rotating triangle: ... the shape-changing modes satisfy" the quartic. The linearisation is long and rightly not done, but the page does not say that it is taken, not derived (contrast AST3 and AST4, which say so in their assumptions).
- **Action (A):** One clause: the quartic is quoted (Routh 1875, or a standard text), not derived here; the run checks it.
- **What stays:** The quartic, the roots, σ, the threshold.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 4.3**
- **Weakness:** Equation scrolls sideways on a phone (G6).
- **Evidence:** Routh's quartic joined to the definition of β by `\qquad`: 457 px in a 318 px column at 375 px; the definition of β, which the next sentence uses, is off-screen.
- **Action (B):** `equation-pair` for the quartic and β (and for ẍ_i and ω², 335 px).
- **What stays:** Both equations.
- **Priority:** desirable. **Status:** confirmed (measured).

### 5. Displayed code

Group findings G3 (`draw_stability`, `draw_pythagorean`, `draw_divergence`, 113 lines) and G4 (`triangle_run`, `pythagorean_runs`, `divergence`) apply. Concrete points:

**Finding 5.1**
- **Weakness:** A second implementation of the prediction inside a drawing function.
- **Evidence:** `draw_stability`: "# The prediction of three_body.lagrange_growth_rate, as a function of 27 beta." then `predicted = 0.5 * np.sqrt(np.sqrt(np.maximum(k, 1)) - 1)`. The dashed curve the learner compares with is not the function shown in "Code", but a copy of its formula.
- **Action (B):** With the Source link of G3 this disappears from the page; if the listing stays, say in the sentence after the figure that the curve is the same formula as `lagrange_growth_rate`.
- **What stays:** The figure.
- **Priority:** optional. **Status:** unconfirmed.

Keep on the page: `lagrange_triangle`, `rigid_rotation`, `lagrange_growth_rate`, `shape_departure`, `adaptive` (the method); in `stability_scan` the fit window (`window = (departure > 1e2 * nudge) & (departure < 1e-2)`), the `polyfit` and the two guards; in `pythagorean_runs` the `escaper` test and its two `assert`s. The solution listing of exercise 2 (`trojan_libration`, 36 lines) is long but is analysis (spectrum, parabolic refinement of the peak), not formatting.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (older figure form; known site finding, instance here).
- **Evidence:** `fig-pythagorean` is drawn with `plt.subplots(1, 2, figsize=(6.4, 3.6))`, `fontsize="small"` and no `figure_style` (`three_body_problem.py` l. 289 to 326). At 375 px it is 299 × 165 px: tick labels, titles and the legend are a few pixels high (`el/AST1-phone-fig2.png`). F171 tried it and restored it because `adjustable="datalim"` changes the limits.
- **Action (D):** Redraw in the figure language, stacked panels, with explicit equal limits so that the paths keep their scale; record before and after (the limits change, which the F171 gate refused: an owner decision).
- **What stays:** The paths, the two stretches, markers, caption, alt text, status.
- **Priority:** desirable. **Status:** confirmed (observed).

**Finding 6.2**
- **Weakness:** Two quantities on one axis without units.
- **Evidence:** `fig-divergence`: y axis "largest coordinate difference, energy error" (a length in units of the problem and a dimensionless ratio) on one log axis (`el/AST1-desk-fig3.png`).
- **Action (D or B):** Name both in the axis label with their units ("coordinate difference (units of the problem); relative energy error"), or in the caption.
- **What stays:** The three curves, caption, alt text.
- **Priority:** optional. **Status:** confirmed (observed).

`fig-stability` works well: two panels with one question each, the threshold marked, measured and predicted told apart by style.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Mechanics before question; a section that starts with a listing.
- **Evidence:** "How far the runs agree" (l. 336 to 342) has no sentence before the `divergence` listing; "The Pythagorean problem" (l. 288 to 291) describes the runs ("The run goes to the time seventy at two tolerances, and once more from a start ...") without saying what the three runs are to decide.
- **Action (A):** One sentence before each: the two tolerances test whether the outcome depends on the error per step; the moved start tests sensitivity; the question is whether the energy check would notice either.
- **What stays:** The runs, the tables, the claims.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** Scope of a conclusion possibly wider than its evidence.
- **Evidence:** The self-check's correct choice (l. 418 to 426): "the final positions cannot be trusted, but the kind of outcome that both runs agree on can be ... Agreement between tolerances on the outcome is the evidence for the outcome." On the same page the two tolerances part by 0.1 at t = 60.6 of 70 (divergence table; Figure 3 shows the solid curve near order one at the end), the run moved by 1e-6 ends with another tightest pair and no escape (Pythagorean table, "2, −5.5, −7.4"), and the last paragraph says a simulation "says what kinds of outcome occur and how often, not which one will."
- **What to check:** whether the escape of body 1 is established in both tolerance runs before they diverge (the time of escape against 46 to 61 in the divergence table), and therefore whether two tolerance runs that are themselves near their horizon are sufficient evidence for the outcome; the literature result (Szebehely and Peters) is marked not verified.
- **Action (A, scope; E if the claim changes):** State the scope where it is concluded: the outcome is supported because both tolerance runs reach it before they part, and the moved start shows that the outcome itself is sensitive to the start.
- **What stays:** The claims, the tables, the self-check structure.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

No finding. Three kinds: an analytic threshold (the Trojan limit, with the planet-to-star conclusion "about a twenty-sixth"), a measurement against the linear theory (the Trojan libration, 147 against 147 years, with the honest note that real Trojans swing further), and the lesson's central point tested again (a loose tolerance changes the outcome: "Its energy error is the warning sign").

### 9. Connections

No finding in the text: the opening names what the many-body lesson did ("checked the runs through their conserved quantities and one special orbit, the figure-eight") and what this one adds; `adaptive` reuses "the many-body force of the mechanics course". The course introduction's sentence on this lesson ("the stability of the triangle depends on the masses, and ... nearby starts part company while the energy is kept") holds. AST2 does not build on AST1, and needs not to.

Navigation: Previous is "Atomic spectroscopy lab" (group block).

### 10. The rendered page

No further finding. The order on screen is the order of the argument. Balance: 22 261 px at 1280, code 47 % of the height (the highest of the group), figures 5.6 %; at 375 px two equations (4.3) and three tables scroll sideways. The three figures each follow their table closely.

**Reading pleasure:** an exciting subject told with restraint; the Routh threshold and the "factor of about 85 in every turn" are memorable. What hurts is the weight between the results: four drawing and table-heavy listings separate each claim from the next, so the strong ending ("a simulation still says what kinds of outcome occur and how often, not which one will") arrives after a long scroll.

**Keep:** "Two bodies ... Three bodies almost never do"; the departure from equilateral as a measure that ignores the allowed motions; the growth factor per turn; the divergence figure with its caption "a kept energy does not mean a right trajectory"; exercise 3 as the counter-example; the self-check's wrong options with their reasons.

---

## AST2, Modified gravity (`site/lessons/astrophysics/02-modified-gravity/`)

- **Slot:** AST2, course lesson 2.
- **Archetype:** model or simulation (perturbation theory checked against simulation, then an inference about what an orbit can measure).
- **Earlier revisions under the principles:** none; F91, and a polish of labels and alt text (#349).
- **Central question:** What does the orbit of a body reveal about the law of the force that holds it, and what can it not reveal?
- **Answer:** Energy and angular momentum survive any central force with a potential and so reveal nothing about the law; the turn of the periapsis does, and to first order it is the cos ν-weighted integral of the perturbation (checked to second order); an orbit constrains a modification only near its own distances, as the Yukawa scan shows (peak at 0.43 a, 513 times smaller at 30 a).

### 1. Introduction

No finding. The first paragraph starts from what the learner holds (the Kepler ellipse closes) and turns it into the stake ("A turning periapsis is therefore the classic signature of a force law that is not exactly Newton's"); the second asks three questions instead of listing what the lesson does, and the lesson answers each in turn.

### 2. Language

No finding. Varied and exact; "it changes the period, not the shape" and "the turn of the periapsis is the measurement of the law" carry the ideas in a few words.

### 3. Physical intuition

No finding. "The weight cos ν compares the perturbation near periapsis (ν = 0) with the perturbation near apoapsis (ν = π)" gives the formula its meaning, and the Yukawa section explains in words why neither limit turns an orbit before the computation.

### 4. Mathematics

No finding. Gauss's equation is named as the source and the result stated with its integral; the small-δ expansion of R is shown; the near-circular formula is derived from the frequency of radial oscillation and its first term matched to the general result. The closed form for the power law ("the integral can be done in closed form") is a known integral and not essential to show. The display of Δϖ scrolls by 6 px at 375 px, negligible.

### 5. Displayed code

G3 (`draw_rosette`, `draw_power_law`, `draw_yukawa`, 111 lines) and G4 (`diagnostics`, `power_law_scan`, `yukawa_scan`) apply. Keep: `power_law`, `yukawa`, `orbit` (the periapsis located by an event on the radial velocity is the method of the measurement), `precession_per_orbit` (its docstring states the two conditions it needs), `first_order_precession` (the docstring explains why the trapezoidal rule converges so fast: a useful insight), `power_law_precession`; in `power_law_scan` the `fitted_order` and the two guards. The two setup regions of the first worked example (four constants, then `shown_delta`) could be one; optional, not a finding.

### 6. Figures

No finding. All three follow the figure language; Figure 2 draws three series told apart by marker and style with a log-log scale the claim needs, and its caption says what the axes are; Figure 3 marks periapsis and apoapsis distances, which is exactly what the interpretation sentence uses.

### 7. Experiments and results

No finding. Each example has its prediction from the explanation, and the interpretations say what each result settles: "The conserved quantities do not reveal the modification at all: they are checks of the integration"; "not by agreement to a fixed tolerance, but by a disagreement that shrinks at the rate the next term predicts"; the Yukawa paragraph ends the worked examples on the lesson's answer ("an orbit is a probe of the force at the distances it visits"). The limits are stated once with scope ("A turn alone does not identify a law").

### 8. Exercises

No finding. Three kinds: beyond first order (the near-circular formula exact in δ), an application with real numbers (Hall's exponent, which ends on the lesson's inference: "One measured turn fixes one number"), and an inference (a bound on α against range, read as a table).

**Observation (optional, A):** the self-check's feedback (l. 378) says the quantity that distinguishes the laws "is the one the inverse square alone conserves, the direction of the ellipse", while the explanation correctly names the linear spring as well (Bertrand's theorem). "Among the laws of this lesson" would make the two agree; the solution already says so.

### 9. Connections

No finding. It takes from the Kepler lesson what it uses ("Both checks of the Kepler lesson survive the modification") and points to general relativity as "the subject of a later lesson", which AST4 picks up explicitly. The course introduction's sentence ("keeps two bodies and changes the law of the force, so that the turn of an orbit becomes a measurement of the force") holds.

### 10. The rendered page

No further finding. Order on screen = order of the argument; code 43 % of the height, figures 5.6 %; three tables scroll sideways at 375 px (group block).

**Reading pleasure:** the most satisfying page of the group to read: three questions, three answers, and a closing inference that changes how the reader sees tests of gravity. The listings between the results (G3, G4) are what slows it.

**Keep:** the opening (the closed ellipse as a special property); "What survives" with Bertrand's theorem; the cos ν weight in words; "not by agreement to a fixed tolerance, but by a disagreement that shrinks at the rate the next term predicts"; the Yukawa peak and its reading; exercise 3's bound table and the sentence on tests at many scales.

---

## AST3, Gravitational lensing (`site/lessons/astrophysics/03-gravitational-lensing/`)

- **Slot:** AST3, course lesson 3.
- **Archetype:** model or simulation (exact computation against its expansion; a model against an independent method; then the limit of an inference).
- **Earlier revisions under the principles:** none; F91, F171 (figure language).
- **Central question:** How much does a mass bend light, and what does the bending let an astronomer measure about the mass?
- **Answer:** The deflection is 4GM/(c²b) far out, with the next term (15π/4)(m/b)² confirmed from the exact photon orbit, twice the Newtonian value; a point lens makes two images and a magnification that ray shooting confirms to 1e-3; but a microlensing light curve fixes only the Einstein time, a combination of mass, distances and speed, not the mass.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (G5).
- **Evidence:** Introduction, second paragraph (l. 48 to 53): "This lesson computes the deflection exactly and checks the weak-field formula that astronomers use, builds the simplest lens, a point mass, and checks its images and magnifications by an independent computation, and then shows the limit of the method".
- **Action (A):** Keep the first sentence ("Lensing is used to weigh things that cannot otherwise be seen, which makes it important to know what it measures") and turn the rest into the question it raises (if lensing weighs things, does a brightening tell how heavy the lens is?), cutting the list.
- **What stays:** The first paragraph (the "half of it" hook, the three lens scales).
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. "Those cells *are* the images" makes the idea of inverse ray shooting land in one sentence.

### 3. Physical intuition

No finding. The Newtonian hyperbola is computed beside the relativistic result ("half of it"), and the factor two is given its physical reason ("Half of the relativistic bending comes from the curvature of space").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust ("Adding the two gives").
- **Evidence:** "The point lens" (l. 146 to 152): "the magnification of an image is the ratio of its area to the source's. Adding the two gives A(u) = ..." The page gives the principle (area ratio) but not the step that turns it into a number: for a lens with circular symmetry the area ratio of an image is |(x/u)(dx/du)|, and the sum of the two gives A(u). This is the formula the whole second and third example rest on.
- **Action (A):** One sentence and one display: the area ratio as (x/u)(dx/du) (radial stretch times tangential stretch), then the sum.
- **What stays:** A(u), the lens equation, θ_E, x±.
- **Priority:** desirable. **Status:** unconfirmed.

The photon-orbit derivation is a model of the guidance: first integral, turning point, the substitution that removes the singularity, explained in words and repeated in the docstring of `deflection`.

### 5. Displayed code

G3 (`draw_deflection`, `draw_images`, `draw_light_curves`, 125 lines) and G4 (`deflection_scan`, `images_run`, `degeneracy`) apply. Keep: `deflection` with its docstring (it is the substitution of the explanation, written as code), `lens_map`, `image_positions`, `magnification`, `ray_shoot`, `disk_magnification`; in `deflection_scan` the remainder scaling and the two guards; in `degeneracy` the four computing lines (θ_E, the ring at the lens, the speed for 30 days), which are the inference made concrete.

### 6. Figures

No finding. Figure 2 (ray-shot arcs with the ring, the unlensed source and the predicted image centres) is the best picture of the group: it shows the images that the formula predicted. Figure 3 draws three identical curves told apart by line style and marker, which makes "lie on top of one another" visible.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Kinds of result mixed: an identity by construction labelled as a numerical verification.
- **Evidence:** "Three lenses, one light curve": each lens is given "the speed that gives an Einstein time of thirty days", and the three curves are then computed by `light_curve(t, 0.0, row[-1], u0)`, which depends only on t_E and u0 (`lensing.py` l. 156 to 161: `A(sqrt(u0² + ((t − t0)/t_E)²))`). The claim, labelled "Numerically verified", reports "The three curves differ by below 1e-12": the equality holds by construction, and the run checks only that the chosen speeds reproduce 30 days. The prose after the figure states the reason correctly ("because the curve depends on them only through the Einstein time").
- **What to check:** the implementation (as above) and whether the claim type should be a derived property (the light curve of a point lens depends on M, D_l, D_s, v only through t_E), with the run as its illustration; or whether the curves should be computed from each lens's physical track (β(t) in angle, divided by its own θ_E) so that the agreement is a check.
- **Action (A for the wording; E for the claim type or a new computation):** Say in the sentence before the figure that the three curves are equal by construction once t_E is equal, and that the table shows what differs (θ_E, the ring in AU, the speed).
- **What stays:** The table, the figure, the inference about the mass, exercise 3.
- **Priority:** desirable. **Status:** unconfirmed.

The other two examples are well built: the remainder scaled by (b/m)² approaching 15π/4 is a test that could fail, and the explanation of why the disk is magnified 3.46 % more than its centre ("A is curved and the side of the disk nearer the lens gains more than the far side loses") is an interpretation, not a report.

### 8. Exercises

No finding. Exercises 1 and 2 are both evaluations with given numbers, but each answers a question the lesson raised (the classic 1.75 arcseconds and its Newtonian half; why the images cannot be separated), and exercise 3 returns to the central inference with a measured ring ("the mass changes by a factor of 49 along the line of sight").

### 9. Connections

No finding in the text. It names what it takes from the Kepler lesson (the equation for u = 1/r with "one extra term"), and AST4 later names this lesson's photon equation as its starting point.

**Observation (optional, E):** the front matter lists `modified-gravity` as a prerequisite (generated "Prerequisites" box), but the lesson uses nothing from it; the generated box suggests a dependence that the page does not have. Outside the lesson's text (the prerequisite graph).

### 10. The rendered page

Balance: 20 629 px, code 42 %, figures 6.2 %. At 375 px the three tables scroll sideways, and the deflection table shows G1 (numbers broken at the exponent) and G2 (caption cut) in their worst form: seven rows of six-digit mantissas split over two lines (`el/AST3-phone-table1.png`). No further finding.

**Reading pleasure:** a clear arc from a famous number to a sober conclusion about what can be weighed; the "half of it" hook and Figure 2 are the high points. The long `draw_images` (52 lines) between the magnification table and the arcs is the low point.

**Keep:** the opening's three scales of lensing; the substitution that cancels the singularity, explained in words; "Those cells are the images"; the scaled remainder against 15π/4; the 3.46 % finite-source explanation; the self-check on what an Einstein time can conclude; exercise 3's factor of 49.

---

## AST10, Special relativity and spacetime (`site/lessons/astrophysics/04-special-relativity/`)

- **Slot:** AST10, course lesson 4 (file `04`; slot label and file number differ).
- **Archetype:** model or simulation (transformations checked by their invariants, then the low-speed limit).
- **Earlier revisions under the principles:** none; F92.
- **Central question:** If observers in relative motion disagree about times and lengths, what do they agree on, and how does Newton's mechanics survive as a limit?
- **Answer:** They agree on the interval, the proper time and the invariant mass; time dilation and contraction follow from transforming events, a collision conserves four-momentum in every frame while Σmv does not, and every relativistic correction falls as β² at low speed.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (G5), with a sentence about the course that the course does not bear out.
- **Evidence:** Introduction, second paragraph (l. 53 to 58): "The lesson builds the transformation between observers, confirms what it keeps, derives the strange effects from it ..., uses it to check a collision, and finally shows that at everyday speeds it gives back Newton's mechanics, which every later lesson of the course, from orbits to cosmology, relies on." The later lessons are Relativistic orbits (general relativity) and Cosmic expansion (Friedmann models), which the course introduction says this lesson "sets up the spacetime that ... need"; the lesson's own last interpretation says the opposite direction: "that is why the earlier lessons of the course could use Newton's mechanics" (l. 397).
- **Action (A):** Keep the first two sentences of the paragraph (the invariant as "the solid ground of the theory"); replace the list by one sentence that says what the course needs from this lesson (the spacetime and the invariants that the orbits and the expansion use, and Newton as the slow limit that the earlier lessons relied on).
- **What stays:** The first paragraph ("Something has to give"), the definition of an invariant.
- **Priority:** necessary (a sentence about the neighbours that is wrong). **Status:** unconfirmed.

### 2. Language

No finding. The prose is direct and well paced; "The lab and the clock disagree about how much time passed and agree about what the clock shows" is the lesson in one sentence.

### 3. Physical intuition

No finding. Each effect is introduced as a statement about events ("A clock at rest in the moving frame ticks at the events (τ, 0) of that frame"), and the code then "finds both results by transforming events and reading off positions and times; the formulas serve only as the check", which is the lesson's teaching idea carried through.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** The central equation scrolls sideways on a phone (G6).
- **Evidence:** The Lorentz boost, four equations and γ joined by `\qquad` (l. 87 to 88): 598 px in a 318 px column at 375 px; y′, z′ and the definition of γ are off-screen. Also the kinetic-energy expansion (344 px).
- **Action (B):** `equation-pair` (t′ and x′; then y′ = y, z′ = z, γ), or two displays.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (measured).

Otherwise no finding: the steps that matter are shown (ΛᵀηΛ = η as the reason the interval is kept; the Taylor terms of the limit).

### 5. Displayed code

G4 applies (`invariants`, `dilation`, `collision`, `low_speed`). G3 applies to `draw_collision` and `draw_limit`, with one exception:

**Finding 5.1**
- **Weakness:** The longest drawing listing of the group, and its one calculation buried in it.
- **Evidence:** `draw_spacetime` (74 lines, `special_relativity.py` l. 131 to 204) is the single largest block of the page (screenshot `AST10-desk-07`). Most of it is styling; the lines that make the figure a result are `moved = np.array([boost([b, 0.0, 0.0]) @ event for b in shown])`, the boosted images of the two events, and the two lines that draw the moving frame's axes (x = βt, t = βx).
- **Action (B):** An exact selection of the `for event ...` loop with the `boost` line and the two axis lines, the rest behind the Source link.
- **What stays:** The figure, caption, alt text.
- **Priority:** desirable. **Status:** unconfirmed.

Keep: `boost`, `interval`, `proper_time` (its guard on timelike, future-directed pieces), `moving_rod_length` (no contraction formula, as the prose promises), `four_momentum`, `invariant_mass`, `elastic_collision`, `kinetic_energy` with its comment on lost digits (a numerical insight the prose does not repeat).

### 6. Figures

**Finding 6.1**
- **Weakness:** A series drawn, not computed (illustration mixed into a result).
- **Evidence:** `fig-collision`: the dashed line "relativistic momentum m gamma v (conserved)" is `ax.axhline(0.0, ...)`, a constant drawn by hand; the Newtonian curve beside it is computed (`newtonian_change`) for 191 observers. The table shows the relativistic changes are "below 1e-12", so the drawn line is right, but it is not the computation.
- **Action (D):** Draw the computed change of the total four-momentum's x component for the same observers (same values at the figure's scale); record before and after.
- **What stays:** The Newtonian curve, the observers of the table, caption, alt text.
- **Priority:** optional. **Status:** confirmed (read in source).

Figure 1 (spacetime diagram) and Figure 3 (log-log gaps with a labelled slope-two reference) work; Figure 1 is the recognisable picture of the lesson.

### 7. Experiments and results

No finding. Each example says what it will compare before the listing, and each result is interpreted for the question ("A collision check written with m v would report a violation of momentum conservation that is not there"); the kind of evidence is stated honestly in Limits ("Round-off, not truth ... That nature obeys the transformation is a matter of experiment, which the lesson does not reproduce").

### 8. Exercises

No finding. Three kinds and all on the central idea: the muons (dilation in the lab and contraction in the muon's frame give one answer), the twins (proper time along a broken worldline, with the asymmetry explained), and the sticking lump (kinetic energy becomes rest mass, Newton recovered at low speed).

### 9. Connections

Finding 1.1 covers the one sentence about the course that does not hold. The Limits' "gravity needs the curved spacetime of the next lesson" is right in both orders (AST4 follows). The lesson is placed after lensing, which already used general relativity's photon equation; the lesson need not mention that, and no forced link is proposed.

### 10. The rendered page

Balance: 23 495 px, the longest page of the group, code 46 % (410 lines in 25 blocks); at 375 px two equations and four tables scroll sideways (the collision table 707 px in 318 px, `el/AST10-phone-table3.png`). No further finding.

**Reading pleasure:** a rewarding lesson: the opening's "Something has to give" and the closing collision argument are the kind of physics the reader remembers. The length works against it: the page is 23 500 px, and nearly half of it is code, of which a 74-line drawing function is the largest single block.

**Keep:** the opening paragraph; effects derived from transformed events with the formulas only as checks; `moving_rod_length` without a contraction formula; "The lab and the clock disagree ... and agree about what the clock shows"; the collision example and its conclusion about collision checks; the three exercises.

---

## AST4, Relativistic orbits (`site/lessons/astrophysics/05-relativistic-orbits/`)

- **Slot:** AST4, course lesson 5.
- **Archetype:** model or simulation (an exact result checked three ways; an approximation stated by the order of its gap).
- **Earlier revisions under the principles:** none; F92.
- **Central question:** How much does general relativity turn the periapsis of an orbit, and when is the first-order formula enough?
- **Answer:** Exactly, by an elliptic integral that the integrated orbit reproduces to 1e-10; to first order 6πm/p, with a gap that falls as (m/p)² towards (3π/2)(18 + e²)(m/p)²; enough for any planet (Mercury, 43 arcseconds per century, m/p ≈ 3e-8) and failing by 10 % only at m/p ≈ 0.02; and below r = 6m there is no stable orbit at all.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap sentences after a strong start (G5).
- **Evidence:** Introduction, second paragraph (l. 54 to 57): "This lesson computes the turn of the periapsis exactly, ... and uses the exact result to check the first-order formula and to show what 'first order' means ... It ends where the field is strong enough that no stable orbit exists." The first paragraph (from the modified-gravity lesson's open question to general relativity's definite prediction) and the first half of the second (why astronomers use the post-Newtonian approximation) already give the question.
- **Action (A):** Replace the list by the question it implies: how would we know whether "first order" is enough, without a measurement? (the lesson's answer is the order of the gap).
- **What stays:** The first paragraph, the sentence on the post-Newtonian approximation and Mercury's m/p.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

No finding. "Stating an approximation means exactly this: what agrees, to which order, and that the next order is not reproduced" is the sentence the course introduction promises.

### 3. Physical intuition

No finding. The extra term is read in the language of the previous lessons ("an attraction that grows as 1/r⁴, so in the language of the modified-gravity lesson it is a radial perturbation"), and the innermost stable orbit is seen twice, from the potential and from the turn (exercise 2: "the radial oscillation becomes infinitely slow").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Equations scroll sideways on a phone (G6).
- **Evidence:** The expansion of Δφ joined to the SI form by `\qquad\text{in SI units}\quad` (586 px in 318 px at 375 px; the SI formula, the one the Mercury exercise uses, is off-screen), and the elliptic-integral result with k² (369 px).
- **Action (B):** `equation-pair` for each.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (measured).

Otherwise no finding: the best derivation of the group. The first integral, the factorisation of the cubic, the third root from the sum of the roots, the sign of the cubic between the roots, and the Newtonian limit of the elliptic integral (K → π/2) are each given with their reason.

### 5. Displayed code

G3 (`draw_orbit`, `draw_precession` 65 lines, `draw_potential`; 147 lines, the most of the group) and G4 (`precession_scan`, `circular`) apply. Keep: `exact_precession`, `first_order_precession`, `geodesic` (the periapsis as the angle where u′ crosses zero downwards), `post_newtonian_acceleration` (equation and code side by side, term for term), `post_newtonian_orbit` (its start "with Kepler's speed" is the assumption the second claim names), `effective_potential`, `circular_orbit_radii` with its `None` guard; in `precession_scan` the two fitted orders and the guards.

**Finding 5.1**
- **Weakness:** A setup value shown where it is not used.
- **Evidence:** "An orbit in a strong field": the prose says "integrated for six and a half turns" (l. 219), the setup region shown directly after it reads `ORBITS = 10.5  # the duration, in turns of the angle or Kepler periods`, and `strong_field` then calls `geodesic(strong_m, P, E, 6.5)` with a literal. A reader checking the prose against the code meets two durations.
- **Action (B):** Show `ORBITS` with the second example, where it is used, and only `P` and `E` with the first.
- **What stays:** The code and the values.
- **Priority:** optional. **Status:** confirmed (observed).

### 6. Figures

No finding. Figure 1 sets the rosette against Kepler's ellipse with the same turning points; Figure 2 stacks the turn and the gap with the second-order term as a labelled reference; Figure 3 marks the wells and r = 6m. All in the figure language; the stacked Figure 2 is 485 px high on the phone and readable.

### 7. Experiments and results

No finding. A prediction precedes each result (the explanation's first and second order); the interpretation says what each settles, including the uncomfortable one ("its coefficient has the opposite sign to the exact one. That is not a fault of the integration"), with its reason stated; the Gauss's-equation check links back to AST2 as a number with its gap. The strong-field example ends with a hand-off: "The next example shows where it is."

### 8. Exercises

No finding. Mercury (the classic 42.98 arcseconds per century, with why the first order suffices), the near-circular formula against the exact turn close to r = 6m, and the field strength where the first order fails by 10 % ("only orbits a few tens of m from a compact mass ... need more than the first order"): three kinds, each on the central question.

### 9. Connections

No finding. The best-connected lesson of the group: it names what it takes from the modified-gravity lesson (the open question, Gauss's equation, the radial perturbation) and from the lensing lesson (the Schwarzschild geometry, the photon equation's extra term), and points to the gravitational-wave lesson for the energy loss of a binary.

**Observation (optional, A):** `special-relativity` is a prerequisite and the previous lesson, but the page does not say what it uses from it (the energy per unit rest mass of the effective potential, or the orbit as the worldline of longest proper time); one clause where E is introduced would close the loop opened by AST10's "the curved spacetime of the next lesson". Not required.

### 10. The rendered page

Balance: 21 562 px, code 45 %, figures 7.3 % (the highest of the group); at 375 px three equations (4.1) and two tables scroll, and the precession table shows G1 and G2 (`el/AST4-phone-table1.png`). No further finding.

**Reading pleasure:** high; the explanation reads like a good textbook chapter, with a clear destination (the size of what an approximation leaves out) and a surprising strong-field ending. The 65-line `draw_precession` between the precession table and its figure is the main interruption.

**Keep:** the opening's hand-off from AST2; the derivation of the exact turn; the second-order term as the test of "first order"; the honest post-Newtonian sign and its reason; "Stating an approximation means exactly this"; the ISCO seen from both the potential and the turn; the self-check on a gap that grows with the field.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 numbers in e-notation break at the exponent on a phone (AST3, AST4 tables) | E (central) | necessary | — |
| Group | G2 table captions cut inside the sideways scroll | E (central) | desirable | — |
| Group | G3 drawing code on the page: every `draw_*` whole, 111 to 147 lines per lesson; Source links (AST10 keeps a selection) | B | desirable | — |
| Group | G4 table formatting in every experiment listing; selections ending before `experiment.table` | B | desirable | — |
| Group | G5 roadmap in the second opening paragraph (AST3, AST10, AST4; mild in AST1) | A | desirable / optional | — |
| Group | G6 `\qquad`-joined equations scroll at 375 px (AST1, AST10, AST4); `equation-pair` | B | desirable | — |
| AST1 | 2.1 `divergence` docstring says 1e-6, 1e-3, 0.1; code and table use 1e-4, 1e-2, 0.1 | A | necessary | — |
| AST1 | 4.1 the centre-of-mass step of Lagrange's solution left to the unit tests | A | desirable | — |
| AST1 | 6.1 `fig-pythagorean` in the old form, illegible on a phone (failed the F171 gate) | D | desirable | — |
| AST1 | 7.2 "the kind of outcome both runs agree on can be [trusted]" while the tolerance runs part by 0.1 at t = 60.6 and the moved start ends otherwise | A (scope) / E | desirable | **yes**: check the escape time against the divergence times, and the scope of the self-check's answer |
| AST2 | none of weight (optional: self-check feedback "the inverse square alone" against Bertrand's two laws) | A | optional | — |
| AST3 | 7.1 "Numerically verified" identity: three light curves equal by construction (`light_curve` depends only on t_E, u0) | A (wording) / E (claim type) | desirable | **yes**: decide the claim type (derived property) or compute the curves from each lens's own track |
| AST3 | 4.1 magnification "Adding the two gives" without the area-ratio step | A | desirable | — |
| AST3 | 1.1 roadmap in the opening (G5) | A | desirable | — |
| AST10 | 1.1 "Newton's mechanics, which every later lesson of the course ... relies on" contradicts the course introduction and the lesson's own "earlier lessons" | A | necessary | — |
| AST10 | 4.1 the boost scrolls at 375 px (598 px), γ off-screen | B | desirable | — |
| AST10 | 5.1 74-line `draw_spacetime`: keep only the boost of the events and the frame axes | B | desirable | — |
| AST10 | 6.1 conserved momentum drawn as `axhline(0)`, not computed | D | optional | — |
| AST4 | 4.1 second-order expansion with the SI form scrolls at 375 px | B | desirable | — |
| AST4 | 5.1 `ORBITS = 10.5` shown where 6.5 turns are run | B | optional | — |
| AST4 | 1.1 roadmap sentences (G5) | A | optional | — |

Recurring patterns: the code weight (42 to 47 % of the page height, the
highest measured so far) comes almost entirely from G3 and G4; with both
applied, the five pages would lose roughly a third of their listings without
losing a line of method. The prose, the derivations and the exercises of the
group are strong; AST2 and AST4 need almost nothing beyond the group
findings.

---

# F160 assessment: Astrophysics, part 2 (AST5 to AST9)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/astrophysics/<dir>/`
(built from commit `094f0c1`, the commit the pages' "Run this experiment"
names) were fetched with curl and read as rendered text (executed tables,
claim labels, captions, data cards, header and footer). Full-page
screenshots were taken with Playwright (Chromium) at 1280 px and 375 px and
read in clipped parts (figures, long listings, data cards, tables on the
phone). Two probes measured page height, the height of all listings and
figures, the place of each figure, listing and `<details>` element, and
every display equation or table that scrolls sideways at 375 px. Sources:
each `index.qmd`; the excerpted functions in `src/pbc/astrophysics/`
(`cosmology.py`, `gravitational_waves.py`, `transit.py`,
`rotation_curves.py`, `experiments/*.py`), `src/pbc/data/reference/`
(`tess_wasp18.py`, `sparc_rotmod.py`); the course introduction
`site/courses/astrophysics/index.qmd` (rendered); AST4
(`05-relativistic-orbits`) as the predecessor of AST5;
`docs/teaching-calibration.md` for AST8.

Scripts and raw output: `f160-r13/scripts/` (probe, probe2, shots),
`f160-r13/probe.json`, `f160-r13/probe2.json`, `f160-r13/shots/`,
`f160-r13/text/`.

**Measured page balance** (desktop, 1280 px; code = height of all listings,
including the short command blocks of "Run this experiment"):

| Lesson | Page height (desktop / phone) | Code blocks / lines | Code share of height (desktop) | Figures | Figure share | First figure at (desktop / phone) |
|---|---|---|---|---|---|---|
| AST5 | 22 178 / 28 298 px | 24 / 381 | 46 % | 3 | 5.9 % | 10 626 / 13 713 px |
| AST6 | 24 165 / 30 576 px | 24 / 422 | 45 % | 2 | 4.8 % | 13 138 / 16 419 px |
| AST7 | 21 134 / 26 629 px | 21 / 397 | 49 % | 3 | 5.4 % | 12 111 / 15 219 px |
| AST8 | 25 836 / 36 100 px | 17 / 272 | 28 % | 4 | 8.3 % | 10 776 / 16 791 px |
| AST9 | 29 036 / 41 243 px | 18 / 350 | 33 % | 3 | 3.8 % | 15 401 / 23 044 px |

Display equations and tables wider than the 318 px column at 375 px:

| Lesson | Equations (scroll width) | Tables (scroll width) |
|---|---|---|
| AST5 | Friedmann equation with Ω_k (531) | expansion (626), distances (520), Hubble law (391), distance checks (339) |
| AST6 | h+ and h× pair (341); the second derivative of a² e^{2iφ} (450) | chirp check (721), band (717), same chirp mass (588), inclinations (502), slowness at ISCO (391) |
| AST7 | T14 and T23 pair (620) | impacts (599), one transit (413), duration with period (362), limb (355) |
| AST8 | d(t) with φ and cos i (523) | artifacts (661), sensitivity (532), geometry (520), model check (423) |
| AST9 | v² and M(<r) pair (404); V² of the components (365) | robustness (967), fits (930), sample (862), artifacts (623), model check (578) |

---

## Group and site findings

Known site findings, seen again (one line each):

- **S1 (known).** The header's "lesson N of M" reads "lesson 6 of 11" to "lesson 10 of 11", while the course page says "10 of 10 lessons are published"; the eleventh is `agents-llm/15-unknown-physical-worlds`, whose front matter names the course.
- **S2 (known).** Previous/Next follow the front-matter `order`: AST9's Next is "Crystal lattices and phonons", outside the course.
- **S3 (known).** On a phone the opening paragraph starts 1 800 to 2 300 px down (probe2, `firstP`), below the title, metadata and completion boxes.
- **S4 (known).** Wide tables and listings scroll sideways at 375 px (table above; long listings also scroll at 1280 px in places, e.g. AST7 `impact_scan`, `rows.append(... / p**2))` cut at the right edge).
- **S5 (known).** Older figure form: AST8's and AST9's data figures are drawn by `pbc.data.plotting`/hand-set `figsize=(6.4, 3.5)` and 5.3 to 8 pt fonts, not by `figure_style`; the concrete instances are recorded under AST8 6.1 and AST9 6.1.
- **S6 (known).** A measured-data lab's data card stands open in full before the first observation (AST8 at about 6 500 to 9 000 px, AST9 at about 9 000 to 13 000 px desktop; no `<details>` element).

New group and site findings:

**G1. The data card gives the lab's results before the lineage that produces them (site, generated).**
- **Weakness:** Lineage out of order (a processed result before the step that produced it), in a generated part.
- **Evidence:** AST8, data card, "Uncertainty" (before the first figure; screenshot `AST8-desk-04`): "the shape fit to 21 transits gives reduced chi-square 1.16 ... p = 0.09795 +- 0.00039, a = 3.437 +- 0.035 stellar radii, b = 0.400 +- 0.027 ... the timing errors are about 1.5 times too small ... a straight baseline instead of the parabola makes the transit 196 ppm deeper". AST9, card, "Uncertainty": "With errV alone the best halo fits give chi2/dof of 1.2 to 10.7; with an illustrative floor of 5 % ... 0.13 to 3.3 (dossier)". The learner meets the answers to the lab's three questions before the first cadence or the first fit.
- **Action (E, central):** In the card template, show the record's own fields (dataset, source, licence, calibration, masks, the per-point uncertainty) where the card stands, and either fold the card into a `<details>` element or move the "Derived (dossier)" part to the end of the page; decided once for every measured lab.
- **What stays:** The card's content, the dossier and its numbers; the card's attribution near the data.
- **Priority:** desirable. **Status:** confirmed (observed on both pages).

**G2. `\qquad`-joined formula pairs scroll at 375 px (one per lesson).**
- **Weakness:** Paired equations not in `equation-pair` (the authoring rule of l. 2077 to 2093).
- **Evidence:** The equation column of the table above: AST5 (Friedmann and Ω_k), AST6 (h+ and h×), AST7 (T14 and T23), AST8 (d(t), φ, cos i; F168 already counted it), AST9 (v² and M(<r)). AST6's second-derivative bracket (450 px) and AST9's V² (365 px) are single equations that scroll as well.
- **Action (B):** Split each pair into an `equation-pair` div; the two single equations stay and may wrap at an operator (an `aligned` line break), same content.
- **What stays:** Every symbol of every equation.
- **Priority:** desirable. **Status:** confirmed (probe at 375 px).

**G3. Pattern: one shape of worked example, with the code between the reader and the result (AST5, AST6, AST7; also AST8, AST9 in part).**
- **Weakness:** Drawing code on the page; table formatting on the page (the named pattern of 0b.3); mechanics before question.
- **Evidence:** No lesson of the group uses `source_link` (all 85 displayed blocks are `excerpt(...)`). In AST5 to AST7 every worked example runs: a one-sentence description of what the cell does, a region of constants, the experiment function whole (about half of it the `experiment.table(...)` call, whose caption string the rendered table repeats directly below in bold; screenshot `AST7-desk-08`), the table, the `draw_*` function whole, the figure. Each worked example opens with the cell's mechanics ("Four models are integrated back from today ...", "Two bodies of thirty solar masses each are followed ...", "The same planet is put on orbits of five inclinations ...") rather than what is expected. Code is 45 to 49 % of the page height in AST5 to AST7.
- **Action (B per lesson):** `source_link(f, figure=True)` under each figure, after reading the drawing function (the per-lesson records name what each contains); exact selections of the computing lines and asserts of each experiment function, the `experiment.table` part behind the "Full function" link. (A, per lesson) where named below: one sentence of expectation before the cell.
- **What stays:** The functions of the "Code" sections, which carry the method; every assert; every table, number and figure.
- **Priority:** desirable. **Status:** confirmed for the counts (probe, sources); the judgement per block is in each record.

Not findings: the one-line module regions (`redshifts = [...]`, `impacts = [...]`) render as compact three-line frames (screenshot `AST7-desk-08`) and are a fine way to show the values a run uses. The generated "No-LLM path" and "Run this experiment" paragraphs are stock text of the template and read as such.

**Earlier revisions under the principles (0b.10):** none of the five lessons was revised under F115, F116, F165 to F169, F175 or F176. AST6 had F171 for its figures. AST8 is a calibration example of F168 (`docs/teaching-calibration.md`), diagnosed and not revised; the skill's "leave as it is" verdict on its sequence is cited in `.agents/skills/pbc-physics-teaching/SKILL.md`.

---

## AST5, Cosmic expansion and redshift (`site/lessons/astrophysics/06-cosmic-expansion/`)

- **Slot:** AST5, course lesson 6 of the course's ten (the header says 6 of 11, S1).
- **Archetype:** model or simulation (analytic cases as the check, a second independent method for the case without a closed form).
- **Earlier revisions:** F92 (first version). None under the principles.
- **Central question (reader's statement):** In an expanding universe, how far away is a galaxy whose light arrives with a given redshift, and what does that relation reveal about what the universe contains?
- **Answer (reader's statement):** There is no single distance: the comoving distance follows from integrating 1/E(z), and brightness and angular size give distances that differ from it by (1 + z) each way, so by (1 + z)² from each other; at low redshift every model reduces to the Hubble law, and the contents first show in the second-order term through q₀; distant galaxies can even look larger again.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Introduction, second paragraph: "This lesson builds the simplest models of an expanding universe, computes how the size of the universe changed with time and what each kind of distance is, and checks every computation against the cases that can be solved on paper." It follows a good question ("'How far away is a galaxy?' then has no single answer. The galaxy was closer when the light left it and is farther now ...").
- **Action (A):** Keep the question and the evidence clause ("The models are toys: their contents are given, not fitted to observations"); replace the list by what the reader will be able to answer (which distance a candle and a ruler measure, and why the far galaxies look larger again).
- **What stays:** The first paragraph, its not-verified historical sentence, the toy-model statement.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. The prose is plain and exact, and the short physical reasons carry it: "matter is diluted by the volume, radiation also loses energy to the stretching of its wavelength, a cosmological constant does not dilute at all."

### 3. Physical intuition

No finding. Redshift is given as a stretched length before the formula ("arrives with its wavelength stretched by the same factor as every other length"), and each of D_L and D_A gets its one-clause reason ("each photon loses energy to the redshift, and the photons arrive more slowly"; "the light left when the source was closer to us").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the integral the lesson rests on).
- **Evidence:** "Along its way the light crosses the comoving distance, the distance today between the source and us, D_C = (c/H₀)∫dz'/E(z')." No reason is given why the integrand is 1/E. The code shows it (`ray_distance`: "dchi/dtau = -1/a"), the prose does not; the step is one line (c dt = a dχ, and dt = da/(aH) = −dz/((1+z)H) after using 1 + z = 1/a).
- **Action (A):** One sentence and one line before the integral: light covers c dt of proper distance, which is c dt/a of comoving distance; with 1 + z = 1/a this becomes c dz/H.
- **What stays:** The equation as displayed, the two methods, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.2**
- **Weakness:** A symbol used without its name; a formula carried in a run-on sentence.
- **Evidence:** "Two observable distances follow from it, with D_M = D_C in a flat model and sinh or sin of √|Ω_k| D_C over √|Ω_k| in units of c/H₀ in an open or closed one:". D_M is never named in the prose (the code's docstring calls it "the transverse comoving distance").
- **Action (B):** Name D_M and give its three cases as one small display.
- **What stays:** The formula's content and the code.
- **Priority:** optional. **Status:** unconfirmed.

The Friedmann pair: see G2.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G3).
- **Evidence:** `draw_expansion` (24 lines), `draw_distances` (44), `draw_angular` (32), each whole between a table or claim and its figure. Read first: `draw_distances` evaluates the analytic forms on a grid with the same expressions as `distances` (`(1 + z) * einstein_de_sitter_comoving(z)` etc.); `draw_angular` evaluates `angular_diameter_distance` on a grid. Neither holds a calculation the text does not state.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** The figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G3).
- **Evidence:** `expansion_histories` (50 lines, 17 of them the table call), `distances` (63 lines, 37 of them two table calls), `hubble_law` (24 lines, 13 of them the table call).
- **Action (B):** Exact selections: in `expansion_histories` the loop with `expansion`, the `gap` and its `assert`, and `age`; in `distances` the loop with `ray_distance`, the two `assert`s; in `hubble_law` the three computing lines and the `assert` on the fitted orders.
- **What stays:** The "Code" section whole (`hubble_rate` with its guard, `expansion`, `age` with the substitution s = √a, the distance functions, `ray_distance`, which is the independent method and well chosen); `turnover`.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Scale hides the part the caption talks about.
- **Evidence:** Figure 2, log-log over three decades of D_L (screenshot `AST5-desk-09`); the caption says the models "part from [the Hubble law], and from each other, beyond a redshift of a few tenths", but on this scale the curves are indistinguishable below z ≈ 1, and the toy model's diamonds have no line to sit on.
- **Action (D):** Redraw (or add a panel) with D_L divided by cz/H₀ against z on a log z axis, same values; the Hubble law becomes the line at one and the departures are visible where the caption places them.
- **What stays:** Markers from the quadrature, the analytic lines, caption content, status.
- **Priority:** optional. **Status:** unconfirmed.

Figures 1 and 3 work: four histories crossing at "today" with one slope, and the maximum of D_A marked.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Answer before the question at the lesson's counterintuitive point (no deliberate moment).
- **Evidence:** The section title "Galaxies that look larger again" and its first sentence ("The angular diameter distance ... is searched numerically for its largest value") give the result before the reader can predict it; nothing asks whether a galaxy twice as far looks half as large. The derivation needed to predict it (D_A = D_M/(1+z)) is already on the page.
- **Action (A):** Open the section with the question (does a galaxy of fixed size keep shrinking on the sky as the redshift grows?) and the hint that D_M grows while 1/(1+z) falls; let Figure 3 answer.
- **What stays:** The search, the claim with z = 5/4, the numbers.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Ends on an interpretation of the last result, not on the answer to the opening question.
- **Evidence:** Last prose before Limits: "The light of a more distant galaxy left it when the universe was so much smaller that the galaxy filled a larger angle of the sky." The opening's question ("How far away is a galaxy?") is answered only in the self-check.
- **Action (A):** A short last paragraph of the worked examples: three distances that agree at low redshift and part by (1 + z)², the Hubble law as their common first order, and the q₀ term as the first place the contents show; then Limits.
- **What stays:** All claims and numbers.
- **Priority:** desirable. **Status:** unconfirmed.

The kinds of result are clear: every claim is "numerically verified" against an analytic case or the second method, and Limits says the lesson fits no data.

### 8. Exercises

No finding. Three exercises of different kinds (magnitudes from D_L, the onset of acceleration by minimisation against a closed form, an angular size), each tied to the central idea; the self-check tests the (1 + z)² point with well-built distractors. Checked: z = (2Ω_Λ/Ω_m)^{1/3} − 1 = 0.671 for 0.3/0.7, and ȧ is smallest where ä changes sign, as the hint says.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (a declared prerequisite whose use is never named).
- **Evidence:** Front matter: `prerequisites: lessons: [special-relativity, numerical-integrators]`; the course introduction: "Special relativity and spacetime sets up the spacetime that Relativistic orbits and Cosmic expansion and redshift need". The lesson never names special relativity or what it takes from it; the one place it touches it, "The shift is not a Doppler shift of galaxies flying through space", does not point back.
- **Action (A):** One clause where the redshift is introduced that says what is taken from the special-relativity lesson (light's fixed speed in every local frame; the Doppler shift that the cosmological redshift is not), or remove the prerequisite if nothing is taken (an E-type decision for the owner, since it changes the course introduction's sentence).
- **What stays:** The prerequisite list until decided; the introduction sentence.
- **Priority:** optional. **Status:** unconfirmed.

### 10. The rendered page

No further finding. The order on screen is the order of the argument. Balance: code 46 % of the desktop height, of which 3 900 px (the "Code" section) stand before the first worked example; three figures, 5.9 %. At 375 px four tables and the Friedmann pair scroll (G2, S4); the expansion table's verdict column is the one off-screen.

**Reading pleasure:** Pleasant where it explains: the paragraphs on what each term of E(a) does and on the two distances are short and vivid. What hurts it is the rhythm of the worked examples (G3): each result is reached through a description of the cell and about 60 lines of code, so the surprise of the turnover arrives without suspense.

**Keep:** the opening image of space stretching with the light; the one-clause reasons for D_L and D_A; the second, independent method (`ray_distance`) as the check where no closed form exists, and the sentence "the agreement of the two methods is the check"; the Hubble-law table whose two gap columns show orders one and two; the observation that D_L = 4 D_A at z = 1; the self-check.

---

## AST6, Gravitational-wave chirp simulation (`site/lessons/astrophysics/07-gravitational-wave-chirp/`)

- **Slot:** AST6, course lesson 7 of 10 (header: 7 of 11, S1).
- **Archetype:** model or simulation (a computation from first principles checked against a closed form, with the gap predicted).
- **Earlier revisions:** F93 (first version), F171 (figure language). None under the principles.
- **Central question (reader's statement):** If we compute the gravitational wave directly from the motion of two bodies, does it match the closed-form chirp, and what does the chirp then tell about the two masses?
- **Answer (reader's statement):** It matches, and the remaining gap is the predicted first correction for an orbit that shrinks during a turn (57/32 ε² in amplitude, 5/4 ε in phase); at leading order frequency and amplitude depend on the masses only through the chirp mass, so binaries of one chirp mass share one waveform until the innermost stable orbit of each total mass ends it.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Boilerplate introduction (opens on the previous lesson's content; the second paragraph is a roadmap; the physical question is never asked).
- **Evidence:** First sentence: "The gravitational-wave strain lab of the mechanics course derives the chirp of two bodies spiralling together and fits it to the strain that the LIGO detectors measured." Second paragraph: "This lesson builds the wave itself from the motion ... The lesson then looks at the two polarisations of the wave, at binaries that the leading-order chirp cannot tell apart, and at where the model ends." The course introduction asks the question this lesson answers ("What does the wave from two bodies spiralling together say about their masses, and what does it leave open?"); the lesson does not.
- **Action (A):** Open with the situation and the question (two black holes too far to see; a wave a fraction of a proton across; what in it fixes their masses?), then one sentence on what the strain lab already did and what this lesson adds; keep "The comparison does not come out exact, and the gap turns out to have a predicted size", which is the best hook of the page.
- **What stays:** The statement that the measurement is in the strain lab; the Lean pointer; every fact of both paragraphs.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Dense interpretation paragraph with two similar numbers that the reader cannot tell apart; a repeated number.
- **Evidence:** After Figure 1, one paragraph carries sixteen numbers. Two sentences apart: "at the innermost orbit the lead is 0.045 radians" and "where the amplitude is off by 2.3e-03 and the phase by 0.040 radians". The first is the wave against twice the orbital phase, the second the wave against the closed form counted from the start (the initial lead, 5.2e-03, removed), which the paragraph does not say. Later: "The 29.9 ms between the two is what the closed form gives as the time left at that frequency, 29.9 ms".
- **Action (A):** Split the paragraph after the claim into the phase story (say which comparison each phase number is) and the timing story; give 29.9 ms once.
- **What stays:** Every number and the claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. "A sphere that pulses has no quadrupole at all and sends no wave; two bodies on an orbit have one that turns with them. Because the pair looks the same after half a turn, its quadrupole repeats twice per orbit, and the wave has twice the orbital frequency." The picture comes before the circular-orbit formula, and "slowness" is defined as a physical fraction ("the fraction by which the orbit shrinks while it turns through one radian").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the source of the lesson's two headline constants).
- **Evidence:** "For the inspiral, a ∝ (t_c − t)^{1/4} and ω ∝ a^{−3/2}, so the bracket is 1 + ε² + (5/4) i ε." The three terms of the bracket each need a line (with a² ∝ (t_c − t)^{1/2}: (d(a²)/dt)/(ωa²) = −2ε, ω̇/(2ω²) = (3/4)ε, (d²(a²)/dt²)/(4ω²a²) = −ε²); 5/4 = 2 − 3/4 is the whole point of the later check. (Checked by the reader: the bracket and 57/32 = 1 + 25/32 follow.)
- **Action (A):** Show the three ratios in one short display or sentence each, before "so the bracket is".
- **What stays:** The bracket, ε, 57/32 and 5/4, the sign convention paragraph.
- **Priority:** desirable. **Status:** unconfirmed.

The h+/h× pair and the second-derivative bracket scroll at 375 px (G2). The circular-orbit step ("Seen face on ... the formula gives") is short and routine at this level; not a finding.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G3).
- **Evidence:** `draw_waveform` (63 lines, 1 524 px) between the chirp table and Figure 1; `draw_same_chirp_mass` (34 lines). Read first: `draw_waveform` computes the envelope from `strain_amplitude` (stated: "closed-form amplitude") and thins the markers; `draw_same_chirp_mass` only plots. No hidden calculation.
- **Action (B):** `source_link(..., figure=True)` under both figures.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page; a return dictionary of twelve entries (housekeeping) (G3).
- **Evidence:** `chirp_check` (74 lines, 1 787 px): the computing part is about 20 lines (the gaps, `lead`, `phase_gap`, the three asserts with 57/32 and 5/4); the rest is the row list, the 8-column table call and the returned dictionary. Also `inclination_scan` (39, the table half), `same_chirp_mass` (36), `band` (33).
- **Action (B):** Exact selections of the computing lines and asserts; the table and the return behind the link.
- **What stays:** The three asserts of `chirp_check` and their comment "The first corrections: amplitude (57/32) eps², phase +(5/4) eps."; `waveform` whole (a 7-line pipeline that is the method in one view); the comment in `inclination_scan` on the ε² residual; the "Code" section (`inspiral`, `positions`, `quadrupole`, `second_derivative`, `polarisations`, the closed forms), well chosen.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** The lesson's main result has no picture (a table carries it alone).
- **Evidence:** Figure 1 shows the agreement at the scale of the whole chirp (screenshot `AST6-desk-08`); the gaps that the page predicts and checks (amplitude gap / ε² near 57/32, lead / ε near 5/4) are only in the 8-column table, 721 px wide at 375 px (S4).
- **Action (D):** A small figure (or a third panel) of the two ratios against time or frequency with the predicted constants as labelled reference lines, from the values `chirp_check` already returns (`eps`, `amplitude_gap`, `lead`).
- **What stays:** Figure 1, the table, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

Figure 2 works well: one track, three end markers, and an enlarged last tenth of a second that shows where each binary stops.

### 7. Experiments and results

No finding. The derivation makes the predictions before the runs ("the computed wave should be ahead of the closed form in phase by 5/4 ε, and larger in amplitude by ... 57/32 ε²"), and each claim says what it means: "The chirp of this model measures one number; the strain lab reads that number from data. The two masses separately enter only through the end of the inspiral ... and through the corrections of the next order in v/c". The last example opens with its reason ("How long a binary stays in a detector's band ... decides how well it can be measured"). The worked examples end on the band ("why the light binaries test the model hardest"), not on the chirp-mass answer; the answer is stated clearly one section earlier, so this is not recorded as a finding.

### 8. Exercises

No finding. Exercise 2 (the slowness at the ISCO depends only on η) is a real derivation that ties ε back to the masses; exercise 1 gives the scale of a strain (3.6e-19 m on a 4 km arm, checked). The self-check tests the central point with distractors that name real misconceptions.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (a result of the course used without naming where it was found).
- **Evidence:** "The innermost stable orbit": "In general relativity a circular orbit of a small body about a black hole is unstable inside a = 6GM/c²". The relativistic-orbits lesson (AST4) derives exactly this ("At the critical value the stable and the unstable orbits meet at r = 6m"), and the lesson does not say so.
- **Action (A):** One clause pointing to AST4 by `{slot:...}` for the origin of 6GM/c², keeping the caveat on comparable masses.
- **What stays:** The value, the caveat, the formula for f_ISCO.
- **Priority:** desirable. **Status:** unconfirmed.

The link to the strain lab and the Lean proof is explicit and says what each contributes.

### 10. The rendered page

No further finding. The order on screen is the order of the argument. Balance: code 45 % of the desktop height, two figures 4.8 %; at 375 px two equations and five tables scroll (G2, S4), the chirp-check and band tables at more than twice the column width.

**Reading pleasure:** The explanation is the best physics writing of the group: the quadrupole picture, "The approximation sign above hides a step", and a predicted gap that is then found make a real story. The worked examples lose it: 300 lines of code and a sixteen-number paragraph stand between the reader and the payoff.

**Keep:** the pulsing sphere and the twice-per-orbit argument; "The approximation sign above hides a step" and the slowness ε; the check in two steps (orbit against closed form, wave against orbit); the three binaries of one chirp mass; the detector-band example and its reason; exercise 2.

---

## AST7, Exoplanet transit simulation (`site/lessons/astrophysics/08-exoplanet-transit/`)

- **Slot:** AST7, course lesson 8 of 10 (header: 8 of 11, S1).
- **Archetype:** model or simulation.
- **Earlier revisions:** F93 (first version). None under the principles.
- **Central question (reader's statement):** What does the dip in a star's light, as a planet crosses it, tell us about the planet and its orbit, and how do the impact parameter and a darker limb change that dip?
- **Answer (reader's statement):** The depth gives (R_p/R)² on a uniform star, the total and full durations give the impact parameter and a/R (and with the period the star's density); a larger impact parameter shortens the transit and lengthens ingress and egress, a grazing one is shallower than p², and limb darkening rounds the bottom and deepens a central transit by about a fifth.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Second paragraph: "This lesson simulates a transit from first principles: it integrates the planet's orbit in three dimensions, finds the moments at which the planet's disk touches the star's, and counts the light lost on a grid over the planet. It checks the result against the analytic geometry, then varies the impact parameter and the brightness profile of the star." The first paragraph is a strong situation and already says what the dip reveals.
- **Action (A):** Replace the method list by the question the reader can now feel (can one dip, without seeing the planet, give its size and the tilt of its orbit, and what could fool us: a grazing crossing, a darker limb?); keep the last sentence on the measured lab.
- **What stays:** The first paragraph and its not-verified sentence; the pointer to the lab.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. Plain and concrete ("the star dims by a fraction of a per cent for a few hours, once every orbit"); the limb-darkening reason is a good sentence ("there the line of sight enters the hot interior at a slant and sees only the cooler outer layers").

### 3. Physical intuition

No finding. "A planet in front of the bright centre hides more than its share of light, so the depth of a central transit exceeds p²; near the limb it hides less", given before the run; the T14 ∝ P^{1/3} consequence is said in words ("crosses its star more slowly but for longer").

### 4. Mathematics

No finding. The projected distance d² = b² + (a sinθ sin i / R)² and the contact condition are derived in the text (checked); the disk integral of the quadratic law and the substitution r dr = −μ dμ are named. The T14/T23 pair scrolls at 375 px (G2).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Long listing that is mostly input validation.
- **Evidence:** `transit_orbit` (75 lines, 1 811 px; the longest block of the page): a 17-line docstring and 16 lines of `ValueError` guards on the inputs (p ≤ 1, a outside the star, |b| < 1 + p, 0 < i < π, t increasing); the physics is about 15 lines (`rates` with −GM r/|r|³, the `crossing` event with its "behind the star" guard, the `solve_ivp` call with the step kept below the sample spacing).
- **Action (B):** Exact selection of `rates`, `crossing` and the `solve_ivp` call, with the validation behind the "Full function" link.
- **What stays:** The `y[2] <= 0` guard (it decides that only the transit, not the occultation, is found) and `max_step`, which the docstring justifies; `orbit_start`, `grid_flux`, `overlap_area`, `durations`, `central_depth` whole (they are the method and the references).
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Drawing code and table formatting on the page (G3).
- **Evidence:** `draw_transit` (35 lines), `draw_impacts` (18), `draw_limb` (29) whole; they compute nothing beyond the 1 − p² line the caption names. `one_transit` (34 lines, 17 of them the table), `impact_scan` (43, of them 20 the table and a formatter `cell`), `limb_darkening` (31, 12 the table).
- **Action (B):** `source_link(..., figure=True)` for the three drawing functions; exact selections of the computing lines and asserts of the three experiment functions.
- **What stays:** The asserts (depth within 1e-3 of p², durations within 1e-9, the `isnan` check for the grazing case); `simulate` (it shows the inversion i = arccos(bR/a)).
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding. Three figures in the current figure form, each answering its section's question: the box with its four contact lines, five impact parameters told apart by line style and colour, the rounded limb-darkened dip against 1 − p². Captions state the conclusion ("a grazing transit has no flat bottom and is shallower than the ratio of the areas").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Mechanics before question (G3), in the example where a prediction is cheapest.
- **Evidence:** "The impact parameter": "The same planet is put on orbits of five inclinations, from a central transit to a grazing one." The reader holds T14 and T23 as functions of b and could predict both trends and the grazing case; the page tells them in the caption.
- **Action (A):** One sentence before the cell: what should happen to T14, to the ingress, and to the depth as b passes 1 − p (the self-check then confirms the reading).
- **What stays:** The cell, table, figure and claim.
- **Priority:** optional. **Status:** unconfirmed.

The interpretations are good and say what each result is for: "A single dip gives the depth, T14, and T23, three numbers from which p, b, and a/R follow for a known period; with the period, Kepler's third law then gives the density of the star."; "a fit that took the star as uniform would overestimate the planet's size". The last sentence before Limits hands over to the lab with a reason ("its coefficients are fitted together with the planet").

### 8. Exercises

No finding. Exercise 1 (the Earth seen from afar: 84 ppm, 13.1 h, 0.47 %; checked) gives the scale and the reason for surveys; exercise 2 tests the P^{1/3} law and explains the deviation at short periods. The self-check targets the central reading of a dip.

### 9. Connections

No finding. It names the prerequisite it uses (the Kepler orbit, through Kepler's third law for a/R) and the lab it prepares, "where the same quantities are read from a measurement with noise"; AST8's opening takes exactly that hand-off.

### 10. The rendered page

No further finding. The order on screen is the order of the argument. Balance: code 49 % of the desktop height, the highest of the group, with 5 000 px of the "Code" section before the first worked example; three figures, 5.4 %. At 375 px the T14/T23 pair and four tables scroll (G2, S4).

**Reading pleasure:** The opening and the geometry are a pleasure: a reader learns why a planet that cannot be seen can be measured. The page then becomes a code page; the three figures are good but arrive after a long walk.

**Keep:** the opening paragraph; the derivation of the contact times from the projected distance; "The simulation does not use the overlap formula", which makes the check independent; the grazing transit at 0.80 of p² and its consequence; the 21 % deeper central transit and what it means for a fit; the Earth exercise.

---

## AST8, Exoplanet light curves lab (`site/lessons/astrophysics/09-exoplanet-light-curves/`)

- **Slot:** AST8 ("Experimental: real exoplanet light curves" in `site/curriculum.yaml`), course lesson 9 of 10 (header: 9 of 11, S1).
- **Archetype:** measured-data investigation (with a model checked before the data).
- **Earlier revisions:** the lab's own feature (#420/#489), F174 (compact header). Calibration example of F168, diagnosed and not revised (`docs/teaching-calibration.md`, "Measured data: AST8"); none under the principles.
- **Central question (reader's statement):** Does the transit model of AST7 describe the dips of a real star recorded by TESS, what geometry does it give and how well is that known, and what in the data does the model not explain?
- **Answer (reader's statement):** Yes with a limb-darkened star and a curved baseline per transit (a uniform star is rejected by its residuals): p = 0.0980 ± 0.0004, b = 0.40 ± 0.03, depth 10 696 ± 29 ppm, T14 = 2.188 h; but these errors are lower bounds (reduced chi-square 1.16, mid-times scattering 1.5 times their errors, the normalisation moving p by about one error), the transit and catalogue densities differ by 20 %, and nothing bounds the pipeline's corrections.

### 1. Introduction

No finding. The opening says what AST7's agreement did not show ("It says nothing about whether a real star and a real planet look like the model"), what was measured and by whom (TESS, sector 29, two-minute cadence), and asks the lab's three questions in the reader's terms.

### 2. Language

No finding. Precise and honest without being defensive; the hedges name conditions ("Either the transits really come at irregular times, or, more plausibly for a period this stable, the noise is correlated over minutes ... These data cannot tell the two apart.").

### 3. Physical intuition

No finding. The curved baseline is explained physically after it is shown ("A brightness that changes twice per orbit is what a star stretched by the planet's tides would show"), with the lab's own scope ("The lab tests neither explanation and fits neither effect. It needs only the consequence"); the a–b correlation gets a picture ("a smaller orbit and a more central crossing make nearly the same dip").

### 4. Mathematics

No finding beyond G2 (the d(t) display scrolls at 375 px; F168 recorded it). The three essential pieces (projected distance, the flux as a sum over rings, σ_g = √(J C Jᵀ) with the reason the off-diagonal terms matter) are on the main route, as F168 found.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page (diagnosed in F168 for `geometry_table` and `sensitivity_table`; one more instance).
- **Evidence:** `geometry_table` (32 lines): only `propagate_correlated(...)` and `inflate = np.sqrt(shape.reduced_chi2)` compute. `sensitivity_table` (42 lines): the loop with `reference.normalise` and `reference.fit_shape` computes, the rest records. `cleaning` (37 lines): four masks compute, the rest is an eleven-entry dictionary and the table.
- **Action (B):** Exact selections: the propagation and the scaling by √χ²_red in `geometry_table`; the loop over the normalisations in `sensitivity_table`; the masks and `good` in `cleaning`.
- **What stays:** `limb_flux`, `propagate_correlated`, `phase_curve`, `one_transit`, `fit_shape` (its docstring gives the reason the ephemeris is fitted apart), `fit_uniform_star`, the TIC region; no drawing code is shown, which is right.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (data-figure form, S5).
- **Evidence:** Figure 2 at 375 px (screenshot `AST8-phone-13`): three panels in a 299 px image; the panel titles and axis labels are about 4 px high and the legends unreadable; the reader cannot tell the baseline points from the in-transit points by their legend. Figures 3 and 4 are similar in kind.
- **Action (D, central where `pbc.data.plotting` sets the sizes):** Redraw the data figures for the phone with the current figure sizes and fonts, same data, layers and status; record before and after.
- **What stays:** Data, the measured/model separation, residual panels, credits, statuses, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed (observed at 375 px).

On desktop the figures are exemplary: measured points, binned means, two models drawn apart, residuals on the same axis.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (diagnosed in F168; still so; the authoring rule "A measured-data lab shows its first observation early").
- **Evidence:** The first cadence the reader sees is Figure 1 at 10 776 px of 25 836 on desktop (16 791 of 36 100 on a phone), after five assumptions, the explanation of cleaning, baseline, model and propagation, two listings, the model check, the data card (S6, G1) and the cleaning listing and table.
- **Action (C):** Move Figure 1 (the light curve as the file gives it, status `calibrated`, with "the dips are visible without any model") to the opening or a short section before "Assumptions", leaving the lineage (cleaning, normalisation, fit, residuals, uncertainty) in its order; record the executed-output diff.
- **What stays:** Every section and identifier, the lineage order, the figure, its status and the observational claim on the 21 dips.
- **Priority:** desirable. **Status:** confirmed for the position (probe2); unconfirmed for the action.

The kinds of result are kept apart and labelled throughout, and "What the lab shows" answers all three opening questions and names what no number bounds.

### 8. Exercises

No finding. The self-check (which of three numbers says how well b is known) is the lab's interpretation moment and its solution is a model of honest uncertainty. The two exercises differ in kind (a derived size with an uncertain input; why the period is so precise). Checked: 0.38 s and 91 757 km.

### 9. Connections

No finding. The opening names exactly what AST7 established and what it could not; the ring model is checked against AST7's closed forms and grid before any data ("The model before the data").

### 10. The rendered page

No further finding. Balance: code 28 % of the desktop height, four figures 8.3 %; the page is long on a phone (36 100 px) mainly through the data card, the four provenance blocks (collapsed, good) and four tables that scroll (S4). The order on screen is the order of the argument except for the first observation (7.1) and the card's derived results (G1).

**Reading pleasure:** A serious and rewarding page; the sentence "fitting the wrong model still returns numbers, with small standard errors, and only the residuals show that they mean little" is the kind of line a reader remembers. The long wait for the first light curve and the card that tells the results in advance are what blunt it.

**Keep:** the bridge from AST7; the model checked before the data; the phase curve that justifies the parabola before it is used; the uniform-star fit as a wrong model rejected by its residuals; the correlated-versus-independent errors (29 against 244 ppm); the mid-times paragraph; the sensitivity table "not an uncertainty interval"; the density check left unresolved; "What the lab shows"; the self-check.

---

## AST9, Galaxy rotation curves lab (`site/lessons/astrophysics/10-galaxy-rotation-curves/`)

- **Slot:** AST9 ("Experimental: galaxy rotation curves" in the curriculum), course lesson 10 of 10 (header: 10 of 11, S1).
- **Archetype:** measured-data investigation (with the model checked before the data).
- **Earlier revisions:** the lab's own feature (#470/#502), F174 (compact header), the figure-status and credit rollout (#531/#540). None under the principles.
- **Central question (reader's statement):** Can the gas and stars of disk galaxies, with any mass of the stars, produce their measured rotation speeds, and if not, how much is the missing mass constrained once the uncertainties the files leave out are taken in?
- **Answer (reader's statement):** No: without a halo the reduced chi-square is 167 or more under every tilt and distance tried, because the baryons' speed falls where the curves stay flat; a spherical halo of either shape fits, but the residuals are correlated, the halo's shape comes out differently per galaxy and with the error floor, and the stars' mass trades against the halo's, so a rotation curve alone fixes neither.

### 1. Introduction

No finding. The opening sets a prediction the reader can hold before any data ("so far out, where little light is left, the speed of the gas should fall off like a planet's"), says what was measured and by whom (radio Doppler speeds compiled by SPARC), and asks the question with its honest second half ("how sure is that once the uncertainties that the files leave out are taken in?").

### 2. Language

**Finding 2.1 (SCIENTIFIC, observation)**
- **Weakness:** A claim's wording that may understate a fact (a fit above the stated upper limit described as "at" it).
- **Evidence:** Claim (NGC 2841, the core fit): "the core fit puts Υ at 1.09, at the galaxy's maximum disk of 1.07." The explanation defines the maximum disk as "the largest Υ for which they exceed no point's V_obs + errV" and says "The stars can be heavier only up to a point". A reader stumbles: the fit is above that point. Exercise 1's output repeats the case (0.88 against 0.85 at the larger distance).
- **Action (E):** Check in `pbc.data.reference.sparc_rotmod.maximum_disk` and the fit whether the core fit at Υ = 1.09 does put the baryons above V_obs + errV at some point (and where), and, if so, whether the claim should say "just above" and the exercise's sentence ("both in the fit and at the maximum disk") remains as intended. The text of a claim changes only through that check.
- **What stays:** The numbers, the exercise, the not-verified remark on 3.6 µm.
- **Priority:** optional. **Status:** unconfirmed.

Otherwise the prose is lively and exact ("The fit has to choose: heavy enough stars to reach the flat outer curve overshoot the inside, and light enough stars for the inside fall short outside.").

### 3. Physical intuition

No finding. Shell theorem in words before the formula; "a speed that stays constant needs M(<r) to grow in proportion to r"; the signed gas term explained by the ring of gas pulling outward; why tilt cannot help ("it scales the inside and the outside alike, and the misfit is a change of shape").

### 4. Mathematics

No finding. The derivations are short and each step has its reason; the shell sum is an independent check of the shell argument. The v²/M(<r) pair and the V² sum scroll at 375 px (G2).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page while the analysis behind three conclusions is not shown (the display choice inverted).
- **Evidence:** On the page: `draw_curves` (62 lines), `draw_mass_models` (21), `draw_degeneracy` (108 lines, 2 600 px, the longest block of the group; screenshot `AST9-desk-15`), together about 190 lines, with internal comments such as "(Issue #531)". Read first: they compute only the residual `galaxy.v_obs - model.total(galaxy)` (named in the panel titles) and the components at a given Υ. Not on the page: `neighbour_correlation` (3 lines, the basis of "Are the errors honest?"), `maximum_disk` (4 lines, `src/pbc/data/reference/sparc_rotmod.py` l. 159, used in four claims), `at_distance` and `scaled_speed` (the transformations behind the robustness table, called by the displayed `variants`), and `stellar_profile` (the χ² profile behind Figure 3). The prose states each transformation, so nothing is hidden; but the code the learner reads is the drawing, not the analysis.
- **Action (B):** `source_link(..., figure=True)` for the three drawing functions; show instead `maximum_disk`, `neighbour_correlation` (with `normalised_residuals`), `at_distance` and `scaled_speed`, and `stellar_profile`, whole (they are short), each where its result is read.
- **What stays:** `enclosed_mass`, `circular_speed_squared`, `shell_pull`, `shell_sum_speed_squared`, `fit_mass_model` (the grid start and the absolute sigma are part of the method), the choices region, `variants`.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `model_check` (46 lines; a `below` formatter and the 6-column table with a 6-line caption string that the rendered table repeats).
- **Action (B):** Exact selection of the loop over halos and radii (`exact`, `from_mass`, `summed`, `outer` and the three differences).
- **What stays:** The check, its table and claim.
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width, and small at desktop (data-figure form, S5).
- **Evidence:** Figure 1, five panels and a key in a 2 × 3 grid drawn at `figsize=(6.4, 3.5)` with 6.5 to 8 pt fonts: at 375 px it is 299 × 172 px and no label, title or key entry can be read (screenshot `AST9-phone-16`). Figure 3 (three columns, legends at 5.3 pt) is hard to read even at 1280 px (screenshot `AST9-desk-16`); Figure 2 likewise.
- **Action (D):** Redraw with the current figure sizes and fonts (for Figure 1, e.g. a taller grid or two rows of panels with a shared key), same data, layers, roles and statuses; record before and after.
- **What stays:** The measured points with errV, the SPARC models drawn apart, the residual panels, the χ² profile, captions, alt texts, credits.
- **Priority:** desirable. **Status:** confirmed (observed).

The design of the figures is good: measured points apart from the team's models, residuals under each fit, the profile with the maximum disk as a reference line.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (the authoring rule "A measured-data lab shows its first observation early").
- **Evidence:** The first rotation curve the reader sees is Figure 1 at 15 401 px of 29 036 on desktop (23 044 of 41 243 on a phone), after the explanation, five listings of the model and the fit, the choices region, the 46-line model check and its table, the open data card (S6, G1), and the 62-line `draw_curves`. The opening has already made the reader expect a falling curve; the flat curve that contradicts it is the moment of the lab, and it comes at the middle of the page.
- **Action (C):** Show Figure 1 (status `processed`, "Nothing is fitted here") in the opening or a short section before "Assumptions", directly after the prediction; keep the model check before the fits and the lineage in order; record the executed-output diff.
- **What stays:** Every section, identifier, claim and the order of cleaning, fit and robustness.
- **Priority:** desirable. **Status:** confirmed for the position (probe2); unconfirmed for the action.

The rest of the item works unusually well: each conclusion is checked against the systematics the files do not carry, the correlated residuals are tested and their consequence stated ("a value near one is no confirmation of a model, a value of ten no refutation of it"), and "What the lab shows" answers the opening question with its limits.

### 8. Exercises

No finding. The distance exercise teaches the scaling Υ ∝ 1/k (checked: ratio 0.80) and ties it to the heavy Υ of NGC 2841; the mass exercise gives the missing-mass fraction (19 %; 2.28e11 M_sun checked). The self-check is excellent: it tests the lesson's hardest point (a χ² difference of correlated residuals is no probability).

### 9. Connections

No finding. The Kepler-orbit lesson is used for what it gave ("found its speed, √(GM/a): the farther out, the slower") and recalled in the explanation and the hint of exercise 1. AST9 is the last lesson of the course; its last sentence on a modified force law matches the course introduction's "What comes next". Navigation: S2.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide tables hide the verdict columns on a phone.
- **Evidence:** At 375 px the robustness table is 967 px wide and the fits table 930 px in a 318 px column (probe); the columns the claims read (the ratio "baryons over best halo, smallest", the DDO 154 cusp and core, the neighbour correlation) are off-screen. S4 is the site finding; this is the instance where it hurts most in the group.
- **Action (C):** Split the robustness table into the all-galaxy columns and the DDO 154 / NGC 2403 columns, and the fits table into the fit values and the diagnostics (reduced chi-square, neighbour correlation); record the executed-output diff.
- **What stays:** Every number and row.
- **Priority:** desirable. **Status:** confirmed (probe at 375 px).

Balance: code 33 % of the desktop height (190 lines of it drawing code, 5.1), three figures 3.8 %, the lowest figure share of the group for a lab whose argument is visual; the longest page of the group (41 243 px on a phone).

**Reading pleasure:** The most inviting opening and the most mature argument of the group: a prediction, a measurement that breaks it, then a careful account of what that does and does not establish. It is hurt by the half page of code and card before the first curve, by a 108-line drawing listing in the middle of the strongest section, and by figures too small to read on a phone.

**Keep:** the opening prediction from the Kepler orbit; the shell theorem in words and its numerical check "the outer shells pull nothing"; "The fit has to choose"; "Are the errors honest?" and its conclusion about χ²; why tilt cannot rescue the baryons; the cusp-or-core section with its last sentence ("Twelve correlated points of one galaxy are not a measurement of the dark matter's profile"); the bar of NGC 2903 left out and said so; the degeneracy figure and "Which disk is real a rotation curve alone does not decide"; "What the lab shows"; the self-check.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 data card gives the lab's derived results before the lineage (AST8, AST9) | E (central) | desirable | none |
| Group | G2 `\qquad` pairs and two long equations scroll at 375 px (all five) | B | desirable | none |
| Group | G3 drawing code whole and experiment functions with their table calls on the page; examples open with the cell's mechanics (AST5 to AST7 fully, AST8 and AST9 in part); no `source_link` in the group | B (A for the openings) | desirable | none |
| AST5 | 4.1 the comoving-distance integral without its one-line reason | A | desirable | none |
| AST5 | 7.1 the turnover given before the reader can predict it; 7.2 no conclusion back to "How far away is a galaxy?" | A | desirable | none |
| AST5 | 5.1/5.2 three drawing functions and table formatting (G3) | B | desirable | none |
| AST5 | 9.1 special relativity a prerequisite whose use is never named | A (or E: drop it) | optional | none |
| AST6 | 1.1 opens on the strain lab and a roadmap; the course's question about the masses is never asked | A | desirable | none |
| AST6 | 4.1 the bracket 1 + ε² + (5/4)iε given with "so" | A | desirable | none |
| AST6 | 6.1 the predicted gaps (57/32, 5/4), the lesson's result, only in an 8-column table | D | desirable | none |
| AST6 | 2.1 sixteen-number paragraph, two phase numbers (0.045, 0.040) not told apart; 9.1 ISCO used without pointing to AST4 | A | desirable | none |
| AST7 | 1.1 roadmap paragraph | A | desirable | none |
| AST7 | 5.1 `transit_orbit` 75 lines, mostly docstring and input guards | B | desirable | none |
| AST7 | 5.2 drawing and table code (G3) | B | desirable | none |
| AST7 | 7.1 no prediction before the impact-parameter scan | A | optional | none |
| AST8 | 7.1 first observation after all processing (F168's gap, unrevised) | C | desirable | none |
| AST8 | 6.1 data figures illegible at 375 px | D (central) | desirable | none |
| AST8 | 5.1 `geometry_table`, `sensitivity_table`, `cleaning` whole | B | desirable | none |
| AST9 | 5.1 190 lines of drawing code shown; `maximum_disk`, `neighbour_correlation`, `at_distance`/`scaled_speed`, `stellar_profile` not shown | B | desirable | none |
| AST9 | 7.1 the flat curve that breaks the opening's prediction appears at mid-page | C | desirable | none |
| AST9 | 6.1 Figure 1 (and 2, 3) illegible on a phone, small at desktop | D | desirable | none |
| AST9 | 2.1 "Υ at 1.09, at the galaxy's maximum disk of 1.07": a fit above the defined upper limit | E | optional | SCIENTIFIC: check `maximum_disk` and the core fit of NGC 2841 (which point is exceeded), then the claim's wording and exercise 1's sentence |

Recurring patterns: the "Code" section of AST5 to AST7 is good and stays; what weighs is the uniform shape of the worked examples (G3). The two labs are the strongest pages of the group and share two fixable things: the first observation late, and data figures sized for a desktop.
