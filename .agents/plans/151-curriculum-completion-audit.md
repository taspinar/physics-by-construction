# Plan: F112, the curriculum completion audit (Issue #151)

Source: the plan in the Issue's comment of 2026-12-26 (the supervisor),
refined against the repository at `main` b62e25b8 by the implementing session.
The owner's two decisions stand there: one screen-reader pass for F112 and
F180, and all 127 lessons compared across machines with fourteen in detail.

**Level 3**: `docs/roadmap.md` is a protected path and gets a dated note. The
owner approves the exact commit.

Skills: none (no visual deliverable is produced)
Skills: none (no lesson's teaching is changed)

## Steps

1. **Classes**, `src/pbc/authoring/completion.py`: filled, gated, removed,
   outstanding, from the curriculum file, the front matter, the dataset cards,
   and the roadmap's slot mapping. A module of its own beside
   `pbc.authoring.roadmap`, which keeps its one job.
2. **Summary**, `docs/reviews/f112/completion.json`, and the generated region
   of `docs/release-readiness.md`, both checked for drift.
3. **Tests** for each rule, each with a case that fails.
4. **Substantive lessons**: the F160 register and the owner's acceptance.
5. **Additions, enhancements, and the six levels**: tables in
   `docs/reviews/f112/README.md`.
6. **Navigation and addresses**: `tools/audit/walk_site.py`.
7. **Reproduction**: `tools/audit/reproduce_lessons.py`, with
   `compare_with_page` of the site checks. The fourteen lessons and their
   reasons are `DETAILED` in that file.
8. **Labs**: card, licence, dossier, and evidence, checked by step 2's command.
9. **Screen reader**: `docs/reviews/f112/screen-reader-checklist.md`.
10. **Report** in `docs/release-readiness.md`, and the roadmap's note.

## What the refinement settled

- **How a gate names its slot.** No dataset card has a defer or a reject, so
  nothing said which slot such a card gates. A card with that decision may now
  carry `decision.slot` (`docs/datasets/README.md`).
- **How a removal shows.** The roadmap's row says "Removed by requirements
  decision N", and that decision names the slot. The schema of the curriculum
  file is unchanged.
- **The audited commit** is b62e25b8. This branch changes no lesson, card, or
  curriculum file, and `--commit` refuses a commit whose sources differ.
- **Byte identity across machines is not to be expected.** The trial shows that
  every page names a stylesheet whose name differs between macOS and Linux, and
  that the PNG encoder writes other bytes for equal pixels. The tool says so per
  lesson and keeps the strict class; it normalises nothing away.
- **Widget data** is not shown digit by digit. It counts as equal within a
  relative 1e-9, a tolerance set before the first run.

## Waiting for others

- The supervisor: the run over 127 lessons, the fourteen in detail, the walk of
  the audited site, and the full verification.
- A person: the screen-reader pass.
- The owner: the note in `docs/roadmap.md` (`finish-planning.sh --amend`) and
  the approval of the exact commit.
