# Plan: batch C5, the four method paths and Lean (Issue #795)

Source: Issue #795, its rows of `docs/reviews/f160-register/register.csv`,
the rows X7, Y3, Y4 and Y5 of Issue #785, and Issue #789. Read at `main`
70d2471d. Written by the implementing session; no planner ran.

**Level 3**, by triggers: claims name another table as their evidence, a
published docstring about a theorem is narrowed (X7), and assertions of
existing tests move with the tables they read.

Skills: pbc-scientific-visualization, diagram-design
Skills: pbc-physics-teaching

## Visual deliverables

| Deliverable | Kind | Skill | Validation | Fallback |
|---|---|---|---|---|
| `fig-flume-record` (RR4), new | data figure | pbc-scientific-visualization | the committed sample, unmodified; provenance from its card | caption, alt text |
| difference panel of `fig-countdown` (L5), residual panel of `fig-firas-spectrum` (RR8), panels around the maximum of `fig-plan-results` (RR2) | scientific figures | pbc-scientific-visualization | the same series; tests compare them | captions, alt text |
| the other figures of the row lessons that miss the phone rule or write maths in ASCII | scientific figures | pbc-scientific-visualization | `results.json` compared with the base | as before |
| `fig-investigation-roles` (RR5), `fig-follow-up-chain` (RR6), `fig-report-trace` (RR7), redrawn | conceptual diagrams | diagram-design | the same boxes and arrows | captions, alt text |

## Decisions

- **One comparison table** (LAWDISC-P3-G10). The baselines table gets the
  column of the probes and is the one that stays; the agent's row is its
  score table, and the sentence after it sets the two side by side. The
  baselines are read before the agent's run, so its row cannot stand there.
- **AE6-6.1.** The figure keeps the decisions; the table names the pieces.
  Every wrong decision stays in the table of causes.
- **RR7-10.1.** A native `<details>` in the page, as in the sixth Lean lesson.
- **BENCH-P1-G2.** The display name is "spring", set by one function beside
  the protocols; the environment's id, the fixtures, and the commands keep
  `oscillator`.
- **RR4-8.1** is a new exercise. The launches are held fixed, so that the
  comparison shows the curvature and not the luck of the draw.
- **RESEARCH-P1-G8** changes no page: options and a recommendation go into
  the handoff note for the owner.
- **`fig-driven-convergence`** was corrected and added to the collision test
  by #782; only checked here.
- **The pictures shown to a model** (AI6, the diagram task of AE2) are inputs
  of recorded runs and keep their form.

## Steps

1. Run the 46 experiments of the paths on the base and keep their outputs.
2. The rows by path: autonomous research, reasoning, law discovery,
   benchmarking, Lean; each figure looked at as drawn.
3. The four lessons in format 1 to format 2 (Y4), the openings of the
   capstones (Y3), the testbench guide (#789).
4. Labels in ASCII in the other lessons of the paths.
5. The experiments again, compared; the batch's record and the register.
6. Single-page renders, images at 1280 and 375 px outside the repository,
   unit and lesson tests. The session does not run the full
   `./scripts/verify.sh` (the Issue).
