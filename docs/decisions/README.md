# Architecture Decision Records

Create ADRs only for significant architectural decisions.

Naming convention:

`NNN-short-description.md`

Examples:

- `001-rendering-approach.md`
- `002-authentication-strategy.md`
- `003-database-choice.md`

Suggested format:

```md
# ADR NNN: Decision title

## Status

**Status:** Proposed, not accepted

## Context
Why does this decision need to be made?

## Decision
What did we decide?

## Alternatives considered
What alternatives were considered?

## Consequences
What are the positive and negative consequences?
```
Do not create ADRs for trivial implementation details.

The rules of the development process that are in force (the verification
tiers, the CI jobs, the budgets, the risk levels, review, triage, and the
owner's approval) are stated in one place, `docs/process.md`, checked
against the scripts that carry them out. ADR 003, 005, 012, 014, 015, 017,
019, and 020 are the history of those decisions and point to it; proposals
that were never accepted are listed there apart from the rules.

## Index

Every record begins its section "Status" with one status line in fixed
words, `**Status:** ` followed by one of: `Accepted`; `Accepted, amended by
...`; `Superseded in part by ...` (a record of which a part is superseded,
which may also name what amends it); `Accepted in part` (only some of its
decisions are accepted and the others are still proposed; used only with an
`**Accepted:** ` line that names the accepted decisions); `Proposed, not
accepted`. Each record that is accepted, in whole or in part, has an
`**Accepted:** ` line with the date of the merge commit of the pull request
that accepted it, the commit, and the pull request, and a proposed one has
none. Each addendum has a line of its own with the same, or, until a later
change records its merge commit, the line `Proposed with Issue #<n>;
accepted by the merge of its pull request with the owner's approval of the
exact commit.` The prose below those lines is the record's history and is
kept as it was written, except that it refers to `docs/process.md` for the
budgets and timeouts in force. The column "Status and acceptance" repeats the status word and
the date; `tests/unit/test_decision_status.py` checks both against the
records.

| ADR | Status and acceptance | Decision |
|---|---|---|
| [001](001-quarto-static-site-with-build-time-execution.md) | Accepted; 2026-10-06 | Quarto as the site generator, with build-time execution and MathML equations |
| [002](002-regenerate-artifacts-and-display-by-reference.md) | Accepted, amended; 2026-10-06 | Regenerate all lesson artifacts on every build and display code by reference; condition 2 of the replay fixtures amended by ADR 018, 021, and 022 (registered artwork, a product's fixture location and, since 2026-11-30, its registered results, since 2026-12-03 also a follow-up's, since 2026-12-06 also those of the parts 2a and 2b); item 1 of the display forms amended by ADR 023 (exact multi-range selections, a generated signature, executed teaching code) |
| [003](003-single-verification-entry-point-and-ci-budget.md) | Superseded in part; 2026-10-06 | One verification entry point, one verified artifact, and a fixed CI time budget |
| [004](004-agent-lessons-verified-by-replay.md) | Accepted; 2026-10-06 | Agent lessons run behind a provider interface with a tool allowlist and are verified by replay; extended by ADR 022 (the Part B products) |
| [005](005-workflow-self-tests-run-locally-on-workflow-changes.md) | Superseded in part; 2026-10-06 | Workflow self-tests have their own file and run locally only when a workflow file changed; amends ADR 003 |
| [006](006-content-drafting-runs-on-the-maintainers-machine.md) | Accepted; 2026-10-09 | Agent-assisted content drafting runs on the maintainer's machine; CI holds no LLM key |
| [007](007-real-datasets-as-declared-inputs.md) | Accepted, amended; 2026-10-09 | Real datasets are declared inputs behind a feasibility gate, with small committed samples under a cap and no portal access in builds; extends ADR 002; extended by ADR 022 (the Part B products) |
| [008](008-courses-and-methods-over-stable-strands.md) | Superseded in part; 2026-10-09 | Courses by subject and cross-cutting methods as metadata facets over the existing strands, whose identifiers and addresses stay |
| [009](009-external-references-outside-verification.md) | Accepted; 2026-10-09 | Curated external references come from a register with selection evidence; link validity is a maintenance check outside verification |
| [010](010-coding-agent-exercises-on-the-learners-machine.md) | Accepted; 2026-10-09 | Coding-agent exercises run only on the learner's machine under a sandbox profile; the site verifies the code, never the agent; extended by ADR 022 (the Part B products) |
| [011](011-lean-exercise-stubs-outside-the-checked-library.md) | Accepted; 2026-10-11 | Lean exercise stubs live in `lean/Exercises/`, outside the checked library; their solutions are library modules and a check pairs them |
| [012](012-parallel-verification-jobs-behind-one-required-check.md) | Superseded in part; 2026-10-12 | Verification runs in parallel CI jobs that each run groups of the same checks, behind one required check that passes only when every job succeeded; supersedes decision 2 of ADR 003 and of ADR 005 |
| [013](013-eight-courses-and-the-reference-curriculum.md) | Accepted, amended; 2026-10-13 | The eight physics courses are strands with fixed identifiers, the reference curriculum is declared data that lessons fill by slot, the method paths are a facet of the slot, and the prerequisite graph is validated as a graph while previous and next stay a reading route; supersedes decision 4 of ADR 008; since the addendum of 2026-12-09 to decision 8 (Issue #708, accepted 2026-12-11), Previous and Next follow the curriculum order inside each course, method path, or Lean sequence, a capstone is the last slot, `autonomous-research` comes before `benchmarking`, and the new extension slot D14 holds `equations-from-noisy-trajectories`; the addendum of 2026-12-23 to decision 2 (Issue #676, accepted 2026-12-24, merge commit 721c16d0 of pull request #780): a Part B lesson lives in the strand of its primary subject, a product capstone page in `agents-llm`, and every existing address is kept |
| [014](014-verification-proportional-to-the-change.md) | Superseded in part; decisions 1 to 10 2026-10-15 | A pull request executes and checks the lessons whose input digest changed against the verified result of `main`, which is restored and never committed; a page's navigation and commit are regenerated on every build and a check is reused only from a base the same check produced; `main` verifies everything (decisions 1 to 10, accepted); decision 11, same-machine shards that one assembly turns into the one built site (F113), is not accepted and stays paused; amends ADR 002 and ADR 012 and is the record ADR 003 decision 6 and ADR 012 decision 8 require |
| [015](015-typical-pull-request-budget-of-twenty-minutes.md) | Accepted, amended; 2026-10-15 | The budget of a typical pull request with warm caches is 20 minutes, with 15 minutes as a non-blocking target; amends the budget row of ADR 003 decision 5, ADR 012 decision 8, and ADR 014 decision 7 |
| [016](016-learners-run-experiments-not-the-site-build.md) | Accepted, amended; 2026-10-15 | Learners run a lesson's experiment through a declared, tested entry point and are never instructed to rebuild or preview the website; the footer names the activity and keeps its anchor; supersedes the learner-facing reproduction contract of ADR 002 and the setup-page rule of F39 |
| [017](017-incremental-main-from-a-chain-of-verified-bases.md) | Accepted in part; decisions 7 and 8 2026-10-15 | Accepted: the three verification tiers (decision 7) and the removal of a check only with coverage evidence (decision 8). Still proposed and paused (decisions 1 to 6 and 9): a push to `main` may inherit a lesson's results from a chain of verified bases only with proof of validity for the current commit, fails closed, rebuilds and verifies the site, deploys exactly the verified artifact, and keeps an exceptional full run; states the weaker guarantee for the owner's decision; would supersede ADR 014 decision 11 |
| [018](018-scientific-atelier-asset-classes-and-the-course-atlas.md) | Superseded in part; 2026-10-17 | The scientific atelier is scoped CSS, shared templates, and self-hosted fonts on the Quarto baseline; every visual belongs to one of three asset classes (interface artwork, conceptual illustration, scientific result) with its source in the repository, superseding the blanket exclusion of decorative imagery and animation of F44, F64, and F25; the course atlas at the existing path address is generated from the curriculum file, the lesson front matter, and one validated map manifest, with three explicit edge types, planned content never linked or counted, and every lesson reachable without scripts; amends ADR 002 by one declared committed-artifact exemption (a provenance-registered authored interface-artwork SVG under `site/assets/`) and keeps lessons' conceptual illustrations code-drawn as a planning choice; extends ADR 013; decisions 2 to 4 superseded in part by ADR 021 |
| [019](019-agent-skills-audited-pinned-and-project-local.md) | Accepted, amended; 2026-10-17 | Agent skills are audited, pinned, project-local guidance of the development workflow at `.agents/skills/`, never a site, build, or CI dependency and never evidence; each third-party skill has a provenance record; the planner selects, the implementer evidences, the reviewer verifies, and a missing required skill fails visibly; extends ADR 006 and ADR 010; decisions 2 and 5 amended by ADR 023 (the project-owned Physics Teaching skill, not a visual skill, selected for a lesson's teaching) |
| [020](020-risk-proportionate-verification-and-review.md) | Superseded in part; 2026-10-19 | Three risk levels (the highest of the paths' minimum, the escalation triggers, and the assessment; raised freely, lowered only by the owner), one evidence lifecycle in the completion record (a gate per criterion, `pending` for later gates, `complete` only when every criterion is met or not applicable), review in proportion to the level (none at Level 1, a traceable chain of delta reviews with the disposition of every finding at Level 2, full every round at Level 3), owner approval verified at the merge gate by GitHub through a second identity that only the owner holds and never from an agent's assertion, intermediate partial runs of a Level 3 change as feedback that is never evidence, budgets as measurements for the owner's decision, and ADR 017 and F113 paused; amends process statements of ADR 002, 003, 005, 012, 014, and 015 and no invariant; the addendum of 2026-12-06 to decision 1 (Issue #676, accepted 2026-12-07): the descriptive module map `docs/modules/` is Level 1, its text written by hand states no decision, boundary, interface, or invariant, and a generated line that restates a docstring citing one is not the authoritative statement; the two addenda of 2026-12-23 (Issue #676, accepted 2026-12-24, merge commit 721c16d0 of pull request #780): the history folders `docs/roadmap-history/`, `docs/reviews/f160/`, and `docs/products-history/` are Level 3 paths (decision 1), and only the owner initiates and authorises a merge, possibly through `scripts/merge-feature.sh` (decision 3) |
| [021](021-quieter-site-two-layer-atlas-and-raster-interface-artwork.md) | Accepted, amended; 2026-10-30 | Visual assets classed by what they claim, with interface artwork on non-lesson pages allowed as a registered derived raster (WebP) from a script, an author, or an image model, committed and never rendered by the build, with no text, number, or formula in its pixels; the Course Atlas as twelve sequence cards with the open sequence's lessons beside them, in native exclusive disclosures with one small address module; Home as a landing page with a randomised hero from one data file; a four-item menu; no contribution form without a GitHub account (an open owner decision); supersedes ADR 018 decisions 2 to 4 in part and amends ADR 002's committed-artifact exemption; decision 3 amended by ADR 022 (a curriculum slot gains the key `extension` and the kind `product capstone`, still no description field) and by a dated note of 2026-11-11 (Issue #483, the owner's redesign: every sequence expands inline beneath its own row on every viewport, and the learning journey of F157 leaves the atlas); decision 4 amended by a dated note of the change cycle `textbook-layer` (requirements decision 43: the hero image picked from four Part A illustrations, Home's copy in the order identity, philosophy, curriculum, integrity, and two first-step actions; no new ADR); decision 4 amended again by dated notes of 2026-11-11 (Issue #481: the owner's fixed copy; Issue #482: one large fluid-dynamics hero, mirrored and faded in its file, in the HTML without a script) and of 2026-11-12 (Issue #487: the owner's double-pendulum illustration as the hero, wider and lifted under the copy, registered by its author and date); a note of 2026-11-13 under decision 2 (the owner's decision on Issue #487: the published hero image is under the site's content licence, CC BY 4.0, while its files still carry no licence entry in the register) |
| [022](022-part-b-method-paths-with-capstone-products.md) | Accepted, amended; 2026-11-02 | The revised Part B core takes new per-path labels (SA, MD, AE, RR) while an old label survives only as an extension slot with its meaning or retires and is never reused; extension slots are optional depth shown and counted apart from the 116 core slots; a method path's capstone is a `product capstone` slot filled by a lesson page that teaches a learner-run local product; products live in `pbc.products` and `products/` with a pinned starter, reach instruments only through the `pbc.instruments` contract with its safety envelope outside the model and three execution modes, and record evidence through the evaluator-owned `pbc.evidence` contract; CI verifies only the offline route, with each starter checked against the current tree and at its pin (a new starter's pin `pending`, its skip recorded, until the first pin bump after its feature merged); a product's replay traces live at its one fixture location `products/<product>/fixtures/` under ADR 002's replay-fixture conditions, and, amended on 2026-11-30 (Issue #642), its registered results at `products/<product>/results/registered/` with a manifest of checksums and a storage limit, and, amended on 2026-12-03 (Issue #662), a registered follow-up's at `products/<product>/results/followup-<issue>/` within the same limit, summed over every product and location, and, amended on 2026-12-06 (Issue #642), the later parts' at `products/<product>/results/registered-2a/` and `registered-2b/`, each with its own manifest, within the same limit; amends ADR 002's replay-fixture condition 2 (those further exempt locations only), ADR 013 decisions 3 and 5, and ADR 021 decision 3 (the curriculum file's slot keys only) and extends ADR 004, 007, and 010; the new extension label D14 (`law-discovery`, `equations-from-noisy-trajectories`) added by ADR 013's addendum of 2026-12-09 to decision 8 |
| [023](023-teaching-skill-and-derived-code-display-forms.md) | Accepted; 2026-11-14 | The project-owned `pbc-physics-teaching` skill joins the governed set under ADR 019 and is selected, or its non-use recorded, by the plan of every feature that writes or revises a lesson's teaching; code on a lesson page stays exact source by default, and may be an exact multi-range selection with visible omission markers and line numbers, a display that omits a docstring the prose states, a signature generated from the source at build time, or simplified teaching code the build executes exactly as shown against stated checks; reviewer-checked unexecuted code stays "not verified"; amends ADR 002 (item 1 of the display forms) and ADR 019 decisions 2 and 5 |
