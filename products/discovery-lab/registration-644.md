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
