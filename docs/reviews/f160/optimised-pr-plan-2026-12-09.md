# Optimised pull-request and verification plan up to PBC 1.0

Plan of 2026-12-09. It optimises the integrated plan of the same day
(`integrated-plan-2026-12-09.md`) by combining work where that saves
review and verification cycles without making a pull request hard to
check. Numbers of findings come from the register
(`register/register-all.csv`). Durations are estimates from this
project's own runs, not commitments.

## 1. The combinations examined

| Combination | Cycles saved | Conflicts of dependency or level | Review complexity | Independent preparation | Shorter in total? | Verdict |
|---|---|---|---|---|---|---|
| **707 B + C** (selection guard; generated boxes, data cards, provenance) | 1 full run | Both change `src/pbc/authoring` (a shared input either way). B needs an ADR 023 addendum (Level 3); C is Level 2: the pull request becomes Level 3 as a whole | Moderate: two separate modules, each with its own tests | Yes: two sessions in two worktrees, merged into one branch before review | Yes | **Combine** |
| **707 A + the introductions of 674** (order, header count, order check; benchmarking and Lean introductions; the law-discovery re-read) | 1 `--base` or full run | The introductions state the order, so they depend on A anyway. The benchmarking introduction needs F151 merged (PR 704) | Moderate: curriculum and one module, plus prose pages | Yes: the introductions are written beside A | Yes | **Combine** |
| 707 A + B + C in one | 1 more full run | Three unrelated changes, an ADR addendum, the curriculum, and prose | High: a Level 3 review would have to hold all of it | — | Doubtful: one finding blocks everything | **Do not combine** |
| 707 with F127 part 2 (CSS) | 1 full run | F127 needs the owner's visual acceptance at three widths; 707 does not | The acceptance would block the central corrections | — | No | **Do not combine** |
| **706 parts 2, 3 and 4 in one** (remaining code and output; claim wording; equations and assumption content) | 1 to 2 full runs | Parts 3 and 4 are Level 3; part 2 is Level 2 and becomes Level 3 inside it. Several items of decision 1 change code and a claim together, so they belong in one pull request anyway | Moderate: about 45 small corrections in about 35 lessons, each traced to a finding and a check | Yes: prepared per course in parallel, one branch | Yes: it is on the critical path of almost every F160 batch | **Combine**, with the right to split off the pure wording items if the review asks |
| 706 part 1 with the rest | — | Part 1 is running and has priority | — | — | No | Keep apart |
| **D2a + the assessment records** | 1 targeted run | D2a is Level 3; the records are Level 1 and become Level 3 inside it. The path check of the documents reads every Markdown file: the records may need the same exclusion as the history folders (a protected file, already Level 3 in D2a) | Low: the records are moved as they are, not reviewed for content | Yes | Yes | **Combine** |
| **D3a + D3b** | 1 cycle | D3b is Level 3 and small; D3a is Level 2 and larger (the products split) | Moderate | Yes | Yes, slightly | **Combine** |
| **Larger F160 batches** (a whole course, or two small ones) | 3 to 7 targeted runs | Lesson edits are Level 2 and independent between courses | Depends on the heavy items (order inside a lesson, figures): see section 2 | Yes: one worktree per batch | Yes | **Combine by size, not by count** |
| **The book read + F112** | 1 cycle | F112 adds a test and reads the final text; the book read makes few corrections | Low | Partly: F112's test can be prepared early | Yes | **Combine** |
| The formal scope change (D2b) with any implementation | — | The owner wants the approval of the scope apart from the implementation | — | — | — | **Keep apart** |

## 2. The F160 batches, sized from the register

Findings routed to F160 with disposition `correct`; "heavy" are those of
class C or D (order inside a lesson, a figure). Central findings are not
counted: they are closed by 707 and 675 before the batches start.

| Batch | Lessons | Findings | Heavy | Per lesson | Why this size |
|---|---|---|---|---|---|
| 1. Thermodynamics | 12 | 77 | 13 | 6.4 | One course; also carries T8's rendering defect |
| 2. Mechanics, first half (M1 to M8) | 8 | about 60 | about 9 | 7.5 | M1 to M5 need little; M7 is the heaviest page of the book (56 % code) |
| 3. Mechanics, second half (M9 to M17) | 9 | about 68 | about 12 | 7.5 | Two measured labs with late first observations |
| 4. Waves | 9 | 71 | 10 | 7.9 | Many small prose errors; two labs |
| 5. Electromagnetism | 9 | 69 | 13 | 7.7 | A capstone and two labs; three new diagrams proposed |
| 6. Fluid dynamics | 10 | 74 | 8 | 7.4 | Two labs and a capstone |
| 7. Quantum physics | 8 | 73 | 11 | 9.1 | The highest number per lesson |
| 8. Astrophysics + materials | 16 | 92 | 18 | 5.8 | The two calmest groups; mostly links and conclusions |
| 9. Reasoning + autonomous research | 18 | 94 | 15 | 5.2 | Recent lessons; after 707 C. SA1 has no F160 finding: its one finding is a scientific correction (Issue 706), so it is in this batch for the owner's acceptance only |
| 10. Law discovery | 15 | 91 | 11 | 6.1 | After 707 A and C |
| 11. Benchmarking + Lean | 13 | 81 | 7 | 6.2 | After the two introductions |
| **Total** | **127** | **about 850** | **about 127** | | |

Eleven pull requests in place of fourteen to eighteen. About 95 findings
or about 18 heavy items per batch are an indication, not a limit (the
owner, 2026-12-09): a batch above them is split when its real diff or its
review asks for it;
waves and electromagnetism together (140 findings) were rejected for that
reason. The owner's didactic and visual acceptance stays per course or
path: batches 8, 9 and 11 each carry two acceptances.

## 3. The optimised sequence

| # | Pull request | Level | Verification | Depends on |
|---|---|---|---|---|
| a | PR 701 (second blind run), PR 704 (final pin), PR 705 (test of Issue 702) | 3 | full (done; in CI and review) | — |
| b | 706 part 1: FL6, W6, EM9 | 3 | full | — (running) |
| c | 706 part 2: every remaining item (code and output, claim wording, equations and assumption content) | 3 | full | The owner's decision 1; the routing check |
| d | Issue 707, parts B + C: the selection guard and the six selections; generated boxes, data cards, provenance | 3 | full (shared input) | Decision 7 |
| e | Issue 708 (707 part A + 674): the order per course and path, the header count, the order check, the dependent sentences; the benchmarking and Lean introductions, the law-discovery re-read | 2 or 3 | full (shared input) | Decisions 8 and 9; PR 704 merged |
| f | 675 part 2: supporting pages; CSS for phone and tables; the capstone header | 2 | full (shared input) | After d and e (same files in part) |
| g | D2a + the assessment records | 3 | full | — |
| h | D2b: the planning cycle with the F160 extension and the definition of 1.0 | 3 | full | g; quiet roadmap and requirements |
| i | F160 batches 1 to 11 | 2 | targeted, 11 runs | c, d, e, f, h (the first batch); each batch only its own lessons' items of c |
| j | D3a + D3b | 3 | full | The datasets merged |
| k | The book read + F112 | 2 or 3 | full | i |
| — | Datasets (633, 644, 699, 691) | 2 | targeted, about 2 runs | The bench sessions; before j |

## 4. Comparison

| | Integrated plan (this morning) | Optimised |
|---|---|---|
| Pull requests still to merge | 33 to 38 | **25** (a 3, b, c, d, e, f, g, h, i 11, j, k, datasets 2: 3+1+1+1+1+1+1+1+11+1+1+2). An earlier version of this table said 24, an addition error |
| Full verification runs (Level 3 or shared input), first round | about 14 | **about 12** |
| Targeted verification runs, first round | about 19 to 23 | **about 13** |
| Review rounds, if each pull request needs 1.5 on average | about 50 | **about 36** |

**Estimated saving.** Eight to thirteen pull requests fewer. In the local
verification queue (a full round about 2 h, a targeted round about 1 h,
from this project's logs): about 4 h of full rounds and 6 to 10 h of
targeted rounds on the first round alone, more with repeat rounds; about
15 to 25 h of queue time in all. Each pull request also costs a CI run
(1 to 1.5 h), a finish and publish step, and the owner's approval and
merge; with two to three pull requests a day through the queue, the
calendar saving is about four to six working days. These are estimates.

**What the optimisation costs.** Three pull requests become Level 3 as a
whole that held Level 2 parts (c, d, j): each needs the owner's approval
of the exact head, which they needed for their Level 3 part anyway. The
batches are larger: a review round of a batch may find more, and a second
round is likelier; the limit of section 2 is set to keep that in check.

## 5. Dependencies and parallel work after the optimisation

**The critical path:** b and c (the scientific corrections touch about 39
lessons in every group, so nearly every batch waits for them) → d, e, f in
this order (shared inputs, merged one after another, each rebased on the
last) → h (the formal scope change) → the batches.

**In parallel now, in separate worktrees:**

- 706 part 1 (running) and 706 part 2 (disjoint lessons; starts when the
  routing check and decision 1 are in).
- The two halves of d (guard; generator and card) and the introductions
  of e: written in parallel, merged into their branches before review.
- g (D2a and the records): documents only, no conflict with a lesson.
- The change request of h: text prepared outside the repository until the
  cycle starts.
- The bench sessions.

**Prepared in parallel, merged in sequence:** the eleven batches. A batch
is written in its own worktree as soon as c, d and e have merged (so that
it edits corrected pages and links instead of selections), and reviewed
when the queue is free. Two or three batches can be in preparation at
once.

**Never in parallel:** two heavy local verifications; two pull requests
on the same shared input in review at once; the planning cycle with any
other change of the roadmap or the requirements.

**The register as the progress record.** Every row carries a status
(`proposed`, `accepted`, `planned`, `implemented`, `verified`, `closed`,
`deferred`) and its Issue and pull request. When d, e and f merge, the
rows they solve are closed, and the lesson rows that were instances of
them are closed as "solved centrally" before any batch is planned, so
that no batch corrects them again. A batch's plan is the list of its
rows; its pull request sets them to `implemented`; its review and
verification to `verified`; its merge to `closed`.


## 6. Changes after the owner's answers (2026-12-09)

- The plan is approved. The combined pull request of Issue 706 may be split when its real size or review asks for it; F160's formal scope approval stays apart from the implementation; the owner's acceptance stays per course or path.
- Part A of Issue 707 and the introductions run under Issue 708, so that they can be prepared in a worktree of their own (the scripts allow one worktree per Issue). The owner prefers one source for the order (decision 8, option B): its first session writes the plan only, and the trade-off returns to the owner if the change is disproportionate.
- A central row of the register is marked as solved only after it is checked on the rendered site that the original problem is gone.
