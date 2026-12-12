# F160 assessment, first group: Thermodynamics and statistical physics (pilot, 2026-12-09)

Read-only assessment by two readers under the rubric agreed on 2026-12-09; site built from commit 094f0c1. No lesson was changed. Part 1 holds T0 to T5, part 2 holds T6, T9, T10, T11, T7, T8 (curriculum order). Not yet triaged by the owner.

---

# F160 assessment pilot: Thermodynamics and statistical physics, part 1 (T0 to T5)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(section 0 governs). Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/...` (built from
commit `094f0c1`) were fetched as HTML and read as rendered text (executed
tables, claim labels, captions, header and footer). Full-page screenshots
were taken with Playwright (Chromium) at 1280 px and 375 px and read in
clipped parts; a small probe measured, per page, the height taken by code,
figures and the whole page, and every display equation or table that
scrolls sideways at 375 px. Sources: each `index.qmd`, the excerpted
functions in `src/pbc/abm/`, `src/pbc/thermodynamics/` and
`src/pbc/thermodynamics/experiments/`, the course introduction
`site/courses/thermodynamics/index.qmd` (rendered), and T6
(`thermodynamics/07-heat-conduction-and-diffusion`) as the successor of T5.

**Measured page balance** (desktop, 1280 px; code = height of all listings):

| Lesson | Page height | Code blocks / lines | Code share of height | Figures | Figure share |
|---|---|---|---|---|---|
| T0 | 18 717 px | 15 / 223 | 35 % | 2 | 3.5 % |
| T1 | 12 999 px | 13 / 139 | 37 % | 1 | 2.5 % |
| T2 | 12 147 px | 13 / 128 | 33 % | 1 | 2.7 % |
| T3 | 17 641 px | 18 / 250 | 40 % | 1 | 1.8 % |
| T4 | 19 340 px | 19 / 298 | 43 % | 2 | 3.5 % |
| T5 | 18 052 px | 16 / 279 | 41 % | 2 | 5.1 % |

**Pointers that hold for all six lessons** (given once here; each lesson's
record decides whether it is a finding there):

- No lesson uses `source_link`: every `draw_*` function and every
  experiment function is shown whole with `excerpt(f)`. About half of each
  experiment function is the `experiment.table(...)` call (row tuples,
  column formats, and a caption string that the rendered table repeats
  directly below it).
- The site's Previous/Next rows follow the global learning path
  (`src/pbc/authoring/path.py`, `previous_and_next`), not the course: the
  header says "Thermodynamics and statistical physics, lesson N of 12",
  while Previous/Next can point outside the course or skip the course's
  next lesson (T0, T1, T5).
- On a phone the opening paragraph of every lesson starts about 1 500 px
  down, below the title, the metadata box and the completion box
  (screenshot `T0-phone-00`). This is the page template, not the lesson.
- None of the six lessons has a revision under the voice and teaching
  principles (F115/F116, ADR 023); their last content features are F11/F31
  (T0), F70 (T1 to T3), F75 (T4, T5). T5 had F171 for one figure.

---

## T0, Particles in a box (`site/lessons/agents-abm/01-particles-in-a-box/`)

- **Slot:** T0 ("Gas from simple agents" in `site/curriculum.yaml`), course lesson 1 of 12.
- **Archetype:** agent-based model (main), with a model checked against theory.
- **Earlier revisions:** F11 (first lesson of the strand), F31 (agent and Lean editorial pass), F70, F117 (Run this experiment), commit `8e8b9fc` (the acceptance rule with 12 seeds and stated allowances). None under the F115/F116 principles or ADR 023.
- **Central question (reader's statement):** Why does a gas whose molecules only ever meet a wall or a neighbour push with a steady pressure and show one particular curve of speeds?
- **Answer (reader's statement):** Because the many elastic collisions relax any start to the Maxwell (Rayleigh) distribution and the wall impulses average to the virial pressure; a model with only local rules reproduces both within a stated statistical rule, and is precise enough to reject the ideal gas law without the area of the discs.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (partly a repeat of the Explanation).
- **Evidence:** Introduction, third paragraph: "The lesson then measures these from the whole. The pressure on the walls is the impulse the walls gave, per second and per length. The distribution of speeds is read off the discs." The definitions are given again, with the reasoning, in "Pressure" and "The distribution of speeds".
- **Action (A):** Keep from this paragraph the prediction ("collisions that start from discs of one speed should produce the Maxwell distribution, and the walls should feel the pressure of the gas law") and the kind of evidence in one clause; cut the two definitional sentences.
- **What stays:** The first two paragraphs; the statement of the evidence kind (numerical checks of a model against a theory, no real gas), which an agent-type lesson must give at once.

### 2. Language

**Finding 2.1**
- **Weakness:** Sentence without a stated purpose (cryptic sentence).
- **Evidence:** Directly after the kinetic-theory table (`index.qmd` l. 394): "The kinetic energy is the same in every run, because the collisions and bounces conserve it and every run starts with the same." The reader cannot tell what this says about the table.
- **Action (A):** Say what it is for, e.g. that the temperature, and so the ideal pressure, is the same in every run, so the spread of P / P_ideal is the spread of the wall impulse alone; or cut it.
- **What stays:** The table, the claim label and its numbers.

**Reading pleasure (assessed here and under item 10).** The opening paragraph is a pleasure to read ("Neither the pressure nor the curve belongs to any molecule. They belong to the many."), and the tolerance section is dense but honest and earns its place. What lowers the pleasure is not the prose but the page: seven long assumptions before the model is described (item 7) and long listings between each result and the reader (items 5, 10).

### 3. Physical intuition

No finding. "From a local rule to a whole" gives the picture (three steps, only two of them involve a neighbour) before any equation, and "Pressure" builds the gas law from one bounce ("A disc of mass m that bounces off a wall with normal speed v_n gives the wall the impulse 2 m v_n") before the virial correction.

### 4. Mathematics

No finding. The non-trivial steps are shown (the wall flux, B_2 for hard discs, the polar-coordinate integral, the moment ratio 2 via the exponential distribution of v^2); the one result not derived is marked honestly: "That series is quoted here, not derived." The `\qquad` joins (l. 151, 171) fit at 375 px and do not hurt.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_relaxation` (11 lines) stands between the relaxation table and Figure 1, `draw_speeds` (19 lines) between the claim and Figure 2 (Worked examples, both sections; screenshot `T0-desk-07`). Read first: `draw_speeds` pools the speeds and takes the temperature from the pooled speeds; the pooling is stated in the sentence after the figure, the temperature in the caption ("at the measured temperature").
- **Action (B):** Replace both listings by `source_link(..., figure=True)` under their figures.
- **What stays:** The figures, captions, alt texts and the sentence on pooling.

**Finding 5.2**
- **Weakness:** Long listing that teaches no physics in its second half (table formatting).
- **Evidence:** `relaxation_history` (31 lines) and `kinetic_theory_check` (50 lines): after the computation, 15 and 30 lines of `experiment.table(...)` rows, formats and a caption string that the rendered table repeats below (screenshot `T0-desk-08`). Also `denser_gas` and `same_seed` in the solutions.
- **Action (B):** Exact selections of the computing lines (the loop over seeds, `speed_ratio`, the two `assert`s and `settled`; the three `agreement(...)` calls), with the `experiment.table` part behind the "Full function" link.
- **What stays:** The two `assert` guards on the relaxation (the claim depends on them), the three `agreement` calls with their allowances, the module region with `SEEDS`, `THRESHOLD`, `PRESSURE_ALLOWANCE`, and the listings of `step`, `measure`, `virial_correction`, `agreement`, which are the method and are well chosen.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (older figure form).
- **Evidence:** Both figures are drawn with `plt.subplots(figsize=(6.4, 3.6))` and hex colours, not with `pbc.figure_language` (`particles_in_a_box.py` l. 111, 180). At 375 px the tick labels, axis labels and legend of Figure 1 are a few pixels high (screenshot `T0-phone-13`).
- **Action (D):** Redraw both with `figure_style`/`figsize` and `FIGURE_COLOURS`, same values; record before and after.
- **What stays:** Data, series, captions, alt texts, figure status.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Limits stated far from where they apply (long first reading of the assumptions).
- **Evidence:** "Assumptions" (l. 63 to 113): seven paragraphs, about 1 500 px on desktop and 3 100 px on a phone, before the model is described. They use terms the reader has not met ("within a stated allowance for what the term leaves out", assumption 3) and explain floating-point divergence on other machines (assumption 7), which "What the tolerance means" explains again where it matters.
- **Action (A):** Shorten the first reading of assumptions 3, 4 and 7 to the condition each names, and recall it by a pointer where it is used (the allowance in "What the tolerance means", the step in the first worked example).
- **What stays:** All seven assumptions and their conditions; the section and its identifier.

**Finding 7.2**
- **Weakness:** Ends on a hedge, no conclusion (already noted in the voice-guide audit, unchanged).
- **Evidence:** The last prose before Limits (l. 431): "The histogram pools the speeds of all discs of the twelve runs, which is allowed for a picture and not for the standard error".
- **Action (A):** End the worked examples with a short paragraph that answers the opening question (the curve and the pressure appear although no rule names them, and the check sees even the area of the discs), and keep the pooling remark as a clause before it.
- **What stays:** The claim, the numbers, the pooling caveat.

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** Exercise tests a detail; the archetype's check that the behaviour comes from the rule and not from a parameter choice is missing.
- **Evidence:** Exercise 2, "Same seed, same gas", tests that a seed reproduces a run. Exercise 1 changes the density. No run starts from another non-Maxwell distribution, so the learner never sees that the Maxwell curve does not come from the one-speed start.
- **Action (E):** Consider an exercise (or replace exercise 2) that starts the gas from a different distribution, e.g. two speeds, and asks whether the same curve appears.
- **What stays:** Exercise 1 and its solution.

### 9. Connections

No finding in the text: it names what it takes ("the collision of the momentum and collisions lesson", `hard_sphere_collision`) and prepares the later lessons ("A simpler tolerance, the one the later lessons of the thermodynamics course use, is four standard errors of six runs").

**Finding 9.1 (observation)**
- **Weakness:** Navigation does not follow the course.
- **Evidence:** Header and footer: "Course: Thermodynamics and statistical physics, lesson 1 of 12", then "Previous: Capstone: the Scientific Agent Testbench", "Next: Proving what the simulation showed". The course's next lesson, Random walks and diffusion, is not linked. The slot row reads "T0, Gas from simple agents" beside the title "Particles in a box".
- **Action (E):** Outside the lesson: decide whether a page reached from a course shows the course's previous and next lessons (generated by `previous_and_next`), and align the slot title with the lesson title in the curriculum.
- **What stays:** The lesson.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hidden at phone width.
- **Evidence:** The kinetic-theory table has seven columns; at 375 px it is 685 px wide in a 318 px column, so "tolerance" and "within the tolerance", the verdict the claim reports, are off-screen.
- **Action (C):** Split the table (values; then difference, tolerance, verdict) or transpose it, recording the executed-output diff.
- **What stays:** Every number and verdict.

Balance: code is 35 % of the page height, figures 3.5 % (see items 5 and 6; not counted again). The order on screen is the order of the argument.

**Keep:** the opening question and "They belong to the many"; the definition of emergence by what no rule mentions; the pressure derived from one bounce; the acceptance rule with its allowance, fixed before the runs and honest about its own limits; the third row of the kinetic-theory table, which shows the check can reject the ideal gas law; the self-check on what one moment ratio shows.

---

## T1, Random walks and diffusion (`site/lessons/thermodynamics/01-random-walks-and-diffusion/`)

- **Slot:** T1, course lesson 2 of 12.
- **Archetype:** model or simulation.
- **Earlier revisions:** F70, F117. None under the principles.
- **Central question:** How fast does a crowd of walkers spread when each takes independent random steps, and what does that speed have to do with the steps?
- **Answer:** The mean squared displacement grows in proportion to time, ⟨r²⟩ = 4Dt in the plane with D = ℓ²/(4τ), because the cross terms of independent steps cancel; one walker's distance grows only like √t. The simulation agrees in slope (2.8 standard errors) and in shape (three radii).

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph that gives the answer before the question can be felt.
- **Evidence:** Introduction, second paragraph (l. 50 to 55): "The lesson then measures how far many walkers have gone from the start, finds that the square of the distance grows in proportion to the time, and reads off a diffusion coefficient." The first paragraph ends on a good question ("How fast does the crowd spread, and what does that speed have to do with the knocks?"); the next one answers it, and "The data are simulated; no real ink is measured" repeats the first limit.
- **Action (A):** Replace the list of what the lesson finds by what it will let the reader answer (the walker of the kinematics lesson with a random velocity; a prediction to check); keep the evidence kind once, as a clause.
- **What stays:** The first paragraph; the link to the kinematics lesson; the Limits text.

### 2. Language

No finding. The prose is plain and varied; "The mean squared displacement grows in proportion to time. That is the diffusion law, and it is a property of the crowd" is the kind of sentence the voice guide asks for. **Reading pleasure:** the most pleasant page of the six to read: short, one clear question, a derivation that fits in a screen, and an interpretation that combines two checks.

### 3. Physical intuition

No finding. Ink and smell before the rule; after the derivation the result in words, including the counterintuitive point (one walker's distance grows like √t, not t), which the self-check then tests.

### 4. Mathematics

No finding. The one non-trivial step, the vanishing of the cross terms, is shown with its reason ("a direction and its opposite are equally likely"); the Gaussian shape is honestly attributed to the central limit theorem with its condition (many steps).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_msd` (15 lines) between the table of ⟨r²⟩ and Figure 1 (Worked examples, "The mean squared displacement grows with time"). It computes nothing the text does not state (the line 4Dt).
- **Action (B):** `source_link(experiment.draw_msd, figure=True)` under the figure.
- **What stays:** Figure, caption, alt text.

**Finding 5.2**
- **Weakness:** Table formatting in experiment listings.
- **Evidence:** `msd_run` (24 lines, 12 of them `experiment.table`), `diffusion_check` (16 lines, the wrong-prediction line `wrong = abs(mean_d - 2.0 * predicted_d) / error_d` among table code), `radial_check` (30 lines), and both solutions.
- **Action (B):** Exact selections of the computing lines; in `radial_check` keep the radii from the inverted prediction and the loop over the runs.
- **What stays:** `random_walks`, `diffusion_coefficient`, `predicted_diffusion_coefficient` shown whole (they are the model and the estimator), and the setup region.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (older figure form).
- **Evidence:** `draw_msd` uses `figsize=(6.4, 3.6)` and hex colours (`random_walks_and_diffusion.py` l. 70), the form whose labels are a few pixels high on a phone (as in T0).
- **Action (D):** Redraw with the figure language, same values.
- **What stays:** Series, caption, alt text, status.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Unmotivated step (a control appears without its reason).
- **Evidence:** "The diffusion coefficient against the step rule" (l. 234) says only that the mean "is compared with the prediction"; the table then has a second row, "a coefficient twice as large", explained only afterwards by the claim ("so the check can tell the two apart").
- **Action (A):** One sentence before the cell saying why a wrong prediction is tested (a check that cannot fail shows nothing), as T2 does.
- **What stays:** Both rows, the claim and its numbers.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC, observation)**
- **Weakness:** An identity presented as a statistical agreement.
- **Evidence:** Exercise 1, "A doubled step": `doubled_step` draws the doubled walks with the same seeds as the first run (`np.random.default_rng(seed) for seed in SEEDS`), and `random_walks` draws the directions independently of `step_length`, so every doubled path is exactly twice the original and the ratio is exactly four by construction. The page reports "standard error of the ratio 0.05" and (l. 370) "The ratio is within a few standard errors of the prediction."
- **Action (E):** Separately scoped: draw the doubled walks from other seeds so the ratio is a measurement, or state that with the same seeds it is a scaling identity; the sentence and the table column then change.
- **What stays:** The question, the hint, the derivation that D scales with ℓ².

The two exercises are of one kind (change a parameter, rerun, compare D); exercise 2 is still a good test of the factor 2d. Not a separate finding.

### 9. Connections

**Finding 9.1**
- **Weakness:** Terminology that does not match the neighbour (a wrong attribution).
- **Evidence:** Introduction (l. 54): "they use the tolerance of the gas lesson: four standard errors over independent runs." The gas lesson (T0) uses another rule (twelve runs, Student t at one in a thousand, plus an allowance) and calls four standard errors of six runs "a simpler tolerance, the one the later lessons ... use".
- **Action (A):** "they use the simpler tolerance that the gas lesson describes: four standard errors over six independent runs".
- **What stays:** The tolerance itself and "What the tolerance means".

Navigation: Previous is "Independently checkable reports and research memory", not T0 (see the shared pointer; recorded under T0, 9.1).

### 10. The rendered page

No further finding. The order on screen is the order of the argument; code is 37 % of the height (items 5.1, 5.2). At 375 px the per-run and fraction tables scroll a little (520 and 506 px in 318 px), with the first columns visible.

**Keep:** the ink-and-smell opening; the derivation by cancelling cross terms; the second check on the shape with the same D, and its combined interpretation ("together they say that the walkers spread by the law and in the shape that the step rule predicts"); the multiple-choice self-check with a tempting wrong answer.

---

## T2, Kinetic theory of gases (`site/lessons/thermodynamics/02-kinetic-theory-of-gases/`)

- **Slot:** T2, course lesson 3 of 12.
- **Archetype:** model or simulation (derivation first, then the check).
- **Earlier revisions:** F70, F117. None under the principles.
- **Central question:** Where does the Maxwell distribution of speeds come from, and why does only the temperature appear in it?
- **Answer:** Isotropy and independent components force each component to be a zero-mean Gaussian, which has one scale, and that scale is the temperature; the simulated gas follows the derived curve at five quantiles, and a temperature 10 % off is rejected.

### 1. Introduction

No finding. The first paragraph puts the puzzle in the reader's terms (no molecule keeps its speed, yet the fraction above a value is steady); the second says why this lesson exists after T0 ("asks the question in the other order").

### 2. Language

No finding. **Reading pleasure:** good; "A check that cannot fail is worth nothing" opens the best section of the page.

### 3. Physical intuition

No finding. "What the distribution has to be" starts from two properties the reader can picture (no preferred direction; components that do not influence each other) and says what the argument does not show ("It does not show that they do; that is what the simulation tests").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the one non-trivial step of the lesson's answer).
- **Evidence:** "What the distribution has to be" (l. 98): "and putting v_y = 0 and then differentiating shows that ln h is a constant minus a constant times v_x²." The functional equation, why its solution is linear in v², and why the constant must be negative (normalisation) are not shown; this is exactly the step that answers "why only the temperature".
- **Action (A):** Show the two lines: with φ(s) = ln g(s) − 2 ln h(0), the equation becomes φ(a + b) = φ(a) + φ(b); differentiating in a gives φ′(a + b) = φ′(a), so φ′ is a constant; a normalisable density needs it negative.
- **What stays:** The displayed equation for h(v_x) and the definition of the temperature.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_speed_distribution` (19 lines) between the wrong-temperature result and Figure 1. It pools the runs and uses the mean temperature; the sentence after the figure states the pooling.
- **Action (B):** `source_link(..., figure=True)`.
- **What stays:** Figure, caption, alt text, the pooling sentence.

**Finding 5.2**
- **Weakness:** Table formatting in experiment listings; a near-duplicate listing.
- **Evidence:** `quantile_check` (29 lines, 14 of table code), `mean_speed_check` (31 lines), and `wrong_temperature` (26 lines), which repeats `quantile_check` except for `scale = 1.1`.
- **Action (B):** Exact selections of the computing lines; for `wrong_temperature`, a selection of the `scale` line and the call that uses it.
- **What stays:** `speed_cdf`, `speed_quantile`, `fractions_below` shown whole; they are the model and the measurement.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (older figure form).
- **Evidence:** `draw_speed_distribution` uses `figsize=(6.4, 3.6)` and hex colours (`kinetic_theory_of_gases.py` l. 100).
- **Action (D):** Redraw with the figure language, same values.
- **What stays:** Series, caption, alt text, status.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** No conclusion; the opening question is not answered at the end.
- **Evidence:** The last prose before Limits (l. 259) is about a side result: "The mean speed is larger than the most probable speed, as the long tail of the density requires ...". The question "why does only the temperature appear in it?" is answered in the Explanation and never returned to.
- **Action (A):** End the worked examples with two sentences that answer the opening: the shape comes from symmetry and independence, the only free scale is the temperature, and the gas of T0 obeys it at every quantile tested.
- **What stays:** The mean-speed result and its numbers.

### 8. Exercises

No finding. Exercise 1 (a hotter gas: same curve in units of √(k_BT/m)) tests "only the temperature", the central idea; exercise 2 (no relaxation) tests the condition of the derivation. They differ in kind.

### 9. Connections

**Finding 9.1**
- **Weakness:** Terminology that does not match the neighbour (as T1, 9.1).
- **Evidence:** Introduction (l. 55) and "The check" (l. 143): "with the tolerance of the gas lesson: agreement within 4 standard errors". T0's rule is a different one.
- **Action (A):** "the simpler tolerance of the gas lesson" (or "of the random-walk lesson"), in both places.
- **What stays:** The tolerance and its stated chance of a false failure.

What it takes from T0 is named well ("This lesson takes that gas as it is, from `pbc.abm.gas`").

### 10. The rendered page

No finding. The shortest page; code 33 %. At 375 px the mean-speed table scrolls (496 px in 318 px) with its first columns visible.

**Keep:** the symmetry derivation as the answer to "why only the temperature"; "A wrong temperature is seen" with its opening sentence and its table; the honest limit "The temperature is not independent"; exercise 1.

---

## T3, Entropy from ensembles (`site/lessons/thermodynamics/03-entropy-from-ensembles/`)

- **Slot:** T3 ("Entropy and thermodynamic equilibrium" in the curriculum), course lesson 4 of 12.
- **Archetype:** model or simulation.
- **Earlier revisions:** F70, F117, the correction `8da6768` (#380, the self-check). None under the principles.
- **Central question:** What makes the spreading of a gas a one-way street when every collision could run backwards, and what does it mean that the entropy goes up?
- **Answer:** The entropy is the logarithm of a count of microstates; the spreading carries the ensemble into macrostates that hold almost all microstates, so the ensemble entropy rises to N ln 2 (checked against the exact distribution); a return is not forbidden, only rare, with odds that fall as 2^-N; and an entropy estimated from a finite ensemble is biased low.

### 1. Introduction

No finding. The released gas and the reversible collisions make a real puzzle, and the second paragraph gives the frame of the answer ("The answer of statistical physics is a count") before the model.

### 2. Language

**Finding 2.1**
- **Weakness:** Heading that says something the model does not contain.
- **Evidence:** Heading (l. 251): "The ensemble heats up to its equilibrium". The model has no heat or temperature; Limits says so: "Mixing, temperature, and heat are not part of the model."
- **Action (A):** "The ensemble relaxes to its equilibrium" (or "The entropy of the ensemble rises").
- **What stays:** The section and its cells.

**Finding 2.2 (SCIENTIFIC, observation)**
- **Weakness:** Cryptic sentence that asserts something other than what the model does.
- **Evidence:** Assumption 3 (l. 73): "it is not reversible in time in the sense that a trajectory of the model can be run backwards with the same probability only on average." The sentence is hard to parse; and at the level of microstates the shuffle's transition probabilities are symmetric, so the chain at equilibrium is reversible (detailed balance with the uniform distribution). What the lesson needs is that the dynamics is random rather than Newtonian.
- **Action (E):** The content of an assumption: to be rewritten under its own review (e.g. "it is a random process, not a deterministic one; at equilibrium it obeys detailed balance").
- **What stays:** The other sentences of the assumption, including the parity argument.

**Reading pleasure:** high in the Explanation (two limiting cases of the ensemble entropy, the bias explained by "the observed distribution is rougher than the true one"); lower in the worked examples, where five listings with table code come before the interesting table (item 5).

### 3. Physical intuition

**Finding 3.1**
- **Weakness:** Question not answered at the end (result not tied back to the opening).
- **Evidence:** The opening asks what makes the spreading a one-way street. The worked examples end on the bias of the estimator ("The shortfall therefore stays many standard errors long and has to be corrected, not averaged away."); the clearest answer to the opening is in Limits, "Recurrence" ("the model does not forbid the reverse of the spreading, it makes it rare").
- **Action (A):** A closing paragraph before Limits: the entropy rose because the boxes moved into the macrostates with most microstates; a return is possible and rare, by the count; then point to "Recurrence" and to "A shuffle is not Newton's laws" for what the model leaves open.
- **What stays:** The equilibrium claim and its interpretation; both limits as written.

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC, observation)**
- **Weakness:** Step left to trust: the quoted tool does not give the stated result.
- **Evidence:** "Microstates, macrostates" (l. 103): "Stirling's approximation ln N! ≈ N ln N − N gives ln C(N, N/2) ≈ N ln 2 − ½ ln(πN/2)". The quoted form yields only N ln 2; the −½ ln(πN/2) term needs the next term, ½ ln(2πN). The code uses the refined form (`stirling_log_multiplicity_half`, `entropy.py` l. 34 to 36), and the table shows it.
- **Action (E):** An equation: quote Stirling's form with ½ ln(2πN) under a separate review.
- **What stays:** The resulting approximation, the table, the interpretation of N ln 2.

The relaxation of ⟨n⟩ and the two limiting cases of the ensemble entropy are derived step by step; no finding there.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_entropy_growth` (28 lines) between the entropy table and Figure 1.
- **Action (B):** `source_link(..., figure=True)`.
- **What stays:** Figure, caption, alt text.

**Finding 5.2**
- **Weakness:** Table formatting in experiment listings (18 blocks, 250 lines).
- **Evidence:** `counting` (18 lines, almost all table), `stirling` (24), `ensemble_runs` (33), `mean_check` (35), `equilibrium_check` (38), and both solutions.
- **Action (B):** Exact selections of the computing lines (in `equilibrium_check`: the loop over sizes and seeds, `raw`, `corrected` with `plug_in_bias`), the table calls behind the link.
- **What stays:** `ehrenfest_ensemble`, `gibbs_entropy`, `plug_in_bias`, `exact_distribution` shown whole: they are the model, the estimator and the reference.

**Finding 5.3**
- **Weakness:** A name in the code the prose never gives.
- **Evidence:** The model function is `ehrenfest_ensemble`, and the docstring of `exact_distribution` says "the urn"; the prose never names the Ehrenfest urn model, so the reader meets an unexplained name in the listing.
- **Action (A):** Name it once in the Explanation ("the Ehrenfest urn model").
- **What stays:** The code.

### 6. Figures

No finding. Figure 1 uses the figure language; the ensemble, the exact distribution and N ln 2 are told apart by line style; the caption states the conclusion and the sentence after it interprets ("which does not decrease at any step").

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Claim moved by wording (subject of the sentence).
- **Evidence:** Limits, "Recurrence" (l. 363): "With twelve particles the ensemble returns to a state with all particles on the left every few thousand steps on average". It is one box that returns; the ensemble's entropy, as the page states, does not decrease.
- **Action (A):** "each box returns ...".
- **What stays:** "every few thousand steps", the 2^-N odds, the conclusion.

The interpretation of the equilibrium table is excellent (why the shortfall stays many standard errors); no finding there.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Result without interpretation.
- **Evidence:** Exercise 2 asks "how many does the exact formula give?"; the solution ends on the table (118.3 by the formula, 121 in the ensemble) with no sentence on whether they agree and why one ensemble can differ. Exercise 1 has one ("The shortfall is of the size asked for.").
- **Action (A):** One sentence after the table.
- **What stays:** The table and the formula.

Both exercises apply formulas (bias size, relaxation time); the central idea is tested by the self-check, which does it well. Not a separate finding.

### 9. Connections

**Finding 9.1**
- **Weakness:** Repetition across the sequence.
- **Evidence:** "What the tolerance means" is the third statement of the four-standard-error rule in a row (T1 "What the tolerance means", T2 "The check", T3 "What the tolerance means"), with nearly the same sentences ("With six runs the standard error is itself uncertain, so chance alone exceeds four standard errors in about one case in a hundred").
- **Action (A):** Replace the subsection by one sentence that recalls the rule of T1 and says what is new here (the bias, which the tolerance does not cover).
- **What stays:** The rule as applied, the claims.

**Finding 9.2 (observation)**
- **Weakness:** Two names for one lesson in the header.
- **Evidence:** "Slot: T3, Entropy and thermodynamic equilibrium" above a lesson titled "Entropy from ensembles"; the course introduction uses the title.
- **Action (E):** Align the curriculum's slot title (a curriculum change, outside the lesson).
- **What stays:** The lesson.

It names what it takes from T1 well ("a random walk of the number on the left, as in the diffusion lesson").

### 10. The rendered page

No further finding. Code is 40 % of the height with one figure (1.8 %); the cause is items 5.1 and 5.2. At 375 px five tables scroll slightly, with the key columns visible.

**Keep:** the opening puzzle; the two limiting cases of the ensemble entropy; the honest limits "A shuffle is not Newton's laws" and "Recurrence"; the equilibrium check and its explanation of a bias that does not average away; the self-check on why the ensemble's entropy rises while each box has none.

---

## T4, Ising model and phase transitions (`site/lessons/thermodynamics/04-ising-model-and-phase-transitions/`)

- **Slot:** T4, course lesson 5 of 12.
- **Archetype:** model or simulation.
- **Earlier revisions:** F75. None under the principles.
- **Central question:** Can a finite lattice, which strictly has no phase transition, still tell where the transition of the infinite lattice is (after checking that the sampler is right and that the magnetisation follows Onsager)?
- **Answer:** Yes, through the crossing of Binder cumulants of two sizes: the crossings of L = 4/8 and 8/16 lie 1.6 % and 0.5 % below Onsager's T_c, several standard errors, so the distance is a finite-size shift that shrinks with size, not noise.

### 1. Introduction

No finding. Iron, "which of two tendencies wins", and "The change is sharp ... although every ingredient is smooth" make one of the best openings of the course; the three questions of the second paragraph are the lesson's questions, not a table of contents.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence where the conclusion should be.
- **Evidence:** Last sentence before Limits (l. 355): "A statement of T_c from these lattices alone is a statement of a value that moves upwards with size, and its distance from the exact 2.2692 is the size of that shift, not the statistical error."
- **Action (A):** Say it plainly as the answer to the third question: the crossings estimate T_c from below, the estimate rises towards Onsager's value as the lattices grow, and its present distance is the finite-size shift, not noise.
- **What stays:** The claim, the percentages, 2.2692.

**Reading pleasure:** the prose is the most inviting of the six (iron, the checkerboard explained in one sentence, the self-check); the page is not (43 % code, two 30- to 40-line drawing listings).

### 3. Physical intuition

No finding. "A finite lattice has no transition" says why before the Binder cumulant is introduced, and the cumulant's two limits (2/3 ordered, 0 disordered) are given in words.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined equations that scroll on a phone.
- **Evidence:** C and χ joined by `\qquad` (l. 124) and the two forms of T_c (l. 135): at 375 px 400 and 397 px wide in a 318 px column, so χ and the value 2.269 are off-screen.
- **Action (B):** Put each pair in an `equation-pair` div.
- **What stays:** The equations.

Detailed balance and the Metropolis rule are motivated; Onsager's results are quoted as results, which is right for this lesson.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, hiding the only calculation of a displayed quantity.
- **Evidence:** `draw_magnetisation` (39 lines) and `draw_binder_crossing` (33 lines, screenshot `T4-desk-09`). The second computes the cumulants and their errors (`value, error = jackknife(cumulant, moments[size])`), which appear nowhere else on the page: Figure 2 is the only display of U(T).
- **Action (B):** In `draw_binder_crossing`, an exact selection of the jackknife line with the loop header, the rest behind the Figure source link; `draw_magnetisation` by `source_link(..., figure=True)`.
- **What stays:** Both figures, captions, alt texts.

**Finding 5.2**
- **Weakness:** Table formatting in experiment listings.
- **Evidence:** `exact_check` (39 lines), `magnetisation_table` (31), `susceptibility_peaks`, `crossing_check` (28), and the two solutions; about half of each is `experiment.table`.
- **Action (B):** Exact selections of the computing lines.
- **What stays:** `metropolis_sweep` (its acceptance line is the method), `simulate`, `exact_averages`, `crossing`, `jackknife` shown whole; the parameter regions.

### 6. Figures

**Finding 6.1 (SCIENTIFIC)**
- **Weakness:** Caption claims more than the evidence.
- **Evidence:** Figure 1 caption (`fig-cap`, l. 272): "Below the critical temperature the magnetisation of every lattice follows Onsager's curve". The table shows, below T_c = 2.269, L = 8 at 0.8323 and 0.7973 against 0.7848 and 0.6719 (T = 2.20, 2.25), L = 16 at 0.8033 and 0.7540. The claim is scoped to L = 32 and T ≤ 2.1.
- **Action (B):** Restore the scope of the claim in the caption ("well below the critical temperature ...").
- **What stays:** The second half of the caption, the claim label, the figure.

**Finding 6.2**
- **Weakness:** Figures in the older form, small on a phone.
- **Evidence:** Both drawn with `plt.subplots(figsize=(6.4, 3.8))` / `(6.4, 3.6)` (`ising_model_and_phase_transitions.py` l. 182, 284), not the figure language. The Binder figure itself is clear on desktop (screenshot `T4-desk-10`).
- **Action (D):** Redraw with the figure language, same values.
- **What stays:** Series, error bars, the T_c marker, captions.

### 7. Experiments and results

No finding. The sampler is checked against an exact enumeration before it is trusted; each table is interpreted ("On a grid this coarse the position of the peak is a rough guide, not an estimate"); the kind of each result is clear; Limits are specific (critical slowing down, no extrapolation).

### 8. Exercises

**Finding 8.1**
- **Weakness:** The question of the exercise is not answered.
- **Evidence:** Exercise 2 (l. 454) asks "How does it compare with T_c?"; the solution gives the table (peaks at 2.511 and 2.439) and stops.
- **Action (A):** One sentence: both peaks lie above T_c and move towards it as L grows, the same finite-size shift as the susceptibility, here without statistical error.
- **What stays:** The table.

Exercise 1 (deriving T_c from Onsager) tests algebra rather than the central idea; with exercise 2 it is a fair pair.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (what the earlier lesson established is used without being named).
- **Evidence:** T3 is the only prerequisite, but the page never mentions entropy or T3. It uses what T3 built: a random process that relaxes an ensemble to its equilibrium distribution ("A Markov chain moves from configuration to configuration"), and the competition of "two tendencies" is the energy–entropy competition that T3's counting prepares.
- **Action (A):** One sentence in "The Metropolis algorithm" naming T3's shuffle as the simplest such chain (equilibrium uniform; here Boltzmann), and optionally one clause in the opening on the randomising tendency as entropy.
- **What stays:** Everything else; no new derivation.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide tables hide the column the claim reads, at phone width.
- **Evidence:** At 375 px the exact-check table (7 columns) is 712 px wide and the magnetisation table 564 px in a 318 px column; only "temperature", "Onsager" and "L = 8" are visible, and the L = 32 column with its standard error, which the claim uses, is off-screen (screenshot `T4-phone-10`; its caption is cut too).
- **Action (C):** Split or transpose the two tables (e.g. L = 32 and its error beside Onsager first), recording the executed-output diff.
- **What stays:** All values.

Balance: code is 43 % of the page height (items 5.1, 5.2).

**Keep:** the iron opening and its three questions; the exact enumeration as the first check; the explanation of why ⟨|m|⟩ is used; the Binder crossing with its honest reading as a shift; the self-check with the √(2/π)/L estimate; the limits on critical slowing down and on iron.

---

## T5, Molecular dynamics (`site/lessons/thermodynamics/05-molecular-dynamics/`)

- **Slot:** T5, course lesson 6 of 12.
- **Archetype:** model or simulation.
- **Earlier revisions:** F75; F171 (figure language, `draw_energy_drift`). None under the voice and teaching principles.
- **Central question:** When interacting particles are moved by Newton's laws, do the averages of the motion mean thermodynamics: is the energy kept by the integrator, and is it shared as statistical physics says?
- **Answer:** Yes for this small system: velocity Verlet keeps the energy in a bounded, second-order fluctuation (measured order 2.13, drift at most 0.07 of it), light and heavy particles reach one kinetic temperature (within 1.1 standard errors), and the virial pressure lies above the ideal gas, the repulsive cores dominating at this temperature.

### 1. Introduction

No finding. It starts from what the earlier gas lacked ("hard discs that only collide. Real molecules attract each other ...") and turns the method into two conditions the reader can see the point of ("Two things have to hold for the averages to mean anything").

### 2. Language

**Finding 2.1**
- **Weakness:** Ends on a hedge; repetition.
- **Evidence:** Last sentence of the worked examples (l. 324): "These are numbers for this model fluid, its cut-off, and its small size, and the lesson makes no comparison with a measured fluid." Limits says it again ("No measurement"), and so does the opening ("The data are simulated").
- **Action (A):** End on what was established (the two conditions hold and the pressure follows from the motion); leave the scope to Limits.
- **What stays:** The Limits items.

**Finding 2.2 (SCIENTIFIC)**
- **Weakness:** Wording stronger than the number.
- **Evidence:** After the observables table (l. 321): "at this temperature, well above the depth of the well, the repulsive cores dominate". The temperature is 1.450 ε/k_B, about one and a half times the depth ε.
- **Action (A):** "above the depth of the well".
- **What stays:** The interpretation that the cores dominate, the table.

**Reading pleasure:** the prose is clear and the equipartition interpretation ("the mass does not decide the share of the energy, the number of degrees of freedom does") is a pleasure; the page offers little to look at for a lesson about a moving fluid (item 3).

### 3. Physical intuition

**Finding 3.1 (observation)**
- **Weakness:** The new physical ingredient has no picture.
- **Evidence:** The Lennard-Jones potential, the one thing that distinguishes this fluid from T0's discs, is shown only as a five-row table ("The potential"); no curve of u and u_sf, and no snapshot of the fluid appears.
- **Action (E):** Consider a figure of u(r) and u_sf(r) drawn from `pbc.thermodynamics.molecular` (a new figure, so outside F160).
- **What stays:** The table and its interpretation.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined update rule that scrolls on a phone.
- **Evidence:** The three steps of velocity Verlet are one display joined by `\quad` (Explanation, "Velocity Verlet"); at 375 px it is 614 px wide in 318 px, so the drift and the second half-kick are off-screen (screenshot `T5-phone-03`). The shifted-force potential with "\qquad r < r_c" is 387 px.
- **Action (B):** The three steps one under another (`equation-pair` style or `aligned`), and the condition r < r_c in the text or a second line.
- **What stays:** The equations.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_energy_drift` (45 lines, screenshot `T5-desk-06`) and `draw_equipartition` (32 lines). The reference line of slope two is computed inside the first; the claim already says "The reference line is for comparison, not a fit".
- **Action (B):** `source_link(..., figure=True)` for both.
- **What stays:** Figures, captions, the claim.

**Finding 5.2**
- **Weakness:** Table formatting in experiment listings.
- **Evidence:** `energy_check` (28 lines), `equipartition_check` (36), `pressure_table` (32), `potential_table`, `larger_steps`.
- **Action (B):** Exact selections of the computing lines (the fluctuation and the drift fit; the time average after `SETTLED` and the two differences; the virial pressure).
- **What stays:** `forces`, `velocity_verlet`, `temperature` shown whole: they carry the physics (the shifted force, the kick-drift-kick order, the centre-of-mass share).

### 6. Figures

**Finding 6.1**
- **Weakness:** Over-plotting hides two of three series.
- **Evidence:** Figure 1, top panel (screenshot `T5-desk-06`): the curve of the largest step is drawn last and covers the curves of the two smaller steps, whose small fluctuation is what the caption compares ("the largest step with the largest fluctuation").
- **Action (D):** Same values, drawn so that all three are visible (largest step first and behind, or offset panels); record before and after.
- **What stays:** The lower panel, caption, claim.

**Finding 6.2**
- **Weakness:** Figure in the older form, small on a phone.
- **Evidence:** `draw_equipartition` uses `figsize=(6.4, 3.6)` (`molecular_dynamics.py` l. 248), not the figure language used by Figure 1.
- **Action (D):** Redraw with the figure language, same values.
- **What stays:** Series, the "averages from here" marker, caption.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Mechanics before question (no prediction before the result).
- **Evidence:** "Thermodynamic observables" (l. 306) opens directly with the `pressure_table` listing; the natural question (does the attraction lower the pressure below that of an ideal gas, or do the cores raise it?) is answered after the table without having been asked.
- **Action (A):** One sentence before the listing asking it.
- **What stays:** The table and its interpretation.

"Is the energy conserved?" and "Equipartition in a mixture" are well framed and well interpreted.

### 8. Exercises

No finding. Exercise 1 finds where the second-order behaviour of the integrator ends and says why the run fails; exercise 2 makes the centre-of-mass correction quantitative against the table's errors. They test the two conditions of the lesson and differ in kind.

### 9. Connections

No finding in the text: it names T0's discs and "the integrator of the mechanics course". Forcing a link to T4 or T6 would not help.

**Finding 9.1 (observation)**
- **Weakness:** Navigation and course order disagree.
- **Evidence:** "Next: Heat engines and thermodynamic cycles", while the course page and `site/curriculum.yaml` put T6 Heat conduction and diffusion next; T6's page says "lesson 7 of 12" and its Previous is Heat engines, which says "lesson 8 of 12".
- **Action (E):** As T0, 9.1 (generated navigation).
- **What stays:** The lesson.

**Finding 9.2**
- **Weakness:** A course-introduction sentence that the lesson does not support.
- **Evidence:** `site/courses/thermodynamics/index.qmd`, "What you will learn": "test the conservation of energy, equipartition, and the pressure from the motion". The lesson computes the pressure and compares it with an ideal gas; it does not test it.
- **Action (A):** On the introduction: "and compute the pressure from the motion".
- **What stays:** The lesson.

### 10. The rendered page

No further finding. The order on screen follows the argument; code is 41 % of the height (items 5.1, 5.2); tables at 375 px scroll slightly with their key columns visible.

**Keep:** the bridge from hard discs to Lennard-Jones; the two conditions as the frame; the shifted force and why it matters; the energy check with a drift-to-fluctuation ratio; the mixture experiment and its interpretation; exercise 1 on where the integrator fails.

---

# F160 assessment pilot: Thermodynamics and statistical physics, part 2 (T6, T9, T10, T11, T7, T8)

Assessor: pilot reader B, 2026-12-09. Read against the draft rubric of
2026-12-09 (section 0 governs). Read-only: nothing in the repository was
changed.

How the pages were read. Each published page was fetched with curl
(commit `094f0c1` in its "Run this experiment" section) and read as text
with executed outputs, tables, header and footer. Full-page screenshots were
taken with Playwright (Chromium) at 1280 px and 375 px and read in clipped
parts; the screenshots were used for the figures, the code listings, the
tables and the phone layout. No page has horizontal overflow at 375 px
(document `scrollWidth` 375 on all six); wide listings and tables scroll
inside their own frames. Source: each `index.qmd`, the functions behind the
displayed blocks and the `draw_*` functions named below. Neighbours: T5
(skimmed), the course introduction (`site/introductions/thermodynamics.yaml`
as rendered at `/courses/thermodynamics/`), and each lesson's neighbours.

## A sequence finding that concerns T6, T9 and T10 (stated once, referred to below)

- **Weakness:** *Sequence not connected* (three different orders on the
  site).
- **Evidence:** `site/curriculum.yaml` and the course page list T6, T9,
  T10 (header: T6 "lesson 7 of 12", T9 "lesson 8 of 12", T10 "lesson 9 of
  12"). The Previous/Next links of the headers and footers follow the
  front-matter `order` instead: Molecular dynamics, then T9 (`order: 6`),
  then T6 (`order: 7`), then T10. So T9's page says "lesson 8 of 12" with
  Previous "Molecular dynamics" and Next "Heat conduction and diffusion"
  (lesson 7). The course introduction, "Why the lessons come in this order",
  gives a third order: "Heat conduction and diffusion writes the heat
  equation … From finite differences to finite elements … solves it on
  meshes … Heat engines and thermodynamic cycles treats engines". The lesson
  prose follows the navigation: T6 ends its opening "the next lesson
  replaces that grid by finite elements"; T10 opens with "The
  finite-difference grid of the previous lesson". Under the curriculum order
  both sentences are false (T9 stands between them).
- **Action:** the owner chooses one order; then make the front-matter
  `order` of T6 and T9, the curriculum and the introduction paragraph agree
  with it. If the chosen order is the curriculum's (T6, T9, T10), the two
  sentences in T6 and T10 name the lessons ("the finite-element lesson",
  "the heat-conduction lesson") instead of "next" and "previous". Class:
  **C** for the course (order of existing lessons, no content change); the
  two sentences **A**. (Calibration note: the rubric's classes are written
  for changes inside one lesson; a front-matter `order` or curriculum change
  has no class of its own.)
- **What stays:** the slot labels, titles, all lesson content.

---

## T6: Heat conduction and diffusion

- **Lesson:** `site/lessons/thermodynamics/07-heat-conduction-and-diffusion`
- **Slot:** T6. **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none. Written in F76
  (#285, 2026-10-26); since then only the figure language (F170, F171). Not
  revised under the voice guide (F115/F116) or the teaching calibration
  (F168/F169).
- **Central question (reader's statement):** When does one temperature
  describe a cooling solid, and when it does not, how do we compute the
  temperature field on a grid and know the computation can be trusted?
- **Answer (reader's statement):** One temperature suffices when the Biot
  number is small (the slab tracks the lumped exponential to 0.006 at
  Bi = 0.05 and misses it by 0.32 at Bi = 5); otherwise the explicit
  scheme computes the field, conserving energy to round-off, stable up to
  r = 1/(2d) and converging at second order in space and first in time.

### 1. Introduction
**Finding 1.1**
- **Weakness:** *Roadmap paragraph* (second paragraph).
- **Evidence:** opening, paragraph 2: "This lesson starts from that simplest
  model … The scheme then gets the scrutiny any numerical method needs … It
  ends with a plate heated along one edge …". The first paragraph (the
  quenched steel part, the chip, the wall; "How fast does the solid cool,
  and how unevenly?") is strong; the second lists the sections in order.
- **Action:** keep the first sentence of paragraph 2 (lumped model tested
  against the slab) and the stake in one sentence ("a scheme that explodes
  beyond a time step we can predict, and whose error we measure"); drop the
  list of the later sections. Class **A**.
- **What stays:** paragraph 1 entire; the names of the methods; the hand-off
  sentence subject to the sequence finding above.

### 2. Language (and reading pleasure)
**Finding 2.1**
- **Weakness:** *Notation that changes meaning* ($T_0$).
- **Evidence:** "The lumped model and the Biot number": $T_0$ is the initial
  temperature ($T - T_f = (T_0 - T_f)e^{-t/\tau}$). "The explicit scheme" and
  the energy-balance claim use $T_0$ for the end node: "$T_{-1} = T_1 -
  2\Delta x\,(h/k)(T_0 - T_f)$" and "the ghost node turns the boundary
  condition into exactly the heat $h\,(T_0 - T_f)\,\Delta t$ per step". A
  reader who has just used $T_0$ as the start temperature reads the energy
  sentence as a constant heat per step.
- **Action:** say "the end node $T_0$" at its first use in the ghost-node
  sentence and in the energy sentence ("the heat $h\,(T_0^n - T_f)\,\Delta t$
  of the end node per step"), without changing the equations' content.
  Class **A**.
- **What stays:** both equations, the claim and its number.

Reading pleasure: the prose is clear and economical, the opening is vivid,
and the physical explanations after results ("the surface is cooled at once,
but the heat of the inside has to cross the slab first") are good. What
makes the page heavy to read is the code (item 5), not the prose.

### 3. Physical intuition
No finding. "Energy is conserved in every small piece of the solid …" gives
the balance before the heat equation; "heat spreads as a random walk does"
and the Biot number as a ratio of two resistances give the picture before
the formula; after Figure 1 the failure of the lumped model is explained
physically.

### 4. Mathematics
**Finding 4.1**
- **Weakness:** *Undefined symbol.*
- **Evidence:** "Convergence in the grid and in the step": "the mode decays
  as $e^{-\lambda_h t}$ with $\lambda_h = (4\alpha/\Delta x^2)\sin^2(\pi\Delta
  x/(2\ell))$". $\ell$ appears nowhere else on the page (the code uses
  `length = 2.0 * HALF`, the full thickness, while the text uses $L$ for the
  half thickness).
- **Action:** add "with $\ell = 2L$ the length of the grid" after the
  formula. Class **A**.
- **What stays:** the formula, the table, the fitted order.

**Finding 4.2**
- **Weakness:** *Step left to trust* (a compressed causal claim).
- **Evidence:** after the convergence claim: "The first order in time is
  why the scheme is usually run near its stability limit: there the time
  error and the space error are of the same size." With $r$ fixed, both
  error terms scale as $\Delta x^2$ at any $r$; the reason the reader needs
  is that stability already forces $\Delta t \propto \Delta x^2$, so a step
  below the limit buys accuracy that the space error does not let one use,
  at more cost.
- **Action:** replace the sentence by that reason in one sentence (stability
  ties $\Delta t$ to $\Delta x^2$, so the first-order time error is already
  as small as the second-order space error; a smaller step costs more and
  gains little). Class **A**. (Not marked scientific: the sentence is not
  false, its "why" is unclear.)
- **What stays:** the claim, the fitted orders.

No other finding: the stability derivation (multiplier of the sine mode,
highest mode reaches $-1$ first) and the ghost-node weight are shown and
motivated; the exact slab series is stated as a reference, which is enough
for its role.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Formatting code on the page* (table recording inside the
  experiment functions).
- **Evidence:** the six experiment listings in "Worked examples" and the
  exercises are shown whole: `lumped_against_slab` (45 lines, of which about
  20 are the `experiment.table(...)` call with column formats and caption
  strings and three `experiment.number` lines), `stability` (29, about 15
  table lines), `grid_convergence` (29), `time_convergence` (41),
  `largest_step` (18), `cooling_time` (22). In each, the physics is the
  first 5 to 15 lines; the rest repeats the table caption that is printed
  directly below it.
- **Action:** show each as an exact selection of the lines that compute (up
  to the `experiment.table(` call), with the "Full function on GitHub" link
  for the rest. Class **B**.
- **What stays:** the module-region listings of the constants (they carry
  the parameters with units and are good), `ftcs_step`, `_boundary_value`,
  `ftcs_step_2d`, `growth_per_step`, `stability_limit`, `steady_plate`
  (all teach the method), every table and number.

### 6. Figures
No finding. Each of the four figures follows a stated question, is
interpreted after it, uses line style and markers as well as colour, and has
a caption that states the conclusion. Figure 3's reference slopes are
labelled and the text says they are not fits; Figure 4's isotherms are
labelled in place with outlined text and legible at 375 px.

### 7. Experiments and results
No finding. The predictions stand before the runs (Bi < 0.1; $r_{\max}$
from the multiplier; orders from the Taylor expansion), each claim is
labelled "numerically verified" with its scope, and the limits are stated
once in "Limits" with a pointer where used ("The transient converges to the
steady state of the same grid, not to the exact solution of the plate").
Minor: the worked examples end on a caveat about the plate corners, not on
an answer to the opening "how fast, and how unevenly"; the lumped-versus-slab
example answers it earlier, so I do not record it as a finding.

### 8. Exercises
No finding. The self-check (sixteen times the work) tests the central cost
of an explicit scheme; exercise 1 (the convective end's weight) and exercise
2 (Biot number of a thin sheet) test the two other ideas and differ in kind.

### 9. Connections
See the sequence finding at the top ("the next lesson replaces that grid by
finite elements"). Otherwise no finding: it names what it takes from the
random-walks lesson (the diffusivity as a diffusion coefficient) and from
numerical integrators is used implicitly (forward step), which is enough.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** *Code dominates the page.*
- **Evidence:** 325 displayed code lines on a page of about 20 700 px at
  1280 px; the "Code" section is six listings in a row (69 lines) with one
  connecting sentence, and every worked example opens with a region listing
  plus a full function before its table. At 375 px each listing must be
  scrolled sideways (comments of the constants are cut, e.g. "71 R_FIXED =
  0.25  # alpha dt").
- **Action:** the selections of Finding 5.1 remove about 90 lines; no
  further action. Class **B** (same change as 5.1).
- **What stays:** section order and headings, which are informative ("When is
  one temperature enough?", "The stability limit, measured").

**Keep:** the opening situation; the Biot number as a ratio of resistances;
energy conservation of the scheme explained ("the interior differences
cancel in pairs"); the stability limit measured by power iteration against
the exact grid limit, with the reason it lies slightly above 1/2; the
convergence in time isolated with the semi-discrete solution; the self-check
on cost.

---

## T9: Heat engines and thermodynamic cycles

- **Lesson:** `site/lessons/thermodynamics/06-heat-engines-and-thermodynamic-cycles`
- **Slot:** T9. **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none. Written in F75 (#280,
  2026-10-25), not changed since (its `draw_cycles_pv` is outside the later
  figure language, see item 6).
- **Central question:** How much of the heat a cycle takes in can become
  work, and why can no cycle between two temperatures beat $1 - T_c/T_h$?
- **Answer:** The computed Carnot cycle reaches $1 - T_c/T_h$ (0.500000);
  every other cycle stays below its closed form's value because heat crosses
  a temperature difference and the reservoirs gain entropy (at least 0.286
  J/K per cycle); the Otto cycle approaches the bound only as its work goes
  to zero.

### 1. Introduction
No finding. "A car engine, a power station, and a jet turbine … How much of
the heat can become work? The first law says at most all of it; the second
law says less" is a question in the reader's terms; the second paragraph
states what the computation must reproduce (a prediction, not a section
list).

### 2. Language (and reading pleasure)
No finding. Short, precise sentences; the closing paragraph ("its isotherms
transfer heat across no temperature difference, which takes forever") is a
real conclusion. Reading pleasure is good in the prose; it is reduced by the
two drawing listings (item 5).

### 3. Physical intuition
No finding. The comparison cycles are introduced by the mechanism ("part of
the heat crosses a temperature difference, which produces entropy"), and the
Stirling result is explained after the table ("its isochoric heating draws a
large heat from the hot reservoir into a gas that is colder than it").

### 4. Mathematics
No finding. The first law as a check of two independent integrals against a
state function is motivated ("so the first law is a check, not a
definition"); the step from $\Delta S_{\mathrm{res}} \ge 0$ to the bound is
one line of algebra and need not be shown. The Stirling closed form without
regenerator is stated, not derived, which is acceptable because the program
checks it.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Drawing code on the page.*
- **Evidence:** "Five engines between the same reservoirs":
  `excerpt(experiment.draw_cycles_pv)`, 48 lines of `ax.plot`, ticks,
  labels and annotations; it computes nothing that the text does not say
  (it plots `gas.pressure` along the legs). It stands between the
  `comparison` listing and the figure.
- **Action:** replace the listing by `source_link(experiment.draw_cycles_pv,
  figure=True)` under the figure. Class **B**.
- **What stays:** the figure, its caption and alt text.

**Finding 5.2**
- **Weakness:** *Calculation hidden in a drawing listing* (the reverse
  case: the only computation is inside 50 lines of drawing).
- **Evidence:** "How close can an Otto engine come?":
  `draw_otto_against_carnot` (50 lines) holds the sweep that the conclusion
  rests on (`largest = (HOT / COLD) ** (1.0 / (gas.gamma - 1.0))`, the nine
  `ratios`, `computed = [balance(gas, otto(...)) ...]`), followed by about
  40 lines of plotting.
- **Action:** an exact selection of the first lines (the limit, the ratios,
  the `balance` sweep), with the figure source link for the rest. Class
  **B**.
- **What stays:** the computation and the figure.

**Finding 5.3**
- **Weakness:** *Formatting code on the page* (as in T6).
- **Evidence:** `comparison` (38 lines, of which the row tuple and the
  `experiment.table` call are about 28), `first_law` (27), `refinement`
  (25), `impossible_engine` (21), `monatomic_otto` (25).
- **Action:** exact selections ending before `experiment.table(`. Class
  **B**.
- **What stays:** `Gas`, `work`, `heat_increments`, `balance` (with its
  guard that the legs join, which is worth showing), `carnot`.

### 6. Figures
**Finding 6.1**
- **Weakness:** *Labels on the data; figure not readable at phone width.*
- **Evidence:** Figure 1 (`fig-cycles-pv`) at 1280 px: the "600 K" isotherm
  label is printed across the Carnot path in the left panel and "300 K"
  sits on the x tick "100"; at 375 px the three panels are about 90 px wide
  each and the panel titles, ticks and labels are not legible. The function
  uses a fixed `figsize=(7.2, 3.2)` and no `figure_style`/`finish`, unlike
  Figure 2 of the same lesson.
- **Action:** redraw Figure 1 in the figure language with the same values:
  the isotherm labels clear of the paths, and the three panels stacked or
  in a layout that stays legible at the phone width. Class **D**
  (visualization skill).
- **What stays:** the three cycles, the isotherms, log-log axes, units,
  caption and alt text.

Figure 2 was read from its caption, alt text and code only (not inspected
closely in the screenshot); no finding recorded for it.

### 7. Experiments and results
No finding. Each run has its expectation before it (the first law per leg;
Carnot reaches the bound, others stay below; second order of the trapezoidal
rule), and the meaning after it ("what is left is the error of the
trapezoidal rule, which the next example measures"). Limits are specific
("a computed Carnot efficiency agrees with the bound to the precision shown,
not exactly").

### 8. Exercises
No finding. The self-check (why the regenerated Stirling cycle reaches
Carnot) tests the central idea, where the heat goes, not the shape of the
legs; the inventor's claim and the monatomic Otto limit differ in kind.

### 9. Connections
**Finding 9.1** (and the sequence finding at the top)
- **Weakness:** *Sequence not connected* (what is used from earlier lessons
  is not named).
- **Evidence:** the prerequisites are "kinetic-theory-of-gases,
  entropy-from-ensembles", but the page never says what it takes from them:
  "$c_v = \tfrac52 R$ … as for air near room temperature" is equipartition
  over five degrees of freedom, which T2 and T5 established; "$S = n c_v \ln
  T + nR\ln V$" appears without a word linking it to the entropy as a
  logarithm of a count in T3.
- **Action:** one clause at each: "the equipartition of Kinetic theory
  (and Molecular dynamics) with five degrees of freedom" and "the entropy of
  Entropy from ensembles, written for an ideal gas". Class **A**.
- **What stays:** the equations and assumption 1's scope.

### 10. The rendered page
**Finding 10.1**
- **Weakness:** *Wide table clipped at phone width.*
- **Evidence:** at 375 px the comparison table (seven columns) shows only
  "engine", "work per cycle" and "heat from the hot reservoir"; the
  efficiency, closed form, bound and entropy columns that the claims after
  it quote are off-screen, and the table caption is cut mid-word ("between
  reservoirs at 60…") because it scrolls with the table.
- **Action:** no lesson change; recorded as a site-level observation (it
  recurs in T8, T10, T11). Class **E** (template, outside F160's lesson
  batches).
- **What stays:** the table.

**Keep:** the first law as a test of two integrals against a state function;
the five engines between the same reservoirs with the entropy column; the
regenerator as the explanation of "where the heat goes"; the Otto engine
that reaches the bound only when it does nothing; the inventor's-claim
exercise.

---

## T10: From finite differences to finite elements and meshes

- **Lesson:** `site/lessons/thermodynamics/08-from-finite-differences-to-finite-elements`
- **Slot:** T10. **Archetype:** model or simulation (method lesson).
- **Earlier revisions under the principles:** none. Written in F76 (#285);
  only the figure language since (F171).
- **Central question:** How do we compute steady heat conduction in a part
  that is not a rectangle, and how do we know the result and its boundary
  heat flow are right?
- **Answer:** Linear finite elements on a triangular mesh, from the weak form
  read as a heat balance per patch; verified by a manufactured solution
  (orders 2 and 1), by recovering the five-point stencil exactly, and by an
  insulated pipe whose heat loss from the residual converges at second order
  while the gradient flux converges only at first.

### 1. Introduction
No finding. "The parts engineers need temperatures for are rarely squares.
The finite-difference grid of the previous lesson needs a node on every
boundary, which a curved or cut-out part does not offer" opens with the
failure of the previous method (the voice guide's best case). The second
paragraph names the three checks, which works as a promise rather than a
map. (The words "previous lesson" fall under the sequence finding.)

### 2. Language (and reading pleasure)
**Finding 2.1**
- **Weakness:** *Text written for the maintainers, not the learner.*
- **Evidence:** "Limits", first item: "A reference solution from such a tool
  would be a declared `modelled-reference` input with a dataset card, as the
  architecture requires; this lesson has none." The learner does not know
  what a `modelled-reference` input or "the architecture" is. (The same
  sentence is in T11's Limits.)
- **Action:** keep the learner's point (Gmsh and FEniCSx are the usual tools;
  this lesson's references are the manufactured and exact solutions) and
  drop the clause about the architecture's input type. Class **A**.
- **What stays:** the limit itself and the names of the tools.

Reading pleasure: one of the best of the six. The weak form read as "a heat
balance for every choice of patch" and the self-check (a balance that closes
on a wrong field) make the method feel like physics.

### 3. Physical intuition
No finding. See the weak-form paragraph above; the residual as "the heat that
the solution needs to flow in at node $i$" gives the consistent flux a
physical meaning before it is used.

### 4. Mathematics
No finding. The integration by parts and where the boundary conditions enter
are shown; the expected orders are stated as a known result with their
condition (triangles that do not degenerate), which is then checked; the
exact pipe solution is the familiar resistances in series.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Formatting code on the page.*
- **Evidence:** `manufactured_convergence` (30 lines, 12 of table),
  `fd_against_fem` (40, 11), `inspect_meshes` (41, 15), `pipe_refinement`
  (48, 15), `critical_radius` (24), `gradient_mesh` (21).
- **Action:** exact selections ending before the table call. Class **B**.
- **What stays:** `gradients`, `stiffness`, `_scatter`, `convection`,
  `solve`, `residual`, `solve_manufactured`, `stencil_gap`, `heat_flows`
  (all teach the method), and `mesh.annulus` (the lesson says the mesh is
  generated here; the listing is the evidence).

### 6. Figures
**Finding 6.1**
- **Weakness:** *Figure far from the text that uses it.*
- **Evidence:** the claim of "A manufactured solution" (at about 45 % of the
  page) names the evidence "manufactured fig-fem-convergence", but the figure stands after the pipe example (75 %),
  two sections later; its top panel is the manufactured solution, its bottom
  panel the pipe.
- **Action:** in the manufactured-solution paragraph, add "(top panel of the
  convergence figure at the end of the pipe example)"; or, if the owner
  prefers, split the figure into its two panels and place each after its
  claim (class D). Proposed: class **A** pointer.
- **What stays:** the figure, captions, claims.

Figures 1 and 2 (mesh with angle histograms; pipe temperature with the exact
profile) answer stated questions and are read after them.

### 7. Experiments and results
No finding. Each check says what would break it ("A wrong sign in the
convective edge … would break one of these orders"); the kinds of result are
explicit ("Verification, not validation"); the explanation of the opposite
signs of the FD and FE errors is a good interpretation.

### 8. Exercises
No finding. The self-check (balance closes, accuracy does not) is the
lesson's deepest point; the critical radius and the gradient-flux mesh
differ in kind.

### 9. Connections
See the sequence finding. Otherwise no finding: it names the five-point grid
and the boundary conditions it takes from T6 and recovers the stencil
exactly; "later lessons reuse" `pbc.fem` is true (T11, elasticity).

### 10. The rendered page
No separate finding beyond 5.1 and 6.1. 353 code lines on about 21 000 px;
the figures are legible at 375 px.

**Keep:** the weak form as a heat balance per patch; the five-point grid
recovered as a special case; the consistent residual flux against the
gradient flux; the self-check that separates conservation from accuracy;
the critical-radius exercise.

---

## T11: Applied capstone: thermal engineering of an AI accelerator

- **Lesson:** `site/lessons/thermodynamics/09-thermal-engineering-of-an-ai-accelerator`
- **Slot:** T11. **Archetype:** engineering design / capstone.
- **Earlier revisions under the principles:** none to its text. Written in
  F87 (#304); figure language F171. It was the comparison case of the
  teaching calibration (`docs/teaching-calibration.md`, "Engineering
  capstone: EM9 … compared with T11"), which judged its brief placement the
  better one and moved EM9 towards it in F169; T11 itself was not revised.
- **Central question:** Which spreader, cooling and die layout keep the
  hottest junction of this (invented) package lowest within mass, height and
  coolant limits, and how far can the answer be trusted?
- **Answer:** Aluminium with copper inserts, 3 mm, full flow, dies 32 mm
  apart: 76.9 °C, a margin of 8.1 K, 42.9 g; solid copper is within the
  model's resolution (0.3 K) but at the mass limit. The margin does not
  cover a 20 % error in compute power (8.2 K), a burst, or an under-flowing
  coolant.

### 1. Introduction
No finding. "Which spreader, which cooling, and which arrangement of the dies
keep the hottest point coolest, within a budget of mass, height, and coolant
flow?" is the design question; the credibility boundary follows at once.
The brief stands in words before the model (two tables and the sentence
"The design must keep …"), as the authoring guide asks of a capstone.

### 2. Language (and reading pleasure)
**Finding 2.1**
- **Weakness:** *Text written for the maintainers* (same as T10 2.1).
- **Evidence:** "Limits", "No optional reference tool": "Its output would
  enter as a declared `modelled-reference` input with a dataset card, as
  the architecture requires".
- **Action:** as in T10. Class **A**.
- **What stays:** the limit.

Reading pleasure: the prose is precise and often good ("an insulated edge
reflects heat as a mirror does, so a die near an edge heats itself as if it
had a twin beyond it"). The page as a whole is hard going: about 37 000 px
at 1280 px (48 000 at 375), 599 lines of code, and no picture of the package
until 81 % of the page (items 6 and 10).

### 3. Physical intuition
No finding. The heat path is given in words in the opening; the plate
equation's terms are each named physically ("stores … conducts … gives it to
the coolant"); the mirror explanation of the optimum and "two simpler
estimates, and why they fail" tie the result to the physical idea of
spreading.

### 4. Mathematics
No finding. The new terms are derived from the previous lesson's weak form;
the exact cosine-mode solution is stated with its conductances; the
semi-discrete exact solution by the generalised eigenproblem is named and
used. These are the non-trivial steps and they are motivated.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Formatting code on the page; the decision drowned in it.*
- **Evidence:** `trade_off` is 92 lines: scenario building, about 24 lines
  of table formatting, 10 lines of `experiment.number`, and in the middle
  the part a capstone learner must read, the constraint check (`broken = [
  name for name, ok in (("junction", hottest <= JUNCTION_LIMIT), ("mass",
  …), ("thickness", …), ("heat removal", …), ("size", …)) if not ok ]`) and
  the rule (`tied = [f for f in feasible if f[0] - coolest < gap]`, `chosen
  = min(tied, key=…)`). Similar weight elsewhere: `cosine_mode` 50 lines,
  `mesh_study` 52, `insert_refinement` 50, `layout_search` 49, `section_check`
  38, `burst` 40.
- **Action:** show `trade_off` as an exact selection of the constraint check
  and the decision rule; show the verification functions as selections that
  end before `experiment.table(`. Class **B**.
- **What stays:** `mass`, `theta_march`, `fem_system`, the `resistances`
  region, `junction_maximum`, `fd_laplacian`, `rate`, `cross_section`,
  `semi_discrete_exact`, `explicit_limit`, `power_step`, `sensitivity` (the
  model and its checks).

### 6. Figures
**Finding 6.1**
- **Weakness:** *Figure not readable at phone width; inconsistent frame.*
- **Evidence:** Figure 4 (`fig-package-sensitivity`) and Figure 5
  (`fig-package-temperature`, the lesson's preview) are drawn with fixed
  sizes (`figsize=(7.6, 3.6)`, `(7.4, 3.2)`) outside `figure_style`/`finish`.
  On the published page both render inside a heavy dark frame that no other
  figure of the course has; at 375 px Figure 4's two bar charts with their
  input names are illegible (bars a few pixels high, labels unreadable).
- **Action:** redraw both in the figure language with the same values (one
  panel above the other for the phone width; the normal frame). Class **D**.
- **What stays:** values, hatching for −20 %, the crosses for the finite
  differences, captions, alt texts, the preview choice.

**Finding 6.2**
- **Weakness:** *No picture of the system before the model.*
- **Evidence:** the brief gives two tables of dies and inputs, and the model
  section the plate equation; the first figure of the page is a convergence
  plot at 56 %, and the layout of the package (two compute dies, four
  memory stacks on a spreader) is first seen as the outlines on the
  temperature maps of Figure 5, at 81 %.
- **Action:** a conceptual diagram of the package (plan view with dies and
  stacks, and the vertical heat path die → contact → spreader → contact →
  cold plate → coolant) in the brief. Class **E** (a new figure; see the
  calibration note on classes).
- **What stays:** everything existing.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** *The page says the opposite of its order* (decision rule
  after the result).
- **Evidence:** "The trade-off and the recommendation": the `trade_off`
  listing, the trade-off table (with "meets all"/"breaks …" and the
  margins) and Figure 5 come first; then "The rule of the decision is
  stated before the result: of the 3 designs that meet every constraint,
  take the coolest …". On the page the rule follows the table that already
  shows the outcome; only the recommendation box follows it.
- **Action:** move the paragraph that states the rule to just after the
  heading, before the listing and the table, and remove "is stated before
  the result" or keep it once it is true. Class **C**.
- **What stays:** the rule, the table, the recommendation, all numbers.

**Finding 7.2**
- **Weakness:** *Unexplained number in a solution.*
- **Evidence:** exercise 1, "From the steady state at full power … run at
  one and a half times their power"; the table begins "0.0 s | 82.3" while
  the recommended design's steady junction is 76.9 °C. The reason (the
  junction jumps at switch-on because the contact and the half plate carry
  no heat capacity) is on the page only in the transient section, two
  sections earlier.
- **Action:** one clause in the solution: "the first row is already above
  the steady 76.9 °C: as at switch-on, the junction jumps because the
  contact and the half plate store no heat". Class **A**.
- **What stays:** the table and the conclusion.

Otherwise the archetype items work: the brief before the method, the
credibility boundary before any number, every check before a design is
compared, the trade-off table walking every constraint for every scenario,
and a qualified recommendation that names the condition (the compute power
"must be known to better than that, or capped").

### 8. Exercises
No finding. The self-check (which uncertainty decides) is the capstone's
interpretation moment; the burst and the coolant exercises test the two
qualifications of the recommendation and differ in kind.

### 9. Connections
No finding. It names what it takes from T6 (the heat equation, the
five-point baseline, the explicit limit) and from T10 (the weak form, the
elements, extended to time and two materials).

### 10. The rendered page
**Finding 10.1**
- **Weakness:** *Code and tables dominate; the design story is hard to
  follow on a phone.*
- **Evidence:** 599 code lines; at 375 px the wide tables (cosine-mode,
  mesh-study, sensitivity, trade-off) show two to four of their six to
  eight columns, with the captions cut (site-level, see T9 10.1).
- **Action:** the selections of 5.1 (class **B**); the table behaviour is a
  site-level observation (class **E**).
- **What stays:** the section headings, which already read as the design
  story ("Does the plate model hold? A cross-section", "Two simpler
  estimates, and why they fail").

**Keep:** the brief in words before the model; the credibility box; four
independent verifications before any design question; the model's
resolution (the gap to the cross-section) used as the threshold of the
decision; the mirror explanation of the layout optimum; the two naive
estimates that bracket the answer; the qualified recommendation and the
exercises that test its qualifications.

---

## T7: Soil temperature measurements lab

- **Lesson:** `site/lessons/thermodynamics/10-soil-temperature-measurements`
- **Slot:** T7. **Archetype:** measured-data investigation.
- **Earlier revisions under the principles:** written 2026-11-13 (#491),
  before F116 made the voice principles part of the workflow; since then
  only the compact header (F174).
- **Central question:** Does the heat equation describe how the daily and
  the yearly temperature wave travel into real ground, what diffusivity does
  the soil have, and where does a uniform soil stop being good enough?
- **Answer:** Both waves decay exponentially and lag linearly with depth and
  their damping depths scale with the period as predicted (18.5 and 19.3
  against 19.1); the four estimates of the diffusivity cluster near
  1.09 × 10⁻⁶ m²/s but disagree by more than their errors, so the quoted
  uncertainty is their spread (about ±6 %), set by a non-uniform soil, not by
  the number of readings.

### 1. Introduction
No finding. "It never asked whether the equation describes a real body, or
how one would measure α without cutting a sample out of it" starts from what
the previous lesson could not do; then the ground under the weather station
and three questions. One of the best openings of the six.

### 2. Language (and reading pleasure)
**Finding 2.1**
- **Weakness:** *Cryptic paragraph.*
- **Evidence:** "Are the errors honest?", "What the errors do not contain":
  "If they changed from year to year like the weather, averaging ten years
  would shrink them, and the line through the mean wave would have about the
  error of the mean. It has more, in all four rows: the departures persist
  from year to year, and belong to the ground." Two counterfactuals and a
  comparison of two error columns in four sentences; the reader has to
  reconstruct which column is compared with which.
- **Action:** name the two columns in the comparison ("the third column is
  larger than the second in all four rows") and put the conclusion first
  ("the departures of the depths from the line persist from year to year:
  they belong to the ground"). Class **A**.
- **What stays:** the argument and the table.

Reading pleasure: high. The lab reads as an investigation, with a voice
("easy to see and easy to underestimate") and honest stakes.

### 3. Physical intuition
No finding. "The sun warms its surface every day and every summer; the warmth
creeps down and the cold follows"; after the derivation "Over one damping
depth d the amplitude falls by a factor e and the phase falls behind by one
radian"; the week figure is read as "smaller, later, deeper".

### 4. Mathematics
No finding. The periodic solution is derived in the needed steps (complex
amplitude, the bounded root, the damping depth); the two predictions follow
in one line; the four-a-day sampling that removes the daily wave from the
annual fit is explained.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Drawing code on the page.*
- **Evidence:** "The measurement": `excerpt(experiment.draw_soil_record)`,
  25 lines, of which only the week window (`inside = …`) selects data, and
  the prose already says "One summer week, hour by hour".
- **Action:** replace by `source_link(experiment.draw_soil_record,
  figure=True)`. Class **B**.
- **What stays:** the figure; `annual_wave`, `diurnal_wave`, `year_fit`,
  `typical_day` (the day chosen by a rule, a selection worth showing),
  `depth_line`, `diffusivity`, `pairs` (the lineage).

### 6. Figures
**Finding 6.1**
- **Weakness:** *Provider jargon on an axis; small legend.*
- **Evidence:** Figure 1's x axis "days from 2024-07-01 00 h (MESS_DATUM)
  [d]" (MESS_DATUM is the DWD column name); the legend is set at 6.5 pt and
  at 375 px is not legible.
- **Action:** label the axis "days from 2024-07-01 00 h (station time)
  [d]" and enlarge the legend, same data. Class **D**.
- **What stays:** data, styles per depth, attribution, caption.

Figures 2 and 3 (harmonic fits with residuals; depth profiles with
residuals and error bars) are model-against-measurement figures as the
visualization skill describes them, and the text interprets their residuals
("The residuals are not noise … they are the weather").

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** *Observation after the processing* (measured-lab rule).
- **Evidence:** the first sight of the measurement, Figure 1 (one summer
  week at five depths) and the record table, stand at about 46 % of the
  page, after the Explanation, the Code section (`periodic_ftcs` 31 lines,
  the choices region) and the scheme check (31-line listing and table). The
  authoring guide: "the measurement as the file gives it … in the opening or
  in a short section before 'Assumptions', with one sentence on what is
  visible without any model".
- **Action:** move Figure 1 (it is "processed" only because rows were
  selected, nothing is fitted) with its one sentence ("smaller, later,
  deeper") to a short section before "Assumptions"; leave the data card,
  the record table and the lineage where they are. Class **C**.
- **What stays:** the figure, its status and attribution, the order of the
  lineage (scheme check, harmonics, fits, errors, failure of the model).

Otherwise strong: every kind of result is labelled (observational,
numerically verified, experimentally supported, not verified for the soil
mechanisms); the errors' assumptions are tested on the data; the conclusion
"What the lab shows" answers the opening questions.

### 8. Exercises
No finding. The self-check (a disagreement of five standard errors: mistake
or model?) is the lab's central interpretation; the cellar and the
conductivity exercises differ in kind, and the second names what the record
cannot give (ρc).

### 9. Connections
No finding. It names exactly what it takes from T6 (the heat equation, α =
k/ρc, `ftcs_step` driven with a cosine). Under the navigation it follows the
capstone; its opening refers to the heat-conduction lesson by name and holds
in any order.

### 10. The rendered page
No finding beyond 7.1. The headings tell the investigation ("Are the errors
honest?", "Where the uniform soil fails", "What the lab shows"); 301 code
lines are mostly lineage.

**Keep:** the opening from what T6 never asked; the scheme check before any
data; the residuals read as weather; the test of the independence of
readings and of years; the spread of the four estimates as the uncertainty
to quote; "What the lab shows"; the Limits on depth tolerance (α scales with
the square of the spacing).

---

## T8: Brownian motion tracking lab

- **Lesson:** `site/lessons/thermodynamics/11-brownian-motion-tracking`
- **Slot:** T8. **Archetype:** measured-data investigation.
- **Earlier revisions under the principles:** written 2026-11-13 (#493),
  before F116; since then only the compact header (F174).
- **Central question:** Do real spheres in water walk like the random walker
  of T1, what diffusion coefficient do they have, and does it agree with
  Stokes–Einstein?
- **Answer:** After the drift is removed the MSD grows linearly with an
  intercept (D = 0.403 ± 0.010 μm²/s, processing range larger), the same size
  as Stokes–Einstein (6 % below at 20 °C, 18 % below at 25 °C, temperature
  unknown); the short-lag bend and the step correlation are not explained by
  blur and localisation error.

### 1. Introduction
No finding. "The walkers were simulated; the lesson said so. Does anything
real walk like that?" then Brown and Einstein, then three questions.

### 2. Language (and reading pleasure)
**Finding 2.1**
- **Weakness:** *Cryptic sentence* (in the conclusion).
- **Evidence:** "What the lab shows": "whether it predicts this number more
  closely than its own values at two room temperatures differ, the record
  cannot decide, because it does not give the temperature."
- **Action:** split: "Stokes–Einstein predicts a number of the same size.
  How close it comes cannot be decided: its own prediction changes more
  between 20 and 25 °C than the gap to the measurement, and the record does
  not give the temperature." Class **A**.
- **What stays:** the claim's content and scope.

Reading pleasure: high; the lab has a mystery (the bend) that it reports
without overclaiming, which is engaging.

### 3. Physical intuition
No finding. "A sphere in water is kicked by an enormous number of molecules
… its displacement is the sum of a great many independent small ones" carries
T1's derivation to the sphere; the camera's blur and error are pictured
before the formula.

### 4. Mathematics
No finding. The camera formula is stated with its consequences (slope kept,
intercept moved, step covariance) and checked on simulated walks before it
is used; that is the right treatment for a result the lab uses rather than
derives.

### 5. Displayed code
**Finding 5.1**
- **Weakness:** *Drawing code on the page.*
- **Evidence:** "The tracks and the drift": `draw_tracks`, 62 lines of
  plotting (track selection by corner, markers, limits, legends); the drift
  it plots is computed in `analyse`, shown below. "The measurement":
  `draw_frame`, 16 lines.
- **Action:** replace both by figure source links. Class **B**.
- **What stays:** both figures.

**Finding 5.2**
- **Weakness:** *A long listing read far from its uses.*
- **Evidence:** `trackpy_bulk_water.analyse` (72 lines) is shown once, under
  "The mean squared displacement and D"; its second half (the step
  correlation, the kurtosis, the per-track variance) is what "What the camera
  does not explain" uses, four sections later, with no code there.
  `camera_check` (60 lines) carries 16 lines of table formatting.
- **Action:** show `analyse` as two exact selections: drift, selection,
  MSD, fit and bootstrap where D is measured; the step statistics in "What
  the camera does not explain". `camera_check` as a selection ending before
  its table. Class **B** (with C for placing the second selection).
- **What stays:** every line of `analyse` remains visible on the page in one
  of the two selections; `stokes_einstein`, `camera_msd`,
  `camera_step_correlation`, `camera_walks`, `errors_table`.

### 6. Figures
No finding recorded. The frame as recorded (`measured`), the tracks and
drift, the MSD with residuals and local D, and the step histogram on a log
axis each answer a stated question and are interpreted. (Observation: the
legends are at 6.5 pt and the tracks in Figure 2 are a few pixels long at
1280 px; legible but small. Not a finding.)

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** *Observation after the processing* (measured-lab rule).
- **Evidence:** the first frame (`fig-frame`, status measured, "The
  measurement is a picture: dark blurred spots") appears at about 46 % of
  the page, after the Explanation, the Code (`camera_walks` 35 lines,
  choices) and the camera check (60-line listing and table).
- **Action:** move Figure 1 (the corner of the first frame, which needs no
  processing) with its caption sentence to a short section before
  "Assumptions"; keep the data card and the lineage in place. Class **C**.
- **What stays:** the lineage order (camera model checked on walks, frames,
  tracks, drift, MSD, Stokes–Einstein, processing range, error checks, the
  unexplained bend).

**Finding 7.2**
- **Weakness:** *Literal markup on the page* (rendering defect).
- **Evidence:** "What the lab shows", rendered: "its slope gives $D = $
  0.403 ± 0.010 μm²/s". The source writes `$D = $` with a space before the
  closing dollar, which Pandoc does not read as math; the dollar signs are
  printed.
- **Action:** write `$D =$` (or "gives $D$ = …"). Class **B**.
- **What stays:** the inline number and the sentence.

**Observation (B, minor):** two numbers are typed in prose: "A difference of
six per cent could be a cooler room" (the cell gives 6) and, in the
exercises, $D = 0.403$ and the intercept $-0.0355$; they match the cells
today but are not tied to them. If the project's numbers-in-prose rule
applies to exercise statements, take them from inline expressions.

Otherwise exemplary: the kinds of result kept apart (frames measured, tracks
processing, D inference); the bootstrap's assumptions checked; the processing
range set beside the statistical error and said not to be an interval; the
bend reported and not explained away.

### 8. Exercises
No finding. The self-check (origin or intercept?) is the central judgment;
exercise 2 turns the intercept into an impossible exposure, which is the
lab's own evidence, made by the learner.

### 9. Connections
No finding. It states what it takes from T1 ($\langle r^2\rangle = 4Dt$, the
line through the origin) and shows where T1's estimator fails on real data.
It is the last lesson of the course in both orders; its footer's Next is the
first lesson of Waves, which is expected.

### 10. The rendered page
No separate finding beyond 5.1 and 7.1. At 375 px the MSD and errors
tables show two to three of their columns with clipped captions (site-level,
see T9 10.1).

**Keep:** the opening from T1's simulated walkers; the camera model checked
on T1's walker before the data; the frame shown as "a picture … nothing on
it is a position until a program decides"; the drift made visible; the
honest Stokes–Einstein comparison with the radius each temperature would
need; the processing range; the unexplained short-lag bend and the exposure
exercise that proves it unexplained.
