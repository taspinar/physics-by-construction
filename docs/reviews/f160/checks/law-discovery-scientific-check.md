# Law-discovery path: independent scientific check of the review findings

Second reader, read-only. Repository at `main` 094f0c1. Sources: the three records
`f160-r19/law-discovery-part1.md`, `f160-r20/law-discovery-part2.md`,
`f160-r21/law-discovery-part3.md` (scratchpad); lesson sources under `site/lessons/`;
implementation under `src/pbc/`; the published pages (curl, 2026-12-09).
Computations: scripts in `scratchpad/f160-science/scripts/` (`nt.py`, `nt2.py`, `md5.py`,
`md5b.py`, `md5c.py`, `md6.py`, `md6b.py`, `d3.py`, `d5.py`), run with
`uv run --locked python` from the repository root. Fixtures were replayed offline. No
model was called and no device was opened.

Scientific findings found in the records: MD1 8.1, MD2 7.1, MD3 2.1, MD4 4.2, MD5 7.1,
MD5 7.2, MD6 7.1, MD6 7.2, MD8 7.1, MD8 4.2, D3 7.1, D4 1.1, D5 4.1, NT 4.1. MD7, MD9,
MD10 and D1 have no finding marked scientific. MD10 therefore needed no check here. No
registered result, rule or number of MD10 is touched.

Classes used: **confirmed error**, **unclear explanation**, **wording too wide**,
**unfounded review finding**.

---

## MD1, exercise 1 solution (`agents-llm/06-prior-knowledge-in-discovery/index.qmd` l. 539–545)

**Classification: confirmed error.**

- Text (hand-typed prose, not a claim span): "With the agents' number of probes the grid
  fails and the random settings recover the law here. The grid's fit is consistent with
  the noise and still wrong: … an alias …". It ends: "A few well-chosen probes, as the
  agents' fits show, do better than a few regular ones placed without regard to the
  phase."
- Executed table directly above it on the published page (`small-budget`, from
  `the_agents_budget`, `src/pbc/mechanics/experiments/prior_knowledge_in_discovery.py`
  l. 236–261):
  grid + least squares, 8 probes, 0.00419, **yes**; random + least squares, 8, 0.023,
  yes; grid + sparse identification, inf, no.
- So the grid recovers the law, with an error about 5.5 times smaller than random. All
  three statements in the prose are wrong for the current build: "the grid fails", "an
  alias", and "do better than a few regular ones". The prose dates from F66 (a660d90,
  `git log -S "the grid fails"`). The table is regenerated on every build, so the two
  have drifted apart.
- Affected: exercise solution prose. Also the hand-typed "the same 8 probes" in the
  exercise text, which agrees with `result["probes"]` today.
- Smallest correction: rewrite the paragraph from the table. With 8 probes both
  least-squares baselines still recover the law, the grid within 0.004 and random
  within 0.023. Drop the alias sentence and the closing comparison, or state the
  opposite. Better still, derive "fails/recovers" from the executed values.
- Changes claim/equation/value/output/code: **no**. Prose only; the table is unchanged.
- Confidence: high. Uncertain: whether an earlier build ever gave a failing grid. It
  does not matter for the current page.

## MD2, claim label "0.6 on each side" (`mechanics/12-inverse-physics-parameter-discovery/index.qmd` l. 455–457)

**Classification: confirmed error** (wording, inside a claim span).

- Prose at l. 389–391 (rendered): "chirp mass of 41.0 solar masses with a profile
  interval of 40.8 to 42.0". Claim span (rendered): "a detector-frame chirp mass of 41
  solar masses with a profile interval of 0.6 on each side."
- Code (`inverse_physics.py` l. 684): `gw_half = (gw_fit.mc_high - gw_fit.mc_low) / 2`.
  This is the half-width of an asymmetric interval: −0.2 / +1.0 about 41.0. "On each
  side" says ±0.6, which is false on the lower side by a factor of 3 and on the upper
  side by a factor of 1.7.
- Added instance: l. 432, "the stated intervals, 0.2 solar masses wide on average on
  each side" (`inj-half`, also a mean half-width). The injection intervals are
  asymmetric too (table: 35.0 in [34.7, 35.1]; 35.1 in [34.9, 35.4]). The claim's
  "where the stated intervals averaged 0.2" is ambiguous rather than wrong.
- Affected: claim span text (and l. 432 prose).
- Smallest correction: "with a profile interval from `gw-mc-low` to `gw-mc-high` (a
  half-width of `gw-half`)", using numbers the build already records, and "half-widths
  of 0.2 on average" at l. 432.
- Changes claim: **yes** (claim-span wording only). Equation/value/output/code: **no**.
- Confidence: high.

## MD3, doubled form in a claim (`agents-llm/08-symbolic-regression/index.qmd` l. 403–410)

**Classification: unclear explanation.** The values are right, but the wording reads as
a misprint.

- Rendered: "most often to L^(1/2) g^(-1/4), its nearest simpler form L^(1/2) g^(-1/4),
  as the predicted noise of that form, 11 percent against 23 percent, says it should."
- Code (`src/pbc/mechanics/experiments/symbolic_regression.py`): the two values come
  from different computations.
  - `quarter-rival` = `simplest_rival(clean)`: the simpler form that the least noise
    makes consistent on the clean periods (l. 296–301, 336). The grammars table shows
    it: quarter powers, nearest simpler form L^(1/2) g^(-1/4), predicted 11 %.
  - `quarter-lost-to` = `lost_to(searches)`: the form chosen most often at the first
    noise where the law is chosen in fewer than half the copies (l. 304–315, 348). That
    is 10 %, where the law is chosen 9 of 20.
  - The two values coincide, so the sentence says the same form twice. The intended
    meaning ("the prediction came true") is sound: the predicted 11 % against 23 %
    matches the quarter grammar losing at 10 % and the half grammar at 20 %.
- Affected: claim span wording.
- Smallest correction: "most often to `quarter-lost-to`, the nearest simpler form the
  helper predicted," or "most often to its nearest simpler form, `quarter-rival`". With
  the second form, a build-time check that the two values agree, or a conditional
  wording.
- Changes claim: **yes** (wording only). Value/output/code: **no** (unless a guard is
  added).
- Confidence: high.

## MD4, docstring "about s / dt" (`src/pbc/discovery/equations.py` l. 47–49; displayed on MD4 via `excerpt(equations.central_differences)`, `09-discovering-differential-equations/index.qmd` l. 98)

**Classification: confirmed error** (minor, docstring).

- Derivation for independent noise of SD s:
  - Velocity: v = (x₊ − x₋)/(2Δt), so Var = 2s²/(4Δt²) and SD = s/(√2 Δt) ≈ **0.71 s/Δt**.
  - Acceleration: (x₊ − 2x₀ + x₋)/Δt², so SD = √(1+4+1) s/Δt² = √6 s/Δt² ≈ 2.45 s/Δt².
- Monte Carlo (10⁶ samples): ratios 0.708 and 2.452.
- The docstring gives the acceleration factor to two digits (2.4). That makes "about
  s / dt" for the velocity read as a 41 % error, not an order of magnitude. No page
  number depends on it: NT computes √6 explicitly in `draw_step_errors`.
- Affected: displayed docstring (code text).
- Smallest correction: "about 0.71 s / dt (s / (√2 dt))".
- Changes code: **yes** (docstring text only, no behaviour). Claim/equation/value/output:
  **no**. The rendered listing on MD4 changes.
- Confidence: high.

## MD5 7.1, least-squares error falls as the noise grows (`agents-llm/18-discovery-under-noise/index.qmd` l. 313 caption, l. 326–333)

**Classification: unclear explanation.**

- Recomputed with the lesson's own functions (`md5.py`): grid least squares, five seeds,
  medians 0.050 (σ→0), 0.049 (0.003), 0.048, 0.045, 0.029, **0.016 (0.3)**, 0.068 (1.0).
  This matches the page. With an offset: 0.053 … 0.054, **0.023 (0.3)**, 0.091.
- Mechanism (code: `Environment.measure`, `environment.py` l. 95, noise =
  σ·`_noise(settings)`; `FaultyGaugeEnvironment._fault`):
  - For a given seed, the noise is a fixed pattern ε scaled by σ. The offset and faults
    are fixed. So each seed's estimate moves along a fixed direction as σ grows.
  - Its signed held-out error is roughly (bias from offset and faults) + σ·(response
    to ε). It passes through zero where the two cancel: seed 1 goes +0.046 → +0.029 →
    −0.019 at 0.03/0.1/0.3; seed 3 goes +0.045 → +0.035 → +0.006.
  - The dip is this cancellation on the particular five seeds. It is not a property of
    least squares.
- With 40 seeds (`md5b.py`), the median of grid least squares is 0.045 (σ→0), 0.039
  (0.1), **0.043 (0.3)**, 0.083 (1.0). No real dip. There is a small systematic upward
  pull of the exponent by noise (+0.003 at 0.3 in a noise-only world), against a
  seed-to-seed spread of 0.03.
- The page's "their error barely moves with it at small noise" is true from 0.003 to
  0.03 N. The caption's "limited by the offset and the faults at every level" is true
  in kind. Neither explains the visible dip, which the figure's alt text describes.
- Affected: prose (interpretation), possibly the caption.
- Smallest correction: add one sentence. For example: "The dip of the least-squares
  curves at 0.1–0.3 N is chance. Each seed's noise is a fixed pattern scaled by σ, and
  on these five seeds it happens to pull the exponent against the bias of the offset;
  a median of five seeds fluctuates." Do not add the 40-seed numbers: the build does
  not compute them.
- Changes claim/equation/value/output/code: **no**.
- Confidence: high for the mechanism and for "chance". The 40-seed numbers are mine
  and not on the page.

## MD5 7.2, "because it took the offset from its 2 null readings alone" (l. 244–248)

**Classification: wording too wide.** It names one contributing cause as the cause. That
cause explains less than half of the gap.

- Replayed fixture (`md5c.py`; `noise_lab.replay_run`, `probes`, `calibrated_fit`):
  - Agent claim: strength 14.71, exponent 2.36, held-out error **0.0227**.
  - Calibrated robust fit on the same readings: exponent 2.3677, offset 0.078,
    error **0.0052**, drops readings 2, 4, 17.
  - The agent's two null readings are at different settings (d = 1 and 4 m, mass 0) and
    read 0.038 and 0.058. Their mean is 0.048, and the agent said "about 0.05". So "the
    noise of two readings" is right (repeats would have given the same reading).
- Test asked by the reader: refit the non-faulty readings with the offset fixed to
  0.048. Result: exponent 2.3650, error **0.0116**. The offset alone moves the error
  from 0.005 to 0.012. The agent's claim is at 0.023.
- The rest comes from the exponent. The agent averaged single-reading exponents ("all
  good points give p = 2.35–2.37, mean 2.36") and stated 2.36.
  - Calibrated strength with the agent's 2.36 gives error 0.0221, about the agent's
    error.
  - The agent's strength with the fit's exponent gives 0.0057.
- The error is thus carried by the exponent. The offset taken from two null readings
  is one reason the exponent is low, and the averaging of pointwise exponents is the
  other.
- Affected: prose after a claim (not the claim span).
- Smallest correction: "The agent's claim is less accurate than the fit to the same
  readings. It took the offset from its 2 null readings alone and averaged exponents
  computed from single readings, while the fit determines the offset and the exponent
  from every reading together."
- Changes claim/equation/value/output/code: **no**.
- Confidence: high (direct recomputation).

## MD6 7.1, sparse identification equal to free fall (`agents-llm/19-hidden-variables/index.qmd` l. 187–193)

**Classification: confirmed error** (the stated reason is not what happened).

- Baselines recomputed (`md6.py`):
  - Grid + sparse identification: claim **{time^2: 2.3826}**, error 4.199, χ² 6.81e5
    for 15 dof.
  - Grid + free fall: g = 4.7653, so g/2 = 2.3826. Same error and χ².
  - The sparse law *is* free fall: thresholding removed every other term.
- The full five-term library (`fall_library`, `latent_lab.py` l. 399–410) on the same 16
  grid readings (`md6b.py`):
  - Coefficients: time² 3.412, time²/mass −0.467, time³/mass −0.095, time³/mass² 0.011,
    time⁴/mass² 0.001.
  - χ² **9.3 for 11 dof**, which is consistent with the noise. The time² and time²/mass
    terms match the least-squares fit (g/2 = 3.41, hidden force/2 = 0.47).
  - `sparse_identification` (`baselines.py` l. 158–210) drops terms below 0.2 × the
    largest coefficient. The hidden-force term is 0.137 of the largest, so it goes,
    and with it every correction. Only time² remains.
  - With threshold 0.05 or 0.1, two terms survive and χ² is 976 for 14.
- The page's "A sum of a few powers is not the fall with drag, and sparse identification
  cannot state it" therefore does not describe this failure. A sum of five powers does
  describe the readings inside the bounds (held-out error 0.35 without the threshold:
  it does not extrapolate). The sparse method fails because its threshold removes the
  hidden force.
- Affected: prose after the baselines claim. The claim itself ("rejected by the
  chi-square rule") is true.
- Smallest correction: "Sparse identification keeps only the time-squared term: its
  threshold, a fifth of the largest coefficient, removes the hidden-force term and the
  drag terms. What it states is free fall, with free fall's numbers."
- Changes claim/equation/value/output/code: **no**.
- Confidence: high.

## MD6 7.2, Limits "a finer grid gives a different count but the same choice of experiment" (l. 433–435)

**Classification: unfounded review finding.** The statement is true. The record's
concern was that it is untested.

- Recomputed by setting `latent_lab.FORCES` and `DRAGS` to finer grids over the same
  range (`md6.py`):

  | grid | rivals of the record | chosen experiment | rivals after |
  |---|---|---|---|
  | 5×4 (lesson) | 20 | mass 0.2 kg, 2.0 s | 0 |
  | 9×9 | 81 | mass 0.2 kg, 2.0 s | 0 |
  | 21×21 | 441 | mass 0.2 kg, 2.0 s | 0 |
  | 41×41 | 1681 | mass 0.2 kg, 2.0 s | 6 |

  The maximal spread is 1600 σ every time.
- Reason: every law of the grid is consistent with the record (20 of 20). The spread at
  a setting is max − min of the predictions, which the extreme laws (corner values of
  force and drag) fix. Every refinement over the same range contains those corners, so
  the choice cannot change. The 41×41 row also shows what the reader asked about "0
  survive": the zero is a property of the coarse grid.
- Affected: nothing needs to change. Optionally add a clause of reason ("the choice is
  set by the extreme laws of the grid, which a finer grid keeps"). It holds only for
  refinements over the same range.
- Changes: **no**.
- Confidence: high for refinements of the same range. A grid that extends the range
  would change the corners.

## MD8 7.1, design 2 scores 25.4 against a threshold of 25 (`agents-llm/04-an-experimental-design-agent/index.qmd` l. 175–177)

**Classification: wording too wide.**

- Rendered output: "one low speed, several times: score 0.000663 / several times near
  the calibration run: score 25.4 / several start speeds at one time: score 472 /
  threshold: 25".
- Prose: "The first two designs measure where the models agree …"
- The lesson's own rule (l. 88–90): "A score below the threshold of 25 means the
  measurements cannot tell the models apart". Design 2 is above it. The models agree
  exactly only at t = 2 s, which is one of design 2's four times; at 1.5, 2.5 and 3 s
  they part slightly. So design 2 does not measure only where the models agree. It
  clears the noise-free threshold by 0.4.
- Rough estimate (mine, not computed by the build): with noise the observed difference
  scatters by about 2√25 ≈ 10. Such a design reaches 25 only about half the time.
- Affected: prose.
- Smallest correction: "The first design measures where the models agree. The second
  measures around the point where they are made to agree: it reaches the threshold
  only just, with no margin for the noise. The third …"
- Changes claim/equation/value/output/code: **no**.
- Confidence: high on the contradiction. The "about half the time" is an estimate and
  should not go on the page uncomputed.

## MD8 4.2, "The 25 comes from the noise and the degrees of freedom" (exercise solution, l. 510–512)

**Classification: confirmed error** (a stated origin that the code and plan do not support).

- `src/pbc/agents/design_lab.py` l. 48: `THRESHOLD = 25.0  # chi-square difference
  that counts as telling the models apart`. This is a bare constant.
- `.agents/plans/128-autonomous-experimental-design.md` l. 14, 28: "a chi-square
  threshold of 25", "fixed in the code before the runs". No derivation is given.
- `design_score` (`src/pbc/agents/design.py` l. 192–211) and the judge compare a
  χ²-difference to `design.threshold` directly.
- The χ² is already in units of the noise, so the threshold does not depend on the
  noise. Nothing uses degrees of freedom to set it. (Δχ² = 25 = 5² reads like a
  "five-sigma" convention, but no source says so. MD10 itself later calls it "a fixed
  number".)
- Affected: exercise solution prose.
- Smallest correction: "The 25 was fixed in the code before any run, as a convention,
  and the slow rig simply does not reach it." Add the 5² reading only if the author
  confirms it was the reason.
- Changes claim/equation/value/output/code: **no**.
- Confidence: high that the sentence is unsupported. Uncertain what the author's
  intended rationale was.

## D3 7.1, "the agent read it off its readings at a single distance" (`agents-llm/07-a-modified-force-law/index.qmd` l. 256–260)

**Classification: confirmed error.**

- Recorded message (`replay.json`, step 2): "The strength k is F*d^2.5/m, which is 12.0,
  12.04 and 12.2 across the three distances, so about 12.05." The claim is 12.05 with
  exponent 2.5.
- Recomputed from the replayed readings (`d3.py`; σ = 0.02):

  | d (m) | m (kg) | F | F·d^2.5/m |
  |---|---|---|---|
  | 1 | 1 | 12.0041 | 12.004 |
  | 2 | 1 | 2.12805 | 12.038 |
  | 4 | 1 | 0.38230 | 12.234 |
  | 1 | 4 | 47.9577 | 11.989 |

  - Free fit: k = 11.9903 ± 0.0049, p = 2.4933 ± 0.0128. The claim minus the fit is
    **12.31 standard errors** in k, matching the page, and 0.53 in p.
  - A strength read at the single distance 1 m (12.004 or 11.989, mean 11.997) would lie
    1.3 standard errors from the fit. It would not be "many".
  - The average over three distances at p = 2.5 is 12.09 (+21 standard errors). The
    claim 12.05 lies between the two.
  - The cause is the rounded exponent used at the far distances. At 4 m, 4^(2.5−2.4933)
    = 1.009, which raises that reading's k by about 0.9 %.
- Affected: prose after the agent-readings tables (not a claim span).
- Smallest correction: "the agent averaged F d^2.5/m over its three distances with its
  rounded exponent, and the far readings, where the rounding matters most, pulled it
  up; it lies many standard errors from the fit."
- Changes claim/equation/value/output/code: **no**.
- Confidence: high.

## D4 1.1, Cavendish (`agents-llm/14-discovering-gravity/index.qmd` l. 41–43)

**Classification: confirmed error** (on general knowledge; the repository's register
does not cover it).

- Repository: `site/references.yaml` (the register of ADR 009) has no entry for
  Cavendish, torsion, or 1798. `git grep -i cavendish` finds only this lesson. The
  register does not settle it.
- General knowledge, marked as such (H. Cavendish, "Experiments to determine the
  density of the Earth", Phil. Trans. R. Soc. 88, 469 (1798); standard histories):
  - A torsion balance with a rod of about 1.8 m carrying two small lead balls of about
    5 cm diameter and about 0.73 kg (1.61 lb) each.
  - Two large lead balls of about 30 cm diameter and about 158 kg (348 lb) each,
    brought near them. That makes four balls in all.
  - Force between a large and a small ball at about 0.23 m: G·158·0.73/0.23² ≈ 1.5 × 10⁻⁷
    N ≈ **0.15 µN**.
- So "two lead balls" is too few. "The masses were a few kilograms" is wrong: they were
  under 1 kg and about 158 kg. "A few tenths of a micronewton" is high by about 2: it
  was about one or two tenths. The "Weighed the Earth" phrase is the customary one.
- One more observation, not in the record: "From that one laboratory number, and
  Newton's law, follow the mass of the Earth and the periods of the planets" is wider
  than true. The planets' periods are observed. With G they give the Sun's mass.
  Wording too wide, optional.
- Affected: introduction prose.
- Smallest correction: "Cavendish weighed the Earth with a torsion balance: small lead
  balls of under a kilogram, pulled by large ones of about 160 kg. The force between
  them was a fraction of a micronewton." Optionally: "… the mass of the Earth, and from
  the periods of the planets the mass of the Sun".
- Changes claim/equation/value/output/code: **no**.
- Confidence: high on the masses and the count of balls. Medium on the exact force:
  it depends on the separation taken, but the order (10⁻⁷ N) is sure.

## D5 4.1, "one configuration could in principle determine them" (`agents-llm/15-unknown-physical-worlds/index.qmd` l. 97–99; exercise 2 solution l. 398–400)

**Classification: confirmed error.**

- Model (`accelerations_of`, `src/pbc/discovery/worlds.py` l. 83–94): three bodies in
  2-D with masses known. The six acceleration components are linear in the three pair
  forces f_ij = k_ij r_ij^(−p), so the map (k12, k13, k23, p) → 6 accelerations factors
  through ℝ³ and has rank ≤ 3. Equivalently, Σ m_i a_i = 0 (two relations) and
  Σ m_i x_i × a_i = 0 (one relation) leave three independent numbers.
- Numerics (`d5.py`):
  - Jacobian 6×4 at three random non-collinear configurations: singular values, e.g.,
    [0.529, 0.184, 0.120, **0.000**], so **rank 3**.
  - Two configurations stacked give rank 4.
  - Explicit degeneracy: change p from 2.4 to 3.0 and set k_ij → k_ij r_ij^(3.0−2.4).
    The accelerations differ by at most 2.8 × 10⁻¹⁷.
  - Momentum and angular-momentum sums are 0 to machine precision.
- One configuration cannot determine the exponent for any noise level. The page's next
  sentences in fact need two configurations at different distances. Exercise 2's
  conclusion ("two configurations already over-determine it") is right: 6 independent
  numbers for 4 unknowns, generically. Its reason ("Each configuration returns six
  numbers") is not.
- Affected: explanation prose and exercise 2 solution prose. The equation itself is
  correct.
- Smallest correction:
  - Explanation: "Six numbers come back per configuration, but they hold only three pair
    forces, one per pair, so one configuration cannot separate the couplings from the
    exponent; two at different distances can, and in practice the noise calls for
    several."
  - Exercise: "each configuration gives three pair forces, so two give six for four
    unknowns".
- Changes claim/equation/value/output/code: **no**.
- Confidence: high.

## NT 4.1, "The signal is buried" (`agents-llm/10-equations-from-noisy-trajectories/index.qmd` l. 204–209)

**Classification: confirmed error.** The mechanism stated is not what loses the
equation at 0.001 m.

- Prose: at 0.001 m the second difference has a noise of about 24 m/s² against an rms
  acceleration of 1.6. "The signal is buried, and the least squares fit attributes the
  noise to whichever term it correlates with: the damping term, the smallest, is lost
  first."
- Implementation: `sparse_regression` (`src/pbc/discovery/equations.py` l. 160–187)
  drops a term when |scaled coefficient| < THRESHOLD (0.02) × **rms of the measured
  acceleration**. Damping is 0.3 (`discovering_differential_equations.py` l. 40).
- Recomputed with the lesson's data (`nt.py`, `nt2.py`; four orbits, 3996 samples, ten
  seeds):

  | noise (m) | rms of noisy a (m/s²) | 0.02 × rms | damping term's size, 0.3 × rms(v) | damping coefficient, full library, mean ± sd | terms kept |
  |---|---|---|---|---|---|
  | 1e-4 | 3.2 | 0.064 | 0.31 | −0.300 | x, v |
  | 3e-4 | 7.6 | 0.153 | 0.31 | −0.299 ± 0.003 | x, v (10/10) |
  | 1e-3 | 24.6 | 0.49 | 0.31 | **−0.300 ± 0.011** (max rel. err 5.0 %) | **x only** (10/10) |
  | 3e-3 | — | — | — | −0.310 ± 0.058 (max 30 %); c_x −4.95 | — |

- At 0.001 m the fitted damping coefficient is still essentially right. The term is
  removed because the threshold scales with the noise-inflated rms of the target:
  0.31 < 0.49 at 0.001 m, and 0.31 > 0.15 at 0.0003 m.
- The large per-sample noise does not bury the coefficient because second-difference
  noise alternates in sign from sample to sample. Its spectrum vanishes at low
  frequency, so it nearly averages out of a fit against smooth regressors: a scatter of
  0.011, not the white-noise estimate of about 0.6.
- Only at 0.003 m do the coefficients themselves fail. That comes from the variance and
  from the errors-in-variables bias of the x column, whose noise correlates with the
  noise of a: cov = −2σ²/Δt².
- This answers the reader's question about 0.0003 m. There the damping term's
  contribution is twice the threshold.
- Affected: explanation prose. "The damping term, the smallest, is lost first" is true.
- Smallest correction: "The noise of the second difference changes sign from sample to
  sample and largely averages out of the fit, so the coefficients stay close. But the
  regression drops a term whose contribution is below 2 % of the root-mean-square of
  the measured acceleration, and the noise has raised that from 1.6 to about 25 m/s²:
  the damping term, the smallest, falls below it first. At larger noise the
  coefficients themselves go wrong." The numbers 1.6 and 24 are already on the page.
  "25" can stay as "about 24".
- Changes claim/equation/value/output/code: **no** (prose only).
- Confidence: high.

---

## Summary table

| Finding | Classification | Affected | Changes claim/equation/value/output/code | Confidence |
|---|---|---|---|---|
| MD1 8.1 grid "fails" | confirmed error | exercise solution prose | no | high |
| MD2 7.1 "0.6 on each side" | confirmed error | claim span wording (+ l. 432 prose) | claim wording yes; values no | high |
| MD3 2.1 doubled form | unclear explanation | claim span wording | claim wording yes; values no | high |
| MD4 4.2 "about s / dt" | confirmed error | displayed docstring | code (docstring text) yes; behaviour no | high |
| MD5 7.1 dip with noise | unclear explanation | prose / caption | no | high |
| MD5 7.2 offset as the cause | wording too wide | prose | no | high |
| MD6 7.1 sparse = free fall | confirmed error | prose after claim | no | high |
| MD6 7.2 finer grid, same choice | unfounded review finding | none | no | high |
| MD8 7.1 25.4 vs 25 | wording too wide | prose | no | high |
| MD8 4.2 origin of 25 | confirmed error | exercise solution prose | no | high |
| D3 7.1 "single distance" | confirmed error | prose | no | high |
| D4 1.1 Cavendish masses | confirmed error (general knowledge) | introduction prose | no | high (masses), medium (force) |
| D5 4.1 one configuration | confirmed error | explanation + exercise 2 prose | no | high |
| NT 4.1 "signal is buried" | confirmed error | explanation prose | no | high |
| MD10 | no scientific finding raised; nothing checked or proposed | — | — | — |
