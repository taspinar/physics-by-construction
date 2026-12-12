# Integrated implementation plan up to PBC 1.0

Plan of 2026-12-09, after the owner's decisions on the F160 assessment.
It replaces part 2 of `pbc-1.0-remaining-scope-2026-12-09.md` where they
differ. The scope freeze stands: every item below corrects or finishes the
existing product.

## 1. The tracks

| Track | Issue | What | Level |
|---|---|---|---|
| T1 Bench and capstones | 699 (PR 701), 667 (PR 704), 691, 633, 644 | The second blind run; the final pin of F151; the loudspeaker (bonus); the datasets with DOI | 3 for the two PRs |
| T2 CI stability | 702 (PR 705) | The small case of the follow-up runs; the known numerical limitation documented (also C12) | 3 |
| T3 Scientific corrections | 706 | Code, executed output, claim wording, equations and assumption content found by the assessment | 2 and 3 |
| T4 Central corrections | 707 | A order and header count; B code selections and the drift guard; C generated texts, data cards, provenance | 2 and 3 |
| T5 Planning cycle | 676 | D2a, then D2b with the F160 extension, the definition of 1.0, F129 retired, the F112 Issue aligned | 3 |
| T6 Layout | 675 | F127 part 2: supporting pages; phone layout and wide tables by CSS first (C7, C8); the capstone header check | 2 (markup: 3) |
| T7 Introductions | 674 | F163 part 2: benchmarking; the law-discovery re-read; a compact Lean introduction (C10) | 2 |
| T8 Lesson corrections | F160 (Issue after the cycle) | The batches per course and path, from the register | 2 |
| T9 Documentation | 676 | D3a with the products split, D3b | 2 and 3 |
| T10 Closing | 151 and the release | F160's book read; F112; MVP leftovers; tag and DOI | — |

## 2. Dependencies that fix the order

1. **T3 before T8 for the same lesson.** A lesson with a 706 item gets its
   scientific correction first, so that the F160 batch edits the corrected
   page and the diff of executed outputs of the batch stays empty. 706
   touches about 30 lessons; the other 97 have no such dependency.
2. **T4-B before T8.** The drift guard exists before F160 adds or changes
   selections (the owner's wish); F160 replaces hundreds of whole listings
   by links and selections.
3. **T4-A before T8 for the sentences that depend on the order**, and
   before T7's introductions state an order.
4. **T4-C before T8 for the agent lessons and the measured labs** (the
   generated box and the data card decide what the lesson's own text must
   still say; the first-observation rule of the labs depends on where the
   card stands).
5. **T6 before the owner's visual acceptance of any T8 group**, and its CSS
   before the batches judge table and equation display (many "scrolls on
   a phone" findings disappear or change with it).
6. **T5 (the formal scope change) before the first T8 batch merges.**
   T3 and T4 do not wait for it: they are features of their own.
7. **T5 needs the roadmap, the requirements and `docs/changes` quiet**;
   T9's D3a needs `docs/products.md` quiet, so after the datasets of T1.
8. **T10's F112 after T8**, since it audits the final text.

## 3. Pull requests, bundled to save verification cycles

A shared input (`src/pbc/authoring`, `site/curriculum.yaml`, templates,
CSS) means a full run in CI. Those are bundled; lesson-only changes use
the targeted tier.

| # | Pull request | Shared input? | Notes |
|---|---|---|---|
| 1 | PR 701, PR 704, PR 705 | — | In review now |
| 2 | 706 part 1: FL6, W6, EM9 | no | EM9's claim: Level 3. Started 2026-12-09 |
| 3 | 707-B: the six selections and the drift guard | **yes** | With an ADR 023 addendum if the guard changes the rule (Level 3) |
| 4 | 707-A: the order per course and path, the header count, the order check, the dependent sentences | **yes** | Curriculum only where the ADRs allow; an addendum only if the owner chooses one source |
| 5 | 707-C: the generator's boxes and commands, the data card, the provenance wording | **yes** | After the owner's decision on the RR5 fixtures |
| 6 | 675 part 2: supporting pages and the CSS for phone and tables | **yes** | The owner's acceptance at three widths; markup remedies only after it |
| 7 | 706 part 2: T1, SA1, M7, M16, M15, M12, AST10, FL8 | no | Level 2 |
| 8 | 706 part 3 and 4: claim wording; equations and assumption content | no | Level 3; one pull request if the review can read it in one piece, else two |
| 9 | 674 part 2: the two introductions and the re-read | no | After PR 704 merges and 707-A fixes the orders |
| 10 | D2a | no | |
| 11 | D2b with the F160 extension (planning cycle) | — | The change request states the extended F160, the definition of 1.0, the routing of this plan |
| 12 | The assessment records into `docs/reviews/f160/` | no | Level 1; can ride with D2a |
| 13 to about 25 | F160 batches, 4 to 10 lessons each, per course and path | no | Targeted tier; diff of executed outputs recorded; the first batch after 3, 4, 5, 6 and 11 |
| then | D3a, D3b | no | D3a after the datasets |
| last | F160 book read; F112; release | | |

Pull requests 3, 4, 5 and 6 are four full runs. Bundling 3 with 5 (both in
`src/pbc/authoring`) would save one, at the price of a larger Level 3
review; recommended only if the drift guard needs no ADR addendum.

## 4. What runs in parallel

One heavy local verification at a time; one writer per worktree.

- **Now:** the reviews of PR 704 and PR 705 (queued); the session of 706
  part 1; the register of all findings (reading only).
- **Next, in parallel worktrees:** the plans of 707 (one planning session,
  reading only until the owner chooses the options); 706 part 2; the
  preparation of the D2b change request (text, no repository change until
  the cycle starts).
- **Bench sessions** run beside everything.
- **Not in parallel:** two pull requests on shared inputs are merged one
  after the other (3, then 4, then 5, then 6), each rebased on the last;
  the planning cycle with any other change of roadmap or requirements;
  F160 batches of the same course.
- **The verification queue** is the bottleneck: reviews are queued in the
  order 704, 705, 706 part 1, then the 707 parts.

## 5. The F160 batches (prepared now, started later)

The register (`register/*.csv`, in preparation) gives every finding an id,
a route and a proposed disposition by the owner's rule: confirmed errors,
concrete didactic improvements, irrelevant code on the page, missing
conclusions and demonstrable display problems are corrected; subjective
preferences without clear added value are rejected; optional extensions
are deferred. The owner sees only: the scientific escalations, the
findings with route `owner`, and the cases with several possible
solutions.

Order of the batches, each course in one or two pull requests:

1. Thermodynamics (12), then mechanics M6 to M17 (12) and M1 to M5 (5,
   small): the foundation, the largest code weight.
2. Waves (9), electromagnetism (9), fluids (10).
3. Quantum (8), astrophysics (10), materials (6).
4. The agent lessons by path: reasoning (10), autonomous research (8),
   law discovery (15), benchmarking (7): after 707-C.
5. Lean (6): after the Lean introduction.

About 14 to 18 pull requests. The owner's didactic and visual acceptance
is per course or path, after its last batch and after pull request 6.

## 6. Risks

- **The usage limit of the account** stopped five readers on 2026-12-09
  for a few hours; reviews use the same limit. Mitigation: reviews of
  time-critical pull requests go first; readers and plans wait.
- **Shared-input pull requests conflict with each other** and with any
  lesson batch that touches a selection: merge order 3, 4, 5, 6, and no
  F160 batch before them.
- **A correction of 706 may move a claim more than its wording** (FL6's
  comparison, EM9's agreement): the session stops and reports the options.
- **The AD3 date (2026-12-15)** is independent of all of this and stays
  first.
