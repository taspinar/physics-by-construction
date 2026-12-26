# Plan 804: the time limit of the CI job `code` at 90 minutes

Issue #804, decision of the owner of 2026-12-26. Level 3: `.github/workflows` is protected.

1. `.github/workflows/ci.yml`: `timeout-minutes` of `code` from 60 to 90, with the measurement in its comment; the comment of `build` that names the limit of `code`.
2. `tests/integration/test_ci_workflow.py`: the agreed limit.
3. `docs/process.md`: the limit in the list of jobs, under "Budgets", and in the note on job timeouts.

Not changed: every other job and limit; the planning documents that name the 60 minutes (the Issue says why); the division of the unit tests.

Checks: the workflow test, the documentation check, the full verification by the review script, CI.

Skills: none (no visual deliverable, no lesson changes)
