# Products history: The System Discovery Lab, part 1: the product on the simulator (F148, Issue #642, 2026-11-30)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1570 to 1690.
## The System Discovery Lab, part 1: the product on the simulator (F148, Issue #642, 2026-11-30)

Part 1 of F148 delivers the product on the simulator; the recorded track
(part 2a), the thermal transfer exercise (part 2b), the capstone page MD10
with the learner material's remaining documents and the starter (part 3),
and the starter's pin (part 4) follow. The package is
`pbc.products.discovery_lab`; the learner's material is
`products/discovery-lab/README.md`. The plan
(`.agents/plans/642-system-discovery-lab.md`) holds the registration,
frozen on `main` before any result by its digest; the product's copy,
`products/discovery-lab/registration.md`, is held to it byte for byte by a
test.

**One source of truth.** `registration.py` holds every registered constant
and scenario as data; `rule.py` is the only implementation of acceptance,
the thresholds (analytic and calibrated), the decision after every look,
Delta_struct and D(n), the adaptive strategy's next setting, the withheld
score d^2, and the comparison's cost and sign test. Every route (the
simulated sessions under S1, S2, and S3, the controls, the comparison, the
calibration's thresholds, the placeholder's replay) calls it.

**The family and the benches.** The networks are closed-form rational
transfer functions in `pbc.electromagnetism.networks`, each checked against
a nodal analysis of its circuit; the square wave's periodic steady state is
computed exactly from a state-space form. `pbc.instruments.simulated`
gains `SimulatedNetworkBench` (sine and square wave, one probe node, noise
from a seeded generator, the largest current through R_s in its identity),
which passes the conformance suite as it is; the LED pair runs on F145's
`SimulatedLEDBench` unchanged. Every simulated scenario runs under
`live_envelope(100 ohm)`, unchanged, with the square wave permitted as
F145's `lab_envelope` permits it; no interlock is needed on a simulated
bench, and no limit, protocol, or tolerance changed.

**The split (criterion 2).** The candidate's one tool, `measure_response`,
is bounded to the development space and has no waveform argument; the
development bench refuses a withheld setting before the instrument; the
frozen candidates enter the ledger of `pbc.evidence` before the evaluator's
bench exists, and the evaluator measures each withheld setting once and
scores every frozen candidate. The trace reports for every withheld setting
whether an accepted call had it. The isolation statement says what is
withheld and what is not secret.

**The registered procedures and their results.** `calibrate`, `controls`,
and `compare` (the command line `python -m pbc.products.discovery_lab`)
compute the calibration of registration 4.2, U1 and the controls of
registration 10, and the comparison of registration 11, in that order, and
write `products/discovery-lab/results/`, the reader's directory, never
committed; each run's ledger records the calibration file's digest. The
registered results as computed are committed byte-identical in
`products/discovery-lab/results/registered/` with
`products/discovery-lab/results/registered/manifest.yaml` (the registration
digest, the code identity, the provenance, and the SHA-256 of every file;
ADR 022 decision 8 as amended on 2026-11-30, I6), and `discover`,
`placeholder`, and `replay` read the registered calibration there by
default. The CI subset of registration 14 is recomputed by
`tests/unit/test_discovery_lab_results.py` against those files: strictly
for the runs whose registered candidates do not include F4, while the runs
whose registered candidates include F4 (every C3 coupling, C7a, and
comparison (b)) are recomputed with each deviation reported as a warning
instead of a failure, under the temporary addendum to registration 14
(`products/discovery-lab/registration-addendum-14.md`, with its own digest;
the owner's decision of 2026-11-30) until Issue #647 restores a strict
check. Those runs are reproducible bit for bit only on the recording
environment, and the withheld pass rates as computed deviate from
registration 8.2 at weakly identified directions of F4's fit; the
product's `README.md` states both under "Limitations of the registered
results of part 1", and `manifest.yaml` records them. The analysis behind
both is archived as a supplementary post-hoc analysis, no registered result
(<https://doi.org/10.5281/zenodo.24711287>, version v1.1). The counts are regression
and scenario-acceptance criteria for the registered scenarios, not
estimates of a general error rate; a failed control or hypothesis is kept
and shown.

**The addendum to registration 5** (`products/discovery-lab/registration-addendum-5.md`,
with its own digest; the owner's decision of 2026-11-30, written before
part 2a) settles a case the frozen rule 5.4 left to a tie group of one:
when R holds one accepted candidate and rule 5.3 is not met, the session
measures on and ends "inconclusive within the budget" (in the recorded
track at once). The four outcomes stay; the case arises at no look of
part 1, so no session and no result of part 1 changes.

**The addendum to registration 8.2** (`products/discovery-lab/registration-addendum-8-2.md`,
with its own digest; Issue #648, the owner's decisions of 2026-11-30,
2026-12-01, and 2026-12-02, written after part 1's results were seen and
before part 2a) amends the withheld score from part 2a on. A withheld
setting is "not evaluable" when its measurement is unavailable (missing or
rejected; never skipped, nothing imputed), when the frozen fit's Jacobian is not converged against its two
finite-difference references, or when the prediction's width along the
fit's unresolved directions, at the resolution floor, exceeds a bound
derived per setting from a discrepancy of 10 measurement SEs and power
0.8; d^2 is computed without truncation and is "not computable", with its
reason, where that computation is unreliable. Two flags, *low power* and
*unresolved parameter direction*, are reported and not counted. Sessions
are counted failure first: passed, failed, partly or wholly not evaluable,
with the unavailable measurements reported apart and the denominator, m,
and the limits unchanged. Part 1's registered
results keep the registered score and are not recomputed (the code
evaluates by the addendum only when a session is run with
`evaluability=True`). The analysis behind the addendum is archived as a
supplementary post-hoc analysis, no registered result
(<https://doi.org/10.5281/zenodo.24753516>, version v1).

**The agent route** is the replay of a scripted placeholder only (a policy
equal to S1 through the same tool), committed at
`products/discovery-lab/fixtures/placeholder-u1-seed-1.json` and labelled so;
no model's selection is compared with anything, and part 1 has no
recording machinery (choice D).

**What part 1 does not claim.** Every scenario is simulated; live support
is claimed only for the series RLC and the LED pair, as F140 and F145
measured them, and part 1 uses neither bench. The fits start from the
registered start grid and are refined by least squares; where a fit misses
its global minimum (the coupled resonators' antiresonance between the
grid's values), the registered outcome is the one computed, and the plan's
"Discoveries" names where it happened. Two registered results failed and are
shown as computed: the control C3 at one coupling of its upper band
(k = 0.0064, 32 of 40 decided where 38 are registered), and the one
registered hypothesis of the comparison (that the adaptive strategy reaches
the correct outcome at a lower cost than the fixed one on the coupled pair
at 1.5 T; not supported).

