# Plan: batch C4, astrophysics and materials (Issue #794)

Source: Issue #794 and its rows of `docs/reviews/f160-register/register.csv`.
Read at `main` 70d2471d. Written by the implementing session; no planner ran.
Issue #785 assigns none of its X rows to this batch.

**Level 3**, by triggers: the evidence of a published claim changes (the chirp
lesson's claim names its new figure), and assertions of existing tests on the
figures of four labs change.

Skills: pbc-scientific-visualization, diagram-design
Skills: pbc-physics-teaching

## Visual deliverables

| Deliverable | Kind | Skill | Validation | Fallback |
|---|---|---|---|---|
| `fig-corrections` (AST6) | scientific figure | pbc-scientific-visualization | drawn from the arrays of `chirp_check`, the run of the table | caption, alt text, the table |
| `fig-cells` (MAT1) | conceptual diagram | diagram-design | the atoms stand at the places of the chain; the heavier springs are those of the first equation of motion | caption, alt text, the prose |
| `fig-distances` (AST5) redrawn | scientific figure | pbc-scientific-visualization | the same distances, divided by the Hubble law's | caption, alt text, the table |
| the data figures of the four measured-data labs | scientific figures | pbc-scientific-visualization | the same series; `results.json` compared with the base | captions, alt text |

## Decisions

- **Teaching.** All lessons keep their sequence. New moments: the gaps of the
  chirp get a figure in which the prediction can be seen to hold (AST6); two
  self-checks that ask for a cause, the clamp against the rollers (MAT3) and
  the chord of the unloading (MAT6).
- **Data figures** follow "Data figures on a phone" of `docs/authoring.md`.
  Galaxies: the first look stays one figure of five panels, because a second
  legend and credit do not fit the lab's byte limit; the two decompositions of
  NGC 2403 share one residual panel.
- **Exact first, computed second** in the figures of the lessons in the rows.
- **The other lessons** of the two courses get only typeset labels.

## Steps

1. Run the 16 experiments of the two courses on the base; keep the outputs.
2. The rows, lesson by lesson, each with a look at the figure drawn.
3. The figures in the lists the tests read (`ROLLOUT_F160_C4`,
   `DATA_FIGURES`); unit tests of the added steps and the new figures.
4. Run the experiments again and compare; the batch's record and the register.
5. Single-page renders, images at 1280 and 375 px outside the repository,
   unit and lesson tests. The session does not run the full
   `./scripts/verify.sh` (the Issue).

## Left to later batches

- BR-V-01, BR-V-02, BR-V-05 and BR-V-06 for the other courses: C2 and C5.
