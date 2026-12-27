# Plan 814: the technical leftovers before 1.0

Issue #814, with #813, #723, and the updates of the pull requests #769 and #770. Level 3: `scripts/lib/`, `scripts/*-feature.sh`, `scripts/check-guardrails.sh`, and `.github/workflows` are protected; the triggers are "verification guarantees" and "dependency selection".

The three parts touch no file in common, so each can be a commit of its own or be taken out by its paths.

## Part 1: the fingerprint (#813)

Files: `scripts/lib/fingerprint.sh`, `scripts/review-feature.sh`, `tests/fingerprint-test.sh`.

1. `fingerprint_worktree` copies the index with `cp -p`, so Git still sees which entries may have changed in the second in which the index was written.
2. The copy `index.before` in `scripts/review-feature.sh` is not affected: it is compared with commits and read for its blobs, never with the times of the working files, and the approval requests added to it are not in it before. A comment there records this.
3. The test gives the file, before and after a same-size edit, and the index one old time, and tells Git not to use the change time, which cannot be set. The case is then certain and not a matter of timing.

## Part 2: the outdated amendment (#723)

Files: `scripts/lib/planning.sh`, `scripts/check-guardrails.sh`, `scripts/finish-feature.sh`, `tests/guardrails-test.sh`, `tests/finish-feature-test.sh`, `docs/development.md`, `docs/process.md`.

The options of #723:

- **(a), chosen: refuse the branch before the merge.** When a branch changes the approval, the recorded fingerprint must be that of the documents as they are now. `planning-drift` (locally and in CI) and `finish-feature.sh` use the same function, `planning_branch_approval_status`, and name the way to refresh the amendment.
- (b), accept a commit whose tree differs from the recorded one only in the architecture and the ADRs: rejected. The recorded tree is an object that a clone does not have after a squash merge, so the answer would depend on the machine. It would also loosen the reading of the approval.
- (c), report a stale approval on `main`: rejected as the repair. It comes after the merge, when only a full re-approval helps, and it would turn `main` red for later work.

`planning_approval_status` is unchanged, so what makes an approval stale is as strict as before.

What stays open: CI checks the merge of the branch with `main` as it was when CI ran. An ADR change merged to `main` after that run is not seen, unless the branch is brought up to date.

## Part 3: the dependency updates (#769, #770)

Files: `.github/workflows/ci.yml`, `pyproject.toml`, `uv.lock`.

- `actions/upload-pages-artifact` 5.0.1, pinned by its commit, compared with the tag of the action's repository.
- pyyaml 6.0.5, openai 3.74.1, anthropic 2.23.0, ruff 0.17.8, playwright 1.66.1, axe-playwright-python 0.1.10, and the lock file of #770. One more package moves: truststore from 0.10.4 to 0.10.5, because anthropic 2.23.0 requires at least 0.10.5.

## Checks

The workflow self-tests, ten runs of `tests/risk-level-test.sh`, the tests of the CI workflow, Ruff, the agent clients with the new SDKs, and the browser check. No tier of `./scripts/verify.sh` in the session (the Issue); the supervisor runs the full one.

Skills: none (no visual deliverable; no lesson's teaching changes)
