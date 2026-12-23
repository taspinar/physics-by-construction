# Plan: F160 book read A, courses and Lean (Issue #772)

Source: Issue #772; `.agents/plans/725-f160-batches.md` (part 13 and
sections 3 to 5); the work package and the register rows in
`~/Documents/pbc-f160-book-read-2026-12-23/` (outside the repository,
read-only). Repository read at `main` fd9030e6.

Skills: pbc-physics-teaching

Digest (`uv run python -m pbc.skills --digest`, 2026-12-23):
`pbc-physics-teaching` 4f28431d23e183bb5246df28b2a366e22d13c9b52d4a8468b508936be1d2498a.
No figure is redrawn, so `pbc-scientific-visualization` is not selected.

Visual deliverables: none new. A caption or an alternative text changes
where a row asks for it (its facts checked against the drawing code or the
data); the figures stay as they are.

## Scope

- The 90 rows of the batch `BR-A` (86 to correct, 1 deferred to #759, 3
  closed), in the eight physics courses, the Lean lessons, and their
  introductions under `site/introductions/`.
- No `.claim` span, displayed equation, value, table, or executed output
  changes; nothing under `src/` changes. A row that needs one is recorded
  `deferred` with its follow-up Issue.
- Every lesson keeps its archetype and its order; the rows concern
  transitions, pointers, terms, and the closing paragraphs.

## Steps

1. Each finding checked on the current source, in the courses' order
   (records R1 mechanics, R2 thermodynamics and waves, R3 electromagnetism
   and fluids, R4 quantum, astrophysics, materials, and Lean), then
   corrected; the paragraph around it and the hand-over to the neighbouring
   lesson read again after the change.
2. The rows that change a statement about physics or evidence (BR-R1-06,
   R1-07, R1-08, R1-15, R2-10, R3-01, R3-03, R3-04, R3-06, R3-07, R3-16,
   R4-01, R4-10): the source found first and recorded; listed apart for
   the owner.
3. The classes, once over all lessons of the package: the announcing
   sentence of a closing paragraph (R2-13, R3-18, R4-09), the word
   "dossier" (R2-08, R3-10), the origin wording and sentences that explain
   the page or the project (R2-09, R4-06, R4-07, R4-08, R4-19).
4. The register: the 90 rows after the last batch block, sorted by id, each
   with its outcome and this Issue's number; a sentence in the README
   beside it.
5. Evidence: a comparison of the claims, the equations, and the code of the
   cells of every touched lesson with the base.
6. The verification: `./scripts/verify.sh --base`, last, because a
   description, an outcome, and introductions change. If it selects all
   lessons it is stopped and the criterion recorded as pending for CI.
