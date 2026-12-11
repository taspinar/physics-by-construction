# F160 assessment: Quantum physics (8 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific
check, (3) the two readers' full records.

## 1. Compact triage summary

**After the independent check** (13 checked: 6 confirmed errors, 6 wordings
too wide, 1 unclear explanation, none unfounded). Only one correction
touches a claim, and its text only; none changes an equation, a value, an
executed output, or code.

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| Q4 | Claim: "half of the atoms that passed the first z magnet fail the last one". Of 9 995 that passed the first, 4 878 reach the last and about half of those fail: a quarter of the first group | confirmed error | **claim text** (wording only) |
| Q7 | "The recoil of the proton lowers every level": the levels are less bound (raised); the wavenumbers go down | confirmed error | prose |
| Q8 | Balanced settings attributed to the quantum prediction; they are a property of the random-number design | confirmed error | prose |
| Q3 | "They share their first three digits": not for n = 5 | confirmed error | prose |
| Q5 | Figure 2's alt text puts the maximum at "the middle of the left half"; it is at 45°, the middle of the axis | confirmed error | alt text |
| Q7 | Figure 4's caption says "a few km/s"; the table has 8 to 9 | confirmed error, minor | caption |
| Q6 | The Lindblad equation called "the most general equation that keeps ρ a density matrix": the theorem concerns completely positive maps (a counterexample was computed) | wording too wide | prose |
| Q6 | "Entanglement with something unobserved is what decoherence is" against the lesson's own wider definitions | wording too wide | prose |
| Q4 | "The spin does not keep a hidden record" drawn from a run that applies the projection by construction | wording too wide | prose |
| Q7 | "The brightest lines" (only H α); a lamp's lines "a hundred times narrower" (tens of times for hydrogen) | wording too wide | caption, prose, an exercise |
| Q8 | "Which is why the paper reports both states together": not supported by the repository's dossier | wording too wide | an exercise solution |
| Q2 | "The more energetic part of the packet passes more easily" is an incomplete reason | unclear | prose |

**Plain errors and patterns:** Q5 says the Bell-test lab is "planned"
(Q8 is published); Q7 says the course "has not yet met an atom" (false in
both orders); Q1 "the last example" points to the third of four. Table
formatting and drawing code on the page in all eight lessons (Q8 the
largest case, about 280 lines); no closing paragraph in Q1 to Q6; Q7 is
the model for an opening and a conclusion. Number ranges whose ends are
equal ("4.00 to 4.00"). Both labs show their phenomenon late.

**Site findings (central):** the pager goes Q6, Q8, Q7 against the
curriculum's Q6, Q7, Q8; older figures unreadable on a phone.

---

## 2. The independent scientific check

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

---

## 3. The readers' records

# F160 assessment: Quantum physics, part 1 (Q1 to Q4)

Draft records, 2026-12-09, written against the rubric of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/quantum/<directory>/`
(built from commit `094f0c1`, as each page's "Run this experiment" states)
were fetched with curl and read as rendered text (executed tables, claim
labels, captions, header and footer; `f160-r10/text/`). Full-page
screenshots were taken with Playwright (Chromium) at 1280 px and 375 px
(`f160-r10/shots/`, 115 clips) and read in clipped parts: every old-form
figure at 375 px, a wide table at 375 px, a new-form figure at 375 px for
comparison, a code-heavy desktop stretch. A probe measured page height,
the height of all code listings and figures, and every display equation or
table wider than the column at 375 px; a second probe gave the position of
every figure, table and the opening paragraph. Sources: each `index.qmd`,
the excerpted functions in `src/pbc/quantum/{schrodinger,barrier,eigenstates,spin}.py`
and `src/pbc/quantum/experiments/`, the course introduction
`site/courses/quantum/index.qmd` (rendered), Q5
(`quantum/05-quantum-entanglement`) as the successor of Q4, and the F171
plan (`.agents/plans/544-figure-language-rollout.md`) for the figure forms.
Curriculum order, slot labels and file numbers agree for Q1 to Q4 (front
matter `order` 1 to 4).

**Measured page balance** (desktop 1280 px; code = height of all listings,
including the three "Run this experiment" blocks):

| Lesson | Page height (1280 / 375) | Code blocks / lines | Code share of height (1280 / 375) | Figures | Figure share (1280) | Scrolls sideways at 375 px |
|---|---|---|---|---|---|---|
| Q1 | 20 378 / 26 089 px | 21 / 327 | 42 % / 33 % | 3 | 5.2 % | 3 of 4 tables (499, 357, 622 px in 318); one equation by 8 px |
| Q2 | 19 484 / 24 944 px | 21 / 305 | 42 % / 33 % | 3 | 6.0 % | 4 of 4 tables (373, 397, 338, 494 px) |
| Q3 | 15 582 / 20 449 px | 18 / 215 | 39 % / 30 % | 2 | 5.4 % | 3 of 3 tables (508, 466, 422 px); 3 equations (350, 329, 344 px) |
| Q4 | 16 706 / 22 246 px | 18 / 228 | 38 % / 28 % | 2 | 4.0 % | 3 of 3 tables (504, 519, 488 px); 2 equations (432, 370 px) |

## Group and site findings

Recorded once here; a lesson's record names only its instance.

**Known site findings, seen again (one line each):**

- S1. Previous/Next follow the global learning path, not the course: Q1's
  Previous is "Applied capstone: reconstructing the 2025 Kamchatka
  tsunami" (header "Quantum physics, lesson 1 of 8"). Q2 to Q4 happen to
  agree with the course.
- S2. On a phone the opening paragraph starts about 1 950 to 2 020 px down
  (Q1 1 973, Q2 1 950, Q3 1 964, Q4 2 017), below title, metadata,
  prerequisites, glossary definitions and the completion box.
- S3. Wide tables scroll sideways at 375 px: 13 of the 14 tables of the four
  lessons (only Q1's Euler table fits).
- S4. Older figures predate the current figure style: Q1 `fig-convergence`
  and Q2 `fig-packet` were classed "already good: unchanged" by F171 at
  7.4 and 7.3 CSS px smallest phone text (below the 9 px floor the
  language now holds); Q4 `fig-screen` (histogram) and `fig-angles` (error
  bars) are of types F171 left out of the rollout. All four are drawn with
  `plt.subplots(figsize=(6.4, ...))`, no `figure_style`.

**New site findings:**

- **G1. Table caption cut at the phone width (central).** The caption of
  an executed table sits inside the container that scrolls sideways, so on
  a phone its lines are cut at the column edge and must be scrolled to be
  read. Evidence: Q1, the dispersion table at 375 px, caption ends
  visibly at "The angular frequency of each sine mode of th" (clip
  `Q1-disp-table-phone.png` from `Q1-phone-12`); the same holds for every
  table of S3. Action (E, central): place the caption outside the
  scrolling container in the table template. Priority desirable. Status
  confirmed (observed at 375 px).
- **G2. Front-matter order of the two labs differs from the curriculum
  (pointer for the part-2 reader).** `08-atomic-spectroscopy` has slot Q7
  and `order: 8`; `07-quantum-measurement-statistics` has slot Q8 and
  `order: 7`. Not one of my lessons; recorded so that the reader of Q5 to
  Q8 checks "previous/next lesson" sentences there against both orders.
  Status confirmed (front matter).

**Group patterns (editorial, solved per lesson):**

- P1. **Table formatting on the page** in every lesson: 13 experiment
  functions are shown whole, and in each a third to a half of the lines is
  the `experiment.table(...)` call (row tuples or comprehensions, column
  formats, and a caption string that the rendered table repeats directly
  below). Every `draw_*` function (9 in all) is shown whole between its
  table and its figure. No lesson uses `source_link`. I read every drawing
  function: none holds a calculation that the conclusion needs and that is
  not shown elsewhere (Q2's `draw_widths` recomputes the thick-barrier law
  that `widths_run` already shows). Per-lesson findings are under item 5.
- P2. **Worked examples end without a conclusion.** Each lesson's last
  prose before Limits interprets its last example well, but none returns to
  the opening question in a paragraph of its own (Q1 ends on Euler, Q2 on
  the packet, Q3 on the walls, Q4 on the sequence). Q1 and Q4 come close.
- P3. **Second paragraph "This lesson ..."** lists methods in Q2, Q3 and Q4
  (Q1's second paragraph states a stake instead). Judged per lesson: a
  finding in Q2, optional in Q4, none in Q3.
- P4. **Earlier revisions.** None of the four lessons has a revision under
  the principles. Q1 to Q3 come from F89 (2026-10-27; Q1 also the polish of
  #349), Q4 from F90 (2026-10-28). F171 changed figures in the experiment
  modules of Q1 to Q3 (Q1 `fig-packet`, `fig-dispersion`; Q2
  `fig-transmission`, `fig-widths`; Q3 `fig-levels`, `fig-convergence`),
  not Q4.

---

## Q1, The Schrödinger equation (`site/lessons/quantum/01-the-schrodinger-equation/`)

- **Slot:** Q1, course lesson 1 of 8.
- **Archetype:** model or simulation (a numerical method checked against exact solutions).
- **Earlier revisions under the principles:** none (F89; F171 for two figures).
- **Central question (reader's statement):** What must a program that steps the Schrödinger equation respect before its wave packet can be believed?
- **Answer (reader's statement):** It must keep the total probability, which Crank-Nicolson does exactly for any step and explicit Euler breaks at a rate the spectrum predicts, and it must resolve the packet's wavenumbers, because the grid and the scheme bend the free dispersion for waves not long against a cell; a kept norm alone does not make it accurate.

### 1. Introduction

No finding. The first paragraph gives a situation ("An electron fired at a screen does not follow a path that can be drawn in advance") and the object; the second names the stake, not a method list: "asks what a solver has to respect to be believed. Two things come out." It previews the two answers, but as things to be checked, which suits a method lesson.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence.
- **Evidence:** First worked example, first sentence (`index.qmd` l. 196): "The packet starts at rest in shape, centred at x0 = -10". The packet is not at rest (k0 = 2); the reader has to guess that "at rest in shape" means "with the shape of the Gaussian at t = 0".
- **Action (A):** Say what is meant, e.g. "The packet starts as the Gaussian of the explanation, centred at ...".
- **What stays:** The values and the region excerpts.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. The dispersion relation is given its meaning before its use ("waves of different wavenumbers travel at different speeds, so a packet that contains several wavenumbers spreads"), and the norm conservation is tied to the Hermitian operator in words. Exercise 1's solution turns a 0.5 per cent shortfall into a physical statement ("its short waves are slightly too slow, so the packet spreads slightly too little").

### 4. Mathematics

No finding. The non-trivial steps are shown with their reasons: the Euler factor and its modulus, the Crank-Nicolson factor as "a complex number divided by its conjugate", its phase against the exact one, the grid energy and its relative gap (kh)²/12. The norm argument is compressed into one sentence but names every ingredient. The `\qquad` pair in the first display does not scroll at 375 px.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_packet` (40 lines), `draw_convergence` (26), `draw_dispersion` (39), each between its table and its figure (Worked examples, first three sections). Read first: they compute nothing the text does not state (|ψ|², the closed forms already shown, a reference line that the claim says is "a reference of slope two, not a fit").
- **Action (B):** `source_link(experiment.draw_..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts, the claim sentence on the reference line.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (P1).
- **Evidence:** `packet_run` (38 lines, 15 of them `experiment.table`), `convergence` (26, 13), `dispersion_run` (38, 16), `euler_run` (27, 12).
- **Action (B):** Exact selections of the computing lines with the table call behind the "Full function" link.
- **What stays:** The guards (`assert drift < NORM_BOUND`, the centre and width tolerance, `abs(order - 2.0) < 0.05`, the 1e-9 frequency check, the two Euler asserts), the `rows` computation, `fitted_order`, and in `euler_run` the line `top = np.sqrt(...)`, the only visible computation of the factor 1.077 that the claim quotes. `hamiltonian`, `crank_nicolson`, `free_packet` stay whole; they are the method and the reference, and well chosen.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (S4 instance).
- **Evidence:** Figure 2 (`draw_convergence`, `figsize=(6.4, 3.6)`, no `figure_style`): at 375 px the tick labels, axis labels and legend are a few pixels high (`Q1-phone-11`), next to Figures 1 and 3, which F171 redrew and which are legible.
- **Action (D):** Redraw in the figure language, same values; record before and after.
- **What stays:** The points, the reference line and its anchor, caption, alt text, status.
- **Priority:** desirable. **Status:** confirmed (observed at 375 px).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Wrong cross-reference.
- **Evidence:** Text after the first claim (`index.qmd` l. 245 to 247): the centre lags "on the grid a wave of wavenumber k travels at sin(kh)/h instead of k, slightly slower, which the last example explains." The dispersion is the third of four examples; the last is "Explicit Euler gains probability".
- **Action (A):** "which the dispersion example below explains".
- **What stays:** The sentence's content and the claim.
- **Priority:** necessary. **Status:** confirmed (section order on the page).

**Finding 7.2**
- **Weakness:** Ends without a conclusion (P2).
- **Evidence:** Last prose before Limits: "Explicit Euler is not a scheme for this equation at any step." A strong sentence, but the opening asked "what a solver has to respect to be believed", and its two answers (the norm; the dispersion that decides when a packet is resolved) plus "unitary is not accurate" are never put together; the last point lives only in Limits and the self-check.
- **Action (A):** A short closing paragraph after the Euler claim that answers the opening: keep the norm (Crank-Nicolson does, Euler cannot), resolve the wavenumbers (kh small), and check accuracy against a reference because a kept norm does not show it.
- **What stays:** All claims and Limits.
- **Priority:** desirable. **Status:** unconfirmed.

The kinds of result are clear throughout (numerically verified claims against an exact solution, itself checked "against a Fourier propagation"); each example has its prediction in the explanation before it.

### 8. Exercises

No finding. Three kinds: a prediction from the formula checked by a run (doubling time), a conservation law and what the difference formula does to it (momentum 1.9960, explained by sin(kh)/h), and the central counterintuitive point tested directly (a fifty times longer step keeps the norm below 1e-12 and has an error of 0.44).

### 9. Connections

No finding in the text. It names what it takes ("the centred second difference of the wave equation lesson") and what the next lessons change ("The tunnelling lesson restores the units of an electron"; "the next lesson checks it against a closed form of another kind", which Q2 does with its packet). Navigation: Previous is the Kamchatka capstone (S1).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the verdict at phone width (S3 instance).
- **Evidence:** The dispersion table, six columns, 622 px in a 318 px column at 375 px: "scheme frequency, predicted" and "measured", the two columns the claim compares, are off-screen; its caption is cut too (G1).
- **Action (C):** Split it (wavenumber, kh, free and grid energy; then predicted and measured frequency) or drop the `k h` column into the text, recording the executed-output diff.
- **What stays:** Every number.
- **Priority:** desirable. **Status:** confirmed (measured at 375 px).

Balance: code 42 % of the desktop height, figures 5.2 %; the three figures each stand after a table and a drawing listing, so a reader scrolls about 1 300 px of code and table between the sentence that announces an example and its figure (items 5.1, 5.2; not counted again). The order on screen is the order of the argument.

**Reading pleasure:** Pleasant for a reader who likes a clean argument: the explanation is short, exact and well paced, and the Euler example ends with a memorable verdict. What hurts is the page around it: four experiment and three drawing listings make the worked examples read as code with tables between them.

**Keep:** the norm argument through "a complex number divided by its conjugate"; the Euler growth predicted from the spectrum and matched to six digits; the dispersion table that shows where the grid and the scheme part; "Unitary is not accurate" in Limits and the self-check built on it; exercise 3.

---

## Q2, Quantum tunnelling (`site/lessons/quantum/02-quantum-tunnelling/`)

- **Slot:** Q2, course lesson 2 of 8.
- **Archetype:** model or simulation (a closed form checked against an independent integration, and a time-dependent check).
- **Earlier revisions under the principles:** none (F89; F171 for two figures).
- **Central question (reader's statement):** How likely is an electron to cross a barrier higher than its energy, and how does that chance depend on its energy and on the barrier's width?
- **Answer (reader's statement):** The matching of plane waves and decaying exponentials gives a transmission that rises smoothly through the top of the barrier and falls as e^(-2κa) with the width, a factor ten per 0.318 nm here; an integration that does not know the formula, and a wave packet stepped in time, give the same numbers.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (P3).
- **Evidence:** Second paragraph (l. 53 to 57): "This lesson computes how likely an electron is to cross a barrier ... It does so in two independent ways, a closed formula and a numerical integration ..., and checks a third, time-dependent picture". The first paragraph (the ball, the microscope, alpha decay, the transistor) is excellent; the second names methods without the reason for having two.
- **Action (A):** Replace the list by the reason, which the page already states after the first claim: a closed form is believed when an integration that does not know it gives the same number, and a beam formula is believed for one electron when a packet gives it too.
- **What stays:** The first paragraph; the term "transmission coefficient".
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. Plain and lively: "A classical particle has no business there; the wave function does not vanish, it decays."; "so each extra length ln 10/2κ of barrier divides the transmission by ten. That is the sensitivity of the tunnelling microscope."

### 3. Physical intuition

No finding. The ball and the hill before the equation; after it the decay inside the barrier in words, the resonance above the top as cancelling reflections, the exponential sensitivity tied back to the microscope, and the self-check on mass.

### 4. Mathematics

No finding. The matching is stated rather than carried out ("four conditions for the four amplitudes ... gives the closed form"), which is acceptable: the lesson's point is that a program checks the formula, and the integration route, including how A and B are read off at the left edge, is shown in full. The thick-barrier limit is derived in one line.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_transmission` (45 lines), `draw_widths` (36), `draw_packet` (20), each between table and figure. Read first: `draw_widths` recomputes the thick-barrier law that `widths_run` already shows; nothing else is computed.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (P1).
- **Evidence:** `spectrum_run` (24 lines, 13 of them table), `convergence` (33, 20, with a `zip` comprehension that only builds rows; screenshot `Q2-desk-06`), `widths_run` (27, 11), `packet_run` (31, 14).
- **Action (B):** Exact selections of the computing lines.
- **What stays:** In `widths_run` the `kappa` and `law` lines (the only code of the thick-barrier law); in `packet_run` the `passed`, `back` and `drift` lines and both asserts; the asserts of the other two. `transmission`, `scattering` and `on_grid` stay whole: the closed form, the Runge-Kutta loop, and a transformation the result depends on, shown exactly where it is used.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.3**
- **Weakness:** Hidden transformation (the reference of a claim not on the page).
- **Evidence:** "The packet that passes should carry the transmission averaged over the packet's wavenumbers, which `barrier.packet_transmission` computes from the closed form." The averaging (a normal distribution of k with standard deviation 1/(2σ), `barrier.py` l. 132 to 153) is the reference of the packet claim and appears neither as code nor as an equation.
- **Action (B):** Show `packet_transmission` (its docstring states the distribution), or write the average as one display equation in the sentence before it.
- **What stays:** The claim, its numbers, `on_grid`.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figure not legible at phone width (S4 instance).
- **Evidence:** Figure 3, three stacked panels (`figsize=(6.4, 4.8)`, no `figure_style`): at 375 px the time labels, the "barrier" annotation and the axis labels are a few pixels high (`Q2-phone-14`). Figures 1 and 2 are in the current form and legible.
- **Action (D):** Redraw in the figure language, same values.
- **What stays:** Panels, times, shading, caption, alt text.
- **Priority:** desirable. **Status:** confirmed (observed at 375 px).

Figure 1 is a good figure: the classical step drawn beside the quantum curve makes the counterintuitive point at a glance.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Incomplete reason in an interpretation sentence.
- **Evidence:** After the packet claim: "the transmission at the mean energy alone, 0.1401, is a little lower, because the more energetic part of the packet passes more easily." The less energetic part passes correspondingly less easily; the average exceeds the value at the mean because T rises faster than linearly over the packet's spread (convexity of T(k), and ⟨E⟩ > E(k0) since E = k²).
- **Action (A):** State the reason (the gain on the energetic side outweighs the loss on the other, because T grows ever faster with the energy below the top). What has to be checked: the sign of the second derivative of T(E(k)) around k0 for 0.6 eV and the 1 eV, 0.5 nm barrier, from the closed form.
- **What stays:** The claim, 0.1416 and 0.1401.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Ends without a conclusion (P2).
- **Evidence:** Last prose before Limits: "Two computations that share no code beyond the potential, a time-dependent and a stationary one, agree on the same probability." A good synthesis of the checks; the microscope of the opening returns only in exercise 1.
- **Action (A):** One or two sentences after it that answer the opening: how likely the crossing is, and why the microscope sees single atoms (the factor ten per 0.318 nm).
- **What stays:** The claim and its sentence.
- **Priority:** optional. **Status:** unconfirmed.

The kinds of result are stated with unusual care: "Both computations rest on the same stationary equation; what the agreement checks is the closed form against an integration that does not know it." The convergence example reads R + T − 1 as a measure of the integration error, a good use of a check that is not built in.

### 8. Exercises

No finding. Three kinds, all on the central idea: the exponential sensitivity in the microscope's numbers, the resonances above the top located by a scan, and a barrier with no closed form, where only the integration and its convergence can answer.

### 9. Connections

No finding. It names the solver it takes ("the solver of the previous lesson", Q1 in both orders) and what the packet adds (a single particle instead of a beam). Limits say where the next step lies (tails of a Coulomb barrier). Previous and Next agree with the course.

### 10. The rendered page

No further finding. Code 42 % of the desktop height, figures 6.0 %. All four tables scroll sideways at 375 px (S3); the packet table (494 px) hides "probability reflected" and the relative gap the claim reads. The order on screen is the order of the argument.

**Reading pleasure:** The most inviting opening of the group and a satisfying build (formula, independent integration, its order, the thickness law, the packet), with a clear sense of why each check is there. Long listings between the examples slow it down.

**Keep:** the opening paragraph; "A classical particle has no business there"; Figure 1 with the classical step; the sentence on what the agreement of two computations checks; `on_grid` shown at the step that uses it; the self-check on the proton; exercises 1 and 3.

---

## Q3, The quantum harmonic oscillator (`site/lessons/quantum/03-the-quantum-harmonic-oscillator/`)

- **Slot:** Q3, course lesson 3 of 8.
- **Archetype:** model or simulation (eigenvalue method checked against an exact spectrum, with a predicted error).
- **Earlier revisions under the principles:** none (F89; F171 for both figures).
- **Central question (reader's statement):** Why does a bound particle in a quadratic well take only a ladder of energies, and can a grid reproduce that ladder well enough to be trusted where no exact answer exists?
- **Answer (reader's statement):** Only energies with a solution that vanishes far away are allowed, and for the oscillator they are (n + 1/2)ħω; the grid's matrix gives them with an error that is predicted, sign, order and coefficient, as −(h²/32)(2n² + 2n + 1), growing with n, and walls set too close raise the levels.

### 1. Introduction

No finding. A good contrast (the spring with any energy, the molecule that cannot), the zero-point vibration as a fact to be explained, and a second paragraph that gives the stake ("the test a numerical method has to pass before it is trusted with a potential that has no exact answer") and the lesson's distinctive step, the predicted coefficient. The "This lesson computes ..." sentence (P3) is short and carries that step; not a finding here.

### 2. Language

No finding. "higher states oscillate faster and need a finer grid" and "Squeezing a state raises its energy, and the higher levels, which reach further out, feel the walls first" are the kind of plain restatement the voice guide asks for.

### 3. Physical intuition

No finding. The zero-point energy is given its reason (a state at rest at the bottom would have a definite position and momentum), the nodes and the reach past the turning points are named and shown in Figure 1, and the walls example ends on the physical idea.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** A method the learner has not met, used for the central prediction (gap).
- **Evidence:** "The error of each level, predicted" (l. 116 to 122): "To first order, a small extra term shifts each level by its average in that level's state." and "⟨p⁴⟩_n = ¾(2n² + 2n + 1), which follows from writing p with the ladder operators." First-order perturbation theory and the ladder operators appear nowhere earlier in the course (prerequisites: the Schrödinger equation, the classical oscillator, eigenvalues, the order of a method), yet the lesson's distinctive result rests on the first, and exercise 2 uses it again.
- **Action (A):** Two sentences that motivate the first-order rule (the energy of a state is the average of H in it; a small extra term barely changes the state, so to first order it adds its own average), and mark ⟨p⁴⟩_n as quoted with a reference, or move its ladder-operator derivation into a short depth note.
- **What stays:** The equations, the prediction, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_levels` (45 lines), `draw_convergence` (31). Read first: `draw_levels` computes the turning points √(2E) only to end the dotted level lines, and scales the eigenfunctions by 0.4 for display; `draw_convergence` draws the predicted lines from `oscillator_shift`, already shown. No hidden calculation.
- **Action (B):** `source_link(..., figure=True)` under both figures.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (P1).
- **Evidence:** `levels_run` (29 lines, 15 of them table), `convergence` (32, 14, with a generator of column headers), `walls_run` (21, 10).
- **Action (B):** Exact selections of the computing lines.
- **What stays:** The asserts (one part in a thousand of the predicted error; the gap below 2e-3; orders within 0.05 of 2; the wall check), the `ratios` line. `eigenstates` (including its sign convention, which the comparison with the Hermite functions needs), `hermite_functions` and `oscillator_shift` stay whole.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding. Both figures are in the current form and legible at 375 px (`Q3-fig1-phone.png`); Figure 1 shows levels, nodes and the reach past the turning points in one picture, and the captions state conclusions.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Prose asserts more than the table shows.
- **Evidence:** After the first claim: "The table shows the error and its prediction side by side; they share their first three digits." For n = 5 the table gives −4.770e-03 against −4.766e-03, which share two. The claim label itself says "within one part in a thousand of itself", which holds (ratio 1.0009 in the convergence table).
- **Action (A):** Restore the claim's own scope in the sentence ("they agree to within one part in a thousand").
- **What stays:** The claim, the table, its numbers.
- **Priority:** necessary (a reader can see the contradiction in the table above). **Status:** unconfirmed (directly read in the rendered table; the independent check follows).

**Finding 7.2**
- **Weakness:** Ends without a conclusion (P2); a natural deliberate moment unused.
- **Evidence:** The walls example opens without a prediction ("The grid is kept fine and the walls are moved in") and the worked examples end on it. The opening's stake (a method that passes this test may be trusted elsewhere) returns only in Limits ("for most of them the refinement study is the only check").
- **Action (A):** Ask before the walls table whether the levels go up or down, and which level feels the walls first; close with a short paragraph that says the ladder test has been passed, with its predicted error, and what that buys for a potential without an exact answer.
- **What stays:** The table, the claim, Limits.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises

No finding. Three kinds, each extending the central idea: the square well (linking back to Q1's sine modes), a perturbation checked against first-order theory (with the shortfall correctly read as second order), and Richardson extrapolation, which uses the known order and coefficient.

### 9. Connections

No finding. It names what it takes ("the Schrödinger equation of the first lesson", "the matrix of the previous lessons", the Taylor expansion "from the wave equation lesson", "as the barrier of the previous lesson does") and the classical oscillator of the mechanics course, as the course introduction says.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Equation pair joined by `\qquad` scrolls at phone width.
- **Evidence:** The exact spectrum, `E_n = (n + ½)ħω, \qquad φ_n(x) ∝ H_n(x)e^{−x²/2}`, 350 px in 318 at 375 px. (The Taylor expansion, 329 px, and the prediction, 344 px, overflow slightly as single equations.)
- **Action (B):** `equation-pair`.
- **What stays:** Both formulas.
- **Priority:** optional. **Status:** confirmed (measured at 375 px).

Balance: code 39 % of the desktop height, figures 5.4 %, the shortest page of the group. All three tables scroll sideways at 375 px (S3).

**Reading pleasure:** The most satisfying lesson of the group to read: a clear test, a prediction with a coefficient, and a table where error and prediction stand side by side. The jump into perturbation theory (item 4) is the one place where a reader is left behind.

**Keep:** the molecule against the spring; the reason for the zero-point energy; the predicted error with its coefficient and the table that confirms it; "The dashed lines are the formula, not a fit."; the walls example's last sentence; exercise 3.

---

## Q4, Spin and Stern-Gerlach measurements (`site/lessons/quantum/04-spin-and-stern-gerlach/`)

- **Slot:** Q4, course lesson 4 of 8.
- **Archetype:** model or simulation (a modelled apparatus with sampled outcomes; the checks are statistical).
- **Earlier revisions under the principles:** none (F90; no F171 change).
- **Central question (reader's statement):** Why does a beam of silver atoms split into two spots instead of a band, and what does a measurement of spin give and do to the state?
- **Answer (reader's statement):** Spin one half measured along any direction gives only ±1, with the Born probability cos²(θ/2), and leaves the spin along the measured axis; a modelled magnet therefore paints two spots where classical moments paint a band, and an x measurement between two z measurements erases the first result. The sampled atoms check the code against the rule, not the rule against nature.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (P3), partly.
- **Evidence:** Second paragraph (l. 51 to 56): "This lesson writes spin as a state with two components, derives the probabilities ..., and builds a model of the magnet ...". The first paragraph is one of the best openings of the course (compass needles shaken in a box; "nothing landed between them"); the last sentence of the second, on the statistical kind of every check, is needed.
- **Action (A):** Cut the middle sentence, or turn it into the question the lesson answers (what an outcome is, and what a measurement does to the state); keep the sentence on the statistical checks.
- **What stays:** The first paragraph; the term "spin"; the evidence sentence.
- **Priority:** optional. **Status:** unconfirmed.

### 2. Language

No finding. Concrete and varied; "The mean outcome is the classical projection of a unit vector, cos θ. The single outcomes are not: each is +1 or −1, never anything in between."

### 3. Physical intuition

No finding. The magnet and the band before any state vector; the half angles explained by orthogonality of up and down; the mean against the single outcome, which the first claim and exercise 2 return to.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the lesson's central formula).
- **Evidence:** "A measurement along a direction": "For a spin prepared along a direction at the angle θ from n the rule gives p₊ = cos²(θ/2)". The step from P₊ = (1 + n·σ)/2 to cos²(θ/2) is two lines (for a spin up along z, p₊ = (1 + n_z)/2 = (1 + cos θ)/2) and is the result every example checks.
- **Action (A):** Show the two lines for the spin up along z and a direction n at angle θ, then state the general case.
- **What stays:** The equations and the claim of the angles example.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_screen` (33 lines), `draw_angles` (26). Read first: `draw_screen` bins the heights into a density histogram (a display choice, the axis says "atoms per unit height"); nothing the conclusion depends on.
- **Action (B):** `source_link(..., figure=True)` under both figures.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (P1), lighter here.
- **Evidence:** `screen_run` (46 lines, 14 of them table), `angles_run` (36, 15), `sequence_run` (41, 14). Unlike in Q1 to Q3, most of each function is physics: the two models of the atom in two lines (`quantum = start + np.where(up, -spot, spot)`, `classical = start - spot * np.cos(theta)`), the zero standard error at 0 and 180 degrees, the prediction of each magnet in a row from the angle to the previous one.
- **Action (B):** Exact selections ending before `experiment.table`.
- **What stays:** Everything above the table call, including the asserts with their tolerances and the comment on |cos θ| being uniform. `probability`, `measure`, `deflection` stay whole.
- **Priority:** optional. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Figures not legible at phone width (S4 instance).
- **Evidence:** Figure 1 (histogram, `figsize=(6.4, 3.8)`, legend `fontsize="small"`) and Figure 2 (error bars, `figsize=(6.4, 3.6)`): at 375 px tick labels and legends are a few pixels high (`Q4-phone-08`, `Q4-phone-10`). Both types were left out of the F171 rollout until the owner reviews an example.
- **Action (D):** Redraw both in the figure language once histograms and error bars are admitted, same values.
- **What stays:** Bins, series, error bars, captions, alt texts, status.
- **Priority:** desirable. **Status:** confirmed (observed at 375 px).

On desktop both figures answer their question at a glance (two spikes on the dotted deflection lines over a flat grey band, `Q4-fig1-desk.png`).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Claim text that misstates the table.
- **Evidence:** Claim of "Magnets in a row" (`index.qmd` l. 311 to 314): "half of the atoms that passed the first z magnet fail the last one". Of the 9 995 atoms that passed the first z magnet, only the 4 878 that also passed the x magnet reach the last one, and half of those fail it; the table gives the fractions per magnet reached.
- **Action (E):** Separately scoped, as a change to the text of a claim: it likely needs only "half of the atoms that reach the last magnet fail it". What has to be checked: the claim text against the `sequence` table and `sequence_run`.
- **What stays:** The table, its numbers, the scope.
- **Priority:** necessary. **Status:** unconfirmed (read directly from the rendered table; the independent check follows).

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** Kinds of result mixed: a simulation by construction read as a fact about nature.
- **Evidence:** Text under the same claim: "The spin does not keep a hidden record of its z value through the x measurement; the state after a measurement is the projection, and nothing else." The model draws every outcome from the Born rule and applies the projection (`measure`), so the run cannot show anything else; the angles example says so explicitly ("a check that the sampling code does what the Born rule says, not a test of the Born rule"), this one does not.
- **Action (A):** Restore the scope in the sentence: in quantum mechanics, and so in this model, the state after the measurement is the projection; the row shows what that predicts, which an experiment can test.
- **What stays:** The claim (with 7.1), the table, Limits "The outcomes are drawn from the Born rule."
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** Table column that does not say what it predicts.
- **Evidence:** The `screen` table's last column is headed only "predicted" (0.0 and 0.5) and stands after three measured columns; next to "fraction above the axis 0.5010" a reader can take 0.0 as the prediction for that column.
- **Action (B):** Name the column ("predicted fraction within half a deflection") and record the executed-output diff (the header only).
- **What stays:** Every value.
- **Priority:** desirable. **Status:** confirmed (rendered header).

The page is otherwise exemplary on the kind of evidence: the opening says every check is statistical, the claim of the first example begins "In the model", and Limits separate the sampling check from evidence about nature. P2 applies only lightly: the sequence example's last paragraph is close to a conclusion.

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** The counterintuitive point of the lesson has no exercise.
- **Evidence:** Exercise 1 is about the apparatus (the 1/v² scaling), exercise 2 about the mean outcome, exercise 3 about the number of atoms. Nothing asks the learner to predict what a measurement leaves behind (for example a middle magnet at 45 or 60 degrees instead of along x), which is what "Magnets in a row" shows and what Q5 builds on. The self-check covers telling states apart, a related point.
- **Action (E):** Consider replacing exercise 1 or 3 by a row with a tilted middle magnet: predict the fraction passing the last z magnet, then sample it.
- **What stays:** Exercise 2; the self-check.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (the change of object is not named).
- **Evidence:** Q1 to Q3 work with a wave function on a grid; Q4 starts with a state of two complex numbers and never says what carries over (a state, the Born rule behind |ψ|², eigenvalues and eigenvectors of a Hermitian matrix as in Q3) or why the grid is left. Q1 promised "Spin is the subject of a later lesson of the course"; Q4 does not pick it up. The course introduction says it ("The middle of the course leaves the grid for the smallest quantum systems"), the lesson does not.
- **Action (A):** One or two sentences at the start of "A state with two components" that name the change: no position, only an orientation, so the wave function becomes two amplitudes, and the measurement becomes the eigenvalue problem of a two-by-two matrix.
- **What stays:** The section and its equations.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 9.2**
- **Weakness:** Introduction sentence about this lesson that the lesson contradicts.
- **Evidence:** Course introduction, central questions: "What does a measurement do to a spin, and how do counted outcomes test the probabilities the theory predicts?" Q4: "The agreement is a check that the sampling code does what the Born rule says, not a test of the Born rule"; counted outcomes test the theory only in the measured lab (Q8).
- **Action (A, on the course introduction):** "... and how are counted outcomes compared with the probabilities the theory predicts?", or name the lab as the place of the test.
- **What stays:** The lesson.
- **Priority:** desirable. **Status:** unconfirmed.

A small generated mismatch, recorded here once: the prerequisite "Probability: the binomial count of independent trials, its mean and its standard deviation" is followed by the glossary definition of Probability, which speaks of the Gaussian and the t distribution and not of the binomial count (central glossary text; optional, class A, central).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Joined equations scroll at phone width.
- **Evidence:** The three Pauli matrices joined by `\quad`, 432 px in 318 at 375 px; the pair `p₊ = cos²(θ/2), \qquad ⟨n·σ⟩ = cos θ`, 370 px.
- **Action (B):** `equation-pair` for the second; for the matrices, stack them (one per line on a narrow screen).
- **What stays:** All formulas.
- **Priority:** optional. **Status:** confirmed (measured at 375 px).

Balance: code 38 % of the desktop height, figures 4.0 %. All three tables scroll sideways at 375 px (S3); the angles table (519 px) hides "difference in standard errors", the column the claim reads.

**Reading pleasure:** A real pleasure in its prose: a historical experiment told as a puzzle, a model that sets the quantum and the classical atom side by side on the same sampled atoms, and an honest statement of what sampling can show. The listings and the old small-print figures on a phone take some of it away.

**Keep:** the opening paragraph; "The single outcomes are not: each is +1 or −1, never anything in between"; the same atoms sent through the magnet as quantum spins and as classical moments; "not a test of the Born rule: the atoms were drawn from it"; the self-check on the prepared and the random beam; the Limits on precession and on the Born rule.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1 table caption cut at 375 px (central) | E (central) | desirable | — |
| Group | P1 table formatting and drawing code on the page (13 experiment, 9 drawing functions; no `source_link`) | B | desirable | — |
| Group | S4 old-form figures: Q1 fig-convergence, Q2 fig-packet (7.3 to 7.4 px), Q4 fig-screen, fig-angles (types outside F171) | D | desirable | — |
| Group | P2 no closing paragraph that answers the opening (all four) | A | desirable / optional | — |
| Q1 | 7.1 "which the last example explains": the dispersion example is the third, not the last | A | necessary | — |
| Q1 | 5.1/5.2 three drawing listings; table formatting in four experiment functions (keep `top`, asserts) | B | desirable | — |
| Q1 | 2.1 "starts at rest in shape" | A | desirable | — |
| Q1 | 10.1 dispersion table hides predicted/measured at 375 px | C | desirable | — |
| Q2 | 5.3 `packet_transmission`, the reference of the packet claim, not on the page | B | desirable | — |
| Q2 | 7.1 averaged T above T at the mean energy: reason incomplete (convexity) | A | desirable | yes: check the convexity of T(E(k)) at 0.6 eV |
| Q2 | 1.1 second paragraph a method list | A | desirable | — |
| Q2 | 6.1 three-panel packet figure illegible on a phone | D | desirable | — |
| Q3 | 7.1 "they share their first three digits": false for n = 5 (−4.770e-03 against −4.766e-03) | A | necessary | yes: prose against claim scope |
| Q3 | 4.1 first-order perturbation theory and ⟨p⁴⟩ used without motivation or prerequisite | A | desirable | — |
| Q3 | 5.1/5.2 drawing listings and table formatting | B | desirable | — |
| Q3 | 10.1 `\qquad` pair scrolls at 375 px | B | optional | — |
| Q4 | 7.1 claim "half of the atoms that passed the first z magnet fail the last one" misstates the table | E | necessary | yes: claim text against the `sequence` table |
| Q4 | 7.2 "The spin does not keep a hidden record" read from a run that draws from the Born rule | A | desirable | yes: scope of the sentence |
| Q4 | 4.1 p₊ = cos²(θ/2) not derived (two lines) | A | desirable | — |
| Q4 | 9.1 change from wave function to two-component state not named; 9.2 course introduction says counted outcomes "test" the probabilities | A | desirable | — |

Recurring patterns: table formatting and drawing code on the page (all
four); old-form figures where F171 did not reach (three lessons); no
closing paragraph (all four); "This lesson ..." method lists (three).
Scientific escalations: Q2 7.1, Q3 7.1, Q4 7.1, Q4 7.2.

---

# F160 assessment: Quantum physics, part 2 (Q5, Q6, Q7, Q8)

Draft records, 2026-12-09, against the rubric draft of 2026-12-09 (sections
0 and 0b govern). Read-only: nothing in the repository was changed.

**Reading order.** `site/curriculum.yaml` puts the four lessons in the order
Q5 (`05-quantum-entanglement`), Q6 (`06-open-quantum-systems`), Q7
(`08-atomic-spectroscopy`, measured-data lab), Q8
(`07-quantum-measurement-statistics`, measured-data lab). The front-matter
`order` is 5, 6, 8 (Q7), 7 (Q8), so the generated Previous/Next run
Q6 → Q8 → Q7 → AST1, the reverse of the curriculum for the two labs. The
records follow the curriculum order.

**How the pages were read.** The published pages
(`https://taspinar.github.io/physics-by-construction/lessons/quantum/...`,
built from `094f0c1`, as their "Run this experiment" boxes state) were
fetched with curl and read as rendered text (executed tables, claim labels,
captions, header, footer). Full-page screenshots were taken with Playwright
(Chromium) at 1280 px and 375 px and read in clipped parts (every figure at
desktop, Q7 Figure 2 and Q5/Q8 figures at phone width, the Q7 data card); a
probe measured page height, the height of code listings and figures, and
every display equation and table that scrolls sideways. Sources: each
`index.qmd`, the excerpted functions in `src/pbc/quantum/` (`bell.py`,
`open_systems.py`, `hydrogen.py`, `experiments/*.py`) and
`src/pbc/data/reference/` (`sdss_balmer.py`, `munich_bell.py`, read where a
figure or claim depends on them), the course introduction
`site/courses/quantum/index.qmd` (rendered), and Q4
(`04-spin-and-stern-gerlach`) as the predecessor of Q5. Scripts, HTML, text
and screenshots are in this scratchpad folder (`scripts/`, `html/`,
`text/`, `shots/`, `probe.json`).

**Measured page balance** (desktop 1280 px; code = height of all listings,
including the "Run this experiment" commands):

| Lesson | Page height (desktop / phone) | Code blocks / lines | Code share | Figures | Figure share | Sideways at 375 px |
|---|---|---|---|---|---|---|
| Q5 | 18 629 / 24 247 px | 20 / 281 | 40 % | 2 | 3.7 % | 3 equations (575, 392, 340 px), 3 tables (670, 573, 459 px) in a 318 px column |
| Q6 | 20 619 / 26 850 px | 21 / 328 | 42 % | 3 | 5.4 % | 3 equations (539, 360, 342 px), 3 tables (718, 609, 389 px) |
| Q7 | 33 640 / 44 813 px | 20 / 521 | 40 % | 4 | 4.8 % | 2 equations (385, 335 px), 7 tables (508 to 717 px) |
| Q8 | 34 007 / 48 160 px | 21 / 515 | 38 % | 3 | 3.8 % | 8 tables (389 to 804 px); the fit-two table also overflows at 1280 px (804 in 793 px) |

## Group and site findings

Recorded once here; a lesson record names only the instance that hurts
there.

**Known site findings, seen again (one line each):**

- S1. Previous/Next follow the front-matter `order` within the strand, not
  the curriculum: Q6 → Next "Quantum measurement statistics lab" (Q8); Q8
  "lesson 8 of 8" → Next "Atomic spectroscopy lab" (lesson 7 of 8); Q7
  "lesson 7 of 8" → Previous Q8, Next "The three-body problem". The header's
  "lesson N of M" follows the curriculum. Confirmed. (Class E, central.)
- S2. On a phone the opening paragraph starts 2 048 (Q5), 2 079 (Q6),
  2 287 (Q7) and 2 262 px (Q8) down, below the metadata. Confirmed.
- S3. Wide tables and listings scroll sideways at 375 px (instances in the
  table above; the listings are cut at the right edge in every lesson).
- S4. Older figure form: Q5 (`plt.subplots(figsize=(6.4, 3.8))`, not
  `figure_style`) and the data figures of Q7 and Q8 (`pbc.data.plotting`
  palette, fixed font sizes 5.5 to 8 pt) are a few pixels high on a phone
  (screenshots `clip-phone-figs.png`, `clip-Q7-phone-fig2.png`: Q7 Figure 2's
  eight panels are 299 px wide in all; their labels cannot be read). Q6 had
  F171 and reads well.
- S5. A measured-data lab's data card stands open in full before the first
  observation (Q7: about 2 500 px of card between the level check and
  Figure 1; Q8: the card before Figure 1). Confirmed.
- S6. Slot titles differ from the lesson titles ("Q7, Experimental: atomic
  spectroscopy" above "Atomic spectroscopy lab"; Q8 likewise). Confirmed.
  (Class E, curriculum.)

**Group findings (these four lessons):**

- G1. **Table formatting on the page** (the named pattern) in every lesson:
  experiment functions shown whole of which a third to a half is the
  `experiment.table(...)` call, row tuples and a caption the rendered table
  repeats (Q5 `correlations_run`, `chsh_run`; Q6 `ramsey_run`,
  `integrators_run`, `convergence_run`; Q7 `level_check`,
  `independence_table`; Q8 `the_run`, `counts_and_correlators`,
  `chsh_values`, `fit_the_model`, `settings_checks`, `no_signalling_checks`).
  No lesson uses `source_link(..., figure=True)`: all twelve drawing
  functions are on the page (Q7 alone: 288 lines of drawing code). Each
  lesson's item 5 names its instance and what must stay.
- G2. **Generated number ranges with equal ends.** An inline range whose two
  ends round to the same value reads as a slip: Q7 "halving the step divides
  every error by 4.00 to 4.00" and "In 5 of the 5 fits"; Q8 "by 4.4 to 4.4
  standard errors". Action (A or E, central if a helper renders ranges):
  write the single value when the ends agree (the claim and the numbers
  stay). Confirmed.
- G3. **The second paragraph of the opening is a roadmap** in Q5, Q6 and
  Q8 (as in Q4: "This lesson writes spin as a state ..., derives ..., and
  builds ..."). Q7 is the counter-example: it ends its opening on three
  questions. Each lesson's item 1 names its instance.
- G4. **The conclusion is missing or misplaced** in Q5, Q6 and Q8; Q7's
  "What the lab shows" is the model to follow.
- G5. **Parameter regions as separate listings** (observation, optional):
  Q5 and Q6 surface their module constants in four region listings each,
  every one framed by "Lines 1 to 52 are not shown ... Lines 55 to 427 are
  not shown" for one to six lines of code. The regions are useful; one
  region per section is not. Not a finding by itself.

---

## Q5, Quantum entanglement, Bell and CHSH (`site/lessons/quantum/05-quantum-entanglement/`)

- **Slot:** Q5, course lesson 5 of 8.
- **Archetype:** model or simulation.
- **Earlier revisions:** F90 (first version, 2026-10-28). None under the
  principles (F115, F116, F165 to F169, F175, F176, F171).
- **Central question (reader's statement):** Can the correlations of two
  spins measured far apart be explained by instructions the pair carried
  from the source?
- **Answer (reader's statement):** No: every local model keeps |S| ≤ 2
  (shown by the four-line CHSH argument and the sixteen strategies), while
  the singlet reaches 2√2; the sampled singlet gives 2.840 ± 0.014 and an
  explicit local model 1.993 ± 0.017, and the simulation shows only that the
  code computes the quantum prediction, not what nature does.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph, with a caveat ahead of the result
  (group G3).
- **Evidence:** Second paragraph: "This lesson computes the quantum
  correlations, samples pairs from them as an experiment would, computes S
  from the counts with its standard error, and compares it with both
  bounds; a local model is sampled the same way. In expectation it reaches
  the first bound and does not exceed it; its sampled value scatters around
  2 by its standard error and can land a little above it."
- **Action (A):** Keep "The answer is no" and the two bounds; replace the
  list by one sentence on what the learner will be able to check (that a
  combination of four correlations separates the two kinds of explanation);
  leave the remark on sampled values to "The CHSH value from sampled
  counts", where it is said again.
- **What stays:** The first paragraph (the gloves); the bounds 2 and 2√2;
  the definitions of local hidden-variable model and CHSH value.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. The prose is plain and precise: "Correlations by themselves are
not mysterious: a pair of gloves sent in two boxes is correlated too,
because each box already held its glove."

### 3. Physical intuition

No finding. The gloves give the picture of a local explanation before any
symbol, and "The bound of a local model" turns it into the four outcomes
fixed by λ before the inequality.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined equations that scroll on a phone.
- **Evidence:** p(a,b) and E(α,β) joined by `\qquad` ("Correlations, local
  models, and CHSH", "The state of two spins"): 575 px in a 318 px column at
  375 px, so E = −cos(α − β), the result the rest of the lesson uses, is
  off-screen.
- **Action (B):** Put the pair in an `equation-pair` div.
- **What stays:** Both equations.
- **Priority:** desirable. **Status:** confirmed (probe, 375 px).

**Finding 4.2**
- **Weakness:** Quoted results not marked as quoted.
- **Evidence:** "For the singlet p(a,b) = (1 − ab cos(α − β))/4" is given
  without a reason, and "No quantum state and no choice of measurements does
  better; 2√2 is Tsirelson's bound" without saying it is quoted. The CHSH
  bound itself is derived in full.
- **Action (A):** One clause each: the singlet is the same along every axis,
  so only the angle between the settings matters (choose α = 0); and
  "Tsirelson's bound, quoted here, not derived".
- **What stays:** The equations and the derivation of |S| ≤ 2.
- **Priority:** optional. **Status:** unconfirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_correlations` (44 lines) between the correlation table
  and Figure 1; `draw_family` (46 lines) between `family_run` and Figure 2
  (screenshots `Q5-desk-05`, `Q5-desk-09`). Read first: `draw_family` calls
  `family_prediction`, whose formula |3 cos θ − cos 3θ| the claim states;
  nothing else is computed.
- **Action (B):** `source_link(..., figure=True)` under both figures.
- **What stays:** Figures, captions, alt texts (after 6.1), the claim.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (group G1).
- **Evidence:** `correlations_run` (49 lines, 26 of row building and
  `experiment.table`), `chsh_run` (77 lines, about 45 of rows and two table
  calls).
- **Action (B):** Exact selections: in `correlations_run` the sampling loop
  and the two `assert` blocks; in `chsh_run` the two `chsh_counts`, the
  `chsh_value` loop and the three `assert` lines; the tables behind "Full
  function".
- **What stays:** The `assert` guards (the claims rest on them); the Code
  section (`joint_probabilities`, `correlation_error`, `local_outcomes`,
  `chsh`, `deterministic_strategies`), which is the physics and is well
  chosen; `family_run` (12 lines, all computation); the exercise solutions.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Alt text that contradicts its figure.
- **Evidence:** Figure 2's `fig-alt` (`index.qmd` l. 336): the singlet curve
  "rises to touch the upper line at the middle of the left half". The axis
  runs from 0 to 90 degrees; the maximum 2√2 is at θ = 45°, the middle of
  the axis, as the caption ("at an eighth of a turn") and the figure show
  (screenshot `Q5-desk-09`). The middle of the left half would be 22.5°.
- **Action (B):** "rises to touch the upper line at the middle of the axis".
- **What stays:** The rest of the alt text, the caption, the figure.
- **Priority:** necessary. **Status:** confirmed (figure observed).

**Finding 6.2**
- **Weakness:** Figures in the older form (site S4).
- **Evidence:** Both figures `plt.subplots(figsize=(6.4, 3.8))` and
  `(6.4, 4.0)`, no `figure_style`; at 375 px the legend and tick labels of
  Figure 1 are a few pixels high (`clip-phone-figs.png`).
- **Action (D):** Redraw with the figure language, same values.
- **What stays:** Series, error bars, the bound lines and their labels,
  captions, status.
- **Priority:** desirable. **Status:** confirmed (phone screenshot).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a detail; no conclusion (group G4).
- **Evidence:** The last prose before Limits: "The local model stays on its
  bound until the spread reaches a third of a half turn, where the setting
  b′ wraps past the opposite of a, and then falls." The opening question
  (can every correlation be explained by instructions from the source?) is
  answered in the Explanation and never returned to.
- **Action (A):** A closing paragraph: the singlet's correlations exceed
  what any set of instructions allows, by 60 standard errors in this
  sample, and the bound is checked on all sixteen strategies; what the
  simulation cannot show is the first item of Limits.
- **What stays:** The family claim and its numbers.
- **Priority:** desirable. **Status:** unconfirmed.

The kinds of result are kept apart well: the sampled values, the predicted
ones, and the bound "checked without sampling" are named as such.

### 8. Exercises

No finding. Noise and the visibility threshold (exercise 1), a product
state (exercise 2) and no-signalling from the counts (exercise 3) test the
central idea from three sides; exercise 1's threshold is reused by Q8.

### 9. Connections

**Finding 9.1**
- **Weakness:** Stale cross-reference (a wrong statement about the course).
- **Evidence:** Limits, "A simulation is not a Bell test" (`index.qmd`
  l. 361): "the measured-data lab of this course is planned to analyse
  Bell-test counts if a suitable, licensed dataset is approved." Q8, the
  Quantum measurement statistics lab, is published and analyses the Munich
  Bell test.
- **Action (A):** "The Quantum measurement statistics lab reads the counts
  of a real Bell test", by reference to the lesson.
- **What stays:** The rest of the limit.
- **Priority:** necessary. **Status:** confirmed.

What it takes from Q4 is named ("with the projectors of the spin lesson"),
and exercise 1 points to Q6 for the loss of coherence without forcing it.

### 10. The rendered page

No further finding. The order on screen is the order of the argument; code
is 40 % of the height (items 5.1, 5.2); at 375 px the CHSH summary table
(573 px) hides "|S| − 2 in standard errors", the column the claim reads
(site S3).

**Reading pleasure:** high in the opening and the Explanation: the gloves,
then a bound proved in four lines that a reader can hold in the head. It
drops in the Worked examples, where two drawing listings and two
table-building listings stand between the derivation and its figures, and
the page ends on a detail rather than on its answer.

**Keep:** the gloves opening; the four-line CHSH derivation and the
enumeration of the sixteen strategies; the local model that reaches its
bound; the remark that a sampled value can land above a bound it cannot
exceed in expectation; "A simulation is not a Bell test" (with 9.1); the
no-signalling self-check; exercise 1.

---

## Q6, Open quantum systems and decoherence (`site/lessons/quantum/06-open-quantum-systems/`)

- **Slot:** Q6, course lesson 6 of 8.
- **Archetype:** model or simulation.
- **Earlier revisions:** F90; F171 (figure language, all three figures).
  None under the voice and teaching principles.
- **Central question:** How does a qubit lose its coherence to its
  surroundings, and how is that loss computed without producing a state
  that is not a state?
- **Answer:** The Lindblad equation with decay and dephasing gives T1 = 1/γ
  and 1/T2 = γ/2 + γφ, and Ramsey fringes that fade inside e^(−t/T2); every
  integrator of the form identity plus powers of the generator keeps the
  trace, but only the exponential step keeps positivity at every step size,
  which the Bloch vector and the Choi matrix show.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph that gives the result (group G3).
- **Evidence:** Second paragraph: "This lesson describes it by a density
  matrix, writes the equation ..., and integrates that equation for a
  qubit. ... The examples check three integrators for both, and only one
  keeps them at every step size."
- **Action (A):** Keep the two properties every solution must keep and turn
  the last sentence into the question (does a solver that keeps the trace
  keep a valid state?), which the self-check answers.
- **What stays:** The first paragraph; the terms density matrix and
  Lindblad master equation.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

No finding. "Left alone is never quite alone." and the self-check's "The
probabilities can add up to one while one of them is negative" are the
register the voice guide asks for.

### 3. Physical intuition

**Finding 3.1 (SCIENTIFIC)**
- **Weakness:** A sentence that asserts more than the lesson shows, and
  that its own exercise qualifies.
- **Evidence:** "The density matrix" (`index.qmd` l. 115): "Entanglement
  with something unobserved is what decoherence is." Exercise 1 then obtains
  the same decay of the coherence from classical random phase kicks on
  qubits that each stay pure ("No single qubit decoheres: each one is
  pure."). A learner meets two pictures of decoherence and is told only
  that the first is what it "is".
- **Action (A):** Restore the scope: entanglement with an unobserved
  environment is one way a qubit's state becomes mixed; an ensemble
  averaged over unrecorded classical noise gives the same master equation,
  as exercise 1 shows. Check against a standard source on decoherence
  versus classical dephasing (e.g. Schlosshauer).
- **What stays:** Exercise 2 and its interpretation; exercise 1.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise the intuition is good: the Bloch ball as the set of valid states
("positive exactly when the vector lies in the unit ball") is the picture
the integrator examples then use.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (the step that gives T2).
- **Evidence:** "The Lindblad equation": "Working the products out entry by
  entry gives ρ_ee(t) = ..., ρ_eg(t) = ..., 1/T2 = γ/2 + γφ." Why decay
  costs the coherence γ/2 and why dephasing with L = √(γφ/2) σz costs γφ is
  the lesson's physical result (T2 ≤ 2T1, exercise 3) and is not shown.
- **Action (A):** Two lines for the coherence: σz ρ σz changes the sign of
  ρ_eg, so the dephasing term gives −γφ ρ_eg; the anticommutator of σ+σ−
  gives −(γ/2) ρ_eg.
- **What stays:** The displayed results and the sentence on T2 ≤ 2T1.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.2 (SCIENTIFIC)**
- **Weakness:** Statement of the Lindblad theorem wider than the theorem.
- **Evidence:** "For a memoryless environment the most general equation that
  keeps ρ a density matrix at all times is the Lindblad equation". The
  theorem (Gorini, Kossakowski, Sudarshan; Lindblad) characterises the
  generators of completely positive, trace-preserving semigroups; the
  lesson itself introduces complete positivity later as the stronger
  property.
- **Action (A):** "... that keeps ρ a density matrix, also when the qubit is
  part of a larger system (completely positive, the property defined
  below), ...". Check against the theorem's statement.
- **What stays:** The equation and its jump operators.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 4.3**
- **Weakness:** Joined equations that scroll on a phone.
- **Evidence:** ρ_ee(t), ρ_eg(t) and 1/T2 joined by `\qquad`: 539 px in
  318 px at 375 px; T2 is off-screen.
- **Action (B):** `equation-pair` (or three lines).
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (probe).

The trace argument ("the trace of a commutator and of each dissipator term
vanishes") and the reason the exponential step is positive are shown.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_ramsey` (42 lines), `draw_lengths` (35),
  `draw_convergence` (42), each between its table and its figure
  (screenshot `Q6-desk-08`). Read first: `draw_convergence` draws the
  reference slopes, which the claim says are "drawn for comparison, not
  fitted"; nothing else is computed.
- **Action (B):** `source_link(..., figure=True)` for all three.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (group G1).
- **Evidence:** `ramsey_run` (42 lines, 27 of table), `integrators_run`
  (58, about 25), `convergence_run` (39, about 20).
- **Action (B):** Exact selections: the evolution and the two `assert`s of
  `ramsey_run`; the loop with `drift`, `lowest`, `length`, `completely`,
  `error` and the four `assert`s of `integrators_run`; the loop, the
  `fitted_order` lines and the `assert`s of `convergence_run`.
- **What stays:** `generator`, `rk4_step`, `exponential_step`, `choi` and
  `exact_qubit` shown whole (the method, with the index comment of `choi`);
  every `assert`.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding. The three figures use the figure language (F171); Figure 2
says that the Runge-Kutta and exponential curves "coincide at this scale",
so the hidden third series is declared; Figure 3 states that the reference
lines are not fits.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** No conclusion; the physical question of the opening is not
  returned to (group G4).
- **Evidence:** The last prose before Limits: "The exact integrator is a
  luxury of a constant generator; with a time-dependent drive or
  environment it becomes one splitting method among others, with an order
  of its own." The opening asked how fast coherence is lost and why that
  limits a device; the page ends on a method's limit.
- **Action (A):** Two sentences before Limits: coherence fades with T2 = 8
  here, faster than the energy (T1 = 20), and a solver is trustworthy only
  if it keeps a valid state, which the trace alone does not check.
- **What stays:** The convergence claim and the remark on the exponential
  integrator.
- **Priority:** desirable. **Status:** unconfirmed.

The interpretation of the integrator table ("a check of the trace alone
would not have caught the failure") is excellent.

### 8. Exercises

No finding. Random phase kicks, half of a singlet, and the limit T2 = 2T1
test the physics of decoherence from three sides; the self-check tests the
numerical point.

### 9. Connections

No finding in the text: it uses "the Bloch vector of the spin lesson" and
"the singlet of the entanglement lesson" for what they are. Optional: where
the three integrators are introduced, name the mechanics lesson on
numerical integrators as the origin of "order", which the prerequisites
already ask for.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Wide table hides the verdict at phone width (site S3).
- **Evidence:** The integrators table, seven columns, is 718 px in a 318 px
  column at 375 px; the smallest eigenvalue of ρ and of the Choi matrix,
  which the claim reads, are off-screen.
- **Action (C):** Split it (trace and error; then the two eigenvalues and
  the Bloch length), recording the executed-output diff.
- **What stays:** Every value.
- **Priority:** desirable. **Status:** confirmed (probe).

Balance: code 42 % of the height, figures 5.4 % (items 5.1, 5.2).
Optional: the Limits heading "Markovian and at zero temperature" says
nothing about zero temperature in its text.

**Reading pleasure:** the opening and the Explanation are a pleasure (the
qubit "left alone"; the Bloch ball as the set of valid states), and the two
physical exercises are the most satisfying part of the page. The middle is
an integrator-validation report: three long listings and a seven-column
table between the reader and the decoherence the opening promised.

**Keep:** the opening paragraph; the Bloch-ball criterion for positivity;
the Choi matrix explained in one paragraph; the purity that falls and rises
again ("Decoherence is not only mixing"); the coarse-step row and "a check
of the trace alone would not have caught the failure"; the self-check;
exercises 1 and 2.

---

## Q7, Atomic spectroscopy lab (`site/lessons/quantum/08-atomic-spectroscopy/`)

- **Slot:** Q7 ("Experimental: atomic spectroscopy"), course lesson 7 of 8;
  `kind: measured-data lab` (the measured-lab rule applies).
- **Archetype:** measured-data investigation, with a model checked first.
- **Earlier revisions:** Q7 build (#442, 2026-11-13), the figure
  uncertainty fix (#500), F174 (compact header). None under the principles;
  no F171 (data figures).
- **Central question:** Does one constant describe the four Balmer lines of
  hydrogen in a galaxy's spectrum, as the level model with the reduced mass
  says, and how well does the spectrum know it once the galaxy's motion is
  taken out?
- **Answer:** Yes: with the redshift calibrated on nine forbidden lines the
  four lines agree on R = 10 968 065 ± 41 m⁻¹ (χ² 0.74 for 3), the proton's
  recoil is seen at 137 standard errors, and the 2.8 × 10⁻⁵ offset from R_H
  is two fifths fine structure (outside the model) and three fifths a
  velocity of about 5 km/s that the spectrum cannot tell from the atom.

### 1. Introduction

No finding. "It has not yet met an atom, and it has not yet asked whether a
computed energy level is one that nature uses" sets a real question, and
the paragraph ends on three questions, the last of which ("how can one tell
the motion from the atom?") is the lab's counterintuitive point. (Its first
sentence is wrong about the course; see 9.1.)

### 2. Language

No finding beyond group G2 ("4.00 to 4.00", "5 of the 5"). The prose is
lively and exact: "Any speed of the gas can be traded for a different
Rydberg constant."

### 3. Physical intuition

No finding. Why redshift hides the constant is said in words before the
calibration, and "What a line's width says" turns a width into gas motion
with the thermal estimate as a contrast.

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC)**
- **Weakness:** Sign of a statement (claim moved by wording).
- **Evidence:** After the level-check claim (`index.qmd` l. 256): "Since
  μ/m_e = 0.999456, the recoil of the proton lowers every level, and every
  Balmer wavenumber, by about five parts in ten thousand." With
  E_n = −(μ/m_e)/2n², a smaller μ makes every level less negative, i.e.
  raises it (less bound); the wavenumbers are indeed lowered.
- **Action (A):** "makes every level shallower (less bound), and lowers
  every Balmer wavenumber, by about five parts in ten thousand". Check the
  sign against the formula.
- **What stays:** The value 0.999456 and the claim.
- **Priority:** necessary. **Status:** unconfirmed.

The levels are quoted with an honest pointer ("the lab does not repeat that
derivation but checks the energies on a grid below") and a Go-deeper link;
the Balmer formula, the redshift ratio and the quadrature width are
derived.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, 288 lines.
- **Evidence:** `draw_spectrum` (56 lines), `draw_balmer_fits` (58),
  `draw_calibration` (79), `draw_rydberg_law` (95), each between its text
  and its figure (screenshots `Q7-desk-11`, `Q7-desk-17`). Read first:
  `draw_calibration` computes the single-z calibration
  (`rydberg(..., slope=False)`), whose numbers the claim and the
  sensitivity table give; `draw_rydberg_law` converts each line's R to a
  velocity offset, `(R_H / per - 1) * C_KMS`, the quantity of the table
  column "offset from R_H (km/s)", which the prose never defines.
- **Action (B):** `source_link(..., figure=True)` for all four; state the
  conversion once in the sentence before the Rydberg table (an offset of
  δR/R corresponds to c·δR/R, negative when R is above R_H).
- **What stays:** Figures, captions, provenance blocks, the tables.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (group G1).
- **Evidence:** `level_check` (48 lines: 14 of table, 13 of the returned
  summary dict), `independence_table` (37 lines, 4 of computation).
- **Action (B):** Exact selections: the two grids, `richardson` and the
  Balmer-term lines of `level_check`; the three computing lines of
  `independence_table`.
- **What stays:** `level`, `rydberg_hydrogen`, `radial_levels` ("It
  contains no formula of the levels"), `fit_group`, `calibrate` and
  `rydberg` (the scaling by max(1, χ²/dof) and the propagated calibration
  covariance are the error budget the conclusion rests on); the GRID region.
  Optional: in `rydberg`, the 12 lines that build the shifted
  `Calibration` could be a selection around the propagation lines.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Data figures illegible at phone width (site S4).
- **Evidence:** Figure 2's eight panels are 299 px wide in all at 375 px,
  with legend at 5.5 pt and ticks at 7 pt (`clip-Q7-phone-fig2.png`);
  Figures 3 and 4 use 6 to 6.5 pt legends.
- **Action (D):** Redraw at the figure-language sizes (or two rows of two
  panels on a phone), same values; record before and after.
- **What stays:** Data, model curves, residual panels, status, credits.
- **Priority:** desirable. **Status:** confirmed (phone screenshot).

**Finding 6.2 (SCIENTIFIC)**
- **Weakness:** Captions that state less, or other, than their figure.
- **Evidence:** Figure 4 caption: "each lies a few kilometres per second
  from the formula with the laboratory constant"; the table and the right
  panel show −8.1 to −9.3 km/s. Figure 2 caption: "the brightest lines
  leave residuals of many standard deviations"; of the four drawn lines
  only H α does (±10 σ); H β, the second brightest, stays within ±3 σ
  (reduced χ² 1.3).
- **Action (B):** "about nine kilometres per second" (from the computed
  offset); "the brightest line, H α, leaves residuals of many standard
  deviations".
- **What stays:** The rest of both captions, alt texts, figures.
- **Priority:** desirable. **Status:** unconfirmed.

Figure 3 (forbidden lines with residuals) and the left panel of Figure 4
do what the skill asks: measurement and model drawn apart, residuals below,
processing stated.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Observation after the processing (measured-lab rule;
  method before question).
- **Evidence:** The first look at the measurement, Figure 1 with "Under H γ
  and H δ the continuum dips", is at 14 591 px of 33 640 (43 % down) on
  desktop. Before it: the Assumptions, the Explanation, a Code section
  with `calibrate` (29 lines) and `rydberg` (44 lines) that fit lines the
  reader has not seen, the level check, and the open data card (S5).
- **Action (C):** Show Figure 1 with its one sentence in a short section
  before "Assumptions" (status calibrated, nothing fitted), and move
  `calibrate` and `rydberg` from "Code" to the worked examples where they
  are used ("Calibrating the redshift", "The Rydberg constant"); the
  lineage after that keeps its order.
- **What stays:** Every claim, table and figure; the level check before the
  fits.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC, observation)**
- **Weakness:** A hand-written factor without a source.
- **Evidence:** "A laboratory lamp would give lines a hundred times
  narrower." (after "What the widths say"), and again in exercise 2. The
  page computes thermal widths of 9 km/s (H) for 10⁴ K gas; the factor for
  a lamp depends on its temperature and on which width (observed 75 km/s or
  gas 44 km/s) is meant.
- **Action (E):** Check the factor against a stated lamp temperature, or
  scope it ("tens of times narrower").
- **What stays:** The width interpretation.
- **Priority:** optional. **Status:** unconfirmed.

The rest is the strongest result handling of the group: a test the hydrogen
lines pass that was not fitted to them, the honesty check on the residuals,
the sensitivity table labelled "not an uncertainty interval", and "What the
lab shows" as a real conclusion.

### 8. Exercises

No finding. "Weighing the proton" shows why a resolved recoil does not
weigh the proton (the offset is a twentieth of the difference); "Deuterium"
asks whether this spectrum could separate an isotope shift. Both test the
reduced mass and differ in kind. Optional observation: exercise 1's solution
types the result (`measured, error = 10968065.0, 41.0`) instead of reading
it from the analysis, so it would not follow a changed result (class E).

### 9. Connections

**Finding 9.1**
- **Weakness:** Wrong statement about the course (sequence not connected).
- **Evidence:** Opening: "The quantum course has solved the Schrödinger
  equation for a free packet, a barrier, and an oscillator. It has not yet
  met an atom". In the curriculum Q7 follows Q4 (a beam of silver atoms,
  "The atom is a two-level system for the magnet"), Q5 and Q6 ("an atom in
  a clock"); by the Previous link it follows Q8 (two rubidium atoms). The
  sentence is true only of Q1 to Q3, its one prerequisite.
- **Action (A):** "The course has stepped wave functions on a grid and
  measured spins of atoms, but it has not yet asked where an atom's levels
  come from, or whether a computed level is one that nature uses."
- **What stays:** The second and third sentences and the questions.
- **Priority:** necessary. **Status:** confirmed.

Observation: the course introduction ("Why the lessons come in this order")
names the Bell-test lab before this one, while its own lesson list, and the
curriculum, put Q7 before Q8.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A page twice the length of its neighbours, with the
  reading broken by listings and wide tables.
- **Evidence:** 33 640 px on desktop and 44 813 px on a phone; code 40 %
  of the height (13 346 px), figures 4.8 %; at 375 px seven tables scroll
  sideways, the lines table (717 px) hiding the gas sigma and reduced
  chi-square columns that "What the widths say" reads.
- **Action (C):** The actions of 5.1, 5.2 and 7.1 shorten it most; split
  the lines table (centre and error; widths and χ²), recording the
  executed-output diff.
- **What stays:** All values.
- **Priority:** desirable. **Status:** confirmed (probe).

**Reading pleasure:** the best story of the group: hydrogen in a galaxy, a
constant hidden by a velocity, and an offset chased down to what the
spectrum cannot say. It is hard to enjoy at this length: the spectrum
itself appears only after the analysis code, and four long drawing
listings interrupt the detective work.

**Keep:** the opening and its three questions; "Redshift, and why it hides
the Rydberg constant"; the grid check that "contains no formula of the
levels"; the calibration on forbidden lines as a test the hydrogen lines
pass, "not a fit"; "Are the errors honest?"; the sensitivity table with its
honest label; "What the spectrum cannot tell apart"; "What the lab shows";
the self-check; both exercises.

---

## Q8, Quantum measurement statistics lab (`site/lessons/quantum/07-quantum-measurement-statistics/`)

- **Slot:** Q8 ("Experimental: quantum measurement statistics"), course
  lesson 8 of 8; `kind: measured-data lab`.
- **Archetype:** measured-data investigation.
- **Earlier revisions:** Q8 build (#480, 2026-11-12), the dataset figure
  status rollout, F174. None under the principles.
- **Central question:** Does a real Bell test, read event by event, break
  the bound that the entanglement lesson derived, and what does that
  establish and not establish?
- **Answer:** Yes: the recorded counts reproduce the published S = 2.221 ±
  0.033 (6.7 standard errors above 2 under independent events) and survive
  every selection of the run; the simple noise model of Q5 is rejected and
  a basis offset of about 5° describes both states; detection and locality
  are closed by the design (quoted), while freedom of choice and the
  independence of the random bits remain assumptions no record can remove.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph (group G3).
- **Evidence:** Second paragraph: "The lesson does four things with the
  record. It computes ... It fits ... It checks ... And it says ...", about
  140 words, including the outcome of the fit ("finds that the simplest
  version does not describe them, and extends it by one parameter").
- **Action (A):** Keep the last sentence as the stake (a violation is a
  statement about a class of models under stated conditions); replace the
  list by the question the reader should carry (does the bound break in
  the counts, and what would make that conclusion fail?).
- **What stays:** The first paragraph, which is one of the best openings of
  the course ("No correlator, no S, no uncertainty: those are computed
  here").
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Claim labels set inside sentences.
- **Evidence:** "What the data do not close", Heralding: "it opens no
  detection loophole; but Observational (the selection of the record: only
  heralded attempts exist in it): the result is a statement about heralded
  pairs." Likewise under "The error model" ("Observational (read from the
  figure; a weak test): The running S shows no drift at the scale of its
  band, which is a weak test", the hedge said twice).
- **Action (B):** Make each labelled claim a sentence of its own after the
  sentence that leads to it; say "a weak test" once.
- **What stays:** The claims, their types and scopes.
- **Priority:** optional. **Status:** confirmed (rendered text).

Group G2 ("4.4 to 4.4 standard errors") applies here.

### 3. Physical intuition

No finding. "In plain words: two atoms in two buildings ..." and "There is
no clock in these data: an event happens when a heralding signal announces
an entangled pair" give the picture; "What a standard error says, and what
it does not" is the clearest statement of a significance in the site.

### 4. Mathematics

No finding. The sign patterns of Ψ⁻ and Ψ⁺ are derived from Q5's
correlation, the offset model and S = 2√2 V cos ε follow, and the fit is
explained by what its reduced chi-square means.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Table formatting on the page (group G1), the largest
  instance of the group.
- **Evidence:** `the_run` (34 lines), `counts_and_correlators` (37),
  `chsh_values` (62), `fit_the_model` (69, of which about 35 are two
  `experiment.table` calls), `settings_checks` (38), `no_signalling_checks`
  (39): about 280 lines, of which well over half build rows and tables.
- **Action (B):** Exact selections of the computing lines (`published`,
  the pauses and the stop day; `correlators` per state; the five `chsh` and
  `chsh_pooled` calls with `excluded_pairs`; the two `fit_visibility` calls
  with the `dof` asserts; `setting_balance` and `setting_pair_counts`;
  `no_signalling`), the tables behind "Full function".
- **What stays:** "The program" (`correlators`, `chsh`,
  `predicted_correlator`, `fit_visibility`), `load_run` with its pairing
  assert, `correlator_sizes` (all computation), the exercise solutions.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_run` (49), `draw_running_s` (58), `draw_correlators`
  (52). Read first: `draw_running_s` takes S and its error from
  `running_chsh` (`pbc.data.reference.munich_bell`, "from the 40th event
  on"), which the claim's scope states; `draw_correlators` evaluates the
  fitted model with `predicted_correlator`, shown in "The program".
- **Action (B):** `source_link(..., figure=True)` for all three.
- **What stays:** Figures, captions, provenance blocks.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding beyond site S4 (phone legibility; `clip-phone-figs.png`). On
desktop the three figures are exemplary for a measured lab: measurement
filled, model open and drawn apart, the ideal values a reference, the
stopping rule marked (screenshots `clip-Q8-fig2.png`, `clip-Q8-fig3.png`).

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Conclusion placed inside Limits (group G4).
- **Evidence:** The answer to the lesson's question, "In plain words: two
  atoms in two buildings were measured ...", and the claim before it stand
  in Limits, after "No interpretation is selected". The worked examples end
  on "The pairing ... only two attempts of the second laboratory, at the
  very end, have no partner."
- **Action (C):** Move the claim and the "In plain words" paragraph to the
  end of the worked examples, under a heading such as "What the lab shows"
  (as Q7 does); Limits keeps its items.
- **What stays:** The claim, its scope and its numbers; every limit.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** The phenomenon appears late (measured-lab rule).
- **Evidence:** The first count of agreements and disagreements, the table
  of the counts, is at about 13 100 px of 34 007 on desktop, after five
  assumptions, three explanation subsections, "The program" and the open
  data card (S5); Figure 1 before it shows only the accumulation of events.
- **Action (C):** A short first look before "Assumptions": for one setting
  pair of one state, the numbers of equal and unequal outcome bits as the
  pairs file gives them (status processed), with one sentence on what is
  visible without any model. The bit-to-angle mapping and the stopping rule
  keep their place.
- **What stays:** The lineage after it, every claim.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3 (SCIENTIFIC)**
- **Weakness:** A statement that attributes a requirement to the wrong
  source.
- **Evidence:** After the no-signalling claim: "Balanced settings and
  unmoved marginals are what the quantum prediction requires, and what the
  entanglement lesson argued no model of either kind can avoid." Unmoved
  marginals are predicted by quantum mechanics and by every local model;
  balanced settings are a property of the random-number design, not of
  either prediction, and Q5 argued only the marginals.
- **Action (A):** "Unmoved marginals are what quantum mechanics and every
  local model predict, as the entanglement lesson argued; balanced settings
  are what the design of the test requires."
- **What stays:** The two claims and their numbers.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Exercise whose answer is already on the page.
- **Evidence:** Exercise 3 asks for the events at which the running S of Ψ⁺
  lies below 2 and the event from which its band stays above 2; the claim
  after Figure 2 already states both ("dips once below 2, at its event 160,
  and its band clears 2 for good from its event 295 on").
- **Action (E):** Replace exercise 3 by one that uses the running value for
  the point the page makes (e.g. what S an optional-stopping rule "stop as
  soon as S − 2 exceeds three standard errors" would have reported), or
  drop it.
- **What stays:** Exercises 1 and 2; the claim after Figure 2.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 8.2 (SCIENTIFIC)**
- **Weakness:** Motive attributed to the paper without evidence.
- **Evidence:** Exercise 2 solution: "The run collected more than the first
  and fewer than the second, which is why the paper reports both states
  together." The page quotes the paper's stopping rule (5000 events per
  state, fixed in advance) but no statement of why it pools.
- **Action (A):** "so only the pooled value reaches five standard errors
  under this error model", unless the paper states the reason (check the
  PRL).
- **What stays:** The two event counts.
- **Priority:** desirable. **Status:** unconfirmed.

Exercise 1 (the threshold with the offset) tests the central model and
reuses Q5's exercise well.

### 9. Connections

No finding in the text: the opening takes over Q5's limit ("the program
that drew the outcomes knew both settings of every pair") and turns it into
this lab's question; Q5's correlator, bound, noise model and no-signalling
self-check are each named where they are used. Q5's stale sentence about
this lab is recorded under Q5, 9.1. Navigation: site S1.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The longest page of the group; wide tables hide verdict
  columns on a phone.
- **Evidence:** 34 007 px on desktop, 48 160 px on a phone; code 38 %
  (13 088 px), figures 3.8 %. At 375 px eight tables scroll; the fit-two
  table (804 px) hides the reduced chi-square and "the helper warns", the
  no-signalling table (743 px) the "difference in errors" column; the
  fit-two table overflows by 11 px even at 1280 px.
- **Action (C):** Split the fit-two and no-signalling tables (values;
  then the test columns), recording the executed-output diff; the actions
  of 5.1 and 5.2 remove most of the length.
- **What stays:** All values.
- **Priority:** desirable. **Status:** confirmed (probe).

**Reading pleasure:** intellectually the richest page of the group and
admirably honest about what one run can say; the first paragraph and "What
a standard error says" are a pleasure. It reads as a careful audit rather
than a book chapter: a roadmap at the start, six table-building listings in
the middle, claim labels inside sentences, and the answer kept for Limits.

**Keep:** the opening paragraph; "What a standard error says, and what it
does not"; reproducing the published values "to the last digit" with the
reason why; the selections (stopping rule, exclusions) each checked and
quantified; the rejected one-parameter model "is a result, not a failure"
and the two remarks on the fit; the separation of what the data show and
what is quoted from the paper; the self-check on which argument is
stronger; exercise 1.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Q5 | 6.1 Figure 2 alt text puts the maximum at "the middle of the left half" (it is at 45°, mid-axis) | B | necessary | no (a plain error, confirmed on the figure) |
| Q5 | 9.1 Limits says the Bell-test lab is "planned", but Q8 is published | A | necessary | |
| Q5 | 5.1/5.2 drawing and table code on the page (G1) | B | desirable | |
| Q5 | 7.1 no conclusion; 1.1 roadmap paragraph | A | desirable | |
| Q6 | 3.1 "Entanglement with something unobserved is what decoherence is", qualified by its own exercise 1 | A | desirable | yes: check decoherence vs classical dephasing |
| Q6 | 4.2 Lindblad equation called the most general that keeps ρ a density matrix (theorem is about complete positivity) | A | desirable | yes: check the theorem's statement |
| Q6 | 4.1 the step to 1/T2 = γ/2 + γφ left to trust | A | desirable | |
| Q6 | 5.1/5.2 drawing and table code (G1); 7.1 no conclusion; 10.1 integrators table hides its verdict on a phone | B / A / C | desirable | |
| Q7 | 4.1 "the recoil of the proton lowers every level" (it raises them; it lowers the wavenumbers) | A | necessary | yes: sign of a statement |
| Q7 | 9.1 "It has not yet met an atom" is wrong in both orders (Q4 silver atoms, Q8 rubidium atoms) | A | necessary | |
| Q7 | 7.1 first observation at 43 % of the page, analysis code before the data (measured-lab rule) | C | desirable | |
| Q7 | 5.1 288 lines of drawing code; 6.1 data figures illegible on a phone; 6.2 captions "a few km/s" (table: 8 to 9) and "the brightest lines" (only H α) | B / D / B | desirable | 6.2 yes: caption states less or other than the figure |
| Q8 | 7.3 balanced settings attributed to the quantum prediction | A | desirable | yes |
| Q8 | 8.2 "which is why the paper reports both states together" | A | desirable | yes: check the PRL |
| Q8 | 5.1/5.2 the largest table-formatting instance (about 280 lines) and three drawing listings | B | desirable | |
| Q8 | 7.1 conclusion inside Limits; 7.2 phenomenon late; 8.1 exercise 3 answered on the page | C / C / E | desirable | |
| Group | G2 ranges with equal ends ("4.00 to 4.00", "5 of the 5", "4.4 to 4.4") | A (E central if a helper) | desirable | |
| Site | S1 Previous/Next by front-matter order (Q6 → Q8 → Q7 → AST1) against the curriculum (Q6 → Q7 → Q8); S4 data and older figures illegible on a phone; S5 data card open before the first observation | E central / D / E central | necessary (S1, a wrong pager in two labs) / desirable | |

Recurring patterns for the owner: table formatting and drawing code on the
page in all four (G1); roadmap second paragraphs (G3) and missing or
misplaced conclusions (G4) in Q5, Q6, Q8, with Q7 as the model of both; the
two labs show their phenomenon late, partly through the open data card.
