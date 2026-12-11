# Report of the two live blind runs of the System Discovery Lab (Issues #644 and #699)

Written on 2026-12-11 for Issue #644, part 3, after both runs were made,
posted, and revealed. It reads the session records as the product wrote them
(the dataset `ad3-blind-discovery-2026-12`, card
`data/registry/ad3-blind-discovery-2026-12.yaml`, dossier
`docs/datasets/ad3-blind-discovery-2026-12.md`) and the outcomes as the
Issues posted them, and changes none of them. Every outcome is given as
computed: "outside the family", the failed withheld evaluations, "no type
named", and "no decision" included. No rule, threshold, or registered result
changes, and nothing was recomputed except where a section says
"exploratory".

- **Two experiments, in order.** Run 1 is the registered live blind run of
  Issue #644 (`registration-644.md`). Run 2 is a second, separate experiment
  of Issue #699 (`registration-699.md`), conceived and registered after run
  1's outcome was known, with series RLC boxes only. It stands beside run 1
  and replaces nothing.
- **One run is a demonstration, not an error rate** (B.9 of Issue #644, C.6
  of Issue #699). Two runs on two boxes are two demonstrations.

## Run 1 (Issue #644, 2026-12-08): the box LED-1, "no type named"

The owner drew the lot once on 2026-12-08 at 13:11:40 UTC, on the head
`be4a79df` the owner approved, and posted the note's SHA-256
`1b3546af…05c083`
([comment](https://github.com/taspinar/physics-by-construction/issues/644#issuecomment-7518052840)).
One attempt, live, completed; both outcomes were posted before the reveal
([comment](https://github.com/taspinar/physics-by-construction/issues/644#issuecomment-7518402953)):

| Scenario | Readings | Outcome | Best member (not accepted) | Withheld |
|---|---|---|---|---|
| blind-transfer (F1, F2) | 24 of 24 | **outside the family** | F2, chi² 1.05e6 with 46 dof (f0 and Q at the upper edge of their box: 200 kHz, 10) | failed |
| blind-amplitude (F0, F6) | 14 of 14 | **outside the family** | F0, chi² 2.47e4 with 27 dof | failed |

The reveal
([comment](https://github.com/taspinar/physics-by-construction/issues/644#issuecomment-7518453567))
showed the box **LED-1**, the two red LEDs in anti-parallel. The comparison
of B.8: blind-transfer **correct** (the LED pair is no member at the
transfer port); blind-amplitude **neither correct nor wrong** (the pair's
type F6 was a candidate and was not accepted). **Blind result: no type
named.** The product named neither the hidden type nor the other one.

## Run 2 (Issue #699, 2026-12-10): the box RLC-5, "no decision"

The owner confirmed the parts, drew the lot once at 07:21:40 UTC, and
posted the note's SHA-256 `1e7911e2…dde2dc`
([comment](https://github.com/taspinar/physics-by-construction/issues/699#issuecomment-7578544597)).
One attempt, live, on `main` at `49f9859`, completed; the outcomes were
posted before the reveal
([comment](https://github.com/taspinar/physics-by-construction/issues/699#issuecomment-7579062289)):

| Scenario | Readings | Outcome | Best member (not accepted) | Withheld |
|---|---|---|---|---|
| blind-transfer (F1, F2) | 24 of 24 | **outside the family** | F2: f0 67.01 kHz, Q 1.878; chi² 85,896 with 46 dof | failed |
| blind-amplitude (F0, F6) | 14 of 14 | **outside the family** | F0: R 22.06 kΩ; chi² 18,215 with 27 dof | failed |

The reveal
([comment](https://github.com/taspinar/physics-by-construction/issues/699#issuecomment-7579121284))
showed the box **RLC-5** (51 Ω, the 1 mH coil, and 4.7 nF in series;
nominal f0 73.41 kHz, Q_nom 3.05). **The result under C.5 (b): "no
decision"**: the product named no member of its family on a true series
RLC. The amplitude scenario, "outside the family", is **correct** for a
series RLC (B.8 (b) of Issue #644). B.8 of Issue #644 as a whole: no type
named.

Reported, not judged, because the scenario was not decided for F2 (C.5
(d)): the frozen F2 lies at 0.913 of the nominal f0 (67.009 kHz, 95 %
interval of the fit 67.004 to 67.015) and at 0.615 of Q_nom (1.878, 1.8774
to 1.8786). The windows of C.5 (a) apply only to a decision for F2; no
agreement is claimed. The intervals are those of a fit the acceptance
rejected and do not describe the parts.

## What the two runs show together

Both runs, on two different boxes, ended with no type named: four scenarios,
four outcomes "outside the family", four failed withheld evaluations. Where
the hidden circuit was not a member at the port (the LED pair at the
transfer port, the RLC at the amplitude port), "outside the family" is the
registered correct answer, and the product gave it both times. Where the
hidden circuit was a member at the port (the LED pair at the amplitude
port, the RLC at the transfer port), the product did not accept it either
time. B.10 of Issue #644 and C.4 (2) of Issue #699 stated this before the
lots: the recorded track of F148 had ended "outside the family" on every
record, and the published fits of these circuits had reduced chi² of
thousands. The runs confirm that the registered acceptance rejects the
members as registered on these live circuits; they do not say why.

The figure of the dataset (`pbc.data.reference.ad3_blind_discovery_2026_12`)
shows the readings of both runs: at the transfer port the LED box reads as
an open node and the RLC box shows its resonance below 80 kHz; at the
amplitude port the LED pair's gain falls and its third harmonic rises above
1.7 V, in the withheld settings, while the RLC box's do not.

## Exploratory: run 2's fit beside F140's pilot

*Exploratory, not registered, and assigns no cause.* The coil of RLC-5 is
the coil of F140's pilot circuit (`docs/datasets/ad3-rlc-pilot.md`). On the
pilot (100 Ω, the coil, 10 nF; nominal f0 50.3 kHz, Q 3.16), the capacitor
sweep's run record gave f0 47,009 Hz and Q 1.549, that is 0.934 of the
nominal f0 and 0.490 of the nominal Q; the parts measured apart gave L =
0.861 mH, C = 14.55 nF, and a coil loss of 63 ± 3 Ω near the resonance. Run
2's frozen F2 lies at 0.913 of RLC-5's nominal f0 and 0.615 of its Q_nom.
With the pilot's 63 Ω added to RLC-5's 151 Ω, Q_nom would be 2.16 instead of
3.05; the fit's 1.878 is lower still. The pilot's loss grew with the
frequency (97 Ω at 108 kHz), and the 4.7 nF capacitor was not measured.
These values sit beside each other; they are not a measurement of the parts
of RLC-5, and no rule of either registration reads them.

## Records

- Dataset `ad3-blind-discovery-2026-12`: both session folders with the
  sealed notes; the archive on Zenodo, published by the owner (https://doi.org/10.5281/zenodo.25084912).
- Registrations: `registration-644.md` (digest d7d5d556…fd97f) and
  `registration-699.md` (digest 0c9ce33b…f7de), with F148's
  `registration.md` and its addenda by reference.
- The tests of the dataset (`tests/unit/test_data_ad3_blind_discovery_2026_12.py`)
  hold every number of the two outcome tables, the reveals' comparisons, and
  the hashes of the notes to the committed files.
