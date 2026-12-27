# System Discovery Lab

A local application that characterises an unknown system from a bounded
family of candidate structures: it chooses measurements, fits and ranks the
candidates, says which one is in the box, that the allowed measurements
cannot tell, or that none of them fits, and then scores the frozen answer
on experiments it never had.

F148 (Issue #642): the product on the simulator (part 1), the recorded
track on the published bench datasets and the thermal transfer exercise
(parts 2a and 2b), and the capstone page MD10 with the reference workflow
(`WORKFLOW.md`), the assessment rubric (`RUBRIC.md`), the routes
(`ROUTES.md`), and the starter (`starter/`) (part 3), whose pin part 4 set
to the commit of part 3 on `main`. The rules, every constant,
scenario, control, and comparison are registered in advance:
`registration.md` is a byte copy of the plan's registration, frozen on
`main` by its digest, and a test holds the copy to it.

## Product brief

- **Who:** a learner who has finished the law-discovery path (MD1 to MD9)
  and wants to see when a program may name a structure, when it must say
  that it cannot tell, and when it must say that none of its candidates
  fits.
- **The family:** passive networks behind the declared series resistor
  R_s = 100 ohm, each measured at one declared port (transfer, driving
  point, or the amplitude port of an LED pair): a resistor (F0), an RC
  low-pass (F1), the series RLC (F2, and F2 at the driving point, F2dp), a
  lossless parallel tank (F3), two coupled resonators (F4), two RC networks
  that are equivalent at their terminals (F5a, F5b), and the LED pair with
  and without a series resistance (F6, F6'). Each is fitted only in the
  parameters its port identifies; the element values the port cannot fix
  are reported as not identified.
- **What it is not:** a reconstruction of arbitrary circuits, a discovery of
  laws, or a certified laboratory instrument. It is an educational and
  experimental tool.

## The four outcomes

1. **Decided:** one accepted candidate, every other rejected against it.
2. **Not distinguishable by the allowed measurements:** the remaining
   candidates reproduce one another over the whole allowed space (the
   structural measure Delta_struct), with both fits and the evidence; never
   a forced choice.
3. **Inconclusive within the budget:** the rule cannot decide with the
   readings left, with the number of readings that would (D(n)); with a
   nested pair, "the smaller member suffices; the larger is not excluded".
   When one accepted candidate remains but is not decided (another is
   rejected, though not against it), the session measures on and ends
   inconclusive within the budget, without an n and without that label;
   in the recorded track at once (the addendum to registration 5,
   `registration-addendum-5.md`, with its own digest, written before
   part 2a; it changes no session of part 1).
4. **Outside the family:** no candidate is accepted; the best member is
   frozen and scored, labelled "not accepted".

## Scientific acceptance criteria (as registered)

1. The withheld experiments (sines outside the development band, square
   waves; amplitudes above 1.6 V at the LED port) are never available to
   the candidate: its only tool is bounded to the development space and
   has no waveform argument, the development bench refuses a withheld
   setting before the instrument, and the evaluator's bench exists only
   after the frozen candidates are in the ledger. The trace shows that no
   withheld setting was probed.
2. Every prediction is scored by the evaluator with d^2 against the chi^2
   quantile at (1 - alpha)^(1/m), alpha = 0.0027, m the number of withheld
   settings. From part 2a on, the addendum to registration 8.2
   (`registration-addendum-8-2.md`, with its own digest; Issue #648,
   written after part 1's results were seen, before part 2a) amends this:
   a setting is **not evaluable** when its withheld measurement is
   unavailable (missing or rejected; never skipped, nothing imputed), when
   the frozen fit's Jacobian is not converged (its two finite-difference references differ by more than the
   resolution tau = max(1e-6, a5, a6)) or when the prediction's width along
   the fit's unresolved directions, at the resolution floor, exceeds the
   bound b of the setting (b from delta* = 10 measurement SEs and power
   0.8, per setting from d_w and m); d^2 is computed without truncation (a
   Cholesky solve) and is **not computable**, with its reason, when the
   solve fails, gives a non-finite or negative d^2, or one refinement step
   changes it by more than 1e-6 max(|d^2|, d_w). Two flags are reported at
   evaluable settings, not counted: *low power* and *unresolved parameter
   direction*. A session's withheld evaluation is failed if any setting
   failed, else passed, partly not evaluable, or wholly not evaluable;
   the reasons, the unavailable measurements (also in failed sessions),
   and both flags are reported apart, and the denominator, m,
   and the limits are unchanged. delta* and the power are operational
   choices; an evaluable setting is not guaranteed that power; the
   covariance is a linearisation, the fits depend on the platform, and 10
   SEs mean very different physical discrepancies by observable (the
   addendum, items 8 and 9). Part 1's registered results keep the
   registered score and are not recomputed (`run_session` evaluates by the
   addendum only with `evaluability=True`). The export of such a session
   (`run.json`, `report.md`) carries the session's and each candidate's
   category and every setting's outcome, reason, flags, and numerical
   diagnostics (null where not computed). The assessment behind the
   addendum, its scripts, and their outputs are archived as a
   supplementary post-hoc analysis (version v1, published 2026-12-02):
   <https://doi.org/10.5281/zenodo.24753516>. It is no registered result
   and replaces none.
3. The underdetermined case U1 (F5a at the driving point, candidates F2dp,
   F3, F5a, F5b) ends "not distinguishable" with a tie group holding F5a
   and F5b; the control C1 decides it with the internal node.
4. The controls' counts (at least 38 of 40 correct, at most 1 of 40 wrong;
   registration 10) are regression and scenario-acceptance criteria for
   these registered scenarios, not estimates of a general error rate. A
   failed control is kept and shown.

## Run it

From a clone of the repository, with the default environment (no optional
group, no model account, no network). The registered order is the
calibration first. The commands write to `results/`, which is yours and
never committed; the registered results as computed are committed in
`results/registered/`, with `results/registered/manifest.yaml` naming the
registration digest, the code identity, the provenance, and the SHA-256 of
each file, so you can compare your run with them (`discover`, `placeholder`,
and `replay` read the registered calibration there unless `--results`
names another directory):

```sh
uv run python -m pbc.products.discovery_lab calibrate   # results/calibration.json
uv run python -m pbc.products.discovery_lab controls    # results/controls.json
uv run python -m pbc.products.discovery_lab compare     # results/comparison.json
```

One session from an example, with its export (raw samples, `run.json`,
the evidence ledger, `report.md` with its figures, and the static view
`view.html`):

```sh
uv run python -m pbc.products.discovery_lab discover \
  products/discovery-lab/examples/u1.toml --out /tmp/u1
```

The agent route is shown only as the replay of a scripted placeholder (a
policy equal to the fixed strategy S1, through the same tool), never as a
model run:

```sh
uv run python -m pbc.products.discovery_lab replay --out /tmp/placeholder
```

### The follow-up of Issue #647 (multi-start, post hoc)

The computations of the follow-up's registration (`registration-647.md`)
run one named part at a time, in the order of its F.10, and write to
`results/followup-647/` with their own `manifest.yaml`:

```sh
uv run python -m pbc.products.discovery_lab followup calibration
uv run python -m pbc.products.discovery_lab followup identity
# once, for the two session files identity wrote plain before 2026-12-04:
uv run python -m pbc.products.discovery_lab followup compress
# ... same-data-exploratory, same-data-confirmatory, runs-ss-confirmatory,
# runs-ms5-exploratory, runs-ms5-confirmatory, primary, secondary,
# environment, divergence --archive DIR, environments --runners DIR,
# divergences --runners DIR
uv run python -m pbc.products.discovery_lab followup limits
# the owner publishes results/followup-647/archive/ on Zenodo, then:
uv run python -m pbc.products.discovery_lab followup record-doi --doi https://doi.org/10....
```

A part runs only when every earlier part is recorded, never twice, and
never over an existing file; there is no option for other seeds. A failure
is recorded as the part's result. A failed identity check stops every later
part; a failed MS5 calibration stops the parts that need it (each recorded
as stopped). Part 1's files are checked against their SHA-256 before and
after every part. The primary and the secondary are computed only from
runs parts recorded as completed whose files hold every registered run on
every seed; otherwise the quantity is recorded as not computed, with the
reasons, and the part as failed. A GitHub runner job runs `environment
--out DIR --runner RUNNER --attempt N` or `divergence --archive DIR
--readings x86 --out DIR --runner linux-x86-64 --attempt N`, which write
only to that directory; a group counts as reached only by a job within the
first six attempts on its runner (F.9 ii).

The per-fit and per-reading row files (the `.jsonl.gz` files below, a fixed
list by kind in `followup_runs.ARCHIVED_KINDS`) go to
`results/followup-647/archive/`, which Git ignores; the manifest names each
with its SHA-256, its size, its part, and `archived`, empty until the DOI is
recorded. Every other file is committed beside the manifest; nothing is
withheld, and the manifest says which file is where. **Before the DOI is
recorded the manifest is not committable**: the committed-artifact check of
ADR 022 decision 8 asks for the DOI of every archived file. The order is
therefore: every part; `limits`; the owner publishes the archive directory
on Zenodo; `record-doi`, which first checks every archived file against the
SHA-256 and size the manifest holds, changes no other field, and refuses a
second DOI; then the commit. After every part, and with `limits`, the size
of every file meant for commit and their total with every other registered
result (part 1's included) are checked against 2 MiB per file and 8 MiB in
all; a part above a limit is recorded with it and stops every later part
for the owner. Nothing is moved to the archive, split, or dropped to fit.

The session files (`controls-<tag>.json` and `comparison-<tag>.json` of the
identity part and of the three runs parts, a fixed list by kind in
`followup_runs.COMPRESSED_KINDS`) are committed gzip-compressed as
`<name>.gz` (the owner's decision of 2026-12-04, after the identity part's
two files, 2,784,226 and 2,142,533 bytes, passed 2 MiB): the compressed
file holds exactly the bytes the part's writer produced, and the gzip stream
is byte-reproducible (no file name, modification time 0, level 9). Its
manifest entry holds the SHA-256 and size of the committed file, which the
committed-artifact check reads, and `content_sha256` and `content_bytes`,
those of the JSON it decompresses to. Every other file stays plain JSON;
the limits count the committed, compressed files. The identity part ran
before that decision and wrote its two session files plain; `compress`
converts them: it checks each plain file against the manifest, writes
`<name>.gz`, checks that it decompresses to the same bytes, moves the plain
file's SHA-256 and size to the content fields of the renamed entry, records
the conversion under `conversions` (what, when, the code identity, the
commit), and only then removes the plain file. It recomputes nothing,
changes no part's record, and refuses when a check fails or a file would be
overwritten. The stop of the limits rule is lifted only by the state it
protects: a later part runs when every file that was above a limit has a
recorded conversion and the committed files are within both limits at that
moment; no option overrides it. The code identity recorded by the parts
before the conversion differs from that of the later parts, by design:
each part records its own.

Every part was computed once, in the registered order, on 2026-12-04 and
2026-12-05; the archive is <https://doi.org/10.5281/zenodo.24854562>. The
report, `followup-647-report.md`, gives every registered quantity as
computed, failures included, and what it does not establish. In short,
on simulated sessions of part 1's scenarios only, with MS5 conceived post
hoc and tested together with its own calibration (so the fit's effect
and the thresholds' effect are not separated): the primary (F4-truth
runs ending "outside the family", paired by seed) is supported on the
confirmatory seeds 41 to 80 (120 under SS, 80 under MS5, p = 0.0045) and
not supported at the registered level on seeds 1 to 40 (88 and 72,
p = 0.25, exploratory); C3 at k = 0.0064 fails under both methods, and
under MS5 C3 also fails at couplings where it passes under SS; the
comparison's hypothesis is supported under neither; MS5 is less
reproducible across processor environments and takes about four times
SS's computing time per fit; the strict CI check is restorable under
neither method. The follow-up was opened to test whether the single
start alone explains both negative results of part 1. Under MS5 neither
is reversed: C3 at k = 0.0064 still fails (31 and 26 of 40 decided for
F4, 38 required) and the comparison's hypothesis is still not supported
(p = 0.066 and 0.155). The follow-up therefore does not support that the
start grid alone explains them, and it names no other cause.

The files and their fields (a draft for the capstone page, which shows both
results side by side). Every results file records F.10's fields: the
registration's digest (`followup`), the code identity, the digests of the
calibrations the part computes with (`calibration_digests`), the platform,
and the seeds (`configuration`); a `.jsonl.gz` file holds them in its first
line, `{"header": ...}`.

- `manifest.yaml`: the follow-up's registration digest and part 1's; per
  part its status (completed, failed, stopped), the reason or error, the
  wall-clock seconds, the code identity, the commit, the platform, the
  seeds, the calibrations' digests, the files, and the SHA-256 of part 1's
  eight files before and after, and the limits found after the part; per
  file its SHA-256, size, and part, for an archived file `archived`
  (the DOI), and for a compressed file `content_sha256` and
  `content_bytes`; under `conversions` each run of `compress`.
- `calibration-ms5.json`: MS5's calibration, in the form of part 1's
  `calibration.json`, with `method: MS5`.
- `identity.json`, `controls-identity-ss.json.gz`,
  `comparison-identity-ss.json.gz`: SS on seeds 1 to 40 recomputed and the
  fields compared with part 1's files (F.9 i).
- `same-data-<label>.json` and `same-data-<label>-fits.jsonl.gz` (archived; label
  exploratory or confirmatory): per fit chi^2 under SS and MS5, the time
  of each, the winning start's rank, the tie flag, the chi^2 levels; per
  session the S1 outcome under SS and MS5 with part 1's calibration and
  under MS5 with its own; per seed the counts of "outside the family"
  over the 15 distinct sets of S1 readings (F.7, diagnostics).
- `controls-<method>-<label>.json.gz`, `comparison-<method>-<label>.json.gz`:
  the runs of F.5, in the form of part 1's files (compressed), with the method, the
  label, and the seeds; `fits-ms5-<label>.jsonl.gz` (archived): every fit
  of the MS5 sessions.
- `primary.json`: the primary test of F.6 on the confirmatory seeds and,
  labelled exploratory, on seeds 1 to 40: n_plus, n_minus, n_0, p, the
  verdict, the effect with its bootstrap interval, the share with its
  exact interval, the counts per seed and per run.
- `secondary.json`: F.8 in its order under SS and MS5, and every T of both
  calibrations side by side. The committed manifest's entry for this part
  has an empty summary; a new run writes one (Issue #672).
- `recording-*`, `<group>-*`, `environments.json`, `divergence-*.json`,
  `divergences.json`: F.9 (ii) and (iii), per processor environment; the
  sessions with every fit, `recording-environment.jsonl.gz` and
  `<group>-environment.jsonl.gz`, are archived.

### Parts 2a and 2b: the recorded track and the transfer exercise

**The recorded track** (registration 12 and its addendum,
`registration-addendum-12.md`) replays the published records R1 (the
pilot's capacitor sweep), R2 (the series RLC export, its ring-down a
derived record), and R3 (the two LED runs, each separately) through the
product: one look on each record's whole development set, no selection,
and no claim about selection. SS, the registered fit, is the primary
method and its unscaled analysis is the outcome of record; MS5 (Issue
#647) is a labelled secondary method with its own calibration. Each method
also has the Birge-ratio secondary ("secondary, conditional on the
family"). The calibration of each method comes first, then the track under
that method, then the report of the four combinations side by side:

```sh
uv run python -m pbc.products.discovery_lab recorded-calibrate --method SS
uv run python -m pbc.products.discovery_lab recorded-calibrate --method MS5
uv run python -m pbc.products.discovery_lab recorded --method SS
uv run python -m pbc.products.discovery_lab recorded --method MS5
uv run python -m pbc.products.discovery_lab recorded-report
```

They write `results/registered-2a/calibration-recorded-ss.json`,
`calibration-recorded-ms5.json`, `recorded-ss.json`, and
`recorded-ms5.json` there, each named with its SHA-256 in the
`manifest.yaml` beside them (the ledgers of every analysis go to
`results/registered-2a/recorded-<method>-ledgers/`, which Git ignores), and
`recorded-report` writes `results/recorded-report.md` with one figure of
the withheld evaluation per record. `--results DIR` writes to a directory
of your own instead, without a manifest. Each record, R3's second run
included, has its own calibration simulated with its own SEs. The candidate receives only
the `raw.csv` rows of the development records and each capture's
frequency, amplitude, sample rate, sample count, and declared series
resistance; the withheld records are read after the freeze. The published
records are read only.

**The transfer exercise** (registration 13) carries the method to a thermal
system in simulation: TH-a the bare aluminium sphere and TH-b the sphere in
its sheath, from `pbc.discovery.thermal_transfer`, unchanged; the
candidates Th1 (first order), Th2 (two real poles), and Th-res (the
circuit's resonant form, Q 0.5 to 10); the one tool `oscillate_air` bounded
to periods of 600 to 3600 s; withheld the periods 120, 240, and 7200 s,
the air step, and (TH-a) the hot start at 600 °C. The fits are SS:

```sh
uv run python -m pbc.products.discovery_lab thermal-calibrate
uv run python -m pbc.products.discovery_lab thermal
uv run python -m pbc.products.discovery_lab thermal-report
```

They write `results/registered-2b/calibration-thermal.json` and
`thermal.json` (40 sessions per scenario with the counts of each outcome
and of each withheld setting's outcome, aggregated and per frozen
candidate; no count is a requirement) with their `manifest.yaml`, and
`thermal-report` writes `results/thermal-report.md` with
`fig-thermal-transfer.svg`. The thermal calibration continues the one
generator of registration 4.2 after part 1's calibrations and the recorded
designs' (which it reads from the published records: their settings and
SEs, never a fit).

Parts 2a and 2b were computed once, in the registered order, on 2026-12-06,
from the committed code `bb14a06`; their files are committed in
`results/registered-2a/` and `results/registered-2b/` with their
manifests. To run the commands yourself without touching them, pass
`--results DIR`. Every outcome is shown as computed; nothing here explains
a difference.

- **Part 2a, the outcome of record** ((i), SS unscaled): R1, R2, R3 run 1,
  and R3 run 2 each end "outside the family", and the frozen best member
  (F4 on R1 and R2, F0 on both R3 runs) fails its withheld evaluation on
  each record.
- **Part 2a, the other registered combinations** (labelled; they never
  change the outcome of record): (ii) SS Birge-scaled ends "inconclusive
  (secondary)" with R = {F2, F4} on R1 and R2, "decided" (F0) on R3 run 1,
  and "inconclusive (secondary)" with R = {F0, F6'} on R3 run 2. (iii) MS5
  unscaled gives the outcomes of (i) on every record; (iv) MS5
  Birge-scaled gives those of (ii). Beside every MS5 result stand MS5's
  limits (item 4 of the addendum to registration 12, in full in
  `recorded-report.md`): MS5 is post hoc and supported on the follow-up's
  confirmatory seeds only, on simulated sessions; under it C3 fails at
  couplings where it passes under SS and neither negative result of part 1
  is reversed; it is less reproducible across processor environments; it
  costs 3.7 to 5.1 times SS's computing time per fit; and its calibration
  differs from SS's with no registered analysis establishing the cause.
  `recorded-report` gives each frozen candidate's withheld evaluation per
  combination.
- **Part 2b** (SS): on TH-a all 40 sessions end "decided" (Th1); the
  withheld oscillations of 120 s and 7200 s and the air step pass in 40 of
  40, the oscillation of 240 s passes in 38 and fails in 2, and the hot
  start at 600 °C fails in 40 of 40. On TH-b all 40 sessions end
  "decided" (Th2) and every withheld setting passes in 40 of 40. Th-res is
  decided, or in an outcome's group, in no session.

### The live blind run of Issue #644

One live, blind run on the Analog Discovery 3, under its own registration
(`registration-644.md`, a byte copy of the text between the markers of the
plan of Issue #644, with the digest `registration.BLIND_644_DIGEST`; it
uses F148's registration and its addenda by reference and changes none of
them). The owner builds one of seven configurations, drawn by lot (a series
RLC with the 1 mH coil and one of four capacitors, 4.7, 10, 15, or 47 nF,
the first two also with 51 ohm in series, or F145's red LED pair), in a
box with three terminals, IN, OUT, and GND, wired the same way for every configuration. The product runs
two of F148's registered scenarios on the box, blind-transfer (C2a's public
part, F1 and F2) and blind-amplitude (C2e's public part, F0 and F6), under
the live envelope as F145's live bench builds it, with the registered
calibration of part 1. Neither the product nor whoever runs or analyses the
session knows the box before both final evaluations are recorded.

```sh
uv run python -m pbc.products.discovery_lab blind-configurations --registration 644
# the owner, at his terminal, with PATH outside any repository; it prints
# only the note's SHA-256, which is posted on the Issue before the session:
uv run python -m pbc.products.discovery_lab blind-lot --registration 644 --note PATH
# the owner or the supervisor, never an implementer, with the box wired:
uv run python -m pbc.products.discovery_lab blind-session --registration 644 --out DIR \
  --note-sha256 HASH --box-connected
# after the outcomes are posted on the Issue:
uv run python -m pbc.products.discovery_lab blind-reveal --registration 644 \
  --session DIR --note PATH
```

Since Issue #699 every blind command needs `--registration 644` (there is no
default, see Issue #699's section below). The command lines quoted in
`registration-644.md` predate that and fail without it. The registered text
is not changed: add `--registration 644` to reproduce the run it registers.

`blind-session` writes each scenario's export (the raw samples, `run.json`
with the execution mode, the ledger, `report.md`) and `session.json`, with
the device named AD3-001; a refusal of the device or the envelope, or any
other error, ends the attempt, which is kept with its reason (and a stop
of W1 that a lost device did not confirm); the command then closes the
device. It checks the hash, the empty output directory, and the
calibration file before it opens the device. `blind-reveal` refuses before both
final evaluations are recorded and for a note whose SHA-256 is not the
posted one; it writes `reveal.json` with the comparison of the
registration's B.8. One blind run is a demonstration, not an error rate,
and the recorded track makes "outside the family" in both scenarios the
expected outcome, which names no type.

### The second live blind run, series RLC boxes only (Issue #699)

A second, separate experiment, conceived on 2026-12-08 after the outcome
of the first run was known (Issue #644 drew LED-1; both scenarios ended
"outside the family"; no type named, a result that stands). Its own
registration, `registration-699.md` (a byte copy of the text between the
markers of the plan of Issue #699, digest `registration.BLIND_699_DIGEST`),
uses the registration of Issue #644 by reference (the box, the wiring, the
envelope and current bounds, the scenarios, the split, the freeze, B.8)
and changes none of it. The lot draws one of RLC-1 to RLC-6, 1/6 each; the
LED pair is not in it. What is judged was fixed before the lot: whether
blind-transfer accepts F2, and then whether the fitted f0 lies within 0.80
to 1.20 times the drawn configuration's nominal f0 and Q within 0.25 to
1.10 times its Q_nom (the coil's resistance is not in Q_nom). The result
is "agrees", "values not in agreement", "wrong" (F1 or "not
distinguishable"), or "no decision" ("outside the family" or
"inconclusive"); blind-amplitude runs as registered and is reported,
judged by B.8 (b) of Issue #644. The windows are wider than half the gap
between neighbouring nominal f0, so agreement is consistency with the
drawn parts, not identification of the configuration.

```sh
uv run python -m pbc.products.discovery_lab blind-configurations --registration 699
uv run python -m pbc.products.discovery_lab blind-lot --registration 699 --note PATH
uv run python -m pbc.products.discovery_lab blind-session --registration 699 \
  --out DIR --note-sha256 HASH --box-connected
uv run python -m pbc.products.discovery_lab blind-reveal --registration 699 \
  --session DIR --note PATH
```

Every blind command takes the registration it runs under, with no default,
so that no lot is drawn under a registration nobody chose. A note of either
registration is refused under the other, and `blind-reveal --registration
699` refuses a session not run under Issue #699's registration. Its
`reveal.json` holds the note, the judgement, B.8 of Issue #644 as a whole,
each frozen candidate's withheld evaluation per scenario (`withheld`, F2*'s
included), and every frozen F2 beside the nominal values. As for the first run,
"outside the family" at the transfer port is a likely outcome (B.10 of
Issue #644).

### The outcomes and the data of both runs

Run 1 (Issue #644, box LED-1) ended with "no type named", run 2 (Issue
#699, box RLC-5) with "no decision"; every scenario ended "outside the
family". The report is `blind-runs-report.md`; the session folders with
the sealed notes are the dataset `ad3-blind-discovery-2026-12`
(`docs/datasets/ad3-blind-discovery-2026-12.md`).

## Limits

- Every scenario of part 1 is **simulated**: a simulated experiment on a
  deterministic model, not a measurement. Live support exists only for the
  series RLC (F2) and the LED pair (F6), as F140 and F145 measured them;
  every other member is simulation-only.
- The simulated benches run under the live envelope `live_envelope(100
  ohm)`, unchanged. For a sine into a passive network the current is at
  most the amplitude over R_s; for the square wave's steady state each
  bench reports the largest current it computed, and nothing is claimed
  for hardware.
- The split and the truth of a simulated scenario are in this repository:
  withheld from the candidate's tool, not secret from a reader of the
  source.
- The fits start from the registered start grid; where a fit misses its
  global minimum, the outcome is reported as computed (the plan,
  "Discoveries").
- The recorded track (part 2a) is a replay of published data with a split
  fixed after the outcomes of SA9 and RR8 were published: not a blind test.
  Its outcome of record is the SS primary as computed, whatever it is,
  "outside the family" included; the Birge-ratio secondary is conditional
  on the family and never changes it, and an MS5 result never does either.
  R2's withheld ring-down is a derived record (f0 and Q from
  `measurements.csv`), not recomputed from raw. The probe's capacitance is
  absorbed in the identified C and f0. Before the registered look, while
  the files' formats were read to write the code, a few published values
  were displayed (two rows of R2's `measurements.csv`, the G1 column of
  both R3 runs, about 30 raw sample rows of the pilot); nothing was
  computed from them, and the report states it as a limitation.
- **Numerical instability of practically unidentifiable fits and
  candidates** is a known limitation that stays (removing it would change
  the registered method and is outside the scope of 1.0). Where a fit is
  near-degenerate or a direction of it is practically unidentified, rounding
  differences of about 1e-9 between processors can move a refinement to
  another local minimum or set a withheld score, so a session-level result
  (an outcome, the number of readings, a withheld category) can differ
  between platforms; the registered results and the identity of F.9 (i)
  hold on the recording platform (macOS arm64), and the registered
  conclusions hold on every platform measured (the platform analysis of
  Issue #642; the addendum to registration 14). Issue #702 established which
  small-case sessions differ between runner groups. For the blind
  runs this means: the withheld category of a frozen candidate that is not
  identifiable can differ between platforms through numerical instability,
  as for candidate F6 in the simulated pilot of Issue #699 ("failed" on
  macOS arm64, "partly not evaluable" on the Linux CI runners), with no
  change of the registered method. The follow-up's small-case test
  therefore compares the identity part with sessions computed on the
  running machine, exactly on the five fields; the link of the Linux
  deviations with specific processor types is strongly supported by the
  archived platform analysis, not directly proven.
- The transfer exercise (part 2b) is the exact thermal-electrical RC
  analogy in simulation: it supports no claim about other mathematical
  structures, real thermal data, or physical understanding beyond the
  analogy. Thermal hardware is out of scope.

## Limitations of the registered results of part 1

Found after the results were seen (Issue #642, the platform and score
report and the owner's decisions of 2026-11-30); the results files and
their checksums are unchanged, and `results/registered/manifest.yaml`
records the same three points.

The platform and score report, its scripts, and the outputs per platform
are archived as a supplementary post-hoc analysis (version v1.1, published
2026-12-01): <https://doi.org/10.5281/zenodo.24711287>. It is no registered
result and replaces none.

1. **Reproducibility of the F4 sessions.** The sessions of the runs whose
   registered candidates include F4 (C3, C7a, comparison (b)) are
   reproducible bit for bit only on the recording environment (macOS
   arm64, Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1, Accelerate). On Linux
   x86 (OpenBLAS 0.3.34), with the same calibration and seeds, 1,776 of
   1,880 sessions are identical; all 104 others lie in those runs (25 with
   another terminal outcome, 35 with the same outcome and another number of
   readings or tie group, 44 with only the withheld evaluation different),
   and runners with different processors also differ among themselves.
   Every other run is identical on every platform examined. The registered
   conclusions hold on every platform examined: C3 fails at k = 0.0064,
   every other control passes, C5 covers 190 or 189 of 200, and the
   hypothesis is not supported (p = 0.97 here, 0.93 and 0.94 on Linux).
   The registered CI subset reports the deviations of those runs instead
   of failing (the addendum to registration 14,
   `registration-addendum-14.md`, with its own digest); restoring a strict
   check is a research goal of Issue #647. That follow-up has its own
   registration (`registration-647.md`, with its own digest, frozen on
   2026-12-03 before anything of it was computed; post hoc), which tests a
   multi-start fit MS5 (the five best points of the registered start grid,
   each refined, the smallest chi^2 winning) against the registered fit
   SS. The code holds MS5 as a named variant (`method="MS5"`); SS stays
   the default of every route, and part 1's results are unchanged. The
   follow-up is computed and reported in `followup-647-report.md`, beside
   part 1's results and never in their place. For the recorded track of
   part 2a, the addendum to registration 12
   (`registration-addendum-12.md`, with its own digest, written after the
   follow-up and before part 2a) keeps SS as the primary method and adds
   MS5 as a labelled secondary method with its own calibration; the
   Birge-ratio secondary is computed under both methods and the four
   combinations are shown apart.
2. **The withheld score as computed deviates from registration 8.2 at weak
   directions.** In 2,976 of the 18,416 scores (16 %, all of candidate F4,
   in 372 sessions) a direction of the fit is practically unidentified
   (relative singular value of the fit's Jacobian 1e-7 to 1e-13; in 283 of
   the 372 fits a parameter sits at its bound, the second resonance at
   200 kHz). There the solve drops that direction, so 265 sessions record
   "withheld failed" where the registered formula computed exactly passes,
   all at 200 kHz, none the other way. No terminal outcome, no control's
   pass or fail, and not the hypothesis depend on the score; the reported
   withheld pass rates do. The table below is a **supplementary analysis,
   computed after the results were seen** (exact rational arithmetic from
   the same inputs); the registered numbers stay those of the results
   files. In 687 scores the prediction's SD exceeds ten times the
   measurement's SE, and there neither number is informative. Over the
   1,680 sessions with a frozen candidate, 1,177 pass as computed and
   1,442 by the exact formula; the other 23 runs are unchanged and have no
   weak-direction score.
3. **"The same number"**: the earlier statement that the Woodbury form of
   the score equals the registered formula holds only for the 15,440
   regular scores (to 2.9e-7), not at the weak directions of point 2.

| Run | Sessions | Withheld passed, registered (as computed) | Withheld passed, registered formula computed exactly | Sessions with a weak-direction score |
|---|---|---|---|---|
| C3 k=0.001 | 40 | 17 | 35 | 34 |
| C3 k=0.00136233 | 40 | 8 | 35 | 36 |
| C3 k=0.00185596 | 40 | 8 | 37 | 36 |
| C3 k=0.00252843 | 40 | 14 | 36 | 34 |
| C3 k=0.00344457 | 40 | 14 | 38 | 34 |
| C3 k=0.00469266 | 40 | 33 | 40 | 15 |
| C3 k=0.00639297 | 40 | 39 | 40 | 5 |
| C3 k=0.00870936 | 40 | 40 | 40 | 3 |
| C3 k=0.0118651 | 40 | 40 | 40 | 1 |
| C3 k=0.022021 | 40 | 39 | 39 | 1 |
| C7a | 40 | 17 | 34 | 36 |
| (b) 0.5 T S1 | 40 | 5 | 40 | 38 |
| (b) 0.5 T S2 | 40 | 14 | 35 | 24 |
| (b) 0.5 T S3 | 40 | 20 | 40 | 24 |
| (b) 1.5 T S1 | 40 | 27 | 40 | 13 |
| (b) 1.5 T S2 | 40 | 20 | 37 | 17 |
| (b) 1.5 T S3 | 40 | 38 | 40 | 6 |
| (b) 4 T S2 | 40 | 25 | 37 | 13 |
| (b) 4 T S3 | 40 | 40 | 40 | 2 |
