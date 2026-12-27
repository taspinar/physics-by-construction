# Plan: equal fits in MD1, and samples that depend on the machine (Issue #809)

Source: Issue #809 (findings 3 and 4 of the curriculum completion audit F112).
Read at `main` b62e25b8. Written by the implementing session; no planner ran.

**Level 3**, by a trigger (review 01, M1 and M2): the published conclusion of
MD1's exercise 1 changes from "the grid fails" to undecided, and T2 qualifies
its assumption on reproducibility. By its paths the change is Level 2: three
lessons, one experiment module, one test file. No labelled claim, tolerance,
recorded result, or existing check changes.

Skills: pbc-physics-teaching

Visual deliverable: none (two tables, no figure).

## Teaching (MD1, exercise 1)

- **Archetype:** AI agent or evaluation. **Question of the exercise:** do as
  many regular probes as the agents spent still determine the law?
- **Counterintuitive point:** a fit can be as good as the noise allows and
  still be one of several; the outcome of "the best fit" is then no result.
- **Code blocks.** The two lines that run the baselines stay. `equal_fits` is
  shown whole: the change from one best fit to all best fits is the point.

## Decisions

- **Three frequencies, not two.** The Issue names two. The baseline's own
  starts reach three with the same chi-square: the lowest, and the mirrored
  and the shifted alias of the grid's 1.5 s step. The page shows all three,
  because rounding can favour any of them.
- **Higher aliases.** Ten frequencies in the claim's range fit equally well,
  and two of those above the three also pass the held-out settings. The page
  says that some do, without printing the settings.
- **The grid's outcome is "undecided"** in the table of the baselines, whichever
  fit the baseline keeps. `src/pbc/discovery/baselines.py` is unchanged.
- **T2 and T5** each get one sentence beside the numbers, and T2's sixth
  assumption says "on one machine", as T0's seventh does.

## Steps

1. `equal_fits` and the table of the equal fits; the baselines' table.
2. The solution's text; the sentences of T2 and T5.
3. Tests: equal chi-square, one passing, and the same tables for each fit the
   baseline could keep.
4. The other places that use a grid fit of the spring, listed in the handoff
   note.
