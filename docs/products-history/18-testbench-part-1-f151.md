# Products history: The Scientific Agent Testbench, part 1 (F151, Issue #667, 2026-12-05)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 2003 to 2085.
## The Scientific Agent Testbench, part 1: the product with placeholders (F151, Issue #667, 2026-12-05)

Part 1 of F151 delivers the product, its fixtures, and its tests, under the
plan `.agents/plans/667-testbench.md` and the owner's decisions Q1 to Q8 of
2026-12-04. The live evaluation (recorded by the supervisor, after this part
merged), the capstone page AE7 with the remaining learner documents and the
starter (part 2, the section after this one), and the starter's pin follow. The package is
`pbc.products.testbench`; the learner's material is
`products/testbench/README.md`.

**The task set.** T1 to T8 are existing families with an adapter each
(`tasks.py`): AE2's questions without and with the pictures, the
benchmark's projectile and black-box central force and AE2's drawn world in
the condition `none`, AE5's three variants of D2's spring, and F145's
frequency response and LED pair on the simulator through the agent route's
tools (`agent_campaign`, unchanged). No family is new and no module of
`pbc.discovery`, `pbc.evidence`, `pbc.agents`, or the physics lab changed.

**The candidate** (`candidate.py`, decision Q1) is the physics lab's agent
route as a configuration (`products/testbench/examples/candidate.toml`).
What is evaluated is the full agent configuration, not the model alone: its
digest covers the configuration, its interface on every task (prompts,
tools, pictures, step limit), and the code of the client and the harness,
read as files. The scripted placeholder (`ScriptedClient`) wrote the 36
committed traces; each says it is not a model, and every report says that
no model has been evaluated.

**The evaluator** (`evaluate.py`) replays every trace through the ADR 004
harness and recomputes every score with the family's scorer (a recomputed
tool result reproduces the recorded one within `REPLAY_TOLERANCE`, 1e-9, or
the physics lab's 1e-6 for T7 and T8: the last digits of a computed reading
differ between macOS arm64 and Linux x86-64); the
candidate's final message is a `CandidateReport`, labelled unverified,
never a score (a test plants a run that claims a perfect score). Each task
has a ledger of `pbc.evidence`: the run record (whose configuration digest
holds the sealed split) before the first attempt, the development repeats,
the freeze by the candidate's digest, and one final evaluation on the
sealed instance (`products/testbench/examples/sealed-split.toml`, new
draws of the same families; the questions are sealed in procedure only).
The failure classes are a closed list; tokens and EUR come only from the
recorder's metering, "not recorded" otherwise. The lessons' earlier
recorded runs are read in place and reported apart (`earlier.py`, decision
Q6; the directories declared in
`src/pbc/products/testbench/digest-inputs.toml`).

**The baselines** (decision Q3): a fixed rule (a floor) and exact uniform
guessing on the questions; the grid and random selection with least
squares on the discovery tasks; on the lab tasks the scripted route and an
additional reference run of it at another noise seed, never called a
random baseline, with the adaptive policy beside them.

**The report** (`report.py`): the per-task table first, with the candidate's
median and range, the pass rate with its exact interval, both comparisons,
the cost, the failures, and the modes; the sealed final table; four figures
(per task, cost against correctness, sample efficiency, failures); the
conditions of T1 and T2 with every remaining difference (decision Q4). No
line, row, or figure combines the scores of different tasks; a structural
check fails a report without its per-task table, with an empty comparison,
interval, cost, or failure cell, or with a combined score.

**Regression detection** (`regression.py`, criterion 3): two versions of a
candidate under the same evaluator and protocol versions, compared per task
on the development split (a pass that became a failure, a new failure
class, a score change beyond k = 2 times the combined spread of the
repeats). The test finds version 2's deliberate defect on T6 and on no other
task, refuses a comparison across evaluator or protocol versions, and finds
no regression between two runs of version 1 at other noise seeds.

**The live recording** (`record.py`, `__main__.py record`): for the owner or
the supervisor only; the provider is imported lazily in the command line.
`MeteredClient` meters at the recorder's prices; the development runs stop
at the ceiling less the reserve for the sealed runs; the freeze is recorded
when it is made, by the command `freeze` between the development and the
sealed runs, in the metering file (the candidate's identity and the sha256
of every development trace), refused once a sealed trace exists; a sealed
run is recorded only after it, for the frozen digest kept there, while the
candidate and the development traces are unchanged, and its metering and
spend-ledger entries carry that digest; the evaluator checks the same
binding and marks a final that is not bound `invalid` with the reason; no
trace is overwritten; a provider's error ends and saves the run with its
class. The tests exercise it with a client that is not a
model.

