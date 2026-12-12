# The findings register of the F160 assessment

`register-all.csv` is the one register: one row per finding of the
assessment of 2026-12-09 (the four `register-*.csv` files are its sources,
kept unchanged). The records it points to are the group files one level
up; a row's `note` says where its finding stands. The register holds no
copy of a finding's text beyond a short weakness and action.

Columns added for progress:

- `status`: `proposed` (a disposition awaits the owner: the escalations);
  `accepted` (the owner accepted the triage, 2026-12-09); `planned` (in a
  plan or a batch of a named Issue); `implemented` (in a pull request);
  `verified` (the pull request passed its review and verification);
  `closed` (merged, or rejected, or a duplicate); `deferred` (after 1.0).
- `issue`, `pr`: the Issue and the pull request that carry the correction.
- `status_note`: one short remark (why rejected; solved centrally by
  which pull request).

Rules: a row changes status only on an event (a plan, a pull request, a
review, a merge). After a central correction merges (Issues 707, 675,
674), every row it solves is closed with that pull request, and lesson
rows that were instances of it are closed with the note "solved
centrally", so that no batch corrects them again. `routing-check.csv`
records the check of the rows that touch code, outputs, equations or
assumptions; its result is applied to `route`.
