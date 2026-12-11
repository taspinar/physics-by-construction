# Two live blind runs of the System Discovery Lab on an Analog Discovery 3, 2026-12-08 and 2026-12-10

The two registered live blind runs of the System Discovery Lab of the project Physics by Construction, each on one hidden three-terminal box measured with a Digilent Analog Discovery 3. The box of each run was drawn by lot from a registered list of configurations, recorded in a sealed note with a random salt whose SHA-256 was published before the session, and revealed only after both outcomes were published. In each run the product ran two registered scenarios on the same box: blind-transfer (the transfer port, candidates F1 and F2, 24 development readings) and blind-amplitude (the amplitude port at 1 kHz, candidates F0 and F6, 14 development readings), each followed by its withheld evaluation. Run 1 (Issue #644, 2026-12-08) drew the LED pair LED-1; both scenarios ended outside the family, and the blind result was "no type named". Run 2 (Issue #699, 2026-12-10), a second experiment conceived after the first run's outcome was known, drew the series RLC box RLC-5; both scenarios ended outside the family, and its result was "no decision". Every file of both sessions is published as recorded, the failed withheld evaluations included, with the sealed notes. An educational and experimental tool, not a certified laboratory instrument.

- Dataset: `ad3-blind-discovery-2026-12`, version 1.0.0, published 2026-12-11
- Licence: CC-BY-4.0
- DOI: 10.5281/zenodo.NOT-YET-RESERVED
- Exports: 2

## Contents

The part of the archive kept in the repository, under `exports/<export>/`: session.json, reveal.json of every export; `note.txt`, `blind-*/run.json`, `blind-*/evidence.json`, `blind-*/report.md`, `blind-*/candidate-*.json` of `2026-12-08-blind-644`; `note-699.json`, `blind-*/run.json`, `blind-*/evidence.json`, `blind-*/report.md`, `blind-*/candidate-*.json` of `2026-12-10-blind-699`; and the raw subsets listed in `MANIFEST.tsv`. The complete files are in the archive `ad3-blind-discovery-2026-12-1.0.0.zip` (956401 bytes, SHA-256 39f702afda15f8b1d71531c10b125f3f6624df184f9512e9a2b9c18605b3f4cd).

## Changes to the exported files

- None.
- A raw subset holds the header and the rows named in its derivation, copied line by line from the published file.

## Provenance

- Measured by Ahmet Taspinar (the owner, at the bench), who drew both lots, built both boxes from the sealed notes, and ran both sessions at his terminal; no session read a note before both outcomes of its run were published.
- Run 1 follows the registration of Issue #644 (digest d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f, frozen by the owner's approval of the head be4a79df2a2a0afeb01d61f586f709b1a7700ef2 of pull request 693 on 2026-12-08), with F148's registration (digest 06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0) and its addenda by reference. Run 2 follows the registration of Issue #699 (digest 0c9ce33b742e617e919455178d4b5e257a3e429b48b6950af743ca43d2e1f7de, merged with pull request 701 on 2026-12-09), which uses that of Issue #644 by reference.
- Run 1: lot drawn 2026-12-08T13:11:40Z, the note's SHA-256 1b3546af6c8c64fb7cf872ae9a3e767f057b0a4247b1ddeb37a703f63105c083 posted before the session; session 2026-12-08T13:23:56Z to 13:23:58Z UTC (the clock of session.json); revealed 2026-12-08T13:27:18Z. The box: LED-1, two red 5 mm LEDs in anti-parallel (F145's pair).
- Run 2: the parts confirmed on hand before the lot; lot drawn 2026-12-10T07:21:40Z, the note's SHA-256 1e7911e21d6b00e1b7a2f64534122f08eee1265f31dfc1c90c2102c194dde2dc posted before the session; the device plugged in at 08:24 CET; session started 2026-12-10T07:43:48Z; revealed 2026-12-10T07:48:41Z. The box: RLC-5, 51 ohm, the 1 mH coil, and 4.7 nF in series (nominal f0 73.41 kHz, Q_nom 3.05).
- The wiring outside the box, the same in both runs: W1 -> 100 ohm (1 %) -> IN; channel 1 at W1, channel 2 at OUT, both against ground. Device: Digilent Analog Discovery 3, identified as AD3-001 by the product in every file; WaveForms SDK 3.25.1; the factory calibration, not adjusted; channel 1 on the 5 V range, channel 2 on the 50 V range.
- Each run is one attempt with both final evaluations recorded, so no second attempt was made. No part of either box was measured for these runs.
- Nothing was selected or left out by its result: every file of both session folders is in the archive, with the two sealed notes, whose SHA-256 values are the hashes posted before the sessions.
- Licence: CC BY 4.0, by the owner's standing decision of 2026-11-27 for the project's own measurements, applied to this dataset in the owner's start of 2026-12-11 on Issue #644 of the repository.

## Software

- https://github.com/taspinar/physics-by-construction/commit/be4a79df2a2a0afeb01d61f586f709b1a7700ef2: the System Discovery Lab's code of run 1 (the head of pull request 693 the owner approved for the lot and the session; the code digest of each evidence.json) (code digest 4d92f74bc2a46d14679c6345b5efb18baed4fec1ca898fa32848631edf846fd9)
- https://github.com/taspinar/physics-by-construction/commit/49f98592099e6bbcc1e01d4c7255c59fd855913d: the System Discovery Lab's code of run 2 (main at the session; the code digest of each evidence.json) (code digest 07c797172905013cc7d92be2227199227278d7684c348dba70b55b370d5f0398)

## Citation

Taspinar, Ahmet (2026). Two live blind runs of the System Discovery Lab on an Analog Discovery 3, 2026-12-08 and 2026-12-10 (Version 1.0.0) [Data set]. CC-BY-4.0. https://doi.org/10.5281/zenodo.NOT-YET-RESERVED
