# F160 assessment: Condensed matter and materials (6 lessons)

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the reader's full records.

## 1. Compact triage summary

The reader checked the derivations and numbers by hand wherever the page
allows (dispersion edges and sound speeds, the Bloch centre, the hanging
rod, the Bragg and displacement exercises, MAT5's uncertainty budget,
MAT6's recovery, chord, intercept and true stress): all agree. One
scientific point, optional: MAT3 states Saint-Venant's principle as "same
resultant", where the principle needs the same resultant force and
moment. No separate scientific check was run for this group.

| Lesson | Finding | Class | Priority |
|---|---|---|---|
| MAT6 | **The displayed selection of `draw_elastic_regime` has drifted** (commit `0cdde75` added lines after F176 set it): the page shows axis-formatting lines and fragments from inside calls and hides the offset line, the residual and the `return` the sentence above announces. `docs/authoring.md` and the teaching skill cite this selection as the example to follow | B (the missing check: central) | necessary |
| MAT5 | 296 lines of plotting code on the page (keep the residual lines of `draw_peaks`); the analysis of variance, the autocorrelation check and the slope fit are neither shown nor linked; first observation at 40 % of the page; the page is very long on a phone | B, C | desirable |
| MAT6 | `offset_crossing` (21 lines) is shortened and then narrated in a 150-word paragraph; the first observation comes after the processing | B, A, C | desirable |
| MAT2 | t is both the hopping and the time in one equation; the Heisenberg picture is used and introduced nowhere on the site; how a metal conducts is answered only in Limits; the Bloch table hides its closed-form columns on a phone | A, C | desirable |
| MAT4 | Limits and a displayed listing answer exercise 2 before it is asked | A, B | desirable |
| MAT3 | `fig-plate` in the old style, with a sequential colour map for a signed deviation | D | desirable |
| MAT1 | Ends on a numerical detail with no answer to the opening question; earlier lessons used without being named | A | desirable |

**Recurring patterns:** drawing code shown whole in MAT1 to MAT5 (763
lines; MAT6 links its drawing code, the model for the group); table
formatting in every experiment function; no closing paragraph in MAT1 to
MAT4; `\qquad` equations that scroll on a phone.

**Site findings (central):** the pager runs MAT4, stress-strain, X-ray
against the curriculum's X-ray then stress-strain; both data cards stand
open before the first figure and state the lab's own results (for example
E = 196.3 GPa) before the lab derives them; the course introduction says
"a finite chain" where MAT1 uses a ring.

---

## 2. The reader's records

# F160 assessment: Condensed matter and materials physics (MAT1 to MAT6)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages
`https://taspinar.github.io/physics-by-construction/lessons/materials/<directory>/`
(built from `094f0c1`, as each "Run this experiment" block states) were
fetched as HTML and read as rendered text (executed tables, claim labels,
captions, data cards, generated header and footer). Full-page screenshots
were taken with Playwright (Chromium) at 1280 px and 375 px and read in
clipped parts (crops in `f160-r14/crops/`: the phone opening of MAT1, every
figure of MAT1 to MAT4 at 375 px where it matters, the four MAT5 figures and
the MAT6 elastic-regime figure at both widths, the MAT5 data card, the MAT6
selection of `draw_elastic_regime`, the MAT2 Bloch table on the phone). A
probe measured page height, the height of every listing and figure, the
position of every heading and figure, and every display equation or table
that scrolls sideways at 375 px. Sources: each `index.qmd`;
`src/pbc/materials/{phonons,bands,elasticity,defects,diffraction,stress_strain}.py`
and the six experiment modules in `src/pbc/materials/experiments/` (every
displayed function, every drawing function, and the analysis functions MAT5
does not display: `error_check`, `bottle_check`, `displacement_slopes`); the
history of the MAT6 selection (`git show 3cef0c3`, `b361d89`, `0cdde75`); the
course introduction (rendered `courses/materials/`, source
`site/introductions/materials.yaml`); the neighbours AST9 (galaxy rotation
curves, the curriculum's predecessor of MAT1) and the pager's successor of
MAT5 (`agents-llm/01`, SA5); W2 and the quantum lessons for what MAT1 and
MAT2 take from them.

**Order.** Curriculum order (`site/curriculum.yaml`, used for the records and
the neighbours): MAT1 crystal lattices, MAT2 band structure, MAT3
elasticity, MAT4 defects, MAT5 X-ray diffraction lab (directory `06-`,
front-matter `order: 6`), MAT6 stress-strain lab (directory `05-`, `order:
5`). The pager follows `order` within the strand: MAT4, MAT6, MAT5 (see S1).

**Measured page balance** (code = summed height of all listings, the three
shell blocks of "Run this experiment" included; figures = summed image height):

| Lesson | Height 1280 px | Height 375 px | Code blocks / lines | Code share (desk) | Drawing code shown whole | Figures | Figure share (desk) | Sideways at 375 px (equations / tables) |
|---|---|---|---|---|---|---|---|---|
| MAT1 | 21 497 | 28 049 | 21 / 332 | 41 % | 100 lines (2 functions) | 2 | 5.9 % | 4 / 4 |
| MAT2 | 22 371 | 29 315 | 23 / 354 | 41 % | 124 lines (3) | 3 | 4.9 % | 3 / 4 |
| MAT3 | 22 780 | 29 673 | 23 / 388 | 45 % | 114 lines (2) | 2 | 4.5 % | 3 / 4 |
| MAT4 | 23 776 | 30 848 | 22 / 434 | 46 % | 129 lines (3) | 3 | 5.6 % | 1 / 4 |
| MAT5 | 36 708 | 49 694 | 22 / 554 | 39 % | 296 lines (4) | 4 | 3.9 % | 0 / 7 |
| MAT6 | 27 979 | 40 398 | 31 / 277 | 27 % | none (2 Source links, 1 selection) | 3 | 6.6 % | 0 / 4 |

## Group and site findings

Site findings already known, seen again here (one line each):

- **S1 Navigation (confirmed).** The pager follows the front-matter `order`, the header the curriculum: MAT6's page says "lesson 6 of 6" and its Next is "X-ray diffraction lab" (lesson 5); MAT4's Next is the stress-strain lab, MAT5's Previous is the stress-strain lab and its Next leaves the course for "An agent runs an experiment" (SA5, not the curriculum's next slot SA1). A reader who follows Next reads the labs in the reverse of the course page's and the curriculum's order. MAT1's Previous (Galaxy rotation curves lab) is the curriculum's predecessor. Central: either the two labs' `order` values are swapped to match the curriculum, or the pager follows the curriculum (generated by `previous_and_next`).
- **S2 Opening on a phone.** The first paragraph starts about 1 950 px down on all six (crop `MAT1-phone-open.png`).
- **S3 Wide tables at 375 px.** All six; the worst instances are named under item 10 of each lesson (MAT2's Bloch table, MAT5's reflections and extrapolation tables).
- **S4 Older figure style.** MAT3 `fig-plate` (failed F171's gate, "field shrunk") and MAT4 `fig-arrhenius` (not in F171's rollout) keep `plt.subplots(figsize=(6.6, 5.4))` / `(6.4, 4.0)` without `figure_style`; at 375 px their labels are a few pixels high (crops `MAT3-phone-fig2.png`, `MAT4-phone-fig3.png`). The F171 figures of MAT1 to MAT4 read well on the phone (crop `MAT1-phone-fig1.png`).
- **S5 Data card (confirmed).** In both labs the data card stands open in full between "The measurement" and the first figure (MAT5: 4 640 px from the heading to Figure 1 on the desktop, card plus a 40-line listing; MAT6: 3 780 px) and shows internal words: "Licence: equivalent-permission", the artifact types "processed-measured" and "modelled-reference", "Derived (dossier)", plain-text units ("+-", "degC", "angstrom", "um/m") and a tool path. New in this group: the card's "Uncertainty" entry gives the lab's own results before the lab derives them (MAT5: "the Nelson-Riley intercept is 4.156485 angstrom ... the method's bias is -74 ppm, so the simple analysis does not reach the certified value within U (-82 ppm, 4.3 U ...)"; MAT6: "E = 196.3 +- 1.1 GPa ... E ranges from 192.5 to 198.4 GPa"). Action (E, central, desirable): the card on a lesson page shows the record (source, licence, calibration, masks, the record's own uncertainty) and leaves the "Derived (dossier)" sentences to the dossier, or is collapsed by default; the card files themselves are not changed by F160. What stays: every entry of the cards, the attribution on every figure. Status: confirmed (observed on both pages, crop `MAT5-desk-card.png`).
- **S6 Slot title beside the lesson title (confirmed).** "MAT5, Experimental: X-ray diffraction data" above "X-ray diffraction lab"; "MAT6, Experimental: stress-strain measurements" above "Stress-strain measurements lab". MAT1 to MAT4 match. Optional, central (curriculum file).
- **S7 Header count.** "lesson N of 6" is right in this course (no lesson outside `materials/` names the course).
- **S8 Table captions on a phone.** The caption sits inside the sideways-scrolling box and is cut off (seen on MAT2's Bloch table, crop `MAT2-phone-blochtable.png`).
- **S9 "Previous lesson" sentences.** MAT2's "The previous lesson found …" (l. 51, 100) means MAT1, which is both its curriculum predecessor and its pager Previous; MAT3's "a later lesson" (l. 436) means MAT6, correct in both orders. No sentence in the group is broken by S1.

Group findings (recorded once; lessons point here):

- **G1 Drawing code shown whole (MAT1 to MAT5); MAT6 is the counter-example.** Every `draw_*` function of MAT1 to MAT5 stands whole between its table and its figure: 763 lines in all, 296 of them in MAT5 (`draw_specimens` 92, `draw_peaks` 85, `draw_extrapolation` 79, `draw_pattern` 40). MAT6 links both full drawings with `source_link(..., figure=True)` and selects the computing lines of the third. Read first, function by function: none of MAT1 to MAT4's drawing functions holds a calculation that must stay visible (MAT2 `draw_bands` mirrors each level to ±k and marks the filled ones, both stated in the claim; `draw_bloch` draws the free particle F t²/(2m*), stated only in words, see MAT2 5.2; MAT3 `draw_plate` exaggerates the displacements, stated on its axis; MAT4 `draw_arrhenius` multiplies the measured f and D_v by the closed-form c_v, stated after the figure). MAT5's `draw_peaks` computes the residuals in counting errors that its caption and claim read, `(series.y[ix] - fitted) / series.sigma[ix]` and the same for NIST's model: those two lines stay as a selection. Action for the group (B, desirable): `source_link(f, figure=True)` under each figure, with the exceptions named per lesson. What stays: figures, captions, alt texts, statuses; the stated transformations. Status: unconfirmed.
- **G2 Table formatting on the page.** Every experiment function is shown whole, and a third to a half of each is the `experiment.table(...)` call (row tuples, formats, and a caption string that the rendered table repeats directly below it): MAT1 `dispersion`, `branches`, `sound`, `packets`; MAT2 `bands_check`, `one_band_checks`, `fill`, `bloch` (50 lines); MAT3 `bars` (51), `patch`, `clamped`; MAT4 `vacancies`, `against_t1`, `arrhenius`, `correlations` (62); MAT5 `method_check` (54), `sensitivity` (56), `budget` (46, all of it table rows but one line); MAT6 `ellipse_check`, `sensitivity` (48). Action (B, desirable): exact selections of the computing lines with every `assert` guard, the table part behind the "Full function" link; per lesson, what stays is named. Status: unconfirmed.
- **G3 No closing paragraph in MAT1 to MAT4.** The four openings ask real questions (which waves a lattice carries; why copper conducts and diamond does not; how far a loaded part moves and how the way it is held matters; how many vacancies, and how an atom moves), and each section answers a part; but each lesson ends its worked examples on the technical remark of its last claim (MAT1 the time step of Verlet, MAT2 the Wannier-Stark ladder, MAT3 the singular corner, MAT4 "which no simulation here measures"). The two labs end with "What the lab shows", which works. Action (A, desirable): per lesson, below. Status: unconfirmed.
- **G4 Equations joined by `\qquad` that scroll at 375 px.** MAT1 the diatomic equations of motion (498 px in a 318 px column), MAT3 N(x) and σ(x) (383 px), MAT4 the two forms of c_v (446 px); MAT2's ⟨x⟩(t) (383 px) is one long equation. Action (B, desirable): `equation-pair` divs for the pairs; a line break (`aligned`) for MAT2's. What stays: the equations. Status: confirmed (probe).
- **G5 Data figures not legible on a phone (MAT5, MAT6).** The seven lab figures are drawn with `pbc.data.plotting` at 6.0 to 6.4 in wide with legends of 6 to 7.5 pt (`draw_peaks`, `draw_specimens`, `draw_elastic_regime` …); at 375 px they are 299 px wide and 164 to 333 px high, and the legends, residual panels and the specimen labels cannot be read (crops `MAT5-phone-fig2.png`, `MAT6-phone-fig2.png`). F171 did not cover measured figures. Action (E, central, desirable): the phone floor of the figure language applied to the data figures, same values. What stays: data, statuses, credits, captions. Status: confirmed (observed).
- **G6 Slot labels used as names in rows and legends.** MAT4's table rows and legend: "T1's walk, random directions, fixed time tau", "T1's prediction a^2 / (2 d tau)"; MAT6's legend: "Hooke's law, E of the MAT3 lesson", "measured minus MAT3 line". The prose says "the walker of the thermodynamics course" and "the elasticity lesson". Action (B for the row labels, D for the legends, optional): the names the prose uses. What stays: values. Status: confirmed.
- **G7 The two labs share one frame.** Both open with what an earlier lesson "modelled" and never tested, both have an assumption "The record's processing is taken as given", both a section "The choices the lab makes before it looks at the data", both a self-check "A colleague concludes … What is wrong with that?", both end "What the lab shows". Each element is good; read in sequence (as the pager orders them) the second lab's self-check is a repeat of the first's. Action (A, optional): vary the frame of one self-check (for MAT6, the question could start from the measured chord of 142 GPa). Status: unconfirmed.
- **G8 Revisions.** MAT1 to MAT4 come from F94 and F95; under the counted features only F171 redrew figures (MAT1 both, MAT2 all three, MAT3 `fig-bar`, MAT4 `fig-free-energy` and `fig-msd`). MAT5 (#443) has none. MAT6 (#421) has F176 (the code-selection pilot) and its compact-display follow-up (#541); F172 and the figure-status rollout (#531) are not counted. MAT6 is also an archetype example of `docs/authoring.md` and of the teaching skill.
- **Course introduction (one finding).** `site/introductions/materials.yaml` l. 105, "The method and why": "the eigenvalues of a finite chain against the closed-form dispersion". MAT1 computes a ring and states in its assumptions that a finite chain with free ends "would not list its modes exactly". Action (A, optional): "of a ring of atoms". Status: confirmed. The other sentences about the six lessons hold.

---

## MAT1, Crystal lattices and phonons (`site/lessons/materials/01-crystal-lattices-and-phonons/`)

- **Slot:** MAT1, course lesson 1 of 6.
- **Archetype:** model or simulation (derivation first, then the check).
- **Earlier revisions:** F94; F171 for both figures. None under the voice and teaching principles.
- **Central question (reader's statement):** Which waves can a periodic lattice carry, at which frequencies, and how fast does a disturbance travel?
- **Answer (reader's statement):** A plane-wave trial solution gives one branch ω = 2√(K/m)|sin(ka/2)| for one atom per cell and an acoustic and an optical branch with a gap for two; the ring's eigenvalues match these to round-off; long waves travel at the sound speed, and a packet travels at the group velocity dω/dk (checked to a gap falling as 1/w²), not at the phase velocity.

### 1. Introduction
**Finding 1.1**
- **Weakness:** Roadmap sentence (mild).
- **Evidence:** Introduction, second paragraph (l. 53): "This lesson computes the vibrations of a chain directly, as the eigenvalues of a matrix built spring by spring, and checks them against the dispersion relation that the periodicity predicts. Then it lets a wave packet run along the chain and measures how fast it goes." The first paragraph's question and "The question has a sharp answer because the lattice repeats" already carry the reader.
- **Action (A):** Keep one clause on the evidence (a matrix built spring by spring, checked against the closed form) and cut the list of steps.
- **What stays:** The first paragraph; "A mass on a spring has one frequency; a periodic chain of them has a whole curve of frequencies".
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language
No finding. Plain, varied and exact; "Two facts follow from the lattice alone" introduces the zone and the allowed wavenumbers as consequences, not definitions.

### 3. Physical intuition
**Finding 3.1**
- **Weakness:** A bookkeeping step without a picture (new conceptual diagram).
- **Evidence:** "The diatomic chain" (l. 138 to 150): the equations m₁ü_n = K(v_n + v_{n−1} − 2u_n) and m₂v̈_n = K(u_{n+1} + u_n − 2v_n) rest on which neighbour belongs to which cell; the page gives no sketch of the cell (two masses, the springs, u_n, v_n, the cell length a), and MAT2's two-site cell uses the same indices.
- **Action (D):** A conceptual diagram of three cells of the diatomic chain with u_n, v_n, v_{n−1}, u_{n+1} and a, drawn with `pbc.authoring.diagrams` (Diagram Design: about six elements, the springs as one line style), placed before the equations.
- **What stays:** The equations and the text.
- **Priority:** optional. **Status:** unconfirmed.

The acoustic and optical motions are given in words ("the two atoms of a cell move together"; "move against each other"), and the flat zone edge is tied to standing waves; no finding there.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Short step left to trust.
- **Evidence:** "The diatomic chain" (l. 160): "the small-k expansion gives the sound speed v_s = a√(K/(2(m₁ + m₂)))". The monatomic sound speed is derived in one line; this one, which the "sound" table checks, is not.
- **Action (A):** One line: for small k the root is KS(1 − 2 sin²(ka/2)/(m₁m₂S²)), so ω₋² ≈ 2K sin²(ka/2)/(m₁ + m₂) ≈ K(ka)²/(2(m₁ + m₂)).
- **What stays:** The stated result and the table.
- **Priority:** optional. **Status:** unconfirmed.

G4 instance: the diatomic equations of motion (`\qquad`, 498 px at 375 px); the ω∓ display (420 px) also scrolls. The determinant step is shown with its reason; the group velocity is stated as dω/dk without derivation, which is right here, since W2 introduced it (item 9).

### 5. Displayed code
G1 instance: `draw_dispersion` (48 lines) and `draw_packet` (52 lines) by their Figure source links; nothing in them needs to stay.

G2 instance: `dispersion`, `branches` (36 lines, 18 of them table), `sound`, `packets`. What stays as selections: in `sound`, the loop computing `slope` and `gap` and `assert all(abs(order - 2) < 0.05 …)`; in `packets`, `np.polyfit(run.t, run.centre, 1)` (the fitted speed the Limits name) and both `assert`s.

No finding on the Code section: `force_constants`, `ring_frequencies` (with its clip guard and the comment on the round-off of ω² = 0), the closed forms, `packet_start` and `verlet_packet` are the model, the method and the reference, and are well chosen.

### 6. Figures
No finding. Both figures use the figure language and read at 375 px (crop `MAT1-phone-fig1.png`); the ring's modes as open markers on the closed form, the gap shaded, the sound line dotted; Figure 2's caption gives the conclusion ("its crests run faster, at the phase velocity, through the envelope").

### 7. Experiments and results
**Finding 7.1 (G3 instance)**
- **Weakness:** Ends on a technicality; the opening's question is not answered at the end.
- **Evidence:** The last prose before Limits is the note on Verlet's numerical dispersion (l. 408): "The time step changes the dispersion itself … a relative excess of 2.5e-05 at k₀, below the smallest gap of the table."
- **Action (A):** A short closing paragraph: a periodic lattice carries one band of frequencies per atom of the cell, a gap where the masses differ, sound at long wavelengths, and disturbances that move at the slope of the dispersion; keep the Verlet note as the clause before it.
- **What stays:** The claim, its numbers, the Verlet remark.
- **Priority:** desirable. **Status:** unconfirmed.

Each check has its prediction stated in the Explanation before it ("The closed form at these N wavenumbers must give exactly the N eigenvalues"; "measuring how fast a packet moves tells the two apart"), and each claim is interpreted.

### 8. Exercises
No finding. Exercise 1 (equal masses) tests where the gap comes from ("A gap opens only when the two atoms differ"); exercise 2 (a heavy partner) ties a flat branch to a vanishing group velocity. Both rest on the central idea and differ in kind (a derivation, then a trend).

### 9. Connections
**Finding 9.1**
- **Weakness:** Sequence not connected (prerequisites used without being named).
- **Evidence:** The prerequisites are the harmonic oscillator and interference and resonance (W2). The page never names them: "A mass on a spring has one frequency" (introduction) is the oscillator's result, the group velocity (Explanation, "Group velocity") is introduced in W2 ("A packet of waves then travels at the group velocity", W2 l. 163) and is defined here again as if new, and velocity Verlet is used without the mechanics lesson that introduced it.
- **Action (A):** Two clauses: the frequency √(K/m) of the oscillator lesson for one mass, and "the group velocity of the interference lesson" where the packet is introduced (also Verlet's origin in one clause).
- **What stays:** The definitions as written.
- **Priority:** optional. **Status:** unconfirmed.

The hand-off to MAT2 is made by MAT2 ("The previous lesson found …"); MAT5 and MAT3 name this lesson too.

### 10. The rendered page
No further finding. The order on screen is the order of the argument; code is 41 % of the height (items 5; G1, G2). At 375 px the sound table (637 px) hides the diatomic columns, and the branches table (525 px) its "difference" column (S3).

**Reading pleasure:** high in the Explanation, where two short derivations give a whole picture (zone, allowed wavenumbers, sound, gap, group velocity) and every result is said in words; lower in the worked examples, where 260 lines of experiment and drawing code stand between the reader and four tables and two figures.

**Keep:** "Two facts follow from the lattice alone"; the comparison "as sorted sets", which "needs no guess of which mode belongs to which wavenumber"; the honest note that the plotted wavenumbers serve the picture only; the packet experiment with its 1/w² explanation; the self-check on the zone edge; exercise 1's "the cell of two atoms is a choice of description, not a property of the chain".

---

## MAT2, Electronic band structure (`site/lessons/materials/02-electronic-band-structure/`)

- **Slot:** MAT2, course lesson 2 of 6.
- **Archetype:** model or simulation.
- **Earlier revisions:** F94; F171 for its three figures. None under the voice and teaching principles.
- **Central question:** Why does one crystal conduct and another not, when both are atoms with electrons, and what does a band do to an electron that is pushed?
- **Answer:** Hopping spreads each atomic level into a band; two sites per cell open a gap of 2Δ; with one electron per site the one-band chain is half full (a metal: the step to the next level falls as 4πt/N) and the two-site chain fills its lower band exactly (an insulator: 2Δ at every size); and a constant force makes a band electron oscillate with the Bloch period instead of accelerating, as the exact propagation confirms to round-off.

### 1. Introduction
**Finding 1.1**
- **Weakness:** Roadmap paragraph.
- **Evidence:** Introduction, second paragraph (l. 55 to 58): "It computes the energies of a ring of atoms as the eigenvalues of a matrix, checks them against the closed-form bands, fills them with electrons, and then pushes an electron with a constant force to see what a band does to its motion." The first paragraph's situation (copper, diamond, silicon) and the bridge "An electron in a crystal is a wave too, and the same periodicity gives it the same structure" are strong.
- **Action (A):** Replace the list by the stake of the last part, e.g. that a free electron under a force speeds up without limit and the question is what a band does to that.
- **What stays:** The first paragraph; the bridge sentence; the name of the tight-binding model.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language
**Finding 2.1**
- **Weakness:** One symbol for two quantities (notation that blocks reading).
- **Evidence:** "An electron under a constant force" (l. 193 to 210): t is the hopping and also the time in one equation, ⟨x⟩(t) = ⟨x⟩(0) + (2t/F)(Re⟨T⟩₀ − Re(⟨T⟩₀ e^{−iω_B t})); T is the translation operator in the prose and the hopping in the code (`T = 1.0  # the hopping` in the setup region; `bloch_centre(times, run.centre[0], shift, T, force)` and `4 * T * shift.real / force` in `bloch`).
- **Action (A):** One sentence where the operator is introduced: in this section t in 2t/F is the hopping and t in the exponent the time, and in the code `T` is the hopping t and `shift` is ⟨T⟩₀. A change of symbols in the equations would be class E.
- **What stays:** The equations, the code, the table.
- **Priority:** desirable. **Status:** confirmed (observed on the page).

### 3. Physical intuition
**Finding 3.1 (G3 instance)**
- **Weakness:** Result not tied back to the idea; the obvious question is answered only in Limits.
- **Evidence:** The worked examples end on the Wannier-Stark remark (l. 433): "The closed form holds for the infinite chain; the open chain differs from it only near its ends, which the packet never reaches." The opening asked why copper conducts; the lesson then shows that an electron in a perfect band under a field only oscillates, and the reader's question (so how does a metal carry a current?) is answered in Limits, "A perfect, rigid lattice" (l. 450): "a constant field makes the electron oscillate and no current flows on average".
- **Action (A):** A closing paragraph: whether a crystal conducts is decided by the filling (a partly filled band has empty states a push can reach, a full band with a gap has none); in a perfect lattice a steady field gives an oscillation, so a current also needs the scattering the model leaves out; then the pointer to that limit.
- **What stays:** The claims, the Limits item.
- **Priority:** desirable. **Status:** unconfirmed.

"Hopping spreads one atomic level into a continuum of levels" and "The easier the hopping, the lighter the electron appears" are good pictures; no other finding.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Step left to trust (a tool the learner has not met).
- **Evidence:** "An electron under a constant force" (l. 193): "so in the Heisenberg picture T(t) = e^{−iω_B t} T(0)". The prerequisite is the quantum harmonic oscillator; no lesson of the site uses the Heisenberg picture (searched: only this page), and the step from the commutator to the rotation of ⟨T⟩ is the heart of the closed form that the Bloch table checks to 1e-9. The next step, "Together they give the centre of any state exactly", also leaves the one line of algebra out.
- **Action (A):** Say it with what the learner has: the expectation of an operator changes at the rate (i/ħ)⟨[H, T]⟩; with [H, T] = −FaT this is d⟨T⟩/dt = −iω_B⟨T⟩, so ⟨T⟩ turns at ω_B; then conservation, −2t Re⟨T⟩ − F⟨x⟩ = constant, gives ⟨x⟩(t) in one line.
- **What stays:** The displayed equations, `bloch_centre` and its docstring.
- **Priority:** desirable. **Status:** unconfirmed.

G4 instance: ⟨x⟩(t) (383 px at 375 px); the Hamiltonian and the 2×2 matrix also scroll slightly. The counting argument ("differs from its length divided by the spacing by at most one") is shown with its reason; no finding there.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** G1 instance: drawing code on the page (124 lines).
- **Evidence:** `draw_bands` (56 lines), `draw_counting` (29), `draw_bloch` (39), each between a table and its figure.
- **Action (B):** Figure source links. Read first: `draw_bands` mirrors each level to ±k and marks the levels below zero as filled, both stated in the claim; `draw_bloch` draws the free particle as `force * t**2 / (2 * effective_mass(T))`, which the page states only in words ("For short times the packet accelerates like a free particle of mass m*"): add x = F t²/(2m*) to the sentence before Figure 3 or to its caption.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

G2 instance: `bands_check`, `one_band_checks`, `fill`, `bloch` (50 lines, 20 of them table). What stays as selections: in `one_band_checks` the miscount and the mass with both `assert`s; in `fill` the closed-form step (`m = (cells // 2 - 1) // 2` and the two wavenumbers) and the `assert`; in `bloch` the propagation, `bloch_centre`, the overlap `back` and `assert error < 1e-9 and back < 1e-9`.

The Code section is well chosen: `ring_hamiltonian` with its guard, `filled` with its guard on the electron count, `propagate` (exact propagation by eigendecomposition) and `bloch_centre`, whose docstring states the two exact statements.

### 6. Figures
No finding. The three F171 figures read at 375 px (crop `MAT2-phone-fig1.png`); filled and empty levels told apart by marker fill, the Δ = 0 bands dotted; captions state the conclusion.

### 7. Experiments and results
No finding beyond 3.1. The metal-or-insulator table is interpreted as a comparison of two sizes' trends ("the first is a metal, the second an insulator, with the same number of electrons per site"); the Bloch claim separates the closed form, the exact propagation and the narrow packet; the "(not verified)" remarks on the Peierls instability and on observed Bloch oscillations name their status.

### 8. Exercises
No finding. Exercise 1 (closing the gap) tests the central idea and ends on a physical statement ("A small difference between the two atoms of a cell is enough to turn the metal into an insulator, if the gap opens at the Fermi level"); exercise 2 (band widths) is a detail but has a good interpretation ("the gap is taken out of the middle of the band").

### 9. Connections
No finding in the text toward MAT1: "The previous lesson found that waves on a periodic chain of masses have a dispersion relation with branches and gaps", "Two bands, as two branches for the diatomic chain of masses", "computing them is the same kind of problem as the normal modes of the previous lesson". The quantum prerequisite is used without being named (see 4.1, the same action). Forcing a link to MAT3 would not help.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** Wide table hides the columns the claim reads, at phone width (S3 instance).
- **Evidence:** The Bloch table has eight columns: 779 px in a 318 px column; at 375 px only force, width, period and the measured swing are visible, and the closed-form swing, the gap from the closed form and the overlap, which the claim reports, are off-screen; its caption is cut at the right edge (crop `MAT2-phone-blochtable.png`).
- **Action (C):** Split it (period and swing against the closed form; then the two round-off checks), recording the executed-output diff.
- **What stays:** Every value.
- **Priority:** desirable. **Status:** confirmed.

Balance: code is 41 % of the height (item 5, G1, G2).

**Reading pleasure:** the opening and the Bloch oscillation, the lesson's counterintuitive point, make it the most inviting page of the four model lessons; the notation of 2.1 and the unexplained Heisenberg picture are where an attentive reader stops.

**Keep:** the copper, diamond, silicon opening; the effective mass in one line and "The easier the hopping, the lighter the electron appears"; the comparison as sorted sets; the metal-or-insulator table with N times the step approaching 4πt; the Bloch oscillation with the free-particle parabola beside it; the self-check on the filling.

---

## MAT3, Elasticity and deformation (`site/lessons/materials/03-elasticity-and-deformation/`)

- **Slot:** MAT3, course lesson 3 of 6.
- **Archetype:** model or simulation.
- **Earlier revisions:** F95; F171 for `fig-bar` (`fig-plate` failed F171's gate and kept its form). None under the voice and teaching principles.
- **Central question:** How far does a loaded part move, where is the load concentrated in it, and how much does the way it is held matter?
- **Answer:** For a hanging bar the displacement follows the closed form (Fx + q(Lx − x²/2))/(EA), which linear elements reproduce exactly at the nodes, with the stress largest at the support; a plate on rollers stretches uniformly and contracts by Poisson's ratio; a clamp forbids that contraction at the wall, raises the stress at the corners (singular in the model) and disturbs the plate only within about one height of the wall.

### 1. Introduction
No finding. The rod and the block, then three questions; the second paragraph is a bridge, not a list: "The lesson on crystal lattices modelled a solid as atoms joined by springs. Seen from far away, the springs average into a continuous material with two numbers".

### 2. Language
**Finding 2.1 (SCIENTIFIC)**
- **Weakness:** A principle stated slightly wider than it is.
- **Evidence:** "Linear vector elements" (l. 214): "Saint-Venant's principle says that two loads with the same resultant produce the same stress far from where they act". The principle is for statically equivalent loads, the same resultant force and the same resultant moment.
- **Action (A, scientific flag: a prose statement, not a claim label):** "two loads with the same resultant force and moment". Check: a mechanics text (e.g. Timoshenko and Goodier, the statement of the principle).
- **What stays:** The "(not verified)" clause on exponential decay; the claim on the recovery.
- **Priority:** optional. **Status:** unconfirmed.

### 3. Physical intuition
No finding. "Cut a loaded rod across" before σ = N/A; the chain-to-continuum step that gives E = K/a and recovers MAT1's sound speed; "The finite-element bar is a chain of springs with point loads, the reverse of the step from chain to continuum above"; exercise 2's answer, "the wall has nothing to prevent", which ties the clamp's disturbance to the forbidden contraction.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Step compressed until it cannot be followed.
- **Evidence:** "Linear elements: the bar as a chain of springs" (l. 145 to 148): "The response of the bar to a point force at a node is straight on either side of the node, so it is one of the element solutions; and the finite-element value at a node is the work of the true loads on that response, the same as the true displacement there." The claim of nodal exactness is checked to round-off; the argument for it is a Green's-function argument in one sentence.
- **Action (A):** Two sentences: the displacement at node i equals the work of the loads on the bar's response to a unit force at node i (reciprocity); that response is piecewise straight, so the elements contain it, and the finite-element equations then give the same work, hence the same nodal value. Or mark it as optional depth.
- **What stays:** The claim, the "(not verified)" remark on two dimensions, the element-stress statement.
- **Priority:** optional. **Status:** unconfirmed.

G4 instance: N(x), σ(x) (383 px at 375 px); the strain trio (348 px) and the Hooke matrix (378 px) also scroll.

### 5. Displayed code
G1 instance: `draw_bar` (54 lines), `draw_plate` (60) by Figure source links; nothing in them must stay (the exaggeration of `draw_plate` is stated on its axis).

G2 instance: `bars` (51 lines, 25 of them table), `patch`, `clamped` (42, two tables). What stays as selections: in `bars` the nodal, midpoint and end errors and the reaction balance; in `patch` the two errors and the strain ratio; in `clamped` the balance, the end displacement, the peak and the `contraction` profile.

No finding on the Code section: eleven short functions (bar stiffness, loads, solution, closed form, D, B, the plate stiffness, the traction, the solution, two supports) that build the method in the order of the explanation; the docstrings carry the units.

### 6. Figures
**Finding 6.1**
- **Weakness:** S4 instance, and a sequential colour map for a signed deviation.
- **Evidence:** `fig-plate` (crops `MAT3-desk-fig2.png`, `MAT3-phone-fig2.png`): drawn with `figsize=(6.6, 5.4)` without `figure_style`; σ_xx/σ in viridis from 0.9 to 1.1, so values below and above the uniform state (along the edges and at the corners near the wall) are told apart only by hue on one ramp; the top panel's narrowing at the wall is not visible at either width, and its legend sits above the panel; on the phone the labels are a few pixels high.
- **Action (D):** Redraw with the figure language and a diverging map centred on one (the skill: "centred on zero when the sign matters"), same values; record before and after. F171 recorded why the field shrank; the redraw has to solve that.
- **What stays:** The bottom panel's three meshes, the caption, the alt text, the status.
- **Priority:** desirable. **Status:** confirmed (observed).

`fig-bar` reads well; its interpretation ("the stress, a derivative, is the less accurate quantity, and it is the one an engineer needs at the support") is the kind of sentence the rubric asks for.

### 7. Experiments and results
**Finding 7.1 (G3 instance)**
- **Weakness:** No closing paragraph.
- **Evidence:** The worked examples end on the second clamped-plate claim (l. 241): "near such a corner, the model of this lesson stops describing the material." That answers where the model stops; the opening's three questions are each answered in a section but never gathered.
- **Action (A):** A closing paragraph: the displacement follows from the force each section carries; the load concentrates at the support and, with a clamp, at its corners; how a part is held matters within about one height of the support and not beyond; then the pointer to the lab that tests the straight line on a real steel (MAT6).
- **What stays:** The two claims and the corner remark.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Self-check that tests recall.
- **Evidence:** Self-check: "Where is the stress in it largest?" The page has said it twice: "largest at the support" ("The loaded bar") and "the stress is largest at the support, 17.70 MPa" (claim of the first worked example).
- **Action (A):** Ask instead what the clamp does that rollers do not, or why the clamped plate with ν = 0 is undisturbed (now exercise 2), so the moment meets the lesson's counterintuitive point.
- **What stays:** The current options as a second question if wanted; exercise 2.
- **Priority:** optional. **Status:** unconfirmed.

The checks are well ordered (an exact case first, a patch test that "would show here first" any error, then the clamp), and the non-converging corner stress is reported as the model's singularity, not hidden.

### 8. Exercises
No finding. Exercise 1 (two materials in series: the same stress, different strains) and exercise 2 (ν = 0: the clamp has nothing to prevent) test the lesson's two ideas and differ in kind.

### 9. Connections
No finding. It names what it takes from MAT1 (the chain, E = K/a, the sound speed) and from the thermodynamics course's finite elements ("asks the balance of forces to hold on average against every hat function"), and hands on to the lab: "Measured stress-strain curves, a later lesson, show where a real metal leaves the straight line."

### 10. The rendered page
No further finding. Code is 45 % of the height (items 5; G1, G2), the Code section alone 4 270 px on the desktop before the first worked example. At 375 px the patch table (514 px) hides the Poisson ratio column and the clamped table (522 px) the largest stress, which the two claims read (S3).

**Reading pleasure:** good; the bar is explained with physical care, and the clamped plate is a satisfying turn. The long Code section, eleven listings before any result, is where a reader's attention is lost.

**Keep:** "Cut a loaded rod across"; the step from springs to E = K/a and back to MAT1's sound speed; "a support fixes where the material is, a load fixes the force it carries"; the patch test as the check that would catch any assembly error; the honest non-converging corner stress; exercise 2.

---

## MAT4, Defects and material properties (`site/lessons/materials/04-defects-and-material-properties/`)

- **Slot:** MAT4, course lesson 4 of 6.
- **Archetype:** model or simulation (with a lattice random walk).
- **Earlier revisions:** F95; F171 for `fig-free-energy` and `fig-msd` (`fig-arrhenius` kept its form). None under the voice and teaching principles.
- **Central question:** How many vacancies does a crystal hold at a temperature if making one costs energy, and how does an atom move if it can only jump into a vacancy beside it?
- **Answer:** The free energy has its minimum at c_v ≈ e^{−E_f/k_BT} (the exact integer minimum within one vacancy of it), because the first vacancies add more entropy than energy; the vacancy itself is a random walker with D_v = Γa² (an Arrhenius plot returns E_m = 0.6995 ± 0.0011 eV); the atoms move only with a vacancy and their jumps are correlated, f = 1/(π − 1) = 0.467, so D* = f c_v D_v, five orders of magnitude below D_v at 1000 K.

### 1. Introduction
No finding. The perfect crystal of the earlier lessons, then what is missing; the second paragraph asks the two questions and gives the frame of each answer without a list: "The first answer comes from counting; the second from the random walk of the thermodynamics course, with a twist."

### 2. Language
No finding. "A perfect crystal is not the state of lowest free energy at any temperature above zero" is said plainly and early; "The backward jumps undo part of the motion" carries the correlation factor before its symbol.

### 3. Physical intuition
No finding. The energy line and the entropy term are drawn and explained before the minimum; "Right after an atom has jumped, the vacancy sits exactly behind it, so the atom's most likely next jump is straight back" gives the picture of f before the number.

### 4. Mathematics
No finding beyond G4 (the two forms of c_v joined by `\qquad`, 446 px at 375 px). The Stirling step is shown, and the exact integer step G(n + 1) − G(n) is given so that the code can avoid Stirling: a good habit made visible. The start-of-run constant in the sum of squared displacements is explained before the estimator that removes it.

### 5. Displayed code
G1 instance: `draw_free_energy` (49 lines), `draw_msd` (36), `draw_arrhenius` (44) by Figure source links; the combination f c_v D_v of `draw_arrhenius` is stated after the figure.

G2 instance: `vacancies`, `against_t1` (41 lines), `arrhenius` (41), `correlations` (62 lines, two tables). What stays as selections: in `arrhenius` the weighted fit (`weights = np.array(ds) / np.array(errors)` and the `np.polyfit(..., w=weights, cov="unscaled")` line), which is the method of the claim; in `correlations` the naive estimate (`naive = atoms / ...`) beside `correlation_factor`, which is the comparison the claim interprets.

No finding on the Code section: `free_energy` without Stirling, `exact_vacancies` by bisection, `lattice_walks` (the continuous-time walk sampled exactly), `vacancy_exchanges` and `correlation_factor` are the model and the estimators, and the docstrings carry the reasoning.

### 6. Figures
S4 instance: `fig-arrhenius` (crop `MAT4-phone-fig3.png`), old form, labels and legend small at 375 px. Action (D, desirable), same values. The two F171 figures read well; Figure 1's two panels (energy and entropy, then the enlarged minimum) are a clear picture of the balance.

### 7. Experiments and results
**Finding 7.1 (G3 instance)**
- **Weakness:** Ends on a scope note; no conclusion.
- **Evidence:** Last prose before Limits, after Figure 3: "The atoms' points combine the measured f and D_v with the closed-form c_v, which no simulation here measures."
- **Action (A):** A closing paragraph that answers both opening questions: a crystal holds vacancies because entropy pays for them, in a number set by e^{−E_f/k_BT}; an atom moves only when one passes, and correlation slows it further, so self-diffusion has the activation energy E_f + E_m and is many orders slower than the vacancy; the scope note as a clause before it.
- **What stays:** The numbers at 1000 K, the scope note.
- **Priority:** desirable. **Status:** unconfirmed.

The kinds of result are kept apart well ("In the laboratory this runs the other way: the coefficient is measured at several temperatures, and the slope of the Arrhenius plot is how a barrier is found").

### 8. Exercises
**Finding 8.1**
- **Weakness:** Answer before the question.
- **Evidence:** Exercise 2 asks how f depends on the lattice size "and why". Before it, the setup region shows `sides = [4, 8, 16, 32]  # smaller lattices, for the exercise`, the listing of `correlations` shows the loop over `sides` and the "finite-size" table with its caption, and Limits says "On a small periodic lattice the vacancy returns to the atom it has just moved through its periodic images, and the measured f is too large … The exercise below shows the first." The solution then shows only the table.
- **Action (A, with B):** In Limits, point to the exercise without its answer; with G2's selection of `correlations`, leave the `sides` loop behind the link, so the exercise is the reader's first sight of it.
- **What stays:** The table and its interpretation in the solution; the Limits item's substance.
- **Priority:** desirable. **Status:** confirmed (observed order on the page).

Exercise 1 (the temperature of a given vacancy fraction) is an application of the formula, saved by its interpretation ("the temperature sits in an exponent").

### 9. Connections
No finding. It names MAT1 and MAT2 ("The lessons on lattices and bands treated a perfect crystal"), T3's entropy ("the configurational entropy … of the lesson on entropy") and T1's walk, whose estimator and prediction it reuses and checks side by side. G6 instance: "T1's walk" and "T1's prediction" in the walk table and in the legend of Figure 2.

### 10. The rendered page
No further finding. Code is 46 % of the height, the largest share of the group (item 5; G1, G2). At 375 px the vacancy table (577 px) hides the exact minimum and the difference, and the Arrhenius table (554 px) the difference in standard errors (S3).

**Reading pleasure:** the two questions and their answers are among the clearest of the course, and the self-check is a small pleasure (the atom "keeps no memory of its velocity, only of where the vacancy is"); the 62-line `correlations` listing before the most interesting table is the low point.

**Keep:** "The first answer comes from counting; the second from the random walk of the thermodynamics course, with a twist"; the exact integer step beside Stirling; the side-by-side check of the vacancy against T1's walker; the Arrhenius fit with its laboratory reading; the start-of-run constant and its removal by the growth; the self-check.

---

## MAT5, X-ray diffraction lab (`site/lessons/materials/06-xray-diffraction-lab/`)

- **Slot:** MAT5 ("Experimental: X-ray diffraction data"), course lesson 5 of 6.
- **Archetype:** measured-data investigation (with a synthetic check of the method first).
- **Earlier revisions:** #443 (MAT5). None under the principles.
- **Central question:** Does one lattice parameter place every measured peak of NIST's LaB₆ standard, how well does a simple analysis measure it, and does it agree with the certified value?
- **Answer:** Yes, one parameter indexes all 24 reflections; the single-reflection values drift with angle as a displaced specimen predicts and the Nelson-Riley extrapolation removes most of it; the result is precise to about a ppm but 82 ppm below the certified value (4.3 U), because the symmetric peak shape biases the method by −74 ppm, which the lab measures by analysing NIST's model the same way; corrected for that bias it lies −7.7 ppm from the certificate, not independently of NIST.

### 1. Introduction
No finding. It starts from what MAT1 left open ("It never measured a, and it never asked whether one spacing really describes a crystal"), says what was measured and by whom (NIST, 20 specimens, a certified standard), and asks three questions that the lab answers in order.

### 2. Language
No finding. Dense but exact; the interpretations say what each number does and does not show ("The standard error of one intercept is not a statistical error, and the lab does not use it as one"; "A precise number is not an accurate one").

### 3. Physical intuition
No finding. Bragg's law from the path difference of two planes; why the doublet separates at high angle ("the same relative change of wavelength moves the angle more where sin θ changes slowly"), which exercise 1 then quantifies; why the displacement error vanishes at 90° ("where the beam is scattered straight back").

### 4. Mathematics
No finding. The displacement shift and its error in a are given to first order with their meaning; the Nelson-Riley function's second term is honestly labelled empirical and not verified. The synthetic check shows what the function does not remove before the data use it.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** Drawing code on the page (G1, the largest instance), with one transformation to keep.
- **Evidence:** `draw_pattern` (40 lines), `draw_peaks` (85), `draw_extrapolation` (79), `draw_specimens` (92): 296 lines, about 7 700 px of the desktop page (296 lines at 26 px). "Twenty specimens, and what the scatter is made of" opens "The same analysis on every specimen gives" and continues with the 92-line drawing listing. The listings carry internal words into the page (`# NIST's refined and the certified a, drawn for comparison: references (Issue #531).`; the comment on antialiasing costing "a fifth fewer bytes").
- **Action (B):** Figure source links for `draw_pattern`, `draw_extrapolation` and `draw_specimens`; for `draw_peaks`, an exact selection of the window cut (`ends = ...`, `ix = ix[...]`) and the two residual lines, `(series.y[ix] - fitted) / series.sigma[ix]` and `(series.y[ix] - shown.calc[ix]) / series.sigma[ix]`, which Figure 2's lower panels and the claim's reduced χ² read.
- **What stays:** Figures, captions, alt texts, provenance blocks.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Hidden analysis (the inverse of 5.1): the statistics the conclusion rests on are neither shown nor linked.
- **Evidence:** The bottle table, the residual-autocorrelation table, the slope-against-displacement fit and the bias measured on NIST's model appear without code and without a Source link (the page does not import `source_link`). Their functions hold the lab's analysis: `bottle_check` (the one-way analysis of variance: `within`, `between`, `ratio`, `stats.f.sf`, the standard error of the bottle means), `error_check` (the band `2 / np.sqrt(n)` and `residual_autocorrelation`), `displacement_slopes` (the line through the slopes and its correlation). The claims "the comparisons below therefore use the larger of the two standard errors" and "The standard error of one intercept is not a statistical error" rest on them.
- **Action (B):** Exact selections of the computing lines of `bottle_check` and `error_check`, and `displacement_slopes` whole (20 lines), each above its table or claim; or at least Source links.
- **What stays:** The tables, their captions, the claims.
- **Priority:** desirable. **Status:** confirmed (the functions are absent from the page; read in `src/pbc/materials/experiments/xray_diffraction_lab.py` l. 353 to 495).

G2 instance: `method_check` (54 lines), `sensitivity` (56) and `budget` (46 lines, all of them the table's rows and call except `u = standard_from_expanded(...)`, which the row "certificate: standard uncertainty U/2" already states). What stays: in `method_check` the construction of the synthetic pattern (the Bragg centre, the displacement shift, the noise); in `sensitivity` the loop over `EXTRAPOLATIONS` with `intercepts` of both series; `budget` by its link.

The Code section is good: Bragg's law both ways, the displacement shift, Nelson-Riley, `fit_peak` (with the covariance scaled by the reduced χ², which the table's "standard error scaled by the fit's residuals" names) and `extrapolate`.

### 6. Figures
G5 instance: on the phone the four figures are 299 px wide and 164 to 208 px high; the legend and the residual panels of Figure 2 and the specimen labels of Figure 4 cannot be read (crop `MAT5-phone-fig2.png`). On the desktop they work: the measurement solid, NIST's model drawn apart, the residuals below, the references marked as references, the attribution on each.

**Finding 6.1**
- **Weakness:** An axis label carries a placeholder unit.
- **Evidence:** Figure 4, left panel: "specimen (bottle, letter) [label]" (crop `MAT5-desk-fig4.png`).
- **Action (D):** "specimen (bottle and letter)", same values.
- **What stays:** The panel.
- **Priority:** optional. **Status:** confirmed.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Observation after the processing (the archetype's first observation is late).
- **Evidence:** Figure 1, the pattern as measured, stands at 14 515 px of 36 708 on the desktop (20 206 of 49 694 on the phone), after the Assumptions, the Explanation, eight Code listings, the synthetic check with its 54-line listing and table, the data card (S5) and the 40-line `draw_pattern` listing. The rule ("A measured-data lab shows its first observation early") asks for the measurement as the file gives it in the opening or a short section before Assumptions.
- **Action (C):** Move Figure 1 and one sentence of what is visible without a model (24 sharp peaks, the doublets at high angle) to a short section before Assumptions; its Bragg-law ticks need the clause that they are the positions one lattice parameter predicts, explained below. The lineage after it keeps its order (synthetic check, data card, fits, extrapolation).
- **What stays:** The figure, its status and provenance, the synthetic check before the analysis of the data.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Mechanics before question.
- **Evidence:** "One reflection, fitted" (l. 306) opens directly with the 85-line `draw_peaks` listing; what a good fit would look like (residuals within a few counting errors, a reduced χ² near one) is said only in the claim after the figure.
- **Action (A):** One sentence before the figure: if the symmetric doublet had the instrument's shape, the residuals would scatter within about two counting errors; the reader then sees the low-angle misfit as the answer.
- **What stays:** The claim and its interpretation.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** An optional check on the main route.
- **Evidence:** "Twenty specimens, and what the scatter is made of" (5 750 px on the desktop) holds three claims, the bottle analysis of variance and the autocorrelation table; the bottle check changes nothing that follows (0.76 against 0.7 ppm, "the larger of the two").
- **Action (C):** The bottle check as a labelled depth subsection (or a short paragraph with its result and a link), the autocorrelation check kept on the route, since the conclusion that the intercept's standard error is not statistical rests on it.
- **What stays:** Both tables and claims, the decision to use the larger standard error.
- **Priority:** optional. **Status:** unconfirmed.

The lineage is otherwise exemplary: the method tested on patterns of known a before any data; the misfit shown, not hidden; the bias measured on a model whose answer is known; the sensitivity table labelled "not an interval for a"; the budget whose parts add up to the gap; and a conclusion, "What the lab shows", that names what no number bounds.

### 8. Exercises
No finding. Both exercises apply formulas of the explanation (the Bragg angles and the doublet split; the displacement shift), and each ends on what it means for the lab ("single reflections at low angle are useless for a precise lattice parameter, and the extrapolation exists for that reason"). The central idea, precision against accuracy, is tested by the open self-check, which does it well.

### 9. Connections
No finding. MAT1 is named in the opening, the assumptions ("The crystal lattices lesson's chain is the same idea along one axis"), the conclusion, and in Limits, where the unexplained temperature difference is tied to MAT1's harmonic springs, which "could not explain it either". S1: the pager reaches this page from MAT6 and leaves the course after it.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** The longest page of the group, dominated by plotting code and wide tables.
- **Evidence:** 36 708 px on the desktop, 49 694 px on the phone; 296 lines of drawing code (5.1); at 375 px seven tables scroll, among them the reflections table (793 px; the per-reflection a, which the next section reads, is off-screen) and the extrapolation table (971 px; "measured minus certified" off-screen) (S3).
- **Action (C):** With 5.1 and S5 the page shortens by roughly 8 000 to 10 000 px on the desktop (the drawing listings alone are about 7 700 px; the card and its text 3 580 px); split the reflections table (positions; then d, a and χ²) and transpose or split the extrapolation table, recording the executed-output diff.
- **What stays:** Every value.
- **Priority:** desirable. **Status:** confirmed (measured).

**Reading pleasure:** the opening and the conclusion are a pleasure, and the argument is the most rigorous of the course; between them the reader climbs through four long plotting listings, an open data card that already states the result, and three dense tables. A reader who reaches "What the lab shows" is rewarded; many will not.

**Keep:** the opening that starts from what MAT1 never measured; the synthetic check before any data; NIST's model as a pattern whose answer is known; "The standard error of one intercept is not a statistical error, and the lab does not use it as one"; the sensitivity table labelled as a sensitivity; the budget; "A precise number is not an accurate one"; the self-check; the Limits item that ties the temperature to MAT1's harmonic springs.

---

## MAT6, Stress-strain measurements lab (`site/lessons/materials/05-stress-strain-measurements/`)

- **Slot:** MAT6 ("Experimental: stress-strain measurements"), course lesson 6 of 6.
- **Archetype:** measured-data investigation. An archetype example of `docs/authoring.md` and of the teaching skill.
- **Earlier revisions:** #421 (MAT6); F176 (the code-selection pilot) and its compact-display follow-up (#541). F172 and the figure-status rollout (#531) changed its figures' provenance, not counted here.
- **Central question:** How stiff is this steel and how well does the measurement know it, up to which stress does the elastic line hold, and does the steel spring back along the line when the load reverses?
- **Answer:** E = 196.3 ± 1.1 GPa from the scatter, but the choice of window and intercept moves it between 192.5 and 201.5 GPa and no number bounds the calibration; the line holds to the noise up to about 400 MPa, half the 775 MPa offset yield, and the steel yields gradually with no sharp limit; on reversal it recovers 1.38 times the elastic strain and yields backwards barely past zero stress (Bauschinger), absorbing 75.8 MJ/m³ over the cycle.

### 1. Introduction
No finding. It starts from what MAT3 chose and never tested, says who measured what and how ("load cells measured the force and cameras followed a speckle pattern on its edge"), and asks three questions the lab answers in order.

### 2. Language
**Finding 2.1**
- **Weakness:** Code narrated in prose (documentation register), around a needless elision.
- **Evidence:** Code section (l. 167 to 178): a 150-word paragraph before the selection of `offset_crossing`: "Inside, `e` and `s` are the strains and the stresses as arrays of floats. The construction is the part shown: `gap` is the measured stress minus the shifted line at every sample. … The last two lines interpolate linearly …". The selection then hides lines 31 to 37 of a 21-line function: the docstring, which says the same as the paragraph, and the two `np.asarray` lines that the paragraph has to replace ("Inside, e and s are …"). The page shows a generated header with "Shortened function" for a function that would fit whole.
- **Action (B, with A):** Show `offset_crossing` whole (21 lines, the docstring included) and cut the paragraph to one sentence on why the guard matters (the foot of the shifted line must not count as a crossing).
- **What stays:** The guard, the interpolation, the error raised.
- **Priority:** desirable. **Status:** unconfirmed.

The same register returns before `draw_elastic_regime` (5.1): "These are the lines of the drawing that compute what is plotted and limit what is drawn, and the line that returns the figure; the rest of it sets out the plot".

### 3. Physical intuition
No finding. "What the two columns measure" tells what a load cell and a virtual extensometer are before any number; the elastic model's two predictions are stated in words ("because the model has no memory, the stress falls back along the same line"); the offset method is introduced by its question ("Where does the curve leave the line? A curve that bends gradually has no point where it suddenly stops being straight").

### 4. Mathematics
**Finding 4.1**
- **Weakness:** Method without its idea (a gap for the stated learner).
- **Evidence:** "Young's modulus from the elastic regime": the Newey-West standard error is introduced as "a standard error that allows for correlation" and then shown as a 17-line listing (`scores`, `meat`, `bread`, Bartlett weights). The prerequisite is a least-squares fit and the standard error of its slope; the idea of the estimator (the products of residuals at nearby lags are added to the variance, with weights that fall with the lag) is only in the docstring's vocabulary.
- **Action (A):** One sentence of that idea before the listing.
- **What stays:** The listing, the autocorrelation table, the claim.
- **Priority:** optional. **Status:** unconfirmed.

The loop integral's sign convention is explained in words before the ellipse check; no finding there.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** A selection that shows the wrong lines; the prose describes lines that are not there (selection ends inside an expression; transformation hidden).
- **Evidence:** The selection of `draw_elastic_regime` (index.qmd l. 322: `lines=[(5, 8), (27, 28), (37, 38), (47, 48), (65, 69), (76, 78), (92, 92)]`) was written for the function as F176 left it, when (47, 48) was the offset line `shifted = hooke_stress(grid - OFFSETS[-1], ...)` and `keep = ...`, (65, 69) and (76, 78) the two residuals, and 92 the `return fig` added by #541. The figure-status rollout (#531, `0cdde75`) added lines to the function, and the page now shows (crop `MAT6-desk-selection.png`): `role(line, "simulated")`; a lone `)`; `top.set_xlim`, `set_ylim`, `set_xlabel`, `set_ylabel`; three lines from inside a `plot(` call (`s[upto],`, the fitted residual, `color=COLOURS[1],`); and `label="measured minus MAT3 line",`. The offset line, the MAT3 residual and the `return fig` that the paragraph above it announces ("and the line that returns the figure") are not shown. `docs/authoring.md` and the teaching skill cite this selection as the example to follow.
- **Action (B):** Reselect the lines of the current function (the first-loading lines; `fitted`, `shown`; `model`; `shifted`, `keep`; `upto` and both residual expressions; `return fig`), each fragment a whole statement, and shorten the paragraph before it to what the reader needs (the residual definitions and the drawing limits, which the paragraph states well). Central note (class E): no check notices when the lines of a selection move under it; the build checks only a partial header.
- **What stays:** The figure, its caption, alt text and provenance; the paragraph's two residual definitions and the drawing limits.
- **Priority:** necessary. **Status:** confirmed (observed on the page and in the history of the source).

G2 instance: `sensitivity` (48 lines, 26 of them the table). What stays: the loop over `WINDOWS` with `fit_modulus` and the fit through the origin. `ellipse_check` is half table but short.

The rest of the code display is the group's model: `fit_modulus` with its docstring on why the errors come from the scatter, `newey_west_slope_error`, `unloading` (with the mirrored offset construction and its comment), `behind_elastic`, `loop` with the shoelace control, `true_stress_strain`; both full drawing functions behind Figure source links. `landmarks` (25 lines, mostly a dictionary of indices) teaches little but is framed well by its docstring ("What the measurement shows without a model").

### 6. Figures
G5 instance: on the phone the legends and the residual panel of Figure 2 cannot be read (crop `MAT6-phone-fig2.png`); on the desktop the three figures work, with the measurement and the lines apart, the residuals below, the fit window shaded and the attribution on each (crop `MAT6-desk-fig2.png`). G6 instance: the legend "E of the MAT3 lesson", "measured minus MAT3 line".

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Observation after the processing (as MAT5 7.1).
- **Evidence:** Figure 1, the measured path, stands at 11 707 px of 27 979 on the desktop (17 772 of 40 398 on the phone), after the Explanation, six Code listings, the ellipse check, the data card (S5) and the `landmarks` listing and table. The sentence that makes it a first observation is already written: "Before any fit, the figure already answers the question of the unloading. If the steel unloaded elastically, the second branch would fall as steeply as the first one rose. It does not: it leans over."
- **Action (C):** Move Figure 1 with that sentence to a short section before Assumptions (its shaded loop needs a forward clause); the lineage after it keeps its order.
- **What stays:** The figure, the landmarks claim (it can stay where it is), the ellipse check before the loop integral.
- **Priority:** desirable. **Status:** unconfirmed.

Every result names its kind and its limit once ("The table is a sensitivity of the fit to the analysis, not an interval for the steel's modulus"; "What none of these numbers bounds is the error of the instruments"); the prediction of the unloading is stated before the run that refutes it; "What the lab shows" answers all three questions.

### 8. Exercises
No finding. Exercise 1 makes the chord modulus of the reversal quantitative and ties it back ("the recovery includes reverse plastic flow"); exercise 2 turns the load-cell difference into a stress and reasons about what it would do to the slope and the intercept. G7 for the self-check's frame.

### 9. Connections
No finding. MAT3 is named in the opening, the assumptions, the model and the conclusion ("a model needs plasticity with a memory of the loading, which is beyond the elasticity lesson"). S1: the pager puts this lab before MAT5.

### 10. The rendered page
No further finding. Code is 27 % of the height, the lowest of the group; the page is long (27 979 px) because the analysis is, and the order on screen is the order of the argument. At 375 px four tables scroll, the sensitivity table (459 px) with its intercept column off-screen (S3).

**Reading pleasure:** the more readable of the course's two labs: a real steel, a prediction that fails plainly, and an honest account of what the numbers do not bound. The two code paragraphs of 2.1 and 5.1 read like documentation and break the voice; the broken selection is the one place a reader is misled.

**Keep:** the opening's three questions; "What the two columns measure"; the ellipse check before the loop; "Before any fit, the figure already answers the question of the unloading"; the residual autocorrelation check and "the page keeps it"; the paragraph on calibration that no fit can detect; the Bauschinger reading of the reversal; "What the lab shows"; the self-check.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific |
|---|---|---|---|---|
| Group | S1 pager follows `order`: MAT4 → MAT6 → MAT5 → SA5, against the header and curriculum | E (central) | desirable | — |
| Group | S5 data cards open in full before Figure 1, internal words, and the "Derived (dossier)" results stated before the lab derives them | E (central) | desirable | — |
| Group | G1 drawing code shown whole, 763 lines in MAT1 to MAT5 (MAT6 links) | B | desirable | — |
| Group | G2 table formatting in every experiment function | B | desirable | — |
| Group | G3 no closing paragraph in MAT1 to MAT4 | A | desirable | — |
| Group | G5 lab figures unreadable on a phone (MAT5, MAT6) | E (central) | desirable | — |
| Group | S4 `fig-plate`, `fig-arrhenius` in the old form | D | desirable | — |
| MAT1 | 7.1 ends on Verlet's dispersion, no answer to the opening | A | desirable | — |
| MAT1 | 9.1 oscillator, W2's group velocity and Verlet used without naming their lessons | A | optional | — |
| MAT1 | 3.1 a sketch of the diatomic cell (new conceptual diagram) | D | optional | — |
| MAT2 | 2.1 t is hopping and time in one equation; T operator in prose, hopping in code | A (E for a rename) | desirable | — |
| MAT2 | 4.1 Heisenberg picture used, never introduced on the site | A | desirable | — |
| MAT2 | 3.1 conduction answered only in Limits; no closing paragraph | A | desirable | — |
| MAT2 | 10.1 Bloch table hides the closed-form columns at 375 px | C | desirable | — |
| MAT3 | 6.1 `fig-plate`: old form, sequential map for a signed deviation | D | desirable | — |
| MAT3 | 7.1 no closing paragraph | A | desirable | — |
| MAT3 | 4.1 nodal exactness argued in one compressed sentence | A | optional | — |
| MAT3 | 2.1 Saint-Venant "same resultant" (force and moment) | A | optional | yes, unconfirmed |
| MAT4 | 8.1 exercise 2 answered by Limits and the listing before it is asked | A, B | desirable | — |
| MAT4 | 7.1 ends on a scope note | A | desirable | — |
| MAT4 | 5 `correlations` 62 lines, keep the weighted fit of `arrhenius` | B | desirable | — |
| MAT5 | 5.1 296 lines of plotting code; keep `draw_peaks`'s residual lines | B | desirable | — |
| MAT5 | 5.2 analysis of variance, autocorrelation and slope fit neither shown nor linked | B | desirable | — |
| MAT5 | 7.1 first observation at 40 % of the page | C | desirable | — |
| MAT5 | 10.1 49 694 px on a phone; reflections and extrapolation tables hide their key columns | C | desirable | — |
| MAT6 | 5.1 the `draw_elastic_regime` selection drifted: shows formatting and fragments of calls, hides the offset line, the MAT3 residual and the return the prose announces | B (+E central check) | necessary | — |
| MAT6 | 2.1 `offset_crossing` elided and narrated in a 150-word paragraph | B, A | desirable | — |
| MAT6 | 7.1 first observation after the processing; its sentence already exists | C | desirable | — |
| Intro | "the eigenvalues of a finite chain" where MAT1 uses a ring | A | optional | — |

Scientific escalations: one, optional (MAT3 2.1, the statement of Saint-Venant's principle). The numbers, derivations and claims of all six lessons were checked by hand where the page allows it (dispersion edges and sound speeds, the Verlet group-velocity excess, the Bloch centre and the 4πt/N step, the hanging rod's 6.925 mm and 17.70 MPa, c_v at 1000 K, D_v = Γa², f = 1/(π − 1), the Bragg angles and displacement errors of MAT5's exercises, the MAT5 budget sum, MAT6's recovery, chord, intercept strain and true stress) and agree.
