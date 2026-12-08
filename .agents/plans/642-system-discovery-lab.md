# Plan: F148, the System Discovery Lab and the capstone MD10 (Issue #642)

Source: `docs/roadmap.md`, F148 (and the blocks of F145 to F147 beside it);
the change request `docs/changes/part-b-scientific-products-and-research.md`,
sections 3.2 (B2.C and its capstone requirements), 3.5, 4, 4.1, 4.2, and 5;
requirements decision 42 (`docs/PROJECT_REQUIREMENTS.md`); ADR 007 with its
addendum, ADR 010, ADR 014 with its addendum (F155), ADR 020, ADR 022
(decisions 3, 5, 6, 7, and 8), ADR 023; `docs/products.md`; the Issue's
"Owner's notes for this Issue (2026-11-29)", "Owner's start of the plan
only (2026-11-29)", and "Owner's decisions of 2026-11-30 and the revision of
the plan only"; the independent plan review of 2026-11-30 in three rounds
(three comments on the Issue; the second and third after the revisions
below) and the repository's review of part 0 (round 1, on the Issue).
Written by the plan session of 2026-11-29; **revised by the plan
session of 2026-11-30**, which changed only this file, the handoff note, and
the completion record, ran no verification, opened no device, and fetched
no data. Its small calculations (algebra, ranks, tail probabilities,
noise-free misfits) were made in a scratch directory outside the
repository; they compute no registered result and are not committed.

A path in backticks exists on this branch. A path marked *(new, part n)* is
one that part n creates; it does not exist yet.

## Status of this plan

The owner answered the eight questions of the first version on 2026-11-30
(1 a, 2 a, 3 a, 4 not needed, 5 a, 6 a, 7 a, 8 revised) and made choices A
to G on the review. The revisions (two by plan sessions, then the three
edits of review round 3 and the findings of the repository's review of
part 0, made by the supervisor) work them in, with every class-B
finding of the review and the owner's eight further points; the list of
where each is settled is in the handoff note. **Nothing is built.** Part 0
(this plan on `main`, with the registration below frozen by its digest) is
the next step and the owner merges it; part 1 starts only after that, on
the owner's word.

## Checked before writing

On 2026-11-29 (this branch at d266cf5), kept:

- **Dependencies on `main`.** F145 (`pbc.products.physics_lab`,
  `products/physics-lab/`, Issue #614, closed), F155
  (`pbc.products.research_workspace`, `products/research-workspace/`,
  Issue #619, closed), F146 (8f378ac, #573), F147 (d5ee9ec, #583), F137
  (8428563, #366), F140's go (84d1477, #607). The shared contract and its
  adapters are `src/pbc/instruments/` (`contract.py`, `simulated.py`,
  `recorded.py`, `analog_discovery.py`, `channels.py`, `conformance.py`).
- **The slot.** `site/curriculum.yaml` line 142: `MD10`, "Capstone: System
  Discovery Lab", path `law-discovery`, position 10, kind `product
  capstone`.
- **Capacity.** 125 lesson directories under `site/lessons/`; the limit is
  127. MD10 is the 126th and **one page**.
- **The samples cap.** 481,196 bytes left of `MAX_ALL`; this plan adds no
  sample.

On 2026-11-30, added:

- **The skills.** `uv run --locked python -m pbc.skills --digest` printed
  the same digests as on 2026-11-29 (under "Skills").
- **The envelopes.** `pbc.products.physics_lab.protocol.bench_envelope`:
  0.01 to 2 V, **100 Hz to 50 kHz**, 1 kS/s to 5 MS/s, 16 to 16,384
  samples. `live_envelope(R_s)`: 0.01 to 2 V, **1 kHz to 200 kHz**, 1 kS/s
  to 20 MS/s, 16 to 16,384 samples, timeout 10 s, the current bound
  amplitude / R_s at most 30 mA with R_s at its lower tolerance (1 %), its
  docstring "model-based: it assumes the passive series RLC circuit as
  declared". By the owner's choice A, the simulated scenarios run under
  `live_envelope(100 Ω)`, unchanged: 2 V / 99 Ω = 20.2 mA is inside its
  current bound, 200 kHz at 64 samples per period is 12.8 MS/s.
- **The simulated benches.** `pbc.instruments.simulated.NOISE_V` = 0.002 V
  on each channel; `SimulatedRLCBench` (series RLC, sine and square,
  response across C) and `SimulatedLEDBench` (`LED_BENCH_PAIR`: 100 Ω,
  I_s = 1e-17 A, n = 2; sine only) unchanged.
- **F145's χ²** (`pbc.products.physics_lab.resonance.fit_resonance`):
  residuals (ln gain − model) / SE(ln gain) and wrapped phase / SE(phase),
  with a free low-frequency gain k, dof 2n − 3, covariance scaled by
  max(1, reduced χ²). The LED observables of F145
  (`nonlinear.analyse_amplitude`) are the fundamental gain G1 and the third
  harmonic h3 = V3 / V1, each with its capture SE; the characteristic fit
  (`fit_characteristic`) uses raw samples above 0.5 mA.
- **`pbc.data.inverse.residual_autocorrelation`** needs at least
  `MIN_RESIDUALS` = 8 residuals; below it returns NaN.
- **The repository's other design threshold.** `pbc.agents.design_lab`
  `THRESHOLD` = 25 (MD8); `pbc.agents.design.FIT_SIGMAS` = 3.
- **The recorded records.** `data/samples/ad3-rlc-pilot/capacitor/raw.csv`:
  19 frequencies (13 coarse from 5 to 200 kHz, 6 refinements from 44.9 to
  56.0 kHz placed by F140's baseline from the coarse sweep); below 60 kHz
  there are 15, above it 4 (79.5, 108.1, 147.1, 200 kHz).
  `data/samples/ad3-bench-2026-11/exports/2026-11-26-series-rlc` (the one
  RLC export with `raw.csv`): records m001 to m031 frequency response
  (13 coarse, 18 refinements near 50 kHz), m032 to m036 the ring-down
  repeats (f0, Q and their SEs in `measurements.csv`; raw on Zenodo only).
  The two LED exports `2026-11-26-led-pair` and `-run2`: records m001 to
  m011 at 0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0 V and
  refinements m012 (0.35 V) and m013 (1.95 V), placed by F145's baseline
  from all amplitudes; `raw.csv` in the repository for both.

## The owner's decisions of 2026-11-30 and where this plan settles them

| Decision | Where |
|---|---|
| 1 a: parts 0, 1, then 2a and 2b, then 3, then 4 | "The parts" |
| 2 a: a static HTML view | "The identification", `view.py`; "Skills" |
| 3 a: no live use beyond F2 and F6 | "The bounded family", live column |
| 5 a: the split enforced in the product | "The split" |
| 6 a: the ring-down scored against the derived record, labelled | registration R2 |
| 7 a: no recorded model campaigns | "Model calls" |
| 8: thresholds revised and frozen by part 0 | the registration |
| A: simulated scenarios under `live_envelope`, unchanged | "Checked", registration 1 |
| B: wrong decisions in the controls at most 1 of 40, the count shown | registration 10 |
| C: recorded primary as computed, plus a registered Birge secondary, conditional | registration 12 |
| D: no recording machinery in F148; the allowlist and the scripted placeholder stay | "Model calls"; "Follow-up Issues" |
| E: the linear resistor F0 is a member, one parameter | "The bounded family" |
| F: the registered comparison of fixed, random, and adaptive selection in part 1 | registration 11 |
| G: the live blind experiment is a separate follow-up Issue after part 0 | "Follow-up Issues" |
| Further points 1 to 8 | "Thresholds", "Distinguishability", registration 4, 6, 10, 11, 12; "One source of truth"; "Follow-up Issues"; "The bounded family" |

## The parts of the Issue

As #614 and #619 did, the parts are pull requests of this one Issue, each
started by the owner on the Issue. Each part's completion record is
`partial` with the later parts under `remaining`, until the last. No part's
pull request names this Issue with a closing keyword.

| Part | What it delivers | Criteria it clears | Leaves open | May run beside |
|---|---|---|---|---|
| 0. The freeze | This plan on `main`, the registration between its markers with its digest | none (it fixes the rules before any result) | everything else | nothing |
| 1. The product on the simulator | `pbc.electromagnetism.networks` *(new, part 1)*; new simulated bench classes in `pbc.instruments.simulated`; `pbc.products.discovery_lab` *(new, part 1)* (registration, family, split, identification, the rule, selection, session, evaluator, calibration, controls, the comparison of strategies, export, static view, command line, the tool with a scripted placeholder); `products/discovery-lab/` *(new, part 1)* (README, registration copy, examples, fixtures, results); documents | 2 met; 3 met; F145's 3 met (simulated); F145's 4 for the offline route (the starter is part 3); F145's 6 for the part | 4; the recorded track; F145's 1, 4 (starter), 5 | nothing |
| 2a. The recorded track | R1 to R3 replayed through the product, primary and secondary | F145's 3 for the recorded mode; 2 for recorded data | 4; the page | 2b |
| 2b. The transfer exercise | `discovery_lab.transfer` *(new, part 2b)*: the thermal scenarios | 4 met | the page | 2a |
| 3. The page and the learner material | MD10, its experiment; `products/discovery-lab/` complete (brief, criteria, examples, workflow, rubric, routes, starter with a `pending` pin); the fresh-clone run on the Issue | F145's 1, 4 (the `pending` skip named), 5, 6 | the pin bump | nothing |
| 4. The pin bump | The starter's pin set to the merged commit of part 3 | the end of the at-pin skip | nothing | nothing |

**What this capstone takes over from F145 and F155.** The package layout
`pbc.products.<product>` with a command line in `__main__.py`; an export
directory (raw records, `report.md` with figures, `run.json` with the
execution mode of every segment, `evidence.json`, the ledger of
`pbc.evidence`); products/<product>/ with examples/, fixtures/ (the
one replay location, ADR 022 decision 8), and starter/; `WORKFLOW.md`,
`RUBRIC.md`, `ROUTES.md` (manual route default, the coding-agent workflow,
Agent Codeyard optional by reference, no pilot claimed); a scripted
placeholder labelled as such, never presented as a model run; the products
boundary test extended for the page (Level 3 by assessment); the starter
with a `pending` pin and its pin bump; the page as the last product part.
From F155 it takes the registration between markers with a digest, frozen
on `main` before any result, its copy in the product compared by a test,
and the static view.

**Where it differs.** F145 runs known protocols on a declared circuit;
F148's system is unknown within a declared family, and the product decides
between candidate structures, says that it cannot, or says that none fits.
Its independent check is a prediction of experiments the candidate never
had, scored by the evaluator after a freeze. F155 registered one bench
question; F148 registers its rule, its constants, and every scenario,
control, split, and comparison, all computed in the build from seeds and
published records. F148 does not take over F145's recording command, its
provider clients, or `MeteredClient` (choice D).

## Risk

| Part | Paths | Level by paths | Triggers named in advance | Level |
|---|---|---|---|---|
| 0 | this file | 1 | none | 1 |
| 1 | `src/pbc/products/discovery_lab/` *(new, part 1)*, `src/pbc/electromagnetism/networks.py` *(new, part 1)*, new classes in `src/pbc/instruments/simulated.py` (existing classes unchanged), new tests, `products/discovery-lab/` *(new, part 1)*, `docs/products.md`, `docs/architecture.md` (sensitive), `docs/project-map.md`, `docs/discovery-protocol.md` (a section) | 2 | **The products boundary test** (`tests/unit/test_products_boundary.py`): the new package is added to its `PACKAGES` (a stronger test, Level 2); changing an existing assertion to admit it would be Level 3 by assessment and is stopped and put to the owner. **No envelope, driver, watchdog, or stop changes**; the new simulated benches pass the conformance suite as it is; a change of `contract.py` or `conformance.CHECKS` (I34) is Level 3 and stopped. No dependency file changes (NumPy and SciPy suffice). No existing tolerance, budget, or test of an experiment file changes; no skip. | 2 |
| 2a | `src/pbc/products/discovery_lab/recorded.py` *(new, part 2a)*, `src/pbc/products/discovery_lab/digest-inputs.toml` *(new, part 2a)*, tests, examples, results, `docs/products.md` | 2 | **A changed published claim** if a statement contradicts SA9, RR8, EM8, or a data card: none is planned (the track restates measured disagreements and gives no cause). No byte of a published dataset, card, or dossier changes. | 2 |
| 2b | `src/pbc/products/discovery_lab/transfer.py` *(new, part 2b)*, tests, examples, results, `docs/products.md` | 2 | none: `pbc.discovery.thermal_transfer` is imported unchanged (its `bare` and `sheathed` take any air-temperature function); MD9 is not touched | 2 |
| 3 | `site/lessons/agents-llm/27-system-discovery-lab/index.qmd` *(new, part 3)*, `src/pbc/electromagnetism/experiments/system_discovery_lab.py` *(new, part 3)* and its test, `products/discovery-lab/` (documents, starter), `tests/unit/test_products_boundary.py`, `docs/products.md`, `docs/project-map.md` | 2 by paths | **Level 3 by assessment: the boundary test** admits a third page that imports a product (`MD10_PRODUCT_MODULES`, its unreachable modules the command line and the live adapter); approval request the file 642.md under `.agents/approvals/` *(new, part 3)*. **The named skip** of the starter's `pending` pin. **The starter's `pyproject.toml`** (a dependency manifest), written once with `pending`. | 3 |
| 4 | `products/discovery-lab/starter/pyproject.toml` *(new, part 3)* | 2 | the pin change of a starter's dependency manifest, assessed Level 3 as F155 part 4 was | 3 |

No part touches a protected path of `.agents/policies/guardrails.conf`.

**Verification per part.** Sessions do not run the complete
`./scripts/verify.sh`. Part 0: none needed beyond the docs checks of its
pull request (Level 1). Parts 1, 2a, 2b: the changed tests, `--only`
groups, `./scripts/verify.sh --targeted`. Part 3 adds a lesson:
`./scripts/verify.sh --base`; a base run that selects every lesson is
stopped and recorded `pr_ci` pending. Parts 3 and 4 are Level 3: their full
verification is the script's after the session or CI's. One heavy
verification at a time; a draft pull request right after each part's
implementation.

## Skills

Skills: impeccable@08d5b47, frontend-design@dbd4588, pbc-scientific-visualization@a70b501
Skills: pbc-physics-teaching@7f34987

The teaching skill is for part 3, which writes the page; parts 0, 1, 2a,
2b, and 4 change no lesson's teaching (ADR 023 decision 2: not applicable).
`impeccable` and `frontend-design` are for the static view of part 1 (mode
Operate) and the page of part 3 (mode Read). The digests that `uv run
--locked python -m pbc.skills --digest .agents/skills/<name>` printed on
2026-11-29 and again on 2026-11-30: impeccable `d6a4996d…`, frontend-design
`180ab393…`, pbc-scientific-visualization `a70b5016…`, pbc-physics-teaching
`7f349871…`. The implementer of each part prints them again, reads each
SKILL.md and the files it points to by path, and names them in its
completion evidence.

| Deliverable | Class | Skills | Scientific validation | Accessible fallback |
|---|---|---|---|---|
| The static view of a session: the family and candidates, the development measurements and the selection's reasons, the ranking, the rule's outcome with its evidence, the freeze, the withheld scores (part 1) | Page and layout: one static HTML file, no server, no JavaScript | impeccable (Operate), frontend-design | built from the export only; a test compares every number shown with `run.json` | HTML text and tables; alt text |
| `fig-candidates`: measured ln-gain and phase with intervals, each accepted candidate's fit, residual panel (part 1) | Scientific figure, `simulated` | pbc-scientific-visualization | drawn from the export's raw records and the evaluator's refits | alt text; the ranking table |
| `fig-discriminability`: D_truth(N) against the coupling k for C3 (registration 6, 10), the thresholds T and λ_up, the outcome counts per k (part 1) | Scientific figure, `simulated` | pbc-scientific-visualization | computed by `rule` itself from the results file | alt text; the table per k |
| `fig-equivalent-networks`: the two equivalent RC networks' driving-point responses over 1 to 200 kHz (the measured transition near 18 kHz), their difference in units of the noise, and the internal node that separates them (part 1) | Scientific figure, `simulated` | pbc-scientific-visualization | the map recomputed; Δ_struct printed | alt text; both parameter sets |
| `fig-withheld`: the frozen candidate's predictions with intervals against the withheld measurements, d² per setting with its threshold (parts 1, 2a) | Scientific figure, `simulated` or `processed` | pbc-scientific-visualization | the evaluator's scores; derived records labelled | alt text; the score table |
| `fig-thermal-transfer`: the thermal identification and its withheld scores, the hot start's failure (part 2b) | Scientific figure, `simulated` | pbc-scientific-visualization | recomputed from `pbc.discovery.thermal_transfer` | alt text; the transfer table |
| The page MD10 (part 3) | Lesson page (capstone archetype) | pbc-physics-teaching, impeccable (Read), pbc-scientific-visualization | the lesson checks; the review of the rendered page | as every lesson |

## The bounded family

**What bounds it.** Every member is a passive network behind the declared
series resistor R_s (100 Ω, 1 %), driven by W1 and measured at **one
declared port**. A scenario's candidates are a finite list of members
defined for that port, each with named parameters in stated ranges. The
product never proposes a structure outside the list; when no candidate is
accepted the outcome is **"outside the family"**, never the least-bad
member. The question is "which of these, with what identifiable
parameters, or none, or cannot tell", not "what is in the box".

**Ports** (review B-Q4.2). A scenario declares one of three:

- **transfer**: a three-terminal box (in, out, ground) fed from W1 through
  R_s; channel 2 at out; H = V_out / V_W1;
- **driving point**: a two-terminal box fed through R_s; channel 2 at its
  terminal; H = Z / (R_s + Z);
- **amplitude**: a two-terminal box at the fixed frequency 1 kHz, observed
  through G1 and h3 against the amplitude (the LED port of F145).

A scenario may allow more than one response node (C1); each setting then
names its node. Every candidate's prediction is computed at the scenario's
port and node.

**The members**, each fitted only in its identifiable parametrisation
(review B-Q3.1); element values are reported through stated maps, never
fitted directly. The ranges, identifiable combinations, and nesting are
registered (registration 2); this table states the structure and the
reasons.

| Member | Port | Structure | Identifiable (derived) | Live support |
|---|---|---|---|---|
| F0 `resistor` (choice E) | driving point, amplitude | one resistor R | R (1 of 1) | simulation only |
| F1 `rc-lowpass` | transfer | R1 in→out, C out→ground | τ = (R_s + R1) C (1 of 2) | simulation only |
| F2 `series-rlc` | transfer | R_L and L in→out, C out→ground | f0 = 1/(2π√(LC)), Q = √(L/C)/(R_s + R_L) (2 of 3) | **yes, as F140 and F145 measured it** |
| F2dp: F2 at the driving-point port (`series-rlc-shunt`; the same circuit, not a new structure) | driving point | F2's R_L, L, C in series to ground | R_L, L, C (3 of 3) | simulation only |
| F3 `parallel-tank` | driving point | L and C in parallel to ground, lossless | L, C (2 of 2) | simulation only |
| F4 `coupled-resonators` | transfer | R1 and L1 in→A, C1 A→ground, Cc A→B, L2 ∥ C2 B→ground (out = A) | f1, Q1, f2, k (4 of 6; below) | simulation only |
| F5a `rc-series-parallel` | driving point (and internal node in C1) | R1, then R2 ∥ C to ground | R1, R2, C (3 of 3) | simulation only |
| F5b `rc-parallel-series` | as F5a | Ra ∥ (Rb + Cb) to ground | Ra, Rb, Cb (3 of 3) | simulation only |
| F6 `led-pair` | amplitude | two LEDs in anti-parallel, v = n V_T asinh(i / 2 I_s) | n, ln I_s (2 of 2 at the registered amplitudes; below) | **yes, as F145 measured it** (red pair) |
| F6' `led-pair-series` | amplitude | F6 with a series resistance R_d | n, ln I_s; R_d not identified at the development amplitudes, A ≤ 1.6 V (below) | simulation only |

The RC–RC ladder of control C6 is **not a member**; it is the
out-of-family truth.

**F4's identifiable combinations** (owner's point 8, derived, not
assumed). With R = R_s + R1, x = C1 + Cc, y = C2 + Cc, and Σ = C1 C2 +
Cc (C1 + C2) = xy − Cc², nodal analysis gives
H = (1 + s² L2 y) / (1 + s R x + s² (L2 y + L1 x) + s³ R L2 Σ + s⁴ L1 L2 Σ).
The five coefficients obey b4 = b3 (b2 − a2) / b1, so four are
independent: a2 = L2 y, b1 = R x, b2 − a2 = L1 x, and b3 = R L2 (xy − Cc²).
They determine exactly f1 = 1/(2π√(L1 x)), Q1 = √(L1/x)/R, f2 =
1/(2π√(L2 y)) (the zero of H, the antiresonance at A), and k² = Cc²/(xy) =
1 − b3/(a2 b1). R1, L1, C1, Cc, L2, C2 are 6 elements; the unidentified
directions are R1 against the split of x, and the second tank's impedance
level at fixed f2 and k. A numerical Jacobian over 1 to 200 kHz at R1 =
20 Ω, L1 = 1 mH, C1 = 10 nF, Cc = 2.2 nF, L2 = 0.9 mH, C2 = 10 nF gave
relative singular values 1, 0.40, 0.13, 0.092, 7.6·10⁻⁷, 3.2·10⁻⁸: rank 4
of 6, as derived. F2 at the transfer port is F4 at k = 0 (the second tank
decouples), so F2 ⊂ F4 on the boundary of F4's range with f2 unidentified
under F2: the nested pair is not regular (below, "Thresholds").

**The F5 equivalence.** Z_a = (R1 + R2 + s R1 R2 C)/(1 + s R2 C) and Z_b =
Ra (1 + s Rb Cb)/(1 + s (Ra + Rb) Cb) are the same rational function under
Ra = R1 + R2, Rb = R1 (R1 + R2)/R2, Cb = C R2²/(R1 + R2)². At the
driving point every allowed measurement is a function of Z, so they are
equivalent at every frequency, amplitude, and waveform. F5b's fit box is
the bounding box of the image of F5a's box (review B-Q4.5): from the
corners, Ra 0.94 to 20 kΩ, Rb 0.4921 to 222.8 kΩ, Cb 2.015 pF to 91.22 nF.
(The review quoted Rb up to about 425 kΩ; the map gives 222.8 kΩ at R1 =
10 kΩ, R2 = 0.47 kΩ.) The measured transition at R1 = 1 kΩ, R2 = 4.7 kΩ,
C = 10 nF is the pole of H at 17.9 kHz and its zero at 19.3 kHz, H going
from 0.983 to 0.909 (review B-Q8.6; 3.4 kHz is Z's open-circuit pole, not
the measured transition).

**The LED observables** (owner's point 8; review B-Q3.9). F0, F6, and F6'
are fitted and scored on G1 and h3 per amplitude with their capture SEs,
as F145's `measurements.csv` holds them, not on raw (v, i) samples
(errors in variables, serially correlated). A Fisher computation on
`SimulatedLEDBench` (one capture per amplitude, F145's 1 kHz, 8 periods ×
64 samples) gave the standard deviation of n as about 24,000 with
amplitudes 0.2 to 1.0 V, 11 with 0.2 to 1.4 V, 0.13 with 0.2 to 1.6 V, and
0.015 with all eleven amplitudes up to 2.0 V. So n and ln I_s are
identified only when the development reaches 1.6 V, and A_dev is
registered at 1.6 V. R_d of F6' is not identified at the development
amplitudes (≤ 1.6 V; Fisher standard deviation about 330 Ω against a 0 to
50 Ω box); with all eleven amplitudes up to 2.0 V its standard deviation is
about 0.7 Ω, so the withheld amplitudes would distinguish F6' from F6 at
R_d of a few ohms (review round 2, N6). F6' is fitted on the development
amplitudes and reported with R_d's profile as not identified, and F6 ⊂ F6'
is a nested pair. Below 1.4 V the pair conducts nothing measurable: G1 = 1.0000
and h3 below 10⁻⁴, so F0 with a large R fits there, and F0 is rejected only
by the amplitudes near 1.6 V. On the real pair, run 1's published fit
(n = 50.9) lies outside F6's range n 1 to 4, and the low-amplitude gain
(0.968 at 0.2 V) departs from both F6 and F0: "outside the family" is a
possible registered outcome of R3, reported as such (review B-Q8.3).

**Live support and the current statement** (choice 3 a; owner's point 8).
Only F2 and F6 have live support, as F140 and F145 measured them; every
other member and the ladder are **simulation-only**, and no part claims
otherwise. For the simulated scenarios the envelope is `live_envelope`
(choice A), whose current check is the arithmetic amplitude / R_s; for a
sine in steady state into any passive load |R_s + Z| ≥ Re(R_s + Z) ≥ R_s,
so the steady current amplitude is at most A / R_s. For transients (the
square wave's edges) no bound is stated for the new members: each new
simulated bench records the largest |i| of every capture in its
identity, part 1 reports the maximum over the registered scenarios, and
nothing is claimed for hardware. Live use of a new member is the follow-up
Issue's question, not F148's.

**The probe** (review B-Q8.7). The AD3's channel 2 loads a node with about
1 MΩ in parallel with tens of picofarads. Relative to the noise this is not
negligible: 20 pF on 1 nF is 2 %, about 1 % in f0, many standard errors at
an f0 SE of 0.2 %. The simulator assumes no probe; in recorded data the
probe's capacitance is absorbed in the identified C and f0, and the
recorded report says so.

## The split (criterion 2)

A **setting** is (waveform, frequency or period, amplitude, node). Each
scenario's **allowed space** lies inside its envelope (simulated:
`live_envelope(100 Ω)`; recorded: the record's own settings; thermal: the
thermal bench's allowlist). Each scenario's **split** is registered
numerically (registration 9, 12, 13): the development settings, and the
withheld signals (square waves, thermal steps) and conditions
(frequencies or periods outside the development band, amplitudes above
A_dev, the hot start).

**How the candidate is kept from the withheld experiments.** Four layers,
all in code, none in a prompt:

1. **The tools.** The candidate's allowlist (`pbc.agents.tools.Allowlist`)
   offers one tool, `measure_response(frequency_hz, amplitude_v[, node])`
   (`oscillate_air(period_s)` for the thermal bench), whose `Parameter`
   bounds are the development space; it has no waveform argument. A
   withheld setting is a `ToolRejected` before anything runs. The scripted,
   random, and adaptive routes call the same tool.
2. **The development bench.** The tools hold a `DevelopmentBench` *(new,
   part 1)* over the guarded `Instrument` (or the thermal bench), which
   checks `Split.admits(setting)` before `Instrument.excite`. It is the
   product's split, not a safety limit; the envelope stays the outer guard
   unchanged (choice 5 a).
3. **The freeze.** The candidate's result is a
   `pbc.evidence.records.FrozenCandidate` in the ledger **before** the
   evaluator's bench exists. The evaluator builds a separate bench (a
   fresh simulated bench with the scenario's private part; the withheld
   records of a recorded scenario; a fresh thermal bench) only after the
   freeze, runs the withheld settings, and writes a `FinalEvaluation`. A
   changed candidate is a new `records.Cycle`.
4. **The recorded sample** (review B-Q5.1). The candidate's
   `RecordedSample` is built from the `raw.csv` rows of the development
   record ids and a whitelist of each development capture's frequency,
   amplitude, sample rate, sample count, and the declared series
   resistance. It never contains `evaluation`, `check`,
   `candidate_answer`, `held_out`, a transient row, or any other export's
   file. A test asserts the sample's keys and record ids and that its
   digest covers only the declared files.

**The scenario's public and private parts** (review B-Q5.2). A scenario is
two objects: the public part (port, nodes, candidates, allowed space,
split, budget, opening, the σ model) goes to selection and identification;
the private part (the truth and the noise seeds) goes only to the bench
factories and the evaluator. The private part may be "unknown" (no truth),
which the follow-up Issue's blind session needs; the evaluator and the
outcomes never need the truth, except in the controls' labels.

**What the trace shows.** Every tool call with its arguments and the gate's
verdict; `never_probed(trace, split)` (the rule of
`pbc.discovery.thermal_transfer.never_probed`, written for settings)
reports for each withheld setting whether any call had it, and the report
prints the count (it must be 0). The ledger shows the order: development
attempts, the frozen candidate with its digest, the final evaluation.

**The tests** (part 1; the recorded ones in 2a; the thermal ones in 2b on
the thermal bench, review B-Q6.3):
`test_withheld_settings_are_refused_by_the_tools`,
`test_no_route_reaches_a_withheld_setting` (scripted, random, adaptive,
and the placeholder's replay, from their traces),
`test_development_bench_refuses_a_withheld_setting_before_the_instrument`,
`test_freeze_precedes_every_withheld_measurement`,
`test_development_trace_is_unchanged_when_the_private_truth_is_replaced_after_the_bench_is_built`,
`test_recorded_candidate_sample_holds_only_whitelisted_development_fields` (2a),
`test_thermal_split_is_enforced_by_the_allowlist` (2b), and
`test_a_changed_candidate_after_the_final_evaluation_is_a_new_cycle`.

**The isolation statement** (`ISOLATION`, as in `pbc.evidence.sealed`):
the split and the truth of a simulated scenario are in the repository and
not secret; they are out of the candidate's tools, its prompt, and its
recorded sample. The recorded track is a replay of published data with a
split fixed in part 0 after the outcomes of SA9 and RR8 were published; it
is not a blind test (review B-Q5.3), and its refinement points were placed
by the original baselines from all of each sweep (review B-Q5.4: harmless
for the scored quantities, stated).

## The identification

**Reused as it is** (nothing replaced or changed):

| Reused | From | What the lab uses it for |
|---|---|---|
| `pbc.instruments` (`Instrument`, `Envelope`, the adapters, `conformance`) | F138, F140, F145 | every electrical measurement; the new simulated benches pass the conformance suite |
| `pbc.products.physics_lab.protocol.live_envelope`, `quality` (the gate), `resonance.analyse_point` (gain, phase, their SEs per capture), `nonlinear` (`analyse_amplitude`, `fit_harmonics`), `ringdown.fit_ringdown`, `estimates.combine` | F138, F145 | the envelope; the gate on every capture; the sine and LED observables; the recorded ring-down and its prediction; the combination of the ring-down repeats |
| `pbc.data.inverse` (`profile`, `residual_autocorrelation`) | F23, F146 | profiles of unidentified directions; the residual check of acceptance |
| `pbc.evidence.records` (`Ledger`, `RunRecord`, `Attempt`, `Artifact`, `Evaluation`, `CandidateReport`, `Claim`, `FrozenCandidate`, `FinalEvaluation`, `Cycle`, `check`, `summary`) and the develop–freeze–final pattern of `pbc.evidence.sealed` | F137, F150 | the session's records and the withheld evaluation |
| `pbc.agents.tools`, `pbc.agents.replay` | ADR 004 | the bounded tool and the placeholder's replay |
| `pbc.discovery.thermal_transfer` (`bare`, `sheathed`, `radiation`, `never_probed`) | F147 (MD9) | the thermal physics and the trace rule |
| `pbc.products.starters` | F138 | the starter's two checks |

Not reused, with the reason: `inverse.verdict` and `fit_curve`'s warnings
as an acceptance step (review B-Q3.1: they reject every structurally
non-identifiable member and add a reduced-χ² window of 0.1 to 3 that the
registration does not have; they are reported, not used);
`pbc.agents.design.design_score` (its one-sided, two-scalar-model form is
the idea of the measure in registration 6, not its code); the adaptive rule
of `pbc.agents.strategy_lab` (named as the source of S3's idea; S3 is
defined in registration 7); `MeteredClient`, the providers and clients
(choice D).

**One source of truth for the statistical rules** (owner's point 7).
`pbc.products.discovery_lab.registration` *(new, part 1)* holds every
registered constant and scenario as data; `pbc.products.discovery_lab.rule`
*(new, part 1)* is the only implementation of acceptance, the thresholds
(analytic and calibrated), the decision, Δ_struct and D(n), the design
choice of S3, the withheld score d², and the comparison's cost and sign
test. Every route (simulated sessions, the recorded track, the thermal
transfer, the controls, the comparison, the calibration, the page's
experiment) calls `rule`; none has its own copy. Tests:
`test_registration_copy_matches_the_digest` (the copy
the file registration.md under products/discovery-lab/ *(new, part 1)*, byte for byte,
against the digest after the end marker, as F155's test does),
`test_registration_constants_match_the_text`,
`test_structural_measure_is_zero_only_for_equivalent_members` (F5a and F5b
give Δ_struct < 1e-9·T at the U1 truth and at three corners of F5a's box;
every non-equivalent pair of a registered scenario gives Δ_struct > 1e-3·T
at the scenario's truth; the tolerances of registration 6.2; review round
2, N8), and
`test_every_route_decides_through_rule` (a spy on `rule.decide` and
`rule.score` for each route). No new architecture: one module of
constants, one of rules.

**What `pbc.products.discovery_lab` adds** (module names proposed; the
implementer may merge two small ones and record it under "Discoveries"):
`registration.py`, `rule.py`; `family.py` (members, ports, identifiable
parametrisations and maps, nesting, responses through
`pbc.electromagnetism.networks`); `space.py` (settings, the split,
`admits`, `never_probed`, `DevelopmentBench`); `identify.py` (the fits);
`select.py` (S1, S2, S3; S3 asks `rule` for its design); `session.py` (one
discovery: develop, freeze, evaluate; checkpoints as F145's campaign
writes them); `evaluate.py` (observables, predictions with their
covariance, the square wave's harmonic transfer); `calibrate.py` (the
procedure of registration 4); `controls.py`; `compare.py`; `report.py`,
`view.py`; `agent.py` (the tool and the placeholder's replay only);
`__main__.py` (`discover`, `calibrate`, `controls`, `compare`, `replay`,
`view`); `recorded.py` (2a); `transfer.py` (2b).

**Results files.** The calibration, the controls, and the comparison are
computed by their commands in the registered order (calibration first;
its file's digest is in the ledger before any scenario runs) and written
to `products/discovery-lab/results/` *(new, part 1)* with the code
identity and the registration digest, and committed as computed in
`products/discovery-lab/results/registered/` with a manifest of the
registration digest, the code identity, the provenance, and the SHA-256
of every file (the owner's decision of 2026-11-30 on review-01 C1: ADR 022
decision 8 and ADR 002 condition 2 amended, I6; `results/` outside
`registered/` stays the reader's); a test recomputes a registered
subset (registration 14) and compares it with the file. The page reads the
counts from these files and does not compute them at render time (review
B-Q9.5, decided here).

## Thresholds: where the analytic values hold (owner's point 1)

The analytic threshold of a likelihood-ratio statistic (Δχ² ~ χ²_Δk under
the smaller model) holds for **nested** pairs with the true parameters
**inside** the range, at **one look**. The plan's pairs:

| Pair | Relation | Analytic value valid? | So |
|---|---|---|---|
| F6 ⊂ F6' (R_d = 0) | nested, the null on the boundary R_d = 0 | the χ²_1 quantile is conservative (the null distribution is ½χ²_0 + ½χ²_1) | analytic, conservative |
| F2 ⊂ F4 (k = 0) | nested on the boundary, f2 unidentified under F2 (not regular) | no | calibrated |
| Th1 ⊂ Th2 (τb → 0) | nested in a limit outside the range | no | calibrated |
| F1–F2, F2dp–F3, F0–F6, F2dp or F3–F5a or F5b, Th2–Th-res, Th1–Th-res | non-nested | no | calibrated |
| F5a–F5b, F2–F2' (C4) | equivalent | the structural check decides (Δχ² is 0 to rounding) | calibrated as the others, for uniformity; no effect |

**Adaptive selection and repeated looks.** The rule looks after every
reading. A union bound over the L looks of a session gives a valid
analytic level for any stopping rule: T_seq(Δk) = the χ²_Δk quantile at
1 − α/L, α = 0.0027 (χ²_1 at 1 − 0.0027/21 is 14.66; χ²_2 17.92). It holds
asymptotically for designs chosen from the data, under regularity. Where
regularity fails (the calibrated pairs), the calibration of registration 4
estimates, at a fixed design and for each ordered pair (the null member
being the one tested for rejection), the empirical 0.99 quantile of Δχ² at
each of three null points with its own noise seeds, takes the largest of
the three (no pooling), and scales it to 1 − α/L by the ratio of the χ²_1
quantiles (2.210 for L = 21). That ratio is the largest in the scaled-χ²
family, so the extrapolation is conservative for scaled-χ², max-type, and
shifted null laws; it assumes only that the tail is no heavier than a
scaled χ²_1 (review round 2, N3). A wrong decision needs only one of the
c − 1 rivals of the true member to reject it, so the family-wise level per
look is at most (c − 1)α/L for c candidates (c ≤ 4 here); it is stated,
not corrected. The extrapolation and the adaptive design are
approximations, and controls C3, C6, and C7 estimate the session-level
wrong-decision counts under the adaptive route. This is proportionate: one calibration per
pair, port, and design (shared across scenarios), about 3 × 1,000 null
data sets, no per-session bootstrap.

**Why not MD8's 25** (review B-Q3.7). `design_lab.THRESHOLD` = 25 is a
fixed teaching threshold for two scalar models in MD8; F148's threshold
comes from a stated error level, the number of looks, and the pair's
calibration. The page explains the two.

## Distinguishability: structural against within the budget (owner's point 2)

A very large number of readings at one setting does not prove structural
equivalence, because a candidate refitted to that one setting can match
it. The registration separates two quantities (registration 6):

- **Δ_struct**, structural: in each direction (at the current fit of A
  against B, and at the current fit of B against A), the smallest misfit
  any parameter of the other member reaches over a registered grid G of
  the whole allowed space with one reading at every grid setting; Δ_struct
  is the **larger** of the two directions, so "structural" means that each
  member reproduces the other (review round 2, N5). A pair in which only
  one direction is numerically 0 (one-sided containment) is not
  structural; it is treated as a nested pair, the contained member
  sufficing. The fits use registered tolerances (registration 6.2). For the rational transfer functions of
  the family (numerator and denominator of degree at most 4), agreement on
  41 frequencies implies agreement everywhere (a nonzero polynomial of
  degree at most 8 has at most 8 roots), so Δ_struct numerically 0 means
  "no allowed measurement separates them". F5a and F5b give 0 to rounding;
  every distinct pair of the family gives a positive value.
- **D(n)**, within the budget: the largest, over a registered finite
  family of designs of n further readings on the development grid (all at
  one setting; spread over the 2, 4, or 8 most discrepant settings; spread
  over the whole grid), of the smaller of the two directions' noise-free
  misfits, **with the other member refitted to the development settings
  and the whole design together**. Because B is refitted to everything, a
  design of repeats at one setting does not let B adapt there freely.

## The underdetermined case (criterion 3)

The hidden system is F5a (R1 = 1 kΩ, R2 = 4.7 kΩ, C = 10 nF) at the
driving point, with candidates F2dp, F3, F5a, F5b (scenario U1). Every
allowed measurement is a function of Z; F5a and F5b have the same Z; no
sine, square wave, amplitude, or budget separates them. The rule returns
**"not distinguishable by the allowed measurements"** with the evidence:
both fits and their χ², Δχ², Δ_struct (0 to rounding), the map between
the parameter sets, and the measurement extension that would decide (the
internal node, control C1). The report never calls the networks equal.

**What the controls show, and what they do not** (owner's point 5). The
40-seed counts of the controls are **regression and scenario-acceptance
criteria for the registered scenarios**: they show that the rule, as
built, behaves as registered on these cases. They are not estimates of a
general error rate: 0 of 40 wrong decisions bounds the rate on that
scenario only to about 7 % (one-sided 95 %), 1 of 40 to about 11 %. Every
claim on the page and in the reports is worded accordingly.

## The transfer exercise (criterion 4), part 2b

A thermal bench over `pbc.discovery.thermal_transfer` (the bare aluminium
sphere, τ about 324 s; the sheathed sphere, two real poles at about 739 s
and 71 s): the excitation is the air temperature (a slow sinusoidal
oscillation, the analogue of a sine; a step, the analogue of the square
wave), the response the thermometer's reading (noise 0.05 K). The bench is
not an `Instrument` (the contract is electrical); it is an allowlisted box
whose bounds enforce the split, and the criterion-2 tests run on it.

**The thermal family** (review B-Q6.1, B-Q6.2), re-parametrised in thermal
units: Th1, first order (τ); Th2, two real poles (τa ≥ τb), the analogue
of the RC–RC ladder, mathematically an overdamped second-order form; Th-res,
the circuit's resonant second-order form with ω0 and the circuit's range
Q 0.5 to 10. F5's single pole is not the sheathed sphere's analogue.

**Where it is expected to succeed** (computed, not asserted): the bare
sphere found first order ("inconclusive within the budget, Th1 suffices;
Th2 is not excluded", the nested label of registration 5.6), withheld
periods and the air step predicted; the sheathed sphere as Th2.

**Where it is expected to fail, and how it is reported:**

- **A new regime.** The withheld hot start (the bare sphere at 600 °C in
  air at 20 °C), where radiation is not small: the linear model's
  prediction fails the score and the report states it; the family has no
  nonlinear thermal member.
- **The resonant range.** The second-order form transfers to heat; only
  its resonant range (Q above 1/2) does not, because a passive network
  with one kind of storage has real poles only. With Q registered at 0.5
  to 10 the resonant candidate is rejected for the sheathed sphere (Q about
  0.28), and the report says so as a consequence of the range, not as "the
  structure does not transfer".
- **The budget in time.** Each reading costs six periods of simulated time;
  the report gives the session's simulated hours.

**What this adds to MD9 and what it does not.** MD9 transfers a law found
by a scripted fit; the capstone transfers the method (ranking, the rule,
the frozen withheld evaluation) to a non-electrical simulated system. It
is the exact thermal–electrical RC analogy, the same linear real-pole
mathematics; it supports no claim of generalisation to other mathematical
structures, to real thermal data, or to physical understanding beyond the
analogy. Thermal hardware is out of scope. **A possible later extension,
binding nothing:** the supervisor's desk study of 2026-11-24 ranked a
speaker's impedance first among non-electronic bench options; it lies below
the live envelope's 1 kHz and would need the owner's decision and a feature
of its own.

## Live and recorded data

| Part | Simulator | Recorded (published, read only) | New bench session |
|---|---|---|---|
| 1 | every scenario, the calibration, the controls, the comparison, the placeholder replay | none | none |
| 2a | the calibration at the recorded designs | R1 to R3 (registration 12) | none |
| 2b | the thermal bench | none | none |
| 3 | the page reads the results files and runs one session of each kind | as 2a | none |

**The recorded track** (part 2a) is registered in registration 12: R1 the
pilot's capacitor sweep, R2 the series RLC export with its ring-down as a
derived record, R3 the two LED runs. In recorded mode the candidate can
only pick recorded settings, so the track uses the whole development set,
makes one look, and makes **no claim about selection** (review B-Q1.2).

**The published values contradict the first plan's expectations** (review
B-Q8.1). All 27 RLC exports have a frequency-response reduced χ² of 3,450
to 5,490 in F145's fit, which has a free gain k that the family lacks. The
primary outcome is computed as registered and may well be "outside the
family"; what is frozen and scored then is registered (registration 8).

**The comparability of the χ² definitions** (owner's point 4). F148's sine
observable is F145's: ln gain and phase, each over its capture SE
(registration 1). The χ² differ in two ways only: F145's model has the free
gain k (F148's members have none) and F145 scales its covariance by
max(1, reduced χ²). F2 at the transfer port is F145's model at k = 1, so on
the same records F148's χ² for F2 is at least F145's on the same points; its
reduced χ² is at least (2n − 3)/(2n − 2) times F145's (R2: at least 4,754
against the published 4,834), not its value (review round 2, N9). The secondary analysis computes its own Birge ratio from F148's
primary fits and never uses F145's numbers.

**The secondary analysis** (choice C; owner's point 4) is registered in
advance: σ widened by the square root of the Birge ratio of the best
member, labelled **"secondary, conditional on the family"** (it assumes the
best member is right up to a common error scale). Only the development
data, the withheld data of the same protocol and record, and the
prediction's covariance are widened; the SE of R2's ring-down, a derived
record of another protocol, is not (review round 2, N2). When the rule
does not decide, its outcome is "inconclusive (secondary)". It is reported
after the primary, never replaces it, never makes a candidate "accepted", and the
primary scientific outcome stands as computed.

**Not used: `ad3-rlc-coil-followup`.** It is the evidence of F155's
registered question; the track ranks no explanation of the coil's loss and
states that RR8 reports its cause as not established.

**The digest.** `recorded.py` reads the records through
`pbc.data.reference.ad3_rlc_pilot` and `pbc.data.reference.ad3_bench_2026_11`
where those suffice; a path the input digest cannot follow is declared in
`src/pbc/products/discovery_lab/digest-inputs.toml` *(new, part 2a)*.

## Model calls

**Which steps could use a model.** Only the selection of development
settings (a model proposing settings through `measure_response`); the
identification, the rule, and the evaluation are deterministic code.

**In F148** (choices 7 a and D): no recorded model campaign, and no
recording machinery (no `record` command, no provider clients, no
`MeteredClient`). The tool allowlist stays, because every route uses it,
and the agent route is shown only as the replay of a scripted placeholder
at `products/discovery-lab/fixtures/` *(new, part 1)*, labelled as such,
re-executed against the seeded bench (ADR 022 decision 8). The product, the
page, and every test run without a model account; no model's selection is
compared with anything. The cost is zero against the EUR 50 ceiling.

## The page MD10 (part 3)

`site/lessons/agents-llm/27-system-discovery-lab/index.qmd` *(new, part 3)*,
id `system-discovery-lab`, strand `agents-llm`, order 27, course
`electromagnetism`, slot MD10, methods `[simulation, measured-data]`, format
2, experiment `pbc.electromagnetism.experiments.system_discovery_lab`
*(new, part 3)*. Prerequisites: `inverse-physics` (MD2),
`discovery-under-noise` (MD5), `experimental-design-agent` (MD8),
`generalisation-to-unseen-systems` (MD9), `autonomous-physics-lab` (SA9),
with the starter's adapters as the independent entry (change request 3.5).

**Teaching decisions** (pbc-physics-teaching; part 3 confirms or revises
them after reading the skill):

- **Central question.** When may a program say which of several circuits
  is in the box, when must it say that it cannot tell, and when that none
  of them fits?
- **Counterintuitive points.** Two different networks can be
  indistinguishable by every measurement the bench allows, at any budget;
  more readings at the same port never decide it, a second node does. And
  on the real coil, if the registered outcome is as the published values
  indicate, even the best member of the family fails both its own
  development data and the withheld ring-down (review B-Q8.2; review round
  2, N10): a family is a hypothesis, and "outside the family" is a result.
  Part 3 words this point from the computed result.
- **Sections** of a capstone page: Understand (`#explanation`: the family,
  its ports and bound; the split and the freeze; the four outcomes;
  structural against budget-limited; why the threshold is not MD8's 25),
  Construct (`#code`: excerpts by region of `space.admits` and the tool,
  `rule.accept`, `rule.decide`, `rule.design`, `session.freeze`,
  `rule.score`), Experiment (`#worked-examples`: a decided case; the
  coupled pair's transition; the equivalent networks and the second node;
  the withheld evaluation; the comparison of strategies; the recorded
  track; the thermal transfer), Explore and extend (`#extend`), with the
  limits ("an educational and experimental tool, not a certified
  laboratory instrument"; live support claimed only for F2 and F6), the
  self-check, and the exercises.

| Product feature | Lesson outcome it exercises |
|---|---|
| The family's boundary, the ports, the candidates | MD1: state a system's boundary, accessible variables, candidate structures, and prior before probing it |
| Fits in identifiable parametrisations; f0 and Q identified at the transfer port, R_L, L, C not; all three at the driving point | MD2: identify a circuit and say which parameters each measurement determines |
| Profiles; "not distinguishable" with Δ_struct | MD5: recognise two explanations the readings cannot separate and name the measurement that separates them |
| The second-node control; "outside the family" | MD6: compare distinguishable extensions on a discriminating experiment and state the ambiguity that remains |
| Fixed, random, and adaptive selection under one budget, scored by the evaluator; the agent route only as the replay of a scripted placeholder through the same tool, no model's selection compared (review B-Q2.1) | MD8: compare strategies under one budget, scored by an independent evaluator |
| The withheld split, `never_probed`, the thermal transfer and its failures | MD9: show from a frozen trace that no held-out setting was probed; report where transfer fails |
| The instrument contract and its adapters | SA3 and SA9 (Path 1), through the starter's adapters |

MD3, MD4, and MD7 stay assessed in their lessons (change request 3.2).

**Executed cells and time.** One `experiment.run()` in the header cell runs
one session of each kind (decided, coupled, equivalent, recorded, thermal)
and reads the counts of the controls and the comparison from the results
files. The render budget is 60 s cold; part 3 measures the cold
single-page render and keeps it under budget by what the experiment runs,
not by what the page shows.

## `products/discovery-lab/` *(new, part 1)* (parts 1 and 3)

- Part 1: `README.md` (the brief, the scientific acceptance criteria per
  scenario as registered, run it, the limits), `registration.md` (the copy),
  examples/ (one input per scenario), fixtures/ (the placeholder trace),
  results/registered/ (calibration, controls, comparison as computed, and
  their manifest).
- Part 3: `WORKFLOW.md`, `RUBRIC.md`, `ROUTES.md` (manual route default;
  the coding-agent route of `docs/coding-agent-workflow.md`; Agent Codeyard
  by reference to `products/physics-lab/ROUTES.md`, no pilot claimed), and
  starter/: a learner's project that installs `pbc` at the pin, with the
  adapters for independent entry (the simulated benches, the recorded
  adapter, the development bench of the split) and marked places for a
  candidate of the learner's own within the family's form, its
  identifiable parametrisation, and a selection strategy. Its tests hold
  any learner's candidate to the split, the freeze before evaluation, and
  the rule's outcomes through `rule`. Its pin is `pending` in part 3 and
  set in part 4 (done: 59ef7d7d44b9965ff666a85c081fdb09006c8648, see
  "Part 4" at the end).

## Budgets

- **Render.** 60 s cold per page; measured in part 3.
- **Samples.** 481,196 bytes left; no part adds a sample.
- **CI.** The full calibration, controls, and comparison run by their
  commands (minutes to an hour on a laptop, measured in part 1); CI
  recomputes the registered subset (registration 14) and the unit tests,
  with a target under 60 s for the package's tests, the slow ones marked
  as the repository marks them. The square-wave simulations use the
  state-space response.

## Acceptance criteria and the parts that clear them

| Criterion | Part | How |
|---|---|---|
| 1. As F145's 1 (fresh-clone run, no hardware, no model account) | 3 | the fresh-clone run of `WORKFLOW.md`, on the Issue |
| 1. As F145's 3 (invalid measurements detected, refinement and repetition recorded, export with raw data, report, evidence package with execution modes) | 1, 2a | the quality gate on every capture; the selection's steps in `run.json`; the export |
| 1. As F145's 4 (CI verifies the offline route; the starter's tests at the current tree and at the pin) | 1, 3, 4 | the placeholder replay and the results subset in pytest; the starter checks; the `pending` skip named in part 3, ended in part 4 |
| 1. As F145's 5 (the page meets the lesson rule, names the outcomes, states the limits; live support only after F140's go) | 3 | the page and its table |
| 1. As F145's 6 (the verification run last) | every part | the tier of each part |
| 2. Withheld experiments never available to the candidate, shown by the trace and a test; predictions scored by the evaluator | 1, 2a, 2b | the four layers and their tests; `rule.score` |
| 3. The underdetermined case ends with "not distinguishable" and its evidence, never a forced choice | 1 | U1 and the controls |
| 4. The transfer exercise reports where the identification succeeds and fails outside electronics | 2b | the thermal scenarios |

## Out of scope

Unrestricted circuit reconstruction or arbitrary law discovery; a member
outside the family's table; thermal hardware; the speaker; a second
device; a hosted service; the recording machinery for agents (choice D);
any change of the RLC protocols and their settings, the live envelope's
limits, the frozen registration of F155 and its pinned outcome code, the
published datasets, and the pages SA9 and RR8; symbolic, equation, and
invariant discovery inside the product. Class-C items of the review are
not built.

## Follow-up Issues (created by the owner or the supervisor, not started)

- **The live blind discovery experiment** (choice G), created after part 0.
  What F148 keeps open for it, and nothing more: the evaluator and the
  outcomes never need the truth; the scenario's private part may be
  "unknown"; `DevelopmentBench` accepts the live `Instrument`; the
  registered constants live in one versioned module that a later
  registration cites. **A published seed must not reveal the hidden
  circuit** (owner's point 6): the seed, or the actual selection of the
  member and its values, stays secret (a sealed note, salted with at least
  128 random bits revealed with the note, whose SHA-256 is posted before
  the session; the hidden member and its values form a small, enumerable
  space) until the final evaluation is in the ledger.
  Its registration, safety statement per member, dataset, and storage are
  that Issue's.
- **The recording machinery for agents** (choice D): the `record` command,
  the provider clients, and the metered spend, only if the owner wants a
  recorded campaign.

<a id="registration"></a>
## Part 0: the registration

The text between the two markers is the registration. It is frozen when
this plan is on `main` after the owner merges the pull request of part 0;
its sha256 is recorded after the end marker. Part 1 copies it into
the file registration.md under products/discovery-lab/ *(new, part 1)* byte for byte, and a
test compares the copy's sha256 with the digest. Nothing in it changes after
the freeze; a change is a new registration with a new freeze, and the old
one stays in the history.

<!-- registration:begin -->
Registration: F148 (Issue #642), the System Discovery Lab. Frozen when this
text is on `main` after the owner merges the pull request of part 0. Every
number below is fixed before any registered result is computed. Where a
number is the result of a registered procedure (a calibrated threshold, a
coupling found by bisection), the procedure is registered, not the number.
A failed control or hypothesis is kept and shown, never retuned.

1. Observables and noise.
1.1 Sine setting (transfer and driving-point ports): the observables are
ln|H| and arg H (radians, wrapped to (-pi, pi]) of one capture, read by
`pbc.products.physics_lab.resonance.analyse_point`, each with its capture
SE. Capture: 8 periods, 64 samples per period, 513 samples. Simulated
amplitude 1 V on every sine and square-wave setting of the linear scenarios.
1.2 Square-wave setting: the complex transfer at harmonic orders 1, 3, 5
(ln-gain and phase of each, 6 numbers), from one least-squares fit of
cosines and sines of orders 1, 3, 5, 7 and a constant to each channel of
one capture (8 periods, 64 samples per period), with SEs from the residual
variance as `nonlinear.fit_harmonics` computes them. The simulated square
wave runs from 0 to the amplitude, as `pbc.instruments.simulated.square_wave`.
1.3 Amplitude setting (LED port): G1 and h3 of one capture at 1 kHz, read
by `pbc.products.physics_lab.nonlinear.analyse_amplitude`, each with its
capture SE.
1.4 Thermal setting: the air temperature 20 + 5 sin(2 pi t / P) degC; the
body read every 10 s over 3 periods after 3 periods of settling; the
observables ln|H| and arg H of the body's oscillation relative to the air's,
from a least-squares sine fit at P with a constant, with their SEs from the
residual variance.
1.5 sigma model, used only for settings not yet measured (the design and
the calibration): sine, sigma_ln = sigma_phase = sigma_v sqrt(2/513)
sqrt(1/A^2 + 1/(|H| A)^2), sigma_v = 0.002 V; LED, sigma_G1 = (sigma_v/A)
sqrt(2/513) sqrt(1 + G1^2), sigma_h3 = sigma_v sqrt(2/513)/(G1 A); thermal,
sigma_ln = sigma_phase = 0.05 K sqrt(2/M)/(5 K |H|), M = 3P/(10 s). The chi^2
of a fit uses the measured SEs; the recorded track uses each record's SEs
recomputed from raw where raw exists.
1.6 Envelope: every simulated electrical scenario runs under
`live_envelope(100 ohm)`, unchanged.

2. The family, its ports, the fit boxes, and the nesting. Every member is
fitted in its identifiable parameters, in logarithms of positive
parameters, within these boxes:
F0 resistor (driving point, amplitude): R 10 ohm to 1 Mohm.
F1 (transfer): tau 0.796 us to 159 us.
F2 (transfer): f0 1 kHz to 200 kHz, Q 0.5 to 10.
F2' (transfer, C4 only): F2 with the parameters named (w0, d), w0 = 2 pi f0,
d = 1/Q, the same box.
F2dp, F2 at the driving-point port (the same series R_L, L, C circuit, not a
new structure; driving point): R_L 0 to 300 ohm (fitted as R_L + 1 ohm in logarithm),
L 0.1 mH to 1 mH, C 1 nF to 100 nF.
F3 (driving point): L 0.1 mH to 1 mH, C 1 nF to 100 nF.
F4 (transfer): f1 and f2 1 kHz to 200 kHz, Q1 0.5 to 10, k 0.0003 to 0.3.
F5a (driving point, internal node in C1): R1 and R2 0.47 to 10 kohm, C 1 nF
to 100 nF.
F5b (as F5a): Ra 0.94 to 20 kohm, Rb 0.4921 to 222.8 kohm, Cb 2.015 pF to
91.22 nF (the bounding box of F5a's image).
F6 (amplitude): n 1 to 4, ln(I_s / 1 A) ln(1e-22) to ln(1e-12).
F6' (amplitude): F6 and R_d 0 to 50 ohm (fitted as R_d + 1 ohm in logarithm).
Th1: tau 30 s to 3000 s. Th2: tau_a and tau_b 10 s to 3000 s, tau_a >= tau_b.
Th-res: w0 2 pi/7200 to 2 pi/60 rad/s, Q 0.5 to 10.
Element values not identified at a port (F1's R1 and C; F2's R_L, L, C;
F4's elements; F6''s R_d) are reported as not identified, with the profile
of `pbc.data.inverse.profile` along the unidentified direction.
Declared nesting: F2 within F4 (k -> 0); F6 within F6' (R_d = 0); Th1 within
Th2 (tau_b -> 0). Every other pair is non-nested.
The start of every fit: the best of the registered start grid of the
member (5 log-spaced values per parameter across its box, at most 625
combinations, the first 625 in lexicographic order for F4), refined by
`scipy.optimize.least_squares`; the fits of registration 6 (Delta_struct and
D) with ftol = xtol = gtol = 1e-12.

3. Acceptance. After every reading, each candidate is fitted to all
development readings. It is accepted iff (i) the optimiser converged;
(ii) chi^2 has p >= 0.001 for dof = (number of real observables) - (number
of identifiable parameters); and (iii) when there are at least 8 settings,
the lag-1 residual autocorrelation of each observable's residual sequence
(settings ordered by node, then frequency, period, or amplitude, repeats in
measurement order), from `pbc.data.inverse.residual_autocorrelation`, is
within 3 standard deviations; with fewer than 8 settings (iii) is not
assessed and the report says so. `fit_curve`'s warnings and its reduced-chi^2
window are reported, not used. The ranking of the accepted candidates is
by AICc with n = the number of real observables and k = the number of
identifiable parameters; it is a list, never a choice. A candidate with
min(alpha/L, 0.001) <= p < 0.001 (registration 4) is not accepted (it cannot
be decided or frozen as accepted) but stays in contention and blocks a
decision (registration 5).

4. Thresholds. alpha = 0.0027. L = the number of looks of the session's
design (simulated: N - 3; recorded: 1).
4.1 T_seq(dk) = the chi^2 quantile with dk degrees of freedom at
1 - alpha/L, with dk = max(1, k_ident(larger) - k_ident(smaller)).
4.2 Calibration, for every ordered pair (A, B) with null member B (B being
the member tested for rejection against A) of every non-nested pair and
every nested pair except F6 within F6', per (ordered pair, port, design),
where the design is the scenario's S1 design (registration 7) or the
recorded development settings: draw 3 null points j = 1, 2, 3 of B
uniformly in the fitted coordinates of registration 2 within its box (the
logarithm of each positive parameter; ln I_s itself; R_L + 1 ohm and R_d +
1 ohm in logarithm; for Th2 two draws of ln tau, the larger taken as tau_a).
One generator, numpy default_rng(7), serves all calibrations: for each
calibration the null points j = 1, 2, 3 in turn, and for each null point
the parameters in the order of registration 2. The calibrations are taken
in this order: the scenarios in the order in which they first appear in
registrations 9 to 13; within a scenario its ports in the order written,
then its designs (the S1 design before recorded settings), then its pairs
in candidate-list order (the first candidate ascending, then the second),
and of each pair the calibrated ordered pair whose null member is listed
earlier first. A calibration with the same (ordered pair, port, design) as
an earlier one is not repeated and draws nothing. At null point j, simulate 1,000 data sets (noise
seeds 900001 + 1000(j - 1) to 901000 + 1000(j - 1)) at the design with the
sigma model (recorded: the record's SEs); fit A and B to each; Delta =
chi^2_B - chi^2_A. q_j = the empirical 0.99 quantile of Delta over the 1,000
data sets of null point j; q = max_j q_j. T_cal = q chi^2_1^-1(1 - alpha/L) /
chi^2_1^-1(0.99) (= 2.210 q for L = 21) when q > 0, else T_seq(dk). The
family-wise level per look is at most (c - 1) alpha/L for c candidates.
4.3 T(A, B) = max(T_seq(dk), T_cal(A, B)) where calibrated, else T_seq(dk).
Each calibration is computed by `calibrate` before any run that uses it
(scenario, control, comparison, recorded, or thermal), and its file's
digest is recorded in the ledger of every run that uses it.

5. The decision after every look. The contention set C: the candidates
whose chi^2 has p >= min(alpha/L, 0.001) at this look (registration 3); the
accepted set S lies within C. When S is empty, 5.7 applies.
5.1 Nested pairs (A within B, both in C): A is rejected iff chi^2_A -
chi^2_B >= T(B, A); otherwise B stays in R marked "not required (contains
A)"; 5.4 does not apply to a nested pair. While a nested pair remains in R,
the session does not stop through 5.5 or 5.6 before n_left = 0: it continues
with the strategy's next setting (S3: the maximising design of 6.4 with D
from the larger member's fit, 6.3; S1's next setting not yet measured when
that D is below 1e-6 T(B, A)).
5.2 Non-nested pairs among the remaining candidates of C: B is rejected
against A iff chi^2_B - chi^2_A >= T(A, B).
5.3 Decided: a candidate A of S is decided only if every other candidate of
the scenario is rejected against it by 5.1 or 5.2 at this look, or has a
goodness-of-fit p-value below min(alpha/L, 0.001) at this look. A candidate
with alpha/L <= p < 0.001 is not accepted (it cannot be decided or frozen as
accepted) but stays in contention and blocks a decision. On a decided
outcome the session stops.
5.4 Otherwise let R be the candidates of C not rejected, and A the candidate
of R within S with the smallest AICc (when R holds no accepted candidate,
5.7 applies). For each other B in R: structural iff Delta_struct(A, B) <
1e-6 T(A, B). A pair whose smaller direction of 6.2 is below 1e-6 T(A, B)
but whose larger is not is treated as a nested pair under 5.1 (the member
whose fit the other reproduces is the contained one, which suffices). If R
holds no nested pair and every other B in R is structural: "not
distinguishable by the allowed measurements" (the tie group R), and the
session stops.
5.5 Otherwise, if D(n_left) >= T(A, B) for the non-structural B of R with
the smallest chi^2_B - chi^2_A: continue with the strategy's next setting
(S3: the maximising design's, 6.4).
5.6 Otherwise, or when n_left = 0: "inconclusive within the budget", with
the smallest n in N 2^j (j = 1 to 10) for which D(n - n_used) >= T(A, B),
or "beyond 1024 N". Where R holds a nested pair whose smaller member A was
not rejected, the outcome carries the label "A suffices for the data; B is
not excluded" (B the larger member). On this outcome the session stops.
5.7 No candidate accepted: the session continues with the strategy's next
setting (S3: S1's next setting not yet measured); at the end of the budget
the outcome is "outside the family".
5.8 Outcomes, four only: decided; not distinguishable by the allowed
measurements; inconclusive within the budget (with the label of 5.6 where it
applies, never a decided outcome); outside the family.

6. Distinguishability.
6.1 For a member M at its current fit and another member B, the misfit of
B on a set of settings X with counts n_x is min over B's box of sum_x n_x
|o_M(x) - o_B(x; theta_B)|^2 / sigma(x)^2 over the real observables o,
with sigma from the sigma model at M's fit.
6.2 Delta_struct(A, B) = the larger of the two directions (A's fit against
B; B's fit against A) of the misfit with n_x = 1 on the structural grid G,
without the development data. Each minimum over a box in 6.2 and 6.3 is
found by `scipy.optimize.least_squares` with ftol = xtol = gtol = 1e-12 from
the best point of the member's registered start grid (registration 2).
6.3 D(n) = max over the designs xi in Xi of the min of the two directions
of the misfit on the development settings (counts as measured) together
with xi; the other member is refitted to both. For a nested pair only the
direction from the larger member's fit counts. Xi, on the development grid
G_dev: (a) all n at one setting of G_dev (each setting a design); (b) n
spread evenly over the m settings of G_dev with the largest one-reading
discrepancy at the current fits, m = 2, 4, 8, the remainder to the most
discrepant; (c) n spread evenly over all of G_dev, the remainder to the
lowest settings.
6.4 The next setting of S3: the setting with the most readings in the
maximising design, ties to the larger one-reading discrepancy, then the
lower setting. When the maximising D is 0 to 1e-6 T (a nested pair with
the larger member's fit on the smaller), S1's next setting not yet
measured.

7. Selection. Every simulated session starts with the same opening of 4
settings, then N - 4 settings by its strategy, at most N readings.
S1 fixed: the registered fixed sequence of the scenario (registration 9),
fixed before any reading.
S2 random: N - 4 settings drawn before any reading, log-uniformly over the
development band (LED: uniformly over G_dev; nodes uniformly where there are
two), numpy default_rng seed 500000 + the noise seed.
S3 adaptive: registration 6.4.
The agent's placeholder: a scripted policy equal to S1, through the same
tool, labelled as a scripted placeholder.
Controls and scenarios run S3 unless stated.

8. The freeze and the withheld evaluation.
8.1 Frozen: the decided candidate; or the tie group (each member); or, when
inconclusive, the top of R and each member of R; or, when outside the
family, the candidate with the smallest chi^2, labelled "not accepted (the
best member, outside the family)". Each with its parameters, covariance,
and the development data's digest.
8.2 For each frozen candidate and each withheld setting w with d_w real
observables: r = measured - predicted, Sigma = Sigma_pred + Sigma_meas
(Sigma_pred by propagating the parameter covariance through the prediction
by finite differences; Sigma_meas diagonal from the SEs). d^2 = r'
Sigma^-1 r. The setting passes iff d^2 is at most the chi^2 quantile with
d_w degrees of freedom at (1 - alpha)^(1/m), m the number of withheld
settings of the scenario. The withheld evaluation passes iff every setting
passes. Per-observable z and the sample-wise residual RMS / sigma of square
waves and thermal steps are reported, not scored.
8.3 The evaluator's simulated bench uses noise seed 1000000 + the session's
noise seed. A candidate that predicts no oscillation where the scored
observable is a ring-down's f0 and Q fails that setting with the reason.

9. Simulated scenarios. Common to the transfer and driving-point scenarios:
amplitude 1 V; development band 1 kHz to 80 kHz; G_dev 25 log-spaced
frequencies from 1 to 80 kHz at every allowed node; G 41 log-spaced frequencies from 1 to 200 kHz
at every allowed node; opening 1, 4.309, 18.566, 80 kHz (log-spaced, at the
first node); N = 24, L = 21; S1 after the opening: 20 log-spaced
frequencies from 1 to 80 kHz (at the first node; for C1, alternating nodes
starting with the internal node); withheld: sines at 6 log-spaced
frequencies from 90 to 200 kHz at every allowed node, and square waves at 5
kHz and 12.5 kHz at the first node.
transfer-f2: truth F2 with R_L = 20 ohm, L = 1 mH, C = 10 nF (f0 = 50.33 kHz,
Q = 2.635).
transfer-f1: truth F1 with R1 = 1 kohm, C = 10 nF.
transfer-f4(k): truth F4 with R1 = 20 ohm, L1 = 1 mH, C1 = C2 = 10 nF, L2 =
0.9 mH, Cc = k C1/(1 - k).
transfer-ladder (not a member): R_s, R1 = 1 kohm, C1 = 10 nF to ground, R2 =
1 kohm, C2 = 10 nF to ground, out at C2.
driving-f2dp: truth F2 at the driving-point port (F2dp) with R_L = 20 ohm, L = 1 mH, C = 10 nF.
driving-f3: truth F3 with L = 1 mH, C = 10 nF.
driving-f5a: truth F5a with R1 = 1 kohm, R2 = 4.7 kohm, C = 10 nF.
two-node-f5a: driving-f5a with the nodes driving point and internal (F5a:
between R1 and R2 parallel C; F5b: between Rb and Cb).
led-f6: truth F6 as `LED_BENCH_PAIR` (100 ohm, I_s = 1e-17 A, n = 2); the
amplitude port at 1 kHz; G_dev the amplitudes 0.2, 0.5, 1.0, 1.2, 1.4, 1.5,
1.6 V (A_dev = 1.6 V); G the amplitudes 0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6,
1.7, 1.8, 1.9, 2.0 V; opening 0.2, 1.0, 1.4, 1.6 V; N = 14, L = 11; S1 after
the opening: 1.6, 1.5, 1.4, 1.2, 1.0, 0.5, 0.2, 1.6, 1.5, 1.4 V; withheld:
1.7, 1.8, 1.9, 2.0 V.
U1, the underdetermined case: driving-f5a with candidates F2dp, F3, F5a, F5b;
noise seeds 1 to 40. Correct: "not distinguishable by the allowed
measurements" with a tie group holding F5a and F5b, in at least 38 of 40;
wrong (any decided outcome) in at most 1 of 40.

10. Controls, noise seeds 1 to 40 each unless stated. For each control:
correct in at least 38 of 40 and wrong in at most 1 of 40 (choice B), both
counts shown, unless stated. These counts are regression and
scenario-acceptance criteria for these scenarios, not estimates of a
general error rate.
C1 two-node-f5a, candidates F5a, F5b. Correct: decided for F5a. Wrong:
decided for F5b, or "not distinguishable".
C2a transfer-f2, candidates F1, F2: correct decided for F2. C2b
transfer-f1, candidates F1, F2: correct decided for F1. C2c driving-f2dp,
candidates F2dp, F3: correct decided for F2dp. C2d driving-f3, candidates
F2dp, F3: correct decided for F3. C2e led-f6, candidates F0, F6: correct
decided for F6. In each, wrong: decided for the other member, or "not
distinguishable".
C3 transfer-f4(k), k at the 12 log-spaced values from 0.001 to 0.03,
candidates F2, F4. D_truth(N, k) = the misfit of F2 against F4's truth on
the S1 design (opening and S1, N readings), noise-free. lambda_up = the
noncentrality at which the noncentral chi^2 with dk = 2 degrees of freedom
exceeds T(F4, F2) with probability 0.99. Upper band, D_truth(N, k) >=
lambda_up: correct decided for F4 in at least 38 of 40. Lower band,
D_truth(N, k) < T(F4, F2)/2: "not distinguishable" in at most 1 of 40; the
counts of decided for F4, of "inconclusive within the budget, F2 suffices",
and of other inconclusive outcomes are reported. Between
the bands: shown only.
C4 transfer-f2, candidates F2, F2': correct "not distinguishable by the
allowed measurements"; wrong any decided outcome.
C5 transfer-f2, candidate F2 alone, the S1 design without stopping, noise
seeds 1001 to 1200: the 95 % intervals (estimate plus or minus 1.96 SE,
from the fit's unscaled covariance) of f0 and of Q each cover the truth in
176 to 198 of all 200 trials, failed or unconverged trials counted as
misses; R_L, L, C reported as not identified in every trial (a property of
the port).
C6a transfer-f4(0.2), candidates F1, F2. C6b transfer-ladder, candidates F1,
F2. Correct: "outside the family"; wrong: any decided outcome. C6b passes
only because F2's box stops at Q = 0.5 (the ladder's Q is 0.33); the report
says so.
C7a transfer-f2, candidates F2, F4. C7b led-f6, candidates F6, F6'. Correct:
"inconclusive within the budget, the smaller member suffices" (registration
5.6); wrong: the smaller member rejected (decided for the larger).
Registered cases in which each outcome is the correct one: decided (C1, C2,
C3 upper band); not distinguishable (U1, C4); inconclusive within the budget
(C7a, C7b); outside the family (C6a, C6b).

11. The comparison of strategies. Strategies S1, S2, S3 with the same
opening and N, paired by noise seeds 1 to 40.
Scenarios: (a) transfer-f2 with F1, F2; (b) transfer-f4(k) with F2, F4 at
the three couplings k at which D_truth(N, k) = 0.5, 1.5, and 4 times T(F4,
F2), each found by bisection in ln k over [ln 0.001, ln 0.03] to a relative
tolerance of 1e-3 after the calibration and before any comparison run; (c)
driving-f5a with F5a, F5b; (d) transfer-ladder with F1, F2.
Correct outcome: (a) decided for F2; (b) decided for F4, and at 0.5 T also
"inconclusive within the budget, F2 suffices"; (c) "not distinguishable";
(d) "outside the family".
Wrong: decided for a member that is not the truth (in (b), F4 rejected),
"not distinguishable" for (a), (b), (d), "outside the family" for (a), (b),
(c). Inconclusive (where it is not the correct outcome) and the end of the
budget without a correct outcome are neither correct nor wrong and are
counted apart.
Cost of a run: the number of readings at the look where the correct outcome
was reached; N + 1 when the run ends without a correct outcome and not
wrong; N + 2 when it ends wrong. A strategy is never rewarded for
stopping without a correct outcome.
The one registered hypothesis: on (b) at 1.5 T, S3 reaches the correct
outcome with a lower cost than S1 in more seeds than the reverse. Test: the
exact one-sided sign test on the 40 paired costs, ties dropped, p =
P(Binomial(n_plus + n_minus, 1/2) >= n_plus) with n_plus the seeds in which
S3's cost is lower; supported iff p <= 0.05. A failed hypothesis is shown.
Descriptive, per strategy and scenario, with Wilson 95 % intervals: the
rates of correct, wrong, inconclusive, and budget-ended outcomes; the median
readings to a terminal outcome; the withheld pass rate. S2 against S3, and
every other difference, are descriptive only.

12. The recorded track. Ports and candidates: R1 and R2 transfer at the
capacitor, candidates F1, F2, F4; R3 amplitude, candidates F0, F6, F6'. One
look on the whole development set (L = 1), no selection, no claim about
selection. The candidate's sample: the `raw.csv` rows of the development
record ids and each capture's frequency, amplitude, sample rate, sample
count, and declared series resistance; nothing else.
R1 `data/samples/ad3-rlc-pilot/capacitor`: development the 15 frequencies
below 60 kHz; withheld the 4 above it (79.5, 108.1, 147.1, 200 kHz).
R2 `data/samples/ad3-bench-2026-11/exports/2026-11-26-series-rlc`:
development records m001 to m031; withheld the ring-down m032 to m036 as
one setting: their f0 and Q from `measurements.csv`, combined by
`pbc.products.physics_lab.estimates.combine`, scored with d_w = 2 and a
diagonal Sigma_meas, labelled "derived record, not recomputed from raw";
the frozen candidate's prediction is its simulated square-wave response at
the record's square-wave setting read by `ringdown.fit_ringdown`.
R3 `data/samples/ad3-bench-2026-11/exports/2026-11-26-led-pair` and
`-run2`, each separately: development records m001 to m007 and m012 (0.2 to
1.6 V, and 0.35 V); withheld m008 to m011 and m013 (1.7, 1.8, 1.9, 2.0, 1.95
V).
Primary: the registered rule as computed, with its outcome, whatever it is.
Secondary, labelled "secondary, conditional on the family": B = chi^2 / dof
of the candidate with the smallest primary chi^2; when B > 1 every SE of the
development data and of withheld data of the same protocol and record (R1's
withheld sweep points, R3's withheld amplitudes), and Sigma_pred through the
scaled covariance, are multiplied by sqrt(B). The SEs of R2's ring-down
record are not scaled. Acceptance is not applied (the best member's reduced
chi^2 is 1 by construction; every candidate is in contention, and 5.3 does
not require A in S); the ranking, registrations 5.1 to 5.4 with the same T, the parameter intervals, and the
withheld scores are recomputed and reported after the primary. In the
secondary, S is taken as C for 5.1 to 5.4 only; no candidate is called
"accepted". When 5.1 to
5.4 do not decide, the secondary outcome is "inconclusive (secondary)". The
secondary never changes the primary outcome and never makes a candidate
"accepted".

13. The thermal scenarios (part 2b). The thermal bench over
`pbc.discovery.thermal_transfer`: TH-a the bare sphere (`bare`), TH-b the
sheathed sphere (`sheathed`), both starting at 20 degC in the air of
registration 1.4. Candidates Th1, Th2, Th-res. Development periods 600 s
to 3600 s; G_dev 13 log-spaced periods from 600 to 3600 s; G 25 log-spaced
periods from 120 to 7200 s; opening 600, 1090.3, 1981.2, 3600 s; N = 16,
L = 13; S1 after the opening: 12 log-spaced periods from 600 to 3600 s.
Withheld: oscillations at 120, 240, and 7200 s; the air stepping from 20 to
30 degC at t = 0 with the body at 20 degC, read every 30 s for 1800 s (one
setting, 60 observables, sigma 0.05 K each); TH-a only, the hot start: the
bare sphere at 600 degC in still air at 20 degC, read every 30 s for 1800 s
(one setting, 60 observables). The linear frozen model predicts the step
and the hot start from its step response. Noise seeds 1 to 40; the counts
of each outcome and of each withheld setting's pass are reported; no count
is a requirement. The report states for each scenario where the
identification succeeds and where it fails.

14. Seeds and the CI subset. Noise seeds: sessions and controls 1 to 40,
C5 1001 to 1200; evaluator 1000000 + the noise seed; S2 500000 + the noise
seed; calibration null points seed 7, data sets 900001 to 903000 (1,000 per
null point, registration 4.2). CI
recomputes, and compares with the committed results files: the calibration
of one pair (F1 against F2 at the transfer design) on its first 200 data
sets of its first null point, against the same subset in the file; and
noise seeds 1 and 2 of every control, of the comparison, and of the thermal
scenarios.

15. Known before the freeze. The plan's numbers were chosen with these in
view, and none of them is a registered result: the published values of the
datasets (the RLC exports' reduced chi^2 of 3,450 to 5,490 in F145's fit,
their Q from the frequency response 1.47 to 1.49 and from the ring-down 1.63
to 1.68, the LED fits n = 50.9 and 2.32, SA9's and RR8's statements); the
review's computations; and this plan's scratch computations: F4's rank 4 of
6; the LED Fisher standard deviations that set A_dev = 1.6 V; and the
noise-free D_truth(24, k) of F2 against F4 on a 24-point log grid from 1 to
80 kHz (about 1.2 at k = 0.002, 42 at 0.005, 1,340 at 0.0124), which set the
k range of C3. The recorded splits were fixed after the outcomes of SA9 and
RR8 were published; the recorded track is a replay, not a blind test.

16. Success. Each part succeeds when every registered quantity is computed
by this procedure, whatever its value; a failed control, a failed
hypothesis, a failed withheld setting, and "outside the family" are
results, reported as computed.
<!-- registration:end -->

Registration digest (sha256 of the bytes from the line after the begin
marker to the line before the end marker, both included, with their final
newline): `06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0` (computed on 2026-11-30 after round 1 of the repository's review; any
edit between the markers before the freeze requires a new digest on this
line). Recompute it with
`awk '/^<!-- registration:begin -->$/{f=1;next}/^<!-- registration:end -->$/{f=0}f' .agents/plans/642-system-discovery-lab.md | shasum -a 256`.

## Addendum to registration 14 (temporary, 2026-11-30)

The owner's decision 1 of 2026-11-30 after the platform and score report
(Issue #642). Its own text and digest, beside the frozen registration,
which it does not touch; the byte copy is
`products/discovery-lab/registration-addendum-14.md`, and
`registration.ADDENDUM_14_DIGEST` holds its digest.

<!-- addendum-14:begin -->
Addendum to registration 14 (temporary), written on 2026-11-30 after the
results of part 1 were seen. It amends registration 14 of the frozen
registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and changes no rule, threshold, or result of registrations 1
to 13.

1. What registration 14 registered. CI recomputes, and compares with the
committed results files: the calibration of one pair (F1 against F2 at the
transfer design) on its first 200 data sets of its first null point, against
the same subset in the file; and noise seeds 1 and 2 of every control, of
the comparison, and of the thermal scenarios.

2. The finding. Recomputed on Linux x86 (OpenBLAS), the CI subset differs
from the committed results only in sessions of runs whose registered
candidates include F4 (C3, C7a, comparison (b)); every other run is
identical on every platform examined, and Linux runners with different
processors also differ from one another in those sessions. The divergence
starts in floating-point differences of F4's fit and of the adaptive choice
of settings, not in a registered rule; the registered conclusions are the
same on every platform examined (Issue #642, the platform and score report
and the owner's decisions of 2026-11-30).

3. The temporary rule. The CI subset of registration 14 is recomputed in
full on every platform. A run whose registered candidates do not include F4
is compared strictly, as registered. A run whose registered candidates
include F4 is recomputed and compared in the same way, and every deviation
is reported explicitly and does not fail the check; each of its sessions
must still end with one of the registered outcomes. Whether a run includes
F4 is decided by its registered scenario's candidates, never by an observed
outcome. The calibration subset and the null points stay strict.

4. The committed results of part 1 stay the registered results as computed
on the recording environment: macOS arm64, Python 3.14.7, NumPy 2.5.5, SciPy
1.18.1, Accelerate. No platform-specific reference file is added.

5. This limitation ends by a later addendum when Issue #647 restores a
strict check, or when the owner decides otherwise.
<!-- addendum-14:end -->

Addendum digest (sha256 of the bytes between the markers, as for the
registration): `fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660`. Recompute it with
`awk '/^<!-- addendum-14:begin -->$/{f=1;next}/^<!-- addendum-14:end -->$/{f=0}f' .agents/plans/642-system-discovery-lab.md | shasum -a 256`.

## Addendum to registration 5 (rules 5.3 and 5.4, 2026-12-01)

The owner's decision of 2026-11-30 (option B, Issue #642), permitted as the
first of three steps before part 2a on 2026-12-01. Its own text and digest,
beside the frozen registration and the addendum to registration 14, which it
does not touch; the byte copy is
`products/discovery-lab/registration-addendum-5.md`, and
`registration.ADDENDUM_5_DIGEST` holds its digest. The details the decision
leaves open (item 4) are this step's choices, listed with their
alternatives in the handoff note, for the owner's approval at the merge.

<!-- addendum-5:begin -->
Addendum to registration 5, written on 2026-12-01 after the results of
part 1 were seen and before any session of part 2a. It amends rules 5.3 and
5.4 of the frozen registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and leaves the addendum to registration 14 (digest
fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660) as it is.
It changes no threshold, no other rule, no outcome of 5.8, and no session or
result of part 1.

1. What registration 5 says. 5.3: a candidate A of S is decided only if
every other candidate of the scenario is rejected against it by 5.1 or 5.2
at this look, or has a goodness-of-fit p-value below min(alpha/L, 0.001) at
this look. 5.4: otherwise R is the candidates of C not rejected and A the
candidate of R within S with the smallest AICc; if R holds no nested pair
and every other B in R is structural, the outcome is "not distinguishable by
the allowed measurements" with the tie group R, and the session stops.

2. The case. At a look, R holds exactly one candidate A, A is accepted, and
5.3 is not met for A: another candidate is rejected at this look, but not
against A (for example a smaller nested member rejected by 5.1 against a
larger member that 5.2 then rejects against A), and its p-value is not
below min(alpha/L, 0.001). "Every other B in R is structural" then holds
because R holds no other B, and 5.4 as written yields "not distinguishable"
with a tie group of one. The case needs at least three candidates.

3. The rule. In the case of item 2 the outcome is not "not distinguishable".
The session measures on with the strategy's next setting; when n_left = 0
the outcome is "inconclusive within the budget", and the session stops. In
the recorded track, where no new measurement is available, the outcome is
"inconclusive within the budget" at once. When R holds one candidate that
is not accepted, 5.7 applies as registered. The outcomes stay the four of
5.8.

4. The details, settled closest to registrations 5.6, 5.7, 6.4, and 8.1.
4.1 The next setting: S1 and S2 their next setting as registered; S3 S1's
next setting not yet measured (as 5.7, and as 6.4 where no design
separates), since R holds no rival to design against.
4.2 The report: 5.6's smallest n with D(n - n_used) >= T(A, B) needs a
rival B in R; with A alone none is computed, and neither an n nor "beyond
1024 N" is reported. The look's record names the case and each candidate
for which 5.3 is not met (rejected, but not against A).
4.3 The label: 5.6's label applies to a nested pair in R, which one
candidate cannot hold; the outcome carries no label.
4.4 The freeze: as for every inconclusive outcome (8.1), the top of R and
each member of R, here A alone.

5. Part 1. The rule applies to the looks of part 1 as to every later look.
The evidence that the case arises at no look of part 1's sessions, so that
no session and no result of part 1 changes, is recorded beside this text
(the plan's "Discoveries during the work"), not in it.
<!-- addendum-5:end -->

Addendum digest (sha256 of the bytes between the markers, as for the
registration): `47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d`. Recompute it with
`awk '/^<!-- addendum-5:begin -->$/{f=1;next}/^<!-- addendum-5:end -->$/{f=0}f' .agents/plans/642-system-discovery-lab.md | shasum -a 256`.

## Addendum to registration 8.2 (the withheld score, "not evaluable", 2026-12-01)

Issue #648: the owner's decisions of 2026-11-30 and 2026-12-01 (Issue 648,
comments 7312670036, 7320338046, and 7321591750) and of 2026-12-02 (an
unavailable withheld measurement, review round 8, M1), after an assessment and a
proposal reviewed in six independent rounds. Its own text and digest,
beside the frozen registration and the addenda to registrations 14 and 5,
which it does not touch; the byte copy is
`products/discovery-lab/registration-addendum-8-2.md`, and
`registration.ADDENDUM_8_2_DIGEST` holds its digest. The basis of every
value, the archive of the supplementary analysis, and the evidence that
part 1's registered files are unchanged are in the plan of Issue #648
(`.agents/plans/648-withheld-score-not-evaluable.md`), not here.

<!-- addendum-8-2:begin -->
Addendum to registration 8.2, written on 2026-12-01 after the results of
part 1 were seen and before any session of part 2a, and supplemented on
2026-12-02, also before any session of part 2a, for one case only: a
withheld measurement that is unavailable (item 5 (0) and item 7). It amends rule 8.2 of
the frozen registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and leaves the addendum to registration 14 (digest
fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660) and the
addendum to registration 5 (digest
47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d) as they
are. It applies from part 2a on. It does not change part 1: part 1's
registered results, computed by 8.2 as the code of part 1 computed it, stay
the registered record and are not recomputed or replaced. It changes no
threshold of the registration (alpha, the limits of 8.2, m), no other rule,
no outcome of 5.8, no control, and not the hypothesis.

1. What 8.2 says. For each frozen candidate and each withheld setting w
with d_w real observables, d^2 = r' (Sigma_pred + Sigma_meas)^-1 r; the
setting passes iff d^2 is at most the chi^2 quantile with d_w degrees of
freedom at (1 - alpha)^(1/m); the withheld evaluation passes iff every
setting passes.

2. Why it is amended. When a direction of the frozen fit is practically
unidentified, Sigma_pred is wider than any measurement could test against,
so d^2 says nothing about the candidate, and the solve that computed it in
part 1 truncated that direction. This addendum adds the outcomes "not
evaluable" and "not computable" for such settings, computes d^2 without
truncation, reports two flags, and counts sessions by N-i. It is limited to
unidentified directions: a wide prediction from identified parameters (an
extrapolation) stays evaluable and is scored as registered.

3. The resolution of a frozen fit. J is the Jacobian of the fit's weighted
residuals (registration 3) at the frozen parameters as the optimiser
returns it, in the registered fitted coordinates (registration 2: the
logarithm of each positive parameter, as listed there); J'J is the fit's
information. s_1 >= ... >= s_k are the singular values of J and v_i its
right singular vectors. Two references of the same Jacobian are computed
by finite differences at the frozen parameters, with relative step h,
h max(1, |u_i|) per coordinate, a step that would leave the box cut at its
bound: R5, one Richardson step from the central differences at 2h and h,
(4 D(h) - D(2h)) / 3, at h = 1e-5; C6, the central difference at h = 1e-6.
In the spectral norm, a5 = ||J - R5|| / ||R5||, a6 = ||J - C6|| / ||C6||,
and conv = ||R5 - C6|| / ||C6||. The resolution is tau = max(1e-6, a5,
a6). A direction v_i is unresolved iff s_i < tau s_1; n_u is their number.
The fit's Jacobian is converged iff conv <= tau.

4. The bound b of a setting. delta* = 10 measurement SEs and power
P = 0.8. lambda is the noncentrality at which the noncentral chi^2 with d_w
degrees of freedom exceeds the setting's registered limit (8.2, with the
registered m of its scenario) with probability P. b = sqrt(delta*^2 /
lambda - 1). b is computed per setting from d_w and m, never as one number.
U-a: b exists for every registered setting type: part 1, LED (d_w 2, m 4)
1.96, one-node sine (2, 8) 1.87, one-node square (6, 8) 1.58, two-node sine
(2, 14) 1.80, two-node square (6, 14) 1.52; part 2a, R1 (2, 4) 1.96, R2
(2, 1) 2.19, R3 (2, 5) 1.93; part 2b, the 60-observable step (60, 4 or 5)
0.86 or 0.84. U-b, the rule for a setting where b does not exist (delta*^2
<= lambda: P is not reached even with no prediction uncertainty): b := 0,
and the low-power flag of item 6 is set at every evaluable setting of that
type, reported as "low power by design (P not reachable against delta*)".

5. The outcome of a withheld setting, in this order. (0) The withheld
measurement is unavailable (missing or rejected: it holds no values or no
SEs): the setting is "not evaluable", reason "withheld measurement
unavailable". It is never skipped and nothing is imputed for it; it is
evaluated as a setting of every frozen candidate. The checks below need
the measurement and apply to an available one. M = diag(SE^2) and J_w
the prediction's Jacobian, as registered; A = M^-1/2 J_w V, with V the
right singular vectors of J. rho_g is the square root of the largest
eigenvalue of A_u A_u' / (tau s_1)^2, A_u the columns of A at the
unresolved directions (rho_g = 0 when n_u = 0): the prediction's width in
measurement SEs along the unresolved directions, their singular values
raised to the floor tau s_1. rho_f is the square root of the largest
eigenvalue of A S^-2 A', S = diag(s_i) with every unresolved s_i raised to
tau s_1: the whole width so floored. rho_g, rho_f, and d^2 use the same
covariance and SEs as the score (in a secondary score of registration 12,
the scaled ones).
(1) The fit's Jacobian is not converged (conv > tau): every withheld setting
of that fit is "not evaluable", reason "Jacobian accuracy not established
(references not converged)".
(2) rho_g > b: "not evaluable", reason "unresolved width above the bound".
(3) d^2 by C-1: the Woodbury form of 8.2, d^2 = r'M^-1 r - c'(J_w'M^-1 r),
c solving (J'J + J_w'M^-1 J_w) c = J_w'M^-1 r by a Cholesky factorisation
of that inner matrix, never by a least-squares or other truncating solve,
and never with such a solve as a fallback. The setting is "not computable",
with its reason, when (i) the Cholesky factorisation fails ("not positive
definite"); (ii) d^2 or an input of it is not finite ("non-finite"); (iii)
d^2 < 0 ("negative"); or (iv) one step of iterative refinement by the same
Cholesky factor, c2 = c + the solve of the residual of the inner system,
changes d^2 by |c2'b - c'b| > 1e-6 max(|d^2|, d_w), b = J_w'M^-1 r
("numerically unreliable"). The scale d_w makes the check defined at d^2 = 0
and blind to rounding-level changes of a tiny d^2, which cannot move the
decision; above d^2 = d_w it is relative.
(4) Otherwise the setting passes iff d^2 is at most its registered limit,
and fails otherwise.
The numerical diagnostics (a5, a6, conv, tau, n_u, rho_g, rho_f, d^2 where
computed, the refinement change) are kept with every setting, whatever its
outcome; at an unavailable measurement those that need it (rho_g, rho_f,
d^2, the refinement change) are not computed.

6. Two reported flags, at an evaluable setting (passed or failed) only;
neither changes an outcome or a count. Low power: rho_f > b (or always
under U-b). Unresolved parameter direction: the frozen fit has at least one
unresolved direction (n_u >= 1). The second flag states that the
development data do not resolve some parameter direction at the floor; it
does not prove that the prediction at the setting is too wide, and an
unflagged setting is not thereby shown to be accurate. rho_g > 0 is not its
definition: the two differ where the prediction has no component along the
unresolved directions.

7. The counting (N-i). A withheld setting is passed, failed, or not
evaluable; "not computable" is counted with the not-evaluable settings and
reported apart by its reason, as is each reason of item 5. A session's
withheld evaluation, over every registered withheld setting of every frozen
candidate, including those whose measurement is unavailable, failure first:
failed if any setting failed; passed if every setting passed; wholly not
evaluable if no setting passed or failed; partly not evaluable otherwise
(passed on its evaluable settings). A run reports the sessions of each of
the four categories over all its sessions (the registered denominator), the
settings by outcome and by reason, the unavailable withheld measurements
(settings and sessions, also in failed sessions), and both flags per
setting and per session, apart. The withheld pass rate of a run is the
passed sessions over all its sessions, with the Wilson interval, as
registered. A not-converged fit, or a not-evaluable setting, never turns a
session's failed evaluable setting into anything but a failed session.

8. What the values are and are not. delta* and P are operational
scientific choices: they state which discrepancy a withheld evaluation is
required to be able to see, and how often; they are not derived from the
physics of the bench. An evaluable setting is not guaranteed to have power
P against delta*: rho_g counts the unresolved directions as if their
singular values were at the floor, so it is a lower bound of the true
width, and the resolved directions add their own; the low-power flag marks
the cases this estimate sees, and is a lower bound too. The bound 1e-6 of
check (iv) is a numerical check, not a guaranteed bound of the true error:
one refinement step estimates the error of the solve, not the error of
forming its inputs.

9. Limitations, reported with every result under this addendum. The linear
covariance approximation: the prediction's covariance from the fit's
information is a linearisation that ignores the box, the model's curvature,
and the unresolved singular values below the floor; rho_g, rho_f, b's
power, and both flags inherit it. The platform dependence of the fits:
where a fit ends at a different point on another processor environment,
the class of a setting can differ, so a result names the platform it was
computed on. The physical meaning of delta*: 10 measurement SEs is a
fraction of a percent of a parameter at sine and LED settings and up to
more than 100 % of a harmonic's amplitude at square-wave settings, strict at
the first and lenient at the second.

10. Status. Post hoc: written after part 1's registered results were seen,
from a supplementary analysis of them (Issue #648; the evidence is recorded
beside this text, in that Issue's plan and the archive it names, not in
it). Its counts of part 1 illustrate and chose no value. No recorded data of
part 2a were read before it was written.
<!-- addendum-8-2:end -->

Addendum digest (sha256 of the bytes between the markers, as for the
registration): `ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786`. Recompute it with
`awk '/^<!-- addendum-8-2:begin -->$/{f=1;next}/^<!-- addendum-8-2:end -->$/{f=0}f' .agents/plans/642-system-discovery-lab.md | shasum -a 256`.

Supplemented and frozen again on 2026-12-02, before any session of part
2a, by the owner's decision on review round 8's finding M1 (Issue #648):
a withheld measurement with no values or no SEs had been skipped by the
amended route, so a session could pass without one of its registered
withheld settings evaluated. The supplement adds item 5 (0) (such a
setting is "not evaluable", reason "withheld measurement unavailable",
never skipped, nothing imputed) and, in item 7, that every registered
withheld setting is counted and the unavailable measurements are reported
apart, also in failed sessions; it changes nothing else (denominator,
registered m, thresholds unchanged). Digest of the frozen text before the
supplement: `9ccd9cf87fb26b41b7d24bb81cdd29ccd18d8a6790715a009614e603d3633769`; after it: `ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786`. The check that the
case does not occur in part 1 is in the plan of Issue #648.

## Addendum to registration 12 (the recorded track under both fit methods, 2026-12-05)

The owner's decisions of 2026-12-05 on part 2a (Issue #642, comment
7439010461: method B, SS primary and MS5 secondary with its own
calibration), taken after the results of the follow-up of Issue #647 were
computed (pull request 671), and the task of step 6 of Issue #647 (its
comment of 2026-12-05). Its own text and digest, beside the frozen
registration and the addenda to registrations 14, 5, and 8.2, which it
does not touch; the byte copy is
`products/discovery-lab/registration-addendum-12.md`, and
`registration.ADDENDUM_12_DIGEST` holds its digest. It is delivered in
the pull request of the follow-up's report
(`products/discovery-lab/followup-647-report.md`), and it is reviewed,
approved, and merged before part 2a begins.

<!-- addendum-12:begin -->
Addendum to registration 12, written on 2026-12-05 after the results of
part 1 and of the follow-up of Issue #647 were seen and before any session
of part 2a. No recorded data of part 2a were read before it was written. It
amends registration 12 (the recorded track) of the frozen registration
with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose
text is not changed. It leaves as they are the addendum to registration 14
(digest fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660),
the addendum to registration 5 (digest
47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d), the
addendum to registration 8.2 (digest
ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786), and the
registration of the follow-up of Issue #647 (digest
e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd). It
applies to the recorded track of part 2a only. It changes no result of
part 1 or of the follow-up, no threshold, alpha, candidate, record, split,
or seed, and it adds no hypothesis.

1. The primary method. SS, the registered fit (registration 2; F.1 of the
follow-up's registration), stays the registered method of the recorded
track. Registration 12's primary and its Birge-ratio secondary are
computed as registered, with SS fits and with the calibration of the
recorded designs that registration 4.2 computes with SS fits (the
primary's calibration). The outcome of record of each record is the
primary outcome under SS. The addenda to registrations 5 and 8.2 apply as
they state.

2. MS5, a secondary method. Every quantity of registration 12 is also
computed with every fit by MS5, the multi-start fit of F.1 of the
follow-up's registration, and labelled "MS5, secondary method (Issue
#647)". As in F.1, MS5 applies to the fits only; the minimisations of
registration 6 stay as registered. MS5 has its own calibration of the
recorded designs, as rule F.3 of the follow-up's registration defines it:
registration 4.2 computed with every fit by MS5, with the same pairs,
designs, order, generator, null points, and data sets as the primary's
calibration of the recorded designs. Its file is its own, it is computed
before any result that uses it, and its digest is recorded in every MS5
result. The MS5 results use MS5's calibration; the primary's results use
the primary's calibration; both calibrations' T are reported side by
side. Under MS5 the frozen fit of the addendum to registration 8.2 is the
winning refinement, and every quantity of that addendum is computed from
it as the addendum states. An MS5 result never replaces the primary's,
never changes the outcome of record, and never makes a candidate
"accepted" where the primary does not: a candidate that the rule accepts
under MS5 is reported as accepted within MS5's secondary analysis only.

3. The Birge-ratio secondary under both methods. Registration 12's
secondary ("secondary, conditional on the family") is computed under each
method from that method's own fits: B = chi^2 / dof of the candidate with
the smallest chi^2 of that method's unscaled analysis, the scaling,
the exceptions (R2's ring-down record), and the rules 5.1 to 5.4 exactly
as registration 12 states them, with that method's calibration. For each
record (R1, R2, R3's two runs) the four combinations are presented side
by side, each labelled:
(i) SS, unscaled: the primary, the outcome of record;
(ii) SS, Birge-scaled: registration 12's secondary as registered;
(iii) MS5, unscaled: MS5, secondary method;
(iv) MS5, Birge-scaled: MS5, secondary method, secondary conditional on
the family.
With them: B under each method, and each candidate's chi^2 under SS and
under MS5. The effect of the fit method is presented only between
combinations with the same treatment of the SEs ((i) against (iii),
(ii) against (iv)). The effect of the Birge widening is presented only
between combinations with the same method ((i) against (ii), (iii)
against (iv)). The pairs (i) against (iv) and (ii) against (iii) are
presented as the effect of neither. Only (i) is the outcome of record;
(ii), (iii), and (iv) never change it and never make a candidate
"accepted".

4. MS5's limits, reported beside its results. Wherever an MS5 result of
part 2a is shown, these are shown with it, from the follow-up's committed
results (`products/discovery-lab/results/followup-647/`, manifest SHA-256
91fd6de2ebea1509ec9ba9424e940b8f42fe590328488df5955c36f47e7836b0) and its
report:
(a) MS5 is post hoc; the follow-up's primary is supported on the
confirmatory seeds 41 to 80 (p = 0.0045) and not supported at the
registered level on seeds 1 to 40 (p = 0.25), on simulated sessions
only;
(b) under MS5 with its own calibration, control C3 fails at k = 0.0087
and 0.0119 on both seed sets and at k = 0.0162 on seeds 41 to 80, where
it passes under SS; C3 at k = 0.0064 fails under both methods; the
follow-up's primary and secondary test the MS5 fit together with its own
calibration and do not separate the effect of the fit from the effect of
the thresholds, and no registered analysis establishes the cause of
these failures; under MS5 the comparison's hypothesis (registration 11)
is not supported either (p = 0.066 on seeds 41 to 80 and 0.155 on seeds
1 to 40), so MS5 reverses neither negative result of part 1;
(c) MS5 is less reproducible across processor environments: of 966
simulated sessions, 621, 639, and 627 are strictly identical to the
recording platform under MS5 against 875, 877, and 867 under SS; the
reproducibility of the recorded track was not examined;
(d) MS5's computing time per fit is 3.7 to 5.1 times SS's on the same
data; the computing time of both methods on the recorded track is
reported;
(e) MS5's own calibration differs from SS's: T(F4, F2) 22.83 against 18.33,
and T(F2, F4) 17.918 against 66,809,070.1 at the transfer design of part
1; the two calibration files differ in the fit method and also in their
recorded code identity (SS's records
28e136eed6f21387b0f646f1af338c1d8143a675505a32c5089d70195107d8fd, MS5's
d9a24c62c9be58064e4853aed0e423f6a793cef2fd52e40ac1f9aea97b24b135), and
SS's calibration was not recomputed under the follow-up's code; no
registered analysis establishes the cause.

5. Parts 2a and 2b may be delivered in one pull request, provided that
their results, their acceptance criteria, and their verification stay
separately recognisable. This addendum changes nothing of part 2b
(registration 13): its fits stay SS as registered.
<!-- addendum-12:end -->

Addendum digest (sha256 of the bytes between the markers, as for the
registration): `1e257472e2d5dfe16031d46352bcff462cfc67f898fd97b3cb135b79bbb003cb`. Recompute it with
`awk '/^<!-- addendum-12:begin -->$/{f=1;next}/^<!-- addendum-12:end -->$/{f=0}f' .agents/plans/642-system-discovery-lab.md | shasum -a 256`.

## Open questions for the owner

None blocks part 0. The decisions of 2026-11-30 are worked in. Two points
are the owner's to confirm on reading part 0; each has a default that the
registration already holds:

1. **The registration's form.** The registration holds the rule, the
   constants, and every scenario, control, split, and comparison (as
   asked), so it is longer than F155's. Default: as written.
2. **The calibration's tail model** (registration 4.2). It takes the
   largest of the three null points' empirical 0.99 quantiles and scales it
   by χ²_1's quantile ratio (2.210 for L = 21), the conservative member of
   the scaled-χ² family (review round 2, N3), instead of estimating
   1 − α/L directly (which would need about 80,000 null data sets per
   pair). Default: as written, with C3, C6, and C7 as its checks; the
   alternative is a larger M and a longer calibration run.

## Discoveries during the work

### Part 1 (the product on the simulator, 2026-11-30)

**Readings of the registration fixed by the implementation** (none changes
a registered rule; each is the only reading that defines the step, or a
detail the text leaves open; the owner confirmed the order of the
calibrations on 2026-11-30, as applied here throughout part 1):

- **The order of the calibrations** (registration 4.2). "The scenarios in
  the order in which they first appear in registrations 9 to 13" is read as
  the registered runs that carry a candidate list, in their order: U1
  (registration 9), then C1, C2a to C2e, C3, C4, C5 (no pair), C6a, C6b,
  C7a, C7b (registration 10), then the comparison's (a) to (d)
  (registration 11, all repeats), then R1 to R3 and TH-a, TH-b (parts 2a
  and 2b). The scenarios of registration 9 other than U1 carry no
  candidate list, so they define no pairs; this reading is the only one
  that orders the pairs. Part 1 computed the 22 calibrations of U1 and
  registration 10 (`calibrate.plan`); parts 2a and 2b continue the same
  generator after replaying these draws. If the owner reads the order
  otherwise, the calibration is recomputed (8 minutes) and every result
  after it. Confirmed by the owner on 2026-11-30.
- **The CI subset's ordered pair** (registration 14; the accepted
  suggestion of the review of part 0): "F1 against F2 at the transfer
  design" is the ordered pair (A, B) = (F2, F1), null member F1, at the S1
  design of the transfer scenarios (`calibrate.CI_PAIR`).
- **The start grid** (registration 2): 5 values per parameter evenly
  spaced in the fitted coordinates, the box ends included.
- **The empirical 0.99 quantile** (4.2): numpy's default (linear
  interpolation). The null data sets add the sigma model's noise from
  `default_rng(seed)` drawn as one standard normal array of the design's
  shape (settings by two observables).
- **S2's draws** (registration 7): first the N - 4 frequencies (log-uniform)
  or indices into G_dev (the LED port), then the N - 4 nodes where there
  are two.
- **S1's next setting not yet measured**: the first of S1's sequence after
  the opening without a reading; when every one has a reading, the S1
  setting with the fewest (the first on a tie).
- **The one-reading discrepancy** of designs (b) and 6.4 uses the sigma
  model at the top candidate's fit; design (c)'s remainder goes to the
  lowest settings in the order of registration 3 (node, then frequency).
- **Acceptance (iii)** counts distinct settings; a residual
  autocorrelation that cannot be computed (NaN) is not "within 3 standard
  deviations", so the candidate is not accepted (not met in part 1). With
  n residuals per observable |z| = |rho| sqrt(n) <= sqrt(n), so (iii) can
  reject only from 10 readings on, never at 8 or 9 (informational).
- **Ties of AICc** (5.4) go to the candidate listed first (F5a and F5b tie
  to rounding in U1).
- **The square wave's prediction** (8.2) is the frozen candidate's
  periodic steady response at the capture's 513 sample times, read by the
  same harmonic fit as the measurement; the measured SEs come from the
  residual variance of that fit (registration 1.2), which holds the square
  wave's harmonics above 7, so the square-wave settings are scored against
  wide SEs.
- **d^2** (8.2) is computed by the Woodbury identity with the fit's
  information matrix J'J in place of forming J C J' + diag(SE^2): the same
  number only where the fit is well conditioned (corrected on 2026-11-30,
  see "Limitations of the registered results" below), and stable where a frozen candidate's unidentified direction
  makes J C J' about 1e16 against SEs of 2e-3 (it occurred in C3 at
  k = 0.001, seed 18, where forming the sum was numerically singular; the
  first run of the controls stopped there, the code was corrected, and the
  controls and the comparison were run again from the start; the
  calibration uses no score and was kept).
- **The LED observables** are computed on 512 phases of the steady
  response with Newton's method on the pair's equation (12 steps; agree with
  `pbc.electromagnetism.led_pair.harmonics` to 1e-12).
- **Module layout** as the plan proposed; the tool lives in `space.py`.
  `session.py` writes no checkpoints: a session takes seconds; the long
  commands (`calibrate`, `controls`, `compare`) write their results file
  after every entry and resume from it.
- **`live_envelope` on a simulated bench** needs no interlock: interlocks
  are an optional argument of the envelope, and a simulated bench has no
  circuit to confirm; the square wave is permitted by
  `dataclasses.replace(..., waveforms=(SINE, SQUARE))`, as F145's
  `lab_envelope` does, with no limit changed; the development bench never
  asks for a square wave.

**Findings, shown as computed** (none was retuned):

- **F4's registered fit misses its global minimum** when the antiresonance
  f2 lies between the start grid's values (1, 3.76, 14.1, 53.2, 200 kHz):
  least squares from the best grid point ends in the local minimum where
  F4 imitates F2. In the calibration this inflates T(F2, F4) (null member
  F4) to about 6.7e7 (null point 1, f2 = 9.6 kHz, q_1 = 3.0e7). T(F2, F4)
  enters only 5.4's structural limit and 5.5 and 5.6 with F2 the top and
  F4 the rival; for this declared nested pair 5.1 continues to the end of
  the budget, so no registered outcome depends on it, but the reported
  extrapolation of 5.6 does. In sessions the same fit failure can leave
  the true F4 unaccepted at a look (for example "outside the family" in
  some runs of comparison (b)); those outcomes are counted as registered.
- **The F5 map at the corners of F5a's box** (the test
  `test_structural_measure_is_zero_only_for_equivalent_members`): at
  R2 = 10 kohm the image's Rb (492.09 ohm) lies just below F5b's box,
  which the registration writes to four figures (0.4921 kohm), so the
  misfit there is small but not zero; at (10 kohm, 470 ohm, 100 nF) and
  (10 kohm, 10 kohm, 100 nF) the minimisation from the start grid ends in a
  local minimum. The test uses the U1 truth and three corners where the
  minimum is reached. U1's sessions are unaffected (their fits lie inside).
- **h3 at low amplitudes** is a magnitude: where the true h3 is near zero
  its measured value is Rayleigh-distributed, not Gaussian as the sigma
  model and the chi^2 assume (informational; the registered observable).

**What a replay established about the two negative results, and what it
did not** (2026-11-30, the unchanged code, read only; the 120 sessions of
C3 at k = 0.0064 and of comparison (b) at 1.5 T under S1 and S3, each
reproducing its recorded outcome): in all 28 sessions that end "outside
the family" (6, 6, and 16) F4, the true member, is rejected on its chi^2
(82 to 205 on 44 degrees of freedom) and fits worse than F2, so the
registered fit does not reach its minimum there. Not established: that the
start grid is the mechanism; that C3 would otherwise pass (2 of its 8
failures have F4 accepted and F2 not rejected); that the hypothesis would
otherwise be supported (S3 misses the minimum in 16 sessions, S1 in 6,
which may also come from the adaptive choice of settings). Until the
separately registered follow-up (Issue 647, not started) tests it, F4's
optimisation as the cause of both negative results is an explanation to be
confirmed. The owner keeps the registered start grid, the original
optimisation, and both results as computed (2026-11-30).

**Open for part 2a** (not reached in part 1, for the owner before 2a
starts): with three candidates and a nested pair (R1, R2: F1, F2, F4), a
smaller nested member rejected by 5.1 is not compared under 5.2, so 5.3 may
not decide the remaining candidate although every other is rejected; 5.4
then has R holding the top alone, and "every other B in R is structural"
holds vacuously ("not distinguishable" with a tie group of one). Part 1's
code implemented the text literally and noted the case in the look's
record. **Settled (2026-12-01):** the addendum to registration 5 (above,
own digest) registers the owner's option B, and `rule.decide` implements
it; see "Addendum to registration 5 (2026-12-01)" below for the evidence
that part 1 is unchanged.

Before part 2a starts, in this order of the owner's decisions of
2026-11-30 (none is part of pull request 645):

- ~~the registration addendum on rule 5.3/5.4 for the case above (option B),
  after pull request 645 merges;~~ done on 2026-12-01 (the addendum to
  registration 5, its own pull request); the next steps before part 2a
  are Issue #648 and then Issue #647, in this order;
- the registration addendum that introduces "not evaluable" for a
  withheld score at a practically unidentified direction (Issue #648),
  with the scientific basis of the evaluability bound assessed (the
  diagnostic bound of ten measurement SEs is not adopted without it);
  written on 2026-12-01 (the addendum to registration 8.2 above, its own
  digest) with its implementation, in pull request 651, which waits for
  the Level 3 verification, the independent review, and the owner's
  approval;
- Issue #647 (multi-start), examined before part 2a: five start points,
  every candidate, old and new seeds, its own registration; with a
  comparison across processor environments, the 38 sessions where the
  adaptive choice diverges first, and whether the discriminability's
  optimisation also needs it. It is also to restore a strict CI check
  (the addendum to registration 14).

**Measured run times** (one Apple M1, one computation at a time): the
calibration 480 s; the placeholder 3 s; U1 and the controls 976 s;
the comparison with its bisection 422 s. The CI subset of
registration 14 (`tests/unit/test_discovery_lab_results.py`) takes
about 72 s (the package's three test files together about 97 s), above the target of 60 s for the package's tests; it stays in the
unit tests, which the repository does not mark as slow. The owner accepted
the overrun on 2026-11-30 (Issue 646).

**The largest current** the simulated network benches reported over the
development captures of U1 and the controls: 9.97 mA (the parallel tank
at the driving point), within the sine's bound amplitude / R_s = 10 mA.
The evaluator's square-wave captures are not in this maximum.

**The registered results of part 1**, as computed (the files under
`products/discovery-lab/results/registered/`, moved there byte-identical
on the owner's decision of 2026-11-30; regression and scenario-acceptance
criteria for these scenarios, not general error rates):

- U1: "not distinguishable" with F5a and F5b in the tie group in 40 of 40;
  no decided outcome. C1, C2a to C2e, C4, C6a, C6b, C7a, C7b: correct in 40
  of 40, wrong in 0. C5: f0 covered in 190 and Q in 189 of 200 (176 to 198
  registered).
- C3: the lower band (k = 0.001 to 0.0034) "not distinguishable" in 0 of 40
  each (two runs ended "outside the family"); k = 0.0047 between the bands;
  the upper band passes at k = 0.0087 and above (39 or 40 of 40 decided for
  F4) and **fails at k = 0.0064** (32 of 40 decided for F4; 6 "outside the
  family", 2 "F2 suffices"). Kept and shown. F4's fit as the cause is an
  explanation that remains to be confirmed (see below).
- The comparison: (a), (c), (d) correct in 40 of 40 under every strategy.
  (b) at 0.5, 1.5, 4 T: correct 39/35/31, 21/7/16, 38/11/39 of 40 for
  S1/S2/S3; every wrong outcome is "outside the family". **The registered
  hypothesis is not supported**: on (b) at 1.5 T S3 had the lower cost in
  10 seeds, S1 in 19, 11 ties, sign test p = 0.97.
- No accepted call of any session probed a withheld setting.

**Limitations of the registered results** (found after the results were
seen: the CI run on Linux of the reviewed head 9e42a10, then a read-only
platform and score analysis, archived on the branch `analysis/642-platform`,
commit 91bb5ad, never merged; the owner's decisions of 2026-11-30 on
Issue #642). The results files stay as computed; the product's README and
the manifest state the same points.

1. **Reproducibility of the F4 sessions.** The sessions of the runs whose
   registered candidates include F4 (C3, C7a, comparison (b)) are
   reproducible bit for bit only on the recording environment (macOS
   arm64, Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1, Accelerate). On Linux
   x86 (OpenBLAS 0.3.34), with the same calibration and seeds, 1,776 of
   1,880 sessions are identical; all 104 others lie in those runs (25 with
   another terminal outcome, 35 with the same outcome and another number of
   readings or tie group, 44 with only the withheld evaluation different),
   and runners with different processors also differ among themselves.
   Every other run is identical on every platform examined. The registered
   conclusions hold on every platform examined: C3 fails at k = 0.0064,
   every other control passes, C5 covers 190 or 189 of 200, and the
   hypothesis is not supported (p = 0.97 here, 0.93 and 0.94 on Linux).
   The registered CI subset reports the deviations of those runs instead
   of failing (the addendum to registration 14,
   `registration-addendum-14.md`, with its own digest); restoring a strict
   check is a research goal of Issue #647.
2. **The withheld score as computed deviates from registration 8.2 at weak
   directions.** In 2,976 of the 18,416 scores (16 %, all of candidate F4,
   in 372 sessions) a direction of the fit is practically unidentified
   (relative singular value of the fit's Jacobian 1e-7 to 1e-13; in 283 of
   the 372 fits a parameter sits at its bound, the second resonance at
   200 kHz). There the solve drops that direction, so 265 sessions record
   "withheld failed" where the registered formula computed exactly passes,
   all at 200 kHz, none the other way. No terminal outcome, no control's
   pass or fail, and not the hypothesis depend on the score; the reported
   withheld pass rates do. The table below is a **supplementary analysis,
   computed after the results were seen** (exact rational arithmetic from
   the same inputs); the registered numbers stay those of the results
   files. In 687 scores the prediction's SD exceeds ten times the
   measurement's SE, and there neither number is informative. Over the
   1,680 sessions with a frozen candidate, 1,177 pass as computed and
   1,442 by the exact formula; the other 23 runs are unchanged and have no
   weak-direction score.
3. **"The same number"**: the earlier statement that the Woodbury form of
   the score equals the registered formula holds only for the 15,440
   regular scores (to 2.9e-7), not at the weak directions of point 2.

| Run | Sessions | Withheld passed, registered (as computed) | Withheld passed, registered formula computed exactly | Sessions with a weak-direction score |
|---|---|---|---|---|
| C3 k=0.001 | 40 | 17 | 35 | 34 |
| C3 k=0.00136233 | 40 | 8 | 35 | 36 |
| C3 k=0.00185596 | 40 | 8 | 37 | 36 |
| C3 k=0.00252843 | 40 | 14 | 36 | 34 |
| C3 k=0.00344457 | 40 | 14 | 38 | 34 |
| C3 k=0.00469266 | 40 | 33 | 40 | 15 |
| C3 k=0.00639297 | 40 | 39 | 40 | 5 |
| C3 k=0.00870936 | 40 | 40 | 40 | 3 |
| C3 k=0.0118651 | 40 | 40 | 40 | 1 |
| C3 k=0.022021 | 40 | 39 | 39 | 1 |
| C7a | 40 | 17 | 34 | 36 |
| (b) 0.5 T S1 | 40 | 5 | 40 | 38 |
| (b) 0.5 T S2 | 40 | 14 | 35 | 24 |
| (b) 0.5 T S3 | 40 | 20 | 40 | 24 |
| (b) 1.5 T S1 | 40 | 27 | 40 | 13 |
| (b) 1.5 T S2 | 40 | 20 | 37 | 17 |
| (b) 1.5 T S3 | 40 | 38 | 40 | 6 |
| (b) 4 T S2 | 40 | 25 | 37 | 13 |
| (b) 4 T S3 | 40 | 40 | 40 | 2 |

### Addendum to registration 5 (2026-12-01)

The step before part 2a that registers the owner's option B (the section
"Addendum to registration 5 (rules 5.3 and 5.4, 2026-12-01)" above, digest
`47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d`). The
code: `rule.decide` gains `_alone` (R holds the accepted top alone, 5.3 not
met: continue, S3 with S1's next setting not yet measured; inconclusive
when n_left = 0 or, with `recorded=True`, at once) and the keyword
`recorded`, which part 2a's recorded track will pass; nothing else in the
rule module changed (`rule.score`, `identify.fit`, the start grid, the
thresholds, the calibration untouched).

**Part 1 unchanged.** On the recording platform (Apple M1, macOS arm64,
Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1), U1, the controls, and the
comparison with its bisection were recomputed once with the addendum's code
and the registered calibration into a directory outside the repository
(controls 963 s, comparison 416 s): **1,880 of 1,880 sessions equal** to the
registered files, field by field, timings aside (the 1,680 sessions with a
frozen candidate and C5's 200 trials), and every run's summary and the
couplings and hypothesis equal. The case of the addendum arose at **0 of
22,422 looks**. The registered files, `registration.md`, and addendum 14
are byte-identical (their SHA-256 unchanged); nothing was recomputed into
them. The CI subset (`tests/unit/test_discovery_lab_results.py`) now checks
each recomputed session for the case at every look (strict, or reported
for a run with F4 as addendum 14 requires).

### Parts 2a and 2b (the recorded track and the transfer exercise, 2026-12-06)

The session of 2026-12-06 wrote the code, the commands, and the tests of
parts 2a and 2b and computed nothing registered (the Issue's instructions
for parts 2a and 2b). No byte between any pair of markers changed.

**Readings of the registration fixed by the implementation** (none changes
a registered rule; each is the only reading that defines the step, or a
detail the text leaves open; each is for the owner's review):

- **The recorded scenario** (registrations 4, 5, 6, 12). G_dev and the
  calibration's design are the record's development settings whose
  captures pass the quality gate (with the device's rails,
  `rails_for(LIVE)`); the budget N is the number of those readings, so
  n_left = 0 at the one look and 5.6's extrapolation uses that N and
  designs on G_dev. G of 6.2 is every setting of the record's scored
  protocol (development and withheld: R1 19 frequencies, R2 31, R3 13
  amplitudes), the record's allowed space ("The split"). L = 1
  (`RecordedScenario.looks`), so the contention level is 0.001.
- **The recorded calibrations** (4.2). *Superseded by the owner's decision
  of 2026-12-06 (below, reading 1 (b)): each record has its own
  calibrations.* As first implemented, a design was its settings (the key
  of part 1's calibrations), so R3's second run, whose development
  settings are the first run's when every capture passes the gate,
  repeated the first run's calibrations and drew nothing. The
  null data sets add the record's SEs as the noise (one standard normal
  array of the design's shape from `default_rng(seed)`, as in part 1).
  The order continues the one generator after part 1's 22 calibrations:
  R1, R2, R3 run 1, R3 run 2, then TH-a (TH-b repeats TH-a's design).
  The thermal calibration therefore reads the recorded designs (settings
  and gate validity, never a fit) to replay their draws.
- **The Birge-ratio secondary** (12). The secondary does not refit: every
  fit is widened by one common factor f = sqrt(B) when B > 1
  (`rule.widened`: chi^2 / f^2, the covariance times f^2, the information
  and the Jacobian scaled to match); the minimum and its parameters do not
  move, since one factor scales every weighted residual. The Jacobian's
  accuracy (addendum to 8.2, item 3) is recomputed on the widened
  readings. Acceptance is not applied (`rule.not_applied`), so 5.3's
  goodness-of-fit clause never holds in the secondary; where 5.1 to 5.4 do
  not decide (5.4 not reached as "not distinguishable", or the case of
  the addendum to registration 5), the outcome is "inconclusive
  (secondary)" and the freeze is 8.1's for an inconclusive outcome (the top
  of R and each member of R); 5.5 to 5.7 are not applied, so the secondary
  never ends "outside the family".
- **R2's ring-down** (12, 8.3). The prediction is the candidate's periodic
  steady response to the square wave from 0 V to A (the simulator's
  convention, `networks.square_response`) at the record's plan (A 1 V,
  1 kHz, 10 MS/s, one and a half periods, 15,001 samples), on the window
  `transient.ringdown_window` finds (from 50 samples after the first rising
  edge to the next falling edge, 4,950 samples, the records' count), read
  by `fit_ringdown`. Its Jacobian is by central differences at the relative
  step 1e-6 of part 1 (`evaluate.predict` with a pluggable observable); on
  a synthetic F2 the result is F2's f0 and Q to 1e-6 and the Jacobian
  diag(f0, Q) to 1e-4. A perturbed point without a ring-down makes the
  Jacobian non-finite, so the setting is "not computable", reason
  "non-finite" (`rule._widest` now returns nan for a non-finite matrix,
  which `numpy.linalg.eigvalsh` would not report). A frozen candidate whose
  prediction has no ring-down fails the setting with the reason
  (registration 8.3, `rule.no_oscillation`), after an unavailable
  measurement (addendum to 8.2, item 5 (0)) and before the addendum's
  checks (1) to (4): the addendum changes no other rule, and those checks
  need a prediction. If the owner reads the order otherwise (item 5 (1)
  first), it changes only a setting of a fit whose Jacobian is not
  converged.
- **Parameter intervals** (12): each identifiable parameter's estimate
  plus or minus 1.96 SE, the SE from the fit's covariance (unscaled in the
  primary, scaled in the secondary) mapped from the fitted coordinate by
  its derivative (C5's form for a logarithm).
- **The candidate's sample** (12). Read by the module's own CSV reader,
  not `pbc.data.reference`, because its digest covers the bytes of the
  header and the development rows of `raw.csv` as in the file. The asked
  sample rate is the export's `asked_rate_hz`, or 64 times the frequency
  for the pilot (its `samples_per_period`); the realised rate is read from
  the sample times; the series resistance is the export plan's
  `series_resistance_ohm` or the pilot's declared circuit. Nothing else of
  a run record is read; its device fields are never copied.
- **The thermal setting** (1.4, 13). The period P is held in
  `Setting.frequency_hz` so that the settings order by period (registration
  3; 6.3 (c)'s "lowest settings" and 6.4's "lower setting" are the shorter
  periods). An oscillation is read at 3P + 10 k s while 10 k < 3P
  (ceil(3P / 10) readings; 180 at 600 s), the air's phasor exact (5 sin =
  Re(-5j e^(jwt))); the simulation starts at t = 0 with the body and the
  air at 20 degC. The step and the hot start are read at 30 s to 1800 s
  (60 readings, t = 0 not read); the hot start's prediction is 600 - 580
  s(t), the body in equilibrium at 600 degC when the air falls to 20 degC.
  The noise is drawn in the order of the readings from `default_rng(seed)`
  (the evaluator's `default_rng(1000000 + seed)`). Th2 is symmetric in its
  two time constants; a fit may end with them in either order, and the
  report names the larger tau_a (`family.ordered_time_constants`); the
  calibration's two draws are sorted so (4.2). The thermal sessions run S3
  (registration 7: "scenarios run S3 unless stated").
- **The thermal counts** (13): a withheld setting counts as passed in a
  session when it passed for every frozen candidate, as failed when it
  failed for any, and as not evaluable otherwise; "where the
  identification succeeds and fails" is stated from the counts alone.
  Since the owner's decision of 2026-12-06 (reading 5 (b) below), the
  count per frozen candidate is given beside it.

**Readings decided by the owner before the first look** (2026-12-06,
recorded in the body of Issue #642, "Owner's decisions on the readings";
review 01 of parts 2a and 2b, findings M3, MIN1, MIN2, had put them to the
owner, who agreed with every recommendation before any registered
computation). They are no longer open:

1. **R3 run 2's calibration** (4.2; M3): **(b), its own calibration.**
   Each recorded run gets its own calibrations, simulated with that
   record's SEs; run 2 does not reuse run 1's thresholds. Implemented: the
   key of a recorded calibration (`Calibration.key`, with recorded SEs)
   names its record, so no recorded calibration repeats another, and
   `calibrate.thresholds` reads a recorded scenario's T by its record. A
   calibration without recorded SEs keeps the key of registration 4.2, so
   part 1's and the follow-up's calibrations, draws, and results are
   unchanged (test
   `test_part_1s_and_the_followups_calibration_keys_are_unchanged`: the
   keys of part 1's plan equal those of `registered/calibration.json` and
   `followup-647/calibration-ms5.json`). The extra draws of run 2 come
   before the thermal calibration, whose null points follow them.
2. **G and N of a recorded scenario** (6.2, 5.6; MIN1 (1)): **(a), as
   implemented.** G is every sine or amplitude setting of the record,
   development and withheld; N is the number of valid development
   readings.
3. **5.3's goodness-of-fit clause in the secondary** (MIN1 (2)): **(a),
   not applied, as implemented.** Every candidate is in contention.
4. **The order of 8.3 against the addendum to 8.2** (MIN1 (3)): **as
   implemented.** Registration 8.3's no-oscillation check first (after an
   unavailable measurement), then checks (1) to (4) of the addendum.
5. **The thermal withheld counts across frozen candidates** (13; MIN2):
   **(b), both.** The aggregated count as implemented (failed when any
   frozen candidate failed) and beside it the count per frozen candidate
   (`counts["withheld_settings_per_candidate"]`: for each candidate and
   setting, passed, failed, not evaluable in the sessions in which it was
   frozen, and the sessions in which it was not), stated in `where`. No
   field is added to a session's summary, so the CI subset's compared
   fields (`transfer.ci_fields`, which already hold each frozen
   candidate's per-setting outcomes) are unchanged.

The Birge no-refit reading, the 1.96 SE intervals, the candidate's CSV
reader, and the period held in `frequency_hz` are the only readings
consistent with the text and change nothing registered (review 01).

Fixed in the same round, before any registered run: the secondary's look,
ledger (`development.json`), and fit entries record `accepted` as null
(not applied; S = C only inside `rule.decide`); the secondary reports
every candidate's fit and parameter intervals from the scaled fits
(`secondary["fits"]`); the thermal CI subset of registration 14 compares
the outcome-level fields only (`transfer.ci_fields`: outcome, decided,
tie group, label, readings, the withheld category, and each frozen
candidate's name, label, category, and per-setting outcomes), the floats
being reported values only.

**Where the registered results are committed: decided** (the owner's
decision 1a of 2026-12-06). The third amendment of ADR 022 decision 8
admits `products/<product>/results/registered-2a/` and
`results/registered-2b/`, each with its own manifest of the form of
`results/registered/`; `tests/support/lesson_checks.py`, `.gitignore`, and
the follow-up's limits report (`followup_runs.RESULTS_LOCATION`) admit
them. The commands of part 2a write to `registered-2a/` and those of part
2b to `registered-2b/` by default and keep the manifest there up to date
(`pbc.products.discovery_lab.manifest`); the ledgers lie in a subdirectory
Git ignores, and the reports and figures go to the reader's `results/`.
Part 1's `results/registered/` and its manifest stay byte-identical. The
amendment makes the pull request Level 3.

**The disclosure** (the owner's decision 3a of 2026-12-06): part 2a's
report states it as a limitation (`recorded.DISCLOSURE`, under "Limitation:
values displayed before the one look").

**Left to be measured by the supervisor's runs** (facts, not yet known):
the run time of each calibration (SS and MS5 of the recorded designs, the
thermal one), of the recorded track under each method (reported in the
results, item 4 (d) of the addendum to registration 12), and of the
thermal scenarios; whether any recorded capture fails the gate; and the
size of the results files against the 2 MiB and 8 MiB limits. On synthetic
records a record's analyses take 0.5 to 2.6 s and a thermal session about
0.2 s with its truth cached.

**Measured by the supervisor's runs** (2026-12-06, once each, in the
registered order, from the committed code `bb14a06`; the facts from the
committed manifests and files of `results/registered-2a/` and
`results/registered-2b/`): run times `recorded-calibrate --method SS`
1209.1 s, `--method MS5` 4527.7 s, `recorded --method SS` 2.4 s,
`--method MS5` 2.7 s, `thermal-calibrate` 48.6 s, `thermal` 1.3 s; no
recorded capture failed the gate (rejected 0 on R1, R2, and both R3 runs);
the six JSON files are 38 to 186 kB each, 697 kB in all, within the 2 MiB
and 8 MiB limits.

**The registered outcomes, as computed** (no explanation of any
difference). Part 2a, the outcome of record ((i), SS unscaled): R1, R2, R3
run 1, and R3 run 2 each end "outside the family"; the frozen best member
(F4 on R1 and R2, F0 on both R3 runs) fails its withheld evaluation on
each. (ii) SS Birge-scaled: "inconclusive (secondary)" with R = {F2, F4}
on R1 and R2, "decided" (F0) on R3 run 1, "inconclusive (secondary)" with
R = {F0, F6'} on R3 run 2; withheld: F2 passed and F4 failed on R1, both
failed on R2, F0 failed on R3 run 1, F0 and F6' passed on R3 run 2.
(iii) MS5 unscaled: the outcomes and withheld evaluations of (i) on every
record. (iv) MS5 Birge-scaled: the outcomes of (ii) on every record; the
withheld evaluations of (ii) except on R1, where F4 passed. MS5's limits
(item 4 of the addendum to registration 12) stand beside every MS5 result
in `recorded-report.md`, `docs/products.md`, and the product's README.
Part 2b (SS): TH-a, 40 of 40 sessions "decided" (Th1); withheld: 120 s,
7200 s, and the air step passed in 40, 240 s passed in 38 and failed in
2, the hot start failed in 40. TH-b, 40 of 40 "decided" (Th2); every
withheld setting passed in 40. Th-res neither decided nor in an
outcome's group in any session. Registration 14's CI subset of part 2b
(seeds 1 and 2 of TH-a and TH-b) is
`tests/unit/test_discovery_lab_results.py::test_seeds_1_and_2_of_the_thermal_scenarios_are_recomputed`.

### Part 3 (the page MD10 and the learner material, 2026-12-07)

Readings and choices of the implementation (none changes a registered
rule; nothing registered was computed, and no results file changed):

- **The sessions the page runs** (seed 1, the registered thresholds): C2a
  (decided), U1 and C1 (the equivalent networks, the internal node), C3 at
  k = 0.022021 (the coupled pair), R2 under SS (the recorded track, both
  analyses, with the committed recorded calibration), TH-a and TH-b. About
  seven seconds with the imports. The page compares C2a, U1, and C1 with
  their registered session of seed 1 (no F4 among their candidates); the
  F4 session and the recorded and thermal ones are shown beside the
  registered values without a claim of agreement, because of limitation 1
  of the README (the F4 sessions differ across processors).
- **The figures.** The page draws two simulated figures,
  `fig-equivalent-networks` and `fig-discriminability` (the preview). The
  plan's `fig-candidates` and `fig-withheld` are the export's figures
  (`report.export`), and `fig-thermal-transfer` the thermal report's; the
  page shows the session, controls, comparison, recorded, and thermal
  results as tables instead (the visualization skill: a table where it
  reads better).
- **Round-off.** U1's structural measure and the terminal difference of
  F5a and F5b are shown only against stated bounds (1e-15 and 1e-9 of one
  SE), as `docs/authoring.md`, "Numbers in prose", asks.
- **The starter.** A learner's candidate is a `family.Member` outside the
  registered family, so the rule's decision stays over the run's
  registered candidates (the session with the learner's strategy as its
  `policy`), and the learner's candidate is held to `rule.accept` on the
  run's box. The thresholds come from the registered calibration, which a
  copy takes into its `data/` (as the research workspace's starter takes
  its data file).
- **The introduction of the path.** Publishing MD10 makes the capstone
  paragraph of `site/introductions/law-discovery.yaml` ("still planned")
  false; it is rewritten for the published capstone, and the test of a
  planned slot in `tests/unit/test_introductions.py`, which used the
  unpublished MD10, builds its planned slot by taking the MD10 lesson out
  of the atlas (a changed existing test, named in the approval request).
- **Repairs after the first full verification of part 3** (four failing
  checks, no registered code changed):
  - The lesson had no input digest: the experiment joined a results
    directory with `recorded.FILES` and `recorded.CALIBRATION_FILES`, maps
    keyed by registered names that the digest cannot follow. The experiment
    now names the three files of `results/registered-2a/` it reads with
    literal parts (`RECORDED_SS`, `RECORDED_MS5`, `RECORDED_CALIBRATION`);
    a unit test holds them equal to the product's names, and an
    integration test (as for the research workspace) runs the experiment
    under an audit hook and finds every repository file it opens among the
    lesson's inputs. The digest check is unchanged.
  - `docs/modules/` regenerated (the experiment's line and three
    `discovery_lab` lines that `main` also lacked).
  - The excerpt of `session.run_session` now has its interface table:
    without it, the generated header carries the docstring's units, and
    the check reads the docstring's parentheses differently from the
    generator (it takes every ``name`` (...) pair, the last one winning,
    while `docs/authoring.md` and `excerpt.is_unit` take the first
    parenthesis that is a unit). Under the documented rule the docstring
    gives no unit, and `session.py` stays byte-identical to the code of
    the registered results. The check's deviation from the documented rule
    is left for a follow-up (a change to a check).
  - The second outcome is worded without quotation marks, which the header
    renders as typographic quotes.

### Part 4 (the starter's pin bump, 2026-12-08)

Part 3 merged as 59ef7d7 (#687). The pin of
`products/discovery-lab/starter/pyproject.toml` moved from `pending` to
59ef7d7d44b9965ff666a85c081fdb09006c8648, which ends the named skip of
the at-pin check (ADR 022 decision 5). The documents that said `pending`
say the pin: the starter's README and the product's README,
`docs/products.md`, and the exercise of the page MD10, whose copy
commands lose the `sed` line that set a `pending` pin (it would now do
nothing) and whose sentence about it now names the pin. Nothing else
changes; no registered rule, result, or test.
