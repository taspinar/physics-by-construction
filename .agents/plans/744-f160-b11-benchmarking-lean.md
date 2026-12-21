# Plan: F160 batch B11, Benchmarking path and Lean (Issue #744)

Source: Issue #744; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B07's short plan `.agents/plans/740-f160-b07-quantum-physics.md` the
nearest precedent); the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-11.md`
(outside the repository, read-only); the 88 rows of
`docs/reviews/f160-register/register.csv` whose `batch` holds `B11` (87
of exactly `B11`, and X715-1 of `B09;B10;B11`); the group files
`docs/reviews/f160/path-benchmarking.md` and `docs/reviews/f160/lean.md` for the
full findings. Repository read at `main` 66f360b (B07 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization

Digests (`uv run python -m pbc.skills --digest`, 2026-12-20):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…. `diagram-design` is not
selected: no conceptual diagram is added (a new diagram is a new executed
figure output, which a batch does not add; rows that ask for one go to
#757).

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn with the same values where a row asks for it (AE2 Figure 1
for BENCH-P1-S5; AE7 Figure 1 for AE7-6.1; L1 Figure 2 for L1-6.1 and
LEAN-G4; L3's legend for L3-6.1; L4 Figure 1 for L4-6.1 and LEAN-G4; L5
Figure 1's legend and caption for L5-6.1; L6's legend for L6-6.1).
Scientific validation: the executed-output diff and the claim and
equation comparison of section 5 of the F160 plan. Accessible fallback:
the `fig-alt` and caption of every redrawn or moved figure, held by the
lesson checks.

## Scope

- Lessons, in path order (slot names of the register): AE1
  `agents-llm/21-defining-scientific-quality`, AE2
  `12-interactive-discovery-benchmarks`, AE3
  `13-agent-versus-non-agent-baselines`, AE4
  `22-independent-scoring-and-sealed-evaluation`, AE5
  `23-robustness-and-statistical-uncertainty`, AE6
  `24-failure-analysis-and-reviewer-evaluation`, AE7
  `28-scientific-agent-testbench`; L1 to L6 `lean/01` to `lean/06`; the
  path-wide rows BENCH-P1-G2 to G7, BENCH-P1-S5, BENCH-P2-G2 and LEAN-G4
  to G11. The Benchmarking path and the Lean strand have no introduction of
  their own under `site/introductions/` that this batch holds; the lesson
  openings are checked (criterion 5).
- Archetypes: AI agent or evaluation (AE1 to AE6), engineering design or
  capstone (AE7); formal proof (L1 to L6, L4 with its exercises, L6 with
  an agent's proposal). Each lesson keeps its own journey.
- X715-1: the "recorded run" wording of this batch's own agent lessons
  (AE1 to AE7) where it names a model session; the row itself is closed by
  the supervisor after B09, B10 and B11 have merged and is not changed
  here.
- Rows that may touch scientific content (checked per row; deferred when
  they would change a claim span, an equation, a value, a table, or an
  output): BENCH-P1-G2 (a display name produced by code, recorded in
  tables), BENCH-P2-G2 and AE4-N2, AE5-N1, AE6-2.1, AE6-N1 to N3, AE7-N1
  (labels and captions produced by code: a table label or caption is an
  executed output, criterion 3), AE7-9.2 (front matter, `--base`), L1-5.2
  and L3-N2 (a Lean doc comment or module doc: the proof file is a source
  the build checks), L3-3.1, L3-8.1, L3-N1, L4-7.1, L4-8.2, AE5-4.1,
  AE5-7.1 (wording of a published statement, prose only, never a claim
  span), L4-8.1 (a goal state and an error message, marked not verified).

## Rules kept

- No `.claim` span, equation, value, table, or executed number changes. A
  row that would need one is recorded `deferred` with its reason and the
  follow-up Issue the owner named on 2026-12-17 (#747 slot title, #748
  number format or wide recorded table, #757 new diagram or figure, #758
  measured-data redraw, #759 derivation step or moving claim, #761 new
  exercise or optional content), otherwise listed in the handoff note
  under Open questions.
- Drawing functions are linked with `source_link(..., figure=True)` under
  their figure after each is read; a calculation the figure's reading
  depends on is shown as a selection or stated in the prose.
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the table formatting; a selection names
  or includes the lines that define the names it uses (BENCH-P1-G4).
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.
- A docstring shown by a shortened listing (`lines=` without
  `interface=True`) holds no ``name`` (text) form that is not a unit.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the
   thirteen experiments run with their results directory.
2. A, prose: openings (AE2-1.1, AE2-9.1, AE3-9.1, L2-1.1, LEAN-G7,
   LEAN-G11, L4-9.1), conclusions (BENCH-P1-G7, AE1-7.1, AE2-7.2,
   AE3-7.1, AE6-7.2, AE7-7.3), wording and scope (AE1-2.1, AE1-4.1,
   AE4-2.1, AE5-2.1, AE5-4.1, AE5-7.1, AE5-7.2, AE5-9.1, AE6-9.1, AE7-2.1,
   AE7-2.2, AE7-7.1, AE7-7.2, AE7-9.1, BENCH-P1-G6, L1-8.1, L1-9.1,
   L1-9.2, L2-9.1, L3-3.1, L3-8.1, L3-9.1, L3-N1, L4-7.1, L4-8.2, L4-9.2,
   L6-7.2, L6-8.1, L6-9.1, L6-10.1), cross-links from the physics lessons
   (LEAN-G6), X715-1 in AE1 to AE7.
3. B, code display: drawing listings replaced by Figure source links
   (LEAN-G10, AE2-5.2); run listings as exact selections (LEAN-G9,
   L1-5.1, AE2-5.1, AE3-5.1); selections that use undefined names
   (BENCH-P1-G4, AE1-5.1); cells that print a fixed sentence and wrong
   docstrings (LEAN-G8); the `\qquad`-joined displays as equation pairs
   and a broken chain (L1-10.1, L2-10.1, L6-10.2); the purposeless blocks
   (AE6-5.1, AE7-5.1, L6-5.1); transcripts behind disclosures (AE2-7.1,
   AE2-10.1); labels produced by code (BENCH-P1-G2, BENCH-P2-G2, AE4-N2,
   AE5-N1, AE6-2.1, AE6-N1 to N3, AE7-N1), each checked against the
   recorded tables first.
4. C, order: AE6-7.1 (the pieces and the question before the transcript),
   L4-7.2 (the statements before the worked example), AE6-6.1 (figure or
   table), BENCH-P1-G5 (the Figure source link after its figure).
5. D, figures: the redraws named above, same values; or deferred with the
   reason.
6. Introductions of the thirteen lessons (criterion 5).
7. Evidence (F160 plan section 5); the batch's own rows of the register
   with `issue` 744; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` if a header field
   changes, AE7-9.2).
8. The acceptance package of the Benchmarking path and the Lean groups,
   each on its own, on the CI artifact of the pull request.
