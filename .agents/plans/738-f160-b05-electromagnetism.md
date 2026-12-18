# Plan: F160 batch B05, Electromagnetism (Issue #738)

Source: Issue #738; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B04's short plan `.agents/plans/737-f160-b04-waves.md` the nearest
precedent); the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-05.md`
(outside the repository, read-only); the 72 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B05`; the group
file `docs/reviews/f160/electromagnetism.md` for the full findings.
Repository read at `main` f2df2dd.

Skills: pbc-physics-teaching, pbc-scientific-visualization

Digests (`uv run python -m pbc.skills --digest`):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…. `diagram-design` is not
selected: no conceptual diagram is added (below).

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values where a row asks for it
(EM2-6.1, EM4-6.1, EM8-6.1, EM9-6.2, and EM-S4 / EM-S10 through them), each
added to the audited rollout of `pbc.figure_audit` when it opts in, so
that `tests/unit/test_figure_language.py` holds it to the language. No new
conceptual diagram: as in B01 (T5-3.1, T11-6.2) and B04 (W3-6.1,
WAVES-G10), a new diagram is a new executed figure output, which a batch
does not add; EM3-6.1, EM4-6.2 and EM5-6.1 are deferred with that reason.
Scientific validation: the executed-output diff and the claim and
equation comparison of section 5 of the F160 plan. Accessible fallback:
the `fig-alt` and caption of every redrawn or moved figure, held by the
lesson checks.

## Scope

- Lessons, in path order: EM1 `electromagnetism/01-electric-fields-and-potential`,
  EM2 `02-charged-particles-in-fields`, EM3 `03-faradays-law-and-induction`,
  EM4 `04-maxwells-equations-and-fdtd`, EM5 `05-rlc-circuits-and-resonance`,
  EM6 `06-waveguides-and-antenna-basics`, EM9
  `07-adaptive-phased-array-beam-steering`, EM8 `08-rlc-circuit-measurements`,
  EM7 `09-microwave-sparameter-lab`; the course introduction
  `site/introductions/electromagnetism.yaml` (criterion 5). The lessons
  10 to 12 of the course have no B05 row and are not touched.
- Archetypes: model or simulation (EM1 to EM6); engineering design
  (EM9, the phased array against its brief); measured-data investigation
  (EM8 the RLC impedance, EM7 the microwave S-parameters). Each lesson
  keeps its own journey.
- Necessary rows: EM6-2.1, EM9-2.1. Heavy rows (class C or D): EM2-6.1,
  EM3-6.1, EM3-7.2, EM4-6.1, EM4-6.2, EM5-6.1, EM5-7.1, EM7-6.1, EM7-7.1,
  EM7-7.2, EM8-6.1, EM8-7.1, EM9-6.2, EM-S4.

## Rules kept

- No `.claim` span, equation, value, table, or executed number changes. A
  row that would need one is recorded `deferred` with its reason. After
  B04's review (M1), a derivation step is given in words where the row
  allows it; a row whose action is an added display or inline equation
  (EM4-4.1 the substitution, EM5-4.1 the quadratic) is deferred.
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: a calculation the figure's reading depends on is shown as
  a selection or stated in the prose.
- Experiment listings become exact selections (with `digest`) of the
  computing lines and their asserts, ending before the `experiment.table(`
  call.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.
- Deferred rows name a follow-up: #747 (slot title), #748 (number format,
  wide recorded table), otherwise "Follow-up Issue to be created by the
  supervisor" with the row in the handoff note under Open questions.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the nine
   experiments run with their results directory.
2. A, prose: closing paragraphs (EM-G4: EM1-7.1, EM2-7.2, EM3-7.3,
   EM4-7.1; EM6-7.1), the stock sentence once per lesson (EM-G3), the tool
   jargon of the fit helper (EM-G9), claims starting at a sentence
   boundary (EM-G10), the wording rows (EM1-2.1, EM2-7.1, EM2-8.1, EM2-9.1,
   EM3-7.1, EM4-2.1, EM4-9.1, EM5-2.1, EM6-2.1, EM8-8.1, EM9-2.1, EM9-7.3,
   EM7-2.1), the missing steps in words (EM2-4.1, EM6-4.1, EM9-4.1).
3. B, code: drawing listings replaced by Figure source links and links
   added where none exist (EM-G1, EM-G11 and their lesson rows); run
   listings as exact selections (EM-G2 and its instances); class listings
   shortened (EM4-5.2, EM5-5.2, EM9-5.1); hidden transformations shown
   (EM6-5.1, EM7-5.2, EM8-5.1); the `\qquad`-joined displays as equation
   pairs or aligned lines (EM4-10.1, EM5-10.1, EM6-4.2, EM8-4.1, EM9-4.2,
   EM7-4.1); the alt text of EM9 Figure 5 (EM9-6.1).
4. C, order: EM3-7.2 (the tube's surprise as a question before its
   table), EM5-7.1 (the half-power band in the caption), EM8-7.1 and
   EM7-7.2 (the first observation of the measurement early), EM7-7.1
   (Figure 1's misfit panel).
5. D, figures: EM2 `fig-drift` (EM2-6.1), EM4 `fig-fdtd-plane` (EM4-6.1),
   EM8 Figure 2's legend (EM8-6.1), EM9 Figure 2's legend (EM9-6.2), EM7
   the Smith chart (EM7-6.1) where a redraw with the same values is
   possible; otherwise deferred with the reason.
6. Introductions of the nine lessons and `site/introductions/electromagnetism.yaml`.
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 738; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` only if a header field
   changes).
8. The acceptance package of the Electromagnetism group, on the CI
   artifact of the pull request.
