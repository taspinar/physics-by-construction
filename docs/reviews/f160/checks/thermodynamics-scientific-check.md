# Independent scientific check of six review findings, thermodynamics T1, T3, T4, T5

Date: 2026-12-09. Repository state: `main` at `094f0c1`, clean. Read-only: nothing in the repository was changed, nothing was built or rendered. Published pages were fetched with curl on 2026-12-09 from `https://taspinar.github.io/physics-by-construction/lessons/thermodynamics/<directory>/`. Small computations were run with `uv run --locked python`; their scripts are beside this file (`t1_check.py`, `t3_check.py`, `t5_check.py`).

Source of the findings: `f160-thermodynamics-assessment-2026-12-09.md`, the six markings "SCIENTIFIC" (T1 8.1, T3 2.2, T3 4.1, T3 7.1, T4 6.1, T5 2.2).

None of the six sentences sits inside a `.claim` span, and none is in the front matter. The table below says what each minimal correction would touch.

| # | Finding | Classification | Affected | Changes claim / equation / value / output / code | Confidence |
|---|---|---|---|---|---|
| 1 | T1 8.1, doubled step | confirmed error | exercise 1 solution: code (`doubled_step`), executed table `doubled-step` (column "standard error of the ratio"), closing sentence | code and executed output: yes (or the column is dropped and the sentence changes, still code plus output). Claim: no | high |
| 2 | T3 4.1, Stirling | confirmed error | prose of the Explanation (inline equation of Stirling's form, l. 103) | an inline equation: yes. Claim, displayed result, values, code: no | high |
| 3 | T3 2.2, time reversal | confirmed error | prose of Assumption 3 (l. 72 to 74) | no (prose only; no claim, equation, value, or code) | medium-high (the sentence is ambiguous; see below) |
| 4 | T3 7.1, ensemble vs box | confirmed error | prose of Limits, "Recurrence" (l. 363 to 364) | no | high |
| 5 | T4 6.1, caption of Figure 1 | wording too wide | `fig-cap` of `fig-ising-magnetisation` (l. 272) | no claim text; the caption belongs to a figure cited as evidence of the claim | high |
| 6 | T5 2.2, "well above the depth of the well" | wording too wide | prose after the observables table (l. 320 to 322) | no | high on the classification; the physics remark (density) is additional |

---

## 1. T1, Exercise 1 "A doubled step": confirmed error

**Where.** `site/lessons/thermodynamics/01-random-walks-and-diffusion/index.qmd` l. 349 to 370 (exercise, solution, `excerpt(experiment.doubled_step)`, `result.table("doubled-step")`, and "The ratio is within a few standard errors of the prediction."). Code: `src/pbc/thermodynamics/experiments/random_walks_and_diffusion.py` l. 157 to 178 (`doubled_step`), `mean_d` from `diffusion_check` l. 85 to 100 over the runs of `msd_run` (l. 41 to 48), all with `SEEDS = range(6)`.

**What the code does.** `msd_run` draws `random_walks(N_WALKERS, N_STEPS, STEP, np.random.default_rng(seed)) for seed in SEEDS`; `doubled_step` draws `random_walks(N_WALKERS, N_STEPS, 2.0 * STEP, np.random.default_rng(seed)) for seed in SEEDS`. In `pbc.thermodynamics.diffusion.random_walks` (l. 20 to 47) the angles are drawn by `rng.uniform(0, 2π, size=(n_steps, n_walkers))` before and independently of `step_length`, and the paths are `cumsum(step_length * steps)`. Same seed, same angles, so every doubled path is exactly 2 × the original path.

**Derivation.** paths₂ = 2 paths₁ ⇒ ⟨r²⟩₂(t) = 4 ⟨r²⟩₁(t) at every t ⇒ D₂ = Σ t·msd₂ / (4 Σ t²) = 4 D₁ for every seed (the estimator is linear in msd) ⇒ mean(D₂) = 4 mean(D₁) exactly, and the ratio has zero variance across seeds.

**Numbers** (`t1_check.py`):
- per-seed ratio D₂/D₁: `[4. 4. 4. 4. 4. 4.]`; mean ratio 4.0, ratio − 4 = 0.0 (to the last bit).
- reported "standard error of the ratio" = `error_2 / mean_d` = 0.0509, which equals 4 × SE(D₁)/mean(D₁) identically. It is the relative scatter of the first run scaled by four, not a standard error of the ratio (whose sampling distribution with shared seeds is a point mass at 4). Even with independent seeds the column would omit the uncertainty of `mean_d`.
- with independent seeds (doubled walks from seeds 6 to 11): ratio 4.144, propagated standard error 0.080, 1.8 standard errors from 4. So a measurement is cheap and would pass the existing test (`tests/unit/test_random_walks_and_diffusion_experiment.py` l. 27 to 31, `< 3 * error`).

Published page: table "measured ratio 4.00, predicted ratio 4.0, standard error of the ratio 0.05", then "The ratio is within a few standard errors of the prediction."

**Why "confirmed error" rather than "unclear".** The page labels a quantity "standard error of the ratio" that is not one, and presents an agreement that is an algebraic identity of the generator and the estimator as a statistical agreement with the step rule. The exercise's question ("By what factor does the measured diffusion coefficient change") is answered by construction, not measured. The sentence "within a few standard errors" is literally true (0 standard errors) but misleads. The reviewer is right.

**Smallest correction.** Either (a) draw the doubled walks from other seeds (e.g. `range(6, 12)`) and report the standard error of the ratio with both errors propagated; or (b) keep the shared seeds, drop the error column, and say that with the same seeds every path is exactly twice as long, so the ratio is four by the scaling of the walk, not by measurement. Both change code (`doubled_step`) and the executed table; (b) also changes the closing sentence. No claim span. Level: code and executed output change (Level 2 by path, unless the owner reads it otherwise).

**Confidence.** High. Nothing uncertain.

---

## 2. T3, Stirling's form (finding 4.1): confirmed error

**Where.** `site/lessons/thermodynamics/03-entropy-from-ensembles/index.qmd` l. 103 to 111: "For large $N$ Stirling's approximation $\ln N! \approx N\ln N - N$ gives $$\ln\binom{N}{N/2} \approx N\ln 2 - \tfrac12\ln\frac{\pi N}{2},$$ which differs from the exact value by a term that vanishes as $N$ grows."

**Derivation.**
- With the quoted form: ln C(N, N/2) = ln N! − 2 ln (N/2)! ≈ (N ln N − N) − 2[(N/2) ln(N/2) − N/2] = N ln N − N ln(N/2) = N ln 2. No −½ ln(πN/2) term.
- With the next term, ln n! ≈ n ln n − n + ½ ln(2πn): the extra terms are ½ ln(2πN) − 2·½ ln(πN) = ½ ln(2πN / (π²N²)) = ½ ln(2/(πN)) = −½ ln(πN/2). That is the displayed result.
- The error of the displayed result is −1/(4N) + O(N⁻³), which vanishes; the error of the quoted form's result, N ln 2, is ½ ln(πN/2), which grows. So the page's sentence "differs from the exact value by a term that vanishes" is true only for the refined form, not for the form it quotes.

**Numbers** (`t3_check.py`):

| N | exact | from N ln N − N (error) | from refined form (error; −1/(4N)) |
|---|---|---|---|
| 10 | 5.5294 | 6.9315 (+1.402) | 5.5544 (+0.02496; 0.02500) |
| 100 | 66.7838 | 69.3147 (+2.531) | 66.7863 (+0.00250) |
| 1000 | 689.4673 | 693.1472 (+3.680) | 689.4675 (+0.00025) |

Code: `src/pbc/thermodynamics/entropy.py` l. 34 to 36, `stirling_log_multiplicity_half` returns `N ln 2 − 0.5 ln(πN/2)`, the refined result; the published "stirling" table (5.5544, 66.7863, 689.4675) shows it. The displayed equation, the code, and the table are right and consistent; only the quoted tool is wrong.

**Smallest correction.** Quote Stirling's form with its next term: "$\ln N! \approx N\ln N - N + \tfrac12\ln(2\pi N)$". Changes an inline equation in prose; no claim span, no displayed equation, no value, no output, no code.

**Confidence.** High.

---

## 3. T3, the time-reversal sentence of Assumption 3 (finding 2.2): confirmed error

**Where.** `index.qmd` l. 70 to 74: "This is a model of equilibration, not of Newton's laws, and it is not reversible in time in the sense that a trajectory of the model can be run backwards with the same probability only on average." Same on the published page.

**What the dynamics is** (`entropy.py` docstring and `ehrenfest_ensemble`): pick a particle uniformly, put it left or right with probability ½.

**Derivation.** On microstates x ∈ {L, R}^N: P(x → x) = ½; P(x → y) = 1/(2N) if y differs from x in exactly one particle; 0 otherwise. P is symmetric, P(x, y) = P(y, x). Hence:
- The uniform distribution π(x) = 2^(−N) is stationary and satisfies detailed balance π(x)P(x, y) = π(y)P(y, x): the chain is reversible in the standard Markov-chain sense.
- Stronger: for every microstate path x₀ → x₁ → … → x_t, the probability of the path given its start equals the probability of the reversed path given its start, ∏ P(x_i, x_{i+1}) = ∏ P(x_{i+1}, x_i), exactly and for each path, not "only on average".
- On macrostates n the chain is a birth-death chain (down n/(2N), up (N − n)/(2N)), reversible with respect to the binomial distribution. Conditional macrostate paths are not equally likely forwards and backwards: P(n → n−1)/P(n−1 → n) = n/(N − n + 1) = π(n−1)/π(n). This asymmetry, which is the count of microstates, is the lesson's arrow.

So the sentence, read in any standard sense, says the opposite of the truth: the model is reversible in time (microscopically exactly, and in detailed balance at equilibrium), and the irreversibility of the spreading comes from the count, which is exactly the lesson's thesis (introduction l. 40 to 49, Limits "A shuffle is not Newton's laws"). Stating that the model itself is "not reversible in time" invites the objection that the arrow was built into the dynamics, and undercuts the argument. The qualifier "only on average" has no reading that makes it correct at the microstate level; a charitable reading ("path probabilities equal only in the stationary ensemble") would apply to macrostate paths with their weights, but the sentence does not say that.

What is true and probably meant: the shuffle is stochastic, so a single trajectory cannot be reversed deterministically by flipping velocities as in Newtonian mechanics.

**Smallest correction.** Replace the clause with, e.g.: "it is random rather than deterministic, and it is reversible in the statistical sense: each sequence of microstates is as likely as its reverse, so the uniform distribution obeys detailed balance". Prose only; no claim, equation, value, or code. It is the content of an assumption, so the owner may want it reviewed as such.

**Confidence.** Medium-high. The derivation is certain; what is uncertain is the author's intended meaning (the sentence is ambiguous enough that "unclear explanation" is a defensible second choice, but its plain reading, "not reversible in time", is false for this model).

---

## 4. T3, Limits "Recurrence": ensemble versus box (finding 7.1): confirmed error

**Where.** `index.qmd` l. 363 to 366: "With twelve particles the ensemble returns to a state with all particles on the left every few thousand steps on average, so the model does not forbid the reverse of the spreading, it makes it rare."

**Derivation.** For one box the macrostate chain is irreducible with stationary π(N) = 2^(−12) = 1/4096; by Kac's lemma the mean return time to n = N is 1/π(N) = 4096 steps (counting the holding steps; from n = N the box stays with probability ½, so after leaving, the mean time back is 2·4096 − 2 = 8190 steps). For the ensemble of M = 5000 independent boxes, "all particles on the left" in every box has stationary probability 2^(−12·5000): it never recurs. The ensemble's distribution converges to the binomial and, as the page says itself (after Figure 1, l. 292 to 294; Explanation l. 149 to 155), its entropy does not decrease. The self-check (l. 368 onwards) is built on exactly this distinction (one box has no entropy; the ensemble's distribution spreads).

**Numbers** (`t3_check.py`, one box, 4 × 10⁶ steps, seed 1): 996 visits; mean interval between visits 4000 (Kac 4096); mean interval of excursions that left 7772 (expectation 8190). "Every few thousand steps" is right for a box.

**Classification.** The subject is wrong, and with the wrong subject the statement is false and contradicts the page's own results; hence confirmed error, though a one-word one.

**Smallest correction.** "each box returns" (or "a single box returns"). Prose only; no claim, value, or code.

**Confidence.** High.

---

## 5. T4, caption of Figure 1 (finding 6.1): wording too wide

**Where.** `site/lessons/thermodynamics/04-ising-model-and-phase-transitions/index.qmd` l. 272, `fig-cap`: "Below the critical temperature the magnetisation of every lattice follows Onsager's curve; near and above it the finite lattices keep a magnetisation that the infinite lattice does not have, and less of it the larger they are." Claim (l. 277 to 282): "At temperatures up to 2.1 J/k_B the mean absolute magnetisation of the thirty-two by thirty-two lattice agrees with Onsager's spontaneous magnetisation within four standard errors", scope "L = 32, … T up to 2.1 J/k_B", evidence "magnetisation fig-ising-magnetisation". Code: `ONSAGER_BELOW = 2.1` and the distance is computed only for the largest lattice (`ising_model_and_phase_transitions.py` l. 48, l. 124 to 154).

**Published table** (T_c = 2.2692):

| T | Onsager | L = 8 | L = 16 | L = 32 (SE) |
|---|---|---|---|---|
| 2.10 | 0.8687 | 0.8756 | 0.8669 | 0.8706 (0.0019) |
| 2.20 | 0.7848 | 0.8323 (+0.048) | 0.8033 (+0.019) | 0.7798 (0.0095) |
| 2.25 | 0.6719 | 0.7973 (+0.125) | 0.7540 (+0.082) | 0.6925 (0.0198) |

At 2.20 and 2.25, both below T_c, L = 8 is 6 % and 19 % above Onsager, L = 16 2 % and 12 % above; only L = 32 is within about one standard error. The reviewer's numbers are right. The caption's own second half ("near and above it") partly covers this, but "below the critical temperature … every lattice" literally includes 2.20 and 2.25, where it does not hold; the prose after the claim says it correctly ("Closer to T_c the lattices lie above the curve"). Up to 2.1 all three sizes are within 1 % of the curve (visual "follows" is fair; the standard errors of L = 8 and 16 are not shown, so a statistical statement for them is not available).

**Classification.** Wording too wide: the caption claims "every lattice … below T_c", wider than the data (and wider than the claim, which is L = 32, T ≤ 2.1). Not a confirmed error in the strict sense, because "near" in the second half overlaps the region in question.

**Smallest correction.** "Well below the critical temperature the magnetisation of every lattice follows Onsager's curve; near T_c and above it …" (optionally "up to 2.1 J/k_B"). Caption only; not a claim span, no value, no output, no code. It is the caption of a figure named as evidence of the claim; the owner decides whether that raises its level.

**Confidence.** High.

---

## 6. T5, "well above the depth of the well" (finding 2.2): wording too wide

**Where.** `site/lessons/thermodynamics/05-molecular-dynamics/index.qmd` l. 319 to 322: "The pressure from the virial is above that of an ideal gas at the same density and temperature, so at this temperature, well above the depth of the well, the repulsive cores dominate the interaction term." Published observables table: temperature 1.450 (SE 0.078), potential energy per particle −0.793, virial pressure 0.792 (0.060), ideal 0.580 (0.031). The system is two-dimensional, N = 36, density 0.4 σ⁻², shifted-force Lennard-Jones with r_c = 2.5 σ (`experiments/molecular_dynamics.py` l. 34 to 40; `molecular.py` l. 24, l. 41 to 52). The page's own potential table gives the depth of the shifted-force well: −0.9300 ε at 2^(1/6) σ.

**Numbers** (`t5_check.py`, with `pbc.thermodynamics.molecular.shifted_force`):
- T / depth = 1.45 / 0.930 = 1.56 (1.48 to 1.64 within one standard error of T); 1.45 against ε itself.
- Second virial coefficient in two dimensions, B₂(T) = −π ∫ (e^(−u/T) − 1) r dr: B₂(1.0) = −0.507, B₂(1.2) = −0.094, B₂(1.45) = +0.225, B₂(2.0) = +0.595. Boyle temperature T_B = 1.26. So 1.45 is only 15 % above the temperature at which repulsion and attraction balance in a pair. 1 + B₂ρ = 1.09 at ρ = 0.4, against the measured Z = 0.792 / 0.580 = 1.37: most of the excess pressure comes from higher-order (packing) terms, i.e. from the density, not from the temperature being far above the well.

**Classification.** Wording too wide. "Above the depth of the well" is true; "well above" overstates a factor of 1.5, and the clause offers it as the reason for repulsive dominance, which the B₂ numbers show is marginal at this temperature by itself. The conclusion itself (virial term positive, Z > 1, cores dominate) is right; it follows directly from the table.

**Smallest correction.** "at this temperature, about one and a half times the depth of the well, and this density, the repulsive cores dominate" (or simply drop "well"). Prose only; no claim, value, output, or code.

**Confidence.** High on the classification. The Boyle-temperature calculation is my addition (2D, shifted-force potential, numerical quadrature); its value 1.26 is for this truncated potential, and is not needed for the minimal fix.

---

## Notes

- None of the six affected sentences is inside a `.claim` span or in front matter. The changes that reach code and executed output are only in finding 1. Finding 2 changes an inline equation. Finding 5 changes the caption of a figure cited as claim evidence.
- Side observation (not one of the six): the source and the published page agree. The heading "The ensemble heats up to its equilibrium" (l. 251, the assessment's finding 2.1) is a different heading from the Explanation's "### The ensemble relaxes" (l. 137).
