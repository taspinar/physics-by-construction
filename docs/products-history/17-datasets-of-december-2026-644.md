# Products history: The datasets of the live measurements of December 2026 (Issue #644, part 3, 2026-12-11)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1966 to 2002.
## The datasets of the live measurements of December 2026 (Issue #644, part 3, 2026-12-11)

Part 3 of Issue #644 declares the data of three bench sessions under ADR
007, as F145's bench datasets were declared (the packager
`pbc.data.publish`, unchanged), in two datasets:

- `ad3-blind-discovery-2026-12`: the live blind runs of Issue #644
  (2026-12-08, box LED-1, "no type named") and Issue #699 (2026-12-10, box
  RLC-5, "no decision"; its registration, C.7, joins its data to this
  one), with the sealed notes, whose SHA-256 values are the posted hashes.
  The report is `products/discovery-lab/blind-runs-report.md`, with an
  exploratory paragraph that sets run 2's fit beside F140's pilot.
- `ad3-led-v2-2026-12`: the three LED campaigns of Issue #633 of
  2026-12-08 (version 2 of the amplitude response; pair 1 up to 2.0 V,
  pair 1 re-seated and pair 2 up to 2.3 V), every capture valid and the
  model not valid for these data in all three. The report is
  `products/physics-lab/led-v2-report.md`; it names two slips of a posted
  comment against the run record.

The cards are `data/registry/ad3-blind-discovery-2026-12.yaml` and
`data/registry/ad3-led-v2-2026-12.yaml`, the dossiers
`docs/datasets/ad3-blind-discovery-2026-12.md` and
`docs/datasets/ad3-led-v2-2026-12.md`. Before this part the committed
samples were 481,196 bytes below the 32 MiB cap of the dataset check, so
the repository keeps the records and tables and, as the replay's sample,
one raw capture per dataset, chosen by a rule that depends on no result
(the first capture of run 1's blind-transfer; the first capture of the LED
series of run 1). The complete folders go to two Zenodo archives that the
owner reserved on 2026-12-11 (10.5281/zenodo.25084912 and
10.5281/zenodo.25084716) and publishes; the declarations, the cards, and
the tests carry these DOIs. The device's serial number is
replaced by `AD3-001` in the LED files; the blind sessions already wrote
it so. CI replays each sampled capture through the product's reader with
the device's rails and gets the recorded reading to 1e-9 relative, and no
check reads Zenodo. No registration, rule, protocol, envelope, or
registered result changes; the samples are now 39,877 bytes below the cap.

