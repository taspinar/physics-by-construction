# Plan: batch C3, fluid dynamics and quantum physics (Issue #793)

Source: Issue #793, its rows of `docs/reviews/f160-register/register.csv`, and
the rows X6, X8 and X10 of Issue #785. Read at `main` 70d2471d. Written by the
implementing session; no planner ran.

**Level 3**, by triggers: published statements of three lessons are corrected
(X6, X8, X10), and assertions of existing tests on the figures move or change.

Skills: pbc-scientific-visualization, diagram-design
Skills: pbc-physics-teaching

## Visual deliverables

| Deliverable | Kind | Skill | Validation | Fallback |
|---|---|---|---|---|
| `fig-front` (FL1) | scientific figure | pbc-scientific-visualization | drawn from `front_profile`, the run of the table | caption, alt text, the table |
| `fig-staggered-cell` (FL2) | conceptual diagram | diagram-design | the positions are those of `Grid.points` | caption, alt text, the prose |
| `fig-face-reconstruction` (FL5) | conceptual diagram | diagram-design | the depths are computed by the formula of the page | caption, alt text, the formula |
| `fig-kernel-neighbours` (FL6) | conceptual diagram | diagram-design | the neighbours are those within 2h; the force is along the pair | caption, alt text, the prose |
| the data figures of the boundary-layer, wake and tsunami lessons and of the two quantum labs | scientific figures | pbc-scientific-visualization | the same series; `results.json` compared with the base | captions, alt text |

## Decisions

- **Teaching.** All lessons here keep their sequence. The new moments: which
  way the non-conservative shock errs, before the table (FL9), and a tilted
  middle magnet, predicted and then sampled (Q4), in the place of an exercise.
- **Data figures** follow "Data figures on a phone" of `docs/authoring.md`;
  the record of the batch lists every limit that changed.
- **Exact first, computed second** in the figures of the lessons in the rows.
- **The other lessons** of the two courses get only typeset labels.

## Steps

1. Run the 18 experiments of the two courses on the base and keep their
   outputs.
2. The rows, lesson by lesson, each with a look at the figure drawn.
3. The figures in the lists the tests read (`ROLLOUT_F160_C3`,
   `DATA_FIGURES`); unit tests of the new figures and the exercise.
4. Run the experiments again and compare; the batch's record and the register.
5. Single-page renders, images at 1280 and 375 px outside the repository,
   unit and lesson tests. The session does not run the full
   `./scripts/verify.sh` (the Issue).

## Left to later batches

- BR-V-03 for the materials lessons: C4. BR-V-01, BR-V-02, BR-V-05 and BR-V-06
  for the other courses: C2, C4 and C5.
