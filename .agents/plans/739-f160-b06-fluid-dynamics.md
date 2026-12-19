# Plan: F160 batch B06, Fluid dynamics (Issue #739)

Source: Issue #739; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B03's `.agents/plans/736-f160-b03-mechanics-2.md` the latest instance); the
work package `~/Documents/pbc-f160-batches-2026-12-12/batch-06.md` (outside
the repository, read-only); the 77 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B06`; the group
file `docs/reviews/f160/fluids.md` for the full findings. Repository read at
`main` f2df2dd (B03 merged); brought up to `main` 307b778 (B05
merged) on 2026-12-19, B05's register rows and rollout kept beside B06's.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

Digests (`uv run python -m pbc.skills --digest`, 2026-12-19):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…, `diagram-design` 3f3bf788a9e0….

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values, each added to the audited
rollout of `pbc.figure_audit` so that `tests/unit/test_figure_language.py`
holds it to the language (its regression test): FL1 `fig-advected-pulse`,
FL9 `fig-conservative-and-not`, FL2 `fig-projection`, FL3 `fig-shear-layer` and
`fig-karman-street`, FL6 `fig-elliptical-drop` (FLUIDS-S4, FLUIDS-S8,
FL3-6.1, FL6-6.2). No new conceptual diagram and no new panel of data: as
in B01, B03 and B04, a new diagram or panel is a new executed figure output,
which a batch does not add; FL1-6.1 (the front figure) and FL2-3.1 (the
marker-and-cell diagram) are deferred with that reason, so `diagram-design`
is selected by the Issue but not applied. Scientific validation: the
executed-output diff and the claim and equation comparison of section 5 of
the F160 plan. Accessible fallback: the `fig-alt` and caption of every
redrawn or moved figure, held by the lesson checks.

## Scope

- Lessons, in path order: FL1 `fluids/01-advection-and-diffusion`, FL4
  `02-shock-waves-and-burgers-equation`, FL9
  `03-finite-volume-methods-and-conservation-laws`, FL5
  `04-shallow-water-equations`, FL2 `05-navier-stokes-fundamentals`, FL3
  `06-vortex-formation-and-flow-around-obstacles`, FL6
  `07-particle-based-fluid-simulation`, FL8
  `08-turbulent-boundary-layer-measurements`, FL7 `09-cylinder-wake-piv-lab`,
  FL10 `10-reconstructing-the-2025-kamchatka-tsunami`; the course
  introduction `site/introductions/fluids.yaml` (criterion 5; B06 is the
  group's only batch).
- Archetypes: model or simulation (FL1, FL4, FL9, FL5, FL2, FL3, FL6);
  measured-data investigation (FL8 the boundary layers, FL7 the PIV wake);
  engineering capstone (FL10). Each lesson keeps its own journey.
- Necessary rows: FL1-7.1, FL5-7.1. Heavy rows: FL1-10.1, FL1-6.1,
  FL2-3.1, FL3-6.1, FL6-6.2, FL8-7.1, FL7-7.1, FLUIDS-S4.

## Rules kept (from B03's and B04's review rounds)

- No `.claim` span, equation, value, table, or executed number changes, and
  no equation is added (B04 review 01, M1): a row that would need one is
  recorded `deferred` with its reason (FL1-4.1); a step is said in words
  where words carry it (FL4-4.1, FL5-4.1, FL6-4.1, FL2-4.1). A number whose
  format is recorded by the experiment is not reformatted (FL4-7.1, FL8-7.2,
  follow-up #748).
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: where one holds a calculation the figure's reading depends
  on, the page shows it as a selection or states it.
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the `experiment.table(` call.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.
- FLUIDS-G6: the two nested region markers that no lesson selects
  (`# region: products` in `pbc.fluids.navier_stokes`, `# region:
  constraint` in `pbc.fluids.vortices`) are removed from the source, so the
  whole-function listings of FL2 and FL3 no longer show them; the displayed
  generator is not changed.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the ten
   experiments run with their results directory.
2. A, prose: openings without roadmap lists (FLUIDS-G12: FL9-1.1, FL2-1.1,
   FL6-1.1), conclusions before Limits (FLUIDS-G5, FLUIDS-G13: FL1-7.2,
   FL9-7.1, FL5-7.3, FL2-7.2, FL3-7.4, FL6-7.1), the wording errors
   (FL1-7.1, FL5-7.1, FL2-6.1, FL2-7.1, FL3-6.2, FL3-8.1, FL6-7.2, FL7-2.1,
   FL10-7.2), the missing steps in words (FL5-4.1, FL2-4.1), the stale
   references (FL1-9.1, FL4-9.1, FL2-9.1, FL2-9.2, FL8-9.1), the questions
   before the runs (FL3-5.1, FL3-7.1).
3. B, code: drawing listings replaced by figure source links, run listings
   by exact selections (FLUIDS-G4, FLUIDS-G10, FLUIDS-G11 and the x-5.y
   rows); the `\qquad`-joined and over-wide displays as equation pairs or
   broken lines (FL4-4.2, FL9-10.1, FL2-4.2, FL3-4.1, FL7-10.1).
4. C, order: FL1-10.1 moves Figure 1 with its paragraph to the end of
   "Stability and the Courant number"; FL8-7.1 moves the records (cards,
   table, claim) to the start of the worked examples, before the Blasius
   check; FL7-7.1 moves the measurement and "The street in time and on
   average" before the stencil check, so the first view is the recorded
   street. Sections move with their text unchanged but for one linking
   sentence each; no new first-look panel (a new figure output).
5. D, figures: the six redraws named above, the panels of the field
   figures stacked for the column (the rollout test holds the width and the
   text at phone width). Deferred new figures (FL1-6.1, FL2-3.1) and the
   class-E row FL10-7.1 fit neither #747 nor #748 and are listed for the
   supervisor in the handoff note.
6. Introductions of the ten lessons and `site/introductions/fluids.yaml`
   (criterion 5). The course introduction is read and kept: its wording
   fits the lessons as revised (FL6's learn item names where particles do
   worse than a grid, which the derivative example shows).
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 739; the branch brought up to the current `main`;
   `./scripts/verify.sh --base` last: FL2-9.1 changes a
   `prerequisites.outside` entry, which other pages (the glossary, the
   educators' page, the introductions) display.
8. The acceptance package of the Fluid dynamics group, on the CI artifact of
   the pull request.
