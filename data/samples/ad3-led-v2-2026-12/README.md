# The amplitude response of two red LED pairs, version 2 of the protocol, on an Analog Discovery 3, 2026-12-08

Three live campaigns of the Autonomous Physics Lab of the project Physics by Construction on the amplitude response of two red 5 mm LEDs in anti-parallel behind a 100 ohm series resistor, measured with a Digilent Analog Discovery 3 by version 2 of the protocol (f633-amplitude-response-2): an instrument zero before and after, a divider and an open reference with their pre-checks, a pre-check of the LED configuration, and the amplitude series at 1 kHz with refinements. Run 1 (pair 1) went up to 2.0 V; runs 2 (pair 1, re-seated on other rows of the breadboard) and 3 (a second pair) went up to the circuit's limit of 2.3 V, with a valid unclipped capture at 2.2 V required before higher amplitudes. Every capture of the three runs was valid and every pre-check passed; the evaluator's verdict is negative in all three: the memoryless, symmetric LED model is not valid for these data, its four validity checks failed. Every file is published as recorded, the failed model checks included. The device's serial number is replaced by the stable identifier AD3-001. An educational and experimental tool, not a certified laboratory instrument.

- Dataset: `ad3-led-v2-2026-12`, version 1.0.0, published 2026-12-11
- Licence: CC-BY-4.0
- DOI: 10.5281/zenodo.NOT-YET-RESERVED
- Exports: 3

## Contents

The part of the archive kept in the repository, under `exports/<export>/`: HEAD.txt, plan-with-bench.toml of every export; `*/run.json`, `*/measurements.csv`, `*/evidence.json` of `2026-12-08-led-v2-2v0-pair1`; `*/run.json`, `*/measurements.csv`, `*/evidence.json` of `2026-12-08-led-v2-2v3-pair1`; `*/run.json`, `*/measurements.csv`, `*/evidence.json` of `2026-12-08-led-v2-2v3-pair2`; and the raw subsets listed in `MANIFEST.tsv`. The complete files are in the archive `ad3-led-v2-2026-12-1.0.0.zip` (2652477 bytes, SHA-256 5738e9acba665aca0f92dc22e92d8d468c2c4744eac2ca6337cd907c9faf3760).

## Changes to the exported files

- `*/run.json`, field `run.device.serial`: replaced by `AD3-001`. The device's serial number in the run record of each campaign, replaced by the stable device identifier; the original files are kept unchanged by the owner.
- `*/checkpoints/checkpoint.json`, field `bench.serial`: replaced by `AD3-001`. The same replacement in the campaign's checkpoint.
- Digests recorded inside the files (a checkpoint digest, the SHA-256 of an artifact) refer to the original files and were not rewritten; `MANIFEST.tsv` gives the original's SHA-256 beside the published one.
- A raw subset holds the header and the rows named in its derivation, copied line by line from the published file.

## Provenance

- Measured by Ahmet Taspinar (the owner, at the bench) under his conditions recorded on Issue #633 of the repository, with the supervising agent session; the owner checked the series resistor and the wiring with the output off before every confirmation of a configuration.
- Device: Digilent Analog Discovery 3, identified as AD3-001 in every published file; WaveForms SDK 3.25.1; the factory calibration, not adjusted; channel 1 at W1 and channel 2 at the node across the LEDs (or the reference), both on the 5 V range, both against ground. Circuit: W1 -> 100 ohm -> node A -> the LED pair (or the 1 kohm divider resistor, or nothing) -> ground.
- Run 1, 2026-12-08-led-v2-2v0-pair1: the plan live-campaign-led-pair-v2 up to 2.0 V, budget 60, on head 303ea0c7994d556ea9997016e14b81626390d613 (pull request 692); the device plugged in at 12:20 (+01:00), the room 19.1 degrees C; the series resistor 99.0 ohm out of circuit with 0.2 ohm leads on the 200 ohm range of a Draper DMM201 (stated accuracy 4.0 ohm). 44 measurements, all valid; started 2026-12-08T12:07:27Z.
- Run 2, 2026-12-08-led-v2-2v3-pair1: the plan live-campaign-led-pair-v2-2v3 up to 2.3 V, budget 72, on head 940b39106c7a5792a81885b3bb33e1092fe871fc (pull request 698); the same pair as run 1, re-seated on other rows between the runs; the room 19 degrees C; the resistor 100.0 ohm out of circuit, leads 0.2 ohm, the same meter. 53 measurements, all valid.
- Run 3, 2026-12-08-led-v2-2v3-pair2: a second pair of red 5 mm LEDs, the same plan and bench values as run 2, on head 10423693751642e9ac6425ea66d6c914b8fc1e6f (the content of 940b391; only the approvals file differs); the resistor stayed on the board. 53 measurements, all valid.
- Each folder holds the export of the campaign as the product wrote it, the plan with the bench values the owner filled in (plan-with-bench.toml), and the commit the campaign ran on (HEAD.txt). The pairs are kept apart and labelled.
- Nothing was selected or left out by its result: every capture and every file of the three exports is in the archive.
- Licence: CC BY 4.0, by the owner's standing decision of 2026-11-27 for the project's own measurements, applied to this dataset in the owner's start of 2026-12-11 on Issue #644 of the repository.

## Software

- https://github.com/taspinar/physics-by-construction/commit/303ea0c7994d556ea9997016e14b81626390d613: the physics lab's code of run 1 (step 1 of Issue #633; the code digest of its evidence.json) (code digest 6960255eec10d6c4a93ca5522edb791dad70b7935ab6bfe0d9398ffc9fbab906)
- https://github.com/taspinar/physics-by-construction/commit/940b39106c7a5792a81885b3bb33e1092fe871fc: the physics lab's code of run 2 (step 2 of Issue #633; run 3 ran on 10423693751642e9ac6425ea66d6c914b8fc1e6f with the same code digest) (code digest 1bdb703ad86d70b870154686073bc5fa4e8480800baa2173e88b9adbdadb3876)

## Citation

Taspinar, Ahmet (2026). The amplitude response of two red LED pairs, version 2 of the protocol, on an Analog Discovery 3, 2026-12-08 (Version 1.0.0) [Data set]. CC-BY-4.0. https://doi.org/10.5281/zenodo.NOT-YET-RESERVED
