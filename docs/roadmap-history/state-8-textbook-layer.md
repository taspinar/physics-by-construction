# Roadmap history: State at the change cycle `textbook-layer`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 1072 to 1140.
## State at the change cycle `textbook-layer`

Checked on 2026-11-04 at the base commit `fc6da35` of the planning branch
`planning/textbook-layer`, against the repository, `gh issue list --state
all`, `gh pr list`, and `git worktree list`. The files are the truth, this
section is their summary at that commit. The change request adds a
textbook layer on top of the curriculum (requirements decision 43, with
the amendment notes on decisions 40 and 41); it takes no new ADR, and
ADR 021 decision 4 carries a dated amendment note. Its features are F156
to F163 (the roadmap's last identifier before this cycle is F155).

- **Delivered and unchanged.** F114 (Issue #181) is closed; F132 (#337) is
  closed; F133, F134, and F135 are merged (pull requests #351, #361, and
  #365), and their Issues #338, #339, and #340 are still open. Nothing of what they delivered is reopened; F132
  to F134 carry a dated note naming the textbook feature that changes
  their pages after them. F137 (#359) is closed.
- **Without an Issue, changed in place.** F115, F116, and F127 have no
  Issue. F116 gains the two rubric additions; F127 loses the course
  openings (its title, goal, outcome, scope, and criterion 2 are brought
  in line, with a dated note). F115 is unchanged and runs on its own
  course.
- **F136 (Issue #370)** was created on 2026-11-04; its worktree
  `feature/370-part-b-curriculum-migration` has no commit beyond `main`.
  It re-slots and retitles the law-discovery path and changes
  `site/curriculum.yaml`, `site/atlas.yaml`, and `pbc.authoring`, the
  files F156 needs. The owner decided on 2026-11-04, in this planning,
  that F156 starts after F136 is merged and is never in flight with it,
  so the pilot introduction of the law-discovery path is written once,
  against the re-slotted path under its new title.
- **The batches of the remaining introductions.** The workflow creates one
  Issue per identifier (`scripts/create-feature-issue.sh` accepts only
  `F<digits>`), and a partial pull request stays a draft. The owner
  decided on 2026-11-04, in this planning, that each batch takes its own
  identifier now: F159, F161, and F162 for the seven other courses, F163
  for the three other method paths; F160 keeps the book review the change
  request gave it, and takes its identifier now (the change request's
  open point 3).
- **Content stability at `fc6da35`** (filled slots of the curriculum file):
  mechanics 16 of 17, thermodynamics 10 of 12, waves 8 of 9,
  electromagnetism 7 of 9, fluids 7 of 10, quantum 6 of 8, astrophysics 8
  of 10, materials 4 of 6; the paths before F136: reasoning 6 of 9,
  law-discovery 13 of 13, benchmarking 2 of 5, autonomous-research 1 of 6.
  Ninety-four lesson directories in eleven strands, as at the previous
  cycle.
- **The hero's four illustrations** are in the provenance register as the
  atlas files of mechanics (the double pendulum, script
  `tools/illustrations/double_pendulum_atlas.py`), fluids (the vortex
  street, `tools/illustrations/generate_fluid_dynamics.py`), thermodynamics
  (the hot and cold gas, `tools/illustrations/render_hot_cold.py`), and
  astrophysics (the exoplanet transit, registered by its author and date,
  with no script). The change request calls the four "computed"; the
  requirements (the "Home page" bullet and decision 43) call them existing
  Part A illustrations, interface artwork of decision 41 already in the
  provenance register, and the exoplanet transit's register entry names no
  script, so F158 keeps each hero file's origin as its master's entry
  records it and does not claim a script that does not exist. No hero-size file exists yet; the current
  hero image is the two constellations of F134.
- **The material of the change request** (the audit of the 94 lessons and
  the proposal of 2026-11-03) is not in the repository: the folder
  `docs/changes/textbook-layer/` does not exist at `fc6da35`. This
  planning relies only on the change request and the requirements; the
  audit's per-lesson suggestions are hypotheses, not defects, and its two
  corrections are Issues #367 and #368, outside this cycle.
- **No conflict with the requirements** was found. One wording difference
  is resolved by source precedence: the change request lets "What you can
  learn" show "at most one or two examples", and the requirements (owner's
  answer, 2026-11-04) say at most one representative published lesson per
  part, or none; F158 follows the requirements.

