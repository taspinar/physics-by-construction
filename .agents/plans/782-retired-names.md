# Plan: retired names, the testbench header, one label (Issue #782)

Source: Issue #782, with #763 and the rows of #747 and #748 it names. Read at
`main` a4efaa6c.

Skills: pbc-scientific-visualization

Skills: none (no lesson's teaching changes: `pbc-physics-teaching` does not apply)

Visual deliverables: one existing scientific figure, `fig-driven-convergence`,
with labels moved; no new one. Scientific validation: the plotted data and the
axis limits compared before and after, and `label_collisions` on the drawing.
Accessible fallback: the caption and `fig-alt`, which describe no label's
place and stay.

## Decisions

- **Retired names.** The rendered pages of AE4 to AE7 are searched, not the
  sources, so that the sweep covers what a reader sees and leaves internal
  identifiers and unseen docstrings alone. The label of AE7's earlier runs is
  corrected in `src/pbc/products/testbench/earlier.py`: that file is not among
  the candidate's frozen files (`CODE_FILES` of its `candidate.py`), and the
  product's report then agrees with the page.
- **The testbench header (#763): the second way out.** The first, everything
  the replay contract asks for, needs a `LIVE` command. There is no true one:
  `record` refuses to run again on the committed traces, and
  `tests/unit/test_products_boundary.py` keeps the live mode out of the page.
  So the contract gets a name for this case: an experiment names a
  `ClosedRecording` as `CLOSED_RECORDING` in place of `LIVE`. The page is a
  replay lesson like any other, with the heading "Replay this experiment" and
  the origins of what it replays.
- **No ADR changes.** ADR 016 decision 3 asks an agent lesson for that heading
  and for the live run as a separate, labelled, optional block that names its
  credential and dependency. The block stays: it says that the page's runs are
  closed, and names the credential, the dependency, and the guide of a live
  recording of the reader's own.
- **The origin of the 36 traces.** The registry has an entry for one of them,
  the run the page shows, and it describes the whole recording. That entry
  stands for the 36; every trace has to record the same provider model and
  date, or the build fails.
- **The figure.** `reference_slope` gets `label_above`, for a guide drawn
  above the data; without it nothing changes, so its other figures keep their
  bytes. "reference solution" crossed the slope-four guide in the same
  figure and moves too, since the collision check covers the whole figure.
- **The slot titles (#747).** The check reads every page of the built CI site
  for each slot title that differs from its lesson's title.

## Steps

1. Baseline: executed outputs and rendered pages of the five lessons.
2. The five strings, the closed recording, the figure, and their tests;
   `docs/authoring.md`.
3. The outputs and the pages compared; the page looked at at 1280 and 375 px.
4. The register rows and its README.
5. `./scripts/verify.sh --only` and pytest. A change under `src/pbc/authoring`
   selects every lesson, so CI makes the full run.
