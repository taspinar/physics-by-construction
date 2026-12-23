# Plan: F160 book read, part B, the method paths (Issue #773)

Source: Issue #773; part 13 of `.agents/plans/725-f160-batches.md`
(sections 3 to 5); the work package
`~/Documents/pbc-f160-book-read-2026-12-23/package-BR-B.md` and its
`register-rows-BR-B.csv` (outside the repository, read-only): 43 rows, 40
to correct and 3 closed. Repository read at `main` fd9030e6.

Skills: pbc-physics-teaching, pbc-scientific-visualization, diagram-design@550fd66

`pbc-physics-teaching` for the prose; the other two only for the one
redrawn figure, the investigation roles of RR5 (BR-R6-01), a conceptual
diagram.

Visual deliverables: revised lesson pages (existing template); one
existing conceptual diagram with one changed box label, no new figure.
Scientific validation: the executed-output, claim, and equation comparison
of section 5 of the F160 plan. Accessible fallback: the diagram's
`fig-alt`, changed with it.

## Scope

- Lessons of the Reasoning, Law-discovery, Autonomous-research, and
  Benchmarking paths and their extensions, only where a row names them or
  the sweep of a row's class finds a further case.
- Introductions: `reasoning`, `law-discovery`, `autonomous-research`, and,
  for the repeated formulas of BR-R6-20 and R6-21, the physics courses.
- The register: the 43 rows after the last batch block, the README's
  sentence, and the `status_note` of X715-1.
- Archetypes: AI agent or evaluation; measured or simulated instrument;
  product capstone. No lesson's order, question, or code display changes.

## Rules kept

- No `.claim` span, displayed equation, value, table, or executed output
  changes; a row that needs one is `deferred` with its follow-up Issue.
- Each finding is checked on the current source first; one that proves
  wrong is `closed` with the reason.
- The origin category of each run is taken from `site/agent-origins.yaml`.

## Steps

1. Baseline: `git archive` of fd9030e6 in the scratchpad.
2. Origin wording: BR-R5-02, 03, 06, 07, 08, 16; BR-R6-01, 02, 04 to 08,
   11, 13, 15, 16. For BR-R5-03 one common sentence, checked against the
   `limits` of each page's own fixture.
3. Pointers and transitions: BR-R5-01, 05, 09 to 15, 17 to 19, 21, 22;
   BR-R6-09, 10, 12, 14, 17.
4. The period factor of D4: BR-R5-04 with R5-20.
5. The repeated formulas of the introductions: BR-R6-20, 21.
6. The diagram of RR5 (BR-R6-01), with before-and-after images outside the
   repository.
7. Sweep of each class over the package's lessons; reading of each changed
   paragraph and its neighbours.
8. Register, README, X715-1; the comparison; `./scripts/verify.sh --base`
   last (stopped, and recorded as `pr_ci` pending, if it selects all
   lessons).

The rows that change a statement about physics or evidence (BR-R5-03,
R5-04, R6-08) are listed apart with their source in the summary.
