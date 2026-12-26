# `pbc.authoring`

The helpers lesson pages use to show material by reference (ADR 002), and the
generators of the site's pages: the learning path and the atlas, the lesson
headers, the evidence map, the glossary, the introductions, and Home. Their
use is described in [the authoring guide](../authoring.md); the digest, the
selection, and the execution store are specified in [ADR
014](../decisions/014-verification-proportional-to-the-change.md) and [ADR
017](../decisions/017-incremental-main-from-a-chain-of-verified-bases.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.authoring`: Helpers lesson pages use to display material by reference.
- `pbc.authoring.atlas`: The course atlas: its manifest, what the build derives from it, and the navigation page of inline expanding courses (ADR 018 decision 3, ADR 021 decision 3 as amended on 2026-11-11; F125, F133, Issue #483).
- `pbc.authoring.completion`: The completion audit: the class of every core slot, and what may be declared.
- `pbc.authoring.context`: Context-dependent presentation of a page (ADR 014 decision 9).
- `pbc.authoring.datalab`: The data card of a measured-data lab, rendered on the page (ADR 007).
- `pbc.authoring.design`: The colours of the site, defined once.
- `pbc.authoring.diagrams`: Helpers that draw conceptual diagrams: arrows, labelled boxes, and curves.
- `pbc.authoring.digest`: The input digest of a lesson (ADR 014 decision 1).
- `pbc.authoring.educators`: Instructor packs: the part of a pack that is read from the repository.
- `pbc.authoring.evidence`: The evidence map: every typed claim of the site with its evidence.
- `pbc.authoring.excerpt`: Display the source of a function or class of `pbc` by reference.
- `pbc.authoring.excerpt_check`: Check the selections by lines of the lesson pages without a build.
- `pbc.authoring.exercises`: Lean exercises: stubs outside the checked library, solutions inside it.
- `pbc.authoring.figure_credits`: The caption of a figure that declares its provenance (Issue #524).
- `pbc.authoring.glossary`: The glossary and the "Before you begin" block of a lesson.
- `pbc.authoring.graph`: The prerequisite graph of the learning path, as one inline SVG.
- `pbc.authoring.home`: The generated home page (F134, ADR 021 decision 4; F158, requirements decision 43 and the amendment of decision 4): the hero, then the four sections of the Home copy file in the order identity, educational philosophy, curriculum, and integrity.
- `pbc.authoring.identity`: The project's identity text: the one source of the attribution wording.
- `pbc.authoring.improvement`: Suggest an improvement: links to the issue forms, with the page pre-filled.
- `pbc.authoring.introductions`: The introduction of a course or a method path (F156, requirements decision 43, `docs/architecture.md` "The textbook layer").
- `pbc.authoring.journey`: The learning journey (F157, requirements decision 43, `docs/architecture.md` "The textbook layer").
- `pbc.authoring.lean`: Display Lean proofs by reference, and state what compiled them.
- `pbc.authoring.modules`: The module map: one generated line per module of `src/pbc/`, per package.
- `pbc.authoring.pages`: Which built pages differ from the base (ADR 014 decision 3).
- `pbc.authoring.path`: The learning path: every lesson of the site in order.
- `pbc.authoring.previews`: The small preview of every lesson (F63).
- `pbc.authoring.progress`: What the pages hand to the learner-state script, and the export of the learning path.
- `pbc.authoring.provenance`: The provenance of a chain of verified bases (ADR 017 decisions 1, 2, 3, and 5), specified and prototyped by F120.
- `pbc.authoring.repository`: The repository a page is built from: its location, address, and commit.
- `pbc.authoring.reproduce`: The content of a lesson's last section: how to run its experiment.
- `pbc.authoring.roadmap`: The slot counts of the roadmap, generated from the curriculum file and the lessons.
- `pbc.authoring.route`: The route of a change, for "How we verify the science" (Issue #469).
- `pbc.authoring.selection`: The selection of a verification run against a base (ADR 014 decisions 2-5).
- `pbc.authoring.store`: The execution store of a site build (ADR 014 decisions 3, 6 and 9).
- `pbc.authoring.tables`: Numeric results as semantic tables.
- `pbc.authoring.verify`: The worked examples of "How we verify the science" (F134, ADR 021 decision 5).
- `pbc.authoring.website`: The website project a page belongs to.
- `pbc.authoring.widgets`: Embedding an interactive widget in a lesson page.
<!-- end generated: modules -->
