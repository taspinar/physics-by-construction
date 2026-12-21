# Plan: F160 batch B09, Reasoning and Autonomous-research paths (Issue #742)

Source: Issue #742; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B06's `.agents/plans/739-f160-b06-fluid-dynamics.md` the latest instance);
the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-09.md`
(outside the repository, read-only); the 102 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is `B09` (101 of
them B09 alone, and X715-1 with `B09;B10;B11`); the group file
`docs/reviews/f160/paths-reasoning-and-autonomous-research.md` for the full
findings. Repository read at `main` 0e76b49 (B06 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

Digests (`uv run python -m pbc.skills --digest`, 2026-12-20):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…, `diagram-design` 3f3bf788a9e0….

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values, each added to the audited
rollout of `pbc.figure_audit` (`ROLLOUT_F160_B09`), whose test
`tests/unit/test_figure_language.py` holds it to the language; existing
conceptual diagrams of SA5, SA6, and RR3 redrawn with
`pbc.authoring.diagrams` (`diagram-design`); the credit margin of
`pbc.data.plotting.add_credit` (RESEARCH-P1-G6) with a regression test, and
before-and-after images of every figure it changes. No new figure and no
new panel: as in B01 to B06, a new figure or panel is a new executed output,
which a batch does not add (RR4-6.2, RR2-6.1, deferred to #757). Scientific
validation: the executed-output diff and the claim and equation comparison
of section 5 of the F160 plan. Accessible fallback: the `fig-alt` and the
caption of every redrawn or moved figure, held by the lesson checks.

## Scope

- Lessons. Reasoning path: SA2 `mechanics/09-verifying-scientific-code`,
  SA3 `electromagnetism/10-simulators-and-instruments`, SA4
  `electromagnetism/11-measurement-quality`, SA5
  `agents-llm/01-an-agent-runs-an-experiment`, SA6
  `electromagnetism/12-measurement-campaigns`, SA7
  `agents-llm/02-a-counterexample-hunter`, SA8
  `agents-llm/17-interpretable-physics-explanations`, the extension AI6
  `agents-llm/16-multimodal-physics-reasoning`, the capstone SA9
  `agents-llm/25-autonomous-physics-lab`. Autonomous-research path: RR1 to
  RR3 and RR6, RR7 `mechanics/22` to `mechanics/26`, RR4
  `mechanics/10-automated-analysis-pipelines`, RR5
  `agents-llm/03-three-reviewers`, the capstone RR8
  `agents-llm/26-scientific-research-workspace`. SA1
  (`mechanics/21-experiment-specification`) has no F160 row; it is read for
  the introduction criterion and the acceptance only.
- Path introductions `site/introductions/reasoning.yaml` and
  `site/introductions/autonomous-research.yaml` (criterion 5; B09 is the
  only batch of both groups): read for length and wording.
- XCRED-1: the figure credits of `data/registry/ad3-bench-2026-11.yaml` and
  `data/registry/ad3-rlc-coil-followup.yaml`, a shared input of the build
  (Level 2, a sensitive path): the targeted run then selects every lesson.
  The Issue asks for its own commit; the session cannot commit, so the
  handoff note asks the supervisor to commit those two files apart.
- X715-1: the "recorded run" wording reworded in the agent lessons of this
  batch only (SA5, SA7, RR5, AI6, SA8, SA9, RR8); the row itself is the
  supervisor's.
- Archetypes: AI agent or evaluation (SA5, SA7, RR5, AI6, SA8), model or
  simulation with a verification method (SA2, RR1 to RR3, RR6, RR7), an
  instrument and measured record (SA3, SA4, SA6), measured-data pipeline
  (RR4), product capstone (SA9, RR8).

## Rules kept (from B03 to B08's review rounds)

- No `.claim` span, equation, value, table, or executed number changes, and
  no equation is added. A row that would need one is `deferred` with its
  follow-up Issue (owner, 2026-12-17: #747 slot titles, #748 number formats
  and wide recorded tables, #757 new figures or diagrams, #758 measured-data
  redraws, #759 missing derivation steps or claim spans that would move,
  #761 optional content); a scientific correction of a published statement
  goes to the handoff note.
- A row is `implemented` only when its whole action is on the page.
- Drawing functions are read before they become `source_link(...,
  figure=True)`; a calculation the figure's reading depends on stays
  visible.
- Experiment listings become exact selections (with `digest`) of the
  computing lines; docstrings that number exercises against the page are
  left out of the selection or corrected in the source.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the 17
   experiments run with their results directory.
2. A, prose: evidence kind in the second paragraph (REASON-P2-G4: SA7-1.1,
   SA8-1.1, AI6-1.1), roadmap paragraphs (SA2-1.1, RR4-1.1, SA9-1.1), the
   stock sentences (REASON-P1-G7, RESEARCH-P1-G9), the cross-references and
   slot names (SA5-9.1, SA5-9.2, SA6-9.1, SA7-2.1, RR5-9.1, RR4-9.1,
   RR6-9.1, RR8-9.1, SA9-9.1, SA3-9.1), the wording rows of every lesson,
   X715-1 for the batch's agent lessons, the internal feature numbers
   (REASON-P2-G7, RR3-2.2).
3. B, code: printing and table listings as exact selections or source links
   (REASON-P1-G6, SA2-5.1, SA5-5.2, RR4-5.2, RR2-5.1, RR2-5.2, RR6-5.1,
   RR8-5.1), drawing listings behind figure source links (SA2-5.2,
   SA7-5.2, RR5-5.2, RR4-5.1), the docstrings that number exercises
   (SA2-8.1, SA7-5.3, RR5-5.1, SA8-5.1), the shown calculations (RR1-5.1,
   RR4-5.3, AI6-5.1, SA5-7.2, AI6-7.1), the equation pair of SA7-10.1.
4. C, order: SA5-5.1 (the bounded-agent code into "A bounded agent"),
   SA7-7.2, AI6-7.3, SA8-7.1, RR1-7.1, RR3-10.1 (only where the table is
   not an executed change; else #748).
5. D, figures: SA2-6.1, SA5 Figure 3 (REASON-P1-G9), SA5-6.2, SA3-6.1,
   SA6-6.1, RR4 Figures 1 and 2 (RESEARCH-P1-G5), the credit margin
   (RESEARCH-P1-G6), RR5-6.1, RR8-6.1, RR3-6.1; before-and-after images
   outside the repository.
6. The introductions of the 17 lessons, SA1 read, and the two path
   introductions (criterion 5).
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 742; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` if a header field shown
   on other pages changes). XCRED-1 and the `add_credit` change are shared
   inputs, so the targeted run will report a full selection, which a
   session does not run: CI runs it on the pull request.
8. The acceptance package of the two groups on the CI artifact of the pull
   request, each accepted on its own.

## Decisions made during the implementation (2026-12-20)

- SA1 is touched after all: its stock diagram sentence is one of the five
  of REASON-P1-G7.
- The rows marked `scientific` = yes (SA6-4.1, SA9-7.3, RR4-7.2, RR4-7.3,
  RR5-4.1) are deferred as scientific corrections of a published
  statement, as B06 deferred its rows after review 02 M1; the handoff note
  lists them for the supervisor. AI6-7.2, also marked `scientific`, only
  attributes a sentence outside the claim to the model's recorded account,
  which narrows it: implemented after review 01 (M2).
  RR4-6.1, also marked `scientific`, asks only that the Figure 1 caption and
  alt text describe the drawn coarse grid and point to the fine sweep (the
  claim unchanged): implemented after review 04 (M1) as a caption and alt
  text change, which Issue criterion 3 allows.
- RR8-6.1 (the FIRAS residual panel) is a measured-data redraw: #758.
  RR2-6.1 and RR4-6.2 are new panels or figures: #757. SA6-7.2, RR3-10.1 and
  RR7-10.1 change a recorded table or need a disclosure helper: #748.
- The credit is painted by `pbc.data.figure_provenance.paint_credit`, not by
  `pbc.data.plotting.add_credit` as the finding names it; the fix is there.
  It changes five credited figures of the site, one of them in B09.
- The lessons have no link form to other lessons, so the slot references of
  SA5-9.2, SA6-9.1, SA9-9.1 and RR8-9.1 name the lessons by their page
  titles in italics (precedent M7-9.1).
- Two text values of `results.json` change, no number: RR3-2.2's
  `annotated-by` and RR7-2.1's review-sentence rows and caption, as their
  actions ask.
- An outside figure legend and a painted credit share the bottom edge under
  `bbox_inches="tight"` (the legend is anchored to the cropped box), so the
  redrawn RR4 window sweep, one series named by its caption, has no legend.
