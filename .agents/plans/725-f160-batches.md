# Plan: the F160 correction batches, the tracked register, and the book read (Issue #725)

Source: Issue #725 (F160, criterion 2 of PBC 1.0), its block in
`docs/roadmap.md` (rewritten by the change cycle `current-state-and-history`,
requirements decision 45 (a)); the change request
`docs/changes/current-state-and-history.md` (section 6, choice 1 (a): the
register a tracked file); the records of the assessment in
`docs/reviews/f160/` (the rubric `docs/reviews/f160/rubric.md`, the group
files, `docs/reviews/f160/optimised-pr-plan-2026-12-09.md`, the register
copy of 2026-12-11 and `docs/reviews/f160/register/README.md`); the
working register outside the repository
(`~/Documents/pbc-f160-assessment-2026-12-09/register/register-all.csv`,
last changed 2026-12-12); the eleven work packages of 2026-12-12
(`~/Documents/pbc-f160-batches-2026-12-12/`, batch-01.md to
batch-11.md). Repository read at `main` 69747ac (D3 part 1, #726, merged;
the cycle approved, #724).

This is part 0 of the Issue: the plan only. It changes no lesson and no
register. Written on 2026-12-13 with sixteen batches and four questions;
brought in line the same day with the owner's answers
(https://github.com/taspinar/physics-by-construction/issues/725#issuecomment-7677817138,
section 7): eleven batches, one Issue per batch, parallel worktrees, the
acceptance before the merge, part 1 apart. The frozen records in
`docs/reviews/f160/` stay as they are.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design

`pbc-physics-teaching` as revised by #726 (D3 part 1; PROVENANCE digest
`4f28431d23e183bb5246df28b2a366e22d13c9b52d4a8468b508936be1d2498a`, checked
on 2026-12-13 with `uv run python -m pbc.skills --digest`) for
every lesson a batch revises: its sequence, explanations, exercises, and
displayed code. `pbc-scientific-visualization` (digest
`a70b501696ad469d06e1986ebb51083d163c684b2eada3aa984b1a59651a335b`) where a
figure is redrawn, moved, or added (class D rows, the older figure style).
`diagram-design` (revision `550fd66`, digest
`3f3bf788a9e01b7a75141e5d990e984eaf5ccf47196c0a4e470e9b8183956be9`) where a
conceptual diagram is added or improved (for example T11-6.2, the package
of the accelerator). Each batch's implementer names the skill, its
revision, and its digest beside the artifact in the completion evidence,
and records where the teaching skill changed the learning experience
(ADR 023 decision 2).

Visual deliverables: revised lessons (pages of the existing template);
redrawn scientific figures in the figure language (`figure_style`,
`FIGURE_COLOURS`) with the same values; a few new conceptual diagrams drawn
with `pbc.authoring.diagrams`. Scientific validation: the executed-output
diff of section 5 shows that no value or output changed, and the claim and
equation comparison shows that no claim or equation changed. Accessible
fallback: the `fig-alt` and the textual equivalent of every moved, redrawn,
or new figure and diagram, held by the existing lesson checks. A redrawn
diagram may carry a before-and-after comparison in its pull request
(decision 45 (c)).

## 1. What is found (verified on 69747ac and in the working register)

- **The register.** 1,138 rows. The working copy differs from the
  repository copy of 2026-12-11 only in the `route` of two rows (X715-1 and
  XCRED-1: `prose` in the copy, `F160` in the working register since
  2026-12-12). Rows with route F160 and disposition `correct`: **882**, all
  `accepted`; F160 `reject` 7 (`closed`), F160 `defer` 12 and route `owner`
  4 (`deferred`). The eleven work packages hold exactly the 882 rows, each
  once (checked by script against the register).
- **Stale statuses.** The central rows of #707 and #708 (route `707-A`,
  `707-B`, `707-C`, `674`; 111 rows) are `verified` with their pull
  requests (#711, #713), which merged: by the register's own rule they are
  `closed`. The 83 rows of route `675` are still `accepted` although #675
  closed complete on 2026-12-12 (pull requests #684 and #718); 56 of them
  are course-wide (`lesson` = `-`), 27 name a lesson. The rule of
  2026-12-09 closes a central row only after the rendered site shows the
  problem gone; the mobile points left open went to #720, which is outside
  F160.
- **The scientific rows.** 94 of the 882 rows carry `scientific` = yes;
  the routing check of 2026-12-09 kept them in F160 because their action
  changes wording, not content (for example T3-7.1, "each box returns").
  They are the rows where a batch must check most carefully that no claim
  span, equation, value, or output changes (section 5).
- **The lesson count per pull request.** The Issue sets 4 to 10 lessons per
  pull request by complexity; for F160 the owner made it a guideline, not
  an upper limit (section 7, decision 4). Five of the eleven work packages
  exceed ten lessons (thermodynamics 12, astrophysics and materials 16,
  reasoning and research 17, law discovery 15, benchmarking and Lean 13);
  they stay whole.
- **Cross items.** X715-1 (the "recorded run" wording of #715) touches the
  prose of 16 lessons under `site/lessons/agents-llm/`. Those lessons
  belong to B09, B10, and B11 (the narrow grep `recorded (run|agent)`
  alone finds 14 of them: SA5, SA7, SA8, AI6, RR5 in B09; MD8, D1, MD1,
  MD7 in B10; AE1, AE3, AE4, AE6, AE7 in B11). Section 2 splits the item
  along those batches. XCRED-1 changes the figure credits of two datasets
  under `data/registry/`, a sensitive path of
  `.agents/policies/guardrails.conf` (Level 2: the reviewer is told; not
  protected), which may widen CI's selection.
- **The scripts and the batch Issues.** The completion record, the handoff
  note, and `scripts/start-feature.sh --resume` are keyed by the Issue
  number, and `--resume` fails when more than one worktree is on a branch
  `feature/<n>-*`. One Issue per batch (section 7, decision 1) gives every
  batch its own number, branch, worktree, completion record, and handoff
  note, so batches run in parallel without these collisions.
- **Executed outputs.** Every lesson's experiment writes its numbers,
  tables, and figures with `uv run --locked --no-dev python -m <experiment>
  results` (`src/pbc/authoring/reproduce.py`); #706 and #709 recorded their
  output diffs against a `git archive` of the base run in a scratch
  directory. Batches use the same method (section 5).

## 2. The batches

Eleven batches, B01 to B11, one for each work package of 2026-12-12 (the
split of `docs/reviews/f160/optimised-pr-plan-2026-12-09.md`; batch Bnn is
work package nn). Each batch is one GitHub Issue of its own, linked to
#725, and one pull request (section 4). Findings, necessary, and heavy
(class C or D) are counted from the working register. Course-wide rows
(`lesson` = `-`) go to the batch of their group, for mechanics to B02.

| Batch | Acceptance groups | Lessons | Findings | Necessary | Heavy |
|---|---|---|---|---|---|
| B01 | Thermodynamics | T0 to T11 (12) | 77 | 7 | 12 |
| B02 | Mechanics | M1 to M8 (8), course-wide rows | 71 | 3 | 7 |
| B03 | Mechanics | M16, M9 to M15, M17 (9) | 59 | 8 | 10 |
| B04 | Waves | W1 to W9 (9) | 73 | 8 | 10 |
| B05 | Electromagnetism | EM1 to EM9 (9) | 72 | 2 | 14 |
| B06 | Fluid dynamics | FL1 to FL10 (10) | 77 | 2 | 8 |
| B07 | Quantum physics | Q1 to Q8 (8) | 75 | 6 | 10 |
| B08 | Astrophysics; Materials | AST1 to AST10, MAT1 to MAT6 (16) | 92 | 2 | 16 |
| B09 | Reasoning path; Autonomous-research path | SA2 to SA9, AI6, RR1 to RR8 (17); XCRED-1; X715-1 (own lessons) | 102 | 14 | 18 |
| B10 | Law-discovery path | MD8, D1, MD1, D3, MD3, MD4, NT, MD7, D4, D5, MD5, MD6, MD9, MD10, MD2 (15); X715-1 (own lessons) | 97 | 12 | 14 |
| B11 | Benchmarking path; Lean | AE1 to AE7, L1 to L6 (13); X715-1 (own lessons) | 87 | 11 | 18 |
| | | **127 lessons** | **882** | **75** | **137** |

(Heavy counts here every row whose class begins with C or D, such as
"C/A" and "D/B"; the work packages counted 121 with a narrower reading.
The count is an indication of size, not a rule.) SA1 has no F160 row (its
one finding was #709's); it is read in B09 for the introduction criterion
and the acceptance only.

**X715-1 split along its lessons.** X715-1 is one register row but no
batch of its own: each of B09, B10, and B11 applies its rewording to the
agent lessons in its own lesson list, and to no other lesson. The sweep of
each batch is the grep of #715 (`recorded run|session|trial`) over its own
lessons under `site/lessons/agents-llm/`; its pull request lists the
lessons it changed for X715-1. No batch pull request changes the row
itself; its status is set by the supervisor's register step (section 3)
once all three have merged.

**Order and parallel work.** B01 first, after part 1 has merged; then in
the table's order as a default. Batches are prepared in parallel in
separate worktrees, at most two or three active at a time and in
different stages (for example one implementing, one in review, one
waiting for the owner's acceptance); at most one heavy local verification
runs at a time, and the supervisor coordinates the merges. No batch
depends on another for its content: X715-1 is split along the batches'
own lessons, and the course-wide rows of mechanics are B02's.

**Size.** For F160 the 4 to 10 lessons per pull request are a guideline,
not an upper limit (section 7, decision 4). A batch's size is judged by the
nature and number of its findings, its actual diff, its scientific risks,
and the complexity of its verification and review; about 95 findings or
18 heavy rows per pull request stay a flexible indication. A batch is
split when its actual complexity justifies it, not only because it
touches more than ten lessons: along its lesson list or its acceptance
groups, each part an Issue of its own (B08a, B08b, and so on), and the
table here is updated in the first part's pull request.

## 3. The tracked register

**Path:** docs/reviews/f160-register/register.csv, with a short README
beside it (docs/reviews/f160-register/README.md). It sits outside the
frozen `docs/reviews/f160/` (whose files `tests/unit/test_f160_records.py`
freezes), under `docs/` (risk Level 1 by path), and is read by
`scripts/check-docs.sh` only through its README. (The paths are written
without backticks because they do not exist until part 1.)

**Form.** The columns of `docs/reviews/f160/register/register-all.csv`
unchanged, plus one column `batch` (B01 to B11, empty for rows outside
F160; X715-1 reads `B09;B10;B11`, section 2). Rows are sorted by batch,
then by `id`, so that each batch's rows form one block. The README states
what it is, that the copy of 2026-12-11 stays the record of that day, and
the status rules below; it repeats nothing of the frozen README beyond
pointing to it.

**Status rules under parallel batches** (the frozen README's vocabulary,
adapted to the scripts and to section 7, decision 1):

- **Own rows only.** A batch's pull request changes only the rows whose
  `batch` field is exactly its own batch. It sets each to `implemented`,
  or to `closed` (rejected under the triage rule, a duplicate, or "solved
  centrally" when the current page shows the problem already gone), or to
  `deferred` (after 1.0), with a `status_note` of one line, and sets
  `issue` to the batch Issue's number. A row routed out of F160 gets the
  new Issue's number in `issue` and its `route` changed to that Issue.
  Rows of other batches, X715-1, and the rows outside F160 are not touched.
  The batch's evidence (section 5) shows that its register diff touches
  its own rows only.
- **The current base before the final verification.** Before a batch's
  final verification run, its branch is brought up to the current `main`
  and the shared changes since its start are checked (the register, the
  authoring helpers, a lesson another batch moved). A conflict in the
  register is resolved by taking `main`'s lines for every row outside the
  batch and the branch's lines for its own rows; nothing else of the
  register is edited by hand.
- **The pull request reference, by the supervisor.** The pull request
  number is not known when a batch is committed. After a batch merges, the
  supervisor's register step sets its `implemented` rows to `closed` and
  fills `pr`: one commit of the register alone, made by the supervisor on
  the branch of the next F160 pull request to reach its final
  verification (any batch, or the book read) and listed apart in that pull
  request's text; it is the only change a batch pull request carries to
  rows of other batches, so no two worktrees write the same row. The same
  step closes X715-1 once B09, B10, and B11 have all merged, after the
  grep of #715 over the whole of `site/lessons/agents-llm/` shows no
  session of a model called a recorded run, with the three pull request
  numbers in `pr` separated by `;`. The book read's pull request makes the
  step for the batches still open; the book read's own `BR-` rows end
  `implemented` with `issue` 725, traced to the pull request that closes
  #725.
- `verified` is not used for batch rows: the review and the verification
  run before the commit, and writing them back would make the verification
  stale.

## 4. The parts of the Issue

| Part | Content | Issue | Level | Tier |
|---|---|---|---|---|
| 0 | This plan | #725 | 1 | targeted |
| 1 | The tracked register: created from the working register; the stale statuses of section 1 applied; the `batch` column filled | #725 | 1 | targeted |
| 2 to 12 | B01 to B11 | one Issue per batch, linked to #725 | 2 | targeted; `--base` where front matter shown on other pages changes |
| 13 | The book read across the courses and paths, with F112 (#151) | #725 | 2 | targeted or `--base` |

**The batch Issues** (section 7, decision 1: an exception to AGENTS.md's
rule against an Issue per plan step, limited to F160). The supervisor
creates them with `scripts/create-feature-issue.sh`, each titled after
its batch and its groups, linked to #725 in its body. The body names the
batch's lessons, its rows (the register's `batch` column and its work
package), the rules of this plan (sections 3 to 5), and acceptance
criteria drawn from #725's for its lessons: every row of the batch
dispositioned (criterion 1), every correction naming its finding (2), the
executed-output diff recorded and no claim, equation, value, or output
changed (3), the owner's acceptance of every group the batch completes
(4, gate `owner_approval`), a fitting introduction for every lesson of the
batch (5), and the verification tier (7). Each batch session writes the
short plan of its batch, `.agents/plans/<n>-*.md` under its own Issue
number, as its first step; B01's short plan is section 6 here. #725 stays
the umbrella Issue of the register, the thirteen acceptance groups, the
progress, and the book read; its criteria close when the batch Issues and
part 13 are done.

**Part 1 in detail** (apart, section 7, decision 3: the records and the
central statuses are in order before any lesson changes). (1) Copy the
working register into the new path and add the `batch` column from the
work packages and section 2. (2) Close the 111 central rows of #707 and
#708 with their merged pull requests (#711 for #707, #713 for #708 and
the three rows of #674). (3) Check each of the 83 rows of route `675`
against the site of `main` (the CI artifact of the latest green run on
`main`, or a local render of the named page at the widths the row names):
solved, closed with #718 (or #684) and "solved centrally"; left open,
routed to #720 (mobile) or #719 with its number in `issue`, never into a
batch. (4) Leave every F160 row `accepted`: a batch plans and changes its
own rows. Evidence: the row counts per status before and after, and the
list of the 675 rows with their outcome. Its pull request does not close
#725.

**Parts 2 to 12, every batch.** Each batch's session, in its own worktree
on its own Issue:

1. Reads its work package, its rows in the tracked register, the group
   file of `docs/reviews/f160/` for the full finding, the rubric, and the
   three skills (the teaching skill as revised by #726).
2. Reads every lesson of the batch on its current source and its rendered
   page (local render): the pages have changed since 094f0c1 (#706, #707,
   #708, #709, #675). A row already solved is closed "solved centrally"
   with the evidence; a row the triage rule lets go (a subjective
   preference without clear added value, an optional extension) is
   rejected or deferred with its reason.
3. Corrects the rest, each change traced to its finding ID (criterion 2): in
   the pull request text, a list of finding ID, lesson, and what changed.
   A change to `src/` (for example the credit margin of `add_credit`,
   RESEARCH-P1-G6) gets a regression test.
4. Checks the introduction of every lesson of the batch (criterion 5),
   also where no row names it, and the course or path introduction
   (`site/introductions/<group>.yaml`) of each group the batch holds,
   in its group's first batch. The
   Issue puts the latter in scope: its In scope list names "the length
   and wording of the course and path introductions (#720, 'Out of
   scope')", and its Out of scope list excludes only "the mobile
   presentation of #720". The check is therefore of length and wording
   only, never of the mobile presentation: fitting,
   or corrected under a finding, or a new row added to the register with
   its disposition when the read finds a problem the assessment did not.
5. Routes out any row whose correction would change a claim span, an
   equation, a value, or an output: a new Issue (Level 3, ADR 020), the
   row's `route` and `issue` set to it, the batch going on without it
   (criterion 3). See "Levels" below.
6. Records the evidence of section 5, updates its own rows of the tracked
   register (section 3), brings the branch up to the current `main`
   (section 3), and runs the verification tier last.

**Levels: sensitive or protected paths, and scientific content.** Two
different things, kept apart (section 7, "In addition"):

- *A change of scientific content* (a changed claim span, equation,
  value, result, or output that `main` publishes) is never made in F160.
  It is routed out to its own Issue under ADR 020's Level 3 path, as #706
  and #709 were (step 5).
- *A change to a sensitive or protected path that changes no science*
  stays in F160 under the level its path sets. A sensitive path (for
  example XCRED-1's figure credits under `data/registry/`) is Level 2: the
  batch says so and the independent reviewer is told. A protected path of
  `.agents/policies/guardrails.conf` (Level 3 by path, for example
  `docs/roadmap.md` or `.agents/skills/`) is not foreseen by any row; if a
  batch needs one, it goes into a small pull request of its own under the
  batch Issue with the Level 3 procedure (the approval request, the full
  verification by CI, the owner's approval of the exact commit), so that
  the lesson batch stays Level 2. Neither is a scientific escalation.

**Part 13, the book read.** A read of the whole site in the path order of
every course and method path, after B11 has merged: transitions between
lessons, repeated or contradictory explanations, the introductions read
side by side, the visual coherence of the figures across courses. Its
findings go into the tracked register as rows with the prefix `BR-`, each
dispositioned (criterion 6); small corrections are made in the same pull
request when they stay within the size guideline of section 2; more, or a
larger one, gets a batch Issue of its own. F112 (#151) is its own Issue;
the two are coordinated (F112's audit reads the final text), not merged
into one pull request, unless the owner decides otherwise.

**Acceptance (criterion 4; section 7, decision 2).** The owner accepts a
group before the merge, on the rendered pages of the CI artifact of the
pull request that completes it (as for F127): a group of one batch on
that batch's pull request; mechanics (B02, B03) on B03's, which shows
both. The thirteen groups stay separate, also where one pull request
holds two of them (B08: astrophysics and materials; B09: reasoning and
autonomous research; B11: benchmarking and Lean): each group is accepted,
and recorded, on its own. The acceptance is recorded as the owner's
comment on #725, naming the group and the pull request.

*The acceptance package.* For each group the pull request completes, a
comment on the pull request (and its link on #725) with: an overview of
the main didactic changes of the group (a few lines per lesson, not the
row list, which the pull request text holds); representative
before-and-after comparisons (a redrawn figure, a moved section, a
replaced listing, a rewritten introduction), as images attached, not
tracked; and links to each revised lesson on the CI artifact. It asks for
no new general scientific review: the scientific safeguard is the
evidence of section 5.

*Defects and optimisations.* What the owner raises is sorted in the reply:
an actual defect (an error, a broken rendering, a correction that misses
its finding, a lesson the group's reading does not carry) is fixed in the
same pull request before the merge; a further optional optimisation or
design suggestion gets a register row with its disposition (`deferred`,
or a later batch) and does not block the merge.

## 5. The evidence of every batch pull request

The pull request text (written by `scripts/finish-feature.sh` and
`scripts/publish-feature.sh` from the completion record and the summary)
records:

1. **The finding IDs.** Every row of the batch with its disposition and,
   for a correction, one line of what changed. The tracked register in the
   same pull request agrees with it, and its diff touches only the batch's
   own rows (section 3; the supervisor's register step, if the pull
   request carries one, is listed apart).
2. **The diff of the executed outputs.** Baseline: a `git archive` of the
   batch's base commit unpacked in the scratchpad; for every lesson the
   batch touches, its experiment run with `python -m <experiment> results`
   in the baseline and in the worktree, and the two result directories
   compared. Required: numbers and tables byte-identical; a figure's bytes
   change only for a figure the batch redraws (class D) or a figure whose
   alt text or caption alone changed, and the pull request lists those
   figures with a before-and-after image (attached, not tracked). A lesson
   the batch touches only in prose still gets the run. A changed number or
   table stops the batch at that row (step 5 of section 4). After the
   branch is brought up to the current `main`, the baseline is that
   commit.
3. **The claims and equations unchanged.** A one-off comparison in the
   scratchpad, not a new gate: every `.claim` span and div of a touched
   page (text and attributes) is identical before and after, and every
   display and inline equation is identical after whitespace and layout
   (`\quad`, line breaks, the equation-pair div) are normalised. A claim
   that moves with its paragraph unchanged is not a changed claim; the
   comparison reports it as moved.
4. **The verification tier.** `./scripts/verify.sh --targeted`, with its
   base and the selection it reports; `--base` when the batch changes the
   front-matter fields shown on other pages (title, path fields, the
   header); the full run when the targeted run reports that CI will run
   everything (XCRED-1's `data/registry/` change may). Sessions do not run
   the full `verify.sh`; CI runs the full set on the pull request.
5. **The skills.** Name, revision, and digest beside each redrawn figure
   or new diagram, and where the teaching skill changed the learning
   experience.
6. **Regression tests.** A test for every change to `src/` (step 3 of
   section 4); the existing lesson checks hold the alt text and the
   textual equivalents.

**The completion record of a batch** (keyed by the batch Issue). The
batch Issue's criteria for its lessons are met, or `pending` (`pr_ci`)
for the verification on CI, or `pending` (`owner_approval`) for the
acceptance of a group the batch completes; a batch that completes no
group records that criterion `not_applicable`. The risk is Level 2
(lessons); a batch that touches a sensitive path (B09: `data/registry/`)
says so; a batch never carries a scientific change, and a Level 3 change
by path goes into a pull request of its own (section 4, "Levels"). #725's
own record keeps its criteria `pending` until the batch Issues and part
13 are done.

## 6. The short plan of batch 1 (B01: thermodynamics, T0 to T11)

**Scope.** 77 rows of batch-01.md, lessons T0 (`agents-abm/01-particles-in-a-box`)
and the eleven lessons of `site/lessons/thermodynamics/` (T1 to T5, T9, T6,
T10, T11, T7, T8 in path order); 7 necessary (T1-9.1, T2-9.1, T3-2.1,
T3-7.1, T6-4.1, T11-7.1, T8-7.2), 12 heavy (T0-6.1, T1-6.1, T2-6.1,
T4-6.2, T5-6.1, T5-6.2, T9-6.1, T11-6.1, T7-6.1: figures in the older
style or with over-plotting; T11-7.1, T7-7.1, T8-7.1: order inside a
lesson). Scientific rows: T3-7.1, T4-6.1, T5-2.2 (wording only, by the
routing check). The rows of T0-T11 outside F160 are not touched: T0-8.1
(deferred, owner), T1-8.1, T3-2.2, T3-4.1 (closed by #709), T0-9.1 and
T5-9.1 (closed in part 1), T0-10.1, T4-10.1, and T9-10.1 (675, part 1).

**Steps.**

1. Re-read T0 to T11 rendered and in source; check T1's exercise 1 and T3's
   assumption 3 and Stirling passage after #709, so that T1-9.1, T2-9.1,
   and T3-9.1 are applied to the current text.
2. Prose rows (class A): roadmap paragraphs (T0-1.1, T1-1.1), missing
   conclusions (T0-7.2, T2-7.1, T3-3.1, T4-2.1, T5-2.1), the wrong
   attributions of the tolerance (T1-9.1, T2-9.1), the heading of T3
   (T3-2.1), the Limits wording (T3-7.1), the cross-references (T4-9.1),
   the derivation step of T2 (T2-4.1), the prediction before the pressure
   (T5-7.1), the course introduction's sentence (T5-9.2), T6-4.1, and the
   class A rows of T9, T10, T11, T7, and T8 as batch-01.md lists them.
3. Code rows (class B): drawing listings replaced by
   `source_link(..., figure=True)` (`src/pbc/authoring/excerpt.py`) under
   their figures; experiment listings as exact selections of the computing
   lines, with the table part behind the Full function link (the selection
   protocol of `docs/authoring.md`; the digest per selection of #707); the
   equation layouts of T4-4.1 and T5-4.1; T8-7.2.
4. Order inside a lesson (class C): T11-7.1, T7-7.1, T8-7.1, moving
   existing sections with their text unchanged.
5. Figures (class D): T0, T1, T2, T4, T5, T9, T11, and T7 redrawn in the
   figure language with the same values, T5's top panel without
   over-plotting (`pbc-scientific-visualization`); the accelerator's
   package diagram of T11-6.2 with `diagram-design`; before-and-after
   images in the pull request. T5-3.1 (a figure of the Lennard-Jones
   potential) and T3-9.2 (the slot title, possibly solved by #708) are
   decided in step 1: corrected, or closed with the reason.
6. The introductions of T0 to T11 and `site/introductions/thermodynamics.yaml`
   (step 4 of section 4). The course introduction's length and wording are
   in the Issue's scope ("the length and wording of the course and path
   introductions (#720, 'Out of scope')", In scope); T5-9.2 is a sentence
   of that wording, and nothing of its mobile presentation (#720) is
   changed.
7. Evidence (section 5), the batch's own rows of the tracked register
   (`implemented`, closed, or deferred), the branch brought up to the
   current `main`, then `./scripts/verify.sh --targeted` last; `--base`
   only if a title or another header field changes.
8. The acceptance package of the thermodynamics group (section 4), on the
   CI artifact of the pull request.

**Expected size.** Twelve lessons, about 77 corrections, the figures of
eight lessons redrawn; one to two days of work for one session, one or two
review rounds. If the actual diff or the review asks for it, B01 is split
along the path order (T0 to T5, then the rest; section 2, "Size").

## 7. The owner's decisions (2026-12-13)

Recorded on #725
(https://github.com/taspinar/physics-by-construction/issues/725#issuecomment-7677817138)
from the owner's words; they replace the four questions this section held.

1. **Parallel work: one Issue per batch.** Each batch is an Issue of its
   own, linked to #725: an explicit exception to AGENTS.md's rule against
   an Issue per plan step, limited to F160. #725 stays the umbrella Issue
   of the register, the thirteen acceptance groups, the progress, and the
   book read. Batches are prepared in parallel worktrees, at most two or
   three active at a time in different stages; at most one heavy
   verification at a time; merges coordinated. The supervisor coordinates
   the changes to the central register; parallel worktrees do not
   overwrite each other's statuses; before a batch's final verification,
   the current base and the shared changes are checked. Worked into
   sections 2, 3, and 4.
2. **Acceptance before the merge,** on the CI artifact of the pull
   request that completes a group; the thirteen groups stay separate, also
   when several are in one pull request. An efficient package: an overview
   of the main didactic changes, representative before-and-after
   comparisons, links to the revised lessons; no new general scientific
   review by the owner. Actual defects are told apart from further optional
   optimisations; not every design suggestion blocks a merge. Worked into
   section 4, "Acceptance".
3. **Part 1 apart:** the tracked register first, in a small pull request
   of its own, so that the records and the central statuses are in order
   before any lesson changes. Section 4.
4. **Eleven batches, not sixteen:** the optimised work packages stay;
   B01+B02, B09+B10, B11+B12, B13+B14, and B15+B16 of the earlier draft
   combined, the others unchanged (renumbered B01 to B11 after their work
   packages). The 4 to 10 lessons are a guideline for F160; size is judged
   by the findings, the actual diff, the scientific risks, and the
   verification and review; about 95 findings and 18 heavy rows stay a
   flexible indication; a batch may still be split when its complexity
   justifies it. All existing requirements stay: the executed-output
   comparisons, the claims and equations, the scientific escalations, the
   regression tests, the skills, and the traceability to the register.
   Section 2.

**In addition.** The teaching skill as revised by #726 (its digest in the
header); the frozen records of `docs/reviews/f160/` unchanged; the
thirteen acceptance groups kept; the status transitions and the pull
request references aligned with parallel batches, X715-1 included
(section 3); sensitive or protected documentation changes told apart from
changes of scientific content, and no scientific correction in F160
(section 4, "Levels"); no new planning round.

## 8. State of the plan

Part 0 written on 2026-12-13 and brought in line with the owner's
decisions the same day. Part 1 carried out on 2026-12-14: the tracked
register `docs/reviews/f160-register/register.csv` and its README. Next:
the batch Issues, B01 first.

**What part 1 found that the plan did not foresee.** The 83 rows of route
`675` were checked on the site built from `main` at 69747ac (CI run
49120570252), with one-off browser measurements at 375 and 1280 CSS px over
all 127 lessons. 41 were closed with #718, 26 routed to #720, and 14 to
#719. Two exceptions:

- *#719's scope.* #718's scroll cue covers tables, display equations, and
  source listings. Excerpt selections (`.excerpt-selection`, whose inner
  listing is transparent) and printed output (`pre` without a class) still
  scroll without it. The 14 rows whose open part is these boxes are routed
  to #719, the open follow-up of that cue. That widens #719 from the cue's
  ground colour to its coverage, and the pull request says so for the
  owner.
- *Two rows that fit neither Issue* were `proposed`, route `owner`.
  SA9-10.2 is a line break between inline maths and the punctuation that
  follows it, still found on 23 lessons at 1280 px. W8-10.1 is the raw
  `nan` cell, which only a change of the executed table removes, and that
  is outside F160. The owner decided all three points on 2026-12-14 (comment on #725):
  #719 is widened to the 14 rows; SA9-10.2 is routed to #730, a central
  fix after F160 with #719 and #720; W8-10.1 keeps its computed table and
  goes to B04, which adds one sentence that explains the `nan` (B04 now
  holds 63 rows, the register 883 batch rows).
