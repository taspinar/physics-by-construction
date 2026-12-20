# Plan: F160 batch B08, Astrophysics and Materials (Issue #741)

Source: Issue #741; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B06's `.agents/plans/739-f160-b06-fluid-dynamics.md` the latest instance);
the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-08.md`
(outside the repository, read-only); the 92 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B08`; the group
files `docs/reviews/f160/astrophysics.md` and `docs/reviews/f160/materials.md`
for the full findings and the independent scientific check. Repository read
at `main` 0e76b49 (B06 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

Digests (`uv run python -m pbc.skills --digest`, 2026-12-20):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…, `diagram-design` 3f3bf788a9e0….

Visual deliverables: revised lesson pages (existing template); the model
figures of the older form redrawn in the figure language (`figure_style`,
`figsize`, `FIGURE_COLOURS`, `finish`) with the same values, each added to
the audited rollout of `pbc.figure_audit` (`ROLLOUT_F160_B08`) so that
`tests/unit/test_figure_language.py` holds it to the language: AST1
`fig-pythagorean` (AST1-6.1, ASTRO-S5), MAT3 `fig-plate` (MAT3-6.1, a
diverging map centred on one), MAT4 `fig-arrhenius` (MAT4-6.1); MAT-S4
names the last two. No new conceptual diagram and no new panel of data: as
in B01, B03 to B06, a new diagram or panel is a new executed figure output,
which a batch does not add (MAT1-3.1, AST6-6.1, AST5-6.1 deferred with that
reason), so `diagram-design` is selected by the Issue but not applied. The
measured-data figures of the labs (AST8, AST9, MAT5, MAT6) are not redrawn:
they wait with B04's WAVES-S10 and MAT-G5, a central change of
`pbc.data.plotting` (AST8-6.1, AST9-6.1, ASTRO-S10, MAT-G5, MAT5-6.1
deferred; decided 2026-12-20 during implementation). Scientific validation: the executed-output diff and the claim and
equation comparison of section 5 of the F160 plan. Accessible fallback: the
`fig-alt` and caption of every redrawn or moved figure, held by the lesson
checks.

## Scope

- Astrophysics, in path order: AST1 `astrophysics/01-the-three-body-problem`,
  AST2 `02-modified-gravity`, AST3 `03-gravitational-lensing`, AST10
  `04-special-relativity`, AST4 `05-relativistic-orbits`, AST5
  `06-cosmic-expansion`, AST6 `07-gravitational-wave-chirp`, AST7
  `08-exoplanet-transit`, AST8 `09-exoplanet-light-curves`, AST9
  `10-galaxy-rotation-curves`; the course introduction
  `site/introductions/astrophysics.yaml`.
- Materials, in path order: MAT1 `materials/01-crystal-lattices-and-phonons`,
  MAT2 `02-electronic-band-structure`, MAT3 `03-elasticity-and-deformation`,
  MAT4 `04-defects-and-material-properties`, MAT6
  `05-stress-strain-measurements`, MAT5 `06-xray-diffraction-lab`; the course
  introduction `site/introductions/materials.yaml` (MAT-G9). B08 is each
  group's only batch, so it reads both course introductions (criterion 5).
- Archetypes: model or simulation (AST1 to AST7, AST10, MAT1 to MAT4);
  measured-data investigation (AST8 the transit light curves, AST9 the
  rotation curves, MAT6 the stress-strain lab, MAT5 the diffraction lab).
  Each lesson keeps its own journey; the labs keep their lineage in order.
- Necessary rows: AST1-2.1 (the displayed docstring), AST10-1.1 (the
  opening's "every later lesson relies on Newton"). Heavy rows: AST1-6.1,
  AST1-6.2, AST5-6.1, AST6-6.1, AST8-6.1, AST8-7.1, AST9-6.1, AST9-7.1,
  MAT1-3.1, MAT3-6.1, MAT4-6.1, MAT5-6.1, MAT5-7.1, MAT5-7.3, MAT6-7.1,
  MAT-S4.

## Rules kept (from B03 to B06's review rounds)

- No `.claim` span, equation, value, table, or executed number changes, and
  no equation is added (B04 review 01, M1): a row that would need one is
  recorded `deferred` with its reason (AST3-4.1, AST5-4.1, AST5-4.2,
  AST6-4.1, MAT1-4.1, the added displays of MAT2-4.1 and MAT2-5.1); a step
  is said in words where words carry it without a new proposition.
- No prose that corrects or adds a scientific proposition (B06 review 02,
  M1). Wording rows marked `scientific` (AST1-2.1, AST1-7.2, AST3-7.1,
  AST10-1.1) are made only in the smallest form the independent check of
  `docs/reviews/f160/astrophysics.md` names, with no new number.
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: where one holds a calculation the figure's reading depends
  on, the page shows it as a selection or states it (AST10
  `draw_spacetime`, MAT5 `draw_peaks`, MAT6 `draw_elastic_regime`).
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the `experiment.table(` call; guards
  (`assert`s), fit windows and fitted orders stay on the page.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.
- Equation layout: `\qquad`-joined displays become equation pairs, long
  single displays break at an operator; terms unchanged. Like B06, this
  and the rollout assertion are escalation triggers the completion record
  names (Level 3 by triggers, approval request).

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the
   sixteen experiments run with their results directory.
2. A, prose: openings without roadmap lists (ASTRO-G5: AST1-1.1, AST3-1.1,
   AST10-1.1, AST4-1.1, AST5-1.1, AST6-1.1, AST7-1.1; MAT1-1.1, MAT2-1.1),
   closing paragraphs that answer the opening (AST5-7.2, MAT-G3: MAT1-7.1,
   MAT2-3.1, MAT3-7.1, MAT4-7.1), sentences before runs and figures
   (AST1-7.1, AST3-7.1, AST5-7.1, AST7-7.1, MAT5-7.2, ASTRO-G9), the
   wording rows (AST1-2.1, AST1-4.2, AST1-7.2, AST2-8.1, AST6-2.1,
   AST6-9.1, AST4-9.1, MAT1-9.1, MAT2-2.1, MAT4-8.1, MAT6-4.1, MAT3-7.2,
   MAT-G7, MAT-G9), the prerequisite row AST3-9.1 (front matter shown on
   other pages: the `--base` tier).
3. B, code: drawing listings replaced by figure source links (ASTRO-G3,
   ASTRO-G9, MAT-G1 and the x-5.y rows), experiment listings by exact
   selections (ASTRO-G4, MAT-G2), MAT6-2.1 (`offset_crossing` whole),
   MAT5-5.2 (the hidden analysis shown or linked); the `\qquad`-joined and
   over-wide displays as equation pairs or broken lines (ASTRO-G6,
   ASTRO-G8, MAT-G4: AST1-4.3, AST10-4.1, AST4-4.1, and the AST5 to AST7 and
   MAT1 to MAT4 displays the read finds); MAT-G6 row labels where a slot
   label is used as a name in displayed code or prose.
4. C, order: AST8-7.1, AST9-7.1, MAT6-7.1, MAT5-7.1 move the first
   observation (Figure 1 with its sentence) to a short section before
   Assumptions, the lineage otherwise in order; MAT5-7.3 the bottle check
   as a labelled depth subsection, closed instead: the budget and the later
   comparisons use its standard error, so it is on the main route
   (`docs/authoring.md`, "The main route and the depth"). Sections move with their text unchanged
   but for one linking sentence each.
5. D, figures: the redraws named above; AST1-6.2 in the caption. Deferred
   new figures (AST6-6.1, AST5-6.1, MAT1-3.1) and the data-figure rows not
   redrawn are listed for the supervisor in the handoff note.
6. Introductions of the sixteen lessons and the two course introductions
   (criterion 5).
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 741; the branch brought up to the current `main`;
   `./scripts/verify.sh --base` last (AST3-9.1 changes the prerequisites
   that other pages display).
8. The acceptance packages of the Astrophysics and the Materials groups, on
   the CI artifact of the pull request.
