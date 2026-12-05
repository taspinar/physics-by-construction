# Plan: F163, the introductions of the method paths (Issue #674)

Source: `docs/roadmap.md`, F163; Issue #674 (criteria 1 to 4 of F159 for
the three paths, and the re-read of the law-discovery introduction); the
model of F159 (#519) and F162 (#538): `site/introductions/*.yaml` and the
thin page sources `site/courses/<id>/index.qmd`. Written by the
implementer at the start of part 1 (the Issue expects a short plan and none
existed).

Skills: none (text in the template of F156; no new visual, as F159).
Skills: none (pbc-physics-teaching not applicable: no lesson's teaching
changes; an introduction only).

Content-stable: the Issue body (the owner's text of 2026-12-05) records
that `reasoning` and `autonomous-research` are content-stable, their path
features and the capstones F145 (#614) and F155 (#619) closed.

## Part 1: `reasoning` and `autonomous-research`

1. `site/introductions/reasoning.yaml` and
   `site/introductions/autonomous-research.yaml`, every section of decision
   43, written from the curriculum file and the front matter, descriptions,
   and "what kind of evidence" paragraphs of the published lessons on main:
   every lesson named by `{slot:...}`, no count, no number or result that a
   lesson does not show. Each names its product capstone ({slot:SA9},
   {slot:RR8}) as the culmination and states the kind of evidence the path
   produces; neither presents an AI result as a discovery (the capstones'
   agent routes and reviewer are scripted placeholders, and the pages say so).
2. `site/courses/reasoning/index.qmd` and
   `site/courses/autonomous-research/index.qmd`, copies of the thin source.
3. `tests/unit/test_introductions.py`: `BATCH_4` joins `INTRODUCED`, so
   every parametrized test covers the two new introductions; header tests
   for a lesson of each path; a test that each introduction names its
   product capstone and says that an agent's result is not a discovery. The
   one case that used `reasoning` as a sequence without an introduction
   keeps its assertion and is given the set without `reasoning`, as the
   astrophysics case of F162 was (no assertion changes; Level 2).
4. Lessons: none revised.
5. Verification: `./scripts/verify.sh --base` (the headers of every lesson
   of the two paths change); a run that selects every lesson is stopped and
   recorded as `pr_ci` pending (the Issue's session rules).

## Part 2 (not started; waits)

The introduction of `benchmarking` after F151 (#667) is complete, and the
re-read of `site/introductions/law-discovery.yaml` after F148 (#642) is
complete, with its corrections, or none, recorded. Part 2 updates this plan.
