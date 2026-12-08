# Plan: a second live blind run, series RLC boxes only (Issue #699)

Source: Issue #699 (Why, Scope, Not in scope, Risk level and procedure,
Session instructions, Acceptance criteria) and the owner's start of
2026-12-08 recorded on it; the registration of Issue #644 as revised on
2026-12-08 (`products/discovery-lab/registration-644.md`, digest
`d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f`); the
plan of Issue #644 (`.agents/plans/644-live-blind-discovery.md`); F140's
pilot as its dossier states it (`docs/datasets/ad3-rlc-pilot.md`). Written
by the implementer session of 2026-12-08, which opened no device, drew no
lot, and holds no key.

A path in backticks exists on this branch.

## The parts of the Issue

| Part | What it delivers | Who | Level |
|---|---|---|---|
| 1. The preparation (this pull request) | this plan with the registration between its markers; its byte copy `products/discovery-lab/registration-699.md` and `registration.BLIND_699_DIGEST`; `src/pbc/products/discovery_lab/blind_rlc.py` (the lot over RLC-1 to RLC-6, the note, the session under this registration, the judgement of C.5, the reveal); the registration a run runs under as a parameter of `blind.run` (default: Issue #644's, unchanged); the option `--registration` of the four `blind-` commands; tests; the product's README and `docs/products.md` | implementer | 3 by assessment |
| 2. The run (after the owner approves the exact head of part 1) | the owner confirms the parts, draws the lot, posts the hash, builds the box; the owner or the supervisor runs `blind-session --registration 699`; the outcomes posted; the reveal | owner, supervisor | none in the repository |
| 3. The data | the dataset of both runs (ADR 007, AD3-001), a later pull request | implementer, owner | 2 (3 if a published claim changes) |

## Risk

Part 1: Level 3 by assessment (the Issue: a registered rule and a live run
on the device). Triggers named: **hardware safety** (a live route of the
product drives the Analog Discovery 3, under the live envelope as it
stands, unchanged); **verification guarantees** (`blind.run` gains an
optional parameter whose default keeps Issue #644's route byte for byte; a
test holds #644's session and export to their keys and digests). No
envelope, limit, driver, interlock, protocol, tolerance, dependency, or
registered rule changes; no file of a registration changes.

## Skills

Skills: none (no visual deliverable: the run's export is text and tables)
Skills: none (no lesson's teaching changes; ADR 023 decision 2 not applicable)

## The registration

<!-- registration-699:begin -->
Registration of the second live blind run of the System Discovery Lab
(Issue #699), series RLC boxes only. A second, separate experiment,
conceived on 2026-12-08 after the outcome of the first blind run (Issue
#644) was known: that run drew the box LED-1, both scenarios ended
"outside the family", and its blind result is "no type named". That
result stands; this run neither replaces nor repeats it, and every text
that mentions this run says that it was conceived after that outcome.
Frozen when the owner approves the exact head of the pull request that
carries it; no lot is drawn and nothing is measured for this run before
then.

C.1 By reference. This run uses, unchanged, the registration of Issue
#644 as revised on 2026-12-08 (digest
d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f): the box
and the wiring of B.1; the configurations RLC-1 to RLC-6 of B.2 with
their nominal values; the envelope and the current bounds of B.3; the
scenarios of B.4 in their order; the split of B.5; the sealed note and
the session of B.6 and B.7 with this registration's digest in place of
that of Issue #644; the comparison of B.8; the claims of B.9; and through
it F148's registration (digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0) and its
addenda to registrations 14, 5, and 8.2. It changes none of them, no file,
constant, or rule of Issue #644, F148, F145, or F155, and no limit, range,
or protocol.

C.2 The lot. One lot, drawn once by the owner at his terminal outside the
repository, after this registration is frozen and the owner has confirmed
on the Issue that the parts of RLC-1 to RLC-6 are on hand: one of RLC-1
to RLC-6, probability 1/6 each, from the operating system's generator
(Python's `secrets`). The LED pair is not in the lot. The command is
`python -m pbc.products.discovery_lab blind-lot --registration 699 --note
PATH`. The note is a JSON file holding the schema, the Issue (699), this
registration's digest, the type (series RLC), the configuration with its
nominal values and its description, the lot, a salt of 256 random bits,
and the time; it is written as B.6 of Issue #644 states, and the command
prints only its SHA-256. A note that names another Issue or another
registration's digest, or a configuration outside RLC-1 to RLC-6, is
refused under this registration; a note of this registration is refused
under that of Issue #644. No new lot is drawn on the ground of expected or
obtained results, and no second note is drawn.

C.3 The session and the reveal. As B.7 of Issue #644, with the commands
`blind-session --registration 699` and `blind-reveal --registration 699`;
`session.json` records the digests of this registration and of the
registration of Issue #644. The reveal also refuses a session that was not
run under this registration. At most two attempts, on the same box, with
the same note, as B.7 states; the first attempt with both final
evaluations is the result.

C.4 What is known before the lot. (1) Issue #644's run (LED-1, "no type
named"). (2) B.10 of Issue #644: on the recorded track the series RLC read
"outside the family", and F145's published fits of these circuits had
reduced chi^2 of thousands; "outside the family" at the transfer port is
therefore a likely outcome of this run too. (3) F140's pilot circuit, with
the same 1 mH coil and a capacitor sold as 10 nF, measured apart: L 0.861
mH, C 14.55 nF, and a coil loss of 63 ohm near the resonance, which give
f0 45.0 kHz (0.89 times the nominal 50.33 kHz) and Q 1.50 (0.47 times the
nominal 3.16). The capacitors' tolerance is not stated; the coil's loss
grows with the frequency; the probe adds some tens of pF to C. None of
the parts of this run is measured.

C.5 What is judged, fixed before the lot. Let F2* be the frozen F2 of
blind-transfer when that scenario is decided for F2, and f0* and Q* its
fitted f0 and Q; f0_nom and Q_nom are the drawn configuration's values of
B.2 of Issue #644 (Q_nom without the coil's resistance).
(a) f0 agrees when 0.80 <= f0*/f0_nom <= 1.20. Q agrees when 0.25 <=
Q*/Q_nom <= 1.10: Q is expected below Q_nom, because the coil's
resistance is not in Q_nom and is not measured; 1.10 allows for the parts'
values, and 0.25 for a coil loss up to three times R_s + R_L. Both use the
point values of the fit; their 95 % intervals are reported beside them.
The windows contain F140's pilot circuit of C.4 (3) with margin. They are
wider than half the gap between the nominal f0 of neighbouring
configurations (RLC-2 and RLC-3 lie 22 % apart), so agreement means that
the fit is consistent with the drawn parts, not that it identifies the
configuration.
(b) The result of this run is one of four:
"agrees": blind-transfer decided for F2, f0 and Q agree. The product
accepted the true member of its family at the transfer port, with values
consistent with the parts.
"values not in agreement": decided for F2, and f0, Q, or both outside
their windows (which is reported). The product accepted the right member;
its values do not match the drawn parts within the windows. This run does
not assign a cause (the parts, the coil's loss, the probe, the wiring, or
the fit).
"wrong": decided for F1, or "not distinguishable by the allowed
measurements" (wrong under B.8 (a) of Issue #644). The product failed on
a box of its family.
"no decision": "outside the family" or "inconclusive within the budget"
(neither correct nor wrong under B.8 (a)). The product named no member; on
a true series RLC, "outside the family" means that F2 as registered does
not describe the live box within the registered acceptance, as C.4 (2)
expects.
(c) The amplitude scenario runs as registered, after blind-transfer,
whatever its outcome, and its outcome is reported, judged by B.8 (b) of
Issue #644 for a series RLC: "outside the family" correct; any decided
outcome or "not distinguishable" wrong (F0 may be decided because a
channel gain below 1 makes the capacitor's linear response look like a
resistor, B.10 of Issue #644); "inconclusive" neither. It does not change
the result of (b).
(d) Reported, not judged: B.8 of Issue #644 as a whole (each scenario
judged, the type named, its blind result); each frozen candidate's
withheld evaluation, F2*'s included (a failed withheld evaluation does not
change the result of (b), and is reported beside it); every frozen F2's f0
and Q with their 95 % intervals beside f0_nom and Q_nom, in every outcome;
for F2*, the configurations among RLC-1 to RLC-6 whose windows of (a) both
contain f0* and Q*.

C.6 Claims. One blind run on one box is a demonstration, not an error
rate, and this run was conceived after the outcome of the first was
known. Every outcome is reported as computed, "no decision" and "values
not in agreement" included. No secondary analysis is registered; any later
analysis of the data is labelled exploratory.

C.7 Data. The measurements of this run join those of Issue #644 in a
declared dataset under ADR 007 with the device named AD3-001, the failed
attempts included, in a later pull request; CI does not depend on Zenodo.
<!-- registration-699:end -->

Registration digest (sha256 of the bytes from the line after the begin
marker to the line before the end marker, both included, with their final
newline): `0c9ce33b742e617e919455178d4b5e257a3e429b48b6950af743ca43d2e1f7de`. Recompute it with
`awk '/^<!-- registration-699:begin -->$/{f=1;next}/^<!-- registration-699:end -->$/{f=0}f' .agents/plans/699-blind-rlc-second-run.md | shasum -a 256`.

## What the product gains (part 1)

- `blind.Under` and `blind.UNDER_644`: the registration a blind run runs
  under (its Issue, the digests `session.json` and `run.json` record, the
  assumptions of the ledger). `blind.run(..., under=UNDER_644)` keeps
  Issue #644's session, export, and report unchanged (a test).
- `blind_rlc.draw`, `read_note`: C.2 (tests: the six configurations and
  only them, the LED pair never, equal chances, a note of Issue #644 is
  refused here and a note of this registration there).
- `blind_rlc.run`: `blind.run` under this registration.
- `blind_rlc.agreement`, `judge`: C.5 (tests: every result of (b), the
  boundaries of the windows, the consistent configurations).
- `blind_rlc.reveal`: C.3 and C.5 (tests: after the final evaluations
  only, the posted note only, a session of Issue #644 refused).
- Simulated sessions on stand-in boxes for the three cases the Issue
  names: a series RLC with the pilot's measured parts under the note
  RLC-2 (F2 accepted, the values agree), an RC low-pass box (decided for
  F1: wrong), and a parallel tank (outside the family: no decision).
- `--registration {644,699}` on `blind-configurations`, `blind-lot`,
  `blind-session`, and `blind-reveal`, required.

## Manual steps (part 2, the owner's)

In `.agents/manual-steps/699.md`: confirm the parts; draw the lot; post the
hash; build the box; the run; post the outcomes; reveal.

## Discoveries

- "No file of Issue #644 changes" (Scope 4) is read as: no registered file,
  constant, rule, or result of Issue #644 changes. `blind.py` and
  `__main__.py` change in code only (the registration a run runs under, and
  the option `--registration`), with Issue #644's route held unchanged by
  tests, because Scope 4 also asks that the commands take the registration
  they run under.
- `--registration` is required rather than defaulting to 644: a lot drawn
  under the wrong registration by a forgotten option could not be redrawn
  (C.2, "no second note"). The command lines quoted in the registration of
  Issue #644 now need `--registration 644`; that run's lot and session are
  done, and its reveal is reproducible with the option.
