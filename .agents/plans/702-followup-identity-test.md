# Plan: the identity check of the follow-up's small case compares with reference sessions of the running machine (Issue #702)

Source: Issue #702 (the observations, the acceptance criteria), the
read-only investigation of 2026-12-09 and the owner's decision of
2026-12-09 (option A with eight conditions), both comments on the Issue;
`src/pbc/products/discovery_lab/followup_runs.py` (`compute_identity`,
`run_part`, `in_order`, `Context.part1`);
`tests/unit/test_discovery_lab_followup_runs.py` (`every_part_on_a_small_case`,
`small_case`); `products/discovery-lab/registration-647.md` (F.9 (i),
F.10 (A)); `products/discovery-lab/registration-addendum-14.md`.

## Cause (acceptance criterion 1)

Established from the evidence of the Issue's investigation comment: in the
small case, the session C3 k=0.00639297 S3 seed 1 ends at 22 readings
instead of the registered 21 on one group of CI machines, because its F4
refinement at 15 readings reaches another local minimum (chi-squared 41.78
against 40.55). The identity part F.9 (i) compares exactly, so it returns
`failed` and the fixture's assertion fails. All 8 red jobs carry the
deviation fingerprint of one processor group and all 7 green jobs that of
another (15 of 15); mapping those fingerprints to the AMD EPYC 7763 (no
AVX-512, OpenBLAS kernel Haswell) and to the AVX-512 processors comes from
the archived platform analysis, which printed `lscpu`. **The link with the
specific processor types is strongly supported but not directly proven: no
affected job printed its processor.** Which numerical layer produces the
1e-9 difference of the raw readings is not established either. F.9 (i)
registers identity on the recording platform (macOS arm64) only; the test
asserted it on every CI runner, which is more than the registration states.

## Risk

Level 3 by assessment: a test's strength changes (the small case no longer
compares with part 1's registered files), which touches a verification
guarantee (trigger: weakened test strength). Only `tests/`, the product's
README, and this plan change. No `src/`, no registration, addendum,
tolerance, acceptance criterion, or results file.

## Skills

Skills: none (no visual deliverable: a test and a paragraph of text)
Skills: none (no lesson's teaching changes; ADR 023 decision 2: not applicable)

## How the reference is built, and why it is independent (condition 1)

The identity part reads part 1's files through `Context.part1(name)`. In
the small case, for the identity part only, the test replaces what
`Context.part1` returns for `controls.json` and `comparison.json` with a
**reference**: the registered file, unchanged, except that the five
compared fields of each small-case session (seed 1 of C2a, of
C3 k=0.00639297, and of (b) 1.5 T under S1, S2, and S3) are those of a
session computed on the running machine. The stand-in is undone right
after the identity part, so every later part reads part 1's files as
registered (the couplings and calibration the parts use are the
registered ones in the reference as well).

The reference sessions are computed by the test itself, one session at a
time, with the session engine (`session.run_session`, through
`controls.session_of` for the controls), part 1's thresholds
(`calibrate.thresholds` on the registered `calibration.json`), and part
1's couplings (`registration.comparison_runs` on the registered
`comparison.json`). They do **not** go through `followup_runs` at all: not
`run_part`, `compute_identity`, `run_sessions`, nor the writers
`controls.run` and `compare.run` the orchestration calls. What is tested
is the orchestration (which runs, seeds, method, calibration, and
withheld route it selects, the files it writes, how it reads them back,
the exact comparison of the five fields, the status and the stop rule); a
mistake in any of those makes the orchestration's sessions differ from
the reference and the identity part end `failed`. The session engine
itself is shared by necessity (it is what produces a session) and is
checked elsewhere against the registered files (`test_discovery_lab_results.py`,
under the addendum to registration 14).

The comparison stays exact on all five fields (condition 2): the
product's `compute_identity` and `IDENTITY` are unchanged, and the test
asserts `identity["fields"]` and `identity["identical"]` as before.

## The negative test (condition 3)

A new test runs `calibration` (stand-ins) and `identity` on the smallest
configuration (C2a, seed 1) with a reference whose `readings` of that
session is forced one higher. It asserts that the identity part ends
`failed` with `identity_failed`, that `identity.json` lists exactly that
difference (run, seed, field, both values), and that every later part,
including a runner job, is refused under F.10 (A) (`RULE_A`), with no
later part recorded in the manifest. The existing
`test_a_failed_identity_check_stops_every_later_part` stays (it fakes the
part's outcome; the new test makes the real identity part fail).

## What stays (condition 4)

`tests/unit/test_discovery_lab_results.py` (the registered files, their
digests, the deviation reporting of the addendum to registration 14) is
not touched. The small case's other assertions (the files, digests,
manifest, compression, DOI, limits) are unchanged. The fixture also still
reports, without asserting, which small-case sessions of the running
machine differ from part 1's files (reported as a `SmallCaseDeviationWarning`, which pytest shows in the warnings summary of a passing run), so the
platform-dependence stays visible in the log.

## The documentation (condition 7)

`products/discovery-lab/README.md`, section "Limits", gets one bullet:
the numerical instability of practically unidentifiable fits and
candidates is a known limitation that stays (option F, removing it, is
outside the scope of 1.0); session-level results of such fits can differ
between platforms; for the blind runs, the withheld category of a frozen
candidate that is not identifiable can differ between platforms (candidate
F6 in the simulated pilot of Issue 699: "failed" on macOS arm64, "partly
not evaluable" on the Linux CI runners), with no change of the registered
method; and the follow-up's small-case test compares with sessions of the
running machine, the registered identity F.9 (i) holding on the recording
platform. No registration file or addendum is edited.

## Steps

1. The reference builder and the stand-in of `Context.part1` around the
   identity part in `every_part_on_a_small_case`.
2. The negative test.
3. The README bullet.
4. Run the changed test module; `./scripts/verify.sh --targeted` last.
5. Condition 8 (job `code` on both kinds of runner) is shown by CI on the
   pull request: `pr_ci`, pending until then; a rerun to reach the other
   kind is allowed and recorded.
