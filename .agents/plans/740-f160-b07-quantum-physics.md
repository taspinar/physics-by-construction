# Plan: F160 batch B07, Quantum physics (Issue #740)

Source: Issue #740; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B05's short plan `.agents/plans/738-f160-b05-electromagnetism.md` the
nearest precedent); the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-07.md`
(outside the repository, read-only); the 75 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B07`; the group
file `docs/reviews/f160/quantum.md` for the full findings. Repository read
at `main` 307b778 (B05 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization

Digests (`uv run python -m pbc.skills --digest`, 2026-12-19):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…. `diagram-design` is not
selected: no conceptual diagram is added (a new diagram is a new executed
figure output, which a batch does not add, as in B01, B04 and B05).

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values where a row asks for it
(Q1-6.1, Q2-6.1, Q4-6.1, Q5-6.2, Q7-6.1, and QUANTUM-S4 / QUANTUM-S8
through them), each added to the audited rollout of `pbc.figure_audit`
when it opts in, so that `tests/unit/test_figure_language.py` holds it to
the language. Scientific validation: the executed-output diff and the
claim and equation comparison of section 5 of the F160 plan. Accessible
fallback: the `fig-alt` and caption of every redrawn or moved figure, held
by the lesson checks.

## Scope

- Lessons, in path order (slot names of the register): Q1
  `quantum/01-the-schrodinger-equation`, Q2 `02-quantum-tunnelling`, Q3
  `03-the-quantum-harmonic-oscillator`, Q4 `04-spin-and-stern-gerlach`, Q5
  `05-quantum-entanglement`, Q6 `06-open-quantum-systems`, Q8
  `07-quantum-measurement-statistics`, Q7 `08-atomic-spectroscopy`; the
  course introduction `site/introductions/quantum.yaml` (criterion 5) and
  the nine course-wide rows (QUANTUM-G3 to G9, S4, S8).
- Archetypes: model or simulation (Q1 to Q6); measured-data investigation
  (Q8 the Bell-test counts, Q7 the hydrogen spectrum with its model built
  first). Each lesson keeps its own journey.
- Necessary rows: Q1-7.1, Q3-7.1, Q5-6.1, Q5-9.1, Q7-4.1, Q7-9.1. Heavy
  rows (class C or D): QUANTUM-S4, QUANTUM-S8, Q1-6.1, Q2-6.1, Q4-6.1,
  Q5-6.2, Q7-6.1, Q7-7.1, Q8-7.1, Q8-7.2.
- Rows that may touch scientific content (checked per row; deferred when
  they would change a claim span, an equation, a value, or an output):
  Q4-4.1 and Q6-4.1 (steps that would be added equations: given in words
  where the row allows, B05's rule), Q4-7.3 (a table column header is an
  executed output), Q8-8.1 (class E: a replaced exercise), Q7-7.2 (an
  unsourced factor), Q4-9.3 (the central glossary, outside the batch's
  lessons), Q7-4.1 and the other wording rows of the scientific check
  (wording only, no claim span).

## Rules kept

- No `.claim` span, equation, value, table, or executed number changes. A
  row that would need one is recorded `deferred` with its reason and a
  follow-up (#747 slot title, #748 number format or wide recorded table,
  otherwise "follow-up Issue to be created by the supervisor" and the row
  in the handoff note under Open questions).
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: a calculation the figure's reading depends on is shown as
  a selection or stated in the prose (Q7's velocity offset, Q7-5.1).
- Experiment listings become exact selections (with `digest`) of the
  computing lines and their asserts, ending before the `experiment.table(`
  call.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the eight
   experiments run with their results directory.
2. A, prose: the openings (Q2-1.1, Q4-1.1, Q5-1.1, Q6-1.1, Q8-1.1;
   QUANTUM-G5, G8), the conclusions (Q1-7.2, Q2-7.2, Q3-7.2, Q5-7.1,
   Q6-7.1; QUANTUM-G4, G9), the cross-references (Q1-7.1, Q5-9.1, Q7-9.1,
   Q6-9.1, Q4-9.1), the wording rows (Q1-2.1, Q2-7.1, Q3-7.1, Q3-4.1,
   Q4-7.2, Q5-4.2, Q6-3.1, Q6-4.2, Q6-10.2, Q7-4.1, Q8-7.3, Q8-8.2,
   Q4-9.2 in the course introduction), the steps in words (Q4-4.1, Q6-4.1),
   the generated ranges with equal ends (QUANTUM-G7).
3. B, code: drawing listings replaced by Figure source links (QUANTUM-G3,
   G6 and the lesson rows x-5.1); run listings as exact selections
   (x-5.2); the hidden average of Q2 (Q2-5.3); the `\qquad`-joined
   displays as equation pairs (Q3-10.1, Q5-4.1, Q6-4.3); the alt text of
   Q5 Figure 2 (Q5-6.1); Q7's captions (Q7-6.2a, Q7-6.2b); Q8's claim
   sentences (Q8-2.1).
4. C, order: Q8-7.1 (the conclusion out of Limits), Q8-7.2 (a first look
   at the counts before the assumptions), Q7-7.1 (Figure 1 in a short
   section before the assumptions); existing sections moved with their
   text unchanged.
5. D, figures: Q1 `fig-convergence`, Q2 `fig-packet`, Q4 `fig-screen` and
   `fig-angles`, the Q5 figures, Q7 and Q8 data figures, redrawn at
   figure-language sizes with the same values where a redraw is possible;
   otherwise deferred with the reason. Done: the two line figures (Q1
   `fig-convergence`, Q2 `fig-packet`) join the audited rollout as
   `ROLLOUT_F160_B07`; the histogram and error-bar figures (Q4, Q5) are
   redrawn but are types outside the rollout; the Q7 and Q8 data figures
   are measured-data plots with provenance roles and wait with B04's
   WAVES-S10 (Q7-6.1, QUANTUM-S8 deferred). The rollout count assertion
   of `tests/unit/test_figure_language.py` changes (strengthened), an
   escalation trigger: the change is Level 3, as B05.
6. Introductions of the eight lessons and `site/introductions/quantum.yaml`.
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 740; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` only if a header field
   changes).
8. The acceptance package of the Quantum physics group, on the CI artifact
   of the pull request.
