# F160 assessment: the method path Law discovery (15 lessons), with the independent scientific check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent scientific check, (3) the three readers' full records. The capstone MD10 reports registered results; nothing is proposed that touches a registered result, rule or number.

## 1. Compact triage summary

**After the independent check** (14 checked: 9 confirmed errors, 2 unclear, 2 too wide, 1 unfounded). Only two corrections touch a claim, in wording; none changes an equation, a value or an executed output.

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| MD2 | Claim: "0.6 on each side" for an interval 40.8 to 42.0 around 41.0 (−0.2 / +1.0) | confirmed error | **claim text** (wording) |
| MD3 | A claim names the same form twice as "its nearest simpler form" (two functions return the same form) | unclear | **claim text** (wording) |
| MD1 | Exercise 1's solution says "the grid fails"; the table above shows the grid recovering the law | confirmed error | prose |
| MD6 | The stated reason why sparse identification fails is wrong: its threshold drops the hidden-force term, the library could express it | confirmed error | prose |
| MD8 | "The 25 comes from the noise and the degrees of freedom": it is a bare constant in the code | confirmed error | prose (an exercise solution) |
| D3 | "The agent read it off its readings at a single distance": the recorded message averages three distances | confirmed error | prose |
| D4 | Cavendish: "two lead balls … a few kilograms": four balls, the large ones about 158 kg (general knowledge; the reference register has no entry) | confirmed error | prose |
| D5 | "One configuration could in principle determine them": the map has rank 3 for 4 unknowns; two configurations are needed | confirmed error | prose, an exercise |
| NT | "The signal is buried" is not why the term is lost: the threshold drops it | confirmed error | prose |
| MD4 | A displayed docstring: velocity noise "about s / dt"; it is 0.71 s/dt | confirmed error | a docstring |
| MD5 | The median error falls as the noise grows: chance on five seeds (40 seeds show no dip) | unclear | one sentence |
| MD5 | The agent's error attributed to its offset alone; most comes from its exponent | wording too wide | prose |
| MD8 | A design scoring 25.4 against a threshold of 25 described as measuring where the models agree | wording too wide | prose |
| MD6 | "A finer grid gives the same choice" | **unfounded: it holds** | none |

**Order (necessary, the owner's decision):** D1 is an extension after the path, yet MD1, MD5, MD7 and MD9 name it as a prerequisite; MD1 refers to MD2 and MD3, which come later; MD4 says "the next lesson" three times and means the lesson without a slot (agents-llm/10), which is outside the path; MD9's exercise sends the learner to D4.

**Generated text that misstates its page (central):** "Replay this recorded agent run" on MD8 (authored examples); MD8's generated live-run command leaves out a required option; MD10's data cards say the figures are made from the data, which neither figure uses.

**Plain errors confirmed on the page:** MD6 a displayed comment cites "lesson A4", which does not exist; MD8 displayed docstrings number the exercises wrongly; MD10 uses rows (a) to (d), "0.5 T", SS, TH-a before defining them and points to a docstring the selection hides; MD5's log-axis tick labels overlap.

**Recurring patterns:** the kind of agent evidence not named in the opening (MD1, MD5, MD6, MD8, MD9, D3, D4, D5); worked examples that end on the stock section "Run the agent yourself", which the generated box repeats; table formatting and whole drawing functions in every agent lesson (code 36 to 46 % of the page in the extensions); the word "the owner" on the page (D3, NT). The capstone MD10 avoids these: it names its evidence at once and is 11 % code.

---

## 2. The independent scientific check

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

---

## 3. The readers' records

---

# F160 assessment: method path "Physical model discovery through active experiments" (law-discovery), part 1 (MD1 to MD5)

Records of 2026-12-09, written against the rubric of 2026-12-09 (sections 0
and 0b govern) and the reader brief with its addendum. Read-only: nothing in
the repository was changed.

**Which lessons, in which order.** `site/curriculum.yaml`, `paths` and
`slots`: the path `law-discovery`, "Physical model discovery through active
experiments", has ten core slots (positions 1 to 10, MD10 the product
capstone) and four extensions (positions 11 to 14: D1, D3, D4, D5,
`extension: true`). The first five in path order, assessed here:

| Position | Slot | Lesson (directory under `site/lessons/`) |
|---|---|---|
| 1 | MD1 | Full, partial, and no prior knowledge under one protocol (`agents-llm/06-prior-knowledge-in-discovery`) |
| 2 | MD2 | Inverse physics: parameters from observations (`mechanics/12-inverse-physics-parameter-discovery`) |
| 3 | MD3 | Symbolic regression: a law from simulated data (`agents-llm/08-symbolic-regression`) |
| 4 | MD4 | Discovering differential equations from trajectories (`agents-llm/09-discovering-differential-equations`) |
| 5 | MD5 | Scientific discovery under measurement noise (`agents-llm/18-discovery-under-noise`) |

Neighbours read: MD1 has no predecessor in the path; MD6 (Hidden forces and
unobserved variables, `agents-llm/19-hidden-variables`) as the successor of
MD5, read in its opening and header. The path introduction
(`site/courses/law-discovery/index.qmd`, generated) was read rendered.

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/...` (built from
commit `094f0c1`) were fetched with curl and turned into text with the
pilot's `extract.py` (executed tables, claim labels, captions, header and
footer). Full-page screenshots with Playwright (Chromium) at 1280 px and
375 px (216 PNGs in `f160-r19/shots/`); clipped parts read: every figure of
MD1, MD2, MD3, MD5 at one width or both, the transcripts of MD1, tables at
375 px. The first desktop pass of MD1 returned a page of 900 px (loaded too
early) and was taken again. The pilot's probe measured page, code and
figure heights and everything that scrolls sideways at 375 px; a second
probe gave figure and table positions. Sources: each `index.qmd` and the
excerpted functions in `src/pbc/mechanics/experiments/` and
`src/pbc/discovery/`.

**Measured page balance** (1280 px; "code" is every `<pre>`, which on MD1
and MD5 includes the recorded model messages and the shell commands, so
their code share overstates the listings):

| Lesson | Page height (1280 / 375 px) | `<pre>` blocks / lines | Code share of height | Figures / share | Sideways at 375 px |
|---|---|---|---|---|---|
| MD1 | 27 967 / 41 318 | 37 / 330 | 39 % | 3 / 3.5 % | 1 display equation (600 px in 318); tables d2-scores 581, d2-probe-fits 685, d2-baselines 534, tank-conditions 672 |
| MD2 | 27 044 / 35 755 | 35 / 434 | 47 % | 3 / 5.4 % | tables recovery 584, rlc-recovery 724, injection 466, degenerate-masses 353 |
| MD3 | 26 723 / 34 164 | 23 / 483 | 48 % | 3 / 4.3 % | tables pareto 418, held-out 572, noise-sweep 553, grammars 580, grammar-noise 352 |
| MD4 | 19 721 / 26 868 | 21 / 268 | 38 % | 3 / 6.4 % | display equation (central differences) 392; state table 618 |
| MD5 | 29 683 / 42 423 | 29 / 391 | 37 % | 2 / 3.6 % | six tables, 518 to 654 |

---

## Group and site findings

Site findings already known (one line each; solved centrally):

- **S1. Header course count.** All five headers say "Course: Classical mechanics, lesson 24 (25, 26, 27, 28) of 56" above "MD1, number 1 of the 10 slots of the path"; the course count is the front matter's `course: mechanics`. Confirmed.
- **S2. Previous/Next follow the strand `order`.** MD1: Previous "Discovering a force law with controlled probes" (D1), Next "Unlearning a familiar law" (D3); MD2: "Gravitational-wave strain lab" / "Double pendulum and chaos"; MD3: Previous D3; MD4: Next "Equations from noisy trajectories" (not in the path); MD5: Previous "A prediction and its explanation". Only MD3 to MD4 and MD5 to MD6 match the path. Confirmed.
- **S3. Opening far down on a phone.** The first paragraph starts at 2 153 to 2 245 px at 375 px on all five (probe). Confirmed.
- **S4. Wide tables scroll sideways at 375 px, caption cut inside the box.** Instances in the balance table; the one that hurts most is MD1's d2-scores, whose "outcome" column (the verdict) is off-screen (`shots/c_md1_tab_phone.png`). Confirmed.
- **S5. Older figure style.** MD1 Figure 1 (`draw_condition_errors`: `figsize=(6.4, 3.6)`, hex colours) has labels a few pixels high at 375 px (`shots/c_md1_fig1_phone.png`); every other figure of the five uses `figure_style`. Confirmed.
- **S6 (new, observation).** Slot titles differ from lesson titles in the slot row and the curriculum: MD1 slot "Unknown systems, priors, and competing models" for "Full, partial, and no prior knowledge under one protocol"; MD2 "Parameter discovery and system identification" for "Inverse physics: parameters from observations"; MD5 "Noise, uncertainty, and identifiability" for "Scientific discovery under measurement noise". Class E (curriculum), optional.

Group findings (recorded once; the lesson records point here):

**G1. The path order and the lessons' dependencies disagree (necessary).**
- **Weakness:** Sequence not connected; prerequisite outside the path's order. The path introduction says MD1 "comes first because it sets the frame for the whole path", and that the optional extensions "sit after the path and are not part of it". Yet MD1 and MD5 name the extension D1 (position 11) as their only path prerequisite, and MD1 leans on MD2 and MD3, which come after it.
- **Evidence:** MD1 front matter `prerequisites.lessons: [black-box-force-law, harmonic-oscillator]`; MD1 "The score. As in the force-law lesson, the held-out error is …"; "the fitting helper of the inverse-physics lesson" (MD2); "the grammar of the symbolic-regression lesson" and "as one gravity said nothing about the gravity in the symbolic-regression lesson" (MD3, which a path reader meets two lessons later). MD5 `prerequisites.lessons: [black-box-force-law]`; "the central force of the lesson on black-box force laws".
- **Action (E, central):** The owner decides either the path order (D1 before MD1, or MD1 later) or the prerequisites; then (A) in MD1 the sentences that presume MD2 and MD3 state their point in place (e.g. "with one gravity in every row, the exponent of the gravity is free, and so here is the exponent of the diameter") instead of pointing back to a lesson not yet read.
- **What stays:** The lessons' content, the path introduction's sequence prose until the decision.
- **Priority:** necessary. **Status:** confirmed (front matter, curriculum, and introduction read).

**G2. The kind of evidence is not stated at once in the two agent lessons (desirable).**
- **Weakness:** Evidence kind not stated at once (authoring rubric, "The provenance of an AI lesson").
- **Evidence:** MD1 opening: "The same model probes the same spring three times under the Discovery evaluation protocol"; MD5 opening: "This lesson gives a language model the central force …". Neither says that the runs are recorded Claude Code sessions replayed by the build; that comes first at the transcripts ("Recorded run. The model messages below were recorded from claude-sonnet-5-5 in a Claude Code session …") and in Limits ("The recordings are not API runs"). The path introduction says it plainly ("transcripts written in a Claude Code session and stored with the lesson").
- **Action (A):** One clause in each opening: the runs shown are recorded sessions of a Claude model, replayed and scored again by the build, not live calls.
- **What stays:** The Limits paragraph and the run displays.
- **Priority:** desirable. **Status:** confirmed.

**G3. Table formatting on the page (desirable).** In all five lessons an experiment function is shown whole although most of it is the `experiment.table(...)` call: rows, formats, and a caption the rendered table repeats directly below. Pure formatting: MD1 `tasks`, `score_table`, `beside_the_baselines`; MD2 `rlc_sensitivity`; MD5 `score_table`, `beside_the_baselines`, `the_failure_analysis`, `the_degradation`. Mixed (computation and table): MD1 `probe_fits`, `the_agents_budget`, `tank_conditions`; MD2 `recovery`, `rlc_in_two_domains`, `injection`, `short_record`, `below_resonance`; MD3 `clean_search`, `held_out`, `noise_sweep`, `grammars`, `more_samples`; MD4 `discover`, `one_orbit`, `pendulum`; MD5 `the_baselines`, `the_agents_readings`. **Action (B):** exact selections of the computing lines, the table behind "Full function"; pure formatting functions replaced by their Source link. **What stays:** every computing line named in the lesson records below. **Status:** confirmed (read in source).

**G4. One-line selections of `run()` (optional).** MD1, MD2 and MD5 show a generated header "def run():" with one to three selected lines between two omissions ("Lines 451 to 463 are not shown"; MD1 shows only `runs = {c: replay_run(NAMES[c], LESSON) for c in CONDITIONS}`). The block tells the reader only that the runs are replayed, which the run display says in words. **Action (B):** replace by the sentence and the "Full function" link. **Status:** confirmed.

**G5. Drawing code on the page (desirable).** Every `draw_*` function is shown whole except MD4's `draw_missing_state`, which is already a "Figure source" link: MD4 shows the pattern the others can follow. Two drawing functions hold a transformation the reading depends on: MD2 `draw_profiles` floors the chi-square at `1e-3` (not stated; MD2 6.1) and MD4 `draw_singular_values` floors at the axis (stated in legend and caption). **Action (B):** `source_link(..., figure=True)` under each figure, after the floor of MD2 is stated in its caption. **Status:** confirmed.

**G6. The conclusion stands inside Limits (optional).** MD2, MD3 and MD4 end Limits with an "In plain words: …" paragraph that is the lesson's conclusion; the worked examples end on a result or a table. The paragraphs are good; the voice guide places a conclusion as the last prose before Limits. **Action (C):** move each "In plain words" paragraph to the end of the worked examples, where it answers the opening question before the limits are listed. **What stays:** the wording. **Status:** confirmed.

---

## MD1, Full, partial, and no prior knowledge under one protocol (`site/lessons/agents-llm/06-prior-knowledge-in-discovery/`)

- **Slot:** MD1, path position 1 of 10. Header: "Classical mechanics, lesson 24 of 56" (S1).
- **Archetype:** AI agent or evaluation (main), with a scripted model-free study of priors (the towing tank) as a second half.
- **Earlier revisions under the principles:** none. Written in F146 (#573, 2026-11-20, after F116) from the D2 lesson of F66; not revised under F115/F116, F165 to F169, F175, F176.
- **Central question:** Does telling an agent the form of the law help it recover the law, and how must the comparison be built so that the answer means something?
- **Answer:** With one protocol in which only the task text differs, one run per condition cannot rank the conditions; in these three runs every run's readings supported a recovery and the agents' own estimates decided the outcome. A prior pays most where the design leaves the data thin (one sphere), and it is a bet that loses when it excludes the true law (the unknown fluid).

### 1. Introduction

No finding apart from G2. "Does it help an agent to be told what kind of law it is looking for? The question sounds easy and is easy to answer badly. … A fair comparison changes **one** thing." raises the question and the stake in four sentences; the third paragraph adds the second question ("did the readings each run collected contain the answer, whatever the agent concluded from them?"), which the lesson then answers.

### 2. Language

**Finding 2.1**
- **Weakness:** Internal process wording on a learner page.
- **Evidence:** Assumption 3: "The owner of the project set this as a condition of the lesson, and a cell below checks it."
- **Action (A):** "This is the condition of a fair comparison, and a cell below checks it."
- **What stays:** The assumption and the fairness check.
- **Priority:** desirable. **Status:** confirmed.

### 3. Physical intuition

No finding. "Where to probe" gives the idea before any run: "An error δω in the frequency shifts the phase by t δω, which grows with time. So a reading at a late time constrains ω more than an early one", with the honest catch of the arccosine branches. The idea returns in the interpretation of the partial run and in exercise 2.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined equation that scrolls at phone width (pointer `\qquad`, here also `\Longrightarrow`).
- **Evidence:** "m ẍ = −kx, \qquad x(0)=A … \Longrightarrow x(t) = A cos(ωt), ω = √(k/m)": 600 px in a 318 px column at 375 px (probe).
- **Action (B):** Two lines: the equation with its initial conditions, then the solution (or an `equation-pair`).
- **What stays:** The equation.
- **Priority:** optional. **Status:** confirmed.

### 5. Displayed code

Pointers G3 (`tasks`, `score_table`, `beside_the_baselines` pure formatting; `probe_fits`, `the_agents_budget`, `tank_conditions` mixed), G4 (`run`), G5 (`draw_condition_errors`).

**Finding 5.1**
- **Weakness:** Repetition of a listing.
- **Evidence:** `random_design` is shown in the module region before `route` (Before the first probe) and again, whole, in the solution of exercise 3.
- **Action (B):** In the solution, one sentence pointing to the listing above, then `own_probes`.
- **What stays:** The module region with the three designs.
- **Priority:** optional. **Status:** confirmed.

Kept and well chosen: `fairness` (the build's check that only the task text differs, on which the comparison rests), `probes`, `fit_probes` (the multi-start fit with its guard), `score_transcript` (the per-message limit and the refused calls), `search` and `route` of the tank.

### 6. Figures

Figure 1: old style (S5). Figure 2, the towing tank as a system, follows the diagram guidance: four elements, solid "set" and dashed "read" arrows with a legend line, the fluid inside the boundary as text, the sentence after it says "The sketch shows no result" (`shots/c_md1_fig2_desk.png`). Figure 3 tells the conditions apart by colour and hatch on a log axis with the tolerance. No further finding.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Three run displays without their condition (block without a purpose for the reader).
- **Evidence:** "The three recorded runs": three "Recorded run" displays follow one another with no label of full, partial, or none (`result.display("run-full")`, `"run-partial"`, `"run-none"` with no text between, `index.qmd` l. 198 to 211; `shots/MD1-desk-06.png`). The interpretation later relies on it: "The partial agent averaged estimates from early and late times with equal weight".
- **Action (A):** A short lead before each display ("Told the form of the motion (full):", and so on).
- **What stays:** The displays, the transcripts, the recomputed results.
- **Priority:** necessary. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** A model's statement about its own result left unremarked (model claim and record side by side).
- **Evidence:** Partial run, step 4: "I used 10 of the 20 probes. … The submission was accepted and returned a score of 1.0." The scored record says 8 probes and 2 refused, and "submitted = 1" is the acknowledgement, not a score. The page says only "Each run sent more calls in its first message than the harness runs, and the extra calls were refused".
- **Action (A):** One sentence after the transcripts: the agents' accounts of themselves (ten probes, "a score of 1.0") differ from the record (eight probes; the build, not the agent, scores), which is why the build scores from the tool calls.
- **What stays:** The transcripts and the score table.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.3**
- **Weakness:** No conclusion that answers the opening question; a limit of the second half stated only in an exercise solution.
- **Evidence:** The spring half ends on "Run the agents yourself"; the tank half ends on "These two runs are not evidence that one condition is better … The lessons on black-box force laws and on unknown physical worlds go further". The best answer of the lesson, "Prior knowledge is worth most where the data are thin, and it is a bet", sits mid-paragraph. Limits cover only the spring; that the simulated tank keeps the drag coefficient constant beyond the Reynolds numbers it covers (so a judge's extrapolation in speed and diameter holds by construction) is said only in the solution of exercise 3.
- **Action (A):** End the tank section with a short paragraph that answers the opening question for both halves (the spring: the readings sufficed, the reasoning decided; the tank: a true prior replaces a missing variation, a false one excludes the answer). Add one Limits item for the tank (one seed, twelve probes, a drag coefficient held constant by the simulation).
- **What stays:** Both claims and their numbers; the hedge "whether a prior helps depends on whether it is true".
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

**Finding 8.1 (SCIENTIFIC)**
- **Weakness:** The solution's text contradicts its own table (a wrong quantitative statement in prose).
- **Evidence:** Exercise 1 solution: "With the agents' number of probes the grid fails and the random settings recover the law here. The grid's fit is consistent with the noise and still wrong: … an alias …". The executed table directly above it: "grid + least squares, 8, 0.00419, yes"; "random + least squares, 8, 0.023, yes". The grid recovers the law, with the smaller error. The prose is typed by hand (`index.qmd` l. 539 to 545), and the exercise text types "the same 8 probes" by hand as well.
- **Action (A, scientific flag):** Rewrite the paragraph from the table (both recover; with 8 probes the grid's error is still within the tolerance), and drop the alias explanation unless a run shows it; take the 8 from the executed value. Check first whether an earlier build gave the failing grid (implementation and rendered result).
- **What stays:** The table and its numbers.
- **Priority:** necessary. **Status:** confirmed (the contradiction is on the rendered page).

Exercises 2 to 4 differ in kind (a phase estimate, a design of one's own, a world where the prior is false) and each tests a central idea; exercise 4 is the best of the lesson.

### 9. Connections

G1 applies here most: position 1 of the path, prerequisite D1 (an extension after the path), and three sentences that presume MD2 and MD3. The introduction's sentence about MD1 ("sets the frame for the whole path: the same task under three conditions …") holds for the spring half; the towing-tank half (boundary, variables, candidates, prior) is not mentioned in the introduction. Observation, no separate action.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The longest stretch is the three transcripts.
- **Evidence:** "Worked examples" runs from 8 041 to 19 012 px on desktop (11 000 px), of which the three transcripts with their repeated recomputed readings fill roughly 5 000 px before the first score.
- **Action (C):** Show the full run as the first display and the other two collapsed with their condition named (7.1), keeping the step messages visible; executed output unchanged.
- **What stays:** All three runs and their recomputation.
- **Priority:** optional. **Status:** confirmed.

Balance: 27 967 px desktop, 41 318 px phone, `<pre>` 39 % (transcripts included), figures 3.5 %. The order on screen is the order of the argument within each half.

**Reading pleasure:** The first paragraph and "Where to probe" read like a good physics argument, and exercise 4 lands the point with a pleasant twist; the page is long and the two halves feel like two lessons, and the three unlabelled transcripts make the middle tiring.

**Keep:** "A fair comparison changes **one** thing"; the fairness table checked by the build; "did the readings each run collected contain the answer"; the claim-minus-fit column in standard errors; the conceptual diagram of the tank; "Prior knowledge is worth most where the data are thin, and it is a bet"; exercise 4 with the refusal to claim as "the honest outcome of a wrong prior".

---

## MD2, Inverse physics: parameters from observations (`site/lessons/mechanics/12-inverse-physics-parameter-discovery/`)

- **Slot:** MD2, path position 2 of 10. Header "Classical mechanics, lesson 25 of 56" (S1).
- **Archetype:** model or simulation (main), with a measured-data case (GW150914) at the end.
- **Earlier revisions under the principles:** F171 (the figure language, 2026-11-17). Content features F23, F117, F146 (RLC section); not revised under F115/F116 or F165 to F176 otherwise.
- **Central question:** When a fit returns numbers, how do you know that the data determine them, that the model is right, and that the stated error is the real one?
- **Answer:** Check the procedure on synthetic data of known truth (bias, scatter against stated error, coverage); look for parameters that enter only as a combination (flat profile, singular Jacobian) and for structure in the residuals; and for measured data quote the scatter that an injection of a known signal shows, which for GW150914 is larger than the profile interval.

### 1. Introduction

No finding. "That is an inverse problem, and it is harder than it looks for a reason that no amount of computing removes: a fit always returns numbers." The second paragraph lists the checks in order, but each with its reason ("two ways a fit can converge and mean nothing"); one sentence of map is what the reader needs here.

### 2. Language

**Finding 2.1**
- **Weakness:** Internal planning wording on a learner page.
- **Evidence:** Limits: "No agent is part of this lesson. The roadmap allows an agent that proposes fits; it is not built here, and the helpers do not depend on one."
- **Action (A):** "No agent is part of this lesson; the helpers are plain programs, and an agent that used them would be judged by the same checks."
- **What stays:** The statement that no agent is used.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The spring constant and the mass "enter only as the ratio k/m", the circuit's step response "is a ratio of voltages, and nothing in it carries the scale of an impedance in ohms: double R and L and halve C, and the response is the same" (checked: α = R/2L and LC unchanged), and the L–C anticorrelation is explained by "keeps the product LC, and with it the resonance, in place".

### 4. Mathematics

**Finding 4.1**
- **Weakness:** A formula given only in code.
- **Evidence:** The step response 1 − e^(−αt)(cos ω_d t + (α/ω_d) sin ω_d t) and ω_d appear only inside `step_by_rates`; the prose says the response "depends on the element values only through two combinations" and shows α and ω0.
- **Action (A):** Write the response once as an equation with ω_d = √(ω0² − α²) before the listing.
- **What stays:** `step_by_rates`, the claim.
- **Priority:** optional. **Status:** confirmed.

The chirp-mass pairs (`degenerate_masses`, M = 𝓜 (1+q)^(6/5) / q^(3/5)) check out.

### 5. Displayed code

Pointers G3 (`recovery`, `rlc_in_two_domains`, `rlc_sensitivity`, `injection`, `short_record`, `below_resonance`), G4 (`run`), G5 (`draw_profiles`, `draw_residuals`).

**Finding 5.1**
- **Weakness:** Long listing that repeats an earlier lesson's pipeline.
- **Evidence:** `strain_fit` (39 lines, "The chirp fitted to the committed strain of GW150914, as in the strain lesson"): reading, cutting, whitening, the correlation lag, the noise estimate, `fit_chirp`. The new content of the section is the injection, not this pipeline. `band_spread` (23 lines) likewise.
- **Action (B):** A sentence naming the steps with their Source link; keep visible the `noise_sigma` window and the `mc_grid`, on which the stated interval depends.
- **What stays:** `injection`, `noise_correlation`, `degenerate_masses`.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2 (pointer, optional)**
- **Weakness:** Six module regions of two to eight constants, each framed by two "(...) Lines … are not shown" markers.
- **Evidence:** `NAMES/TRUTH/SIGMA/t`; `K_TRUE…`; `RLC_…`; `BAND, WINDOW`; `TRUTH_MC, CENTRES`.
- **Action (B):** Keep those that state an assumption (the noise, the band, the window, the injection centres); state the rest in the sentence that uses them.
- **Priority:** optional. **Status:** confirmed.

Kept: `profile` whole (61 lines): it is the method, and its convergence guard ("one such point can open or close the interval") is a guard the conclusion rests on; `damped`, `spring_mass`, `step_by_rates`, `impedance_parts`, `noise_correlation`, `two_runs`.

### 6. Figures

**Finding 6.1**
- **Weakness:** A transformation inside the drawing function, not stated.
- **Evidence:** `draw_profiles` plots `np.maximum(chi2 - chi2.min(), 1e-3)`. The lower panel is a line on the bottom of the axis at 10⁻³ (`shots/c_md2_fig1_phone.png`), while the text says the rise is "0.00"; a reader reads a value of 10⁻³.
- **Action (B):** Add to the caption "values below 10⁻³ are drawn at 10⁻³", as MD4's Figure 2 does; then the listing can become a link (G5).
- **What stays:** The figure, the floor, the alt text.
- **Priority:** desirable. **Status:** confirmed.

Figures 2 and 3 work: residuals in units of the noise with a stated meaning, the impedance fit with its residual panel and a band of two (`shots/c_md2_fig3_desk.png`).

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, wording only)**
- **Weakness:** A claim label summarises an asymmetric interval as symmetric.
- **Evidence:** "The fit gives a chirp mass of 41.0 solar masses with a profile interval of 40.8 to 42.0"; the claim label: "a detector-frame chirp mass of 41 solar masses with a profile interval of 0.6 on each side". The interval is −0.2 / +1.0.
- **Action (E, wording only):** "with a profile interval from 40.8 to 42.0 (a half-width of 0.6)".
- **What stays:** Every number; the comparison with the injection scatter.
- **Priority:** desirable. **Status:** confirmed (both statements on the rendered page).

Otherwise no finding: every result says what kind it is (synthetic recovery "is a necessary check and not a sufficient one"; the injection "four stretches are a demonstration and not an estimate"), and the measured case states its uncertainty in layers.

### 8. Exercises

No finding. Three of different kind (a short record, a changed experiment, a sweep below the resonance), each on the central idea that the measurement, not the fit, decides what is determined; "Changing the experiment gave the fit what it lacked."

### 9. Connections

No finding in the text beyond G1: MD3 opens from this lesson by name. The lesson does not name MD1, which used its fitting helper; no link is forced.

### 10. The rendered page

No further finding. Balance: 27 044 px desktop, 47 % code, figures 5.4 %; at 375 px four tables scroll (rlc-recovery 724 px in 318). The order on screen is the order of the argument.

**Reading pleasure:** The prose is among the best of the group, plain and confident ("the data are as happy with a spring constant of 1 as of 10"); the page is heavy with listings, and the GW section in particular asks the reader to pass two long pipeline listings before the injection that is its point.

**Keep:** the opening's "a fit always returns numbers"; the coverage table; "a single number of the pair is not a result"; "It is a change to the experiment, not to the fit"; the three-part rule "a good fit and nothing left in the residuals and the data determine the parameters"; the RLC section and its L–C correlation; the injection paragraph; "In plain words" (G6).

---

## MD3, Symbolic regression: a law from simulated data (`site/lessons/agents-llm/08-symbolic-regression/`)

- **Slot:** MD3, path position 3 of 10. Header "Classical mechanics, lesson 26 of 56" (S1).
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none (F67; F146 added the grammar section).
- **Central question:** Can a plain search over formulas recover the period law of a pendulum from simulated data, and when can it not?
- **Answer:** Yes, the simplest consistent power law is T = 6.286 √(L/g), the small-angle law; but only within the probed region (14 % off at 1.5 rad), not when the gravity does not vary (nine forms tie), not when the law is outside the grammar, and not above a noise that can be predicted in advance (about 23 %), and a richer grammar loses it sooner.

### 1. Introduction

No finding. "The inverse-physics lesson started from a model and asked for its parameters. Here the model itself is unknown." then "A method that cannot find a law we know from data we made has no business being trusted with a law we do not know." The evidence kind is stated at once ("No language model is used in this lesson").

### 2. Language

**Finding 2.1 (SCIENTIFIC, wording only)**
- **Weakness:** Repetition inside a claim label (generated wording that doubles when two values coincide).
- **Evidence:** "the quarter grammar loses the law at a lower noise than the half grammar, most often to L^(1/2) g^(-1/4), its nearest simpler form L^(1/2) g^(-1/4), as the predicted noise of that form …" (`index.qmd` l. 407 to 408: `quarter-lost-to` and `quarter-rival`).
- **Action (E, wording only):** "most often to its nearest simpler form, L^(1/2) g^(-1/4)", with a test that the two values agree (else the original two clauses).
- **What stays:** The claim, its scope, its numbers.
- **Priority:** desirable. **Status:** confirmed.

### 3. Physical intuition

No finding. The constant above 2π is explained physically ("a finite amplitude makes the period slightly longer. The correction is smaller than the resolution, so the search cannot see it as a term, but it can see it in the constant"); the Earth-only case gives the units argument in words.

### 4. Mathematics

No finding. The one step that makes exhaustive search possible is shown ("In logarithms … the best constant is the mean of what is left of ln T … Nothing has to be optimised"), the consistency limit is given with its numbers (43.3 for 23 degrees of freedom), and exercise 2 derives the n^(1/4) scaling.

### 5. Displayed code

Pointers G3 (`clean_search`, `held_out`, `noise_sweep`, `grammars`, `more_samples`), G5 (`draw_pareto`, `draw_noise_sweep`: neither computes a value the figure's reading depends on).

**Finding 5.1**
- **Weakness:** Long listing of which a part teaches.
- **Evidence:** "The program": the `Search` dataclass shown whole, 80 lines, including `form`, `forms`, the `reason` string, and the dataclass fields; the rules the lesson uses are `limit`, `complexity`, `chosen`, `rivals`, `pareto`. `grammars` (72 lines) is mostly `experiment.number` calls and two tables around the one loop that matters.
- **Action (B):** Exact selections: in `Search`, `limit`, `complexity`, `chosen`, `pareto`; in `grammars`, the loop of searches and the `noise_floor` call.
- **What stays:** `simulated_period`, `power_law_search`, `noise_floor`, `grammar_step`, `units_filter` (all teach the method or the physics).
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. Three figures in the current style, each answering a stated question: the Pareto front with the limit and the chosen form starred and labelled (legible at 375 px, `shots/c_md3_fig1_phone.png`), the noise sweep with the predicted level, the three grammars.

### 7. Experiments and results

No finding. Each experiment has its question first ("Would a search with fewer operators, or with more, have found the same law?"), a prediction moment ("Before the noise sweep, predict from the last two columns"), and a meaning after ("More operators is not more discovery; each one added has to be paid for with data"). Limits are stated once with their scope.

### 8. Exercises

No finding. Exercise 1 (units as prior knowledge) turns the Earth-only ambiguity into a decision; exercise 2 tests the noise-floor reasoning with a scaling; the self-check's wrong answers are instructive.

### 9. Connections

No finding in the text (opens from MD2; MD4 opens from it). MD1 presumes this lesson's grammar (G1).

### 10. The rendered page

No further finding. Balance: 26 723 px desktop, 48 % code (the highest of the group), figures 4.3 %; at 375 px five tables scroll. The listings of 5.1 are the main weight.

**Reading pleasure:** A pleasure to read: a known answer used as a test, and three honest ways in which "found it" turns out to be more interesting; the long listings in "The program" are the one stretch that reads like documentation.

**Keep:** the opening's "has no business being trusted"; "Simpler is chosen, not proved"; the constant above 2π; the nine Earth-only forms and the Moon at 59 percent; "The search does not offer it as a result, and neither should a reader"; the predicted noise floor; "More operators is not more discovery"; exercise 1.

---

## MD4, Discovering differential equations from trajectories (`site/lessons/agents-llm/09-discovering-differential-equations/`)

- **Slot:** MD4, path position 4 of 10. Header "Classical mechanics, lesson 27 of 56" (S1).
- **Archetype:** model or simulation.
- **Earlier revisions under the principles:** none (F67; F147 added "A state that is not a state").
- **Central question:** Can the equation of motion be read back from a list of positions alone, and when does the data, the library, or the choice of state not settle it?
- **Answer:** Central differences and thresholded sparse regression recover ẍ = −4x − 0.3v and it predicts a start it never saw; but one orbit of an undamped oscillator admits a family of equations (energy conservation makes library columns dependent, visible in the singular values), a law outside the library is only approximated, and a state that lacks a variable yields a plausible wrong equation that a state test exposes.

### 1. Introduction

No finding for the opening ("A camera that tracks a mass on a spring records something else, a list of positions at equal times. Can the equation be read back from that list?"); the reference in its third paragraph is item 9.

### 2. Language

No finding. Varied and exact; "A conserved quantity is such a relation, which is a little ironic: the most important property of the motion hides its equation" earns its place.

### 3. Physical intuition

No finding. "A state is what you need to know to say what happens next" before the coupled masses; after the result: "a single equation in x1 and v1 has no place to store the energy that the true motion passes to the second mass and back."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Joined equation that scrolls at phone width.
- **Evidence:** The central differences for v_k and a_k joined by `\qquad`: 392 px in 318 at 375 px (probe).
- **Action (B):** `equation-pair`.
- **What stays:** Both formulas.
- **Priority:** desirable. **Status:** confirmed.

**Finding 4.2 (SCIENTIFIC, observation)**
- **Weakness:** A factor in a displayed docstring looks loose.
- **Evidence:** `central_differences` docstring: "a noise of standard deviation s in x becomes a noise of about s / dt in the velocity and 2.4 s / dt**2 in the acceleration". For independent noise the central difference gives s·√2/(2 dt) ≈ 0.71 s/dt; the 2.4 (= √6) for the acceleration is exact.
- **Action (E):** Check the docstring against the formula (implementation text only; no number on the page depends on it).
- **What stays:** The function.
- **Priority:** optional. **Status:** unconfirmed.

The derivations that matter are shown: the Taylor reason for second order and the (ωΔt)²/12 error; the rival equation (checked: −5x + x³ + 0.25 x v² is −4x plus x(4x² + v² − 4)/4); the three null directions from multiplying the energy relation by x and v.

### 5. Displayed code

Pointers G3 (`discover`, `one_orbit`, `pendulum`), G5 (`draw_held_out`, `draw_singular_values`). No further finding: `central_differences`, `sparse_regression`, `singular_values`, `state_test` and `two_states` are the method and short; the rival's construction in `one_orbit` is the physics and must stay; Figure 3 already uses "Figure source" (the model for G5).

### 6. Figures

No finding. Figure 2 states its floor ("below 1e-08 drawn at 1e-08" in the legend; "drawn at the floor of the axis" in the caption); Figure 3 tells three curves apart by line style.

### 7. Experiments and results

No finding. Each case has its question first ("An equation is a claim about every start"), the deliberate moment before the state test ("predict what the search returns … an error, a long sum of every term, or a short equation?") has a real choice, and the claim "Only the second points to the cure" interprets three symptoms together.

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** One exercise for three central ideas.
- **Evidence:** One exercise (the pendulum through a polynomial library) tests the library as hypothesis space; the identifiability of one orbit is tested only by the self-check, the state test by nothing.
- **Action (E):** Consider a second exercise on the state (for example, the state test on two masses whose coupling is zero).
- **What stays:** Exercise 1 and the self-check.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

**Finding 9.1**
- **Weakness:** "The next lesson" names a lesson outside the path (wrong cross-reference in path order).
- **Evidence:** Introduction: "The next lesson adds measurement noise, which is where this approach meets its hardest problem"; Assumption 1: "With noise, the derivatives degrade; that is the next lesson"; Limits: "the next lesson measures how weak and compares a smoothing differentiator". The lesson meant is "Equations from noisy trajectories: where differentiation fails" (`agents-llm/10-equations-from-noisy-trajectories`, no slot, shown under "Related"). The next lesson of the path is MD5, "Scientific discovery under measurement noise", which treats a faulty force gauge and has no differentiator.
- **Action (A):** Name the lesson ("the lesson on equations from noisy trajectories, related to this one") in the three places, or say "the related lesson"; check MD5's opening does not need a sentence in turn (no forced link).
- **What stays:** The statements about noise.
- **Priority:** necessary. **Status:** confirmed.

### 10. The rendered page

No further finding. Balance: 19 721 px desktop (the shortest), 38 % code, figures 6.4 %; the state table (618 px) scrolls at 375 px.

**Reading pleasure:** The most compact and lively lesson of the five: each section raises a doubt the previous one left ("That is a hypothesis, not a fact of the data"), and the irony of the conserved quantity is a small delight; the single exercise makes the ending thin.

**Keep:** the camera framing; "The other terms are not merely small: they are absent"; the rival equation that fits one orbit; the singular values as the diagnosis "without guessing the rival"; the state test with its witness pair naming the missing mass; "Recovered is not explained".

---

## MD5, Scientific discovery under measurement noise (`site/lessons/agents-llm/18-discovery-under-noise/`)

- **Slot:** MD5, path position 5 of 10. Header "Classical mechanics, lesson 28 of 56" (S1).
- **Archetype:** AI agent or evaluation (main), with a model-free analysis of identifiability (two explanations).
- **Earlier revisions under the principles:** none (F98; F146 added "Two explanations the readings cannot separate").
- **Central question:** How do noise, an offset of the gauge's zero, and faulty readings each damage a law found from readings, and which remedy does each need?
- **Answer:** Averaging handles noise, a calibration (a null reading, or the offset as a parameter) the offset, a robust fit with a threshold stated in advance the faults; only the calibrated robust fit recovers the law from every gauge, until noise and faults are of one size. A fit that passes can still leave two explanations, and one reading where they disagree (at zero mass) separates them where thousands that agree do not.

### 1. Introduction

No finding apart from G2. "No instrument reads the truth. … Averaging does nothing against an offset; a calibration does nothing against a faulty reading; and a fit that lets one faulty reading pull it can miss the law by more than all the noise together." is a strong opening of the kind the voice guide asks for.

### 2. Language

No finding. "Some failed fits still lie close to the law on the held-out distances: … a claim that happens to land near the truth from a fit that does not is luck, not a result."

### 3. Physical intuition

No finding. "Because the law falls with distance, a constant shift looks to the fit like a slower fall, and the exponent comes out too small."

### 4. Mathematics

No finding. (f/σ)² ≈ 1 100 for a newton against 0.03 N, the bounded influence of the soft L1 loss in exercise 1, and the √n argument of exercise 3 are shown and correct.

### 5. Displayed code

Pointers G3 (`the_baselines`, `score_table`, `the_agents_readings`, `beside_the_baselines`, `the_failure_analysis`, `the_degradation`), G4 (`run`), G5 (`draw_degradation`).

**Finding 5.1**
- **Weakness:** A long central listing shown whole.
- **Evidence:** `calibrated_fit`, 79 lines: the soft-L1 start, the rejection at `REJECT_SIGMAS`, the weighted refit, and the consistency and identifiability verdicts, interleaved with four `BaselineResult` failure returns and their strings.
- **Action (B):** An exact selection of the robust start, the rejection line, the refit loop and the verdict; the bookkeeping returns behind "Full function".
- **What stays:** The `n <= 3` and "too few readings kept" guards may stay as one line each; the threshold line must stay.
- **Priority:** optional. **Status:** confirmed.

Kept: the `FaultyGaugeEnvironment.measure` selection (three lines that show the gauge), `degradation`, `offset_gauge`/`shallower_law`/`law_and_offset`, `equivalent_explanations` (the profile and the separating noise), `more_of_the_same`.

### 6. Figures

**Finding 6.1**
- **Weakness:** Broken axis labels.
- **Evidence:** Figure 2 (two explanations), lower panel: the minor tick labels of the logarithmic distance axis overlap into "2×10⁰3×10⁰4×10⁰6×10⁰" (`shots/c_md5_fig2_desk.png`).
- **Action (D):** Major ticks only, or plain labels 2, 3, 4, 6, 10 m; same values.
- **What stays:** Curves, band, shading, caption, alt text.
- **Priority:** necessary. **Status:** confirmed.

**Finding 6.2**
- **Weakness:** The tolerance line hides curves.
- **Evidence:** Figure 1 (degradation): the dashed grey tolerance at 0.05 lies on top of the least-squares curves, which sit at about 0.05 at small noise (`shots/c_md5_fig1_desk.png`).
- **Action (D):** Draw the tolerance thinner and behind the data, or as a shaded region above it; same values.
- **What stays:** Series, styles, caption.
- **Priority:** optional. **Status:** confirmed.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** A visible result left uninterpreted (conclusion that does not interpret).
- **Evidence:** In the degradation table and Figure 1 the median error of grid least squares falls as the noise grows, 0.049 at 0.003 N to 0.016 at 0.3 N, below the tolerance; least squares with an offset likewise dips to 0.023 at 0.3 N. The claim's interpretation says "their error barely moves with it at small noise" and the caption "the other methods are limited by the offset and the faults at every level". A reader sees a method improve with more noise and is not told why.
- **Action (A, scientific flag):** One sentence on what the dip is (a property of the fit, the faults, or the seeds), after checking the implementation (`degradation`, `method`) and the per-seed errors; or, if it is chance, say that the median of five seeds fluctuates.
- **What stays:** The table, the figure, the claim.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** A causal explanation of the agent's error that the page does not show.
- **Evidence:** "The agent's claim is less accurate than the fit to the same readings, because it took the offset from its 2 null readings alone, which carry the noise of two readings". The held-out error is that of the law without offset (assumption 3), so the offset acts only through the exponent; the claimed exponent 2.36 against the fit's 2.368 could come from the agent's averaging and rounding as much as from the offset.
- **Action (A, scientific flag):** Check by refitting the agent's readings with the offset fixed to the mean of its two null readings; if that reproduces the agent's error, keep the sentence; otherwise say "less accurate than the fit, which determines the offset from every reading".
- **What stays:** The table and the claim label.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

No finding. Three of different kind (a derivation, a reasoning question about calibration, a computation of how many agreeing readings it takes), each on the lesson's central idea; exercise 3's "a reading where they disagree carries it at once" is the lesson's conclusion in one line.

### 9. Connections

G1 applies (prerequisite D1; "the central force of the lesson on black-box force laws"). The back references to MD2 ("the helper of the inverse-physics lesson") and MD3 ("the noise floor of the symbolic-regression lesson") are well placed. MD6 continues the last section's theme (two explanations that one record cannot separate, a second mass that separates them) without either lesson saying so; no forced link proposed.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A table that dominates the page and duplicates the figure below it.
- **Evidence:** The degradation table has 36 rows (six methods by six noise levels), about 2 000 px on desktop and more at 375 px, where it also scrolls (518 px in 318); Figure 1 shows the same medians directly after it.
- **Action (C):** Figure first, then the table in a collapsed block or reduced to the recovered-seeds column; executed output unchanged.
- **What stays:** Every number of the table.
- **Priority:** desirable. **Status:** confirmed.

Balance: 29 683 px desktop and 42 423 px at 375 px (the longest page of the group), 37 % `<pre>` (one transcript included), figures 3.6 %; "Worked examples" spans 21 000 px on desktop.

**Reading pleasure:** The opening and the last section are the most engaging physics of the group, and the agent's run is easy to follow because the model's reasoning is short; the middle is a long run of tables (baselines, score, readings, comparison, failures, degradation) that reads like a report.

**Keep:** the three failures and three remedies; "a threshold chosen after seeing which readings it removes is no test"; the failure analysis that removes one failure at a time; "A failure the chi-square cannot see is the most dangerous kind"; the two explanations with a stated truth, B "looks precise"; the null reading as the separating measurement; exercise 3's 3 072 against 2.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G1: path order and dependencies disagree (MD1 and MD5 need extension D1; MD1 presumes MD2, MD3) | E (central), then A | necessary | none |
| Group | G2: evidence kind (recorded Claude Code sessions, replayed) not at the opening of MD1, MD5 | A | desirable | none |
| Group | G3: table formatting on the page, all five lessons | B | desirable | none |
| Group | G5: drawing code on the page (MD4's Figure source is the model) | B | desirable | none |
| Group | G4 one-line `run()` selections; G6 conclusion inside Limits; S6 slot titles | B; C; E | optional | none |
| MD1 | 8.1 exercise 1 prose says the grid fails; its table says it recovers | A | necessary | yes: confirmed contradiction; check an earlier build |
| MD1 | 7.1 three transcripts without their condition | A | necessary | none |
| MD1 | 7.3 no conclusion answering the opening; tank limit only in a solution | A | desirable | none |
| MD1 | 7.2 the agents' self-reports (10 probes, "a score of 1.0") left unremarked | A | desirable | none |
| MD2 | 7.1 claim label "0.6 on each side" for 40.8 to 42.0 around 41.0 | E (wording only) | desirable | yes, wording only (confirmed) |
| MD2 | 6.1 chi-square floored at 10⁻³ in the profile figure, not stated | B | desirable | none |
| MD2 | 5.1 GW pipeline listings repeated from the strain lesson | B | desirable | none |
| MD2 | 2.1 "The roadmap allows an agent" | A | optional | none |
| MD3 | 2.1 claim label repeats the form twice | E (wording only) | desirable | yes, wording only (confirmed) |
| MD3 | 5.1 `Search` (80 lines) and `grammars` (72 lines) shown whole | B | desirable | none |
| MD4 | 9.1 "the next lesson" (three times) is not the next lesson of the path | A | necessary | none |
| MD4 | 4.1 central differences joined by `\qquad`, scroll at 375 px | B | desirable | none |
| MD4 | 4.2 docstring factor "about s / dt" for the velocity noise | E | optional | yes, unconfirmed (implementation text) |
| MD5 | 6.1 overlapping tick labels in Figure 2 | D | necessary | none |
| MD5 | 7.1 least-squares error falls with noise, uninterpreted | A | desirable | yes, unconfirmed (implementation, per-seed results) |
| MD5 | 7.2 "because it took the offset from its 2 null readings" not shown | A | desirable | yes, unconfirmed (refit check) |
| MD5 | 10.1 36-row degradation table before the figure that shows it | C | desirable | none |

---

# F160 assessment: method path "law-discovery", part 2 (MD6 to MD10)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern) and the reader brief with its addendum.
Read-only: nothing in the repository was changed.

**The path and the five lessons assessed.** `site/curriculum.yaml`
(`paths`: `law-discovery`, "Physical model discovery through active
experiments"; `slots` with `path: law-discovery`, by `position`) gives the
order MD1, MD2, MD3, MD4, MD5, MD6, MD7, MD8, MD9, MD10, then the
extensions D1, D3, D4, D5 (positions 11 to 14, `extension: true`). Lessons
six to ten of that order, assessed here:

| Position | Slot | Lesson | Directory |
|---|---|---|---|
| 6 | MD6 | Hidden forces and unobserved variables | `site/lessons/agents-llm/19-hidden-variables/` |
| 7 | MD7 | Discovering conservation laws and invariants | `site/lessons/agents-llm/11-discovering-conservation-laws/` |
| 8 | MD8 | An agent that designs the measurements | `site/lessons/agents-llm/04-an-experimental-design-agent/` |
| 9 | MD9 | Generalisation to unseen physical systems | `site/lessons/agents-llm/20-generalisation-to-unseen-systems/` |
| 10 | MD10 | Capstone: the System Discovery Lab (product capstone) | `site/lessons/agents-llm/27-system-discovery-lab/` |

Neighbours read: MD5 (`18-discovery-under-noise`) before MD6, D1
(`05-discovering-a-force-law`) after MD10, and the path introduction
`site/courses/law-discovery/index.qmd` (rendered).

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/agents-llm/<directory>/`
(built from commit `094f0c1`, as the pages' "Replay" block states) were
fetched with curl and read as rendered text (executed tables, claim labels,
captions, transcripts, header and footer). Playwright (Chromium) took
full-page screenshots at 1280 px and 375 px (224 PNG chunks), element
screenshots of all ten figures at both widths with every `<details>` opened,
and one clipped shot of the MD10 interface table; a probe adapted from the
pilot measured page height, listings, figures, and every table or equation
that scrolls sideways at 375 px. Sources: each `index.qmd`, and the
functions behind the displayed blocks in `src/pbc/discovery/`,
`src/pbc/agents/`, `src/pbc/mechanics/experiments/`,
`src/pbc/products/discovery_lab/`, and `src/pbc/authoring/reproduce.py`
(the generated "Replay" block).

**Measured page balance** (desktop 1280 px; code = height of all listings,
including transcripts' message boxes; collapsed solutions are not counted):

| Lesson | Page height (1280 / 375 px) | Code blocks / lines | Code share (1280) | Figures | Figure share (1280) | Sideways at 375 px |
|---|---|---|---|---|---|---|
| MD6 | 22 072 / 32 324 px | 27 / 246 | 33 % | 2 (one inside a collapsed solution) | 3.9 % | 6 tables (562 to 711 px in 318 px); no equation |
| MD7 | 27 511 / 41 695 px | 23 / 347 | 33 % | 2 | 3.0 % | 5 tables (376 to 671 px); no equation |
| MD8 | 22 180 / 33 349 px | 34 / 264 | 35 % | 2 | 2.9 % | 1 table (784 px); no equation |
| MD9 | 23 433 / 33 570 px | 25 / 291 | 32 % | 2 | 3.0 % | 5 tables (502 to 677 px); no equation |
| MD10 | 34 129 / 53 397 px | 17 / 114 | 11 % | 2 | 4.0 % | 9 tables (383 to 829 px); no equation |

---

## Group and site findings

Known site findings, seen again (one line each):

- **Header count.** Each of the five shows a course count, not the path's:
  MD6 to MD9 "Classical mechanics, lesson 29 to 32 of 56", MD10
  "Electromagnetism, lesson 14 of 15" (the slot row below names the path
  correctly).
- **Previous/Next follow the strand `order`, not the path.** MD6: Next is
  MD9 (path: MD7). MD7: Previous "Equations from noisy trajectories", Next
  "An interactive discovery benchmark" (path: MD6, MD8). MD8: Previous
  "Three reviewers for one piece of code", Next D1 (path: MD7, MD9). MD9:
  Previous MD6, Next AE1 (path: MD8, MD10). MD10: Previous RR8, Next AE7
  (path: MD9, D1). None of the five prose texts says "the previous/next
  lesson", so no sentence is wrong because of it.
- **Opening on a phone** starts 2 117 px (MD9) to 2 866 px (MD10) down.
- **Wide tables scroll sideways at 375 px**, with the caption inside the
  scroll box and cut off (screenshot `MD10-phone-14`); counts in the table
  above.
- **Older figure style**: MD9 Figure 1 (`draw_generalisation`,
  `figsize=(6.4, 4.2)`, legend `fontsize=8`, no `figure_style`); labels
  are a few pixels high on a phone (`figs/MD9-phone-fig0.png`).
- **Data cards open in full** in MD10 ("The recorded track"), two cards of
  about 40 lines each with internal words ("F140", "F145", "dossier", "run
  by the supervising agent session", "reserved for F155, Issue #619").

New group findings (recorded once; the lessons point here):

**G1. The provenance of the agent evidence is not stated at once (MD6,
MD8, MD9; MD7 only in its description line).**
- **Weakness:** Evidence kind not stated at once (authoring rubric, "The
  provenance of an AI lesson, stated at once").
- **Evidence:** The openings say "A language model then designs its own
  experiments" (MD6), "This lesson gives a language model the job of
  choosing where" (MD8), "This lesson gives a language model the force"
  (MD9). The kind appears only at the run itself ("Recorded run.", MD6,
  MD9; "authored examples, not recorded model runs", MD8, at the head of
  Worked examples, 8 000 px down). MD7's description line says "a language
  model's recorded run", its opening does not. MD10 does it right ("What
  kind of evidence this page shows").
- **Action (A):** One clause in the second opening paragraph of each: a
  recorded run of one Claude model in a Claude Code session, replayed and
  rescored by the build (MD6, MD7, MD9); two authored examples and five
  recorded sessions (MD8).
- **What stays:** The "Recorded run." and "Authored example" boxes, the
  Limits entries.
- **Priority:** desirable. **Status:** confirmed (the openings read as
  quoted).

**G2. The worked examples end on "Run the agent yourself" (MD6, MD7, MD8,
MD9), a stock block that the generated "Replay" block repeats.**
- **Weakness:** Ends on a procedure (no conclusion); repetition; stock
  sentence.
- **Evidence:** The last section before Limits is "Run the agent yourself"
  in all four, opening with the same sentence "This needs your own key and
  costs a few cents. The build does not run it, so the commands are
  marked." (also in MD5), followed by the commands that the generated
  "Optional: the live run" box of "Replay this experiment" gives again a
  screen later. In MD9 and MD7 the commands differ between the two boxes
  (a `cd site/lessons/...` in one, not in the other); in MD8 they differ in
  substance (see MD8, finding 10.1).
- **Action (A, C):** Drop the "Run the agent yourself" section where the
  Replay block carries the same commands, keep its one lesson-specific
  sentence ("A live run may probe only one mass ...", MD6; MD9's
  equivalent) as a clause in Limits ("One run"), and end the worked
  examples with a paragraph that answers the opening question (see each
  lesson, item 7).
- **What stays:** The "Not verified" marking, the live-run box of the
  Replay block, the `--record` note where a maintainer needs it (it can
  move to the module docstring).
- **Priority:** desirable. **Status:** confirmed.

**G3. Path lessons rest on an extension that the path introduction places
after the path (MD7, MD9; also MD5 outside this group).**
- **Weakness:** Sequence not connected (a prerequisite outside the reading
  order).
- **Evidence:** Front matter `prerequisites.lessons: [hamiltonian-mechanics,
  black-box-force-law]` (MD7) and `[black-box-force-law]` (MD9); the header
  shows "Discovering a force law with controlled probes" (D1) as the
  prerequisite. The path introduction says the extensions "sit after the
  path and are not part of it", and D1's own header says "an optional
  extension of the path". MD9 also sends the reader to D4 ("as in the
  lesson on discovering gravity"; exercise 2: "Use the result of the lesson
  on discovering gravity").
- **Action (E):** Outside the lessons: decide whether D1 is a prerequisite
  of the path (then the introduction says so) or whether MD7 and MD9 name
  an earlier path lesson that gives the same protocol (MD1 or MD2); for
  MD9's exercise 2, see MD9, finding 8.1.
- **What stays:** The lessons.
- **Priority:** desirable. **Status:** confirmed (front matter and
  introduction read).

**G4. "Table formatting on the page" and whole drawing functions, in the
four agent lessons.**
- **Weakness:** The named pattern of section 0b.3; drawing code on the
  page.
- **Evidence:** Every `the_baselines`, `score_table`, `beside_the_baselines`
  (MD6, MD9), `test_system`, `coincidences`, `baseline_on_the_box`,
  `symmetry`, `top_invariants` (MD7), `never_probed`, `the_suite` (MD9) is
  shown whole; most of each is `experiment.table(...)` with row tuples,
  formats and a caption string that the rendered table repeats directly
  below. In MD6, MD8 and MD9 the older figure's drawing function is shown
  whole (`draw_disambiguation` 38 lines, `draw_design` 30, 
  `draw_generalisation` 28) while the newer figure on the same page uses
  `source_link(..., figure=True)` (`draw_extensions`, `draw_strategies`,
  `draw_thermal_transfer`). Each lesson's item 5 names the lines to keep.
- **Action (B):** Per lesson (item 5).
- **What stays:** The method listings (see each lesson's "Keep").
- **Priority:** desirable. **Status:** confirmed.

**G5. The generated "Replay this experiment" block calls every replay "this
recorded agent run" (`src/pbc/authoring/reproduce.py`, `_activity`, kind
`replay`).**
- **Weakness:** Stated kind does not match the page (MD8).
- **Evidence:** MD8's worked runs are "authored examples, not recorded
  model runs" (Worked examples, first sentence; Limits, "The examples are
  not recorded runs"), yet its Replay block says "Replay this recorded agent
  run on your own computer" and "The experiment replays the recorded run of
  the agent".
- **Action (E, central):** Let the block's wording follow the evidence kind
  the lesson declares (for MD8: "replay the authored examples and the
  recorded sessions").
- **What stays:** The block's commands and file list.
- **Priority:** necessary (the page contradicts itself on its evidence
  kind). **Status:** confirmed.

**G6. Stock limit sentences.** "The recording is not an API run. It is a
Claude Code session, told to answer in the harness's format and to use no
tool of its own; the session reported no token count or price." stands in
MD6 and MD9 word for word (MD7 and MD8 have their own wording). It names a
real condition and stays; recorded once here as a stock sentence, no
action beyond keeping it identical where it is identical in fact
(optional, class A).

---

## MD6, Hidden forces and unobserved variables (`site/lessons/agents-llm/19-hidden-variables/`)

- **Slot:** MD6, path position 6 of 10 ("Hidden variables and failures of
  known laws").
- **Archetype:** AI agent or evaluation (main), with a model-or-simulation
  core (the ambiguity and the disambiguating experiment are computed
  without a model).
- **Earlier revisions under the principles:** none of F115, F116, F165 to
  F169, F175, F176, F171. Written in F98 (`cd69524`), extended in F147
  (`d5ee9ec`, "When a known law fails" and exercise 3), after F116.
- **Central question (reader's statement):** When the record of one falling
  body fits every hypothesis about forces nobody sees, which experiment
  tells them apart, and how does an experimenter diagnose what a failing
  known law lacks?
- **Answer (reader's statement):** At one mass only g − F/m is determined
  and drag hides below the noise at short times; the experiment where the
  surviving rivals disagree most in units of the noise (the lightest mass,
  the longest time) leaves only "hidden force and drag" consistent; a
  failing Stokes law whose residuals bend is an inadequate drag law, not a
  missing force, and a second discriminating experiment picks the quadratic
  correction while a small force stays open.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph; provenance not stated at once (G1); the
  second half of the lesson is not announced.
- **Evidence:** Second paragraph: "The lesson first shows that an
  observational record taken at one mass is consistent with every
  hypothesis about them, then chooses the experiment that resolves the
  ambiguity. A language model then designs its own experiments and states
  all three quantities." The section "When a known law fails" (Stokes'
  law, the viscometer), a third of the outcomes list and all of exercise 3,
  is not foreshadowed anywhere before it.
- **Action (A):** Replace the list by the stake (the record is silent, not
  wrong; which measurement makes it speak?), name the evidence kind (G1),
  and add one sentence that the same reasoning then meets a harder case,
  a trusted law that fails and nobody says why.
- **What stays:** The first paragraph ("for one body the two look the same.
  Only a second body, of another mass, tells them apart"), which is a very
  good opening.
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

No finding. The prose is plain and varied; "The record is not wrong; it is
silent on the question." is the kind of sentence the voice guide asks for.
The code comment "(as the judge of lesson A4)" is recorded under item 9.

### 3. Physical intuition

No finding. "Why one mass is not enough" gives the picture (a line in the
plane of g and F, two lines meet in a point) before the series, and "Why
short times are not enough" says in words why drag hides ("drag hides in
the acceleration as a slightly weaker gravity"). In the viscometer, the
residuals are read physically ("A constant force would shift every speed
by the same amount and cannot bend the line") and tied to the Reynolds
number.

### 4. Mathematics

No finding. The closed form, the series to second order, and D(s) are
stated with their reasons; exercise 1 asks for the one step left to the
reader (the first drag correction ∝ b/m · t³) and its solution is right.
Exercise 3's hint gives the large-weight behaviour of the two extensions
(√W and W^(1/n)), which is correct.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page (G4).
- **Evidence:** `draw_disambiguation` (38 lines) between `the_experiment`
  and Figure 1. Read first: it computes nothing; `spread` comes from
  `disambiguating_experiment`, and the log axis and the chosen star are
  formatting.
- **Action (B):** `source_link(experiment.draw_disambiguation,
  figure=True)` under Figure 1, as `draw_extensions` already is.
- **What stays:** Figure 1, caption, alt text.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G4).
- **Evidence:** `the_baselines` (33 lines, of which 27 are the table call),
  `score_table` (15), `beside_the_baselines` (25), and the
  `experiment.number(...)` blocks of `the_ambiguity` and `the_experiment`.
- **Action (B):** Link `the_baselines`, `score_table` and
  `beside_the_baselines` (the tables carry their content); in
  `the_ambiguity` and `the_experiment` show exact selections of `rivals`,
  `disambiguating_experiment` and `with_readings_at` calls.
- **What stays:** `fall` (with its series guard), `judge_hypotheses`,
  `rivals`, `disagreement` (the method, well chosen), `discriminating_weight`
  and the five drag laws of the viscometer.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. Figure 1 (`figs/MD6-desk-fig0.png`) answers the stated question
(where do the rivals part most?), uses line style, marker and colour, a log
axis for a spread over three decades, and the caption states the
conclusion. Figure 2 (in the solution of exercise 3) shows the record with
one-standard-deviation bars, the three fitted laws apart, and the
discriminating readings; legible at 375 px.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Kinds of result mixed (an explanation that the numbers do
  not show).
- **Evidence:** In the baselines table "grid + sparse identification" and
  "grid + free fall" have the same held-out error 4.2, and in the
  comparison table the same note "chi-square 6.81e+05 for 15 degrees of
  freedom". The claim explains the failure as "A sum of a few powers is not
  the fall with drag". The library (`fall_library` in
  `src/pbc/discovery/latent_lab.py`) holds `time^2/mass` (the hidden-force
  term) and the first drag corrections, and the thresholding of
  `sparse_identification` (threshold 0.2 of the largest coefficient) may
  have dropped all but `time^2`, which would make the sparse result free
  fall itself.
- **Action (A, after the check; E if the claim changes):** Check which
  terms survived (the claim of the sparse baseline); if only `time^2`, say
  so ("thresholding keeps only the free-fall term, so the sparse law is
  free fall") instead of the present explanation.
- **What stays:** The tables and their numbers.
- **Priority:** desirable. **Status:** unconfirmed (check the sparse claim
  in `results.json`).

**Finding 7.2**
- **Weakness:** Unmotivated result (a count that reads as a contradiction).
- **Evidence:** After the resolved table: "Of the rivals of the record, 0
  survive: none of the grid's values of the hidden force and the drag is
  close enough to the truth." The reader has just seen that the true
  hypothesis is consistent (chi-square 3.97 for 10), and Limits adds "a
  finer grid gives a different count but the same choice of experiment".
- **Action (A):** Say first what the zero means (the grid is coarse, so the
  rivals were a search aid, not the hypotheses), then the count. The Limits
  sentence on a finer grid states a result no cell shows (no test of a
  finer grid in `tests/unit/test_latent_lab.py`): **SCIENTIFIC**, restore
  its scope ("is expected to") or show it (class E).
- **What stays:** The count, the claim, the Limits entry.
- **Priority:** desirable. **Status:** unconfirmed (the "same choice"
  statement is unchecked).

**Finding 7.3**
- **Weakness:** Ends on a procedure; no conclusion (G2).
- **Evidence:** The worked examples end with "Run the agent yourself"; the
  last interpretive prose is "the exercise below needs nothing from it".
- **Action (A):** A closing paragraph before Limits: a record can be right
  and silent; the experiment that makes it speak is where the explanations
  it cannot tell apart disagree most; and when a known law fails, the shape
  of its residuals says what is missing.
- **What stays:** Everything above.
- **Priority:** desirable. **Status:** confirmed.

### 8. Exercises

No finding. The three differ in kind (a derivation, an interpretation of an
undetermined fit, a full discrimination), and all three test the central
idea. Exercise 2 is especially good: it makes the learner say why a score
of an undetermined fit is no evidence. (Exercise 3's solution carries the
second half's conclusion, three tables, a claim and Figure 2, all collapsed
by default; that is a choice, and the closing paragraph of 7.3 keeps the
main point visible.)

### 9. Connections

**Finding 9.1**
- **Weakness:** Wrong cross-reference in displayed code.
- **Evidence:** The displayed region of `pbc.mechanics.experiments.failing_law`
  (lines 33 to 43): "# A model is consistent with readings when its
  chi-square is within this many standard deviations of its expectation
  (as the judge of lesson A4)." No slot A4 exists in `site/curriculum.yaml`
  (the evaluation path has AE1 to AE7; the reasoning path SA1 to SA9).
- **Action (B):** Correct the comment to the slot meant (or to "the chi-square
  rule above"), or end the selection before it.
- **What stays:** `FIT_SIGMAS = 3.0` and the other constants.
- **Priority:** necessary (a wrong cross-reference). **Status:** confirmed.

Otherwise the connections work: the lesson names what it takes from MD4
("the lesson on discovering differential equations tests that, with two
coupled masses"), hands the sequential case to MD8 ("as the lesson on an
experimental-design agent does"), and points to D3 as optional depth. It
does not mention MD5, its predecessor, whose last section ends on exactly
the question this lesson opens with ("It does not say that only one member
of it can"); optional, no forced link.

### 10. The rendered page

No further finding. The order on screen is the order of the argument; code
33 % of the height (item 5); six tables scroll at 375 px (site finding). The
16 recomputed tool results of the transcript take about 1 500 px on a
phone but are the evidence of the run and stay.

**Reading pleasure:** Good where the physics leads: the two "Why ... is not
enough" paragraphs and the viscometer diagnosis read like a textbook. The
long baseline listing between the theory and the first result, and the
procedural ending, take some of it away.

**Keep:** the opening (one body cannot tell gravity from a hidden force);
"The record is not wrong; it is silent on the question."; D(s) as a
disagreement in units of the noise; the agent's first four probes read
against "the two experiments of the explanation"; the honest comparison
("a rounded result of mental arithmetic"); the viscometer's residual
pattern and Reynolds-number argument; the three things that "remain open".

---

## MD7, Discovering conservation laws and invariants (`site/lessons/agents-llm/11-discovering-conservation-laws/`)

- **Slot:** MD7, path position 7 of 10.
- **Archetype:** AI agent or evaluation, with a large model-or-simulation
  core (the baseline and the build's verdict).
- **Earlier revisions under the principles:** none of the listed features.
  Written in F82 (`e084498`), moved in the Part B migration (`37e5b97`);
  no revision since.
- **Central question:** Given only trajectories of a system whose equations
  are hidden, which functions of the state keep their value, and how is a
  true invariant told from an integration artefact, a coincidence of the
  starts, or an identity of the description?
- **Answer:** Search the null space of the matrix of changes of a term
  library, then judge each candidate on held-out starts at three
  integration settings: an artefact holds only at the method's own step, a
  coincidence only on the probed starts, an identity takes one value on all
  trajectories; the agent's and the baseline's energy and angular momentum
  survive, and a rotation test ties the symmetry to the angular momentum.

### 1. Introduction

No finding. A strong opening: the history ("found in measurements:
something stayed the same while everything else changed"), the question in
the reader's terms, then a second paragraph that names the traps (method,
starts, identities) rather than listing sections. The provenance is in the
description line only (G1).

### 2. Language

**Finding 2.1**
- **Weakness:** Repetition (a number and its paraphrase).
- **Evidence:** Solution to exercise 2: "The factor is 4, about four for
  half the step: the error falls as the square of the step".
- **Action (A):** "The ratio falls by a factor of about four when the step
  is halved: ..." (one statement of the number).
- **What stays:** The inline number and the reasoning.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. "Four ways to be constant without being a law" gives each trap
a picture (the starts on one axis; the unit vector whose squares sum to
one) before the verdict code, and the Burgers section ends on the idea in
words: "a loss that vanishes with the resolution is the method's, a loss
that does not is the solution's."

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (a computed value whose formula is not on
  the page).
- **Evidence:** "The shock forms at 0.318 s." The value is
  `1 / (2 * np.pi * BURGERS_AMPLITUDE)`, computed inside `draw_burgers`;
  the prose never says where it comes from.
- **Action (A):** One sentence: a characteristic of speed u carries the
  start, so the steepest descending slope of u₀ = 1 + A sin 2πx breaks
  first, at t = 1/(2πA).
- **What stays:** The number and the figure's vertical line.
- **Priority:** desirable. **Status:** confirmed.

Otherwise no finding: the conservation ratio is defined and its link to the
singular values stated; the modified energy of symplectic Euler is named
and checked in the table (coefficient minus the step).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Block without a purpose; hidden calculation (the one
  calculation of the section is linked away, the table call is shown).
- **Evidence:** "Symmetry from trajectories" shows `symmetry` (17 lines),
  which only calls `rotation_defect` and formats a two-row table. The
  calculation, `rotation_defect` in `src/pbc/discovery/invariants.py`
  (13 lines: rotate the start, rotate the trajectory, the largest
  difference relative to the largest coordinate), is not shown, although
  the table header "relative to the motion" depends on it.
- **Action (B):** Show `rotation_defect` whole in place of `symmetry`.
- **What stays:** The table, the claim, the prose on Noether.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page, with one calculation inside.
- **Evidence:** `draw_verdicts` (35 lines) and `draw_burgers` (33 lines)
  shown whole. `draw_verdicts` computes nothing (the floor at 1e-16 is
  stated after the figure). `draw_burgers` computes the plotted quantity
  `1 - totals[:, 1] / totals[0, 1]` and the shock time (4.1).
- **Action (B):** `source_link(..., figure=True)` for both; for
  `draw_burgers`, an exact selection of the two lines (the relative loss and
  the shock time) above the link, or the sentence of 4.1.
- **What stays:** Both figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3**
- **Weakness:** Table formatting on the page (G4).
- **Evidence:** `test_system` (31 lines), `coincidences` (28),
  `baseline_on_the_box` (25), `top_invariants` (35): the method is in the
  first lines (trajectories, `find_invariants`, `judge`), the rest is
  `verdict_row`, `experiment.table` and `experiment.number`.
- **Action (B):** Exact selections of the computing lines of each, the
  table part behind the link.
- **What stays:** `judge`, `conservation_ratio`, `find_invariants`,
  `burgers_totals`, `score_run`, all shown whole and all the method.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. Figure 1 (`figs/MD7-desk-fig0.png`) puts every candidate at
three settings on one log axis with marker and colour, and the sentence
after it says what decides ("Only the reference decides") and that the
bottom of the axis is round-off. Figure 2 shows the four resolutions in
four line styles with the shock time marked; the caption gives the
conclusion. Both legible at 375 px.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a procedure; the opening question is not answered
  in one place (G2).
- **Evidence:** After the Burgers figure the page goes to "Run the agent
  yourself". The answer to "which functions of the state keep their value
  along every one of them?" is spread over six sections (test system,
  coincidences, agent, baseline, symmetry, top, Burgers) and never
  gathered.
- **Action (A):** A closing paragraph before Limits: what a candidate must
  survive (another step, another method, starts nobody chose, a spread
  between trajectories), what the agent and the baseline found, and what
  the library and the tolerance leave open.
- **What stays:** All results and claims.
- **Priority:** desirable. **Status:** confirmed.

Otherwise no finding: every experiment opens with its question, the
agent's wrong explanation is caught by the build's own columns ("A right
candidate can come with a wrong explanation"), and the limits each name a
condition.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Answer before the question (both exercises are answered in
  the worked examples).
- **Evidence:** Exercise 1 asks how many conservation laws the top has and
  which rows are not laws; the claim on the top already says "the square of
  the axial component is a conserved quantity, but not a new law: it is a
  function of another", and names the identity. Exercise 2 asks for the
  order of the integrator from the factor; the text after the agent's table
  already says "the ratio falls by a factor of 4 when the step is halved
  ... the signature of the second-order integrator". Both solutions also
  repeat the whole table of the worked example.
- **Action (A, B):** Remove the answers from the worked-example prose (keep
  the verdicts in the tables) or replace the exercises by ones the page
  does not answer (for instance: why three, and which symmetry gives each);
  drop the repeated tables from the solutions (refer to the table above).
- **What stays:** The tables, the claims, the self-check.
- **Priority:** desirable. **Status:** confirmed.

### 9. Connections

**Finding 9.1** — see G3 (prerequisite D1). Otherwise the lesson names what
it takes: the modified energy "(the lesson on Hamiltonian mechanics)", the
top "of the lesson on rotational motion", the finite-volume method "of the
lesson on finite-volume methods" (all three exist). It says nothing of MD6
before it or MD8 after it; no forced link needed.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A block that dominates the page.
- **Evidence:** "The box and the agent's tools" lists the 13 coefficients
  (`x2` ... `x2y2`, "allowed values -100 to 100") twice, once for
  `variation` and once for `submit`: about 70 lines of definition list,
  roughly 2 500 px on a phone, between the box and the run.
- **Action (B):** Show the 13 terms once ("each coefficient of the library,
  between -100 and 100") or put the schema in a collapsed block; the tool
  descriptions stay.
- **What stays:** What the agent may and may not do.
- **Priority:** desirable. **Status:** confirmed.

Balance: the longest page of the four agent lessons (27 511 px desktop,
41 695 px phone), code 33 %, figures 3 %. The order on screen is the order
of the argument.

**Reading pleasure:** The most interesting lesson of the group to read: the
four ways to be constant are a real puzzle, and the agent's right answer
with a wrong explanation is a memorable moment. Its length and the tool
schema make it tiring at the middle.

**Keep:** the opening ("found in measurements: something stayed the same");
"Four ways to be constant without being a law"; the verdict order and its
reasons; the agent's rounding explanation refuted by the step columns; the
symmetry test "from data"; the top's identity told apart by the spread
between trajectories; Burgers as the field analogue of the step test; the
self-check with its tempting wrong answer on cross terms.

---

## MD8, An agent that designs the measurements (`site/lessons/agents-llm/04-an-experimental-design-agent/`)

- **Slot:** MD8, path position 8 of 10 ("Active experimental design").
- **Archetype:** AI agent or evaluation.
- **Earlier revisions under the principles:** none of the listed features.
  Written in F20, revised in F62, F63, F117; extended in F147 (`d5ee9ec`,
  "Four strategies under one budget"), after F116.
- **Central question:** Where should one measure to tell linear from
  quadratic drag with eight readings, and can a design be judged before any
  reading exists?
- **Answer:** A design is scored from its points alone by how far the models
  stay apart on noise-free values; varying the start speed separates them,
  a slow launcher cannot; the build fits and decides on recomputed readings
  whatever the agent writes; over seeds the classical adaptive rule leaves
  the largest margin, the model's sessions lie between it and a fixed grid,
  and five seeds cannot rank success rates.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Evidence kind not stated at once (G1); the second half not
  announced.
- **Evidence:** The opening is good (the block, two drag laws, "a slow
  block over a short time looks the same under both"; "the question is not
  only what the numbers say but where to look"). It says "This lesson gives
  a language model the job of choosing where" without saying that the two
  worked runs are authored examples and that the comparison uses five
  recorded sessions.
- **Action (A):** One sentence after "the model's account of the result is
  data and not evidence": the two runs are authored examples, the
  comparison five recorded sessions, both replayed.
- **What stays:** Both opening paragraphs.
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Internal words and a maintainer note on a learner page.
- **Evidence:** "as the scientific validation contract requires"
  (Assumptions), "which the validation contract forbids" (exercise 2), "The
  evaluator of the evidence contract (the ledger of `pbc.evidence`)"
  (Four strategies), "It may not do anything the harness of the first agent
  lesson forbids" (The bench); "A maintainer can replace the two authored
  fixtures of this page with real recorded runs using the same commands and
  `--record`." (Run the agent yourself).
- **Action (A):** Say what each contract requires in the sentence (rules
  fixed before the run; nothing widened to pass); name the first agent
  lesson by its title or say what it forbids; move the maintainer note to
  the module docstring.
- **What stays:** The rules themselves.
- **Priority:** desirable. **Status:** confirmed.

**Finding 2.2**
- **Weakness:** Repetition in Limits.
- **Evidence:** "The agent's reasoning is authored text. The messages are
  examples written for the page ..." and, two entries later, "The examples
  are not recorded runs. Each fixture says which model wrote its messages
  ...".
- **Action (A):** Merge into one entry.
- **What stays:** Both conditions.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The opening gives the physical difference in one sentence each
("a block started twice as fast keeps the same fraction of its speed";
"the faster block loses a larger fraction"), and Figure 1 makes exactly
that picture.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Equations shown as code; a symbol that clashes with the
  path.
- **Evidence:** The two laws are typed as inline code, `v = v0 exp(-g t)`
  and `v = v0 / (1 + k v0 t)` (`index.qmd` l. 41 to 43); the page has no
  display equation. `g` is the linear drag rate here, while MD6 (two
  lessons before) uses `g` for gravity.
- **Action (B):** Write both as math, `$v = v_0 e^{-\gamma t}$` and
  `$v = v_0/(1 + k v_0 t)$`, and use a symbol other than g if the code's
  parameter name allows (else say "g, a rate, not gravity").
- **What stays:** The models and their parameters in the code and tables.
- **Priority:** desirable. **Status:** confirmed.

**Finding 4.2 (SCIENTIFIC)**
- **Weakness:** Unmotivated step (the threshold's origin).
- **Evidence:** The threshold of 25 is a constant (`THRESHOLD = 25.0` in
  `src/pbc/agents/design_lab.py`, "chi-square difference that counts as
  telling the models apart"); the page says in exercise 2's solution "The
  25 comes from the noise and the degrees of freedom of the problem before
  any run". The chi-square is already in units of the noise, and nothing
  on the page derives 25 from either; MD10 later calls it "a fixed number
  [that] knows nothing of the pair, the budget, or how often the rule
  looks".
- **Action (A, or E if the reason changes):** State where 25 comes from
  (for instance a difference of five standard deviations for one
  parameter, if that is the reason), or cut the clause.
- **What stays:** The threshold and every verdict.
- **Priority:** desirable. **Status:** unconfirmed (check the reason in the
  plan of F20 or the validation contract).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Docstrings that contradict the page's exercise numbers.
- **Evidence:** Displayed docstrings: `what_the_agent_says` "Exercise 1: the
  judge on a boasting agent ..." and `forged_results` "Exercise 2: ..." in
  the worked examples; `a_fifth_reading` "Exercise 3: ..." under the page's
  exercise 1; `slow_difference` "Exercise 4: ..." under the page's exercise
  2 (`src/pbc/mechanics/experiments/experimental_design_agent.py` l. 78,
  96, 146, 155).
- **Action (B):** Remove the exercise numbers from the four docstrings (or
  show the functions without docstrings).
- **What stays:** The functions and their printed outputs.
- **Priority:** necessary (visible contradiction). **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page (G4).
- **Evidence:** `draw_design` (30 lines) between "What the design bought"
  and Figure 1. It computes the fraction `quadratic(...)/speeds`, which the
  prose before the figure states.
- **Action (B):** `source_link(experiment.draw_design, figure=True)`.
- **What stays:** Figure 1.
- **Priority:** desirable. **Status:** confirmed.

No finding on the rest: `design_score`, `measurements` (with its guards on
repeats, validation and finite values), `judge`, `adaptive` ("its loop over
the candidates is the point"), `correct` and `over_seeds` are the method;
`with_last_text` and `forged_results` show the agent-control point
directly; `three_designs` prints a result the prose reads.

### 6. Figures

**Finding 6.1**
- **Weakness:** Colour the only encoding; measurement without uncertainty;
  caption without conclusion.
- **Evidence:** Figure 1 (`figs/MD8-desk-fig0.png`): two solid lines told
  apart by colour only (default matplotlib colours, not `FIGURE_COLOURS`);
  the four readings have no error bars although the noise (0.1 m/s) is
  known; the caption describes ("Fraction of the start speed left after 3 s
  against the start speed, ...") and no sentence after the figure says
  what it shows.
- **Action (D):** Redraw with `figure_style`, line styles, and bars of
  0.1 m/s / v₀ on the readings, same values; put the conclusion in the
  caption (the readings follow the falling quadratic curve; linear drag
  would keep a constant fraction).
- **What stays:** The data, the two fitted curves, the status.
- **Priority:** desirable. **Status:** confirmed.

Figure 2 is good: one point per seed, markers by strategy, the threshold
drawn and labelled, the caption a conclusion, and the sentence after it
("A larger difference is not a truer law").

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, wording)**
- **Weakness:** Prose that says something other than the number.
- **Evidence:** `three_designs` prints "several times near the calibration
  run: score 25.4" and "threshold: 25"; the sentence after it says "The
  first two designs measure where the models agree, one at a speed too low
  to bend the curve and one at the point where the models are made to
  agree." The second design is above the threshold, so by the lesson's own
  rule it could tell the models apart, just.
- **Action (A):** Say so: the second design clears the threshold by a hair,
  at the noise-free optimum, so it leaves no margin for the noise; the
  third clears it eighteen times over.
- **What stays:** The three designs and their scores.
- **Priority:** necessary (the reader meets a contradiction at the first
  result). **Status:** confirmed (both numbers on the page).

**Finding 7.2**
- **Weakness:** Ends on a procedure (G2).
- **Evidence:** "Four strategies" ends on a strong sentence ("Telling two
  strategies apart by their rate of success needs many more runs than
  telling two models apart by their readings"), then "Run the agent
  yourself" follows.
- **Action (A):** Move that sentence, with one on the opening question
  (where to look), to the end of the worked examples; drop the stock
  section per G2.
- **What stays:** All results.
- **Priority:** desirable. **Status:** confirmed.

No finding otherwise: the comparison has a prediction before the table, the
evidence kinds of the comparison are "kept apart" in words, and the limits
name their conditions.

### 8. Exercises

No finding. Exercise 1 (does a fifth point help?) and exercise 2 (why the
threshold may not be chosen now) differ in kind and both test the central
idea. The docstring numbering is item 5.1.

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (optional).
- **Evidence:** The lesson does not mention MD6, whose disagreement D(s) is
  this lesson's adaptive rule taken once; MD6's Limits says "A sequential
  design would choose again after each reading, as the lesson on an
  experimental-design agent does". The path introduction says MD8 "turns
  from analysing readings to choosing them".
- **Action (A):** One clause at "Adaptive": the rule of the hidden-forces
  lesson, applied again after every reading.
- **What stays:** The strategy descriptions.
- **Priority:** optional. **Status:** confirmed.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A command that cannot run.
- **Evidence:** The generated "Optional: the live run" box gives
  `uv run --locked --no-dev --extra openai python -m pbc.agents.design_lab`
  without `--rig`; `design_lab.main` declares
  `parser.add_argument("--rig", choices=sorted(RIGS), required=True)`, so
  the command stops with a usage error. The lesson's own box gives `--rig
  full` and `--rig slow`.
- **Action (B):** Pass the module with its argument to `reproduce_this`
  (`live="pbc.agents.design_lab --rig full"`), or make `--rig` default to
  `full`.
- **What stays:** The "Not verified" marking.
- **Priority:** necessary. **Status:** confirmed by reading the code (not
  run).

Balance: code 35 % of the height, the highest of the group, much of it the
two authored transcripts and the three short exercise functions; figures
3 %. One wide table (the strategies, 784 px at 375 px).

**Reading pleasure:** Clear and well paced; the slow rig that "cannot", the
boasting and the silent agent, and the forged readings make the point
vivid. The contract jargon and the first result's contradiction (7.1) are
where a reader stops.

**Keep:** the opening ("not only what the numbers say but where to look");
the score of a design that "uses no reading"; "Inconclusive ... It is not
'the models are equal'"; the slow rig with "The bound is the rig"; the
boasting, silent and forged agents; the honest comparison of four
strategies with exact intervals and "Five seeds cannot rank the strategies
by success"; exercise 2.

---

## MD9, Generalisation to unseen physical systems (`site/lessons/agents-llm/20-generalisation-to-unseen-systems/`)

- **Slot:** MD9, path position 9 of 10.
- **Archetype:** AI agent or evaluation, with a scripted second case (the
  thermal transfer).
- **Earlier revisions under the principles:** none of the listed features.
  Written in F98, extended in F147 (levels of transfer, the thermal case),
  after F116.
- **Central question:** May a law found in a laboratory be used outside
  it, and which held-out worlds can show that it may not?
- **Answer:** Only worlds the law was not made from can say; interpolation
  is passed almost by construction, extrapolation in distance, mass, or
  inside another system tests the form (a wrong exponent grows with
  ln r/r₀), and a world below the noise everywhere probed (the short-range
  term) measures the limit of the evidence, not the discoverer; the levels
  of transfer name why a cooling law transfers to oscillating air and a
  colder room but fails at a hot start and inside a sheath.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Evidence kind not stated at once (G1).
- **Evidence:** "This lesson gives a language model the force on a test
  body ..." The kind ("Recorded run") appears at the run, 9 000 px down.
- **Action (A):** One clause, per G1.
- **What stays:** The very good first paragraph ("A law found in a
  laboratory is used everywhere else ... a question the laboratory cannot
  answer by itself") and the list of five worlds, which is the setup, not a
  roadmap.
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Claim without its source.
- **Evidence:** "Five levels of transfer are commonly kept apart:" — the
  page gives no source for the taxonomy and no reference in "Go deeper".
- **Action (A):** Either cite where the taxonomy comes from or say that the
  lesson uses these five levels ("This lesson keeps five levels apart").
- **What stays:** The five levels and their definitions.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The physical reasons are given in words throughout: "the
period of an orbit depends on the force along its whole path"; the closer
world "asks for something no probe can give"; the cooling law transfers to
oscillating air "because what was found is a law of the dynamics, a rate of
change, not the curve the probes traced", and fails in the sheath because
"a second heat capacity sits between the thermometer and the air".

### 4. Mathematics

No finding. The one non-trivial step on the main route, the factor
(r/r₀)^(−δp) ≈ 1 − δp ln(r/r₀), is shown and used by the self-check.
Exercise 2's solution derives the period sensitivity
(3/2 · x/(2−x) + 1/2)ε with x = v₀²r₀/GM, which I checked from Kepler's
third law and the vis-viva energy (it is right, and exceeds one only for
x > 1/2, as stated). Exercise 1's 900 readings follow from σ/√n ≤ σ/30.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page, in the older figure form (G4).
- **Evidence:** `draw_generalisation` (28 lines, `figsize=(6.4, 4.2)`,
  hatches, legend `fontsize=8`) before Figure 1; it computes nothing.
  `draw_thermal_transfer` on the same page is a Source link.
- **Action (B):** `source_link(experiment.draw_generalisation,
  figure=True)`.
- **What stays:** Figure 1.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G4).
- **Evidence:** `the_baselines` (29 lines), `score_table` (18),
  `never_probed` (34, of which 21 are the table), `the_suite` (20),
  `beside_the_baselines` (24).
- **Action (B):** Link `the_baselines`, `score_table`,
  `beside_the_baselines`; for `never_probed` show the lines from
  `data = probes(transcript)` to `found = reach(data)` and the `inside`
  check; for `the_suite` the two `generalisation_of` lines.
- **What stays:** The selection of `ShortRangeForceEnvironment.generalisation`
  (the judge), `reach` (the trace evidence, a real calculation), `discover`,
  `transfer_error`, and the thermal `never_probed`, all well chosen.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

**Finding 6.1** — older figure style, recorded once as a site finding
(Figure 1 at 375 px, `figs/MD9-phone-fig0.png`): action (D), redraw with
the figure language, same values; desirable. Figure 2 (thermal) is in the
current style: horizontal bars, hatching for the failing worlds, the
tolerance labelled, a caption that concludes.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Ends on a procedure (G2).
- **Evidence:** The thermal interpretation ends well ("having probed the
  same setting of a different system says nothing about it"), then "Run
  the agent yourself" follows; nothing returns to the opening question
  ("Whether it may be used there").
- **Action (A):** A closing paragraph: a law may be carried where a
  held-out world of that kind has tested it; interpolation never shows it;
  and some worlds (the closer one) no budget of probes can reach.
- **What stays:** All results.
- **Priority:** desirable. **Status:** confirmed.

Otherwise no finding: the closer world is set apart before the result,
with its reason; the trace evidence ("held-out settings probed: 0") is a
measurement of the protocol, not a claim of the agent; the amplification
table answers the question the text raised about the orbits.

### 8. Exercises

**Finding 8.1**
- **Weakness:** An exercise that depends on a lesson after the path.
- **Evidence:** Exercise 2: "Use the result of the lesson on discovering
  gravity to say when a relative error ε in the strength changes the period
  of a bound orbit by more than ε". That lesson is D4, an extension the path
  introduction places after the path; the solution derives the result from
  Kepler's third law anyway.
- **Action (A):** "Use Kepler's third law and the energy of an orbit
  started at an apsis to say when ..." (the solution stays).
- **What stays:** The exercise, its solution, the claim inside it.
- **Priority:** desirable. **Status:** confirmed.

The two exercises differ in kind (an estimate of what noise hides; a
derivation of why one world is hardest) and both test the central idea.

### 9. Connections

See G3 (prerequisite D1; "as in the lesson on discovering gravity"). The
thermal case ties back well to MD4 ("It is the missing state of the lesson
on discovering differential equations, met as a transfer failure"). The
lesson says nothing of MD8 or of the capstone it prepares, whose "withheld
split" is this lesson's held-out worlds; no forced link.

### 10. The rendered page

No further finding. The order on screen follows the argument; code 32 %,
figures 3 %; five tables scroll at 375 px (site finding).

**Reading pleasure:** High where it matters: the opening, the "how far"
argument, and the thermal reasons are a pleasure. The middle is a run of
four formatting listings between results.

**Keep:** the opening ("a question the laboratory cannot answer by
itself"); the trace evidence that no held-out world was probed; the
logarithmic growth of a wrong exponent; the closer world as "the limit of
the evidence, not the skill of the discoverer"; the levels of transfer and
the thermal reasons, especially "a law of the dynamics ... not the curve
the probes traced"; the self-check.

---

## MD10, Capstone: the System Discovery Lab (`site/lessons/agents-llm/27-system-discovery-lab/`)

- **Slot:** MD10, path position 10 of 10 (product capstone).
- **Archetype:** Engineering design or capstone (product capstone).
- **Earlier revisions under the principles:** none of the listed features.
  Written in F148 (Issue 642, part 3, `59ef7d7`), touched by `88f57ff`
  (the starter's pin) and `ef7b1ef` (Issue 644).
- **Central question:** When may a program say which of several circuits is
  in a box, when must it say it cannot tell, and when that none fits?
- **Answer:** With a rule registered before any result: decided when one
  candidate is accepted and every other rejected against it by a calibrated
  threshold; not distinguishable when the structural measure shows the port
  cannot see the difference; inconclusive when only the budget is short;
  outside the family when none is accepted. The controls pass except one
  coupling, the registered hypothesis that adaptive selection is cheaper is
  not supported, and every published bench record is outside the family.

### 1. Introduction

No finding. The opening gathers the path in one sentence and asks the
question in bold, says what the program is and is not ("not a certified
laboratory instrument"), and states the evidence kind at once ("What kind
of evidence this page shows": seven sessions run now, committed results,
no measurement, no model). The path's evidence rule is met better here than
anywhere else in the group.

### 2. Language

**Finding 2.1**
- **Weakness:** Labels before their definitions; undefined labels in a
  table.
- **Evidence:** "Experiment: the lab, run now" opens with a table whose rows
  are "C2a", "U1", "C1", "C3 k=0.022021", "recorded (SS, unscaled)", "R2",
  "TH-a", "Th1, Th2, Th-res"; SS is defined 12 000 px later (The recorded
  track), Th1 and Th2 in "The thermal transfer". In "Three strategies"
  the rows (a), (b) 0.5 T, (b) 1.5 T, (b) 4 T, (c), (d) are never defined:
  the prose names "the easy boxes, (a), (c), and (d)" and "the coupled
  pair", and the reader cannot tell what "0.5 T" is, nor why (d) has 40
  correct and 0 withheld passed.
- **Action (A, B):** One line under the first table naming each run in
  words (or move the table after the sections that introduce them); a
  sentence before the comparison table saying what (a) to (d) are and what
  "0.5 T" means, and why (d) passes no withheld setting (presumably an
  outside-the-family box).
- **What stays:** Both tables and every number.
- **Priority:** necessary for the comparison table (it blocks
  understanding of the registered hypothesis's setting); desirable for the
  first. **Status:** confirmed.

**Finding 2.2**
- **Weakness:** Cryptic sentence.
- **Evidence:** Thermal claim's interpretation: "The resonant form
  transfers as a formula but not in its registered range, because a body
  with one kind of storage has real time constants only."
- **Action (A):** Say what it means: the resonant candidate Th-res can be
  written for heat, but a thermal body has no inertia, so its quality factor
  stays below one half and the fit never lands in the range registered for
  it.
- **What stays:** The claim and the table.
- **Priority:** desirable. **Status:** unconfirmed (the reader's reading of
  the intended meaning).

### 3. Physical intuition

No finding. "A fit always returns numbers" motivates the whole design in
one paragraph; the port is explained by the transfer function ("two
circuits with the same f₀ and Q give the same readings, whatever their
element values"); the decided case says why the low-pass fails ("cannot
bend its phase past a quarter turn"); Figure 1 shows the underdetermined
case as a picture.

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Step left to trust (code that does not look like its
  formula).
- **Evidence:** The page states
  d² = rᵀ(Σ_pred + Σ_meas)⁻¹r; the listing of `score` computes
  `d2 = r @ (weight * r) - b @ correction` with
  `inner = information + Jᵀ W J`, the Woodbury form of the same quantity.
  Nothing says the two are equal or why the code uses that form.
- **Action (A):** One sentence before the listing: with Σ_pred = J I⁻¹ Jᵀ,
  the matrix identity of Woodbury turns the inverse of the sum into the
  two terms of the code, which needs no inverse of a singular prediction
  covariance.
- **What stays:** The formula and the listing.
- **Priority:** desirable. **Status:** unconfirmed (the equivalence is the
  reader's reading of the code; the docstring, see 5.1, may say more).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** An exact selection that no longer shows what the sentence
  above it names.
- **Evidence:** "the docstring in the source records where its computation
  departs from the registered formula:" followed by
  `excerpt(rule.score, docstring=False)`; the page shows "The docstring,
  lines 769 to 792, is not shown."
- **Action (B):** Show the docstring (or the lines of it on the departure),
  or change the sentence to point to the Limits entry "The withheld score at
  weak directions".
- **What stays:** The listing.
- **Priority:** necessary. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** A generated interface table that teaches nothing.
- **Evidence:** "The freeze before the evaluator": a 16-row table of
  `run_session`'s inputs with the types "Union", "str", "bool" and "not
  stated" in every Unit cell (`interface=True`, `index.qmd` l. 319;
  `figs/MD10-iface-desk.png`). The listing after it then ends a selection
  on `for f in frozen:` with its first body lines left out.
- **Action (B):** Drop `interface=True`; extend the first selected range to
  include the body line that the `for` opens, so the selection reads as a
  fragment.
- **What stays:** The selection of the freeze and of "Only now does the
  evaluator's bench exist".
- **Priority:** desirable. **Status:** confirmed.

No finding otherwise: `Split.admits`, `accept`, the two outcome steps of
`decide` and `delta_struct` are the rule itself, well chosen and short;
code is 11 % of the page.

### 6. Figures

**Finding 6.1**
- **Weakness:** Code identifiers in legends and captions.
- **Evidence:** Figure 2's legend and axis: "D_truth at the budget",
  "lambda_up (upper band)", "threshold T(F4, F2)"; its caption "the upper
  band's lambda_up". The prose calls the first "the noise-free distance"
  and writes λ_up in math.
- **Action (D):** Legend and axis in the prose's words and symbols
  ("noise-free distance", λ_up), same values.
- **What stays:** Both panels, the data, the caption's conclusion.
- **Priority:** optional. **Status:** confirmed.

Both figures (`figs/MD10-desk-fig0.png`, `fig1.png`) otherwise answer the
question just asked (Figure 1 follows the "Predict" prompt), are legible at
375 px, and their captions conclude. They are drawn in the framed style of
`pbc.data.plotting` with bracketed units, unlike the other lessons of the
path; not a finding by itself.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Success criteria not in the brief.
- **Evidence:** "The brief" (Assumptions) states six requirements in words,
  well apart from "The choices". What counts as success is stated only
  later and per section: "Each passes when it is correct in at least 38
  and wrong in at most 1 of them" (controls), "176 to 198 of 200" (C5),
  "supported iff p <= 0.05" (the hypothesis). "What the lab shows" walks
  the requirements again, which works.
- **Action (C):** Add a short "success criteria" line to the brief (the
  controls' 38-of-40 rule, the coverage range, the pre-stated hypothesis),
  pointing to the registration; the later sections then recall them.
- **What stays:** The brief, the registered numbers, "What the lab shows".
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** A count the reader cannot reconstruct.
- **Evidence:** "Of the 25 registered entries, 23 pass": the table has 13
  single rows and C3 with "12 couplings ... failed at 1, not banded at 1";
  the reader has to infer that the 25th entry is a coupling with no
  requirement ("between the two bands, no count is required").
- **Action (A):** "23 pass, one fails (C3 at 0.0064), and one, between the
  bands, has no requirement."
- **What stays:** The claim's numbers.
- **Priority:** optional. **Status:** confirmed.

No finding on the rest: every outcome is shown with its evidence, the
failed control and the unsupported hypothesis are reported as computed with
the cost mechanism explained, and the recorded track keeps its replay
status in the claim scope.

### 8. Exercises

**Finding 8.1**
- **Weakness:** A solution that repeats a listing and does not solve.
- **Evidence:** Solution to exercise 1 shows `accept` again (22 lines, the
  same function shown in "Acceptance", only without its docstring) after
  "they read the outcome only from the lab's own rule:".
- **Action (B):** Replace the repeated listing by a pointer to "Acceptance"
  above, and show instead what the solution is about: the starter's worked
  candidate (the series RLC circuit in f₀ and Q) or its test of the split.
- **What stays:** The solution's prose.
- **Priority:** desirable. **Status:** confirmed.

Exercise 2 is excellent: three cases that make the learner tell a property
of the budget from a property of the port. The self-check asks the right
question of the recorded track and its solution keeps the scope.

### 9. Connections

**Finding 9.1**
- **Weakness:** One path lesson described but not named.
- **Evidence:** "What each feature exercises" names its lesson in each item
  (*inverse physics*, *discovery under noise*, *an experimental-design
  agent*, *generalisation to unseen systems*, the *autonomous physics lab*)
  except one: "The internal node and 'outside the family': comparing
  extensions on a discriminating experiment, and stating the ambiguity that
  remains", which is MD6's "When a known law fails". The structural measure
  is attributed to "discovery under noise" (MD5), while the idea of a record
  that cannot tell explanations apart is MD6's central one.
- **Action (A):** Name *hidden forces and unobserved variables* in that
  item, and consider it beside MD5 in the structural-measure item.
- **What stays:** The list.
- **Priority:** desirable. **Status:** confirmed.

The link back to MD8 is explicit and well judged ("not the fixed value of
25 that the experimental-design lesson used: a fixed number knows nothing
of the pair, the budget, or how often the rule looks"). The path continues
with D1, an optional extension; the capstone needs no hand-off to it.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Generated text that contradicts the page.
- **Evidence:** Both data cards in "The recorded track" say "A sample is
  committed in `data/samples/...`; the figures on this page are made from
  it." Neither of the page's two figures uses the records (Figure 1 is
  drawn "from the two networks' formulas", Figure 2 from the C3 sessions);
  the records appear only in tables.
- **Action (E, central):** The data-card generator says "the figures on this
  page are made from it" only when a figure names the dataset
  (`fig-dataset`), else "the tables of the recorded track read it".
- **What stays:** The cards' facts.
- **Priority:** necessary (a statement about the figures that is false
  here). **Status:** confirmed.

Balance: the longest page of the group (34 129 px desktop, 53 397 px
phone) and the lightest in code (11 %); its length is tables (nine scroll
at 375 px) and the two open data cards (site findings). The order on screen
follows the capstone's journey: brief, understand, construct, experiment,
the decision walked against the brief.

**Reading pleasure:** Demanding but rewarding: the four outcomes and "two
different kinds of ignorance" are a real idea, well told, and the honest
failures make it credible. Dense labels (C2a, SS, (b) 0.5 T) and the long
data cards in the middle are where the reader tires.

**Keep:** the bold central question; "What kind of evidence this page
shows"; the brief apart from the choices; "A fit always returns numbers";
the port explained by H(f); "The second and third answers are different
kinds of ignorance"; the "Predict" before Figure 1; the failed control and
the unsupported hypothesis reported as computed; "A family is a hypothesis,
and 'outside the family' is a result"; "What the lab shows"; exercise 2;
the self-check.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G5: "Replay this recorded agent run" on MD8, whose runs are authored examples | E (central, `reproduce.py`) | necessary | none |
| Group | G1: evidence kind not in the opening (MD6, MD8, MD9; MD7 description only) | A | desirable | none |
| Group | G2: worked examples end on the stock "Run the agent yourself", duplicated by the Replay block | A, C | desirable | none |
| Group | G3: MD7 and MD9 require D1, an extension placed after the path; MD9 also leans on D4 | E | desirable | none |
| Group | G4: table formatting and whole drawing functions in the four agent lessons | B | desirable | none |
| MD6 | 9.1: displayed comment cites "lesson A4", which does not exist | B | necessary | none |
| MD6 | 7.1: sparse identification has free fall's exact numbers; the stated reason may be wrong | A (E if claim changes) | desirable | **SCIENTIFIC**: check which terms the sparse baseline kept |
| MD6 | 7.2: "0 survive" unexplained; Limits asserts "the same choice of experiment" for a finer grid without evidence | A / E | desirable | **SCIENTIFIC**: the finer-grid statement is untested |
| MD6 | 1.1, 5.1/5.2, 7.3: roadmap opening; drawing and table code; procedural ending | A, B | desirable | none |
| MD7 | 5.1: `symmetry` (table) shown, `rotation_defect` (the calculation) hidden | B | desirable | none |
| MD7 | 8.1: both exercises answered in the worked examples; solutions repeat whole tables | A, B | desirable | none |
| MD7 | 4.1: shock time 0.318 s unexplained (computed in a drawing function) | A | desirable | none |
| MD7 | 10.1: the 13-coefficient tool schema shown twice (about 2 500 px on a phone) | B | desirable | none |
| MD8 | 5.1: displayed docstrings say "Exercise 1 to 4", contradicting the page's numbering | B | necessary | none |
| MD8 | 7.1: design 2 scores 25.4 against a threshold of 25, the prose says it measures where the models agree | A | necessary | **SCIENTIFIC** (wording; confirmed on the page) |
| MD8 | 10.1: generated live-run command omits the required `--rig` | B | necessary | none |
| MD8 | 4.2: "The 25 comes from the noise and the degrees of freedom" is not shown | A / E | desirable | **SCIENTIFIC**: check the origin of the threshold |
| MD9 | 8.1: exercise 2 sends the learner to D4, after the path | A | desirable | none |
| MD9 | 5.1/5.2, 6.1: drawing code in the old figure form; table formatting | B, D | desirable | none |
| MD9 | 7.1: no conclusion returning to "may the law be used there?" | A | desirable | none |
| MD10 | 5.1: sentence points to the docstring of `score`, which the selection hides | B | necessary | none |
| MD10 | 10.1: data cards say "the figures on this page are made from it"; no figure is | E (central) | necessary | none |
| MD10 | 2.1: comparison rows (a) to (d), "0.5 T", and early labels (SS, TH-a) undefined | A, B | necessary | none |
| MD10 | 7.1, 4.1, 5.2, 8.1: success criteria not in the brief; Woodbury form unexplained; empty interface table; repeated `accept` | C, A, B | desirable | none |

Recurring patterns: G1, G2 and G4 run through all four agent lessons; the
capstone avoids them (evidence kind at once, decision checked against the
brief, 11 % code) and its findings are of labelling and generated text.

---

# F160 assessment: method path "law-discovery", part 3 (positions 11 to 14, and the lesson without a slot)

Draft records, 2026-12-09, against the rubric draft of 2026-12-09 (sections 0
and 0b govern) and the reader brief with its addendum. Read-only: nothing in
the repository was changed.

**The path and its order.** `site/curriculum.yaml`, `paths` and `slots`: the
path `law-discovery`, "Physical model discovery through active experiments",
has fourteen slots in this order of `position`: MD1, MD2, MD3, MD4, MD5, MD6,
MD7, MD8, MD9, MD10 (product capstone, position 10), then the four extension
slots D1 (11), D3 (12), D4 (13), D5 (14), each marked `extension: true`. The
capstone MD10 is therefore **not** among the last four and is not assessed
here; it is read only as the predecessor of D1.

**Lessons assessed (in this order):**

| Position | Slot | Directory | Title on the page |
|---|---|---|---|
| 11 | D1 | `site/lessons/agents-llm/05-discovering-a-force-law/` | Discovering a force law with controlled probes |
| 12 | D3 | `site/lessons/agents-llm/07-a-modified-force-law/` | Unlearning a familiar law: a modified force |
| 13 | D4 | `site/lessons/agents-llm/14-discovering-gravity/` | Discovering gravity from experiments |
| 14 | D5 | `site/lessons/agents-llm/15-unknown-physical-worlds/` | Unknown physical worlds |
| none | none | `site/lessons/agents-llm/10-equations-from-noisy-trajectories/` | Equations from noisy trajectories: where differentiation fails (assessed beside MD4) |

**How the pages were read.** The published pages at
`https://taspinar.github.io/physics-by-construction/lessons/agents-llm/<directory>/`
(built from commit `094f0c1`, as the Replay boxes state) were fetched with
curl and read as rendered text (`f160-r21/text/*.txt`: executed tables,
claim labels, captions, the replayed transcripts, header and footer).
Full-page screenshots at 1280 px and 375 px were taken with Playwright
(Chromium, `uv run --locked python`, scripts in `f160-r21/scripts/`,
adapted from the pilot's) and read in clipped parts; every figure and the
first scrolling table were also shot as elements at 375 px
(`f160-r21/figs/`). A probe measured page height, the height of all code
listings and figures, and every display equation or table wider than the
column at 375 px (`f160-r21/probe.json`). Sources: each `index.qmd`, the
experiment modules behind every `excerpt(...)` (read from the rendered
listings, which are exact source), the path introduction
`site/courses/law-discovery/index.qmd` and its data
`site/introductions/law-discovery.yaml` (rendered page read), `site/atlas.yaml`
(the "Connections" sentence), the neighbours MD10 (predecessor of D1) and,
for the lesson without a slot, MD4 and MD5 (rendered), and
`docs/roadmap.md` (inventory rows of D1, D3, D4, D5 and of the noisy-trajectory
lesson).

**Measured page balance** (code = height of all `pre` listings):

| Lesson | Height 1280 px | Code blocks / lines | Code share | Figures / share | Height 375 px | Display equations scrolling at 375 px | Tables scrolling at 375 px (width in a 318 px column) |
|---|---|---|---|---|---|---|---|
| D1 | 16 508 px | 19 / 223 | 42 % | 1 / 2.5 % | 24 143 px | none | baselines table 506 px (plus one in a closed solution) |
| D3 | 19 014 px | 21 / 290 | 46 % | 1 / 2.1 % | 26 849 px | none | baselines 693 px, comparison 514 px, familiar-law verdict 325 px |
| D4 | 20 179 px | 22 / 274 | 39 % | 1 / 2.1 % | 28 975 px | none (the `\qquad` of the vis-viva pair fits) | baselines 720 px, agent's readings 533 px, comparison 530 px, scan 545 px |
| D5 | 15 758 px | 19 / 165 | 36 % | 1 / 2.7 % | 23 627 px | none (the `\qquad` of the acceleration fits) | baselines 670 px, comparison 493 px |
| NT | 14 606 px | 15 / 186 | 37 % | 2 / 7.0 % | 19 651 px | none | sweep 523 px, windows 573 px |

---

## Group and site findings

Recorded once; a lesson's record points here and names only its own instance.

**Known site findings seen again (one line each).**

- S1. Header "lesson N of M" counts the subject course, not the path: D1 "Classical mechanics, lesson 33 of 56", D3 34, D4 35 of 56, D5 "Astrophysics, cosmology, and relativity, lesson 11 of 11", NT 51 of 56.
- S2. Previous/Next follow the strand `order`, not the path: D1 shows Previous "An agent that designs the measurements" (MD8) and Next "Full, partial, and no prior knowledge" (MD1), not MD10 and D3; D3 shows MD1 / MD3, not D1 / D4; D4 shows "The agent against methods without one" / D5 (path: D3 / D5); D5 shows D4 / "Reading physics from pictures" (D5 is the last slot of the path).
- S3. On a phone the opening paragraph starts about 1 850 to 2 150 px down (D1 1 895, D3 1 841, D4 2 056, D5 1 912, NT 2 144), below the metadata.
- S4. Wide tables scroll sideways at 375 px, and their caption sits inside the scrolling box (figures above).
- The figures of these five lessons already use `figure_style`/`figsize` and `FIGURE_COLOURS` (the older figure form is **not** seen here); they are legible at 375 px (element shots `D1..NT-phone-fig*.png`).

**G1. Table formatting on the page (the named pattern), in every agent lesson of this group.**
- **Weakness:** Table formatting on the page; long listings that teach no physics.
- **Evidence:** Every recorded-run section shows whole the functions that only call `experiment.table(...)`: D1 `score_table` (17 lines), `beside_the_baselines` (26); D3 `same_task` (18, for one yes/no row), `the_familiar_law` (21), `the_baselines` (29), `score_table` (16), `beside_the_baselines` (25); D4 `the_baselines` (40, two tables), `score_table` (16), `beside_the_baselines` (24); D5 `the_baselines` (36), `score_table` (16), `beside_the_baselines` (22); NT `sweep` and `windows` (about half table). Each repeats its caption string as code directly above the rendered caption. These listings are the main reason code is 36 to 46 % of the page height.
- **Action (B):** Replace the pure table functions by their Source link under the table; where a function also computes (D1 `probe_fit`, D3 `the_agents_readings`, D4 `the_agents_readings` and `the_scan`, NT `sweep`, `windows`, `finer_sampling`, D3/D4/D5 exercise solutions) show an exact selection of the computing lines (for example D3 `(score.claim["exponent"] - exponent) / float(own_fit.stderr[1])`, D4 `the_scan`'s loop over `sensitivity`, NT `sweep`'s `counts`/`errors` lines).
- **What stays:** Every table, caption, number and claim label; the method listings (`score_transcript`, `least_squares`, `fit_familiar`, `sparse_identification`, `GravityEnvironment.score_predictor`, `radial_period`, `sensitivity`, `accelerations_of`, `PairForceWorld.error_in_time`, `step_errors`, `savitzky_golay`, `clean_bias`), which are well chosen.
- **Priority:** desirable. **Status:** confirmed (observed on the rendered pages).

**G2. Drawing code on the page.**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_force_probes` (D1, 47 lines), `draw_unlearning` (D3, 43), `draw_transfer` (D4, 34), `draw_predictive_test` (D5, 30), `draw_step_errors` (NT, 42), `draw_sweep` (NT, 26), each between its result and its figure. Read first: none hides a calculation the conclusion needs. D3's `signature(...)` (F r²/m) is defined in the prose ("A modified exponent shows in a simple quantity: F r²/m"); NT's reference line `np.sqrt(6) * top / steps**2` is the formula of "Noise against truncation"; D1's line is the fit already tabulated.
- **Action (B):** `source_link(..., figure=True)` under each figure.
- **What stays:** Figures, captions, alt texts, the sentences after them.
- **Priority:** desirable. **Status:** confirmed.

**G3. The one-line selection of `run()` (D1, D3, D4, D5).**
- **Weakness:** Block without a purpose.
- **Evidence:** "The recorded run" opens with a generated header `def run():`, two "(...)" omissions and one line, `recording, transcript, score = replay_run(RUN, LESSON)`, with three labels around it (D1 l. 185 to 188; the same in D3, D4, D5). The sentence after it ("This build did not call a model. It ran every tool call again") already says what the line says, and `score_transcript` in Code shows how.
- **Action (B):** Drop the selection and keep the provenance box, or replace it by a Source link.
- **What stays:** The provenance box, the transcript, the recomputed readings.
- **Priority:** optional. **Status:** confirmed.

**G4. The live run appears twice, and the worked examples end on it.**
- **Weakness:** Repetition; ends on a procedure (voice guide, the audit of the first agent lesson).
- **Evidence:** "Run the agent yourself" (D1 l. 292, D3 l. 296, D4 l. 322, D5 l. 276) is the last subsection of the worked examples, with the same commands as "Optional: the live run" in the generated Replay box at the foot of the page (the first with a `cd` into the lesson, the second without). In D1, D3, D4 and D5 the last words before Limits are therefore install commands, not the answer to the opening question.
- **Action (A, with C):** Remove the hand-written "Run the agent yourself" (the generated box keeps the commands), keep its one useful sentence where it exists (D3 "A live run may fall back on the inverse square. If it does, the score says so, and so should anyone who reports it.", D4, D5 likewise) as the last clause of the closing paragraph, and end the worked examples with a short conclusion that returns to the opening question (each lesson's record says which).
- **What stays:** The generated Replay box with its "Not verified" marking; the record of the run; the module names.
- **Priority:** desirable. **Status:** confirmed.

**G5. The evidence kind is named only in the worked examples (D3, D4, D5).**
- **Weakness:** Evidence kind not stated at once (authoring rubric, "The provenance of an AI lesson, stated at once").
- **Evidence:** D1's opening says it: "It replays the recorded run and recomputes every reading." D3's opening ("Then it reports what the agent claimed and how that claim scored"), D4's ("The build then scores the law where the model never looked") and D5's ("The build then sets the bodies moving") never say that the agent's part is one recorded run of a Claude Code session, replayed by the build; that appears first in the provenance box of "The agent's run", several screens down.
- **Action (A):** One clause in the third (D3) or second (D4, D5) paragraph: the model's part is one run recorded in a Claude Code session; the build replays its tool calls and scores the claim, and calls no model.
- **What stays:** The provenance box and the Limits item "The recording is not an API run".
- **Priority:** desirable. **Status:** confirmed.

**G6. Internal process words: "the owner".**
- **Weakness:** Cryptic sentence (a word of the project's process).
- **Evidence:** D3 l. 54 "The lesson has a rule, set by the owner of the project before any run"; NT l. 51 "The owner's rule for the lesson is that a failure is a result". A learner does not know who "the owner" is or why the rule is theirs.
- **Action (A):** State the rule as the lesson's own: "The rule of this lesson was fixed before any run: ...".
- **What stays:** The rule itself and its place in the opening.
- **Priority:** desirable. **Status:** confirmed.

**G7. The generated "Connections" sentence misdescribes D1 and D4.**
- **Weakness:** Stated relation does not match the page (fidelity of a generated part).
- **Evidence:** Header of D1 and D4, from `site/atlas.yaml` l. 717: "Discovering a force law runs Newton's second law backwards: from the observed motion to the force that produced it." In D1 and D4 nothing moves: the tools return the force directly ("Set the controls and read the force (N)").
- **Action (A, central):** Reword the atlas entry, for example "reads the force law from controlled readings of the force, the law that Newton's second law then turns into motion".
- **What stays:** The connection between the two concepts.
- **Priority:** desirable. **Status:** confirmed.

**G8. D1 is "after the path and not part of it" and also a prerequisite of the path's own lessons (path level).**
- **Weakness:** Sequence not connected (contradictory guidance on the order).
- **Evidence:** `site/curriculum.yaml` puts D1 at position 11, after the capstone; the introduction says "The optional extensions, which sit after the path and are not part of it" and lists them under "Optional extensions, beside the 10 lessons of the path and not counted with them". Yet `prerequisites.lessons` names `black-box-force-law` (D1) in MD1 (the path's first lesson), MD5, MD7 and MD9, and MD1 and MD5 build on it in prose ("As in the force-law lesson, the held-out error is ..."; MD5 "black-box force laws, read through a faulty gauge"). A learner who follows the path meets D1 as a prerequisite of lesson 1 and finds it after lesson 10. D3, D4 and D5 then refer back to "the force-law lesson" as their base, so D1 functions as the entry to the protocol, not as an extension.
- **Action (E):** Outside the lessons: decide whether D1 is read first (as its prerequisite links say) or after the capstone (as the curriculum and introduction say), and align the curriculum position, the introduction's sentence, and the four prerequisite lists.
- **What stays:** All lesson content.
- **Priority:** necessary (a plain contradiction in the order the site gives). **Status:** confirmed (read in the files and on the rendered introduction).

**G9. The introduction calls the runs "worked examples ... written", the lessons call them "Recorded run".**
- **Weakness:** Terminology that does not match the neighbours (and the evidence kinds of the authoring guide, which distinguish a written example from a recorded run).
- **Evidence:** Introduction, Method: "The runs shown are worked examples: transcripts written in a Claude Code session and stored with the lesson". D1 to D5: "Recorded run. The model messages below were recorded from claude-... in a Claude Code session".
- **Action (A, central):** In `site/introductions/law-discovery.yaml`, "The runs shown are recorded runs: transcripts recorded in a Claude Code session and stored with the lesson, ...".
- **What stays:** The rest of the Method paragraph, which is accurate and well scoped.
- **Priority:** desirable. **Status:** confirmed.

**G10. Two tables of the same baseline rows (D1, D3, D4, D5).**
- **Weakness:** Repetition.
- **Evidence:** The baseline rows (grid and random least squares, sparse identification, and in D3 the familiar law) appear first in their own table and again in "the agent beside the baselines" (D3 tables d3-baselines and d3-comparison carry 0.00295, 0.00127, 0.158 twice; D4 d4-baselines and d4-comparison 0.001, 0.0086, 2.9e-05; D5 likewise). In D1 the first table is the comparison itself, so D1 does not have the fault.
- **Action (B):** Keep one comparison table; add the agent's row to the first table or show only the agent's row in the second.
- **What stays:** Every value and claim label.
- **Priority:** optional. **Status:** confirmed.

**Path-level observation (no finding).** The path ends, in the curriculum's order, on four optional extensions after its capstone; the introduction says so honestly. None of D1 to D5 needs to name the capstone, and none is forced to (rubric: no forced links).

---

## D1, Discovering a force law with controlled probes (`site/lessons/agents-llm/05-discovering-a-force-law/`)

- **Slot:** D1, path position 11, "an optional extension of the path" (header); predecessor in the path MD10, successor D3.
- **Archetype:** AI agent or evaluation (a recorded run replayed and scored beside baselines), with a short model derivation (the slope error).
- **Earlier revisions under the principles:** none (F66 wrote it; no F115/F116, F165 to F169, F175, F176 or F171).
- **Central question (reader's statement):** How do you find a force law by controlled probes, and what does a perfect held-out score of an agent's claim show?
- **Answer (reader's statement):** One control at a time: hold the distance to read the mass dependence, hold the mass to read the exponent from a log ratio whose error the slope formula sets; the claim is scored beyond the probed range. The agent's round claim scores perfectly, but the fit to its four readings shows the data support it only within their standard errors: the score cannot tell a measurement from a lucky round number.

### 1. Introduction
No finding. "How did anyone find out that gravity falls with the square of the distance? Not by guessing a formula and admiring it." is a real question, and the second and third paragraphs say what the model may do and what the build does that the model cannot influence, including the evidence kind ("It replays the recorded run").

### 2. Language
No finding. Plain, varied, precise: "That formula is the design, and it holds a trade-off." The hedges name conditions ("one box, one seed, and one recorded run").

### 3. Physical intuition
No finding. The two kinds of probe are pictures before the logarithm ("keep the distance, double the body, and see whether the pull doubles"), and the trade-off is explained in words after the error formula (the far reading is the weak one).

### 4. Mathematics
No finding. The slope error is motivated and the non-trivial consequence (an optimum ratio e^{1/p}) is derived in exercise 2's solution, honestly as depth. The arithmetic of exercise 2 checks out (0.0024, 0.0012, ratio 0.49).

### 5. Displayed code
Group G1 (`score_table`, `beside_the_baselines`, and half of `probe_fit` and of both exercise solutions), G2 (`draw_force_probes`), G3. **Finding 5.1**
- **Weakness:** Orchestration listing with little to read.
- **Evidence:** `run_baselines` (17 lines, Code section) only names three calls; the sentence before it already says what they are.
- **Action (B):** Source link, or fold it into the sentence; keep `least_squares`, whose consistency guard (`if not consistent(best.chi2, best.dof)`) the baseline verdicts depend on.
- **What stays:** `score_transcript`, `least_squares`, the sentence on the baselines.
- **Priority:** optional. **Status:** confirmed.

### 6. Figures
No finding. Figure 1 answers a stated question (does the law hold beyond the bounds?), the dotted line at 4 m and the dashed extrapolation are explained in the sentence after it, and it reads at 375 px.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Displayed value contradicts the sentence that reads it.
- **Evidence:** Table d1-probe-fit shows the fitted strength as "20" (format `.4g`) beside the exponent "2.003"; the claim note then says "The fit does not land exactly on the round numbers." For the strength the reader sees exactly the round number.
- **Action (B):** Show the fitted values with one more significant figure (or say that the difference is in the exponent), and move the "held-out error of this fit" row out of the "fitted value" column into the sentence or its own line.
- **What stays:** The values, the claim, the reasoning about rounding.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Ends on a procedure (G4).
- **Evidence:** After the figure the page continues with "Run the agent yourself" and its commands; the best answer to the opening question sits earlier, inside the probe-fit claim ("A claim that matches by rounding and a claim that matches by measurement look the same in one score").
- **Action (A):** A closing paragraph after the figure: the controlled probes found the law with four readings; the score says the claim predicts, the fit says how much the readings support it; the agent probed at a light body although the design formula favours a heavy one (the claim note's "spanning the whole range of distances at a light body" hints at it). Then G4.
- **What stays:** The claims and the figure.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises
No finding. Exercise 1 shows a baseline's own failure mode (sparse identification on a collinear library) and explains it well; exercise 2 tests the central design formula. Different in kind; the self-check is the interpretation moment and is well built.

### 9. Connections
G8 (D1 as prerequisite of MD1, MD5, MD7, MD9 although placed after the path), G7, S2. In its own text D1 names its successor correctly ("the lesson on a modified law asks what happens when the familiar round number is wrong") and uses "the Discovery evaluation protocol" without saying it is the protocol of the earlier agent lessons; not a finding, since the assumption names its module.

### 10. The rendered page
Balance: 42 % code, one figure (2.5 %); at 375 px the comparison table (506 px) scrolls with the "recovered" and "note" columns off-screen (S4). The order on screen is the order of the argument; what lengthens it is G1 to G4.

**Reading pleasure:** high in the prose: the opening, the trade-off paragraph and the honest reading of the round numbers are a pleasure; it is the four table listings and the duplicated run commands that make the second half feel like documentation.

**Keep:** the opening question and "A few of them, chosen well, say more than many chosen at random"; the slope-error formula and its trade-off; the fit to the agent's own readings as the check of a perfect score; exercise 1's explanation that "A baseline is a method with failure modes of its own"; the self-check.

---

## D3, Unlearning a familiar law: a modified force (`site/lessons/agents-llm/07-a-modified-force-law/`)

- **Slot:** D3, path position 12 (extension); predecessor D1, successor D4.
- **Archetype:** AI agent or evaluation, with a hypothesis test (chi-square) as the method.
- **Earlier revisions under the principles:** none (F66).
- **Central question:** When the familiar inverse square is wrong, do the readings reject it, and does the agent fall back on it?
- **Answer:** The chi-square rejects the inverse square by far (even on the agent's four readings), least squares of the free family recovers the modified law, and the recorded agent submitted exponent 2.5, scored recovered; its strength, however, lies many standard errors from its own readings, which the score alone does not show.

### 1. Introduction
G5 (evidence kind) and G6 ("set by the owner of the project"). Otherwise no finding: the first paragraph is one of the best openings of the path ("A discovery method that only ever finds the inverse square has not discovered it"), and the rule that a failure would be reported is stated before any result.

### 2. Language
No finding beyond G6. "A law is rejected by its residuals, not by its plausibility." carries the section.

### 3. Physical intuition
No finding. The signature F r²/m is introduced as a picture ("Under the inverse square it is the same at every distance") before the fit and is the figure's quantity.

### 4. Mathematics
No finding. The chi-square, its expectation N−1 and spread √(2(N−1)), and the acceptance rule are stated with their reason; the in-sample/out-of-sample distinction is motivated.

### 5. Displayed code
G1 (`same_task`, `the_familiar_law`, `the_baselines`, `score_table`, `beside_the_baselines`, and the table halves of `the_agents_readings`, `small_modifications`, `two_point_exponent`), G2 (`draw_unlearning`), G3. **Finding 5.1**
- **Weakness:** Block without a purpose where it stands.
- **Evidence:** `same_task` (18 lines) and its one-row table stand inside "What the agent may and may not do", before the Code section, to show one boolean, which assumption 3 already states ("the task text is the same word for word").
- **Action (B):** Keep the one-row result (or a sentence with the inline value) and link the function.
- **What stays:** The check and its result.
- **Priority:** optional. **Status:** confirmed.

### 6. Figures
No finding. Figure 1 shows exactly the signature the explanation predicts, and the sentence after it reads it ("A horizontal row of points would have meant the inverse square; the points fall instead").

### 7. Experiments and results
**Finding 7.1 (SCIENTIFIC)**
- **Weakness:** Statement about the agent's method contradicts the transcript on the same page.
- **Evidence:** After the agent-readings tables (l. 258): "Its strength does not: the agent read it off its readings at a single distance, and it lies many standard errors from the fit." The recorded step 2 message says the opposite: "The strength k is F*d^2.5/m, which is 12.0, 12.04 and 12.2 across the three distances, so about 12.05." A strength read at a single distance (1 m, where r^{-p} = 1) would be about 12.00, close to the fit's 11.99; the averaged value, inflated by the far readings under the rounded exponent, is what lies 12 standard errors away.
- **Action (A):** Describe the cause as the page shows it, e.g. "the agent averaged the strength over three distances using its rounded exponent, and the far readings pulled it up", or drop the clause on how it was reached.
- **What stays:** The table, the 12.31 standard errors, the claim and its label, the Limits item.
- **Priority:** necessary. **Status:** unconfirmed (the contradiction with the recorded message is visible on the page; whether the averaging explains the offset should be checked by recomputing k from the agent's readings at 1, 2 and 4 m with p = 2.5 against the fit).

**Finding 7.2**
- **Weakness:** Ends on a procedure (G4).
- **Evidence:** The last prose before Limits is the "Run the agent yourself" box and its sentence on a live fallback.
- **Action (A):** Close the worked examples with the answer to the opening: the familiar law failed visibly, the baseline showed the modified law was findable, and this agent did not fall back, with a claim whose exponent its readings support and whose strength they do not; then keep the live-run sentence as a clause.
- **What stays:** All results.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises
No finding. Exercise 1 (how small a modification the chi-square sees, against what matters for prediction) is the best exercise of the group: its result, rejection at 2.005 while the held-out error is still within tolerance, teaches a point the main text does not. Exercise 2 reuses D1's ratio formula on real readings. The self-check names the reporting rule.

### 9. Connections
No finding in the text: it says exactly what it carries over from D1 ("The box, the tools, the budget, and the scoring are those of the force-law lesson; only the hidden world differs") and uses D1's formula. Navigation: S2.

### 10. The rendered page
Balance: 46 % code, the highest of the group; one figure (2.1 %). At 375 px three tables scroll (693, 514, 325 px). G10 doubles the baseline rows.

**Reading pleasure:** the opening and the explanation read like a good textbook; from "Worked examples" on, eleven listings and five tables make the page feel long for its one clear result.

**Keep:** the opening and its last sentence; "A law is rejected by its residuals, not by its plausibility"; the rule to report a failure as a failure, fixed in advance; the comparison of the claim with the fit to its own readings; exercise 1 and its conclusion.

---

## D4, Discovering gravity from experiments (`site/lessons/agents-llm/14-discovering-gravity/`)

- **Slot:** D4, path position 13 (extension; the roadmap calls it the one deliberate extension of the requirements); predecessor D3, successor D5.
- **Archetype:** AI agent or evaluation, with a transfer test and a sensitivity analysis.
- **Earlier revisions under the principles:** none (F99).
- **Central question:** Does a law found in a small laboratory predict orbits about bodies a thousand times heavier, and which errors of a law would the laboratory hide but the orbits expose?
- **Answer:** Errors in a power grow with the logarithm of the extrapolation (the coefficient's do not), and the period amplifies them; the agent's law (Newton's, G = 0.0437) and every law within three standard errors of its readings pass the transfer; with this noise the laboratory is even the stricter test (exercise 1), which would reverse with a noisier balance.

### 1. Introduction
**Finding 1.1 (SCIENTIFIC)**
- **Weakness:** Wrong quantitative statement in prose.
- **Evidence:** l. 41 to 43: "Cavendish weighed the Earth with two lead balls on a torsion wire. The force between them was tiny, a few tenths of a micronewton, and the masses were a few kilograms." In Cavendish's apparatus (1798) the small balls hung on the torsion beam were under a kilogram and the large attracting balls about 158 kg each; there were four balls, not two. The force (order 10⁻⁷ N) is right in order.
- **Action (A):** "... a small lead ball on a torsion beam, pulled by a large one of about one hundred and sixty kilograms. The force was a fraction of a micronewton."
- **What stays:** The point of the paragraph (a laboratory law extrapolated over twenty orders of magnitude) and the hypothetical law with a different power of the masses.
- **Priority:** necessary. **Status:** unconfirmed (check against Cavendish, Phil. Trans. R. Soc. 88, 469 (1798), or a standard history).

G5 (the evidence kind is not in the opening).

### 2. Language
No finding. "A law is scored by what it predicts in a system it was not made from, not by how well it fits the readings." is the kind of sentence the voice guide asks for.

### 3. Physical intuition
No finding. The logarithm argument (the factor within 2.3 δa in the lab, about three times more about a body a thousand times heavier) gives the reader the reason before the scan measures it, and the figure's sentence ties back ("This is the logarithm of the explanation").

### 4. Mathematics
No finding. The period sensitivity is stated in the explanation and derived step by step in exercise 2, with each step's reason; the derivation checks (d ln T = −(3/2 · x/(2−x) + 1/2) ε). The `\qquad` pair fits at 375 px.

### 5. Displayed code
G1 (`the_baselines` 40 lines with two tables, `score_table`, `beside_the_baselines`, the `experiment.number` calls of `the_agents_readings`, the table half of `the_scan` and `far_shifts`), G2 (`draw_transfer`), G3. No further finding: the selection of `score_predictor`, `radial_period` (with its docstring on apsis and periapsis, which earns its place) and `sensitivity` are the method and well chosen.

### 6. Figures
No finding. Figure 1 is a good sensitivity figure: four parameters told apart by line style and marker as well as colour, log axis for an error, the tolerance line, a caption that states the conclusion, and a sentence that says what the dips are not ("the depth of a dip is luck of the noise, not a property of the law"). Legible at 375 px.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Assumption used without being stated here.
- **Evidence:** The claim note says the agent "recognised that a repeated probe returns the same reading, so that repeating one does not average the noise". D4's assumptions never say that the noise is a function of the seed and the controls (D1 assumption 2 does), so the reader cannot tell whether that is a property of the laboratory or the agent's mistake.
- **Action (A):** Add the clause from D1 to D4's assumption on the rules ("the noise is fixed by the seed and the controls: the same probe returns the same reading").
- **What stays:** The claim note.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2 (observation)**
- **Weakness:** Statement that reads stronger than the page.
- **Evidence:** Assumption 1: "The page prints claims and their scores, never the hidden values"; the claim "a transfer error that is exactly zero" and the sentence "the claim is the hidden law to the last digit" then reveal them.
- **Action (A):** "never prints the hidden values; a score of exactly zero, as below, reveals them".
- **What stays:** The claim and its reading.
- **Priority:** optional. **Status:** confirmed.

G4 (the worked examples end on "Run the agent yourself"); here the last interpretive sentence before it is already a conclusion ("Every law of the scan passes the transfer: this laboratory, with this budget and noise, determines the law well enough for these orbits"), so the action is only to make it the last thing said.

### 8. Exercises
**Finding 8.1**
- **Weakness:** Self-check whose premise undermines its answer.
- **Evidence:** The self-check's premise says the second agent's "laboratory chi-square is acceptable at that mass but not across the range". The wrong option "Nothing: the chi-square already decides" is then arguably right for this premise (the chi-square has rejected it), and the solution itself says "The laboratory may or may not reject it".
- **Action (A):** Make the premise a law the laboratory accepts ("its laboratory chi-square is acceptable"), so that the transfer is the only test that rejects it, as the right answer and the solution say.
- **What stays:** The numbers (1.03, 1000^0.03 ≈ 1.23), the right answer and the solution.
- **Priority:** desirable. **Status:** unconfirmed.

Exercise 1 is excellent: it shows that in this world the laboratory is the stricter test, and says when that reverses.

### 9. Connections
No finding in the text. It does not mention D3, and need not. Navigation: S2.

### 10. The rendered page
Balance: 39 % code, one figure (2.1 %); the tallest page of the group (20 179 px desktop, 28 975 px phone). At 375 px four tables scroll (720, 533, 530, 545 px), among them the baselines table whose "recovered" column is off-screen (S4).

**Reading pleasure:** the opening story (after the Cavendish correction), the logarithm argument and the scan make this the most interesting physics of the group; the length of the page, mostly G1 and the transcript, is what wears the reader.

**Keep:** the Cavendish frame and the idea of the transfer test; the logarithm argument and the period amplification; the scan and its figure; the honest reading of the exact zero ("a property of this world, not a measure of the agent"); exercise 1 and its reversed-order sentence; exercise 2's derivation.

---

## D5, Unknown physical worlds (`site/lessons/agents-llm/15-unknown-physical-worlds/`)

- **Slot:** D5, path position 14, the last slot of the path (extension); predecessor D4.
- **Archetype:** AI agent or evaluation, with a dynamic predictive test.
- **Earlier revisions under the principles:** none (F99).
- **Central question:** Can the pair forces of a world that is not gravity be read from bodies at rest, and does the claimed law predict their motion?
- **Answer:** Right-angle configurations isolate each coupling; the recorded agent found one repulsive pair and an exponent 1.62 from four configurations, and its claim, like least squares of the family, predicts the motion from held-out starts far within the tolerance, while Newton's gravity and a sparse sum of whole powers fail both the chi-square and the prediction.

### 1. Introduction
G5. Otherwise no finding: the opening starts from what the learner already ran (the three-body problem) and says precisely what changes ("What changes is the law of the pair: its strength, its sign, and how fast it falls with distance").

### 2. Language
No finding.

### 3. Physical intuition
No finding. "Static readings, dynamic test" gives the idea of the test in two sentences before any result.

### 4. Mathematics
**Finding 4.1 (SCIENTIFIC)**
- **Weakness:** Wrong count of the information in one configuration.
- **Evidence:** l. 98: "Six numbers come back per configuration, and four are unknown, so one configuration could in principle determine them". The six accelerations of a configuration are fixed by three pair-force magnitudes k_ij r_ij^{-p} along known directions (equivalently, Newton's third law gives three relations among them: total momentum and angular momentum), so a configuration carries three independent numbers; for any p there are couplings that reproduce them, and one configuration cannot determine the exponent. The next sentences of the page in fact need "Two such configurations with different distances" for p. The solution of exercise 2 (l. 398) repeats the count: "Each configuration returns six numbers and the law has four unknowns, so two configurations already over-determine it" (the conclusion holds, with six independent numbers for four unknowns; the reason does not).
- **Action (A):** "Six numbers come back per configuration, but they hold only three pair forces, one per pair, so one configuration cannot separate the couplings from the exponent; two at different distances can." And in the exercise: "two configurations give six pair forces for four unknowns".
- **What stays:** The equation, the design, the budget-scan table and its result.
- **Priority:** necessary. **Status:** unconfirmed (check the rank of the map from (k12, k13, k23, p) to the six accelerations of one non-collinear configuration).

### 5. Displayed code
G1 (`the_baselines`, `score_table`, `beside_the_baselines`, the table parts of `the_agents_readings`, `coupling_ratios`, `budget_scan`), G2 (`draw_predictive_test`), G3. `accelerations_of` (12 lines) and the selection of `error_in_time` are exactly what a learner should read here; no further finding.

### 6. Figures
No finding. The error-in-time figure answers the stated question, the caption states the conclusion, and the sentence after it explains why every curve grows and names the horizon of a chaotic system.

### 7. Experiments and results
No finding beyond G4 (the worked examples end on "Run the agent yourself"; the claim on the predictive test and its chaos sentence would make a good last paragraph). The kinds of result are kept apart well: the provenance box, then the score, then the fit to the agent's own readings ("The agent's rounded claim agrees with that fit to within a unit of its last figure"), then the comparison. The sparse-identification failure is explained as a property of the method ("A method that can only state whole powers cannot state this world").

### 8. Exercises
No finding. Exercise 1 (couplings over products of masses) is a fine physical question with a clean argument ("a product of positive masses is positive"); exercise 2 (the budget) differs in kind. The self-check mirrors D3's and still works.

### 9. Connections
No finding in the text (it builds on the three-body lesson and D1's protocol). The generated "Connections" row says "Discovery in unknown worlds is part of the capstone project MD10"; MD10 is an electrical box, not a world of pair forces, but the concept is broad enough not to be wrong. Navigation: S2 (Next leads to "Reading physics from pictures", outside the path).

### 10. The rendered page
Balance: 36 % code, one figure (2.7 %); the shortest agent page of the group. Two tables scroll at 375 px (670, 493 px).

**Reading pleasure:** good: a clear world, a clever design the agent actually used, and two exercises a physicist enjoys; the page loses pace only in the table listings.

**Keep:** the opening's list of what stays and what changes; the right-angle design; "Static readings, dynamic test"; the sparse sum that "approximates a fractional power by a difference of whole powers"; exercise 1's conclusion "The bodies carry a property other than their mass"; the chaos horizon sentence.

---

## The lesson without a slot: Equations from noisy trajectories (`site/lessons/agents-llm/10-equations-from-noisy-trajectories/`)

- **Slot:** none. Front matter has no `slot` and `course: mechanics`; `docs/roadmap.md` (inventory row, about l. 957, and the note near l. 13214): written by F67 (Issue #190) as one of the old law-discovery lessons, it "Stays without a slot (a legacy extra, shown in its course and method views)", is counted with the lessons beyond the core, and is "linked from B2.4 = MD4 and B2.5 = MD5" as depth. MD4's front matter lists it under `related`; MD5's does not. It belongs with **MD4** (Discovering differential equations), whose regression, oscillator and tolerance it reuses ("The system and the regression are those of the previous lesson"), and it is assessed beside MD4.
- **Archetype:** model or simulation (a numerical-method study with a failure as the result); no agent.
- **Earlier revisions under the principles:** none (F67).
- **Central question:** Why do small position errors destroy equation discovery, and where does each way of differentiating stop recovering the equation?
- **Answer:** A second difference divides the noise by Δt², so there is a best step and finer sampling hurts; central differences lose the equation between 0.0003 m and 0.001 m, a cubic Savitzky-Golay filter of 41 samples holds to 0.03 m at the cost of a 2.3 % bias, and no window works for every noise.

### 1. Introduction
G6 ("The owner's rule"). Otherwise no finding: the first paragraph sets up the surprise ("It seems that such small errors should barely matter") and the second answers why in one sentence before naming the method.

### 2. Language
No finding.

### 3. Physical intuition
No finding. The millimetre on a swing of a metre, then the second derivative, is the right picture before √6 σ/Δt².

### 4. Mathematics
**Finding 4.1 (SCIENTIFIC)**
- **Weakness:** Explanation that does not account for the threshold it explains.
- **Evidence:** "Why central differences fail": at 0.001 m the second difference has a noise of about 24 m/s² against an acceleration of 1.6 m/s², so "The signal is buried". By the same formula the noise at 0.0003 m is about 7 m/s², also well above 1.6 m/s², yet the sweep recovers the equation in 10 of 10 copies there with a median error of 0.6 %. The learner cannot tell from the page why the failure sets in between the two (presumably the averaging of the regression over about 4 000 samples, and the threshold on the small damping term).
- **Action (A):** One or two sentences on why buried noise still averages out up to a point, and what then tips the damping term below the threshold; or soften "buried" to what the table shows.
- **What stays:** The numbers 24 and 1.6, the sweep, the claim.
- **Priority:** desirable. **Status:** unconfirmed (check with the implementation: the coefficient error of the damping term against noise, and whether the term is lost by the threshold or by the bias of noisy library columns).

### 5. Displayed code
G1 (table halves of `sweep`, `windows`, `finer_sampling`), G2 (`draw_step_errors`, `draw_sweep`). The constant regions, `step_errors`, `savitzky_golay`, `trials` and `clean_bias` are well chosen; no further finding.

### 6. Figures
No finding. Figure 1 has reference lines labelled as "not fits", the slope and noise predictions stated in the caption; Figure 2's two panels share the noise axis and read at 375 px (`NT-phone-fig1.png`). The tolerance line of Figure 2 uses a grey `"0.3"` instead of a `FIGURE_COLOURS` entry; optional, not a finding.

### 7. Experiments and results
**Finding 7.1**
- **Weakness:** Conclusion placed in Limits.
- **Evidence:** l. 276, the last paragraph of Limits: "In plain words: differentiation turns small errors in positions into large errors in accelerations. Smoothing helps by orders of magnitude and adds a bias of its own, and at enough noise every method in this lesson fails." It is the lesson's conclusion, but the worked examples end on the window claim.
- **Action (C):** Move the paragraph to the end of "Worked examples", before Limits.
- **What stays:** Its wording and every limit.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Result left uninterpreted.
- **Evidence:** Window table: the 61-sample window recovers 0 of 10 copies on clean positions but 3 of 10 at 0.01 m and 0.03 m; the page says only "the wide windows fail even without noise". A reader stumbles on noise helping.
- **Action (A):** One sentence: the 5.1 % bias sits just above the tolerance, and noise scatters some copies back inside it, so the counts in that row are chance, not a better method.
- **What stays:** The table and the claim.
- **Priority:** optional. **Status:** unconfirmed.

### 8. Exercises
No finding. One exercise only, but it is the right one (double the rate: central differences get worse, the filter better), and the self-check makes the same counterintuitive point first.

### 9. Connections
**Finding 9.1**
- **Weakness:** Status in the path not stated on the page.
- **Evidence:** The header shows no slot and "Introduction: Classical mechanics" only; nothing on the page says that this is a depth page of MD4 in the law-discovery path, while MD4 lists it under `related` and the roadmap says it is linked from MD4 and MD5 (MD5's front matter does not list it).
- **Action (E, central):** Let the header show "depth of MD4" (the slot row could name the lesson it deepens), and add it to MD5's `related` as the roadmap says, or correct the roadmap row.
- **What stays:** The lesson.
- **Priority:** optional. **Status:** confirmed.

In its text the connection to MD4 is exemplary ("The previous lesson read the equation of a damped oscillator from its positions. The positions were exact."), and here the strand's Previous link (MD4) is in fact the lesson meant.

### 10. The rendered page
Balance: 37 % code, two figures (7.0 %), the best figure share of the group; two tables scroll at 375 px (523, 573 px).

**Reading pleasure:** high: a real surprise, a clean derivation, a failure presented as a result, and an exercise that inverts the naive expectation.

**Keep:** the opening's millimetre on a metre; the noise-against-truncation argument and its figure; "A count is reproducible; it is not a probability with an error bar"; the rule not to tune the window after looking ("Choosing it by trying windows until the expected equation appears would be choosing the answer"); the self-check and exercise 1; "More data help a method only if the method uses them."

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific |
|---|---|---|---|---|
| Group | G8: D1 placed after the path but a prerequisite of MD1, MD5, MD7, MD9 | E | necessary | no |
| Group | G1: table formatting on the page (D1, D3, D4, D5, NT) | B | desirable | no |
| Group | G2: drawing code on the page (six functions; none hides a calculation) | B | desirable | no |
| Group | G4: live-run commands twice; worked examples end on them | A, C | desirable | no |
| Group | G5: evidence kind not in the opening (D3, D4, D5) | A | desirable | no |
| Group | G6: "the owner" in D3 and NT | A | desirable | no |
| Group | G7: atlas Connections sentence ("from the observed motion") wrong for D1, D4 | A (central) | desirable | no |
| Group | G9: introduction says "worked examples ... written", lessons "Recorded run" | A (central) | desirable | no |
| Group | G3, G10: one-line `run()` selection; baseline rows in two tables | B | optional | no |
| D1 | 7.1 fitted strength shown as "20" beside "does not land exactly on the round numbers" | B | desirable | no |
| D1 | 7.2 closing paragraph missing (light body against the design formula) | A | desirable | no |
| D3 | 7.1 "read it off its readings at a single distance" contradicts the recorded message | A | necessary | **yes**: recompute k from the agent's readings with p = 2.5 against the fit |
| D3 | 7.2 closing paragraph missing | A | desirable | no |
| D4 | 1.1 Cavendish: "two lead balls", "the masses were a few kilograms" (large balls about 158 kg) | A | necessary | **yes**: check against Cavendish 1798 |
| D4 | 8.1 self-check premise (chi-square not acceptable) undermines its answer | A | desirable | no |
| D4 | 7.1 deterministic noise not stated in its assumptions | A | desirable | no |
| D5 | 4.1 "one configuration could in principle determine them" (only three independent pair forces) and the same count in exercise 2 | A | necessary | **yes**: rank of the map from (k, p) to one configuration's accelerations |
| NT | 4.1 "The signal is buried" does not explain why 0.0003 m (noise 7 m/s²) still recovers | A | desirable | **yes**: coefficient error of the damping term against noise in the implementation |
| NT | 7.1 conclusion stands in Limits | C | desirable | no |
| NT | 9.1 no slot: status as depth of MD4 not shown; MD5 does not link it | E (central) | optional | no |
