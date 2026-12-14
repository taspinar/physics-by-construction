# The history of the products document

These files are copies of `docs/products.md` as it was at commit
3cf4ca64ae1d4960b8ff76484c6d4050af313c0f (`main`, 2026-12-14), made before
that document was reduced to the current state of the products (Issue #676,
D3a; the owner's decision 5 of 2026-12-09, recorded in requirements
decision 45). Together they hold every line of the document at that commit,
each line in exactly one file: the introduction, the instrument contract,
the slice and the starter (which the current document still describes),
the decision records of F138, F140, and F139, and the dated records of
every part of the four products.

The files are history. They are not maintained and not corrected: a
statement in them is what the document said on that day. The current state
is in [`docs/products.md`](../products.md); a record whose rule still holds
(a registration, an envelope, a decision) is cited from there.

Each file begins with two added lines, a heading and the line "Copied
unchanged from `docs/products.md` at <commit>, lines a to b."; the rest is
byte-identical to those lines. `tests/unit/test_products_history.py` checks
that form, that the files cover the lines of the commit once, and that the
files below this directory, a README excepted, are exactly the copies,
each with the SHA-256 it was copied with; it does not read Git. To repeat a
copy:

```sh
base=3cf4ca64ae1d4960b8ff76484c6d4050af313c0f
{ printf '# Products history: %s\n' "<title>"
  printf 'Copied unchanged from `docs/products.md` at %s, lines %s to %s.\n' "$base" a b
  git show "$base:docs/products.md" | sed -n 'a,bp'
} > docs/products-history/<file>.md
```

| File | Lines | Section |
|---|---|---|
| [00-the-contract-the-slice-and-the-starter.md](00-the-contract-the-slice-and-the-starter.md) | 1 to 146 | The title, the introduction, the instrument contract, the slice, and the starter |
| [01-decision-simulator-slice-f138.md](01-decision-simulator-slice-f138.md) | 147 to 230 | Decision record: the simulator vertical slice (F138, 2026-11-04) |
| [02-decision-instrument-desk-spike-f140.md](02-decision-instrument-desk-spike-f140.md) | 231 to 597 | Decision record: the instrument desk spike (F140, 2026-11-13) |
| [03-decision-physical-pilot-f140.md](03-decision-physical-pilot-f140.md) | 598 to 800 | Decision record: the physical pilot (F140, 2026-11-22) |
| [04-physics-lab-part-1-f145.md](04-physics-lab-part-1-f145.md) | 801 to 1214 | The product, part 1 (F145, Issue #614, 2026-11-24), with the LED measurement and the speaker's impedance |
| [05-decision-guided-route-f139.md](05-decision-guided-route-f139.md) | 1215 to 1265 | Decision record: the guided route pilot (F139, Issue #613, 2026-11-25) |
| [06-research-workspace-part-1-f155.md](06-research-workspace-part-1-f155.md) | 1266 to 1318 | The Scientific Research Workspace, part 1 (F155, Issue #619, 2026-11-25) |
| [07-physics-lab-part-2-f145.md](07-physics-lab-part-2-f145.md) | 1319 to 1354 | The product, part 2: the capstone page SA9 (F145, Issue #614, 2026-11-25) |
| [08-research-workspace-part-2-f155.md](08-research-workspace-part-2-f155.md) | 1355 to 1423 | The Scientific Research Workspace, part 2: the original track (F155, Issue #619, 2026-11-26) |
| [09-physics-lab-part-3-f145.md](09-physics-lab-part-3-f145.md) | 1424 to 1472 | The product, part 3: the bench datasets (F145, Issue #614, 2026-11-27) |
| [10-research-workspace-part-2b-f155.md](10-research-workspace-part-2b-f155.md) | 1473 to 1512 | The Scientific Research Workspace, part 2b: the follow-up's evidence (F155, Issue #619, 2026-11-28) |
| [11-research-workspace-part-3-f155.md](11-research-workspace-part-3-f155.md) | 1513 to 1569 | The Scientific Research Workspace, part 3: the capstone page RR8 (F155, Issue #619, 2026-11-28) |
| [12-discovery-lab-part-1-f148.md](12-discovery-lab-part-1-f148.md) | 1570 to 1690 | The System Discovery Lab, part 1: the product on the simulator (F148, Issue #642, 2026-11-30) |
| [13-discovery-lab-parts-2a-2b-f148.md](13-discovery-lab-parts-2a-2b-f148.md) | 1691 to 1841 | The System Discovery Lab, parts 2a and 2b (F148, Issue #642, 2026-12-06) |
| [14-discovery-lab-part-3-f148.md](14-discovery-lab-part-3-f148.md) | 1842 to 1908 | The System Discovery Lab, part 3: the capstone page MD10 (F148, Issue #642, 2026-12-07) |
| [15-live-blind-run-preparation-644.md](15-live-blind-run-preparation-644.md) | 1909 to 1935 | The System Discovery Lab: the preparation of the live blind run (Issue #644, 2026-12-07) |
| [16-second-live-blind-run-699.md](16-second-live-blind-run-699.md) | 1936 to 1965 | The System Discovery Lab: the second live blind run (Issue #699, 2026-12-08) |
| [17-datasets-of-december-2026-644.md](17-datasets-of-december-2026-644.md) | 1966 to 2002 | The datasets of the live measurements of December 2026 (Issue #644, part 3, 2026-12-11) |
| [18-testbench-part-1-f151.md](18-testbench-part-1-f151.md) | 2003 to 2085 | The Scientific Agent Testbench, part 1 (F151, Issue #667, 2026-12-05) |
| [19-testbench-part-2-f151.md](19-testbench-part-2-f151.md) | 2086 to 2160 | The Scientific Agent Testbench, part 2 (F151, Issue #667, 2026-12-07) |
