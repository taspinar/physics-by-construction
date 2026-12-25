# Plan: batch C1, classical mechanics and thermodynamics (Issue #791)

Source: Issue #791, its rows of `docs/reviews/f160-register/register.csv`, and
the rows X1, X3, X9 and X12 of Issue #785. Read at `main` 6ee80d26. Written
by the implementing session; no planner ran.

**Level 3**, by triggers: the text of a published claim changes (X9), a claim
names another table as its evidence (M7-10.1), a published statement about an
uncertainty is narrowed (M16-8.1), and assertions of existing tests move or
change.

Skills: pbc-scientific-visualization, diagram-design
Skills: pbc-physics-teaching

## Visual deliverables

| Deliverable | Kind | Skill | Validation | Fallback |
|---|---|---|---|---|
| `fig-potential` (T5) | scientific figure | pbc-scientific-visualization | drawn from the functions of the simulation | caption, alt text, the table of the lesson |
| phase panel of `fig-resonance-curve` (M12) | scientific figure | pbc-scientific-visualization | the lags of the table; a test compares them | caption, alt text, the table |
| the redrawn figures of M7, M8, M10, M11, M15, M16, T8 | scientific figures | pbc-scientific-visualization | the same series; `results.json` compared with the base | captions, alt text |
| `fig-package` (T11) | conceptual diagram | diagram-design | the plan is the model's own layout | caption, alt text |
| `fig-precession-vectors` (M17) | conceptual diagram | diagram-design | the torque is the cross product | caption, alt text |

## Decisions

- **Exercises.** Each asks for a prediction before the run and needs what the
  lesson taught: a cyclic coordinate that is not the lesson's own (M10), a
  choice of the analysis whose result leaves the table's spread (M16), a start
  on the other side of the Maxwell value (T0).
- **M16.** The exercise's result is outside the spread, so the sentence that
  called the spread the honest uncertainty is narrowed. The claim is not
  changed: it names the spread as that of the analysis choices.
- **M7.** The wide table becomes two tables of the same runs, each beside the
  claim it is the evidence of.
- **X12.** The width is derived for any damping, so its "about" goes.
- **Data figures** follow "Data figures on a phone" of `docs/authoring.md`.
  Height that a limit kept free only for a legend inside the panel goes with
  the legend; one sentence there says so, and the batch's record lists them.
- **The byte limits** of the labs' figures stand in one table with a local
  and a Linux number, unchanged.

## Steps

1. Run the 29 experiments of the two courses on the base and keep their
   outputs.
2. The rows, lesson by lesson, each with a look at the figure drawn.
3. The shared limits of the labs' figures; the figures in the lists the tests
   read (`ROLLOUT_F160_C1`, `DATA_FIGURES`).
4. Run the experiments again and compare; the batch's record and the
   register.
5. Single-page renders, images at 1280 and 375 px outside the repository,
   unit and lesson tests. The full `./scripts/verify.sh` is not run by the
   session (the Issue).

## Left to later batches

- The figures of the soil temperature lab (T7), which are not a row here.
- C2 to C5: BR-V-01, BR-V-02, BR-V-05, BR-V-06 for the other courses.
