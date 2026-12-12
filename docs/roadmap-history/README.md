# The history of the roadmap

These files are copies of `docs/roadmap.md` as it was at commit
953d714187cfc20ca937223f2beda2879960c095 (`main`, 2026-12-11), made before the
roadmap is rewritten to state the current state only (Issue #676, D2a and
D2b). Together they hold every line of the roadmap at that commit, each line in
exactly one file: the preamble, the nine sections "State at the change cycle
...", the overview, the eleven phase sections with every feature block, and
the sections after the phases.

The files are history. They are not maintained and not corrected: a statement
in them is what the roadmap said on that day, and a relative link in them was
written for `docs/`, not for this directory, so the path check of
`scripts/check-docs.sh` does not read them. The current state is in
[`docs/roadmap.md`](../roadmap.md).

Each file begins with two added lines, a heading and the line "Copied
unchanged from `docs/roadmap.md` at <commit>, lines a to b."; the rest is
byte-identical to those lines. `tests/unit/test_roadmap_history.py` checks
that form, that the files of one commit cover its lines once, that no
feature heading appears twice, and that the files below this directory, of
every type, a README excepted, are exactly the copies, each with the SHA-256
it was copied with, so that a changed, added, or removed file cannot pass as
an ordinary edit; it does not read Git (decision Q4 (a) of
2026-12-06). To repeat a copy:

```sh
base=953d714187cfc20ca937223f2beda2879960c095
{ printf '# Roadmap history: %s\n' "<title>"
  printf 'Copied unchanged from `docs/roadmap.md` at %s, lines %s to %s.\n' "$base" a b
  git show "$base:docs/roadmap.md" | sed -n 'a,bp'
} > docs/roadmap-history/<file>.md
```

To check every file against Git at once, compare
`tail -n +3 docs/roadmap-history/<file>.md` with
`git show "$base:docs/roadmap.md" | sed -n 'a,bp'`.

| File | Lines | Section |
|---|---|---|
| [preamble.md](preamble.md) | 1 to 32 | The title and the introduction |
| [state-1-physics-next-phase.md](state-1-physics-next-phase.md) | 33 to 67 | State at the change cycle `physics-next-phase` |
| [state-2-final-curriculum.md](state-2-final-curriculum.md) | 68 to 210 | State at the change cycle `final-curriculum` |
| [state-3-pbc-planning-change-four-workstreams.md](state-3-pbc-planning-change-four-workstreams.md) | 211 to 373 | State at the change cycle `pbc-planning-change-four-workstreams` |
| [state-4-scientific-atelier-atlas.md](state-4-scientific-atelier-atlas.md) | 374 to 517 | State at the change cycle `scientific-atelier-atlas` |
| [state-5-risk-proportionate-workflow.md](state-5-risk-proportionate-workflow.md) | 518 to 727 | State at the change cycle `risk-proportionate-workflow` |
| [state-6-site-navigation-and-atlas.md](state-6-site-navigation-and-atlas.md) | 728 to 870 | State at the change cycle `site-navigation-and-atlas` |
| [state-7-part-b-scientific-products-and-research.md](state-7-part-b-scientific-products-and-research.md) | 871 to 1071 | State at the change cycle `part-b-scientific-products-and-research` |
| [state-8-textbook-layer.md](state-8-textbook-layer.md) | 1072 to 1140 | State at the change cycle `textbook-layer` |
| [state-9-teaching-by-construction.md](state-9-teaching-by-construction.md) | 1141 to 1385 | State at the change cycle `teaching-by-construction` |
| [overview.md](overview.md) | 1386 to 1767 | Overview, product structure, MVP lesson list, MVP requirements coverage |
| [phase-01.md](phase-01.md) | 1768 to 2344 | Phase 1 — MVP |
| [phase-02.md](phase-02.md) | 2345 to 2563 | Phase 2 — After the MVP |
| [phase-03.md](phase-03.md) | 2564 to 4547 | Phase 3 — Next phase |
| [phase-04.md](phase-04.md) | 4548 to 6616 | Phase 4 — Final curriculum |
| [phase-05.md](phase-05.md) | 6617 to 7811 | Phase 5 — Four workstreams |
| [phase-06.md](phase-06.md) | 7812 to 8994 | Phase 6 — The scientific atelier and the course atlas |
| [phase-07.md](phase-07.md) | 8995 to 9421 | Phase 7 — The risk-proportionate workflow |
| [phase-08.md](phase-08.md) | 9422 to 10050 | Phase 8 — The quieter site and the two-layer atlas |
| [phase-09.md](phase-09.md) | 10051 to 11261 | Phase 9 — Part B: method paths that end in local scientific products |
| [phase-10.md](phase-10.md) | 11262 to 11964 | Phase 10 — The textbook layer |
| [phase-11.md](phase-11.md) | 11965 to 12923 | Phase 11 — Teaching by construction |
| [after-the-phases.md](after-the-phases.md) | 12924 to 13835 | Candidate mapping, the two slot mappings, and the closing sections |
