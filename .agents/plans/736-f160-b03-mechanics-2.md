# Plan: F160 batch B03, Mechanics part 2 (Issue #736)

Source: Issue #736; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B04's `.agents/plans/737-f160-b04-waves.md` the latest instance); the work
package `~/Documents/pbc-f160-batches-2026-12-12/batch-03.md` (outside the
repository, read-only); the 59 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B03`; the group
file `docs/reviews/f160/mechanics.md` for the full findings. Repository
read at `main` 6c04386 (B04 merged); brought up to `main` 144c8f9 (B02 merged) on 2026-12-17.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

Digests (`uv run python -m pbc.skills --digest`, 2026-12-17):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…, `diagram-design` 3f3bf788a9e0….

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values, each added to the audited
rollout of `pbc.figure_audit` so that `tests/unit/test_figure_language.py`
holds it to the language (its regression test). No new conceptual diagram
and no new panel of data: as in B01 (T5-3.1, T11-6.2) and B04 (W3-6.1,
WAVES-G10), a new diagram or panel is a new executed figure output, which a
batch does not add; M17-3.1 and M12-6.2 are deferred with that reason, so
`diagram-design` is selected by the Issue but not applied. Scientific
validation: the executed-output diff and the claim and equation comparison
of section 5 of the F160 plan. Accessible fallback: the `fig-alt` and
caption of every redrawn or moved figure, held by the lesson checks.

## Scope

- Lessons, in path order: M16 `mechanics/11-gravitational-wave-strain`, M9
  `13-double-pendulum-chaos`, M10 `14-lagrangian-mechanics`, M11
  `15-hamiltonian-mechanics`, M12 `16-resonance`, M13
  `17-many-body-gravitation`, M14 `18-nonlinear-dynamics-and-bifurcations`,
  M17 `19-rotational-motion`, M15 `20-pendulum-measurements`. The course
  introduction `site/introductions/mechanics.yaml` belongs to B02 (the
  mechanics group's first batch) and is not touched here.
- Archetypes: model or simulation (M9 to M14, M17); measured-data
  investigation (M16 the strain of GW150914, M15 the pendulum lab). Each
  lesson keeps its own journey.
- Necessary rows: M16-2.1, M16-7.1, M16-7.2, M16-N1, M9-6.1, M9-7.1,
  M11-6.1, M11-9.1. Scientific rows (wording only, by the routing check):
  M9-8.1, M11-2.1, M12-7.2, M15-6.2, M15-7.2, M16-2.1, M16-7.1, M16-7.2,
  M16-7.4, M16-N1.

## Rules kept (from B04's review rounds)

- No `.claim` span, equation, value, table, or executed number changes, and
  no equation is added (B04 review 01, M1): a row that would need one is
  recorded `deferred` with its reason. M16-4.1's step is said in words, as
  B04's W1-4.1 (no equation added); M17-4.1 takes its second option (the
  quoted Lagrangian source named, the prerequisite kept), not a derivation.
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: where one holds a calculation the figure's reading depends
  on (M14 `draw_limit_cycle`, M15 the residual and excess-length lines), the
  page shows it as a selection or states it.
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the `experiment.table(` call.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the nine
   experiments run with their results directory.
2. A, prose: openings without roadmap lists (M16-1.1, M9-1.1, M11-1.1,
   M12-1.1, M17-1.1), conclusions before Limits (M10-7.2, M11-7.1, M13-7.1,
   M17-7.1), the wording errors (M16-2.1, M16-7.2, M16-N1, M9-7.1, M11-2.1,
   M11-9.1, M15-6.2, M15-7.2), the stale references (M9-9.1, M12-9.1).
3. B, code: drawing listings replaced by figure source links, run listings
   by exact selections (the x-5.1 and x-5.2 rows); the `\qquad`-joined and
   over-wide displays as equation pairs or broken lines (M9-4.1, M12-10.1,
   M14-10.1, M17-10.1, M15-10.1).
4. C, order: M16-7.3, M13-7.3, M15-7.1 move existing sections or figures
   with their text unchanged.
5. D, figures: M9 `fig-separation` label and caption (M9-6.1), M11 preview
   figure (M11-6.1), M12 the two figures (M12-6.1), M13 the figure eight
   (M13-6.1), M17 the precession figure (M17-6.1); M15's data plots decided
   after reading their drawing (B04 left `pbc.data.plotting` redraws for
   after 1.0, WAVES-S10): deferred as M15-6.1 for the same reason. The
   three deferred rows (M12-6.2, M17-3.1, M15-6.1) fit neither #747 nor
   #748 and are listed for the supervisor in the handoff note.
6. Introductions of the nine lessons (criterion 5).
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 736; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` only if a header field
   changes).
8. The acceptance package of the Mechanics group (B02 and B03), on the CI
   artifact of the pull request that completes it.
