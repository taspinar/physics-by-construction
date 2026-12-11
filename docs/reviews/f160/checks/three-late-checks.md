# Three late scientific checks: MAT3 2.1, RR4 7.3, FL3 7.3

Date: 2026-12-09. Independent second reading; read-only with respect to the
repository (main at 094f0c1, clean). Small computations were run on the
committed data sample with `uv run --locked python -I` from scripts in the
session scratchpad; the published pages were fetched with curl on 2026-12-09.

| Finding | Classification | What is affected | Changes claim / equation / assumption / value / output / code | Confidence |
|---|---|---|---|---|
| MAT3 2.1 Saint-Venant "same resultant" | wording too wide | one prose sentence (l. 214-215), outside the claim spans | no | high |
| RR4 7.3 card uncertainty vs standard error | unclear explanation | prose (a missing sentence near l. 291-299 or in Limits) | no | medium-high |
| FL3 7.3 "agrees with him in kind"; shear-layer order "near two" | wording too wide | prose l. 306-307; the claim span l. 232-235 (its text, not its value) | yes, the text of one claim span if the shear-layer part is taken up; no value, output or code | high (prose), medium-high (order) |

---

## 1. MAT3 2.1, Saint-Venant's principle

**Source.** `site/lessons/materials/03-elasticity-and-deformation/index.qmd:214-217`:
"**Saint-Venant's principle** says that two loads with the same resultant
produce the same stress far from where they act; [for a strip the difference
decays exponentially, over a distance of the order of its width]{.not-verified}."
Used again at l. 417-419: "Saint-Venant's principle is visible: whatever the
wall does, a plate longer than a few heights carries the load in the uniform
state over most of its length."

**The principle, correctly.** If the loads on a small part of the boundary are
replaced by another system of loads on the same part that is statically
equivalent (the same resultant force and the same resultant moment about any
point), the stresses change substantially near that part but negligibly at
distances large compared with its size (Timoshenko and Goodier's form; in the
modern form of von Mises and Sternberg it is a statement about self-equilibrated
load differences, whose effect decays with distance; for a strip the decay is
exponential, the Papkovich-Fadle eigenfunctions, as the not-verified span says).
Conditions: (i) equal resultant force and equal resultant moment, (ii) the
loads act on the same region, small compared with the distance considered,
(iii) linear elasticity. In 2D, "the same resultant force" alone is not enough:
two loads with the same net force but different moments differ by a couple,
which produces a bending stress that does not decay along a strip (it is the
beam's bending moment). So the sentence, as a general statement, drops a
necessary condition.

**What the lesson's run does.** The comparison is between the roller support
and the clamp of the same plate under the same uniform traction on the right
edge (l. 370-419, `fig-plate`). The two support reaction systems both balance
the same applied load. For any statically determinate or indeterminate support
of a body in equilibrium, global equilibrium forces the reactions to carry
minus the applied load's resultant force *and* moment; in the discrete
problem this is exact, because the stiffness matrix annihilates the rigid-body
modes (translations and the linearised rotation), so the rigid-body vector
dotted with reactions-plus-loads is zero to round-off. The run checks only the
x-force balance (`src/pbc/materials/experiments/elasticity_and_deformation.py`,
`clamped`, `balance = abs(result.reactions[0::2].sum() + applied) / applied`),
but the moment balance holds automatically, and by symmetry it is zero for both
supports anyway. So the loads the lesson compares are statically equivalent;
the run and the figure illustrate the principle correctly.

**Classification: wording too wide.** The sentence omits the moment condition
(and, less importantly, "on the same small region"); it does not mislead about
what the lesson computes, because any two support systems that hold the same
loaded body are statically equivalent. The reader's finding is right in
substance.

**Smallest correction (not made).** l. 214-215: "two loads with the same
resultant force and moment (statically equivalent loads) acting on the same
part of the boundary produce the same stress far from it". Optionally a half
sentence at l. 417: "the clamp and the rollers both carry the applied load,
with the same resultant force and moment".

**Does it change** a claim span, equation, assumption, value, executed output
or code? No: the sentence is prose outside the claim spans; the adjacent
not-verified span is unchanged.

**Confidence:** high.

---

## 2. RR4 7.3, the card's uncertainty and the standard error

**The finding** (`paths-reasoning-and-autonomous-research.md`, RR4, Finding
7.3): the data card states "the expanded uncertainty of the sample mean at 95 %
confidence (0.32-0.56 mm at gauge 5 over the first 30 s)", while the page
reports a standard error of 0.01 mm and differences of 12 to 21 standard
errors; the two are not reconciled. To be checked: how the card's per-sample
uncertainty propagates to the RMS of a window.

**Sources.** Card: `data/registry/aalborg-submerged-bar.yaml`, field
`uncertainty`, rendered on the page by `data_card("aalborg-submerged-bar")`
(`index.qmd:265-270`; published text confirmed). The page:
`site/lessons/mechanics/10-automated-analysis-pipelines/index.qmd:291-293`
(mean RMS 8.19 mm, standard error 0.01 mm), l. 299 ("The standard error
describes the repetitions"), l. 338-342 (window spread 36 standard errors),
l. 361-368 (runs low by 1.6 to 2.7 per cent; "the standard error leaves out the
window and the alignment"), l. 545-548 (Limits: the standard error is a lower
bound). Code: `src/pbc/data/flume_analysis.py` (`WINDOW = (5.0, 14.0)`,
`rms_elevation` removes the window mean), `src/pbc/data/pipeline.py`
(`estimate`, standard error of the five RMS values). The word "uncertainty"
of the card appears nowhere in the lesson prose; the card's number is never
used or discussed.

**Computation on the committed sample**
(`data/samples/aalborg-submerged-bar/Exp_WC1_gauge05_surfaceElevation.csv`,
columns rep 1-5, mean, expanded unc):

- The page's numbers reproduce: RMS of the five repetitions in 5-14 s:
  8.216, 8.154, 8.184, 8.186, 8.201 mm; mean 8.188, standard error 0.0104 mm.
  Runs: D-SPH 7.969 (-2.7 %), M-sigma 7.978 (-2.6 %), i-VoF 8.058 (-1.6 %);
  differences 0.13-0.22 mm = 12-21 standard errors, as on the page.
- The card's column is *not* the spread of the five repetitions: the ratio
  U / (s/sqrt 5) per sample has median 7.2 and ranges 4.4 to 18 (a t-factor
  for 4 degrees of freedom would be 2.78). The column has a floor: 0.33 mm
  already at t = 0, in still water. In the window 5-14 s a fit gives
  U = 0.366 mm + (-0.0005)|eta|, i.e. a constant of about 0.37 mm with no
  part proportional to the elevation. It is therefore an additive per-sample
  uncertainty (instrument, calibration offset, or similar; the card says the
  source paper's uncertainty analysis was not read).
- Propagation to the RMS of a window: a constant offset is removed by the
  window mean and does not enter. An independent random per-sample error of
  standard deviation sigma ~ U/2 ~ 0.18 mm over ~1350 samples changes an RMS
  of 8.2 mm by a bias of about sigma^2/(2 RMS) ~ 0.002 mm and a scatter of
  order sigma/sqrt(N) ~ 0.005 mm (less if correlated in time over a period,
  more only through a correlated slow drift, which the window mean also
  partly removes). Both are far below the run differences (0.13-0.22 mm) and
  the window effect (0.38 mm over the sweep). A gain (calibration) error
  would enter as a relative error of the RMS, but the column shows no part
  proportional to the elevation; whether the paper's uncertainty budget
  hides one is not known from the card.

**Assessment.** The reader's question is fair: a physics reader sees 0.32-0.56
mm on the card and 0.01 mm on the page, and the run differences of 0.13-0.22 mm
sit between them. The page never says what the card's number describes. The
computation shows that the omission does not change any conclusion: the card's
per-sample uncertainty is an additive, elevation-independent term that barely
reaches the RMS of a 9 s window, so the claims (runs low by 1.6-2.7 %, window
36 standard errors) stand. The remaining caveat, a possible gain error in the
gauge calibration, is the kind of systematic that the Limits already gesture
at (standard error as a lower bound) but do not name.

**Classification: unclear explanation.** Nothing stated is wrong; a sentence
that reconciles the two uncertainties is missing.

**Smallest correction (not made).** One sentence after l. 293 or in Limits:
"The card's uncertainty, 0.3-0.6 mm, belongs to each sample of the mean
record and does not depend on the elevation; it is removed with the mean of
the window or averages out over the window, so it hardly moves an RMS over 9 s.
A calibration error of the gauges' gain would move all five and the RMS
together, and neither the card nor the standard error bounds it."
(The second sentence is optional; it needs the source paper to be firm.)

**Does it change** a claim span, equation, assumption, value, executed output
or code? No (prose only; no number changes; the claims keep their text).

**Confidence:** medium-high (the structure of the card's column is clear from
the data; its origin in the source paper was not read).

---

## 3. FL3 7.3, "agrees with him in kind" and the shear layer's order

**The finding** (`fluids.md`, FL3, Finding 7.3, "SCIENTIFIC wording"): l. 304-307
"Roshko's regular streets begin at about forty; in the model the wake there
still settles ... The computation agrees with him in kind, and puts the onset
of its own shedding a little above forty." At Re = 40 Roshko reports regular
streets and the model is steady; what agrees is that the onset is near forty.
Also the shear-layer claim "converges under refinement at an order near two"
rests on one ratio (fitted order 1.7, two differences). Action A: "agrees with
him that the onset lies near forty"; the shear-layer label is class E if
changed.

**Sources.** `site/lessons/fluids/06-vortex-formation-and-flow-around-obstacles/index.qmd`
l. 144-162 (Roshko's stable range 40 to 150; fit S = 0.212(1 - 21.2/Re) for
Re 50-150; span 0.122-0.182; 0.167 at Re 100), l. 232-242 (shear-layer claim
span and "fitted order of 1.7"), l. 295-307 (Re 40 and 100 claim span and the
prose), l. 309-321 (Strouhal claim: "within the span of Roshko's fit over the
stable range, and 4 per cent above"), l. 361-363 (Limits: onset between the
two Re, not located). Published page, fetched 2026-12-09: Strouhal 0.174 over
2 periods, decay factor 2.6 at Re 40, excess 4 %, shear-layer table
(vorticity change to the next grid 26.34 and 8.22 1/s), fitted order 1.7.
Code: `src/pbc/fluids/experiments/vortex_formation_and_flow_around_obstacles.py:325-326`,
`fitted_order(1.0 / np.array(shear_cells[:-1]), shear["differences"])`.
Context: `checks/fluids-scientific-check.md`, FL3 7.2 (0.174 confirmed over
nine periods; the 4 % excess holds) is not repeated.

**Part a, "agrees with him in kind".** The two computed points are Re 40
(steady, decaying by 2.6 per third of the run) and Re 100 (saturated
shedding). Roshko's stable range starts at about 40, so at Re 40 the model
and Roshko differ, which the preceding sentence says openly. What the two
points show is: steady below, shedding at 100, and a slow decay at 40 that
suggests the onset lies a little above 40; the Limits say the onset was not
located. "Agrees with him in kind" is vague: read as "qualitatively the same
sequence of regimes with the transition near forty" it is supported; read as
"agrees with Roshko at forty" it is not. A useful scientific fact the page
does not use: for an isolated cylinder the onset of shedding is now placed at
Re of about 46-49 (Provansal, Mathis and Boyer 1987; Williamson 1996), above
Roshko's rough "about forty", and confinement (blockage 0.083 here) moves it
up further. A steady wake at 40 is therefore what the accepted value predicts,
so the model is if anything closer to the modern onset than the wording
suggests. The sentence is not wrong; its scope is wider and vaguer than what
two Reynolds numbers show.

**Part b, the order "near two".** With three grids the code fits one order
from two differences: log2(26.34 / 8.22) = log2(3.20) = 1.68, shown as 1.7.
That is one observed ratio; it shows convergence (the change falls by 3.2 on
halving the cell), but with three grids the asymptotic range cannot be checked,
and the page itself says the coarsest grid is under-resolved ("barely two cells
across a layer", l. 240-242), so the first difference is likely pre-asymptotic.
"Converges ... at an order near two" in the claim span states a rate that one
pre-asymptotic ratio of 1.7 does not establish; "converges, with an observed
order of 1.7 from three grids" is what is shown. (Whether 1.7 is "near two" is
a matter of tolerance; the issue is the evidence, not the arithmetic.)

**Aside, not part of the finding.** The Strouhal claim at l. 309-311 says
"within the span of Roshko's fit over the stable range"; the span shown on the
page (0.122-0.182) is over the fit's stated range 50-150, not the stable range
40-150 (over which the fit would start at 0.100). 0.174 is inside either way,
so nothing changes; the phrase "over its stated range" would be more exact.
Being inside the span of the fit over a wide range is a weak test; the
informative part of that claim is the 4 % excess at Re 100, which the earlier
check confirmed.

**Classification: wording too wide** (both parts; neither is a confirmed
error: no number is wrong and the code computes what it says).

**Smallest correction (not made).**
- l. 306-307 (prose): "The computation agrees with him that the onset lies
  near forty, and puts its own a little above it" (optionally: "close to the
  value of about forty-seven found in later experiments").
- l. 234-235 (claim span): "and the vorticity converges under refinement, with
  an observed order of 1.7 from three grids" in place of "at an order near
  two"; or keep the text and add a fourth grid (a new run, a larger change).

**Does it change** a claim span, equation, assumption, value, executed output
or code? Part a: no (prose). Part b: yes, the *text* of one numerically
verified claim span (l. 232-235); no value, executed output, equation,
assumption or code changes, unless a fourth grid is chosen instead (then code
and output change).

**Confidence:** high for part a, medium-high for part b (the evidence of one
ratio is clear; how much tolerance "near two" deserves is a judgement).
