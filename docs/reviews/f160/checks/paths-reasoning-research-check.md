# F160 science check: paths "reasoning" (SA1 to SA9, AI6) and "autonomous-research" (RR1 to RR8)

Second, independent reader. 2026-12-09, repository at `094f0c1` (main, clean).
Read-only: nothing in the repository was changed, built, or rendered. Small
computations ran with `uv run --locked python` on the simulated functions of
`src/pbc` (no device, no model API); scripts and their outputs are in this
directory (`sa1.py`, `sa6.py`, `sa6b.py`, `sa7.py`, `rr4.py`, `rr5.py`,
`sel.py`, `flag.py`, `drift.py`, `when2.py`, `selections.json`,
`selections-screen.txt`, `drift.json`).

Sources read: the four review records (`f160-r15` to `f160-r18`), every finding
marked SCIENTIFIC or "Scientific: yes/escalation" in their triage tables. The
triage tables hold no scientific finding beyond the eight listed in the brief
plus the two provenance findings (SA5 7.1, RR5 7.1); RR4 7.3 (card uncertainty
against the standard error) is marked "unconfirmed check of the propagation" in
the RR4 row but is not labelled SCIENTIFIC, and is not assessed here.

---

## (a) Scientific findings

### SA1 7.1, "lands after 1.58 m" (`site/lessons/mechanics/21-experiment-specification/index.qmd:148-151`)

Page: "Read as degrees, the ball leaves almost along the ground and lands after
`result["range-as-degrees"]` m." The value comes from
`same_number_two_units` (`src/pbc/mechanics/experiments/experiment_specification.py:194-201`),
`projectile_range(25.0, 0.7, MASS, DRAG, 0.002)`, explicit Euler by default
(`src/pbc/mechanics/projectile.py:100-123`, whose docstring itself says the
error is proportional to dt).

Recomputed (`sa1.py`):

| dt (s) | 0.7 deg, drag | 0.7 deg, no drag | 0.7 rad (40.1 deg), drag |
|---|---|---|---|
| 0.004 | 1.6245 | 1.6556 | 35.752 |
| 0.002 (page) | **1.5771** | 1.6069 | 35.740 |
| 0.001 | 1.5527 | 1.5820 | 35.733 |
| 0.0005 | 1.5405 | 1.5696 | 35.730 |
| 0.0001 | 1.5308 | 1.5596 | 35.727 |
| 0.00002 | 1.5288 | 1.5576 | 35.727 |

Exact range without drag at 0.7 degrees: v² sin 2θ / g = 1.5571 m. The page's
1.58 m is above it (impossible for a throw with drag); the converged value is
1.53 m. The step error is +3.2 % for a 0.06 s flight (~31 steps). The radian
reading (35.74 m) is converged to 0.01 m and is fine.

- **Classification: confirmed error** (a displayed value, a discretisation
  artefact that contradicts physics; the paragraph's argument does not
  depend on it).
- Affected: one executed inline value; not a claim span, no equation.
- Smallest correction: compute both readings at a converged step (e.g. dt =
  0.0001 s in `same_number_two_units`, giving 1.53 m and 35.73 m). Rounding to
  `.1f` does not help (1.6). Changes code (one constant) and an executed value.
- Confidence: high.

### SA6 4.1, "a factor of two per measurement" (`site/lessons/electromagnetism/12-measurement-campaigns/index.qmd:265-267`)

Page (after the claim span): "The adaptive error then falls by about a factor
of two per measurement, the halving of the bracket, until it meets the noise
of the bench". Table `adaptive-vs-sweep` (recomputed, `sa6.py`, identical to
the reviewer's): 9: 6.945e-03, 11: 6.671e-04, 13: 3.505e-05, 15: 1.275e-05,
17: 1.147e-05.

Per measurement (`sa6b.py`, every count): 9→10 ×2.88, 10→11 ×3.61, 11→12
×4.20, 12→13 ×4.54, 13→14 ×5.06, then noise (14→15 ×0.54, flat after).
Geometric mean 9→14: ×3.98 per measurement. From the table as printed (steps
of two): ×10.4 and ×19.0 per two measurements, i.e. ×3.2 and ×4.4 per
measurement. The bracket does halve (log midpoints 6114, 5529, 5258, 5127,
5063 Hz); the error falls faster than the bracket width. A straight line across
the bracket errs roughly with a power of its width above one; the exact
exponent near the phase inflection was not derived here.

- **Classification: confirmed error** (the stated rate contradicts the table
  beside it; the "halving of the bracket" is the cause of the fall but not its
  rate).
- Affected: one prose sentence outside the claim span; no value, equation, or
  code.
- Smallest correction: "falls by a factor of three to four per measurement
  while the bracket halves, until it meets the noise ...". Text only.
- Confidence: high on the numbers; medium on any mechanism sentence one might
  add (do not add one without a derivation).

### SA7 7.1, "from here up to 200 it has none" (`site/lessons/agents-llm/02-a-counterexample-hunter/index.qmd:570-571`)

`smallest_counterexample` (`src/pbc/mechanics/experiments/counterexample_hunter.py:180-196`)
stops at the first n in 16..200 that holds; it does not test above. Recomputed
(`sa7.py`) with the tool function at 20 periods: failures are exactly n = 16
to 65 (50 values); none from 66 to 200; the drift is monotonically
non-increasing over 16..200 (0.04998 at 66, 0.01596 at 200). Also none for any
run length 1..20 periods with n ≥ 66.

- **Classification: unfounded review finding** as a scientific error: the
  sentence is true. What remains is a presentation gap (the displayed code
  does not show it), optional.
- Smallest correction, if wanted: "and, since the drift falls with the step,
  none above it up to 200" (text only), or extend the solution to check all n.
- Confidence: high.

### SA9 7.3, pilot ratios × 0.893 against the pilot's f0 × 0.934 (`site/lessons/agents-llm/25-autonomous-physics-lab/index.qmd:565-575, 605-650`)

Arithmetic only (registered measurement results are not questioned):
1/sqrt(0.861 × 1.455) = 0.8934; labels 1 mH, 10 nF give f0 = 50,329 Hz;
× 0.8934 = 44,966 Hz; the EM5 bench 5032.9 Hz × 0.8934 = 4,496.6 Hz. The
pilot's capacitor sweep: 47,009 Hz = 0.9340 × 50,329 (6.60 % low). All of the
reviewer's arithmetic is correct.

Wording: the page says the mismatch bench is off "by the ratios the physical
pilot found"; the displayed region (`src/pbc/electromagnetism/experiments/autonomous_physics_lab.py:81-86`)
says "the ratios of F140's pilot (L 0.861 and C 1.455 times the labels, a coil
loss of 63 ohm ...)". These ratios are the dossier's "parts measured apart"
from the rl-node sweep (`docs/datasets/ad3-rlc-pilot.md:60-74`: L 0.861 mH,
C 14.55 nF, R_L 63 Ω, f0 = 45.0 kHz, "Measured on the capacitor sweep (run
record) f0 47,009 Hz"; caption line 59: "within 5 % of the measured f0 and
Q"; "No model with constant parts fits the whole band"). So the page's
statement is accurate and the dossier already records the 45.0 against 47.0
kHz difference. The page itself never puts the two numbers side by side, and a
reader who compares the mismatch example's shift (−10.7 %) with the pilot's
"f0 lower by 6.6 per cent" is not told why they differ. The reviewer's physics
remark holds as stated: the −90° crossing of V_C/V_S is at ωL = 1/(ωC) for any
real series loss, also a frequency-dependent one, so the loss cannot explain
the difference; the page offers no explanation and need not (the dossier names
channel mismatch and the second sweep's derivation as open).

- **Classification: unclear explanation** (no error; arithmetic and wording
  correct).
- Smallest correction: one clause where the ratios are introduced, e.g. "the
  ratios of the parts measured apart in the pilot's second sweep (their f0,
  45.0 kHz, lies 4 % below the 47.0 kHz of the pilot's capacitor sweep; the
  dossier lists both)". Text only; no claim span, value, or registered result
  changes.
- Confidence: high on arithmetic; the classification is a judgement.

### AI6 7.2, "read the terminal speed off the dotted line" (`site/lessons/agents-llm/16-multimodal-physics-reasoning/index.qmd:255-258`)

Page, after the claim span: "The run without pictures gave round numbers from
what such a figure usually shows; the run with them read the terminal speed off
the dotted line, and the line in the spectrum off the axis". Fixture
`replay-pictures.json`, step 0: "Q4 I read from the dotted line, a little under
20, about 19.6 m/s"; step 2: "Q11 I read from picture D ... about 510 Hz (best
estimate from a log axis)"; step 3 lists "Read from a picture" answers. The
system prompt asks the model to say which answers it read and which it
inferred. So "read ... off" is the model's self-report, required by its prompt;
the recomputed evidence is only that the answers are closer. The first half is
also a characterisation of the other run: `replay-text.json` gives Q4 20 m/s
(round), Q5 1.41 s (computed from linear drag, not a round number), Q11
"inferred, not read ... probably a violin-mode line near 500 Hz".

- **Classification: wording too wide** (a model statement stated as a fact of
  the run).
- Smallest correction: "the run with them gave values closer to the truth and
  says it read the terminal speed off the dotted line and the line off the
  axis; the run without them says it inferred its values" (text only, outside
  the claim span).
- Confidence: high.

### RR4 6.1, Figure 1 caption and alt (`site/lessons/mechanics/10-automated-analysis-pipelines/index.qmd:206-208`)

Caption: "With drag the range is lower and its maximum lies at a smaller angle
than without"; alt: "A solid curve for the throw with drag ... with a maximum at
a smaller angle." `draw_range_sweep` plots the coarse `angle_sweep` table with
markers joined by straight lines. Recomputed (`rr4.py`): with drag 15: 37.91,
25: 53.08, 35: 61.08, **45: 62.41**, 55: 57.48, 65: 46.72, 75: 30.78 m. The
drawn maximum is at 45 degrees, the same as without drag; only the asymmetry
(35 above 55) hints at a shift. The page says so two paragraphs earlier ("The
maximum of the coarse grid is at 45 degrees"); the fine sweep (42.5 degrees) is
not drawn.

- **Classification: confirmed error** in the description of the figure (alt
  text describes a feature the image does not have; the caption attributes the
  shift to the figure). The physics statement itself is true (fine sweep).
- Smallest correction: caption "With drag the range is lower at every angle and
  falls off faster above forty-five degrees than below; on this 10-degree grid
  its highest point is still at forty-five, and the fine sweep puts it at
  42.5"; alt text accordingly. Text of figure metadata only; alternatively add
  the fine-sweep maximum to the figure (code).
- Confidence: high.

### RR4 7.2, "the data show that the runs are slightly low" (`index.qmd:365-368`)

Recomputed at every window end of the page's sweep and beyond (`rr4.py`;
measurement mean ± standard error, run minus measurement in mm):

| window | measured | i-VoF | M-sigma | D-SPH |
|---|---|---|---|---|
| 5–8 s | 8.57 ± 0.01 | −0.37 | −0.55 | −0.49 |
| 5–10 s | 8.42 | −0.26 | −0.31 | −0.35 |
| 5–11 s | 8.30 | −0.22 | −0.28 | −0.34 |
| 5–12 s | 8.31 | −0.18 | −0.24 | −0.27 |
| 5–14 s (page) | 8.19 | −0.13 | −0.21 | −0.22 |
| 5–16 s | 8.19 | −0.10 | −0.19 | n/a (run ends 14.1 s) |
| 5–20 s | 8.14 | −0.09 | −0.19 | n/a |

The sign holds in every window: the conclusion is right. But the page shows the
comparison in one window only, and its reason ("The difference in millimetres
is smaller than the change from the window, so the data show that the runs are
slightly low") does not support the sign; it supports "the size depends on the
window". The reviewer's worry that the sign might flip is unfounded on these
data.

- **Classification: unclear explanation** (conclusion true, stated reason
  does not establish it).
- Smallest correction (text): "The difference is smaller than the change from
  the window, so its size depends on the window; that the runs are low does
  not (it holds at every window end of the sweep)". The parenthesis needs the
  per-window comparison to be computed on the page or stated as checked
  (would add executed output if shown).
- Confidence: high.

### RR5 4.1, "energy grows by a factor of 9.1e+49" (`site/lessons/agents-llm/03-three-reviewers/index.qmd:231-233`)

The number is `measured` of `check_bounded_energy` (`src/pbc/verification/checks.py:204-230`):
late/early, where each is the largest |E/E0 − 1| within the first and the last
five periods (`invariant_band`, `src/pbc/verification/estimates.py:85-104`).
Recomputed (`rr5.py`) for piece 2: measured 9.137e+49, detail "the energy band
is 4.1e+02 in the first 5 periods and 3.7e+52 in the last 5"; E(end)/E0 =
3.73e+52, E/E0 after 5 periods = 425. The energy itself grows by about 4e52
over the hundred periods, not 9.1e49.

- **Classification: confirmed error** (the sentence names the wrong quantity;
  the number is the ratio of drift bands). The conclusion (the review would
  have passed a badly non-conservative method) is unaffected; the stated
  energy growth is understated by a factor of ~400.
- Smallest correction: "a method whose energy drift in the last five of a
  hundred periods is 9.1e+49 times that of the first five" (text only), or
  record E(end)/E0 and say "grows by a factor of about 4e+52" (new executed
  value and code).
- Confidence: high.

---

## (b) Provenance of the agent recordings (facts from the repository)

**What the fixtures say about themselves** (`model` and `recorded` fields):

| Fixture | model | recorded | first commit |
|---|---|---|---|
| `site/lessons/agents-llm/01-an-agent-runs-an-experiment/replay.json` | "claude-sonnet-5-5 (run by Claude Code in a session, not through a provider API)" | 2026-10-08 | 63f1c61 (F07, 2026-10-08) |
| `.../01-an-agent-runs-an-experiment/replay-bounded.json` | "claude-opus-5-5 in a Claude Code session" | 2026-11-20 | 4322d58 (F143, 2026-11-21) |
| `.../03-three-reviewers/replay-physics.json`, `replay-numerics.json`, `replay-evidence.json` | "claude-sonnet-5-5 (run by Claude Code in a session, not through a provider API)" | 2026-10-10 | bcca871 (F18, 2026-10-10; under `02-three-reviewers`, moved by b51eef3) |

None carries `"placeholder": true`.

**What SA5 says** (`01-an-agent-runs-an-experiment/index.qmd`):
- l. 400-401: "The messages come from `result["model"]`, recorded on
  `result["recorded"]`" (prints the fixture's own string).
- l. 443-444 (after the rough ball): "The maintainer then runs the agent live,
  looks at the new run, and commits the new recording."
- l. 513-524: the live commands, OpenAI only (`uv sync --extra openai`,
  `OPENAI_API_KEY`, `python -m pbc.agents.projectile_lab`, `... bounded_lab`).
- l. 532-533: "The maintainer records the replay fixture of this page from a
  live run with the same command and `--record`, reads the file, and commits
  it."
- l. 591-595 (bounded run): "recorded on ...: a fresh session that was given
  the system prompt, the task, and the tool, and sent each message through one
  command that ran the loop of this lesson."

**What RR5 says** (`03-three-reviewers/index.qmd`):
- l. 51: "Each reviewer is one run of the loop of the first agent lesson."
- l. 274-275: "The maintainer then runs the reviewers live, reads the new runs,
  and commits the new recordings."
- l. 311-317: OpenAI live commands; l. 324-325: "The maintainer records the
  fixtures of this page with `--record`, reads the files, and commits them."
- The replay failure message names `uv run --extra openai python -m
  pbc.agents.review_lab --record` (`src/pbc/agents/review_lab.py:61`).

**What the project records say about how they were made:**
- `replay.json`: commit 63f1c61: "replay.json is a Claude Code session run
  (claude-sonnet-5-5), accepted by the maintainer because the OpenAI account
  had no credit; the live OpenAI check remains a manual step" (attempt failed
  with `insufficient_quota`). `.agents/plans/24-llm-agents-strand-first.md`
  "Decision recorded: the recorded run": accepted by the human on 2026-10-08;
  "An OpenAI recording may replace the fixture later with `--record`"; the
  model "chose the tool calls and the harness computed the results".
- Three RR5 fixtures: `.agents/plans/88-multi-agent-scientific-review.md`
  "Decisions": "as for #24, the model messages are by Claude
  (`claude-sonnet-5-5`) in a Claude Code session, the harness computed the
  results; no human has accepted this yet (see the handoff note)". No
  `.agents/handoffs/88.md` exists in the repository. The F18 commit says
  "Each reviewer is one run of the existing ADR 004 loop"; it does not say how
  the session's messages reached the loop.
- `replay-bounded.json`: commit 4322d58 (F143) message: "A fresh Claude Opus
  sub-agent (2026-11-20) was given the system prompt, the task, and the tool
  specification, and sent each message as one JSON object through one harness
  command (a script in the implementer's scratchpad that runs
  `pbc.agents.loop.run` over the messages so far with the lesson's allowlist
  and writes the fixture with `save_recording` when the run ends)". The same
  route is described for other lessons in `docs/discovery-protocol.md:354-356,
  689-696`.
- The code: `--record` exists in `projectile_lab.py`, `bounded_lab`,
  `review_lab.py` and writes with `save_recording` (`src/pbc/agents/replay.py:88-101`);
  the replay itself runs the recorded messages through `run(ReplayClient(...),
  allowlist, system, task, max_steps)` (`replay.py:198`), with
  `MAX_STEPS = 12` (projectile) and `6` (reviewers; fixtures hold 2, 3, 5
  steps), and refuses a changed task or system prompt.
- `docs/authoring.md` "Re-record a transcript" (l. 2158-2180) gives only the
  OpenAI `--record` route; no section describes the Claude Code session route.
  `docs/authoring.md:2208-2210` (added by 01a7a19, F16, 2026-10-10): "Messages
  written by an author or an assistant, not produced by a model through a
  provider API, are authored examples: the page passes `authored=True` to
  `RunDisplay` and never calls them recorded."

**Do the statements conflict?**
- The `--record` sentences are worded as how "the replay fixture of this page"
  / "the fixtures of this page" are recorded, not only as an instruction to a
  learner. For all four of the older fixtures (SA5 `replay.json`, RR5 three)
  the project's own records say they were not made that way, so the sentence
  is inaccurate about the shipped fixtures while being a correct description
  of the code's re-record route (a statement about procedure vs. provenance;
  they conflict when read as provenance). The page's printed model label tells
  the truth about origin; the procedural sentence does not.
- For SA5's bounded fixture the page's own provenance sentence (l. 591-595)
  agrees with the F143 commit; only the general l. 532-533 sentence names the
  `--record` route.
- RR5 "one run of the loop": true of the replay (the recorded messages are
  passed through `run` with the allowlist and the step limit on every build).
  Whether the original session ran inside `run` (as for the bounded fixture)
  or produced messages that were assembled into a fixture afterwards is not
  recorded anywhere in the repository for the three RR5 fixtures, nor for SA5
  `replay.json` beyond "the harness computed the results".
- A further tension to put to the owner: the fixtures' self-description "not
  through a provider API" matches the literal criterion of the authored-example
  rule in `docs/authoring.md:2208-2210`, while plans 24 and 88 treat these as
  recorded runs (the model chose the tool calls). Plan 24 records a human
  acceptance; plan 88 records that none was given yet.

---

## (c) Drifted code selections

### The four named selections

| Lesson, call | Selects today (file lines) | Set by | Shifted by | Restoring selection (today's numbering) |
|---|---|---|---|---|
| SA3 `electromagnetism/10-simulators-and-instruments/index.qmd:165`, `excerpt(contract.Instrument, lines=(21, 37))` | `src/pbc/instruments/contract.py:338-354`: `def excite(` ... `raise InterlockOpen(` (open call; the `_call` of the adapter and the halt branch, 357-368, not shown). **Confirmed.** | b812666 (F142, 2026-11-20); then it showed `excite` whole to `raise Stopped(...)` | 84d1477 (F140, #607, 2026-11-23), then 802c4a9 (F145 part 1, #616, 2026-11-24, waveform check and signature) | `lines=(21, 51)` (338-368, `excite` whole; the same range SA9 already uses at `25-autonomous-physics-lab/index.qmd:253`) |
| SA3 `index.qmd:263`, `excerpt(recorded.RecordedBench, lines=(26, 49))` | `src/pbc/instruments/recorded.py:176-199`: lone `}` (end of `identity`) ... `return found`; the refusal `raise NotRecorded(... "a recorded run cannot make a new measurement")` (200-205) and every `_same` call (now in `_take`) are outside. **Confirmed.** | b812666; then it showed `capture` whole, with the `_same` comparisons and the refusal | 84d1477, 802c4a9, dadcbc7 (#633 step 1, #692, 2026-12-08: output-off branch, matching moved to `_take`) | `lines=(36, 55)` (`capture` whole, 186-205); to show what "`_same` compares" refers to, add `(66, 89)` (`_take`'s loop) or a second `excerpt(recorded._same)` (module function, l. 147-148) |
| SA9 `agents-llm/25-autonomous-physics-lab/index.qmd:283`, `excerpt(campaign.Campaign, lines=(25, 74))` | `src/pbc/products/physics_lab/campaign.py:403-452`: constructor assignments from `self.rails = rails` ... `elif step.protocol == TRANSIENT:` (block header, body cut; record and checkpoint not shown). **Confirmed.** | ee85ab5 (F145 part 2, #622, 2026-11-25); then it showed `execute` whole to `return record`, checkpoint included | dadcbc7 (#692, 2026-12-08), d99eb03 (#691, #694, 2026-12-08). 8433c37 (#698) did not move it. | `lines=[(45, 56), (65, 84), (86, 103)]`: the docstring and three guards, the protocol dispatch, `Record` and `_keep` with `save_checkpoint` (skips the v2 branches and the region marker lines 64, 85); or `(45, 103)` contiguous. A region would be more robust, as the reviewer says. |
| SA5 `agents-llm/01-an-agent-runs-an-experiment/index.qmd:460`, `excerpt(experiment.draw_agent_evidence, lines=(1, 15), docstring=False)` | `src/pbc/mechanics/experiments/agent_experiment.py:219-233`: ends on `):`, the condition of the `if`; its body `asked[...] = result.content["range_m"]` (234) is cut. **Confirmed.** | 3cef0c3 (F176 pilot, #535, 2026-11-15) | none: unchanged since written (4322d58 edited the file but not these lines). An original off-by-one, not drift. | `lines=(1, 16)` |

### Site-wide mechanical screen (a screen, not a judgement)

All `excerpt(..., lines=...)` calls in `site/lessons/**/index.qmd` were parsed
with `ast` (34 calls, 57 ranges, in 17 lessons; grep for single-line calls
finds 32, the other two are multi-line calls). For each range the object's
lines were resolved with the same `_location` the build uses, and the
selection was compared with what it selected at the commit that last set its
`lines=` (git blame), and, where it differs, followed commit by commit.

**Drifted: 5 calls, 11 ranges** (selection today differs from the one written):

| Lesson:line | Object, ranges | Today | Shifted by | Restoring |
|---|---|---|---|---|
| `electromagnetism/10-simulators-and-instruments:165` | `contract.Instrument (21, 37)` | ends inside `raise InterlockOpen(` | 84d1477, 802c4a9 | `(21, 51)` |
| `electromagnetism/10-simulators-and-instruments:263` | `recorded.RecordedBench (26, 49)` | starts on lone `}` | 84d1477, 802c4a9, dadcbc7 | `(36, 55)` (+ `_same`) |
| `agents-llm/25-autonomous-physics-lab:283` | `campaign.Campaign (25, 74)` | ends on `elif ...:` | dadcbc7, d99eb03 | see above |
| `materials/05-stress-strain-measurements:322` | `experiment.draw_elastic_regime`, 5 of 7 ranges: `(37, 38)` now `role(...)`/`model = ...` (missing `shown = model < 1000`); `(47, 48)` starts on lone `)` (missing `shifted`, `keep`); `(65, 69)` starts on `)`, ends on `set_ylabel` (missing `upto` and the residual); `(76, 78)` mid-call args; `(92, 92)` `label=...` instead of `return fig` | 0cdde75 (#540, figure status and credit rollout, 2026-11-15, after b361d89 set them) | `[(5, 8), (27, 28), (38, 39), (49, 50), (73, 77), (85, 87), (100, 100)]` |
| `waves/09-lycopodium-diffraction-lab:398` | `experiment.draw_scaling`, 3 of 4 ranges: `(37, 37)` now `role(line, ...)` (missing the dark-ring `axvline`); `(45, 46)` starts on a blank line (missing `ratios = ...`); `(72, 74)` legend/ticks/`axhline` (missing `ratios - predicted`) | 0cdde75 (#540, after 3cef0c3 set them) | `[(12, 31), (38, 38), (46, 47), (75, 77)]` |

(The materials and waves lessons are outside the two paths; their surrounding
sentences name exactly the lines that are now missing: "the offset line only
above zero stress", "the line that returns the figure"; "for its dark ring",
"the ratio of the two radii", "that ratio minus the prediction".)

So: **34 calls (57 ranges); 5 calls drifted (SA3 ×2, SA9, materials/05,
waves/09), 11 ranges** (SA3 1 + 1, SA9 1, materials 5, waves 3); plus 1
original off-by-one that never drifted (SA5).

**Screen candidates that are not drift** (unchanged since written; flagged
only by shape, for a human to judge; most are deliberate in the F176 style of
showing a call's data arguments and eliding the rest):
- `agents-llm/01:460` SA5 `draw_agent_evidence (1, 15)`: ends on an `if`
  header, body cut (original off-by-one; fix `(1, 16)`).
- `agents-llm/27-system-discovery-lab:319` `session.run_session (133, 134)`:
  ends on `for f in frozen:`; the next range `(154, 160)` starts inside that
  loop at `ledger.freeze(`. Written today (ef7b1ef); looks deliberate (the
  sentence: "the listing shows only the freeze and the evaluator's bench").
- `fluids/05:465` `draw_energy_budget (27, 29)`: ends inside `bottom.plot(`
  (deliberate argument selection).
- `mechanics/01:367` `halving (12, 12)`: one argument line inside a call
  (deliberate).
- `waves/09:398` `draw_scaling (12, 31)`: ends inside `ax_fold.plot(`, as
  written (deliberate).
- False positive of the screen: `mechanics/01:442` `(19, 19)` (a `#` inside a
  colour string).

Full per-range listing with first, last, and next line: `selections-screen.txt`;
per-range comparison with the commit that set it: `drift.json`.

---

## What could not be verified

- How the SA5 `replay.json` and the three RR5 fixtures' messages reached the
  harness in the Claude Code session (inside `pbc.agents.loop.run` with the
  allowlist and step limit at recording time, or assembled afterwards): the
  repository states only "the harness computed the results". No handoff note
  88 exists; the plan says no human acceptance was given for RR5's fixtures.
- Whether a human later accepted the RR5 fixtures (Issue #88 comments were not
  read; GitHub was not queried).
- The mechanism (exponent) of the adaptive error fall in SA6; only the
  observed rate is established.
- The SA9 page's executed values (`actual-f0`, `pilot-f0-error`) were not
  re-run; the check uses the dossier's numbers and the constants in the code.
- No page was rendered: what the published pages show was inferred from the
  source and the `excerpt` selection rules, not from screenshots.
