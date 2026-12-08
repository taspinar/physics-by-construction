# Plan: the LED measurement, step 2: the limit of `led-pair` at 2.3 V (Issue #633)

Source: Issue #633, the section "Step 2" and the "Session instructions for
step 2 (2026-12-08)"; ADR 020 (risk levels), ADR 022 (the products, the
instrument contract); `docs/products.md`; `products/physics-lab/README.md`.
Step 1 is merged (`dadcbc7`, plan `633-led-measurement-step1.md`) and was
measured on 2026-12-08. The owner's go for the implementation of step 2 is
of 2026-12-08; the approval of its head for a measurement and the merge are
later decisions of the owner.

Skills: none (no new or changed figure, page, or lesson teaching: the
amplitude response's figures are drawn as before, over more amplitudes;
SA9 is not changed)

Risk: Level 3 by assessment (the Issue): the amplitude limit of the
envelope changes for one declared circuit. Approval request
`.agents/approvals/633.md`.

## Scope

Exactly the Issue's step 2: the amplitude limit of the declared circuit
`led-pair` becomes 2.3 V with at least 99 ohm in series; every other
circuit keeps 2.0 V; the current bound stays 30 mA; nothing above 2.3 V.
Every safety mechanism of step 1 stays as it is (the measured resistor and
its refusal, the 45-minute wait, the pre-checks, the ranges read back, the
wiring prompt of the LED configuration, the clipping gate).

## Design

**Where the limit lives.** `bench.lab_envelope` builds the envelope of a
plan; it is the one place that knows the declared circuit. It replaces
the amplitude limit of the envelope by `bench.amplitude_limit_v(plan)`:

- 2.3 V (`LED_PAIR_LIMIT_V`) for the declared `led-pair` under version 2
  of the amplitude response when its series resistance at its lower
  tolerance (the resistance of the current bound) is at least 99 ohm
  (`LED_PAIR_LIMIT_MIN_OHM`): 2.3 V / 99 ohm = 23.2 mA, under the 30 mA
  bound, which stays;
- the envelope's own 2.0 V otherwise: the RLC circuit, a version-1 plan of
  the LED pair, and an LED pair declared with less than 99 ohm.

`protocol.bench_envelope` and `protocol.live_envelope` are not changed:
their 2.0 V stays the default of every circuit, the discovery lab's
`live_envelope(100 ohm)` (registration 1.6) included. The same rule holds
in the simulated, the recorded, and the live mode, so a simulation shows
what the live run will do. The envelope with its limit is in the run
record (`envelope` of the instrument's run record), so a run records the
limit it ran under.

**Why version 2 only.** The step-up gate below and the pre-checks exist in
version 2 alone; version 1 (F145's, the runs of 2026-11-26) keeps 2.0 V,
so that a version-1 label also keeps meaning one configuration.

**The capture at 2.2 V first (the Issue's risk row).** `Campaign._execute_v2`
drives an amplitude above 2.2 V (`led_reference.STEP_UP_V`) in a driven
configuration (the divider, the open reference, the LEDs) only when this
segment holds a valid capture of that configuration at 2.2 V with no
channel clipped. When it holds none, the campaign first measures one, with
the stage of that configuration (`reference-divider`, `reference-open`,
or `sweep`); when that capture is invalid or clipped, the output goes off,
the capture is recorded, and the step is refused (the segment ends as
failed). The check counts the segment's records only, so a resumed
segment repeats the capture at 2.2 V before 2.3 V, after its pre-check.
It is enforced in the campaign, below every route (adaptive, scripted),
so no policy can skip it; a replay reproduces it from the recorded
captures. Amplitudes up to 2.2 V are not gated.

**The protocol version stays `f633-amplitude-response-2`.** The sequence,
the stages, the analysis, the export, and the evaluator are unchanged; the
amplitudes are data of the plan (in its dictionary and digest), and the
limit is in the run record's envelope. A capture at 2.2 V that the gate
inserts has a stage of the protocol and is analysed like any other. The
runs made so far (all at 2.0 V or below) replay and evaluate as before.
A new version would separate data that the same procedure produced.

**The example plan.** `live-campaign-led-pair-v2-2v3.toml` beside
`live-campaign-led-pair-v2.toml` (not changed): the amplitudes of step 1
up to 2.0 V, then 2.05 to 2.3 V in steps of 0.05 V (2.2 V among them),
the budget raised for the longer reference series; `[bench]` left for
the bench.

**Channel 1 at 2.3 V.** The 5 V range reads plus or minus 2.5 V; the gate
calls a sample clipped from 2.5 V less half a step of the 14-bit converter
(0.15 mV). At 2.3 V the peak, with the instrument zero of channel 1
measured on 2026-12-08 (a few mV, changing by 1.6 mV during the series)
and its noise (rms at most 0.36 mV), stays about 0.19 V (8 % of the
amplitude) below the rail. Channel 2 reads at most the source (the open
reference) on the same range.

## Steps

1. `bench.amplitude_limit_v` and the limit in `lab_envelope`.
2. `led_reference.STEP_UP_V` and the gate in `Campaign._execute_v2`.
3. The example plan.
4. Tests (`tests/unit/test_led_reference.py`): the limits of each circuit
   and mode; 2.3 V at 99 ohm under the bound, 2.3 V below 99 ohm refused;
   an RLC plan above 2.0 V refused; the gate in simulation (the 2.2 V
   capture first, a clipped 2.2 V capture stops before 2.3 V, a resumed
   segment repeats it); the example plan loads and runs in simulation.
5. `docs/products.md`, `products/physics-lab/README.md`.

## Expected conflicts with pull request #694 (Issue 691)

Checked with `git merge-tree` against `origin/feature/691-speaker-impedance`
on 2026-12-08; three files conflict, each resolved by keeping both sides:

- `src/pbc/products/physics_lab/bench.py`, `lab_envelope`: #694 chooses
  the lower frequency limit by circuit in the body; this change replaces
  the amplitude limit in the last line (`_amplitude_limit`). Keep #694's
  body and this return statement. `protocol.py` is not touched here.
- `src/pbc/products/physics_lab/campaign.py`, `Campaign._execute_v2`: #694
  makes it generic over a module `v2` (the speaker's or the LED pair's);
  this change adds one line, `self._step_up(wanted, step)`, before the
  measurement. Keep #694's lines and that call; `_step_up` imports
  `led_reference` itself and does nothing for a configuration that is not
  one of the LED pair's (`MEASURING`), so the speaker is not affected.
- `docs/products.md`: both add a section after step 1's; keep both.

`products/physics-lab/README.md` and `tests/unit/test_led_reference.py`
merge without conflict.
