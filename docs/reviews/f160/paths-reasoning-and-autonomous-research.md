# F160 assessment: the method paths Reasoning (10 lessons) and Autonomous research (8 lessons), with the independent check

Read-only assessment of 2026-12-09 under the agreed rubric; site built from commit 094f0c1. No lesson was changed. Not yet triaged by the owner.
Contents: (1) the compact triage summary, (2) the independent check (scientific findings, provenance of the recordings, drifted code selections site-wide), (3) the four readers' full records.

## 1. Compact triage summary

**Scientific findings after the check** (8 checked: 4 confirmed errors, 2 unclear, 1 too wide, 1 unfounded).

| Lesson | Finding | Verdict | Correction touches |
|---|---|---|---|
| SA1 | "Lands after 1.58 m" with drag lies above the exact 1.557 m without drag: an explicit Euler step error of about 3 % (converged 1.53 m) | confirmed error | **code (one constant) and one executed value** |
| SA6 | "A factor of two per measurement"; the errors fall by three to four | confirmed error | prose |
| RR4 | Figure 1's caption and alt text describe a maximum at a smaller angle that the drawn figure does not show (it peaks at 45° on the drawn grid; 42.5° comes from a sweep that is not drawn) | confirmed error | caption, alt text (or the figure) |
| RR5 | "Energy grows by a factor of 9.1e+49" names the wrong quantity (it is a ratio of drifts; the energy grows about 400 times more) | confirmed error | prose |
| SA9 (capstone) | The arithmetic is right and no registered result is touched; the page never sets 45.0 against 47.0 kHz side by side | unclear | one clause of prose |
| RR4 | "The data show that the runs are slightly low": true at every window end, but the stated reason does not show it | unclear | prose |
| AI6 | "Read the terminal speed off the dotted line" is the model's own account | wording too wide | prose |
| SA7 | "None from 66 to 200" | **unfounded: the sentence is true** | none |

**Provenance of agent recordings (the owner's question).** The fixtures of SA5 (the older one) and RR5 say of themselves "run by Claude Code in a session, not through a provider API". The pages say the maintainer records "the fixtures of this page" with a command that exists for OpenAI only. Plan 24 records that the OpenAI account had no credit and that the owner accepted the Claude recording on 2026-10-08; plan 88 says no human had accepted the RR5 fixtures, and no handoff note exists. Since 2026-10-10 the authoring guide calls messages not produced through a provider API "authored examples … never recorded". How these recordings are to be named is the owner's decision; it affects SA5, RR5 and the generated "live run" boxes.

**Generated text that misstates its page (central):** the box "Replay this recorded agent run" stands on SA7, whose hunts are authored examples (also on MD8 and Lean 06); tool results shown as "question = 1, recorded = 1" without explanation.

**Drifted code selections, site-wide:** 34 selections by line numbers in 17 lessons; 5 show something other than when written (SA3 twice, SA9, MAT6, W7), one was one line short from the start (SA5). The restoring ranges are in the check. No existing check catches a drift.

**Plain errors confirmed on the page:** SA6 and SA5 show raw lesson identifiers instead of links; SA7's opening says "a run replayed" for authored examples; SA7 "the previous lesson" means SA5; wrong exercise numbers in displayed docstrings (SA2, SA7, RR5); SA2's verdict matrices and SA8's and RR1's main tables are cut off even at 1280 px; SA5's Figure 3 caption says "a little below forty-five degrees" where the figure and table say 40.5; RR5's alt text gives a scan to 800 that ends at 640; RR4's data credit is printed over the axis label.

**Order:** AI6 is "after the path and not part of it" by the curriculum and the introduction, but SA8 lists it as a prerequisite and calls it "the previous lesson".

**Strong pages, little to do:** SA1, SA4, RR1, RR2, RR3, RR6, RR7, RR8. Most work: SA2, SA5 (very long, 43 % code, first result at half the page), RR4 (an older lesson extended for the path).

---

## 2. The independent check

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

---

## 3. The readers' records

---

# F160 assessment: the method path "Reliable scientific agents and experiment automation" (reasoning), part 1 (SA1 to SA5)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**Which lessons, in which order.** `site/curriculum.yaml` gives the path
`reasoning` the slots SA1 to SA9 at positions 1 to 9 and, after them, the
optional extensions AI6 (position 10) and AI8 (position 11, planned); the
path introduction (`site/courses/reasoning/index.qmd`, rendered) says AI6
"sits after the path and is not part of it". The real reading order is
therefore SA1, SA2, SA3, SA4, SA5, SA6, SA7, SA8, SA9, then AI6 (the task's
list put AI6 between SA7 and SA8; the file does not). The first five,
assessed here, are the same in either order:

| Slot | Lesson | Directory |
|---|---|---|
| SA1 | From research question to experiment specification | `site/lessons/mechanics/21-experiment-specification/` |
| SA2 | Verifying scientific code | `site/lessons/mechanics/09-verifying-scientific-code/` |
| SA3 | Connecting simulators and instruments | `site/lessons/electromagnetism/10-simulators-and-instruments/` |
| SA4 | Measurement quality and multimodal observations | `site/lessons/electromagnetism/11-measurement-quality/` |
| SA5 | An agent runs an experiment | `site/lessons/agents-llm/01-an-agent-runs-an-experiment/` |

Neighbours read: the path introduction (rendered), SA6
(`electromagnetism/12-measurement-campaigns`, rendered opening) as the
successor of SA5, and the projectile, RLC and resonance lessons where a
lesson names what it takes from them.

**How the pages were read.** The published pages (built from commit
`094f0c1`) were fetched with curl and read as rendered text (executed
tables and printed outputs, claim labels, captions, generated header and
footer). Full-page screenshots were taken with Playwright (Chromium) at
1280 px and 375 px and read in clipped parts (figures, code-heavy parts,
printed outputs, the transcript display on the phone); every figure PNG was
read at full size. A probe measured page height, the height of all
listings and figures, display equations and tables that scroll sideways at
375 px, and, in addition to the pilot's probe, every `pre` block that
scrolls sideways at either width. Sources: each `index.qmd`, the excerpted
and linked functions in `src/pbc/agents/`, `src/pbc/verification/`,
`src/pbc/instruments/`, `src/pbc/electromagnetism/` and the three
experiment modules. One number was recomputed with the project's own
function (SA1, finding 7.1), read-only.

**Measured page balance** (desktop 1280 px; code = height of all `pre`
blocks, which includes printed outputs and the commands of "Run this
experiment"):

| Lesson | Page height desktop / phone | Code blocks / lines | Code share (desktop) | Figures | Figure share | Sideways at 375 px |
|---|---|---|---|---|---|---|
| SA1 | 16 751 / 24 384 px | 23 / 183 | 31 % | 2 | 3.7 % | 2 tables (353, 376 px in 318) |
| SA2 | 32 411 / 46 797 px | 48 / 430 | 36 % | 3 | 3.9 % | 3 tables (443 to 601 px), the energy-balance equation (317 in 284) |
| SA3 | 17 308 / 26 035 px | 17 / 146 | 24 % | 2 | 4.9 % | 3 tables (331 to 492 px) |
| SA4 | 21 231 / 31 651 px | 18 / 141 | 21 % | 5 | 7.4 % | 6 tables (353 to 486 px) |
| SA5 | 37 635 / 54 628 px | 35 / 544 | 43 % | 5 | 4.3 % | 4 tables (372 to 524 px) |

---

## Group and site findings

Recorded once; a lesson's record names only its own instance.

**G1 (site, known): Previous/Next follow the global learning path, not the
path being read.** SA1: Previous "Pendulum measurements lab", Next
"Generating and selecting research ideas" (RR1 of another path). SA2: "The
Kepler orbit" / "Automated analysis pipelines". SA3: "Microwave S-parameter
lab" / SA4. SA4: SA3 / SA6 (the only page whose pager matches the path).
SA5: "X-ray diffraction lab" / "A counterexample hunter" (SA7; SA6 is
skipped). Every in-text neighbour sentence was checked against the path
order: SA3 "The next lesson, on measurement quality" (SA4), SA4 "The last
lesson" (SA3) and "the bench of the last lesson" (SA3) are right; SA1 "the
agent of the later lesson" (SA5, four slots on) holds as "later"; SA2 "The
earlier lessons of this course built their integrators" means the
mechanics course named in the header and its prerequisites, not the path's
previous lesson (SA1), and holds as written. No wrong neighbour reference
was found.

**G2 (site, known): the header's "lesson N of M" counts every lesson whose
front matter names the course.** SA1, SA2, SA5: "Classical mechanics,
lesson 18 / 19 / 20 of 56" (SA5's file lives in `agents-llm/` and its front
matter says `course: mechanics`); SA3, SA4: "Electromagnetism, lesson 10 /
11 of 15". The slot row is right in all five ("SA3, number 3 of the 9
slots of the path").

**G3 (site, known):** on a phone the opening paragraph starts 2 035 to
2 202 px down (SA1 2 061, SA2 2 080, SA3 2 067, SA4 2 202, SA5 2 035).

**G4 (site, known):** wide tables scroll sideways at 375 px (counts in the
balance table); the worst instances are named per lesson.

**G5 (site, new as far as this group shows; class E, central): code
listings are a little wider than the desktop column.** At 1280 px nearly
every listing scrolls sideways (scroll width 795 to 986 px in a 791 px
box): a line of the 88-character width the source uses does not fit beside
the line-number gutter, so its last characters are cut (screenshot
`SA2-desk-07`: `a = remembered[0] if remembered else acceleration(state.t,
state.x, state.` with the rest hidden; `SA3-desk-04`, line 347). Action
(E, central): fit an 88-character line in the desktop code box (code font
size, box width, or gutter), in the shared template. Priority desirable.
Status confirmed (probe and screenshots).

**G6 (group pattern, named in 0b): table formatting on the page, and its
printing variant.** SA5 shows five experiment functions whole whose second
half is an `experiment.table` call with row tuples, formats and a caption
string that the rendered table repeats directly below; SA2 shows nine
small functions that only format printed output (`verdicts`,
`print_matrix`, `correct_steppers`, `verlet_findings`, `list_checks`,
`gallery`, `report`, `report_on_equal_weights`, `report_on_a_submission`).
SA1, SA3 and SA4 avoid the pattern with regions and exact selections
(`refusals`, `run`, `calibration`, `clipping`, `tracks`): the group already
has its own model of the fix. Recorded per lesson as SA2 5.1 and SA5 5.2.

**G7 (group, stock sentence): "The diagram is a sketch ... It answers the
question ...".** Five times in three lessons: SA1 ("The diagram is a sketch
and computes nothing. It answers the question the list raises"), SA3 ("...
It answers the question of the opening"), SA5 three times ("The diagram is
a sketch, not a measurement. It answers the question the paragraph above
raises", "... It answers the question the section raises", "The sketch
shows no result. It answers the question the task raises"). The content is
what the Diagram Design adapter asks for (the sentence after a diagram
says it is a sketch and which question it answers); the fixed wording is
the fault. Action (A): keep the content and say it in the words of each
diagram, letting the caption's status word "conceptual" carry "sketch"
where it already does. What stays: the questions each sentence names.
Priority optional. Status confirmed (repetition observed).

**G8 (group, positive): the evidence kind is stated at once.** SA1 ("every
run on this page is made by it and computed by the build"), SA3 ("Every
run on the page is made by the build ... No hardware is used"), SA4
("Every capture and every clip on this page is generated by the build from
a model"), SA5 ("The lesson shows a recorded run: the model's messages are
replayed ... every simulation the model asked for is run again by the
build"). SA2 states it at the head of its agent section, not in the
opening (SA2 1.1). Each claim label names its kind and scope ("a check of
the procedure against the model, no measurement").

**G9 (site, known):** SA5's Figure 3 predates the current figure style
(`figsize=(6.4, 3.6)`, hex colours); the other 16 figures of the group use
`figure_style` and the palette (two hex values remain in SA2's Figure 1,
SA2 5.2).

**Revisions.** None of the five has a revision among those that 0b point 10
counts, except SA5 (F176, the code-selection pilot). SA1 and SA2 were
written by F141 (#564, 2026-11-19; SA2 replaces the F46 lesson), SA3 and SA4
by F142 (#572), the bounded part of SA5 by F143 (#582): all after F116
(#562), so under the voice and teaching principles from the start, without
a revision under them. SA5 is also the archetype example of "AI agent or
evaluation" in `docs/authoring.md` and an audited lesson of
`docs/editorial-voice.md`.

---

## SA1, From research question to experiment specification (`site/lessons/mechanics/21-experiment-specification/`)

- **Slot:** SA1, path position 1 of 9; header "Classical mechanics, lesson 18 of 56" (G2).
- **Archetype:** method lesson on a simulation (the experiment as data, a check, a scripted route); no model or agent runs on the page.
- **Earlier revisions:** F141 (written after F116). None counted under 0b point 10.
- **Central question (reader's statement):** What has to be written down before an experiment runs so that its result can count against the hypothesis, and how is a refuted hypothesis told from an experiment that failed?
- **Answer (reader's statement):** Seven parts fixed as plain data before the first run (question, hypothesis with a prediction that has a margin, variables with roles and units, observable, permitted actions, success criteria, a stopping condition); a check that refuses a missing part or a unit that is not the action's; a route with no judgement that stops on its criteria or its budget; and a three-valued verdict. The same specification comes out supported with drag and refuted without, and no verdict with too small a budget.

### 1. Introduction

No finding. The opening starts from a question the reader holds (the
tennis ball) and turns it into the lesson's question in three short ones:
"Which angles may be tried? What counts as an answer? When is it over?".
The second paragraph gives the reason that is not about programs ("An idea
is tested only by a result that could have come out against it"), and the
third names the evidence kind in one sentence (G8).

### 2. Language

No finding. Plain, varied, and pointed: "Success and stopping are
different things, and keeping them apart is what makes an honest failure
possible."

### 3. Physical intuition

No finding. The plan "as it is usually said aloud" is run in the reader's
head until it breaks ("Is 'different angles' in degrees?"), and each gap
becomes a part; the 0.7 read as degrees and as radians makes the unit rule
concrete before the code.

### 4. Mathematics

No finding. The lesson has no derivation; the verdict logic (whole bracket
below, above, or containing the bound) is stated in words before its code.

### 5. Displayed code

No finding. Every block has a stated purpose: the specification is shown as
the data it is, `_stopping` and the unit lines of `_against_the_action` are
the two rules argued for above them, `execute` is shown whole with the
reason ("short enough to read whole, and its control flow is the point"),
and both drawing functions are behind "Figure source". Experiment functions
appear only as exact selections (`refusals` lines 4 to 11, the `execute`
region of `run`), which is the group's model for G6.

### 6. Figures

No finding. Figure 1 follows the Diagram Design guidance (three groups, one
accent on the route and verdict, the dotted prediction arrow that bypasses
the route) and answers "who reads which part?"; Figure 2 shows both
searches with their brackets on opposite sides of the bound and is read
after it ("The crowding near each maximum is the halving of the bracket").

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, observation)**
- **Weakness:** A number that a physics reader will stumble over (a range with drag longer than the exact range without it).
- **Evidence:** "A number without a unit is another experiment": "Read as degrees, the ball leaves almost along the ground and lands after 1.58 m." For 0.7 degrees at 25 m/s the exact range without drag is v² sin 2θ / g = 1.557 m, and a throw with drag must land shorter. Read-only recomputation with `projectile_range` (the function of `same_number_two_units`): 1.577 m at the step used (0.002 s), 1.541 m at 0.0005 s, 1.529 m at 0.00002 s; without drag at 0.002 s the same code gives 1.607 m. The 0.06 s flight takes about 31 explicit Euler steps, and the step error is about 3 %.
- **Action (E):** Separately scoped: compute the two readings of 0.7 at a step that is converged for a 0.06 s flight (the value changes to about 1.53 m), or state the step beside the number.
- **What stays:** The point of the paragraph, the radian reading (35.74 m), the rule that the check does not convert.
- **Priority:** optional. **Status:** unconfirmed (to check: the cell's step and the converged value; the paragraph's conclusion does not depend on it).

Otherwise the item works: a prediction moment before the run without drag
("Will the verdict be 'refuted', will it be 'undecided', or will the route
fail to meet its criteria?"), a check from outside the route (the scan in
eighths of a degree, 40.500 degrees, inside the bracket), and the limits
stated once with their scope ("'Supported' means the simulated ball
behaved as predicted").

### 8. Exercises

No finding. Three kinds: write a specification with a prediction before
any run; predict the check's report; read a run that ran out of budget. The
first solution keeps the honest point ("a prediction can come true for
another reason than the one its author had").

### 9. Connections

No finding. It names what it takes from the projectile lesson ("answered by
scanning the angle and looking at the curve") and what a later lesson
changes ("a language model takes the route's place on the same ball; the
specification is what stays"). Navigation: G1, G2.

### 10. The rendered page

No finding. 31 % code, 3.7 % figures; the order on screen is the order of
the argument. The 20-row run table is long on a phone but is the record the
next paragraph reads run by run; at 375 px it scrolls by 58 px (G4).

**Reading pleasure:** high. It reads like the opening chapter of a book on
experimental method, with a story (the plan said aloud, the radian trap,
the verdict that comes out against the hypothesis) carried by one ball;
nothing in it is there only for the machinery.

**Keep:** the plan said aloud and its gaps; "Why a stopping condition is
part of the science" and its third outcome; the margin of one resolution in
the prediction and the sentence that explains why it matters; the run
without drag as the test that the specification can fail; the closing
paragraph ("this specification can tell the two cases apart"); the
self-check on the colleague who wants to repeat a refuted experiment.

---

## SA2, Verifying scientific code (`site/lessons/mechanics/09-verifying-scientific-code/`)

- **Slot:** SA2, path position 2 of 9; header "Classical mechanics, lesson 19 of 56" (G2).
- **Archetype:** model or simulation (verification of code against independent references), with an AI agent section (a coding agent; evidence kind: a written example, condensed transcript, not verified).
- **Earlier revisions:** F46 (first version), F141 (rewritten as SA2). None counted under 0b point 10.
- **Central question:** How can someone who did not write a simulation find out whether it is right, and what may "right" mean?
- **Answer:** By tests whose references the code did not compute (clock, purity, limits, convergence order, bounded energy; for a new model also units and an energy balance), with tolerances fixed first; every deliberate fault is caught by a named test and the pattern says where it is; a report states what was not covered. Code from a coding agent gets the same checks, a sandbox, and a review rubric; passing tests is the smallest part of the record.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph, and the evidence kind of the agent part not stated at once.
- **Evidence:** Introduction, paragraphs 2 to 4: "This lesson runs five such tests on the steppers of the course, and then on six steppers that are wrong on purpose ..." and "The second half of the page takes the contract to where it is needed most ... then the same specification is handed to a coding agent, whose output is checked and reviewed in the same way." The page later shows that the build checks a stand-in, not the agent's code, and that the agent session is a condensed transcript marked "Not verified"; that is said only at "Code a coding agent wrote", 26 000 px down.
- **Action (A):** Replace the fourth paragraph's list by the stake (a model whose code is written by someone, or something, else) and one clause of evidence kind: the agent part shows one condensed session, not run by the build, and verifies a stand-in the build can run.
- **What stays:** The first paragraph ("A simulation that runs and prints a smooth curve has shown nothing"), the pointer to `docs/validation-contract.md`, the section on the coding agent as it is.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Transition that rests on a hidden passage (pointer without a reason on the page).
- **Evidence:** Opening of "From a model to tested code": "The second exercise below ends on a warning: the linear oscillator cannot show a fault that needs a force depending on the velocity or on the time." The warning is in the collapsed solution of exercise 2, 14 000 px further down; the same limit is already on the page, in assumption 2 ("a fault that only matters for a nonlinear or velocity-dependent force can pass every test here").
- **Action (A):** Recall assumption 2 as the reason, and keep the exercise at most as a pointer.
- **What stays:** The rest of the paragraph and the section.
- **Priority:** desirable. **Status:** unconfirmed.

### 3. Physical intuition

No finding. "A test of a simulation has three parts: a claim, a reference,
and a tolerance. The reference decides whether the test is worth
anything." Each fault is then explained in physical terms ("Verlet with a
stopped clock is exact in every physical test, because the oscillator does
not depend on time").

### 4. Mathematics

No finding. The one derivation the checks rest on is shown with its
reason ("The left side follows from multiplying the equation of motion by
v"), and the unit check is explained by the unit each parameter carries.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Printing and formatting code on the page (G6, printing variant).
- **Evidence:** Nine listings that only arrange output: `verdicts`, `print_matrix`, `correct_steppers`, `verlet_findings`, `list_checks`, `gallery`, `report`, `report_on_equal_weights`, `report_on_a_submission` (about 75 lines between the reader and the verdicts; screenshot `SA2-desk-04`: four listings before the first matrix).
- **Action (B):** Show the outputs and replace these listings by their Source links; where a line carries the method (`findings = verify(build, claim)`), name it in the sentence before the output.
- **What stays:** `observed_orders`, `fitted_order`, `Claim`, `Finding`, `check_convergence_order`, the three faulty steppers, `claimed_orders` (the test of the test), `driving_force`, `simulate_driven`, the `rescaled` selection, `energy_balance`, the two faulty simulations, the exercise listings: they are the method and are well chosen.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_verification_convergence` (30 lines, with the hex colours `"#00734f"` and `"#b34700"`) between the convergence table and Figure 1. Read first: it computes `oscillator_error` for each stepper, the same quantity as the convergence test; no transformation the conclusion depends on.
- **Action (B):** `source_link(experiment.draw_verification_convergence, figure=True)` under the figure.
- **What stays:** Figure 1, its caption and alt text.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** A convergence figure without reference slopes, and not interpreted after it.
- **Evidence:** Figure 1 (velocity Verlet, RK4 and two faulty steppers, log-log): no reference line, although the alt text reads the slopes ("lie on straight lines of slope 2 and 4") and Figure 3 of the same page draws them ("The dotted lines are reference slopes for comparison, not fits"); the next heading follows the caption directly. Two series use hex colours (5.2).
- **Action (D):** Redraw with labelled dotted reference slopes 1, 2 and 4 and palette colours, same values (before and after recorded); the one sentence after it can then say which series falls off its claimed slope.
- **What stays:** Series, caption conclusion, alt text facts.
- **Priority:** desirable. **Status:** unconfirmed.

Figures 2 and 3 work: two limits of the reference solution, each with its
closed form, and a convergence plot whose caption names the fault by its
slope.

### 7. Experiments and results

No finding. Predictions before results ("Decide, before you look, which of
the two faults becomes visible in the motion"), a test that is shown to be
able to fail ("A test that cannot fail"), the kinds kept apart (the build's
results; the session "an example, not a result" in a "Not verified" box,
with model, date and harness named), and "A fault that hides at a
convenient value" as the counterintuitive point met by evidence.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Wrong cross-reference in displayed code (exercise numbers in docstrings).
- **Evidence:** `report_on_equal_weights` (a worked example, "An evaluation of a piece of code against the contract") has the docstring "Exercise 1: the report on Runge-Kutta 4 with equal weights."; `margins`, the solution of exercise 1, says "Exercise 2: ..."; `one_acceleration`, the solution of exercise 2, says "Exercise 3: ..." (`verifying_scientific_code.py` l. 193, 199, 223).
- **Action (B):** Correct the three docstrings to the page's numbering (or show these listings without docstrings).
- **What stays:** The functions and their outputs.
- **Priority:** necessary. **Status:** confirmed (visible on the page).

The three exercises differ in kind (a tolerance, a fault of one's own, an
agent under the profile) and each tests a central idea.

### 9. Connections

No finding. It names what it takes and why: "all that is needed from that
lesson is that the motion has a closed form" (resonance), and the budget
of the sandbox is "the stopping condition of the lesson on experiment
specifications, for the same reason" (SA1). Navigation: G1, G2.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Printed results cut off on the desktop (broken rendering).
- **Evidence:** The verdict matrices of "The correct steppers pass" and "Six faulty steppers" are printed 1 275 px wide in a 793 px box: on a 1280 px screen only the columns clock and purity are visible (screenshots `SA2-desk-04`, `SA2-desk-07`); limits, convergence-order and bounded-energy, where five of the six faults show their FAIL, are off to the right, while the next paragraph interprets exactly those columns. The findings of velocity Verlet (1 706 px) and both reports (about 1 540 px) are cut the same way.
- **Action (B):** Record the two matrices as tables (`experiment.table`, steppers by checks), as the page already does for the driven oscillator ("The checks of the model on the reference solution and on four simulations"), and wrap or shorten the lines of the printed findings and reports.
- **What stays:** Every verdict, measured value and tolerance.
- **Priority:** necessary. **Status:** confirmed (probe and screenshots).

Balance: the longest page but one (32 411 px desktop, 46 797 px phone),
48 listings, 36 % code (items 5.1, 5.2 not counted again). Three tables
and the energy-balance equation scroll at 375 px (G4).

**Reading pleasure:** the fault gallery is the best reading of the group,
each fault a short case ("Verlet that remembers is exact when its steps
are taken one after another, which is how every simulation takes them"),
and "A fault that hides at a convenient value" is a small surprise. What
hurts is the page: printing code between every result, cut matrices, and
two lessons' worth of material on one page.

**Keep:** "What a test may compare with" and its "No test proves a method
right"; the six faults and their reading; "A test that cannot fail";
"A fault that hides at a convenient value"; the sandbox profile with each
rule's reason and its honest last paragraph ("It is not a security
boundary"); the recorded session's provenance line and "The passing tests
are the smallest part of the record".

---

## SA3, Connecting simulators and instruments (`site/lessons/electromagnetism/10-simulators-and-instruments/`)

- **Slot:** SA3, path position 3 of 9; header "Electromagnetism, lesson 10 of 15" (G2).
- **Archetype:** method lesson (an instrument interface checked on a simulation and a recording); an agent appears only as a possible caller, no model runs.
- **Earlier revisions:** F142 (written after F116). None counted under 0b point 10. Later features changed the source it shows (F145 waveforms, #633 output-off captures; see 5.1, 5.2).
- **Central question:** Where must the limits of an apparatus be enforced so that no caller, a script, a tool or an agent, can get past them, and how can one procedure run unchanged on a simulator, a recording, and a device?
- **Answer:** In one thin layer, the instrument, that every caller passes through and that validates each operation against the envelope before the driver; the adapters implement four calls and pass the same contract tests. On the page: the sweep lies on the closed form, the recording reproduces it and refuses a setting it does not hold, five out-of-envelope requests reach nothing, both adapters pass all ten tests; live hardware is not demonstrated.

### 1. Introduction

No finding. A bench handed to a program, and the two wishes that frame the
lesson ("The program should not care whether the samples come from a
model ... And the generator should not care who the program is: a careful
script, a tool written in a hurry, or an agent that was asked nicely to
stay below two volts"); the evidence kind follows in one paragraph (G8).

### 2. Language

No finding. "Interpolating would have been easy, and it would have been a
lie of a particular kind."

### 3. Physical intuition

No finding. "Watch the person at the bench and list what they do without
thinking about it": each habit becomes a part of the interface, and the
layer diagram answers "where can a limit be enforced so that no caller can
get past it?".

### 4. Mathematics

No finding. No derivation; the phasor ratio is stated in words, and the
assumption that makes it exact (a whole number of periods after the
transient) is in "Assumptions".

### 5. Displayed code

**Finding 5.1**
- **Weakness:** An exact selection that no longer shows what the sentence above it names; selection ends inside an expression.
- **Evidence:** "The instrument's side": "check the amplitude, check the frequency, check every interlock, and only then call the adapter, under the timeout. If a stop arrived while the adapter was switching on, the output goes off again." The selection of `Instrument` (`lines=(21, 37)`, file lines 338 to 354) now starts with the waveform check added later and ends on `raise InterlockOpen(`, an open call; the call of the adapter and the halt branch (lines 355 to 366) are not shown (screenshot `SA3-desk-04`).
- **Action (B):** Widen the selection to the end of `excite`, so that it ends on a whole statement and shows the call under the guard and the halt branch.
- **What stays:** The sentence, the "Full class on GitHub" link.
- **Priority:** necessary. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** An exact selection that no longer shows what the sentences around it name.
- **Evidence:** "The same procedure on a recording" asks "does the adapter interpolate between its two neighbours, answer with the nearest one, or refuse?", then shows `RecordedBench` `lines=(26, 49)`: it begins on a lone `}` (the end of `identity`), shows the output-off branch added for Issue #633 (with its comment), and ends at `return found`. The refusal the reader is asked to predict, `raise NotRecorded(... "a recorded run cannot make a new measurement")`, and `_same`, which the next sentence names ("`_same` compares two numbers to a relative part in a billion"), are outside it.
- **Action (B):** Select `capture` from its header to the `raise NotRecorded` for a setting, and add `_same` (three lines) as a second excerpt.
- **What stays:** The prediction question, the printed refusal, the paragraph after it.
- **Priority:** necessary. **Status:** confirmed.

The rest works: `Driver` as the four calls, the envelope region, `Limit`
whole (the guard the conclusion rests on), `measure_response` whole (the
procedure that does not know its adapter), `check_driver` and
`_off_means_off` in the solution. Optional: the second paragraph of the
`Driver` docstring (square waves, added for a later lesson) is noise at this
point; `excerpt(..., docstring=False)` with the first sentence kept in the
prose would do.

### 6. Figures

**Finding 6.1**
- **Weakness:** Legend over the data.
- **Evidence:** Figure 2, phase panel: the legend lies over the lower half of the curve; "simulated adapter" runs into the marker at 5.5 kHz, about −120 degrees.
- **Action (D):** Put the legend outside the axes (or in the empty upper right of the gain panel), same values.
- **What stays:** Series, markers (circles and crosses), caption, alt text.
- **Priority:** desirable. **Status:** confirmed (figure read at full size).

Figure 1 works as a diagram: one accent (the instrument), the dashed arrow
for the optional live adapter, and the sentence after it answers its
question.

### 7. Experiments and results

No finding. A check where the answer is known before the procedure is
trusted ("Before trusting a measurement procedure, check it where the
answer is known"), a prediction moment before the refusal, the record of
the replay marked "not a new experiment", and the limits stated with their
scope ("A recording replays; it does not reproduce").

### 8. Exercises

No finding. The forgetful adapter is the counterintuitive point of the
lesson (the stop check passes; only a look at the signal catches it), and
the second exercise tests the recorded/new-experiment distinction. They
differ in kind.

### 9. Connections

No finding in the text: it names what it takes from the RLC lesson (the
circuit and its closed form) and hands its assumption of ideal channels to
SA4 ("The next lesson, on measurement quality, removes this assumption one
step at a time"). Optional observation: SA1 is a listed prerequisite, but
the text never uses it; the envelope is the instrument-side form of SA1's
"permitted actions" and could say so in one clause (A, optional). Navigation:
G1, G2.

### 10. The rendered page

No finding. 24 % code, 4.9 % figures; order of the argument. At 375 px the
response table (492 px) and the run-record table (475 px) scroll (G4).

**Reading pleasure:** high. A concrete bench, a refusal that the reader is
asked to predict, and an exercise with a sting; the page reads as an
argument about where safety lives, not as an API tour.

**Keep:** "Six things a program needs from an instrument"; the layer diagram
and its question; the recorded adapter's refusal and "a lie of a
particular kind"; the paragraph "One procedure, two adapters, one envelope"
as the conclusion; the forgetful adapter; the self-check on what ten passed
tests do not show.

---

## SA4, Measurement quality and multimodal observations (`site/lessons/electromagnetism/11-measurement-quality/`)

- **Slot:** SA4, path position 4 of 9; header "Electromagnetism, lesson 11 of 15" (G2).
- **Archetype:** measured-data investigation in form (a record through a chain, quality, processing, fit, uncertainty), on simulated records; then reading pictures with typed interpretations. No model runs.
- **Earlier revisions:** F142. None counted under 0b point 10.
- **Central question:** When a number comes out of a measuring chain, or a reading out of a picture, which part of it is the circuit (or the needle) and which part is the measurement?
- **Answer:** Each defect (gain and offset, rails, quantisation, lost samples, sample rate, noise; for a camera the frame rate) leaves a trace a quality report flags, and each has a remedy that reads the circuit through it: a reference for the gain, a fit to the valid samples only, lost samples marked and left out, a longer record, a rate above twice the frequency. A statement read from a picture carries its certainty (read, inferred, uncertain) and is checked against the simulation.

### 1. Introduction

No finding. The question is asked in the reader's terms at the end of a
paragraph that walks the chain from probe tip to number; the first
observation (Figure 1, the clipped and gapped record) comes before
"Assumptions" with what is visible without any model ("Three defects are
visible without any analysis"), as the measured-lab rule asks.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence.
- **Evidence:** "The quality of the first capture": "The order of the remedies follows the chain backwards: first the calibration, which says what a number means, then the defects of the record." The chain applies gain and offset first ("A gain and an offset, then rails ..., then a converter ..., then lost samples"), so calibration first is the chain's own order, and the remedies that follow (sample rate, noise, clipping, lost samples) follow neither order.
- **Action (A):** Give the reason without "backwards": calibration first, because it says what a number means; then the defects of the record.
- **What stays:** The order of the sections.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise plain and memorable: "Lost samples are not zeros", "Zeros are
data".

### 3. Physical intuition

No finding. Each step of the chain is given its trace and its remedy in
words before any code; "a camera is a sampling instrument, and a smooth
motion in a clip is not evidence that the motion is smooth" ties the two
halves together.

### 4. Mathematics

No finding. The non-trivial step, σ√(2/N), is shown in one sentence with
its reason ("the squared weights average one half"); the compass formula
is given with its condition (small swings), which the frame-rate table
later shows at work.

### 5. Displayed code

No finding. `fit_sine` is shown whole because it is the method (mask,
one solve, errors from the residuals), `valid_samples` and the `flags` /
`usable` selection of `Quality` are the guards, `alias` is the formula, and
`Interpretation` is the schema of the second half; experiment functions
appear only as regions, and the five drawing functions, read first, compute
nothing the conclusions rest on and are behind "Figure source".

### 6. Figures

**Finding 6.1**
- **Weakness:** Caption less precise than its figure and alt text.
- **Evidence:** Figure 1 caption: "every recorded sample lies a little below and above the ideal one: gain and offset." The alt text says it better ("a slightly smaller, slightly raised copy of it").
- **Action (B):** "the recorded swing is a little smaller and a little raised: a gain below one and a positive offset."
- **What stays:** The conclusion of the caption, the figure, the alt text.
- **Priority:** optional. **Status:** unconfirmed.

Optional, not a separate finding: in Figure 2 the label "slope -0.5" sits on
its dotted line (Diagram Design: labels beside their line). Figures 3 and 4
work: the frames and the tracked angles make the alias visible, and the
widget is offered only after a static figure with "Without scripts the
frames above and the tables below give the same information".

### 7. Experiments and results

No finding. Two deliberate moments with checkable answers ("if the record
is made 32 times longer, by how much should the scatter shrink?"; "What
field does that imply ... Should the number be trusted?"), each claim
labelled with its kind and scope, and the contradicted "inferred" reading
of exercise 1 as the counterintuitive point (the capacitor voltage does not
peak at the natural frequency).

### 8. Exercises

No finding. Exercise 1 is the lesson's best moment (typing readings of a
diagram, then checking them; one inference is contradicted, one uncertain
reading is confirmed and keeps its status); exercise 2 is a short
application of the frame-rate rule.

### 9. Connections

No finding. "The last lesson measured the resonance of the RLC circuit
through an instrument whose channels were ideal" names exactly the
assumption of SA3 that this lesson removes; the two outward links are
marked "neither is needed here". Navigation: G1 (this pager is right), G2.

### 10. The rendered page

No finding. The best balance of the group: 21 % code, 7.4 % figures. At
375 px six tables scroll (G4); in the frame-rate table (486 px) the column
"field read", the result, is off-screen.

**Reading pleasure:** the most book-like page of the five: a picture of a
broken record first, then each defect as a short story with its remedy,
then the same story with a camera.

**Keep:** Figure 1 before "Assumptions" with the sentence after it; "Lost
samples are not zeros"; "A precise number with the wrong gain is still
the wrong number"; the alias paragraph that says when a fit is still right;
the three kinds of statement and the `Interpretation` schema; the
frame-rate table with the small-swing remark; the closing paragraph
("Return to the opening question"); exercise 1.

---

## SA5, An agent runs an experiment (`site/lessons/agents-llm/01-an-agent-runs-an-experiment/`)

- **Slot:** SA5, path position 5 of 9; header "Classical mechanics, lesson 20 of 56" (G2).
- **Archetype:** AI agent or evaluation (the archetype example of `docs/authoring.md`). Evidence kinds: two recorded runs replayed (model messages recorded, every tool result recomputed), an independent scan, a scripted route.
- **Earlier revisions:** F07, F31, F34, F117, F143 (the bounded part), F176 (code-selection pilot, counted). Audited in `docs/editorial-voice.md`.
- **Central question:** Can the choices of an experiment be handed to a language model, and how do you tell what it did from what it says it did?
- **Answer:** Only inside a harness that lets it name allowlisted tools with bounded arguments, under a step limit and, in the bounded part, a written protocol and a budget; every tool result of the recording is recomputed by the build, so the numbers are the code's, but the reasoning is not checked; the conclusion is tested against an independent scan (40.5 degrees, inside the agent's 40 to 41), the protocol is checked from the runs, and a script that follows the same protocol needs one run fewer, so here the agent adds nothing.

### 1. Introduction

No finding on the opening itself: the tennis ball and the hand-over of the
scan to a model, then what the model is not given, then the evidence kind
at once ("the model's messages are replayed from a file in the repository,
but every simulation the model asked for is run again by the build"). The
fourth paragraph announces the bounded part with its stake ("Whether the
agent followed the protocol is computed from its runs, never read from its
words"). What the opening lacks for a reader of the path is item 9.1.

### 2. Language

No finding. Precise and often memorable ("it has the authority of the
evidence behind it and no more"; "it bounds what the agent did, not what
it says it did"). The three "sketch" sentences: G7.

### 3. Physical intuition

No finding (for an agent lesson, the picture is of the harness): "three
parts and a loop", the trust boundary drawn in Figure 1, and "What makes
this safe to teach is what the model is not given".

### 4. Mathematics

No finding. No derivation; the bound on the time step is argued from
explicit Euler's first order, which exercise 1 measures.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Code far from the result it serves (order).
- **Evidence:** The subsection "The bounded agent: a failure, a budget, a protocol check" (`failing`, `tools`, `check_protocol` 82 lines, `scripted_route` 45 lines; about 4 700 px on the desktop) stands in "Code", before the first worked example, and about 14 000 px before "A bounded agent" where the protocol is first stated. The reader meets the protocol check before the protocol. The first result of the page appears at 19 097 px of 37 635 (26 000 of 54 628 on a phone).
- **Action (C):** Move that subsection into "A bounded agent", after "The protocol" and before "The bounded run, replayed" (executed-output diff recorded).
- **What stays:** Every listing and its sentence; the order of the first part.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Table formatting on the page (G6).
- **Evidence:** `misbehaving_calls` (38 lines; its caption string is repeated by the rendered table directly below), `agent_conclusion` (46 lines, 17 of them the table), `step_bounds`, `new_tool`, `small_budget` (exercise solutions, each mostly an `experiment.table` call).
- **Action (B):** Exact selections of the lines that compute: the six attempts and the `dispatch` loop of `misbehaving_calls`; in `agent_conclusion` the smallest step, the best two angles and the independent scan (up to `range_at_45`), which is the check the conclusion rests on and must stay visible; the calls in the three solutions. The table parts go behind the "Full function" link.
- **What stays:** `ModelClient`, `Tool` (its schema is the concept), `Allowlist`, `run`, `replay`, `failing`, `check_protocol`, `scripted_route`, `rough_ball`: the harness and the checks.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.3**
- **Weakness:** Selection ends inside a statement.
- **Evidence:** `draw_agent_evidence`, `lines=(1, 15)`: the selection ends on `):`, the end of the condition of an `if`, and its body, `asked[call.arguments["angle"]] = result.content["range_m"]` (which keeps one range per angle, the later step overwriting the earlier), is in the hidden lines 234 to 248. The sentence above calls these "the part of its drawing that decides what is plotted".
- **Action (B):** `lines=(1, 16)`, so that the selection ends on the assignment.
- **What stays:** The sentence before it and the rest behind the Source link.
- **Priority:** necessary. **Status:** confirmed.

### 6. Figures

**Finding 6.1**
- **Weakness:** Caption that contradicts its figure and the table below (scope of a result in a caption).
- **Evidence:** Figure 3, caption: "the best angle is a little below forty-five degrees"; alt text: "reaches a flat maximum a little below forty-five degrees". The plotted curve peaks between 40 and 41 degrees, the table below gives "best angle of the scan 40.5", and the shift below 45 degrees is the effect the lesson's opening is about. The figure is also in the older form (G9).
- **Action (B):** Caption and alt text: the best angle lies near 40.5 degrees, well below forty-five, on a curve that is flat near its maximum.
- **What stays:** The figure's data, the second half of the caption ("the curve is flat near its maximum, so nearby angles give almost the same range"), the sentence after it.
- **Priority:** necessary. **Status:** confirmed (caption, figure and table on the same page).

**Finding 6.2**
- **Weakness:** A diagram that repeats the table above it (Diagram Design, principle 1).
- **Evidence:** Figure 4 redraws the five protocol steps that the table directly above lists line by line; the new idea is the budget row with the failing third run, and its label "fails" touches the line "every run, failed or not, uses one unit".
- **Action (D):** Reduce the diagram to the budget row (ten units, the third marked, "every run, failed or not, uses one unit"), or drop it and keep the table.
- **What stays:** The protocol table and the sentence after the figure.
- **Priority:** optional. **Status:** unconfirmed.

Figures 1, 2 and 5 work: the trust boundary, what the replay keeps and what
it recomputes, and the two routes through one budget.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Stated provenance does not match the page (the provenance of an AI lesson).
- **Evidence:** "Run the agent yourself": "The maintainer records the replay fixture of this page from a live run with the same command and `--record`" (an OpenAI client, `uv run --extra openai python -m pbc.agents.projectile_lab`), and after the rough ball: "The maintainer then runs the agent live, looks at the new run, and commits the new recording". The recordings on the page say otherwise: "recorded from claude-sonnet-5-5 (run by Claude Code in a session, not through a provider API) on 2026-10-08" and "claude-opus-5-5 in a Claude Code session".
- **Action (A):** Say how the two fixtures were in fact recorded (a Claude Code session that sent each message through the lesson's loop), and give the `--record` command as one way to record a new one.
- **What stays:** The provenance lines of both recordings, the command, the replay check.
- **Priority:** necessary. **Status:** confirmed (both statements on the page; whether the fixtures can also be produced by the command is for the owner to check).

**Finding 7.2**
- **Weakness:** What the model was told is not shown (evidence the reader is asked to rely on).
- **Evidence:** The first run's system prompt and task never appear on the page, while the page argues from them: "Its task asked it to use 'as few simulation runs as you can'" ("The protocol"), and the solution of exercise 1: "which is why the system prompt tells the model to check convergence". The bounded task is shown, as a table.
- **Action (B):** Show `SYSTEM` and the first `TASK` (constants of `pbc.agents.projectile_lab`) as an excerpt before "A recorded run, replayed".
- **What stays:** The recorded messages and every recomputed result.
- **Priority:** desirable. **Status:** unconfirmed.

Otherwise the item works well: a prediction moment before the bounded run
with its answer ("To answer the prediction: the script below needs 5
runs"), the conclusion tested against a scan the model did not control,
the honest comparison ("It does not show that the agent adds anything:
here it costs messages and a run more"), and limits stated once with their
scope.

### 8. Exercises

No finding. Four kinds: the cost and accuracy ends of a bound; a new tool
and its inherited bounds; a budget too small (no answer is the right
answer); words against runs (exercise 4, the lesson's central idea).

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (what the earlier lesson established is used without being named).
- **Evidence:** On the path SA1 has already written this question as a specification, with the tool `range_with_drag` and its bounds, a budget, a stopping condition and a scripted route (bracket 40.31 to 40.94 degrees), and it promises: "In the lesson An agent runs an experiment a language model takes the route's place on the same ball; the specification is what stays." SA5 poses the question afresh ("The projectile lesson answered by scanning the angle"), and its bounded part introduces "a budget of runs", "a stopping rule" and "a scripted route" as new, without naming SA1. The AI-agent archetype asks for "what this lesson adds beyond the earlier agent protocols".
- **Action (A):** One or two sentences in the opening (or at "The protocol") naming what is taken from SA1 (the question, the tool with its bounds, the budget and stopping rule, the scripted route) and what this lesson adds (a model choosing the steps, the replay, a protocol checked from the runs).
- **What stays:** The opening question and everything else of the opening.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 9.2**
- **Weakness:** Wrong cross-reference (raw identifiers in place of lesson references).
- **Evidence:** "The lesson on measurement campaigns (`measurement-campaigns`) uses the same idea" and "in the lesson on an experimental design agent (`experimental-design-agent`)" render as code identifiers, not as links to SA6 and to the lesson they name (`index.qmd` l. 672, 681).
- **Action (A):** Refer by `{slot:...}` (or the site's lesson reference), so that the title renders as a link.
- **What stays:** Both sentences.
- **Priority:** necessary. **Status:** confirmed.

Navigation: G1 (Next skips SA6), G2.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A printed message cut off at both widths.
- **Evidence:** The output of `rough_ball` is one line of 2 317 px in a 793 px box; the recomputed value ("is 35.14527765986668 now") and the tolerance, the point of the example, are off-screen.
- **Action (B):** Wrap the printed message (or print the two values on lines of their own).
- **What stays:** The message's content.
- **Priority:** optional. **Status:** confirmed (probe).

Balance: the longest page of the group (37 635 px desktop, 54 628 px phone),
43 % code, first result at half the page (5.1, 5.2; not counted again).
"Keys" and "Switching provider" are procedural but short and belong to the
safety argument.

**Reading pleasure:** the ideas are among the best of the path (the honest
replay, the three things a claim can be tested for, the script that does
as well as the agent), but for long stretches the page reads as
documentation of a harness: about 11 000 px of listings before the first
result. Bringing the second part's code to its section would let the story
of two runs carry the page.

**Keep:** "What makes this safe to teach is what the model is not given";
"What the agent may and may not do" with each bound's reason; "What an
agent's claim is, and how it is tested" (three tests, three kinds of
evidence); the rough ball that breaks the replay; the provenance line on
each recording; "The protocol, checked from the runs" and its note that
not repeating the failed run was recovery too; "What does the comparison
show?"; exercise 4.

---

## Triage table (SA1 to SA5)

| Lesson | Finding | Class | Priority | Status | Scientific |
|---|---|---|---|---|---|
| Group | G5 code listings wider than the desktop code box (ends of 88-character lines cut) | E (central) | desirable | confirmed | |
| Group | G6 table formatting / printing code on the page (SA2, SA5; SA1, SA3, SA4 show the fix) | B | desirable | unconfirmed | |
| Group | G7 stock sentence "The diagram is a sketch ... It answers the question" (5 times) | A | optional | confirmed | |
| Group | G1 to G4, G9 known site findings (pager, header count, phone opening, wide tables, older figure) | E (central) | as recorded | confirmed | |
| SA1 | 7.1 0.7 degrees with drag "lands after 1.58 m", above the exact 1.557 m without drag (Euler step) | E | optional | unconfirmed | yes: check the cell's step and the converged value |
| SA2 | 10.1 verdict matrices, findings and reports cut on the desktop (only clock and purity visible) | B | necessary | confirmed | |
| SA2 | 8.1 exercise numbers wrong in three displayed docstrings | B | necessary | confirmed | |
| SA2 | 5.1 nine printing listings; 5.2 drawing listing with hex colours | B | desirable | unconfirmed | |
| SA2 | 1.1 roadmap paragraph; agent evidence kind not in the opening | A | desirable | unconfirmed | |
| SA3 | 5.1 `Instrument.excite` selection drifted, ends on `raise InterlockOpen(` | B | necessary | confirmed | |
| SA3 | 5.2 `RecordedBench` selection drifted, the refusal and `_same` not shown | B | necessary | confirmed | |
| SA3 | 6.1 Figure 2 legend over the phase curve | D | desirable | confirmed | |
| SA4 | 2.1 "follows the chain backwards" contradicts the chain's order | A | desirable | unconfirmed | |
| SA4 | 6.1 Figure 1 caption wording (gain and offset) | B | optional | unconfirmed | |
| SA5 | 7.1 recording procedure stated (`--record`, OpenAI) contradicts the recordings' provenance (Claude Code sessions) | A | necessary | confirmed | provenance: owner to confirm how the fixtures were made |
| SA5 | 6.1 Figure 3 caption "a little below forty-five degrees" against 40.5 degrees | B | necessary | confirmed | |
| SA5 | 5.3 `draw_agent_evidence` selection ends on an `if` header | B | necessary | confirmed | |
| SA5 | 9.2 raw identifiers `measurement-campaigns`, `experimental-design-agent` instead of links | A | necessary | confirmed | |
| SA5 | 5.1 bounded-agent code 14 000 px before its section; 5.2 table formatting; 7.2 system prompt and task not shown; 9.1 no hand-off from SA1 | C, B, B, A | desirable | unconfirmed | |

Recurring patterns: exact selections that drifted when later features
changed the source (SA3 twice, after F145 and #633; SA5 5.3 is an original
off-by-one), which the build's selection check did not catch; printed
output and listings wider than the desktop column; and the path's lessons
written in a different order from the one they are read in (SA5 first, SA1
later), so SA5 does not yet acknowledge SA1.

---

# F160 assessment: method path "Reliable scientific agents and experiment automation" (reasoning), part 2

Draft records, 2026-12-09, against the rubric of 2026-12-09 (sections 0 and
0b govern). Read-only: nothing in the repository was changed.

**Which five lessons, and the order found.** `site/curriculum.yaml` gives the
path `reasoning` ("Reliable scientific agents and experiment automation")
nine core slots by `position` (SA1 to SA9, the capstone last) and then its
extensions: AI6 at position 10 and AI8 at position 11, both `extension:
true` (AI8 is planned, no lesson). The path introduction says the same:
"The optional extension Reading physics from pictures, which sits after the
path and is not part of it". So the last five of the ten slots, in path
order, are:

| Path position | Slot | Lesson | Directory |
|---|---|---|---|
| 6 | SA6 | Running adaptive and resumable measurement campaigns | `site/lessons/electromagnetism/12-measurement-campaigns/` |
| 7 | SA7 | A counterexample hunter | `site/lessons/agents-llm/02-a-counterexample-hunter/` |
| 8 | SA8 | A prediction and its explanation | `site/lessons/agents-llm/17-interpretable-physics-explanations/` |
| 9 | SA9 | Capstone: the Autonomous Physics Lab (product capstone) | `site/lessons/agents-llm/25-autonomous-physics-lab/` |
| 10 (extension) | AI6 | Reading physics from pictures | `site/lessons/agents-llm/16-multimodal-physics-reasoning/` |

The brief listed AI6 between SA7 and SA8; that is the order of the global
learning path (the pager: SA7's Next is not AI6, but AI6's Next is SA8 and
SA8's Previous is AI6), and SA8 names AI6 as a prerequisite. The curriculum
puts AI6 after SA9. The records follow the curriculum order; the conflict
is group finding G1.

**How the pages were read.** The published pages (built from commit
`094f0c1`, as their "Run this experiment" boxes state) were fetched with
curl and read as rendered text (executed tables, claim labels, captions,
data cards, generated header and footer). Full-page screenshots were taken
with Playwright (Chromium) at 1280 px and 375 px, and clipped parts were
viewed (SA6 figure 3 and the interruption, SA7 the closed form on a phone,
SA8 the first results table on the desktop, SA9 the `Campaign` selection,
AI6 the pictures and the data card). A probe measured the page height, the
height of code listings and figures, and every display equation or table
wider than its column. Sources read: the five `index.qmd`, the excerpted
functions where a finding needed it (`src/pbc/agents/multimodal_questions.py`,
`src/pbc/products/physics_lab/campaign.py` and its history), the path
introduction (rendered, generated from `site/introductions/`), SA5 (the
path predecessor of SA6, rendered) and the plans 575 and 614 (Skills
lines).

**Measured page balance** (code = height of all listings; figures = height
of all images):

| Lesson | Height 1280 px | Height 375 px | Code blocks / lines | Code share (1280) | Figures | Figure share (1280) | Sideways at 375 px |
|---|---|---|---|---|---|---|---|
| SA6 | 18 743 | 28 110 | 14 / 164 | 23 % | 3 | 5.3 % | 5 result tables (384 to 580 px in 318) |
| SA7 | 27 050 | 40 770 | 40 / 347 | 38 % | 2 | 3.4 % | the closed form (350 in 318, `\qquad`); 2 tables (700, 706) |
| SA8 | 16 042 | 25 171 | 14 / 107 | 25 % | 2 | 4.1 % | 4 tables (456 to 1 001 px); the first one also at 1280 px (1 001 in 793) |
| SA9 | 36 564 | 55 322 | 28 / 199 | 15 % | 5 | 7.6 % | 10 tables (388 to 731 px) |
| AI6 | 18 908 | 27 454 | 19 / 106 | 22 % | 5 | 10.8 % | 3 tables (552 to 841 px); the score table also at 1280 px (841 in 793) |

---

## Group and site findings

Known site findings, seen again (one line each):

- **S1, pager follows the global learning path, not the path.** SA6:
  Previous "Measurement quality and multimodal observations" (SA4, the
  path has SA5 between), Next "Advection and diffusion" (fluids). SA7:
  Previous SA5 (the path has SA6 between), Next "Three reviewers for one
  piece of code". SA8: Previous AI6, Next "Scientific discovery under
  measurement noise". SA9: Previous "Failure analysis, reviewer evaluation,
  and regressions" (AE6, another path), Next "Capstone: the Scientific
  Research Workspace". AI6: Previous "Unknown physical worlds" (D5), Next
  SA8. Sentences that say "the previous lesson" are checked per lesson
  (SA7 2.1, SA8 9.1).
- **S2, header counts the course, not the path.** "Electromagnetism, lesson
  12 of 15" (SA6), "lesson 13 of 15" (SA9); "Classical mechanics, lesson 21
  of 56" (SA7), 22 (SA8), 23 (AI6), beside the correct slot row ("SA7,
  number 7 of the 9 slots of the path").
- **S3, opening far down on a phone**: at 375 px the metadata, glossary
  definitions, connections and completion boxes come first; the first
  heading after the opening ("Assumptions") is at 3 104 px (SA7) and
  3 656 px (SA6) (probe; the opening's own start was not measured).
- **S4, wide tables scroll sideways at 375 px**: every lesson (table above).

New group findings:

**G1. An optional extension that a core lesson needs (necessary, confirmed).**
- **Weakness:** Sequence not connected (a prerequisite placed after the
  lesson that uses it).
- **Evidence:** The path introduction: AI6 "sits after the path and is not
  part of it"; `curriculum.yaml` puts it at position 10, after the capstone.
  Yet SA8's front matter has `prerequisites: lessons:
  [multimodal-physics-reasoning, ...]` (rendered "Prerequisites: Reading
  physics from pictures"), SA8 shows "picture B of the previous lesson"
  (l. 118) and its Limits say "As in the previous lesson" (l. 331), both
  meaning AI6. The global pager agrees with SA8 (AI6 before SA8), the
  curriculum and the introduction do not.
- **Action (E, with an A part):** A curriculum decision: either AI6 becomes
  a core step before SA8, or SA8 stops depending on it. In the second case,
  class A in SA8: name the picture's own source ("picture B of the
  Reading-physics-from-pictures lesson, drawn by Newton's laws", or simply
  "the velocity plot of Newton's laws") and say the provenance remark
  without "as in the previous lesson"; the prerequisite list follows the
  decision.
- **What stays:** Both lessons' content; the picture; the curriculum
  positions until the owner decides.

**G2. The generated "Replay this recorded agent run" box on a page of authored examples (necessary, confirmed; central).**
- **Weakness:** Stated kind does not match the page (generated text).
- **Evidence:** SA7, "Replay this experiment": "Replay this recorded agent
  run on your own computer" and "The experiment replays the recorded run of
  the agent". The same page labels both hunts "Authored example, not a
  recorded model run" and its Limits say "The examples are not recorded
  runs." (SA8 and AI6 show real recordings, so the box is right there.)
- **Action (E, central):** In the generator of the reproduce box, take the
  wording from the fixture's kind (authored example or recorded run), as
  the step labels already do.
- **What stays:** The commands; the lesson's own provenance labels.

**G3. Two live-run boxes on one page (desirable, confirmed).**
- **Weakness:** Repetition, with commands that differ.
- **Evidence:** SA7 "Run the agent yourself" (`uv sync --extra openai`, two
  runs with `--claim false` and `--claim open`) and, at the end, the
  generated "Optional: the live run" (`uv sync --locked --no-dev --extra
  openai`, no `--claim`). SA8 and AI6: "Run it yourself" and again
  "Optional: the live run", the first with a `cd` into the lesson
  directory, the second without.
- **Action (B):** Keep one: the generated box at the end, with the
  lesson-specific arguments if it needs them (central for its wording),
  and cut the lesson's own box, or the reverse; one set of commands.
- **What stays:** The "not verified" marking; the cost and key warnings.

**G4. The evidence kind of an agent lesson stated late (desirable; instances in SA7 1.1, SA8 1.1, AI6 1.1).**
The rubric asks for the kind (authored example, recorded run, tool replay)
near the opening. SA6 and SA9 do it in a labelled paragraph ("What kind of
evidence this page shows.") right after the opening; SA7, SA8 and AI6 give
it only at their first worked example (the "Recorded run." or "Authored
example" label). The fix is per lesson, class A: one clause in the second
paragraph, as SA9 has it.

**G5. Tool results shown as "question = 1, recorded = 1" (desirable, confirmed; central).**
- **Weakness:** Cryptic output.
- **Evidence:** SA8 "The recorded run" and AI6 both runs: after every call,
  "recomputed by this build: question = 1, recorded = 1" (eleven times per
  run in AI6). The reader is not told that this is the tool's
  acknowledgement and carries no score.
- **Action (B, central in the agent display):** Show a recording tool's
  result as one phrase ("recorded"), or say once, before the first step,
  what the result of `answer` and `explain` is.
- **What stays:** The replay of every call.

**G6. Data cards in full in the middle of the argument (desirable, confirmed; central for the card, C for its place).**
- **Weakness:** Block that dominates the page / interrupts a sequence.
- **Evidence:** AI6 puts the GW150914 card, with its whole GWOSC
  acknowledgement (screenshot `AI6-desk-03`), between picture C and picture
  D of the four-picture list. SA9 has two cards (F140 pilot, F145 bench
  sessions), each about 1 500 px on the desktop, inside "Experiment". The
  card text also carries project jargon and one contradiction: "this spike
  did not verify it" (GW150914 calibration), and the artifact row
  "whitened, band-passed strain ... Figure status: calibrated ... it is
  labelled processed there".
- **Action (E, central):** Render the acknowledgement and the artifact
  table of a card collapsed by default; in AI6 (C) place the card after
  picture D. The card's wording ("spike", the status row) is the dataset
  card's, class E.
- **What stays:** Attribution, licence, calibration, uncertainty, and the
  "No-LLM path" statement visible.

**G7 (optional). Internal feature and issue numbers in displayed code and prose.**
SA6 `measure_point` docstring "by F138's procedure"; SA9 `excite` comment
"As before F145", `Campaign` "(Issue #633)", the module comment "F140's
pilot", and the page's "the dataset F140 physical pilot" / "F145 bench
sessions". A learner cannot decode them. Class B where a selection can drop
the comment, otherwise noted for the source.

---

## SA6, Running adaptive and resumable measurement campaigns (`site/lessons/electromagnetism/12-measurement-campaigns/`)

- **Slot:** SA6, path position 6 of 9; file in the electromagnetism strand
  (header "Electromagnetism, lesson 12 of 15", S2).
- **Archetype:** model or simulation, with agent control (a classical
  adaptive rule as the baseline for agents); no model is involved.
- **Earlier revisions under the principles:** none of the listed features.
  Written by F143 (Issue #580, 2026-11-21), after ADR 023; its plan selects
  the teaching skill.
- **Central question:** What must a program do so that a measurement
  session that adapts, repeats, and gets interrupted stays a measurement
  one can trust?
- **Answer:** Every suggested point names the measurements it follows from
  and is refused if they do not exist; a checkpoint is written only after a
  complete measurement, the output is switched off on every exit, an
  interrupted segment is recorded as inconclusive, and a resume passes five
  checks (recorded, unchanged, protocol, bench, unfinished). Bisection then
  finds f0 about 233 times more accurately than a fixed sweep of 15 points,
  and a resumed campaign agrees with an uninterrupted one within its
  standard error without being a replay.

### 1. Introduction

No finding. The first paragraph puts the reader at a real bench ("at some
point somebody needs the bench, or the program crashes, and the session
stops halfway") and names the question; the second says what is not in
question (the protocol); "What kind of evidence this page shows" states at
once that everything is simulated by the build and what the truth is.

### 2. Language

No finding. Plain, varied, and precise ("A resume is not a replay."; "It is
not deleted, and it is not dressed up as a result.").

### 3. Physical intuition

No finding. "A campaign, step by step" turns the protocol into one picture
before any code: "the whole job of a campaign is to put two points as close
together as it can on either side of -90°, and to know how well it knows
their phases."

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC)**
- **Weakness:** Interpretation sentence that the table beside it does not
  show.
- **Evidence:** After the comparison table (l. 267): "The adaptive error
  then falls by about a factor of two per measurement, the halving of the
  bracket". The table gives 6.94e-03, 6.67e-04, 3.50e-05, 1.28e-05 at 9, 11,
  13, 15 measurements: a factor of about 3 to 4 per measurement until the
  noise, not 2. A linear interpolation inside a bracket of width w errs by
  order w², which would predict about 4 per halving.
- **Action (E):** Check the error model of the straight-line estimate
  against the executed table; if confirmed, the sentence names the
  observed rate (class A once checked).
- **What stays:** The table, the claim of 233, the flattening at the noise.
- **Priority:** desirable. **Status:** unconfirmed.

### 5. Displayed code

No finding. Each block carries the lesson: `measure_point` (the protocol),
`suggest` and `check_suggestion` (the basis rule and its guard),
`run_segment` (checkpoint after a complete measurement, `finally` that
switches the output off, named in the three sentences after it), `resume`
(the five checks, each explained after it). The two drivers
`interrupted_campaign` and `resumed_campaign` are short exact selections,
and the drawing functions are behind "Figure source" links.

### 6. Figures

**Finding 6.1 (optional)**
- **Weakness:** Diagram label away from its line.
- **Evidence:** Figure 3 (screenshot `SA6-desk-07`): "noted, not kept"
  floats to the right of the dashed arrow from "m12 in flight" to the
  ledger; the boxes and text are small in a wide frame.
- **Action (D):** Redraw with the label beside the dashed arrow and the
  diagram filling the frame (Diagram Design 5), same content.
- **What stays:** The five boxes, the arrows, caption and alt text.
- **Priority:** optional. **Status:** confirmed (observed).

Figures 1 and 2 are interpreted right after them ("it computes nothing new.
What it makes visible is where the effort goes").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Exercise wording that contradicts its numbers.
- **Evidence:** Exercise 1 (l. 445): someone suggests "5190 Hz 'between
  m11 and m12'". The table gives m11 = 5529.1 Hz and m12 = 5257.9 Hz; 5190
  Hz is not between them. The point of the exercise (the basis m12 was
  never kept) does not need it, but a careful reader stops here.
- **Action (A):** Reword the quoted guess so that it matches the frequency
  ("just below m12", or "from m11 and m12"); the frequency and the output
  stay.
- **What stays:** The exercise, `lost_basis`, its output and solution.
- **Priority:** desirable. **Status:** confirmed (the table on the page).

**Finding 7.2 (optional)**
- **Weakness:** Raw number formats in a result table.
- **Evidence:** The evaluator's table: "0.062354", "7.12908e-06",
  "1.40222e-05", while the prose says "within about one standard error".
- **Action (B):** Format the table with the significant digits of the
  prose (for example 0.062 Hz, 7.1e-06).
- **What stays:** The values.
- **Priority:** optional. **Status:** confirmed.

The prediction moment works ("Twice? Ten times? A thousand times?") just
before the table that answers it, and every claim label carries its scope.

### 8. Exercises

No further finding. The two exercises differ in kind (a guard refusing a
suggestion; the statistics of repeats), and the solution of exercise 2 is
careful about one draw ("a single difference larger than one standard
error is no sign of a bias").

### 9. Connections

**Finding 9.1**
- **Weakness:** Cross-reference shown as a raw identifier.
- **Evidence:** "The boundary with active experimental design" (l. 397):
  "in the lesson on an experimental design agent
  (`experimental-design-agent`)": the lesson id in code font, not a link
  or a title (the HTML has `<code>experimental-design-agent</code>`).
- **Action (A):** Link the lesson by its title.
- **What stays:** The boundary paragraph, which is one of the best of the
  page.
- **Priority:** necessary. **Status:** confirmed.

The opening ties back to SA3 ("The lesson on simulators and instruments
measured ... at a list of frequencies chosen in advance"), and the rule is
offered as "the baseline that any cleverer way of choosing the next point,
an agent's included, has to beat", which is the hand-off to SA7 and SA9.
The path predecessor SA5 is not named; no forced link is needed. Pager:
S1.

### 10. The rendered page

No finding beyond S1 to S4. The order on screen is the order of the
argument; code 23 %, figures 5 %; five result tables scroll at 375 px with
their first columns visible.

**Reading pleasure:** high. The page has a story (a session that is
interrupted and resumed), one prediction with a surprising answer (233
times), and an ending that turns a technical point into a principle ("A
resume is not a replay"). Nothing in it reads like documentation.

**Keep:** the bench-session opening; "the whole job of a campaign"; the
table of the uninterrupted campaign with its "follows from" trail; the five
refused checkpoints with "calls that reached the bench: 0" and "its content
cannot be the test"; the boundary with active experimental design; the
self-check on new noise after a resume.

---

## SA7, A counterexample hunter (`site/lessons/agents-llm/02-a-counterexample-hunter/`)

- **Slot:** SA7, path position 7 of 9; file in the agents-llm strand,
  course `mechanics` (header "Classical mechanics, lesson 21 of 56", S2).
- **Archetype:** AI agent or evaluation (main), with a second half of
  constraint checks on closed forms.
- **Earlier revisions under the principles:** none of the listed features.
  First written as F16 (2026-10-10); revised by F144 (Issue #575,
  2026-11-20), whose plan selects the teaching and visualization skills.
- **Central question:** How can a claim about every step and run length be
  settled by a finite number of experiments, and who decides what a search
  by a language model found?
- **Answer:** Only a counterexample settles it, and only one the build
  recomputes from the arguments inside the claim's domain; a search that
  finds none is inconclusive, never a proof. Physical constraints
  (dimensions, symmetry, limits, conservation) are hunts that know where to
  look: they reject four plausible wrong formulas, while passing them is
  still no proof.

### 1. Introduction

**Finding 1.1 (G4)**
- **Weakness:** Evidence kind not stated at once, and stated wrongly in the
  opening.
- **Evidence:** Second paragraph (l. 53): "The agent is the one of the
  previous lesson, with the same harness, the same kind of allowlist, and a
  run replayed without a model or a key." Only at the first worked example
  does the page say "The messages are authored examples, not a recorded
  model run: a Claude model wrote them in a Claude Code session".
- **Action (A):** In the second paragraph: "the two hunts shown are
  authored examples, written by a Claude model after reading the tool
  results, whose every experiment this build runs again".
- **What stays:** The "Authored example" labels, the Limits, the verdict
  logic.
- **Priority:** necessary (stated kind does not match the page). **Status:**
  confirmed.

The first paragraph itself is strong ("One experiment that breaks it
settles it for good ... No number of experiments that do not break it
settles it the other way").

### 2. Language

**Finding 2.1**
- **Weakness:** "The previous lesson" that is not the previous lesson of
  the path.
- **Evidence:** l. 53 "The agent is the one of the previous lesson" and
  l. 132 "anything the harness of the previous lesson did not already
  forbid". In the path the previous lesson is SA6 (measurement campaigns,
  no agent); the lesson meant is SA5, "An agent runs an experiment" (which
  the pager happens to show as Previous, S1).
- **Action (A):** Name it: "the agent of An agent runs an experiment".
- **What stays:** The sentences otherwise.
- **Priority:** necessary. **Status:** confirmed.

Otherwise no finding: the prose is clear and lively ("A model that stops
after a few experiments and writes 'the claim holds' has said something
that its experiments cannot support").

### 3. Physical intuition

No finding. Each wrong candidate meets the constraint it breaks, in words
("at the wrong frequency the kinetic and the potential energy no longer
trade at the rate the spring sets"; "from rest the wrong sign changes
nothing").

### 4. Mathematics

No finding of substance; the closed form and the four constraints are
stated with their reasons. The display pair is item 10.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Repetition of a whole class from the predecessor.
- **Evidence:** `excerpt(Allowlist)` (l. 169): 60 lines, the whole class,
  which SA5 already shows whole; only the budget (`budget`, `_used`, the
  refusal "the budget of ... experiments is spent") is new, as the
  sentence before it says.
- **Action (B):** An exact selection of `__init__` and `dispatch` around
  the budget lines, with the "Full class" link.
- **What stays:** `FalsifiableClaim` and `judge` whole (they are the
  lesson), `Choice`, and the two boundary cells with their outputs.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** `excerpt(experiment.draw_hunt)` (l. 300), 36 lines between
  the hunts and Figure 1. Read first: its one calculation, a fresh scan of
  the tool at nine steps and 50 periods, is stated in the sentence before
  the figure ("The figure is a fresh scan of the same tool at 50
  periods").
- **Action (B):** `source_link(experiment.draw_hunt, figure=True)` under
  the figure.
- **What stays:** The figure, its caption, alt text, and the scan sentence.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3**
- **Weakness:** Displayed docstrings that number the exercises wrongly.
- **Evidence:** `what_the_agent_says` "Exercise 1", `forged_results`
  "Exercise 2" (both are worked checks, not exercises on this page);
  `smallest_counterexample` "Exercise 3" is the page's Exercise 1;
  `stricter_claim` "Exercise 4" is the page's Exercise 2.
- **Action (B):** Selections without the docstring lines, or correct
  docstrings in the source.
- **What stays:** The function bodies and outputs.
- **Priority:** necessary (a plain error on the page). **Status:**
  confirmed.

### 6. Figures

No finding. Figure 1 answers "what the agent saw, and what it did not",
and the sentence after it keeps its scope ("it is a better look than the
agent's eight experiments, and it is not a proof either"); Figure 2 shows
two witnesses beside what their constraints demand and is interpreted
("the symmetry reached the input without anyone writing it down"). Both
use the figure language.

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, optional)**
- **Weakness:** A sentence that asserts more than its code checks.
- **Evidence:** Solution of exercise 1: "from here up to 200 it has none at
  this run length." `smallest_counterexample` finds the first n from 16
  that holds; it does not test the steps above it.
- **Action (E):** Check the drift for every n from 66 to 200 at 20 periods
  (or say "and, the drift falling with the step, none above it").
- **What stays:** 66, 0.0500, 65, 0.0508.
- **Priority:** optional. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** The worked examples do not end on their answer.
- **Evidence:** "Passing is not a proof" (l. 498) is the conclusion of the
  constraint half; the section then closes on "The debugging cases of
  verifying scientific code", a comparison table with SA2.
- **Action (C):** Put the comparison with SA2 before "Passing is not a
  proof", so that the worked examples end on what a counterexample and a
  pass each mean.
- **What stays:** Both passages unchanged.
- **Priority:** desirable. **Status:** unconfirmed.

The prediction moment ("which of the four checks finds it here? And which
wrong candidate can only one check see?") stands just before the table that
answers it. The verdict tests with a silent and a boasting agent and forged
results are exactly the archetype's "model claim is not evidence", shown
rather than said.

### 8. Exercises

No finding. Three kinds: a boundary scan without budget, the same evidence
under a stricter claim, and a new wrong formula with a check that passes
for the wrong reason ("a constant and not an energy").

### 9. Connections

No further finding (2.1 for "previous lesson"). The link back to SA2 is
explicit and useful; the hand-off to SA8 is not named, and need not be.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Joined equation that scrolls on a phone.
- **Evidence:** l. 363, `x(t) = ... \qquad \omega = \sqrt{k/m}`: at 375 px
  350 px in 318, the definition of omega is cut at "sqrt(k/" (screenshot
  `SA7-phone-19`).
- **Action (B):** `equation-pair`.
- **What stays:** Both formulas.
- **Priority:** desirable. **Status:** confirmed.

Balance: the longest of the five lessons on a phone (40 770 px); code is
38 % of the desktop height (items 5.1, 5.2 would remove about 100 lines).
The two halves are one argument (a hunt without and with a place to look),
and the page says so at the start of the second.

**Reading pleasure:** good, and better in the second half: four plausible
wrong formulas and the table of which check catches which is a genuine
puzzle. The first half is slowed by two long class listings before the
first hunt.

**Keep:** the opening on one counterexample against any number of
agreements; "Inconclusive ... it is not 'the claim is true'"; the silent
and the boasting agent; the forged results; the table of checks against
candidates with the prediction before it; "a sum of a squared length and a
squared velocity, which is a constant and not an energy".

---

## SA8, A prediction and its explanation (`site/lessons/agents-llm/17-interpretable-physics-explanations/`)

- **Slot:** SA8, path position 8 of 9 ("Traceable explanations and
  experiment reports"); file in the agents-llm strand, course `mechanics`
  (S2).
- **Archetype:** AI agent or evaluation (a recorded run tested by the
  build), with a traced report.
- **Earlier revisions under the principles:** none of the listed features.
  First written as F96 (2026-10-30); revised by F144 (Issue #575), whose
  plan selects the teaching skill.
- **Central question:** When a model gives a number and a reason, can the
  two be checked apart, and how does a report show where each of its
  statements comes from?
- **Answer:** Yes: a prediction is tested against the exact solution; its
  explanation, one relation from a list, is tested by its unit, by a
  scaling test of its dimensions, by the physics, and by whether it
  supports the number. In the one recorded run all pass (an easy scene); a
  curve fit, dimensional analysis, and three constructed answers show the
  two halves coming apart. A report then marks each statement observed,
  computed, or proposed and traces it to a ledger.

### 1. Introduction

**Finding 1.1 (G4)**
- **Weakness:** Evidence kind not stated at once.
- **Evidence:** Second paragraph: "This lesson asks a model for four
  predictions ... The build then tests the prediction". That the model
  answered once, in a Claude Code session on 2026-10-29, and that the page
  replays that recording, comes only under "The recorded run".
- **Action (A):** One clause in the second paragraph: "one recorded run of
  a Claude model, replayed here".
- **What stays:** The first paragraph, which is the best opening of the
  group ("A forecast can be right for the wrong reason").
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

No finding. "A right number does not make the reason right, and a reason
is worth something only if it would predict" carries the lesson.

### 3. Physical intuition

No finding. The curve fit "has no mass in it, so it cannot say what
changes when the mass does" makes the difference between prediction and
explanation physical.

### 4. Mathematics

No finding. The scaling test is explained in words before its code, with
what it cannot see ("a relation off by a factor of two passes it").

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Displayed docstring that contradicts the exercise.
- **Evidence:** Solution of exercise 1, `constructed_examples`: "Exercise 1:
  two answers written for the exercise", above three answers; the table
  below has three rows.
- **Action (B):** A selection without the docstring, or the docstring
  corrected in the source.
- **What stays:** The three answers and the table.
- **Priority:** necessary (a plain error). **Status:** confirmed.

Otherwise no finding: `dimensionally_consistent`, `examine`,
`curve_fit_baseline`, `Statement`, and the selection of `problems` are the
method and the guards; the ledger is a Source link.

### 6. Figures

No finding. Figure 1 is the model's input, labelled as such; Figure 2 is
read in its caption and in the claim after it.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Heading that does not say what follows.
- **Evidence:** "## Code" (l. 116) holds the input picture and the tool
  specification, no code; the code of the tests stands before it, under
  "Five tests of one answer".
- **Action (C):** Rename the section ("What the model receives") or move
  the two listings under it.
- **What stays:** All blocks.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2**
- **Weakness:** Report statement whose scope is unstated.
- **Evidence:** Statement `interval`: "The model's widest interval for its
  prediction is on question 2: 1.8 to 2.2 s around 2 s." In absolute
  width question 3 is wider (38.8 to 39.6 m/s); question 2 is the widest
  relative to its value (20 %), which is what Figure 2 shows.
- **Action (A):** "widest relative to its prediction" in the statement's
  text (a wording of the scope; the value stays).
- **What stays:** The interval, its kind (observed), its trace.
- **Priority:** desirable. **Status:** unconfirmed (the code's definition
  of "widest" to be checked).

**Finding 7.3**
- **Weakness:** Ends on the report's bookkeeping, not on the answer.
- **Evidence:** The last prose before Limits: "it is the first limit below,
  turned into the next experiment." The lesson's answer (the run could not
  separate the two halves; the baselines and constructed answers did) is
  in Limits and in the exercises.
- **Action (A):** Two sentences after the report's claim that answer the
  opening question with what this page showed and what it did not.
- **What stays:** The report and its claim.
- **Priority:** desirable. **Status:** unconfirmed.

### 8. Exercises

**Finding 8.1**
- **Weakness:** Exercise whose material is hidden in its solution.
- **Evidence:** Exercise 1 (l. 383): "Three answers ... are written below,
  not by a model. Before reading the table, say which tests each one
  passes." The three answers exist only inside the collapsed solution (the
  code and the table); the exercise text shows none.
- **Action (A):** State the three answers in the exercise (value,
  interval, relation, as one line each).
- **What stays:** The solution and its table.
- **Priority:** necessary (the exercise cannot be done as asked).
  **Status:** confirmed.

The self-check is a good multiple choice whose wrong options each name the
misconception.

### 9. Connections

**Finding 9.1 (G1)**
- **Weakness:** "The previous lesson" is an optional extension placed
  after the path.
- **Evidence:** l. 118 "picture B of the previous lesson", l. 331 "As in
  the previous lesson"; the previous lesson of the path is SA7, which has
  no picture B.
- **Action:** see G1 (A in this lesson: name the source of the picture).
- **What stays:** The picture and the provenance remark.
- **Priority:** necessary. **Status:** confirmed.

"The evidence contract of the capstone path" (report section) names the
contract differently from SA6 ("the evidence contract of the physics
lab"); optional A, one name.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** Table cut off on the desktop.
- **Evidence:** "The explanation beside the verified result": ten columns,
  1 001 px in a 793 px column at 1280 px; the columns "support" and
  "interval" and the end of the caption are off-screen (screenshot
  `SA8-desk-04`); at 375 px it is 1 001 px in 318.
- **Action (C):** Split the table (what the model said; the six tests) or
  put the tests in one column of yes/no marks; record the executed-output
  diff.
- **What stays:** Every value and verdict.
- **Priority:** necessary (a result hidden at the default width).
  **Status:** confirmed.

Balance: code 25 %, figures 4 %; the order is the argument's.

**Reading pleasure:** high in the first half, which has a real idea and a
clean experiment; the report half is denser and more procedural, and the
lesson ends there rather than on its idea (7.3).

**Keep:** the forecast opening; the five tests with the "support" test
("An explanation that does not support the number it came with is not the
explanation of that number"); the curve fit that predicts the plotted
motion and fails the counterfactual; the self-check; exercise 3 ("A digest
establishes identity, not truth").

---

## SA9, Capstone: the Autonomous Physics Lab (`site/lessons/agents-llm/25-autonomous-physics-lab/`)

- **Slot:** SA9, path position 9 of 9, product capstone; file in the
  agents-llm strand, course `electromagnetism` (S2).
- **Archetype:** engineering design or capstone (product), with measured
  records.
- **Earlier revisions under the principles:** none of the listed features.
  Written by F145 (Issue #614, parts 2 and 3, 2026-11-25 and 2026-11-27),
  whose plan selects the teaching and visualization skills.
- **Central question:** What has to be in place before a program, a
  person's or an agent's, may run experiments on a real circuit, and how
  would anyone know its numbers are right when no closed form can check
  them?
- **Answer:** Safeguards in layers the route never touches (an envelope and
  a stop below every route, a confirmation of the circuit, a quality gate,
  a bounded tool), raw data and an evaluator that recomputes everything,
  and on a real circuit the agreement of two physically different
  protocols in place of a closed form. On the simulator all requirements
  are met; on the real circuit the checks ran and did not pass (Q differs
  between the protocols in every bench campaign).

### 1. Introduction

**Finding 1.1 (optional)**
- **Weakness:** Roadmap sentence.
- **Evidence:** l. 66: "This page shows what it is made of, shows the
  essential code of the real modules, runs its reference workflow, and
  ends with what you can build on it."
- **Action (A):** Cut it; the headings (Understand, Construct, Experiment,
  Explore) carry it.
- **What stays:** The question of the first paragraph, "not a certified
  laboratory instrument", and the evidence paragraph.
- **Priority:** optional. **Status:** confirmed.

The capstone rules are met: the brief stands in words as the first part
of "Assumptions" ("The brief. The requirements come first, in words, apart
from the choices"), with "The choices" separate, and the evidence kind and
credibility boundary are stated at once, including that the agent route is
a scripted placeholder.

### 2. Language

**Finding 2.1 (optional)**
- **Weakness:** Cryptic phrases.
- **Evidence:** "on fresh benches with the same plan and seed (145)" (an
  inline seed value that reads like a reference); "so the evaluator's
  verdict is false in all of them" (the verdict is "disagree", not false).
- **Action (A):** "with the same plan and the same seed, 145"; "so the
  evaluator's check fails in all of them".
- **What stays:** The numbers.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. "A circuit that is not what was declared" is the physical core
of the capstone and is made intuitive: "The measurements are right and the
closed form is wrong, so the check that serves a simulator condemns a
sound measurement here."

### 4. Mathematics

No finding. The ring-down relations and the second-order response are
stated where the protocols are introduced; the fit and its covariance are
the first exercise.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Exact selection by line numbers that no longer shows what
  the sentence names.
- **Evidence:** l. 283 `excerpt(campaign.Campaign, lines=(25, 74))`, under
  "the same method of the campaign, which refuses a step outside the plan,
  beyond the budget, or one that names a measurement the campaign did not
  make, then calls the protocol, records the measurement ... and writes
  the checkpoint". The rendered selection (screenshot `SA9-desk-06`) starts
  with fifteen lines of constructor assignments (`self.rails = rails`,
  ..., the Issue #633 pre-check comment), shows `execute` with the branches
  of the amplitude protocol 2 and the loudspeaker impedance (not on this
  page), and ends on `elif step.protocol == TRANSIENT:`, inside the
  if-chain, before the record and the checkpoint the sentence names.
  `campaign.py` changed after the page (#692, #694, #698, 2026-12-08); the
  page was last edited on 2026-11-27.
- **Action (B):** A region marker around `execute`'s guards, the
  frequency-response branch, the recording and the checkpoint, in place of
  line numbers.
- **What stays:** The sentence; the three guards.
- **Priority:** necessary. **Status:** confirmed.

The other selections are well chosen (the order of checks before
`self._call` in `excite`, the propagation of errors in `analyse_point`,
the bounded tool, `agreement` with its factor two).

### 6. Figures

No finding. Five figures, each read after it; Figure 5 keeps the measured
record apart from the closed form and carries its provenance and credit.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Decision not checked against the central question for the
  real circuit.
- **Evidence:** "What the lab shows" walks the requirements well, but each
  is answered on the simulator; the real-bench outcome that answers the
  opening question ("how would anyone know ... when no closed form is
  there") appears only before it ("They differ in Q in every one ... the
  held-out check ... did not pass") and in "Explore and extend" ("where the
  checks on the real circuits did not pass"). The decision does not say
  what that outcome means for the question.
- **Action (A):** One closing sentence in "What the lab shows" that answers
  the question with its condition: the independent check works as a check
  (it refused to confirm the real circuit), and the lab therefore reports
  no f0 and Q of the real coil as confirmed.
- **What stays:** The requirement list and every number.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** Limit missing where it applies.
- **Evidence:** "On the real coil the two protocols agree on f0 within two
  combined standard errors in 25 of the 27 campaigns." The card above says
  the reduced chi-square of the frequency-response fit is 3 450 to 5 500,
  "so ... those standard errors understate the spread"; the sentence
  reads the agreement at face value.
- **Action (A):** Recall the understated errors in the same sentence, as a
  clause.
- **What stays:** 25 of 27, the dataset, the card.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.3 (SCIENTIFIC)**
- **Weakness:** Two numbers of one circuit that the page does not
  reconcile.
- **Evidence:** The mismatch example uses "the ratios of F140's pilot (L
  0.861 and C 1.455 times the labels ...)", which shift the resonance by a
  factor 1/sqrt(0.861 x 1.455) = 0.893 (5 032.9 to 4 497 Hz). Applied to
  the pilot's own labels (50 329 Hz) they give about 44 970 Hz, while the
  pilot's replayed capacitor sweep gives 47 009 Hz (6.6 % below the
  labels, not 10.7 %). The phase crossing of V_C/V_S does not depend on
  the series loss, so the loss does not explain it; the coarse first
  protocol, the channel mismatch, or the second sweep's derivation might.
- **Action (E):** Check in the dataset's dossier whether the derived L and
  C reproduce the capacitor sweep's f0, and say on the page which number
  the ratios come from and why they differ.
- **What stays:** Both numbers and the claim "Experimentally supported".
- **Priority:** desirable. **Status:** unconfirmed.

The prediction moments are good ("Predict before you read on: of the two
checks ... which fails?"; the count of sweep measurements before the route
table), and the agent route is labelled a placeholder at every place it
appears, with a self-check whose right answer is "Nothing".

### 8. Exercises

No finding. Exercise 1 is the product's construction step with a manual
route and tests; exercise 2 asks the comparison the page deliberately did
not make and draws the right lesson ("A fair report states the target and
gives both").

### 9. Connections

**Finding 9.1 (optional)**
- **Weakness:** Neighbours named by slot titles, not lesson titles.
- **Evidence:** "What each feature exercises": "building and verifying
  scientific simulation tools", "building a bounded experiment agent",
  "counterexamples, physical constraints, and falsification", "traceable
  explanations and experiment reports"; the lessons, the path
  introduction, and the pager call them "Verifying scientific code", "An
  agent runs an experiment", "A counterexample hunter", "A prediction and
  its explanation".
- **Action (A):** Use the lesson titles as link texts.
- **What stays:** The list, which is a fine revision of the path.
- **Priority:** optional. **Status:** confirmed.

### 10. The rendered page

**Finding 10.1 (G6)**
- **Weakness:** One section dominates the page.
- **Evidence:** "Experiment: the reference workflow on the simulator" runs
  from 15 197 to 33 545 px of 36 564 at 1280 px (half the page), two data
  cards of about 1 500 px each inside it; on a phone the page is 55 322 px.
- **Action:** see G6 (cards collapsed, central); no lesson change beyond
  it.
- **What stays:** The cards' content.
- **Priority:** desirable. **Status:** confirmed.

Balance otherwise good: code 15 %, figures 7.6 %. Ten tables scroll at
375 px (S4); "the middle (in log f) of the narrowest bracket" breaks the
closing parenthesis onto the next line on the desktop (inline maths
followed by punctuation, central, optional).

**Reading pleasure:** high for a capstone: it asks a sharp question, shows
a refusal, a mismatch, and a real measurement that disagrees with its
labels, and is candid about what it did not show. It is long, and the
data cards make the second half feel like documentation.

**Keep:** the opening question; "Not its instructions."; the four refused
requests with zero device calls; the brief and the choices kept apart; the
mismatched circuit and its prediction moment; the pilot's record "offers
no resolution of it"; "What the lab shows"; the self-check answer
"Nothing".

---

## AI6, Reading physics from pictures (`site/lessons/agents-llm/16-multimodal-physics-reasoning/`)

- **Slot:** AI6, optional extension of the path (position 10, after the
  capstone); file in the agents-llm strand, course `mechanics` (S2).
- **Archetype:** AI agent or evaluation (two recorded runs and a control).
- **Earlier revisions under the principles:** none; written by F96
  (2026-10-30), before ADR 023, and not revised since.
- **Central question:** When a model answers questions about a figure, did
  it read the figure or answer from what it knows?
- **Answer:** On these eleven questions the count cannot tell: the run with
  the pictures and the run without both score 11 of 11. Only the distances
  of the numeric answers from the truth separate them: the run with the
  pictures is closer on every numeric question.

### 1. Introduction

**Finding 1.1 (G4)**
- **Weakness:** Evidence kind not stated at once.
- **Evidence:** "The model is run twice on the same task" (l. 51) reads as
  a run of this page; that both runs are recordings of one Claude model in
  Claude Code sessions, replayed, is said at the worked examples (assumption
  5 hints: "A recording is a record").
- **Action (A):** "Two recorded runs of one model are replayed here: one
  with the pictures, one without."
- **What stays:** The first paragraph and the statement of the control.
- **Priority:** desirable. **Status:** confirmed.

### 2. Language

No finding. Good, plain sentences ("It even guessed the quieter detector
and the frequency of the line correctly, and said that it guessed.").

### 3. Physical intuition

No finding. The three kinds of question are defined by what a reader
needs from the picture ("It is *not* in the picture. The picture gives the
starting point, and physics gives the change.").

### 4. Mathematics

No finding (none is needed beyond the tolerance).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Block without a purpose; the calculation it announces is
  hidden.
- **Evidence:** "The key is computed from the physics of each picture. For
  the field, the direction is read from the vector that Coulomb's law
  gives at the point; for the spectrum, from the amplitude spectrum of the
  committed strain:" followed by `key()` (3 lines), which only merges
  `simulated_key()` and `measured_key()`. The calculations the sentence
  names are in those two functions
  (`src/pbc/agents/multimodal_questions.py`, l. 246 on).
- **Action (B):** Exact selections of `simulated_key` (the half-speed time
  from the exact fall, the field at the midpoint and above the charge) and
  of the spectral line in `measured_key`, in place of `key`.
- **What stays:** `Question`, `answer_sheet`, `score`, `readings`.
- **Priority:** desirable. **Status:** confirmed.

### 6. Figures

No finding. The four pictures are shown "as the model received them, with
the captions their own lessons give them", and Figure 5 is the one result
figure, read after it.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** The eleven questions are never shown.
- **Evidence:** The score table gives only "question, picture, kind" and
  the answers ("they are equal", "doubled", "zero"); the texts ("If the
  lower charge were replaced by one equal to the upper charge, which way
  would the field point at the midpoint?") exist only in
  `multimodal_questions.py`. The recorded message "'Replaced by one equal'
  implies opposite charges now" and exercise 2 refer to text the reader
  has not seen.
- **Action (B):** Show the task's question list (the prompts the model
  received, `Question.prompt`) before the runs, as an executed list.
- **What stays:** The questions, the key, the tables.
- **Priority:** necessary (the results cannot be read without them).
  **Status:** confirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** Model claim read as evidence.
- **Evidence:** After the claim on the distances (l. 257): "the run with
  them read the terminal speed off the dotted line, and the line in the
  spectrum off the axis". That the run "read" them is the model's own
  account (Step 1: "Q4 I read from the dotted line"); what the evidence
  shows is that its answers were closer. The self-check's right answer
  says the same ("show that the run with the pictures read the numbers
  more closely").
- **Action (A, once checked):** "the run with them gave the values closer
  to the truth, and says it read them off the dotted line and the axis".
- **What stays:** The claim (closer on each of the four numeric
  questions), Figure 5, the tolerance.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** Data card interrupting a sequence (G6).
- **Evidence:** The GW150914 card with its acknowledgement stands between
  picture C and picture D (screenshot `AI6-desk-03`).
- **Action (C):** Place the card after picture D.
- **What stays:** The card.
- **Priority:** desirable. **Status:** confirmed.

The control run is the lesson's deliberate moment, and the page draws the
right conclusion from it ("on this question set, the count does not show
that the pictures were read at all").

### 8. Exercises

No finding. Exercise 1 makes the point about fixing a tolerance before the
runs with numbers; exercise 2 asks the learner to design the test of
reading that the lesson lacked.

### 9. Connections

**Finding 9.1 (optional)**
- **Weakness:** Neighbours not named.
- **Evidence:** The page names neither its path nor its place after the
  capstone; "as in the other recent agent lessons" (Limits) and "Motion,
  order in time, and video are another lesson" (the planned AI8) point
  without a name. Its place is also contested (G1).
- **Action (A):** After G1 is decided, one sentence on what the extension
  adds to the path (what a model reads from a picture, after SA4's
  question of what a record is worth), and name AI8 as planned.
- **What stays:** The Limits.
- **Priority:** optional. **Status:** confirmed.

### 10. The rendered page

No finding beyond G5, G6, S1 to S4. The score table is 841 px in a 793 px
column on the desktop, a little cut (the truth column), and 841 px in 318
on a phone; figures are 10.8 % of the height, the most of the five.

**Reading pleasure:** very good: the twist (11 of 11, and 11 of 11 without
the pictures) is a real surprise, honestly drawn. The cryptic "question =
1, recorded = 1" lines (G5) and the inline data card slow the middle.

**Keep:** the opening ("Whether it *reads* the figure, or answers from
what it already knows about such figures, is a question the answers alone
cannot settle"); the three kinds of question; the control run; the
uniform-guessing row; the self-check; exercise 1 on choosing a tolerance
after the runs.

---

## Triage table

| Lesson | Finding | Class | Priority | Status | Scientific |
|---|---|---|---|---|---|
| Group | G1 AI6 is an extension after the path, but SA8 needs it (prerequisite, "previous lesson") | E (+A in SA8) | necessary | confirmed | no |
| Group | G2 generated "Replay this recorded agent run" on SA7's authored examples | E, central | necessary | confirmed | no (provenance) |
| Group | G3 two live-run boxes (SA7, SA8, AI6), commands differ | B | desirable | confirmed | no |
| Group | G5 "question = 1, recorded = 1" tool results (SA8, AI6) | B, central | desirable | confirmed | no |
| Group | G6 data cards in full inside the argument (AI6, SA9); card wording "spike", status row | E, central; C for placement | desirable | confirmed | no |
| SA6 | 9.1 lesson id `experimental-design-agent` instead of a link | A | necessary | confirmed | no |
| SA6 | 4.1 "a factor of two per measurement" vs the table's 3 to 4 | E, then A | desirable | unconfirmed | yes |
| SA6 | 7.1 5190 Hz is not "between m11 and m12" | A | desirable | confirmed | no |
| SA6 | 6.1 diagram label away from its arrow | D | optional | confirmed | no |
| SA7 | 1.1 evidence kind: opening says a replayed run, the hunts are authored examples | A | necessary | confirmed | no |
| SA7 | 2.1 "the previous lesson" means SA5, not SA6 | A | necessary | confirmed | no |
| SA7 | 5.3 displayed docstrings number the exercises 1 to 4 wrongly | B | necessary | confirmed | no |
| SA7 | 5.1, 5.2 `Allowlist` whole again; `draw_hunt` on the page | B | desirable | confirmed | no |
| SA8 | 10.1 results table cut off at 1280 px (support, interval) | C | necessary | confirmed | no |
| SA8 | 8.1 exercise 1's three answers only in the solution; 5.1 docstring "two answers" | A, B | necessary | confirmed | no |
| SA8 | 9.1 "previous lesson" is AI6 (G1) | A | necessary | confirmed | no |
| SA8 | 7.1 "Code" heading without code; 7.3 no closing answer | C, A | desirable | confirmed / unconfirmed | no |
| SA9 | 5.1 `Campaign` selection by line numbers drifted (ends on `elif`) | B | necessary | confirmed | no |
| SA9 | 7.1 decision does not answer the question for the real circuit | A | desirable | unconfirmed | no |
| SA9 | 7.3 pilot ratios (f0 x 0.893) vs the pilot's replayed f0 (x 0.934) | E | desirable | unconfirmed | yes |
| SA9 | 7.2 "agree in 25 of 27" without the understated errors | A | desirable | confirmed | no |
| AI6 | 7.1 the eleven questions are never shown | B | necessary | confirmed | no |
| AI6 | 7.2 "read ... off the dotted line" is the model's account | A after check | desirable | unconfirmed | yes |
| AI6 | 5.1 `key()` shown, its calculations hidden | B | desirable | confirmed | no |
| AI6 | 1.1 evidence kind at the worked examples (G4) | A | desirable | confirmed | no |

Recurring patterns: the evidence kind stated late in the agent lessons
(G4, three of five); "previous lesson" against the path order (SA7, SA8);
generated boxes that do not know the evidence kind (G2, G3); line-number
selections that drift when product code changes (SA9). Scientific
escalations: SA6 4.1, SA9 7.3, AI6 7.2 (all unconfirmed), and SA7 7.1
(optional).

---

# F160 assessment: Reproducible research with agents (method path "autonomous-research"), part 1 (RR1 to RR4)

Draft records, 2026-12-09, written against the rubric draft of 2026-12-09
(sections 0 and 0b govern). Read-only: nothing in the repository was
changed.

**Which lessons, in which order.** `site/curriculum.yaml`, `slots`, path
`autonomous-research` ("Reproducible research with agents"): RR1 position 1,
RR2 position 2, RR3 position 3, RR4 position 4, then RR5 to RR8 (RR8 the
product capstone) and R5 at position 9 as an extension. Assessed here, the
first four in that order:

| Slot | Lesson | Directory |
|---|---|---|
| RR1 | Generating and selecting research ideas | `site/lessons/mechanics/22-generating-and-selecting-research-ideas/` |
| RR2 | From a question or publication to a research plan | `site/lessons/mechanics/23-from-question-to-research-plan/` |
| RR3 | Literature, novelty assessment, and evidence maps | `site/lessons/mechanics/24-literature-and-evidence-maps/` |
| RR4 | Automated analysis pipelines | `site/lessons/mechanics/10-automated-analysis-pipelines/` |

Neighbours read: the path introduction `site/courses/autonomous-research/index.qmd`
(rendered), the opening of RR5 (`agents-llm/03-three-reviewers`, rendered) as
the successor of RR4, and, for the openings of RR1 and RR3, the lessons they
name (the specification lesson SA1 and the projectile lesson, by their
passages quoted in RR3's corpus).

**How the pages were read.** The published pages (built from commit
`094f0c1`, as their "Run this experiment" sections state) were fetched with
curl and read as rendered text (executed tables, claim labels, captions,
header and footer). Full-page screenshots were taken with Playwright
(Chromium) at 1280 px and 375 px and read in clipped parts (every figure,
the widest tables at both widths, the longest listings). A probe measured
page height, the height of all listings, figures, and every display equation
or table wider than the column at 375 px; a second probe placed every figure,
table and long listing on the page. Sources: each `index.qmd`, the excerpted
functions in `src/pbc/research/` (`ideas.py`, `plan.py`, `corpus.py`,
`literature.py`), `src/pbc/data/` (`pipeline.py`, `flume_analysis.py`,
`plotting.py`), `src/pbc/evidence/resumable.py`, and the experiment modules
in `src/pbc/mechanics/experiments/`; `src/pbc/agents/projectile_lab.py` for
the ball's parameters; `data/registry/aalborg-submerged-bar.yaml` for the
data card.

**Measured page balance** (code = height of all listings, including the
shell commands of "Run this experiment"):

| Lesson | Page height 1280 / 375 px | Code blocks / lines | Code share (1280) | Figures | Figure share (1280) | Scrolls sideways at 375 px |
|---|---|---|---|---|---|---|
| RR1 | 16 043 / 24 548 | 12 / 100 | 18 % | 2 | 4.8 % | 3 tables (811, 501, 683 px in 318); the checks table also at 1280 (811 in 793) |
| RR2 | 18 086 / 25 822 | 12 / 247 | 36 % | 2 | 5.0 % | 3 tables (434, 434, 459 px) |
| RR3 | 18 300 / 31 165 | 8 / 74 | 13 % | 2 | 5.5 % | 5 tables (387 to 685 px) |
| RR4 | 28 512 / 41 088 | 30 / 346 | 33 % | 3 | 3.6 % | 5 tables (341 to 699 px); its 2 display equations fit |

**Earlier revisions under the principles.** None of the four has a revision
by F115, F116, F165 to F169, F175, F176, or F171. RR1 to RR3 were written by
F152 (#587), after F116 had made the principles part of the workflow, and
touched by the follow-up bundle #600 (RR1, RR3). RR4 is the F47 lesson of the
mechanics course (then F62, F63, F117), extended by F153 (#588) with the
resumable pipeline for this path.

## Group and site findings

Recorded once here; a lesson's record names only its own instance.

**Already known (one line each).**

- **G1, course count in the header.** All four show "Course: Classical mechanics, lesson 43 / 44 / 45 / 46 of 56", although RR1 to RR3 are path lessons with no place in the mechanics course.
- **G2, Previous/Next follow the strand, not the path.** RR3's Next is "Discrepancies, ablations, and follow-up experiments" (RR6), skipping RR4 and RR5; RR4's Previous is "Verifying scientific code" and its Next "Gravitational-wave strain lab", not RR3 and RR5. RR1's Previous (the specification lesson) is the lesson the path introduction says the path starts from; RR2 and RR3 happen to match. The prose sentences "the previous lesson" (RR2, RR3) were checked against the path order and are right: they mean RR1 and RR2.
- **G3, opening far down on a phone.** At 375 px "Assumptions" starts at 3 233 px (RR2) to 4 023 px (RR3); the opening begins under the metadata and the completion box.
- **G4, wide tables at 375 px, caption cut.** Sixteen tables scroll sideways across the four pages, and their captions sit inside the scrolling box and are cut. Where it hurts most: RR1's assessment table shows 3 of 8 columns, without "decision" (screenshot `RR1-phone-09`); RR3's review log and evidence map hide the label and the conditions.
- **G5, older figure form.** RR4 Figures 1 and 2 (`draw_range_sweep`, `draw_window_sweep`, `plt.subplots(figsize=(6.4, 3.6))`); on a phone they are 181 and 186 px high.

**New.**

**G6, the data credit overlaps the axis label (site, central).**
- **Weakness:** Broken rendering in figures of measured data.
- **Evidence:** RR4 Figures 2 and 3: the credit line "Visualization: Physics by Construction · Data: Andersen et al. (Aalborg University) ..." is printed over the x-axis label "end of the window (s)" (screenshots `RR4-figs.png`, `RR4-fig3.png`). `pbc.data.plotting.add_credit` reserves a bottom margin for the credit alone (`_reserve(fig, ..., bottom=height)`), not for the tick and axis labels above it.
- **Action (D, central):** Reserve the credit's margin below the axis label in `add_credit`; redraw, same values, before and after recorded for every figure that carries a credit.
- **What stays:** The credit text, the provenance record, every value.
- **Priority:** necessary. **Status:** confirmed (overlap visible at 1280 px in both figures).

**G7, internal words in a data card (site, central).**
- **Weakness:** Project jargon on a learner page.
- **Evidence:** RR4's data card: "gauge calibration and the uncertainty analysis are in the source paper, which this spike did not read"; "the i-VoF and D-SPH input files were read by F74 for the geometry". From `data/registry/aalborg-submerged-bar.yaml` (the same "this spike" stands in `npl-onwafer-sparameters.yaml`).
- **Action (A, central):** In the registry texts that the cards render, "which this project has not read" and "were read when the dataset was added, for the geometry".
- **What stays:** Every fact of the card, the attribution, the licence.
- **Priority:** desirable. **Status:** confirmed.

**G8, "simulated" and "Simulation" for computations over records (group).**
- **Weakness:** Kind of result mislabelled by the vocabulary.
- **Evidence:** RR1 Figure 2 has the status "simulated" for checks computed on written drafts, while the opening says "nothing is simulated to assess an idea"; RR3 Figure 2 is "simulated" for TF-IDF scores of quoted text; RR3's header gives the method "Simulation", and RR3 runs no simulation at all. The figure-status vocabulary (`docs/authoring.md`, "Figure status") has no word for a computation on records.
- **Action (E):** Outside the lesson: decide whether the status and method vocabularies need a word for a computed (not simulated, not measured) result; until then nothing changes on the pages.
- **What stays:** The figures, their captions and alt texts.
- **Priority:** optional. **Status:** confirmed (the labels as rendered).

**G9, stock phrasing across the path (group).**
- **Weakness:** Repetition across the sequence (a stock sentence and a stock conclusion shape).
- **Evidence:** "The diagram is a sketch and computes nothing. It answers ..." after the first figure of RR1, RR2, RR3 (and RR6, RR7); the conclusions open "We started with seven questions" (RR1), "We began with two questions" (RR2), "We began with three claims and two temptations" (RR3), and RR6 and RR7 the same.
- **Action (A):** Keep the content (the sketch status and the question the diagram answers; the conclusion that returns to the opening) and vary the wording, so that a reader of the path does not meet the same sentence five times.
- **What stays:** The `conceptual` status, the conclusions' content.
- **Priority:** optional. **Status:** confirmed (by search of the sources).

**Kept across the group.** RR1 to RR3 each state, in bold and before the
first heading, "What kind of evidence the page shows", and the statement
matches what the page does; each has one deliberate prediction moment before
the table that settles it; each ends its worked examples on a paragraph that
answers its opening and hands on to the next lesson with a reason.

---

## RR1, Generating and selecting research ideas (`site/lessons/mechanics/22-generating-and-selecting-research-ideas/`)

- **Slot:** RR1, path position 1 of 8.
- **Archetype:** method lesson of an agent path (records and computed checks; no agent runs, by its own statement); read with the agent archetype's rule that the kind of evidence is stated at once.
- **Earlier revisions:** F152, follow-up bundle #600. None of the listed features.
- **Central question (reader's statement):** Of several questions the last result raised, which is worth investigating next, and what can decide that before a single run is made?
- **Answer (reader's statement):** Each idea is written as a draft specification and passed through four checks the build computes (runnable in this laboratory, falsifiable, within budget, new relative to an archive of answers) and a rule declared in advance that reads one named judgement; the proposers' self-ratings are kept and read by nothing, and the most confidently rated idea (spin) is the one the laboratory cannot run. The slow throw is selected, and every decision goes into a digest-chained archive that finds an edit or removal that breaks its chain, but not a removed last entry or a full recomputation.

### 1. Introduction

No finding. The opening starts where the specification lesson left the
reader ("A good answer raises more questions than it settles. Is the angle
lower still for a faster throw? ... What would spin do?"), states the
temptation it will replace ("The usual answer is the proposer's own sense of
the idea ... That sense is worth hearing, and it is not evidence"), and names
the kind of evidence at once: written examples, checks computed by the build,
"No language model proposed, rated, or chose anything here".

### 2. Language

**Finding 2.1**
- **Weakness:** Ambiguous reference (which entry was removed).
- **Evidence:** "The archive, and what it finds": "and deletes the entry of the idea that was deferred in favour of the selected one". Three ideas were deferred "ranked below the selected idea" (replication, middle-throw, fast-throw); the result table ("entry 6 stands at position 5") shows that it is entry 5, middle-throw.
- **Action (A):** Name it: "and deletes the entry of middle-throw, the equal idea deferred in favour of the selected one".
- **What stays:** The tampered table, the claim and its scope.
- **Priority:** optional. **Status:** confirmed.

The prose is otherwise varied and exact ("If the rule were chosen after
seeing which idea it favours, it would be a ranking of the chooser's
preferences with extra steps").

### 3. Physical intuition

No finding. The physics enters where it must: the slow throw's hypothesis
gives its reason in physical terms ("the drag at launch is under a fifth of
the weight, so the ball hardly notices the air"; checked: with the
laboratory's ball, `projectile_lab.py` l. 32 to 34, drag at 10 m/s is about
0.19 of the weight), and the self-rating section gives the idea before the
rule ("the check is evidence and the rating is a prediction of the check").

### 4. Mathematics

No finding. The two quantitative rules are derived in words where they are
used: falsifiability as a bound inside the range by one resolution from each
end ("'Below sixty degrees' for angles that stop at sixty is met by every
bracket"), and the run count from the route's procedure, which exercise 3
makes the learner compute by hand (checked: five halvings, 9 + 10 + 3 = 22).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** The function behind a learning outcome is named and not shown.
- **Evidence:** Code, "The archive": "`add` chains each entry to the one before; `verify_archive` recomputes every digest and reports what does not match." Only `Archive` (with `add`) is shown. The outcome "say which edits and removals its check finds and which it cannot", the tampered table and its claim all rest on `verify_archive` (`src/pbc/research/ideas.py` l. 290 to 322), whose four checks (position, idea digest, chain, own digest) and whose docstring on what it cannot find are on no part of the page.
- **Action (B):** Show `verify_archive` whole after `Archive` (33 lines, all of them the method), or an exact selection of its loop.
- **What stays:** `Archive`, `falsifiable`, `runs_needed`, `select`, shown whole: they are the method and are well chosen.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

No finding. Figure 1 (conceptual) answers the one question it names, where the
self-rating goes, with a single dotted path that bypasses the rule
(screenshot `RR1-desk-02`); Figure 2 is in the current figure form, its
markers are told apart by shape as well as colour, and the sentence after it
reads it ("The computed checks cannot tell them apart"). Its status word:
group finding G8.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** The prediction moment points past the answer.
- **Evidence:** "Seven candidates": "Before reading the table, look at the proposers' ratings below it and decide: which ideas will the checks remove". The ratings table stands below the assessment table that answers the question, so the reader must pass the answer to reach what the prediction needs; on a phone the assessment table is 643 px of scrolling in between.
- **Action (C):** Put the self-ratings table before the assessment table (the order of the executed tables only).
- **What stays:** Both tables, the question, the interpretation paragraph.
- **Priority:** desirable. **Status:** confirmed (order on the page).

The kinds are clear (the run count "is a prediction made from the route's
procedure", checked by one execution "not as part of the selection"), and
the limits are scoped where they apply ("Falsifiable is necessary, not
sufficient").

### 8. Exercises

No finding. Each tests a central idea and they differ in kind: repairing an
unfalsifiable prediction (and seeing that the check accepts a weak repair),
recording a second decision in an append-only archive, and counting runs
before running.

### 9. Connections

No finding in the text. It takes the laboratory and the answered questions
from the specification lesson by name, points to RR3 for novelty
(assumption 2), and hands the selected question to RR2 with the reason ("now
needs a plan: hypotheses, baselines, a budget, and tests the search never
sees"). The path introduction's sentence on RR1 holds. Navigation: G1.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The verdict column is cut at desktop width.
- **Evidence:** The assessment table is 811 px wide in a 793 px column at 1280 px; the header "decision" is clipped at its right edge (screenshot `RR1-table.png`). On a phone the column is off-screen (G4).
- **Action (C):** Narrow the table (for example "author" and "colleague" in the proposer column, whose long values wrap to three lines), recording the executed-output diff.
- **What stays:** Every value and decision.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 18 % of the height, figures 4.8 %; the order on screen is the
order of the argument.

**Reading pleasure:** high. The page reads like an argument with a
counterintuitive turn (the idea everyone would pick is the one that cannot
run) and short, purposeful listings; what hurts is only the two wide tables
around the prediction moment.

**Keep:** the opening ("That sense is worth hearing, and it is not
evidence"); the evidence-kind paragraph; "Why a self-rating is kept and not
used"; the rule whose signature has no argument for a rating; the honest
paragraph on the two changes the archive cannot find; the solution to the
self-check ("averaging would let confidence buy back an idea that cannot be
run"); exercise 1's two repairs.

---

## RR2, From a question or publication to a research plan (`site/lessons/mechanics/23-from-question-to-research-plan/`)

- **Slot:** RR2, path position 2 of 8.
- **Archetype:** method lesson of an agent path (scripted route, no model, by its own statement).
- **Earlier revisions:** F152. None of the listed features.
- **Central question:** Before a replication or an original investigation runs, what has to be fixed so that its result can count?
- **Answer:** A research plan that adds to the specification a positive control, a method baseline, a withheld test, success criteria and stopping conditions, frozen by its digest before the first run; a plan without withheld tests or stopping conditions is refused, both plans complete and are supported (replication 40.312 to 40.938 degrees, slow throw 43.750 to 44.375 degrees), and a plan changed after its result is reported as a deviation.

### 1. Introduction

No finding. The first paragraph takes the two investigations from RR1's
archive and asks the lesson's question; the second says what a specification
leaves open ("It does not say how anyone would know that the search found the
right answer, other than by the search's own record"); the evidence kind
follows in one paragraph.

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic transition.
- **Evidence:** After the original plan's table: "Answering the question in advance: a failed control would have meant ...". The question was asked in advance; the answer comes after the table.
- **Action (A):** "The question asked before the table has this answer: ...".
- **What stays:** The three answers.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The parts of a plan are each given the failure they guard
against before the code ("If the route misses a known answer, a verdict about
the unknown one means nothing"), and "Two refusals carry most of the weight"
says why two parts matter most.

### 4. Mathematics

No finding. The only arithmetic (the plan's budget at its largest, the
grid spacing of 2.11 degrees, the withheld test's 33 points at an eighth of
the resolution over four degrees) is stated where it is used; checked.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Long listing under a sentence that promises a short rule (input validation on the page).
- **Evidence:** "What makes a test withheld": "The rule is short." It is followed by `_withheld` whole, 85 lines (2 050 px on a phone), of which the rule is a few lines (`used = {numerical.value}`, `used.add(numerical.value / 2.0)`, `if withheld.numerical in used`); the rest is checking types, names and bounds and composing messages.
- **Action (B):** An exact selection of the docstring, the lines that build `used`, and the `in used` refusal, with the bounds and budget checks behind the Source link.
- **What stays:** The rule, the refusal message the table quotes ("is not withheld: the route uses dt = 0.002").
- **Priority:** desirable. **Status:** confirmed (the listing as rendered).

**Finding 5.2**
- **Weakness:** Long orchestration listing.
- **Evidence:** `execute` whole, 77 lines (1 858 px on a phone), including a construction of a control specification with an Issue reference in a comment ("(Issue #606)"). What the sentence above it names is the order of the stages and that the record says whether the plan executed is the frozen one.
- **Action (B):** An exact selection of the control and its stop (`if not control.passed and plan.stop_if_control_fails`), the withheld loop, and the criteria and verdict lines.
- **What stays:** The stages and their order, the verdict rule.
- **Priority:** desirable. **Status:** unconfirmed.

`_stopping` (29 lines) is mostly validation too, and its docstring already
carries the reason; an exact selection of the docstring and the return would
do (optional, same class). The two plan regions, `seen_by_the_search`,
`moved_prediction` and the exercise functions are short and are the point.

### 6. Figures

**Finding 6.1**
- **Weakness:** The figure does not show what its caption reads from it.
- **Evidence:** Figure 2 caption: "the withheld test ... peaks inside the route's bracket (the band) in both plans. The bracket lies below the bound in the replication and above it at the slow throw." The angle axis spans 20 to 60 degrees in a plot about 200 px wide; the band (0.6 degrees) is a hairline, the 33 withheld triangles merge into one red blob at the top, and the bound line nearly touches the band (screenshot `RR2-fig2.png`).
- **Action (D):** Same values, with a second panel (or an inset) of each plan zoomed to a few degrees around the maximum, where band, bound and withheld peak are told apart; record before and after.
- **What stays:** The full-range panels, the caption's conclusion, the alt text's facts.
- **Priority:** desirable. **Status:** confirmed.

Figure 1 is clear; its labels "passed" and "failed: stop" nearly touch below
"positive control" (optional, D).

### 7. Experiments and results

No finding. Each plan's table is followed by a verdict and what it means; the
replication's limits are stated where they apply ("That the runs are
identical shows that the published record is complete enough to repeat ...
Neither shows that the simulated ball behaves like a real one"); the
deliberate moment before the original plan's table asks the right question.

### 8. Exercises

No finding. Exercise 1 asks for a prediction before the run and its answer
("undecided ... not a failure of the plan") teaches the resolution of a
verdict; exercise 2 shows the cost of a wrong control. They test the plan's
parts and differ in kind.

### 9. Connections

No finding. It names what it takes from RR1 (the selected and the deferred
idea, with the archive entry numbers in the plans' sources) and from the
specification lesson, and hands on to RR3 with the open question ("Whether
anyone has answered it before"). The path introduction's sentence holds.

### 10. The rendered page

No further finding. Code is 36 % of the height, almost all of it the three
long listings of 5.1 and 5.2; the order on screen is the order of the
argument; three tables scroll a little at 375 px with their first columns
visible (G4).

**Reading pleasure:** good in the prose (the deviation section, with "The
sharper claim may well be true. It was not tested by a plan written before
the result"), interrupted in the middle by three long validation and
orchestration listings that the learner has no reason to read line by line.

**Keep:** "Two refusals carry most of the weight"; the subtle third refused
plan and its explanation; the replication's honest scope; "A deviation", the
best moment of the lesson; the self-check on what an identical replication
shows; exercise 1's "undecided" as a result.

---

## RR3, Literature, novelty assessment, and evidence maps (`site/lessons/mechanics/24-literature-and-evidence-maps/`)

- **Slot:** RR3, path position 3 of 8.
- **Archetype:** method lesson of an agent path; an agent is involved (the annotator is the coding agent that wrote the lesson), so the provenance rule applies in full.
- **Earlier revisions:** F152, follow-up bundle #600. None of the listed features.
- **Central question:** What does the existing literature say about each of three claims, and can a search show that nobody has answered the slow-throw question?
- **Answer:** Read with the assumptions they hold under, two passages support the replication, six from four lessons contradict the scaling guess, and none decides the slow throw; a lexical retrieval finds every deciding passage of the replication but 1 of 6 for the guess (recall 0.17), so an empty search shows only that this corpus, searched this way, holds no answer, never that the claim is new.

### 1. Introduction

No finding. Three claims and two named habits ("One is to count a source as
support because it mentions the right quantity. The other is to take a
search that found nothing as a finding"), then the provenance at once and
exactly: who read the passages, when, that no person and no second annotator
checked them, and what the build does and does not do. This is the clearest
statement of an agent's role in the group.

### 2. Language

**Finding 2.1**
- **Weakness:** A key in the tables and the figure that the prose never gives.
- **Evidence:** The prose calls the third claim "the scaling guess" throughout; the retrieval table, the review log, the evidence map and the third panel of Figure 2 call it "no-change" (screenshot `RR3-desk-07`). The reader must work out that they are one claim.
- **Action (A):** Give the key once where the guess is introduced ("the scaling guess, `no-change` in the tables").
- **What stays:** The keys in the executed tables and the figure.
- **Priority:** desirable. **Status:** confirmed.

**Finding 2.2**
- **Weakness:** Project-internal reference in the provenance.
- **Evidence:** "the coding agent that wrote this lesson (Claude Opus, the implementer of F152)". A learner does not know what F152 is.
- **Action (A):** "(Claude Opus, the coding agent of the feature that added this lesson)", or the model name and date alone.
- **What stays:** The model, the date, the statement that no person annotated.
- **Priority:** optional. **Status:** confirmed.

### 3. Physical intuition

No finding. The physics of the labels is made concrete before the rule: "A
passage about the throw without air says that the best angle is forty-five
degrees, and it is right; a claim about the throw with drag is about another
model", and the asymmetry of general claims is explained with one ball.

### 4. Mathematics

No finding. TF-IDF and the cosine are described in words before the code
("weighs each word ... by how rare the word is", "how closely the two sets of
weights point the same way"), and recall is defined where it is used.

### 5. Displayed code

No finding. Three blocks, each the method: one `Passage` with its reading,
`label` (assumptions first, then the bound, the logic the tables apply), and
`retrieve`; 13 % of the page. The exercise selections show only the new
statement and query.

### 6. Figures

**Finding 6.1**
- **Weakness:** A conceptual diagram that leaves out one of the three labels.
- **Evidence:** Figure 1 shows "supports", "insufficient" and "no label yet", not "contradicts", although the three labels are the lesson's first distinction; the label "insufficient" touches its arrow (screenshot `RR3-fig1.png`).
- **Action (D):** Same diagram with a third passage under the claim's assumption whose bound excludes it ("contradicts"), labels clear of the arrows (Diagram Design, principle 5).
- **What stays:** The register source and the proposal branch, the caption's point.
- **Priority:** optional. **Status:** confirmed.

Figure 2 answers its question and the paragraph after it reads it precisely
(why the guess's passages rank low). Its status word: G8.

### 7. Experiments and results

No finding. Each result has a prediction moment or a reason before it ("Before
reading on, decide: does the passage support the claim, contradict it, or
neither?"), and its meaning after it; the agreement of 36 of 36 labels is
read for what it is ("a check of consistency between two records by one
annotator, not of correctness"); the slow-throw conclusion is narrow and
exact.

### 8. Exercises

No finding. Exercise 1 shows that a label belongs to the pair of claim and
passage; exercise 2 improves the recall and then warns that tuning the query
to the known answer says little about the next claim. Both test the central
idea.

### 9. Connections

No finding. It takes RR2's two claims by name and the projectile lesson's
guess; it quotes RR4's baseball claim as a "related throw", which a path
reader meets one lesson later, and says so plainly. The path introduction's
sentence holds. Navigation: G2 (Next goes to RR6).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A table whose one informative row is buried in repeated cells.
- **Evidence:** The review log (1 341 px at 1280, 1 740 px at 375): nine of its ten rows repeat "retrieval baseline", "quotation checked against its page", "annotated by one annotator, not independently checked"; the row the text is about (the paper "awaiting human review") is the last.
- **Action (C):** State the constant columns once in the caption and keep the varying ones (claim, source, label), with the proposal row apart; record the executed-output diff.
- **What stays:** Every status, the proposal row, the paragraph after it.
- **Priority:** desirable. **Status:** confirmed.

Balance: code 13 %, figures 5.5 %; the page is table-heavy (seven tables),
and on a phone five of them scroll (G4).

**Reading pleasure:** high: two temptations named in the opening and
answered in the conclusion ("answered by its own plan for the simulated
ball, anticipated in direction by the projectile lesson, and not found
decided in a corpus whose limits are stated"); the long tables are the only
drag.

**Keep:** the provenance paragraph; the three causes of an insufficient
passage; the asymmetry of a general claim; "That is not 'new'"; the measured
recall as the condition of an empty search; the review-log paragraph on two
statuses kept apart; the self-check on "to our knowledge".

---

## RR4, Automated analysis pipelines (`site/lessons/mechanics/10-automated-analysis-pipelines/`)

- **Slot:** RR4, path position 4 of 8 (also a lesson of the mechanics course; the curriculum's slot title is "Reproducible and resumable research pipelines").
- **Archetype:** model or simulation (the throw) and measured-data investigation (the flume) as the material of a method lesson; no agent and no model, as the data card states ("No-LLM path"), so the provenance rule needs nothing beyond that.
- **Earlier revisions:** F47, F62, F63, F117, F153 (the resumable pipeline). None of the listed features.
- **Central question (as the page frames it):** How is an analysis made to give the same answer every time it is asked, to say so when it does not, and to resume after a stop without joining two analyses?
- **Answer:** As a reusable function swept over a parameter, with propagated uncertainty checked by Monte Carlo, a report compared at its shown precision with a committed expectation, the scatter of repetitions (0.01 mm) reported beside the effect of a choice (the window moves the RMS elevation by 36 standard errors), and stages recorded as states with digests, so that only an untouched state written by the same code with the same choices resumes, and the failed branch and the false hypothesis stay in the ledger.

### 1. Introduction

**Finding 1.1**
- **Weakness:** Roadmap paragraph; a method question named "physical"; the question of the second half absent.
- **Evidence:** Introduction, first paragraph: "The physical question of this lesson is how to make an analysis that answers the same way every time it is asked"; second paragraph: "The answer has four parts, and the lesson builds each on two problems. An analysis is a function ... Its result carries an uncertainty ... Its numbers are collected in a report ... The build then regenerates the report". The resumable pipeline, failed branches and lineage, which the path introduction and the fifth outcome give as the lesson's point for this path, are not mentioned before their section.
- **Action (A):** Keep the first paragraph's situation, call the question what it is (a question of method), and replace the four-part list by one sentence that adds the second half's question (how a restarted analysis knows it continues the first, and keeps the branches that failed).
- **What stays:** The third paragraph (the two problems and what the second shows), all sections.
- **Priority:** desirable. **Status:** unconfirmed.

### 2. Language

**Finding 2.1**
- **Weakness:** Undefined term.
- **Evidence:** "A pipeline that can stop and resume": "it is built on the records of the evidence contract: each stage run is an attempt in a ledger". "The evidence contract" is named nowhere else on the page or in RR1 to RR3.
- **Action (A):** "built on the project's evidence records" (the three bold terms that follow already define what is needed), or one clause saying what the contract is.
- **What stays:** The definitions of attempt, artifact, claim and digest.
- **Priority:** desirable. **Status:** confirmed.

The data card's "this spike" and "F74": G7.

### 3. Physical intuition

No finding. The first-order propagation is given as a picture ("replaces the
function by its tangent at the input") and the period resolution as a
property of the window ("a window of 9 s can tell two periods apart only if
they differ by about 0.25 s"; checked: T²/L = 1.5²/9 = 0.25 s). The physical
cause of the window effect is left open honestly, with candidates (see 6.2).

### 4. Mathematics

No finding. The two display equations are motivated and fit at 375 px; the
5 % scatter of a standard deviation from 200 draws is right (1/√398).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Drawing code on the page.
- **Evidence:** `draw_range_sweep` (30 lines) between the claim and Figure 1, `draw_window_sweep` (18 lines) before Figure 2. Neither computes anything the text does not state (the band is ± the propagated sigma; the scaling to mm). The page itself links `draw_branch_shifts` for Figure 3, the right form.
- **Action (B):** `source_link(..., figure=True)` for both.
- **What stays:** Figures, captions, alt texts.
- **Priority:** desirable. **Status:** confirmed (the listings as rendered).

**Finding 5.2**
- **Weakness:** Table formatting on the page.
- **Evidence:** `monte_carlo_check` (17 lines), `projectile_report` (13), `flume_report` (22), `window_table` (21), `model_comparison` (29): each is mostly an `experiment.table(...)` call whose caption string the rendered table repeats directly below. The computing lines are few: `analysis.monte_carlo(best)`, `check_report(...)`, the `repetition_results`/`estimate`/`period_resolution` calls, `spread = ... max() - ... min()`, the `agreement` and `rel_diff` lines.
- **Action (B):** Exact selections of those lines, the table calls behind the "Full function" link.
- **What stays:** `sweep`, `differences`, `range_with_uncertainty`, `State`, `window` (with its guard), the selections of `problems` and `fork`, and the exercise functions: they are the method.
- **Priority:** desirable. **Status:** confirmed.

**Finding 5.3**
- **Weakness:** Hidden transformation (the measurement processing is never shown).
- **Evidence:** The measured results rest on `flume_analysis.rms_elevation` (RMS about the mean inside the window, NaN skipped) and `wave_period` (Hann window, zero-padded spectrum, strongest line), `src/pbc/data/flume_analysis.py` l. 40 to 59. The page shows only the wrappers that call them through `repetition_results`; the Hann window and the padding, on which "the five agree because they are below [the resolution]" depends, are stated nowhere (Limits mentions "the spectral window" as unvaried).
- **Action (B):** Show `rms_elevation` and `wave_period` whole (about 20 lines) in place of the table code of 5.2.
- **What stays:** The table of repetitions and the paragraph on the period resolution.
- **Priority:** desirable. **Status:** unconfirmed.

### 6. Figures

**Finding 6.1 (SCIENTIFIC)**
- **Weakness:** Caption and alt text that contradict their figure.
- **Evidence:** Figure 1 caption: "With drag the range is lower and its maximum lies at a smaller angle than without"; alt: "A solid curve for the throw with drag lies below it, with a maximum at a smaller angle." The figure is drawn on the coarse grid of 15 to 75 degrees in steps of 10, where the drag curve's highest point is at 45 degrees (62.41 m against 61.08 m at 35); the text above says so ("The maximum of the coarse grid is at 45 degrees"), and the shift to 42.5 degrees comes from the fine sweep, which the figure does not show (screenshot `RR4-figs.png`).
- **Action (B):** Restore the caption and alt text to what the figure shows (the range lower at every angle; the shift of the maximum found by the fine sweep, not visible on this grid), or, class D, mark the fine sweep's best angle on the figure with the same values.
- **What stays:** The claim "to 42.5 degrees on the grid", the table, the curves.
- **Priority:** necessary. **Status:** confirmed (the drawn curve and the sentence above it).

**Finding 6.2**
- **Weakness:** The measurement is never seen (a measured part without its first observation).
- **Evidence:** "Measured waves": the five repetitions of the flume are reduced to RMS numbers before the reader has seen a wave; the window effect is then explained by "a wave train that is still building up, reflections from the ends of the flume" without a picture of the record, although the record is the committed sample and a plot of it would show what the window cuts.
- **Action (D):** A figure of the surface elevation at gauge 5 against time, the five repetitions with the window of 5 to 14 s and the window ends of the sweep marked, from the committed sample, status `processed` as the card gives it, placed at the start of the measured part.
- **What stays:** Every number, the claims, the order of the processing.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 6.3**
- **Weakness:** Figure source link above its figure.
- **Evidence:** "Figure source of draw_branch_shifts" stands between the claims table and Figure 3 (`index.qmd` l. 510, before the figure cell at l. 514); everywhere else on the path it is under the figure.
- **Action (B):** Move the `source_link` cell below the figure.
- **What stays:** The link and the figure.
- **Priority:** optional. **Status:** confirmed.

Older form of Figures 1 and 2: G5. Credit over the axis label in Figures 2
and 3: G6.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** A result without its question (an output that appears from nowhere).
- **Evidence:** After the `fork` listing, an output line: "refused: window read window, which end-11 changes: it cannot be shared; fork before it". No sentence says that the cell tries to fork a branch "end-11" after the window stage; "end-11" is named nowhere else. At 1280 px the line also runs past the column.
- **Action (A):** One sentence before it: what is tried (a branch with the window to 11 s sharing the window stage of main) and what the learner should expect.
- **What stays:** The output.
- **Priority:** desirable. **Status:** confirmed.

**Finding 7.2 (SCIENTIFIC)**
- **Weakness:** An interpretation wider than its evidence.
- **Evidence:** After the model comparison: "The difference in millimetres is smaller than the change from the window, so the data show that the runs are slightly low, and do not say by how much." The comparison is made in one window (the claim's scope says "window as stated"); that the sign holds in the other windows is not shown, and "smaller than the change from the window" argues for less certainty about the sign, not more.
- **Action (A):** Scope the sentence to the window used ("in this window the runs are slightly low; the window moves the measurement by more than the difference, so how low depends on the choice"). To be checked: the sign of the run-minus-measurement difference at the other window ends of the sweep (implementation).
- **What stays:** The claim label, its scope, the table.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.3**
- **Weakness:** Two uncertainties side by side, not reconciled.
- **Evidence:** The data card states "the expanded uncertainty of the sample mean at 95 % confidence (0.32-0.56 mm at gauge 5 over the first 30 s)"; the page then reports a standard error of 0.01 mm and comparisons in "standard errors" of 12 to 21. A physics reader will ask why the card's uncertainty does not enter.
- **Action (A):** One sentence on what the card's uncertainty describes (the elevation sample by sample) and why it is not the uncertainty of an RMS over 9 s, or that it is left out. To be checked: how the card's per-sample uncertainty propagates to the RMS of a window (mathematics, source paper).
- **What stays:** The numbers, the Limits paragraph on the standard error as a lower bound.
- **Priority:** optional. **Status:** unconfirmed.

The rest is well done: the Monte Carlo difference read against its own
scatter, the window effect read as the dominant uncertainty, the deliberate
moment before the resume table, and the negative result kept "next to the
claim that holds".

### 8. Exercises

**Finding 8.1 (observation)**
- **Weakness:** An exercise whose answer is fixed by construction.
- **Evidence:** Exercise 1, "A better instrument": first-order propagation is linear in σ_v, so the ratio is 0.50 by the formula the learner has just read; the exercise does not test where first order stops (assumption 2 names large uncertainties and correlated inputs, and the Monte Carlo run is the check).
- **Action (E):** Consider asking instead for the speed uncertainty at which the propagation and the Monte Carlo spread part by more than the Monte Carlo's own scatter.
- **What stays:** Exercises 2 and 3, which test the report and the resume and are good.
- **Priority:** optional. **Status:** unconfirmed.

### 9. Connections

**Finding 9.1**
- **Weakness:** Vague references that do not hold on the path.
- **Evidence:** "from the tests of the earlier lessons" (Assumptions, 5), "the closed form of the earlier lessons", "the earlier lesson on drag", "the closed form that the earlier lesson checked the simulation against". For a reader of the path, the earlier lessons are RR1 to RR3, none of which tests the stepper or gives the drag-free closed form.
- **Action (A):** Name the lessons meant (the projectile lesson for drag and the closed form; the lesson on verifying scientific code for the tests).
- **What stays:** The sentences' content.
- **Priority:** desirable. **Status:** confirmed.

**Finding 9.2**
- **Weakness:** Sequence not connected (what the path established is used without being named).
- **Evidence:** "A pipeline that can stop and resume" defines a digest from scratch ("A digest is a fingerprint of a file's bytes") and builds a ledger of attempts, while a path reader has just used digests twice: RR1's archive chained by digest and RR2's plan frozen by its digest, with a deviation reported when the executed plan differs. The page names neither, and nothing ties the flume to the tennis-ball investigation that RR1 to RR3 and RR6 follow.
- **Action (A):** One sentence in that section: a stage's state is held to its digest as RR2's plan was held to its frozen digest, and a resume refused for a changed choice is the pipeline's form of RR2's deviation. Keep the definition for readers of the mechanics course.
- **What stays:** The section, its definitions, the mechanics-course reading.
- **Priority:** desirable. **Status:** unconfirmed.

RR5 opens from "the lesson on verifying scientific code" and does not name
RR4 either; no forced link is proposed. Navigation: G1, G2.

### 10. The rendered page

No further finding. The longest page of the group (28 512 px at 1280,
41 088 px at 375): code is 33 % of the height (items 5.1 to 5.3), the window
result appears twice (Figure 2 with its table, Figure 3 with its table, the
second acknowledged as "the result of the window sweep above, now with its
lineage"), and five tables scroll at 375 px, the data card's artifact table
at 699 px (G4).

**Reading pleasure:** mixed. The resumable half reads well (the dangerous
step is the resume, not the stop; "A ledger without the failure would make
the remaining windows look chosen in advance"), and the window result is a
genuine surprise; the first half reads like a tour of report code, with five
table-recording functions and two drawing functions between the reader and
the results, and the measurement itself is never seen.

**Keep:** the self-check and its solution (a matching expectation shows
stability, not correctness); the Monte Carlo difference read against its own
scatter; the window sweep against the standard error, "too confident by that
factor"; "Resuming is the dangerous step, not stopping"; the resume table
with its prediction moment; the failed hypothesis kept in the ledger;
exercise 3's "A correction is a choice, and a changed choice is a new
branch".

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| Group | G6 data credit printed over the x-axis label (RR4 Figs 2, 3), in `add_credit` | D, central | necessary | none |
| Group | G7 "this spike", "F74" in the rendered data card | A, central | desirable | none |
| Group | G8 "simulated"/"Simulation" for computations over records (RR1 Fig 2, RR3 Fig 2 and header) | E | optional | none |
| Group | G9 stock sentence "The diagram is a sketch and computes nothing" and "We began with ..." across RR1 to RR3 (and RR6, RR7) | A | optional | none |
| Group | G1 to G5 known site findings (course count, strand navigation with RR3 Next = RR6 and RR4 Previous/Next off the path, phone opening, wide tables with cut captions, older figures in RR4) | central | as recorded before | none |
| RR1 | 5.1 `verify_archive` named, not shown | B | desirable | none |
| RR1 | 7.1 prediction asks for the ratings table that stands below the answer | C | desirable | none |
| RR1 | 10.1 assessment table clipped at 1280 px ("decision") | C | desirable | none |
| RR1 | 2.1 which entry was removed | A | optional | none |
| RR2 | 6.1 Figure 2 cannot show band, bound and withheld peak | D | desirable | none |
| RR2 | 5.1 85-line `_withheld` under "The rule is short" | B | desirable | none |
| RR2 | 5.2 77-line `execute` | B | desirable | none |
| RR2 | 2.1 "Answering the question in advance" | A | optional | none |
| RR3 | 2.1 "no-change" key vs "the scaling guess" | A | desirable | none |
| RR3 | 10.1 review log of repeated cells | C | desirable | none |
| RR3 | 6.1 diagram omits "contradicts" | D | optional | none |
| RR3 | 2.2 "the implementer of F152" | A | optional | none |
| RR4 | 6.1 Figure 1 caption and alt claim a shifted maximum that the coarse-grid figure does not show | B (or D) | necessary | SCIENTIFIC, confirmed (visible on the page) |
| RR4 | 7.2 "the data show that the runs are slightly low" beyond one window | A | desirable | SCIENTIFIC, unconfirmed: check the sign at the other window ends |
| RR4 | 5.2 table formatting on the page (five functions); 5.1 two drawing listings; 5.3 the RMS and period functions never shown | B | desirable | none |
| RR4 | 1.1 roadmap opening, "physical question", resumable half not in the opening; 9.1/9.2 vague "earlier lessons", no tie to RR1/RR2 digests | A | desirable | none |
| RR4 | 6.2 the wave record never shown | D | desirable | none |
| RR4 | 7.1 unintroduced "end-11" output; 7.3 card uncertainty vs standard error | A | desirable / optional | 7.3 unconfirmed check of the propagation |

Recurring patterns: in RR1 to RR3 the prose, the provenance statements and
the prediction moments are strong, and the findings are of display and order;
the code weight is concentrated in RR2 (validation and orchestration
listings) and RR4 (table and drawing code, the older F47 half). RR4 is the
lesson of the group that most needs work: it was written for the mechanics
course and extended for the path, and its opening, references and figures
still read as the mechanics lesson.

---

# F160 assessment: the method path "Reproducible research with agents" (autonomous-research), part 2 (RR5 to RR8)

Draft records, 2026-12-09, against the rubric draft of 2026-12-09 (sections
0 and 0b govern). Read-only: nothing in the repository was changed.

**Which lessons, in which order.** `site/curriculum.yaml` lists the path
`autonomous-research` ("Reproducible research with agents") with eight core
slots in this order of `position`: RR1 (1) generating and selecting research
ideas, RR2 (2) from a question or publication to a research plan, RR3 (3)
literature and evidence maps, RR4 (4) reproducible and resumable research
pipelines, RR5 (5), RR6 (6), RR7 (7), RR8 (8, product capstone), and an
extension R5 "Agent-driven materials discovery" (position 9,
`extension: true`, planned, no lesson). Part 2 is the last four core lessons,
assessed in that order:

| Slot | Page title | File |
|---|---|---|
| RR5 | Three reviewers for one piece of code | `site/lessons/agents-llm/03-three-reviewers/` |
| RR6 | Discrepancies, ablations, and follow-up experiments | `site/lessons/mechanics/25-discrepancies-and-follow-up-experiments/` |
| RR7 | Independently checkable reports and research memory | `site/lessons/mechanics/26-checkable-reports-and-research-memory/` |
| RR8 | Capstone: the Scientific Research Workspace | `site/lessons/agents-llm/26-scientific-research-workspace/` |

Path neighbours used for item 9: RR4 (`mechanics/10-automated-analysis-pipelines`)
before RR5; RR8 is the last core lesson (R5 is planned only). The path
introduction is `site/courses/autonomous-research/index.qmd`, generated from
`site/introductions/autonomous-research.yaml` (read in both forms).

**How the pages were read.** The published pages (built from commit
`094f0c1`, as their "Run this experiment" boxes state) were fetched with curl
and read as rendered text (executed tables, transcripts, claim labels,
captions, data cards, header and footer). Full-page screenshots were taken
with Playwright (Chromium) at 1280 px and 375 px and read in clipped parts
(every figure at both widths, the phone opening, a phone data card, the phone
vote table of RR5, the phone equation of RR8). A probe measured page height,
listing height, figure height, table height, and every table or display
equation that scrolls sideways at 375 px. Sources: each `index.qmd`, the
excerpted functions in `src/pbc/mechanics/experiments/`
(`scientific_review.py`, `discrepancies_and_follow_up_experiments.py`,
`checkable_reports_and_research_memory.py`), `src/pbc/verification/checks.py`,
`src/pbc/products/research_workspace/firas.py`, the three replay fixtures of
RR5, and `site/atlas.yaml`.

**Measured page balance** (code = height of all `pre` blocks; in RR5 this
includes the recorded model messages of the three transcripts):

| Lesson | Height 1280 / 375 px | Code blocks / lines | Code share 1280 / 375 | Figures, share 1280 | Tables: number, share 1280 / 375 | Scrolls sideways at 375 px |
|---|---|---|---|---|---|---|
| RR5 | 23 054 / 36 240 | 38 / 244 | 34 % / 25 % | 2, 2.7 % | 2, 3 % / 4 % | 2 tables |
| RR6 | 17 345 / 28 946 | 9 / 92 | 15 % / 9 % | 2, 5.3 % | 6, 15 % / 22 % | 3 tables |
| RR7 | 17 111 / 31 698 | 8 / 78 | 12 % / 7 % | 2, 5.3 % | 7, 24 % / 38 % | 6 tables |
| RR8 | 36 314 / 62 638 | 15 / 168 | 13 % / 7 % | 2, 3.3 % | 12, 18 % / 26 % | 12 tables, 1 equation |

RR5's three transcripts take 3 581 px on desktop (16 %) and 7 197 px on a
phone; RR8's three data cards 8 195 px (23 %) and 17 479 px (28 %).

**Earlier revisions under the principles.** None of the four has a revision
by F115, F116, F165 to F169, F175, F176, or F171. RR6 (F154, 2026-11-22), RR7
(F154) and RR8 (F155 part 3, 2026-11-29) were written after F116 (2026-11-19),
so under the authoring rubric, but were not revised under it. RR5's first half
dates from Issue 88 (2026-10-10); its second half ("Roles, a human step, and
checks instead of votes") was added by F153 (2026-11-21).

---

## Group and site findings

Recorded once; each lesson record names only the instance that hurts there.

**Known site findings, seen again (one line each).**

- **S1, header course count.** A path lesson living in a subject strand shows
  a course count: RR5 "Classical mechanics, lesson 47 of 56", RR6 "48 of
  56", RR7 "49 of 56", RR8 "Electromagnetism, lesson 15 of 15" (a product
  capstone of a method path shown as the last lesson of the EM course).
- **S2, Previous/Next follow the strand order, not the path.** RR5:
  Previous "A counterexample hunter", Next "An agent that designs the
  measurements" (path: RR4, RR6). RR6: Previous "Literature, novelty
  assessment, and evidence maps" (RR3; path: RR5); Next RR7, correct. RR7:
  Next "Random walks and diffusion" (path: RR8). RR8: Previous "Capstone: the
  Autonomous Physics Lab", Next "Capstone: the System Discovery Lab" (path
  previous: RR7). Sentences checked against the path: RR7's "as in the
  previous lesson's worked example" and its claim label "the two logs of the
  previous lesson" mean RR6, which is both the path's and the pager's
  previous: correct. RR5's "the gallery of faulty steppers of the earlier
  lesson" means Verifying scientific code, which is not on the path (RR5,
  finding 9.1).
- **S3, wide tables at 375 px, caption inside the scrolling box.** Instances
  that hide the column the conclusion reads: RR5's vote table (the column
  "recomputed checks, all three" off-screen, caption cut, screenshot
  `crops/RR5-phone-vote.png`); RR6's ablation table (646 px in 318 px, the
  verdict column off-screen); RR8's rows of the reproduction (616 px, "claim
  status" off-screen).
- **S4, the opening far down on a phone.** The first paragraph starts at
  2 214 px (RR6) to 2 526 px (RR8).
- **S5, older figure style.** Only RR5's Figure 1 (`figsize=(6.4, 3.6)`, hex
  colours); RR5, 6.1.

**New group and site findings.**

**G1, data cards shown in full (central).**
- **Weakness:** A generated block dominates the page.
- **Evidence:** RR8 shows three data cards unfolded (Dataset, Source,
  Licence, Attribution, Calibration, Masks, Uncertainty, and an artifacts
  table each): 8 195 px of 36 314 px on desktop, 17 479 px of 62 638 px on a
  phone (`crops/RR8-phone-card.png`). Two of them stand back to back between
  the heading "The original track: the coil-loss follow-up" and the first
  sentence about the experiment (5 500 px on desktop, about 12 000 px on a
  phone). The figure captions already carry a folded "Full provenance".
- **Action (B, central):** Have `data_card` render the Dataset and Source
  lines open and the rest in a disclosure, as the figures' "Full
  provenance" already does.
- **What stays:** Every field of every card, the attribution, the "No-LLM
  path" statement.
- **Priority:** desirable. **Status:** confirmed (measured).

**G2, an atlas concept name that does not fit a lesson (central).**
- **Weakness:** Terminology that does not match the page.
- **Evidence:** RR5's metadata box, "Connections": "Paper reproduction
  applies Evidence and literature ... Paper reproduction is part of the
  capstone project RR8". The concept `paper-reproduction` of
  `site/atlas.yaml` (l. 567) has the slots RR5 and RR8 and the explanation
  "Investigating with several agents in bounded roles, reviewed independently
  rather than by consensus"; RR5 reproduces no paper.
- **Action (A, central):** Rename the concept for what its explanation says
  (for example "Multi-agent review"), or move RR5 to a concept that fits.
- **What stays:** The atlas links and RR8's membership.
- **Priority:** optional. **Status:** confirmed (rendered text and source).

**G3, conceptual diagrams small on a phone (central).**
- **Weakness:** Labels hard to read at phone width.
- **Evidence:** The `pbc.authoring.diagrams` sketches of RR5 (Figure 2), RR6
  (Figure 1) and RR7 (Figure 1) are wide and short; at 375 px their box
  labels are about 6 to 7 px high (`crops/fig-RR6-phone-0.png`).
- **Action (D, central):** A taller default canvas, or a narrow variant, for
  flow diagrams of more than four boxes; same boxes and arrows.
- **What stays:** The elements, arrows, captions and alt texts.
- **Priority:** optional. **Status:** confirmed (screenshot).

**Pointers given to each record, not findings by themselves.** Every figure
of RR6, RR7 and RR8 already uses `source_link(..., figure=True)`; RR5 shows
one drawing function whole. RR6, RR7 and RR8 state the kind of their evidence
in a bold sentence before "Assumptions"; RR5 states it in its third
paragraph. All four end the worked examples on a conclusion that answers the
opening question.

---

## RR5, Three reviewers for one piece of code (`site/lessons/agents-llm/03-three-reviewers/`)

- **Slot:** RR5 ("Multi-agent investigation and scientific review"), path
  position 5 of 8.
- **Archetype:** AI agent or evaluation (main), with a bounded multi-role
  workflow in its second half.
- **Earlier revisions:** none under the principles (see the preamble; second
  half added by F153 after F116). Lesson format 1: it has no "Limits"
  section and no self-check, unlike its format 2 neighbours RR4, RR6, RR7.
- **Central question (reader's statement):** When several language-model
  reviewers check one piece of code and disagree, what should decide the
  review?
- **Answer (reader's statement):** Not their words and not their number: a
  check that failed when the build recomputed it stands, a disagreement is a
  difference in which checks each reviewer ran, and a vote can accept a
  faulty piece depending on who sits on the panel; a human may change the
  question (narrow the claim, send back) but not the answer.

### 1. Introduction

No finding. The opening starts from a situation ("A piece of simulation code
is handed over with a sentence about what it does ... Someone has to decide
whether to believe the sentence") and names the stake in one turn: the
models get the checks, "and keeps the one thing a model should not be trusted
with out of their hands: the verdict". The kind of evidence follows in the
third paragraph ("The reviewers' words are a recording; every check they
asked for is run again").

### 2. Language

**Finding 2.1**
- **Weakness:** Cryptic sentence (comma splice, purpose unstated).
- **Evidence:** "The two pieces of code" (l. 185 to 187): "The second
  function is wrong on purpose: it is in the gallery of faulty steppers of
  the earlier lesson, the only module outside the lessons and tests that
  imports it is the one that sets up this review." The reader cannot tell why
  the importing module matters.
- **Action (A):** Two sentences: the function comes from the gallery of
  faulty steppers of Verifying scientific code (named, see 9.1); and, if the
  import remark is kept, say what it assures (that no production code uses
  the faulty stepper).
- **What stays:** Both listings.
- **Priority:** desirable. **Status:** confirmed (rendered text).

### 3. Physical intuition

No finding. The physical point of the fault is made in words where it
matters: the faulty piece "moves the particle with the old velocity, so the
two updates are in the wrong order", and after Figure 1 "A convergence plot
shows how fast the error falls at a fixed time, and the energy test shows
what happens to a long run. The contract has both for that reason."

### 4. Mathematics

**Finding 4.1 (SCIENTIFIC, wording only)**
- **Weakness:** Claim moved by wording (a quantity named for another).
- **Evidence:** "Where they agree" (l. 232): "the review would have passed a
  method whose energy grows by a factor of 9.1e+49 over a hundred periods."
  The number is the measured value of `bounded-energy`, which the tool
  describes as "The energy band of the oscillator over 100 periods, last 5
  periods against first 5; measured is the growth factor"; the exercise
  output shows the band "4.1e+02 in the first 5 periods and 3.7e+52 in the
  last 5", so the energy itself grows by far more than 9.1e+49 over the run.
- **Action (A):** "a method whose energy band grows by a factor of 9.1e+49
  between the first and the last five of a hundred periods". To check: the
  definition of `measured` in `check_bounded_energy`
  (`src/pbc/verification/checks.py`, l. 204 ff.).
- **What stays:** The number, the check, its tolerance.
- **Priority:** optional. **Status:** unconfirmed.

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Wrong cross-reference in displayed docstrings (exercise
  numbers that contradict the page).
- **Evidence:** The docstrings of the shown functions number exercises that
  the page numbers otherwise: `boasting_reviewer` "Exercise 1" and
  `stricter_check` "Exercise 2" are worked examples on the page; under the
  page's Exercise 1 the solution `every_check` says "Exercise 3", under
  Exercise 2 `a_conflict` says "Exercise 4", and under Exercise 3
  `narrowed_claim` also says "Exercise 3"
  (`scientific_review.py` l. 73, 89, 132, 143, 271).
- **Action (B):** Remove the exercise numbers from the docstrings (or make
  them the page's), so no displayed listing names a wrong exercise.
- **What stays:** The functions, their outputs, the exercises.
- **Priority:** necessary. **Status:** confirmed (rendered listings).

**Finding 5.2**
- **Weakness:** Drawing code on the page.
- **Evidence:** "What the evidence reviewer saw": `draw_review_evidence`
  (27 lines, hex colours, `plt.subplots`) stands between the question and
  Figure 1. Read first: its one transformation, a fresh scan of
  `oscillator_error` at six step counts and the reviewer's own calls as dots,
  is stated in the caption ("Lines are a fresh scan; dots are the values the
  evidence reviewer asked for, recomputed by this build").
- **Action (B):** `source_link(experiment.draw_review_evidence, figure=True)`
  under the figure, as the page already does for `draw_investigation_roles`.
- **What stays:** Figure 1, its caption, the sentence after it.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 5.3**
- **Weakness:** Block without a clear purpose (a housekeeping line in a
  selection).
- **Evidence:** "The three recorded runs": the region `replay` of `run`
  shows `replay_fixtures`, `ReviewDisplay`, and the extraction of `growth`,
  a number for the prose. The sentence above says only that the cell replays
  the recordings.
- **Action (B):** Narrow the region to the replay and the display, or drop
  the listing, since `verdicts` and `resolve` above already show where the
  verdicts come from.
- **What stays:** `verdicts`, `resolve`, the three transcripts.
- **Priority:** optional. **Status:** unconfirmed.

The method listings are well chosen: `verdicts` and `resolve` (the rule in
code), `Boaster` (a reviewer that lies, 15 lines), `Board` and `steer` (the
interfaces and the human rule, with every guard visible).

### 6. Figures

**Finding 6.1**
- **Weakness:** Alt text that contradicts the figure; tick labels that
  overlap; older figure form (S5).
- **Evidence:** The alt text says "error against steps per period, from 20 to
  800", while the listing above it scans `counts = np.array([20, 40, 80, 160,
  320, 640])`. On the x axis the minor tick labels "3 × 10¹" and "4 × 10¹",
  and "3 × 10²" and "4 × 10²", print over each other
  (`crops/fig-RR5-desk-0.png`); at 375 px all labels are a few pixels high.
- **Action (B for the alt text, D for the figure):** "from 20 to 640" in the
  alt text; redraw with the figure language, major ticks only, same values.
- **What stays:** Both series, the dots, the caption, the status.
- **Priority:** necessary (alt text), desirable (redraw). **Status:**
  confirmed.

Figure 2 (the roles) is a clear sketch: one accent (the review, three models),
the dashed "send back" told apart by line style, and the sentence after it
says what it is not ("it is not a result").

### 7. Experiments and results

**Finding 7.1 (SCIENTIFIC, provenance)**
- **Weakness:** Stated kind does not match the page (how the recordings were
  made).
- **Evidence:** Each transcript is labelled "recorded from claude-sonnet-5-5
  (run by Claude Code in a session, not through a provider API) on
  2026-10-10" (also in the three `replay-*.json`), while the page says "Each
  reviewer is one run of the loop of the first agent lesson" (l. 51), "The
  boundary of the first agent lesson holds unchanged" (the loop's step limit,
  the allowlist), and "The maintainer records the fixtures of this page with
  `--record`" (l. 324), a route through the OpenAI provider, which the replay
  failure message repeats.
- **Action (A):** Say in the provenance paragraph how these three recordings
  were made, and scope "one run of the loop" to what held in that session;
  keep the `--record` route as the way a new recording is made. To check
  first: whether the session ran `run_agent` with the allowlists and
  `MAX_STEPS` (then only the provider differs) or whether the session's
  model played the loop outside the harness (then the boundary claim needs
  its scope, class E).
- **What stays:** The recordings, the recomputed results, the verdicts.
- **Priority:** necessary. **Status:** unconfirmed (the inconsistency on the
  page is confirmed; what it means is not).

**Finding 7.2 (observation)**
- **Weakness:** Limits not gathered; no interpretation moment of the
  self-check kind.
- **Evidence:** The page is format 1: no "Limits" section and no self-check.
  Its limits are scattered (Assumptions; "The section has its own limits"
  closing the vote section), and its neighbours RR4, RR6, RR7 all have both.
  Two good prediction moments exist ("Before reading the table: on piece 2
  ...").
- **Action (E):** Move the lesson to format 2 in a scope of its own (a Limits
  section from the existing limit sentences, and a self-check).
- **What stays:** Every limit sentence, the prediction before the vote table.
- **Priority:** desirable. **Status:** confirmed (format and sections).

The kinds are otherwise kept apart with care: the recorded words, the
recomputed results ("This is the part of the page that is decided"), the
scripted roles and the author's human step, and the replayed panel of AE6.

### 8. Exercises

No finding. The three test the central idea from three sides: which reviewer
could have found the failure (coverage of checks), what a conflict on one
check means (set-up, not code), and what narrowing a claim leaves in the
record ("narrowing changes the question the piece is held to, not the answer
to the original one"). Their docstring numbers are finding 5.1.

### 9. Connections

**Finding 9.1**
- **Weakness:** Pointer without a name (an earlier lesson that is not the
  path's).
- **Evidence:** "the gallery of faulty steppers of the earlier lesson"
  (l. 185). On the path the earlier lessons are RR1 to RR4; the lesson meant
  is the prerequisite Verifying scientific code. The opening names it ("The
  lesson on verifying scientific code gave that someone five checks").
- **Action (A):** Name it here too ("of the lesson on verifying scientific
  code").
- **What stays:** The rest of the paragraph.
- **Priority:** desirable. **Status:** confirmed.

RR5 does not refer to RR4, and RR6 does not refer to RR5: the path
introduction calls both "machinery an investigation needs", so no link is
forced. Navigation: S1, S2. The atlas box: G2.

### 10. The rendered page

No further finding. Measured: 23 054 px on desktop, code 34 % of the height
(the three transcripts 16 %, the rest the listings of items 5.2 and 5.3), two
figures 2.7 %; on a phone 36 240 px. The transcripts are long but they are
the evidence, and their step-by-step form ("recomputed by this build") is
what the lesson is about. At 375 px the vote table hides its decisive column
(S3). The order on screen is the order of the argument.

**Reading pleasure:** Lively and well argued: the boasting reviewer, the
honest numerics reviewer that "was right about what it ran", and the vote
table that accepts a faulty case in 6 of 15 votes make the point
memorable. What hurts is length and repetition of form: twenty screens of
tool results and the allowlist rendered seven times with the same
"candidate: 1 or 2" line before the first result.

**Keep:** the opening's "the verdict" turn; "A check that failed when it was
recomputed stands, whatever the other reviewers said"; the numerics
reviewer's own admission that it did not run the energy check; the Boaster;
the paragraph "That is the reason to want several reviewers, and the reason
not to count them"; the human step that "changes the question, not the
answer"; the vote table and its prediction question.

---

## RR6, Discrepancies, ablations, and follow-up experiments (`site/lessons/mechanics/25-discrepancies-and-follow-up-experiments/`)

- **Slot:** RR6, path position 6 of 8.
- **Archetype:** research-method lesson on a scripted simulation (model or
  simulation as the closest archetype; no agent and no model runs); the
  review is a written example.
- **Earlier revisions:** none under the principles (F154, after F116; one
  follow-up for the identity of a specification, `62ca436`).
- **Central question (reader's statement):** What has to happen before a
  reviewer's doubt about a claim counts as answered?
- **Answer (reader's statement):** A request for evidence is answered only by
  a new record from a test declared before it runs, whose two explanations
  predict different outcomes; a revision of the prose answers only a finding
  about the wording. For the slow throw the integrator turns out not to
  matter, the drag coefficient takes most of the margin (the claim holds to
  0.8 and is undecided at 1.0), and the measured throw stays open.

### 1. Introduction

No finding. The opening names three concrete doubts ("Every run used one
integrator. The drag coefficient was taken from the projectile lesson as if
it were known. ... no tennis ball was thrown."), states the question
("what has to happen before a doubt counts as answered"), names the
temptation ("It is tempting to answer in the text"), and gives the kind of
evidence at once.

### 2. Language

No finding. The prose is precise and varied; "Whether it has been answered is
another matter" and "a stopped branch is a record, not a loss" are the kind
of sentences the voice guide asks for.

### 3. Physical intuition

No finding. The explanation builds the idea of a discriminating test in words
before any code ("An experiment both explanations expect to come out the same
way tells us nothing about which is right, however reassuring its result"),
and the refused bottom-of-range test gives it a physical reason ("If the
claim fails anywhere in the range, it fails where the drag is strongest").

### 4. Mathematics

No finding. The one quantitative argument, the drag at launch as a fraction of
the weight (0.19, 0.30, 0.37), is shown with its consequence ("The claim holds
where its reason does not, so the reason was a heuristic").

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Repetition (a listing that the next table shows again).
- **Evidence:** "The findings": the region `findings` shows the four
  `Finding(...)` entries (35 lines), whose texts and kinds the table "The
  review" at the start of the worked examples repeats word for word, with the
  kind as "asks for".
- **Action (B):** Show one `Finding(...)` entry as an exact selection (or
  none) and let the table carry the four.
- **What stays:** The table, the region in the source.
- **Priority:** desirable. **Status:** confirmed (both on the page).

**Finding 5.2**
- **Weakness:** A sentence names what the selection does not show.
- **Evidence:** "What the follow-up tests may change": "the other takes the
  drag coefficient as an argument and turns it into the drag constant of the
  projectile lesson's ball". The region `actions` shows the two `Tool(...)`
  definitions only; the conversion is in `_with_coefficient`, not shown.
- **Action (B):** Add the lines of `_with_coefficient` that compute the drag
  constant, or end the sentence at "as an argument".
- **What stays:** The two tool definitions.
- **Priority:** optional. **Status:** confirmed.

`TOP_OF_RANGE`, `discriminates` and `status` are the method and well placed;
`status` is followed by the sentence that says what to see in it.

### 6. Figures

No finding. Figure 1 answers the question it names ("what lies between a
finding and a revised claim?") and is said to be a sketch; Figure 2 shows the
brackets with the bound and the claim's band, tells the undecided row apart
by marker and colour, and its caption states the conclusion. Phone legibility
of Figure 1: G3.

### 7. Experiments and results

No finding. Each test has its two predictions declared before it runs (the
table), a prediction question for the reader ("which of the two first tests
will move the route's bracket ... And if a test comes out undecided, which
explanation does that count for?"), and an answer in the text ("the answer to
the second question above is: neither"). The limits are stated once, with
their scope ("Monotonic between the runs", "Simulation answering
simulation").

### 8. Exercises

No finding. Two of different kinds: a prediction from the ablation (the test
at 0.9, computed) and a tampered log (the digest chain), each with a solution
that states what it means ("a digest records and does not prevent").

### 9. Connections

**Finding 9.1**
- **Weakness:** Sequence not connected (a prerequisite used without being
  named).
- **Evidence:** RR5 (Three reviewers) is a prerequisite and the path's
  previous lesson; the page never names it. RR6's review is a written example
  whose findings ask for evidence not yet recorded, while RR5's review was
  decided by recomputed checks; the difference is the reason RR6 needs tests.
- **Action (A):** One sentence in the explanation of findings: in the
  reviewers lesson a finding was a check that could be recomputed; here it
  asks for a record that does not yet exist, which is why it needs a test.
- **What stays:** The opening, which rightly returns to RR2's claim.
- **Priority:** desirable. **Status:** unconfirmed.

The hand-off to RR7 at the end works ("Writing that record up so that a
reader can check it without having been there is the subject of the lesson
Independently checkable reports").

### 10. The rendered page

No further finding. Measured: 17 345 px on desktop, code 15 %, figures 5 %,
six tables 15 % (22 % on a phone). At 375 px the ablation table hides its
verdict column (S3). The order on screen is the order of the argument, and
the conclusion paragraph ("We began with a supported claim and a reviewer's
doubts") is the last prose before Limits.

**Reading pleasure:** The best read of the four: a real dilemma (answer the
reviewer in words or in records), a refused test that teaches more than an
accepted one, and an honest result that is not the one the reviewer asked
about. Tables carry most of the evidence, which suits the subject.

**Keep:** the three doubts of the opening; the definition of a
discriminating test; the refused bottom-of-range test and its reason; the
prediction question and its answer "neither"; "The integrator, which a
reviewer of numerics checks first, costs the claim nothing here; the
coefficient, which nobody measured, takes most of its margin"; the dropped
heuristic of the hypothesis; the self-check on a revised abstract.

---

## RR7, Independently checkable reports and research memory (`site/lessons/mechanics/26-checkable-reports-and-research-memory/`)

- **Slot:** RR7, path position 7 of 8.
- **Archetype:** research-method lesson on the records of the earlier path
  lessons (no agent, no model; the report is a written example).
- **Earlier revisions:** none under the principles (F154, after F116).
- **Central question (reader's statement):** How can a reader who was not
  there check a report, and what may the next investigation take from it?
- **Answer (reader's statement):** Every number resolves to a field of a
  record at the decimals it is written with, every citation to a passage
  whose computed label matches the role given, and an unsupported sentence is
  marked; the records are bundled with digests and recomputed; a memory hands
  an item over only to a reuse with the same identities, and a result only
  with its limitations.

### 1. Introduction

No finding. The opening states the reader's position ("a report reaches
readers who were not there. They cannot rerun the review in their heads"),
the three ways a good-looking report fails, the second question (what the
next investigation may take), and the kind of evidence ("the report is a
written example ... No model is run").

### 2. Language

**Finding 2.1**
- **Weakness:** Terminology that does not match the neighbours ("the review
  lesson" for RR6).
- **Evidence:** "When the evidence status changes": the table caption "the
  statuses of the review lesson's log" and its rows "the log of the review
  lesson" (generated from `checkable_reports_and_research_memory.py` l. 581,
  593) mean RR6; on the path "the review lesson" is RR5, Three reviewers,
  and RR6's title is "Discrepancies, ablations, and follow-up experiments".
- **Action (B, A):** "the follow-up lesson" (or "the previous lesson", which
  the prose of the same section already uses) in the caption, the rows and
  the two other strings of the module (l. 384, 407).
- **What stays:** The table's values and the claim.
- **Priority:** desirable. **Status:** confirmed.

### 3. Physical intuition

No finding. The lesson has no physics of its own, by design ("The report adds
no result of its own"); the picture it gives before any code is the reader's
question of every sentence, drawn in Figure 1 ("what would I look at to check
it?").

### 4. Mathematics

No finding. The rounding rule is stated in words ("Rounding is allowed,
because a report rounds; a transposed digit is not") and tested by exercise 1.

### 5. Displayed code

No finding. `resolve_number`, `resolve_citation` and `recall` are shown whole
and each is the method itself, with every refusal visible; the two
`Sentence(...)` regions show the data form a learner writes. Drawing code is
linked under both figures.

### 6. Figures

No finding. Figure 1 is a sketch that answers a stated question. Figure 2
shows both reports in one comparable form and its caption states the
conclusion ("each refused, and nothing else changes"). Its status
`simulated` fits poorly a figure of check outcomes, but the sentence after it
says what it is ("nothing in the figure is measured"). Phone: G3.

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Interpretation not tied to the count it reports (minor).
- **Evidence:** "The bundle": "All 8 of the 8 records of the bundle reproduce
  ... with the projectile module edited every record whose code includes it
  is found changed". The table shows that the `review` record also lists the
  projectile module (6 code files), so the edit invalidates the review log
  too; the text does not say why a review depends on a projectile module.
- **Action (A):** One clause: the review's tests ran the projectile route, so
  its record names that module.
- **What stays:** The table and the claim.
- **Priority:** optional. **Status:** unconfirmed.

Otherwise strong: two prediction moments ("Before reading on, take one of
them, the plan's bracket"; "which of the three could a reader find without
the records"), each answered; the kinds kept apart (typed text, computed
records, a reading by one annotator, which "Limits" states plainly: "written
once, by the coding agent that wrote the literature lesson").

### 8. Exercises

No finding. Rounding (does the check accept it, and does it claim less?) and a
result kept without its limitations (why the rule sits in the memory) test
the two halves of the lesson.

### 9. Connections

No finding in the text: the opening recaps the investigation of RR1 to RR6,
the report's sentences resolve to their records, and the conclusion hands
over to the capstone ("a workspace in which an investigation is run this way
from the first idea to the last record"). Navigation: S2 (Next is "Random
walks and diffusion", not RR8); terminology: 2.1.

### 10. The rendered page

**Finding 10.1**
- **Weakness:** A table that repeats a figure; tables dominate the phone page.
- **Evidence:** Seven tables, 24 % of the desktop height and 38 % (11 937 px)
  of the phone height; six scroll sideways at 375 px. The 30-row table "Every
  number and every citation" shows per entry what the upper panel of Figure 2
  shows again (`crops/fig-RR7-desk-1.png`), and the claim after it carries the
  counts.
- **Action (B):** Put the 30-row table in a disclosure under its claim (or
  show only the citations and the marked sentence), leaving Figure 2 as the
  view of the whole.
- **What stays:** Every row, the claim, Figure 2.
- **Priority:** optional. **Status:** confirmed (measured).

**Reading pleasure:** Clear and well paced: the planted errors and the
question which of them a careful reader could find are a good game, and "43.57
is a perfectly plausible bracket" lands. The middle drags on a phone, where
table follows table for more than a third of the page.

**Keep:** the three ways a report fails, in the second paragraph; the three
kinds of sentence; "the source exists, is relevant, and does not say what the
sentence needs"; the planted errors and their discussion; the refusal for the
other speed, "the useful one"; the honest limit on the annotator's reading;
the self-check on reusing the result at 15 m/s.

---

## RR8, Capstone: the Scientific Research Workspace (`site/lessons/agents-llm/26-scientific-research-workspace/`)

- **Slot:** RR8, path position 8 of 8 (product capstone).
- **Archetype:** engineering design or capstone (product capstone), with two
  measured-data investigations (FIRAS file, bench session).
- **Earlier revisions:** none under the principles (F155 part 3, after F116).
- **Central question (the page's own):** "how do you know that a research
  report's conclusions follow from its evidence, also when a published result
  does not reproduce or an experiment decides nothing?"
- **Answer (reader's statement):** By records, not prose: rules and
  explanations registered before any result, discrepancies typed with a
  supporting check, negative results kept, and every claim linked to a run or
  source with an evidence status. The FIRAS fit reproduces 5 of 9 rows, and
  its agreement is by construction; the absolute temperature is a method
  discrepancy; the bench session decided neither G1 nor G2 with a meter that
  misread; both are reported as results.

### 1. Introduction

No finding. The opening recaps what the path built, asks the question in
bold, names the product and its two tracks, and states its boundary ("not a
substitute for peer review: it assesses no novelty"); the evidence kind
follows at once, including that the agent reviewer's fixture "is a
placeholder written by a scripted policy".

**The brief (archetype item).** The brief stands first in "Assumptions", in
words and apart from "The choices": six requirements (registered before it
runs; explanations that can lose; discrepancies typed; negative results
kept; every claim traceable; runs without a model account). The decision,
"What the workspace shows", walks them one by one with the evidence of the
page. See finding 7.1 for the success criteria.

### 2. Language

**Finding 2.1**
- **Weakness:** Conclusion that does not interpret (an observation without
  its meaning), with an awkward sign.
- **Evidence:** "Two observations need no meter. The phase crossing of the
  circuit moved by -67.9 Hz between the repeated conditioning sweep and the
  next sweep" (l. 581). The page never says what a shift of the crossing
  between two sweeps of one session suggests (drift of the parts, warming)
  or why it matters for G2; the revised claim later says it plainly ("lies
  67.9 Hz below").
- **Action (A):** "moved down by 67.9 Hz", and one sentence on what a shift
  within one session means for comparing this session with the pilot, as
  far as the record allows (or that it is recorded without an
  interpretation).
- **What stays:** The number, the revised claim.
- **Priority:** desirable. **Status:** confirmed (wording), unconfirmed
  (missing meaning).

### 3. Physical intuition

No finding. Planck's law and the linear departures come with their physical
picture (the radiation "cooled by the expansion to a temperature near three
kelvin"; "the shapes of two distortions that an early release of energy
would leave"); the original track starts from the observed failure ("the
measured resonance was lower and broader than the parts' labels predict").

### 4. Mathematics

**Finding 4.1**
- **Weakness:** Display equation that scrolls sideways at phone width.
- **Evidence:** The linear expansion $I_0(\nu) - B_\nu(T_\mathrm{ref}) =
  \Delta T\,\partial B_\nu/\partial T + G\,g(\nu) + y\,Y(\nu) + \mu\,M(\nu)$
  is 427 px in a 318 px column at 375 px; the terms of the two distortions are
  cut off (`crops/RR8-phone-eq.png`).
- **Action (B):** Break it after the equals sign (an aligned two-line form).
- **What stays:** The equation.
- **Priority:** desirable. **Status:** confirmed (measured).

### 5. Displayed code

**Finding 5.1**
- **Weakness:** Long listing whose second half is message text.
- **Evidence:** "The branch decision": `decide` (40 lines). The rule is one
  comparison (`drop > DELTA_CHI2`); most lines build the reason and the
  revisit strings, twice. The sentence above already states the rule and that
  every decision carries its reason and revisit condition.
- **Action (B):** An exact selection: the loop header, `drop`, the
  comparison, one `BranchDecision` with its revisit string, and the two
  always-reported branches; the rest behind the link.
- **What stays:** `discriminates`, `admit`, `problems`, `g1_predicates`,
  `rule_g1`, `state`, `banner_lines` (each is one rule of the brief, short
  or central).
- **Priority:** optional. **Status:** unconfirmed.

**Finding 5.2**
- **Weakness:** Guard left out of a selection.
- **Evidence:** "The weighted fit" shows lines 180 to 189 of `fit` and says
  "Lines left out above refuse a fit of y and μ together"; the failed branch
  `b6` that the page reports rests on that guard (l. 177 to 179 of
  `firas.py`), which is three lines long and quotes the paper.
- **Action (B):** Widen the selection to start at l. 177.
- **What stays:** The rest of the selection; the selection still shows what
  the sentence above names (checked against the source).
- **Priority:** optional. **Status:** confirmed (source and page).

### 6. Figures

**Finding 6.1**
- **Weakness:** The curve the caption talks about is not visible.
- **Evidence:** Figure 1, lower panel: the caption says "a Compton distortion
  at the regenerated bound would hide inside the bars", but the y-axis runs to
  −700 kJy/sr for the last two frequencies, so the dotted y curve and the
  bars of most frequencies are hidden under the markers
  (`crops/RR8-resid-zoom.png`).
- **Action (D):** A residual panel limited to the range of most points (the
  two last frequencies marked as off-scale), or an inset, same values.
- **What stays:** All series, the caption, the status, the provenance.
- **Priority:** desirable. **Status:** confirmed (screenshot).

Figure 2 (the channels on one node) is good: thresholds as dashed lines,
the caption states the conclusion, the claim after it is scoped ("this
session only").

### 7. Experiments and results

**Finding 7.1**
- **Weakness:** Success criteria not stated apart from the requirements
  (archetype item).
- **Evidence:** The brief lists requirements and choices; what counts as
  meeting each requirement appears only in the decision ("the workspace's
  verify found 0 problems in the chains and digests", "both reports count
  their claims by status").
- **Action (A):** One clause per requirement in the brief saying how it is
  checked (for example "verify reports no problem in any chain"), so that the
  decision checks against something stated first.
- **What stays:** The six requirements and the decision.
- **Priority:** desirable. **Status:** unconfirmed.

**Finding 7.2**
- **Weakness:** A count the page does not explain.
- **Evidence:** "The report counts its 10 claims as 6 completed, 4
  independently checked" directly after a table of 9 rows whose status
  column holds 5 completed and 4 independently checked.
- **Action (A):** Name the tenth claim in a clause.
- **What stays:** The counts.
- **Priority:** optional. **Status:** confirmed (rendered text).

Otherwise this is a model of keeping kinds apart: "Experimentally supported
... so the agreement is by construction", the simulated controls labelled
"no measurement", "Observational (the meter's readings ...; the cause is not
established)", and "A decision is not evidence". The prediction before the
G1 outcome is asked and answered.

### 8. Exercises

No finding. A construction exercise (register a question of one's own in the
starter, with ten tests) and a rule exercise whose cases include the
undecidable one ("it lies between the two predicted outcomes, and that is a
result").

### 9. Connections

**Finding 9.1**
- **Weakness:** Lessons named by hand, with titles that are not their pages'.
- **Evidence:** "What each feature exercises" (l. 209 to 228) names the
  seven path lessons in italics, without links, by their slot titles:
  "*multi-agent investigation and scientific review*" for RR5, whose page and
  the path introduction call it "Three reviewers for one piece of code";
  likewise "*reproducible and resumable research pipelines*" for RR4, whose
  page is "Automated analysis pipelines". The voice
  guide asks pages to refer to lessons by reference, never by a hand-written
  title.
- **Action (A):** Use `{slot:RR1}` to `{slot:RR7}` references.
- **What stays:** What each line says the feature exercises.
- **Priority:** desirable. **Status:** confirmed.

Navigation: S1, S2 (neither pager link is RR7).

### 10. The rendered page

**Finding 10.1**
- **Weakness:** The experiment is far from its question (generated blocks
  between them).
- **Evidence:** 36 314 px on desktop, 62 638 px on a phone; the first figure
  at 48 % of the page. In the original track, the two data cards stand between
  the heading and the five explanations (G1); twelve tables scroll sideways
  at 375 px (S3), among them the rows of the reproduction with its status
  column off-screen.
- **Action:** G1 (central); no lesson change beyond it.
- **What stays:** The order of the tracks and of the evidence.
- **Priority:** desirable. **Status:** confirmed (measured).

Balance: code 13 %, figures 3 %, tables 18 % (26 % on a phone), data cards
23 % (28 %). The order on screen is the order of the argument.

**Reading pleasure:** Substantial and honest; the FIRAS temperature that
"follows the file's own reference ... whatever the reference of the fit" and
the meter that read a 100 ohm resistor as 3 ohm are memorable. On a phone
it is a long haul: more than a quarter of the page is provenance boxes, and
the original track's story starts only after two of them.

**Keep:** the bold question of the opening; the brief before the method and
the decision that walks it; "Unexplained is the honest default"; the claim
label that says the agreement is by construction; the b4 check of the
temperature and the self-check built on it; the prediction for a coil of thin
wire; the revised claim as recorded; "A decision is not evidence"; the
section of limits.

---

## Triage table

| Lesson | Finding | Class | Priority | Scientific escalation |
|---|---|---|---|---|
| RR5 | 7.1 Recordings labelled "run by Claude Code in a session, not through a provider API", while the page says each reviewer is "one run of the loop" and gives `--record` (OpenAI) as how its fixtures are made | A (E if the boundary claim needs scoping) | necessary | Yes: check how the three fixtures were made and whether the loop's boundary applied |
| RR5 | 5.1 Displayed docstrings number exercises against the page (two "Exercise 3", worked examples as "Exercise 1, 2") | B | necessary | No |
| RR5 | 6.1 Alt text "from 20 to 800" for a scan of 20 to 640; overlapping tick labels; old figure form | B, D | necessary (alt), desirable (redraw) | No |
| RR5 | 4.1 "energy grows by a factor of 9.1e+49" names the band ratio as the energy growth; 7.2 format 1, no Limits or self-check | A; E | optional; desirable | 4.1 wording only, unconfirmed |
| RR6 | 5.1 FINDINGS listing repeats the review table | B | desirable | No |
| RR6 | 9.1 RR5, prerequisite and path predecessor, never named | A | desirable | No |
| RR6 | S3 instance: ablation table's verdict column off-screen on a phone | central | desirable | No |
| RR7 | 2.1 "the review lesson" means RR6 (on the path, RR5 is the reviewers lesson) | B, A | desirable | No |
| RR7 | 10.1 30-row resolution table repeats Figure 2; tables 38 % of the phone page | B | optional | No |
| RR8 | 9.1 Path lessons named by hand with slot titles, no links | A | desirable | No |
| RR8 | 6.1 The y curve and most bars invisible under the −700 kJy/sr scale | D | desirable | No |
| RR8 | 7.1 Success criteria only in the decision; 2.1 the −67.9 Hz shift not interpreted | A | desirable | No |
| RR8 | 4.1 Expansion equation scrolls at 375 px; 10.1 / G1 data cards 23 to 28 % of the page | B; B central | desirable | No |
| Group | G1 data cards unfolded (central); G2 atlas concept "Paper reproduction" on RR5; G3 diagram labels small on phones | B, A, D (central) | desirable, optional, optional | No |
| Site | S1 course count in the header; S2 pager follows strand, not path (all four); S3 phone tables with captions cut; S4 opening far down; S5 old figure (RR5) | central | as recorded earlier | No |

Recurring patterns: lessons of this path name each other by role ("the review
lesson", "the earlier lesson", slot titles) more than by title, and the pager
never shows the path order, so a reader cannot rely on either; the three
method lessons written after F116 (RR6, RR7, RR8) need almost no text work
and carry their weight in tables, which the phone layout serves worst.
