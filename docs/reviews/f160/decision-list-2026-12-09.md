# F160 assessment: the remaining decisions

Compact list of 2026-12-09. Of the 37 findings with disposition
`escalate`, 20 are settled by decisions the owner has already taken
(section 1). Ten real choices remain (section 2), with the finding ids,
the alternatives, the consequences and a recommendation. Section 3 holds
small housekeeping points with a proposed default.

## 1. Settled by decisions already taken (no action needed)

| Principle (the owner, 2026-12-09) | Findings it settles | What happens |
|---|---|---|
| Agent recordings not produced through a provider API are authored examples, with their origin stated; never evidence of independent model behaviour; the generated boxes follow | SA5-7.1, SA5-N1, RR5-7.1, RR5-N1, LAWDISC-P3-G9 | Issue 707 part C: one rule in the generator, from each fixture's own record; the lesson sentences reworded. No model call |
| Clarifications of registered results are allowed when the registration, the original criteria, the numbers and the meaning stay; criteria registered beforehand are kept apart from interpretations afterwards; no new criteria or tolerances | RR8-2.1, RR8-7.1, MD10-7.1, MD10-7.2, SA9-7.3, AE7-7.1, AE7-7.2, FL10-7.1 | Clarifying sentences only, each checked against the registration's digest or pin first. FL10: the tolerance is named as chosen after the runs; the Requirements are not amended |
| A compact introduction page for the Lean lessons | LEAN-G5 | Issue 674, with the benchmarking introduction |
| The six selections restored and a durable guard against drift | WAVES-G13 | Issue 707 part B. Only the technical form remains: decision 7 below |
| Phone layout and wide tables: CSS first, markup afterwards under the risk procedure | FL8-10.1 | Issue 675; the table is split in code only if the CSS does not suffice |
| No new scientific content inside the corrections (scope freeze) | L3-3.1 | The prose, the description and the doc comments are reworded to what the theorem states; no new theorem |
| The three unchecked findings are checked first | FL3-7.3 (also MAT3-2.1, RR4-7.3) | Check running; routed by its verdict |
| The order per course and path is decided centrally | THERMO-G1 and the order rows of the other groups | Issue 707 part A; only the one-source question remains: decision 8 below |

## 2. The remaining choices

### Decision 1. Where a page promises a computation it does not make: compute it, or narrow the wording

A general rule is proposed, with one exception.

**Proposed rule:** where the correct computation already exists in the
code base and the conclusion of the lesson does not change, the page
computes what it says (code and executed output change; Issue 706). Where
the computation does not exist, or would change a conclusion, the wording
is narrowed to what is shown.

| Finding | Compute (consequence) | Narrow the wording | Recommendation |
|---|---|---|---|
| EM9-7.1 | The column uses the existing `expected_power`: its values, the inline gap (0.071 → 0.002 dB) and the claim's wording change. Level 3 | Rename the column "coherent term" and say the gap is the floor term: labels and prose; the claim still reworded. Level 3 | **Compute**: the caption promised the exact expectation and the function exists |
| M12-7.1 | Measure the width on A²Ω², as the text defines it: Q's difference falls from 2.7 % to 0.5 %; an output and the claim's number change. Level 3 | Keep the code; the claim attributes the difference to definition and sampling. Level 3 | **Compute** |
| AST10-6.1, AST10-N1 | Compute the momentum change for all 191 observers of the figure (largest 3.6e-15): the line is computed, the claim's scope becomes true. Code and figure | Narrow the claim's scope to the six observers computed. Level 3 | **Compute** |
| M10-7.1 | Add the normal-mode check to the cell (it exists in a unit test): a new executed output for an existing, true claim | Reword the prose and the claim's evidence to the comparison the cell makes. Level 3 | **Compute**: the claim's evidence belongs on the page |
| T1-8.1 | Draw the doubled walks from other seeds: the ratio becomes 4.14 ± 0.08 with a real standard error; one table changes | Drop the error column and say the ratio is exactly four by scaling | **Compute** (other seeds): it keeps the exercise's point |
| D1-7.1 | Print the fitted strength with more digits (a format) | Change the sentence | **Format** |
| **Exception:** M16-7.1, M16-5.2 | Repair the derivative in the fit helper: the warning disappears, the covariance changes; the same helper serves MD2 | Explain in prose that the warning reflects the correlation with the coalescence time, and keep the profile interval, which holds | **Narrow the wording**: the helper is shared, and the page's numbers are right |

### Decision 2. EM9-N1: for which arrays does the capstone's criterion hold?

The lesson tests its null criterion on one realised array, which passes
(−31.4 dB against −30 dB). The check's own estimate, not a build result:
with 6 bits about one array in four has an update above the limit.

- **A. State the scope** (recommended): the decision says "in this
  realised array" (the claim already does), and Limits says the pass is
  shown for one realisation and that another may not pass. Prose only. No
  number that the build does not compute goes on the page.
- **B. Evaluate the criterion over many realisations**: a new run and a
  new result, which may change the capstone's decision (6 bits). New
  scientific content: separately scoped, after 1.0.

### Decision 3. Exercises whose answer already stands on the page (Q8-8.1, MD7-8.1)

- **A.** Reword the exercise to a question the existing runs answer but
  the page does not state (recommended; no new code).
- **B.** Move the answer out of the worked examples (weakens the lesson).
- **C.** Write a new exercise with new code (new content: not now).
- Where A is not possible for an exercise, it is dropped and the record
  says so.

### Decision 4. Three figures

| Finding | Alternatives | Recommendation |
|---|---|---|
| AST1-6.1 | Redraw in the current figure style with changed axis limits (the data are the same; an earlier style round refused changed limits under its "same values" gate), or leave it | **Redraw**: limits are presentation; the before and after are recorded |
| L4-6.1 | Redraw Figure 1, or remove it (it shows nothing the output does not) and adjust the preview | **Remove** |
| AE6-6.1 | The figure duplicates a table: keep both, cut the figure, or reduce the table to the rows the text reads | **Reduce the table** |

### Decision 5. Three choices of content the author must make

| Finding | Alternatives | Recommendation |
|---|---|---|
| Q6-3.1 | The strict definition of decoherence (entanglement with something unobserved) or the broad one (loss of coherence, of which that is one mechanism). The lesson uses both | **The broad one**: the lesson's own master equation and its exercise with classical phase kicks cannot tell the mechanisms apart |
| AST5-9.1 | Name what the lesson uses from special relativity, or drop the prerequisite (a front-matter change: the `--base` tier) | **Drop it**, unless the batch finds a real use |
| RESEARCH-P2-G2 | The atlas concept "Paper reproduction" hangs on RR5, which reproduces no paper: detach it, rename it, or leave it | **Detach it** (`site/atlas.yaml`, with the central pull request of the order) |

### Decision 6. L1-5.1: reverse a choice of the code-presentation pilot?

In L1 the earlier pilot decided to show four table functions; the reader
proposes linking them, as everywhere else.

- **A. Keep the pilot's decision** (recommended): it was the owner's
  decision on that lesson; the finding is rejected.
- **B.** Apply the general rule here too.

### Decision 7. The technical form of the guard against drifting selections (Issue 707 part B)

- **A. A recorded digest per selection** (recommended): the build stores
  a hash of the selected text beside each `lines=` selection and fails
  when the selected text changes; the author confirms or moves the range.
  Small; no new display form; an addendum to ADR 023 decision 7 (Level 3)
  states the added check.
- **B. Selections anchored by content** (a marker or a pattern instead of
  line numbers): robust against moves, but a new display form, markers in
  the source files, and 34 selections to rewrite. Larger.

### Decision 8. One source for the lesson order, or two with a check (Issue 707 part A)

The architecture keeps two orders on purpose (ADR 008 decision 2, ADR 013
decision 8): the pager follows the strand order and `order`; the course
and path views follow the curriculum; "every address, identifier, strand,
and order stays as it is".

- **A. Two sources, aligned and checked** (recommended): the curriculum is
  brought to the didactic order per course and path; a check fails when a
  course's curriculum order and the strand order of its lessons disagree;
  the path page keeps saying what Previous and Next mean. Inside the
  decisions; no addendum.
- **B. One source**: the pager inside a course is taken from the
  curriculum. Removes the duplication, but changes what Previous and Next
  follow: an addendum to both ADRs (Level 3) and a larger change of
  `pbc.authoring.path` and its tests.
- With A the duplication remains but cannot drift. Path lessons that live
  in subject strands keep a pager that leaves the path, as designed; the
  path page and the header state the path position.

### Decision 9. The order of two paths where an extension is a prerequisite

D1 is an extension after the law-discovery path, yet MD1, MD5, MD7 and
MD9 require it; AI6 is an extension after the reasoning path, yet SA8
requires it and calls it "the previous lesson".

- **A.** Keep the extensions after the path and remove the dependence from
  the path lessons' prerequisites and prose (recommended where the lesson
  can stand without it; the plan of 707 part A lists each case).
- **B.** Move D1 and AI6 into their paths (the curriculum changes; the
  introductions change; the counts change).
- The plan of part A returns with the evidence per lesson; this decision
  can wait for it.

### Decision 10. After the check: FL3-7.3, MAT3-2.1, RR4-7.3

No decision now. They are routed by the check's verdict under the rules
above, and return only if the verdict needs a choice.

## 3. Housekeeping, with a proposed default

| Point | Proposed default |
|---|---|
| T8's rendering defect ("$D = $") and W6's empty figure, both visible today | W6 is in Issue 706 part 1. T8 is a one-character prose fix: it rides with the first F160 batch (thermodynamics), not a pull request of its own |
| The assessment records into `docs/reviews/f160/` | With D2a, in one pull request |
| The platform named in the report of the second blind run | Yes, with the sentence on unidentifiable candidates, as decided for Issue 702 |
| The API key in the keychain | The owner revokes it; nothing in the repository depends on it |
| Dependabot pull request 700 | Left until the bench work is merged, then reviewed as an ordinary Level 3 dependency change |
| The addendum to ADR 020 from D1 | Its acceptance is recorded with D2a's status words |
| The loudspeaker measurement | Bonus; the owner names a moment before 2026-12-15 or drops it |
