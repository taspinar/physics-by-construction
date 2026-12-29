# Plan: F180, the PBC 1.0 release (Issue #816)

Source: the F180 block of `docs/roadmap.md`, requirements decision 45 (b), and
question 7. By the owner's decision of 2026-12-27, F112 (#151), #806, and F180
land in one pull request (#807). The three Issues stay separate, and one
screen-reader pass counts for F112 and F180.

**Level 3.** Triggers:

- `docs/roadmap.md`, `docs/PROJECT_REQUIREMENTS.md`, and ADR 012 are protected
  paths (#806, and the notes on F112 and question 7).
- `CITATION.cff` is Level 3 by the roadmap's block. The path is not in
  `.agents/policies/guardrails.conf`, so the scripts will not raise it.
- A DOI or a version in `CITATION.cff` needs changed assertions in
  `tests/integration/test_identity.py`, which today forbid both.

Skills: none (a release and an audit record; no page, figure, or diagram is produced)
Skills: none (no lesson's teaching is changed)

## Steps

| # | Step | Who | State |
|---|---|---|---|
| 1 | "PBC 1.0 (F180)" in `docs/release-readiness.md`: the criteria and products with their evidence | agent | done; closed on 2026-12-30, after the release |
| 2 | The checklist `docs/reviews/f112/screen-reader-checklist.md`, for both features | agent | done |
| 3 | The release note `docs/releases/1.0.md` | agent | done; published with the tag |
| 4 | The DOI policy | owner | decided 2026-12-28 ([comment](https://github.com/taspinar/physics-by-construction/issues/816#issuecomment-8123720849)): one Zenodo record per numbered release, made by hand, its DOI reserved first |
| 5 | `CITATION.cff` and what follows from it (below) | agent, after 4 | done 2026-12-28 with 10.5281/zenodo.25709326. `date-released` is left out: the day of the tag is not known in the commit it tags |
| 6 | #806 and the planning notes (below) | owner approves with `finish-planning.sh --amend` | done 2026-12-28, by route A |
| 7 | The scripted accessibility audit (below) | agent | run on 2026-12-28 on the 150 pages of 8d9aa0d3 ([record](../../docs/reviews/f180/accessibility.md)): four failures, corrected the same day; run again on the 150 pages of the site CI built for 50667dd9: none left. Pages that change after it are audited apart |
| 8 | The screen-reader pass | a person | done 2026-12-28 by the owner, on the home page and one lesson |
| 9 | The full verification, the review, the approval of the exact commit | supervisor, owner | done on c798353d: the full verification passed, review 02 has no findings, the owner approved on 2026-12-29 |
| 10 | Merge, the CI run of the release commit, the tag, the GitHub release | owner | done: merged as cfe62c91, run 52393426823 passed at its first attempt, `v1.0.0` and 10.5281/zenodo.25709326 are published |

## Order

1. Merge #815 and #812 first. #815 changes many lesson pages, which the
   screen-reader pass should hear in their final form. It also repairs #723: an
   amendment followed by an ADR change in the same squash merge leaves the
   planning approval stale, and step 6 is such a case.
2. Bring this branch up to date with `main`. `--amend` refuses a branch that
   lacks the latest `main`.
3. Steps 4 to 8, then 9 and 10.

**The record cannot hold its own run.** Criterion 5 is shown on the run of the
release commit, which starts after the merge. `docs/release-readiness.md`
therefore keeps that criterion `pending` in the release commit. The run goes
into the GitHub release note and a comment on #816, and the criterion's gate in
the completion record is `post_merge`. The pull request does not close #816.

## What a DOI in `CITATION.cff` touches

| File | Now | Change |
|---|---|---|
| `CITATION.cff` | no `doi`, no `version` | `version`, `date-released`, and with a DOI `doi` |
| `tests/integration/test_identity.py` | asserts that `doi` and `version` are absent (lines 59 to 65) | asserts the policy: Level 3, a changed assertion |
| `site/about.qmd`, "How to cite" | "It has no DOI: none exists until the project has a release policy" | the policy in one sentence |
| `site/educators.qmd`, "Cite" | "The project has no DOI." | the same |
| `docs/authoring.md` (line 2942) | "has no DOI until a release" | the policy |
| `docs/architecture.md` (lines 292, 2565, 2597) | "no DOI" | the policy |
| `docs/PROJECT_REQUIREMENTS.md`, question 7 | open | a dated note of the owner's decision |

The two pages are two sentences, but they are site pages, and the F180 block
says that no page is produced. The owner should know this when choosing.

## The scripted accessibility audit

CI already checks every page of the site on every run on `main`. On a pull
request it checks the pages that changed and takes the others from the base.

| Check | Where |
|---|---|
| axe-core, the rules tagged WCAG 2.0 and 2.1 A and AA, at 1280 and 320 px | `check_accessibility` in `tests/support/site_checks.py` |
| The same rules after use of the atlas, the widgets, the comparator, the clip viewer, the progress control, and the recommendations | their files in `tests/e2e/` |
| One skip link, first in the tab order, which moves the focus; a visible focus ring on every navigation entry; the phone menu by keyboard | `check_keyboard_navigation`, `tests/e2e/test_header.py` |
| The atlas, comparator, and clip viewer by keyboard alone | `tests/e2e/test_atlas.py`, `tests/e2e/test_comparator.py`, `tests/e2e/test_clip_viewer.py` |
| No page wider than the screen at 320, 768, and 1280 px | `check_no_horizontal_scroll` |
| Text, images, and equations present without JavaScript | `check_readable_without_javascript` |
| An alternative text and dimensions on every image | `check_images` |
| No movement when the reader asks for reduced motion | the tests of the atlas, the widgets, the comparator, and the clip viewer |

Not covered by them, and done by script. One hand-run tool,
`tools/audit/accessibility.py`, on the site CI built for the audited commit,
never a new gate:

1. **Keyboard on whole pages** (WCAG 2.1.1, 2.1.2, 2.4.7): Tab through all 150
   pages at 1280 and 320 px. Every focusable control is reached, visible, and
   ringed, and there is no trap. The MVP audit did this for nine pages.
2. **Structure** (1.3.1, 2.4.6): one heading of level 1, no level skipped, the
   landmarks named apart, header cells in every table, a caption on every
   figure.
3. **Closed content**: axe again with every `details` element open.
   `check_accessibility` scans the page as it loads.
4. **axe's "needs review" results**: list them by rule, for a person to judge.
   Today only violations are read.
5. **Text spacing** (1.4.12) and **200 % text** (1.4.4): nothing cut or
   overlapping.
6. **Equations**: every formula has its MathML and its TeX annotation; list the
   longest, as candidates for the listener.

What stays for a person: whether the spoken page makes sense. That is the
checklist.

## #806: the exact edits

For the owner's planning amendment, applied by route A on 2026-12-28.

**`finish-planning.sh --amend` does not accept the edits as #806 words them.**
In the requirements and the roadmap it allows only new paragraphs that start
with "*Note of the owner's decision of YYYY-MM-DD (<URL of a comment>).*"; a
changed line needs a full change cycle. ADR 012 may be edited. So there are two
routes, and the first is recommended.

**Route A, notes (recommended).** The old sentence stays, and the note after it
replaces the number. This meets #806 if the owner accepts a superseded sentence
as the "historical record" of its last criterion. The note must cite a comment.
The decision of 2026-12-26 stands in the text of #804; its confirmation is
[a comment there](https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876) of 2026-12-28, posted on the owner's behalf with their
agreement. `<URL>` is that comment and `<date>` is 2026-12-26.

| File | Insert, with a blank line before and after | Text |
|---|---|---|
| `docs/PROJECT_REQUIREMENTS.md` | after line 52, indented by two spaces | the note |
| `docs/PROJECT_REQUIREMENTS.md` | after line 1183, indented by two spaces | the note |
| `docs/PROJECT_REQUIREMENTS.md` | after line 1596, indented by four spaces | the note |
| `docs/roadmap.md` | after line 44, indented by two spaces | the note |

The note: `*Note of the owner's decision of <date> (<URL>).* The limit of the
CI job code is 90 minutes since 2026-12-26 (Issue #804), no longer 60.`

**Route B, replacement, through a change cycle.**

| File and lines | Old | New |
|---|---|---|
| `docs/PROJECT_REQUIREMENTS.md`, 50 to 51 | "`code` 60 minutes (Issue #695, 2026-12-07)" | "`code` 90 minutes (Issue #804, 2026-12-26)" |
| `docs/PROJECT_REQUIREMENTS.md`, 1181 to 1182 | "the `code` timeout of 60 minutes (2026-12-07, Issue #695)" | "the `code` timeout of 90 minutes (2026-12-26, Issue #804)" |
| `docs/PROJECT_REQUIREMENTS.md`, 1595 to 1596 | "the `code` timeout of 60 minutes (2026-12-07, Issue #695)" | "the `code` timeout of 90 minutes (2026-12-26, Issue #804)" |
| `docs/roadmap.md`, 43 to 44 | "the `code` job 60 minutes (Issue #695, 2026-12-07)" | "the `code` job 90 minutes (Issue #804, 2026-12-26)" |

**In both routes:**

| File and lines | Old | New |
|---|---|---|
| `docs/decisions/012-parallel-verification-jobs-behind-one-required-check.md`, 15 to 16 | "and `code` (the owner's decision of 2026-12-07, Issue #695)." | "and `code` (the owner's decision of 2026-12-26, Issue #804)." |
| `docs/PROJECT_REQUIREMENTS.md`, 2777 to 2780 | "(127 lessons, `build` 150 minutes, `code` 60 minutes)" | unchanged: part (d) of decision 45 lists what that change amended on 2026-12-12, so it is a historical record |

The line numbers are those of b62e25b8. No other passage of the two planning
documents names the 60 minutes of `code`.

**Notes to approve in the same amendment**, once each is true: the note on F112
in `.agents/handoffs/151.md`, and one under question 7 with the DOI policy.
