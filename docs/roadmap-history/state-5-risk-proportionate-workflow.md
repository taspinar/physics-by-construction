# Roadmap history: State at the change cycle `risk-proportionate-workflow`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 518 to 727.
## State at the change cycle `risk-proportionate-workflow`

Checked on 2026-10-19 at the base commit `36e9d3b` of the planning branch
`planning/risk-proportionate-workflow`, against the repository, `gh issue
list --state all`, `gh pr list --state all`, the runs of
`.github/workflows/ci.yml` on `main` read from the Actions API, and the
ruleset of `main` read from the GitHub API. This is the refresh that
section 9 of `docs/changes/risk-proportionate-workflow.md` asks for; the
request was written on 2026-10-18 against an earlier `main`. The files
are the truth, this section is their summary at that commit. The change
request asks for a workflow change and no change to any page of the
site; its requirements decision is 39, its decision record ADR 020, and
its features F130 and F131 (the roadmap's last identifier before this
cycle is F129; none of F130 and F131 was used).

### Published lessons

Thirty-eight lessons in seven strands (mechanics 16, agents-llm 7,
agents-abm 1, lean 5, thermodynamics 3, waves 3, electromagnetism 3):
the thirty-two of the previous state plus the six of F66 (pull request
#208, D1 to D3) and F72 (pull request #207, EM1 to EM3), both merged on
2026-10-17. The count is within the interim full-run gate of 45 lessons;
the re-assessment points of ADR 020 decision 6 (measure at 42, decide at
44) are four and six lessons away.

### Features: state

| Feature, Issue | State at `36e9d3b` | Note |
|---|---|---|
| F117, #202 | **Closed** 2026-10-17; delivered, with the measurement recorded by pull request #210 | The follow-ups #203 and #204 are open as ordinary Issues. |
| F114, #181 | **Closed** 2026-10-17 | The style guide is merged; F115 and F116 have no Issue. |
| F118, #180; F119, #185 | Delivered | ADR 017 decisions 7 and 8 are accepted and applied; the three tiers are what ADR 020 builds on. |
| F120, #196 | **Closed** 2026-10-19; pull request #224 merged as partial (the final acceptance of ADR 017 is parked) | The evidence is in `docs/incremental-main-evidence.md`; the owner amended ADR 017 without accepting it (its status, 2026-10-16). By decision 39 the feature is finished by that publication, and ADR 017 decisions 1 to 6 and 9 stay proposed and paused until the owner's triggers. |
| F121 | No Issue; not started | Conditional on ADR 017's acceptance, which is paused (ADR 020 decision 8); its block carries a dated note. |
| F113, #150 | Paused, open, not superseded | Its block carries a dated note; reopened only at the owner's triggers. |
| F61, #147 | Open; the selection delivered and measured; the follow-ups M1 to M3 (#213, #212, #211) **closed** on 2026-10-17 to 2026-10-19 (pull requests #226, #222, #216) | The base is accepted only for a provable branch push on `main` (the stamped ref of M3), the digest follows every real dependency or falls back to executing (M2), and a non-HTML difference of the site record selects every page (M1): each is part of what ADR 020 decision 9 keeps unchanged. |
| F122, #215 | **Closed** 2026-10-18; pull request #220 merged as partial (criterion 7, the owner's approval of the contract, followed on the Issue) | ADR 019 delivered; the skills are in `.agents/skills/`. |
| F123, #217 | Open since 2026-10-18; no pull request | In progress under the contracts it started with (`AGENTS.md`, ADR 003, 005, 012, 014, 015, and 017 as they stand); nothing of ADR 020 applies to it, except that a pull request it finishes after F130's merge is checked against the protected list of `guardrails.conf` as it then is and needs the owner's approval of its diff when it touches a path that list adds (the stated exception; "Phase 7"). On 2026-10-19 the owner accepted, by approving the round 4 revision of this planning's review (11:42 UTC), that the merge approval gate is the one exception to the rule of requirements decision 39 that a feature in progress finishes under the contracts it started with; the requirements are not edited for it (ADR 020, Status). |
| F124 to F129 | No Issue | Wait for F123 and the preview gate of Phase 6. |
| F66, #189; F72, #187 | **Closed** 2026-10-17; delivered | Six lessons; the count is 38. |
| F67, #190; F73, #188 | Open, no pull request | Lesson features of wave C1, within the interim gate. |
| F112, #151 | Open as a status report | Cannot declare completion with 81 slots open. |
| #206, #218, #219, #223 | **Closed**; lesson fixes and budget decisions, not roadmap features | The statistically justified pressure test (pull request #209); the parallel seeds (#218); the documented 60-second budget of the gas lesson in `scripts/lesson-budgets.conf`, read by both checks (#219, pull request #221), which is the exception table ADR 020 decision 6 names; the search index budget of 3.5 MB (#223, pull request #225). |
| The deferred findings #8, #34, #66, #138 and the workflow Issue #165 | Open | #165 ("Select agent models by feature risk") concerns the agent configuration and may be decided with F130's risk level; it is no roadmap feature. |
| Pull request #227 | Open, from a fork, a README link | Not a feature; outside this cycle. |

### The verification gate and the runs on `main`

Every push to `main` executes and checks every lesson (ADR 014 decision
4, invariant I26). The eight complete runs on `main` from 2026-10-17 to
2026-10-19 at 38 lessons (39065685718, 39079012220, 39161066259,
39164144807, 39192858558, 39198159262, 39204451130, 39226518978, read
from the Actions API as run creation to last update, which includes the
deployment; cache state not read) took 29 min 12 s to 39 min 16 s; the
`build` job of 39079012220 took 20 min 40 s. All are below the 45-minute
trigger at which the owner re-assesses the capacity (ADR 020 decision
6), and the owner's interim full-run gate of 2026-10-15 (60 minutes for
the one `build` job, up to 45 lessons; ADR 014 status) stands. The
verification matrix of that run (five executions of every lesson, three
in a page) is recorded in `docs/architecture.md`, "The verification
matrix and the risk-proportionate workflow", as the standing reference;
a complete verification on one machine is about 68 minutes.

### The ruleset and the code owners

The ruleset `protect main` (read 2026-10-19): a pull request is required
with zero required approving reviews, no code-owner review, no last-push
approval, and stale reviews not dismissed on push; the status check
`verify` is required; deletion and non-fast-forward pushes are blocked;
there are no bypass actors. `.github/CODEOWNERS` names only the owner's
own login for `AGENTS.md`, `.agents/policies/`, `.github/workflows/`,
`docs/decisions/`, and `infra/`. The agent's `gh` login is that login.
That is the state mechanism A of ADR 020 decision 3 changes by the owner's
hand, never an agent's: a second identity, a code-owner review required
with zero approving reviews, stale approvals dismissed on push, the last
push approved, the Level 3 paths of ADR 020 decision 1 (the one list,
`.agents/approvals/` and `.github/CODEOWNERS` itself among them) assigned
to the identity, and a test pull request that shows a Level 2 pull request
needs no review while a code-owned change cannot be merged without the
identity. This planning could not perform that test (no code-owner rule
exists yet, and an agent changes no setting and opens no pull request);
the recommended default of requirements decision 39 is verified by the
owner's test, recorded on F130's Issue. Because the agent's login
administers the repository, GitHub's enforcement excludes forgery and not
circumvention: the policy that an agent never changes a repository
setting holds the ruleset and the code-owners file, and the owner may
give the agent a token without administration rights (ADR 020, residual
risks). `.agents/policies/guardrails.conf` protects on this day only
`scripts/verify.sh` beyond its always protected set (the ADRs, the CI
workflows, the gate scripts, the prompts, the schemas, and itself) and
lists `docs/architecture.md` and the dependency files as sensitive; F130
brings its protected list in line with ADR 020 decision 1.

### Architecture decisions of this change cycle

- **ADR 020** records the three risk levels (the highest of the paths'
  minimum, the escalation triggers, and the assessment; raised freely,
  lowered only by the owner's authorization verified at the merge gate,
  which may lower a trigger reading or an assessed level and never the
  path minimum, with the change at its required level until the owner's
  word; a changed scientific claim is a change to or a removal of a
  published claim, so a new lesson's claims leave it at Level 2);
  the evidence lifecycle in the one completion record (a gate per
  criterion, `pending` for the later gates, `complete` only when every
  criterion is met, three readiness points derived and never stored);
  the owner-approval mechanism A (an approving review by a second GitHub
  identity that only the owner holds, enforced by the ruleset and
  `CODEOWNERS`, with a committed approval request for a Level 3 change by
  trigger or assessment and for every lowering; no script trusts an
  agent's assertion; the present practice until the setup exists); review
  in proportion to the level (none at Level 1, a traceable chain of delta
  reviews with the disposition of every finding and no changed-lines
  threshold at Level 2, full every round at Level 3; mechanical triage of
  minor and suggestion findings at Levels 1 and 2; the completion record
  and the handoff in the fingerprint); verification in proportion to the
  level (intermediate partial runs of a Level 3 change as feedback that
  is never evidence; the final acceptance a complete verification, a full
  review made after it, and the full CI); budgets as measurements for the
  owner at the chosen re-assessment points; the time log and the base
  re-fetch rule; ADR 017 decisions 1 to 6 and 9 and F113 paused with
  their triggers; what stays unchanged; the two features and the pilot.
  It amends the process statements of ADR 002 (the lesson budget), ADR
  003 decisions 5 and 6, ADR 005 decision 3 (its decisions 4 and 5
  reviewed and unamended), ADR 012 decisions 1 and 8, ADR 014 decision 7
  and its consequences, and ADR 015 decision 4, each through a dated
  status line; it changes no invariant and supersedes no decision.
- **ADR 017's status** records the pause with its reason (not justified
  by lead-time evidence), the triggers, F120 finished, F121 not started,
  and the two stale statements of its status (the experiment check joined
  the render script with F117; the F119 measurement was recorded). The
  statuses of ADR 003 and ADR 015 say that the "45 minutes per job" they
  quote has been 60 minutes for the one `build` job of a full run since
  2026-10-15; ADR 014's status says that "no lesson feature takes the
  count past 32 before F113" is history since the interim gate.
- No accepted ADR conflicts with the re-approved requirements: ADR 014's
  selection, base provenance, and check identity, ADR 012's one required
  check, ADR 003's one entry point, and ADR 017 decisions 7 and 8 are what
  ADR 020 keeps unchanged and builds on.

### Reconciliation notes

- The two deliverables of the change request's section 4 are F130
  (Deliverable 1) and F131 (Deliverable 2), the next free identifiers,
  in that order and never concurrent; F131 starts after F130 is merged
  and two features have run under it (owner's answer, 2026-10-19).
- When the new rules take effect: the change request disagrees with
  itself. Its preamble applies the new rules to features started after
  the second deliverable is merged, while its section 6 pilots two
  features under Deliverable 1 before Deliverable 2 starts, which needs
  Deliverable 1's rules to apply earlier. The approved requirements
  (decision 39) chose the staged start: F130's rules apply to features
  started after F130 is merged, F131's to features started after F131 is
  merged; ADR 020's status and the rules of Phase 7 follow them, and a
  feature in progress finishes under the contracts it started with, with
  the one stated exception of the merge approval gate: the protected
  list of `guardrails.conf` is read from the base branch and the
  code-owner rule is enforced by GitHub at the merge, so both apply to
  every pull request finished after F130's merge (ADR 020, Status;
  "Phase 7"). On 2026-10-19 the owner accepted, by approving the round 4
  revision of this planning's review (11:42 UTC), that the merge
  approval gate is the one exception to the rule of requirements
  decision 39 that a feature in progress finishes under the contracts it
  started with, for the reason stated there; the requirements are not
  edited for it, and ADR 020's status carries the same note.
- The Level 3 paths: requirements decision 39 and ADR 020 describe them
  as "the protected paths of `guardrails.conf`" and enumerate them, but
  `.agents/policies/guardrails.conf` protects on 2026-10-19 only
  `scripts/verify.sh` beyond its always protected set. The enumerated
  list is the owner's decision and the file lags; ADR 020 decision 1
  names the paths directly as the one authoritative list (with
  `docs/architecture.md`, which carries the invariants, among the
  planning documents, and `.github/CODEOWNERS` itself), F130 brings the
  file in line with it (its in-scope item and acceptance criterion 11),
  and the owner's `CODEOWNERS` action covers the same list. The
  requirements' phrase is true from F130's merge and needs no change.
- The change request's section 5 asks the planning to change
  `.agents/policies/autonomy.md` and the Definition of Done of
  `AGENTS.md`. Both are protected workflow files outside the planner's
  file scope (`scripts/lib/scope.sh`: the architecture, the roadmap, and
  the ADRs), so they are unchanged by this cycle and F130 changes them
  with the scripts (its acceptance criterion 10); ADR 020 and the
  requirements say what they will say. On 2026-10-19 the owner accepted
  this deferral by approving the round 1 revision of the planning review
  (10:56 UTC): the planning change's acceptance criterion that "the
  policy updates exist" (change request section 7) is met at F130's
  merge, the sentence of requirements decision 39 that both files refer
  to ADR 020 holds from that merge, and the requirements are not edited
  for it; ADR 020's status carries the same note.
- The status claims of the request refreshed: F120 is closed, not "still
  unpublished"; the lesson count is 38, not 32; the latest complete runs
  took 29 to 39 minutes; the ruleset is as recorded above; the roadmap's
  last identifier is F129, so F130 and F131 are confirmed.
- What this planning could not verify from the repository: the review
  rounds, triages, review files, and local verification counts and
  durations of the baseline table (the review, triage, and completion
  files are working files of the feature worktrees that Git ignores); the
  9 min 35 s of the reproduction inside the `build` job (from the CI
  logs, not re-read); the "about half of the twenty workflow gates" count;
  and the CI durations of the three lesson-fix pull requests. The lead
  times of #206 (7 h 02), F119 (12 h 04 to merge, 20 h 38 to close), F122
  (21 h 13), the lesson fixes (12 to 16 minutes from pull request to
  merge), and F61 (eight pull requests in two days, Issue open) were
  confirmed from GitHub; F120 closed 67 h after its creation. The
  verification matrix and the job durations of run 39079012220 were
  confirmed from `scripts/verify.conf` and the Actions API.
- The owner's open decisions of the request's section 10: the mechanism
  is A (requirements decision 39, the "Authentication and authorization"
  section); F131 starts after two features; the cycle was started on
  2026-10-19.

