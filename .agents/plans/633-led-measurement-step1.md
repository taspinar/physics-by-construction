# Plan: the LED measurement, step 1 (Issue #633)

Source: Issue #633 ("F145 follow-up: the LED measurement with fitting input
ranges, a verified zero, linear references, and a pre-check"), step 1 only;
ADR 020 (risk levels), ADR 022 (the products, the instrument contract);
`docs/products.md`; `products/physics-lab/README.md`. Step 2 (2.3 V) is not
approved and is not part of this plan.

Skills: none (no new or changed figure, page, or lesson teaching: the report
gains text sections only, the figures are drawn as before, and SA9 is not
changed by step 1)

Risk: Level 3 by assessment (the Issue): the input ranges of the live
adapter and a pre-check before the output goes to its amplitude change how
the device is driven. Approval request `.agents/approvals/633.md`.

## Design

**Ranges by declared circuit (item 1).** `pbc.instruments.InputRanges`
holds the peak-to-peak range of each channel; its `rails` are half of it.
`campaign.CIRCUIT_RANGES` maps `series-rlc` to 5 V / 50 V (the present
values, `DEFAULT_RANGES`) and `led-pair` to 5 V / 5 V. The live adapter
takes the ranges at opening (default unchanged) and reads them back
(`input_ranges`); the quality gate's rails are made from the same
`InputRanges` (`quality.rails_of`). An RLC plan gives the same ranges,
rails, envelope, plan dictionary, and run record as before. A replay of an
export takes the ranges its run record names, and the old ones when it
names none, so the 2026-11-26 exports replay as before.

**A new protocol version (item 8).** `CampaignPlan.amplitude_protocol`
(1 by default, 2 new, `led-pair` only) with three fields of version 2
(`precheck_amplitudes_v`, `zero_captures`, `reference_resistance_ohm`).
A version-1 plan's dictionary and digest are unchanged (the fields of
version 2 are left out of it). Version 2 is `f633-amplitude-response-2`
(`pbc.products.physics_lab.led_reference`), example plans
`campaign-led-pair-v2.toml` and `live-campaign-led-pair-v2.toml`.

**The sequence of version 2 (items 2 to 4).** Steps of the amplitude
response, their stage naming the bench configuration:

1. `zero-before` (inputs at ground, output off), `zero_captures` times;
2. `precheck-divider`, then `reference-divider` at every amplitude (the
   LEDs replaced by the 1 kohm resistor to ground);
3. `precheck-open`, then `reference-open` at every amplitude (the LEDs
   removed);
4. `precheck-led`, then the LED series (`sweep`, `refine`, `retry`);
5. `zero-after`.

A change of configuration switches the output off and asks the learner to
rewire and confirm (`reconfigure`); unconfirmed, the campaign is refused.
In the simulated mode the stand-in rewires the simulated bench. A pre-check
compares the fundamental of the response with the source at the lowest
amplitudes against the configuration's linear ratio within
`PRECHECK_TOLERANCE`, and the ranges read back with the plan's; a failure
switches the output off, is recorded, and ends the segment as failed.

**The resistor and the bench (items 4, 7).** A live version-2 campaign
refuses to start without the measured series resistance (leads' zero,
the meter's range and stated accuracy), refuses when it is below the
declared value by more than the meter's accuracy plus 1 %, and refuses
before 45 minutes after the plug-in, with the room temperature required.

**The analysis (items 2, 5, 6, 9).** The instrument zero of each channel is
the mean of the `zero-before` captures; it is subtracted from every driven
capture (never the mean of a driven capture), the physical DC of the
pair's voltage is reported. The report states, each under its own heading:
the precision (the fit's standard errors), the systematic uncertainty (the
series resistance, the zero and its change, the relative gain of reference
(a), the range's resolution; each as a shift of n and of the voltage at
1 mA), and the validity of the model (binned residuals against the current,
each polarity fitted apart, the even harmonics, the held-out check), with
the verdict "model not valid for these data" when a model check fails.
The asymmetry (the two polarities' voltage at 1 mA and the even harmonics)
is reported, never a rejection. The evaluator recomputes all of it from
`raw.csv` and the run record.

## Steps

1. `InputRanges`, the adapter's ranges and read-back, the rails from the
   ranges; the identity test for an RLC plan.
2. The plan's protocol version and its fields; the example plans.
3. The simulated LED bench with configurations, instrument offsets, a
   relative gain, an asymmetric pair, a series resistance of the LEDs,
   and the wiring faults; the physics in `pbc.electromagnetism.led_pair`.
4. The sequence, the reconfiguration, the pre-check, the zero.
5. The resistor check, the bench conditions, the wait.
6. The analysis, the evaluator, the report.
7. The tests of the Issue's list; the documentation
   (`docs/products.md`, `products/physics-lab/README.md`).
