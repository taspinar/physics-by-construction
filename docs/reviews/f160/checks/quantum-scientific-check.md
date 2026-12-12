# Quantum course: independent scientific check of the review findings

Second reader, read-only. Sources: the lesson sources `site/lessons/quantum/<dir>/index.qmd` at `main` (094f0c1), the code in `src/pbc/quantum/`, the published pages (fetched with curl on 2026-12-09, text in `scratchpad/f160-science/quantum/*.txt`), and small computations (`scratchpad/f160-science/quantum/q2.py`, `q6_pnotcp.py`, `q7.py`). Nothing in the repository was changed.

Findings checked: every finding marked SCIENTIFIC in `f160-r10/quantum-part1.md` (Q2 7.1, Q3 7.1, Q4 7.1, Q4 7.2) and `f160-r11/quantum-part2.md` (Q6 3.1, Q6 4.2, Q7 4.1, Q7 6.2 (two captions), Q7 7.2 (lamp factor, "SCIENTIFIC, observation"; added, not in the brief's list), Q8 7.3, Q8 8.2), plus Q5 6.1 (alt text), which the brief lists and the reader marked "no escalation, a plain error".

---

## Q2 7.1: "the more energetic part of the packet passes more easily"

**Text** (`02-quantum-tunnelling/index.qmd:360-363`, prose after the packet claim, outside the `.claim` span): "the transmission at the mean energy alone, 0.1401, is a little lower, because the more energetic part of the packet passes more easily." Published page: "0.1416 of the probability has passed, against 0.1416 from the averaged closed form; ... 0.1401".

**Derivation.** `barrier.packet_transmission` (`barrier.py:132-153`) averages T(E(k)) over a Gaussian in k, mean k0, standard deviation σk = 1/(2σ) = 1/6 nm⁻¹. The distribution is symmetric in k. Expand: ⟨T⟩ = T(k0) + T'(k0)⟨k − k0⟩ + ½T''(k0)σk² + ... The first-order term is exactly zero. That the energetic half passes more easily (T' > 0) is matched by the other half passing less easily, and the two cancel to first order. The excess comes only from the curvature: ⟨T⟩ − T(k0) ≈ ½T''(k0)σk². With E = Kk²,
T''(k) = T_EE·(2Kk)² + T_E·2K. The first term is the convexity of T in E. The second term is the fact that ⟨E⟩ = E(k0) + Kσk² > E(k0).

**Numbers** (1 eV, 0.5 nm barrier, 0.6 eV, σ = 3 nm; from the package):
- T(E0) = 0.140057, ⟨T⟩ = 0.141565, difference 0.001508.
- T'(k) = 0.1292 nm, T''(k) = 0.1085 nm²; ½T''σk² = 0.001507, which accounts for the whole difference.
- T_E = 0.427 /eV and T_EE = 0.831 /eV², which is positive from 0.45 to 0.80 eV, so T is convex over the whole packet. Split of T'': 0.0759 from the convexity in E (70 %) and 0.0326 from E ∝ k² (30 %).
- Upper half of the packet: +0.00939. Lower half: −0.00788. The net is +0.00151.

**Verdict: unclear explanation.** Nothing stated is false: the energetic part does pass more easily. But that reason alone predicts no difference at first order. The real reason is that the gain outweighs the loss, because T rises faster than linearly in k. The reader's check is right. The reader's proposed wording ("T grows ever faster with the energy") covers only 70 % of the effect. Wording in terms of k, or of both the convexity and ⟨E⟩ > E0, is exact.
- **Affected:** prose (one clause).
- **Smallest correction:** "... is a little lower: the energetic side of the packet gains more transmission than the other side loses, because T rises faster than linearly with the wavenumber over the packet's spread."
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high. Nothing open.

## Q3 7.1: "they share their first three digits"

**Text** (`03-the-quantum-harmonic-oscillator/index.qmd:207-208`, prose after the claim, outside the span): "The table shows the error and its prediction side by side; they share their first three digits."

**Published table** (error / predicted): n=0 −7.814e-05 / −7.813e-05; n=1 −3.907e-04 / −3.906e-04; n=2 −1.016e-03 / −1.016e-03; n=3 −1.954e-03 / −1.953e-03; n=4 −3.205e-03 / −3.203e-03; n=5 **−4.770e-03 / −4.766e-03**. The prediction −(h²/32)(2n²+2n+1) at h = 0.05, n = 5 is −0.0025/32·61 = −4.7656e-03. Rows 0 to 4 share three significant digits. Row 5 shares only two (4.7). The ratio is 4.770/4.766 = 1.0008, within the claim's "one part in a thousand".

**Verdict: confirmed error.** The prose says something about the table that one row of the table contradicts. The claim span is correct.
- **Affected:** prose.
- **Smallest correction:** "they agree to within one part in a thousand".
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q4 7.1: "half of the atoms that passed the first z magnet fail the last one"

**Claim span** (`04-spin-and-stern-gerlach/index.qmd:310-315`): "A measurement along x between two measurements along z erases the first result: half of the atoms that passed the first z magnet fail the last one, while without the x magnet every one of them passes."

**Published table** ("atoms reaching it", "fraction passing"): z,x,z row: magnet 1 20000 reach, 0.4998 pass → 9995 pass; magnet 2 (x) 9995 reach, 0.4880 pass → 4878 pass; magnet 3 4878 reach, 0.4990 pass → about 2434 pass and 2444 fail. z,z,z row: 9858 pass the first and all 9858 pass the third.

**Which fraction is a half of what:**
- The atoms that **reach** the last magnet (4878, all of which passed the first magnet and the x magnet): half of them fail (0.501), as predicted.
- The atoms that **passed the first z magnet** (9995): 2444 fail the last one, which is **0.245, a quarter**. The other 5117 never reach it, because the x magnet blocked them. The claim says "half" of this group, which is wrong by a factor of two.
- The comparison "without the x magnet every one of them passes" is true of the atoms that passed the first magnet (9858 of 9858).

The physics the claim is after is the conditional fraction: given that an atom passed z+ and then x+, P(z−) = ½. `sequence_run` (`spin_and_stern_gerlach.py:217-241`) computes and asserts that per magnet reached, which is correct. Only the wording of the claim names the wrong group.

**Verdict: confirmed error** (claim text).
- **Affected:** a `.claim` span.
- **Smallest correction:** "... erases the first result: half of the atoms that reach the last z magnet fail it, although every one of them passed the first, while without the x magnet every atom that passed the first passes the last."
- **Changes claim / equation / value / output / code:** yes, the text of a claim span. No value, output or code changes.
- **Confidence:** high.

## Q4 7.2: "The spin does not keep a hidden record ..."

**Text** (`index.qmd:320-322`, prose after the claim): "The spin does not keep a hidden record of its z value through the x measurement; the state after a measurement is the projection, and nothing else."

**Implementation:** `spin.measure` (`spin.py:86-94`) draws the outcome with the Born probability and returns the normalised projection. The state is the whole of the model's atom: a two-component vector. There is no place in the code for a hidden record, so the run cannot show that a record is absent; that absence is an input of the model. The angles example says so explicitly ("not a test of the Born rule: the atoms were drawn from it"), and the Limits bullet "The outcomes are drawn from the Born rule" covers the whole lesson, which softens the problem. The sentence itself still reads as a fact learned from the run. As physics it is the standard postulate (projection), and real sequential Stern-Gerlach experiments agree with it. A record that survived and deterministically fixed the third outcome would give 100 % instead of 50 %. But that is evidence from experiment, not from this sampling.

**Verdict: wording too wide** (a model input stated as a finding).
- **Affected:** prose.
- **Smallest correction:** "In quantum mechanics, and so in this model, the spin keeps no record of its z value through the x measurement: the state after a measurement is the projection. The row shows what that predicts; real three-magnet experiments give the same half."
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high on the scope problem. Minor whether "desirable" is the right weight, given the Limits bullet.

## Q5 6.1: Figure 2 alt text, "at the middle of the left half"

**Text** (`05-quantum-entanglement/index.qmd:336`, `fig-alt` of `fig-chsh`; present on the published page): the singlet curve "rises to touch the upper line at the middle of the left half". The x axis runs 0 to 90° (`draw_family`, ticks every 15°). From the package, `family_prediction(θ, quantum_correlation)` peaks at θ = 45.0° with |S| = 2.8284 = 2√2. That is |3cos θ − cos 3θ|, the claim's own formula, whose maximum is at 45°. The caption says "at an eighth of a turn" (45°), which is correct. The middle of the left half would be 22.5°, where |S| = 2.47.

**Verdict: confirmed error** (alt text contradicts its figure and caption).
- **Affected:** alt text.
- **Smallest correction:** "... rises to touch the upper line at the middle of the axis, an eighth of a turn, ...".
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q6 3.1: "Entanglement with something unobserved is what decoherence is."

**Text** (`06-open-quantum-systems/index.qmd:115`). The same lesson defines decoherence operationally three times:
- l. 45-49: the system "picks up random phase shifts from fields that nobody records ... This loss of coherence is **decoherence**". Classical fields are explicitly included.
- l. 268: "Decoherence is not only mixing; it is the loss of the coherence ρ_eg".
- Exercise 1 (l. 441-463): an ensemble of qubits, each kept pure, under classical random phase kicks gives exactly the dephasing term of the master equation, e^{−γφ t}.

**Physics.** The sentence matches the strict usage of the decoherence literature (Zurek; Joos and Zeh; Schlosshauer): system-environment entanglement giving an "improper" mixture. Ensemble averaging over classical noise is then called dephasing, or "fake decoherence". Exercise 1's own remark "No single qubit decoheres: each one is pure" fits that strict usage, so the reader's "the exercise qualifies it" is only partly right. But the lesson's working definition (l. 49, l. 268) is the broad one, and the master equation the lesson solves cannot tell the two mechanisms apart. Line 115 therefore puts a narrow definition next to a broad one without saying they differ. A learner meets "decoherence is entanglement", then a classical mechanism producing the same "decoherence" (by the l. 49/l. 268 definition), and is not told how the two fit together.

**Verdict: wording too wide.** As a definition inside this lesson it is narrower than the lesson's own definition, yet it is stated as what decoherence *is*. It is not a physics error under the strict usage.
- **Affected:** prose.
- **Smallest correction:** "Entanglement with something unobserved is one way a qubit loses its coherence, and in the strict sense of the word it is what decoherence is; an average over noise that nobody records gives the same master equation, as the first exercise shows."
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high that the lesson is internally inconsistent. Which definition to keep is the author's choice. The comparison with standard sources is from the reviewer's general knowledge; no source was checked in the repository.

## Q6 4.2: Lindblad equation "the most general equation that keeps ρ a density matrix"

**Text** (`index.qmd:119-121`): "For a memoryless environment the most general equation that keeps ρ a density matrix at all times is the Lindblad equation".

**Theorem** (Gorini-Kossakowski-Sudarshan 1976; Lindblad 1976): the generator of a (norm-continuous) semigroup of **completely positive**, trace-preserving maps has the Lindblad form. Positivity plus trace preservation is not enough.

**Counterexample** (`q6_pnotcp.py`): take the qubit semigroup that damps only the z component of the Bloch vector, at rate 1, with x and y untouched. It is memoryless (a semigroup), trace-preserving, and maps the Bloch ball into itself. Over 2000 pure inputs the smallest output eigenvalue is 0.0, so it keeps every ρ a density matrix. But its Choi matrix has eigenvalue −0.048 at t = 0.1 and −0.316 at t = 1, so it is not completely positive and has no Lindblad generator. The lesson itself (l. 175-183) introduces complete positivity as the stronger property and states it is what the Lindblad exponential guarantees.

**Verdict: wording too wide.** The theorem holds with "completely positive" in place of "keeps ρ a density matrix". As written, the statement is literally false (counterexample above).
- **Affected:** prose (statement of a theorem). The equation itself is correct.
- **Smallest correction:** "... the most general equation that keeps ρ a density matrix at all times, also when the qubit is part of a larger system (complete positivity, defined below), is the Lindblad equation".
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q7 4.1: "the recoil of the proton lowers every level"

**Text** (`08-atomic-spectroscopy/index.qmd:255-257`, prose after the level-check claim, outside the span; published: "Since μ/m_e = 0.999456, the recoil of the proton lowers every level, and every Balmer wavenumber, by about five parts in ten thousand").

**Derivation.** E_n = −(μ/m_e)/(2n²) hartree, the lesson's own formula (l. 241). Because μ/m_e < 1, |E_n| shrinks by the factor 0.999456: every level moves **up** (less bound) by 5.44 × 10⁻⁴ of its magnitude. Wavenumbers are R_μ(1/4 − 1/n²) with R_μ = R∞·μ/m_e, so they go **down** by the same fraction. Read as energies, "lowers every level" has the wrong sign. It is right only if "level" means binding energy, which the page does not say. The page elsewhere uses E_n (negative) as "level".

**Verdict: confirmed error** (sign of a statement; half of the sentence is wrong).
- **Affected:** prose.
- **Smallest correction:** "the recoil of the proton raises every level (makes it less bound) and lowers every Balmer wavenumber, by about five parts in ten thousand."
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q7 6.2a: Figure 4 caption, "a few kilometres per second"

**Text** (`index.qmd:438`, `fig-cap` of `fig-rydberg-law`): "each lies a few kilometres per second from the formula with the laboratory constant, and all by the same amount."

**Published table, "offset from R_H (km/s)":** H α −9.0, H β −8.1, H γ −9.1, H δ −9.3. Independent check: R_H = R∞·0.999456 ≈ 10 967 758 m⁻¹. For H α, R = 10 968 088 gives (R_H/R − 1)·c = −3.0 × 10⁻⁵ · 299 792 = −9.0 km/s, which agrees. Readers take "a few" to mean about 2 to 4, while the offsets are 8 to 9 km/s and on one side. The same page uses "a few km/s" (l. 401) for the scatter between ions, which really is smaller. The two uses blur together.

**Verdict: confirmed error** (minor: the caption's size word misstates its figure by a factor of about three). Low weight, because "a few" is vague.
- **Affected:** caption.
- **Smallest correction:** "each lies eight to nine kilometres per second from the formula with the laboratory constant, on the same side" (or "about nine").
- **Changes claim / equation / value / output / code:** no. The caption is hand-written; if it quoted a computed number it would use an inline value, but plain words suffice.
- **Confidence:** high on the numbers. Medium on the classification, since one could call it imprecise rather than wrong.

## Q7 6.2b: Figure 2 caption, "the brightest lines leave residuals of many standard deviations"

**Text** (`index.qmd:326`). Computed from the committed sample through `atomic_spectroscopy.analyse` (`q7.py`):

| line | peak flux | max abs residual (σ) | pixels beyond 3σ | reduced χ² (page) |
|---|---|---|---|---|
| H α | 4071 | 11.3 | 6 of 38 | 16.7 |
| H β | 1676 | 2.7 | 0 of 21 | 1.3 |
| H γ | 853 | 3.3 | 2 of 23 | 4.6 |
| H δ | 504 | 3.6 | 2 of 25 | 5.8 |

Only H α, the brightest, leaves residuals of many σ. H β, the second brightest, is the best fit of the four. The alt text of the same figure is correct ("the first scatters widely ..., the second stays within a few units").

**Verdict: wording too wide** (the plural states for several lines what holds for one).
- **Affected:** caption.
- **Smallest correction:** "but the brightest line, H α, leaves residuals of many standard deviations".
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q7 7.2 (added): "A laboratory lamp would give lines a hundred times narrower"

**Text** (`index.qmd:369-370`; also exercise 2 solution, l. 653: "In a cold laboratory lamp, with lines a hundred times narrower"). Neither is a claim span.

**Numbers.** These are the page's own quantities: observed σ about 72 to 75 km/s, gas σ 28 to 44 km/s (Balmer). The thermal σ = √(kT/m) of hydrogen is:

| T | thermal σ of H |
|---|---|
| 300 K | 1.6 km/s |
| 1000 K | 2.9 km/s |
| 10⁴ K | 9.1 km/s (the page's value) |

A room-temperature hydrogen lamp therefore gives lines about 45 times narrower than observed, or about 28 times narrower than the gas width. Discharge lamps usually run hotter than that. In addition, the fine-structure components of H α spread over about 0.3 cm⁻¹, about 6 km/s (approximate, from general knowledge), so H α cannot be a hundred times narrower than 75 km/s at all. For heavy atoms (O 0.4 km/s, Hg 0.1 km/s at 300 K) a factor of a hundred or more is plausible. The deuterium argument of exercise 2 is unaffected: the H α isotope shift is about 1.8 Å, about 80 km/s, far larger than a lamp width either way.

**Verdict: wording too wide** (an unsourced factor that overstates the case for hydrogen, the lesson's subject).
- **Affected:** prose and exercise solution text.
- **Smallest correction:** "tens of times narrower" in both places, or name the temperature ("a lamp near room temperature would give hydrogen lines some thirty times narrower than the gas width").
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** medium-high. The exact factor depends on the lamp. The fine-structure figure is from memory, not from the repository.

## Q8 7.3: "Balanced settings and unmoved marginals are what the quantum prediction requires ..."

**Text** (`07-quantum-measurement-statistics/index.qmd:535-537`, prose right after the second no-signalling claim, outside the span): "Balanced settings and unmoved marginals are what the quantum prediction requires, and what the entanglement lesson argued no model of either kind can avoid."

**Physics.**
- **Unmoved marginals.** Quantum mechanics predicts them: summing p(a,b) over the other side's outcomes removes the other setting (Q5's self-check solution, `05-.../index.qmd:416-420`). Every local model has them too, since the outcome depends only on the local setting and λ. So "no model of either kind can avoid" fits the marginals. Q5 argued the quantum case explicitly; for local models it follows from the definition, which Q5 states in its Limits.
- **Balanced settings.** This is a property of how the experimenters drew the settings (random number generators). Neither quantum mechanics nor a local model predicts or requires it. S is built from correlators conditioned on each setting pair, so it does not need equal populations. What Bell's argument needs is that the settings are independent of the source (measurement independence, Q5 Limits l. 363-369), which balance neither shows nor needs. The page's own claim says "The check does not show that the settings were random." Q5 never argued about balanced settings.

**Verdict: confirmed error** (attributes a property of the experimental design to the quantum prediction and to Q5).
- **Affected:** prose.
- **Smallest correction:** "Unmoved marginals are what quantum mechanics and every local model predict, as the entanglement lesson argued; balanced settings are a property of the design, which the test needs and does not predict."
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high.

## Q8 8.2: "which is why the paper reports both states together"

**Text** (`index.qmd:725-727`, exercise 2 solution). Published numbers: 5σ pooled needs 5626 events and Ψ⁺ alone needs 6664. "The run collected more than the first and fewer than the second, which is why the paper reports both states together." The arithmetic is consistent: `events_for_sigmas` (`bell_test.py:223-228`) gives n·(5σ_err/(S − 2))², with 10 000 pooled and 5000 per state.

**What the repository says about the paper** (`docs/datasets/munich-bell-event-ready.md`, `data/registry/munich-bell-event-ready.yaml`, `src/pbc/data/reference/munich_bell.py`, `.agents/plans/419-q8-bell-dossier.md`):
- The paper reports **both** per-state values (2.240 ± 0.047, 2.204 ± 0.047) **and** the pooled value (2.221 ± 0.033) (dossier l. 61-63). So "reports both states together" is at best half the picture.
- The stopping rule of 5000 events per state was fixed before the run (dossier l. 67, 92; PRL p. 4 as cited). A motive of the form "the per-state count fell short of 5σ, so they pooled" would be decided after the data, which this contradicts.
- The paper's significance does not rest on a Gaussian count of standard errors. It rests on P-value bounds (martingale Pm = 2.57e-9, game bound Pg = 1.74e-10; dossier l. 74), and the dossier warns that a lab "must not present '6.7 σ' as the probability that local realism holds". A 5σ threshold appears nowhere in the repository's account of the paper.
- Nothing in the repository records why the paper pools. I cannot verify the paper's reason from the repository and did not rely on memory of the paper.

**Verdict: wording too wide** (a causal attribution to the paper that the repository does not support, and that the pre-registered stopping rule and the P-value method of the dossier make unlikely). It cannot be called a confirmed error without the paper's text.
- **Affected:** exercise solution text.
- **Smallest correction:** "The run collected more than the first and fewer than the second: under this error model only the pooled value reaches five standard errors. (The paper's own significance rests on P-value bounds, not on this count.)"
- **Changes claim / equation / value / output / code:** no.
- **Confidence:** high that the attribution is unsupported in the repository. The paper's actual reasoning was not checked (outside the repository).

---

## Summary table

| Finding | Classification | Affected | Changes claim / equation / value / output / code | Confidence |
|---|---|---|---|---|
| Q2 7.1 reason for ⟨T⟩ > T(E0) | unclear explanation | prose | no | high |
| Q3 7.1 "first three digits" | confirmed error | prose | no | high |
| Q4 7.1 "half of the atoms that passed the first z magnet" | confirmed error | claim span | yes (claim text only) | high |
| Q4 7.2 "no hidden record" | wording too wide | prose | no | high |
| Q5 6.1 alt text "middle of the left half" | confirmed error | alt text | no | high |
| Q6 3.1 "is what decoherence is" | wording too wide | prose | no | high (internal inconsistency) |
| Q6 4.2 Lindblad "most general" | wording too wide | prose | no | high |
| Q7 4.1 "recoil lowers every level" | confirmed error | prose | no | high |
| Q7 6.2a Fig. 4 "a few km/s" | confirmed error (minor) | caption | no | high on numbers, medium on class |
| Q7 6.2b Fig. 2 "the brightest lines" | wording too wide | caption | no | high |
| Q7 7.2 lamp "a hundred times narrower" (added) | wording too wide | prose + exercise solution | no | medium-high |
| Q8 7.3 balanced settings attributed to QM | confirmed error | prose | no | high |
| Q8 8.2 "why the paper reports both states together" | wording too wide (unverifiable in repo) | exercise solution | no | high (unsupported); paper not checked |

None of the review's scientific findings is unfounded. Two are partly qualified:
- **Q2 7.1:** the reader's suggested wording covers 70 % of the effect.
- **Q6 3.1:** exercise 1's "No single qubit decoheres" fits the strict definition. The real inconsistency is with the lesson's own definition at l. 49 and l. 268, not with the exercise.
