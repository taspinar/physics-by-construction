# Archive of the read-only platform and score analysis of F148 part 1 (Issue 642, 2026-11-30)

Analysis only; this branch is never merged. Nothing here replaces the
registered results of `products/discovery-lab/results/registered/`, which are
unchanged (registration digest 06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0;
code of the feature branch at commit 9e42a10).

- `F148-platform-and-score-report.md`: the full report (English translation); `F148-platform-en-score-rapport.md` is the Dutch original written for the owner.
- `F148-part1-analysis.md`: the earlier analysis of part 1 (rule ambiguity, F4 replay; English translation); `F148-deel1-analyse.md` is the Dutch original.
- `../diag.py`, `../env.py`: the diagnostic and the environment record that ran on every platform.
- `score_diag.py`: the study of the withheld score (exact rational references), run on the Mac.
- `compare_diag.py`, `compare_results.py`, `crosstab.py`, `cli_vs_diag.py`, `singular.py`, `score_analyse.py`: the comparisons the report's numbers come from.
- `mac/`: the Mac outputs (default and one thread), the score study, the environment.
- `linux/cli-a-mac-calibration/`: analysis A (Mac calibration, same seeds). `linux/cli-b-linux-calibration/`: analysis B (own calibration).
- `linux/diag-*/`: the diagnostic on x86 (default, one thread) and arm64.
- `linux/citest/`: the registered CI subset alone on six runners. `linux/pinned/`: the same with the OpenBLAS kernel pinned to Haswell and AVX-512 disabled in NumPy.
- `642-ci-code.log`: the log of the failed CI job `code` of pull request 645 at 9e42a10.
- `SHA256SUMS`: the checksums of every file here (`shasum -a 256 -c SHA256SUMS` from this directory).

Each output directory holds `env.json` (Python, NumPy, SciPy, machine, BLAS/LAPACK, threads) and, on Linux, `lscpu.txt`.

## Version v1.1 (2026-12-01)

Tag `f148-part1-platform-analysis-v1` (commit 91bb5ad) lacks four files that
`SHA256SUMS` lists, because the repository ignores `*.log`:
`642-ci-code.log`, `mac/diag.log`, `mac/diag-one-thread.log`, `mac/score.log`.
v1.1 adds them unchanged (their checksums are those of v1's `SHA256SUMS`).

v1.1 also adds English translations of the two reports
(`F148-platform-and-score-report.md`, `F148-part1-analysis.md`); they add a
short header, a closing note on the decisions taken afterwards, and a
correction note at section 3 of the earlier analysis. In the Dutch original
of the report one local path of the recording machine (section "Bestanden")
is replaced by a description. No number or finding changes, and every output
file is unchanged.
