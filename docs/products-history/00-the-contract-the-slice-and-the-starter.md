# Products history: The title, the introduction, the instrument contract, the slice, and the starter
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1 to 146.
# The Part B products: the instrument contract and the Autonomous Physics Lab slice

The Part B capstones deliver learner-run local applications (ADR 022
decision 5, requirements decision 42). This page describes what F138
delivered for them: the instrument contract, the simulator vertical slice of
the Autonomous Physics Lab, the starter and its pin, and the decision record
of the slice, which settles the unresolved questions 19 (optional dependency
packaging) and 21 (the frontend of the local products), and the record of
F140's desk spike, a recommendation on the questions 17 (the device) and
18 (the budget), which the owner decided on #508 on 2026-11-13
(<https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429>): the
Analog Discovery 3 Pro Bundle (DigiKey NL 471-060) and a maximum budget
of EUR 1,000 ("The owner's decision" below), and the record of F140's
physical pilot of 2026-11-22: a go for the live adapter of the Analog
Discovery 3 within its operating limits (the last section). The learner's
own material is `products/physics-lab/README.md`.

## The instrument contract (`pbc.instruments`)

A caller never holds a device driver. It holds an `Instrument`, which wraps
the driver of one execution mode and enforces the safety envelope before an
operation reaches the device (invariant I34):

- **Ranges.** Every quantity has its permitted range with its unit
  (`Limit`); the excitation's amplitude and frequency and the acquisition's
  sample rate and length are checked before the driver is called. A value
  that is not a finite number in range is refused.
- **Interlocks.** A condition that must hold before the output goes on
  (`Interlock`); the product's is `circuit-confirmed`, the learner's
  confirmation that the prepared circuit is connected. The product never
  rewires a circuit.
- **Timeouts.** Each driver call runs under the envelope's timeout; a call
  that does not return in time is refused, the output is switched off, and
  the instrument halts.
- **Stop.** `request_stop` switches the output off at once, from any
  thread, also during an acquisition, whose data are then not handed out;
  every later operation is refused.
- **State.** `snapshot` gives the mode, the device or model, the output,
  the halt reason, the operation counts, and the envelope.

The limits are code, not prompt text: they hold whatever the caller is, the
scripted route, the agent's tools, or the local interface
(`tests/unit/test_instruments.py`, with a fake live driver that records
every call it receives).

**Execution modes.** Every run record (`InstrumentRun`) names its mode, the
device or model with its calibration, the configuration, the units, the
processing, and the timestamps:

- *simulated*: `pbc.instruments.simulated`, a bench over the series RLC
  circuit of `pbc.electromagnetism.circuits` (EM5's L and C, R = 100 ohm),
  integrated in time from rest through a settling time, with seeded noise;
- *recorded*: `pbc.instruments.recorded`, a declared sample replayed
  capture by capture. It answers only the settings it holds and refuses any
  other, and its run record is never a new experiment, which the record
  refuses to state. EM8's RLC data has no granted dataset gate, so the
  slice uses a synthetic sample written from the simulated bench and
  declared `simulated`; it is regenerated from its seed and never committed;
- *live*: the Analog Discovery 3 through the vendor's WaveForms SDK,
  `pbc.instruments.analog_discovery` (F140's physical pilot, the last
  section of this page), under the live bench's envelope with its current
  bound. It is imported only by the command line's live mode, and its SDK
  is the learner's own installation, never a locked dependency. A recorded
  run may also replay a live export, the pilot's dataset `ad3-rlc-pilot`,
  under the envelope and the circuit it was recorded with.

The physical model (`pbc.electromagnetism`), the instrument layer
(`pbc.instruments`), and the orchestration (`pbc.products.physics_lab`) are
separate packages.

## The slice: one protocol end to end (`pbc.products.physics_lab`)

The frequency-response protocol measures the gain and the phase of
V_C / V_S at each frequency from the phasors of whole periods after the
transient, estimates f0 where the phase crosses -90 degrees and Q from the
two bracketing points through the second-order response, and has the
evaluator recompute every point from the exported raw samples and compare
f0 and Q with the closed form of the circuit (1 % and 3 %), which the route
never sees.

- **The scripted baseline** reaches the protocol without a model: a
  log-spaced sweep and a refinement between the two points that bracket
  -90 degrees.
- **The bounded agent** runs in the harness of ADR 004 with one allowlisted
  operation, `measure(frequency_hz, amplitude_v)`, bounded by the envelope
  and validated twice (by the harness and by the instrument), with a budget
  of measurements; it receives the gain and the phase and nothing else. Its
  route is verified by replay from `products/physics-lab/fixtures/`: every
  recorded call is executed again on a fresh bench with the same seed, and
  a mismatch fails. Its own answer is kept as an unverified candidate
  report.
- **Evidence.** Each run writes a ledger of `pbc.evidence`: the task with
  the execution mode in its environment, the attempt with its raw-data
  artifact, the evaluator's evaluation, the agent's report apart, and the
  claim with its derived status.
- **Export.** `raw.csv`, `points.csv`, `report.md` with
  `frequency-response.svg`, `run.json`, and `evidence.json`.
- **Command.** `uv run --locked --extra physics-lab python -m
  pbc.products.physics_lab run --input
  products/physics-lab/examples/frequency-response.toml --out <directory>`.

The committed replay traces (ADR 022 decision 8) live only at
`products/physics-lab/fixtures/`, the product's one fixture location, which
the committed-artifact check exempts and nothing more
(`tests/support/lesson_checks.py`). They were written by
`pbc.products.physics_lab.agent.ScriptedClient`, a deterministic policy that
is not a model, and are marked `"placeholder": true`; a learner may record a
live trace with their own key.

## The starter and its pin

`products/physics-lab/starter/` is the project a learner copies: it imports
only verified components of `pbc`, has places marked `YOUR WORK`, and its
tests replay `fixtures/starter-agent.json`. Its pin is the `rev` of `pbc`
in its `pyproject.toml`, installed by the repository's Git address.

`python -m pbc.products.starters`, the check `starters` of
`scripts/verify.conf`, checks every starter twice (ADR 022 decision 5):
against the current tree, and at its pin, by taking the pinned commit's
`src/` from the repository's own history with `git archive` (no fetch; the
CI job of the group `code` checks out the full history), confirming that
`pbc` is imported from it, and running the starter's tests. A pin must be
the full hash of a commit in the history of `HEAD`. A `pending` pin is
skipped, and the output names the skip. The pinned commit runs with the
dependencies of the current environment, and only `src/` comes from the
pin: the starter's tests and its trace in `products/physics-lab/fixtures/`
come from the current tree.

**Bootstrap and the pin bumps.** A new starter's pin is `pending` and its
at-pin check is skipped; its first pin bump, a small change after its
feature merged, sets the pin to a merged commit of `main` and ends the
skip, and a pin never returns to `pending`. The physics-lab starter's first
pin bump came later than F138 planned, with Issue #610 (2026-11-23),
which set the pin to 84d1477bbfef063a0bec3ca1d92c94787a2c8fcf, the commit
of F140 on `main`.

**Keeping the pin current.** The pin is bumped in a small change after a
merged feature changed what the starter imports from `pbc` or the trace
its tests replay, never inside that feature, whose commit is not yet on
`main`: the change sets `rev` to the commit of that feature on `main` (CI
passed on it) and runs the `starters` check, whose at-pin half shows that the starter's
tests pass against that commit's `src/`. A feature that changes neither
leaves the pin where it is; the at-pin check keeps running against it, so
a later change of the starter that the pinned `pbc` cannot run fails its
pull request and asks for the bump.

