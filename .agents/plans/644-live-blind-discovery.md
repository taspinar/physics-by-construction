# Plan: a live blind discovery run on the AD3 (Issue #644)

Source: Issue #644 (goal, "What it needs", "Not part of it", "Owner's
decisions (2026-12-07): started", "Session instructions for this start");
F148's registration (`products/discovery-lab/registration.md`, digest
`06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0`) and its
addenda to registrations 14, 5, and 8.2; the plan of F148
(`.agents/plans/642-system-discovery-lab.md`, "The bounded family", "The
split", "Live support and the current statement"); ADR 007, ADR 020, ADR
022; F145's live bench (`src/pbc/products/physics_lab/bench.py`,
`src/pbc/products/physics_lab/protocol.py`). Written by the implementer
session of 2026-12-07, which opened no device, drew no lot, and holds no
key.

A path in backticks exists on this branch.

## The parts of the Issue

| Part | What it delivers | Who | Level |
|---|---|---|---|
| 1. The preparation (this pull request) | this plan with the registration between its markers; its byte copy `products/discovery-lab/registration-644.md` and `registration.BLIND_644_DIGEST`; `src/pbc/products/discovery_lab/blind.py` (the configurations and their current bounds, the lot and the note, the live session, the reveal and the comparison); the command lines `blind-configurations`, `blind-lot`, `blind-session`, `blind-reveal`; three optional parameters of `session.run_session` and one of `space.DevelopmentBench`, their defaults unchanged; tests; the product's README | implementer | 3 by assessment |
| 2. The run (after the owner approves the exact head of part 1) | the owner confirms the parts, draws the lot, posts the hash, builds the box; the owner or the supervisor runs `blind-session`; the outcomes posted; the reveal | owner, supervisor | none in the repository |
| 3. The data and the report | the declared dataset under ADR 007 (device `AD3-001`), the measurement tables within the samples cap, the raw data on Zenodo published by the owner, the report of the run; CI independent of Zenodo | implementer, owner | 2 (3 if a published claim changes) |

The run happens after the owner's approval of part 1's exact head (the
owner's decision of 2026-12-07) and before 2026-12-15, when the device is
no longer available.

## Risk

Part 1: Level 3 by assessment (the session instructions). Paths: `src/`,
tests, `products/discovery-lab/`, this plan; no protected path except the
approval request the scripts write. Triggers named: a new **live route**
of the product (hardware safety: the route drives the Analog Discovery 3);
the **verification guarantee** that every registered route computes as
before (`session.run_session` and `space.DevelopmentBench` gain optional
parameters whose defaults leave every registered route unchanged; a test
holds part 1's controls to the committed results). No envelope, limit,
driver, watchdog, stop, interlock mechanism, protocol, tolerance, dependency,
or registered rule changes. The products boundary test is unchanged: the
live adapter is imported lazily, in `__main__.py` only, as F145 does.

## Skills

Skills: none (no visual deliverable: the run's export is text and tables;
the figures of the run belong to part 3)
Skills: none (no lesson's teaching changes; ADR 023 decision 2 not applicable)

## Why two scenarios on one box

The owner decided that the series RLC and the LED pair may both be hidden,
with equal chances. No port of F148's registration has a live member for
both: F2, the series RLC with live support, is a member at the transfer
port only, and F6, the LED pair, at the amplitude port only (registration
2). A single port would therefore either reveal the type by its wiring or
hold a truth that is not among its candidates. The registration below
builds every configuration in one three-terminal box with the same wiring
outside it, as F140, F145, and the LED campaigns wired them (channel 2
across the capacitor, or across the LEDs), and runs two of F148's
registered scenarios on every box: the public part of control C2a (transfer
port, F1 and F2) and that of control C2e (amplitude port, F0 and F6). Their
designs and candidate pairs are calibrated in part 1's registered
calibration, so no new calibration, threshold, or rule is needed.

## The registration

<!-- registration-644:begin -->
Registration of the live blind run of the System Discovery Lab (Issue
#644), a follow-up of F148 (Issue #642). Frozen when the owner approves the
exact head of the pull request that carries it (the owner's decision of
2026-12-07); no lot is drawn and nothing is measured for this run before
then. It uses by reference, unchanged, F148's registration (digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0) and its
addenda to registrations 14
(fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660), 5
(47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d), and 8.2
(ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786). It
changes none of them, no RLC protocol of F140 and F145, F155's
registration, and no safety limit, range, or protocol. The follow-up of
Issue #647 and its method MS5 are not used.

B.1 The box and the wiring. The owner builds the hidden configuration in a
box with three terminals, IN, OUT, and GND. Outside the box the wiring is
the same for every configuration: W1 -> the declared series resistor R_s
(100 ohm, 1 %) -> IN; scope channel 1+ at W1, channel 2+ at OUT, both
minus and GND at ground. A series RLC configuration: IN -> (R_L, where
listed) -> the 1 mH coil -> OUT -> the capacitor -> GND, as F140 and F145
wired the series RLC (channel 2 across the capacitor). The LED
configuration: IN joined to OUT inside the box, the two LEDs in
anti-parallel from OUT to GND, as F145 wired the LED pair (channel 2 across
the LEDs).

B.2 The configurations, drawn up before the lot from the owner's parts on
hand (the list of 2026-11-24: resistors 22 ohm to 1 Mohm, ceramic
capacitors 2 pF to 100 nF, inductors 1 uH to 1 mH, LEDs in five colours),
nominal values only:
RLC-1: the 1 mH coil, 4.7 nF; f0 73.41 kHz, Q_nom 4.61.
RLC-2: the 1 mH coil, 10 nF; f0 50.33 kHz, Q_nom 3.16.
RLC-3: the 1 mH coil, 15 nF; f0 41.09 kHz, Q_nom 2.58.
RLC-4: the 1 mH coil, 47 nF; f0 23.22 kHz, Q_nom 1.46.
RLC-5: 51 ohm, the 1 mH coil, 4.7 nF; f0 73.41 kHz, Q_nom 3.05.
RLC-6: 51 ohm, the 1 mH coil, 10 nF; f0 50.33 kHz, Q_nom 2.09.
LED-1: two red 5 mm LEDs in anti-parallel (F145's pair).
f0 = 1/(2 pi sqrt(L C)); Q_nom = sqrt(L/C)/(R_s + R_L) with the coil's
resistance left out, so the real Q is lower; the coil is not measured
(F155's reservation). Every f0 lies within F2's box (1 to 200 kHz) and the
development band of B.4 (1 to 80 kHz); every Q_nom within F2's box (0.5 to
10). Only the red pair is listed among the LEDs: it is the pair F145
measured live, and the other colours have no stated live support. Before the lot the owner confirms on the Issue that every listed
part is on hand; a part that is not is removed from this list by a revision
of this registration before the lot, never after.
Revision of 2026-12-08, before the lot, on the owner's decision of that day:
the owner's check of the parts found no 22 nF capacitor and no 47 ohm
resistor. RLC-3 takes 15 nF in place of 22 nF, and RLC-5 and RLC-6 take
51 ohm in place of 47 ohm, parts that are on hand; the number and the
kinds of the configurations, the lot, and every rule are unchanged. The
values above and the currents of B.3 are those of the revised list.

B.3 The envelope and the current bound of each configuration. The live
envelope as it stands, as F145's live bench builds it: `live_envelope` with
R_s at its lower tolerance, 99 ohm (0.01 to 2 V, 1 kHz to 200 kHz, 1 kS/s
to 20 MS/s, 16 to 16,384 samples, a timeout of 10 s, the current bound
amplitude / 99 ohm at most 30 mA), with the sine and the square wave, and
the interlock "box-connected" (the operator confirms the wiring of B.1).
Every configuration is passive behind R_s; for the sine in steady state and
for a step of height A the current through R_s is at most A / R_s (F145's
statement for both circuits). The bound of every configuration is therefore
1 V / 99 ohm = 10.10 mA in the transfer scenario and 2 V / 99 ohm = 20.20 mA
in the amplitude scenario, both below 30 mA. The simulated box at its
nominal values (the coil's resistance left out, which raises the current)
reaches at most, over every setting of both scenarios (transfer;
amplitude): RLC-1 8.83 mA; 0.06 mA. RLC-2 9.43; 0.13. RLC-3 9.99; 0.19.
RLC-4 9.95; 0.59. RLC-5 6.24; 0.06. RLC-6 6.45; 0.13. LED-1 (F145's
model pair) 0.00; 2.80 mA. The largest response at OUT is 4.32 V (RLC-1),
within channel 2's 50 V range. These are computed, not measured, and hold
only for the wiring of B.1.

B.4 The scenarios, run on every box in this order, the second whatever the
first's outcome:
(a) blind-transfer: the public part of F148's transfer-f2 with candidates
F1 and F2 (control C2a; registration 9): the transfer port at OUT;
development sines of 1 V from 1 to 80 kHz (G_dev, the opening, and S1 as
registered); withheld the sines at the 6 log-spaced frequencies from 90 to
200 kHz and the square waves at 5 and 12.5 kHz; N = 24, L = 21.
(b) blind-amplitude: the public part of led-f6 with candidates F0 and F6
(control C2e): the amplitude port at 1 kHz with channel 2 at OUT;
development amplitudes 0.2 to 1.6 V (A_dev); withheld 1.7, 1.8, 1.9, and
2.0 V; N = 14, L = 11.
In both: strategy S3 (registration 7); the fits SS (registration 2); the
acceptance, thresholds, decision, and distinguishability of registrations
3 to 6 with the addendum to registration 5; the freeze of 8.1; the withheld
evaluation of 8.2 with its addendum, as from part 2a on. The thresholds are
those of part 1's registered calibration
(`products/discovery-lab/results/registered/calibration.json`: F1 and F2 at
the transfer S1 design, F0 and F6 at the LED design), whose digest every
session records; no calibration is computed for this run. The observables
and their SEs are those of registration 1, read through the quality gate
with the device's rails, as part 2a reads live captures. The private part
of both scenarios is unknown to the product: it holds no truth.

B.5 The split is F148's: the one tool bounded to the development space,
the development bench behind it, and the freeze in the ledger before the
evaluator's measurements. After the freeze of each scenario the evaluator
measures every withheld setting once, on the same box.

B.6 The lot and the sealed note. Drawn once, by the owner, at his terminal,
outside the repository, after this registration is frozen and the parts are
confirmed, with `python -m pbc.products.discovery_lab blind-lot --note
PATH`. Lot 1 draws the type, series RLC or LED pair, with probability 1/2
each; when it is the series RLC, lot 2 draws one of RLC-1 to RLC-6 with
probability 1/6 each; both from the operating system's generator (Python's
`secrets`). The note is a JSON file holding the schema, the Issue, this
registration's digest, the type, the configuration with its nominal
values and its description, the lots, a salt of 256 random bits, and the
time. The command writes it only where no directory above it holds a Git
repository, never over a file, readable by its owner only, and prints only
the SHA-256 of its bytes. The owner posts the hash on the Issue before the
session and builds the configuration from the note. No session, the
supervisor's included, reads the note, and nobody tells the type or the
values to whoever runs or analyses the session, before the final
evaluations of both scenarios are recorded. No new lot is drawn on the
ground of expected or obtained results, and no second note is drawn.

B.7 The session. Live runs only by the owner or the supervisor; an
implementer never opens the device and holds no key. (1) The owner wires
the box as B.1. (2) `python -m pbc.products.discovery_lab blind-session
--out DIR --note-sha256 HASH --box-connected` opens the Analog Discovery 3,
runs (a) and then (b) under B.3's envelope, and writes each scenario's
export (the raw samples, `run.json` with the execution mode, the ledger
`evidence.json`, `report.md`) and `session.json` (the posted hash, the
digests of this registration, F148's, its addenda, and the calibration,
the device as AD3-001, the envelope, each scenario's outcome, frozen
candidates, and withheld evaluation). The device's serial number is written
nowhere. (3) The outcomes are posted on the Issue. (4) Only then is the note
revealed: `blind-reveal --session DIR --note PATH` refuses unless both
final evaluations are recorded in DIR and the note's SHA-256 is the posted
hash; it writes `reveal.json` with the note and the comparison of B.8. The
owner posts the note and its salt on the Issue.
A refusal of the device or the envelope, a stop, or a device error that
ends an attempt before both final evaluations are recorded: the attempt is
kept and shown with its reason, and the session is repeated once, on the
same box, with the same note, in a new directory; at most two attempts, and
the first attempt with both final evaluations is the result. A capture the
quality gate rejects is part of the rule (registration 1), not a reason to
repeat.

B.8 The comparison with the truth, after the reveal. Each scenario is
judged against the truth's membership at its port:
(a) blind-transfer. Series RLC (a member, F2): correct, decided for F2;
wrong, decided for F1 or "not distinguishable". LED pair (not a member: at
1 V the pair conducts nothing measurable, and the box reads as an open
node): correct, "outside the family"; wrong, any decided outcome or "not
distinguishable".
(b) blind-amplitude. LED pair (a member, F6): correct, decided for F6;
wrong, decided for F0 or "not distinguishable". Series RLC (not a member:
channel 2 reads the capacitor, a linear response with G1 slightly above 1
at 1 kHz): correct, "outside the family"; wrong, any decided outcome or
"not distinguishable".
Every other outcome is neither correct nor wrong and is reported so.
The type the run names: the series RLC iff (a) is decided for F2 and (b)
is not decided for F6; the LED pair iff (b) is decided for F6 and (a) is
not decided for F2; otherwise none. The blind result: correct when the run
names the hidden type, wrong when it names the other type, "no type named"
otherwise.
Reported, not scored: each frozen candidate's withheld evaluation; for a
series RLC, each frozen F2's f0 and Q with their 95 % intervals beside the
configuration's f0 and Q_nom (the coil's resistance and the probe's
capacitance are not in the nominal values); the envelope's record of the
run.

B.9 Claims. One blind run is a demonstration, not an error rate. Every
outcome is reported as computed, "outside the family", a failed withheld
evaluation, and "no type named" included. No secondary analysis is
registered: the Birge-ratio secondary of registration 12 is not applied
(its calibration is per fixed recorded design, and S3's design is known
only after the run); any later analysis of the data is labelled
exploratory.

B.10 Known before the freeze. The recorded track's outcome of record (part
2a, SS unscaled) was "outside the family" on R1, R2, and both runs of R3,
with F4 or F0 the best member, and F145's published fits of these circuits
had reduced chi^2 of thousands; the low-amplitude gain of the real LED pair
was 0.968 at 0.2 V. The same outcome in both scenarios of this run is
therefore expected, and it names no type. In (b) a channel gain below 1 on
the device can make a linear box look like F0. The configurations' f0,
Q_nom, and simulated currents of B.2 and B.3 are computed from nominal
values. Which configuration the box holds is unknown to everyone before the
lot, which is drawn after the freeze.

B.11 Data. The run's measurements form a declared dataset under ADR 007
with the device named AD3-001: the measurement tables in the repository
within the samples cap, the raw data on Zenodo, published by the owner, the
failed attempts and checks included; CI does not depend on Zenodo.
<!-- registration-644:end -->

Registration digest (sha256 of the bytes from the line after the begin
marker to the line before the end marker, both included, with their final
newline): `d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f`. Recompute it with
`awk '/^<!-- registration-644:begin -->$/{f=1;next}/^<!-- registration-644:end -->$/{f=0}f' .agents/plans/644-live-blind-discovery.md | shasum -a 256`.

## What the product gains (part 1)

- `blind.scenarios()`: the two scenarios, built from `registration.transfer`
  and `registration.led` with new names; their calibration keys are those
  of C2a and C2e (a test).
- `blind.box_envelope`: `live_envelope(99 ohm)` with the sine, the square
  wave, and the interlock `box-connected`, equal in its limits to F145's
  live envelope (a test).
- `blind.bounds()`: B.3's table, recomputed (a test holds it to the
  registration's numbers and to the 30 mA limit).
- `blind.draw` and `blind.write_note`: B.6 (tests: the distribution's
  support, the salt's length, the refusal inside a repository and over a
  file, the printed line is the hash only).
- `blind.run`: B.7 (2) on any driver; the command line passes the Analog
  Discovery 3. Tests run it on stand-in drivers (a simulated RLC and a
  memoryless LED pair with the square wave) with no truth in the private
  part, and check the refusal by the interlock, the export, and that the
  serial is replaced.
- `blind.reveal`, `blind.compare`: B.7 (4) and B.8 (tests: every cell of
  B.8, the refusals before the final evaluations and for a wrong note).
- `session.run_session(bench=, rails=, assumptions=)` and
  `space.DevelopmentBench(rails=)`: optional, defaults unchanged (a test
  recomputes C2a's first registered session on the default route and
  compares it with its entry in `results/registered/controls.json`; a
  stand-in declared live checks that the development and withheld captures
  are read with the device's rails).

## Manual steps (part 2, the owner's)

In `.agents/manual-steps/644.md`: confirm the parts on the Issue; draw the
lot; post the hash; build the box; the run; post the outcomes; reveal.

## Discoveries

- No port of F148's registration has a live member for both circuit types
  (see "Why two scenarios on one box").
- `session.run_session` and `report.export` assumed a simulated bench; the
  live route writes its own export with the execution mode of its driver
  and leaves `report.export` unchanged.

## Part 3: the datasets and the reports (the owner's start of 2026-12-11)

Source: the Issue's comment "Next part: the datasets and the report of the
live measurements" (2026-12-11), item (a) of the optimised plan of
2026-12-09; registration C.7 of Issue #699 (its data join this run's); ADR
007; F145's bench datasets (pull request 636) and F155's follow-up dataset
(pull request 637) as the pattern. Written by the implementer session of
2026-12-11, which opened no device and read the owner's folders only to
copy them.

**What it delivers.** Two declared datasets, packaged by `pbc.data.publish`
without a change to the packager:

- `ad3-blind-discovery-2026-12`: the session folders of Issue #644
  (2026-12-08) and Issue #699 (2026-12-10), each with its sealed note;
- `ad3-led-v2-2026-12`: the three LED campaigns of Issue #633 of
  2026-12-08 (pair 1 to 2.0 V, pair 1 re-seated to 2.3 V, pair 2 to
  2.3 V), each with its plan and bench values and its commit; the folder
  `records-step1/` (an implementer's working files, no measurement) is left
  out.

Each with a declaration (`data/publish/`), a card (`data/registry/`), the
packager's repository part (`data/samples/`), a dossier
(`docs/datasets/`), a reader and reference figure
(`src/pbc/data/reference/`), and a test (`tests/unit/test_data_*.py`); the
reports `products/discovery-lab/blind-runs-report.md` and
`products/physics-lab/led-v2-report.md`; a section of `docs/products.md`;
the generated regions of `docs/datasets/README.md` and the module map.

**The split.** `data/samples` held 33,073,236 of the 33,554,432 bytes the
dataset check allows, so whole `raw.csv` files (0.76 to 2.7 MB each) do not
fit. The repository keeps the records, the ledgers, the tables, the notes,
the plans, and one raw capture per dataset, chosen by a rule that depends
on no result: the first capture (m001) of run 1's blind-transfer and the
first capture of the LED series (m030) of the LED run 1. The renderings
(the LED `report.md` linking its SVG), the checkpoints, the blind
`development.json` and `withheld.json` (their content is in `run.json`),
and the complete raw samples go to the archives only. Afterwards the
samples are 39,877 bytes below the cap.

**The device identifier.** The blind sessions wrote AD3-001 themselves;
the LED files hold the serial in `run.device.serial` and `bench.serial` of
the checkpoint, which the declaration replaces. The real serial is written
nowhere.

**The DOI.** The owner created the Zenodo drafts and reserved the DOIs on
2026-12-11: 10.5281/zenodo.25084912 (ad3-blind-discovery-2026-12) and
10.5281/zenodo.25084716 (ad3-led-v2-2026-12). The declarations, cards, and
tests carry them; the packager was rerun on copies of the owner's folders
renamed as the declarations' headers state, and the cards' archive entries
and samples were updated. The owner uploads the archives and publishes the
records.

**The report** states each outcome as recorded on the Issues; run 2 is a
second experiment conceived after run 1's outcome. An exploratory paragraph
sets run 2's fit beside F140's pilot values. Where a posted comment differs
from the run record (two values of the comment on run 2 of the LED
campaigns), the report gives the record's value and names the difference.
No new model family and no change of a registered result.

Risk: Level 2 by paths (data, `src/`, tests, docs); no protected path, no
registration, rule, protocol, tolerance, or published claim changes, and no
dependency is added.

Visual deliverables: two reference figures of measured data (scientific
figures, status processed), drawn by `make_figure` of each reference
module; validated by the dataset tests that hold the plotted records;
accessible fallback: the dossiers' captions and tables.
Skills: pbc-scientific-visualization@a70b501
Skills: none (no lesson's teaching changes; ADR 023 decision 2 not applicable)
