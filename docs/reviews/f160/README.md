# The records of the F160 assessment of 2026-12-09

The read-only assessment of all 127 lessons under the rubric the owner agreed
and calibrated on 2026-12-09 (F160; Issues #676, #706, #707), copied on
2026-12-11 from the working directory where it was written. The owner agreed
this location on 2026-12-09. The files are moved, not revised: no finding is
reworded, and every file is byte-identical to its source of that day.
`tests/unit/test_f160_records.py` holds that: it compares the exact set of
files below this directory, of every type, a README excepted, with the
SHA-256 each was copied with, so that a changed, added, or removed file
fails. The review of a change leaves these files out of the reviewer's diff
(`scripts/review-feature.sh`), so the test is what keeps them.

The records are review records, not maintained documentation. A path, a
line number, or a file name in them is what it was on the day of the
assessment (the site built from 094f0c1), and a link in them may point to a
file that is not in the repository, such as the readers' screenshots. The
path check of `scripts/check-docs.sh` therefore does not read the files of
this directory, as it does not read the history of the roadmap in
[`docs/roadmap-history/`](../../roadmap-history/README.md). After F160 they
are closed historical records.

What is here:

- [00-overview.md](00-overview.md): the overview of the 127 lessons for the
  owner's triage.
- One file per group of lessons, with its triage summary, the independent
  checks, and the full records: `thermodynamics.md`, `mechanics.md`,
  `electromagnetism.md`, `waves.md`, `fluids.md`, `quantum.md`,
  `astrophysics.md`, `materials.md`, `paths-reasoning-and-autonomous-research.md`,
  `path-law-discovery.md`, `path-benchmarking.md`, and `lean.md`. The overview
  names the thermodynamics file by its earlier name,
  `f160-thermodynamics-assessment-2026-12-09`; it is `thermodynamics.md`.
- [rubric.md](rubric.md) and [reader-brief.md](reader-brief.md): the agreed
  rubric and the brief every reader worked from.
- `checks/`: the independent checks of the findings marked scientific.
- [site/site-findings.md](site/site-findings.md): the investigation of the
  site-wide problems.
- The decisions and plans written from the assessment on 2026-12-09:
  [decision-list-2026-12-09.md](decision-list-2026-12-09.md),
  [pbc-1.0-remaining-scope-2026-12-09.md](pbc-1.0-remaining-scope-2026-12-09.md),
  [integrated-plan-2026-12-09.md](integrated-plan-2026-12-09.md), and
  [optimised-pr-plan-2026-12-09.md](optimised-pr-plan-2026-12-09.md).
- `register/register-all.csv` and [its README](register/README.md): the one
  register of the findings, one row per finding, as it stood on 2026-12-11.
  The register stays the working progress record outside the repository
  until the change cycle of D2b decides otherwise; this copy is not updated.
  The four partial registers it was merged from, the routing check, and the
  brief of the register, which its README names, stay outside the
  repository.
