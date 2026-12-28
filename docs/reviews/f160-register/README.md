# The tracked register of F160

[register.csv](register.csv) is the working register of F160 (Issue #725):
one row per finding of the assessment of 2026-12-09, kept up to date by the
pull requests of F160. Part 1 of the Issue's plan,
`.agents/plans/725-f160-batches.md` (section 3), created it on 2026-12-14
from the working register outside the repository, as it stood on
2026-12-12. The copy in `docs/reviews/f160/register/` stays the record of
2026-12-11 and is not updated; its [README](../f160/register/README.md)
explains the columns and the status words. The status words are the same
here; this register adds one column, `batch`, described below.

**What part 1 changed against that working register.**

- The column `batch` was added (B01 to B11; the batches and their lessons
  are in the plan, section 2). It is set for the 883 rows with route `F160`
  and disposition `correct`: the 882 rows of the eleven work packages of
  2026-12-12, and W8-10.1, given to B04 by the owner (below). It is empty
  for every other row. X715-1 reads `B09;B10;B11`: each of the
  three batches rewords its own agent lessons. Rows are sorted by batch,
  then by `id`, so each batch's rows form one block.
- The 111 central rows of Issues #707 and #708 (routes `707-A`, `707-B`,
  `707-C`, `674`) were `verified` with their merged pull requests, #711 and
  #713; they are `closed`.
- The 83 rows of route `675` were checked against the site built from
  `main` at 69747ac (CI run 49120570252), at 375 and 1280 CSS px. 41 are
  `closed` with pull request #718 as solved centrally (wide tables,
  captions, numbers, display equations). 26 are routed to #720 (the
  opening on a phone, and two figure rows). 14 are routed to #719 (the
  excerpt selections and printed output that still scroll without the
  cue; the owner widened #719 to them on 2026-12-14). Two rows fitted
  neither Issue; the owner decided both on 2026-12-14 (comment on #725):
  W8-10.1 keeps its computed table, and B04 adds one sentence that explains
  the raw `nan` cell; SA9-10.2 is routed to #730, a central fix after F160.
  Each row's `status_note` gives its outcome and what was measured.
- Every row of the batches is still `accepted`; the rows' text is unchanged.

**Status rules while batches run in parallel** (plan, section 3):

- A batch's pull request changes only the rows whose `batch` is exactly its
  own. It sets each one to `implemented`, to `closed` (rejected under the
  triage rule, a duplicate, or solved centrally when the current page no
  longer shows the problem), or to `deferred` (after 1.0), with a
  `status_note` of one line, and puts the batch Issue's number in `issue`.
  A row routed out of F160 gets the new Issue's number in `issue`, and its
  `route` is changed to that Issue.
- Before its final verification, a batch brings its branch up to the
  current `main`. A conflict here is resolved by taking `main`'s lines for
  every row outside the batch and the branch's lines for its own rows.
- After a batch merges, the supervisor sets its `implemented` rows to
  `closed` and fills `pr`, in one commit that changes only the register, on
  the branch of the next F160 pull request. That step closes X715-1 once
  B09, B10, and B11 have all merged.
- `verified` is not used for batch rows.
- The book read adds its findings as rows with the prefix `BR-`.

**After the batches** (2026-12-23). All eleven batches and the scientific
corrections of #760 are merged. Every `implemented` row, and every `closed`
row without a pull request, of a batch or of #760 is `closed` with the pull
request that merged it (#745, #751, #754, #749, #755, #756, #762, #764,
#765, #766, #767, and #768 for the rows of #760). Every `deferred` row names
its follow-up Issue in its `status_note` (#747, #748, #757, #758, #759,
#760, #761, #763). X715-1 is `closed` with the close-out pull request; its
`status_note` says which wording was kept on purpose.

**The book read** (2026-12-23, plan part 13). After the batches the whole
site was read once more as a book, in the order of its courses and paths, and
its findings are the rows with the prefix `BR-`, in the batches `BR-A`
(courses and Lean, 90 rows, #772) and `BR-B` (method paths, #773). Thirteen
rows of `BR-A` change a statement about physics or evidence;
[book-read-courses-sources.md](book-read-courses-sources.md) sets each
statement beside its source.

After #772 and #773 merged, their `implemented` rows, and the rows they
rejected or found duplicate, are `closed` with the pull request (#776 and
#775). One row, BR-R2-05, is `deferred` to #759. The rows `BR-V-01` to
`BR-V-06` (batch `BR-V`) are the findings of the visual coherence check of
2026-12-23, read from the figures of the site at desktop size in the light
theme. BR-V-04 (labels that collide) is corrected before 1.0 by #774, whose
pull request adds its row; the others are `deferred` to #758 and #748.

**The mobile presentation** (2026-12-24). #777 merged for #720, #719 and
#730, and the rows routed to them are `closed` with it. Two were outside its
points and are `deferred` to #758: FLUIDS-G8 and RESEARCH-P2-G3 (figures too
small on a phone). Of five rows whose long lines or tables could also be
wrapped or split (SA2-10.1, SA5-10.1, REASON-P1-G5, WAVES-G2, LEAN-G3), the
box now shows that it scrolls; nothing was wrapped or split.

**Before 1.0** (2026-12-24, #782). The owner took the necessary rows of #748
(AE4-N2, AE6-2.1, AE6-N1, AE6-N3, AE7-N1, BENCH-P2-G2) and AE7-9.2 of #763
out of the deferred rows; they are `implemented` by #782. The four rows of
#747 (T3-9.2, MECH-G10, MECH-S5, LAWDISC-P1-S6) are `closed` as solved
centrally, after a check of the built pages. The other rows of #748
follow in the batches below.

**The deferred rows before F112** (the owner's decision of 2026-12-24). The
rows deferred to #748, #757, #758, #759 and #761 are carried out before F112,
per course, in the batches C0 to C5 that #783 lists; this replaces "after
1.0" in their notes. C0 (#783) holds what several courses share. Its rows for
number formats (MECH-G7, W1-8.1, QUANTUM-G7, FL4-7.1, FL8-7.2) are
`implemented`, and [number-formats-783.md](number-formats-783.md) lists every
displayed number that changed. Its rows for figures (FLUIDS-G8, MAT-G5,
BR-V-02, BR-V-05, BR-V-06) have their central rule in `docs/authoring.md`
and stay `deferred` until C1 to C5 have redrawn the figures of their lessons.

**Batch C1** (#791): classical mechanics and thermodynamics. Its ten rows are
`implemented`, and the rows X1, X3, X9 and X12 of the second scientific
review (#785) are added with it. [batch-c1-791.md](batch-c1-791.md) holds the
calculation or source of every corrected statement and every executed output
that changed. The rows BR-V-01, BR-V-02, BR-V-05 and BR-V-06 name what it did
and stay `deferred` until C5.

**Batch C2** (#792): waves and optics, and electromagnetism. Its 22 rows are
`implemented`, and the rows X2, X4, X5, X11, Y5 (its W7 part) and Y6 of #785
and the finding of #790 (`S783-1`) are added with it.
[batch-c2-792.md](batch-c2-792.md) holds the same record as C1's. The rows
BR-V-01, BR-V-02, BR-V-05 and BR-V-06 name what it did and stay `deferred`.
With it the rows of C0 and C1 that were `implemented` are `closed`, with the
pull requests that merged them (#788 and #796).

**Batch C3** (#793): fluid dynamics and quantum physics. Its thirteen rows
are `implemented`, and the rows X6, X8 and X10 of #785 are added with it.
[batch-c3-793.md](batch-c3-793.md) holds the calculation or source of every
corrected statement and added step, every executed output that changed, and
every limit of a figure that changed. The rows BR-V-01, BR-V-02, BR-V-03,
BR-V-05 and BR-V-06 name what it did and stay `deferred` until C5 (BR-V-03
until C4). With it the rows of C2 are `closed` with their pull request
(#798), and the notes of X2 and EM-G10 say more exactly what the claims say.

**Batch C4** (#794): astrophysics, and condensed matter and materials. Its
nineteen rows are `implemented` and AST1-N1 is `closed`; #785 assigns it no
row. [batch-c4-794.md](batch-c4-794.md) holds the calculation or source of
every added step, every executed output that changed, and every limit of a
figure that changed. BR-V-03 is `implemented` with it, because C3 did the
fluids labels; the rows BR-V-01, BR-V-02, BR-V-05 and BR-V-06 name what it did
and stay `deferred` until C5. With it the rows of C3 are `closed` with their
pull request (#799).

**Batch C5** (#795): the four method paths and Lean. Seventeen of its
eighteen rows are `implemented`; RESEARCH-P1-G8 stays `deferred` to
#802, the figure status the owner chose. The rows X7, Y3, Y4 and Y5 of #785 are
added with it. [batch-c5-795.md](batch-c5-795.md) holds the calculation or
source of every corrected statement and every executed output that changed.
As the last batch it makes BR-V-01, BR-V-02, BR-V-05 and BR-V-06
`implemented`, and the rows of C4 are `closed` with their pull request (#800).
So are the seven rows that #782 took out of #748, which #784 merged.

**After the last batch** (#802). RESEARCH-P1-G8 is `implemented`: the figure
status `computed` exists, and [figure-status-802.md](figure-status-802.md)
holds the decision on every figure of the method paths that was `simulated`.
The rows of C5 are `closed` with their pull request (#801). No row is
`deferred` any more.

**With F112** (#151). RESEARCH-P1-G8 is `closed` with its pull request (#803),
which is merged. Every row of the register is `closed`.

**Extra read of 2026-12-27** (Issue #814). The 72 lessons of the batches B08
to B11 and of #760 were read once more, because their first reviews were
thin. The findings and their dispositions are in
[part a](extra-read-2026-12-27-a.md) (the agent lessons) and
[part b](extra-read-2026-12-27-b.md) (the other lessons), not in the CSV.
