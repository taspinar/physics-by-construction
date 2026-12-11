# Dossier: two live blind runs of the System Discovery Lab on an Analog Discovery 3 (2026-12-08 and 2026-12-10)

Card: `data/registry/ad3-blind-discovery-2026-12.yaml`. Recorded 2026-12-11 for Issue #644, part 3, on the owner's start of that day ([the Issue's comment](https://github.com/taspinar/physics-by-construction/issues/644#issuecomment-7614336662)): the data of the registered live blind run of Issue #644 (2026-12-08) and of the second live blind run of Issue #699 (2026-12-10), whose registration (C.7) joins its data to this dataset. The report of both runs is `products/discovery-lab/blind-runs-report.md`.

**Decision: go.** Kind: the project's own registered live measurement: two blind sessions of the System Discovery Lab, each on one hidden box drawn by lot, with the session records, the run records and ledgers of both scenarios, the reveals, and the sealed notes. CC BY 4.0 by the owner's standing decision of [2026-11-27](https://github.com/taspinar/physics-by-construction/issues/614#issuecomment-7210910945) for the project's own measurements, applied to these runs in the start of 2026-12-11.

This dossier states what was measured, what the product recorded, and what the reveals compared. It assigns no cause to any outcome.

## The files, and the split between the repository and the archive

The complete record is two folders, 34 files: `2026-12-08-blind-644` (the session folder of Issue #644 with its note, `note.txt`) and `2026-12-10-blind-699` (the session folder of Issue #699 with its note, `note-699.json`). They are copies of the owner's folders, renamed, with the notes added byte for byte; the originals stay unchanged on the owner's machine. They go to a Zenodo record with a DOI that the owner reserves and publishes; until then the declaration `data/publish/ad3-blind-discovery-2026-12.toml` carries a placeholder.

| In the repository (`data/samples/ad3-blind-discovery-2026-12/`) | Only in the archive |
|---|---|
| of each run: `session.json`, `reveal.json`, the sealed note | |
| of each scenario: `run.json`, `evidence.json`, `report.md`, the frozen candidate (`candidate-F2.json` or `candidate-F0.json`) | `development.json` and `withheld.json` of each scenario: their readings, looks, and withheld evaluation are also in `run.json`; `development.json` adds the tool trace with the tools' results |
| `raw.csv` of run 1's blind-transfer, one capture (m001), the replay's sample | the complete `raw.csv` of every scenario (32 or 18 captures of 513 samples each) |
| `MANIFEST.tsv`, `README.md`, `CITATION.cff` (the packager's) | the archive's own `MANIFEST.tsv`, `README.md`, `CITATION.cff` |

The rule depends on no result: the records of every run and scenario are kept, and of the raw samples only the first capture of the first scenario of the first run. Before this dataset and `ad3-led-v2-2026-12`, `data/samples` held 33,073,236 of the 33,554,432 bytes the dataset check allows (`src/pbc/data/check.py`). This part is 211,115 bytes in 26 files, the largest 41,254 bytes; with `ad3-led-v2-2026-12` the samples hold 33,514,603 bytes, 39,829 below the cap. The archive is `ad3-blind-discovery-2026-12-1.0.0.zip`, 956,401 bytes; its SHA-256 is on the card and in the committed `README.md`.

**The packager.** Both parts are the output of `pbc.data.publish`, run with the declaration ("Publishing a measured dataset" in `docs/datasets/README.md`), with no change to the packager. The committed files are not edited by hand.

**Reader.** `pbc.data.reference.ad3_blind_discovery_2026_12` (`session`, `reveal`, `outcomes`, `readings`, `raw_rows`, `note_sha256`; the standard library's `json` and `csv`). No dependency is added.

## The device identifier

The product wrote the device as **AD3-001** in both sessions (`session.json` and the segments of every `run.json`), so no field is replaced. The test reads the device's serial from the pilot's committed record and finds it in no file of this dataset, its declaration, or its card.

## Software

| What | Commit | Code digest |
|---|---|---|
| Run 1 (Issue #644) | be4a79df2a2a0afeb01d61f586f709b1a7700ef2, the head of pull request 693 the owner approved for the lot and the session | 4d92f74bc2a4… (each `evidence.json`, `record.code`) |
| Run 2 (Issue #699) | 49f98592099e6bbcc1e01d4c7255c59fd855913d, `main` at the session | 07c797172905… (the same) |

## The two runs

Both runs follow the registration of Issue #644 (`products/discovery-lab/registration-644.md`, digest d7d5d556…fd97f) with F148's registration and its addenda by reference; run 2 also follows that of Issue #699 (`products/discovery-lab/registration-699.md`, digest 0c9ce33b…f7de). In each run the owner drew the lot at his terminal, posted the SHA-256 of the sealed note, built the box from the note, wired it as B.1 (W1 → 100 Ω → IN; channel 1 at W1, channel 2 at OUT), and ran `blind-session`; the outcomes were posted before the note was revealed.

| | Run 1 (Issue #644) | Run 2 (Issue #699) |
|---|---|---|
| Lot drawn (UTC) | 2026-12-08 13:11:40 | 2026-12-10 07:21:40 |
| Note SHA-256, posted before the session | 1b3546af…05c083 | 1e7911e2…dde2dc |
| Session started (UTC, `session.json`) | 2026-12-08 13:23:56 | 2026-12-10 07:43:48 |
| Revealed (UTC, `reveal.json`) | 2026-12-08 13:27:18 | 2026-12-10 07:48:41 |
| The box | LED-1: IN joined to OUT, two red 5 mm LEDs in anti-parallel from OUT to GND | RLC-5: IN → 51 Ω → the 1 mH coil → OUT → 4.7 nF → GND (nominal f0 73.41 kHz, Q_nom 3.05) |
| Attempts | one, completed | one, completed |

Each note's SHA-256 is recomputed by the test from the committed note and equals the posted hash; run 1's `session.json` is the file whose SHA-256 (d915a453…0bb0680) was posted with its outcomes. Run 2 was conceived after run 1's outcome was known; it is a second experiment and replaces nothing.

## The outcomes, as recorded

| Run | Scenario | Readings | Outcome | Frozen candidate (not accepted, the best member) | Withheld |
|---|---|---|---|---|---|
| 1 | blind-transfer (F1, F2) | 24 of 24 | outside the family | F2: f0 and Q at the upper edge of the box (200 kHz, 10); chi² 1.05e6 with 46 dof | failed |
| 1 | blind-amplitude (F0, F6) | 14 of 14 | outside the family | F0: R 32.7 kΩ; chi² 2.47e4 with 27 dof | failed |
| 2 | blind-transfer (F1, F2) | 24 of 24 | outside the family | F2: f0 67.01 kHz, Q 1.878; chi² 85,896 with 46 dof | failed |
| 2 | blind-amplitude (F0, F6) | 14 of 14 | outside the family | F0: R 22.06 kΩ; chi² 18,215 with 27 dof | failed |

No call was refused and no withheld setting was probed by an accepted call in any scenario. The reveals: run 1, blind-transfer judged correct (the LED pair is no member at the transfer port), blind-amplitude neither correct nor wrong (F6 was a candidate and was not accepted), blind result **"no type named"**; run 2, the result under C.5 (b) of Issue #699 **"no decision"**, blind-amplitude judged correct, and B.8 of Issue #644 as a whole "no type named". The frozen F2 of run 2 lies at 0.913 of the nominal f0 and 0.615 of Q_nom; its intervals are those of a fit the acceptance rejected, and no agreement is claimed.

## Schema, units, cadence, masks

| Item | What the files document | What this dossier established |
|---|---|---|
| Schema | `session.json`, `reveal.json`, the note (`pbc-blind-note/1`); per scenario `run.json` (the registration's digests, segments, development, looks, trace, frozen, withheld, never probed, isolation, outcome), `evidence.json` (the ledger, format 1); `raw.csv`: record, segment, valid, waveform, node, amplitude_v, frequency_hz, t_s, source_v, response_v | as stated; the parsing test reads every committed file |
| Units | frequency Hz, amplitude V, time s, voltages V; at the transfer port the natural logarithm of the gain and the phase in radians, at the amplitude port G1 and h3 in V/V | as stated |
| Cadence | blind-transfer: 24 development sines of 1 V from 1 to 80 kHz (strategy S3), 6 withheld sines from 90 to 200 kHz, 2 withheld square waves at 5 and 12.5 kHz; blind-amplitude: 14 development amplitudes from 0.2 to 1.6 V at 1 kHz, 4 withheld from 1.7 to 2.0 V; 513 samples per capture | the same in both runs (a test) |
| Masks | none | every reading kept; each run one attempt |

## Artifact labels

| Artifact | Type |
|---|---|
| `raw.csv`, the sealed notes | `raw-measured` |
| `session.json`, `reveal.json`, `run.json`, `evidence.json`, `report.md`, `candidate-*.json`, and in the archive `development.json` and `withheld.json` | `processed-measured` |

## Reference figure

The code is `src/pbc/data/reference/ad3_blind_discovery_2026_12.py`. **Status label: processed.** Four panels, from the readings each `run.json` records, the development readings filled and the withheld ones hollow, run 1 and run 2 told apart by colour and marker. Top: the gain (the exponential of the recorded log gain, log-log) and the phase of the transfer sines against frequency; the two withheld square waves are not drawn. Bottom: G1 and h3 of the amplitude scenario against the generator's amplitude. Error bars are one standard error of the quality gate. No fit and no model is drawn.

**Caption.** *The readings of both blind runs, Analog Discovery 3. At the transfer port the LED box (run 1) reads as an open node, a gain near one and a phase near zero at every frequency; the series RLC box (run 2) shows a resonance peak below 80 kHz and the phase falling through −90 degrees. At the amplitude port both boxes give a G1 below one at the smallest amplitudes; the LED pair's G1 falls and its h3 rises above 1.7 V, the RLC box's do not. Neither model family accepted either box.*

## Uncertainty and calibration

- **The readings.** The standard errors of the quality gate (registration 1), read with the device's rails.
- **The frozen candidates.** The fit's covariance, as recorded; every frozen candidate's chi² is far above its degrees of freedom, so its intervals do not describe the box.
- **The device.** The factory calibration, not adjusted. The thresholds are those of F148's registered calibration (`products/discovery-lab/results/registered/calibration.json`), whose digest every `session.json` records. No part of either box was measured.

## The CI evaluation

`tests/unit/test_data_ad3_blind_discovery_2026_12.py`, with no device, no network, and no Zenodo: the committed files parse and are the packager's output (MANIFEST and card); no file holds the serial; the DOI is the same everywhere; each note's SHA-256 is the posted hash, the reveal holds the note, and the registration digests are the product's constants; the committed capture, read by `pbc.products.discovery_lab.evaluate.read_capture` with the device's rails, gives run 1's first development reading to 1e-9 relative; the recorded outcomes, frozen candidates, comparisons, and settings are the ones above.

## Rights

| Question | Answer | Source |
|---|---|---|
| Local download | permitted | the owner's decision of 2026-11-27 for the project's own measurements, CC BY 4.0, applied in the start of 2026-12-11 on Issue #644 |
| Redistribution of subsets | permitted | CC BY 4.0, section 2(a)(1); the split is the start of 2026-12-11 |
| Publication of figures | permitted | CC BY 4.0, section 2(a)(1) |
| Modification and attribution | permitted, with attribution and an indication of changes | CC BY 4.0, section 3(a); the change: the raw subset, in `MANIFEST.tsv` |

## Size, runtime, payload

The repository part is 0.21 MB, none of it sent to a reader's browser. The reference figure takes about 3 s; the tests about 15 s with the imports. The archive is 0.96 MB and lives outside the repository; no check reads it.

## The requirements of ADR 007 and where they are met

| Requirement | Where |
|---|---|
| 1. A card | `data/registry/ad3-blind-discovery-2026-12.yaml` |
| 2. An actual file inspected | "The files", "Schema, units, cadence, masks"; the parsing test |
| 3. Artifact labels | "Artifact labels"; the card's `artifacts` |
| 4. Rights read from the record | "Rights"; the owner's decisions |
| 5. A reference figure by source-controlled code | "Reference figure" |
| 6. Sizes estimated | "Size, runtime, payload"; the card's `size` and `estimates` |
| 7. Uncertainty and calibration | "Uncertainty and calibration" |
| 8. A decision | go (the card) |

## Open items

- The DOI: the owner reserves it in the Zenodo draft; the supervisor writes it into the declaration and the test's constant, runs the packager again on the copies, and updates the card's `archive` entry and samples. The owner checks the draft and publishes it.
- The samples are 39,829 bytes below the cap after this part: a further committed dataset needs room made first.
