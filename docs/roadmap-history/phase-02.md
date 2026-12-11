# Roadmap history: Phase 2 — After the MVP
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 2345 to 2563.
## Phase 2 — After the MVP

These features are in scope for the project and out of scope for the MVP.
Their descriptions are deliberately coarser. Revalidate each against the
architecture and the requirements before creating its Issue.

### F11 — Agent-based modelling strand: first lesson

**Goal.** Open the agent-based modelling strand: many simple interacting
agents, no LLM, and behaviour that emerges from local rules.

**User-visible outcome.** The first lesson of the `agents-abm` strand is
published, and the strand appears in the learning path.

**In scope.**

- One lesson that builds a multi-agent simulation on the mechanics course,
  default topic: many colliding particles in a box, from pairwise collisions
  to pressure and the velocity distribution.
- The `pbc` code it needs, with unit tests, and seeded randomness so the
  build stays deterministic.

**Out of scope.** LLM agents. A general agent-based modelling framework or a
third-party one, unless the plan justifies it. Statistical mechanics beyond
what the lesson needs.

**Dependencies.** F03, F06. The requirements name this lesson the first
follow-up after the MVP.

**Acceptance criteria.**

1. The lesson is published in the `agents-abm` strand in the F02 format and
   passes all lesson and built-site checks within the per-lesson budget.
2. All randomness is seeded and two builds are byte-identical.
3. Unit tests check at least one emergent quantity against its theoretical
   value within a stated statistical tolerance.
4. The lesson states its modelling assumptions and how agent-based modelling
   differs from the LLM agents strand.

**Risk.** Medium. Many-particle simulations can exceed the 30 second lesson
budget; the problem size must be chosen for it.

**Detailed implementation plan expected.** Yes, short.

### F12 — Content proposal workflow through GitHub Issues

**Goal.** Let outside contributors and agents propose new content, have it
assessed, and have it drafted and merged through reviewed pull requests.

**User-visible outcome.** A contributor opens a lesson proposal Issue from a
form, receives an assessment against published criteria, and an accepted
proposal becomes a drafted lesson in a pull request that passes the same
verification as any lesson.

**In scope.**

- Issue form for lesson proposals and published assessment criteria (fit to
  the learning path, prerequisites, verifiability by code or proof, scope).
- A documented path from accepted proposal to drafted lesson, reusing the
  repository's existing Issue, plan, implement, and review scripts where they
  fit.
- Agent-assisted drafting, with the decision on where the agent runs and
  whether CI may hold an LLM key (unresolved question 2 of the requirements)
  taken by the human during planning. The requirements recommend the
  maintainer's machine first.
- Contribution licence terms applied to proposals and drafts.

**Out of scope.** Automatic merging. Any change that gives fork pull requests
secrets or write permissions. Public discussion features beyond Issues.

**Dependencies.** F10.

**Acceptance criteria.**

1. A proposal can be opened from an Issue form and is assessed against
   written criteria, with the outcome recorded on the Issue.
2. An accepted proposal reaches `main` only through a reviewed pull request
   that passes `verify`.
3. The human's decision on LLM credentials in CI is recorded. If CI holds a
   key, a new ADR records the threat model and workflows on fork pull
   requests still receive no secrets; if not, no workflow references an LLM
   secret.
4. Agent-drafted content is identified as such in its pull request.
5. The workflow is documented for contributors and for the maintainer.

**Risk.** High if a credential is introduced into CI, otherwise Medium.
Workflows triggered by Issues or by fork pull requests are a common source of
secret exposure and need security-focused review.

**Detailed implementation plan expected.** Yes.

### F13 — Self-check quizzes and browser-local progress

**Goal.** Give learners machine-readable self-checks and a record of their
progress that never leaves their browser.

**User-visible outcome.** Lessons offer self-check questions with immediate
feedback. The learning path shows which lessons the learner has completed. A
control clears all stored state.

**In scope.**

- A self-check question format authored in lessons, with answers and
  feedback, that degrades to the existing exercise-with-solution pattern
  without JavaScript.
- Progress and self-check results stored in browser local storage under a
  versioned, site-specific key, keyed by stable lesson IDs.
- A visible explanation of what is stored and a clear-data control.
- A machine-readable export of the learning path in the built site for
  client-side use.

**Out of scope.** Accounts, sync, export to any server, grading or
certification, recommendations (F14).

**Dependencies.** F03, F07, F10.

**Acceptance criteria.**

1. Completing a self-check updates the learner's progress, which persists
   across page loads in the same browser and is removed by the clear-data
   control.
2. A built-site test shows that no network request carries learner state and
   that no cookie is set.
3. With JavaScript disabled, every self-check is still usable as an exercise
   with a visible solution.
4. A change to the stored data format migrates or safely discards old data,
   shown by a test.
5. Self-check and progress controls are operable by keyboard and pass the
   automated accessibility scan.

**Risk.** Medium. This is the first feature that stores anything in the
browser, so the privacy invariant needs a direct test.

**Detailed implementation plan expected.** Yes.

### F14 — Adaptive recommendations

**Goal.** Recommend the next lesson or extra exercises from the learner's
local self-check results.

**User-visible outcome.** The learning path and lesson pages suggest what to
do next, with the reason for each suggestion, computed entirely in the
browser.

**In scope.**

- Recommendation rules that use only the path's prerequisite graph and the
  locally stored results.
- An explanation of each recommendation and a way to ignore it.

**Out of scope.** Any server-side or LLM-based recommendation. Learner
modelling beyond the stored self-check results. Analytics.

**Dependencies.** F13.

**Acceptance criteria.**

1. Given a fixed stored state, recommendations are deterministic and covered
   by tests of the rules.
2. Each recommendation states why it was made.
3. A built-site test shows that computing recommendations makes no network
   request.
4. Without stored state or without JavaScript, the site shows the plain
   learning path with no error.

**Risk.** Medium. The value of the feature depends on recommendation quality,
which tests cannot establish; plan a review with real use.

**Detailed implementation plan expected.** Yes.

### F15 — Second course on the three-pillar path

**Dropped by the change cycle `final-curriculum` (2026-10-12; ADR 013
decision 7).** F15 was never started and has no Issue. Its goal, a course
beyond mechanics, is delivered by F62 (the eight courses and the reference
curriculum) and by the first lesson feature of each course (F70, F71, F72,
F73, F89, F91, F94), each with the human's approval of the lesson list in
its Issue, as this block asked. Its rule that a course contains an agent
lesson and a Lean lesson is not carried: the method paths are a view over
the courses, and proofs are added where they add physics insight. The ID
F15 is never reused. The block below is kept as approved, as history.

**Goal.** Grow beyond mechanics with a second course that again spans
simulation, agents, and proof.

**User-visible outcome.** A second course appears in the learning path, with
its own ordered lessons and prerequisites on the mechanics course.

**In scope.**

- The human chooses the course topic and approves its lesson list in the
  Issue (candidates: oscillations and waves, Lagrangian and Hamiltonian
  mechanics, statistical physics).
- Lessons in the existing format, including at least one agent lesson and one
  Lean lesson.
- Any extension of the learning path model needed to show more than one
  course.

**Out of scope.** Changes to the pipeline or lesson format beyond what a
second course strictly needs. A language other than English.

**Dependencies.** F10. F12 is not required, but the course may be the first
user of that workflow if it exists.

**Acceptance criteria.**

1. The approved lesson list is recorded in the Issue before drafting starts.
2. Every lesson of the course passes the same checks as the mechanics course,
   and total verification stays within the CI budget or the over-budget
   response of ADR 003 has been applied.
3. The learning path shows both courses with correct prerequisites.
4. The course contains at least one agent lesson and one Lean lesson.

**Risk.** Medium. Execution time grows with every lesson; this course is the
most likely point at which the single verify job must be split.

**Detailed implementation plan expected.** Yes, starting with a course
outline; the course will likely be delivered as several Issues.

