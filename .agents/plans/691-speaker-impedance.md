# Plan: the impedance of a small loudspeaker around its resonance (Issue #691)

Source: Issue #691 (an AD3 bonus measurement, approved by the owner on
2026-12-07, before 2026-12-15); ADR 007 (declared datasets), ADR 020 (risk
levels), ADR 022 (the products, the instrument contract); `docs/products.md`
("Operating limits"); `products/physics-lab/README.md`; the plan of Issue
#633 step 1 (`.agents/plans/633-led-measurement-step1.md`), on whose branch
this one is built (pull request #692, draft) and whose pre-check,
reconfiguration, and bench check it reuses rather than copies.

Skills: none (no new or changed figure, page, or lesson teaching: the
campaign report gains a text section and a table; where the result is
shown is the owner's later decision, outside this Issue)

Risk: Level 3 by assessment (the Issue): a safety limit of the device, the
lower frequency limit of the live envelope, changes for one declared
circuit. Approval request `.agents/approvals/691.md`. No other limit
changes: the amplitude limit (0.01 V to 2 V), the current bound (30 mA,
amplitude over the declared series resistance at its lower tolerance),
the samples and the timeout per call, the clipping gate, and the
frequency limits of the series RLC circuit and the LED pair stay as they
are.

## The circuit

The declared circuit `series-speaker`:

    W1 -> R_s (100 ohm declared) -> node A -> the speaker -> ground
    scope 1+ at W1, 2+ at node A, both minus at ground

The speaker is the 8 ohm, 1 W, 40 mm type on hand. The response over the
source is H = Z / (R_s + Z), so the speaker's impedance is

    Z = R_s H / (1 - H).

The reference configuration replaces the speaker by a known resistor R_ref
(22 ohm declared, the smallest value on hand, near the speaker's own
impedance) and changes nothing else. The product never rewires: the learner
sets each configuration with the output off and confirms it, as in Issue
#633 (`Campaign` asks through `reconfigure`).

## The frequency range and the proposed lower limit

**What the measurement needs.** The lumped model (below) is determined
only when the data cover the flat part below the resonance (where Z is
close to R_e), the resonance itself, and the rise of the coil's inductance
above it. A 40 mm speaker of this kind resonates between about 150 Hz and
800 Hz (not measured; the value is what the data determine). The lowest
frequency needed is a third of the lowest resonance considered:

    lowest frequency = 150 Hz / 3 = 50 Hz.

The highest is 10 kHz, inside the present envelope, where the coil's
inductance is seen and the cone's break-up of a 40 mm cone is not yet
dominant (the model's validity check reports it if it is).

**The proposed limit, for `series-speaker` only: 50 Hz** (the present
1 kHz stays for every other circuit). It is the lowest frequency the
registration asks for, with no margin below it, so a plan that asks less
is refused by the envelope. The pre-check is made at 1 kHz, inside the
present limit, so the device is first driven below 1 kHz only after the
pre-check of the configuration has passed.

**The capture it implies.** Each point is 8 periods at 64 samples per
period (513 samples). At 50 Hz: 3.2 kS/s (above the envelope's 1 kS/s),
0.16 s of capture. At 10 kHz: 640 kS/s, 0.8 ms. The live adapter waits
0.2 s after each change of the excitation before a record starts
(`settle_s` of the driver, 10 ms for every other circuit): the moving
system's transient decays with the time constant Q_ms / (pi f_s), about
6 ms for Q_ms = 3 at 150 Hz, so 0.2 s is more than 30 of them. The
simulated bench computes the steady state and needs no wait.

**Why the lower frequency does not weaken the other bounds.** The current
is at most the amplitude over the series resistance at every frequency,
because the speaker's impedance has a positive real part (its DC
resistance) at every frequency; a speaker shorted or missing still leaves
R_s in series. At the plan's 1 V the bound computes 1 V / 99 ohm =
10.1 mA, at the envelope's 2 V 20.2 mA, under the 30 mA bound. The power
in the speaker at 10 mA peak is about 0.5 (0.010 A)^2 x 8 ohm = 0.4 mW,
far below its 1 W rating; the cone's excursion at that current is of the
order of ten micrometres. The output stays a sine with no DC offset.

## The current bound

1 V amplitude over R_s = 100 ohm declared, 99 ohm at its lower tolerance
(`bench.RESISTANCE_TOLERANCE`): 10.1 mA, within 30 mA. The live envelope
of `series-speaker` carries the same current limit as every circuit; the
series resistor carries the bound, because the speaker's DC resistance is
low (about 7 ohm) and is not counted in it.

## The registration

Fixed before any data; the code holds the same values
(`pbc.products.physics_lab.speaker`, the example plans
`products/physics-lab/examples/campaign-series-speaker.toml` and
`products/physics-lab/examples/live-campaign-series-speaker.toml`). A
failed check is kept and reported, never repeated until it passes.

**Settings.** Amplitude 1 V; the 41 frequencies spaced geometrically from
50 Hz to 10 kHz (the sweep); 8 periods at 64 samples per period per
capture; input ranges 5 V on both channels (the response is at most
0.4 V); the pre-check at 0.2 V and 1 kHz. Version
`f691-impedance-response-1`.

**The sequence.** Each step names its stage and the configuration it needs:

1. `precheck-reference`, then `reference` at every sweep frequency (the
   speaker replaced by R_ref);
2. `precheck-speaker`, then the `sweep`, the `refine` points, and a
   `retry` of an invalid point (the speaker in place).

The refinement (adaptive route only, a rule fixed here): 8 frequencies
spaced geometrically between the two sweep neighbours of the sweep point
of largest |Z|, both neighbours excluded. A retry repeats an invalid
point once. The scripted route makes neither.

**The pre-check** at 0.2 V and 1 kHz, before each driven series. In the
reference configuration: |H| within 3 % of R_ref / (R_s + R_ref)
(measured values when given) and its phase within 2 degrees of zero. With
the speaker: |Z| between 4 ohm and 80 ohm (half and ten times the nominal
8 ohm), which a missing speaker (|Z| = 1 Mohm of the input) or a short
(|Z| near 0) fails. Both also need a valid capture and the input ranges
read back as the plan's. A failed pre-check switches the output off, is
recorded, and ends the segment.

**A valid capture.** The quality gate of F145 (no sample at the rails, at
most 1 % lost, above the Nyquist rate, the source swinging at least half
the amplitude), then a sine fit of each channel at the excitation
frequency (`resonance.analyse_point`).

**The model.** The voice coil's resistance and inductance in series with a
parallel resonant branch (the moving mass, the suspension's compliance,
and the mechanical losses, seen electrically):

    Z(f) = R_e + j 2 pi f L_e + R_es / (1 + j Q_ms (f / f_s - f_s / f)).

Five parameters: R_e, L_e, R_es, f_s, Q_ms
(`pbc.electromagnetism.loudspeaker`).

**The fit.** Weighted least squares of the real and the imaginary part of
Z at every valid sweep and refine point that is not held out, each part
weighted by its standard error propagated from the gain's and the phase's
errors; the parameters as logarithms (all positive); the covariance from
the Jacobian, scaled by the reduced chi-square when that is above one.
R_s is the measured series resistance when given, the declared one
otherwise.

**The checks.**

- *The linear reference*: the reference resistor's impedance from every
  valid reference point, R_s H / (1 - H), within 2 % of R_ref in magnitude
  and within 1 degree of zero in phase. Measured values of R_s and R_ref
  are used when given.
- *The held-out frequencies*: every fifth sweep frequency from the third
  (indices 2, 7, ..., 37: 8 frequencies) is left out of the fit; the fit
  predicts Z there within 5 % (|Z_measured - Z_predicted| / |Z_predicted|).
- *The residuals by band*: the root mean square of the relative complex
  residual of the fitted points below f_s / 2, from f_s / 2 to 2 f_s, and
  above 2 f_s, each at most 5 %.

The model is "valid for these data" when the held-out check and every band
pass. The measurement chain is checked by the reference. The verdict of
the campaign is true only when both hold.

**The report keeps three things apart**, each under its own heading:

- *the precision*: the five parameters with the fit's standard errors and
  the reduced chi-square;
- *the systematic terms*, each as a shift of every parameter and their sum
  in quadrature: the series resistance's uncertainty (the meter's stated
  accuracy, or 1 % of the declared value when not measured); the channels'
  relative gain and phase, from the reference (the fit made again with H
  divided by the reference's measured over its expected ratio at each
  frequency); the range's resolution (one step of the 14-bit converter on
  the 5 V range over the smallest response amplitude), reported;
- *the model's validity*: the held-out check and the bands, and the
  verdict.

## Bench conditions of a live run

Required before the device is opened: the series resistor and the
reference resistor measured out of circuit (`resistance_measured_ohm`,
`reference_measured_ohm`), the leads' zero, the meter's range and its
stated accuracy; the plug-in time and the room temperature are recorded as
given. No wait after the plug-in is required: the analysis uses ratios of
fundamentals, which the channels' offsets do not change. A series resistor
below the declared value by more than the meter's accuracy plus 1 % is
refused, as in Issue #633.

## Data

A declared dataset under ADR 007, made after the measurement (a later
pull request, since the data do not exist before it): the export's
`run.json`, `measurements.csv`, and `report.md`, with `raw.csv` within the
samples cap, in `data/samples/`, with its entry in `data/registry/`; the
device named AD3-001, never its serial; the complete raw data on Zenodo,
published by the owner; CI independent of Zenodo. The measurement and its
reference are reproducible from the export alone: the recorded mode
replays it (`--mode recorded --sample <export>`) and the evaluator
recomputes every number from `raw.csv` and the run record.

## Steps

1. The model (`pbc.electromagnetism.loudspeaker`) and the simulated bench
   with its two configurations (`pbc.instruments.simulated`).
2. The circuit, the protocol, and the plan's fields
   (`campaign.SERIES_SPEAKER`, `campaign.IMPEDANCE_RESPONSE`); the fields
   of the speaker are left out of every other plan's dictionary, so their
   digests and run records do not change.
3. The live envelope's lower limit by circuit (`protocol.live_envelope`,
   `bench.lab_envelope`), the driver's settle time by circuit.
4. The sequence, the pre-check, the analysis, and the report section
   (`pbc.products.physics_lab.speaker`); the evaluator, the export, the
   replay, and the command line (`lab`, `campaign_report`, `__main__`).
5. The example plans; the tests: every other circuit keeps its limits, a
   frequency below this circuit's limit is refused, the simulated campaign
   recovers the model, its export replays to the same numbers, the checks
   fail on a wrong model and a wrong reference.
6. The documentation (`docs/products.md`, `products/physics-lab/README.md`,
   the module map).
7. After the owner's approval of the head: the measurement with the owner
   before 2026-12-15, its export kept; then the dataset (a later pull
   request).
