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
register.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design

`pbc-physics-teaching` (PROVENANCE digest
`4f28431d23e183bb5246df28b2a366e22d13c9b52d4a8468b508936be1d2498a`) for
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
- **The lesson count per pull request.** The Issue and the roadmap set 4 to
  10 lessons per pull request by complexity. Six of the eleven work
  packages exceed 10 lessons (thermodynamics 12, fluids 10, astrophysics
  and materials 16, reasoning and research 16 plus two cross items, law
  discovery 15, benchmarking and Lean 13). Section 2 splits them along the
  acceptance groups, which also gives each acceptance group its own pull
  requests.
- **Cross items.** X715-1 (the "recorded run" wording of #715) touches the
  prose of 16 lessons under `site/lessons/agents-llm/`. Those lessons
  belong to B11, B12, B13, B14, and B15 (the narrow grep `recorded
  (run|agent)` alone finds 14 of them: SA5, SA7, SA8, AI6 in B11; RR5 in
  B12; MD8, D1, MD1, MD7 in B13; AE1, AE3, AE4, AE6, AE7 in B15), so one
  pull request for all of them would exceed ten lessons. Section 2 splits
  the item along those batches. XCRED-1 changes the figure
  credits of two datasets under `data/registry/`, a sensitive path
  (`.agents/policies/guardrails.conf`), which may widen CI's selection.
- **The scripts and one Issue.** The completion record, the handoff note,
  and `scripts/start-feature.sh --resume` are keyed by the Issue number;
  `--resume` fails when more than one worktree is on a branch
  `feature/725-*`. Batches of one Issue therefore run one worktree at a
  time unless the owner decides otherwise (question 1).
- **Executed outputs.** Every lesson's experiment writes its numbers,
  tables, and figures with `uv run --locked --no-dev python -m <experiment>
  results` (`src/pbc/authoring/reproduce.py`); #706 and #709 recorded their
  output diffs against a `git archive` of the base run in a scratch
  directory. Batches use the same method (section 5).

## 2. The batches

Sixteen pull requests, B01 to B16, each within 4 to 10 lessons and inside
one acceptance group. The column "WP" names the work package of 2026-12-12
the rows come from; its file holds every row with its action. Findings,
necessary, and heavy (class C or D) are counted from the working register.
Course-wide rows (`lesson` = `-`) go to the first batch of their group.

| Batch | Acceptance group | Lessons | WP | Findings | Necessary | Heavy |
|---|---|---|---|---|---|---|
| B01 | Thermodynamics | T0, T1, T2, T3, T4, T5 (6) | 1 | 46 | 4 | 6 |
| B02 | Thermodynamics | T9, T6, T10, T11, T7, T8 (6) | 1 | 31 | 3 | 6 |
| B03 | Mechanics | M1 to M8 (8), course-wide rows | 2 | 71 | 3 | 7 |
| B04 | Mechanics | M16, M9 to M15, M17 (9) | 3 | 59 | 8 | 10 |
| B05 | Waves | W1 to W9 (9) | 4 | 73 | 8 | 10 |
| B06 | Electromagnetism | EM1 to EM9 (9) | 5 | 72 | 2 | 14 |
| B07 | Fluid dynamics | FL1 to FL10 (10) | 6 | 77 | 2 | 8 |
| B08 | Quantum physics | Q1 to Q8 (8) | 7 | 75 | 6 | 10 |
| B09 | Astrophysics | AST1 to AST10 (10) | 8 | 56 | 2 | 8 |
| B10 | Materials | MAT1 to MAT6 (6) | 8 | 36 | 0 | 8 |
| B11 | Reasoning path | SA2 to SA9, AI6 (9); X715-1 (own lessons) | 9 | 53 | 10 | 9 |
| B12 | Autonomous-research path | RR1 to RR8 (8); XCRED-1; X715-1 (own lessons) | 9 | 49 | 4 | 9 |
| B13 | Law-discovery path | MD8, D1, MD1, D3, MD3, MD4, NT, MD7 (8); X715-1 (own lessons) | 10 | 59 | 6 | 6 |
| B14 | Law-discovery path | D4, D5, MD5, MD6, MD9, MD10, MD2 (7); X715-1 (own lessons) | 10 | 38 | 6 | 8 |
| B15 | Benchmarking path | AE1 to AE7 (7); X715-1 (own lessons) | 11 | 48 | 7 | 12 |
| B16 | Lean | L1 to L6 (6) | 11 | 39 | 4 | 6 |
| | | **127 lessons** | | **882** | **75** | **137** |

(Heavy counts here every row whose class begins with C or D, such as
"C/A" and "D/B"; the work packages counted 121 with a narrower reading.
The count is an indication of size, not a rule.) SA1 has no F160 row (its one finding was #709's); it is
read in B11 for the introduction criterion and the acceptance only.

**X715-1 split along its lessons.** X715-1 is one register row but no
batch of its own: each of B11 to B15 applies its rewording to the agent
lessons in its own lesson list, and to no other lesson, so every pull
request stays within its 4 to 10 lessons. The sweep of each batch is the
grep of #715 (`recorded run|session|trial`) over its own lessons under
`site/lessons/agents-llm/`; the pull request lists the lessons it
changed for X715-1. The row's `batch` field reads `B11;B12;B13;B14;B15`
and its status stays `accepted` until B15, the last of them, sets it to
`implemented` after the same grep over the whole directory shows no
session of a model called a recorded run.

**Order.** B01 first (part 2 below), then in the table's order. The order
is a default: any batch whose predecessor is in CI or waiting for the owner
may be prepared next, within question 1's answer. Because X715-1 is split
along the batches' own lessons, no batch depends on another for it, and
whichever of B11 to B15 merges last closes the row.

**Size.** About 95 findings or 18 heavy rows per pull request stay an
indication (the owner, 2026-12-09); a batch whose real diff or review asks
for it is split again along its lesson list, and the table here is updated
in the batch's pull request.

## 3. The tracked register

**Path:** docs/reviews/f160-register/register.csv, with a short README
beside it (docs/reviews/f160-register/README.md). It sits outside the
frozen `docs/reviews/f160/` (whose files `tests/unit/test_f160_records.py`
freezes), under `docs/` (risk Level 1 by path), and is read by
`scripts/check-docs.sh` only through its README. (The paths are written
without backticks because they do not exist until part 1.)

**Form.** The columns of `docs/reviews/f160/register/register-all.csv`
unchanged, plus one column `batch` (B01 to B16, empty for rows outside
F160; X715-1 lists its five batches, section 2). The README states what it is, that the copy of 2026-12-11 stays the
record of that day, and the status rules below; it repeats nothing of the
frozen README beyond pointing to it.

**Status rules** (the frozen README's vocabulary, adapted to the scripts):

- A batch's pull request sets each of its rows to `implemented`, or to
  `closed` (rejected under the triage rule, a duplicate, or "solved
  centrally" when the current page shows the problem already gone), or to
  `deferred` (after 1.0), with a `status_note` of one line. `issue` is 725.
- The pull request number is not known when the batch is committed. The
  next F160 pull request therefore sets the previous batch's `implemented`
  rows to `closed` and fills `pr`; the book read's pull request does this for
  B16. A row routed out of F160 gets the new Issue's number in `issue` and
  keeps its `route` changed to that Issue.
- `verified` is not used for batch rows: the review and the verification
  run before the commit, and writing them back would make the verification
  stale.

## 4. The parts of the Issue

| Part | Content | Level | Tier |
|---|---|---|---|
| 0 | This plan | 1 | targeted |
| 1 | The tracked register: created from the working register; the stale statuses of section 1 applied; the `batch` column filled | 1 | targeted |
| 2 to 17 | B01 to B16 | 2 | targeted; `--base` where front matter shown on other pages changes |
| 18 | The book read across the courses and paths, with F112 (#151) | 2 | targeted or `--base` |

**Part 1 in detail.** (1) Copy the working register into the new path and
add the `batch` column from the work packages and section 2. (2) Close the
111 central rows of #707 and #708 with their merged pull requests (#711 for
#707, #713 for #708 and the three rows of #674). (3) Check each
of the 83 rows of route `675` against the site of `main` (the CI artifact
of the latest green run on `main`, or a local render of the named page at
the widths the row names): solved, closed with #718 (or #684) and "solved
centrally"; left open, routed to #720 (mobile) or #719 with its number in
`issue`, never into a batch. (4) Leave every F160 row `accepted`: a batch
plans and changes its own rows. Evidence: the row counts per status before
and after, and the list of the 675 rows with their outcome. Part 1 could
ride with B01; it is kept apart so that B01's review is not a review of
1,138 register rows (question 3).

**Parts 2 to 17, every batch.** Each batch's session:

1. Reads its work package, its rows in the tracked register, the group
   file of `docs/reviews/f160/` for the full finding, the rubric, and the
   three skills.
2. Reads every lesson of the batch on its current source and its rendered
   page (local render): the pages have changed since 094f0c1 (#706, #707,
   #708, #709, #675). A row already solved is closed "solved centrally"
   with the evidence; a row the triage rule lets go (a subjective
   preference without clear added value, an optional extension) is
   rejected or deferred with its reason.
3. Corrects the rest, each change traced to its finding ID (criterion 2): in
   the pull request text, a list of finding ID, lesson, and what changed.
4. Checks the introduction of every lesson of the batch (criterion 5),
   also where no row names it, and the course or path introduction
   (`site/introductions/<group>.yaml`) in its group's first batch. The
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
   (criterion 3).
6. Records the evidence of section 5, updates the tracked register
   (section 3), and runs the verification tier last.

**Part 18, the book read.** A read of the whole site in the path order of
every course and method path, after B16 has merged: transitions between
lessons, repeated or contradictory explanations, the introductions read
side by side, the visual coherence of the figures across courses. Its
findings go into the tracked register as rows with the prefix `BR-`, each
dispositioned (criterion 6); small corrections are made in the same pull
request when they touch at most ten lessons; more, or a larger one, gets
its own batch of 4 to 10 lessons. F112 (#151) is its own Issue; the
two are coordinated (F112's audit reads the final text), not merged into one
pull request, unless the owner decides otherwise.

**Acceptance (criterion 4).** The owner accepts a group on the rendered
pages of the pull request that completes it (the CI artifact of its head,
as for F127): a group of one batch on that batch's pull request; a group of
two batches (thermodynamics, mechanics, law discovery) on the second, which
shows both. The acceptance is recorded as the owner's comment on #725,
naming the group. Corrections the owner asks for go into the same pull
request (question 2).

## 5. The evidence of every batch pull request

The pull request text (written by `scripts/finish-feature.sh` and
`scripts/publish-feature.sh` from the completion record and the summary)
records:

1. **The finding IDs.** Every row of the batch with its disposition and,
   for a correction, one line of what changed. The tracked register in the
   same pull request agrees with it.
2. **The diff of the executed outputs.** Baseline: a `git archive` of the
   batch's base commit unpacked in the scratchpad; for every lesson the
   batch touches, its experiment run with `python -m <experiment> results`
   in the baseline and in the worktree, and the two result directories
   compared. Required: numbers and tables byte-identical; a figure's bytes
   change only for a figure the batch redraws (class D) or a figure whose
   alt text or caption alone changed, and the pull request lists those
   figures with a before-and-after image (attached, not tracked). A lesson
   the batch touches only in prose still gets the run. A changed number or
   table stops the batch at that row (step 5 of section 4).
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

**The completion record of a batch.** Criteria 2, 3, 5, and 7 are met or
pending (`pr_ci`) for the batch's lessons; criteria 1, 4, and 6 and the
later batches are `pending` (`post_merge`), as #676's parts recorded their
later parts. The risk is Level 2 (lessons); a batch that touches a
sensitive path (B12: `data/registry/`) says so and gets the independent
review that path needs; a batch never carries a Level 3 change (step 5 of
section 4).

## 6. The short plan of batch 1 (B01: thermodynamics, T0 to T5)

**Scope.** 46 rows of batch-01.md, lessons T0 (`agents-abm/01-particles-in-a-box`)
and T1 to T5 (`site/lessons/thermodynamics/01-...` to `05-...`); 4
necessary (T1-9.1, T2-9.1, T3-2.1, T3-7.1), 6 heavy (T0-6.1, T1-6.1,
T2-6.1, T4-6.2, T5-6.1, T5-6.2, all figures in the older style or with
over-plotting). Scientific rows: T3-7.1, T4-6.1, T5-2.2 (wording only, by
the routing check). The rows of T0-T5 outside F160 are not touched: T0-8.1
(deferred, owner), T1-8.1, T3-2.2, T3-4.1 (closed by #709), T0-9.1 and
T5-9.1 (closed in part 1), T0-10.1 and T4-10.1 (675, part 1).

**Steps.**

1. Re-read T0 to T5 rendered and in source; check T1's exercise 1 and T3's
   assumption 3 and Stirling passage after #709, so that T1-9.1, T2-9.1,
   and T3-9.1 are applied to the current text.
2. Prose rows (class A): roadmap paragraphs (T0-1.1, T1-1.1), missing
   conclusions (T0-7.2, T2-7.1, T3-3.1, T4-2.1, T5-2.1), the wrong
   attributions of the tolerance (T1-9.1, T2-9.1), the heading of T3
   (T3-2.1), the Limits wording (T3-7.1), the cross-references (T4-9.1),
   the derivation step of T2 (T2-4.1), the prediction before the pressure
   (T5-7.1), the course introduction's sentence (T5-9.2).
3. Code rows (class B): drawing listings replaced by
   `source_link(..., figure=True)` (`src/pbc/authoring/excerpt.py`) under
   their figures; experiment listings as exact selections of the computing
   lines, with the table part behind the Full function link (the selection
   protocol of `docs/authoring.md`; the digest per selection of #707); the
   equation layouts of T4-4.1 and T5-4.1.
4. Figures (class D): T0, T1, T2, T4, T5 redrawn in the figure language
   with the same values, T5's top panel without over-plotting
   (`pbc-scientific-visualization`); before-and-after images in the pull
   request. T5-3.1 (a figure of the Lennard-Jones potential) and T3-9.2
   (the slot title, possibly solved by #708) are decided in step 1:
   corrected, or closed with the reason.
5. The introductions of T0 to T5 and `site/introductions/thermodynamics.yaml`
   (step 4 of section 4). The course introduction's length and wording are
   in the Issue's scope ("the length and wording of the course and path
   introductions (#720, 'Out of scope')", In scope); T5-9.2 is a sentence
   of that wording, and nothing of its mobile presentation (#720) is
   changed.
6. Evidence (section 5), the tracked register (rows `implemented`, closed,
   or deferred; the rows of part 1 closed with its pull request number),
   then `./scripts/verify.sh --targeted` last; `--base` only if a title or
   another header field changes.

**Expected size.** Six lessons, about 46 corrections, the figures of
five lessons redrawn; a day's work for one session, one or two review rounds.

## 7. Questions for the owner

1. **Parallel preparation.** The Issue says batches are prepared in
   parallel worktrees; the scripts key the completion record, the handoff
   note, and `--resume` by the Issue, and `--resume` refuses two worktrees
   on `feature/725-*`. (a) One batch worktree at a time under #725
   (default until you decide; the next batch starts when the previous one
   is merged or no longer needs a session); (b) one small Issue per batch
   (as #708 was made for #707's part A), each linked to #725, which stays
   the Issue of the register, the acceptance, and the book read; AGENTS.md
   asks not to create an Issue per plan step, so this needs your word.
2. **Where you accept a group.** On the CI artifact of the pull request
   that completes the group, before its merge (default, as for F127), or
   on `main` after the merge, with corrections in a follow-up batch.
3. **Part 1 apart or with B01.** Apart (default: a Level 1 pull request,
   one quick review), or in B01's pull request to save one cycle.
4. **Sixteen pull requests in place of eleven.** The split follows the
   Issue's 4 to 10 lessons and the acceptance groups. If you prefer the
   eleven batches of 2026-12-09 for the groups that exceed ten lessons,
   say so; the plan then keeps B01+B02, B09+B10, B11+B12, B13+B14, and
   B15+B16 together.

## 8. State of the plan

Part 0 (this plan) written on 2026-12-13. Next: part 1, the tracked
register, then B01.
