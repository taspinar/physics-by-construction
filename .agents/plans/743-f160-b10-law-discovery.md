# Plan: F160 batch B10, Law-discovery path (Issue #743)

Source: Issue #743; the plan of F160, `.agents/plans/725-f160-batches.md`
(sections 3 to 5 and 7; B01's short plan in its section 6 is the model,
B07's short plan `.agents/plans/740-f160-b07-quantum-physics.md` the
nearest precedent); the work package `~/Documents/pbc-f160-batches-2026-12-12/batch-10.md`
(outside the repository, read-only); the 97 rows of
`docs/reviews/f160-register/register.csv` whose `batch` is exactly `B10`
and the share of X715-1 (`B09;B10;B11`) for this batch's agent lessons; the
group file `docs/reviews/f160/path-law-discovery.md` for the full findings.
Repository read at `main` 66f360b (B07 merged).

Skills: pbc-physics-teaching, pbc-scientific-visualization

Digests (`uv run python -m pbc.skills --digest`, 2026-12-20):
`pbc-physics-teaching` 4f28431d23e1… (as revised by #726),
`pbc-scientific-visualization` a70b501696ad…. `diagram-design` is not
selected: no conceptual diagram is added (a new diagram is a new executed
figure output, which a batch does not add; #757 holds new figures).

Visual deliverables: revised lesson pages (existing template); scientific
figures redrawn in the figure language (`figure_style`, `figsize`,
`FIGURE_COLOURS`, `finish`) with the same values where a row asks for it
(LAWDISC-P1-S5 MD1 Figure 1, LAWDISC-P2-S5 / MD9-6.1 MD9 Figure 1, MD8-6.1,
MD5-6.1, MD5-6.2, MD10-6.1). Scientific validation: the executed-output
diff and the claim and equation comparison of section 5 of the F160 plan.
Accessible fallback: the `fig-alt` and caption of every redrawn figure,
held by the lesson checks.

## Scope

- Lessons, in path order: MD8 `agents-llm/04-an-experimental-design-agent`,
  D1 `05-discovering-a-force-law`, MD1 `06-prior-knowledge-in-discovery`,
  D3 `07-a-modified-force-law`, MD3 `08-symbolic-regression`, MD4
  `09-discovering-differential-equations`, NT
  `10-equations-from-noisy-trajectories`, MD7
  `11-discovering-conservation-laws`, D4 `14-discovering-gravity`, D5
  `15-unknown-physical-worlds`, MD5 `18-discovery-under-noise`, MD6
  `19-hidden-variables`, MD9 `20-generalisation-to-unseen-systems`, MD10
  `27-system-discovery-lab`, MD2
  `mechanics/12-inverse-physics-parameter-discovery`; the path
  introduction `site/introductions/law-discovery.yaml` (criterion 5); the
  19 path-wide rows (LAWDISC-*).
- Archetypes: AI agent or evaluation (MD8, D1, MD1, D3, MD7, D4, D5, MD5,
  MD6, MD9: the kind of evidence stated at once); model or method (MD3,
  MD4, NT, MD2: a method with its checks); engineering design or capstone
  (MD10: the brief with its success criteria). Each lesson keeps its own
  journey.
- Necessary rows: MD8-5.1, MD8-7.1, MD1-7.1, MD1-8.1, D3-7.1, MD4-9.1,
  D4-1.1, D5-4.1, MD5-6.1, MD6-9.1, MD10-2.1, MD10-5.1.
- Rows that may touch scientific content (checked per row; deferred when
  they would change a claim span, an equation, a value, a table, or an
  output): docstrings of the source (MD4-4.2, MD8-5.1: source text, no
  output), the step-response equation of MD2-4.1 and the shock-time
  formula of MD7-4.1 (added equations: in words where the row allows,
  else #759), slot titles (LAWDISC-P1-S6: #747), the atlas sentence
  (LAWDISC-P3-G7, `site/atlas.yaml`), table changes (LAWDISC-P3-G10,
  MD5-10.1, MD7-10.1: an executed output, kept byte-identical or deferred
  to #748), the exercise replacements (class E).
- X715-1: the grep of #715 (`recorded run|session|trial`) over this
  batch's agent lessons; the lessons it changed are listed in the pull
  request; the row itself is not changed (the supervisor closes it).

## Rules kept

- No `.claim` span, equation, value, table, or executed number changes.
  A row that would need one is recorded `deferred` with its reason and
  the follow-up Issue the Issue names (#747, #748, #757, #758, #759,
  #761), or listed in the handoff note under Open questions.
- Drawing functions are linked with `source_link(..., figure=True)` after
  each is read: a calculation the figure's reading depends on is shown as
  a selection or stated in the prose (MD2's chi-square floor, MD7's
  relative loss and shock time).
- Experiment listings become exact selections (with `digest`) of the
  computing lines, ending before the `experiment.table(` call; pure
  formatting functions become Source links.
- A redrawn figure keeps its data and values; only style, size, layout,
  labels, and legend change.
- A row is `implemented` only when its whole action is on the page.

## Steps by class

1. Baseline: `git archive` of the base commit in the scratchpad; the 15
   experiments run with their results directory.
2. A, prose: the openings and evidence kind (LAWDISC-P1-G2, P2-G1, P3-G5,
   MD8-1.1, MD6-1.1, MD9-1.1), the conclusions in place of the stock
   "Run the agent yourself" (LAWDISC-P2-G2, P3-G4, MD8-7.2, D1-7.2,
   D3-7.2, MD6-7.3, MD7-7.1, MD9-7.1, MD1-7.3), the internal wording
   (LAWDISC-P3-G6, MD8-2.1, MD1-2.1, MD2-2.1), the corrections of wording
   (MD8-7.1, MD1-7.1, MD1-7.2, MD1-8.1, D3-7.1, MD4-9.1, NT-4.1, NT-7.2,
   D4-1.1, D4-N1, D5-4.1, MD5-7.1, MD5-7.2, MD6-7.1, MD9-2.1, MD10-2.1,
   MD10-2.2, MD10-7.2, MD2-N1), the cross-references (MD8-9.1, MD10-9.1,
   MD9-8.1), the atlas sentence (LAWDISC-P3-G7).
3. B, code: drawing listings replaced by Figure source links
   (LAWDISC-P1-G5, P2-G4, P3-G2 and the lesson rows x-5.x); run listings
   as exact selections (LAWDISC-P1-G3, P3-G1, MD3-5.1, MD5-5.1, MD6-5.2,
   MD7-5.x, MD9-5.2); the one-line `run()` selections (LAWDISC-P1-G4,
   P3-G3); the equation layouts (MD1-4.1, MD4-4.1); the docstrings
   (MD8-5.1, MD4-4.2); MD6-9.1, MD10-5.1, MD10-5.2, MD10-8.1, MD7-10.1.
4. C, order: the conclusions out of Limits (LAWDISC-P1-G6, NT-7.1); MD1's
   transcripts (MD1-10.1); MD5's figure before the table (MD5-10.1);
   MD10's success criteria in the brief (MD10-7.1); existing sections
   moved with their text unchanged.
5. D, figures: MD1 Figure 1, MD8 Figure 1, MD9 Figure 1, MD5 Figures 1 and
   2, MD10 Figure 2, redrawn at figure-language sizes with the same values
   where a redraw is possible; otherwise deferred (#757 or #758) with the
   reason.
6. Introductions of the 15 lessons and `site/introductions/law-discovery.yaml`.
7. Evidence (F160 plan section 5); the batch's rows of the register with
   `issue` 743; the branch brought up to the current `main`;
   `./scripts/verify.sh --targeted` last (`--base` only if a header field
   changes).
8. The acceptance package of the Law-discovery path group, on the CI
   artifact of the pull request.
