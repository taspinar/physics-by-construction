# Plan: F160 batch B02, Mechanics part 1 (Issue #735)

Source: Issue #735; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model);
the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-02.md`
(outside the repository, read-only); the 71 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B02`; the
group file `docs/reviews/f160/mechanics.md` for the full findings. Lessons
read at `main` 17ceab7 (B01 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization

Digests (`uv run python -m pbc.skills --digest`, 2026-12-15):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…. `diagram-design` is not
selected: no new conceptual diagram is drawn (M8-6.2 turns an existing
sketch, same elements).

Visual deliverables: revised lesson pages (existing template); two
scientific figures of M6 corrected with the same values
(`fig-pendulum-energy`: the offset of the tick labels switched off;
`fig-pendulum-over-the-top`: redrawn in the figure language as two stacked
panels, the whole run and the same curves within 200 degrees, the legend
under the plot); one conceptual sketch of M8 (`fig-orbit-conserved-vectors`)
turned clockwise with the same elements. Scientific validation: the
executed-output diff and the claim and equation comparison of section 5 of
the F160 plan. Accessible fallback: the `fig-alt` and caption of every
changed figure, held by the lesson checks.

## Scope

- Lessons, in path order: M1 `mechanics/01-kinematics-as-a-program` to M8
  `mechanics/08-kepler-orbit`; the course introduction
  `site/introductions/mechanics.yaml`.
- Archetype of all eight: model or simulation. Central questions as the
  openings state them (M1 where is the ball after one second; M2 how does
  a force become a motion, and when does the step fail; M3 the best angle
  with drag; M4 where the extra energy comes from; M5 which method for
  which question; M6 how to trust a simulation with nothing to compare
  with; M7 where each ball goes; M8 why the orbit closes).
- Course-wide rows (`lesson` = `-`): the parts in M1 to M8 are made here;
  the parts in M9 to M17 are B03's lesson rows.

## Steps by class

1. Baseline: `git archive` of 17ceab7 in the scratchpad, every experiment
   of M1 to M8 run with `results`.
2. **A, prose.** Template self-check sentences (M1-2.1, M5-2.1, M6-2.2,
   MECH-G3, and the same sentence in M8); openings (M3-1.1, M4-1.1, M5-1.1,
   M6-1.1, M7-1.1, M8-1.1); conclusions (M4-2.1, M8-7.1); wrong pointers
   (M2-9.1, M7-7.2, M7-9.1, M8-9.1); M4-2.2, M6-2.1, M6-4.1, M7-2.1,
   M7-8.2, M8-2.1, M8-4.2, M8-6.1; MECH-G11 in the course introduction.
3. **B, code and equations.** Drawing functions replaced by
   `source_link(..., figure=True)` under their figures, after each was read
   (M2-5.1, M3-5.1, M4-5.1, M6-5.1, M7-5.1, M8-5.1); the calculations a
   figure's reading depends on kept as exact selections (M3's error and
   reference lines, M4's energy-growth runs, M6's relative energies);
   experiment listings as exact selections of the computing lines with
   `digest` (M2-5.2, M3-5.2, M4-5.2, M6-5.2, M7-5.2, M8-5.2); helper and
   one-line listings as Source links or one region (M5-5.1, M7-5.3,
   M8-5.2); `\qquad` pairs as `equation-pair` and long chains as `aligned`
   (M2-10.1, M3-10.1, M4-10.1, M7-4.1, M8-4.1); the exercise numbers in the
   docstrings of M7 (M7-8.1); M3-2.1's minimiser arguments as notes.
4. **C, order.** M2-4.1 and M2-7.1 (the large-step run moves from the
   exercise into the worked examples, with the prediction asked in the
   explanation; the first exercise asks for the step that lands at once);
   M3-4.1 (the linearisation moves to the first look); M5-7.1 (the
   prediction opens its own paragraph); M4-8.1 (the envelope discussion
   after the result).
5. **D, figures.** M6-6.1, M6-6.2, M8-6.2 (above), with
   `pbc-scientific-visualization`; M7-6.1 (the caption).
6. Rows that F160's rules exclude, recorded `deferred` with the reason:
   M7-10.1 (the table split changes a recorded table), MECH-G7 (the
   number format is recorded in the executed output), MECH-G10 and
   MECH-S5 (the slot titles belong to `site/curriculum.yaml` and the slot
   mapping of `docs/roadmap.md`, protected, as B01's T3-9.2).
7. The rows of B02 in the register dispositioned, each with a one-line
   `status_note` and `issue` 735.
8. Evidence: the executed-output diff against the baseline, the claim and
   equation comparison, before-and-after images of the changed figures (in
   the scratchpad, for the pull request).
9. The branch brought up to the current `main`; `./scripts/verify.sh
   --targeted` last (`--base` only if it reports a header field change).

## Acceptance

The Mechanics group is accepted by the owner on the pull request that
completes it, B03's (plan section 4); for B02 that criterion is
`not_applicable`.
