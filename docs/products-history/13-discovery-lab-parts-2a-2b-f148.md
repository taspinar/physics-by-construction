# Products history: The System Discovery Lab, parts 2a and 2b (F148, Issue #642, 2026-12-06)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1691 to 1841.
## The System Discovery Lab, parts 2a and 2b: the recorded track and the transfer exercise (F148, Issue #642, 2026-12-06)

Parts 2a and 2b are delivered in one pull request (the addendum to
registration 12, item 5); their modules, results files, criteria, and
verification stay apart. The code is in `pbc.products.discovery_lab`
(`recorded.py`, part 2a; `transfer.py`, part 2b); the registered runs were
computed once by the supervisor on 2026-12-06 from the committed code
(`bb14a06`), in the registered order, and nothing registered was computed
in an implementing session.

**The recorded track (part 2a; registration 12 and the addendum to
registration 12).** `recorded.records()` holds R1 (the pilot's capacitor
sweep, development the 15 frequencies below 60 kHz, withheld the 4 above
it), R2 (the series RLC export, development m001 to m031, withheld the
ring-down m032 to m036 as one derived record of f0 and Q, combined by
`physics_lab.estimates.combine`), and R3's two LED runs (development
m001 to m007 and m012, withheld m008 to m011 and m013), each with its
candidates (F1, F2, F4 at the transfer port; F0, F6, F6' at the amplitude
port). The candidate's sample (`CandidateSample`) holds the `raw.csv` rows
of the development records and each capture's frequency, amplitude, sample
rate, sample count, and declared series resistance, with the digest of
those rows; the withheld records are read by the evaluator only after the
frozen candidates are in the ledger. The captures are read by the
protocols' own analysis with the device's rails, so every SE is recomputed
from raw. Each record makes one look (L = 1, `RecordedScenario`) and the
rule is `rule.decide` with `recorded=True` (the addendum to registration 5
ends its case at once). The Birge-ratio secondary is `rule.decide` with
`secondary=True`: acceptance is not applied (recorded as null, never
"accepted", in the look, the ledger, and the fit entries), every candidate
is in contention, 5.1 to 5.4 decide with the same T, and where they do not
the outcome is "inconclusive (secondary)"; the secondary reports every
candidate's fit and parameter intervals from the widened fits; the fits are widened by one common
factor sqrt(B) (`rule.widened`), the withheld data of the same protocol
too, R2's ring-down never. The withheld settings are assessed by the
addendum to registration 8.2; a frozen candidate that predicts no ring-down
fails R2's setting with the reason (registration 8.3,
`rule.no_oscillation`), checked after an unavailable measurement and before
the addendum's checks, which need a prediction. Every quantity is computed
under SS (the primary method; its unscaled analysis is the outcome of
record) and under MS5 (the follow-up's multi-start fit, a labelled
secondary method with its own calibration); `recorded-report` presents the
four combinations of method and treatment side by side, the effect of the
method only between like treatments and of the widening only within one
method, and item 4 of the addendum (MS5's limits) beside every MS5 result.
The calibration of the recorded designs (`recorded-calibrate`) is
registration 4.2 at each record's development settings with the record's
SEs and L = 1, continuing the one generator after part 1's 22
calibrations (`calibrate.run_continued`). Each record has its own
calibrations, simulated with its own SEs: the key of a recorded
calibration names its record, so R3's second run is calibrated with its
own SEs even where its valid development settings equal the first run's
(the owner's decision of 2026-12-06); a calibration without recorded SEs
keeps the key of registration 4.2, so part 1's and the follow-up's
calibrations and draws are unchanged. The repository
paths `recorded.py` reads are declared in
`src/pbc/products/discovery_lab/digest-inputs.toml` (ADR 014 addendum).

**The readings the owner decided before the first look (2026-12-06).**
Where the registered text left room, the owner decided, after review round
1 of pull request 683 and before any registered computation, recorded in
the body of Issue #642: (1) each R3 run has its own calibration with its
own SEs (above); (2) G of a recorded scenario is every sine or amplitude
setting of the record, development and withheld, as in the simulated
scenarios, and N is the number of valid development readings; (3) the
goodness-of-fit clause of 5.3 is not applied in the secondary, so every
candidate is in contention; (4) on R2's ring-down, registration 8.3's
no-oscillation check comes first, then checks (1) to (4) of the addendum to
8.2; (5) the thermal counts of the withheld settings are given both
aggregated and per frozen candidate (below).

**Where the results are committed.** The commands of part 2a write to
`products/discovery-lab/results/registered-2a/` and those of part 2b to
`results/registered-2b/` (ADR 022 decision 8 as amended on 2026-12-06),
and bring the `manifest.yaml` there up to date after every file they write
(`pbc.products.discovery_lab.manifest`: the registration digest, the code
identity, a provenance step per command, and the SHA-256 of every JSON
file). The ledgers of the recorded track lie in a subdirectory there that
Git ignores; the reports and figures are regenerated into the reader's
`results/`. Part 1's `results/registered/` is not touched. Part 2a's
report states, as a limitation, what a session displayed of the published
records before the registered look (`recorded.DISCLOSURE`, the owner's
decision 3a of 2026-12-06).

**The transfer exercise (part 2b; registration 13).** `transfer.py` wraps
`pbc.discovery.thermal_transfer` (unchanged) in a thermal bench: the air
oscillates by 5 K around 20 °C, the body is read every 10 s over three
periods after three of settling with 0.05 K noise, and ln|H| and arg H come
from a least-squares sine fit. The bench is not an `Instrument`; its one
tool, `oscillate_air(period_s)`, is bounded to 600 to 3600 s, and the
development bench refuses a withheld setting before the simulation. The
thermal members Th1, Th2, and Th-res are in `family.THERMAL_MEMBERS` (the
electrical family `MEMBERS` is unchanged), Th1 within Th2 is declared
nested, and the thermal σ model is `rule.sigma_model`'s. A thermal setting
holds its period in `Setting.frequency_hz`, so the settings order by
period as registration 3 orders them. The withheld air step and hot start
are predicted from the frozen linear model's step response. Sessions run
the adaptive strategy S3 under the thermal calibration (`thermal-calibrate`,
which continues the generator after the recorded designs'); `thermal`
reports for TH-a and TH-b over the noise seeds 1 to 40 the counts of each
outcome and of each withheld setting's outcome, aggregated over the
frozen candidates (failed when any failed) and beside it per frozen
candidate (`withheld_settings_per_candidate`), and where the
identification succeeds and fails, from the counts alone; no count is a
requirement. `transfer.ci_subset` recomputes the noise seeds 1 and 2 of
both scenarios against the results file (registration 14), comparing the
outcome-level fields only (`transfer.ci_fields`); the floats of a session
are reported values, never compared.

**The registered results, as computed (2026-12-06).** Part 2a's files are
in `products/discovery-lab/results/registered-2a/` and part 2b's in
`results/registered-2b/`, each with its manifest; every outcome is shown as
computed, and no statement here explains a difference. Part 2a, the outcome
of record ((i), SS unscaled), per record: R1, R2, R3 run 1, and R3 run 2
each end "outside the family"; the frozen best member (F4 on R1 and R2, F0
on both R3 runs) fails its withheld evaluation on each record. The other
combinations, registered and labelled, never change the outcome of record:
(ii) SS Birge-scaled ends "inconclusive (secondary)" with R = {F2, F4} on
R1 and R2, "decided" (F0) on R3 run 1, and "inconclusive (secondary)" with
R = {F0, F6'} on R3 run 2; of its frozen candidates' withheld evaluations,
F2 passes and F4 fails on R1, both fail on R2, F0 fails on R3 run 1, and
F0 and F6' pass on R3 run 2. (iii) MS5 unscaled, a secondary method, gives
the outcomes of (i) on every record, each frozen best member failing its
withheld evaluation. (iv) MS5 Birge-scaled gives the outcomes of (ii) on
every record; its frozen candidates' withheld evaluations are those of
(ii) except on R1, where F4 passes. Beside every MS5 result stand MS5's
limits (item 4 of the addendum to registration 12, given in full in
`recorded-report`): MS5 is post hoc, and the follow-up's primary is
supported on seeds 41 to 80 only, on simulated sessions; under MS5 C3
fails at couplings where it passes under SS, and neither negative result
of part 1 is reversed; MS5 is less reproducible across processor
environments (the recorded track's reproducibility was not examined); its
computing time per fit is 3.7 to 5.1 times SS's; and its own calibration
differs from SS's (T(F2, F4) 17.918 against 66,809,070.1 at part 1's
transfer design) with no registered analysis establishing the cause.
Part 2b (SS): on TH-a all 40 sessions end "decided" (Th1); the withheld
oscillations of 120 s and 7200 s and the air step pass in 40 of 40, the
oscillation of 240 s passes in 38 and fails in 2, and the hot start fails
in 40 of 40. On TH-b all 40 sessions end "decided" (Th2), and every
withheld setting (the three oscillations and the air step) passes in 40 of
40. Th-res is neither decided nor in an outcome's group in any session of
either scenario. Registration 14's CI subset for part 2b, the noise seeds
1 and 2 of both thermal scenarios, is recomputed against the committed
files by `tests/unit/test_discovery_lab_results.py` beside part 1's.

**What parts 2a and 2b do not claim.** The recorded track is a replay of
published data, not a blind test, and makes no claim about selection; no
statement promises that a fit succeeds on the recorded data, and every
outcome is kept as computed. The transfer exercise is the exact
thermal-electrical RC analogy in simulation; thermal hardware is out of
scope.

