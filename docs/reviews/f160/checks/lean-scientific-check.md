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
