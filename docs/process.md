# The process: verification, risk, and review, as they stand

The rules in force, brought up to date on 2026-12-23 (Issue #676, D3b).
Each names its ADR decision and the script or file that carries it out;
where an ADR and a script disagree the last section says so and decides
nothing. This document is the one place that states the budgets, the
timeouts, and the capacity boundary in numbers; the ADRs and the other
documents refer to it. The ADRs (003, 005, 012, 014, 015, 017,
019, 020) stay the record of each decision and rank above this document
(`AGENTS.md`, "Source precedence"); a rule changes only through an ADR. How to
run the commands is in `docs/development.md`, the invariants in
`docs/architecture.md`.

## The verification entry point and its tiers

- **One entry point.** Every check is a line of `scripts/verify.conf` and
  runs through `./scripts/verify.sh`, locally and in CI (ADR 003 decision 1,
  ADR 005 decision 5). The workflow self-tests run locally only when a file
  under the `paths:` entry of `scripts/verify-workflow.conf` differs from the
  base branch, and always in CI (ADR 005 decisions 1 to 4).
- **Groups.** A check names its group in square brackets, or is in
  `default`. `--only <groups>` runs those groups, verifies nothing, and
  records nothing (ADR 012 decision 1); a test keeps the groups equal to the
  CI jobs (decision 2; `tests/integration/test_ci_workflow.py`).
- **Tiers** (ADR 017 decision 7, accepted 2026-10-15; `scripts/verify.sh`):
  `./scripts/verify.sh` (`full`) runs every check and every lesson, and is
  needed when the targeted run says CI will run everything and for the final
  tree of a Level 3 change (ADR 020 decision 5); `--base [<dir>]` runs every
  check against a verified base, needed when a change alters what other pages
  display of a lesson (path front matter, headers, a new lesson);
  `--targeted` computes the selection CI will make and runs the groups
  `default,code` (among them `lesson-pages`, `scripts/check-lesson-pages.sh`)
  without a site build, the tier of an ordinary change, and refuses and names
  the tier needed when it has no acceptable base or the selection is a full
  run; `--only <groups>` runs the CI jobs and the feedback of an intermediate
  Level 3 round and records nothing. A pass is recorded for the fingerprint
  of the content with its tier (`scripts/lib/verification.sh`); `--reuse`
  takes it for the same content (a targeted one for the same base and
  selection). CI builds and checks the site on every pull request and push.
- **The selection and the base** (ADR 014 decisions 1 to 6 and 10;
  `src/pbc/authoring/digest.py`, `src/pbc/authoring/selection.py`): a lesson
  is unchanged when the digest of its inputs equals the base's; a shared
  input, a missing digest, a differing check identity, or a missing or
  rejected base gives a full run. A module whose reads the digest cannot
  follow may name them in a `digest-inputs.toml` beside it (ADR 014,
  addendum to decision 1 of 2026-11-29). The base is the result of the latest `push`
  run on `main` whose `verify` succeeded, accepted only by that run's record
  (`scripts/fetch-base.sh`, `scripts/collect-base.sh`; ADR 020 decision 7). A
  run on `main` takes no base (ADR 014 decision 4).
- **Removing a check** needs a new decision record with coverage evidence
  (ADR 003 decision 6, ADR 017 decision 8). Every run appends a line to
  `verify-time.log`; no gate reads it (ADR 020 decision 7).

## The verification architecture

One settled division of the work between CI and the maintainer's machine
(Issue #396, point 5, the owner's decision of 2026-11-07; Issue #412):

- **CI is the complete gate.** Every pull request and every push to `main`
  runs every check through the required check `verify` (ADR 012 decisions 1
  and 5); every push to `main` executes every lesson (ADR 014 decision 4,
  ADR 020 decision 8). Nothing merges without it.
- **Locally, the fast tier of the change.** `--targeted` for an ordinary
  change, `--base` when a change alters what other pages display of a
  lesson, the full run only when the targeted run reports that CI will run
  everything (ADR 017 decision 7; `AGENTS.md`, "Definition of Done").
- **One complete verification of the final tree of a Level 3 change.**
  Intermediate rounds take the feedback groups and record nothing; the round
  that can end the run gets the full run and a review of the complete
  feature after it (ADR 020 decision 5; `scripts/run-feature.sh`, Issue
  #389).

**The next capacity step, F113 and the paused part of ADR 017: deferred**
(the owner's decision of 2026-11-08, Issue #412), neither rejected nor done.
The measured reason, on 2026-11-08: a full run took 94 to 140 minutes, the
`build` chain 57 percent of it, and 22 percent of the full runs failed in
the heavy period of 2026-11-04 to 08 (#236, #389). Issue #430 runs independent groups of
`verify.sh` at the same time; F113 splits the heavy lesson build in CI, which
is a different step. The capacity boundary is 127 lessons, the complete
planned curriculum, with `build` at 150 minutes (the owner's decision of
2026-11-15, Issue #543; ADR 014's amendment note of that day). The question
is decided again before the next lesson batch when a complete run on
`main` approaches 125 minutes, repeated runs show too little margin,
verification failures point to a capacity problem, or a lesson feature
would take the count past 127. The decisions of ADR 017 are not changed.

## CI: the jobs and the required check

`.github/workflows/ci.yml` runs on every pull request and push to `main`
(ADR 012 decisions 1 to 7; ADR 003 decisions 3 and 4). The check jobs
below (all except `verify`, `deploy` and `base`) run
`./scripts/verify.sh --all --only <group>` after `.github/actions/prepare`.

- `code`, `workflow`, the three `integration-*` jobs: one group each, 45 min;
  `code` 90 min since 2026-12-26 (Issue #804).
- `build`: Lean build, site build, determinism build, reproduction; fetches
  the base on a pull request, uploads the site, collects the base on `main`;
  150 min (see "Budgets").
- `e2e` (three parts): the `e2e-*` groups on the downloaded site, compared
  with its record first (`scripts/fetch-built-site.sh`); 45 min.
- `verify` runs no check itself: `scripts/ci-aggregate.sh` passes only when every needed job
  succeeded; `if: always()`; 5 min.
- `deploy` (the only job with `pages: write`) and `base` (publishes the
  collected base, kept 30 days), on push to `main`; 10 min each. Neither
  runs `verify.sh`.

`verify` is the one required status check of `main` (ADR 012 decision 5). The
comparisons of bytes stay in `build` (decision 4).
`tests/integration/test_ci_workflow.py` pins the timeouts, the permissions,
and that every job that runs checks does so only through the entry point.

## Budgets

- Typical pull request: 20 min warm, 25 cold, 15 a non-blocking target (ADR
  015 decisions 1 and 2, ADR 003 decision 5; `docs/release-readiness.md`);
  unit tests 2 min, Lean and site builds 3 min each. No check enforces them.
- Job timeout 45 min; `code` 90 min since the owner's decision of
  2026-12-26 (Issue #804: on slow runners the unit suite reached the 60
  minutes of Issue #695); `build`
  150 min, approved for up to 127 lessons, the complete planned
  curriculum, as a planning boundary (the owner's decision of 2026-11-15,
  Issue #543; ADR 012 decision 9; ADR 014 status notes;
  `.github/workflows/ci.yml`).
- One lesson page and its experiment: a warning from 30 s, a failure at 60 s;
  a line of `scripts/lesson-budgets.conf` raises one lesson's limit with a
  reason and the owner's approval (ADR 020 decision 6, addendum of
  2026-11-05, Issue #383; `scripts/check-lesson-pages.sh`,
  `tests/support/budgets.py`).

The page, payload, and data budgets that the checks enforce (moved here
from `docs/architecture.md` in Issue #676, D3a):

| Measure | Budget | Checked by |
|---|---|---|
| Executed time of a measured-data lesson page | As any lesson: a warning from 30 seconds, a limit of 60; the sample size is chosen for it | Site build (F51) |
| Committed dataset sample | 2 MB per file, 8 MB per dataset, 32 MB for all of `data/samples/` | Dataset check (F50, ADR 007) |
| Initial payload of a page (HTML, CSS, fonts, static figures, embedded widget data), measured for the page opened on its own, so shared files count for every page | 3 MB transferred | Built-site check (F44) |
| The Learning path page together with the preview of every lesson it shows | 4 MB, a fixed number that does not grow with the lesson count (the owner's decision of 2026-10-23, Issue #264); the previews are lossless WebP since Issue #319. Every other page keeps the 3 MB above | Built-site check (F63) |
| Search index (`search.json`), fetched when a reader searches | 3.75 MB uncompressed, for the planned curriculum (the owner's decision of 2026-12-18, Issue #752, for the teaching text the F160 lesson review adds: 3,503,202 bytes measured with batch B03, over the 3.5 MB of the owner's decision of 2026-10-19, Issue #223, whose derivation is in the Git history of `docs/architecture.md`, at 3cf4ca6) | Built-site check (F41) |
| Optional data a page loads on demand (animation frames, field data, the short motion clips of the video-reasoning lesson) | 3 MB per page, from the site's own origin, only after a user action, never required to read the page | Built-site check (F43) |
| Reference artifact of an optional tool (a mesh, a reference solution, a reference waveform), as a `modelled-reference` sample | The sample caps above | Dataset check (F50, ADR 007) |
| Everything a page can load | 5 MB | Built-site check (F43) |
| The self-hosted fonts of the atelier, counted in the initial payload of every page (scientific atelier, ADR 018) | Within the 3 MB above, with the sizes of the complete initial page recorded; a face that does not fit is subset or dropped | Built-site check (F123) |
| The map enhancement of the atlas: its modules and anything it loads after a user action, measured apart from the page's initial payload (scientific atelier, ADR 018) | What loads with the page within the initial budget; on-demand data within the on-demand budget, from the site's own origin | Built-site check (F126) |

An exceeded wall-clock budget is a measurement for the owner's decision,
never a failed gate, and is never met by changing scientific content (ADR 020
decision 6); the owner's re-assessment points are those of "The
verification architecture" above (ADR 014's amendment note of 2026-11-15).

## Risk levels

Every change carries one level, the highest of three readings, derived by
`scripts/lib/risk.sh` (`risk_assess`) and stated in the completion record
(ADR 020 decision 1):

- **The path minimum.** Level 3 for every protected path: the builtin list of
  `scripts/lib/guardrails.sh` (the ADRs, workflows, code-owners file,
  policies, the reviewer contract, schemas, gate scripts) and the
  `protected:` lines of `.agents/policies/guardrails.conf`, read from the
  base branch. Level 1 for documentation and process files, except
  `docs/architecture.md`; Level 2 otherwise. `docs/architecture.md` and the
  prompts other than `.agents/prompts/reviewer.md` are sensitive, not
  protected, and Level 2 by path (ADR 020, the addendum of 2026-11-08 to
  decision 1; Issue #412); a trigger in their content makes them Level 3.
  The protected lines name the ADRs, the planning documents, the CI
  workflows and the code-owners file, the workflow scripts and
  `scripts/lib/`, `scripts/check-guardrails.sh`, `scripts/check-review.sh`,
  `scripts/ci-aggregate.sh`, the reviewer contract, the schemas, the
  policies, `AGENTS.md`, `.agents/agents.conf`, `scripts/verify.sh`; the
  triage (`scripts/triage-review.sh`,
  `scripts/apply-triage.sh`); the four check scripts
  (`scripts/check-lean.sh`, `scripts/check-lesson-pages.sh`,
  `scripts/check-determinism.sh`, `scripts/fetch-built-site.sh`); the
  digest, the selection, and the execution store
  (`src/pbc/authoring/store.py`); the base and its provenance; the build
  and the Lean reader (`src/pbc/authoring/lean.py`); the skills; the
  history folders `docs/roadmap-history/`, `docs/reviews/f160/`, and
  `docs/products-history/` (ADR 020, the addendum of 2026-12-23 to decision
  1); and the approval requests. `scripts/verify.conf` is on none of them: the builtin
  rule reads it, so an added check is sensitive and Level 2 by path, a
  changed or removed line protected and Level 3. Sensitive and Level 2 by
  path (D7 of #446): `src/pbc/authoring/evidence.py`,
  `src/pbc/data/check.py`, `src/pbc/skills.py`,
  `src/pbc/verification/checks.py`, `tests/e2e/conftest.py`, and
  `data/registry/` (ADR 020, the addendum of 2026-11-10 to decision 1,
  Issue #465).
- **The escalation triggers**, any of which gives Level 3: a changed or
  removed published scientific claim; weakened test strength; security;
  verification guarantees; dependency selection. The scripts detect on the
  diff (`risk_triggers`) a changed tolerance or budget, a new skip, `sorry`,
  or axiom, a removed or changed assertion, a removed test, a changed marker,
  a changed dependency manifest, and a changed scientific claim: a
  `{.claim ...}` span or div of a page under `site/` that the base publishes,
  removed or changed and not added back as it reads (`risk_claim_triggers`;
  the claim's text with its whitespace normalised, so the text around it, an
  added claim, a moved claim, and a rewrapped one are no reading; ADR 020,
  the addendum of 2026-11-10 to decision 1). The agent names the others, also
  a claim changed in prose, a figure, or a check, and the reviewer reports a
  missed trigger as major.
- **The assessed level**: stated in the completion record and assessed by the
  review (`architecture_impact.risk_level`), only ever higher.

Why the prompts may be sensitive, and what catches a silent change (Issue
#396, point 3; the owner's decision of 2026-11-07): a changed prompt can
weaken a review or a triage (a check no longer asked for, a severity rule
that turns majors into minors, a contract that lets a finding through), and
no test fails on it. It is caught because the change is Level 2 by path and
gets an independent review of the complete feature; the merge approval gate
names it as sensitive in the reviewer's context; the reviewer, a different
model, reports a weakened guarantee as the trigger "verification
guarantees", which makes it Level 3; and the owner reads every pull request
before it is merged, since only the owner initiates and authorises a merge,
possibly through `scripts/merge-feature.sh` (decision B2 of 2026-12-05,
Issue #676; requirements decision 39 as amended by decision 45 (d)). The reviewer contract and the
schemas, which define that review and what its record must hold, stay
protected.

An agent may raise a level; no agent lowers one. The scripts refuse a
recorded level below the path minimum, and one below a trigger reading or an
assessment unless the committed request `.agents/approvals/<issue>.md` names
the lowering with the owner's word (ADR 020 decision 3; `risk_assess`,
`scripts/finish-feature.sh`, `scripts/merge-feature.sh`). The request is
never an approval. What each level requires (ADR 020 decisions 4 and 5;
`.agents/policies/autonomy.md`):

- Level 1: the tier of the change; no review required; no owner.
- Level 2: the tier of the change; a review of the complete feature, then a
  chain of reviews of changes of certain reach; the owner only when the
  reviewer classifies the impact `major` or `breaking`.
- Level 3: a full run of the final tree; a review of the complete feature in
  every round, the last after the full run; the full triage; the owner's
  approval of the exact head.

## Evidence: the completion record

`.agents/completion/<issue>.json` (schema `completion/v2`) is the one record
(ADR 020 decision 2; `scripts/lib/completion.sh`). Each criterion names its
gate (`implementation`, `pr_ci`, `owner_approval`, `post_merge`) and is
`met`, `not_met`, `not_applicable`, or `pending`, never pending for
`implementation`. `complete` means every criterion met or not applicable; a
record with a pending criterion is `partial`, and when every implementation
criterion is met `scripts/publish-feature.sh` opens a pull request that does
not close the Issue. Work under "Remaining" in `.agents/handoffs/<issue>.md`
counts as not complete whatever the record says.

## Review, triage, and the commit

- **A review starts on verified content** (`scripts/review-feature.sh`): the
  tier the change needs through `./scripts/verify.sh --reuse --targeted`, the
  full run for a Level 3 change, or `--feedback` for an intermediate Level 3
  round (`--only default,code,integration-other`; ADR 020 decision 5). The
  reviewer is the role `reviewer` of `.agents/agents.conf`, a different model
  from the implementer, read-only (ADR 020 decision 9).
- **The chain** (ADR 020 decision 4; `scripts/lib/review-chain.sh`): every
  finding has a stable identifier (`R01-M1`); every review records the trees
  it compared and reviewed and the disposition of earlier open findings.
  `--changes` reviews only the delta, at Level 1 or 2 and only when its reach
  is certain (tests, documentation, lesson content, or one `src/pbc` module
  with an unchanged interface); anything else is a review of the complete
  feature. A review is stale when the fingerprint of the content changed
  (`scripts/check-review.sh`, `scripts/lib/fingerprint.sh`).
- **Triage** (`scripts/triage-review.sh`): a Level 1 or 2 review whose
  findings are all minor or suggestion is triaged mechanically; any other
  review gets the full triage. Every Level 3 review with findings gets full
  triage, which is published on the Issue. In `--unattended` mode, triage runs
  without human confirmation and every critical or major finding must be
  marked `FIX_NOW`. In attended triage, the owner may approve deferring or
  accepting a major finding only if it is another instance of a class the
  owner explicitly bounded in a comment on the Issue. The rationale must cite
  that comment. `scripts/apply-triage.sh` applies the `FIX_NOW` findings and
  verifies.
- **What blocks and what is form** (`.agents/prompts/reviewer.md`, "Blocking
  faults and findings about form"; Issue #463, D12): a fault in the review
  evidence, the verification, or the approval is always `major` and blocks.
  A finding about the form of a record, the wording of a field, or the
  staleness of a working file is at most `minor`; a stale handoff note is
  at most a `suggestion`. When in doubt a finding keeps its severity.
  `scripts/finish-feature.sh` writes the approval request in full from its
  derivation; only a lowering's `Reason:` and `Owner's word:` are written by
  hand.
- **The commit** (`scripts/finish-feature.sh`) checks the completion gate,
  the level, the verification tier (at Level 3 the full run for exactly this
  content), a current review with no critical or major finding, the chain,
  and the published triage of every round. It writes tier, base, selection,
  review, and risk level into the commit message; `scripts/publish-feature.sh`
  copies them into the pull request, which closes the Issue only on
  `complete`.

## The planning approval

- **Planning reviews** (`scripts/review-planning.sh`,
  `scripts/revise-planning.sh`, `scripts/finish-planning.sh`; Issue #512):
  the planning reviewer reports a stale or inconsistent statement once for
  its whole class, with every location, and the reviser fixes the whole class
  (`.agents/prompts/planning-reviewer.md`, `.agents/prompts/planning-reviser.md`).
  A re-approval without a change request is reviewed for what changed since
  the commit of the last approval. A `suggestion` needs no revision round:
  the approval lists it for the next cycle; critical, major, and minor
  findings keep their rules. `revise-planning.sh --unattended` records the
  decisions without the owner and stops on an escalation; only
  `finish-planning.sh` records the owner's approval.
- **Notes of owner decisions** (`scripts/lib/planning.sh`,
  `planning_note_errors`): a decision the owner already took is recorded in
  the requirements or the roadmap as a dated note that cites the owner's
  comment and changes no existing line. The reviser may add one instead of
  escalating; `finish-planning.sh --amend` approves notes without a review
  round, also in a feature worktree; anything else, a new or changed
  requirement, needs a change cycle with Project Grill.
- **No silent drift**: a branch that changes the description, the
  requirements, a change request, or the roadmap without a current planning
  approval is refused by `scripts/finish-feature.sh` and fails the check
  `planning-drift` (`scripts/check-guardrails.sh --planning`, group `code`)
  locally and in CI. So is a branch that changes the approval and afterwards
  the architecture or an ADR: the squash merge would make the approval stale
  (Issue #723).

## The owner's approval and the merge

- **The merge approval gate** (`scripts/check-guardrails.sh`,
  `scripts/lib/guardrails.sh`) reads its rules from the base branch. The owner
  must approve when the diff changes a protected path, when the impact is
  `major` or `breaking` or unclassified, when the level is 3 or a lowering is
  requested, or when a criterion is pending for `owner_approval` (ADR 020
  decisions 1 to 3).
- **How the approval is given** (ADR 020 decision 3): an approving review of
  exactly the head commit by a second GitHub identity that only the owner
  holds, named on the line `owner-identity:` of `guardrails.conf` and a code
  owner in `.github/CODEOWNERS`; GitHub enforces it at the merge. Nothing an
  agent writes counts (`tests/merge-feature-test.sh`).
  `scripts/merge-feature.sh` merges only on GitHub's decision.
- **The owner's setup is not in place** (`docs/repository-setup.md`; Issue
  #396, 2026-11-06): no `owner-identity:` line, no ruleset requiring a
  code-owner review. Until it exists, `merge-feature.sh` refuses every pull
  request that needs the owner, who merges it on GitHub.

## Agent skills (the process part of ADR 019)

Skills are audited, pinned guidance under `.agents/skills/`, never a
dependency of the build or CI and never evidence (ADR 019 decisions 1, 3, and
5; `AGENTS.md`, "Visual deliverables and skills"). The check `skills-config`
(`src/pbc/skills.py`) validates them; a missing selected skill fails the
feature visibly.

The teaching skill `pbc-physics-teaching` is the one skill of the set that
is not visual (ADR 023 decisions 1 and 2). The plan of a feature that
writes or revises a lesson's teaching (its sequence, explanations,
exercises, or displayed code) selects it on its `Skills:` line, or records
why it is not useful on a line `Skills: none (<reason>)`, a second one where
the plan selects other skills; a plan that changes no lesson's teaching (a
check, a figure style, the chrome) records it there as not applicable. The
implementer records where it changed the learning experience, not that it
was read; the reviewer reports named pedagogical weaknesses with evidence
and an action, never a score. The selection adds no review role, agent,
model call, or review round.

**The review of a lesson** (F116, Issue #562). The review of a feature that
writes or revises a lesson uses the rubric of `docs/authoring.md`,
"Reviewing a lesson", for the lesson's voice and teaching: questions on
understanding, voice, teaching, and displayed code, among them conceptual
synthesis and the provenance of an AI lesson stated at once. Its result is
findings in the record format given there (the named weakness, the
evidence, the action, what stays) inside the ordinary review report, never
a score, and it judges a lesson against its own archetype, not against the
structure of another lesson. It is guidance for the review that already
takes place: no agent, model call, review round, or workflow step is
added, and no check changes.

## Proposals, not rules

The owner deferred the first two items on 2026-11-08 (Issue #412; "The
verification architecture" above names the points that reopen them). The
third was accepted and is not yet implemented.

- **ADR 017 decisions 1 to 6 and 9**: incremental verification on `main` from
  a chain of verified bases, paused by ADR 020 decision 8; every push to
  `main` executes every lesson. The provenance format is prototyped in
  `src/pbc/authoring/provenance.py`, which nothing calls; evidence in
  `docs/incremental-main-evidence.md`.
- **ADR 014 decision 11 (F113, Issue #150)**: same-machine lesson shards;
  paused since 2026-10-15, pull request #175 closed unmerged; deferred by
  the owner on 2026-11-08.
- **ADR 020 decision 3, the owner's actions** (second identity, code-owners
  and ruleset changes): accepted by the owner, not yet implemented. The pilot
  evaluation of decision 10 has no recorded result.

## Where the ADRs and the scripts disagree

Listed, not resolved:

1. Job timeouts: the decision texts of ADR 003, 012, 014, and 015 and the
   earlier notes in ADR 014's status name those of their day;
   `.github/workflows/ci.yml` and its test hold the ones in "Budgets" above
   (ADR 014's amendment note of 2026-11-15; Issue #804). The status
   paragraphs of the ADRs refer to this document.
2. Lesson page budget: ADR 014's note of 2026-11-04, ADR 003 decision 5, and
   ADR 014 decision 3 name 30 seconds; `scripts/lesson-budgets.conf` warns
   from 30 s and fails at 60 s (ADR 020's addendum of 2026-11-05).
3. ADR 020 decision 5 runs, in an intermediate Level 3 round, the groups the
   changed paths touch; `scripts/lib/risk.sh` runs the fixed groups
   `default`, `code`, and `integration-other`.
4. ADR 020 decision 3's text lets an agent merge a Level 3 change on the
   owner's explicit word until the identity exists; its addendum of
   2026-12-23 replaces that: only the owner initiates and authorises a merge
   (decision B2, Issue #676; requirements decision 45 (d)), and
   `scripts/merge-feature.sh` never merges such a pull request without the
   identity's approval. The messages of `scripts/merge-feature.sh`,
   `scripts/finish-feature.sh`, and `scripts/run-feature.sh` state the
   addendum's rule (Issue #779).
5. ADR 020 decision 4 triages minor and suggestion findings mechanically per
   finding; `scripts/triage-review.sh` does so only when all findings are
   minor or suggestion.
6. ADR 020 decision 1 names documentation, plans, handoffs, and summaries as
   Level 1; `scripts/lib/risk.sh` also reads a top-level Markdown file as
   Level 1 (`AGENTS.md` stays Level 3 by its path).
7. ADR 020 decisions 6 and 8 name the re-assessment points 42 and 44 lessons
   and a run above 45 minutes; `scripts/lesson-budgets.conf` and this
   document name those of ADR 014's amendment note of 2026-11-15.

ADR 012 decision 3's table (one `integration` job, no `base` job) is no
longer listed: ADR 012's status records it as superseded by the jobs of
F119.
