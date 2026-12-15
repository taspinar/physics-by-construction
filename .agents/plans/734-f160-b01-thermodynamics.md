# Plan: F160 batch B01, Thermodynamics (Issue #734)

Source: Issue #734; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; this batch's short plan is its section 6, checked
here against the lessons at `main` 41b9006); the work package
`~/Documents/pbc-f160-batches-2026-12-12/batch-01.md` (outside the
repository, read-only); the 77 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B01`; the
group file `docs/reviews/f160/thermodynamics.md` for the full findings.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

Digests (`uv run python -m pbc.skills --digest`, 2026-12-14):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…, `diagram-design` 3f3bf788a9e0….

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values, each added to the audited
rollout of `pbc.figure_audit` so that `tests/unit/test_figure_language.py`
holds it to the language (its regression test); at most one new conceptual
diagram (T11-6.2) with `pbc.authoring.diagrams`. Scientific validation: the
executed-output diff and the claim and equation comparison of section 5 of
the F160 plan. Accessible fallback: the `fig-alt` and caption of every
redrawn or moved figure, held by the lesson checks.

## What the check against the lessons found

- The twelve lessons: T0 `agents-abm/01-particles-in-a-box`, and
  `thermodynamics/01` to `11` (T1, T2, T3, T4, T5, T9, T6, T10, T11, T7, T8
  in path order). No row is already solved by #706 to #709 or #675 unless
  noted below in the register's `status_note`.
- Archetypes: model or simulation (T1 to T6, T9, T10), agent-based model
  (T0), engineering design (T11), measured-data investigation (T7, T8).
  Each lesson keeps its own journey; the corrections change presentation,
  order, displayed code, figures, and wording only.

## Rules kept

- No `.claim` span, equation, value, table, or executed number changes. A
  row that would need one is recorded `deferred` with its reason.
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: where one holds a calculation the figure's reading depends
  on, the page states the transformation in a sentence or shows it as a
  selection.
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the `experiment.table(` call; the table
  part stays behind "Full function on GitHub".
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.

## Steps

1. Baseline: `git archive` of the base commit in the scratchpad, every
   experiment of the batch run with `results`.
2. Per lesson, in path order: prose rows (class A), code rows (class B),
   order rows (class C), figure rows (class D), class E rows decided
   (corrected or closed with a reason); the introduction checked
   (criterion 5).
3. `site/introductions/thermodynamics.yaml`: length and wording (T5-9.2).
4. The rows of B01 in the register dispositioned, each with a one-line
   `status_note` and `issue` 734.
5. Evidence: the executed-output diff against the baseline, the claim and
   equation comparison, before-and-after images of the redrawn figures (in
   the scratchpad, for the pull request).
6. The branch brought up to the current `main`; `./scripts/verify.sh
   --targeted` last (`--base` only if a header field changes).
