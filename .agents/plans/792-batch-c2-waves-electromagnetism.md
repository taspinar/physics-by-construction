# Plan: batch C2, waves and optics, and electromagnetism (Issue #792)

Source: Issue #792, its rows of `docs/reviews/f160-register/register.csv`, the
rows X2, X4, X5, X11, Y5 and Y6 of Issue #785, and Issue #790. Read at `main`
70d2471d. Written by the implementing session; no planner ran.

**Level 3**, by triggers: the text of a published claim changes (X2), the span
of another moves to its sentence boundary (EM-G10), a published statement on
an uncertainty is narrowed (the pulls of W6), and assertions of existing tests
change with the outputs they read.

Skills: pbc-scientific-visualization, diagram-design
Skills: pbc-physics-teaching

## Visual deliverables

| Deliverable | Kind | Skill | Validation | Fallback |
|---|---|---|---|---|
| the redrawn figures of W7, W8, EM1, EM2, EM3, EM6 to EM9, and four panels of pulls in W6 | scientific figures | pbc-scientific-visualization | the same series; `results.json` compared with the base | captions, alt text, the tables |
| typeset labels in W1 to W6, EM4, EM5 | scientific figures | pbc-scientific-visualization | labels only | captions, alt text |
| `fig-string-element` (W1), `fig-least-time-path` (W3), `fig-swept-strip` (EM3), `fig-yee-grid` (EM4), `fig-series-circuit` (EM5) | conceptual diagrams | diagram-design | computed from their geometry; the crossing point of W3 is the lesson's own | caption, alt text |

## Decisions

- **X2.** The table and the figure show the four pulls. The claim is kept for
  the three parameters that pass and says of the background that it is too
  high; the page derives the half photon, which the data sets confirm.
- **Exercises.** Two are replaced (W2, W9), because they asked for a value the
  lesson had already given; three are added (EM4, EM6, EM7). Each asks for a
  prediction before the run, and its results are tables, not printed blocks.
- **EM9-7.4.** One row more, the update nearest the interferer; the regular
  rows stay.
- **Data figures** follow "Data figures on a phone" of `docs/authoring.md`.
  Height that a limit kept free only for a legend goes with the legend, and the
  batch's record lists old and new.
- **The byte limits** of the labs' figures stay. Where a lab came near its
  limit, the dense lines are drawn without antialiasing.
- **EM1's level** changes in its front matter; `site/curriculum.yaml` holds no
  level of a lesson.

## Steps

1. Run the experiments of the two courses on the base and keep their outputs.
2. The rows, lesson by lesson, each with a look at the figure drawn.
3. The figures in the lists the tests read (`ROLLOUT_F160_C2`,
   `DATA_FIGURES`), and the sketches among the label collisions.
4. Run the experiments again and compare; the batch's record and the register.
5. Single-page renders, images at 1280 and 375 px outside the repository, unit
   and lesson tests. The full `./scripts/verify.sh` is not run by the session
   (the Issue).

## Left to later batches

- C3 to C5: BR-V-01, BR-V-02, BR-V-05 and BR-V-06 for the other courses, and
  the other lessons of Y5.
- The level of EM7 against that of its prerequisite: decided by the owner on
  2026-12-25, level 3.
