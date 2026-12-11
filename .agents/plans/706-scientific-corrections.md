# Plan: corrections of scientific content found by the F160 assessment (Issue #706)

Source: Issue #706 and the owner's comment of 2026-12-09 (the first
session writes this plan and implements Part 1 only); the read-only
assessment of 2026-12-09 and its independent checks, kept by the
supervisor outside the repository (`checks/fluids-scientific-check.md`,
`checks/waves-scientific-check.md`, `checks/electromagnetism-scientific-check.md`
and the other strands' checks; they go to `docs/reviews/f160/` later, not
in this feature); ADR 020 (risk levels, gates); `docs/authoring.md`
("Lesson format 2": claims, figure status, numbers in prose).

This feature corrects existing content. It adds no experiment, model,
lesson, or exercise, and changes no registered result, rule, number, or
method of a capstone or a pre-registered study (MD10, AE7, SA9, RR8,
FL10's Requirements).

Skills: pbc-scientific-visualization@a70b501, pbc-physics-teaching@7f34987

- Visual deliverables: none new. Two scientific figures are regenerated
  from corrected code with the same design: FL6 `fig-particle-gradient`
  (one series and the reference line move) and W6 `fig-degeneracy` (the
  map becomes visible). The visualization skill governs their captions and
  alt text (conclusion in the caption; alt text without computed values).
  Validation: the corrected values are checked against the independent
  checks' numbers and pinned by tests; accessible fallback: the alt text
  and the executed table beside each figure.
- Teaching: corrections of values and of the sentences that state them.
  Archetypes: FL6 and W6 model or simulation, EM9 engineering design
  (capstone). The teaching skill's section 4 (kinds of result kept apart)
  shapes EM9's correction: the exact expectation (a derived property) and
  the Monte Carlo mean (a simulation output) are compared like with like,
  and the coherent factor mu^2 is named as what it is. Displayed code: one
  excerpt changes by one line (`gradient_errors` in FL6); its form (exact
  full source) and purpose (the numerical method) stay. EM9's corrected
  row of `degradation` lies outside the displayed selection, so the page
  shows no changed line there; only the line numbers of the decision
  excerpt shift by one, and it covers the same source lines.

## Parts and pull requests

| Part | Content | Pull request | Risk |
|---|---|---|---|
| 1 | FL6, W6, EM9 (code and executed output, high priority) | first | Level 3 (EM9 changes the text of a claim that `main` publishes) |
| 2 | T1, SA1, M7, M16, M15, M12, AST10, FL8 (code and executed output, smaller) | second | Level 2, Level 3 where a claim text changes |
| 3 | Claim wording without a value: M6, M10, Q4, AST9, MD2, MD3, M12 (if the wording route), M9 (optional), AE4 | third | Level 3 (claim texts) |
| 4 | Equations and the content of assumptions and statements: T3, Q6, Q7, L3, D5, EM6, M8, MAT3, W4, and what the register adds | fourth, possibly split by strand | Level 3 |

Parts 2 to 4 are named as known on 2026-12-09. The supervisor's register
of all findings (in preparation) fixes their final lists; each part's
session revises its section of this plan from the register before it
starts. Each pull request records the diff of the executed outputs of the
lessons it touches (in the pull request text), and names every finding
with the check that confirmed it.

### The procedure for every item

1. Reproduce the defect with the numbers of the independent check (run
   the lesson's experiment into a scratch directory, read the results
   file and the figures).
2. Correct the code or the text; nothing else of the lesson.
3. Add or tighten a test that fails on the old code (where the defect was
   in code).
4. Update every caption, alt text, and sentence that depends on a
   corrected value. If a corrected value changes what a claim can say,
   stop and report the wording options; reword a claim only as far as
   the corrected numbers require.
5. Run the experiment again and record the diff of the executed outputs
   against the run before.

## Part 1

### FL6 `fluids/07-particle-based-fluid-simulation` (finding FL6 6.1)

Check: fluids check, "FL6 6.1". The grid column multiplies the relative
error 1 - sinc(k d) by k^2 instead of k
(`src/pbc/fluids/experiments/particle_based_fluid_simulation.py`,
`gradient_errors`): 2 pi too large and not an error of the gradient in
1/m. Reproduced: 0.646 / 0.162 / 0.041 against the check's 0.100 / 0.026
/ 0.0064 (a direct central difference on the same lattice points).

Correction: `central = k * (1 - sin(k d) / (k d))`. The table column, the
plotted grid series, and the slope-two reference line (anchored at the
first grid error) follow. The claim ("converges at second order, like the
central difference of a grid") stays true: both fall at order two, the
lattice fit is unchanged; its text does not change. The caption ("converge
like a grid") and the alt text ("fall together") said equal accuracy; they
are corrected to the same order with a larger error, the lattice line
parallel to and above the grid's. Test: the grid column equals a direct
central difference of the same function on the same lattice points in the
middle region to within five per cent, and the lattice error is larger
than the grid's at every spacing.

Not changed here: FL6 7.2 (the Limits sentence "a grid is far more
accurate for the same cost") is prose-only wording; after the correction
the figure no longer contradicts it, and it stays with the ordinary F160
corrections.

Risk: Level 2 (code and executed output; no claim text changes).

### W6 `waves/07-inverse-optics` (finding W6 6.1)

Check: waves check, section 9. `draw_degeneracy` sets the y-limits in
metres on an axis plotted in micrometres (`ax.set_ylim(seps[0],
seps[-1])`): Figure 3 is an empty box. Reproduced: the generated
`fig-degeneracy.png` shows only the axes, the colour bar and the legend.

Correction: `ax.set_ylim(seps[0] * 1e6, seps[-1] * 1e6)`; then compare the
rendered map with the caption and the alt text (a valley along the dashed
line of constant d / lambda) and correct them only where the map differs.
The claim rests on `degeneracy-run`, not on the figure; no value changes.
Test: the drawn axes' y-limits enclose the map's separations in
micrometres and the dashed line lies inside them.

Risk: Level 2 (code and an executed figure).

### EM9 `electromagnetism/07-adaptive-phased-array-beam-steering` (findings EM9 7.1, 7.2, 2.1, 7.3, 2.2)

Check: electromagnetism check, "EM9". The decision of the lesson (the
number of bits, the feasibility rule, the null) does not depend on any
value corrected here.

- **7.1, the quantisation table's "gain loss, expected".** The column is
  -dB(mu^2), the loss of the coherent field alone, while the caption says
  "against the exact expectation" and the page's own formula gives
  E P / P_ideal = mu^2 + (1 - mu^2) sum|w|^2 / |AF_ideal|^2. Reproduced:
  2 bits 0.912 (column) against 0.839 (full expectation) and 0.841
  (measured, standard error 0.0016). Correction (the check's preferred
  one): the column computes `-db(expected_main / main_power)`, as the
  channel-error table does; `quantisation-gap` becomes about 0.002 dB; the
  claim reads "the mean gain loss agrees with the exact expectation to
  ... dB", and the next sentence ("the remaining gap is the scatter of a
  finite Monte Carlo average") then holds for both columns. One sentence
  after the table says why the expected loss is a little smaller than
  mu^2 alone (the floor adds power toward the receiver too), so that a
  reader who computes mu^2 from the formula is not left with a mismatch.
  Test: the tolerance of the mean against the expected gain loss tightens
  from 0.1 dB to 0.01 dB (the old column misses it by 0.071 dB at two
  bits).
- **7.2, the channel-error caption "a negative change is a loss".** The
  values are positive losses. Correction: the columns are named "gain
  loss, expected" and "gain loss, mean", as in the quantisation table, and
  the sign clause is dropped. No value changes.
- **2.1, "a few hundredths of a decibel even at ten degrees"** against
  0.1224 dB at ten degrees. Correction: "a few hundredths of a decibel up
  to five degrees and about a tenth at ten". Prose outside the claim.
- **7.3, the decision drops "in this realised array".** Item 4 of the
  decision restores the scope of the tracking claim: the one realised
  array tracked; other realisations were not tracked. No new number (the
  check's estimate of other realisations is not computed by the page and
  is not added).
- **2.2, "at least -31.4 dB below the receiver"** (a sign slip inside the
  tracking claim). Correction: the interferer stayed at `worst-null` dB or
  less relative to the receiver. The value does not change.

Risk: Level 3 by trigger (changed claim texts that `main` publishes: the
quantisation claim and the tracking claim). Approval request
`.agents/approvals/706.md`. The owner's approval of the exact head is
pending at the merge gate.

### Verification of Part 1

Unit tests of the three experiments; `./scripts/verify.sh --targeted`
(the selection CI will make: the three lessons). Sessions do not run the
full `./scripts/verify.sh` (the owner's rule, stated in the Issue); the
full verification of the Level 3 change is CI's on the published head.
The diff of the executed outputs of the three lessons goes into the pull
request text.

## Part 2 (known items; the register fixes the list)

- T1: exercise 1 reuses the same seeds, so the ratio is exact by
  construction and its "standard error of the ratio" is not one.
- SA1: a range with drag above the exact range without drag (an explicit
  Euler step error of 3 %).
- M7: the "momentum constant" column passes through a branch that compares
  nothing.
- M16: the fit's warning is a numerical artefact of a derivative; the
  interval holds.
- M15: an exercise uses 44 degrees where the page measures 46 and 43.
- M12: half-power width defined on A^2 Omega^2 in the text, measured on A^2
  (code route or wording route, Part 3).
- AST10: the conserved momentum of a figure is a hand-drawn zero line; the
  claim's scope names more observers than are computed.
- FL8: a number inside a claim renders as "0.3 to 0.3" (format of
  `ti-gap-low/high`).

## Part 3 (known items; wording, no value)

M6, M10, Q4, AST9, MD2, MD3, M12 (if the wording route is chosen), M9
(optional), AE4 (first establish whether a digest, snapshot, or test pins
the retired slot labels in the scope of two claims).

## Part 4 (known items; equations, assumptions, statements)

T3 (the quoted Stirling form; the time-reversal sentence of assumption 3;
ensemble against a single box), Q6 (the Lindblad theorem's statement), Q7
(the sign of the recoil's effect on the levels), L3 (the bound on the
motion drawn from non-negativity), D5 (the count of what one configuration
determines), EM6 (E_z for the TE10 field), M8 (the opening's statement on
central-force orbits), MAT3 (Saint-Venant's principle), W4 (the factor for
a multi-order plate). A confirmed scientific error that is plain prose
with no equation or assumption stays with the ordinary F160 corrections.
