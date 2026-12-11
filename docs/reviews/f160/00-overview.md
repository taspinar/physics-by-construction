# F160 assessment: overview of all 127 lessons

Read-only assessment of 2026-12-09 under the rubric the owner agreed and
calibrated that day; published site built from commit 094f0c1. No lesson
was changed. This overview is for the owner's triage; the group files hold
the triage summaries, the independent checks and the full records.

## 1. What was done

- 127 lessons read by 26 readers, each lesson as the rendered page (1280 px
  and 375 px), its source with the functions behind displayed code and
  figures, and its neighbours.
- Every finding marked scientific was checked by a second, independent
  reader against the source, the mathematics, the code and the published
  page (ten checks; materials had one optional point and no check).
- One site-wide investigation (order and navigation, phone layout, wide
  tables, figure style) and one site-wide screen of code selections.

| Group | Lessons | File |
|---|---|---|
| Thermodynamics and statistical physics | 12 | `f160-thermodynamics-assessment-2026-12-09.md` (before the calibration; its six scientific findings were checked: four confirmed errors, two wordings too wide) |
| Classical mechanics | 17 | `mechanics.md` |
| Electromagnetism | 9 | `electromagnetism.md` |
| Waves | 9 | `waves.md` |
| Fluid dynamics | 10 | `fluids.md` |
| Quantum physics | 8 | `quantum.md` |
| Astrophysics | 10 | `astrophysics.md` |
| Condensed matter and materials | 6 | `materials.md` |
| Paths: reasoning, autonomous research | 18 | `paths-reasoning-and-autonomous-research.md` |
| Path: law discovery | 15 | `path-law-discovery.md` |
| Path: benchmarking | 7 | `path-benchmarking.md` |
| Lean | 6 | `lean.md` |

## 2. The scientific checks in numbers

**Definitive count (from the register, `register/register-all.csv`):** the
assessment holds 1,134 findings. 129 are marked scientific (by a reader or
by a check); 124 of them were checked by an independent reader: 62
confirmed errors, 35 wordings too wide, 22 unclear explanations, 5
unfounded. Five were not checked (MAT3 2.1, FL3 7.3, RR4 7.3, and the two
provenance findings SA5 7.1 and RR5 7.1, on which the check established
facts and left the verdict to the owner). The table below counts the
findings as the ten checks were briefed (115, plus 2 a check added); the
register counts every row, including findings a check split in two or
added, which is why it is higher. An earlier version of this sentence said
"about 135", which was an estimate and wrong.

| Group | Checked | Confirmed error | Too wide | Unclear | Unfounded |
|---|---|---|---|---|---|
| Thermodynamics | 6 | 4 | 2 | 0 | 0 |
| Mechanics | 22 (+2 new) | 14 | 3 | 3 | 2 |
| Electromagnetism | 12 | 6 | 4 | 2 | 0 |
| Waves | 12 | 9 | 1 | 2 | 0 |
| Fluid dynamics | 11 | 3 | 3 | 4 | 1 |
| Quantum physics | 13 | 6 | 6 | 1 | 0 |
| Astrophysics | 6 | 2 | 2 | 2 | 0 |
| Reasoning, autonomous research | 8 | 4 | 1 | 2 | 1 |
| Law discovery | 14 | 9 | 2 | 2 | 1 |
| Benchmarking | 5 | 1 | 2 | 2 | 0 |
| Lean | 6 | 2 | 2 | 2 | 0 |
| **Total** | **115 (+2)** | **60** | **28** | **22** | **5** |

Reading: the readers were right far more often than not (5 unfounded of
115), and about half of what they flagged is a real error. Most of these
are sentences: a wrong reason, a wrong number typed in prose, a caption or
alt text that contradicts its figure, a wrong direction or sign. No
registered result of the capstones MD10, AE7, SA9 or RR8 is affected by any
finding.

## 3. Findings whose correction is NOT an ordinary F160 correction

These change code, an executed output or a figure's data, or the text of a
claim. Under the owner's decisions they are separately scoped and follow
the risk procedure (a changed claim text is Level 3).

### 3a. Code or executed output

| Lesson | What is wrong | Size of the repair |
|---|---|---|
| **FL6** | The grid column of the gradient-error comparison is 2π too large (`k**2` where `k`): the table, Figure 1 and its reference line, the alt text and the caption. The particles are 7 to 8 times less accurate than the grid, not "together" with it. The order claim holds | one character of code; a table, a figure, alt text, caption |
| **EM9** (capstone) | The column "gain loss, expected" computes the coherent term alone; the caption says "the exact expectation"; the claim presents a systematic gap (20 to 45 standard errors) as agreement and the next sentence calls it scatter. The decision does not depend on it | a column, an inline number, the claim's wording |
| **W6** | Figure 3 is an empty box (y limits in metres on an axis in µm) | one line of code; the figure |
| **T1** | Exercise 1 reuses the same seeds, so the "doubled step" ratio is exactly 4 by construction and the reported standard error of the ratio is not one | other seeds (changes an output), or drop the column and say it is exact |
| **SA1** | A range of 1.58 m with drag above the exact 1.557 m without drag: a step error of 3 % | one constant; one executed value |
| **M7** | The "momentum constant" column is "yes" through a branch that compares nothing (the fact is true) | code; output unchanged |
| **M16** | The fit's warning that the data do not determine the chirp mass is a numerical artefact of a derivative | code and output, or prose only |
| **M15** | An exercise uses 44° where the page measures 46° and 43° | code and output |
| **M12** | The half-power width is defined one way in the text and measured another | code and output, or the claim's wording |
| **AST10** | The conserved momentum in a figure is a hand-drawn zero line; the claim's scope names more observers than are computed | code and figure, or the claim's scope |
| **FL8** | A number inside a claim renders as "0.3 to 0.3" | a number format |

### 3b. The text of a claim (wording; no value changes)

| Lesson | The claim says | It should say |
|---|---|---|
| **M6** | the lag grows "in proportion for every method" | proportional for the two symplectic methods; RK4's lag changes sign and grows with the square |
| **M10** | cites a normal-mode check | the cell makes no such check (it exists in a unit test); reword, or add the check |
| **Q4** | "half of the atoms that passed the first z magnet fail the last one" | half of those that reach the last magnet |
| **AST9** | "Υ at 1.09, at the galaxy's maximum disk of 1.07" | just above the maximum disk |
| **MD2** | "0.6 on each side" | from 40.8 to 42.0 |
| **MD3** | names the same form twice | name the two forms' roles once |
| **EM9** | "at least -31.4 dB below" | a sign slip |
| **AE4** | scope attributes of two claims carry the retired labels EV2, EV3, D2 | AE2, AE3, MD1 (check first whether a digest or test pins them) |
| **M9** (optional) | "steady" | one word |

## 4. Central questions (solved once, not lesson by lesson)

| # | Question | Evidence | Where it could live |
|---|---|---|---|
| C1 | **Two lesson orders kept by hand.** The pager follows the front-matter `order`; the header count, the course list and the atlas follow `site/curriculum.yaml`; no check ties them. Disagreements in 7 of 8 courses and all 4 paths. Where the prerequisites and the prose decide, the front-matter order is usually the right one (thermodynamics, fluids, waves) and the curriculum is stale. In the paths, extensions placed after the path are prerequisites of path lessons (D1 in law discovery, AI6 in reasoning) | site report; group files | one limited central correction: per course and path fix the order by prerequisites and prose, align both files, add a check; then the about ten sentences |
| C2 | **The header's "lesson N of M" is wrong** on every page whose course has path or Lean lessons ("of 56" for a course of 17) | `path.py:1110-1113` | the same central correction |
| C3 | **Code selections by line numbers drift silently.** 34 selections in 17 lessons; 5 drifted (SA3 twice, SA9, MAT6, W7), 1 short from the start (SA5). MAT6's is the example the authoring guide and the teaching skill cite. No check catches it | check of the two paths | restore the six (F160, class B); a check or content-anchored selections is a change of the authoring tools: the owner's decision |
| C4 | **Generated boxes that misstate their page.** "Replay this recorded agent run" on pages with authored examples (SA7, MD8, Lean 06); the "live run" box offers OpenAI where every recording is a Claude session; a generated live-run command lacks a required option (MD8); data cards say "the figures on this page are made from it" where they are not (MD10) | group files | the generator (`reproduce.py`): central |
| C5 | **Provenance of agent recordings.** The fixtures of SA5 (older) and RR5 say "run by Claude Code in a session, not through a provider API"; the pages say the maintainer records them with a command that exists for OpenAI only; the authoring guide calls such messages "authored examples". Plan 24 records the owner's acceptance for SA5; plan 88 records none for RR5 | check of the two paths | **the owner's decision**: how these recordings are named |
| C6 | **Data cards of the measured labs stand open before the first observation and state the lab's results** ("Derived") before the lab derives them; they carry developer words ("spike", "dossier", "F74") | EM8, MAT5, MAT6, AST8, AST9, W7, W8, RR4, FL10, M15 | the generated card (collapse it; reword the registry text): central |
| C7 | **The opening paragraph starts two to three screens down on a phone** (median 1,920 px) | site report | CSS in F127 part 2 (300 to 500 px, estimated); the large parts need markup and change header tests (Level 3) |
| C8 | **Wide tables on a phone**: 80 of 103 measured tables wider than the column, captions cut inside the scroll box, no scroll cue; some tables cut even at 1280 px (SA2, SA8, RR1, AE1, AE5); numbers break at the exponent; listings cut at about 80 characters at 1280 px | site report; group files | CSS in F127 part 2; the caption outside the box changes a test (Level 3) |
| C9 | **Older figure style**: 142 drawing functions, 43 lessons with only old figures, labels unreadable at 375 px | site report | figure by figure, only where F160 has a finding (class D) |
| C10 | **Missing introduction pages**: the benchmarking path (planned: F163 part 2) and the Lean lessons (none planned) | group files | F163 part 2; Lean: the owner's decision |
| C11 | **Retired slot labels and project-internal words on rendered pages** (EV2, EV3, D2, AI4; "owner's decision", "pilot", "supervisor session", "the owner", feature and Issue numbers in displayed code) | benchmarking check; group files | F160 corrections (A, B), after the pin check of C/AE4 |
| C12 | **Platform dependence shows again in two lessons**: a crossing time in AST1 and the chaotic digits in M9 differ between the CI platform and the development machine, without consequence for the pages' outcomes | astrophysics and mechanics checks | wording only (M9); related to the known limitation recorded for Issue 702 |

## 5. Patterns across the book (ordinary F160 corrections)

1. **Code weight is what most lowers reading pleasure.** In most subject
   lessons code is 40 to 50 % of the page height and figures 2 to 7 %.
   Almost every drawing function is shown whole, and about half of every
   experiment listing is table formatting; only a handful of lessons use a
   Source link. The readers checked each drawing function: those that hold
   a calculation the conclusion needs are named in the group files (among
   them T4, M3, M4, M6, M14, M15, W6, MAT5) and keep those lines visible.
   Pointless omissions in short functions are rare (about ten cases).
2. **Missing conclusions.** In roughly forty lessons the worked examples
   end on a hedge, a procedure or a pointer, and the answer to the opening
   question stands only in Limits or nowhere.
3. **Openings.** A roadmap second paragraph in about thirty lessons; the
   first paragraphs are often good.
4. **Measured labs show the first observation late** (40 to 60 % of the
   page), against the agreed rule, in nearly every lab.
5. **Agent lessons do not name their kind of evidence in the opening**
   (about fifteen), and end on a stock section the generated box repeats.
6. **Equations joined by `\qquad` scroll on a phone**; a few overflow at
   1280 px.
7. **Stock sentences**: "The data are simulated, and the check is …",
   "The diagram is a sketch and computes nothing", equal-ended ranges
   ("4.00 to 4.00"), numbers in e-notation in prose.
8. **Wrong cross-references**: about twenty sentences say "the previous
   lesson", "the next lesson" or "planned" and mean another lesson or one
   already published; several displayed docstrings number exercises
   wrongly.
9. **New diagrams proposed** (inside F160 by the owner's calibration):
   about a dozen, for example the Yee grid (EM4), a circuit (EM5), the
   vectors of a precessing top (M17), the least-time geometry (W3), a cell
   of the staggered grid (FL2), the package of the thermal capstone (T11).
10. **The lessons written or revised under the principles need little**:
    M1, M3, M5, EM9's structure, MAT6's drawing links, W7, the recent path
    lessons (SA1, SA4, RR1 to RR3, RR6 to RR8), the capstones MD10 and
    AE7. The principles work; the older lessons have not had them yet.

## 6. Two defects visible on the published site today

- W6: Figure 3 is an empty box.
- T8: "What the lab shows" prints a literal "$D = $".

Also visible: six code selections that show the wrong lines (C3), and
Figure 1 of FL6 with a wrong series.

## 7. Decisions asked from the owner

1. **Section 3a and 3b**: scope them as one small feature ("corrections of
   scientific content found by the F160 assessment", Level 3, about twenty
   items in about seventeen lessons), or as separate items? Recommended:
   one feature, with FL6, EM9 and W6 first.
2. **C1 and C2** (order and header count): one limited central correction,
   with the order decided per course and path from prerequisites and
   prose? The thermodynamics order T5, T9, T6, T10, T11 is the consistent
   one and matches the owner's wish that T10 follows T6.
3. **C3**: restore the six selections in F160; and a check against silent
   drift: now, or noted as a known risk?
4. **C5**: how are the Claude Code recordings named on the pages, and are
   the RR5 fixtures accepted?
5. **C4, C6**: the generator and the data card as one central correction?
6. **C7, C8**: the CSS remedies inside F127 part 2; the markup remedies
   (Level 3) only after seeing what the CSS gives?
7. **C10**: an introduction page for the Lean lessons?
8. **Section 6**: repair the two visible defects now as a small fix, or
   with the corrections?
9. The triage of the ordinary findings per group (classes A to D): the
   group files' summaries are written for it. A proposal for the order of
   the correction batches follows the owner's triage.
