# F160 follow-up: central site problems behind the thermodynamics assessment (2026-12-09)

Read-only investigation. Repository at `main` 094f0c1 (clean; nothing changed, no build,
no verify). Live site: https://taspinar.github.io/physics-by-construction/ (built from
094f0c1). Scripts, data and screenshots are in this directory:

- `orders.py`, `orders2.py`, `tables.py` (order computation with the repository's own
  `pbc.authoring.path.LearningPath`), `orders.json`, `tables.md` (the full per-course
  tables, copied in the appendix);
- `phrases.py` (order-dependent sentences in lesson prose);
- `top.py`, `top.json` (what stands above the first paragraph, 375 and 1280 px);
- `wide.py`, `wide.json` (tables, display equations and listings wider than the column at 375 px);
- `figs.py`, `figs2.py` (figure-language census);
- `shots/`: `top-{M1,T4,L1,AE7}-{375,1280}.png` (the page top down to the first
  paragraph), `wide-T4-exact-check-375.png`, `wide-T9-table0-375.png`,
  `wide-T5-math1-375.png`.

Each section separates **Verified** (measured, read in code, or computed) from
**Judgement**.

---

## 1. Lesson order and navigation

### 1.1 How each order is generated (verified)

| Order | Source | Mechanism |
|---|---|---|
| (i) Curriculum / teaching order | `site/curriculum.yaml` (slot lines in teaching order within their home) | `LearningPath.in_course` / `taught` (`src/pbc/authoring/path.py:831-847`) sort a course's lessons by the index of their slot in the file, unslotted lessons after them. `LearningPath.in_path` (`:873-879`) does the same for a path. |
| Header "Course …, lesson N of M" | `LessonHeader.markdown()` `path.py:1110-1113` | `in_course = path.in_course(course)`, where `course` is the lesson's **front-matter `lesson.course`**, not the slot's home. So every lesson whose front matter says `course: mechanics` counts, including method-path lessons and unslotted Lean lessons. |
| (ii) Previous / Next | `previous_and_next` `path.py:976-996`, used twice: in the visible header rows (`path.py:1135`) and in the foot pager `lesson_pager` `path.py:999-1006` (inserted by `src/pbc/authoring/context.py:163-167`) | `LearningPath.previous/next` (`path.py:898-909`) step through `LearningPath.lessons`, which `read()` sorts with `_key` (`path.py:579-582`): **strand index (`STRANDS`, `path.py:135-157`: the eight courses, then `agents-llm`, `agents-abm`, `lean`), then front-matter `lesson.order`**. The curriculum plays no part. |
| (iii) Course introduction | `site/courses/<id>/index.qmd` runs `pbc.authoring.introductions.introduction_content()` | Two parts: the **lesson list** ("The lessons", `introductions.py:538-573`) comes from the atlas sequence rows (`src/pbc/authoring/atlas.py:699-760`): curriculum slots of the course, **with the capstone moved last** (`atlas.py:710-717`); the **prose** section "Why the lessons come in this order" is hand-written in `site/introductions/<id>.yaml`, key `order`. |
| (iv) Front-matter `order` / directory number | each `index.qmd` | Directory number = original `order`; the source check (`path.py:613-635`) requires only that orders in a strand run 1..n without gaps. **No check compares `order` with the slot order** (`_slot_problems`, `path.py:682-719`, checks label existence, uniqueness and course home only). |
| Quarto | `site/_quarto.yml` | No sidebar and no `page-navigation`; Quarto contributes no order. |

The design intent is documented: ADR 013 decision 8
(`docs/decisions/013-eight-courses-and-the-reference-curriculum.md:159-180`) and ADR 008
decision 2 (`docs/decisions/008-courses-and-methods-over-stable-strands.md:47-50`) say
that Previous/Next follow "the one linear order" (strand, then `order`), "a reading route,
not the dependency order", while the course and path views use the curriculum order; the
negative consequences (`013…:252-262`) accept that a reader can reach T2 before T0 and that
path lessons are scattered in `agents-llm`. `docs/authoring.md:190-197` and the path page
section "Lesson order and prerequisites" (live `/path/#order`) say the same.

### 1.2 What the reader actually sees (verified, live pages)

- `lessons/mechanics/01-kinematics-as-a-program/`: header "Classical mechanics, lesson
  1 of 56" (the mechanics introduction lists 17 lessons).
- `lessons/agents-llm/01-an-agent-runs-an-experiment/` (SA5): "Classical mechanics,
  lesson 20 of 56", Previous "X-ray diffraction lab" (MAT5), Next "A counterexample hunter".
- `lessons/thermodynamics/07-heat-conduction-and-diffusion/` (T6): "lesson 7 of 12",
  Previous "Heat engines and thermodynamic cycles" (T9, which says "lesson 8 of 12").
- `lessons/lean/03-what-symplectic-euler-conserves/`: "Classical mechanics, lesson 53 of 56".
- Both header and pager show the same Previous/Next (each page has them twice).

Header denominators against course size: mechanics 56 vs 17 slots (+32 path lessons,
+1 L1, +6 unslotted Lean/agents lessons), electromagnetism 15 vs 9 (+SA3, SA4, SA6, SA9,
MD10, RR8), astrophysics 11 vs 10 (+D5); the other five agree.

### 1.3 Disagreements per course and path (verified; full tables in the appendix)

"Interior disagreement" = a lesson whose pager Previous or Next is not its neighbour in
the curriculum sequence, ignoring the first lesson's Previous and the last lesson's Next
(which leave the sequence by design).

| Sequence | Lessons | Interior disagreements | Pattern |
|---|---|---|---|
| mechanics | 17 | 4 (M8, M9, M15, M16) | M16 (GW strain lab, dir `11-`, order 11) sits among the path lessons SA2, RR4, MD2 in the strand; pager M8 → SA2 → RR4 → M16 → MD2 → M9. Header count "of 56". |
| thermodynamics | 12 | 6 (T0, T1, T5, T6, T9, T10) | T0 lives in `agents-abm` (pager AE7 → T0 → L1); T1's Previous is RR7; T9 has order 6, T6 order 7 (pager T5 → T9 → T6 → T10; curriculum T5 → T6 → T9 → T10). Intro list puts T11 last (header 10, list 12). |
| waves | 9 | 6 | W9 has order 3 (dir `03-`), curriculum puts it 7th; W7/W8 orders swapped (pager W6 → W8 → W7). |
| electromagnetism | 9 | 4 | EM9 capstone has order 7 (dir `07-`), curriculum last; EM7/EM8 swapped. Header count "of 15". |
| fluids | 10 | 9 | FL2/FL3 have orders 5/6, curriculum puts them 2nd/3rd; FL7/FL8 swapped. |
| quantum | 8 | 3 | Q7/Q8 swapped (orders 8/7). |
| astrophysics | 10 | 0 | agrees (only the header count 11, from D5). |
| materials | 6 | 3 | MAT5/MAT6 swapped (orders 6/5). |
| path reasoning | 10 | 10 | lessons in `mechanics`, `electromagnetism`, `agents-llm`; only 1 of 9 consecutive pairs is consecutive in the pager. |
| path law-discovery | 14 | 13 | `mechanics` + `agents-llm`; 3 of 13 pairs consecutive. |
| path benchmarking | 7 | 6 | all `agents-llm` but orders 12, 13, 21-24, 28 (AE1 is order 21, AE2 order 12); no introduction page (`/courses/benchmarking/` is 404). |
| path autonomous-research | 8 | 6 | `mechanics` + `agents-llm`; RR4 is mechanics order 10, RR5 agents-llm order 3. |

Course introductions, prose order ("Why the lessons come in this order") against the curriculum:

| Course | Prose order | Agrees with |
|---|---|---|
| thermodynamics | … T5, **T6, T10, T9**, T11 | neither (curriculum T6 T9 T10; pager T9 T6 T10) |
| fluids | FL1, FL4, FL9, FL5, **then** "Only then … Navier-Stokes": FL2, FL3, FL6 | the pager, not the curriculum/header/list |
| waves | W1, W2, **W9** ("needs only the string lessons"), W3 … W6 | the pager, not the curriculum/header/list |
| quantum | labs: **Q8 then Q7** | the pager (weakly; "the labs come last") |
| electromagnetism | EM6, then labs and capstone EM9 | curriculum (pager EM6 → EM9 → EM8 → EM7) |
| materials | MAT5 then MAT6 | curriculum (pager MAT6 → MAT5) |
| mechanics | groups M9 with M14 ("chaos and bifurcations") | thematic grouping, not a sequence claim |
| astrophysics, reasoning, law-discovery, autonomous-research | follow the curriculum | — |

### 1.4 Where it arises (verified mechanism; classification is judgement)

One mechanism: **two orders are maintained by hand and nothing ties them together.**
The pager reads strand + front-matter `order`; the header number, the intro list and the
atlas read `site/curriculum.yaml`. When a slot was inserted in the curriculum at its
teaching position (T9, W9, FL9, M17, AST10, the capstones, the labs), the lesson took the
next free `order` in its strand directory (ADR 008 decision 3, "takes the next order
there") or an order chosen at the time, and no check reports the difference. A second,
independent defect: the header count uses the front-matter `course`, so path lessons and
Lean lessons inflate it.

- **Deliberate (documented in ADR 013 d8 / ADR 008 d2):** the pager crossing from the last
  lesson of one course to the first of the next (W1 Previous = T8 etc.); method-path
  lessons scattered over course strands and `agents-llm`, so that a path is not walkable by
  Previous/Next; T0 living in `agents-abm` (ADR 013 cites "T2 may require T0").
- **Accidental (no document asks for it):** the within-strand order differences of course
  slots (mechanics M16; thermodynamics T9/T6; waves W9, W7/W8; EM EM9, EM7/EM8; fluids
  FL2/FL3, FL7/FL8; quantum Q7/Q8; materials MAT5/MAT6); the header denominator 56/15/11;
  the thermodynamics capstone listed 12th but numbered 10; the benchmarking path's
  scrambled orders. The documented design only accepted cross-strand disagreement.
- **Shared lesson:** no lesson fills two slots; but a path lesson's header shows both a
  course position ("Classical mechanics, lesson 20 of 56") and, in the closed disclosure,
  its path position ("SA5, number 5 of the 9 slots of the path …", `_slot_fact`,
  `path.py:1036-1057`), with Previous/Next following neither.

### 1.5 Order-dependent sentences in lesson prose (verified hits; reading of the referent is judgement)

`phrases.py` found 116 hits of "next/previous/last/following/earlier lesson" and similar
in the 127 lessons. 92 are at places where pager and curriculum agree and were checked
true. The ones where the two orders differ, or where the sentence is false under both:

| Lesson | Line | Sentence (short) | Refers to | Pager | Curriculum / path order |
|---|---|---|---|---|---|
| T6 `thermodynamics/07-…` | 54 | "the next lesson replaces that grid by finite elements" | T10 | true | false (T9) |
| T10 `thermodynamics/08-…` | 45, 56, 75 | "the finite-difference grid of the previous lesson" | T6 | true | false (T9) |
| W9 `waves/03-sound-and-the-doppler-effect` | 116 | "its modes are those of the previous lesson" | W2 | true | false (W6) |
| FL4 `fluids/02-shock-waves…` | 48, 85 | "The previous lesson carried a profile at one fixed speed" | FL1 | true | false (FL3) |
| SA7 `agents-llm/02-a-counterexample-hunter` | 52, 132 | "The agent is the one of the previous lesson" | SA5 | true | false (path: SA6) |
| SA8 `agents-llm/17-interpretable-physics-explanations` | 118, 331 | "picture B of the previous lesson" | AI6 | true | false (path: SA7; AI6 is an extension placed after SA9) |
| AE1 `agents-llm/21-defining-scientific-quality` | 277 | "the next lesson on the path builds: nine questions…" | AE2 | false (AE4) | true |
| EM4 `electromagnetism/04-maxwells…` | 405 | "the next lesson uses a simpler graded conductivity" | EM6 (graded absorber, l. 269 there) | false (EM5) | false (EM5) |
| W5 `waves/06-diffraction-and-imaging` | 53, 116 | "as the previous lesson added the waves of two sources", "of the previous lesson, cos²(π d sinθ/λ)" | W2 | false (W4) | false (W4) |
| MD4 `agents-llm/09-discovering-differential-equations` | 59, 68 | "The next lesson adds measurement noise" | noisy-trajectories (unslotted) / MD5 | true | plausibly true (MD5 is also about noise) |

So: 6 lessons are correct only under the pager, 1 only under the curriculum, 2 under
neither (EM4, W5: pre-existing errors, probably from slots inserted later), 1 ambiguous.
The "earlier lesson" hits are not adjacency claims and are not counted.

---

## 2. Thermodynamics specifically

### 2.1 Prerequisites (verified, front matter)

| Slot | Dir | `order` | Prerequisites | Related |
|---|---|---|---|---|
| T0 | `agents-abm/01` | 1 | momentum-and-collisions (M7) | – |
| T1 | `01` | 1 | kinematics (M1) | – |
| T2 | `02` | 2 | T0 | T1 |
| T3 | `03` | 3 | T1 | T2 |
| T4 | `04` | 4 | T3 | – |
| T5 | `05` | 5 | T2, numerical-integrators (M5) | – |
| T9 | `06` | 6 | T2, T3 | – |
| T6 | `07` | 7 | T1, M5 | – |
| T10 | `08` | 8 | T6 | – |
| T11 | `09` | 9 | T6, T10 | – |
| T7 | `10` | 10 | T6 | – |
| T8 | `11` | 11 | T1 | – |

T9 (heat engines) needs only T2 and T3 and uses nothing of T6/T10 (grep of T9 finds no
reference to heat conduction, finite differences or finite elements); T6/T10/T11/T7 never
mention engines or Carnot. T10 needs T6; T11 needs T6 and T10 and says (l. 138) "the weak
form … is that of the previous lesson", i.e. it needs T10 directly before it. The
introduction's "learn" list names T9 before T6/T10; its "order" paragraph names T6, T10,
then T9; its capstone paragraph needs both solvers.

### 2.2 Orders consistent with prerequisites and prose (judgement on verified facts)

The prerequisites allow T9 anywhere after T3. The prose constrains: T6 → T10 adjacent
(T6 l. 54, T10 l. 45/56/75) and T10 → T11 adjacent (T11 l. 138). The owner's wish (T6
directly followed by T10) therefore leaves two orders:

- **A. T0 T1 T2 T3 T4 T5 T9 T6 T10 T11 T7 T8.** This is already the pager order (front
  matter T9 = 6, T6 = 7, T10 = 8, T11 = 9) and makes every lesson sentence true.
  To get it: move the T9 line above T6 in `site/curriculum.yaml` (one line); rewrite the
  third paragraph of `order` in `site/introductions/thermodynamics.yaml` (it narrates T6,
  T10, then T9). Headers follow automatically (T9 becomes "lesson 7 of 12", T6 8, T10 9).
  No front matter changes. Remaining pager oddities (T0 in `agents-abm`, T1's Previous
  RR7) are the cross-strand design and remain.
- **B. … T5 T6 T10 T9 T11 …** (the intro prose order). Breaks T11 l. 138 ("previous lesson"
  would be T9), needs the curriculum moved, front-matter orders of T6, T10, T9 renumbered
  (6, 7, 8), and the test assertion below changed. Worse on every count.

The current curriculum order (T6, T9, T10) is the only one of the three that makes the
T6/T10 sentences false.

### 2.3 What pins the order (verified)

- `tests/unit/test_curriculum.py:175-186` (`test_the_teaching_order_of_the_file_is_not_the_label_order`):
  asserts T6 < T10 < T11 and **T9 < T10** in the file. Option A keeps both true (T9 moves
  before T6); option B violates `T9 < T10` (assertion change = Level 3 trigger).
- `tests/unit/test_curriculum.py:61-75`: counts per course (12 for thermodynamics), unchanged by a reorder.
- `tests/unit/test_curriculum.py:128-150` compares the set of slot labels with
  `docs/roadmap.md` "Slot mapping" (`docs/roadmap.md:12983` ff., rows at 13020-13022 in the order T6, T9, T10); a set, so row order is not pinned. ADR 013 d8 and the roadmap note at 12990 name "T6, T10, T11", still true under A.
- No test pins "lesson 7 of 12" or a thermodynamics directory/`order` (searched `tests/`); the unit tests of the thermodynamics experiments name the directories, which do not change.
- The e2e header test (`tests/e2e/test_learning_path.py:211-270`) computes the expected position from `in_course`, so it follows any reorder.

### 2.4 Risk and verification (verified rules, application is judgement)

- `site/curriculum.yaml`: not a protected path (`.agents/policies/guardrails.conf:50-58`),
  Level 2 by path; but it is a **shared input** (`docs/development.md:116-128`), so the change
  needs the **full run** (CI). Its header comment calls a change "a reviewed change".
- `site/introductions/thermodynamics.yaml`: Level 2, one page.
- Front-matter `order` changes (only option B): Level 2, `--base` tier (`docs/development.md:109-115`).
- Option A: Level 2, no assertion change, full run in CI. Option B: Level 3 (assertion trigger, `scripts/lib/risk.sh:137-183`).
- Touching `docs/roadmap.md` to reorder its rows would be Level 3 (protected); not required.

---

## 3. Metadata above the introduction on a phone

### 3.1 Measurements (verified; `top.py`, Chromium, viewport 375×812 and 1280×900)

Heights in CSS px; "first prose" is the top of the first paragraph of the lesson's own text.

| Lesson | First prose @375 | Screens (812) | On-this-page box | Title block (h1 + description) | Capstone kind line | Header rows (dl) | of which "What you'll learn" | Disclosure summary | Completion box | First prose @1280 |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 1621 | 2.0 | 190 | 210 (88 + 122) | – | 685 | 275 | 71 | 190 | 942 |
| M10 | 1759 | 2.2 | 114 | 333 (88 + 245) | – | 777 | 398 | 71 | 190 | 1064 |
| T0 | 1570 | 1.9 | 91 | 197 (44 + 153) | – | 746 | 275 | 71 | 190 | 942 |
| T4 | 1767 | 2.2 | 91 | 272 (88 + 184) | – | 869 | 490 | 71 | 190 | 1064 |
| T9 | 1811 | 2.2 | 91 | 346 (132 + 214) | – | 838 | 459 | 71 | 190 | 1094 |
| T11 (applied capstone) | 2508 | 3.1 | 142 | 644 (156 + 428) | 73 | 1113 | 673 | 71 | 190 | 1493 |
| W5 | 1920 | 2.4 | 91 | 363 (88 + 275) | – | 930 | 581 | 71 | 190 | 1186 |
| EM4 | 2086 | 2.6 | 91 | 438 (132 + 306) | – | 1022 | 642 | 71 | 190 | 1261 |
| FL5 | 2123 | 2.6 | 114 | 451 (176 + 275) | – | 1022 | 581 | 71 | 190 | 1261 |
| Q5 | 2048 | 2.5 | 114 | 407 (132 + 275) | – | 991 | 581 | 71 | 190 | 1156 |
| AST4 | 1906 | 2.3 | 91 | 350 (44 + 306) | – | 930 | 551 | 71 | 190 | 1186 |
| MAT2 | 2042 | 2.5 | 91 | 394 (88 + 306) | – | 1022 | 642 | 71 | 190 | 1217 |
| SA5 | 2035 | 2.5 | 114 | 425 (88 + 337) | – | 960 | 581 | 71 | 190 | 1247 |
| AE7 (product capstone) | 2499 | 3.1 | 179 | 636 (117 + 459) | 97 | 1052 | 642 | 71 | 190 | 1493 |
| L1 (Lean) | 1742 | 2.1 | 114 | 407 (132 + 275) | – | 685 | 306 | 71 | 190 | 1003 |

At 375 px the first paragraph starts at 1570-2508 px (median 1920), i.e. after 1.9-3.1
phone screens. At 1280×900 it starts at 942-1493 px (median 1186): below the first screen
on every sampled page too, but there the on-this-page box is in the right margin. Order on
the phone (T4 example, `shots/top-T4-375.png`): navbar 54 → on-this-page 91 → title block
272 → header rows 869 (Course 92, Methods 61, Difficulty 61, What you'll learn 490,
Previous 61, Next 61 approx.) → disclosure summary 71 → completion box 190 → prose. The
header rows are the largest part everywhere (685-1113 px); "What you'll learn" alone is
275-948 px (T7 918, T8 948 in `wide.json`), Previous/Next 120-185 px (repeated at the foot).

### 3.2 Where each part comes from (verified)

| Part | Generated by | Styled by |
|---|---|---|
| On-this-page box above the title | Quarto TOC (`toc: true`), moved into a row above the content below 768 px | `site/assets/site.css:2656-2715` (F127 reading column) |
| Title + description | Quarto title block from front-matter `title`, `description` | `site.css:2633-2639` |
| Capstone kind line | `LessonHeader._capstone_kind` `path.py:1170-1184` | `site.css` capstone rules (~2720 ff.) |
| Header rows + closed disclosure | `LessonHeader.markdown` `path.py:1107-1168` (F174: visible Course, Methods, Difficulty, What you'll learn, Previous, Next; rest in `<details>`), filled after render by `pbc.authoring.context` | `site.css:225-287`, `:2720` ff.; one column below 576 px (`site.css:253-264`) |
| Completion box | `progress_markup` `src/pbc/authoring/progress.py:58-90` (`#learner-panel`, line 85), enhanced by `site/learner/progress.js` | `site.css` learner-panel rules |

### 3.3 Central options (listed, not chosen)

1. **Outcomes behind a disclosure on small screens** ("What you'll learn" collapsed, like the
   menu of F158: `<details open>` closed by a script below a breakpoint). Touches
   `path.py` (markup) and CSS; tests that pin the visible rows: `tests/unit/test_lesson_header.py:25,47-73`
   (`SHOWN`), `tests/e2e/test_learning_path.py:240-256` (visible `dt`s), `tests/unit/test_learning_path.py`
   header fixtures. Saves ~275-950 px. Level 3 (assertion changes; F174 decision reversed in part).
2. **Previous/Next only at the foot on a phone** (hide the two header rows below 576 px with
   CSS; the pager repeats them). CSS only, Level 2; saves ~120-185 px. The e2e test reads
   `inner_texts` at desktop width, so it would likely still pass (not verified).
3. **Compact Course/Methods/Difficulty** on one line on a phone (CSS grid or inline `dt`/`dd`).
   CSS only, saves ~100-150 px.
4. **Completion box moved** to the end (beside the pager) or made a one-line control. Touches
   `progress.py` placement or CSS order; `tests/e2e/test_learner_state.py` may pin the
   position (not checked in detail). Saves ~190 px.
5. **On-this-page box** placed after the header or collapsed into a `<details>` on a phone.
   CSS (`site.css:2656-2715`) or a small markup change; saves 91-190 px.
6. **Shorter descriptions** (a length rule for front-matter `description`; capstones are
   428-459 px). Per-lesson edits; `description` appears on cards/atlas, so `--base`; not central.

Options 2, 3 and 5 together are CSS-only and would recover roughly 300-500 px; only 1 and 4
reach the large parts. (Estimates from the measured heights; not tried.)

---

## 4. Wide tables and wide content on a phone

### 4.1 Measurements at 375 px (verified; `wide.py`, 23 pages: the 15 above plus T1-T3, T5, T6, T10, T7, T8)

Column width 318 px on every page; document `scrollWidth` 375 on every page (no page-level
overflow, as the e2e check `tests/e2e/test_built_site.py:69-73` requires).

- **Tables:** 80 of 103 result tables are wider than the column (78 %). Widths up to 1026 px
  (T7 dataset artefacts, 4 columns, **0 columns fully visible**). Typical: 7-8 columns, 3
  visible (T0 kinetic theory 685 px; T4 exact check 712, magnetisation 564; T9 engines 706;
  T10 717 and 721; T11 13 of 14 tables wide, up to 808 px; AE7 5 of 5; MAT2 779; AST4 712).
- **Captions:** all wide tables have the caption **inside** the scroll box with the table's
  width, so the caption text is cut at the right edge mid-sentence until scrolled
  (`shots/wide-T4-exact-check-375.png`, `shots/wide-T9-table0-375.png`).
- **Cue:** no shadow, fade or icon; in the headless Chromium screenshots no scrollbar is
  visible; `scrollbar-color` is set to the rule grey (`site.css:778-783`). On touch phones
  overlay scrollbars appear only while scrolling (judgement, not measured on a device).
- **Display equations:** 32 of 109 wider than the column (e.g. T5 velocity Verlet 614 px, T6 564,
  EM4 665, Q5 575, AST4 586, L1 567); each scrolls in its `.display-math` box (`site.css:142-150`,
  made focusable by `site/_filters/scroll-regions.lua`), also without a cue.
- **Code listings:** 433 of 445 listings scroll sideways (max width 1120 px, T10); standard for
  ~80-character lines in a 318 px column.

### 4.2 Where the markup and CSS come from (verified)

`experiment.table(...)` (`src/pbc/experiment.py:192-212`) → `pbc.authoring.tables.table` →
`table_markup` (`src/pbc/authoring/tables.py:41-75`): `<div class="table-scroll" role="region"
tabindex="0" aria-label=caption><table class="result-table"><caption>…`. Claims' tables
use the same wrapper (`src/pbc/authoring/evidence.py:462`). CSS: `site.css:1579-1640`
(`.table-scroll { overflow-x: auto }`, cell padding `0.25rem 1rem`, i.e. 32 px of
horizontal padding per column). 684 `.table(` calls in lesson pages; every result table on
the site shares this one function and one CSS block, so the problem is fully central.

### 4.3 Central options (listed, not chosen)

| Option | Touches | Tests | Level |
|---|---|---|---|
| a. Visible scroll affordance (edge shadow via `background-attachment: local`, or a right-edge fade) on `.table-scroll`, `.display-math`, `div.sourceCode` | `site.css` only | none found | 2, full run |
| b. Tighter cells below a breakpoint (padding 1rem → 0.5rem or 0.25rem) | `site.css:1617-1621` | none | 2 (would bring some 4-5-column tables within the column; not measured) |
| c. Sticky first column (`th/td:first-child { position: sticky; left: 0 }`) | `site.css` | none | 2 |
| d. Caption kept visible: CSS (`caption` sticky at left with the box's width; untested in browsers) or markup (caption before the scroll box, e.g. a `<figure>`/`<figcaption>`) | CSS, or `tables.py` + `evidence.py` | markup route: `tests/unit/test_tables.py:62-67` asserts the caption is in the table; `tests/e2e/test_built_site.py:299` selector `.table-scroll table.result-table` | 2 (CSS) / 3 (assertion change) |
| e. Stacked (card) layout below a breakpoint | `tables.py` (a `data-label` per cell) + CSS; every lesson page's bytes change | `tests/unit/test_tables.py` markup asserts | 3 likely; largest |
| f. Equations: the existing `equation-pair` rule (`site.css:152-171`) only helps coupled formulas; long single equations need per-equation splitting | lesson sources | – | per lesson, not central |

---

## 5. Figure style drift

### 5.1 How to tell mechanically (verified)

- A figure in the current language opts in inside its `draw_` function with `with
  figure_style():` and returns `finish(fig)` (`src/pbc/figure_language.py:1-60`;
  `docs/authoring.md:1095-1115`). Width `WIDTH = 4.1` in, text ≥ `MIN_TEXT` 11 pt.
- The audited set is `SAMPLES` (6) + `ROLLOUT` (116) in `src/pbc/figure_audit.py:62, 94`;
  `tests/unit/test_figure_language.py:135-165` pins the 116 and asserts each module contains
  `figure_style()` and `finish(`; four figures are deliberately left out (lines 149-157).
- The old form: `plt.subplots(figsize=(6.4, 3.6))` etc. under `FIGURE_SETTINGS`
  (`src/pbc/experiment.py:47`: dpi 96, shown at half pixel size), default Matplotlib text.
  Estimate (derived, not measured with `figure_audit`): a 6.4 in figure is ~614 CSS px wide,
  scaled to ~306 px on a 375 px phone (factor ~0.5), so 10 pt tick labels become ~6.7 CSS px
  (the language's floor is 9 px at 320 px).
- `fig-status` (the status label in the caption) records the scientific status of a figure,
  not its style; it does not distinguish old from new.

### 5.2 Counts (verified by static scan; heuristic noted)

- Over `src/pbc`: 167 `draw_*` functions use `figure_style` (91 modules); **142 draw with
  Matplotlib without it (76 modules)**. Most common old size `figsize=(6.4, 3.6)` (41).
- Per lesson (draw functions of each lesson's experiment module): 43 lessons draw only
  old-form figures, 29 mix old and new, 55 are new-only or have no Matplotlib figure of the
  old form. The all-old list includes M1-M6, M10, M12, M15, M16, RR4, T0, T1, T2, T4, T7, T8,
  W7, W8, EM1, EM7, FL1, FL7-FL10, Q4, Q5, Q7, Q8, AST8, AST9, MAT5, MAT6, RR5, AI6, SA8,
  MD9, L1 and four Lean lessons (`figs.py`; a draw function was classed old when it calls
  `subplots`/`plt.figure`/`Figure(` and not `figure_style`).
- Of 331 figure cells (`#| label: fig-…`) in lessons, 130 are in the audited language; the
  rest include non-Matplotlib figures (diagrams, widget stills), so this count over-states
  the old form; the draw-function count above is the better measure.
- Measured-data labs keep the Okabe-Ito colours by rule, but their `draw_` functions can
  still opt in for size and type; T7's three do not (`soil_temperature_measurements.py:479-646`, figsizes 6.0-6.8 in).

### 5.3 Central or per figure? (judgement)

The style is already central (one module, one opt-in line), but the migration is **per
figure**: each `draw_` must be moved into `figure_style()`, given `figsize(kind)`, its
legend rules applied, re-audited (`figure_audit`), and added to `ROLLOUT` with the test.
It changes figure bytes, so each affected lesson re-executes (targeted/--base, or full if
done in one sweep). F171 did exactly this for 116 figures; ~140 remain. No CSS change can
fix raster text. This is a feature-sized batch (an "F171 phase 3"), not a central switch.

---

## 6. Fit with F127 part 2 (Issue #675, `.agents/plans/675-rollout-plan.md`)

Verified scope of part 2: the eight supporting pages in the reading-column language and the
introductions' measure (section 3, lines 222-250), and **the owner's final visual
acceptance at 1280, 768 and 375 px on representative pages including the pilot lesson,
the lesson types, FL10 and SA9; "What the owner asks for is applied in part 2 before its
merge"** (section 4, lines 252-270); one full run in CI (line 280); Level 2, 3 if an
existing assertion changes (risk table, lines 322-332); criteria 2, 3, 4, 6, 7 (lines
354-367). Part 1 merged as b0852e6 (#684). F160 is sequenced after part 2 (line 315).
The plan states that lessons keep "the header of F174" unchanged (line 91-92) and that no
lesson's teaching changes.

| Item | Inside part 2 as written? | Files | Tests that would change | Level | Size (judgement) |
|---|---|---|---|---|---|
| 1. Order / navigation (pager vs curriculum, header count, prose sentences) | **No.** Not visual; touches the learning-path model and ADR 013 d8 / ADR 008 d2. | Central fix options: (a) make `_key`/pager follow the curriculum (courses' slots, then paths, then unslotted) in `path.py:579-582, 898-909`, or a course/path-aware `previous_and_next`; (b) add a source check that within a strand the `order` of course slots follows the curriculum, and renumber `order` in 7 strands (front matter of ~25 lessons); (c) header count from the slot's home (`path.py:1110-1113`). Plus the thermodynamics curriculum line, 2 intro paragraphs (thermodynamics; fluids/waves/quantum need a decision), and the ~10 prose sentences of 1.5. | (a): `tests/unit/test_learning_path.py:167-173`, `tests/integration/test_context.py:285-322`, `tests/unit/test_lesson_header.py:76-92`, `tests/e2e/test_learning_path.py:331-356`; (c): `tests/e2e/test_learning_path.py:265-268`, `tests/unit/test_learning_path.py:421,478`, `tests/integration/test_lesson_template.py:193-198`; ADR amendment for (a). | (a)/(c) **3** (ADR protected, assertion changes); (b) 2 with `--base`/full; thermodynamics option A alone **2**, full run | Limited central correction. (c) and the thermodynamics line are small; (b) is mechanical but touches many front matters; (a) is a design change of a documented decision. |
| 3. Metadata above the prose on a phone | **Partly.** The 375 px acceptance of lessons is in part 2, and CSS adjustments the owner asks for fit "without changing its nature" (options 2, 3, 5). Changing the header's visible rows or moving the completion box changes F174 markup the plan promised to keep. | `site/assets/site.css` (CSS options); `path.py` `LessonHeader.markdown`, `progress.py` (markup options) | CSS: none found; markup: `test_lesson_header.py:25,47-73`, `tests/e2e/test_learning_path.py:240-256,361`, possibly `tests/e2e/test_learner_state.py` | CSS 2; markup 3 | CSS part small; markup part a limited central correction |
| 4. Wide tables / equations | **Can be added** as CSS (options a, b, c, CSS variant of d): same shared CSS file, same full run, same acceptance. Markup variants (d via `tables.py`, e) go beyond a restyle. | `site.css:142-150, 778-783, 1579-1640`; markup: `src/pbc/authoring/tables.py:41-75`, `evidence.py:462` | CSS: none; markup: `tests/unit/test_tables.py:62-67`, `tests/e2e/test_built_site.py:299` | CSS 2; markup 3 | small (CSS); medium (stacked layout) |
| 5. Figure style | **No.** Per-figure code in ~76 experiment modules, re-execution of ~70 lessons, audit list and test; not layout. | experiment modules, `figure_audit.py` ROLLOUT, `tests/unit/test_figure_language.py` (count 116 → n) | the count assertion at `test_figure_language.py:144` changes (Level 3 trigger unless written as a new test) | 2-3 | Large; its own batch (F171-style), not compatible with a frozen scope unless limited to the figures F160 flags |

Judgement in one line each: item 1 needs one limited central correction (at minimum the
header count, the thermodynamics curriculum line, a within-strand order check with the
renumbering it forces, and the ~10 sentences), outside F127; item 3 splits into a CSS part
that fits part 2's acceptance and a markup part that would reverse part of F174; item 4's
CSS remedies fit part 2 without changing its nature; item 5 is per-figure work outside F127.

---

## What could not be verified

- No local build was made: the effects of the CSS options (sticky caption, sticky column,
  hiding header rows) are untested; their savings are estimates from measured heights.
- Scrollbar visibility on real iOS/Android devices (headless Chromium only).
- Whether `tests/e2e/test_learner_state.py` pins the completion box's position (not read in detail).
- The legibility of old figures was estimated from figure sizes and defaults, not measured with
  `pbc.figure_audit` (no lesson experiments were run).
- The figure census is a static source scan; draw functions not called by any page, or
  shared helpers, may be counted.
- The referents of the order-dependent sentences were read from context; a few (MD4, AE1)
  admit another reading.
- The thermodynamics intro "list position" for a reorder was derived from the code, not rendered.

---

## Appendix: per-course and per-path order tables (computed with `LearningPath`, 094f0c1)

Columns: sequence position (curriculum), the header's "lesson N of M" (front-matter course),
front-matter `order`, pager Previous/Next, the neighbours in the sequence, the position in the
introduction's lesson list (capstone moved last) and in its "order" prose, and whether the
pager equals the sequence. For path lessons the header column is the course count the header
shows; the path position is in the closed "Slot" row.


#### Course `mechanics` (17 slots; header denominator 56)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | `mechanics/01-kinematics-as-a-program` | 1 | 1 of 56 | 1 | none | M2 | – / M2 | 1 | 1 | yes |
| M2 | `mechanics/02-newtons-laws` | 2 | 2 of 56 | 2 | M1 | M3 | M1 / M3 | 2 | 2 | yes |
| M3 | `mechanics/03-projectile-motion-with-drag` | 3 | 3 of 56 | 3 | M2 | M4 | M2 / M4 | 3 | 3 | yes |
| M4 | `mechanics/04-harmonic-oscillator` | 4 | 4 of 56 | 4 | M3 | M5 | M3 / M5 | 4 | 4 | yes |
| M5 | `mechanics/05-numerical-integrators` | 5 | 5 of 56 | 5 | M4 | M6 | M4 / M6 | 5 | 5 | yes |
| M6 | `mechanics/06-energy-conservation` | 6 | 6 of 56 | 6 | M5 | M7 | M5 / M7 | 6 | 6 | yes |
| M7 | `mechanics/07-momentum-and-collisions` | 7 | 7 of 56 | 7 | M6 | M8 | M6 / M8 | 7 | 7 | yes |
| M8 | `mechanics/08-kepler-orbit` | 8 | 8 of 56 | 8 | M7 | SA2 | M7 / M9 | 8 | 8 | **no** |
| M9 | `mechanics/13-double-pendulum-chaos` | 9 | 9 of 56 | 13 | MD2 | M10 | M8 / M10 | 9 | 9 | **no** |
| M10 | `mechanics/14-lagrangian-mechanics` | 10 | 10 of 56 | 14 | M9 | M11 | M9 / M11 | 10 | 11 | yes |
| M11 | `mechanics/15-hamiltonian-mechanics` | 11 | 11 of 56 | 15 | M10 | M12 | M10 / M12 | 11 | 12 | yes |
| M12 | `mechanics/16-resonance` | 12 | 12 of 56 | 16 | M11 | M13 | M11 / M13 | 12 | 13 | yes |
| M13 | `mechanics/17-many-body-gravitation` | 13 | 13 of 56 | 17 | M12 | M14 | M12 / M14 | 13 | 14 | yes |
| M14 | `mechanics/18-nonlinear-dynamics-and-bifurcations` | 14 | 14 of 56 | 18 | M13 | M17 | M13 / M17 | 14 | 10 | yes |
| M17 | `mechanics/19-rotational-motion` | 15 | 15 of 56 | 19 | M14 | M15 | M14 / M15 | 15 | 15 | yes |
| M15 | `mechanics/20-pendulum-measurements` | 16 | 16 of 56 | 20 | M17 | SA1 | M17 / M16 | 16 | – | **no** |
| M16 | `mechanics/11-gravitational-wave-strain` | 17 | 17 of 56 | 11 | RR4 | MD2 | M15 / – | 17 | – | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 4 of 17 lessons.

#### Course `thermodynamics` (12 slots; header denominator 12)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| T0 | `agents-abm/01-particles-in-a-box` | 1 | 1 of 12 | 1 | AE7 | L1 | – / T1 | 1 | 1 | **no** |
| T1 | `thermodynamics/01-random-walks-and-diffusion` | 2 | 2 of 12 | 1 | RR7 | T2 | T0 / T2 | 2 | 2 | **no** |
| T2 | `thermodynamics/02-kinetic-theory-of-gases` | 3 | 3 of 12 | 2 | T1 | T3 | T1 / T3 | 3 | 3 | yes |
| T3 | `thermodynamics/03-entropy-from-ensembles` | 4 | 4 of 12 | 3 | T2 | T4 | T2 / T4 | 4 | 4 | yes |
| T4 | `thermodynamics/04-ising-model-and-phase-transitions` | 5 | 5 of 12 | 4 | T3 | T5 | T3 / T5 | 5 | 5 | yes |
| T5 | `thermodynamics/05-molecular-dynamics` | 6 | 6 of 12 | 5 | T4 | T9 | T4 / T6 | 6 | 6 | **no** |
| T6 | `thermodynamics/07-heat-conduction-and-diffusion` | 7 | 7 of 12 | 7 | T9 | T10 | T5 / T9 | 7 | 7 | **no** |
| T9 | `thermodynamics/06-heat-engines-and-thermodynamic-cycles` | 8 | 8 of 12 | 6 | T5 | T6 | T6 / T10 | 8 | 9 | **no** |
| T10 | `thermodynamics/08-from-finite-differences-to-finite-elements` | 9 | 9 of 12 | 8 | T6 | T11 | T9 / T11 | 9 | 8 | **no** |
| T11 | `thermodynamics/09-thermal-engineering-of-an-ai-accelerator` | 10 | 10 of 12 | 9 | T10 | T7 | T10 / T7 | 12 | 10 | yes |
| T7 | `thermodynamics/10-soil-temperature-measurements` | 11 | 11 of 12 | 10 | T11 | T8 | T11 / T8 | 10 | – | yes |
| T8 | `thermodynamics/11-brownian-motion-tracking` | 12 | 12 of 12 | 11 | T7 | W1 | T7 / – | 11 | – | yes |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 6 of 12 lessons.

#### Course `waves` (9 slots; header denominator 9)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| W1 | `waves/01-the-wave-equation` | 1 | 1 of 9 | 1 | T8 | W2 | – / W2 | 1 | 1 | yes |
| W2 | `waves/02-interference-and-resonance` | 2 | 2 of 9 | 2 | W1 | W9 | W1 / W3 | 2 | 2 | **no** |
| W3 | `waves/04-refraction-and-snells-law` | 3 | 3 of 9 | 4 | W9 | W4 | W2 / W4 | 3 | 4 | **no** |
| W4 | `waves/05-polarisation-and-maluss-law` | 4 | 4 of 9 | 5 | W3 | W5 | W3 / W5 | 4 | 5 | yes |
| W5 | `waves/06-diffraction-and-imaging` | 5 | 5 of 9 | 6 | W4 | W6 | W4 / W6 | 5 | 6 | yes |
| W6 | `waves/07-inverse-optics` | 6 | 6 of 9 | 7 | W5 | W8 | W5 / W9 | 6 | 7 | **no** |
| W9 | `waves/03-sound-and-the-doppler-effect` | 7 | 7 of 9 | 3 | W2 | W3 | W6 / W7 | 7 | 3 | **no** |
| W7 | `waves/09-lycopodium-diffraction-lab` | 8 | 8 of 9 | 9 | W8 | EM1 | W9 / W8 | 8 | – | **no** |
| W8 | `waves/08-wave-flume-lab` | 9 | 9 of 9 | 8 | W6 | W7 | W7 / – | 9 | – | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 6 of 9 lessons.

#### Course `electromagnetism` (9 slots; header denominator 15)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| EM1 | `electromagnetism/01-electric-fields-and-potential` | 1 | 1 of 15 | 1 | W7 | EM2 | – / EM2 | 1 | 1 | yes |
| EM2 | `electromagnetism/02-charged-particles-in-fields` | 2 | 2 of 15 | 2 | EM1 | EM3 | EM1 / EM3 | 2 | 2 | yes |
| EM3 | `electromagnetism/03-faradays-law-and-induction` | 3 | 3 of 15 | 3 | EM2 | EM4 | EM2 / EM4 | 3 | 3 | yes |
| EM4 | `electromagnetism/04-maxwells-equations-and-fdtd` | 4 | 4 of 15 | 4 | EM3 | EM5 | EM3 / EM5 | 4 | 4 | yes |
| EM5 | `electromagnetism/05-rlc-circuits-and-resonance` | 5 | 5 of 15 | 5 | EM4 | EM6 | EM4 / EM6 | 5 | 5 | yes |
| EM6 | `electromagnetism/06-waveguides-and-antenna-basics` | 6 | 6 of 15 | 6 | EM5 | EM9 | EM5 / EM7 | 6 | 6 | **no** |
| EM7 | `electromagnetism/09-microwave-sparameter-lab` | 7 | 7 of 15 | 9 | EM8 | SA3 | EM6 / EM8 | 7 | – | **no** |
| EM8 | `electromagnetism/08-rlc-circuit-measurements` | 8 | 8 of 15 | 8 | EM9 | EM7 | EM7 / EM9 | 8 | – | **no** |
| EM9 | `electromagnetism/07-adaptive-phased-array-beam-steering` | 9 | 9 of 15 | 7 | EM6 | EM8 | EM8 / – | 9 | 7 | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 4 of 9 lessons.

#### Course `fluids` (10 slots; header denominator 10)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| FL1 | `fluids/01-advection-and-diffusion` | 1 | 1 of 10 | 1 | SA6 | FL4 | – / FL2 | 1 | 1 | **no** |
| FL2 | `fluids/05-navier-stokes-fundamentals` | 2 | 2 of 10 | 5 | FL5 | FL3 | FL1 / FL3 | 2 | 6 | **no** |
| FL3 | `fluids/06-vortex-formation-and-flow-around-obstacles` | 3 | 3 of 10 | 6 | FL2 | FL6 | FL2 / FL4 | 3 | 7 | **no** |
| FL4 | `fluids/02-shock-waves-and-burgers-equation` | 4 | 4 of 10 | 2 | FL1 | FL9 | FL3 / FL9 | 4 | 3 | **no** |
| FL9 | `fluids/03-finite-volume-methods-and-conservation-laws` | 5 | 5 of 10 | 3 | FL4 | FL5 | FL4 / FL5 | 5 | 4 | yes |
| FL5 | `fluids/04-shallow-water-equations` | 6 | 6 of 10 | 4 | FL9 | FL2 | FL9 / FL6 | 6 | 5 | **no** |
| FL6 | `fluids/07-particle-based-fluid-simulation` | 7 | 7 of 10 | 7 | FL3 | FL8 | FL5 / FL7 | 7 | 8 | **no** |
| FL7 | `fluids/09-cylinder-wake-piv-lab` | 8 | 8 of 10 | 9 | FL8 | FL10 | FL6 / FL8 | 8 | – | **no** |
| FL8 | `fluids/08-turbulent-boundary-layer-measurements` | 9 | 9 of 10 | 8 | FL6 | FL7 | FL7 / FL10 | 9 | – | **no** |
| FL10 | `fluids/10-reconstructing-the-2025-kamchatka-tsunami` | 10 | 10 of 10 | 10 | FL7 | Q1 | FL8 / – | 10 | – | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 9 of 10 lessons.

#### Course `quantum` (8 slots; header denominator 8)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| Q1 | `quantum/01-the-schrodinger-equation` | 1 | 1 of 8 | 1 | FL10 | Q2 | – / Q2 | 1 | 1 | yes |
| Q2 | `quantum/02-quantum-tunnelling` | 2 | 2 of 8 | 2 | Q1 | Q3 | Q1 / Q3 | 2 | 3 | yes |
| Q3 | `quantum/03-the-quantum-harmonic-oscillator` | 3 | 3 of 8 | 3 | Q2 | Q4 | Q2 / Q4 | 3 | 4 | yes |
| Q4 | `quantum/04-spin-and-stern-gerlach` | 4 | 4 of 8 | 4 | Q3 | Q5 | Q3 / Q5 | 4 | 6 | yes |
| Q5 | `quantum/05-quantum-entanglement` | 5 | 5 of 8 | 5 | Q4 | Q6 | Q4 / Q6 | 5 | 7 | yes |
| Q6 | `quantum/06-open-quantum-systems` | 6 | 6 of 8 | 6 | Q5 | Q8 | Q5 / Q7 | 6 | 8 | **no** |
| Q7 | `quantum/08-atomic-spectroscopy` | 7 | 7 of 8 | 8 | Q8 | AST1 | Q6 / Q8 | 7 | 10 | **no** |
| Q8 | `quantum/07-quantum-measurement-statistics` | 8 | 8 of 8 | 7 | Q6 | Q7 | Q7 / – | 8 | 9 | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 3 of 8 lessons.

#### Course `astrophysics` (10 slots; header denominator 11)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| AST1 | `astrophysics/01-the-three-body-problem` | 1 | 1 of 11 | 1 | Q7 | AST2 | – / AST2 | 1 | 1 | yes |
| AST2 | `astrophysics/02-modified-gravity` | 2 | 2 of 11 | 2 | AST1 | AST3 | AST1 / AST3 | 2 | 2 | yes |
| AST3 | `astrophysics/03-gravitational-lensing` | 3 | 3 of 11 | 3 | AST2 | AST10 | AST2 / AST10 | 3 | 3 | yes |
| AST10 | `astrophysics/04-special-relativity` | 4 | 4 of 11 | 4 | AST3 | AST4 | AST3 / AST4 | 4 | 4 | yes |
| AST4 | `astrophysics/05-relativistic-orbits` | 5 | 5 of 11 | 5 | AST10 | AST5 | AST10 / AST5 | 5 | 5 | yes |
| AST5 | `astrophysics/06-cosmic-expansion` | 6 | 6 of 11 | 6 | AST4 | AST6 | AST4 / AST6 | 6 | 6 | yes |
| AST6 | `astrophysics/07-gravitational-wave-chirp` | 7 | 7 of 11 | 7 | AST5 | AST7 | AST5 / AST7 | 7 | 7 | yes |
| AST7 | `astrophysics/08-exoplanet-transit` | 8 | 8 of 11 | 8 | AST6 | AST8 | AST6 / AST8 | 8 | 9 | yes |
| AST8 | `astrophysics/09-exoplanet-light-curves` | 9 | 9 of 11 | 9 | AST7 | AST9 | AST7 / AST9 | 9 | 10 | yes |
| AST9 | `astrophysics/10-galaxy-rotation-curves` | 10 | 10 of 11 | 10 | AST8 | MAT1 | AST8 / – | 10 | 11 | yes |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 0 of 10 lessons.

#### Course `materials` (6 slots; header denominator 6)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| MAT1 | `materials/01-crystal-lattices-and-phonons` | 1 | 1 of 6 | 1 | AST9 | MAT2 | – / MAT2 | 1 | 1 | yes |
| MAT2 | `materials/02-electronic-band-structure` | 2 | 2 of 6 | 2 | MAT1 | MAT3 | MAT1 / MAT3 | 2 | 2 | yes |
| MAT3 | `materials/03-elasticity-and-deformation` | 3 | 3 of 6 | 3 | MAT2 | MAT4 | MAT2 / MAT4 | 3 | 4 | yes |
| MAT4 | `materials/04-defects-and-material-properties` | 4 | 4 of 6 | 4 | MAT3 | MAT6 | MAT3 / MAT5 | 4 | 6 | **no** |
| MAT5 | `materials/06-xray-diffraction-lab` | 5 | 5 of 6 | 6 | MAT6 | SA5 | MAT4 / MAT6 | 5 | 9 | **no** |
| MAT6 | `materials/05-stress-strain-measurements` | 6 | 6 of 6 | 5 | MAT4 | MAT5 | MAT5 / – | 6 | 10 | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 3 of 6 lessons.

#### Path `reasoning` (9 core slots + 2 extensions)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| SA1 | `mechanics/21-experiment-specification` | 1 | 18 of 56 | 21 | M15 | RR1 | – / SA2 | 1 | 1 | **no** |
| SA2 | `mechanics/09-verifying-scientific-code` | 2 | 19 of 56 | 9 | M8 | RR4 | SA1 / SA3 | 2 | 2 | **no** |
| SA3 | `electromagnetism/10-simulators-and-instruments` | 3 | 10 of 15 | 10 | EM7 | SA4 | SA2 / SA4 | 3 | 3 | **no** |
| SA4 | `electromagnetism/11-measurement-quality` | 4 | 11 of 15 | 11 | SA3 | SA6 | SA3 / SA5 | 4 | 4 | **no** |
| SA5 | `agents-llm/01-an-agent-runs-an-experiment` | 5 | 20 of 56 | 1 | MAT5 | SA7 | SA4 / SA6 | 5 | 5 | **no** |
| SA6 | `electromagnetism/12-measurement-campaigns` | 6 | 12 of 15 | 12 | SA4 | FL1 | SA5 / SA7 | 6 | 6 | **no** |
| SA7 | `agents-llm/02-a-counterexample-hunter` | 7 | 21 of 56 | 2 | SA5 | RR5 | SA6 / SA8 | 7 | 7 | **no** |
| SA8 | `agents-llm/17-interpretable-physics-explanations` | 8 | 22 of 56 | 17 | AI6 | MD5 | SA7 / SA9 | 8 | 8 | **no** |
| SA9 | `agents-llm/25-autonomous-physics-lab` | 9 | 13 of 15 | 25 | AE6 | RR8 | SA8 / AI6 | 9 | – | **no** |
| AI6 | `agents-llm/16-multimodal-physics-reasoning` | 10 | 23 of 56 | 16 | D5 | SA8 | SA9 / – | 10 | 9 | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 10 of 10 lessons.

#### Path `law-discovery` (10 core slots + 4 extensions)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| MD1 | `agents-llm/06-prior-knowledge-in-discovery` | 1 | 24 of 56 | 6 | D1 | D3 | – / MD2 | 1 | 1 | **no** |
| MD2 | `mechanics/12-inverse-physics-parameter-discovery` | 2 | 25 of 56 | 12 | M16 | M9 | MD1 / MD3 | 2 | 2 | **no** |
| MD3 | `agents-llm/08-symbolic-regression` | 3 | 26 of 56 | 8 | D3 | MD4 | MD2 / MD4 | 3 | 3 | **no** |
| MD4 | `agents-llm/09-discovering-differential-equations` | 4 | 27 of 56 | 9 | MD3 | equations-from-noisy-trajectories | MD3 / MD5 | 4 | 4 | **no** |
| MD5 | `agents-llm/18-discovery-under-noise` | 5 | 28 of 56 | 18 | SA8 | MD6 | MD4 / MD6 | 5 | 5 | **no** |
| MD6 | `agents-llm/19-hidden-variables` | 6 | 29 of 56 | 19 | MD5 | MD9 | MD5 / MD7 | 6 | 6 | **no** |
| MD7 | `agents-llm/11-discovering-conservation-laws` | 7 | 30 of 56 | 11 | equations-from-noisy-trajectories | AE2 | MD6 / MD8 | 7 | 7 | **no** |
| MD8 | `agents-llm/04-an-experimental-design-agent` | 8 | 31 of 56 | 4 | RR5 | D1 | MD7 / MD9 | 8 | 8 | **no** |
| MD9 | `agents-llm/20-generalisation-to-unseen-systems` | 9 | 32 of 56 | 20 | MD6 | AE1 | MD8 / MD10 | 9 | 9 | **no** |
| MD10 | `agents-llm/27-system-discovery-lab` | 10 | 14 of 15 | 27 | RR8 | AE7 | MD9 / D1 | 10 | – | **no** |
| D1 | `agents-llm/05-discovering-a-force-law` | 11 | 33 of 56 | 5 | MD8 | MD1 | MD10 / D3 | 11 | 10 | **no** |
| D3 | `agents-llm/07-a-modified-force-law` | 12 | 34 of 56 | 7 | MD1 | MD3 | D1 / D4 | 12 | – | **no** |
| D4 | `agents-llm/14-discovering-gravity` | 13 | 35 of 56 | 14 | AE3 | D5 | D3 / D5 | 13 | – | **no** |
| D5 | `agents-llm/15-unknown-physical-worlds` | 14 | 11 of 11 | 15 | D4 | AI6 | D4 / – | 14 | 11 | yes |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 13 of 14 lessons.

#### Path `benchmarking` (7 core slots + 0 extensions)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| AE1 | `agents-llm/21-defining-scientific-quality` | 1 | 36 of 56 | 21 | MD9 | AE4 | – / AE2 | 1 | – | **no** |
| AE2 | `agents-llm/12-interactive-discovery-benchmarks` | 2 | 37 of 56 | 12 | MD7 | AE3 | AE1 / AE3 | 2 | – | **no** |
| AE3 | `agents-llm/13-agent-versus-non-agent-baselines` | 3 | 38 of 56 | 13 | AE2 | D4 | AE2 / AE4 | 3 | – | **no** |
| AE4 | `agents-llm/22-independent-scoring-and-sealed-evaluation` | 4 | 39 of 56 | 22 | AE1 | AE5 | AE3 / AE5 | 4 | – | **no** |
| AE5 | `agents-llm/23-robustness-and-statistical-uncertainty` | 5 | 40 of 56 | 23 | AE4 | AE6 | AE4 / AE6 | 5 | – | yes |
| AE6 | `agents-llm/24-failure-analysis-and-reviewer-evaluation` | 6 | 41 of 56 | 24 | AE5 | SA9 | AE5 / AE7 | 6 | – | **no** |
| AE7 | `agents-llm/28-scientific-agent-testbench` | 7 | 42 of 56 | 28 | MD10 | T0 | AE6 / – | 7 | – | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 6 of 7 lessons.

#### Path `autonomous-research` (8 core slots + 1 extensions)

| Slot | Directory (strand/dir) | Sequence pos. | Header "lesson N of M" | FM `order` | Pager Previous | Pager Next | Sequence prev / next | Intro list | Intro prose | Pager = sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| RR1 | `mechanics/22-generating-and-selecting-research-ideas` | 1 | 43 of 56 | 22 | SA1 | RR2 | – / RR2 | 1 | 1 | yes |
| RR2 | `mechanics/23-from-question-to-research-plan` | 2 | 44 of 56 | 23 | RR1 | RR3 | RR1 / RR3 | 2 | 2 | yes |
| RR3 | `mechanics/24-literature-and-evidence-maps` | 3 | 45 of 56 | 24 | RR2 | RR6 | RR2 / RR4 | 3 | 3 | **no** |
| RR4 | `mechanics/10-automated-analysis-pipelines` | 4 | 46 of 56 | 10 | SA2 | M16 | RR3 / RR5 | 4 | 4 | **no** |
| RR5 | `agents-llm/03-three-reviewers` | 5 | 47 of 56 | 3 | SA7 | MD8 | RR4 / RR6 | 5 | 5 | **no** |
| RR6 | `mechanics/25-discrepancies-and-follow-up-experiments` | 6 | 48 of 56 | 25 | RR3 | RR7 | RR5 / RR7 | 6 | 6 | **no** |
| RR7 | `mechanics/26-checkable-reports-and-research-memory` | 7 | 49 of 56 | 26 | RR6 | T1 | RR6 / RR8 | 7 | 7 | **no** |
| RR8 | `agents-llm/26-scientific-research-workspace` | 8 | 15 of 15 | 26 | SA9 | MD10 | RR7 / – | 8 | – | **no** |

Interior disagreements (ignoring the first lesson's Previous and the last lesson's Next, which by design leave the sequence): 6 of 8 lessons.
