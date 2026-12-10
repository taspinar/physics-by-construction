# Plan: the lesson order from one source, the header's count, and the remaining introductions (Issue #708)

Source: Issue #708 (Part A of #707 with part 2 of #674); the owner's
decisions of 2026-12-09 on #707 (items 8 and 9, and decision 5); the body
and the plan of #674 (`.agents/plans/674-introductions-part1.md`); the
F160 assessment kept by the supervisor
(`/Users/ataspinar/Documents/pbc-f160-assessment-2026-12-09/`:
site/site-findings.md there, section 1 and its appendix, the group files, the
register rows with route `707-A` and `674`, 68 rows). Repository read at
`main` 094f0c1. Step 1 of the Issue was this plan; the owner approved
it on 2026-12-09 (section 10 records the decisions and how the
implementation followed them).

Skills: pbc-physics-teaching

The teaching skill is selected for the two new introductions, the re-read
of the law-discovery introduction, the order paragraphs, and the
order-dependent sentences of lessons (PROVENANCE digest
`7f34987155a20b3a0d4bf4312cbcf1932e88281660e58179b2cd1b2c1cdd68a0`). For
the interface no skill is selected; frontend-design is not useful, because
the header rows and the pager keep their markup and style and only their
text and the lesson they link change, with no new visual, layout, or
figure.

Visual deliverables: none new. The introduction pages use the existing
template of F156 (`site/introductions/*.yaml`, thin
`site/courses/<id>/index.qmd`); their scientific validation is the
review of the text against the published lessons; their accessible
fallback is the existing template's.

## 1. What is found (verified on 094f0c1)

- Previous and Next (`previous_and_next`, `path.py` about 976 to 1006)
  step through `LearningPath.lessons`, sorted by strand and front-matter
  `order` (`_key`, about 579). The header's "lesson N of M", the course
  and path views, the introductions' lesson lists and the atlas follow
  `site/curriculum.yaml`. Nothing ties the two. They disagree in 7 of 8
  courses and in all 4 paths (appendix of the site findings).
- The header counts `path.in_course(course)` for the front-matter
  `course` (`path.py` 1110 to 1113): every path lesson and every Lean
  lesson naming the course is counted (mechanics "of 56" for 17 slots;
  electromagnetism "of 15" for 9; astrophysics "of 11" for 10).
- The atlas already partitions every published lesson into exactly one
  ordered sequence (`Atlas._sequences`, `atlas.py` 699 to 783): the eight
  courses (their slots in curriculum order, the unslotted non-Lean
  lessons of the course, the capstone moved last), the four paths (core,
  capstone last, then the extensions), and the Lean entry (L1, then the
  unslotted Lean lessons). The introductions' "The lessons" lists are
  these rows. **This partition is the natural single source**: it is
  already computed from the curriculum, already shown, and already tested
  to cover every lesson once.

## 2. The design for one source

**Rule.** The didactic order of a course, a method path, and the Lean
lessons is the order of their slots in `site/curriculum.yaml`, and
nothing else. Everything that shows an order inside a sequence is derived
from it: the header's position and count, Previous and Next, the course
and path views of the path page, the introduction's lesson list, the
atlas. The front-matter `strand` and `order` stay what they are, the
identifiers of the address and the directory; they no longer define a
reading order. Nothing is maintained by hand twice.

**The reading route** stays as a concept of its own and is derived from
the same source: the sequences one after the other, in the order of the
site (the eight courses as `COURSES` lists them, the four paths as the
curriculum lists them, then the Lean lessons). Inside a sequence Previous
and Next are the sequence's neighbours; only at the border of a sequence
do they cross into the next or the previous one, and then they say so.

**Exactly what is derived from what.**

| Shown | Derived from |
|---|---|
| A lesson's sequence | its slot's home (a course, a path, or the Lean strand); a lesson without a slot: its course, or the Lean sequence when its methods name `lean` (the atlas rule, unchanged) |
| Order inside a sequence | the slot order of `site/curriculum.yaml`; the unslotted lessons of a course after its slots in strand order (as today); see 2.1 for the capstone |
| Header "Course …, lesson N of M" | N and M in the lesson's own sequence; the row is named by the sequence's kind (2.2) |
| Previous, Next (header and foot pager) | the neighbours in the lesson's sequence; at a border, the last or first lesson of the neighbouring sequence of the reading route, named as such (2.3) |
| Course view, path view, introduction list, atlas | the same sequences (one function) |
| Directory, address, `id`, `strand`, `order` | unchanged; identifiers only |

**Where it lives.** The sequence construction moves from
`Atlas._sequences` into `pbc.authoring.path` (a `LearningPath.sequences`
property returning each sequence's id, kind, title, and lessons, and
`sequence_of(lesson)`), so that the header and the pager, which must not
import the atlas manifest, read the same function the atlas reads. The
atlas keeps its rows, descriptions, and illustrations and takes the
lesson order from there. `LearningPath.lessons` keeps its strand order
for the source checks and the exported `lessons.json` (the
recommendations of F14 keep their present tie-break; no learner-state
change).

### 2.1 The capstone

Today the atlas moves a course's capstone to the end of its list while
the curriculum puts T11 before the labs T7 and T8, so the thermodynamics
list (T11 12th) and the header (T11 "10 of 12") disagree. With one
source, the curriculum lists every capstone where it is taught, and a
curriculum check requires a course's capstone to be its last slot and a
path's capstone its last core slot (the rule the atlas applied by
reordering; ADR 022 decision 2 already says it for paths). The atlas's
reordering is then removed. Only thermodynamics moves (2.5).

### 2.2 The header's count

- A lesson of a **course slot**: "Course: <course>, lesson N of M", N
  and M in the course's sequence (mechanics "of 17", electromagnetism
  "of 9", astrophysics "of 10"; under option N-b of 2.6 mechanics is "of
  18").
- A **core lesson of a path**: the row is named "Method path" and reads
  "<path>, lesson N of M" over the core (reasoning "of 9", law-discovery
  "of 10", benchmarking "of 7", autonomous-research "of 8"). The subject
  course moves into the closed disclosure as a row "Course" with its
  link, without a position.
- An **extension**: "Method path: <path>, an optional extension", no
  number (ADR 022 decision 2).
- A **Lean lesson**: the row is named "Lean lessons" and reads "lesson N
  of 6", with the Lean introduction linked (2.8); the subject course in
  the disclosure as above.
- The "Slot" row in the disclosure, which repeats the path position and,
  for a course slot, shows the planning title of the slot (60 of 121
  published slots have a planning title that differs from the lesson's,
  for example "T0, Gas from simple agents" above "Particles in a box"):
  it shows the label alone for a published lesson. The atlas and the
  lists already show the lesson's title for a published slot. This
  answers the register rows on slot titles (EM-S6, EM-S12, QUANTUM-S10,
  MAT-S6, T0-9.1, LAWDISC S6) without editing 60 titles in the
  curriculum and the roadmap. Alternative, for the owner: align the 60
  slot titles in `site/curriculum.yaml` (and the roadmap's slot-mapping
  rows) to the lesson titles.

### 2.3 The borders, and the lessons in more than one place

- **First and last lesson of a sequence.** Previous of the first lesson
  of a course is the last lesson of the previous sequence of the reading
  route, followed by "(the end of <sequence>; the reading route)"; Next
  of the last lesson likewise "(the start of <sequence>; the reading
  route)". M1's Previous stays "none; this is the first lesson"; the last
  Lean lesson's Next stays "none yet". The links point to the reading
  route section of the path page.
- **A path lesson that lives in a course strand** (SA1, SA2, RR1 to RR4,
  RR6, RR7, MD2 in `mechanics`; SA3, SA4, SA6 in `electromagnetism`):
  its sequence is its path (the slot decides). It is no longer counted
  in, or reached by the pager of, the course of its strand, and it is
  listed in its course's view only as the path view lists it (no change
  there).
- **A lesson in a course and a path**: no lesson fills two slots; the
  slot is its sequence, the front-matter course is its subject, shown in
  the disclosure. A lesson's slot is never in two sequences, so the
  pager never has two meanings.
- **T0** (`agents-abm`, slot T0 of thermodynamics): first of the
  thermodynamics sequence; Previous is M16 with the border mark, Next T1.
  The note of ADR 013 ("a reader can reach T2 before T0") no longer holds.
- **The Lean lessons**: one sequence after the paths, L1 then the five
  unslotted Lean lessons in strand order. M11 names Lean lesson 3
  (`symplectic-euler-conserved-energy`) as a prerequisite; it comes later
  in the reading route, which ADR 013 decision 8 allows for a
  cross-sequence prerequisite; the header links it, and the Lean
  introduction says beside which physics lesson each proof is read.
- **`agents-llm/10` (`equations-from-noisy-trajectories`)**: see 2.6.

### 2.4 Checks (criterion 1: a check fails when a shown order contradicts the source)

With one source a shown order cannot contradict the source unless code
bypasses it, so the checks pin the derivation and the didactic rule:

1. Unit tests that, for every published lesson, the pager's neighbours
   are its sequence's neighbours (or the marked border lesson), the
   header's N and M are its index and the sequence's length, and the
   introduction list and the atlas rows of a sequence are the same
   lessons in the same order.
2. A new source check in `problems()`: a prerequisite that lies in the
   **same sequence** comes earlier in that sequence (decision 4). It
   reports FL2 before FL9, SA8 before AI6, MD1/MD5/MD7/MD9 before D1
   today, so it fails until the orders and prerequisites of section 3
   are corrected. The existing strand rule stays (identifiers keep
   their directory order).
3. A curriculum check: a course's capstone is its last slot; a path's
   capstone its last core slot.
4. The existing `tests/unit/test_curriculum.py` teaching-order test
   keeps all its assertions (T9 < T10 stays true).

The prose sentences ("the previous lesson") cannot be checked
mechanically; section 5 corrects the ones the assessment found, and the
implementation re-runs the assessment's phrase scan (`phrases.py`) on the
final orders and records the result.

### 2.5 The ADRs (Level 3)

One addendum to ADR 013 decision 8 (Issue #708, 2026-12-…), with a
one-line pointer under ADR 008 decision 2: Previous and Next follow the
lesson's sequence in the curriculum's teaching order and cross sequences
only at their borders, along the reading route (the sequences in site
order); `strand` and `order` remain the address and directory identifiers
only; a prerequisite in the same sequence comes earlier in it; a capstone
is the last slot of its course. The rejected alternative of ADR 013
("make the linear order a topological order") stays rejected: the order
is the curriculum's, checked against the prerequisites, not computed
from them. Every address, identifier, strand, and order stays as it is.
ADR 022 is unchanged unless the owner chooses R-a or L-b of section 3
(then only the curriculum changes; extensions stay after the core).

### 2.6 The lesson without a slot, `agents-llm/10`

The roadmap (row at about line 957) decided it "stays without a slot (a
legacy extra, shown in its course and method views)"; the atlas lists it
as the 18th row of mechanics. Its only prerequisite is MD4, a path
lesson; MD4 says "the next lesson adds measurement noise" (l. 59, 68) and
means it (register NT-9.1, LAWDISC order note).

- **N-a (recommended under decision 4):** a new extension slot of
  law-discovery (a new label, e.g. `MD4x`; no existing identifier
  changes), first among the extensions; mechanics becomes 17 lessons;
  MD4's sentences name it. Changes the roadmap's slot mapping (a protected
  file; the change is Level 3 anyway).
- **N-b (no curriculum change):** it stays the last row of mechanics, as
  the atlas shows it today: "Classical mechanics, lesson 18 of 18",
  pager M16 → it → T0; its prerequisite MD4 then comes later in the
  reading route (allowed across sequences); MD4's sentences name it.

### 2.7 What the interface shows (rendered diff to expect)

- Header first row: changes on every published path lesson (39) and Lean
  lesson (6) (row name and count) and on every course lesson of mechanics,
  electromagnetism, and astrophysics (count); the position changes on
  every lesson whose curriculum place moves (section 3).
- Header Slot row: the label alone on published lessons.
- Previous and Next, header and foot: change on most lessons (every
  interior disagreement of the assessment's appendix disappears; the
  borders carry the mark).
- Course lists (introductions, atlas, path page): thermodynamics (T9
  before T6; T11 unchanged last), waves (W9 third; W8, W7), electromagnetism
  (EM8, EM7, EM9), fluids (FL1, FL4, FL9, FL5, FL2, FL3, FL6, FL8, FL7,
  FL10), quantum (Q8, Q7), mechanics and law-discovery under N-a.
- Path page section "Lesson order and prerequisites" (`#order`):
  rewritten to say that Previous and Next follow the lesson's course or
  path and continue along the reading route at its end.
- **No address changes**: the list of output pages before and after is
  identical except for the two new introduction pages
  (`courses/benchmarking/`, `courses/lean/`); the redirects of F37
  (`tests/e2e/test_learning_path.py`, `PREVIOUS_ADDRESSES`) are untouched.

### 2.8 Size (honest)

| Part | Files | Lines (about) |
|---|---|---|
| `pbc.authoring.path`: sequences, route, pager, header rows, slot row, source check, `#order` text | 1 | +180 / −40 |
| `pbc.authoring.atlas`: take the order from `path` | 1 | +20 / −45 |
| `pbc.authoring.introductions`: the Lean sequence may have an introduction; the header links it | 1–2 | +25 |
| `site/curriculum.yaml` (moves of section 3; N-a slot) | 1 | ~15 lines moved |
| `site/atlas.yaml` (paper reproduction, 4.3) | 1 | +10 / −3 |
| Lessons: order-dependent sentences and prerequisites (section 5) | ~14 | ~+60 / −40 |
| Introductions: benchmarking and Lean (new), thermodynamics, astrophysics, law-discovery, reasoning, quantum (if needed) | 7 + 2 thin pages | +170 / −20 |
| Tests: `test_learning_path.py`, `test_lesson_header.py`, `test_curriculum.py`, the atlas and introduction tests, `tests/e2e/test_learning_path.py`, `tests/integration/test_lesson_template.py` | ~7 | +200 / −60 |
| Docs: ADR 013 addendum, ADR 008 pointer, `docs/architecture.md` (lesson model rows), `docs/authoring.md` ("The learning path"), roadmap (slot mapping under N-a; F163 status) | 5 | +80 / −20 |

About 30 files, roughly 750 lines added and 230 removed, of which about
200 in code. This is **not** a disproportionate change of the
architecture: the sequences already exist and are shown; the change
moves their construction one module down and points the pager and the
header at them. **The smaller alternative** (two sources with a check):
renumber the front-matter `order` of about 25 course lessons so that the
strand order of each course agrees with the curriculum, fix the count,
and add a check that the two agree within a course strand; about 12
files and 150 lines, Level 2 apart from the tests. It cannot make a path
walkable by Previous and Next (path lessons stay scattered over three
strands, as addresses fix them), so path pages keep a pager that
contradicts their header, and the order is still kept in two places.
**Recommendation: one source.**

## 3. The order per course and per path

Evidence: front-matter prerequisites (dump of 094f0c1), the sentences of
section 5, the introductions' order paragraphs. "Unchanged" means the
curriculum line stays; under one source the front-matter order no longer
matters for what is shown.

- **Mechanics**: unchanged (M1 … M14, M17, M15, M16). Every prerequisite
  is earlier. M16's odd place in the pager (among SA2, RR4, MD2) goes
  with the path lessons leaving the course's pager. The labs come last
  "on purpose" (the introduction); M15 then M16; the assessment's phrase scan
  found no sentence that depends on it.
- **Thermodynamics**: **T0 T1 T2 T3 T4 T5 T9 T6 T10 T7 T8 T11** (one
  curriculum line, T9, above T6; T11 moved after T8 by the capstone rule
  of 2.1). Evidence: T9 needs T2, T3 and uses nothing of T6/T10; T6 says
  "the next lesson" (l. 54) and T10 "the previous lesson" (l. 45, 56, 75)
  of each other; T7 needs T6; T8 needs T1; T11 needs T6 and T10, and its
  l. 138 "the weak form … is that of the previous lesson" names T10
  instead (section 5). The introduction's third paragraph is rewritten
  (section 6). **Second defensible order**, for the owner: T11 stays
  directly after T10 (… T10 T11 T7 T8), l. 138 stays, and the capstone
  rule of 2.1 is not added (the atlas then stops moving T11 last).
- **Waves**: **W1 W2 W9 W3 W4 W5 W6 W8 W7**. W9 needs W1, W2 and says
  "its modes are those of the previous lesson" (l. 116, W2); the
  introduction says W9 "needs only the string lessons" and names it
  third. The labs: W8 (needs W2) and W7 (needs W5) are both possible; the
  introduction names "a wave flume for water and a layer of spores in a
  laser beam for light", W8 then W7, which is also the front-matter
  order. Second defensible: W7 W8 with the introduction's sentence turned.
- **Electromagnetism**: **EM1 … EM6 EM8 EM7 EM9**. EM8 needs EM5, EM7
  needs EM5 and EM6; EM7 and EM8 make the same uncertainty argument
  (EM7-9.1), and the RLC lab, which tests the lumped model of EM5, is
  the simpler first; EM9 last (capstone rule; the introduction says it
  combines antenna, fields, interference). EM7 then names EM8 as the
  first lab (section 5). Second defensible: EM7 EM8 EM9 (today's
  curriculum), with EM8 naming EM7.
- **Fluids**: **FL1 FL4 FL9 FL5 FL2 FL3 FL6 FL8 FL7 FL10**. FL2 needs
  FL9 (curriculum has it before, a violation); FL4 says "the previous
  lesson carried a profile at one fixed speed" (FL1) and "the next
  lesson builds this method" (FL9); the introduction says "only then"
  Navier-Stokes. Labs: FL8 needs FL2, FL3; FL7 needs FL3; both possible;
  FL8 then FL7 is the front-matter order; no sentence depends on it.
  Second defensible: FL7 FL8.
- **Quantum**: **Q1 … Q6 Q8 Q7** (swap). Q8 needs Q5, Q7 needs Q3; the
  introduction narrates Q8 then Q7 (register Q7-9.2). Second defensible:
  Q7 Q8 with the introduction's paragraph reordered.
- **Astrophysics**: unchanged. AST5's prerequisite on AST10: see 4.2.
- **Materials**: unchanged (MAT5 then MAT6, as the introduction says "each
  on the lesson it tests": MAT1 then MAT3). The pager's swap disappears.
- **Reasoning**: SA1 … SA9 unchanged; AI6 and AI8 extensions; SA8 and
  AI6 see 4.1.
- **Law-discovery**: MD1 … MD10 unchanged under L-a of 4.1; extensions
  D1, D3, D4, D5 (and the N-a slot).
- **Benchmarking**: AE1 … AE7 unchanged; every in-path prerequisite is
  earlier (AE4 needs AE3, AE1; AE5 AE4; AE6 AE5; AE7 AE4–AE6); AE1's "the
  next lesson on the path builds: nine questions" (l. 277) is true. AE6
  needs RR5 of autonomous-research, which comes after benchmarking in the
  reading route (cross-sequence, allowed). Option for the owner: list
  `autonomous-research` before `benchmarking` in the curriculum's `paths`
  (one line), which makes the reading route respect every cross-path
  prerequisite (benchmarking needs MD1, RR5, SA9; autonomous-research
  needs only reasoning lessons); it changes the order of the paths on the
  path page, the atlas, and the home page. Not recommended without the
  owner's word: the order of the paths is decision 42's.
- **Autonomous research**: RR1 … RR8 unchanged; consistent; the
  register's checked "previous lesson" sentences in RR2, RR3, RR7 hold.

## 4. The extensions that are prerequisites, and the smaller items

### 4.1 D1 (MD1, MD5, MD7, MD9), D4 (MD9), AI6 (SA8)

What is used, read in the lessons:

- **MD1 → D1**: "As in the force-law lesson, the held-out error is …"
  (l. 112), then the error is defined in place; a forward pointer at
  l. 449. Not needed. MD1 also presumes MD2 ("the fitting helper of the
  inverse-physics lesson") and MD3 ("the grammar of the
  symbolic-regression lesson"), which come later (LAWDISC-P1-G1).
- **MD5 → D1**: "the central force of the lesson on black-box force
  laws" (l. 52); the force, its family, and the noise are stated in its
  own Assumptions. The world is D1's, the knowledge needed is not.
- **MD7 → D1**: no sentence uses D1 (only the front matter). Not needed.
- **MD9 → D1, D4**: its family is the central force, stated in its
  Assumptions; it scores orbits "as in the lesson on discovering gravity"
  (D4, l. 76) and an exercise asks the reader to "use the result of the
  lesson on discovering gravity" (l. 536).
- **SA8 → AI6**: "the picture the model receives is picture B of the
  previous lesson, drawn by the lesson on Newton's laws" (l. 118) and
  "As in the previous lesson: a Claude Code session" (l. 331). The
  picture is drawn by M2's code; nothing that AI6 teaches is needed.

Options:

- **L-a (recommended)**: D1 stays an extension. MD1 and MD7 lose the
  prerequisite D1; MD5 and MD9 keep D1 as `related` (they reuse its
  world) and their sentences say so ("the central force that the
  extension on black-box force laws probes"); MD1's three sentences
  state their point in place instead of pointing to MD2, MD3 (the
  register's wording); MD9's orbit sentence names D4 as the extension it
  borrows from, and its exercise states the result it needs (the period
  of a bound orbit under a scaled strength) or is marked as one for
  readers of D4. Front matter of four lessons and about eight sentences.
- **L-b**: D1 becomes a core slot of law-discovery after MD2 (it needs
  MD2), and MD1 moves after MD3 (MD2 MD3 D1 MD1 MD4 …); the core grows to
  11, every position from 1 changes in the curriculum, the introduction's
  order paragraph is rewritten ("MD1 comes first …" no longer holds),
  and the roadmap's slot mapping changes. Larger, and against the
  introduction's frame.
- **R-b (recommended)** for SA8: AI6 stays an extension; SA8 says where
  picture B comes from (M2's drawing, the one AI6 shows a model) and
  states the recording note in place; AI6 moves from SA8's prerequisites
  to its related. AI6 gains one sentence on what it adds to the path
  (AI6-9.1). **R-a**: AI6 becomes a core slot before SA8 (core 10;
  positions of SA8 and SA9 change; the introduction's sentence on AI6
  changes; roadmap slot mapping).

### 4.2 AST5 and special relativity

AST5 names AST10 as a prerequisite; the lesson uses nothing of it: the
redshift is the stretch of space ("not a Doppler shift", l. 46), the
Friedmann equation is "taken from general relativity" (l. 64, 82), and
no Lorentz transformation, four-vector, or interval appears. Decision 5
allows removing it: AST10 leaves AST5's prerequisites (AST5 keeps
`numerical-integrators`), and the astrophysics introduction's sentence
"{slot:AST10} sets up the spacetime that {slot:AST4} and {slot:AST5}
need" names AST4 alone. AST5 stays after AST10 in the course (the order
is unchanged; the test assertion AST10 < AST4 < AST5 of
`test_curriculum.py` stays true).

### 4.3 The atlas concept "Paper reproduction" (RESEARCH-P2-G2)

`site/atlas.yaml`: `paper-reproduction` keeps its identifier and its
address and holds RR8 alone, with its explanation about reproducing a
published result (which RR8 does); a new concept `multi-agent-review`
(area `autonomous-research`, slots RR5 and RR8) takes the present
explanation ("investigating with several agents in bounded roles,
reviewed independently rather than by consensus"). The connection
`paper-reproduction`–`evidence-and-literature` stays.

## 5. The sentences that depend on the order

Under the orders of section 3 (with L-a, R-b, N-a or N-b):

| Lesson, line | Now | Correction |
|---|---|---|
| T6 l. 54 "the next lesson replaces that grid" | true (T10 follows) | none |
| T10 l. 45, 56, 75 "the previous lesson" | true (T6 precedes) | none |
| T11 l. 138 "that of the previous lesson" | false under the recommended order (T8 precedes) | name {T10} by link |
| W9 l. 116 "those of the previous lesson" | true (W2) | none |
| W5 l. 53, 116 "the previous lesson" (W2) | false under every order (W4 precedes) | name W2 by link |
| W5 l. 460 "the subject of the next lesson" | true (W6) | none |
| FL4 l. 48, 85 previous; l. 68, 152 next | true (FL1, FL9) | none |
| EM4 l. 405 "the next lesson uses a simpler graded conductivity" (EM6) | false under every order (EM5) | name EM6 by link |
| EM7 (EM7-9.1) | names no other lab | names EM8 as the first lab; its self-check asks what EM7 adds |
| SA7 l. 52, 132 "the previous lesson" (SA5) | false in the path (SA6) | name SA5 by link |
| SA8 l. 118, 331 "the previous lesson" (AI6) | false | as R-b in 4.1 |
| AE1 l. 277 "the next lesson on the path" | true (AE2) | none |
| MD4 l. 59, 68 "the next lesson adds measurement noise" | means `agents-llm/10`, false in the path (MD5) | name it by link (both N-a and N-b) |
| MD4 l. 43 "The previous lesson found a formula for one number" | true (MD3) | none |
| MD1 (three sentences on MD2, MD3; l. 112 on D1) | presume later lessons | as L-a in 4.1 |
| MD5 l. 52, MD9 l. 76, 536 | point to extensions | as L-a in 4.1 |

Three of the assessment's sentences are false under both orders (EM4,
W5 twice); with this plan every listed sentence is true or names its
lesson. The implementation re-runs the phrase scan on the final orders
(the lessons whose neighbours change: thermodynamics, waves,
electromagnetism, quantum, materials labs, and every path lesson) and
corrects any further hit the same way, in this pull request.

## 6. The introductions

- **Thermodynamics** (`site/introductions/thermodynamics.yaml`, `order`,
  third paragraph): T9 first ("with the statistics in place, engines …"),
  then T6 and T10 as a pair, the labs, and T11 last; the `learn` list
  already names T9 before T6.
- **Astrophysics**: the AST10 sentence (4.2).
- **Quantum, waves, materials, electromagnetism, fluids, mechanics**:
  already agree with the orders of section 3 (quantum Q8, Q7; waves the
  flume then the spores; EM "the labs … and EM9"; fluids "only then";
  materials MAT5, MAT6); no change, re-read.
- **Reasoning**: the AI6 sentence holds under R-b; under R-a it changes.
- **Law-discovery** (#674 part 2, F148 finished, #642 closed): re-read
  against the path as F146 to F148 left it and against L-a/N-a; the
  sentences to correct are recorded in the completion evidence (or
  "none"). Known now: "The optional extensions … apply the same protocol
  to force laws in particular, from D1 to D5" holds under L-a; under N-a
  the extension on noisy trajectories is named too.
- **Benchmarking** (new `site/introductions/benchmarking.yaml`, thin
  `site/courses/benchmarking/index.qmd`): every section of decision 43,
  written from the curriculum and the published AE1 to AE7, the
  capstone AE7 named as the culmination, the kind of evidence the path
  produces (scores an evaluator computes on sealed tasks, never an agent
  result presented as a discovery), as F159 and #674 part 1. **It needs
  F151's final pin merged (pull request #704, open on 2026-12-09)**: the
  benchmarking introduction is written after #704 merges, or, if this
  pull request comes first, written against AE7 as on main and re-read
  after #704 (its pin changes no text of AE7 that the introduction
  quotes; to confirm at implementation).
- **Lean** (new `site/introductions/lean.yaml`, `site/courses/lean/index.qmd`,
  compact): what the six lessons prove (L1 the kinematics and oscillator
  results; momentum in a collision; what symplectic Euler conserves; the
  exercises on the reader's machine; the chirp law; a proof an agent
  proposed) and beside which physics lessons each is read (M1/M4, M7,
  M5/M11, L1, M16/AST6, SA7/SA2, from their prerequisites). The link
  stands where the other introductions' links stand: the header's
  "Introduction" row of a Lean lesson, the atlas's Lean entry, and the
  path page's Lean paragraph. `introductions.sequence_ids` admits the
  Lean entry's id `lean` (no course or path uses it).
- Standard of F156 for both new pages, and the criteria of #674 (criteria
  1 to 4 of F159 for the three paths, the law-discovery re-read
  recorded). The independent scientific review of the introductions is
  codex (gpt-6-luna), as the owner decided on #674 on 2026-12-05.

## 7. Implementation steps (after the owner's word)

1. `pbc.authoring.path`: sequences and reading route; pager and header
   from them; Slot row label; the new source check; `#order` text. Atlas
   from path. Tests first where an assertion changes.
2. `site/curriculum.yaml`: the moves of section 3 (and N-a if chosen);
   the capstone check.
3. Lessons: section 5 and 4.1 (front matter and sentences), 4.2; atlas
   concept 4.3.
4. Introductions of section 6.
5. Docs: ADR 013 addendum with the pointer in ADR 008; `docs/architecture.md`;
   `docs/authoring.md`; roadmap (slot mapping under N-a; F163 status).
6. Re-run the phrase scan; build the changed pages locally (single-page
   renders of one lesson per sequence, the path page, two introductions);
   check every register row of route `707-A` and `674` on the rendered
   pages before it is marked solved (criterion 6), the result in the
   completion evidence.

## 8. Risk, verification, review

- **Level 3**: the ADR addendum (`docs/decisions/`), the roadmap
  (protected), changed test assertions (the header and pager tests), and
  changed published claims of order in lesson and introduction prose.
- **Verification**: `site/curriculum.yaml` and `src/pbc/authoring` are
  shared inputs: CI runs everything. The session does not run the full
  `./scripts/verify.sh` (the Issue's procedure); it runs the unit tests of
  the changed modules, `--only` groups for quick feedback, and
  `./scripts/verify.sh --targeted`, which will report that CI runs
  everything; the full run is recorded as `pr_ci` pending. An early draft
  pull request after the implementation; no closing keyword.
- **Rendered diff**: section 2.7; in particular the list of output pages
  is identical apart from the two new introductions.

## 9. Decisions requested from the owner

1. One source as in section 2 (recommended), or the two-source
   alternative with a check.
2. Thermodynamics: T11 last (recommended, with the capstone rule) or
   directly after T10.
3. The lab orders where two are defensible: waves W8 W7, EM EM8 EM7,
   fluids FL8 FL7, quantum Q8 Q7 (recommended) or the other.
4. Law-discovery: L-a (recommended) or L-b; reasoning: R-b (recommended)
   or R-a.
5. `agents-llm/10`: N-a (an extension slot; recommended) or N-b (stays
   in mechanics).
6. Slot titles: the Slot row shows the label (recommended) or the 60
   titles are aligned.
7. The order of the paths in the reading route: unchanged (recommended)
   or autonomous-research before benchmarking.
8. Benchmarking introduction: after #704 merges (recommended) or before,
   with a re-read.

## 10. The owner's decisions (2026-12-09) and the implementation

The comment of 2026-12-09 on Issue #708: one source; T11 last with the
capstone rule; the lab orders W8 W7, EM8 EM7, FL8 FL7, Q8 Q7; N-a (the
lesson on noisy trajectories in a new extension slot of law discovery);
the Slot row shows the label alone; **autonomous research before
benchmarking** (differs from the recommendation of 9.7); L-a, R-b, and
AST5 without AST10; the benchmarking introduction written now and re-read
after pull request 704 merges; and the navigation requirements of that
comment as acceptance criteria.

- **The dependency statement of decision 5, verified.** On the reading
  route with the old path order, the one cross-path prerequisite that
  came later was AE6 on RR5. No lesson of `autonomous-research` names a
  lesson of `benchmarking` as a prerequisite; benchmarking needs MD1,
  RR5, and SA9. With autonomous research first, every cross-path
  prerequisite comes earlier on the route; the only later prerequisite
  left anywhere is M11 on the Lean lesson
  `symplectic-euler-conserved-energy` (cross-sequence, allowed). The order
  is changed in `METHOD_PATHS` and the curriculum's `paths`; it shows on
  the path page (the atlas's Part B rows and its numbering B3, B4), the
  home page and the journey (both read the curriculum's paths), and the
  introductions' "next" paragraphs of reasoning and law discovery.
  Requirements decision 42's recommended order (Path 1 to 2 to 3 to 4) is
  changed by the owner's decision of this date; `docs/PROJECT_REQUIREMENTS.md`
  is not edited, the pull request says so.
- **The new slot.** D14, "Equations from noisy trajectories", the first
  extension of `law-discovery` (positions 11 to 15 after it). D14 is a new
  label, not one of the retired ones; `tests/support/part_b.py` records
  the lesson's slot since #708.
- **The rule for lessons in more than one place**, tested in
  `tests/unit/test_lesson_header.py`: a lesson is read in exactly one
  sequence, its slot's home (a lesson without a slot: the Lean lessons
  when its methods name `lean`, else its course before the capstone); the
  header's first row, its count, and Previous and Next are that
  sequence's; its subject course is a row of the disclosure.
- **The border.** Previous and Next at a border say "<the course or path>
  ends here, and the reading route continues with <the next one>" and
  "<...> begins here; on the reading route it follows <...>", with
  "reading route" linked to the path page's `#order`.
- **4.3, changed in the implementation.** The atlas's rule for linking
  slots to concepts (`docs/authoring.md`, "The course atlas"; the validator
  in `pbc.authoring.atlas`; `tests/unit/test_atlas.py`,
  `test_every_course_and_path_slot_is_on_the_map_once`): a slot that is not
  a capstone belongs to exactly one concept of its own course or path; a
  capstone slot is represented by exactly one concept, the one whose only
  slot it is, and any other concept of the same area may name it beside its
  own slots, which makes that concept a member of the capstone. So RR8 may
  stand in several concepts as their capstone, but `paper-reproduction`
  cannot hold RR8 alone: it would become a second representative of RR8,
  which already has one.
  It keeps its identifier and holds RR2 (whose lesson scopes a replication
  of a published result) and RR8; `research-ideas-and-plans` holds RR1 and
  RR8; the new `multi-agent-review` holds RR5 and RR8 with the old
  explanation.
- **Further register rows routed here and handled**: AI6-9.1 (one
  sentence on what the extension adds; AI8 named as planned), NT-9.1 (MD5
  links D14; MD4 already did), and the D14 lesson's own "previous lesson"
  sentences, which named MD4 and became false when it left mechanics.
- **The address test.** `tests/support/page_sources.py` holds the 148 page
  sources of 094f0c1; `tests/unit/test_page_addresses.py` checks that all
  remain and that the two introductions are the pages #708 adds.

