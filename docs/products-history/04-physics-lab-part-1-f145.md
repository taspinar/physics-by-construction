# Products history: The product, part 1 (F145, Issue #614, 2026-11-24), with the LED measurement and the speaker's impedance
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 801 to 1214.
## The product, part 1 (F145, Issue #614, 2026-11-24)

Part 1 grows the slice into the product: three protocols on electronic
circuits, campaigns over them, a quality gate, intervals, an independent
check per protocol, the export, the interface, and the recording and
replay of agent campaigns. Part 2, the capstone page SA9 and the complete
`products/physics-lab/`, follows after F139. An educational and
experimental tool, not a certified laboratory instrument.

**The contract's square wave (Level 3, the safety boundary I34).** The
transient protocol needs a step. The contract gains a second waveform, a
square wave between 0 V and the amplitude, never below 0 V or above the
amplitude. An envelope permits only the sine unless it names the square
wave (`Envelope.waveforms`), and the instrument refuses a waveform that the
envelope does not permit, or that the adapter does not declare, before any
call reaches the adapter. A sine reaches an adapter as before, so the
drivers of the lessons are unchanged. The simulated bench integrates the
square drive piece by piece between its edges; the recorded adapter
matches the waveform; the Analog Discovery 3 sets the SDK's square
function with amplitude and offset each half of the amplitude (shown on
the fake SDK only: the device is the owner's bench); the conformance suite
has the waveform checks apart from its existing checks
(`tests/unit/test_instrument_waveforms.py`). The current bound keeps its
form, amplitude over the declared series resistance: a step of height A
drives at most A / R through a series RLC circuit (the step response peaks
at (A / (Q R)) e^(-alpha t*)) and through the LED pair, and the test
compares the integrated peak with that closed form. A campaign refuses a
square wave whose half period holds fewer than ten decay times of the
declared circuit, so that one ring has died before the next step.

**The three protocols** (`pbc.products.physics_lab`):

| Protocol | Physics | Interval | Simulator's check | Check of a real circuit |
|---|---|---|---|---|
| Frequency response (`resonance`) | a linear system in the steady state | f0, Q, k by a weighted fit of the second-order response to the log-gain and the phase of every valid point, widened by the reduced chi-square | the closed form of the simulated circuit, within three standard errors and F138's 1 % and 3 % | agreement with the ring-down |
| Transient response (`transient`, `ringdown`) | the same system's free decay after a step | f0 and Q of each ring-down from the fit of F139's manual route; repetitions by their weighted mean, widened by the Birge ratio | as above | agreement with the frequency response |
| Amplitude response (`nonlinear`) | a memoryless, symmetric diode characteristic: two LEDs of one colour in anti-parallel behind a resistor | the fundamental gain and the third-harmonic ratio, fitted together with the odd harmonics; n and I_s of v = n V_T asinh(i / 2 I_s) | n within 5 % and the voltage at 1 mA within 10 mV of the simulated LEDs | the held-out prediction: the characteristic fitted at the largest amplitude predicts the gain at every other one |

Two estimates agree when they differ by at most two combined standard
errors (`estimates.agreement`). The nominal closed form is the
simulator's check only: on F140's circuit it fails (L about 0.86 mH, C
about 14.5 nF, a coil loss that depends on frequency), and this feature
reports that discrepancy as `ad3-rlc-pilot` holds it, without a
resolution. The held-out check tests the model of the pair, not the
declared resistor: a wrong resistor rescales the fitted saturation current
exactly, so it cannot be seen there; two LEDs of different colours fail
it.

**The quality gate** (`quality`) passes every capture before a number is
read: clipping at the declared rails of the execution mode, lost samples
beyond 1 %, the Nyquist rate of the highest frequency the protocol reads,
the declared calibration, and a source channel that does not carry the
excitation. An invalid capture is recorded with its reason and raw
samples, exported, retried once by the adaptive policy, and never fitted.

**Campaigns** (`campaign`, `bench`, `lab`). A plan declares the circuit
(series RLC or LED pair, with its nominal parts and series resistance),
the protocols, their settings, the targets of the intervals, and the
budget. The routes reach the instrument only through `Campaign.execute`:
the classical adaptive policy (bisection of the -90 degree bracket until
the interval of f0 is at its target, repeated ring-downs until the
interval of Q is, refinement where the LED gain changes most), the
scripted sweep, and the bounded agent replayed from its trace. A
checkpoint follows every measurement and its digest goes into the
campaign's journal; a stop ends the segment with the output off, and a
resume accepts only the journal's latest checkpoint, unchanged, of the
same plan, on the same bench, from an interrupted segment. The routes are
compared by the measurements each needed for the same interval width of
f0 (`lab.compare_routes`): every agent campaign on the simulator runs the
adaptive policy and the scripted sweep on fresh benches with the same
plan and seed, and its `run.json` (`comparison`) and `report.md` put the
three routes side by side (`lab.baseline_comparison`; a plan without a
frequency response compares the measurement counts only).

**The export** of a campaign: `raw.csv` (every sample, valid or not),
`measurements.csv`, `report.md` with its figures, `run.json` (the run
record with the execution mode, the plan, the evaluator's checks, the
invalid measurements, the agent's answer labelled unverified),
`evidence.json`, and the checkpoints. The evaluator recomputes every
number from `raw.csv`. A campaign's export replays as a recorded campaign
(`lab.read_campaign_export`, the recorded adapter in order), never a new
experiment: a live campaign's export becomes a declared dataset this way
(ADR 007), after the owner confirms its licence on the Issue.

**Agent campaigns.** One allowlisted tool per protocol of the plan
(`agent_campaign`); a result gives the gate's verdict and the numbers with
their errors, never the circuit's values. The committed fixtures
`products/physics-lab/fixtures/agent-campaign-series-rlc.json` and
`products/physics-lab/fixtures/agent-campaign-led-pair.json` are
placeholders of a scripted policy, not of a model, until the owner or the
supervisor session records real campaigns with `record-campaign`; the
build replays every call against a fresh simulated bench. The recording
counts the tokens of every call, prices them at the rates the recorder
gives, adds them to a spend ledger kept outside the repository (required
with `--provider`), and stops with what was recorded at the ceiling (EUR 50
for this capstone), before a call that would cross it, or after a call
whose usage the provider does not report (unless its prices are zero, as
for a local model).

**The providers of a recording** (#615). `--provider` names a module of
`pbc.agents.clients`, each of the shape `ModelClient` with its own
`make_client()`, and each reporting the tokens of a call in `last_usage`,
which the spend count reads:

- `openai`: the default provider of the agent lessons (`PROVIDER` stays
  `"openai"`), its SDK in the optional group `openai`, the key in
  `OPENAI_API_KEY`;
- `anthropic`: Claude, through the provider's own SDK in the optional group
  `anthropic` (`uv sync --extra anthropic`), the key in `ANTHROPIC_API_KEY`,
  the model in `PBC_ANTHROPIC_MODEL` or by default `claude-opus-5-5`, the
  current Opus of the provider's model table (2026-11-24). The harness keeps
  the text and the tool calls of a turn, not the model's thinking blocks,
  and sends the conversation back without them, which the provider accepts;
  a declined request ends the campaign with a message that says so. Tokens
  written to or read from the prompt cache count as input at the full price,
  so the count never undercounts;
- `local`: an open-weights model on the learner's own machine, behind a
  server that speaks the OpenAI-compatible API (Ollama, LM Studio, a
  llama.cpp server), through the `openai` SDK and no new dependency. The
  address is `PBC_LOCAL_BASE_URL` or by default Ollama's
  `http://localhost:11434/v1`, and it must be a loopback address (`localhost`,
  127.0.0.0/8, `[::1]`); the client ignores any proxy of the environment and
  follows no redirect of the server (a redirect fails the request), so no
  prompt leaves the machine by it. The model is `PBC_LOCAL_MODEL`, which
  the recorder chooses: the project sets no default and downloads nothing.
  The tokens are counted where the server reports them, at a price of zero,
  so the recording needs no `--price-in` or `--price-out`. A server that
  leaves usage out does not stop the recording: such a call counts as zero
  tokens, and the spend summary says that usage was not reported on every
  call.

The SDKs are optional: the group `physics-lab` holds both, and the default
environment, the site build, and CI install neither. Only the modules of
`pbc.agents.clients` import an SDK, each its own, and only they read the
environment, each the variables of its own provider and through
`pbc.agents.secrets` (`tests/unit/test_agents_boundary.py`,
`tests/unit/test_coding_agent_boundary.py`). The tests use a stand-in for
each SDK: no test calls a provider or holds a key.

**The interface** gains a campaign section on the same page and under the
same loopback, Host, Origin, and token rules: the plan, the route, the
confirmation of the declared circuit, the progress measurement by
measurement, the intervals, the verdicts, the invalid measurements with
their reasons, the figures, the stop, and the export. A live campaign
starts from the command line, which prints the confirmation before the
device opens.

**Commands.**
`uv run --locked python -m pbc.products.physics_lab campaign --plan
products/physics-lab/examples/campaign-series-rlc.toml --circuit-confirmed
--out <directory>` (also `campaign-led-pair.toml`; `--route adaptive`,
`scripted`, or `agent`; `--mode recorded --sample <export>`; `--resume`).
The owner's bench sessions use
`products/physics-lab/examples/live-campaign-series-rlc.toml` (the pilot's
circuit, both protocols on one wiring) and
`products/physics-lab/examples/live-campaign-led-pair.toml` (two red LEDs
behind 100 ohm, at most 20 mA at 2 V) with `--mode live`.

**Limits.** No live campaign, model campaign, or dataset of this part has
been recorded yet: they are the owner's, at the bench and with a key. The
fake SDK shows the square wave's SDK calls, not the device's output. The
LED model has no series resistance of its own and no temperature
dependence. The coil-resistance measurement that discriminates between the
explanations of the pilot's discrepancy is reserved for F155.

### The LED measurement, step 1 (Issue #633)

The owner's two runs of the LED pair on 2026-11-26 were valid
measurements and failed the held-out check; an analysis traced it to a
zero error of channel 2 on the 50 V range, its noise, an unequal pair, and
a model without a series resistance of the LEDs. Step 1 adds version 2 of
the amplitude response, `f633-amplitude-response-2`
(`pbc.products.physics_lab.led_reference`), beside version 1, which the
runs of 2026-11-26 keep with their results.

**Ranges by declared circuit.** The input ranges are a property of the
declared circuit (`campaign.CIRCUIT_RANGES`): the series RLC circuit keeps
channel 1 on the 5 V range and channel 2 on the 50 V range; the LED pair
puts channel 2 on the 5 V range too (plus or minus 2.5 V; the pair's
voltage never exceeds the source's 2 V). The live adapter is opened with
the ranges of the plan and reads them back; the quality gate's rails are
made from the same `InputRanges`, so the two cannot differ. An RLC plan
gives the same ranges, rails, envelope, and run record as before; a replay
of an export takes the ranges its run record names, and the old ones when
it names none. Version 1 of the LED pair takes the same ranges: a live
run of `live-campaign-led-pair.toml` (`f145-amplitude-response-1`) now
opens channel 2 on the 5 V range, where the runs of 2026-11-26 had the
50 V range; the run record's `input_ranges` tells the two apart (absent
in the exports of 2026-11-26, which the default ranges then stand for).

**The sequence of version 2.** The plan (`amplitude_protocol = 2`) runs,
each configuration set by hand and confirmed with the output off:

1. the instrument zero: both scope inputs at the ground rail, the output
   off, `zero_captures` captures on the ranges of the series;
2. reference (b): the LEDs replaced by a known resistor (1 kohm) to
   ground, a linear divider with a known ratio, at every amplitude of the
   series: the ratio, the resistor read from the current, and the
   harmonics against the noise (no nonlinearity where there is none);
3. reference (a): the LEDs removed, so that channel 2 reads the source
   through the resistor: the channels' relative gain (expected 1), the
   difference of their fundamentals (expected 0 V), and the harmonic floor
   of each channel (the largest second or third harmonic, expected 0);
4. the LED series of version 1, with its refinements and retries;
5. the instrument zero again.

**The pre-check** opens every driven configuration at the lowest
amplitudes (0.2 V and 0.5 V): the fundamental of the response over the
source's must equal the configuration's linear ratio (1, or R_d / (R_d +
R) for the divider) within 3 %, every capture must pass the quality gate,
and the ranges read back must be the plan's. A failed pre-check switches
the output off, is recorded, and ends the segment as failed. The divider
comes first because it shows what the LED configuration cannot: with the
LEDs not conducting, a shorted resistor and swapped inputs give the ratio
1 there; in the divider they give 1 and 1.1, and a missing resistor gives
0 in every configuration. The current bound of 30 mA stays as it is.
Every segment passes the pre-check of a driven configuration before any
other step of it: a resumed campaign repeats it, with the ranges read
back from the reopened device, before it drives a reference or the series
again. The evaluator recomputes each verdict from the export with the
ranges read back of the run record.

**The residual risk.** A resistor shorted or bypassed only while the bench
is rewired to the LED configuration, after the divider has passed, passes
the LED pre-check, and the series then drives up to its highest
amplitude (2 V in step 1, 2.3 V with step 2's plan); the series' own
ratio cannot show it in time (the declared LEDs lower it by 3 % only near
1.8 V). The safety against it is the learner's: the prompt of the LED
configuration asks to check that the resistor is in place and that no lead
bypasses it before confirming.

**Before the device opens** a live campaign of version 2 refuses to start
without the bench conditions of its `[bench]` table: the plug-in time
with its zone, the room temperature, and the series resistor measured out
of circuit (the reading, the meter's leads shorted, its range, and its
stated accuracy). It refuses when the resistor, the leads' reading
subtracted, is below the declared value by more than the meter's accuracy
plus 1 %, and before 45 minutes after the plug-in. All of it enters the
run record with the device's own monitor.

**The zero correction** subtracts the mean of the zero captures before
the series from every driven capture, never the mean of a driven capture:
an unequal pair rectifies, and its physical DC component is kept and
reported.

**The report** states under separate headings the precision of the fit
(n, I_s, and the voltage at 1 mA with the fit's standard errors); the
systematic uncertainty (the shift of n and of the voltage at 1 mA under
the resistor's uncertainty, the zero's own standard error and its change
during the series, the channels' relative gain of reference (a), and half
a step of the range, and their sum in quadrature); and the validity of the LED model: the
residuals of the pair's voltage against the one the fitted LEDs give for
the measured source, binned by the predicted current from 10 µA up; each
polarity fitted apart and their voltages at 1 mA compared; the even
harmonics against the noise; and version 1's held-out check. One failed
check gives "model not valid for these data", however precise the fit,
and the campaign's verdict is then false. The asymmetry, the polarities'
difference with its error, the even harmonics, and the DC component, is
reported and never rejects a measurement.

**Shown on the simulator.** The simulated LED bench of version 2 has the
noise of the 5 V range (0.3 mV) and takes an instrument offset, a
relative gain of channel 2, an unequal pair, a series resistance of the
LEDs (`led_pair.RealLEDPair`), and the wiring faults; the tests of
`tests/unit/test_led_reference.py` show that an offset of 44 mV gives the
fit of no offset, that the references report no nonlinearity and recover
the divider, that the pre-check refuses each fault, that an unequal pair
is reported asymmetric and an equal one is not, and that LEDs with 10 ohm
of series resistance give a precise fit and the verdict "model not
valid" (the held-out check fails by many standard errors; within the
fitted range a larger n absorbs the resistance). The agent route runs
version 1 only.

**Commands.** `products/physics-lab/examples/campaign-led-pair-v2.toml` on
the simulator; `products/physics-lab/examples/live-campaign-led-pair-v2.toml`
with `--mode live` at the owner's bench, after the owner's approval of the
pull request; the program asks for each configuration on the terminal.

**Limits.** Nothing of version 2 has been measured. Whether the device
reads back its ranges exactly as set is unknown: the pre-check accepts a
read-back within 10 % of the plan's range, which tells the 5 V range from
the 50 V range. The residual check tests the model where it extrapolates
but is blind to a series resistance within the fitted range, which the
held-out check sees; the agreement at two combined standard errors makes
a correct model fail the held-out check or the polarities by chance now
and then.

### The LED measurement, step 2: the limit at 2.3 V (Issue #633)

Step 1 was measured by the owner on 2026-12-08: within 2.0 V the pair
conducts little (the response 2.6 % below the source at 2.0 V). Step 2,
approved for implementation by the owner on 2026-12-08, raises the
amplitude limit of the declared LED pair, and of nothing else.

**The limit by declared circuit.** `bench.lab_envelope` takes the
amplitude limit of the plan's declared circuit from
`bench.amplitude_limit_v`: 2.3 V for the LED pair under version 2 of the
amplitude response when its series resistance at its 1 % lower tolerance,
the resistance of the current bound, is at least 99 ohm (at least
100 ohm declared): 2.3 V / 99 ohm = 23.2 mA, under the 30 mA bound, which
stays. The limit is a check of the declared value, not of the physical
resistor: step 1's bench check accepts a measured resistor below the
declared one by up to the meter's accuracy plus 1 %, about 95 ohm with a
meter accurate to 4 ohm, where 2.3 V drives at most about 24 mA, still
under the bound.
Every other plan keeps the envelope's 2.0 V: the series RLC circuit with
any resistance, the LED pair under version 1 (so that F145's protocol
label keeps one configuration), and an LED pair declared below 100 ohm.
`protocol.bench_envelope` and `protocol.live_envelope` are unchanged, so
the discovery lab's envelope (registration 1.6) is too. The rule is the
same in the simulated, the recorded, and the live mode; the limit a run
ran under is in its run record's envelope. Nothing above 2.3 V is
permitted for any plan.

**The capture at 2.2 V first.** In each driven configuration (the divider,
the open reference, the LEDs), an amplitude above 2.2 V
(`led_reference.STEP_UP_V`) is driven only after a valid capture of that
configuration at 2.2 V with no channel clipped in the same segment.
`campaign.Campaign` enforces it below every route: when the segment holds
none, it measures one first, with the configuration's own stage; when
that capture is invalid or clipped, the output goes off, the capture is
recorded, and the segment ends as failed. A resumed segment repeats it,
after its pre-check, before anything above 2.2 V.

**The protocol version stays `f633-amplitude-response-2`.** The sequence,
the stages, the analysis, the export, and the evaluator are those of
step 1; the amplitudes are data of the plan (in its digest), and the
limit is in the run record. The runs at 2.0 V and below replay as before.
The plan `products/physics-lab/examples/live-campaign-led-pair-v2-2v3.toml`,
beside step 1's (unchanged), goes from 2.0 V to 2.3 V in steps of 0.05 V.

**Channel 1 at 2.3 V.** The 5 V range reads plus or minus 2.5 V, and the
gate calls a sample clipped from half a converter step (0.15 mV) below
it. At 2.3 V the source's peak, with channel 1's instrument zero (within
3 mV on the owner's device, changing by 1.6 mV during the series of
2026-12-08) and its noise (rms at most 0.36 mV), stays about 0.19 V (8 %
of the amplitude) below the rail. Channel 2 reads at most the source.

**Unchanged.** The measured resistor and its refusal, the 45-minute wait,
the pre-checks, the ranges read back, the prompt of the LED configuration,
the clipping gate, and the 30 mA bound. The residual risk of step 1
stands, at a higher amplitude: a resistor shorted or bypassed while the
bench is rewired to the LEDs is seen by no check, and the series then
drives up to 2.3 V; the learner's check before confirming the LED
configuration is the safeguard.

**Limits.** Nothing above 2.0 V has been measured. The agreement checks
compare at two combined standard errors at every amplitude, so a correct
model fails one of them by chance more often over a longer series: in
simulation the ideal pair of the 2.3 V plan gives "model not valid" for
one seed of three, as step 1's plan does now and then.

### The speaker's impedance (Issue #691)

A bonus measurement on the Analog Discovery 3 before 2026-12-15: the
electrical impedance of the owner's 8 ohm, 1 W, 40 mm speaker against
frequency, across its mechanical resonance, through a known series
resistor; a mechanical resonance read electrically. The plan and the
registration are `.agents/plans/691-speaker-impedance.md`; the protocol
is `f691-impedance-response-1` (`pbc.products.physics_lab.speaker`), the
model `pbc.electromagnetism.loudspeaker`.

**The circuit** `series-speaker`: W1 → R_s (100 ohm) → node A → the
speaker → ground, scope 1+ at W1 and 2+ at node A, both channels on the
5 V range. The speaker's impedance is Z = R_s H / (1 - H), H the response
over the source. The reference configuration puts a known resistor
(22 ohm) in the speaker's place.

**The lower frequency limit, for this circuit only.** A speaker of this
size resonates below the live envelope's 1 kHz; the registration
considers resonances from 150 Hz and needs a third of that, 50 Hz. The
live envelope of `series-speaker` alone goes down to 50 Hz
(`protocol.SPEAKER_LIVE_LOW_HZ`, passed only by `bench.lab_envelope` for
this circuit; `live_envelope` takes no other value); every other circuit
keeps 1 kHz, and its envelope is limit for limit the one of before. The
amplitude limit, the current bound of 30 mA, the samples, the sample
rate, the timeout, and the clipping gate do not change. At the plan's 1 V
the bound computes 10.1 mA (1 V over 99 ohm); the speaker's impedance has
a positive real part at every frequency, so a lower frequency never draws
more than the amplitude over R_s. At 50 Hz a capture is 8 periods at 64
samples per period, 3.2 kS/s over 0.16 s; the live adapter waits 0.2 s
after each change of the excitation for this circuit (10 ms otherwise),
for the moving system's ringing to decay.

**The sequence.** The pre-check of the reference at 0.2 V and 1 kHz (the
ratio within 3 % of R_ref / (R_s + R_ref), the phase within 2 degrees),
the reference at the 41 sweep frequencies from 50 Hz to 10 kHz, the
pre-check of the speaker at 0.2 V and 1 kHz (|Z| from 4 to 80 ohm), the
sweep, and on the adaptive route 8 refinements around the peak of |Z| and
one retry of an invalid point. A failed pre-check switches the output off
and ends the campaign; every pre-check is made inside the 1 kHz limit of
every other circuit. A live campaign refuses to start without the series
and the reference resistor measured out of circuit; the agent route does
not run it.

**The report** keeps apart the precision (R_e, L_e, R_es, f_s, Q_ms with
the fit's standard errors, eight held-out sweep frequencies left out), the
systematic terms (the series resistance's uncertainty, the channels'
relative gain and phase from the reference, the converter's step), and the
model's validity (the held-out frequencies within 5 %, the residuals below
f_s / 2, around f_s, and above 2 f_s each within 5 % rms); the linear
reference (within 2 % and 1 degree at every frequency) checks the
measurement chain. A failed check is kept and reported; the verdict is
true only when the reference and the model hold. The evaluator recomputes
everything from `raw.csv` and the run record, and the recorded mode
replays the export.

**Limits.** Nothing has been measured; the owner measures with the
supervisor after approving the exact head, before 2026-12-15. The dataset
(ADR 007, the device as AD3-001, the raw data on Zenodo) follows the
measurement in a later pull request. The lumped model has one mechanical
mode and a lossless coil inductance; a cone break-up or the coil's eddy
currents below 10 kHz show as a failed band, not as a wider interval.

