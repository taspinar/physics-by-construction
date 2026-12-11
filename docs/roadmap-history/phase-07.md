# Roadmap history: Phase 7 — The risk-proportionate workflow (change cycle `risk-proportionate-workflow`)
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 8995 to 9421.
## Phase 7 — The risk-proportionate workflow (change cycle `risk-proportionate-workflow`)

Both features of this phase come from
`docs/changes/risk-proportionate-workflow.md` (2026-10-18; version 2 of
the workflow proposal with the owner's refinements R1 to R4) and the
requirements re-approved with it on 2026-10-19 (decision 39), with ADR
020 as their decision record. They change the development workflow and no
page of the site. What they inherit without repeating it: the invariants
of `docs/architecture.md`, the guarantees ADR 020 decision 9 keeps
unchanged, the three local tiers of ADR 017 decision 7, and the rule that
a feature that changes CI, a protected script, the merge gate, or the
instructions of a write-capable agent is High and needs the owner's
explicit approval of its diff before the merge.

Rules of this phase:

- **Strictly one after the other, never concurrent.** F131 starts only
  after F130 is merged and two features have run under it with their
  effect observed (owner's answer, 2026-10-19). Two changes to the
  workflow scripts (`scripts/lib/*`, `finish-feature.sh`,
  `review-feature.sh`, `triage-review.sh`, `apply-triage.sh`,
  `publish-feature.sh`, `verify.sh`) are never in flight together; a
  workflow fix outside these features waits for the one in flight.
- **Nothing before the approval.** Neither feature starts before this
  planning and ADR 020 are approved; the owner's actions of ADR 020
  decision 3 (the second identity, the ruleset, `CODEOWNERS`, the test
  pull request) are the owner's, performed when the owner chooses, and no
  agent performs or simulates them.
- **Features in progress finish under the contracts they started with**
  (`AGENTS.md`, ADR 003, 005, 012, 014, 015, and 017 as they stand on the
  day they started). The rules of F130 apply to features started after
  F130 is merged; the rules of F131 to features started after F131 is
  merged. **One stated exception, the merge approval gate** (ADR 020,
  Status): the protected list of `.agents/policies/guardrails.conf` that
  F130 widens is read by `scripts/check-guardrails.sh` from the base
  branch as it is at the check, and the code-owner rule of ADR 020
  decision 3 is enforced by GitHub at the merge, so both apply to every
  pull request finished or published after F130's merge, whatever day
  the feature started. A feature in flight that touches a path the wider
  list adds (`docs/architecture.md`, `scripts/build-site.sh`,
  `.agents/skills/`, among the others F130's in-scope item names) is
  reported as protected, is published without an agent merge, and needs
  the owner's approval of its diff; nothing else changes for it (no
  verification tier, no review, no evidence). No feature is
  grandfathered by reading the list at its merge base. On 2026-10-19 the
  owner accepted, by approving the round 4 revision of this planning's
  review (11:42 UTC), that the merge approval gate is the one exception
  to the rule of requirements decision 39 that a feature in progress
  finishes under the contracts it started with, for the reason stated
  here; the requirements are not edited for it (ADR 020, Status).
- **Each feature is Level 3** under ADR 020 decision 1 (the gate scripts,
  the prompts, the policies, the schemas, `AGENTS.md`), with a full
  review in every round, a complete verification of its final tree, a
  full review made after it, the full CI, and the owner's approval of the
  diff before the merge under the present practice (the owner's explicit
  word in the conversation, naming the head) until mechanism A exists.
- **No new mandatory agent and no new mandatory reporting gate.** The
  evaluation (ADR 020 decision 10) is derived afterwards from existing
  artifacts and the time log; a defect found after the merge in a Level 1
  or 2 change that the full process could have caught gets an Issue with
  the label `process-miss`, and a miss in an escalation-trigger category
  stops the pilot and restores full strictness at that level until the
  owner decides.
- **Template-synced files** are changed in the smallest way or through
  the configuration the template offers, and every change is recorded for
  the next template sync (`docs/development.md`, "Taking over template
  changes").

### F130 — Risk-proportionate workflow, part 1: the evidence lifecycle, the risk level, the merge-gate verification, intermediate Level 3 verification, the budget policy, and the time log

**Source.** Change request section 4, Deliverable 1 (items 1 to 7), with
sections 3.1, 3.2, 3.4, 3.5, 3.6, and 3.7; requirements decision 39 and
its "Authentication and authorization" section (mechanism A); ADR 020
decisions 1, 2, 3, 5, 6, 7, and 8.

**Problem.** A feature whose only outstanding evidence waits for CI, the
owner, or a post-merge measurement needs an owner exception to be
committed and published (five in three days); no script reads a risk
level, so every change pays the same verification and the same owner
attention; a Level 3 feature runs a complete local verification of about
68 minutes after every fix; and the owner's approval rests on an
agreement that an agent working with the owner's login could break
(`docs/development.md`, "Your approval is your own merge").

**Goal.** Deliver ADR 020 decisions 1, 2, 3, 5, 6, and 7 in the scripts,
the schemas, the prompts, the policies, and the guides, each with the
tests the acceptance criteria name, without changing what a verification
executes, what CI runs, or what a review is.

**User-visible outcome.** None on the site. A feature with pending
later-gate criteria is committed and published as a matter of course and
its Issue stays open until the evidence exists; every feature carries a
risk level the scripts derive and refuse to lower; a Level 3 feature gets
quick feedback from partial runs and one complete verification and one
full review of its final tree; the merge-gate verification refuses every
forgeable form of approval; `verify.sh` leaves a time log the evaluation
reads.

**In scope.**

- **The evidence lifecycle** (ADR 020 decision 2): the gate per criterion
  and the `pending` status in the completion record
  (`scripts/lib/completion.sh`, its documentation, the implementer's
  prompt), with `complete` meaning every criterion met; the three
  readiness points derived from the record; `finish-feature.sh` and
  `publish-feature.sh` accepting a record whose only unmet criteria are
  pending for later gates, without `--partial`, `--no-review`, or an
  owner exception, the pull request not closing the Issue while a
  criterion is pending, and the commit message and the pull request
  naming the pending criteria and their gates; the reviewer's guidance
  that a criterion whose evidence belongs to a later gate is not a
  finding and that an open major finding is never a pending criterion.
- **The risk level** (ADR 020 decision 1): derived by the scripts from
  the paths (the minimum), the mechanically detectable escalation
  triggers on the diff against the base branch (a widened tolerance or
  budget, a new skip or expected failure, a removed assertion or test, a
  changed marker such as `same_machine`, a changed dependency file), and
  the level the agent records and the reviewer assesses, raise-only;
  recorded in the completion record, the review, the commit message, and
  the pull request; the approval request's own path
  (`.agents/approvals/`) left out of the path minimum; a recorded level
  below the path minimum refused, and below a trigger reading refused
  unless the committed approval request names the lowering; a lowering
  accepted only as a request in the approval request of the feature,
  never applied by a script as an approval, and only of a trigger
  reading or an assessed level, never of the path minimum; the change
  kept at its required level by finish, review, triage, and verification
  until the owner's explicit word names the level requested, the scripts
  then recording the required level, the requested level, and the head,
  and a lowering the identity has not approved for the head redone at
  the required level before the merge (ADR 020 decision 1); the
  "changed scientific claim" trigger read as a change to or a removal of
  a published claim, so that a new lesson's claims leave it at Level 2;
  the reviewer's
  prompt assessing the triggers the scripts cannot detect with the impact
  classification it already fills, with no new agent and no new report.
- **The merge-gate verification** (ADR 020 decision 3): the committed
  approval request `.agents/approvals/<issue>.md` that a Level 3 change by
  trigger or assessment and every lowering request writes (for a
  lowering: the required level, the level requested, the reason, and the
  owner's word that let the agent proceed), and that
  `finish-feature.sh` requires for them; the scripts recording what is
  required and the head or tree it applies to, in the commit message, the
  review, and the pull request, with no repeated network request; the
  refusal, with a test, of every forgeable form (an agent-written
  assertion, a comment or review by the agent's own login, a file, a flag,
  a statement in chat); the merge step of `run-feature.sh` and the guides
  applying GitHub's decision only (the identity's approving review of the
  exact head) once mechanism A exists, and the present practice until
  then; the owner's actions documented in `docs/repository-setup.md` and
  `docs/development.md` as the owner's (the `CODEOWNERS` entries for the
  Level 3 paths of ADR 020 decision 1, `.agents/approvals/` and
  `.github/CODEOWNERS` itself among them; the option of an agent token
  without administration rights), with the test pull request recorded on
  this Issue when the owner performs it.
- **The protected list of `guardrails.conf`** (ADR 020 decision 1): the
  protected paths of `.agents/policies/guardrails.conf` brought in line
  with the Level 3 paths ADR 020 decision 1 names (the planning documents
  `docs/PROJECT_REQUIREMENTS.md`, `docs/roadmap.md`, and
  `docs/architecture.md`, which moves from sensitive to protected;
  `AGENTS.md`, `.agents/agents.conf`, and `scripts/verify.conf`; the
  digest, the selection, `scripts/fetch-base.sh`, `scripts/collect-base.sh`,
  and the provenance module; `scripts/build-site.sh`; `.agents/skills/`;
  `.agents/approvals/`; and `.github/CODEOWNERS`), so that the gate's
  own list and the requirements' phrase "the protected paths of
  `guardrails.conf`" name the same paths; the dependency files stay
  sensitive (dependency selection is an escalation trigger, not a path).
  The file's header says the owner decides the list, so this is a Level 3
  change with the owner's approval of the diff, and
  `scripts/check-guardrails.sh` keeps reading the file from the base
  branch (the F58 and F61 tests pass). Because it reads the list from the
  base branch, the wider list knowingly applies to every pull request
  finished or published after F130's merge, including features started
  before it (the stated exception to the rule of this phase that a
  feature in progress finishes under its starting contracts; ADR 020,
  Status): such a feature is reported as protected when it touches a
  path the list adds, is published without an agent merge, and needs
  the owner's approval of its diff, and nothing else changes for it.
  F130 says so in the guides where the merge approval gate is described
  and does not grandfather a feature by reading the list at its merge
  base. On 2026-10-19 the owner accepted, by approving the round 4
  revision of this planning's review (11:42 UTC), that the merge
  approval gate is the one exception to the rule of requirements
  decision 39 that a feature in progress finishes under the contracts it
  started with; the requirements are not edited for it (ADR 020,
  Status).
- **Intermediate Level 3 verification** (ADR 020 decision 5): the
  intermediate fix rounds of a Level 3 change may run
  `./scripts/verify.sh --only <group>` for the groups the changed paths
  touch plus the unit tests of the changed modules, recorded as feedback
  and never as evidence; `finish-feature.sh` and `review-feature.sh`
  requiring, for Level 3, a complete verification of the final tree and
  the latest review made on that verified tree, with a review made with
  `--unverified` never counting as the final one; the targeted tier still
  refused when the check identity differs.
- **The budget policy** (ADR 020 decision 6) written in the one place the
  checks read their lesson budgets, the header of
  `scripts/lesson-budgets.conf` (an exception needs a reason and the
  owner's approval; a lesson over its budget still fails), and the
  wall-clock policy (a measurement for the owner at the re-assessment
  points, never a mandate) in `docs/development.md` and
  `docs/release-readiness.md` where the measurements are recorded.
- **The time log** (ADR 020 decision 7): `./scripts/verify.sh` appends
  one line per run (timestamp, tier, tree, duration, result) to a
  per-machine log outside the worktrees, documented, never committed, and
  read by no gate (a test that no script reads it).
- **The base re-fetch rule** (ADR 020 decision 7): `scripts/fetch-base.sh`
  does not fetch again when the latest accepted run on `main` is the one
  recorded, with the provenance rule of ADR 014 decision 2 unchanged (a
  test that recency never decides).
- **The policy and the definition of done**: `.agents/policies/autonomy.md`
  and the Definition of Done of `AGENTS.md` refer to ADR 020 and define
  the three levels and the evidence states, in the smallest change; the
  implementer's, reviewer's, and planner's prompts and `docs/workflow.md`
  and `docs/development.md` describe the behaviour; the template-synced
  changes recorded for the next sync.
- **The evaluation's first measurement**: after two features have run
  under this feature, the six measurements of ADR 020 decision 10 derived
  from the existing artifacts and recorded on this Issue (no new report),
  which is what F131 waits for.

**Out of scope.** The review chain, stable finding identifiers, the
fingerprint of the completion record and the handoff, and mechanical
triage (F131); any change to what a verification executes, to
`scripts/verify.conf`'s checks, to CI, to the digest, the selection, the
base provenance, the check identity, the build, or the deployment; the
owner's actions of mechanism A (the identity, the ruleset, `CODEOWNERS`,
the test pull request), which no agent performs; mechanism B; any work on
ADR 017, F113, or F121; a changed-lines threshold or an impact graph; a
new agent, report, or gate; optimisation of the full run.

**Dependencies.** This planning and ADR 020 approved; F119 (the three
tiers and the targeted run); F61 (the base and the selection, delivered);
F122 (the skills configuration check, which the gate scripts leave as it
is). The owner's actions of mechanism A are not a dependency of the
feature's start: the scripts are built and tested against the recorded
ruleset and the forged assertion, and relied on for the merge gate from
the day the owner's setup exists.

**Visual deliverables and skills.** None (a workflow change with no page,
diagram, figure, or animation). Skills: none (no visual deliverable).

**Acceptance criteria.**

1. The criterion gates and `pending` exist in the completion record, and
   a record whose only unmet criteria are pending for later gates is
   committed by `finish-feature.sh` and published by `publish-feature.sh`
   without `--partial`, `--no-review`, or an owner exception and without
   closing the Issue (a test per script).
2. `complete` means every criterion met; a test shows that a record with
   a pending criterion is not complete and that `pending` is refused for
   the `implementation` gate.
3. The risk level is the highest of the paths' minimum, the mechanical
   triggers on the diff, and the recorded assessment; the approval
   request's own path does not count in the path minimum; a recorded
   level below the path minimum is refused, and below a trigger reading
   is refused unless the committed approval request names the lowering;
   a lowering is accepted only as a request that needs the owner's
   authorization verified at the merge gate, may lower a trigger reading
   or an assessed level and never the path minimum, and the scripts
   record the required level, the requested level, and the head (tests
   per reading, per mechanical trigger, for a change whose only Level 3
   path is its own approval request, for a lowering of the path minimum
   that is refused, and for a lowering of a trigger reading that is
   recorded with both levels and the head).
4. No script accepts an agent-written assertion, a comment or review by
   the agent's own login, a file, a flag, or a statement in chat as the
   owner's approval (a test per form).
5. The merge-gate verification of mechanism A works in a test with a
   forged assertion that it refuses, and with a lowering request whose
   head has no approving review by the identity, which it refuses to
   merge; a Level 3 change by trigger or
   assessment and a lowering request cannot be finished without the
   committed approval request, and no script reads that request as the
   owner's decision; the merge step applies GitHub's decision
   only, and the guides say that a lowering the identity has not
   approved for the head is redone at the required level; the owner's
   actions and the test pull request are documented,
   and the owner's test is recorded on this Issue when performed.
6. Intermediate Level 3 rounds can use `--only` partial runs, recorded as
   feedback; `finish-feature.sh` and the final review require a complete
   verification of the final tree and a review made after it, and a
   review made with `--unverified` is refused as the final review (tests).
7. The time log exists with its five fields, is documented, and no gate
   reads it (a test).
8. The budget policy is written where the checks read their budgets
   (`scripts/lesson-budgets.conf`) and where the measurements are
   recorded; the base is not re-fetched when the latest accepted run is
   the one recorded (a test), and the provenance rule is unchanged (the
   F61 tests pass).
9. Every invariant and the full CI are unchanged and guarded by the
   existing tests (the F58, F61, F119, and F122 tests pass unchanged;
   `scripts/verify.conf`, `.github/workflows/ci.yml`, the digest, the
   selection, `scripts/fetch-base.sh`'s acceptance rule, and the build and
   deploy scripts are not changed except as criterion 8 says).
10. `.agents/policies/autonomy.md` and the Definition of Done of
    `AGENTS.md` refer to ADR 020 and define the three levels and the
    evidence states; the prompts and the guides describe the behaviour;
    the verification tier the change needs passes (a full run, since the
    check identity and the workflow files change), with a full review made
    after it, and the owner's approval of the diff is recorded with the
    head it applies to.
11. The protected list of `.agents/policies/guardrails.conf` names every
    Level 3 path of ADR 020 decision 1 and nothing a Level 1 or 2 change
    touches; a test shows that a change to each named path is reported as
    protected by `scripts/check-guardrails.sh`, and the owner's approval
    of the list is part of the approval of the diff.

**Risk.** High (Level 3): it changes the gate scripts, the prompts, the
policies (`guardrails.conf` among them), the schemas, and `AGENTS.md`,
which need the owner's explicit approval and a full review in every round.

**Detailed implementation plan expected.** Yes.

### F131 — Risk-proportionate workflow, part 2: the review chain, the review fingerprint of the completion record and the handoff, and mechanical triage

**Source.** Change request section 4, Deliverable 2 (items 1 to 3), with
section 3.3 (refinement R1); requirements decision 39; ADR 020 decision 4,
and decision 1 as it applies to the review.

**Problem.** Every change to a feature, however small, needs a new review
of the complete feature before it can be committed (`finish-feature.sh`
requires that the latest review is a full one), every finding needs a
triage session with the owner's approval whatever its severity, and the
completion record and the handoff note can change after the review
without making it stale.

**Goal.** Deliver ADR 020 decision 4: the traceable chain of delta
reviews for Level 2 with the disposition of every finding and a full
review whenever the reach of a delta is not certain; no review at Level 1
and a full review in every round at Level 3; the completion record and the
handoff in the review fingerprint; mechanical triage of minor and
suggestion findings at Levels 1 and 2.

**User-visible outcome.** None on the site. A Level 2 feature's later
rounds review what changed when the change's reach is certain, every
finding is followed to its disposition, and minor and suggestion findings
no longer wait for a triage session; Level 3 keeps a full review in every
round.

**In scope.**

- **The review chain** (ADR 020 decision 4): stable finding identifiers
  across rounds; each review recording the tree it compared against and
  the tree it reviewed; the disposition of every earlier open finding
  (resolved with evidence, still open, accepted) in each later review;
  `finish-feature.sh` verifying, for Level 2 only, that the chain begins
  with a full review, is contiguous, ends at exactly the current tree, and
  leaves no finding open, instead of requiring that the last review is a
  full one; a gap or a break requiring a full review.
- **The bounded-impact rule**: a delta review allowed only when the delta
  is confined to tests, documentation, lesson content, and a change to one
  source module whose importers are all among the files the baseline
  review covered, found by a plain textual search for the module name
  with the import knowledge the digest already has; anything else (a
  Level 3 path, an escalation trigger, a shared input of ADR 014 decision
  4, a changed exported interface, a file with an unresolved finding, an
  undecidable search) requiring a full review; no changed-lines threshold
  and no general-purpose impact graph.
- **The levels applied to the review**: no independent review required at
  Level 1 (recorded as such, without `--no-review` or an owner exception);
  the chain at Level 2; a full review in every round at Level 3.
- **The fingerprint**: the completion record and the handoff note included
  in what a review fingerprints (`scripts/lib/fingerprint.sh`,
  `scripts/check-review.sh`), so that a change to either after the review
  makes it stale.
- **Mechanical triage**: minor and suggestion findings at Levels 1 and 2
  triaged automatically (ACCEPT or DEFER with a reason), published once on
  the Issue, with a follow-up Issue for every DEFER; critical and major
  findings, and every finding at Level 3, keeping the full triage per
  finding with the owner's approval.
- The prompts (reviewer, triage), the schemas, `docs/development.md`,
  `docs/workflow.md`, and the policy updated; the template-synced changes
  recorded for the next sync; after the pilot of five features, the six
  measurements of ADR 020 decision 10 derived from the existing artifacts
  and recorded on this Issue.

**Out of scope.** Everything of F130 (the lifecycle, the level, the
merge-gate verification, the Level 3 verification rule, the budgets, the
time log); any change to what a verification executes, to CI, or to the
guarantees of ADR 020 decision 9; a changed-lines threshold, an impact
graph, a new agent, report, or gate; a relaxation of Level 3's full
review; any work on ADR 017, F113, or F121.

**Dependencies.** F130 merged, and two features run under it with their
effect observed and recorded on F130's Issue (owner's answer,
2026-10-19); nothing else of the workflow scripts in flight.

**Visual deliverables and skills.** None (a workflow change). Skills:
none (no visual deliverable).

**Acceptance criteria.**

1. Stable finding identifiers and the traceable chain exist: each review
   records the tree it compared against and the tree it reviewed, and
   each later review gives the disposition of every earlier open finding
   (tests).
2. `finish-feature.sh` accepts a Level 2 delta chain only when the chain
   begins with a full review, is contiguous, ends at exactly the current
   tree, and every earlier finding has a disposition with no finding
   open, and otherwise requires a full review (a test per condition).
3. A test shows that a delta whose impact cannot be bounded (a Level 3
   path, an escalation trigger, a shared input, a changed exported
   interface, an unresolved earlier finding, an undecidable importer
   search) requires a full review, and that no line-count threshold
   exists.
4. The completion record and the handoff note are in the review
   fingerprint: a change to either after the review makes it stale (a
   test per file).
5. Mechanical triage exists for minor and suggestion findings at Levels 1
   and 2, published once, with a follow-up Issue per DEFER, and a full
   triage per finding at Level 3 (tests); a critical or major finding is
   never triaged mechanically.
6. Level 3 keeps a full review in every round, and Level 1 needs no
   review, recorded without an owner exception (tests).
7. The invariants and the full CI are unchanged and guarded by the
   existing tests; the verification tier the change needs passes (a full
   run), with a full review made after it, and the owner's approval of
   the diff is recorded with the head it applies to (under mechanism A if
   the owner's setup exists by then, otherwise under the present
   practice).

**Risk.** High (Level 3): it changes the review and triage scripts, the
prompts, and the schemas.

**Detailed implementation plan expected.** Yes.

