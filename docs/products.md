# The Part B products: the instrument contract and the four products

The Part B capstones deliver learner-run local applications (ADR 022
decision 5, requirements decision 42). This page states their current
state: the instrument contract they share, the first protocol of the
Autonomous Physics Lab as F138's slice built it, the starters and their
pins, and one short section per product. The decision records and the
dated record of every part are kept unchanged in
[`docs/products-history/`](products-history/README.md) (Issue #676, D3a;
the owner's decision 5 of 2026-12-09, requirements decision 45); this page
cites them where their rules still hold. The learner's own material is in
`products/<product>/` (its README, `WORKFLOW.md`, `RUBRIC.md`,
`ROUTES.md`, and `starter/`).

**Decisions in force from the records.**

- *Optional dependency packaging and the frontend* (requirements questions
  19 and 21): one optional group per product in `pyproject.toml`, locked
  in `uv.lock`, and one server-rendered page from the standard library's
  `http.server`, bound to the loopback interface, as the local frontend; settled by the decision record of the simulator slice (F138,
  2026-11-04, `docs/products-history/01-decision-simulator-slice-f138.md`).
- *The device and the budget* (questions 17 and 18): the Analog Discovery 3
  Pro Bundle and a maximum budget of EUR 1,000, the owner's decision of
  2026-11-13 on #508 after F140's desk spike
  (`docs/products-history/02-decision-instrument-desk-spike-f140.md`).
- *The live adapter*: a go for the live adapter of the Analog Discovery 3
  within its operating limits, F140's physical pilot of 2026-11-22
  (`docs/products-history/03-decision-physical-pilot-f140.md`, with its
  operating limits and what the go does not claim).
- *The guided route*: a narrower go of 2026-11-25; the manual route is the
  default and the guided route with Agent Codeyard is optional
  (`docs/products-history/05-decision-guided-route-f139.md`,
  `products/physics-lab/ROUTES.md`).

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
  refuses to state. The slice's own recorded sample is a synthetic one
  written from the simulated bench and declared `simulated`, regenerated
  from its seed and never committed; the measured data the products replay
  are declared datasets with a granted gate (EM8's
  `bayreuth-rlc-impedance` since 2026-11-08, and the owner's bench datasets
  `ad3-rlc-pilot`, `ad3-bench-2026-11`, `ad3-rlc-coil-followup`,
  `ad3-blind-discovery-2026-12`, and `ad3-led-v2-2026-12` under
  `data/registry/`);
- *live*: the Analog Discovery 3 through the vendor's WaveForms SDK,
  `pbc.instruments.analog_discovery` (F140's physical pilot, "Decisions in
  force from the records" above), under the live bench's envelope with its current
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

Each product has a starter, `products/<product>/starter/`, checked the
same way; the physics lab's is described here, and the others pin their
own commit of `main` in their `pyproject.toml`.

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


## The four products, as they stand (2026-12-14)

Each product is a package under `src/pbc/products/` with its learner
material under `products/`, a capstone page in `agents-llm` that replays it
in the build and calls no model, no instrument, and no network (I33; the
products boundary test `tests/unit/test_products_boundary.py`), and a
starter checked against the current tree and at its pin. An educational
and experimental tool, never a certified laboratory instrument.

**The Autonomous Physics Lab** (`pbc.products.physics_lab`,
`products/physics-lab/`; F138, F140, F145; capstone SA9,
`site/lessons/agents-llm/25-autonomous-physics-lab/index.qmd`). Three
protocols on electronic circuits (the frequency response of a series RLC
circuit, the transient response with its ring-down fit, and the nonlinear
amplitude response of two LEDs in anti-parallel, version 2 since Issue
#633), campaigns by a scripted sweep, a
classical adaptive policy, or a bounded agent, a quality gate, intervals,
an independent check per protocol, the export, the local interface, and
the recording and replay of agent campaigns. Live runs reach the Analog
Discovery 3 only through the guarded instrument, with the amplitude
limit and the input ranges of the declared circuit. Its bench data are the
datasets `ad3-rlc-pilot` and `ad3-bench-2026-11`, and the LED campaigns
of Issue #633 are `ad3-led-v2-2026-12`, with the report
`products/physics-lab/led-v2-report.md`. Open: the bonus measurement of a
loudspeaker's impedance (Issue #691). Records:
`docs/products-history/04-physics-lab-part-1-f145.md`,
`docs/products-history/07-physics-lab-part-2-f145.md`, and
`docs/products-history/09-physics-lab-part-3-f145.md`.

**The System Discovery Lab** (`pbc.products.discovery_lab`,
`products/discovery-lab/`; F148; capstone MD10,
`site/lessons/agents-llm/27-system-discovery-lab/index.qmd`). It
characterises an unknown passive network from a bounded family of
candidate structures, chooses measurements, fits and ranks the candidates,
says which one is in the box, that the allowed measurements cannot tell,
or that none fits, and scores the frozen answer on experiments it never
had. Its rules, constants, scenarios, and comparisons are registered in
advance; the byte copies of the registrations are in
`products/discovery-lab/` (`registration.md` and its addenda,
`registration-644.md`, `registration-647.md`, `registration-699.md`),
frozen by their digests. It has the simulator track, the recorded track on
the published bench datasets, and the thermal transfer exercise; the two
live blind runs of Issues #644 and #699 ended "no type named" and "no
decision" and are the dataset `ad3-blind-discovery-2026-12`, with the
report `products/discovery-lab/blind-runs-report.md`. Open: the
multi-start follow-up of Issue #647 (`followup-647-report.md`). Records:
`docs/products-history/12-discovery-lab-part-1-f148.md` to
`docs/products-history/17-datasets-of-december-2026-644.md`.

**The Scientific Agent Testbench** (`pbc.products.testbench`,
`products/testbench/`; F151; capstone AE7,
`site/lessons/agents-llm/28-scientific-agent-testbench/`, its experiment
`pbc.mechanics.experiments.scientific_agent_testbench`). An evaluation
instrument for agents on a small public task set: it scores every run
itself, sets non-agent baselines beside the candidate on every task,
reports the uncertainty of few repeats, classifies the failures, runs one
sealed final evaluation of the frozen candidate, and finds a regression
between two versions of a candidate from the records. Its fixtures hold
the live evaluation of 2026-12-07 (36 runs with their metering file, the
one metering file the committed-artifact check admits beside a product's
traces, ADR 022 decision 8 as amended on 2026-12-07) and the scripted
placeholder traces, which are not a model's. Not a benchmark of record and
not a leaderboard. Records:
`docs/products-history/18-testbench-part-1-f151.md` and
`docs/products-history/19-testbench-part-2-f151.md`.

**The Scientific Research Workspace** (`pbc.products.research_workspace`,
`products/research-workspace/`; F155; capstone RR8,
`site/lessons/agents-llm/26-scientific-research-workspace/index.qmd`). A
local research application for the reproduction of a published result
(the COBE FIRAS spectrum fit, dataset `cobe-firas-monopole`) and an
original question on a declared dataset (the coil-loss question on
`ad3-rlc-pilot`), with its follow-up registered and frozen before any
measurement and the owner's bench session of 2026-11-28 evaluated by its
rules (dataset `ad3-rlc-coil-followup`). It keeps the questions, the
registered plan, the source evidence, the run graph with its branches and
failed attempts, typed discrepancies, review findings, the human's
decisions, and a report in which every claim has its run or source link and
its evidence status. Records:
`docs/products-history/06-research-workspace-part-1-f155.md`,
`docs/products-history/08-research-workspace-part-2-f155.md`,
`docs/products-history/10-research-workspace-part-2b-f155.md`, and
`docs/products-history/11-research-workspace-part-3-f155.md`.
