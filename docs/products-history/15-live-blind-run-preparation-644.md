# Products history: The System Discovery Lab: the preparation of the live blind run (Issue #644, 2026-12-07)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1909 to 1935.
## The System Discovery Lab: the preparation of the live blind run (Issue #644, 2026-12-07)

Issue #644 runs the System Discovery Lab once, live and blind, on the
Analog Discovery 3. Part 1 prepares it: the plan
(`.agents/plans/644-live-blind-discovery.md`) with its registration, the
byte copy `products/discovery-lab/registration-644.md`, and
`pbc.products.discovery_lab.blind`. No port of F148's registration has a
live member for both circuit types the owner allowed (F2 is a member at the
transfer port only, F6 at the amplitude port only), so every configuration
is built in one three-terminal box with the same wiring outside it, and two
registered scenarios run on every box: blind-transfer (C2a's public part)
and blind-amplitude (C2e's public part), whose designs and candidate pairs
the registered calibration of part 1 already holds. The envelope is the
live envelope as F145's live bench builds it, with the interlock
`box-connected`; every configuration's current bound is the amplitude over
R_s at its lower tolerance (10.10 mA and 20.20 mA, below 30 mA). The lot
and the sealed note are a command the owner runs outside the repository;
it prints only the note's SHA-256. The session runs on a driver the caller
opened: the command line imports the live adapter lazily, as F145's does.
`session.run_session` gained three optional parameters (the bench factory,
the quality gate's rails, the run record's assumptions) and
`space.DevelopmentBench` one (the rails); their defaults leave every
registered route unchanged. No envelope, limit, protocol, rule, threshold,
or registration of F148, F140, F145, or F155 changes. The run itself, the
reveal, the dataset under ADR 007, and the report are the Issue's later
parts.

