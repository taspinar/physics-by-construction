# Report of the LED measurements of 2026-12-08, version 2 of the amplitude response (Issue #633)

Written on 2026-12-11 for Issue #644, part 3, which declares the data of
these measurements. It reads the three campaign exports as the product
wrote them (the dataset `ad3-led-v2-2026-12`, card
`data/registry/ad3-led-v2-2026-12.yaml`, dossier
`docs/datasets/ad3-led-v2-2026-12.md`) and the outcomes as Issue #633
posted them, and changes none of them. Nothing here was recomputed. The
two pairs are kept apart and labelled.

## The three campaigns

| Run | Pair | Plan | Commit | Posted on Issue #633 |
|---|---|---|---|---|
| 1 | pair 1 | `live-campaign-led-pair-v2.toml`, up to 2.0 V | `303ea0c` (step 1) | [2026-12-08, 12:15 UTC](https://github.com/taspinar/physics-by-construction/issues/633#issuecomment-7516605179) |
| 2 | pair 1, re-seated on other rows | `live-campaign-led-pair-v2-2v3.toml`, up to 2.3 V | `940b391` (step 2) | [2026-12-08, 17:08 UTC](https://github.com/taspinar/physics-by-construction/issues/633#issuecomment-7524641676) |
| 3 | pair 2 | the same as run 2 | `1042369` (the content of `940b391`) | [2026-12-08, 17:20 UTC](https://github.com/taspinar/physics-by-construction/issues/633#issuecomment-7524974659) |

Each ran under the owner's conditions for its head (the series resistor and
the wiring checked with the output off before every configuration; for runs
2 and 3 also the resistor checked with a multimeter and a valid, unclipped
capture at 2.2 V before higher amplitudes). The device was plugged in at
12:20 (+01:00), and run 1 started after the 45-minute warm-up.

## The outcomes, as recorded

**Technically complete in all three:** every capture valid (44, 53, 53), no
stop, every pre-check (divider, open, LED) passed with the input ranges
read back as planned.

**The evaluator's verdict is negative in all three, and is reported as
such:** the memoryless, symmetric LED model is **not valid for these
data**. All four validity checks failed in each run: the residuals against
the current, each polarity apart, the even harmonics, and the held-out
prediction.

| | Run 1, pair 1, to 2.0 V | Run 2, pair 1, to 2.3 V | Run 3, pair 2, to 2.3 V |
|---|---|---|---|
| n (± 2 s.e., statistical) | 1.465 ± 0.317 | 2.249 ± 0.122 | 2.437 ± 0.074 |
| Voltage at 1 mA (± 2 s.e.) | 1.8454 ± 0.0030 V | 1.8585 ± 0.0022 V | 1.8709 ± 0.0013 V |
| Asymmetry at 1 mA (± 2 s.e.) | −44.75 ± 0.35 mV | 61.18 ± 0.46 mV | 40.05 ± 0.47 mV |
| Gain at the fundamental at 2.0 V | 0.9744 | 0.9759 | 0.9782 |
| Gain at the fundamental at 2.3 V | | 0.9205 | 0.9236 |
| Divider reference: the resistor to ground | 977.8 Ω | 994.25 Ω | 993.49 Ω |
| Open reference: the channels' relative gain | 0.99951 | 1.00014 | 1.00017 |

The characteristic's numbers describe a model the validity checks reject;
they are reported because the Issue posted them and the evaluator recorded
them, not as properties of the LEDs. The sign of the asymmetry is not
comparable between runs 1 and 2, since the LEDs were re-seated between
them. Within the approved 2 V the pair conducts little (gain 0.974 at
2.0 V in run 1); up to 2.3 V the gain falls to about 0.92.

**Two differences from the posted comment on run 2.** The comment of
17:08 UTC lists "0.9976 at 1.9 V" and "0.9499 at 2.15 V". The run record
holds 0.9976 at **1.8 V** (0.9895 at 1.9 V) and 0.94982 at 2.15 V, which
rounds to **0.9498**. Every other number of the three comments is the
recorded one, the ± values being two standard errors. The dataset's test
holds these values to the committed run records.

## What is not claimed

No cause is assigned to the model's failure, to the difference between the
runs of pair 1 (n 1.465 to 2.249 over different ranges of amplitude), or to
the difference between the pairs. The fitted n of run 1 rests on a range up
to 2.0 V in which the pair conducts little. A new model of the LED pair is
not part of this work (after 1.0).

## Records

- Dataset `ad3-led-v2-2026-12`: the three exports, the plans with the
  bench values, and the commits; the archive on Zenodo, published by the
  owner (https://doi.org/10.5281/zenodo.25084716).
- The tests of the dataset (`tests/unit/test_data_ad3_led_v2_2026_12.py`)
  hold every number of the table above to the committed files and replay
  the committed capture to its row of the measurement table.
