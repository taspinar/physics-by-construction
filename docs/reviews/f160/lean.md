# F160 assessment: the Lean lessons (6 lessons), with the independent check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from
commit 094f0c1. No lesson was changed. Lean was not built. Not yet triaged
by the owner. Contents: (1) the compact triage summary, (2) the
independent check, (3) the reader's full records.

## 1. Compact triage summary

**Every claim of type formal-theorem states exactly its theorem** (16
claims compared with the hypotheses and conclusions of their Lean
theorems; table in the check). The overreach is in the prose, the doc
comments and a description around two of them.

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| L3 | The theorem states only that the modified energy is non-negative. The prose ("the motion stays inside an ellipse"), a doc comment, the description and two further sentences read it as a bound on the motion. The bound is true under the theorem's own hypotheses (the form is positive definite exactly when kΔt² < 4m), but it follows from positive definiteness, not from non-negativity: at kΔt² = 4m the energy is still non-negative and the motion grows without bound | wording too wide (one invalid inference) | prose, description, doc comments in the Lean file; no claim, statement, value or output. A new theorem for positive definiteness would be new content |
| L3 | A sign error in the self-check's solution ("positive" and "negative" swapped) | confirmed error | prose |
| L4 | The output shows 18.9637 m and 18.9638 m; the next sentence says they "agree to the digits shown" (both are 18.96375 to round-off) | confirmed error | prose (or more digits: an executed output) |
| L1 | A doc comment says the energy "never decreases", which no theorem states | wording too wide | a doc comment |
| L1 | Exercise 1's solution never says the statement becomes false at m = 0 and keeps a hypothesis that can be dropped | unclear | an exercise solution |
| L6 | Exercise 3: a rubric item is ambiguous, so "item three passes" can be read either way | unclear | prose |

**Connections with the physics lessons:** each proof is linked to its
physics lesson only through the header's "Related"; L2 and L3 present a
result as if only a run had shown it, though the physics lessons M7 and M5
derive it by hand; L1 says M1 compared its runs with an identity M1 never
states; L2 calls the energy theorem "not proved here" without pointing to
L6, which proves it.

**Plain errors and patterns:** displayed docstrings name the wrong
exercise (L2, L3); some cells only print a fixed sentence; the three gaps
the earlier diagnosis recorded in L4 are unchanged (the instance before
the statements, no goal shown, the setup link only at the end); L6 carries
the generated box "Replay this recorded agent run" over authored examples.

**Central:** there is no introduction page for the Lean lessons (the
header's "Introduction" goes to the Classical mechanics course page, which
names none of them); on a phone every Lean statement's hypotheses and
conclusion run off the right edge.

The share of code (27 to 43 %) is mostly the Lean proofs, which are the
subject of these lessons: a fact here, not a weight.

---

## 2. The independent check

# Independent scientific check of the Lean lessons L1 to L6

Second reader, read-only. Repository state: `main` at 094f0c1 (clean). Sources
read: `site/lessons/lean/0[1-6]-*/index.qmd`, every module under
`lean/PhysicsByConstruction/` the pages display, the experiment of L4
(`src/pbc/mechanics/experiments/lean_exercises_on_your_machine.py`), and the
reader's record `scratchpad/f160-r24/lean.md` (findings L1 5.2, L1 8.1, L3 3.1,
L3 8.1, L4 7.1, L6 8.1 and the triage table). Nothing was built, rendered or
run in Lean. Algebra was checked with exact rational arithmetic on 500 random
points and with short numerical runs (scripts `chk.py` and `num.py` in this
folder, run with `uv run --locked python`; sympy is not in the lock).

## Classification

| # | Finding | Class | Confidence |
|---|---|---|---|
| 1 | L3 3.1: non-negativity read as a bound on the motion | wording too wide (one sentence contains an invalid inference) | high |
| 2 | L3 8.1: sign of the cross term in the self-check | confirmed error | high |
| 3 | L4 7.1: "agree to the digits shown" beside 18.9637 / 18.9638 | confirmed error | high |
| 4 | L1 8.1: Exercise 1's solution (m = 0; `hE`) | unclear explanation | high (mathematics), medium (class) |
| 5 | L1 5.2: doc comment "never decreases ... when anything moves" | wording too wide | high |
| 6 | L6 8.1: Exercise 3, items three and four | unclear explanation | medium |

## 1. L3 3.1, the modified energy and the bound

**What the Lean states** (`lean/PhysicsByConstruction/Mechanics/SymplecticEuler.lean`):

- `modifiedEnergy m k dt x v = springEnergy m k x v - k*dt*x*v/2`
  (l. 26-27), with `springEnergy = m v²/2 + k x²/2` (EulerOscillator.lean l. 25-26).
- `symplectic_modified_energy_step` (l. 36-41): hypotheses `hm : 0 < m`,
  `hnewton`, `hv'`, `hx'`; conclusion: the modified energy after one step equals
  the one before. No hypothesis on `k` or `dt`.
- `symplectic_modified_energy_after_steps` (l. 54-59): same, for step `n`.
- `modified_energy_nonneg` (l. 72-74): hypotheses `hm : 0 < m`, `hk : 0 < k`,
  `hdt : k * dt ^ 2 < 4 * m`; conclusion `0 ≤ modifiedEnergy m k dt x v`.
  Nothing else. No theorem of the module gives a positive lower bound, a bound
  on `x` or `v`, or boundedness of a run.

**The algebra.** Ẽ = ½(m v² − kΔt x v + k x²), the quadratic form of
½·[[k, −kΔt/2], [−kΔt/2, m]] in (x, v). Its determinant is
¼·(mk − k²Δt²/4) = k(4m − kΔt²)/16 (times 4 for the unhalved matrix: the
discriminant of m v² − kΔt x v + k x² as a quadratic in v is
k²Δt² x² − 4mk x² = −k(4m − kΔt²) x²). Two completed squares (checked exactly):

- 2m Ẽ = (m v − ½kΔt x)² + ¼k(4m − kΔt²) x²  (the proof's `h1`, `h2`)
- 2k Ẽ = (k x − ½kΔt v)² + ¼k(4m − kΔt²) v²

With m > 0: positive definite ⇔ k > 0 and kΔt² < 4m, i.e. exactly the theorem's
hypotheses. Indefinite for kΔt² > 4m; at kΔt² = 4m it is the perfect square
(√m v − √k x)², semidefinite with null direction v = √(k/m) x. Under the
hypotheses, with Ẽ = Ẽ₀ conserved:

  x² ≤ 8 m Ẽ₀ / (k (4m − kΔt²)),  v² ≤ 8 Ẽ₀ / (4m − kΔt²)

(→ 2Ẽ₀/k and 2Ẽ₀/m as Δt → 0). A run of 20 000 steps (m = 0.5, k = 2,
ωΔt = 0.5, 1.0, 1.9) stays inside both bounds, and reaches them for 0.5 and 1.9.
So the bound on the motion is true under the hypotheses of the theorem, and the
proof's completed square contains it, but the theorem states only Ẽ ≥ 0.

**Why non-negativity alone bounds nothing.** At kΔt² = 4m (ωΔt = 2) Ẽ ≥ 0
still holds (the form is a square) but the step matrix has the double
eigenvalue −1 with a Jordan block: from (1, 0), after 100 steps the state is
(201, 400), linear growth. For ωΔt = 2.1 the growth is exponential (|λ| = 1.88)
while Ẽ is still conserved. The sentence "With a non-negative conserved
quantity of this shape, the motion stays inside an ellipse" is therefore false
as an inference; its conclusion holds only because the hypotheses also give
positive definiteness.

**What is affected (all outside the claim spans):**

- Prose, `03-.../index.qmd` l. 118-120: "The third statement is what turns a
  conserved number into a bound. With a non-negative conserved quantity of this
  shape, the motion stays inside an ellipse ..." (the inference above).
- Displayed doc comment, SymplecticEuler.lean l. 68-71: "has no negative value,
  so the conserved quantity bounds the motion: `x` and `v` cannot grow without
  limit."
- Module doc, SymplecticEuler.lean l. 13-15: "This is why the energy of
  symplectic Euler oscillates and does not grow". Conservation alone does not
  explain it: for kΔt² > 4m the modified energy is still conserved and the
  energy grows exponentially. (Not in the reader's finding; whether the page
  displays the module doc depends on `lean_evidence`, not checked.)
- Front-matter description l. 6: "with the step size under which it stays
  bounded" (the modified energy is constant; read as the motion, it is the
  stronger reading).
- Prose l. 256-257 (new, not in the reader's finding): "While the ratio
  kΔt²/4m is below one the minimum is positive, which is the theorem." The
  table shows a strictly positive minimum on the unit circle, which is positive
  definiteness; the theorem states only ≥ 0.
- Headings "For the bound" (l. 68) and "The bound." (l. 164) name the theorem a
  bound; acceptable if the prose says which bound.

The claim span (l. 113-116) states exactly the theorem: positive k, kΔt² < 4m,
"never negative". Positive mass is part of the scope's model. Correct.

**Smallest correction (not made).** Prose: "The third statement is a step
towards a bound. Its proof shows more than it states: 2mẼ is a square plus
¼k(4m − kΔt²)x², so for kΔt² < 4m the form is positive definite, and a
conserved positive-definite quantity keeps (x, v) inside an ellipse. The
theorem states only that Ẽ is not negative; that alone would not bound the
motion (at kΔt² = 4m it still holds, and the motion grows)." Doc comment: end
after "has no negative value", or add "(the proof shows the form is positive
definite, which is what bounds the motion; this theorem states the
non-negativity)". l. 256: "the minimum is positive; the theorem states the
weaker fact that it is never negative". Description: "with the step size under
which it is never negative". Module doc: add "for a step with kΔt² < 4m".
Alternative: a new theorem stating one of the two lower bounds, e.g.
`k*(4*m - k*dt^2)/(8*m) * x^2 ≤ modifiedEnergy m k dt x v`, with its own claim.

**Changes:** prose and description: no claim span, no value, no output.
Doc-comment or module-doc edit: a Lean file changes (comment only; statement
and proof unchanged; the displayed listing and, likely, the protected-path
level change). The new-theorem alternative changes Lean and adds a claim.

## 2. L3 8.1, sign of the cross term

Page convention (l. 94-96): Ẽ = E − ½kΔt x v, so the cross term is
−½kΔt x v, as the solution itself writes (l. 284). Moving away from the centre,
x and v have the same sign, x v > 0, and with k, Δt > 0 the cross term is
negative; returning, it is positive. A run (m = 0.5, k = 2, 16 steps per
period, from x = 1 at rest) confirms it: steps 4-6 and 12-14 (|x| growing)
have cross term −0.08 to −0.24; steps 1-3 and 9-11 (returning) +0.06 to +0.16.

Solution, l. 284-286: "it is positive when the particle moves away from the
centre and negative when it returns." Wrong sign. The rest is right: E = Ẽ +
½kΔt x v changes by the opposite of the cross term.

**Class:** confirmed error. **Affected:** self-check solution (prose).
**Correction:** swap "positive" and "negative". No claim span, Lean, value or
output changes. **Confidence:** high.

## 3. L4 7.1, "agree to the digits shown"

`both_sides()` (experiment l. 24-29), a = −9.81, v₀ = 20, t = 1.5. Exact value
of both sides: 30 − 11.03625 = 18.96375 m. In doubles, x − x₀ =
18.963749999999997 (prints 18.9637) and (v² − v₀²)/(2a) = 18.96375, whose
binary value is 18.96375 + 7/7036874417766400 (prints 18.9638). Reproduced
with the same expressions. The page then says (l. 151): "The two sides agree
to the digits shown." The last printed digits differ, so the sentence is
false for the first pair (the other pairs, 1.5000 s and −0.5000 kg m/s,
agree).

**Class:** confirmed error (prose contradicts the executed output beside it).
**Correction:** "The two sides agree to round-off: both are 18.96375 m, a value
halfway between two four-decimal numbers, and the two doubles fall on either
side of it." Prose only. The alternative (print the difference, or five
decimals) changes an executed output. **Confidence:** high (the rendered page
was not opened; the formatting is deterministic).

## 4. L1 8.1, Exercise 1

There is no Lean file for this exercise; it is a question on
`euler_energy_step` and `euler_energy_grows` (EulerOscillator.lean l. 35-40,
54-60), solution at `01-.../index.qmd` l. 541-553.

**m = 0.** In Mathlib `x / 0 = 0`, so `k / m * dt^2 = 0` and the factor is 1;
`springEnergy 0 k x v = k x²/2`. `hnewton` reads `0 * a = -k * x`, so x = 0 if
k ≠ 0, and `a` is free. The conclusion becomes k(x + Δt v)²/2 = k x²/2, i.e.
k(Δt v)²/2 = 0. Counterexample (checked exactly): m = 0, k = 1, x = 0, v = 1,
Δt = 1, any a: all hypotheses hold, left side ½, right side 0. So without `hm`
the statement is false (it is true only in degenerate cases such as k = 0).
The identity holds for every m ≠ 0, negative m included (checked exactly), so
the proof needs only m ≠ 0. The solution says the step "is not determined by
the law of motion" and "The proof divides by m; the statement needs the
hypothesis for that": true, but it does not say what the question asks, that
the statement becomes false.

**hE.** With `0 < m` and `0 ≤ k`, springEnergy ≥ 0 for every state, and the
factor is ≥ 1, so E ≤ E' with no hypothesis on the energy: `hE` can be dropped,
not "becomes `0 ≤ springEnergy m k x v`" (that hypothesis is always true, so
the stated variant is correct but redundant, and the question asks which can be
dropped). `hk` cannot be dropped (k < 0 gives a factor below one with a
possibly positive energy); weakening it to `0 ≤ k` is right; `hdt` is dropped,
right. The closing "the energy grows only if there is energy and something
moves" is loose in the way of item 5 ("something moves" stands for Δt ≠ 0).

**Class:** unclear explanation (no false sentence; an incomplete answer and a
redundant hypothesis kept). **Correction:** "Without it the statement is false:
with m = 0, Lean's k/0 = 0 makes the factor 1, `hnewton` forces x = 0, and the
conclusion reads k(Δt v)²/2 = 0, false for k, Δt, v ≠ 0. The proof needs only
m ≠ 0." and "`hdt` and `hE` can be dropped (with m > 0 and k ≥ 0 the energy is
never negative); `hk` becomes `0 ≤ k`." Exercise solution prose only; no claim,
Lean, value or output. **Confidence:** high on the mathematics, not compiled.

## 5. L1 5.2, `euler_energy_grows` doc comment

Doc comment (EulerOscillator.lean l. 51-53): "**The energy never decreases, and
grows when anything moves.** With a positive mass and spring constant, a step
of non-zero size multiplies a positive energy by a factor greater than one."
Theorem (l. 54-60): `hm`, `hk : 0 < k`, `hnewton`, `hx'`, `hv'`,
`hdt : dt ≠ 0`, `hE : 0 < springEnergy m k x v` ⇒ strict growth.

"Never decreases" (for every state and step, including E = 0 or Δt = 0) is
true in the model (factor ≥ 1, E ≥ 0) and follows in one line from
`euler_energy_step`, but no theorem states it, and this theorem's hypotheses
exclude exactly the cases where it differs from strict growth. "When anything
moves" is not `hE`: with m, k > 0, `hE` means (x, v) ≠ (0, 0), which includes a
displaced particle at rest (v = 0, x ≠ 0, E > 0, and the energy grows); and it
omits `hdt`. The second sentence is exact. The claim span (l. 217-221) is
exact.

**Class:** wording too wide (the heading states more than the theorem; nothing
false about the model). **Correction:** heading "**A step of non-zero size
makes a positive energy strictly greater.**" Doc comment of a displayed Lean
file: the comment changes, not the statement or proof; no claim span, value or
output. **Confidence:** high.

## 6. L6 8.1, Exercise 3

Rubric (`06-.../index.qmd` l. 433-436): item 3 "Each names a physical
assumption; together they can hold; none excludes the case the claim is
about." Item 4: "It is the claim in words, for every value the claim speaks of,
not a special case." The claim (l. 410-413): "for all velocities and any number
of axes".

Exercise 3's `hv : v₂ = 0` (l. 709). Solution (l. 719-724): "The fourth item
fails ... its hypotheses can hold, so items three and five would pass." The
statement is true (collision_energy with v₂ = 0, `kineticEnergy m₂ 0 = 0`;
checked by hand from the definitions). `hv` names a physical assumption (a
target at rest) and can hold with the others; it excludes every collision with
v₂ ≠ 0, which the claim covers. Whether that fails item 3 depends on reading
"the case the claim is about": the self-check (l. 650) uses it for `hs`, which
excludes every collision; under that reading `hv` (excluding some) passes
item 3 and fails item 4, as the solution says. Under the reading "any case the
claim covers", `hv` fails item 3 too. The rubric does not say which, and the
solution justifies "item three passes" only by "its hypotheses can hold", one
of the item's three parts.

**Class:** unclear explanation (an ambiguity of the rubric, not an error under
the reading the self-check uses). **Correction:** sharpen item 3 to "none
excludes every case the claim is about (a hypothesis that narrows the claim to
some cases is item four)", or in the solution: "`hv` names a physical
assumption and can hold, and leaves some collisions, so item three passes; it
narrows the claim to a special case, which item four catches." Prose only.
**Confidence:** medium (a matter of reading, not of mathematics).

## 7. Claim spans of type formal-theorem against their theorems

Hypotheses common to all: real arithmetic. "Exact" means the claim says what
the conclusion says under the hypotheses the claim or its scope names.

| Lesson, line | Claim (short) | Theorem | Hypotheses | Conclusion | Claim vs theorem |
|---|---|---|---|---|---|
| L1 183 | v² = v₀² + 2a(x − x₀) at every time | `velocity_sq_of_constant_acceleration` (Kinematics.lean 26) | `hx`, `hv` (the two formulas) | `v^2 = v₀^2 + 2*a*(x - x₀)` | exact |
| L1 188 | distance = mean velocity × time | `displacement_of_mean_velocity` (Kinematics.lean 38) | `hx`, `hv` | `x - x₀ = (v₀ + v)/2 * t` | exact |
| L1 208 | one Euler step multiplies E by 1 + (k/m)Δt² | `euler_energy_step` (EulerOscillator.lean 35) | `hm : 0<m`, `hnewton`, `hx'`, `hv'` | `E' = (1 + k/m*dt^2) * E` | exact (scope: positive mass, any step) |
| L1 217 | positive k, Δt ≠ 0, positive E ⇒ E strictly greater | `euler_energy_grows` (54) | `hm`, `hk : 0<k`, `hnewton`, `hx'`, `hv'`, `hdt : dt≠0`, `hE : 0<E` | `E < E'` | exact (doc comment wider, item 5) |
| L1 226 | after n steps E = (1 + kΔt²/m)ⁿ E₀ | `euler_energy_after_steps` (72) | `hm`, `hnewton n`, `hx n`, `hv n` for all n | `E n = (1 + k/m*dt^2)^n * E 0` | exact |
| L2 100 | positive masses: momentum conserved on every axis, all velocities, every direction | `collision_momentum` (Collision.lean 48) | `hm₁`, `hm₂ > 0`; any `v₁ v₂ n`, any axis `i`, any `Fintype ι` | component `i` of total momentum unchanged | exact (n need not be unit, as claimed) |
| L2 105 | change of momentum of 1 = − change of 2 | `collision_impulses` (62) | `hm₁`, `hm₂ > 0` | `m₁(v₁' − v₁)_i = −(m₂(v₂' − v₂)_i)` | exact (positive masses carried by "the same rule" from the preceding claim) |
| L3 103 | one step leaves Ẽ unchanged | `symplectic_modified_energy_step` (SymplecticEuler.lean 36) | `hm`, `hnewton`, `hv'`, `hx'` | `Ẽ(x', v') = Ẽ(x, v)` | exact |
| L3 108 | after any number of steps Ẽ = initial | `symplectic_modified_energy_after_steps` (54) | `hm`, `hnewton n`, `hv n`, `hx n` | `Ẽ(x n, v n) = Ẽ(x 0, v 0)` | exact |
| L3 113 | k > 0, kΔt² < 4m ⇒ Ẽ never negative | `modified_energy_nonneg` (72) | `hm`, `hk`, `hdt` | `0 ≤ Ẽ` | exact; surrounding prose, doc comment, description, l. 256 say more (item 1) |
| L5 118 | quadrupole loss ⇒ a' = −(64/5)G³m₁m₂(m₁+m₂)/(c⁵a³) | `shrink_rate_of_energy_loss` (Chirp.lean 56) | `hG`, `hc`, `hm₁`, `hm₂`, `ha0 : 0 < a t`, `HasDerivAt a a' t`, `hloss` | `a' = −(64/5)G³m₁m₂(m₁+m₂)/(c⁵ a t³)` | exact (at the instant t) |
| L5 124 | with Kepler, (ω')³ = (96/5)³(G𝓜/c³)⁵ω¹¹ | `chirp_rate_cubed` (89) | `hG`, `hc`, `hm₁`, `hm₂`, `hMc5`, `ha0`, derivatives of ω and a at t, `hK` for all s, `hshrink` | `ω'^3 = (96/5)^3 (G Mc/c^3)^5 ω t^11` | exact; the shrink rate enters as hypothesis `hshrink`, named by "the same model" |
| L5 130 | two positive chirp masses with the same ω, ω' are equal | `chirp_mass_unique` (155) | `hG`, `hc`, `Mc₁, Mc₂ > 0`, `ω ≠ 0`, the law for both | `Mc₁ = Mc₂` | exact ("determine" = uniqueness, as the claim's second clause says) |
| L5 135 | where (ω')³ = Kω¹¹ near t, 3ω/(8ω') falls at rate one at t | `coalescence_countdown` (179) | `HasDerivAt w (w1 t) t`, `HasDerivAt w1 w2 t`, law eventually near t, `0 < w1 t` | `HasDerivAt (3w/(8w1)) (−1) t` | exact (scope names rising frequency, differentiable rate) |
| L6 397 | positive masses, any n: ΔKE = 2m₁m₂/(m₁+m₂)·s²·(n·n − 1) | `collision_energy_change` (CollisionEnergy.lean 59) | `hm₁`, `hm₂` | that identity, s = (v₁ − v₂)·n | exact (identity re-derived by hand) |
| L6 410 | positive masses, unit n: KE conserved, all velocities, any axes | `collision_energy` (85) | `hm₁`, `hm₂`, `hn : dot n n = 1` | KE after = KE before | exact |

L4 has no claim span. Only L3 113 has surrounding text that overreaches; L1 217
has a displayed doc comment that overreaches; every claim span itself states
exactly its theorem. The reader's statement ("only L3 3.1 and L1 5.2
mismatch") is right with that precision: the mismatches are in the prose and
doc comments next to those claims, not in the claim spans. Hand checks of the
algebra of the conclusions (Euler factor, symplectic invariance for any m ≠ 0,
collision energy change, shrink rate, chirp cube, countdown derivative) all
agree.

## What could not be verified without building Lean

- That each module compiles as written (e.g. the argument order of
  `nonneg_of_mul_nonneg_right h3 hm`, the `nlinarith` steps); taken from CI.
- That the weakened statements of item 4 (`m ≠ 0` instead of `0 < m`; no `hdt`
  and no `hE` with `0 ≤ k`) compile with the existing tactics; argued only on
  paper (the counterexample at m = 0 is exact and needs no Lean).
- That the page displays the module doc of SymplecticEuler (only the anchored
  regions were confirmed in the source), and the rendered output of L4 (the
  printed values were reproduced in Python with the same expressions).
- A Lean statement of positive definiteness (the proposed lower bound) is
  proved here only algebraically.

---

## 3. The reader's records

# F160 assessment: Lean (L1 and the five Lean lessons without a slot)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern; section 5 says how the Lean lessons are read).
Read-only: nothing in the repository was changed.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/lean/<directory>/`
(built from commit `094f0c1`) were fetched as HTML and read as rendered text
(executed tables and printed outputs, claim labels, captions, the generated
header, evidence box and last section). Full-page screenshots were taken with
Playwright (Chromium) at 1280 px and 375 px and read in clipped parts (Lean
listings, the figures, the phone layout of listings); a probe measured page
height, the height of all listings and figures, and every display equation or
table wider than the column at 375 px. Sources: each `index.qmd`; the Lean
modules `lean/PhysicsByConstruction/Mechanics/{Kinematics, EulerOscillator,
Collision, SymplecticEuler, Chirp, CollisionEnergy}.lean`, the exercise pairs
`lean/Exercises/*.lean` and `lean/PhysicsByConstruction/Exercises/*.lean`
(read, not built); the experiment modules in
`src/pbc/mechanics/experiments/`. Partner physics lessons read as rendered
text and in source where needed: M1 (kinematics), M4 (harmonic oscillator),
M5 (numerical integrators), M7 (momentum and collisions), M16
(gravitational-wave strain lab), SA2 (verifying scientific code) and SA7 (a
counterexample hunter); the Classical mechanics course page and the atlas
(`/path/`).

**Placement.** All six lessons have `strand: lean`, `course: mechanics`, and
the front-matter orders 1 to 6; only L1 has a slot (`L1` in
`site/curriculum.yaml`, homed in the strand `lean`). The atlas lists the six
under "Beyond the curriculum: proofs in Lean" in that order, which is the
reading order used here. Below they are called L1 to L6 by their order.

**Measured page balance** (desktop 1280 px / phone 375 px; code = height of
all listings, Lean and Python together; in these lessons the Lean listings
are the subject, so a high share is not by itself a weight):

| Lesson | Height desk / phone | Listings / lines | Code share (desk) | Figures | Figure share | Wider than the column at 375 px |
|---|---|---|---|---|---|---|
| L1 | 19 329 / 28 850 px | 22 / 172 | 27 % | 2 | 2.6 % | two display equations (468 and 567 px in 318) |
| L2 | 11 128 / 15 694 px | 15 / 127 | 33 % | 1 | 3.0 % | the rule equation (636 px); two tables (377, 391 px) |
| L3 | 11 619 / 16 036 px | 19 / 143 | 36 % | 1 | 2.8 % | none |
| L4 | 8 564 / 12 273 px | 14 / 70 | 31 % | 1 | 3.6 % | none |
| L5 | 14 338 / 19 543 px | 18 / 238 | 43 % | 1 | 2.3 % | none |
| L6 | 24 943 / 40 883 px | 26 / 235 | 28 % | 1 | 1.3 % | the rule equation (413 px); two tables (397, 385 px) |

(Every listing, Lean included, also scrolls sideways at 375 px; see G3.)

**Earlier revisions under the principles** (rubric 0b.10): L1 had F176 (the
code-selection pilot; its plan kept every `lean_excerpt` and every experiment
function exact and whole, made `draw_theorem_pipeline` a Figure source link and
`draw_proved_energy_growth` an exact selection); its `fig-proved-energy-growth`
was tried and left out by F171 (it failed the line-contrast gate). L2, L3, L5:
F171 listed their figures as "already good: unchanged"; no text revision. L4:
used as a calibration example in F168 (`docs/teaching-calibration.md`, "Formal
proof"), diagnosed and not revised. L6: written by F22 (#612) under the
teaching skill. None of L2 to L5 has a revision under F115/F116 or ADR 023.

---

## Group and site findings

Recorded once; each lesson record names only its concrete instance.

**Known site findings, seen again (one line each).**

- **G1.** The header says "Course: Classical mechanics, lesson 50 of 56" (L1;
  51 to 55 for the others), a count of every lesson whose front matter names
  the course; the Previous/Next row follows the strand order (L1's Previous is
  "Particles in a box", outside the strand and the course).
- **G2.** On a phone the opening paragraph starts far down, below the title,
  metadata and completion boxes (on L1 the heading "Assumptions" is at 3 042 px on a phone, the opening just above it; the others alike).
- **G3.** Wide tables and listings scroll sideways at 375 px. For the Lean
  lessons this hurts more than elsewhere: in every Lean listing on a phone the
  hypotheses and the conclusion after the colon run off the right edge (L1,
  `velocity_sq_of_constant_acceleration`: "v ^ 2 = v₀ ^ 2 + 2 * a * (x" is cut,
  screenshot `L1-phone-09`), so the statement the lesson is about is never
  visible whole. Even at 1280 px a Python line over about 80 characters is cut
  (L1 `energy_factor`, the `rows` line; L1 `draw_proved_energy_growth` lines
  146 and 147, the line that computes the theorem's energy; L5
  `draw_countdown`). Action (E, central): a soft-wrapping display for Lean
  listings on narrow screens (Lean's layout is not changed by a visual wrap),
  decided in the shared code-display template. Priority: desirable. Status:
  confirmed (screenshots).
- **G4.** Older figures predate the current figure style: L1 Figure 2 (left
  out by F171, white dashes inside coloured lines) and L4 Figure 1 (the same
  white-dash form, `figsize=(6.4, 3.4)`, hex colours).

**Group findings.**

**G5. No introduction for the Lean sequence.**
- **Weakness:** Sequence without an introduction page; the header's
  "Introduction" leads to a course page that does not name the lessons.
- **Evidence:** All six headers link "Introduction: Classical mechanics". That
  page (`/courses/mechanics/`) names none of the six in its prose or its
  lesson list; L3 appears only as a prerequisite of a mechanics lesson ("What
  symplectic Euler conserves, in the Lean proofs"). The only introduction of
  the sequence is the atlas row's one sentence, "Lessons that take a result of a
  course and prove it in Lean, checked by the machine." L5 proves results of a
  measured-data lab and L6 is as much an agent lesson as a mechanics one.
- **Action (E, central):** decide whether the Lean strand gets an introduction
  page (the question it asks: what a proof adds to a run; its order; that L4
  is the exercise lesson; that L6 needs SA2 and SA7), or whether the mechanics
  introduction gets a paragraph on it.
- **What stays:** The lessons, the atlas row.
- **Priority:** desirable. **Status:** confirmed (rendered course page and atlas).

**G6. The physics lessons point to the proofs only through the header.**
- **Weakness:** Connection in one direction only (sequence not connected).
- **Evidence:** M1, M4, M5, M7 and M16 list the Lean lesson under "Related"
  in the header; in the text, M4 says "a later lesson in the formal proofs
  strand proves the identity" (introduction, and the docstring of
  `euler_energy_growth`) without naming or linking it; M16 says "The closed
  form follows from a chain of algebra, and a chain of algebra can hide a
  slip" (before its numerical inspiral) without pointing to L5, which proves
  that chain; M5 and M7 say nothing in the text.
- **Action (A):** one clause with a link where the physics lesson states the
  result that the Lean lesson proves (M4's introduction sentence; M16 after
  "can hide a slip"; M7 after "Any j conserves the momentum"; M5 after the
  modified energies). These sentences live in other groups' lessons: the
  readers of those groups decide; recorded here so that the link is judged in
  both directions.
- **What stays:** The physics lessons' derivations and claims.
- **Priority:** desirable. **Status:** confirmed (rendered text).

**G7. The opening frames the result as one only a run showed, where the
physics lesson already derived it by hand.**
- **Weakness:** Terminology or account of the neighbour that does not match it;
  what the proof adds is not said.
- **Evidence:** L2 opens "The momentum lesson ran collisions and found that the
  total momentum of the pair was the same before and after, to round-off. ...
  a run cannot cover them all", while M7 derives it in one line ("Any $j$
  conserves the momentum; the equal and opposite impulses are the third law").
  L3 opens "A run shows the bounded energy of symplectic Euler ... and it does
  not say why. The reason is a quantity ...", while M5 states and derives the
  same modified energy exactly ("The modified energies", $\tilde E_{\mathrm{SE}}$,
  checked to round-off). L1 does it right: "The harmonic oscillator lesson
  expanded the squares by hand. The theorem says what that expansion gives."
- **Action (A):** in L2 and L3, say that the physics lesson derived the result
  by hand, and what the Lean lesson adds (a machine-checked derivation for
  every value, the hypotheses written out; in L3 also the bound and the
  induction). Instances recorded under L2 1.1 and L3 9.1.
- **What stays:** The questions of the openings, the theorems, the claims.
- **Priority:** desirable. **Status:** confirmed (both texts read).

**G8. Code cells that compute nothing, and docstrings with the wrong
exercise number.**
- **Weakness:** Block without a purpose; displayed text that contradicts the
  page.
- **Evidence:** Cells that print a fixed sentence or a trivial value: L2
  `total_mass` ("the rule divides by m1 + m2 = 4.0 kg"), L3 `fewest_steps`
  ("pi = 3.1416: the number of steps per period must exceed it"), L5
  `exponent_of_the_rate` (prints a sentence and computes nothing). Docstrings
  shown on the page name other exercises than the one they stand under: L2
  `two_rules` "Exercise 1" (it is in Worked examples), `total_mass` "Exercise
  2" (under Exercise 1), `centre_of_mass_velocity` "Exercise 3" (under Exercise
  2); L3 `explicit_euler` "Exercise 1" and `positive_or_not` "Exercise 2" (both
  in Worked examples), `the_value_of_c` "Exercise 3" (under Exercise 1),
  `fewest_steps` "Exercise 4" (under Exercise 2).
- **Action (B):** remove the cells that compute nothing (the solution's prose
  already gives the answer); correct the docstrings to what each function is
  for (a docstring edit, Level 2).
- **What stays:** The exercises, their solutions, every printed number that is
  computed.
- **Priority:** desirable (the docstrings: necessary as a plain error, they
  contradict the page). **Status:** confirmed (rendered listings and
  `src/pbc/mechanics/experiments/*` lines 89, 117, 123; 83, 100, 128, 141).

**G9. Table formatting on the page.**
- **Weakness:** Table formatting on the page (rubric 0b.3).
- **Evidence:** Experiment functions shown whole, of which about half is the
  `experiment.table(...)` call with rows, formats and a caption string the
  rendered table repeats below: L1 `exact_residual` (22 lines, 15 of the
  table), `euler_residual`, `energy_factor`, `symplectic_ratios`; L2
  `random_collisions`, `two_rules`; L3 `three_periods`, `positive_or_not`; L5
  `identities`. F176 kept L1's whole on purpose ("the checks against the
  theorems ... Exact, unchanged").
- **Action (B):** exact selections of the computing lines (for example in L1
  `energy_factor`: `simulate`, `energy`, `factor`, `proved`, `relative`), the
  table call behind the "Full function" link. For L1 this reverses an F176
  decision: the owner's call.
- **What stays:** The computing lines and every guard; the tables and their
  numbers.
- **Priority:** desirable. **Status:** unconfirmed (a judgement of weight).

**G10. Drawing functions shown whole.**
- **Weakness:** Drawing code on the page.
- **Evidence:** L2 `draw_momentum_residual` (7 lines; its one transformation,
  `np.maximum(change, 1e-18)`, is stated after the figure: "Points at the
  bottom edge are collisions whose change was exactly zero"), L3
  `draw_modified_energy` (11 lines), L4 `draw_two_sides` (20 lines; F168:
  "a Source link would lose no calculation"), L5 `draw_countdown` (9 lines).
  None computes anything that the prose does not state.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts; the sentence on the clamped zeros in L2.
- **Priority:** desirable. **Status:** confirmed (functions read).

**G11. A stock roadmap sentence.**
- **Weakness:** Roadmap paragraph; repeated stock sentence.
- **Evidence:** L1 introduction: "For each, the lesson says what the theorem
  assumes, how it connects to the number the simulation printed, and what it
  leaves unproved." L2 introduction: "The lesson says what the theorem is
  about, how it connects to the numbers the simulation printed, and what it
  leaves unproved."
- **Action (A):** cut it in both, or replace it by what the reader will be able
  to judge.
- **What stays:** The rest of the openings.
- **Priority:** optional. **Status:** confirmed.

**Pointers that are not findings.** The assumptions "Real numbers, not
floating-point numbers" and the limits "The Python code. Nothing here is a
statement about `pbc.mechanics`" recur in L1, L2, L3, L5 (and L6): each names a
real condition, the lessons are read alone, and they stay. The evidence box
"Compiled with ..." is generated and reads well. L4's note under every stub
("The stub ... contains `sorry`: it states the exercise and proves nothing.
You complete it on your machine; the site does not run Lean for you.") is
generated by `lean_stub` and stands three times; a central shortening is
optional.

**What was checked against the Lean source.** For every claim label "Formal
theorem (...)" the hypotheses in its scope and the words of its statement
were compared with the theorem in the module, and every displayed listing with
its anchor region (they match; the site check enforces that). Mismatches
between prose and formal statement found: L3 (the bound, 3.1), L1 (a docstring,
5.2). The other labels state what the theorems prove.

---

## L1, Proving what the simulation showed (`site/lessons/lean/01-proving-what-the-simulation-showed/`)

- **Slot:** L1 (strand `lean`), order 1; header "Classical mechanics, lesson 50 of 56".
- **Archetype:** formal proof, read beside M1 (kinematics) and M4 (harmonic oscillator).
- **Earlier revisions:** F176 (code display); F171 left its Figure 2 out. Used as the formal-proof example of the authoring guide's archetype table.
- **Central question (reader's statement):** How do we know that a statement about a simulation holds for every time step, and not only for the ones we ran?
- **Answer (reader's statement):** By proving it about the model: Lean checks that the speed-distance identity of constant acceleration and the energy factor $1 + (k/m)\Delta t^2$ of explicit Euler (with its strict growth and its $n$-step power) follow from hypotheses that are written out; the runs then only show that the program is a step of that model, and a model the simulation does not satisfy (the Euler fall) gives a residual that is exactly the method's error.

### 1. Introduction

No finding beyond G11. The first paragraph is one of the best openings of the
site: "How do we know that a statement about a simulation is true for every
time step and not only for the ones we tried?", then "A table of ratios is
evidence. It is not a proof, and it cannot be". The second says what Lean is in
three short clauses.

### 2. Language

No finding. Plain and varied; "A theorem has the hypotheses it states and not
the ones that are convenient" and "The induction is the part a table of ratios
cannot replace" carry the lesson.

### 3. Physical intuition

No finding. The figure of the five steps from a statement to a page answers a
question it states ("if the compiler checks the proof, what is left for the
reader to check? The statement and its hypotheses"), and "What the hypotheses
are worth" turns the hypothesis `hx` into physics: the identity's residual on
the Euler fall is $a^2 t \Delta t$, "the quantity the identity measures is the
error of the method".

### 4. Mathematics

No finding. The elimination of $t$ is shown step by step; the Euler-fall sum
is derived and checked ($n v_0\Delta t + a\Delta t^2 n(n-1)/2 = v_0 t +
\tfrac12 a t^2 - \tfrac12 a t\Delta t$; the residual $a^2 t\Delta t$ checks).
The two equations that scroll at 375 px are recorded under item 10.

### 5. Displayed code

The Lean listings come in the right order: the shape of a theorem (labelled
not verified), the statement in words with its claim label, then each
declaration with its hypotheses, then the proof. No proof step is hidden; the
listings match the module regions.

**Finding 5.1** (G9) Table formatting in `exact_residual`, `euler_residual`,
`energy_factor`, `symplectic_ratios`; an F176 decision, the owner's call.

**Finding 5.2 (SCIENTIFIC, wording only)**
- **Weakness:** A displayed doc comment says more than its theorem.
- **Evidence:** `euler_energy_grows` (EulerOscillator.lean l. 51 to 63) is
  headed "**The energy never decreases, and grows when anything moves.**" The
  theorem proves only strict growth under `hk`, `hdt` and `hE`; "never
  decreases" (the weak form) is not stated by any theorem of the module, and is
  what Exercise 1 asks the learner to work out. "When anything moves" is not
  `hE` (a displaced particle at rest has positive energy).
- **Action (E, wording only; a Lean doc-comment edit):** "**With a positive
  spring and a step of non-zero size, a positive energy strictly grows.**"
- **What stays:** The theorem, its hypotheses and proof; the claim label (which
  is right).
- **Priority:** optional. **Status:** unconfirmed (check the module).

**Finding 5.3**
- **Weakness:** Colour values in an exact selection of a drawing function.
- **Evidence:** The selection of `draw_proved_energy_growth` (lines 143 to 148)
  opens with `for n, colour in ((32, "#93003a"), (64, "#00429d"), (128,
  "#555555")):` and its line 147, the theorem's energy, is cut at 1280 px (G3).
- **Action:** none in the lesson now; when the figure is redrawn (G4) the loop
  can name the three step counts without colours.
- **What stays:** The selected computation (lines 144 to 148).
- **Priority:** optional. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** A series the caption names is missing from the legend, and
  hardly visible.
- **Evidence:** Figure 2: the caption says "the energy the theorem predicts
  (dashed)"; the legend lists only the three "simulated, ... steps per period"
  lines; the theorem is drawn as white dashes inside each coloured line
  (F171: line contrast 1.0:1). Screenshot `L1-desk-10`.
- **Action (D):** redraw with the theorem's curves as a named series (for
  example black dashes over the coloured lines) and one legend entry
  "theorem", same values; record before and after.
- **What stays:** Data, caption's conclusion, alt text facts, status.
- **Priority:** desirable. **Status:** confirmed (screenshot).

Figure 1 (the pipeline) is a good conceptual diagram: five boxes, two brackets,
one idea ("judged by a person" against "checked by a machine").

### 7. Experiments and results

No finding. Every result says its kind: "Everything in this section is
numerical evidence"; the residual table is "the same statement, seen on a few
of the infinitely many instants"; the Euler-fall claim "derived above and
recomputed here for one step size".

### 8. Exercises

**Finding 8.1 (SCIENTIFIC, mathematics)**
- **Weakness:** A solution that does not answer its question, and one that
  keeps a hypothesis that can be dropped.
- **Evidence:** Exercise 1 asks "What happens to the theorem without it, if the
  mass is zero?" The solution says the step "is not determined by the law of
  motion" and "The proof divides by $m$; the statement needs the hypothesis for
  that", but not what happens to the theorem. In Lean, with $m = 0$, `hnewton`
  forces $x = 0$ (for $k \neq 0$), $k/m$ is $0$, and the conclusion reads
  $k(\Delta t\,v)^2/2 = 0$, false for $v \neq 0$: the statement becomes false,
  the point L4's self-check and L2's Exercise 1 make about division by zero.
  The second part says `hE` "becomes `0 ≤ springEnergy m k x v`"; with
  `0 < m` and `0 ≤ k` that holds for every state, so `hE` can be dropped, which
  is what the question asks.
- **Action (A):** state that without `hm` the statement is false at $m = 0$,
  with the counterexample, and that the proof needs only $m \neq 0$; say that
  `hE` is dropped for the weak conclusion. Check the two statements first
  (mathematics; a Lean check of the weakened statement would settle it).
- **What stays:** The questions; the remark on what the strict inequality says.
- **Priority:** desirable. **Status:** unconfirmed.

The three exercises differ in kind (dropping hypotheses, a rule outside the
theorem, writing a statement); Exercise 3's sketch is correct and properly
marked not verified.

### 9. Connections

**Finding 9.1**
- **Weakness:** Wrong account of a neighbour.
- **Evidence:** Introduction, third paragraph (l. 62): "The first is the
  identity of constant acceleration that the kinematics lesson compared its
  simulations with." M1 compares its simulation with the exact position and
  velocity formulas (the lag $-\tfrac12 a t\Delta t$); it never states
  $v^2 = v_0^2 + 2a(x - x_0)$. The same wording is in the module doc of
  `Kinematics.lean`.
- **Action (A):** "The first is an identity that follows from the exact motion
  the kinematics lesson compared its simulations with."
- **What stays:** The theorem and its section.
- **Priority:** desirable. **Status:** confirmed (M1 text and source searched).

**Finding 9.2**
- **Weakness:** A published lesson not named where the page points to it.
- **Evidence:** Exercise 2's last sentence: "a different theorem, with a
  different invariant, describes it"; "Other methods" in the limits. That
  theorem is L3, published, which opens from this exercise.
- **Action (A):** name and link L3 in that sentence.
- **What stays:** The exercise and its table.
- **Priority:** desirable. **Status:** confirmed.

Navigation: G1. The M4 direction: G6.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Display equations that scroll at 375 px.
- **Evidence:** The pair "$x = \dots$ \qquad with the velocity \qquad $v =
  \dots$" (l. 166; 468 px in 318) and the three-step sum of the Euler fall
  (567 px).
- **Action (B):** `equation-pair` for the first; break the chain after each "="
  for the second.
- **What stays:** The equations.
- **Priority:** desirable. **Status:** confirmed (probe).

Balance: 19 329 px, code 27 %, figures 2.6 %; the order on screen is the order
of the argument (statements, proofs, numbers, limits). G2, G3.

**Reading pleasure:** high for a proof lesson: one real question, an honest
three-way account of evidence, and the surprise of "What the hypotheses are
worth". The long phone page and the cut Lean statements are what hurt it.

**Keep:** the opening question and "A table of ratios is evidence. It is not a
proof"; "Three kinds of evidence"; the pipeline diagram and its sentence on
what is left for the reader; "What the hypotheses are worth" with the residual
$a^2 t\Delta t$; the self-check on a bug in the Python stepper; the sketch in
Exercise 3 marked not verified.

---

## L2, Momentum in a collision, proved (`site/lessons/lean/02-momentum-in-a-collision-proved/`)

- **Slot:** none (strand `lean`, order 2); header "Classical mechanics, lesson 51 of 56".
- **Archetype:** formal proof, read beside M7 (momentum and collisions).
- **Earlier revisions:** none under the principles (F17; F171 left its figure unchanged).
- **Central question:** Does the hard-sphere collision rule conserve the total momentum for every pair of masses, velocities and directions, and not only in the runs?
- **Answer:** Yes: Lean proves that the momentum is conserved along every axis for any direction $\mathbf n$ (not only a unit one) and any two positive masses, because the two changes are equal and opposite; a rule with equal coefficients fails exactly at that cancellation.

### 1. Introduction

**Finding 1.1** (G7)
- **Weakness:** The opening does not say what the proof adds to the hand derivation of M7.
- **Evidence:** "The momentum lesson ran collisions and found that the total
  momentum of the pair was the same before and after, to round-off." M7,
  "Elastic collisions": "Any $j$ conserves the momentum; the equal and
  opposite impulses are the third law."
- **Action (A):** one sentence: the momentum lesson showed it in a line for a
  unit direction; the proof checks the whole rule, for every direction and in
  any number of axes, with the hypotheses written out.
- **What stays:** The first paragraph's question; "a run cannot cover them all" as said of runs.
- **Priority:** desirable. **Status:** confirmed.

The roadmap sentence: G11.

### 2. Language

No finding. "The theorem is about *this* rule" and "Every part of the
statement still looks plausible" are good turns.

### 3. Physical intuition

No finding. "The change of momentum of the first sphere is $-2 m_1 m_2/(m_1+m_2)$
times a vector, and that of the second is $+2 m_1 m_2/(m_1+m_2)$ times the same
vector: equal and opposite", then "The second is the reason: a force between
two bodies acts on both".

### 4. Mathematics

No finding. The one non-trivial point (the masses cancel) is said before the
proof and recalled by the wrong-rule example.

### 5. Displayed code

The definitions come before the theorem, the theorem before the proof; no step
hidden. Findings: G9 (`random_collisions`, `two_rules`), G10
(`draw_momentum_residual`), G8 (`total_mass`, three docstrings with wrong
exercise numbers; `centre_of_mass_velocity` printing 0.0e+00 is a fair check
and stays).

### 6. Figures

No finding. The log-log scatter answers its sentence ("the band does not widen
with the mass ratio"), and the clamped zeros are explained.

### 7. Experiments and results

No finding. A prediction before the table ("The theorem says the change is
zero for all of them"), a meaning after ("The theorem explains why the table
has this shape for every draw"), and a control that fails ("A rule the theorem
does not describe").

### 8. Exercises

No finding. Exercise 1's solution makes the best point of the strand about a
hypothesis: "If the masses summed to zero, Lean's division by zero would make
both coefficients zero ... momentum would be conserved for a trivial reason";
Exercise 2 asks for a Lean statement. (Exercise cells: G8.)

### 9. Connections

**Finding 9.1**
- **Weakness:** A proved theorem described as unproved without a pointer.
- **Evidence:** Limits, "Momentum only": "That the rule conserves it for a unit
  direction $\mathbf n$ is a second theorem, not proved here." L6 proves it
  (`collision_energy`) and opens from this sentence ("the theorem that the
  collision lesson left unproved").
- **Action (A):** add "; the lesson A proof an agent proposed proves it" with a link.
- **What stays:** The limit.
- **Priority:** desirable. **Status:** confirmed.

The M7 direction: G6.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The rule's equation scrolls at 375 px.
- **Evidence:** "What the theorem says", the two updates joined by `\qquad` (636 px in 318).
- **Action (B):** `equation-pair`.
- **What stays:** The equation.
- **Priority:** desirable. **Status:** confirmed (probe).

Balance: 11 128 px, code 33 %, figures 3.0 %; the two tables overflow slightly
(377 and 391 px) with the first columns visible. G1 to G3.

**Reading pleasure:** short and clear; the wrong rule is the moment that
makes the theorem matter. Two exercise cells that print nothing new, and
docstrings that name the wrong exercises, are the small irritants.

**Keep:** "Any direction" as an assumption with its reason; the equal and
opposite changes as the reason; the rule with equal coefficients and "It fails
the proof at the place where the coefficients cancel"; the self-check on a
direction of length two; Exercise 1's solution on a statement true for a
trivial reason.

---

## L3, What symplectic Euler conserves (`site/lessons/lean/03-what-symplectic-euler-conserves/`)

- **Slot:** none (order 3); header "Classical mechanics, lesson 52 of 56".
- **Archetype:** formal proof, read beside M5 (numerical integrators); M11 (Hamiltonian mechanics) builds on it.
- **Earlier revisions:** none under the principles (F17; F171 left its figure unchanged).
- **Central question:** Why does the energy of symplectic Euler on the oscillator oscillate in a band instead of drifting, for every step size and not only the runs?
- **Answer:** Each step leaves a modified energy $\tilde E = E - \tfrac12 k\Delta t\,x v$ exactly unchanged (proved for any state and step, and by induction for any number of steps), and for $k\Delta t^2 < 4m$ that quantity is not negative; the energy differs from it by the oscillating cross term.

### 1. Introduction

No finding of its own (the account of M5 is recorded under 9.1). The opening
puts the two Euler methods side by side and ends on a real gap.

### 2. Language

No finding.

### 3. Physical intuition

**Finding 3.1 (SCIENTIFIC)**
- **Weakness:** Claim moved by wording: non-negativity read as a bound on the motion.
- **Evidence:** After the claim labels: "The third statement is what turns a
  conserved number into a bound. With a non-negative conserved quantity of
  this shape, the motion stays inside an ellipse in $(x, v)$: position and
  velocity cannot grow without limit." The displayed doc comment of
  `modified_energy_nonneg` says the same ("so the conserved quantity bounds
  the motion"), and the module doc says "This is why the energy of symplectic
  Euler oscillates and does not grow". The theorem proves only
  `0 ≤ modifiedEnergy m k dt x v`. A conserved quantity that is only
  non-negative bounds nothing (a semidefinite form allows motion off to
  infinity along its null direction); the bound needs the form to be positive
  definite, $\tilde E \ge c\,(x^2 + v^2)$ with $c > 0$. That is true for
  $k\Delta t^2 < 4m$, and the completed square in the proof shows it, but no
  theorem states it. The description and outcome ("the step size under which
  it stays bounded") repeat the stronger reading.
- **Action (A, wording):** say that the completed square shows the form is
  positive definite for $k\Delta t^2 < 4m$, which is what bounds the motion,
  and that the theorem states the weaker non-negativity; or (E) add the
  positive-definite statement as a theorem. Check: the mathematics (positive
  definiteness of $m v^2 - k\Delta t\,x v + k x^2$ for $k\Delta t^2 < 4m$) and
  the module's doc comments.
- **What stays:** The three theorems, the table of the smallest value on the
  circle, the limits.
- **Priority:** necessary (the central "why" of the lesson rests on it).
  **Status:** unconfirmed.

### 4. Mathematics

No finding. The proof of the bound is announced ("The proof completes a
square"), the step condition is translated ($\Delta t < T/\pi$; $N > \pi$), and
Exercise 1 derives the cross term's coefficient.

### 5. Displayed code

The Lean listings are in order and complete. Findings: G9 (`three_periods`,
`positive_or_not`), G10 (`draw_modified_energy`), G8 (`fewest_steps`; four
docstrings with wrong exercise numbers).

### 6. Figures

No finding. The figure shows the one thing the table says (the energy swings,
the modified energy is flat); its legend overlaps the curve at the right
(optional).

### 7. Experiments and results

No finding. The explicit-Euler control (the modified energy grows to 788.88
times its start) and the table of the smallest value on the unit circle make
the theorem's hypotheses visible; "Stability of the method" is an honest limit.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC, mathematics)**
- **Weakness:** A sign error in the self-check's solution.
- **Evidence:** Solution to the self-check: "the energy plus a cross term
  $-\tfrac12 k\,\Delta t\,x\,v$ that changes during the oscillation: it is
  positive when the particle moves away from the centre and negative when it
  returns." Moving away from the centre, $x$ and $v$ have the same sign, $xv >
  0$, and $-\tfrac12 k\Delta t\,xv$ is negative (for $\Delta t > 0$); it is
  positive when the particle returns.
- **Action (A):** swap "positive" and "negative", or say it of $x v$.
- **What stays:** The rest of the solution.
- **Priority:** necessary. **Status:** confirmed (visible on the page; an independent check of the sign follows).

The two exercises differ in kind (derive the term; translate the condition).

### 9. Connections

**Finding 9.1** (G7)
- **Weakness:** The neighbour's result presented as new.
- **Evidence:** "A run shows the bounded energy of symplectic Euler for the
  step sizes it was given ... and it does not say why. The reason is a
  quantity that each step of symplectic Euler leaves exactly where it was."
  M5, "The modified energies", writes $\tilde E_{\mathrm{SE}} = \tfrac12 m(v^2 +
  \omega^2 x^2 - \omega^2\Delta t\,x v)$, the same quantity, and its stability
  limit $z = \omega\Delta t < 2$ is L3's `hdt`.
- **Action (A):** "The numerical integrators lesson wrote down the reason, a
  modified energy, and checked it to round-off; this lesson proves it for
  every step and every state, and proves the bound", and in "Stability of the
  method" one clause: the condition is M5's stability limit $\omega\Delta t <
  2$.
- **What stays:** The rest of the opening; the theorems.
- **Priority:** desirable. **Status:** confirmed.

The back-link to L1 ("The first Lean lesson proved the opposite") works;
M11's prerequisite link to it works too.

### 10. The rendered page

No finding. 11 619 px, code 36 %, figures 2.8 %; nothing but the listings
scrolls at 375 px (G3).

**Reading pleasure:** a satisfying short lesson: one conserved quantity, a
flat line beside a swinging one, and a table that shows where the bound
stops. The overreaching sentence on the bound is the one place a careful
reader stops.

**Keep:** the opening's pairing with L1; "the terms in $x v$ that the new
velocity inside the position update introduces are exactly what the cross term
removes"; the explicit-Euler control; the table of the smallest value on the
circle with the row at three steps per period; Exercise 2's $N > \pi$.

---

## L4, Lean exercises on your machine (`site/lessons/lean/04-lean-exercises-on-your-machine/`)

- **Slot:** none (order 4); header "Classical mechanics, lesson 53 of 56".
- **Archetype:** formal proof, exercise lesson; read beside M1 and M7 (and L1, L2).
- **Earlier revisions:** none; the calibration example of F168 (diagnosed, not revised; `docs/teaching-calibration.md`, "Formal proof").
- **Central question:** Can you prove three statements about constant acceleration and an impulse yourself, and tell a stub from a checked proof?
- **Answer:** Yes, each by substitution, clearing a denominator and `ring`; the hypotheses `ha` and `hm` are needed because Lean divides by zero to zero, and a stub is shown not verified while a solution is read from the compiled file.

The three gaps F168 recorded are still on the page; they are recorded as
findings here (8.1, 9.1, 7.2), not as new discoveries.

### 1. Introduction

No finding. "Reading a proof is not writing one: the tactics only make sense
once you have been stuck with a goal that will not close" is the question of
the lesson; the second paragraph says what the site does and does not do.

### 2. Language

No finding.

### 3. Physical intuition

No finding (the physics is the content of the statements; the limit
"Statements, not physics" says so).

### 4. Mathematics

No finding. The reason for `ha` is the lesson's counterintuitive point and is
given (assumption 2, the self-check).

### 5. Displayed code

The stubs (not verified) and solutions (compiled) are exact and distinct; the
statement of each stub equals its solution's (checked by reading both files).
Finding: G10 (`draw_two_sides`).

### 6. Figures

**Finding 6.1**
- **Weakness:** A figure that shows nothing the printed output does not, with an invisible series.
- **Evidence:** Figure 1 plots both sides of the first statement as a thick blue
  line with a thin white dashed line inside it; in the legend the white dashed
  handle is invisible on the white legend background (screenshot `L4-desk-02`).
  The output above already shows the two sides at one instant.
- **Action (D):** either redraw with a visible second series (G4), or (C)
  remove the figure and keep the printed instance; the preview of the lesson
  (`preview: fig-two-sides`) then needs another choice.
- **What stays:** The printed instance and its sentence.
- **Priority:** optional. **Status:** confirmed (screenshot).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, wording)**
- **Weakness:** A sentence that the output beside it contradicts.
- **Evidence:** The output reads `x - x0 = 18.9637 m` and
  `(v^2 - v0^2) / (2 a) = 18.9638 m`; the sentence after the figure: "The two
  sides agree to the digits shown." Both are 18.96375 m exactly; the last digit
  differs only because that value lies on a rounding boundary and the two
  doubles fall on either side of it.
- **Action (A):** "The two sides agree; the last digit differs only because
  18.96375 lies halfway between two rounded values" (or, class B, print the
  difference of the two sides as a bound, as L1 does, leaving the instance's
  values unchanged).
- **What stays:** The instance, its values, the cell.
- **Priority:** necessary. **Status:** confirmed (visible on the page).

**Finding 7.2** (F168 gap, unchanged)
- **Weakness:** Instance before the statement.
- **Evidence:** "Worked examples" evaluates "both sides of the first two
  statements" before any statement is on the page; the stubs appear only
  under "Exercises", and the assumptions name `hx`, `hv`, `hm₁`, `hm₂` before
  any statement uses them.
- **Action (C):** show the three statements (words and Lean, the stubs' text)
  at the head of "The exercises", before the worked example; the numeric
  instance then follows them.
- **What stays:** Every block; the exercise structure.
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

**Finding 8.1** (F168 gap, unchanged)
- **Weakness:** The moment the lesson promises is not shown: no goal, no failing tactic.
- **Evidence:** The opening says tactics make sense "once you have been stuck
  with a goal that will not close", and Hint 3 speaks of "The goal now has a
  division by $2a$", but the page never shows a goal state or what Lean
  reports when `ring` fails before `field_simp`.
- **Action (A, display marked not verified):** after Exercise 1's stub, show
  the goal after `subst hx hv` and the message when `ring` is tried first,
  marked not verified like the stubs (or generated, if a check of it exists).
- **What stays:** The hints and their order; the solutions.
- **Priority:** desirable. **Status:** confirmed (the page).

The self-check is the right one. Its solution says "the right-hand side is zero
while $x - x_0 = v_0 t$ is not"; that holds only for $v_0 t \neq 0$
(optional: "is not, unless $v_0 t = 0$"). The three exercises are of one kind
(substitute, clear, `ring`); for a first writing lesson that is a defensible
choice and not a finding.

### 9. Connections

**Finding 9.1** (F168 gap, unchanged)
- **Weakness:** The prerequisite the whole lesson needs is linked at the end.
- **Evidence:** "You work in a clone of the repository, with the pinned
  toolchain" (opening); the setup page is linked only in "Check this proof".
- **Action (A):** link the setup page in the opening sentence.
- **What stays:** The last section.
- **Priority:** desirable. **Status:** confirmed.

"Compare with the collision lesson, which proves the same conservation for a
rule with a direction" names L2 without a link (optional).

### 10. The rendered page

No finding of its own. 8 564 px, the shortest page; code 31 %. At 1280 px the
nested stub box cuts the doc comment's first line (G3).

**Reading pleasure:** friendly and short, with graded hints that open one at a
time; it reads as a setup note more than a lesson because the learner's actual
moment (a goal that will not close) is only described.

**Keep:** the opening sentence on reading and writing a proof; "How an
exercise works" (why a stub is not in the library); the graded hints; the
self-check on `ha`; the not-verified boxes around the stubs.

---

## L5, The chirp law, proved (`site/lessons/lean/05-the-chirp-law-proved/`)

- **Slot:** none (order 5); header "Classical mechanics, lesson 54 of 56".
- **Archetype:** formal proof of a measured-data lab's model, read beside M16 (gravitational-wave strain lab).
- **Earlier revisions:** none under the principles (F56; F171 left its figure unchanged).
- **Central question:** Does the chain of fractional powers that turns Kepler's law and the quadrupole power into the chirp, the chirp mass and the time to coalescence hold for every pair of masses, and what does that say about the measurement?
- **Answer:** Yes, as exact consequences of the model (shrink rate, $(\omega')^3 = (96/5)^3 (G\mathcal M/c^3)^5\omega^{11}$, uniqueness of a positive chirp mass, and a local countdown of $3\omega/(8\omega')$ at rate one); nothing about the measured strain, the fit, or the black holes.

### 1. Introduction

No finding. A real reason for a proof ("a slip in a long chain of fractional
powers is easy to make") and the main limit at once ("It does not prove
anything about the strain that the detectors recorded").

### 2. Language

No finding.

### 3. Physical intuition

No finding. Each theorem is stated in words before its proof, with the one
physical input marked ("The quadrupole power is an assumption, not derived").

### 4. Mathematics

No finding. The chain rule step, the differentiation of Kepler's law, and the
cube that avoids $\omega^{11/3}$ are shown in prose before the long Lean
proofs; the coalescence time and the factor $5/256$ check
($3/(8\cdot 96/5) = 5/256$); the countdown is honestly called "a local
identity" with what it does not prove. Exercise 2 checks the factor 8/3 by hand.

### 5. Displayed code

The Lean listings are long (`chirp_rate_cubed` 56 lines) but they are the
proofs and keep their in-proof comments ("Differentiating Kepler's law along
the orbit: `2 ω ω' a³ + 3 ω² a² a' = 0`"), which make them readable beside
the prose. Findings: G9 (`identities`), G10 (`draw_countdown`), G8
(`exponent_of_the_rate`).

### 6. Figures

**Finding 6.1**
- **Weakness:** A figure whose two series cannot be told apart, labelled in ASCII.
- **Evidence:** Figure 1: the line "time left" and the dashed countdown lie on
  each other over the whole range (screenshot `L5-desk-07`); the legend and the
  caption write "3 omega / (8 omega')" where the prose writes $3\omega/(8\omega')$.
- **Action (D):** plot the difference of the two (or the countdown with the
  fitted slope in the caption) so that the figure shows what the sentence
  says; use the prose's symbols in legend and caption (B).
- **What stays:** The data, the fitted slope, the status.
- **Priority:** optional. **Status:** confirmed.

### 7. Experiments and results

No finding. Each check says its kind ("a check that the program and the
theorems describe the same relations for one pair of masses, and it is not
part of the proof"); the energy balance and the integrated countdown are
independent of the closed form.

### 8. Exercises

No finding (beyond G8). Exercise 1 asks which hypothesis a different power
breaks, a good question about scope.

### 9. Connections

No finding in the lesson: it says exactly what it proves about the lab's model
("Nothing about the measurement", "The Newtonian orbit"), and its opening
describes M16 accurately (derivation, then a check against a numerical
inspiral for one pair). The M16 direction: G6.

### 10. The rendered page

No finding of its own. 14 338 px; code 43 %, the highest share of the group,
mostly the Lean proofs, which are the subject. G2, G3.

**Reading pleasure:** a strong page: the reader is told why the proof is worth
having and exactly where it stops, and the self-check (the chirp mass is not
the two masses) is the right last question.

**Keep:** the opening's two paragraphs; "Powers in the theorems are whole
numbers"; the countdown stated as a local identity, with what is not proved;
"Nothing about the measurement"; the self-check.

---

## L6, A proof an agent proposed (`site/lessons/lean/06-a-proof-an-agent-proposed/`)

- **Slot:** none (order 6); header "Classical mechanics, lesson 55 of 56".
- **Archetype:** formal proof combined with an agent lesson (main: formal proof; the provenance rule of agent lessons applies). Read beside L2, SA7 (counterexample hunter) and SA2 (verifying scientific code).
- **Earlier revisions:** written by F22 (#612) under the teaching skill.
- **Central question:** An agent hands you a Lean file that compiles and says the collision rule conserves kinetic energy: what do you now know?
- **Answer:** That the statement in the file follows from its hypotheses, nothing more; whether it is your claim is a person's review (definitions, hypotheses, conclusion, what it omits), and compiling it ran the agent's code. Here the search refutes the general claim, cannot settle the unit-length one, the module proves the change $\tfrac{2m_1m_2}{m_1+m_2}s^2(\mathbf n\cdot\mathbf n - 1)$ and hence conservation for unit $\mathbf n$, and the review finds the agent's statement to be the claim.

### 1. Introduction

No finding. The best-built opening of the group: a situation ("An agent hands
you a Lean file"), the answer's shape ("Less than it seems, and more than
nothing"), and the provenance of every step at once, as the agent-lesson rule
requires (authored search messages, a condensed transcript not verified, a
compiled library module, a person's review).

### 2. Language

No finding. Clear under a heavy load of process.

### 3. Physical intuition

No finding. The identity is tied back to the search: "That is the pattern the
search agent saw in four experiments, now stated for all of them."

### 4. Mathematics

No finding. The change of energy checks by hand (with $\mu = m_1m_2/(m_1+m_2)$:
$-2\mu s^2 + 2\mu s^2\,\mathbf n\cdot\mathbf n$), and the table instance
(3.8788 for $\mathbf n = (1,1)$) checks.

### 5. Displayed code

No finding of weight. The tool schemas, `energy_change` (whole, the
computation behind both tools), the specification and the transcript (not
verified), and the four Lean declarations each have a reason where they stand;
`sampled_collisions` keeps its guard (`abs(s) < 0.2`) visible. The two-line
selection of `run` (the two `replay_hunt` calls) teaches little (optional:
a sentence instead).

### 6. Figures

**Finding 6.1**
- **Weakness:** A legend over the data whose marker reads as a data point.
- **Evidence:** Figure 1: the frameless legend sits on the lower curve; the
  diamond handle of "experiments of the first hunt" lies on the parabola near
  $|\mathbf n| \approx 0.42$, so the plot appears to show four diamonds where
  the alt text says three; the dashed "Lean identity" line is hidden under the
  dots (screenshot `L6-fig.png`).
- **Action (D):** move the legend off the data (above the plot or upper left);
  same values.
- **What stays:** Data, caption, alt text, status.
- **Priority:** desirable. **Status:** confirmed (screenshot).

### 7. Experiments and results

**Finding 7.1** (provenance, generated part)
- **Weakness:** Stated kind does not match the page.
- **Evidence:** The page says throughout "Authored example, not a recorded
  model run"; its last section is headed "Replay this experiment" with
  "Replay this recorded agent run and check its proofs" and "The experiment
  replays the recorded run of the agent".
- **Action (E, central):** the generator of the last section says "replays the
  authored example's tool calls" for a lesson whose trace is authored.
- **What stays:** The command and the replay itself.
- **Priority:** necessary (a provenance statement that contradicts the page).
  **Status:** confirmed.

**Finding 7.2**
- **Weakness:** A step the reader may not understand: why the agent's file is not the one shown.
- **Evidence:** "The agent's file is not part of the repository. What the page
  shows next is the module of the lesson, written apart from the session ...;
  the review found the two statements equal". The title is "A proof an agent
  proposed"; the reason (the page shows only the library's compiled module as
  a proof, `docs/authoring.md`) is not given.
- **Action (A):** one clause with the reason.
- **What stays:** The provenance statements.
- **Priority:** desirable. **Status:** unconfirmed (a reading judgement).

The two hunts are good experiments: a prediction is asked before the run
("Which argument of an experiment would you change to break the claim, and
would the energy go up or down?"), the verdict is the build's, and the
agent's pattern is kept apart from it. The conclusion ("The question of the
opening has an answer now") answers the opening before the limits.

### 8. Exercises

**Finding 8.1**
- **Weakness:** A solution's distinction between two review items that the page's own rubric does not support.
- **Evidence:** Exercise 3 (a statement with `hv : v₂ = 0`): "The fourth item
  fails ... so items three and five would pass." Item three reads "none
  excludes the case the claim is about"; `hv` excludes every collision with a
  moving second sphere, which the claim covers, so by the rubric's wording item
  three fails too. The self-check fails `energy_without_approach` on item three
  for the same kind of exclusion.
- **Action (A):** say that the hypothesis narrows the claim to a special case,
  which fails item four and, read strictly, item three; or sharpen item three
  to "excludes every case the claim is about".
- **What stays:** The statement, the verdict "not the claim", the remark on the change of frame.
- **Priority:** desirable. **Status:** unconfirmed.

The four exercises differ in kind (compare two statements, predict a
symmetry, review a statement, drive an agent); Exercise 2 is a well-placed
prediction.

### 9. Connections

No finding. It names what it takes from L2 ("the rule `firstAfter`,
`secondAfter` of the collision proof, reused here and not redefined"), from SA7
(the hunter's judge) and from SA2 (the sandbox profile). One small inaccuracy:
"The first two lessons of the Lean strand compared a theorem with a
simulation" (L1, L2, L3 and L5 all do; optional).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A long page whose worked examples hold the general profile in full.
- **Evidence:** 24 943 px on desktop, 40 883 px on a phone, the longest of the
  group; "Worked examples" is 64 % of the desktop height (about 26 000 px on a
  phone). Within it, "The profile for Lean" restates the six general rules of
  SA2's profile in full ("with the sandbox profile of the lesson on verifying
  scientific code, unchanged") before Lean's four rules, between the numerical
  instance and the conclusion; the forbidden forms are listed twice (in the
  specification and in rule 3).
- **Action (C):** keep Lean's four rules on the page and recall the six
  general rules in one sentence with a link to SA2 (or a closed `details`);
  the conclusion then follows the evidence closely.
- **What stays:** Lean's four rules, the specification, the warning that
  compiling is running.
- **Priority:** desirable. **Status:** unconfirmed (a judgement of weight).

The rule's equation (`\qquad`, 413 px) and two tables scroll at 375 px
(`equation-pair`, B, optional). G1 to G3.

**Reading pleasure:** gripping in its first half (the opening, the two hunts,
"Who decides what"), heavier in the second, where the profile turns the
lesson into a checklist before its conclusion.

**Keep:** the opening and "Less than it seems, and more than nothing"; the
route of five steps with its evidence kinds; "Who decides what"; the
prediction before the first hunt; `energy_without_approach` as a true theorem
that says nothing, with the self-check; "What a compiled proof establishes";
"Compiling is running".

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific |
|---|---|---|---|---|
| Group | G3: Lean statements cut at 375 px (and long lines at 1280 px) | E central | desirable | |
| Group | G5: no introduction for the Lean sequence | E central | desirable | |
| Group | G6/G7: proof and physics lesson linked only by the header; L2, L3 present the hand-derived result as new | A | desirable | |
| Group | G8: exercise docstrings with wrong numbers; cells that compute nothing | B | necessary (docstrings) / desirable | |
| Group | G9, G10: table formatting and drawing functions on the page (L1 is an F176 decision) | B | desirable | |
| L1 | 8.1: Exercise 1's solution does not say the statement is false at $m=0$; `hE` can be dropped | A | desirable | yes, unconfirmed |
| L1 | 9.1: M1 never compared with the identity; 9.2: name L3 in Exercise 2 | A | desirable | |
| L1 | 6.1: Figure 2's theorem series missing from the legend | D | desirable | |
| L1 | 5.2: `euler_energy_grows` doc comment says "never decreases" | E (wording only) | optional | yes, unconfirmed |
| L2 | 9.1: energy theorem "not proved here" without pointing to L6 | A | desirable | |
| L2 | 10.1: rule equation scrolls at 375 px | B | desirable | |
| L3 | 3.1: non-negativity read as a bound on the motion (positive definiteness not stated) | A (or E) | necessary | yes, unconfirmed |
| L3 | 8.1: sign error in the self-check's solution | A | necessary | yes, confirmed on the page |
| L3 | 9.1: M5 already gives the modified energy | A | desirable | |
| L4 | 7.1: "agree to the digits shown" beside 18.9637 / 18.9638 | A (or B) | necessary | yes (wording), confirmed |
| L4 | 7.2, 8.1, 9.1: F168 gaps unchanged (instance before statement, no goal shown, setup link at end) | C, A | desirable | |
| L5 | 6.1: two coinciding lines; ASCII labels | D, B | optional | |
| L6 | 7.1: "Replay this recorded agent run" for authored messages | E central | necessary | provenance |
| L6 | 6.1: legend marker reads as a data point | D | desirable | |
| L6 | 10.1: general profile restated in full inside Worked examples | C | desirable | |
| L6 | 8.1: Exercise 3's item three versus item four | A | desirable | |

Recurring patterns: the physics-to-proof connection (G6, G7); generated
displays (G3, L6 7.1); small mathematical slips in exercise solutions and
self-checks (L1 8.1, L3 8.1, L4 7.1). Scientific escalations: L3 3.1 (the
central claim's wording), L3 8.1, L1 8.1, L4 7.1, L1 5.2.
