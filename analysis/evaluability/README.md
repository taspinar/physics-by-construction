# Archive of the evaluability analysis of Issue 648 (F148, the withheld score)

**Post hoc, analysis only.** This branch (`analysis/648-evaluability`) is
never merged. Everything here was computed after the registered results of
F148 part 1 were seen. It is a supplementary analysis: it replaces no
registered result, and nothing here writes into
`products/discovery-lab/results/registered/` (the three registered results
files, the registration with digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, the
addenda to registrations 14 and 5, and the calibration are unchanged). No
recorded (real) data of part 2a were read. The numbers of part 1 illustrate
the proposal of the feature plan
(`.agents/plans/648-withheld-score-not-evaluable.md` on the branch
`feature/648-not-evaluable`, sections "Assessment of the evaluability bound
(step 1)" and "Proposal for the bounds (step 3a)"); no bound was chosen by
the pass rates they give.

The product code is that of `main` at 2a3bf07 (this branch is cut from
`main` at 88a3468; `src/` and the registered files are equal between the
two). Inputs of step 1 also come from the archived score study of Issue 642,
tag `f148-part1-platform-analysis-v1.1` on the branch
`analysis/642-platform` (https://doi.org/10.5281/zenodo.24711287), file
`analysis/platform/archive/mac/score.jsonl.gz` (sha256 in `SHA256SUMS` of
that archive); call its path `ARCHIVE` below.

## Files

Scripts of step 3a (run from the repository root with `uv run --locked
python analysis/evaluability/<script>`, or from this directory):

- `replay.py`: replays every registered session of part 1 with the
  unchanged code and records, per withheld score, its float inputs and the
  registered d², and per frozen fit the optimiser's Jacobian and five
  further finite-difference estimates. Output: `mac/replay.jsonl.gz`.
- `c1.py`: C-1 (Woodbury with an ordinary solve, LU and Cholesky) and the
  registered code against the exact rational reference of registration
  8.2, every score. Output: `mac/c1.csv.gz`.
- `classify.py`: the classification (Q-c, Q-g, Q-f) and both flags for
  every score and every combination of Jacobian estimate, parametrisation,
  and τ. Outputs: `mac/classify/classify.csv.gz`, `mac/classify/fits.csv.gz`.
- `bounds.py`: the power-derived bound b per setting type, the sensitivity
  to δ* and the power. Output: `mac/bounds.txt`.
- `study.py`: every table of the proposal from the outputs above. Output:
  `mac/study.txt`.
- `compact.py`: the compact output of the proposed classification for the
  comparison across processor environments. Output: `mac/compact.csv.gz`.
- `study2.py`: the supplementary tables (the reference of the per-fit τ, fixed against per-fit τ across the six estimates, how far below the floor the unresolved singular values lie, the reliability checks of C-1, the proposed rule with its counting). Output: `mac/study2.txt`.
- `study3.py` (step 3b, after the owner's approval of the proposal, Issue
  648 comment 7320338046): the sensitivity to a factor 3 around the
  approved tau (both parts, the lower limit alone, a(J) alone), the
  convergence check of the Jacobian's references and the candidate rules
  for it, the second flag "unresolved parameter direction" against
  rho_g > 0, and check (iv) of C-1 near d2 = 0 with several absolute
  scales. Output: `mac/study3.txt`. Sensitivity only: it chooses nothing.
  After the owner chose K-3 (Issue 648 comment 7321591750) it also prints
  K-3 at the threshold 2 tau beside tau (fits, settings, sessions, N-i),
  as sensitivity; the chosen threshold stays tau.
- `unavailable.py` (review round 8, M1, the owner's decision of
  2026-12-02): whether a withheld measurement with no values or no SEs
  (missing or rejected, skipped by part 1's registered route) occurs in
  part 1: each frozen candidate's number of scores against the registered
  m of its scenario. Output: `mac/unavailable.txt` (it does not occur: all
  2,332 frozen candidates of the 1,680 sessions with withheld scores carry
  exactly m scores).
- `fixtures.py` (step 5, Issue 648): ten replayed scores of part 1 with
  their float inputs, the exact d2 of registration 8.2 as a fraction, and
  the approved rule's outcome and flags by this archive's code; written
  as the product's test data
  (`tests/support/data/discovery-lab-withheld-648.json` on the feature
  branch). Illustration only.
- `common.py`: shared helpers. `env.py`: the numerical environment
  (`mac/env.json`).
- `../../.github/workflows/analysis-648-evaluability.yml`: runs
  `classify.py` and `compact.py` on Linux x86-64 and arm64, on the Mac's
  recorded replay and on a replay made on the runner; `workflow_dispatch`
  only (a push that changes the workflow file starts it, because the file
  is not on the default branch). Run 46670082143 of 2026-12-01; its
  outputs are in `linux/evaluability-x86-64/` and `linux/evaluability-arm64/`
  (`from-mac/`: the Mac's replay classified on the runner; `own/`: the
  runner's own replay, `replay.jsonl.gz`, classified there; `env.json`,
  `lscpu.txt`). The runners' `classify.csv.gz` files are not committed
  (regenerated by `classify.py` from the replay).
- `compare.py`, `sessions.py`: the comparison of two compact outputs per
  score and per session. Outputs: `linux/compare/*.txt`
  (`python3 compare.py mac/compact.csv.gz linux/evaluability-<arch>/<mode>/compact.csv.gz`,
  the same for `sessions.py`).

`check/`: the scripts and outputs of the independent check of the
proposal's numbers (2026-12-01): its own exact rational d² for 241 scores
(`my_exact.py`), its own bounds (`my_bounds.py`), the numbers the outputs
above did not print (`my_extra.py`), and check (iv) by Cholesky with the
session counts (`my_chol_ni.py`); each takes this directory as its
argument where it needs the archive. Note: the block headed "The proposed
rule" in `mac/study2.txt` uses tau = a(J) without the lower limit 1e-6;
the proposed rule's counts are those of `mac/study.txt`.

`check/second/`: the script and output of the second independent check
(2026-12-01, after the owner chose K-3): the convergence check of plan
section 11.3 (K-3 at tau and at 2 tau: fits, settings, sessions, the
counting N-i) and check (iv) of C-1 with the scale S = d_w, by its own
code from the plan's text (`python mycheck.py mac/replay.jsonl.gz`). It
found nothing that changes the rule; its two corrections of wording are in
plan section 11.2, its note on the counts at d2 = 0 in section 11.5.

`report/`: the written account, copied from the feature branch
`feature/648-not-evaluable` at commit d432380 (pull request 651):
`648-withheld-score-not-evaluable.md`, the feature plan with the assessment
(step 1), the proposal for the bounds (step 3a, sections 1 to 11), the
owner's decisions, and the review rounds; and
`registration-addendum-8-2.md`, the frozen addendum to registration 8.2
(digest, sha256 of the file:
ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786; a first
freeze, 9ccd9cf87fb26b41b7d24bb81cdd29ccd18d8a6790715a009614e603d3633769,
was supplemented once for an unavailable withheld measurement). Paths the
plan cites are those of the repository, not of this directory.

Scripts of step 1 and of review rounds 1 and 2 (`step1/`), brought in from
the session scratch directories with only a header and the input paths
changed; their outputs are in `mac/step1/`.

All of `replay.jsonl.gz` is reproduced from the registered inputs by
`replay.py`; it is committed (14 MB) so that the classification can be
recomputed, and compared across platforms, without the replay. Its
registered d² equal those of the archived score study bit for bit (18,416
of 18,416), and each session's withheld outcome equals the archived one
(1,880 of 1,880 sessions, of which 1,680 have withheld scores).

## How to rerun

From the repository root (on the Mac, an Apple M1 under macOS arm64: the replay 1,390 s,
`c1.py` 14 s, `classify.py` 25 s, the rest seconds):

```sh
D=analysis/evaluability
uv run --locked python $D/replay.py $D/mac/replay.jsonl.gz > $D/mac/replay-log.txt
cd $D
uv run --locked python c1.py mac/replay.jsonl.gz mac/c1.csv.gz > mac/c1-log.txt
uv run --locked python classify.py mac/replay.jsonl.gz mac/classify > mac/classify-log.txt
uv run --locked python bounds.py > mac/bounds.txt
uv run --locked python study.py mac/replay.jsonl.gz mac/c1.csv.gz mac/classify > mac/study.txt
uv run --locked python study2.py mac/replay.jsonl.gz mac/c1.csv.gz > mac/study2.txt
uv run --locked python study3.py mac/replay.jsonl.gz mac/c1.csv.gz > mac/study3.txt
uv run --locked python unavailable.py mac/replay.jsonl.gz > mac/unavailable.txt
uv run --locked python fixtures.py mac/replay.jsonl.gz fixtures-648.json  # not committed here
uv run --locked python compact.py mac/replay.jsonl.gz mac/classify mac/compact.csv.gz
uv run --locked --with threadpoolctl python env.py > mac/env.json
```

Step 1 (work directory `W`, for example `mac/step1`):

```sh
uv run --locked python analysis/evaluability/step1/replay3.py W/replay.pkl \
  "control C2e S3" "control C3 k=0.00136233 S3" "comparison (b) 0.5 T S1" > W/replay3.out
cd W
P="uv run --locked python ../../step1"
$P/load.py ARCHIVE > load.out; for s in a1 a2 a3 a4 a5 tail cmp qc m2; do $P/$s.py > $s.out; done
for s in m1 m1b m1c; do $P/$s.py . ARCHIVE > $s.out; done
```

The pickles they write (`rows.pkl`, `rows2.pkl`, `replay.pkl`, `cmp.pkl`,
`m1.pkl`) are not committed (regenerated by the commands above).

`SHA256SUMS` holds the checksum of every committed file here
(`shasum -a 256 -c SHA256SUMS` from this directory).
