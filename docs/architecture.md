# Architecture

Physics by Construction is a static educational website whose every code
listing, figure, proof, and real-data result is produced or checked by the
same pipeline that publishes it. This document describes the architecture as
the MVP delivered it, the extensions the next phase added, and what the
final curriculum adds, and the boundaries every feature must respect.

- Source of product scope: `docs/PROJECT_REQUIREMENTS.md` (approved
  2026-10-06, re-approved with the change cycle `physics-next-phase` on
  2026-10-09, with the change cycle `final-curriculum` on 2026-10-12,
  with the change cycle `pbc-planning-change-four-workstreams` on
  2026-10-15, with the change cycle `scientific-atelier-atlas` on
  2026-10-17, with the change cycle `risk-proportionate-workflow` on
  2026-10-19, with the change cycle `site-navigation-and-atlas` on
  2026-10-30, with the change cycle
  `part-b-scientific-products-and-research` on 2026-11-01, with the
  change cycle `textbook-layer` on 2026-11-04, and with the change cycle
  `teaching-by-construction` on 2026-11-13).
  Where this document and the requirements disagree, the requirements win
  and the disagreement is a defect in this document.
- Decisions with a durable record: `docs/decisions/001` to `023`; ADR 017
  is proposed, not accepted, and paused (see "Verification simplification
  under review"); ADR 018 (the atelier, the asset classes, and the atlas)
  and ADR 019 (the agent skills) were accepted with the planning of the
  change cycle `scientific-atelier-atlas` (see "The scientific atelier");
  ADR 020 (risk-proportionate verification and review) is proposed with
  the change cycle `risk-proportionate-workflow` and accepted when its
  planning is approved (see "The verification matrix and the
  risk-proportionate workflow"); ADR 021 (the quieter site, the two-layer
  atlas, and raster interface artwork on non-lesson pages) is proposed
  with the change cycle `site-navigation-and-atlas`, accepted when its
  planning is approved, and supersedes ADR 018 decisions 2 to 4 in part
  (see "The quieter site"); ADR 022 (Part B as four method paths with
  core and extension slots and product capstones, the learner-run local
  products, the instrument contract, and the evidence contract) is
  proposed with the change cycle `part-b-scientific-products-and-research`,
  accepted when its planning is approved, and amends ADR 013 decisions 3
  and 5 and, in its one rule that the curriculum file gains no field, ADR
  021 decision 3 (a slot gains the key `extension` and the kind `product
  capstone`, still no description field; see "Part B: method paths that
  end in local scientific products"). The change cycle `textbook-layer`
  takes no new ADR: its decision (requirements decision 43) is content
  and presentation inside ADR 018 and ADR 021, and ADR 021 decision 4
  (the hero image and the copy of Home) carries a dated amendment note
  (see "The textbook layer"). ADR 023 (the project-owned Physics Teaching
  skill in the governed set, and the exact selections, generated
  signature, and executed teaching code among the display forms) is
  proposed with the change cycle `teaching-by-construction`, accepted
  when its planning is approved, and amends ADR 002 (item 1 of the
  display forms) and ADR 019 decisions 2 and 5 (see "Teaching by
  construction").
- Planning base commits: `502ced0` for the bootstrap planning, when the
  repository held only the workflow template; `2f011ea` for the change cycle
  `physics-next-phase` (`docs/changes/physics-next-phase.md`), when F01 to
  F12 were delivered and the site published eleven lessons in four strands;
  `0580b3a` for the change cycle `final-curriculum`
  (`docs/changes/final-curriculum.md`), when the site published twenty-two
  lessons in the same four strands and F58 had just been delivered;
  `0c958c8` for the change cycle `pbc-planning-change-four-workstreams`
  (`docs/changes/pbc-planning-change-four-workstreams.md`), when the site
  published thirty-two lessons in six strands, F61 was delivered and
  measured, and F113 had been paused; `b4baed1` for the change cycle
  `scientific-atelier-atlas` (`docs/changes/scientific-atelier-atlas.md`),
  when the site still published thirty-two lessons, F117 had just merged
  (pull request #205, 2026-10-17), and the first run on `main` after it
  had failed on a stochastic unit test (Issue #206); `36e9d3b` for the
  change cycle `risk-proportionate-workflow`
  (`docs/changes/risk-proportionate-workflow.md`), when the site published
  thirty-eight lessons in seven strands, F117, F119, F120, and F122 were
  delivered, F123 had started, and every push to `main` still executed
  every lesson; `c94c045` for the change cycle `site-navigation-and-atlas`
  (`docs/changes/site-navigation-and-atlas.md`), when the site published
  ninety-one lessons in eleven strands, F123 to F126 were merged with the
  owner's rendered pass outstanding, and F127 had not started;
  `cd69524` for the change cycle `part-b-scientific-products-and-research`
  (`docs/changes/part-b-scientific-products-and-research.md`), when the
  site published ninety-four lessons in eleven strands, twenty-two of them
  in Part B slots and one more Part B lesson without a slot, F98 had just
  merged, and F133 was open as pull request #351; `fc6da35` for the
  change cycle `textbook-layer` (`docs/changes/textbook-layer.md`), when
  the site still published ninety-four lessons in eleven strands, F132 to
  F135 and F137 were merged, and F136 had its Issue (#370) but no commit;
  `2c411ac` for the change cycle `teaching-by-construction`
  (`docs/changes/teaching-by-construction.md`), when the site published
  one hundred and nine lessons in eleven strands, every Part A slot was
  filled (81 of 81) and 17 of the 34 Part B core slots, F136 to F138,
  F156 to F158, and the measured-data labs were merged, and the planning
  had just been re-approved (#511).
  `docs/roadmap.md` orders the remaining work.

Sections marked **(next phase)** describe what the change cycle
`physics-next-phase` added; most of it is delivered, and the marker names
the feature that built it. Sections marked **(final curriculum)** describe
what the change cycle `final-curriculum` adds; sections marked **(four
workstreams)** describe what the change cycle
`pbc-planning-change-four-workstreams` adds; sections marked
**(scientific atelier)** describe what the change cycle
`scientific-atelier-atlas` adds; sections marked **(risk-proportionate
workflow)** describe what the change cycle `risk-proportionate-workflow`
adds to the development workflow, which touches no page of the site;
sections marked **(site navigation)** describe what the change cycle
`site-navigation-and-atlas` changes; sections marked **(Part B
products)** describe what the change cycle
`part-b-scientific-products-and-research` adds; sections marked
**(textbook layer)** describe what the change cycle `textbook-layer`
adds; sections marked **(teaching by construction)** describe what the
change cycle `teaching-by-construction` adds. Each names the roadmap
feature that builds it; until that feature is delivered the section is a
target, not a description of the repository.

## System context

### Users

| Role | Interaction with the system |
|---|---|
| Learner (anonymous, advanced) | Reads the published site; clones the repository to run and modify a lesson's experiment with Git and the pinned Python environment alone, to replay an agent lesson or run it live with their own API key, to check proofs with the optional Lean toolchain, and, in the labs, to re-run a measured-data analysis from a committed sample or a documented download. Never instructed to rebuild or preview the website (ADR 016, F117). |
| University educator (next phase) | Downloads a published lesson's instructor pack, adapts it under the content licence, cites the project, and reports improvements through Issues. Never a mailing list. |
| Maintainer/author (with AI agents) | Writes lessons, code, proofs, and dataset cards in the repository; researches external references at edit time; merges through pull requests gated by CI. For visual and scientific-illustration work the agents follow the audited, pinned skills of ADR 019 (scientific atelier): guidance, never evidence. |
| Outside contributor | Proposes content, corrections, and datasets through GitHub Issues and reviewed pull requests (F12, extended by F57). |
| Learner building a Part B product (Part B products, ADR 022) | Copies a path's version-pinned starter from `products/<product>/starter/` into their own project, through the guided route with a pinned Agentic Coding Template revision or the equivalent manual route; builds and runs the product on their own machine against the deterministic simulator, recorded data, or, optionally, their own low-voltage instrument; exports raw data, a report, and an evidence package. Nothing of it reaches the site, the build, or CI. |

There are no signed-in or administrator roles and no server that could hold
them.

### System boundary

```mermaid
flowchart LR
  subgraph repo["Repository (single source of truth)"]
    lessons["Lesson pages<br/>site/"]
    pycode["Lesson code + tests<br/>src/pbc, tests/"]
    lean["Lean project<br/>lean/"]
    widgets["Widgets<br/>site/widgets/"]
    data["Dataset cards + samples<br/>data/ (next phase)"]
    refs["Reference register<br/>site/references.yaml (next phase)"]
  end
  subgraph ci["GitHub Actions"]
    verify["verify<br/>./scripts/verify.sh"]
    deploy["deploy job<br/>main only"]
  end
  pages["GitHub Pages<br/>static site"]
  learner["Learner's browser"]
  local["Learner's machine<br/>clone + pinned toolchains"]
  llm["LLM provider API"]
  coding["Coding agent<br/>(learner's account)"]
  portals["Open-data portals"]
  external["Curated external pages"]
  leanweb["Lean web editor"]

  repo --> verify --> deploy --> pages --> learner
  repo -. clone .-> local
  local -- learner's own key --> llm
  local -- learner's own account --> coding
  local -. documented download .-> portals
  local -. optional, local only .-> instrument["Learner's instrument<br/>(Part B products)"]
  learner -. outbound link .-> leanweb
  learner -. outbound link .-> external
  learner -. outbound link .-> portals
```

Inside the boundary: the repository, the verification and build pipeline, and
the published static artifact.

Outside the boundary, with the direction of dependency:

| External system | Used by | Nature |
|---|---|---|
| GitHub (repository, Issues, pull requests, Actions, Pages) | Maintainer, CI, hosting | Required. |
| Python package index | CI and local builds | Required at install time; versions and hashes come from `uv.lock`. |
| Lean toolchain releases, Mathlib, and the Mathlib build cache | CI and local builds | Required at install time; versions come from `lean/lean-toolchain` and `lean/lake-manifest.json`. |
| Quarto release binaries | CI and local builds | Required at install time; version comes from `uv.lock` (see ADR 001). |
| Playwright browser builds and, on Linux, the distribution's package repository | CI and local builds | Required during the one-time setup; the browser build is fixed by the Playwright version in `uv.lock`. |
| LLM provider API | Agent lessons, on the learner's machine only | Never contacted by the site or by CI. |
| Coding agents (for example Claude Code, Codex) (next phase) | Coding-agent exercises, on the learner's machine with the learner's account (ADR 010) | Never a site, build, or CI dependency. The site verifies only the code, tests, and proofs they produce. |
| Open-data portals (Zenodo, GWOSC, CERN Open Data, NASA and ESA archives, as recorded in the dataset registry) (next phase) | The maintainer when curating a dataset; learners locally when a lesson documents a download (ADR 007) | Never contacted by the site, by the build, or by CI. |
| Curated external references (next phase) | Learner's browser | Outbound links only, from the reference register (ADR 009). Builds and reading never depend on them. |
| JIDAI website (`jidai.nl`) (next phase) | Learner's browser | One outbound attribution link. The JIDAI portfolio page is a separate company-site task outside this repository. |
| Lean web editor (live.lean-lang.org) | Learner's browser | Outbound link only. |
| External notebook services | Learner's browser | Optional outbound links only; none are planned. |
| Upstream repositories of the agent skills (Impeccable, Anthropic Frontend Design, Diagram Design) (scientific atelier, ADR 019) | The maintainer, at audit time | Read once per audit; the approved copy is pinned in the repository at its upstream revision. Never contacted by the site, the build, CI, or a running agent. |
| Agentic Coding Template (`taspinar/agentic-coding-template`) (Part B products, ADR 022) | A learner's guided route to building a capstone product, on the learner's machine | A pinned, demonstrated revision named by the product's guided route; never a site, build, or CI dependency, and never evidence of scientific truth (ADR 010). |
| A learner's own instrument and its driver (Part B products, ADR 022) | The live adapter of the Autonomous Physics Lab and the System Discovery Lab, on the learner's machine | Optional; the driver is in an optional dependency group; never contacted by the site, the build, or CI; supported only after the physical pilot (F140). |
| External scientific-agent and research repositories (AI-Scientist, Agent Laboratory, Robin, Aviary, PaperQA, Bluesky, Bluesky Adaptive, QCoDeS, PySINDy, PySR, Jobflow, Atomate2, R&D-Agent, ShinkaEvolve) (Part B products) | The maintainer, as design references; an integration only when a feature chooses it with evidence | Guidance only; any reuse is pinned, licence-checked, attributed, and an optional dependency (requirements, "External integrations"). |

The published site itself depends on nothing at runtime except GitHub Pages
serving its files.

## Components

### Repository layout

Target layout. Paths marked "existing" are the workflow template and stay as
they are; paths marked "next phase" are added by the named feature.

```text
site/                    Quarto project: the website source
  _quarto.yml            Site configuration (navigation, theme, math, base URL)
  _filters/              Pandoc Lua filters of the lesson constructs
  index.qmd              Home page
  about.qmd              About: how the site is built, licences, identity (F57)
  path/                  Learning path page (generated from lesson metadata and the curriculum file); since the
                         scientific atelier the course atlas at the same address, generated also from the map
                         manifest (F125, F126, ADR 018); since the site navigation the Course Atlas of
                         twelve sequence rows, each expanding inline to its lessons (F133, ADR 021;
                         inline on every viewport since Issue #483)
  curriculum.yaml        The reference curriculum: courses, method paths, slots (final curriculum, F62, ADR 013)
  atlas.yaml             The map manifest of the course atlas (scientific atelier, F125, ADR 018): concept
                         identifiers, display placement, concept-to-slot associations, curated conceptual
                         connections with their rationale; nothing the curriculum file or front matter holds;
                         since the site navigation also each sequence's one-line description and
                         illustration (F133, ADR 021)
  hero.yaml              The hero's headlines and subtexts with the default pair (site navigation, F134,
                         ADR 021); no page carries the copy; since the textbook layer also the hero image
                         with its alternative text (F158: a set of four with a default; since Issue #482
                         one image; since Issue #487 the owner's double-pendulum illustration)
  home.yaml              The copy of Home in the order identity, philosophy, curriculum (Part A, Part B,
                         and the transition), integrity: the owner's fixed text (textbook layer, F158;
                         Issue #481); no example lesson
  journey.yaml           The Part A and Part B text of the learning journey, used by About (textbook
                         layer, F157; by the atlas too until Issue #483); prose and references only
  introductions/<id>.yaml   The editorial text of one course or method-path introduction (textbook layer,
                         F156); prose and references only, never a lesson list, count, or state
  courses/<id>/          One thin page source per introduced sequence, at the address /courses/<id>/, that
                         calls the introduction generator (textbook layer, F156)
  verify.qmd             "How we verify the science": the claim types with worked examples, leading to the
                         Evidence map (site navigation, F134)
  lessons/<strand>/<nn>-<slug>/index.qmd   One directory per lesson; a strand per course
                         (mechanics, thermodynamics, waves, electromagnetism, fluids, quantum,
                         astrophysics, materials) and the three method strands (ADR 013)
  glossary.qmd           Glossary page, generated from glossary.yaml and the lessons (F42)
  glossary.yaml          Glossary entries; lessons reference them by term (F42)
  evidence.qmd           Evidence map: every claim with its evidence, generated from the lesson sources (F19)
  references.yaml        Reference register of curated external links (next phase, F28, ADR 009)
  widgets/               Self-hosted JavaScript widgets (ES modules)
  learner/               The learner-state, recommendation, and path scripts (F13, F14, F64); the
                         dependency-free atlas modules (scientific atelier, F126), replaced by one address
                         module of the two-layer atlas and the hero script (site navigation, F133, F134;
                         the hero script gone since Issue #482: the hero holds no script), and the menu
                         script of the shared header (textbook layer, F158); of them only
                         the learner-state script may store (the built-site checks scan the others)
  assets/                Styles (the F44 tokens, extended by the atelier's tokens and components, F123),
                         self-hosted fonts with their licence texts, vendored Lean syntax definition, the
                         provenance register (provenance.yaml) of the committed interface artwork: authored
                         SVGs (F123) and, since the site navigation, derived WebP illustrations (F133, ADR 021);
                         since the textbook layer the hero images under assets/hero/ (F158: four; since
                         Issue #482 one image at three widths; since Issue #487 the owner's
                         double-pendulum illustration, registered by its author and date)
  (template partials)    The shared header, footer, and opening templates and includes of the atelier,
                         where Quarto's template partials live (scientific atelier, F123)
src/pbc/                 Importable Python package with all reusable lesson code
  mechanics/             Models and integrators used by the mechanics course, including the
                         double pendulum and Lyapunov estimate (`chaos`), the Euler-Lagrange
                         operator (`lagrangian`), phase-space and modified-energy checks
                         (`hamiltonian`), and the verified damped driven oscillator
                         (`resonance`, F68; the reference solution SA2 reuses, F141)
  thermodynamics/        Random walks and diffusion, the Maxwell distribution of a simulated gas,
                         and the entropy of an ensemble (F70)
  waves/                 The one-dimensional wave equation, interference and standing waves,
                         and sound with the Doppler effect (F71)
  electromagnetism/, fluids/, quantum/, astrophysics/, materials/
                         Models of the other courses, one package each, added by the first
                         feature of the course (final curriculum); fem/ for the small
                         triangular finite-element solver shared by T10, T11, and MAT3 (F76),
                         fluids/ for the conservative finite-volume fluxes shared by FL9, FL5,
                         and FL10 (F73)
  discovery/             Physics environments for law discovery with the hidden truth kept
                         apart from the agent, non-LLM baselines, and the evaluation protocol
                         (final curriculum, F65); the protocols and frozen runs of the
                         black-box force-law lessons D1 to D3 (`force_lab`, F66); symbolic
                         regression and equation discovery from trajectories (`symbolic`,
                         `equations`, F67); conserved quantities from trajectories and their
                         verdicts (`invariants`, `invariant_lab`, F82); the towing tank with
                         its hidden drag law and two conditions of prior knowledge
                         (`towing_tank`, lesson MD1, F146); a search on a named
                         state and the state test (`state_selection`, lesson MD4,
                         F147); a cooling box, its scripted discoverer, and the
                         held-out worlds of five levels of transfer
                         (`thermal_transfer`, lesson MD9, F147)
  verification/          Order estimation, invariant checks, the named checks of the validation
                         contract, and a gallery of deliberately faulty steppers (F46); the
                         contract's checks on a model, the damped driven oscillator, as the tests
                         a coding agent's result must pass, with its faulty simulations
                         (`driven`, `faulty_driven`, SA2, F141); dimensions, symmetries,
                         limiting cases, and conservation as hunts for a counterexample to a
                         closed form, with deliberately wrong closed forms (`constraints`,
                         `faulty_motion`, SA7, F144)
  evidence/              The minimal capstone evidence contract: run and attempt records, the
                         evaluator's recomputed scores apart from candidate diagnostics, claim links
                         with an evidence status, the frozen candidate and the versioned final
                         evaluation (Part B products, F137, ADR 022); the sealed split, repeated
                         trials, and reviewer evaluation of the lessons AE4 to AE6 (`sealed`,
                         `robustness`, `reviewers`, F150); an experiment report whose
                         statements are observed, computed, or proposed and traced to the ledger
                         (`report`, SA8, F144); a pipeline whose stages record states, resume
                         only from a valid one, and branch with a recorded lineage
                         (`resumable`, RR4, F153)
  instruments/           The instrument contract (configuration with units and ranges, excitation,
                         acquisition, validation, state snapshots, the safety envelope) and its
                         simulated, recorded, and optional live adapters (Part B products, F138,
                         F140, ADR 022)
  products/<product>/    The reference code of each Part B capstone product: the Autonomous Physics
                         Lab, the System Discovery Lab, the Scientific Agent Testbench, the Scientific
                         Research Workspace, with its local interface (Part B products, F138, F145,
                         F148, F151, F155, ADR 022)
  abm/                   Agent-based models
  research/              Research with bounded assistance, path 4 of Part B: candidate questions
                         assessed before any run, the declared rule that selects one, and the idea
                         archive chained by digest (`ideas`, RR1); the research plan with
                         baselines, withheld tests, success criteria, and stopping conditions,
                         executed by the scripted route of SA1 (`plan`, RR2); a local corpus of
                         passages quoted from the site's own lessons, each checked against its
                         page, with one annotator's readings, the labels of a claim
                         against a passage, a lexical retrieval baseline, and the log of proposed
                         sources (`corpus`, `literature`, RR3), F152; review findings answered
                         by declared discriminating tests in a log chained by digest, whose
                         status a revision of the prose never resolves (`followup`, RR6); the
                         report whose every number and citation resolves to a record or a
                         quoted passage, the bundle of its records computed again, and the
                         research memory with its checked reuse (`report`, `memory`, RR7), F154
  agents/                Agent harness: provider interface, tool allowlist, replay; the lesson
                         modules (`projectile_lab`, `review_lab`: three reviewers, F18, and the
                         panel over controlled cases of AE6, F150; `design` and
                         `design_lab`: the design of measurements that tell two models apart, scored
                         and judged by the build, F20); the experiment specification, its check,
                         and the scripted route without a model (`specification`, SA1, F141);
                         four strategies of design under one budget, scored by the evaluator of
                         the evidence contract (`strategy_lab`, lesson MD8, F147); the roles of an
                         investigation with bounded interfaces, the human step, and the vote
                         against the recomputed checks (`investigation`, RR5, F153)
  authoring/             Helpers lessons use to display code, proofs, tables, diagrams,
                         references, and claim labels by reference
  data/                  The dataset card schema and check; the readers (GWOSC text,
                         Touchstone, flume CSV) and `adapters.py` that wrap them as `Series`;
                         `status`, `series`, `uncertainty`, `calibration`, `fit`, and the
                         science-first `plotting` helpers of measured-data labs (F51); the
                         reference figures of the F50 spikes, made with those helpers; the flume
                         analysis as the stages of a resumable pipeline (`flume_stages`, RR4, F153)
data/                    Real datasets as declared inputs (F50, ADR 007)
  registry/<dataset>.yaml   One metadata card per surveyed dataset, including negative findings
  samples/<dataset>/        Small, version-pinned, rights-cleared samples under the size cap
docs/datasets/<dataset>.md  Feasibility dossier and go/defer/reject decision per dataset (F50)
docs/instructor-packs/      Instructor packs of published lessons (next phase, F59)
products/<product>/      Learner material of each Part B capstone product: the product brief, the scientific
                         acceptance criteria, example inputs, the reference workflow, the assessment rubric,
                         the manual and guided routes, fixtures/ (the product's one replay-fixture location,
                         I6), results/registered/, results/registered-2a/, results/registered-2b/, and
                         results/followup-<issue>/ (the registered results of a registered experiment, of its
                         later parts, and of a registered follow-up, each with its manifest, I6),
                         and starter/, the version-pinned starter a learner copies into
                         their own project (Part B products, ADR 022)
tests/
  unit/                  pytest: behaviour of src/pbc
  integration/           pytest: every check fails on a violating input; CI workflow boundaries
  lessons/               pytest: the required checks on lesson sources, dataset cards, and references
  e2e/                   pytest + headless browser: checks on the built site
  *.sh                   Existing shell tests of the workflow scripts
lean/                    One Lake project for all proofs
  lean-toolchain, lakefile.toml, lake-manifest.json
  PhysicsByConstruction/<Course>/<Topic>.lean
  PhysicsByConstruction/Exercises/<Name>.lean   Checked solutions of the exercise stubs (F21, ADR 011)
  Exercises/<Name>.lean  Exercise stubs with `sorry`, outside the library glob (F21, ADR 011)
scripts/verify.sh        Existing single verification entry point; with a base, selects the
                         lessons whose inputs changed (final curriculum, F61, ADR 014)
scripts/verify.conf      Existing list of required checks; project checks are added here
scripts/check-links.sh   On-demand link maintenance check, never a required check (next phase, F39, ADR 009)
scripts/fetch-data.sh    Learner-side download of a full dataset by its card (F50)
scripts/*.sh, .agents/   Existing agentic development workflow; .agents/skills/ holds the audited, pinned agent
                         skills with a provenance record each and the project-owned scientific-visualization
                         skill (scientific atelier, F122, ADR 019)
.github/workflows/ci.yml Existing CI workflow; extended with setup, caching, deploy, and (F58) parallel verify jobs
.github/actions/prepare  The preparation of a runner, shared by the jobs of the workflow (F58)
CITATION.cff             Citation metadata: actual authors, project URL, no DOI (next phase, F57)
docs/                    Requirements, architecture, roadmap, ADRs, authoring guide,
                         scientific validation contract (validation-contract.md, F46),
                         coding-agent workflow (coding-agent-workflow.md: specification, sandbox
                         profile, budget, rubric; F141, ADR 010),
                         discovery evaluation protocol (discovery-protocol.md, final
                         curriculum, F65; docs/evaluation.md is the review-criteria
                         document of the development workflow and stays separate),
                         the atelier design specification (atelier.md: the direction, the tokens,
                         the components, the asset classes; scientific atelier, F123)
pyproject.toml, uv.lock, .python-version   Python toolchain pins
LICENSE, LICENSE-CONTENT MIT for code, CC BY 4.0 for lesson text and figures
```

### Component responsibilities

| Component | Responsibility | Must not |
|---|---|---|
| **Lesson pages** (`site/lessons/`) | Explanation, assumptions, worked examples, exercises with solutions, the last section, "Run this experiment", "Replay this experiment", or "Check this proof" by the kind of the lesson (ADR 016, F117; the identifier `reproduce-this` is kept), listing the commands from a clone to the lesson's tested experiment and never a render command; in the next phase also the physical question, outcomes, interpretation, limits, self-check, and optional "Go deeper" references. Display code, outputs, figures, proofs, and data only through the verified display forms below. | Contain hand-copied code, pasted figures, hand-typed results, image files, or a curated external link that is not in the reference register (the structural links helpers generate are named in I22). |
| **Lesson code package** (`src/pbc/`) | All reusable simulation and analysis code: models, integrators, analysis helpers, data readers; in the final curriculum one package per course, the shared finite-element and finite-volume solvers, and the discovery environments. Unit-tested. The code learners import when they reproduce a lesson and the functions agents are allowed to call. | Depend on the site generator, on network access, or on an LLM provider SDK outside `pbc.agents`. Fetch data from a portal. Depend on an optional comparator (FEniCSx, Gmsh, REBOUND, QuTiP, GeoClaw, PySR, ...) in a required code path. |
| **Curriculum file** (site/curriculum.yaml, final curriculum, ADR 013) | The reference curriculum as data: the eight courses, the four method paths, and every slot with its label, working title, home, position, and kind; since the Part B products (ADR 022, F136) also whether a method-path slot is an extension slot, outside the core counts, and the kind `product capstone`. Lessons fill slots through their `slot` field; the path page and the home page derive the planned structure from it and every published fact from front matter. | Hold anything front matter holds (titles of published lessons, descriptions, outcomes, prerequisites, difficulty, methods), or name a lesson that does not exist. |
| **Map manifest** (site/atlas.yaml, scientific atelier, ADR 018; amended by ADR 021) | The one addition the course atlas needs, in the requirements' words: concept identifiers (each with its short explanation), display placement (optional since ADR 021, removed with its check when nothing reads it), concept-to-slot associations (capstone membership among them, as an association whose slot is a capstone slot), and curated conceptual connections with their rationale; since the site navigation (F133) also one entry per sequence (every course and method path of the curriculum file, no other) with its one-line description and its illustration, a path the provenance register names. The short explanation of the concept that represents a capstone slot is the planned description the atlas reveals and the home page shows. Validated by `pbc.authoring`: every course, path, slot, and concept reference resolves (the schema defines course, path, slot, and concept references only, and rejects any other field; it admits no lesson reference, so the requirements' lesson-reference rule holds vacuously); a concept names at least one slot; every capstone slot of the curriculum file is represented by exactly one concept. | Hold a title, outcome, prerequisite, publication state, or count, or a description other than a sequence's one line and a concept's explanation; hold an illustration reference outside the sequence entries, or a lesson reference; infer a concept from a lesson's title; list a prerequisite (those come from the front matter); be a second lesson catalogue. |
| **Textbook sources** (site/introductions/, site/journey.yaml, site/home.yaml; textbook layer, F156 to F158, requirements decision 43) | The educational narrative as prose: one introduction file per course or method path (why the subject matters, its central questions, what the reader learns, why the lessons come in this order, the method and why, the capstone as the culmination, what comes next), the Part A and Part B text of the learning journey that About carries (the atlas too until Issue #483), and the copy of Home, the owner's fixed text with no example lesson (Issue #481). Each is read and validated by `pbc.authoring` (`pbc.authoring.introductions`, the journey reader, `pbc.authoring.home`): any field outside its schema is an error, and every reference (a sequence, a slot, a glossary term) resolves, or the build fails. | Hold a lesson list, title, count, prerequisite, outcome, capstone identity, or publication state (those come from the curriculum file and the front matter); link or count a planned lesson; be written on a page; describe an AI result as a discovery. |
| **Introduction pages** (`/courses/<sequence-id>/`, textbook layer, F156) | Generated by `pbc.authoring.introductions` from a sequence's introduction file, the curriculum file, the front matter, and the atlas manifest's sequence illustration: the editorial sections, the prerequisites from outside the sequence as links, and the lesson list with the published and planned counts and the capstone as the atlas derives them; linked from the atlas panel and from the header of each lesson of the sequence; complete without scripts, readable at 320 CSS px, and in the search index. | Exist for a sequence without an introduction file; hold a script, a progress mark, or any state; change a lesson address, an anchor, or the learner state. |
| **Lean project** (`lean/`) | All formal proofs, built with `lake build` against pinned Lean 4 and Mathlib. | Contain `sorry`, `admit`, or project-declared `axiom`s. Claim anything about the Python code or about the physical accuracy of a measurement. |
| **Widgets** (`site/widgets/`) | Optional interactive visualizations that enhance a static figure already present in the page; in the next phase a small set of science-first components (F43). | Load code or data from another origin, load data before the reader asks for it, store or transmit learner data, compute physics the page did not verify, alter claimed observed values, or be required to read a lesson. |
| **Atlas modules** (`site/learner/`, scientific atelier, F126, ADR 018; since the site navigation, F133 and F134, ADR 021) | Since F133: one module of about thirty lines that makes the address follow the open sequence, opens the sequence an address names, and, since Issue #483, closes the other rows in a browser without exclusive disclosures; from F134: the hero script, which set one of the build-embedded headline and subtext pairs before first paint until round 2 of F158 fixed the hero text (2026-11-10). Since F158 (textbook layer) the hero script picks one of the four hero images before the image is requested, or the one its query parameter `hero-image` forces, and nothing else; since Issue #482 (2026-11-11) there is no hero script: the one hero image is in the HTML. Since round 2 of F158 the menu script of the shared header (`site/learner/menu.js`), which closes the native menu below 640 CSS px before first paint, keeps its toggle's state in step, and closes it on Escape. Without them every page is complete: every published lesson is reachable through native links and exclusive disclosures, the hero text and the default image are in the HTML, and the menu stands open. | Make a request, set a cookie, use browser storage (`site/learner/progress.js` stays the only script that stores anything), compute physics, change which lessons exist or count as published, or be required to reach a lesson. |
| **Dataset registry and samples** (`data/`, next phase, ADR 007) | One card per surveyed dataset with provenance, rights, artifact types, schema, units, cadence, uncertainty, checksums, and the feasibility decision; small rights-cleared samples under the size cap, each parsed by a test. | Hold a file above the cap, a restricted or unlicensed sample, a file without a card, or anything a build could regenerate. |
| **Reference register** (`site/references.yaml`, next phase, ADR 009) | The selection evidence of every curated external link: concept, URL, author or publisher, section, pedagogical role, statement checked, alternatives, last-checked date, licence note. Pages render links from it. | Be required by the build to be reachable; hold a paywalled or sign-in-only core reference. |
| **Site generator** (Quarto, ADR 001) | Executes lesson pages, renders equations to MathML, highlights code at build time, emits static HTML. | Add third-party runtime resources (CDN scripts, web fonts, analytics). |
| **Visual system** (`site/assets/site.css`, `src/pbc/authoring/design.py`, the shared templates and includes, `site/assets/fonts/`, scientific atelier, F123, ADR 018) | The atelier as scoped CSS: tokens (warm paper-white backgrounds, nearly black text, cobalt blue and vermilion accents, the type scale of serif headings, readable body text, and monospaced annotations, thin rules, generous spacing), component styles, the shared header with the project mark, the footer, the openings, and the lesson reading column; the self-hosted fonts with their licences; the colours defined once in the design module with the contrast test. The design specification in `docs/` says how to apply it. | Load a font or style from another origin, introduce a framework, a bundler, or a theme switch, change the meaning of a label, a figure, or a claim, or make a page unreadable without the fonts or the styles. |
| **Content checks** (`tests/lessons`, `tests/integration`, `tests/e2e`) | Enforce the invariants in this document on lesson sources, dataset cards, the reference register, and the built site. | Depend on network access or credentials. |
| **Verification entry point** (`scripts/verify.sh`, `scripts/verify.conf`, `scripts/verify-workflow.conf`) | Run every required check with one command. Every product check runs identically on a laptop and in CI (ADR 003); the workflow self-tests run in CI always and locally when a workflow file changed (ADR 005). With a base (final curriculum, ADR 014) it computes the input digest of every lesson and the identity of the checks, names the lessons whose digest changed, and the lesson checks run for those; a lesson without a digest, a changed shared input, a check identity that differs from the base's, or no base makes the run a full run that executes every lesson. It assigns the lessons to the same-machine lesson shards of a full run and derives their number (ADR 014 decision 11, F113, paused since 2026-10-15; one `build` job today). | Have CI-only checks, or skip a product check locally. Select a lesson out by anything but its digest, reuse a check whose implementation changed, or run selectively on `main`. |
| **Link maintenance check** (`scripts/check-links.sh`, next phase, ADR 009) | On demand, open every URL in the reference register and report what no longer resolves to its section. | Be listed in `scripts/verify.conf`, block a merge, or run in the build. |
| **CI/CD workflow** (`.github/workflows/ci.yml`) | Install pinned toolchains, restore caches, run groups of the checks of `verify.conf` in parallel jobs through `./scripts/verify.sh --only`, behind one aggregate required check named `verify` (ADR 012), publish the verified artifact from `main`. In the final curriculum (ADR 014): on a pull request, retrieve the base (the executed results, the digests, and the check identity of the latest successful run on `main`) read-only and pass it to the script; on `main`, run without a base and publish the base for the next pull requests after `verify` passed; run the group `build` in the lesson shards the script derives and assemble their results into the one built site (ADR 014 decision 11, F113, paused since 2026-10-15; one `build` job today). | Rebuild the site in the deploy job, hold LLM keys, fetch a dataset, grant write permissions to pull request runs, declare a check that is not in `verify.conf`, or pass a base to a run on `main`. |
| **Agent harness** (`src/pbc/agents/`, ADR 004) | Run an LLM-driven experiment loop over an explicit allowlist of simulation and analysis functions, live on the learner's machine or as a deterministic replay in CI. Serves the experiment, counterexample, and review agent lessons. | Execute model-generated code, shell commands, or network calls; print or log credentials. |
| **Coding-agent exercises** (documented local workflows, next phase, ADR 010) | Let a learner drive a coding agent on their own machine, with their own account, under a sandbox profile, from an approved specification to tested code or a checked proof; the site shows the specification, the verified reference solution, the tests, and a review rubric. | Run in CI or in the build; replay agent-written code; show an agent transcript as verified. |
| **Agentic development workflow** (`scripts/`, `.agents/`, existing) | Plan, implement, review, and triage repository changes. Development tooling, not part of the product. In the next phase its content agents may research references and log evidence (F12 extension) but never accept a link or rewrite a citation without human review. Since the scientific atelier its roles use the audited, pinned skills of `.agents/skills/` (ADR 019): the planner selects them per visual deliverable, the implementer evidences their use, the reviewer verifies the rendered or generated artifact against its sources. | Be confused with the "AI agents" lesson strands. Treat a skill as a build or CI dependency, or as evidence that a figure, a page, or a claim is correct. |

### Lesson model

A lesson is one directory under `site/lessons/<strand>/` whose `index.qmd`
carries validated front matter and a fixed set of sections.

**Courses, methods, and strands (next phase, ADR 008).** The requirements
organise content as physics courses by subject, with AI-assisted research,
agent-based modelling, and formal verification as cross-cutting methods, and
keep the existing strand identifiers and URLs. The model therefore has three
facets:

| Facet | What it is | Where it is defined |
|---|---|---|
| **Course** | A physics subject. Eight courses with fixed identifiers (final curriculum, ADR 013): `mechanics`, `thermodynamics`, `waves`, `electromagnetism`, `fluids`, `quantum`, `astrophysics`, `materials`; `mechanics`, `thermodynamics`, and `waves` are the ones with lessons today (F68, F70, F71). Every lesson, including an agent, proof, or measured-data lesson, belongs to exactly one primary course. The learning path page is organised by course. | `pbc.authoring.path` (`COURSES`, from the curriculum file after F62); lesson front matter `lesson.course` (F37). |
| **Method** | A cross-cutting way of working: `simulation`, `llm-agents`, `abm`, `lean`, `measured-data`, `coding-agents`. A lesson lists the methods it uses; the path page shows one method path per method across courses, and lesson pages cross-link related lessons. | `pbc.authoring.path` (`METHODS`); `lesson.methods` and `lesson.related` (F37). |
| **Strand** | The URL group and ordering key a lesson lives in: `mechanics`, `agents-llm`, `agents-abm`, `lean`, unchanged in identifier and address; in the final curriculum every course is a strand with the same identifier, created by the first feature that publishes a lesson of it (ADR 013). Strand order (the eight courses in curriculum order, then the three method strands) and `lesson.order` still define the one linear learning path; previous and next links follow it. That order is a reading route, not the dependency order: a prerequisite may live in a later strand (ADR 013 decision 8). | `pbc.authoring.path` (`STRANDS`); `lesson.strand`, `lesson.order` (existing). |
| **Slot and method path** (final curriculum, ADR 013) | The place of a lesson in the reference curriculum: a label such as `M17`, `T10`, or `D13` that the curriculum file defines with a working title, a home (a course, or one of the four method paths with a position in it), and a kind (lesson, measured-data lab, applied capstone, and since ADR 022 product capstone, the capstone of a method path); a method-path slot may be an extension slot, optional depth shown after the path's core slots and outside the core counts (ADR 022); the one Lean slot, L1, has the strand `lean` as its home and may be filled by a lesson of any course. A lesson fills at most one slot; a slot is filled by at most one lesson; a lesson without a slot (the Lean lessons beyond the baseline) is allowed. The four method paths (physics reasoning and scientific agents, scientific law discovery, physics agent benchmarking, autonomous scientific research; since ADR 022 and F136, under the same keys, reliable scientific agents and experiment automation, physical model discovery through active experiments, scientific agent evaluation and improvement, and reproducible research with agents) are a view over the lessons whose slots belong to them, never courses, strands, or pages. | site/curriculum.yaml; lesson front matter `lesson.slot` (F62). |

Placement rule for new lessons: a lesson whose subject is the physics of a
course, including a measured-data lab or an applied capstone of that
course, lives in the course's strand directory and takes the next free
order there (a mechanics lesson after whatever mechanics lesson landed
last, so F46 and F60 each took the next order when they landed, not a fixed
number); a lesson whose subject is the method itself, which includes the
lessons of the four method paths, lives in the method's strand directory
(`agents-llm`, `agents-abm`, `lean`). The strand directory of a course is
created by the first roadmap feature that publishes a lesson of that course
(ADR 013 decision 2, in place of ADR 008 decision 4), never by a
placeholder; no lesson is placed by a method tag alone. A strand's display
title may change; its identifier and address never do. A published lesson
changes its primary course by front matter only when its course comes into
existence: the gas lesson of F11 became a thermodynamics lesson (slot
`T0`) under its `agents-abm` address with the first thermodynamics lessons
(F70), which set `course` and `slot` together; before F70 the lesson had no
slot and T0 was an unfilled planned slot (ADR 013 decision 6).

Front matter, validated by a check. The exact schema is fixed by the feature
that adds each field; "No other key is allowed" stays the rule between
features:

| Field | Meaning | Since |
|---|---|---|
| `id` | Stable identifier, unique across the site. Used for prerequisites, related links, and learner progress. Never reused. | F02 |
| `title`, `description` | Lesson title and one-sentence description. | F02 |
| `strand`, `order` | Position in the learning path. | F02 |
| `difficulty` | Ordinal level on one site-wide scale (1 to 3). | F02 |
| `prerequisites` | Lesson `id`s the reader should have read: each must exist, the graph must have no cycle, and a prerequisite in the same strand must come earlier in that strand; a prerequisite in another strand may come later in the linear order (final curriculum, ADR 013 decision 8; until F62, every prerequisite comes earlier in the linear order). Plus outside prerequisites written `Term: detail`, each term an entry of the glossary (F42). | F02 |
| `lean-modules` | Lean modules this lesson displays, when any. | F08 |
| `course` | The primary physics course. Required. | F37 |
| `methods` | The methods the lesson uses, from the fixed vocabulary; at least one. | F37 |
| `outcomes` | Two to five sentences of what the reader can do afterwards; rendered as "What you'll learn" and on the learning-path cards. | F37 |
| `related` | Lesson `id`s the page cross-links as extensions (its agent, measured-data, or Lean counterparts); a related lesson must exist and must not already be among this lesson's prerequisites. Links are one-directional, written from the prerequisite side. | F37 |
| `format` | The lesson format version (`1`: the MVP template; `2`: the progressive-depth template). The checks of a version apply to the lessons that declare it; the default flips to `2` once every lesson has migrated. | F28 |
| `slot` | The label of the reference-curriculum slot the lesson fills, from the curriculum file; optional; unique across lessons; a slot homed in a course is filled only by a lesson of that course, a slot of a method path by a lesson of any course (final curriculum, ADR 013). | F62 |
| `preview` | The label of the figure cell of the lesson that is its preview in the learning path; optional; a cell with a figure status and alt text. The build scales the figure that cell drew to a fixed size and writes it to `previews/<id>.webp` as lossless WebP (Issue #319); a lesson without it gets a conceptual SVG drawn from its course and methods; `path.json` names the file and its alt text, which starts with the status (F63). | F63 |

Required sections of format 1, checked for presence: assumptions,
explanation, code, worked examples, exercises (with on-page solutions) or an
interactive visualization, and the last section (the section
`reproduce-this`, headed by the lesson's activity, F117).

**Format 2 (next phase, F28)** keeps every section of format 1 and adds, for
each major concept, the progressive depth the requirements ask for:

| Part | Identifier or markup | Required | Content |
|---|---|---|---|
| Physical question | Opening paragraphs, no heading | yes | The problem the lesson answers and where the concept is used, before any equation or code. |
| What you'll learn | Rendered by the header cell from `outcomes` (F37) | yes | The outcomes, with the prerequisites and the difficulty. |
| Assumptions, explanation, code, worked examples | As format 1 | yes | The core explanation stays on the site: intuition, definitions, essential derivation steps, units, limits of applicability; code explained as physical operations (state variables, update order, units, error modes). |
| Interpretation | Prose after each figure or table, and the caption | yes | What the figure or table means, its source status, the invariant or reference it was checked against. |
| Limits | `limits` | yes | What the result does not show: failure modes, what the proof or the measurement does not cover. May be one paragraph. |
| Self-check | One `.exercise.self-check` div; it is an exercise for the solution markup and the checks, but is titled "Self-check." and takes no number | yes | One concise conceptual question with its solution, distinct from the exercises. |
| Go deeper | `.go-deeper` div naming register keys | no | Curated external references at the relevant concept, each with a short reason to visit, rendered from the reference register (ADR 009). Never a substitute for a missing core explanation. |
| Claim labels | `.claim` span or div with `type` (the build renders the label as a `data-type` span), optional `scope`, and `evidence` | yes where a scientific claim is made | One of the four claim types defined below; renders a visible label and the identifier `claim-N` (N counts the claims of the page). `evidence` names, separated by spaces or commas, the executed cell labels of the lesson, register or card keys, Lean theorems, or recorded agent runs that support the claim; every claim has it, and the evidence map (F19, `pbc.authoring.evidence`) lists every claim with links to its evidence and fails the build for a claim without it or with a name that exists nowhere. |
| Figure status | `#| fig-status:` on every figure cell | yes | One of `measured`, `calibrated`, `processed`, `simulated`, `conceptual`; renders with the caption. |

The claim type names the kind of evidence behind the claim, not the kind of
lesson that makes it. The type follows what was done to support the claim
(invariant I21):

| Claim type | Meaning |
|---|---|
| `observational` | A statement of what a measurement or observation shows, or a published measured value cited with its source; no model is needed to state it. |
| `experimentally-supported` | An inference from measured data through a stated model, with its uncertainty; the measured data and the model are both shown, and the claim is about the measured system (for example a parameter fitted to measured strain). |
| `numerically-verified` | A result of an executed simulation or computation, recomputed by the build, about the model that was computed; an agent's conclusion from simulated runs is of this type where the build recomputes it, and is not a claim at all where it does not. |
| `formal-theorem` | A Lean theorem about a model, with its hypotheses as the claim's scope; it proves nothing about a measurement. |

Short lessons do not need every part to be long: depth follows intellectual
difficulty, not word count.

The learning path (order, difficulty, prerequisites, courses, methods,
related lessons, previous and next links) is derived from lesson front
matter. There is no second, hand-maintained list that could drift. The
prerequisite graph on the path page is one inline SVG laid out at build time
in Python (`pbc.authoring.graph`): columns follow the prerequisites, bands
are courses, solid arrows are prerequisites, dashed arrows are related
lessons, each node links to its lesson, and a visually hidden list of
sentences ("M4 requires M2") is the accessible alternative. It needs no
browser script. Since the site navigation (ADR 021, F133) the path page
no longer draws the graph; the prerequisite data, its checks, and its
other consumers stay ("The quieter site").

**The reference curriculum and the learning path page (final curriculum,
ADR 013, F62 to F64).** The curriculum file is the one declared source of
what is planned: the eight courses, the four method paths, and the 115
slots of the requirements' decision 23, each with a label, a working
title, a home, and a kind. Everything published comes from front matter;
the file adds only the structure around it. The path page is course-first:
one panel per course that has a lesson, with its description, its real
published-lesson count, a verified miniature, and its entry point; the
course's lessons, in the order the curriculum file lists their slots (the
teaching order) with the lessons without a slot after them (ADR 013
decision 8), behind native progressive disclosure (`<details>` and
`<summary>`), closed by default, as compact cards (title, one-sentence
physical question, difficulty, a small verified thumbnail, chips for
simulation, experimental data, and AI extensions) whose details (outcomes,
prerequisites, what the reader builds, related extensions, the capstone
classification, reproduce links) open on demand; the slots of the course
that no lesson fills shown as planned, visibly distinguished, with label and
working title only and no link; the four method paths, agent-based
modelling, and Lean as a secondary view over the same pages; the
prerequisite graph with its text alternative under an optional
dependency-map disclosure, with course-scoped subsets allowed; optional
filters by course, method, difficulty, and publication state that
coordinate with the self-hosted search and need no script to reach any
lesson. A thumbnail is the lesson's own verified figure named by `preview`,
rendered small by the same executed cell during the build, or a conceptual
SVG the repository generates; never a committed, copied, or external image.

As built (F64): `pbc.authoring.path.PathOverview` writes the page. A course
panel shows the preview of its representative lesson (the first lesson, in
teaching order, that names its own figure in `preview`, else the first
lesson) and links its first lesson. A course disclosure cannot open itself
without a script, so a reader of a lesson who follows the course link lands on
a closed course; `site/learner/path.js` opens the course the address points
into. The method paths and the methods list each lesson as one link to its
canonical page, never as a second row. The filters are links to every course,
path, and method without a script; with `site/learner/path.js` they become a
form that hides rows and stores nothing. They never change the page the search
index is built from, so the search finds the same text with or without them.
Each course holds the dependency map of its own lessons in a nested
disclosure, drawn with ids scoped to the course, besides the whole map at the
bottom of the page.
Every existing link, bookmark, and graph node address stays valid. A test
compares the page with the front matter and the curriculum file.
Since the site navigation (ADR 021, F133) this describes what F64
delivered: the page at the same address becomes the two-layer Course
Atlas, which keeps the course-first order, the planned slots, the progress
marks, and the recommendations ("The quieter site").

**The course atlas (scientific atelier, ADR 018, F125, F126; the two-layer atlas, ADR 021, F133).**
The page at the path address is a navigation page of twelve sequences, the
eight courses of Part A and the four method paths of Part B, as native
exclusive disclosures: each `<summary>` is the row (illustration, title,
published and planned counts, progress hairline) and its content, which
expands inline beneath the row on every viewport (Issue #483, ADR 021
decision 3 as amended), holds the title, a one-line description, the link
to the introduction where one exists, and the lesson rows (a link only when
published; the difficulty of the front matter; marks for a lab, a capstone,
and Lean; a planned row distinguishable without colour, never counted, and
never a link). None is open at load, one at most. The page opens with the
owner's two paragraphs and three figures derived from the curriculum. The
data are the curriculum file and the front matter (courses, paths, slots,
publication, titles, addresses) and the map manifest (each sequence's
description and illustration, the concepts with their slots, and the
curated conceptual connections with a rationale); the concept map, its
three edge types, the Lean and method views, the switch, the filters, and
the controls of F125 and F126 are gone, and the relationships appear on the
lesson pages. The generator writes semantic HTML and a visually hidden
textual equivalent at build time; the address module syncs the hash and
the open sequence and stores and requests nothing.

### Verified display forms

Everything a lesson shows as code, output, figure, proof, data, or claim must
reach the page through one of these forms (ADR 002, extended by ADR 007 and
ADR 009):

| Shown on the page | Allowed source |
|---|---|
| Python code | (a) An executable cell that the build runs, or (b) an excerpt included by reference from `src/pbc/` at build time, optionally a named region with line annotations (F35). Since ADR 023 (teaching by construction, F175): an excerpt may be an exact selection of several ranges of one object with visible omission markers and source line numbers, and may omit a docstring the prose states (marked); a signature may be generated from the source at build time and labelled so; simplified teaching code is allowed only as code the build executes exactly as shown, labelled, with its checks and a Source link. Reviewer-checked code that nothing executes falls under "Anything else". |
| Program output and numbers | Output of an executed cell, including values computed inline. Tabular results are rendered as semantic tables with units and a caption by a helper, not as console dumps (F36). |
| Figures | Produced by an executed cell during the build, with alt text, explicit dimensions, labelled axes with units, a legend where there is more than one series, and a status label. A measured-versus-model figure shows residuals or uncertainties where relevant. Since ADR 016 and F117 the cell draws the figure by calling the lesson's figure-writing function, the one the experiment entry point calls, and shows the file it wrote, so that one encoder produces the page's figure and the learner's. |
| Conceptual diagrams (next phase, F32 to F34; the conceptual-illustration class of ADR 018) | Drawn by code in an executed cell (`pbc.authoring.diagrams` or Matplotlib), labelled `conceptual`, never presented as a numerical or experimental result. Image files are never committed; a third-party diagram is cited and linked, not rehosted. Since the scientific atelier the approved Diagram Design guidance of ADR 019 informs the drawing; its science and semantics are checked independently of any skill. Requirements decision 37 also permits an authored committed SVG for this class; ADR 018 decision 2 keeps lessons code-drawn as a planning choice within that permission, because every check of a lesson's figure (the figure-status label, the figure-writing pattern with the experiment and reproduction checks, the lesson-directory layout) acts on executed cells. An authored conceptual SVG in a lesson is a later decision, in an ADR that would add this display form, a layout rule, and a wider committed-artifact exemption; until then this row governs. |
| Interface artwork (scientific atelier, ADR 018; since the site navigation, ADR 021) | The current rule (ADR 021): visual identity, navigation, and atmosphere in the chrome and on non-lesson pages (Home and its hero, the atlas, course and method-path introductions, module and capstone openings, About, the informational pages); computed, authored, or made with an image model; an SVG drawn by code at build time, an authored SVG, or a derived WebP (PNG where the feature records why), the last two committed under `site/assets/` and named in the provenance register with its origin (script path, author, or image model with prompt and date), licence or terms (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), and the hash of its master; no formula, number, or text in its pixels; no physical-fidelity requirement; never in a lesson's body and never presented as a result, so it carries no caption of a result and no number; never stock, copied, or externally hosted; its alternative text names what it is or marks it decorative. The authored SVG and the registered raster are the committed inputs a build cannot regenerate (I6): the committed-artifact check exempts a tracked `.svg` under `site/assets/` only when the provenance register names it with an author and a licence, and, since ADR 021, a registered derived `.webp` or `.png` there; it keeps rejecting an unregistered image, every other image type, and every image outside `site/assets/` (ADR 018 amending ADR 002, widened by ADR 021; F123, F133). History: before ADR 021, ADR 018 decision 2 allowed interface artwork only as visual identity and navigation (the project mark, the course areas and small illustrations of the atlas, the openings of courses, modules, and capstones), produced by code at build time or as an authored SVG with its author and licence, and never as a raster. |
| Animations (scientific atelier, ADR 018) | Allowed in any class when pedagogically justified: generated by the build or driven by data the build computed, with a meaningful static alternative in the page, starting paused or respecting the reduced-motion preference, with play, pause, and reset controls and with units and sensible parameter limits where it has parameters; mandatory in no lesson; never rendered in CI as a routine step. A widget that computes in the browser (the validated interactive pendulum, F128, if decided) is tested against reference values from `src/pbc`, as the row above says. |
| Lean code | An excerpt included by reference from a file in `lean/` that `lake build` compiled. |
| Agent run transcripts | Produced by the replay run during the build (ADR 004). Recorded model messages come from the committed replay fixture and are labelled as recorded; tool results are the recomputed ones, never the recorded ones. |
| Coding-agent sessions (next phase, ADR 010) | Never replayed. The page shows the specification, the verified reference code and tests, and the review rubric; an example transcript, if shown, carries the "not verified" marker and the model and date. |
| Measured data (next phase, ADR 007) | Read by an executed cell from a committed sample under `data/samples/` whose card records provenance, rights, artifact type, checksum, schema, and units; or, for data that cannot be committed, from a local download the learner makes with `scripts/fetch-data.sh`, in which case the page shows only what the committed sample supports and links to the original data. |
| Interactive visualizations | Data computed by executed cells during the build and embedded in the page. Where a widget computes in the browser, a test compares its results with reference values from `src/pbc`. A widget never alters a claimed observed value. |
| External references (next phase, ADR 009) | A link rendered from an entry of the reference register, placed at the relevant concept or in a "Go deeper" block, with its reason to visit. |
| Anything else | Must carry the explicit "not verified" marker, which renders a visible label. A check fails the build for unmarked, non-executed code. |

## Data flows

### Authoring to publication

```mermaid
flowchart TD
  author["Author edits lesson, code, proof, card<br/>on a branch"] --> local["./scripts/verify.sh locally"]
  local --> pr["Pull request"]
  pr --> ci["CI verify: ./scripts/verify.sh"]
  ci -- fails --> author
  ci -- passes --> review["Independent review + merge to main"]
  review --> main["CI verify on main"]
  main --> artifact["Verified site artifact"]
  artifact --> deploy["Deploy job"] --> pages["GitHub Pages"]
```

### Inside one verification run

Order matters only where stated; the product checks are required entries in
`scripts/verify.conf` and the workflow self-tests are declared in
`scripts/verify-workflow.conf`. A preflight check listed first reports every
missing prerequisite of the supported-machine contract (see "Toolchains and
pinning") with a fix hint.

1. **Lint and format**: Python sources and lesson cells.
2. **Unit tests**: `pytest` on `src/pbc`.
3. **Lean build**: fetch the Mathlib cache when it is not built locally (an
   install-time dependency, I20), then `lake build` for every module in
   `lean/`. Fails on `sorry` and on project-declared axioms.
4. **Lesson source checks**: front matter schema, required sections of the
   lesson's format, prerequisite graph (references exist, no cycles, a
   prerequisite in the same strand comes earlier in it; since F62 a
   prerequisite in another strand may come later in the linear order, ADR
   013 decision 8), "not verified" markers; in the next phase
   also course and method vocabulary, claim labels, figure status, reference
   keys that exist in the register, and register entries that a lesson uses.
5. **Dataset checks (next phase, ADR 007)**: every file under `data/samples/`
   has a card, matches its checksum, is under the caps, and has a rights
   field that permits redistribution; every card validates against the
   schema; every sample is parsed by a test that asserts field names,
   shapes, units, masks, and cadence.
6. **Site build**: Quarto executes every lesson page in the locked Python
   environment and renders the static site. A failing cell, an agent replay
   mismatch, or an equation that cannot be converted to MathML fails the
   build. No cell opens a network connection.
7. **Built-site checks**: no resource loaded from another origin; images have
   alt text and explicit dimensions; internal links resolve; pages are
   readable with JavaScript disabled; automated WCAG 2.1 A/AA scan; no cookies
   set; page payload within the budget below. For lessons: the last section
   is headed by the activity of the lesson and lists the commands from a
   clone to its experiment and no render; the experiment of every lesson
   that the run executed, run with those commands in one learner
   environment per run (`uv sync --locked --no-dev` in a fresh clone,
   outside the budget; never the environment of the checkout), writes the
   figure files of the built page byte for byte (the one encoder of
   `pbc.experiment` produced both) and its numbers at their displayed
   precision, within the budget of a lesson (a warning from 30 seconds, a failure at
   its limit, 60 by default); and the internal
   render of each page in a fresh clone regenerates the published page.
   These two are the tests marked `same_machine` of the check
   `site-checks-reproduction` in the group `build` (ADR 016 decision 4,
   ADR 012 decision 4). For widgets: their scripts
   contain no request (but a `fetch` of their own on-demand data), other
   origin, or use of browser storage; on-demand data is within its budget,
   exists, and is requested only after a user action (F43); and
   operating their controls writes nothing to cookies or browser storage; the
   widget tests check the fallback, keyboard operation, the displayed values
   against `src/pbc`, and the absence of layout shift. Search (F41): a query
   finds a lesson by a term in its body; while it runs, nothing is requested
   from another origin and nothing is written to cookies or browser storage;
   with scripts disabled no search control is shown and a link to the
   learning path takes its place; the index stays within the payload budget
   and holds the prose of the pages, not their code or printed output, which
   `site/search-index.py` removes after the render.
   Learner state (F13): the learner-state script contains no request, other
   origin, or storage but local storage; while a self-check is completed,
   every request is a plain read of a file of the site, none carries the
   stored state, no cookie is set, and nothing is written to IndexedDB, the
   Cache API, or a service worker; stored data of another version is
   discarded; every self-check is an exercise with a visible solution with
   scripts disabled; its controls work by keyboard and pass the scan.
8. **Determinism**: a second build of the same commit is byte-identical to the
   first.
9. **Workflow self-tests**: the existing shell tests of the workflow scripts
   (ADR 005).

**Selection by what changed (final curriculum, ADR 014, F61).** A run with
a base, which CI gives only to pull requests, computes the input digest of
every lesson (its directory, the `src/pbc` modules its cells import
transitively, the samples and cards its cells use, the files that a path
constant of those modules names where they use it, such as the committed
expectations in `reports/expected`, the Lean modules it
displays with the toolchain and manifest, the Python pins, and every shared
file of the site project including `src/pbc/authoring`) and compares it
with the digests of the base, the executed results and digests that the
latest successful run on `main` published. Step 6 executes only the lessons
whose digest changed and renders every page from the base's results
otherwise; what a page shows of its context (the header
with previous, next, prerequisites, related lessons, course, and slot; the
commit named by the last section and by the code and Lean excerpts) and
every page that is not a lesson are produced by this build from the
current front matter, curriculum file, and commit, never taken from the
base (ADR 014 decision 9); step 8 starts its second build from the same
restored state; the reproduction of step 7 runs for the changed lessons;
the checks of one page run for every page whose built bytes, with the
build commit normalised, differ from the base's; steps 1 to 5, the checks
of the site as a whole, and the Lean build run in full. The base also
records the identity of the checks (a digest over the verification script
and its configuration, the build and determinism scripts, `tests/e2e`,
`tests/support`, `tests/e2e/shards.json`, the Python pins, and the browser
tooling, ADR 014 decision 10; `tests/integration` left it with F119, because
no check a base reduces reads it and the checks that run it are never
reduced by a base, `docs/verification-audit.md`); when the current tree's
identity differs, nothing of the base is reused and the run is a full run
with the current checks. A full run executes every lesson: every run on
`main` and every local run without the option, a run without a readable
base of the current format, a run in which the inputs of a lesson cannot
be followed (the lesson has no digest), a run in which a shared input
changed (`src/pbc/authoring`, the templates, filters, assets, and shared
site files, `_quarto.yml`, the Python pins, the Lean toolchain and
manifest, or a `src/pbc` module whose importers cannot be followed), and
a run whose check identity differs from the base's. A changed module of
`src/pbc` selects every lesson that imports it, directly or through
another module. A reproduction compares bytes only with a result this run
computed on the machine of the comparison, so a lesson selected for
reproduction is always a lesson this run executed. ADR 014 decision 11
had a full run in CI execute the lessons in same-machine lesson shards of
at most 32 lessons with one assembly (F113); that decision is **paused**
since 2026-10-15 (requirements decision 35, ADR 017 proposed), and a full
run is the one `build` job of ADR 012, measured at 21 to 31 minutes with
thirty-two lessons ("CI pipeline and time budget"). No check is dropped.

**Three local tiers (four workstreams, ADR 017 decision 7, F119).** What an
agent or maintainer runs before a pull request depends on the change, and
the selection decides. The targeted run, `./scripts/verify.sh --targeted`,
retrieves the base read-only from the latest successful run on `main`
(`scripts/fetch-base.sh`, with the machine's `gh` login, under the same
provenance rule as CI), computes the selection CI will make and reports it,
and runs the checks of the groups the entry `targeted:` of
`scripts/verify.conf` names: the supported-machine contract, lint and
format, the unit tests, the lesson source checks, the dataset checks, the
documentation and workflow structure checks, the workflow self-tests when a
workflow file changed, and the single-page render of each selected lesson in
a clone of the working tree with the Lean build for changed proofs, followed
by the lesson's experiment in a learner environment of the clone, compared
with the rendered page (`scripts/check-lesson-pages.sh`); it performs no site build, no
determinism build, and no built-site check. It never guesses: without an
acceptable base, when the selection names a full run, or when a selected
lesson is new to the base, it reports what CI will run and which tier the
change needs, and verifies nothing. `./scripts/verify.sh --base` is the tier
for a change that alters what other pages display of a lesson (the
front-matter fields of the path and the headers, a new lesson); the full
`./scripts/verify.sh` is the tier for a shared input of ADR 014 decision 4
or a file of the check identity, and the only verification of the content.
A pass is recorded with its tier, the base, and the selection;
`scripts/review-feature.sh`, `scripts/apply-triage.sh`, and
`scripts/finish-feature.sh` gate on `./scripts/verify.sh --reuse --targeted`
and record them in the review and the commit message. CI builds and
validates the site on every pull request and push and stays the publication
gate. The experiment check of ADR 016 decision 4 joins the render script
when F117 delivers the entry points.

**The experiment of a lesson (four workstreams, ADR 016, F117).** Every
lesson declares a runnable experiment entry point that calls its
implementation in `src/pbc` and regenerates its figure files and the
numbers of its page without rendering HTML; the page's cells call the same
functions. The entry point and the figure-writing functions are modules
of the lesson's course package under `src/pbc`, imported by the page's
cells, so that the lesson's digest follows them (ADR 014 decision 1
follows imports through `pbc` modules only); the lesson directory holds
at most a thin runner. For a lesson whose methods are Lean only, the
entry point is the proof check (`./scripts/check-lean.sh`), its digest
inputs are the displayed Lean modules, toolchain, and manifest the digest
already follows, and its test is the Lean build with the exercise pairing
check of ADR 011; a Lean lesson that also computes a figure declares the
figure-writing function under `src/pbc` like every other kind (ADR 016
decision 2). Each figure has one figure-writing function in that
module, with fixed settings and no metadata (the one exception, the fixed
provenance record of a declared figure, is the addendum to ADR 016
decision 2 of 2026-11-14), that the entry point and the
page's cell both call, the cell showing the written file as its output,
so one encoder produces the figure file of the built page and of the
learner's directory (ADR 016 decision 2; today the inline backend
captures every figure from `plt.show()`, and no helper writes a figure
file). The experiment check of step 7 runs that entry point in a
fresh clone, in one learner environment per run created with
`uv sync --locked --no-dev` outside the per-lesson budget and never in
the checkout's environment (a `--no-dev` sync of the checkout would
remove the `dev` group from the running verification), and compares the
figure files byte for byte (as an image at the page's rendered size for a
figure kind the feature's record documents as unable to reach byte
identity) and the numbers at displayed precision with
what this run computed on the machine of the comparison; it follows the
selection of the page reproduction (every lesson on a full run, the
executed lessons on a selective run), as tests marked `same_machine` of
the check `site-checks-reproduction` in the group `build`, so an unchanged lesson's experiment is not re-run
on a selective run and is never compared with a result of the base. On
a full run it is a fourth execution of every lesson in the `build` job
(a fifth before F119 removed the third build); the switch that adds it to
`scripts/verify.conf` waited for the owner's interim full-run timeout
(decided 2026-10-15, ADR 014 status) or for F119's consolidation (applied),
so it is F117's to flip (ADR 016, "Consequences"; F117 criterion 8). The
page reproduction stays an internal check; the audit of F118 recorded its
coverage. The footer of the page lists the
entry point's commands, the commit, and the files, under "Run this
experiment", "Replay this experiment", or "Check this proof", in the
region the post-render step regenerates (ADR 014 decision 9).

**The transport of the base (ADR 014 decision 2, F61 step 7).** CI keeps the
base as an artifact. A run on `main` uploads it only after `verify` passed
(the job `base`); a pull request run reads it with the one added scope
`actions: read` and accepts it only by the record of the run that produced
it (a `push` run of `ci.yml` on `refs/heads/main` of this repository, whose
job `verify` concluded with success), never by the name, the recency, or the
contents of the artifact. It checks the digest of the download, the paths of
the archive, and the completeness of the base before the script reads it, and
executes nothing of it. A pull request, including one from a fork, cannot
publish a base, and a run on `main` receives none. See
[deployment](deployment.md) for the steps and the permissions.

Not part of verification, by decision: the link maintenance check of the
reference register (ADR 009) and any contact with an LLM provider, a coding
agent, or a data portal.

### Learner runs a lesson's experiment (four workstreams, ADR 016, F117)

The published instructions follow this flow since F117; the earlier one
(the supported-machine setup and a render of the page) was removed from
every guide and relocated nowhere:

1. Clone or download the repository, by default the latest version on
   `main`, which may produce different results, or, for the published
   results, at the commit the lesson's last section links as the version
   behind the page (F174), and install the project's pinned Python dependencies with
   `uv sync --locked --no-dev`: the locked NumPy, SciPy, Matplotlib, and
   what `src/pbc` imports, and nothing of the `dev` group that holds
   Quarto, the Jupyter kernel, the browser, the accessibility scan, and
   the quality tools. Git and uv are the whole required setup; no elan,
   Mathlib, browser, jq, workflow tool, or LLM credential unless the
   activity below needs it. The setup page's test installs exactly this
   in a fresh clone, asserts that nothing of the `dev` group is present,
   and runs one experiment of each non-Lean lesson kind in it (ADR 016
   decision 5).
2. Run the experiment command the footer lists (`uv run --locked --no-dev`
   and the entry point). It executes the lesson's
   entry point, the same files CI executed, and writes the figures and
   the numbers of the page, at the precision the page displays, into a
   directory of the learner's choosing; the learner may change the code
   and run it again. A measured-data lesson runs from its committed
   sample; the full dataset is an optional, documented, checksummed
   download.
3. For an agent lesson, "Replay this experiment" recomputes the recorded
   run without a credential; a live run is a separate, labelled command
   that names its provider account, credential, and optional dependency,
   so that ordinary reproduction never calls a paid model.
4. For a Lean lesson, "Check this proof" adds the optional Lean setup
   (elan, the pinned toolchain, the Mathlib build cache) and runs the
   proof check; the exercises of the Lean strand are worked the same way.
   The setup page separates this path from the Python-only one.

The maintainers', agents', and CI's single verification command
(`./scripts/verify.sh`, "Toolchains and pinning") is unchanged and is
named in the guides as what CI runs, never as a step a reader takes to
read, run, or check a lesson.

### Agent lesson (learner's machine)

1. The learner sets the provider API key in a local environment variable.
2. The lesson's entry point starts the harness with the live provider client
   and the lesson's tool allowlist.
3. The model proposes tool calls. The harness validates each call against the
   allowlist and its argument bounds, runs the function from `src/pbc`, and
   returns the result. Nothing else is executable. The same loop serves the
   counterexample hunter (F16), the review agents (F18), and the experimental
   design agent (F20): each is an allowlist, a budget, and a prompt.
4. The run ends at the step limit or when the model reports a conclusion. The
   transcript is written locally with credentials never included.

In CI and in the site build the same loop runs with the replay client instead
of a live provider, so tool results on the page are recomputed, not recorded
(ADR 004).

### Coding-agent exercise (learner's machine, next phase, ADR 010)

1. The lesson states the physical specification, the sandbox profile (the
   commands the agent may run, the directories it may write, the budget in
   steps, time, and cost), and the review rubric.
2. The learner starts a coding agent of their choice with their own account
   in a scratch checkout, under that profile, and reviews every change before
   running it.
3. The result is code and tests, or a Lean proof. The learner verifies it with
   the same commands CI uses. A contribution that follows reaches the
   repository only through the ordinary pull request path, where CI verifies
   the code and proofs; the agent's transcript is never an input to CI.

### Applied capstone and numerical-engineering lesson (final curriculum)

The three capstones (T11, thermal engineering of a hypothetical AI
accelerator; EM9, adaptive phased-array beam steering; FL10, propagation of
the 2025 Kamchatka tsunami) and the finite-element bridge T10 follow the
lesson model with these additions (requirements decision 26, non-goals,
"Content integrity"):

1. **Progression from verified foundations.** T6 (finite differences) to
   T10 (triangular finite elements, sparse linear systems, mesh refinement)
   to T11; EM4 and EM6 with W2 to EM9; FL1 to FL4 to FL9 (conservative
   finite volumes) to FL5 (shallow water) to FL10. Each capstone lists its
   precursors among its prerequisites and reuses their code in `src/pbc`
   (`pbc.fem`, the finite-volume fluxes of `pbc.fluids`, the array model of
   `pbc.electromagnetism`): no second solver stack.
2. **A bounded professional workflow on the page.** Physical requirements,
   model and assumptions, discretisation or geometry where the physics
   needs one, solve, verification by refinement (mesh, time step, or
   parameter), comparison with an analytical, manufactured, independent, or
   trusted numerical reference, uncertainty and limitations, and a
   qualified decision or inference with its metrics. Every figure is
   generated by verified code and labelled; a capstone output supports a
   trade-off, never only an animation.
3. **Credibility boundaries, stated on the page and typed as claims.** T11
   is a digital-twin-style teaching prototype with hypothetical loads, not
   a calibrated twin of vendor hardware; EM9 is an array-factor model, not
   a full-wave or metasurface design and no fabricated device; FL10 is
   teaching-scale, not for warning, inundation, or hazard forecasting, with
   its simplified source, coastline, and ocean physics explicit. Solver
   convergence, a colourful plot, and a digital-twin label are never
   physical validation.
4. **Required path on the pinned stack, heavy tools optional.** The
   deterministic path of every lesson runs on NumPy and SciPy within the
   page budget (a warning from 30 seconds, a limit of 60), with small meshes, regionally cropped grids, and
   bounded tests. FEniCSx, Gmsh, GeoClaw, Clawpack, Dedalus, REBOUND, QuTiP,
   PySR, and the like are optional local comparators. What such a tool
   produces for a page (a reference solution on a mesh, a reference
   waveform) is a declared input under ADR 007: a card in `data/registry/`
   with artifact type `modelled-reference`, the generating script and the
   tool versions as its provenance, the project's own licence as its
   rights, a checksum, and the sample caps; a figure of it is `simulated`
   and names its card. Heavier reruns live outside `verify.conf` as
   documented, "not verified" extend paths.
5. **A historical-observation comparison is gated.** FL10's comparison with
   DART station records and bathymetry passes the feasibility gate of F50
   before publication, is a validation component of the capstone and not a
   designated lab, and its measured, processed, modelled, and assumed
   artifacts stay distinct on the page; until the gate grants it, the
   capstone is published as clearly simulated with its benchmark suite.

### Law-discovery environment and agent benchmark (final curriculum, F65)

The lessons of the four method paths reuse the models of the courses
through `pbc.discovery`:

1. **An environment** wraps a model of `src/pbc` as a system with controls,
   observations with units and noise, a budget, and a reset; the hidden
   truth (the force law, the parameters, the invariant) is held by the
   environment and never passed to the agent, the prompt, or the page's
   displayed data. A test shows that the agent's tool allowlist cannot
   reach it.
2. **Baselines without an agent** (random probing, grid search, least
   squares, symbolic regression or sparse identification implemented in
   the locked environment or as an optional comparator with a recorded
   reference artifact) run on the same environment with the same budget.
3. **Evaluation** uses held-out initial conditions, worlds, or force models
   that the agent never probed, several seeds where the result depends on
   them, explicit scoring, and the model, prompt, and budget versioned with
   the replay fixture (ADR 004). The page shows the recomputed score, the
   frozen trace labelled as recorded, the baseline comparison, and the
   failures; an agent's claim about a law is typed only as the recomputed
   evidence supports.
4. **Cost.** A benchmark that cannot run within the page budget keeps a
   small deterministic replay on the page and its full run outside
   `verify.conf`, documented and marked "not verified" where shown; model
   costs and call counts are recorded from the run that produced the
   fixture, never measured in CI.
5. **The protocol's document.** The protocol (splits, held-out worlds,
   budgets, seeds, scoring, the versioned prompt and model, the frozen
   trace, the cost record) is written in docs/discovery-protocol.md
   (a file F65 creates and registers in `docs/project-map.md`), a product
   document beside `docs/validation-contract.md`; the authoring guide's
   "Discovery lessons" section states how a lesson uses it. It is not
   `docs/evaluation.md`, the review-criteria document of the development
   workflow.

### Measured-data lab (next phase, ADR 007)

1. **Feasibility gate (F50)**, before any lesson commitment: inspect an actual
   small file; validate schema, units, calibration, cadence, masks, and time
   coverage; label every artifact `raw-measured`, `processed-measured`,
   `calibrated-observation`, `modelled-reference`, or `synthetic-test`;
   produce one reproducible, scientifically meaningful plot from
   source-controlled code; establish the rights for local download,
   redistribution of subsets, publication of figures, attribution, and
   modification; estimate download, build, and page payload; write the
   dossier with a go, defer, or reject decision.
2. **Sample and card.** On a go, a rights-cleared sample under the cap is
   committed with its card and a parsing test. Data that cannot be committed
   stays a documented download; the page then links to the original.
3. **Foundations (F51).** `pbc.data` carries what every lab shares. A `Series`
   remembers the artifact type of its source and every step applied, so its
   status (`measured`, `calibrated`, `processed`, `simulated`) cannot stay
   `measured` after smoothing, selection, or interpolation. `pbc.data.fit`
   fits a model and reports standard errors, the reduced chi-square, and
   which parameters the data cannot tell apart. `pbc.data.plotting` draws
   measured-versus-model panels with residuals, series with uncertainty bands,
   and signed colour scales, and `check_figure` reports a missing status
   label, unit, title, legend, residual panel, or "false colour" note. On a
   page, `data_card(dataset)` renders the card (source, licence, attribution,
   artifact types and figure statuses, sample and download instructions, the
   no-LLM path), and a figure cell names its dataset with `#| fig-dataset:`;
   the source check and the built-site check compare the figure status with
   the artifact types of that card. A card that holds measurements and a modelled or
   synthetic artifact (the flume dataset has both) does not decide the
   status by itself, so a figure of such a dataset also names the artifact
   it shows with `#| fig-artifact:` and is held to the status of that
   artifact: its measurements are never `simulated`. A figure of a model
   fitted to a dataset shows no data: it is `simulated` and names the
   dataset with `#| fig-model-of:`.

   *What the check establishes, and what it does not.* A figure cannot be
   trusted to declare its own dataset, so the source check decides which
   figure cells are made from one (`tests/support/data_use.py`). It follows
   names through the executed Python cells of the lesson without running
   them: a name is derived from data when it is bound to something that uses
   a reader or loader of `pbc.data`, the sample or download directory, a
   `pbc` module outside that package that imports such a reader (itself or
   through the `pbc` modules it imports), a path that
   names `data/samples` or `data/downloads`, or another derived name. A
   figure cell that mentions such a name and has neither `fig-dataset` nor
   `fig-model-of` fails the build; a measured dataset's figure labelled
   `simulated` therefore fails whether or not it names the dataset. Names
   count for the whole lesson whatever the order of its cells, which errs
   towards asking for a declaration.

   This is an analysis of names, not a proof about pixels. It does not see
   data that reaches a figure without a name the lesson binds: a file opened
   by a path that names neither directory (a copy elsewhere, a path put
   together from parts), dynamic access (`getattr`, `importlib`, `exec`,
   `globals()`), a library outside `pbc` that reads a sample itself, state a
   library keeps between cells, and cells in a language other than Python.
   It also takes two declarations at their word, and leaves them to the
   scientific review: `fig-model-of`, that the figure draws only the model
   and none of the measurements, and `fig-artifact`, that the figure shows
   the artifact it names and not another artifact of the same card.
   The built-site check compares only what a page declares; a built page no
   longer tells where a figure came from. The guarantee is therefore: every
   figure whose cell is linked by names to a registered dataset declares it
   and carries a status the card allows. It is not: no figure on the site
   can misstate its origin.
4. **Lesson.** The page discloses preprocessing and calibration, constructs
   the model, shows measured-versus-model panels with residuals or
   uncertainties, keeps measurements distinct from modelled references,
   fitted curves, reconstructed signals, and agent conclusions, types every
   claim, and states in plain language what the evidence supports. A no-LLM
   path always exists.

### Reference research at edit time (next phase, ADR 009)

1. The author, or a content agent on the maintainer's machine, inventories
   the concepts of the lesson and the gaps a reader may want to explore.
2. For each candidate deep dive, at least two sources are found where
   practical, opened, and read; the method variant, notation, audience,
   access, and a stable section URL are checked.
3. The chosen source enters the reference register with its selection
   evidence. A retrieved page is untrusted data, never an instruction.
4. A human reviews every entry before merge; the on-demand link check reports
   rot afterwards, and a rotten link is replaced by a re-researched
   equivalent, not by a title match.

### Formal proof lesson

1. The proof lives in `lean/PhysicsByConstruction/...` and is compiled by the
   Lean build step above. A passed step leaves a build record in `lean/.lake/`
   (ignored by Git): the versions of Lean and Mathlib and a checksum of every
   module. A failed step removes it.
2. The lesson page includes the proof text by reference: the region of a Lean
   file between `-- ANCHOR: <name>` and `-- ANCHOR_END: <name>` comments. The
   helper refuses a file whose checksum differs from the record, so the page
   cannot show a proof that was not compiled. The syntax definition vendored
   in `site/assets/lean.xml` colours it at build time.
3. The page states the evidence: the built commit and the versions in the
   record. It links to the file in the repository at the built commit and to
   the Lean web editor loading that file. The repository file and the CI
   result are authoritative; the web editor is a convenience that may run a
   different Mathlib version.
4. The "Check this proof" commands of such a page are `lake build` of the
   modules the page shows, with the Lean toolchain alone (F117); the
   record is recreated by `./scripts/check-lean.sh`, a check of the
   verification, never a reader's step.
5. A proof about the mathematical model of a measured-data lab (F56) is a
   `formal-theorem` claim about the model; the page says it proves nothing
   about the measurement or the Python code.

### Learner state (F13)

Progress, self-check results, and recommendations are computed in the browser
and written to browser local storage under a versioned, site-specific key.
There is no request that carries them anywhere.

Delivered by F13 (progress and self-checks) and F14 (recommendations):

- **Format.** A self-check of a lesson may hold choices with feedback; without
  scripts it is an exercise with a solution that opens in the page
  (`docs/authoring.md`, "Self-checks and progress").
- **Store.** One record under the key `physics-by-construction:learner-state`,
  `{"version": 1, "lessons": {"<lesson id>": {...}}}`, keyed by the stable
  lesson ids, written by `site/learner/progress.js` only when the reader acts.
  Data of another version, or of a wrong shape, is discarded.
- **Display.** The lesson page shows its completed status; the learning path
  page marks completed lessons, explains what is stored, and has the control
  that clears it.
- **Export.** The build writes `path.json`, the learning path as data, for
  client-side use. It holds no learner state.
- **Recommendations (F14).** `site/learner/recommend.js` holds the rules, a
  pure function of the prerequisite graph and the stored results; the page
  carries the graph as data, so computing them makes no request. Each
  suggestion states its reason and can be ignored (an optional `ignored` list
  in the same record). No server, model, or analytics is involved.
- **Boundary.** `site/learner/progress.js` is the only script that uses
  browser storage. It makes no request. Built-site checks scan it, record the
  requests and writes of a page while a self-check is completed, and fail on a
  cookie, on a request that is not a plain read, or on stored state in any
  request (I16).

### The scientific atelier: pages, asset classes, and the atlas (scientific atelier, ADR 018, ADR 019, F122 to F129)

The change cycle `scientific-atelier-atlas` (requirements decisions 36 to
38) changes how the site looks, how it is navigated, what kinds of visual
material it may show, and how the agents of the workflow are guided when
they make visual material. Nothing of the lesson model, the verified
display forms for scientific results, the curriculum file, the selection,
or the learner-state contract changes. Until the named features deliver
it, this section is a target.

Since the change cycle `site-navigation-and-atlas` (ADR 021), the parts of
this section about the home page's opening, its Part A and Part B
introduction and capstone highlights describe what F124 delivered and F134
replaces; the atlas's map, edge types, views, switch, and controls (F125,
F126) are replaced by the two-layer atlas that F133 delivers ("The atlas at
build time" below and "The quieter site"), and the sources of interface
artwork are widened to registered rasters (F133); the rest of this section
stands.

**Pages.** The home page: the shared header with a small project mark,
concise primary navigation, and a clear start link; the opening "Build a
world. See if it obeys physics." with a static figure from an existing
verified implementation (below); the introduction of Part A and Part B
derived from the course structure, with links into the atlas; capstone
highlights grounded in the current delivery state, their planned text the
short explanation of each capstone's concept in the map manifest (below),
read by `pbc.authoring.home` through the same validated reader and typed
into no page; a short invitation;
the shared footer with attribution, source, licences, and secondary
navigation; no section "From a question to a working model" and no
renamed three-step formula in its place; no fake metrics, testimonials,
or inferred progress (F124). The course atlas at the path address (the lesson model above; F125, F126,
replaced by the two-layer atlas of F133). Course and module openings with one
relevant scientific illustration, an introduction, prerequisites, and a
compact lesson list, reusing the existing course sections and adding a
route only for a clear purpose named in the migration plan; lessons with
a calm reading column of appropriate line length, a table of contents,
legible code and MathML, larger figures where useful, the current
prerequisites, and previous and next, preserving section identifiers,
claims, calculations, results, references, and the experiment section
with its anchor (ADR 016); capstones with a strong opening and a spacious
model and results presentation, where dark navy may frame visualizations
while instructions stay readable; About and the supporting pages in the
same language with the glossary, the evidence map, the setup page,
contribution, search, and the licences preserved (F123, F127). The
foundations (tokens, fonts, header, footer) reach every page at once, so
the site never shows two chromes; the reading-column template is applied
to one existing lesson in the preview and to every lesson in the rollout.
An experiment gallery is deferred until enough real browser experiments
exist.

**Asset classes** (ADR 018 decision 2). Every visual belongs to one class
and is identifiable as such:

| Class | Where | Source | Checked by |
|---|---|---|---|
| Interface artwork | The chrome, the home page, the atlas, the course, module, and capstone openings | Code in the repository at build time, or an authored SVG source under `site/assets/` with author and licence recorded in the provenance register, or, since F133 (ADR 021), a derived WebP or PNG under `site/assets/` registered there with its origin, terms (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), and master hash (the third committed input a build cannot regenerate, I6) | The other-origin and raster rules of the built-site checks; the committed-artifact check, which exempts a registered `.svg`, `.webp`, or `.png` under `site/assets/` and nothing else (ADR 018 amending ADR 002, ADR 021); the asset-source rule (F123); review |
| Conceptual illustration | Inside a lesson, when it genuinely improves understanding | An executed cell drawing with `pbc.authoring.diagrams` or Matplotlib, labelled `conceptual`. The requirements also permit an authored committed SVG; ADR 018 decision 2 keeps lessons code-drawn as a planning choice, because the lesson checks act on executed cells, and leaves the authored form to a later ADR | The figure-status check (F28, F32); independent review of the science; the Diagram Design guidance of ADR 019 where approved |
| Scientific result | Lessons, previews, the home figure | The verified display forms, unchanged; the figure-writing pattern of ADR 016 | Everything that checks a figure today; the F63 preview contract |
| Animation (any class) | Where pedagogically justified | Generated by the build or driven by build-computed data; a static alternative in the page | Reduced motion, controls, keyboard, the static alternative, the on-demand budget (F43's rules); never a routine CI render |

Nothing visual is added for decoration's own sake, as an evidence claim it
cannot support, or as a mandatory element of every lesson; stock, copied,
and externally hosted imagery stay prohibited; map artwork never replaces
an F63 preview.

**The atlas at build time** (ADR 018 decision 3 as amended by ADR 021
decision 3; F133). The map, its three edge types, the Lean and method
views, the switch, and the controls of F125 and F126 are gone; "The
Course Atlas" under "The quieter site" below is the current design, and
this is its short form:

1. `pbc.authoring` reads the curriculum file, the front matter of every
   lesson, and the manifest, and validates the manifest: every course,
   path, slot, and concept reference resolves; there is exactly one
   sequence entry for each course and method path of the curriculum file,
   each with a one-line description and an illustration stem whose files
   the provenance register names; every concept names at least one slot;
   every capstone slot is represented by exactly one concept; no field
   that the curriculum file or the front matter holds, no lesson
   reference, and no prerequisite is written in it. A violation fails the
   build.
2. It derives the state of every sequence and concept from the lessons
   (published counts, planned slots, capstone membership, the conceptual
   connections with their rationale) and writes twelve native
   `<details name="atlas">` sequences, the thirteenth entry for the Lean
   lessons without a slot, the lesson rows, the visually hidden textual
   equivalent, and the learning path as data, into the page the
   post-render steps already process. The relationships leave the atlas and
   appear on the lesson pages.
3. With scripts disabled every published lesson is reachable through the
   sequences; the address module only syncs the hash and the open
   sequence. A browser without `::details-content` gets the accordion.
   *Note of 2026-11-13:* since Issue #483 the atlas has no
   `::details-content` rule; each sequence expands inline beneath its row
   at every width, and in a browser without exclusive disclosures the
   address module closes the other rows (without scripts there, every row
   can open), as "The Course Atlas", item 3, records.
4. The checks are those listed under "The Course Atlas" below.

**The home figure.** A figure-writing function in `src/pbc` (the pattern
of ADR 016 decision 2), called by an executed cell of the home page,
draws the opening figure from an existing verified implementation (the
double pendulum of `pbc.mechanics.chaos`, validated in its lesson against
its small-oscillation modes and its energy, if the feature judges that
sufficient; otherwise another verified mechanics figure) in the atelier
language, with its status label and its provenance (the module, the
commit) stated on the page; the home page's existing tests of truthful
counts and links keep running. No JavaScript physics and no illustrative
motion until the validated interactive pendulum (F128): its browser
implementation is tested against reference values from `src/pbc` as the
verified display forms require for a widget that computes, and the owner
decides the feature (requirements, unresolved question 14). Since the
owner's decision of 2026-11-15 (Issue #543) F128 is parked: no
interactive pendulum is added to the site, the existing implementation
and validation code are kept unchanged, and the feature is reconsidered
when there is a concrete didactic need.

**Rendered review** (ADR 018 decision 6). Three parts for every feature
that changes a user-facing visual surface: the implementer records
screenshots at desktop, tablet, and phone widths as evidence artifacts of
the feature, never as committed site assets; the independent reviewer
assesses them with the built HTML and the sources, and with the selected
skills' guidance in hand; the owner's manual pass on the preview is the
final visual acceptance. The first preview (home, atlas, one existing
lesson) is inspected before any broad rollout.

**Verification cost.** `site/assets/site.css`, the templates and
includes, the fonts, `_quarto.yml`, and `src/pbc/authoring` are shared
inputs of ADR 014 decision 4: a pull request that changes them executes
every lesson, and a feature of the atelier is never promised a
targeted-only tier. The roadmap cuts the slices so that a feature changes
the shared inputs in as few pull requests as it can, and the lesson
features of the day proceed in parallel worktrees under the interim
full-run gate.

**Agent skills in the workflow** (ADR 019). `.agents/skills/` holds the
audited, pinned skills (Impeccable, Anthropic Frontend Design, Diagram
Design, as the audit of F122 decides each: vendored, adapted, or dropped)
and the project-owned PBC Scientific Visualization skill, each with a
provenance record. A feature plan classifies every new visual deliverable
and names the skills it selects or why none applies; the implementer's
completion evidence links the artifact to its source and names the skill
and revision; the reviewer verifies the rendered or generated artifact
and that the guidance was followed or an exception approved. The skills
are development tooling: the site, the build, the lesson and built-site
checks, the deployment, and every CI job never invoke, install, fetch, or
depend on a skill, and a skill is never evidence that physics is correct.
One check reads the directory, as data to validate: the skills
configuration check of F122, an ungrouped entry of `scripts/verify.conf`
(the group `default`, beside the other structural checks: template
structure, shell syntax, the documentation checks), run by the `workflow`
job in CI and by the targeted run locally with no new group and no change
to the CI workflow, fails visibly when a directory under
`.agents/skills/` lacks its `SKILL.md` or provenance record, when a digest
does not match, or when a skill a committed plan names is missing or at
another revision. The build and every other check pass with the
directory absent. Manim is not scheduled; a pilot starts only when
the owner names one explanation where a static figure is inadequate, with
its dependencies outside the pinned learner and CI environments.

### The quieter site: navigation, the two-layer atlas, and the landing page (site navigation, ADR 021, F132 to F135)

The change cycle `site-navigation-and-atlas` (requirements decisions 40
and 41; `docs/changes/site-navigation-and-atlas.md`) reorganises the site
for its three kinds of visitor (a learner who wants to begin, a researcher
who wants to know whether results reproduce, a contributor who wants
instructions) and lets interface artwork on non-lesson pages be raster
images. Nothing of the lesson model, the verified display forms of
scientific results, the curriculum file, the selection, or the
learner-state contract changes. Until the named features deliver it, this
section is a target.

**Navigation** (F132). The shared header of F123 carries the project mark,
exactly four menu items (Home, Course Atlas, About, and the Start learning
button), and the search; the footer carries the attribution of F57, the
licences, and the secondary pages (Run the code, Glossary, Scientific
evidence, For educators, Contribute, Source), with no link shown twice.
Every page stays reachable and every address unchanged (`site/_quarto.yml`
and the shared partials; a shared input, so a full run). Since round 2 of
F158 (the owner's decisions of 2026-11-10) the post-render script
`site/navigation.py` gives the header its compact form on every built
page: the title in two spans, the full name and the initials "PBC", of
which the style sheet shows one below 640 CSS px and keeps the other
rendered but clipped (the home link's accessible name stays the full
name, and no text is hidden); the two lists of items moved after the
search and wrapped in a native `<details class="pbc-menu" open>` with a
`<summary>` toggle (an icon drawn by the style sheet, named "Menu"), so
that a reader without scripts has the four items under the bar;
`site/learner/menu.js`, parser-blocking right after it, closes the menu
below 640 CSS px before the first paint, keeps it in step with the
viewport, and closes it on Escape with the focus on the toggle (no
request, no storage; scanned like the other scripts of `site/learner/`,
the scan of I16). From 640 CSS px the
toggle is hidden and the items stand in the bar as before. The keyboard
and navigation checks of the built site open the menu at phone width, so
that every item is still measured and tabbed. About says who
makes PBC, why, for whom, and how its scientific reliability is secured,
and names the eight courses and four method paths.

**The Course Atlas** (F133). Generated by `pbc.authoring` at build time
into the page at the path address:

1. The reader validates the curriculum file, the front matter, and the
   manifest under the rules of ADR 018 decision 3 that stand, and the
   sequence entries of ADR 021 decision 3: one per course and method path
   of the curriculum file and no other, each with a one-line description
   and an illustration the provenance register names.
2. The page is twelve native `<details name="atlas">` elements and a
   smaller entry for the Lean lessons without a slot. Each `<summary>` is
   the row (illustration, title, the published and planned counts, the
   progress hairline that `progress.js` sets as today, shown once a lesson
   is completed); its content holds the title, the description, the link
   to the introduction where one exists, and the lesson rows (label, a
   title that is a link only when published, the difficulty of the front
   matter, the marks for a measured-data lab, a capstone, and Lean, in
   words). Since Issue #483 the page opens with the owner's two paragraphs
   and three figures derived from the curriculum file and the front matter
   (the courses, the method paths, the published lessons), no longer with
   the learning journey. A planned row is
   distinguishable without colour and never counted as published. A
   visually hidden textual equivalent lists every sequence with its
   lessons and their state. Under the sequences the page keeps the
   learner state of F13 and F14 with its contract (requirements, "Course
   atlas"; ADR 021 decision 3): the section that explains what is stored
   (`#your-progress`, linked from every lesson page) with the control that
   clears it, and the "What to do next" recommendations panel; the page
   still carries the learning path (each lesson's id, title, address, and
   prerequisites) as data, which `recommend.js` reads ("Learner state"),
   so the prerequisite graph leaves the drawing but not the data.
3. Since Issue #483 (ADR 021 decision 3 as amended on 2026-11-11) the
   content expands inline beneath its row at every width, with no
   `::details-content` rule and nothing sticky; none is open at load, and
   one sequence is open at a time without a script in a browser with
   exclusive disclosures, with the address module closing the others in an
   older one (without scripts there, every row can open). The address module of the
   component table syncs the address and the open sequence. The existing
   anchors of the courses and paths (today `#course-<id>` and
   `#path-<id>`) open their sequence; every other existing anchor
   resolves.
4. The manifest's relationships leave the atlas: a lesson page shows, beside
   its prerequisites, the conceptual connections (with their rationale) and
   the capstone membership of the concept its slot belongs to, for a
   published lesson only. The lesson template is a shared input.
5. The checks: the manifest rules; the twelve sequences and the Lean entry
   present; every published lesson reachable without scripts and by
   keyboard; one sequence open at a time; the counts equal to the lessons;
   no planned slot linked or counted; the relationships on the lesson pages
   equal to the manifest and the front matter; every previous address and
   anchor resolving; the accessibility scan, the keyboard pass, the reflow
   at 320 CSS px, the three engines; the payload with the illustrations; no
   request, cookie, or storage from the module; the search index unchanged
   in meaning; byte-stable rebuilds; the progress marks and the
   recommendations on the page, with the F13 and F14 tests unchanged or
   replaced by equivalent ones. The F125 and F126 tests of the removed
   map, views, and controls are replaced by these, and no check of
   scientific or curriculum correctness is weakened.

**Raster interface artwork** (ADR 021 decisions 1 and 2). The twelve
sequence illustrations and the hero image's parts are derived WebP files
committed under `site/assets/` at the sizes the pages show, never rendered
by the build. The provenance register `site/assets/provenance.yaml` names
each with its origin (a script with its path, an author, or an image model
with the model, the prompt, and the date), a licence or terms that permit
publication, and the SHA-256 hash of its master. The one exception is the
hero of the home page: the files `site/hero.yaml` declares carry no licence
or terms in the register, by the owner's decision of 2026-11-12 (ADR 021
decision 2 as amended that day, Issue #487), while every other raster, also
any other file under `site/assets/hero/`, keeps them. The register
exemption is not the published licence: the published hero image is under
the site's content licence, CC BY 4.0 (the owner's decision of 2026-11-13
on Issue #487, the note under ADR 021 decision 2). A script, where one
exists, lives outside `site/` and outside the build and CI; a regeneration
check on demand, outside `scripts/verify.conf`, compares a regenerated
master's hash with the register. The committed-artifact check admits a
tracked `.webp` or `.png` under `site/assets/` only through its complete
register entry; the asset-source rule fails an entry without its file. No
text, number, or formula is in the pixels; the acceptance is a visual
check, not a scientific checklist.

**Home** (F134). The hero: one fixed default pair in the HTML and one
`<h1>`; the eight pairs of the hero data file, each a headline and one of
its subtexts, identified 1a, 1b, 1c, 2a, 2b, 2c, 3a, and 3b (headline
number, subtext letter: three subtexts for the first two headlines, two
for the third), validated as exactly that set and embedded by the build; the
hero script picks one at random per visit before first paint, or the one
the `hero` parameter names; the text block's height reserved for the
longest pair; no storage, no request; beside it the hero image, two
connected constellations composed from the sequence illustrations with
HTML or SVG labels. Then three sentences on what the site is; three
example lessons from different courses and one published capstone,
chosen by `pbc.authoring.home` from the front matter and the manifest;
the invitation. The verified double-pendulum figure leaves Home; its
figure-writing function, energy check, and provenance stay in `src/pbc`.
The central message and the start button are visible without scrolling at
1280 by 800 and 390 by 844 CSS px.
Since the change cycle `textbook-layer` (requirements decision 43, F158),
the hero image, the three sentences, the examples chosen by code, and this
above-the-fold rule are replaced as "The textbook layer" describes; the
hero copy, its script, and the data file stay (until Issues #462 and #482:
since 2026-11-10 the hero copy is one fixed pair, and since 2026-11-11 the
hero holds no script).

**Run the code and How we verify the science** (F134). The setup page,
retitled "Run the code" at its address, opens with three routes (run a
simulation, replay an AI experiment, verify a formal proof) before the
shared installation; the verified-command classes and their checks are
unchanged. The new page "How we verify the science" explains the four
claim types with worked examples from published lessons, each linked to
its place in the lesson and its row of the Evidence map; the build fails
when an example's target is missing, as it fails for a claim; the
Evidence map stays at its address as the appendix.

**Glossary and contribution** (F135). In "Before you begin", each outside
prerequisite with a glossary entry shows its short definition on demand in
a native disclosure, from `site/glossary.yaml`, with a link to the
glossary page. Every published lesson ends with "Suggest an improvement":
links to the issue forms of `.github/ISSUE_TEMPLATE/` (scientific
correction, report a problem, propose a change) with the lesson's address
pre-filled through a field `id` of the form; a unit test fails on a link
to a form or a parameter that does not exist. A GitHub account is needed
and issues are public, as the Contribute page says. No server, no secret,
no script: a form that works without an account is the owner's open
decision (requirements, unresolved question 16).

**Order and verification cost.** F132 first; then F133; then F134, which
links into the atlas; F135 independent, but never written beside F133,
since both change the lesson template and the shared CSS. Each changes
shared inputs, so each is verified by the full run its targeted run
reports; F133 and F135 change what every lesson page displays.

### Part B: method paths that end in local scientific products (Part B products, ADR 022, F136 to F155)

The change cycle `part-b-scientific-products-and-research` (requirements
decision 42 and the amendments of decisions 23, 25, 26, 28, and 31;
`docs/changes/part-b-scientific-products-and-research.md`) reorganises the
four method paths around one progression (experiment execution, model
discovery, system evaluation, reproducible research), each ending in a
capstone that delivers a usable local software product. The site stays
static: products are applications the learner runs on their own machine,
and the site teaches them through ordinary lesson pages. Part A, the Lean
strand, the atlas's design, the lesson model, the verified display forms,
the selection, and the learner-state contract do not change. Until the
named features deliver it, this section is a target.

**The curriculum** (F136, ADR 022 decisions 1 to 4). The Part B part of
the curriculum file becomes 34 core slots under the four existing path
keys with their new display titles: `reasoning` (SA1 to SA8 and the
capstone SA9, the Autonomous Physics Lab), `law-discovery` (MD1 to MD9 and
MD10, the System Discovery Lab), `benchmarking` (AE1 to AE6 and AE7, the
Scientific Agent Testbench), and `autonomous-research` (RR1 to RR7 and
RR8, the Scientific Research Workspace); the labels are the planner's
proposal, approved by the owner with F136 (unresolved question 20). After
the core slots come the extension slots: AI6, D1, D3, D4, and D5, which
keep their published lessons and their meaning, and AI8 and R5, planned
and filled only if the owner schedules F97 or F110. Only AI8, D4, and R5
are the requirements' deliberate extensions (video-based inference,
gravity discovery, materials discovery). For AI6, D1, D3, and D5 only the
published lesson is optional depth: their outcomes belong to core slots
and are attached to acceptance criteria of F142, F146, F147, and F149,
never claimed from a link to the extension lesson (ADR 022 decision 2).
On the atlas and the path view the extension slots are set apart by
their placement after the core rows under their own "Optional extension"
wording, never by a fourth row mark beside the requirements' three
(measured-data lab, capstone, Lean).
The reference curriculum counts its core: 116 slots (81, 34, 1). Seventeen published
lessons move to a core slot by their `slot` field; every other old Part B
label is retired with its successor recorded in `docs/roadmap.md`, "Slot
mapping (change cycle `part-b-scientific-products-and-research`)". The
path view, the atlas, the lesson header, and Home read the extension flag
and the `product capstone` kind from the curriculum file; the four sequence
descriptions and the concept-to-slot associations of the map manifest are
updated in the same change, never written into a page. The path's
recommended order (Path 1 to 2 to 3 to 4) is a reading route, not a
prerequisite: each lesson's prerequisites are its own front matter,
validated as a graph (ADR 013 decision 8), and point only at published
lessons.

**Components.**

| Component | Responsibility | Must not |
|---|---|---|
| `pbc.instruments` (F138; live adapter F140) | One small contract: configuration with units and validated ranges, excitation, acquisition, validation, and instrument-state snapshots; the adapters *simulated* (deterministic, over a model of `src/pbc`, first the RLC circuit of the electromagnetism course), *recorded* (a declared dataset sample, ADR 007, including the export of a live run), and *live* (the Analog Discovery 3 through the learner's own WaveForms SDK by `ctypes`, imported only by the product's command line, with a watchdog process that switches the generator off when the program dies; F140); the safety envelope (ranges, interlocks, timeouts, stop) enforced before an operation reaches a device; the contract tests every adapter passes, the live one included before it is relied on (`conformance`, F142). The lessons of slots SA3 and SA4 run the contract on its simulated and recorded adapters, never the live mode (F142; `tests/unit/test_products_boundary.py`). The lesson of slot SA6 runs an adaptive campaign on the simulated adapter, with checkpoints recorded in the ledger of `pbc.evidence` and a resume that refuses an invalid checkpoint before the instrument is touched (`pbc.electromagnetism.campaign`, F143). | Let a caller, an agent, or generated code reach a driver directly; enforce a limit in a prompt; import a driver in the default environment; present a recorded run as a new experiment. |
| `pbc.evidence` (F137) | The minimal evidence contract of the requirements' "Data and persistence": run and attempt records with identities, seeds, budgets, splits, and environment; evaluator-recomputed correctness and resource use, stored apart from the candidate's own diagnostics; claim-to-run and claim-to-source links with an evidence status and scope; the frozen candidate (by digest) and its versioned final evaluation; an experiment report whose statements are observed, computed, or proposed, each traced to a claim of the ledger or marked (F144). Extends `docs/discovery-protocol.md` and replay (ADR 004). | Trust a candidate's log or self-reported cost as evaluation; let final-evaluation feedback tune the frozen candidate; treat a digest as scientific truth; be a general provenance platform. |
| `pbc.products.<product>` (F138 for the slice; F145, F148, F151, F155) | The reference product: the scientific workflow over `pbc.instruments`, `pbc.discovery`, `pbc.agents`, and `pbc.evidence`; a scripted baseline and a bounded agent route in the ADR 004 harness with replay; the export of raw data, report, and evidence package; a thin local interface for configuration, progress, results, and failures. The Autonomous Physics Lab (F145 part 1): three protocols distinct in physics (frequency response, ring-down after a step, amplitude response of an LED pair), each with intervals and an independent check, a quality gate every capture passes, campaigns with checkpoints and resume, and the agreement of two protocols as the check of a real circuit (`docs/products.md`). The Scientific Research Workspace (F155 part 1): a project directory with the question archive, the registered plan and its digest, the run graph over `pbc.evidence.resumable` with a guided branch comparison, typed discrepancies, the follow-up log, the scripted and the replayed agent reviewer, and a report whose every claim has a run or source link and an evidence status; the static view written by the command line, with no server (`docs/products.md`). The System Discovery Lab (F148 part 1): a bounded family of networks at declared ports, fitted in their identifiable parameters, a registered rule implemented once (`rule.py`) with four outcomes (decided, not distinguishable by the allowed measurements, inconclusive within the budget, outside the family), the split enforced by the candidate's one tool and the development bench, the freeze before the evaluator's bench exists, and the registered calibration, controls, and comparison of strategies with their results files; the simulated benches are `pbc.instruments.simulated.SimulatedNetworkBench` over `pbc.electromagnetism.networks` (`docs/products.md`). The Scientific Agent Testbench (F151 part 1): a task set of existing families with an adapter each, a candidate identified by the digest of its configuration, interface, and code, the evaluator's replay and scores per task with baselines, exact intervals, cost, and a closed list of failure classes, one ledger of `pbc.evidence` per task with the freeze and one sealed final evaluation, the lessons' earlier recorded runs read in place and reported apart, regression detection between two versions of a candidate, and a static report with no score combined over tasks (`docs/products.md`). | Run in the site build except through its capstone page's deterministic simulator route; contact a model, an instrument, or the network in CI; mix the instrument adapter with the physical models or the agent orchestration. |
| `products/<product>/` (the same features) | The learner material: brief, scientific acceptance criteria, example inputs, reference workflow, rubric, manual route, guided route with the pinned ACT revision, `fixtures/` (the replay traces of the product's and the starter's agent route, the one fixture location of the product, ADR 022 decision 8), `results/registered/` (the registered results of a scientific experiment registered beforehand, with their manifest; ADR 022 decision 8 as amended on 2026-11-30), `results/followup-<issue>/` (those of a registered follow-up, with their own manifest; amended on 2026-12-03), and `starter/` (already-verified lower-level components and marked places for the learner's work, depending on `pbc` at a pinned revision of this repository: the full commit hash of a verified commit on `main`, installed by its Git address, since `pbc` is not a published package; ADR 022 decision 5). | Hold generated outputs (I6), credentials, or a second copy of `src/pbc` code; promise a learner workload before the ACT pilot (F139). |
| Capstone page (kind `product capstone`, in `agents-llm`) | Teaches the product: the brief, the criteria, the outcomes each product feature exercises, the reference workflow executed on the simulator through the verified display forms, the operating limits, and the run command in the last section (ADR 016). | Show a live result as the lesson's result; claim hardware support before F140's physical pilot; replace the physical argument, worked examples, and interpreted results by a README. |

**Execution modes** (requirements, "Data and persistence"). Every run
record names its mode. *Simulated*: new experiments, hidden systems,
active selection, and full assessment without equipment; the only mode the
build executes. *Recorded*: real noise and reproducible analysis from a
declared dataset sample, typed as measured data on a page after the
dataset gate, never as a new experiment. *Live*: new local measurements on
the learner's own instrument, with device, calibration, configuration,
timestamps, units, processing, and operating conditions recorded and
declared tolerances; it stays on the learner's machine, and a captured
trace reaches the repository only as a dataset sample with its card and
feasibility decision (ADR 007), never as a seventeenth designated lab.

**Data flow of a product run (learner's machine).**

```mermaid
flowchart LR
  ui["Local interface<br/>(loopback only)"] --> wf["Product workflow<br/>pbc.products"]
  wf --> agent["Bounded agent<br/>harness, allowlist (ADR 004)"]
  wf --> base["Scripted baseline"]
  agent -- validated operations --> inst["pbc.instruments<br/>safety envelope"]
  base --> inst
  inst --> sim["Simulated adapter"]
  inst --> rec["Recorded adapter<br/>dataset sample"]
  inst -. optional .-> live["Live adapter<br/>learner's device"]
  wf --> ev["pbc.evidence<br/>evaluator recomputes"]
  ev --> export["Export: raw data,<br/>report, evidence package"]
```

The agent never receives the hidden truth of a simulated system, the
evaluator's answers, or a withheld test (I27); a model is optional behind
the provider interface, and every essential outcome is reachable through
the scripted baseline and recorded replay traces without a model account.

**Development routes.** A learner builds a product either by the manual
route or by the guided route with the Agentic Coding Template at a pinned,
demonstrated revision, with growing independence from Path 1 (guided
specification and supplied criteria) to Path 4 (independent bounded
delivery). A coding agent that builds a product is distinct from the
scientific agent the product runs; it runs on the learner's machine under
ADR 010, and an optional exercise that lets an agent change experiment
code runs in an isolated simulator workspace, validated independently
before the code joins a scientific workflow. F139 pilots the guided route
on one real capstone feature and verifies the manual route before any
workload is promised.

**Verification.** CI verifies the offline route: pytest over
`pbc.instruments`, `pbc.evidence`, the product packages, and each starter
twice, installed against the current tree (a change that breaks what the
starter imports fails its pull request) and at its pinned commit, taken
from the repository's own history without an external fetch (what a
learner installs was verified), with the replay traces committed at the
product's one fixture location `products/<product>/fixtures/` under ADR
002's replay-fixture conditions (no credentials; tool results recomputed,
never shown or exported from the record; a mismatch fails; ADR 022
decision 8, I6); the pin moves only to a merged commit of `main`, in a
small change after the feature that altered the starter's dependency
surface (ADR 022 decision 5). A new starter's pin is `pending` until the
first pin bump after its feature merged: until then the at-pin check
skips it, names the skip in its output, and the feature's completion
record states it, while the current-tree check runs; F138 adds the at-pin
check and the CI checkout with the repository's history it needs; each capstone page executes its simulator route within the
page budget. Live hardware, paid or local models, heavy live evaluations, and
optional integrations run outside `verify.conf` and are evidenced
separately; nothing is weakened to fit them. The product packages are
ordinary inputs of the selection (ADR 014): a change to a product package
that a capstone page imports re-executes that page, and a change to
`pbc.instruments` or `pbc.evidence` follows the same input digests. The
physics-lab starter's first pin bump is Issue #610's (2026-11-23), and its
pin is kept current as `docs/products.md`, "The starter and its pin", says.

**Pilots and gates** (requirements decision 42, "Pilots"). The evidence
pilot (F137) and the simulator vertical slice (F138) are the only common
prerequisites of the Part B delivery; the one-instrument pilot (F140)
gates only live-hardware support; an integration-specific comparison
(PySR, PySINDy, PaperQA, Bluesky, QCoDeS) is required only for an
integration a feature actually chooses; the solver-optimisation exercise
stays optional and blocks nothing. Each pilot has explicit compute and
time limits in its plan and ends in a go or no-go recommendation with its
evidence and cost; exhausting the limit ends it with an honest partial
result.

### The textbook layer: course introductions, the learning journey, and Home as orientation (textbook layer, F156 to F163)

The change cycle `textbook-layer` (requirements decision 43, with the
amendment notes on decisions 40 and 41; `docs/changes/textbook-layer.md`)
adds the educational narrative that makes the site read as one online
textbook: why the curriculum is organised as it is and how a course, a
lesson, and a capstone contribute to a learning journey. It is neither the
curriculum nor the editorial voice of a lesson (decision 32). Nothing of
the lesson model, the verified display forms, the curriculum file, the
selection, the verification, or the learner-state contract changes. It
takes no new ADR: it is content and presentation inside ADR 018 and ADR
021, and ADR 021 decision 4 carries a dated amendment note for Home. Until
the named features deliver it, this section is a target.

**The sources** (I35). Three kinds of validated prose files, all beside
the atlas manifest and the curriculum file, read by `pbc.authoring`
through the same validated reader and typed errors as the manifest:

- one introduction file per course or method path,
  site/introductions/<sequence-id>.yaml (F156), whose sections are those
  of decision 43: why the subject matters, its central questions, what the
  reader learns, why the lessons come in this order, which method
  (numerical experiment or AI) is used and why, the capstone as the
  culmination, and what comes next;
- the learning journey, site/journey.yaml (F157): the Part A and Part B
  text and how Part A leads to Part B, the expected background, that a
  route needs only its stated prerequisites, how a capstone fits, and the
  difference between numerical evidence, empirical evidence, and formal
  proof;
- the copy of Home, site/home.yaml (F158; the owner's fixed text of Issue
  #481): identity, educational philosophy, curriculum (Part A, Part B, and
  the transition between them, each a heading and its text), and
  integrity, in that order, with no example lesson; and, in the hero
  data file `site/hero.yaml`, the one hero illustration with its
  alternative text (since Issue #482, 2026-11-11, one illustration, and
  since Issue #487 the owner's double pendulum; from F158 until Issue #482
  a set of four hero images with their alternative text and the default).

They hold prose (inline Markdown) and references to a sequence, a slot,
or a glossary term; every reference resolves or the build fails; a
reference to a planned slot renders as text, never as a link, and is never
counted. No file holds a lesson list, title, count, prerequisite, outcome,
capstone identity, or publication state: those come from the curriculum
file and the front matter, so no second lesson catalogue exists.

**The introduction pages** (F156; the batches F159, F161, F162, F163).
The flat address `/courses/<sequence-id>/` (the change request's
recommendation; sequence identifiers are unique across the courses and
paths of the curriculum file, which the reader checks), one page per
sequence that has an introduction file, from a thin page source that
calls `pbc.authoring.introductions`, as Home calls `pbc.authoring.home`; a
test keeps page sources and introduction files one to one. The page
carries the sequence's title and its atlas illustration (registered
interface artwork, with its alternative text), the editorial sections,
the prerequisites from outside the sequence derived from the front matter
of its lessons and shown as links, and the lesson list with its counts and
capstone as the atlas derives them. The atlas panel of the sequence and
the header of each of its lessons link to it (the lesson template is a
shared input). The page is complete without scripts, readable at 320 CSS
px, indexed by `site/search-index.py`, and within the payload budget; it
has no script and no state. No existing address, anchor, or bookmark
changes, and a sequence without an introduction has no page and no link.

**The learning journey** (F157). The Course Atlas offers, before its cards,
the journey from the journey file behind a disclosure that is closed at
load, with its summary line always visible; About states the mission and the
educational philosophy, describes Part A and Part B from the same file,
keeps the canonical attribution of I23, and links to "How we verify the
science" instead of repeating it. The cards, panels, anchors, address
module, and learner state of F133 do not change. *Note of 2026-11-13:*
this paragraph records F157 as delivered. Since Issue #483 (ADR 021
decision 3 as amended on 2026-11-11) the atlas no longer shows the
journey: it opens with the owner's two paragraphs and three derived
figures, and its sequences are rows that expand inline (items 2 and 3 of
"The Course Atlas"); the journey file stays the source of About alone,
and of the longer Part A and Part B text Home does not repeat. The
anchors, the address module, and the learner state of F133 still hold.

**Home** (F158; amends what F134 delivered, ADR 021 decision 4 as
amended). Since round 2 of F158 (the owner's decisions of 2026-11-10) the
hero text is one fixed headline and one fixed subtext from the hero data
file (`site/hero.yaml`: `headline`, `subtext`, the `images`, and the
eight pairs of F134 under `variants` as an unused editorial reference,
validated as plain text), written into the HTML by the build and never
touched by a script, so the page shows the same text with and without
scripts and after a reload; the `hero` parameter, the embedded pairs, the
hidden copies, and the reserved height are gone (with them the empty
space a shorter pair left between the subtext and the actions on a
phone). The
hero image was, from F158 to Issue #482, one of four derived WebP files at
hero size under `site/assets/hero/` (the double pendulum as the default
in the HTML inside `<noscript>`, the vortex street, the hot and cold gas,
the exoplanet transit), one picked per visit by the hero script before
the image was requested, or the one its parameter `hero-image` forced.
Since the owner's decision of 2026-11-11 (Issue #482) it is one
illustration, the vortex street of fluids: three WebP files under
`site/assets/hero/` (1200, 1800, and 2400 px wide, 2:1), made by
`tools/illustrations/derive_assets.py --hero` outside the build from the
same registered master as the atlas panel of fluids, as the master's
middle band mirrored (the flow from right to left, the cylinder toward
the right) and faded toward the left and at every edge in the file's
alpha channel, so that the copy stands over the faint end of the trail
and no boundary shows on the paper; each file has its register entry with
the master's origin and hash as the atlas entry records them, and the
unit tests check the matte and the mirror on the committed bytes. Since
the owner's request of 2026-11-12 (Issue #487) the one illustration is the
owner's double pendulum (a double pendulum at the left, a dotted trace
with a dashed curve through the middle, a ball in a glowing well at the
right), from the owner's master registered by its author, date, and hash
with no statement of how it was made: three WebP files (1200, 1480, and
1774 px wide, 2:1, the master's frame) made by the same tool outside the
build, the illustration's ground keyed to the paper, the part under the
copy of a wide screen lifted pixel by pixel toward the paper by what the
text's contrast needs (the pendulum stays a pale drawing), every edge
faded in the alpha channel; the unit tests check the floor under the
copy, the plateau, the edges, and the composition on the committed bytes,
and the image is an illustration, not a result (its alternative text
claims no measurement). The
image is in the HTML as one `<img>` with its `srcset` and `sizes`, its
intrinsic size, and the priority hint; there is no hero script, no
`<noscript>`, and no parameter, the page with and without scripts is the
same, the browser requests the one file sized for its viewport, and the
figure reserves the 2:1 box before the bytes arrive (the browser tests
show the same layout with the files blocked and loaded); no storage, no
other request, no animation, no measurement. The copy
follows the order identity, educational philosophy (building models,
predicting, measuring, interpreting), curriculum, integrity, with no
sentence limit. Since Issue #481 (the owner's copy of 2026-11-11) the text
is the owner's, fixed in the copy file: "What is Physics by Construction?"
(its introduction does not repeat the canonical attribution of I23, which
About and the footer carry, and keeps the one link to About), "Build.
Experiment. Understand.", "From computational physics to artificial
intelligence" with Part A, Part B, and the transition "First understand
the physics. Then challenge the AI." from the copy file (the journey
file's longer Part A and Part B text stays on About; on the atlas until
Issue #483), and
"How we verify what we teach". After Part A the page names the eight
course subjects from the curriculum as plain text, a course without a
published lesson marked as planned; Home shows no example lesson (lesson
discovery belongs to the atlas). The word "discover" has no rule on Home,
which is not part of the curriculum (owner's decision, Issue #481); the
journey file and the introductions keep the strict rule. The first step is two actions with the
destinations of the header: the Course Atlas (primary) and the first
lesson of Part A (secondary); the header keeps its four items. The layout
is content-first: on desktop the identity message and both actions are
visible without scrolling; on a phone the identity message and the
primary action are, the secondary action may fall just below the fold on
small screens, and the image is never weakened (shrunk, cropped, hidden)
to satisfy a pixel rule: it is in view at 1280 by 800 (whole) and 768 by
1024, at 390 by 844 a substantial, recognisable part of it is above the
fold (at least 40 % of its height; whole on the render), and on the
smallest phones (360 by 640, 320 by 568) it follows the actions below the
fold, whole and at the size it has at 390 wide scaled by the width (the
owner's decisions of 2026-11-10, Issue #462). Since Issue #482 the hero is
one composition from 992 CSS px: the image is the ground of the hero's
grid, since Issue #487 from the left edge of the content column to the
right edge of the viewport (the column plus its gutter, by a container
unit of Quarto's page grid and never `100vw`, which a classic scrollbar
widens; before that 78 % of the column at its right edge), and the copy
and the actions stand in the left 46 % of the column above it, over the
lifted left 47 % of the image at most, where the file keeps every pixel
above the floor the text's contrast needs (before #487 the left third,
where the matte kept the ink at a quarter); below 992 px the copy, the
actions, and then the image at the full width of the column. The browser tests measure, with the text made
transparent, the darkest pixel behind the headline, the subtext, and each
action at the five sizes and at 200 % text and require the WCAG contrast
of the text's colour against it, and sample the four edges of the image's
box for the paper; the message and the primary
action are in view at 390 by 844, 360 by 640, and 320 by 568, on the two
smallest with at least 24 px above the fold, by the compact header and
the hero's natural flow (1.5rem between the subtext and the actions, 2rem
between the actions and the image on a phone; a smaller headline and
subtext with tighter lines below 30em, the subtext at the body size below
22em; the headline never larger than 17.5 % of its column's width, so
that at 200 % text on a narrow column it is smaller by size and no word of
it breaks inside, the owner's correction of round 2); validated at 1280 by
800, 768 by 1024, 390 by 844, 360 by 640, and 320 CSS px wide and at 200 %
text scaling, and approved by the owner on the rendered page.

**Phases and the book.** Phase 1 sets the standard: F114 in place, F115,
F116 with its two rubric additions (conceptual synthesis; the provenance
of an AI lesson stated at once), and the two pilot introductions of F156
(Classical mechanics and the law-discovery path as F136 leaves it),
approved by the owner. Phase 2 runs during development: new lessons follow
the standard, and the batch features F159, F161, F162, and F163 add the
other introductions when their sequences are content-stable, with
targeted, rubric-based improvements of existing lessons and never a
rewrite or a boilerplate transition. Phase 3 is F160, one reading of the
whole material as a book. A later feature that adds, moves, or retitles a
lesson of a sequence with an introduction re-reads its prose in the same
pull request.

**Order and verification cost.** F156 after F136 is merged, never in
flight with it; then F157; then F158, the hero last; none of the three in
flight with another writer of `pbc.authoring` or the atlas manifest. Each
changes shared inputs (`pbc.authoring`, the lesson template or the shared
CSS) and is verified by the full run its targeted run reports. A batch
feature changes the headers of its sequences' lessons, so it runs at
least `--base`. The introduction pages execute no lesson and add little
to the build; they are not lessons and do not count toward the capacity
gate (127 lessons since the owner's decision of 2026-11-15, Issue #543;
110 before).

### Teaching by construction: the teaching skill, the code a lesson shows, figure provenance, and the reading experience (teaching by construction, ADR 023, F164 to F178)

From `docs/changes/teaching-by-construction.md` (human-supplied,
2026-11-13, revised draft v3, with its Appendix A of owner additions and
its Appendix B, the cross-curriculum teaching and figure audit) and
requirements decision 44. The change improves how the site teaches and
presents physics; it replaces no curriculum, scientific claim,
verification guarantee, or site technology, and it adds no mandatory
agent, model invocation, review round, frontend framework, backend,
external CDN, or runtime AI service. Lessons are named by slot label and
path (decision 44, "Lesson names"): the change request's "MAT05" is MAT6
(`materials/05-stress-strain-measurements`), "AST09" is AST8
(`astrophysics/09-exoplanet-light-curves`), "Waves 09" is W7
(`waves/09-lycopodium-diffraction-lab`), "FL05" is FL2
(`fluids/05-navier-stokes-fundamentals`), "Agents 01" is SA5
(`agents-llm/01-an-agent-runs-an-experiment`), and "AG16" is AI6
(`agents-llm/16-multimodal-physics-reasoning`); the full mapping is the
change request's Appendix A4. The audit of Appendix B (104 lesson sources
and 255 figure declarations on 2026-11-13, before MAT5, AST9, and FL7
merged) is a dated snapshot in the committed change request and is not
recounted.

**The teaching skill** (T1, F164; ADR 023 decisions 1 and 2).
.agents/skills/pbc-physics-teaching/SKILL.md with its provenance record
and its entry in the README of `.agents/skills/`, project-owned and pinned like
the scientific-visualization skill, validated by the skills
configuration check (I32). It owns the pedagogical reasoning layer and
points to the voice guide, the authoring guide, and the
scientific-visualization skill for theirs. Its content: the target
learner and the prerequisites assumed; the central physical question and
the counterintuitive point; one or two deliberate prediction,
experiment, or interpretation moments; the distinction between a
prediction, a derived property, a simulation output, a measurement, and
an inference about reality; essential versus optional derivations (an
optional one moves to a labelled, linkable depth section, never deleted);
the archetype of the lesson and its learner journey (model or
simulation; measured-data investigation, with the lineage recorded,
calibrated, processed, modelled, compared, residuals and uncertainty,
conclusion; engineering design or capstone, with the brief and success
criteria before the method; AI agent or evaluation, with the evidence
kind stated at once; agent-based model; formal proof, with assumptions,
theorem, proof, and numeric example kept apart); and, for every displayed
code block, why a learner reads it at that point, with the four display
choices below. It distils the teaching practice of named sources
(Feynman, Chabay and Sherwood, Taylor, OpenStax, McDermott and Shaffer,
MIT OpenCourseWare and PhET) with chapter-level references and original
examples, copies no diagram or long extract, and holds PBC before-and-
after examples, one of them a case where no restructuring is right. The
plan of a feature that writes or revises a lesson's teaching selects it
or records why not (ADR 023 decision 2); the selection rule is written
into `AGENTS.md` and `docs/process.md` by F164.

**The code a lesson shows** (U1e to U1i, F175 and F176; ADR 023
decisions 3 to 7). Every displayed code block has a stated teaching
purpose (a new physical relationship, a numerical update, scientific
processing or validation, an engineering trade-off, agent control, a
formal proof), recorded in the plan or the review, not on the page.
Four display choices, none a global default:

| Choice | What the page shows | Where it applies by default |
|---|---|---|
| Exact full source | The whole object by reference, as today | Short or central code whose control flow matters (a stepper, a solver stage, a fit, an allowlist, a proof) |
| Exact selection | One range, a named region, or several ranges of one object joined by a visible omission marker, with source line numbers; optionally without the docstring, marked; labelled as a selection, never offered as a runnable whole | The relevant body of a long function; the scientific transformation inside a plotting function (a residual, smoothing, calibration, or offset) |
| Generated signature or executed teaching code | A signature generated from the source at build time; or simplified code the build executes as shown, labelled, with what it leaves out, what was checked, and a Source link | Only where it demonstrably clarifies and, for teaching code, where a check exists; built only for the pilot lessons |
| Source link only | The figure or result, its interpretation, and a compact "Source" or "Figure source" link to the commit-pinned object | Pure plot formatting, decoration, orchestration, and file handling that the lesson does not teach |

The excerpt helper `pbc.authoring.excerpt` carries the selections
(`lines=` with one or several ranges, `region=`), the docstring omission
(`docstring=False`), the generated signature (`signature=True`), the
labels, and a compact Source link (F175); `source_link(obj, figure=True)`
is the Source-link-only form. Since #536 the display of a selection is
compact and one frame (`.excerpt-frame`): at its top, for a selection of
a function, its header on one line (generated at build time, labelled
"Shortened function" and without a line number, unless the selection
shows the header as written and the source writes it on one line); then the parts and, for every gap, at the
start and end too, a `(...)` line whose range is in `data-omitted` and in
visually hidden text, together in one scroll area that the keyboard
reaches; the label of a selection visually hidden; and under the frame
the link "Full function on GitHub" (or class). The full path, line range, and commit stay
in the link's address, `title`, and data attributes (`data-path`,
`data-lines`, `data-commit`) and in the excerpt marker, not as a sentence
after every block; the link opens the whole object at the built commit.
The source module itself never changes to shorten a lesson: docstrings,
type annotations, defaults, and guards stay, and `excerpt(...,
interface=True)` keeps reading them. Annotated excerpts and the parts of
a selection get the same build-time, deterministic syntax highlighting as
plain ones: they are Pandoc code blocks converted by the same `quarto
pandoc` run of the context step (no Pygments, no new dependency), after
which `number_lines` gives each line its source line number and each
noted line its mark as data attributes; line numbers and "note n" are
generated content of the style sheet, so they are outside the copied
text, and no runtime script is loaded. A part of a selection and a
generated signature carry no copy button. Simplified teaching code
(decision 5) is not built: no pilot has needed it. The built-site excerpt
check reads each form as ADR 023 decision 7 says, and the lesson source
check reports the markup of a form written by hand (`forged-excerpt`). Lean excerpts keep their syntax and hypotheses and are
never simplified; an irrelevant diagram-drawing function of a Lean
lesson may become a Source link like any other.

**Figure provenance off the chart area** (V2, F172 and F173). Before
F172 `pbc.data.plotting.label_status()` painted a status box into a measured
figure and `add_credit()` a wrapped source paragraph below its
axes, while `site/_filters/lesson.lua` renders the cell's `fig-status`
with the caption, so a measured figure stated its status twice; and
`check_figure()` and `tests/unit/test_data_plotting.py` required the
painted status and credit. The target, decided on examples by the pilot
F172 and rolled out by F173: the page shows one visible status per figure
at its caption (stating when a figure combines processed measurement and
simulated or fitted models) and, for a figure that declares a dataset
(`fig-dataset`, `fig-model-of`, or a dataset-backed `fig-artifact`), a
short data credit under it, with the full citation, processing, and licence in a native `<details>` or the
dataset dossier, all rendered from the dataset card and the cell's
declarations, never a second hand-written credit string; the chart area
holds marks, axes, uncertainty, annotation, and the legend the marks
need. The saved or shared PNG carries its status, figure identity,
dataset, and required attribution portably: deterministic metadata
written by the one encoder `pbc.experiment.encode()` from the same
declarations (the page and the experiment output stay the same bytes,
ADR 016), only for a figure that declares it: in the pilot F172 the
three sample figures, and since F173 every figure that names a dataset
and every reference figure, except AI6's model-input picture, while every
other figure's PNG stays byte-identical, plus a short visible credit where a dataset card's terms
require visible attribution or the owner chooses one. The record is the
exception to ADR 016 decision 2's "no metadata" that the addendum to
that decision (Issue #524, 2026-11-14) allows: fixed and deterministic,
with no timestamps and no machine-dependent fields, for declared figures
only, every other figure encoded unchanged. A validated
sidecar manifest is the pilot's alternative if embedded metadata fails
the determinism or reuse test; it is bound to the figure's digest. Rights
are evaluated per dataset card. The small visualization credit
("Visualization: Physics by Construction · Data: …") is the owner's
choice of 2026-11-14: it goes with a figure's declaration, so it is on
every declared figure (the pilot's three, and since the owner's rollout
decision of 2026-11-14 on Issue #524 every figure F173 declares) and on
no other figure. A watermark, a mark over data, a
brand on a figure the owner's decision does not cover, or wording that
claims ownership of external measurements is never allowed. `check_figure()` and its tests are
migrated to equally strong or stronger assertions (status present in the
declaration and the PNG metadata, title and legend semantics, credit
consistent with the card), never dropped. The figures of AI6 that are
model inputs, and its replay evidence, do not change without a separate
review: F172 and F173 leave AI6's input fixtures byte-identical or stop
for that review. If the metadata cannot be kept opt-in, F172 changes
every figure's bytes and is reviewed as a figure change across the whole
site.

Delivered by the pilot F172 (Issue #524) on `fig-transit-fit` (AST8),
`fig-stress-strain` (MAT6), and `fig-impedance-fit` (the RLC lab of the
electromagnetism course). The declaration is
`pbc.data.figure_provenance.FigureProvenance`, passed by the experiment as
`Experiment.figure(..., provenance=...)`, which is the opt-in; the card's
`rights.figure_credit` holds the short credit, whether it is painted on a
portable figure (`visible`: `required` by the card's terms, `chosen` by
the project for clear attribution where the terms do not ask for it, or
`not-required`), and why (the per-card rights
check: a CC BY card requires it and names the licence, and the card
permits figures and modification). `encode(draw, metadata=..., credit=...)`
writes the record as PNG text chunks in a fixed order (`Title`,
`Description`, `Source`, and the `pbc:` keys of the declaration and the
card; no date, software, author, or copyright field) and paints one line
below the figure, broken within the width of what the figure draws where
it is wider (Issue #546); called without them it is the encoder of
every other figure, byte for byte. The page's caption is completed after
the render by `site/figure-credits.py` (`pbc.authoring.figure_credits`)
from the PNG's record and the card, and the build fails when the caption's
`fig-status` or `fig-dataset` or the card disagrees with the record; the
lesson filter is unchanged. The checks: `check_figure(...,
declared=status)` (no painted status or credit, every other convention),
`check_roles` (each legend entry has a declared role, a model is never
solid, a measurement beside a model never dashed), `check_png` (the record
equals the declaration and the card, no ownership wording), the lesson
source check (the cell names the declared status, dataset, and artifact),
and the built-site check `check_figure_credits`. ADR 016 decision 2 names
"no metadata" for the deterministic output of ADR 002; its addendum of
2026-11-14 (Issue #524) allows this record as the one exception: fixed,
deterministic, without timestamps or machine-dependent fields, written by
the one encoder for the declared figures only, every other figure
encoded unchanged. The evidence and the branding examples are summarised in the
feature's plan (images are not committed outside `site/assets/`). The
owner chose the visualization credit on the Issue on 2026-11-14, "with
subtle branding" (`VISUALIZATION_CREDIT`): the painted line is
"Visualization: Physics by Construction", outside the plot area, so that a
downloaded or shared image still shows where the visualization comes from.
It is not a per-figure setting: `VISUALIZATION_CREDIT` is a constant that
applies to every declared figure, which in the pilot are its three
figures, and an undeclared figure shows no line; any further rollout goes
through F173, and there is no settings mechanism. The line names the
data source too, as "Visualization: Physics by Construction · Data: …":
for MAT6 and the RLC lab because their cards' terms require it
(`visible: required`), and for the public-domain TESS figure of AST8
because the owner chose it in the design review of 2026-11-14 for clear
scientific attribution when a screenshot or a re-export loses the
metadata (`visible: chosen`, "Data: NASA TESS / MAST"). It keeps the type size and
grey of the figure credits, with no box or logo, never covers data, and
names the project only as the visualization; the record's
`pbc:visible-credit`, the caption's full provenance ("On the image"), and
`check_figure_credits` agree with it.

Rolled out by F173 (Issue #531) after the owner's decision of 2026-11-14
on Issue #524 ("Ja, naar alle figuren uitrollen"). Every figure cell that
names a dataset (`fig-dataset` or `fig-model-of`) of a lesson with an
experiment declares its provenance, and the lesson source check fails a
cell whose experiment declares none. The declaration also covers a
simulated figure of a dataset: of its modelled artifact
(`fig-artifact: modelled-reference`, FL10's tsunami map) or a model of it
(`model_of=True` for `fig-model-of`, W9's halo model), whose record names
the card as `pbc:model-of` and an empty `pbc:dataset`; the records of
figures of the data itself keep the pilot's keys. A figure may combine a
further stage of its data (`combines=("processed",)`, "with processed
data": M11's noise spectrum beside the calibrated strain). `check_roles`
reads a panel without a legend (an image, a single series) by the roles
of its drawn artists, holds its style rules within a panel ("a model is
never solid" beside a measurement, "a measurement is never dashed"
beside a model), and accepts the role `REFERENCE` for a fixed or
published value drawn for comparison (a bound, a limit, a certified
value, the line of a rule) in any style. A figure that draws data of
further cards names them (`also=`, FL8 and FL9's Strouhal figure): their
short credits are painted on a second line under the first, and the
record (`pbc:also`, `pbc:also-credit`, `pbc:also-licence`,
`pbc:also-attribution`) and the caption carry each with its full
attribution. A provider's own copyright notice in its card's attribution
(trackpy's CC BY 3.0 sample) is not ownership wording; a copyright mark
anywhere else in the record still is. Every card with a go holds
`rights.figure_credit` (`validate_card` requires it): `required` for the
CC BY cards, trackpy's CC BY 3.0 sample, NIST's fair-use acknowledgement,
SPARC's permission, and the Apache-2.0 pendulum dataset; `chosen` for the
public-domain SDSS spectrum and the NOAA and USGS tsunami inputs, the
owner's reason for TESS. The reference figure of each card
(`make_figure` of its reference module) paints nothing: the module
declares `REFERENCE` with the status of the card's `reference_figure`
(`check_reference_modules` requires it), and
`pbc.data.reference.reference_png` writes it through the encoder with
the record. The simulated figures that painted a status without a
dataset (M12) paint none; their caption states it. AI6's picture D is the
one figure of a dataset that declares nothing: it is a model input, so
`pbc.agents.multimodal_lab.draw_strain` paints the status and credit the
recorded runs saw on the strain lesson's now undeclared drawing, byte for
byte, until its own review; the lesson checks list it as
`UNDECLARED_MODEL_INPUTS`. `label_status` and `add_credit` remain for
that picture only.

**Figure language** (V1, F170 and F171). An audit of six figure classes
(trajectory, multi-series numerical comparison, phase space, convergence
on log–log axes, heatmap or field, measured versus model with residuals)
at desktop and phone widths, then a bounded style pilot that extends
`FIGURE_SETTINGS` in `pbc.experiment` and the tokens of
`pbc.authoring.design` (or one helper module beside them) rather than
adding a palette: typography reconciled with the site's fonts available
to the pinned runner, axis and label hierarchy, light grids where
useful, line widths, sequential and diverging colormaps chosen by data
semantics, direct labels where they help. The two palettes stay, under
one documented usage rule: `FIGURE_COLOURS` for lesson figures and the
Okabe–Ito `pbc.data.plotting.COLOURS` for measured data, neither
recoloured for branding. A global change of the shared settings changes
every figure: it is the owner's decision after the pilot (F171) and a
full run with the artifact and reproduction comparisons; the pilot itself
changes only its sample figures.

**The reading experience** (U1a to U1d, F174). The lesson header keeps
visible the title, the position in its course, difficulty and method, a
short learner-oriented purpose, and the key outcomes; the full
connections, prerequisites, glossary links, and related lessons move into
a native closed `<details>` on the same page, previous and next stay easy
to find (and at the end of the lesson). The reproduction section keeps its
heading, anchor (ADR 016), commit-pinned commands, files, and tests; it
opens with one reader-oriented sentence, and the complete steps and files
sit in a native closed disclosure, with no command shown twice. All of it
is semantic HTML that works without scripts (I4) and is generated by the
existing helpers: the header and the excerpt's location line are context
regions (`pbc.authoring.context`, ADR 014 decision 9) that the post-render
step `site/context.py` fills, and the last section comes from
`pbc.authoring.reproduce`; so one change reaches every lesson: a shared
input and a full run. The previous and next lesson at the end are a
labelled `<nav>` that the same post-render step inserts before the end of
`main` on every lesson page that has a last section, after anything a
lesson writes after that section's cell. Figure
status presentation is V2's; F174 may change only the surrounding CSS.

**Teaching pilots and calibration** (T2, T3, F165 to F169). M1, M3, and
M5 are redesigned in sequence, not only wording, one feature and pull
request per lesson, each with a before-and-after reading map, the
independent scientific and editorial review, and the owner's decision on
the rendered pages at desktop and phone widths; M2 and M4 are comparison
cases, and the whole M1 to M5 sequence is reviewed after the three. The
canonical addresses, slots, outcomes, scientific content, section
identifiers (or compatible anchors where a section moves), and the
reproduction contract stay. Then a source-only diagnostic of the skill on
four archetypes (a measured-data lab, AST8 or MAT6; an engineering
capstone, EM9 or T11; an AI-evidence lesson; a Lean lesson,
`lean/04-lean-exercises-on-your-machine`), and at most one further
redesign with the owner's approval of its scope. F116 integrates what the
pilots and the calibration established into the authoring guide, the
lesson template, and the review rubric. No other lesson is rewritten as a
consequence (I35's rule against boilerplate rewrites holds).

**Selective interactions** (I1, F177 and F178). At most two new lesson
interactions, chosen after the pilots and the calibration by a
misconception or prediction a static figure cannot address, on the F07
convention (a static figure and text first, a dependency-free module,
data precomputed by Python and embedded by an executed cell, native
accessible controls, no request, storage, or layout shift, reduced
motion respected). The integrator explorer of M5 is moved and explained
in F167, not rebuilt. F128 is neither started nor changed; no ECharts,
Plotly, framework, bundler, or browser physics engine.

**Order and verification cost.** F164 first (it gates the lesson pilots).
F174 and F175 change shared inputs (`pbc.authoring`, the lesson
template or filters, the shared CSS) and are full runs; they are never in
flight with each other or with another writer of `pbc.authoring` or the
shared CSS (F127 included). F165 and F167 follow F175, so that M1 and M5
are revised once with the new excerpt forms; F166 needs only F164. F170
and F172 are pilots that change the bytes of their sample figures only:
a pilot that touches only its sample lessons runs their targeted runs (or
`--base` when their headers change), but a pilot that changes
`pbc.experiment` (`FIGURE_SETTINGS`, `encode()`) or `pbc.data.plotting`
changes a module every lesson imports, so its targeted run selects every
lesson and it is a full run (ADR 014 decision 4); F171 and F173
change shared figure code and are full runs. The pilot lessons'
features are lesson changes (`--base` when their headers change,
otherwise the targeted run). None adds a lesson, so none counts toward the
capacity gate.

## Invariants and boundaries

Agents and reviewers must preserve these. Each names how it is enforced; an
invariant whose check does not exist yet is created by the roadmap feature
shown.

| # | Invariant | Enforced by |
|---|---|---|
| I1 | The published site is static files only. No server-side code, no runtime secrets, no backend. | Hosting choice; review. |
| I2 | The site never calls an LLM, never holds API keys, and CI holds no LLM credentials. | No secrets referenced in workflows (F01, ADR 006); replay client in builds (F09). |
| I3 | No analytics, tracking, cookies, or third-party runtime resources. All scripts, styles, fonts, and images are served from the site's own origin. Outbound links are the only contact with other sites. | Built-site check (F01). |
| I4 | All text, code, equations, diagrams, proof explanations, and static figures are readable with JavaScript disabled. Interactives enhance a static fallback. | Built-site check with scripting disabled (F01, F07). |
| I5 | Code, outputs, figures, proofs, data, and claims on the site come only through the verified display forms. Unverified material is visibly marked. | Lesson source check (F02, F28); ADR 002, 007, 009, 010, 023. |
| I6 | Generated artifacts are never committed. Figures, outputs, and rendered pages are regenerated by every build. The only committed inputs a build cannot regenerate are the replay fixture of an agent lesson, the replay traces of a Part B product and its starter at the product's one declared fixture location `products/<product>/fixtures/` under the same replay-fixture conditions (ADR 022 decision 8 amending ADR 002 condition 2), the registered results of a product's scientific experiment registered beforehand at `products/<product>/results/registered/`, positive and negative alike, committed as computed with a manifest of the registration digest, the code identity, the provenance, and the SHA-256 of every file, the registered results of the later parts of a registered experiment at `products/<product>/results/registered-2a/` and `products/<product>/results/registered-2b/`, each with its own manifest of the same form (ADR 022 decision 8 as amended on 2026-12-06, Issue #642), and the registered results of a registered follow-up at `products/<product>/results/followup-<issue>/` with their own manifest (the follow-up's registration digest, the provenance, the parts with their code identity, and the SHA-256 of every file; a file archived with a DOI instead of committed is named there with its SHA-256 and size), all within 8 MiB in total, summed over every product and every one of those locations, and 2 MiB per file (ADR 022 decision 8 as amended on 2026-11-30, Issue #642, on 2026-12-03, Issue #662, and on 2026-12-06, Issue #642; not datasets, so outside ADR 007's budget), the dataset samples under `data/samples/`, including the reference artifacts of optional tools declared as `modelled-reference` (final curriculum), and the interface artwork under `site/assets/` that the provenance register names: authored SVGs with an author and a licence (scientific atelier), and, since the site navigation, derived WebP or PNG files with their origin, licence or terms (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), and master hash (ADR 021), each at its declared location, free of credentials and restricted material, and checked on every build (recorded tool results against recomputed ones; sample checksums against their cards; registered results against their manifest's checksums and limits, and the subset the registration names recomputed; every registered file present and every tracked image under `site/assets/` registered). A product's `results/` outside `registered/`, `registered-2a/`, `registered-2b/`, and its follow-up locations (their subdirectories included), and `results/` anywhere else, stay the reader's output. No other raster, no unregistered image, and no image outside `site/assets/` is committed anywhere. An execution cache restored from a verified artifact of `main` is a build input of a pull request run, never a committed file (ADR 014). | Lesson source check and `.gitignore` (F02); replay (F09); dataset checks (F50); the committed-artifact check narrowed to the registered-SVG exemption, with the asset-source rule (F123), widened to registered rasters under `site/assets/` (F133) and to a product's registered results with their manifest (F148, Issue #642), a registered follow-up's (Issue #662), and the later parts' (Issue #642, 2026-12-06); the pin of `execute.freeze: false` and `execute.cache: false` in `site/_quarto.yml` (`tests/unit/test_execution_settings.py`, Issue #464); ADR 002, 004, 007, 014, 018, 021, 022. |
| I7 | A lesson whose code fails, whose proof does not compile, whose sample does not parse, or whose page does not build cannot be merged. | Required status check on `main` (F01, F58). |
| I8 | CI and local verification run the same product checks through `./scripts/verify.sh`. CI also runs the workflow self-tests on every run; a local run includes them when a workflow file changed. A local run is one of three tiers (ADR 017 decision 7, F119): the full run runs every product check; the targeted run and the run with a base run the checks of their tier against the selection and are recorded with their tier, and CI runs every check on every pull request and push. Parallel CI jobs run groups of the same `verify.conf` checks behind one aggregate required check; every group runs in exactly one job, or, for the group that executes the lessons, in one lesson-shard matrix whose lesson shards the script derives (ADR 014 decision 11, paused with F113 since 2026-10-15: one job today). | Workflow calls only that script, and a test compares the declared groups with the groups the jobs run (F01, F58); ADR 003, ADR 005, ADR 012. |
| I9 | The deployed site is the artifact the CI run built for that `main` commit, and the one its jobs checked. The deploy job does not build, and runs only after the required check passed. | Workflow structure (F01); the comparison of the downloaded site with its recorded checksums (F58); ADR 003, ADR 012. |
| I10 | Toolchains are pinned: Python version and `uv.lock`; Lean toolchain and Mathlib revision; Quarto version; the browser build through the Playwright version in `uv.lock`; GitHub Actions by commit SHA; any JavaScript dependency by version and checksum. | Lock files; frozen installs in verification (F01). |
| I11 | Builds are deterministic: the same commit produces byte-identical output. | Determinism check (F01). |
| I12 | Lean proofs contain no `sorry`, `admit`, or project-declared `axiom`. Physical assumptions are theorem hypotheses or structure fields, so the page shows them. The one exception is the exercise stubs of `lean/Exercises/`, outside the checked library, each paired with a solution in the library and shown as "not verified". | Lean build check and exercise pairing check (F01, F08, F21); ADR 011. |
| I13 | Lean proofs are about physics models. Nothing on the site claims the Python code is formally verified or that a proof establishes the physical accuracy of a measurement. | Review; authoring guide (F08, F56). |
| I14 | Agents in the harness can call only allowlisted functions with validated arguments. No shell, file, or network capability. Credentials come only from environment variables and are never printed or logged. | Harness design and tests (F09); ADR 004. |
| I15 | Pull requests from forks get a read-only token and no secrets. Workflows use `pull_request`, never `pull_request_target`, and never trigger on Issues. | Workflow review and test (F01, F12). |
| I16 | Learner state stays in browser local storage and is never transmitted. | Built-site check for network requests and cookies, and a scan of the learner-state script (F13). |
| I17 | Site URLs are relative or derived from one configured base URL. The repository address and the Pages address stay unchanged; a transfer or a custom domain is a separate decision. | Internal link check on a sub-path build (F01); requirements decision 20. |
| I18 | Every lesson states its assumptions, has complete metadata, belongs to exactly one primary course, and has the required sections of its format. | Lesson source check (F02, F28, F37). |
| I19 | English only. Code under MIT, lesson text and figures under CC BY 4.0, third-party material attributed. The copyright line "Ahmet Taspinar and the Physics by Construction contributors" and the licence holders change only by a recorded decision after a licence review with contributor consent. | Licence files (F01); review; requirements decision 20. |
| I20 | The build, every check, and every lesson work with no access to data portals, external web pages, or model APIs. Fetching the pinned toolchains, packages, and the Mathlib cache is an install-time dependency ("Toolchains and pinning"; ADR 003 decision 4), not an access a build or check makes. CI never fetches a dataset; committed samples are the only data a build reads. | Dataset checks and a verification run with data portals and external web hosts blocked, or with all egress blocked after the caches are warm (F50); ADR 003, ADR 007. |
| I21 | Every figure states its source status; every scientific claim is typed and scoped; measurements stay distinct from modelled references, fitted curves, reconstructed signals, and agent conclusions, with filtering, interpolation, and selection disclosed. | Lesson source check for format 2 (F28); review of real-data lessons (F51 onward). |
| I22 | A curated external reference is an optional depth path at the relevant concept, never a substitute for a core explanation, and comes from the reference register with its selection evidence. The structural links helpers generate are not references and are outside the register: the repository file at the built commit behind an excerpt, the Lean web editor link of a proof, the original data record a dataset card names (ADR 007), licence texts, and the attribution link (F57). The F28 check rejects a URL typed in lesson source, not a helper-generated link. Builds and reading never depend on an external page; link validity is a maintenance check, not a merge gate. | Register check on URLs typed in lesson source (F28); `scripts/check-links.sh` outside `verify.conf` (F39); ADR 009. |
| I23 | One canonical project description and attribution, discreet, truthful, and consistent across home (its footer and the one link to About; since Issue #481 its introduction is the owner's shorter copy without the sentence), footer, About, README, instructor packs, and citation metadata; no marketing surface, lead form, mailing list, analytics, or endorsement claim. | Built-site check that the canonical text appears where required and nowhere else (F57); review. |
| I24 | Coding agents and Lean generation run only on the learner's machine under a sandbox profile with an allowlist, a budget, and human review. The site and CI verify the produced code, tests, and proofs and never run an agent. | Authoring rule and workflow test (F45; since the change cycle `part-b-scientific-products-and-research` F141, which carries the coding-agent workflow of the dropped F45, covering the Agentic Coding Template of the products' guided route); the boundary test F122 creates for the agent skills (I32), which F141 extends to coding agents (`tests/unit/test_coding_agent_boundary.py`; the workflow is `docs/coding-agent-workflow.md`); ADR 010, ADR 022. F22 (Issue #609) adds the profile for Lean and the review rubric for a formal statement (section 11 of the workflow document); its lesson's search is a harness replay and its proof a module of the library, and `tests/unit/test_agent_proposed_proof_experiment.py` checks that the page states the profile and what a compiled proof does not establish. |
| I25 | Every page stays within the payload budget below; heavy interactive data loads only on demand from the site's own origin. | Built-site check (F44, F43). |
| I26 | A run on `main` executes and checks every lesson. A pull request run executes and checks every lesson whose inputs changed and every page whose bytes differ from the verified base; when the inputs of a lesson cannot be followed, when a shared input changed, or when the checks differ from those that produced the base, every lesson is executed; a page's navigation and the commit it names are never taken from the base; a comparison of bytes is made only against a result the run computed on the machine of the comparison; the selection is made by `./scripts/verify.sh` from content digests, never by a path filter in the workflow; no check is dropped; and every job of a full run fits the job timeout at 127 lessons (the complete planned curriculum; 110 before the owner's decision of 2026-11-15, Issue #543). The first sentence stands until the owner accepts ADR 017 (four workstreams, requirements decision 35, unresolved question 9), which the decision of 2026-11-15 does not approve; the last clause is not established: at 109 lessons the one `build` job fits the timeout of 150 minutes (measured, 52 to 93 minutes), and the bound at 127 lessons rests on the owner's interim timeout (question 10, answered on 2026-11-15 by 150 minutes) and a projection of about 108 minutes; F113 stays a possible next step. | The verification script and its tests; the workflow passes a base only on pull requests (F61); the lesson shards and the assembly (F113, paused); ADR 014; ADR 017 (proposed); F118, F120, F121. |
| I27 | The hidden truth of a discovery environment (the law, the parameters, the invariant, the held-out worlds) is never reachable by the agent's tools, the prompt, or the displayed data; a benchmark score shown on the site is recomputed by the build from a frozen trace, with its non-agent baselines (final curriculum). Since the Part B products (ADR 022), the same holds for a product's hidden systems, withheld tests, and evaluator answers: a hidden or final evaluation states its actual isolation assumptions, a test the agent can read is not called private, the evaluator recomputes scores and resource use from the records, and a candidate's own log or reported cost is never the evaluation. | Allowlist tests of `pbc.discovery` and replay (F65); the evidence contract's tests, including a candidate that fabricates a high score and fails (F137), and the product tests (F145, F148, F151, F155); ADR 004, ADR 022. |
| I28 | The reference curriculum has one declared source, lessons fill its slots by front matter, no slot is filled twice, and a planned slot is never shown as published or counted; the site's course-first path and its method paths are views over the canonical lesson pages (final curriculum). Since ADR 022, the reference curriculum's counts are those of its core slots (116: 81, 34, 1); an extension slot of a method path is shown as optional depth after the path's core slots and counted apart; no old slot label changes meaning, and a retired label is never reused (Part B products). | Lesson source check and path page test (F62, F64); the curriculum test of core and extension counts (F136); ADR 013, ADR 022. |
| I29 | An applied capstone is labelled with its credibility boundary (teaching prototype, array-factor model, teaching-scale propagation model), compares with a stated reference, shows refinement and failure modes, and says which aspects are physically validated; its required path runs on the pinned stack, and any heavy tool is optional and its output a declared `modelled-reference` input (final curriculum). | Lesson source check for the required claim and figure labels; review (F76, F80, F87, F88); ADR 007. |
| I30 | Every visual on the site belongs to one of three asset classes, decided by what it claims, and is identifiable as such: interface artwork makes no scientific evidence claim, carries no formula, number, or text in its pixels, and appears only in the chrome and on non-lesson pages (Home, the atlas, course, module, and capstone openings, About, the informational pages); a conceptual illustration in a lesson is labelled `conceptual` and is never presented as a result; a scientific result keeps the verified display forms and the F63 preview contract on every page. An animation has a static alternative, accessible controls, and respects reduced motion, and is mandatory nowhere. A conceptual illustration and a scientific result have their generating source in the repository; interface artwork has its source or its provenance entry (origin, licence or terms (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), master hash); no stock, copied, or externally hosted image exists, and the only committed rasters are the registered interface artwork under `site/assets/` (scientific atelier; site navigation, ADR 021). | Built-site checks for other-origin resources and image files (F01, F63); the figure-status check (F28); the asset-source rule and the committed-artifact check (F123, F133); review; ADR 018, ADR 021. |
| I31 | The course atlas has one source of truth: course, path, and slot structure from the curriculum file; publication, titles, prerequisites, and addresses from the front matter; and from the map manifest only concept identifiers, display placement (optional since ADR 021: it may be removed with its check when nothing reads it), concept-to-slot associations, curated conceptual connections with their rationale, and, since the site navigation, each sequence's one-line description and illustration (capstone membership is a concept-to-slot association whose slot is a capstone slot; the manifest holds no lesson reference). Every reference in the manifest resolves, concept membership is never inferred from a title, the three relationship types stay explicit as data and are never invented for a planned lesson, a planned concept or slot is never a lesson link and never counted, every published lesson is reachable from the atlas without scripts, the atlas's controls store nothing, and the path address and every earlier anchor stay valid (scientific atelier; site navigation, ADR 021). | The manifest check and the atlas page tests (F125, F126, replaced in part by F133); the F64 tests; the scan of I16 extended to the atlas modules; ADR 018, ADR 021, ADR 013. |
| I32 | An agent skill is development guidance read from `.agents/skills/` at its recorded revision: never a dependency of the site, the build, the lesson and built-site checks, the deployment, or any CI job, none of which invokes, installs, fetches, or depends on a skill; the skills configuration check is the one check that reads the directory, as data to validate; a skill is never evidence that a figure, a page, or a claim is correct; a required skill that is missing fails a feature's configuration visibly (scientific atelier). | The skills configuration check and the provenance records (F122); the boundary test F122 creates (no workflow, script, check, build step, or CI job invokes, installs, or fetches a skill; the build and every other check pass with the directory absent), which F141 (formerly F45) later extends to coding agents (I24); review; ADR 019. |
| I33 | A Part B capstone product is a learner-run local application: the site, the build, and CI never run a product live, contact an instrument or a model, or need an optional dependency; CI verifies each product's and starter's offline simulator route deterministically, from simulated inputs regenerated from their seeds, dataset samples, and replay traces committed only at the product's declared fixture location (I6, ADR 022 decision 8), and checks each starter against the current tree and at its pin; every run record names its execution mode (simulated, recorded, live), a recorded run is never presented as a new experiment, a live result never appears on the site as a lesson's result, and real hardware support is called demonstrated only after a physical pilot; the product's local interface binds to the loopback interface only and is never part of the site (Part B products). | Product and starter tests in pytest; the capstone pages' simulator route under the page budget; the boundary test of I32 and I24 extended to products and drivers (F138, F141); review; ADR 022. |
| I34 | Instrument safety does not depend on a model: permitted ranges, interlocks, timeouts, and stop behaviour are enforced by `pbc.instruments` before an operation reaches a device; an agent requests only allowlisted, validated, bounded operations; no driver, shell, or generated code reaches an instrument directly; no automatic rewiring without separately scoped switching hardware; no mains-voltage work and no unrestricted actuation (Part B products). | Contract tests with a fake driver that records every call and refuses out-of-envelope operations (F138); the same contract tests on every adapter (`pbc.instruments.conformance`, F142); the physical pilot's recorded checks and the security-focused review (F140); ADR 022. |
| I35 | The textbook layer's prose has validated sources and no catalogue of its own: an introduction file, the journey file, and the Home copy hold prose and references only; the lessons, counts, prerequisites, capstone, and published or planned state on an introduction, the atlas, About, and Home come from the curriculum file and the front matter; every reference resolves or the build fails; a planned lesson is never a link and never counted; an introduction page needs no script and holds no state; the hero holds no script and stores nothing (before Issue #482: the hero image's variant is never stored); no textbook page presents an AI result as a discovery, and no lesson address, anchor, bookmark, or learner state changes for the layer (textbook layer, requirements decision 43). | The validation of the sources and the page tests of F156 to F158; the F13, F14, and F133 tests; the Home tests that the hero has no script, that exactly one hero file (the one its `srcset` selects) is requested per load, and that the page is the same with and without scripts; review for the wording (until Issue #482: the scan of I16 extended to the hero script, which no longer exists). |
| I36 | Code displayed on a lesson page tells the truth about its source (teaching by construction): an excerpt shown as source is the pinned source, byte for byte or under one documented whitespace rule; an exact selection shows its omission markers and source line numbers and is never offered as a runnable whole; an omitted docstring is marked; a generated signature is generated by the build, never typed; simplified teaching code is executed as shown, labelled as simplified, states what it leaves out and what was checked, and links the full implementation; copying a block copies code only; the Python source is never changed to shorten a display, and Lean code is never simplified. | The excerpt tests and the lesson source check extended by F175; review of the pilots (F165 to F167, F176); ADR 023. |
| I37 | Every figure keeps one clearly visible source status on the page, and every figure that declares a dataset (`fig-dataset`, `fig-model-of`, or a dataset-backed `fig-artifact`) also keeps its dataset-specific credit there (a simulated or conceptual figure has no dataset card and needs no credit), both rendered from the cell's declarations and the dataset card, never from a second hand-written credit string; a saved PNG carries its status, figure identity, and required attribution portably and deterministically, the page's figure and the experiment's output staying the same bytes; rights are evaluated per dataset card; no wording claims ownership of external measurements and no watermark or mark covers data; the figure checks are migrated to equally strong or stronger assertions, never dropped; a figure used as a model input (AI6) changes only after its own review (teaching by construction). | `check_figure()` and `tests/unit/test_data_plotting.py` as migrated by F172 and F173; the figure-status filter; the determinism check (I11); the experiment check; the AI6 replay check; ADR 016. |

Boundaries for agents working in this repository, in addition to `AGENTS.md`:

- Do not add a runtime dependency on any external service to the site.
- Do not introduce a JavaScript build toolchain, a second site generator, or
  committed generated outputs without a new ADR. Replay fixtures (ADR 002),
  dataset samples (ADR 007), and interface artwork under `site/assets/`
  with its provenance entry (authored SVGs, ADR 018; derived WebP or PNG
  files, ADR 021, with a licence except the Home hero's files that
  `site/hero.yaml` declares, which have no licence entry in the register
  while the published hero image is under CC BY 4.0, Issue #487) are the only committed inputs a build cannot
  regenerate; no other image is committed anywhere.
- Do not weaken or skip a check in `scripts/verify.conf` to make a lesson
  pass. Fix the lesson or mark the material "not verified".
- Do not change repository settings, Pages configuration, workflow
  permissions, legal notices, or the project's attribution text without
  explicit human approval.
- Do not commit a dataset file without its card and rights check, and never
  a restricted one, whatever its size.
- Do not add a curated external link outside the reference register (the
  structural links of I22 come from helpers, never typed into a lesson), and
  do not add a register entry without having opened and read the target.
- Do not add an image, illustration, or animation outside the three asset
  classes of ADR 018 and ADR 021, a lesson visual whose source is not in
  the repository, interface artwork without its provenance entry or with
  text, a number, or a formula in its pixels, or anything that presents
  artwork or a mockup as a scientific result; do not store the atlas's
  controls or the hero's variant (its image included) in the browser.
- Do not write a lesson list, count, prerequisite, or publication state
  into an introduction, the journey, or the Home copy, and do not add a
  boilerplate transition to every lesson or rewrite a published lesson
  as part of the textbook layer (I35).
- Do not shorten a displayed lesson by editing the Python source (its
  docstrings, annotations, defaults, or guards), show code a reviewer
  checked but nothing executes as if it were verified, hide a scientific
  transformation behind a Source link because of a function's name, or
  simplify Lean code (I36, ADR 023); do not remove a figure's painted
  status or credit except through the migrated checks of V2 (I37).
- Do not use an agent skill that is not in `.agents/skills/` at its
  recorded revision, do not fetch one at run time, and do not present a
  skill's guidance as evidence; record the skill and its revision in the
  completion evidence where one was used (ADR 019).
- Do not let a Part B product, a starter, or a test contact an instrument,
  a model, or the network in the build or CI; do not give an agent or
  generated code a path to an instrument other than the validated
  operations of `pbc.instruments`; do not show a live result as a lesson's
  result or call hardware support demonstrated before the physical pilot;
  do not adopt an external framework or repository without a pinned
  version, a licence check, and a feature's recorded evidence (ADR 022).
- Do not lower the risk level of a change below the minimum its paths and
  escalation triggers imply, do not present your own assertion, comment,
  file, flag, or chat statement as the owner's approval, do not treat a
  partial run (`--only`) or a review made without verification as
  evidence, and do not record a criterion whose evidence belongs to a
  later gate as met (ADR 020).

## Runtime and deployment

### Runtime

There is no application runtime. The only executing code is:

- at build time, in CI or locally: Python lesson code, the Lean compiler, and
  Quarto;
- in the learner's browser: optional self-hosted widgets;
- on the learner's machine, by their own choice: lesson code, proofs, agents
  in the harness, coding agents, and data downloads.

### Toolchains and pinning

| Toolchain | Pin | Installed by |
|---|---|---|
| Python | `.python-version`, `pyproject.toml`, `uv.lock` | `uv` (frozen sync) |
| Python packages | NumPy, SciPy, Matplotlib, PyYAML (lesson code and authoring); pytest, Ruff (quality); Jupyter kernel (execution); Playwright with an axe-core binding (built-site checks). LLM provider SDK only as an optional extra (F09). Readers for approved data formats are ordinary locked dependencies when a library is needed; F50 added none: the spike samples are read from the plain-text strain product and by a minimal in-repository Touchstone parser (`src/pbc/data/`). F51 kept that parser (Issue #66; recorded in `docs/datasets/npl-onwafer-sparameters.md`) and added no dependency. HDF5 or MAT readers are added only by a lab with a go decision that needs them: for MAT, `scipy.io.loadmat` (already locked) for v5, and `h5py` only for a v7.3 file; XLSX, FITS, and CIF files get no reader in the build and are converted once to CSV or NumPy by a documented, checksum-pinned script outside it (ADR 007, addendum of 2026-11-08; this sentence named FITS readers until then). In the final curriculum a pure-Python discovery library (for example PySINDy) may be locked by F65 or F67 when its licence and weight are recorded; a reference solver that needs Julia, a compiler, or a system library (PySR, FEniCSx, Gmsh, GeoClaw, Dedalus, REBOUND, QuTiP) is never locked and never required. | `uv` |
| Quarto | `quarto-cli` version in `uv.lock`; the package fetches the matching Quarto release | `uv` |
| Lean 4 | `lean/lean-toolchain` | `elan` |
| Mathlib | Tagged revision in the lakefile, resolved in `lean/lake-manifest.json` | `lake`, with the Mathlib cache |
| Browser for the built-site checks | Browser build fixed by the Playwright version in `uv.lock` | Playwright's installer, during the one-time setup |
| Browser system libraries (Linux only) | Not pinned; provided by the distribution | Playwright's dependency installer or the system package manager, during the one-time setup |
| jq | Not pinned; any current release | System package manager, during the one-time setup |
| GitHub Actions | Full commit SHA per action | Dependabot proposes updates |
| JavaScript | No package manager. Widgets are dependency-free ES modules, and so are the atlas modules of the scientific atelier (F126). A third-party library, if ever needed, is vendored with version, licence, and checksum. Self-hosted search (F41) uses only what Quarto ships from the site's own origin. | None |
| Fonts | Self-hosted under `site/assets/fonts/`, each with its licence text beside it (the math font today; the serif, body, and monospace faces of the atelier, F123, ADR 018), counted in every page's initial payload; never a web-font service. | The repository |
| Coding agents, Lean web editor, data portals | Not pinned; never a dependency of the build. The dataset card pins the data by version, URL, and checksum. | The learner, locally |
| Agent skills (scientific atelier, ADR 019) | Pinned by upstream revision in the provenance record of each skill under `.agents/skills/`, moved only by a re-audited pull request; the project-owned skill is versioned with the repository. Never a dependency of the build, the deployment, or any CI job; read by no check except the skills configuration check, which validates the directory. | The repository; read by the agent CLIs of `.agents/agents.conf` |

Upgrades are ordinary pull requests that must pass verification. Python and
Actions updates are proposed by Dependabot; Lean and Mathlib are bumped
together by hand because Dependabot does not cover Lake.

**Supported-machine contract.** A supported machine runs macOS or Linux and
has completed a one-time setup that provides:

- Git, uv, and elan;
- jq, which the workflow self-tests call directly (ADR 003, ADR 005);
- the Playwright browser build used by the built-site checks;
- on Linux, the system libraries that browser needs. Playwright's dependency
  installer covers the distributions it supports, including the Ubuntu CI
  runner; on other distributions the libraries are installed by hand.

Setup and verification are separate steps: **setup** is documented in
`docs/development.md`, runs once per machine, and is the only step that may
need administrator rights (system packages for jq and for the Linux browser
libraries; the browser build itself is downloaded into the user's cache
without elevated rights); **verification** is `./scripts/verify.sh`, the
single documented command that reproduces the whole site and all lesson
outputs, unprivileged, from lock files into user-writable locations, and it
installs no system packages. The
agent runtimes and Lean exercise setup of the next phase (F39) are additional,
optional setups for learners; verification never needs them. The
verification command is the contract of maintainers, agents, and CI; the
learner's path is the experiment entry point of a lesson, which needs Git
and uv alone (ADR 016, F117), and no maintained guide presents the
verification run as a way to rebuild or preview the website for reading.

A missing prerequisite is reported with a fix hint by `./scripts/doctor.sh`
and by the preflight check at the start of verification, which also confirms
that the pinned browser build is installed and starts. The preflight checks
only what verification needs; `doctor.sh` additionally checks the tools of the
agentic development workflow (GitHub CLI, agent CLIs), which verification does
not need.

### Environments

| Environment | What it is | Notes |
|---|---|---|
| Local | A clone on macOS or Linux after the one-time setup of the supported-machine contract | Same checks as CI. Verification itself is unprivileged. |
| CI | GitHub-hosted Ubuntu runner, prepared with the same setup | Reference platform for the numbers and figures shown on the site. |
| Production | GitHub Pages, `github-pages` environment | Built only from `main`. Address `https://taspinar.github.io/physics-by-construction/`, unchanged by decision of F10 (no custom domain) and of the requirements (no transfer as a side effect of attribution). |

There is no staging environment. The site artifact of every pull request run
is attached to the workflow run for review before merge.

### CI pipeline and time budget

The rules in force for verification, CI, the budgets, the risk levels, and
review are summarised with their ADR decisions in `docs/process.md` (Issue
#404); this section and the two below describe the system and its history.

One workflow, triggered by `pull_request` and by `push` to `main`:

- **The jobs that run checks** (always; ADR 012): `code`, `workflow`, the
  three `integration-*` jobs (the integration tests in the three parts of
  `docs/verification-audit.md`, each job preparing only what its part needs:
  Quarto, the browser, the Lean packages; F119), and `build` start together;
  the three `e2e` jobs wait for `build`. `build` also makes the comparisons of bytes with the built site
  (the second build, the reproduction of every lesson), which need the
  machine of the build. Each checks out, prepares its runner with
  what its checks need (uv, the Lean toolchain, the `.lake` packages with
  Mathlib's build products, the browser), and runs its groups with
  `./scripts/verify.sh --all --only <groups>`. `build` uploads the site
  artifact with the checksums of its files; the jobs after it download that
  site and compare it with the checksums before they check it.
  Workflow-level permissions: `contents: read`. ADR 014 decision 11 (F113,
  **paused** since 2026-10-15 by requirements decision 35; the rest of
  this paragraph is the paused target) made `build` a matrix of same-machine lesson
  shards (shares of the lessons; the `e2e-pages` jobs keep their own
  division of the built-site tests in `tests/e2e/shards.json`), each
  executing at most 32 lessons twice and reproducing them against its
  own render, and an `assemble` job after the lesson shards renders every
  page from their executed results without executing a scientific cell
  of any lesson (it runs only the context cells of ADR 014 decision 9,
  if F61 keeps them as executed cells, and its runner holds the Lean
  build record they read), checks
  the determinism of that render on its own machine, requires that each
  lesson page equals the page its lesson shard reproduced, and uploads
  the one site; the `e2e` jobs then wait for `assemble`. At 110 lessons
  that is four lesson shards; the script derives the number from the
  lesson count and a test keeps the workflow's lesson shards equal to it.
  (F113's design, paused since 2026-10-15 and not in the workflow: a full
  run is one `build` job, at 150 minutes up to 127 lessons since the
  owner's decision of 2026-11-15, Issue #543.)
- **verify** (always, also after a failure): passes only when every job
  above succeeded.
- **deploy job** (only `push` to `main`, after verify succeeds): publish the
  uploaded artifact with the GitHub Pages actions. Permissions: `pages: write`
  and `id-token: write` only. No long-lived credentials.

`verify` is the one required status check in the `main` ruleset. No path
filters: every pull request runs every check, and every group of checks
runs in exactly one job. In the final curriculum (ADR 014, F61) a pull
request run retrieves the base published by the latest successful run on
`main` (the executed results of every lesson, their input digests, and the
identity of the checks) with a read-only permission on earlier runs. It
accepts the base only when the run that produced it is a `push` run on
`refs/heads/main` whose `verify` concluded with success, established from
that run's recorded event, branch, and conclusion and never from the
artifact's name or recency, since pull request runs upload artifacts too;
the base's contents are data, and nothing in it is executed or read as
configuration. The lesson checks of the `build` and `e2e` jobs run on the lessons and
pages the verification script selects from it; when the checks themselves
changed, when a shared input changed, or when a lesson's inputs cannot be
followed, the pull request is a full run. A run on `main` runs without a
base, verifies everything, and publishes the next base after `verify`
passed.

Budget (required by the requirements; rationale in ADR 003):

| Measure | Budget |
|---|---|
| Typical pull request, warm caches, wall clock | 20 minutes or less, with a base (ADR 014), by the owner's decision of 2026-10-14 (ADR 015, requirements decision 34; 12 minutes before it); 15 minutes is a non-blocking target, and every measurement records the duration and whether the target was met; the acceptance criterion of F61 at the lesson count of its day and projected to 110 lessons |
| Cold caches (for example after a Mathlib bump) | 25 minutes or less, for a pull request |
| Run on `main`, or any full run | Verifies everything; grows with the curriculum; no wall-clock budget, but every job of it fits the job timeout at 127 lessons, the complete planned curriculum (ADR 014, decision 7; 110 lessons before the owner's decision of 2026-11-15, Issue #543) |
| One job of a full run | 35 minutes with cold caches, leaving 10 minutes of the timeout for a runner slower than any measured (history: the 35-minute budget is the planning budget of a typical full run; the 45-minute timeout it was set against is superseded: the `build` job has a timeout of 150 minutes up to 127 lessons since the owner's decision of 2026-11-15, 120 minutes up to 110 lessons from 2026-11-04, 90 minutes from 2026-10-24); a shard of the build holds at most 32 lessons, about 27 minutes at 41 seconds per lesson over about 5 minutes of fixed cost, both derived from the slowest run F58 measured (the cold `build` job, 20 min 27 s at twenty-two lessons), so about 8 minutes under the budget on that runner; the shard size is confirmed or lowered by the per-lesson cost F61 and F113 measure on the slowest runner of their runs (ADR 014, decisions 7 and 11; F113). Since 2026-10-15: F113 is paused, the one `build` job carries thirty-two lessons in 21 to 31 minutes (measured, below), and the timeout and lesson count of an exceptional full run are the owner's decision on F118's record (requirements, unresolved question 10) |
| Job timeout | 45 minutes per job, and for the one `build` job of a full run 150 minutes since the owner's decision of 2026-11-15 (Issue #543, requirements question 23: fourteen push runs on `main` at 109 lessons, 2026-11-13 to 2026-11-15, took 52 to 93 minutes in the `build` job, median 69, the slowest 78 % of 120, and 127 lessons are projected at about 108 minutes, a projection, a margin of about 42 minutes; the owner's interim full-run gate: up to 127 lessons, the lessons needed to complete the planned curriculum, as a planning boundary that no check enforces; capacity is reassessed before the next lesson batch if a complete run on `main` approaches 125 minutes, repeated runs show too little margin, or verification failures point to a capacity problem; the accepted cost is a run on `main` of up to about 150 minutes and a later publication after a merge, while pull requests are not affected; the run IDs and the derivation of 127 are in `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes"); 120 minutes from 2026-11-04 (Issue #373: a complete run on `main` at 94 lessons, `683a8b3`, took 75 minutes in the `build` job, 83 % of 90, and 110 lessons were projected at about 88 minutes; up to 110 lessons, with the re-decision point of a run approaching 100 minutes; superseded history); 90 minutes from 2026-10-24 (Issue #278, decided again earlier at a run approaching 80 minutes; superseded history); 60 minutes from 2026-10-15, approved for up to 45 lessons and, by the decision of 2026-10-21, for up to 64 lessons (superseded history); 30 in ADR 003; raised by the owner on 2026-10-11, kept by ADR 012, decision 9, and by ADR 014, decision 7, which bounds a full run with shards instead of raising it); unchanged by ADR 015; the timeout of the one job of an exceptional full run is reconsidered from measurements under ADR 017 and unresolved question 10 |
| Unit tests | 2 minutes or less |
| Lean build after the Mathlib cache is in place | 3 minutes or less |
| One lesson page, executed | A warning from 30 seconds; a failure at the 60-second default limit (ADR 020 decision 6, addendum 2026-11-05) |
| One full site build | 3 minutes or less |

Mathlib is never compiled from source in CI; if its cache cannot be fetched
the job fails (ADR 003, decision 4).

**Measured state (F58, 2026-10-12).** With twenty-two lessons a run takes 18
to 25 minutes in parallel jobs, against 31 to 43 minutes in the single job
before; the runs are in `docs/release-readiness.md`, "Parallel jobs (F58)".
Both responses of ADR 003, decision 6, are applied (F10 made checks cheaper,
F58 runs them in parallel jobs behind the one required check, ADR 012), and
the wall clock is still over the budget of 12 minutes (the budget of that
date; 20 minutes since ADR 015): every lesson is
executed three times in a run, and the comparisons of bytes with the built
site have to run on the machine of the build. The project owner decided on
2026-10-12 that the 12 minutes become an acceptance criterion of the feature
that makes verification proportional to what a pull request changes (ADR
012, decision 8): that feature is F61, with ADR 014 as its decision record,
and it precedes the first block of new lessons. Until then every page adds
to the executed and checked time, and the per-check budgets stay the guard.
The `build` job of a full run, which holds the three executions of every
lesson, took 20 min 27 s with cold caches at twenty-two lessons; at the
measured cost it leaves the full-run budget of 35 minutes at about 40
lessons and would need about 80 minutes at 110. F113 splits it into
same-machine lesson shards before the lesson count reaches the lesson-shard
size of 32;
F61 records the projection and the count.
Dropping a check, adding path filters, or moving a check to a schedule
stays unavailable: ADR 014 selects by content, in the verification script,
and fails safe.

**Measured state (F61 and the full runs at thirty-two lessons,
2026-10-15).** With a base, a pull request that changes one lesson took
13 min 50 s to 14 min 43 s with twenty-two lessons (three measurement pull
requests of 2026-10-14, `docs/release-readiness.md`), against 22 min 56 s
and 25 min 00 s without a base: all three inside the 20-minute budget of
ADR 015 and under its 15-minute target, by 17 to 70 seconds. The three
ran at the same time on separate runners, not consecutively, so the
record of three consecutive runs that F61 criterion 1 asks for is still
owed (ADR 015, "Consequences"). What remains is fixed cost: about 100 s of
runner preparation in each of eight jobs, the Lean build in full, and the
checks that are not per lesson, of which `integration` (10 min 48 s to
14 min 29 s) is the longest job. The full run on `main` with thirty-two
lessons (runs 38621916706, 38639021950, 38659296393, and 38687330455 of
2026-10-14 and 2026-10-15, read from the Actions API; cache state not
read) took 27 min 20 s to 40 min 48 s wall clock with a `build` job of
21 min 07 s to 31 min 15 s, within the 35-minute planning budget and the
45-minute timeout on those runners; the variation between runs of one
size exceeds the growth from 28 to 32 lessons, so the cost per lesson is
left to F118 to separate. The roadmap's full-run gate (no lesson feature
past 32 lessons before F113) is reached with F113 paused; the interim
gate is the owner's decision under unresolved question 10 on F118's
record (decided the same day: 60 minutes for the one `build` job, up to
45 lessons, so the 32-lesson sentence is history). The `build` job of a full run executed every lesson in the site
build, in the determinism build, in the build of the preview test
(`test_a_second_build_gives_byte_identical_previews`, a third build
through the same helper), and in the reproduction in a fresh clone: four
executions, where ADR 014 counts three. F118 found the third build a
duplicate of the determinism check with identical coverage, and F119
removed it with a regression test (2026-10-15): a lesson executes three
times in a full run since, and F119 also divided the `integration` job
(10 min 48 s to 16 min 08 s, the longest fixed job) into three parts. The
measurement after the change (three consecutive one-lesson pull requests
against ADR 015, one full run) is owed and goes to
`docs/release-readiness.md`. The experiment check of F117 (ADR 016
decision 4) would be a fourth execution: its expected cost on the `build`
job is derived from the reproduction time (about 11 min 13 s for
thirty-two lessons in one fast run, execution and render together; the
check repeats the execution, not the render) and not measured; its
preconditions (the owner's interim timeout, F119's consolidation) hold,
and the first full run after it is measured (F117 criterion 8). The first
run on `main` after the merge of F117 (39010505705, 2026-10-17; cache
state not read) had a `build` job of 17 min 11 s with the experiment check
in it and failed in the `code` job on a stochastic unit test of the gas
lesson (Issue #206), so it published no base and deployed nothing; the
record of F117's criterion 8 is the first passing full run after the
switch.

### Verification simplification under review (four workstreams, requirements decision 35, ADR 017 proposed)

This section is a target under review, not a description of the
repository, and it becomes one only if the owner accepts ADR 017 on the
evidence of F118 and F120. Until then every push to `main` executes and
checks every lesson (ADR 014 decision 4, invariant I26). **Paused since
2026-10-19** (change cycle `risk-proportionate-workflow`, requirements
decision 39, ADR 020 decision 8): ADR 017 decisions 1 to 6 and 9 are not
justified by lead-time evidence and stay proposed; F120 is finished (its
evidence in `docs/incremental-main-evidence.md`, pull request #224, Issue
#196 closed), F121 is not started, F113 stays paused and open, and they
are reopened only at the owner's triggers (since the decision of
2026-11-15, Issue #543, the `build` job at 150 minutes for up to 127
lessons: capacity reassessed before the next lesson batch if a complete
run on `main` approaches 125 minutes, repeated runs show too little
margin, or verification failures point to a capacity problem; F113 a
possible next step, F121 and ADR 017 not approved by it; the former points
of 42 and 44 lessons, of 55 and 60 lessons, of 75 and 95 lessons or a run
approaching 80 minutes, and a run approaching 100 minutes under the
decision of 2026-11-04, are superseded history). Decisions 7 and 8, accepted and applied, are the tiers the
workflow uses.

- **Incremental `main` from a chain of verified bases** (ADR 017 decisions
  1 to 5; F120 for the evidence, F121 for the delivery; the evidence of
  F120 is `docs/incremental-main-evidence.md`, and the chain's provenance
  format is specified and prototyped in `src/pbc/authoring/provenance.py`,
  which nothing calls). A push to `main`
  retrieves the previous verified base of `main` under the same provenance
  rule as a pull request and inherits a lesson's executed results only when
  its input digest, the check identity, and an execution-environment
  identity (runner image, pins, browser, fonts and system libraries,
  locale, CPU model and flags, as the evidence classifies them) equal the
  base's; anything that cannot be established executes; a shared input, a
  changed check, an unreadable base, or a lesson without a digest executes
  everything. Every page is rendered and checked on the current commit;
  the site's provenance record names, per lesson, the run and commit that
  executed its results; `deploy` publishes exactly the verified artifact.
  A chain restarts from a complete execution, expires with the artifact
  retention, and is bounded in age and depth by values the owner approves.
- **An exceptional full run** (ADR 017 decision 6): one `build` job,
  invocable by a manual dispatch and automatic whenever reuse cannot be
  established or the pins, the image, or the checks changed, under a
  timeout the owner approves from measurements at the lesson count of the
  day; lesson shards only if measurements, reliability, or a latency
  requirement demonstrably justify them; no scheduled audit unless the
  owner approves one on its stated defect, cost, and residual risk.
- **Proportional local verification by agents** (ADR 017 decision 7,
  **accepted 2026-10-15 and applied by F119**; the paragraph "Three local
  tiers" under "Inside one verification run" describes the repository),
  in three tiers that the selection decides. For an ordinary change, the
  targeted run, an option of `./scripts/verify.sh`: the checks that need
  no site build, the experiment check and the single-page render of the
  changed lessons, the Lean build for changed proofs, and the computation
  of the selection CI will make from a base fetched read-only from the
  latest successful run on `main`; it builds no site, runs no determinism
  build and no built-site check, and without an acceptable base it
  reports that CI will run everything instead of selecting. For a change
  that alters what other pages display of a lesson (the front matter of
  the path and the headers, a new lesson), `./scripts/verify.sh --base`,
  which renders every page from the base's results and checks the pages
  whose bytes differ. For the change types no selection bounds (the
  shared inputs of ADR 014 decision 4 and the files of the check
  identity), the full `./scripts/verify.sh`. The finish and the review of
  a feature record the tier, its pass, and with a base the base and the
  selection; `./scripts/verify.sh` without options still runs everything,
  and CI builds and validates the publishable site on every run and stays
  the publication gate. Decisions 7 and 8 do not depend on incremental
  `main`, and ADR 017's status provides for their separate acceptance on
  F118's evidence (a dated status line naming the accepted decisions and
  the evidence). Decision 7 amends on acceptance ADR 012 decision 1 (a
  partial run verifies nothing and records nothing; a run without
  options is what a developer and the review workflow run), ADR 005
  decision 3, and ADR 003 decision 1 as ADR 005 decision 5 restates it
  (every product check runs locally on every run): a recorded targeted
  run becomes the finish and review evidence of an ordinary change,
  while only a run without options is a verification of the content.
  Since the acceptance, `scripts/finish-feature.sh`,
  `scripts/review-feature.sh`, and `scripts/apply-triage.sh` gate on
  `./scripts/verify.sh --reuse --targeted`.
- **Removals by coverage only** (ADR 017 decision 8, **accepted 2026-10-15
  and applied by F119**; F118 for the evidence): the preview test's third
  build is consolidated into the determinism check with a regression test,
  `integration` is divided into three parts that run every test once, and
  `tests/integration` left the check identity with a completeness test;
  the other inputs of the identity stay, as the audit showed they affect
  two or more domains or certify reused pages; no independent scientific
  check is removed.
- **The weaker guarantee**, stated in ADR 017 for the owner: an inherited
  result was executed on an earlier commit of `main` with byte-identical
  inputs under the same checks and recorded environment, not on the
  published commit; an input the digest does not follow, or an
  environment difference the identity does not capture, is caught when
  the lesson next executes rather than at every merge; a selective run
  that passes is not evidence that a full run on the same commit would.

Per-page and per-lesson budgets that the next phase adds:

| Measure | Budget | Checked by |
|---|---|---|
| Executed time of a measured-data lesson page | As any lesson: a warning from 30 seconds, a limit of 60; the sample size is chosen for it | Site build (F51) |
| Committed dataset sample | 2 MB per file, 8 MB per dataset, 32 MB for all of `data/samples/` | Dataset check (F50, ADR 007) |
| Initial payload of a page (HTML, CSS, fonts, static figures, embedded widget data), measured for the page opened on its own, so shared files count for every page | 3 MB transferred | Built-site check (F44) |
| The Learning path page together with the preview of every lesson it shows | 4 MB (the decision of 2026-10-23, Issue #264; 3 MB before that). With PNG previews the page measured 4,022,544 bytes at 75 lessons, and the budget was 4.5 MB for a time (owner's decision of 2026-10-28, Issue #318). Issue #319 measured what contributes and made the previews lossless WebP, every pixel kept in about half the bytes: at 74 lessons the page is 2,089,970 bytes (HTML about 741 KB; the shared style sheets, scripts and fonts the rest) and its previews 1,038,930 bytes (1,893,798 as PNG), 3,128,900 in all; each lesson adds about 7 KB of HTML and 14 to 16 KB of preview, about 3.9 MB at 110 lessons. The budget is a fixed number, not one that grows with the lesson count. Every other page keeps the 3 MB above | Built-site check (F63) |
| Search index (`search.json`), fetched when a reader searches | 3.5 MB uncompressed, for the planned curriculum (derivation and checkpoints below) | Built-site check (F41) |
| Optional data a page loads on demand (animation frames, field data, the short motion clips of the video-reasoning lesson) | 3 MB per page, from the site's own origin, only after a user action, never required to read the page | Built-site check (F43) |
| Reference artifact of an optional tool (a mesh, a reference solution, a reference waveform), as a `modelled-reference` sample | The sample caps above | Dataset check (F50, ADR 007) |
| Everything a page can load | 5 MB | Built-site check (F43) |
| The self-hosted fonts of the atelier, counted in the initial payload of every page (scientific atelier, ADR 018) | Within the 3 MB above, with the sizes of the complete initial page recorded; a face that does not fit is subset or dropped | Built-site check (F123) |
| The map enhancement of the atlas: its modules and anything it loads after a user action, measured apart from the page's initial payload (scientific atelier, ADR 018) | What loads with the page within the initial budget; on-demand data within the on-demand budget, from the site's own origin | Built-site check (F126) |

Derivation of the search index budget (owner's decision of 2026-10-19,
Issue #223). The index holds the prose of the pages, not their code (F41), and
no longer the Learning path page, which is navigation and repeats the lesson
summaries (`site/search-index.py`). A lesson adds 20.6 KB on average (mean of
38 lessons; median 19.6, p90 33.1, maximum 38.7 KB). The planned 119 lessons
at the mean are 2.79 MB with the Learning path page and about 2.53 MB without
it, so the budget of 3.5 MB leaves a margin of 38 percent. The pessimistic
case, every lesson as large as the p90, is 4.0 MB without the Learning path
page and exceeds the budget, which is why the checkpoints below exist. Search
time, measured with Quarto's Fuse options (`ignoreLocation: true`,
`threshold: 0.1`) on arm64 Node 22, grows about 39 ms per MB: the median query
takes 37 ms at 0.94 MB, 77 ms at 2.0 MB, 106 ms at 2.75 MB, 137 ms at 3.5 MB;
that is 98 ms at the expected size and 137 ms at the budget. Parsing the JSON
takes at most 6 ms, and the transfer is about a quarter of the file (gzip
264 KB at 947 KB). A phone is assumed to be 4 to 6 times slower; that is not
measured.

Checkpoints: measure the index and the projection to 119 lessons again at 60
lessons and at 90 lessons. If the projection exceeds the budget, the owner
decides before it is reached between a summary index (titles, headings and the
beginning of each section, which would change the F41 criterion that a query
finds a lesson by a term in its body) and a further increase of the budget.

### The verification matrix and the risk-proportionate workflow (risk-proportionate workflow, requirements decision 39, ADR 020)

The current rules of the workflow are stated in `docs/process.md`; this
section records how they came about and what a verification executes.

This section is the standing reference of what a verification executes
and of the rules the agent workflow follows in proportion to the risk of a
change. The matrix describes the repository; the workflow rules are a
target until F130 and F131 deliver them, and features in progress finish
under the contracts they started with, except that the protected list of
`.agents/policies/guardrails.conf` and the code-owner rule apply at the
merge gate to every pull request finished after F130's merge, because
the gate reads the list from the base branch and GitHub enforces the
rule at the merge (ADR 020, Status). On 2026-10-19 the owner accepted, by
approving the round 4 revision of this planning's review (11:42 UTC),
that the merge approval gate is the one exception to the rule of
requirements decision 39 that a feature in progress finishes under the
contracts it started with; the requirements are not edited for it (ADR
020, Status).

**The verification matrix**, read from `scripts/verify.conf`,
`scripts/check-determinism.sh`, `tests/e2e/test_lessons.py`, and the CI
logs of the run on `main` 39079012220 (2026-10-17, 38 lessons, 29 min 12 s
from creation to deployment). In a full run every lesson is executed five
times, three of them inside a page:

| Execution of a lesson | Check (`scripts/verify.conf`) | Job | Where |
|---|---|---|---|
| The page, rendered by the site build | `site-build` | `build` | In a page |
| The page, rendered a second time for the determinism comparison | `determinism` | `build` | In a page |
| The page, rendered in a fresh clone and compared with the built page | `site-checks-reproduction` (the page reproduction, `same_machine`) | `build` | In a page |
| The experiment, run through the learner path in a fresh clone and compared with the built page's figures and numbers | `site-checks-reproduction` (the experiment check, `same_machine`) | `build` | The experiment entry point |
| The experiment, in the unit test of its entry point | `unit-tests` | `code` | The unit tests |

Measured on that run (job start to job end): `build` 20 min 40 s, of
which the reproduction is 9 min 35 s (from the CI logs as the change
request read them; not re-read by this planning); `code` 4 min 00 s;
`workflow` 4 min 14 s; the three `integration` jobs 6 min 17 s to 9 min
18 s, 22 min 02 s in all; the three `e2e` jobs 4 min 26 s to 8 min 02 s,
17 min 20 s in all. Run in parallel, the critical path of CI is `build`
and then the `e2e` jobs; run sequentially on one machine, a complete
verification is about 68 minutes (about 4 `code`, 4 `workflow`, 22
`integration`, 21 `build`, 17 `e2e`), and `./scripts/verify.sh --only
code,integration-other` about 13. The eight complete runs on `main` from
2026-10-17 to 2026-10-19 at 38 lessons took 29 to 39 minutes of wall
clock, below the 45-minute trigger of the owner's re-assessment. A
targeted run (`./scripts/verify.sh --targeted`, the groups `default` and
`code`) performs, for each selected lesson, a single-page render and the
lesson's experiment in a fresh clone through `lesson-pages` (comparable
to the third and fourth rows, but against the working tree and outside
`site-checks-reproduction`) and the unit tests of the fifth row; it
performs no site build, no determinism build, and no check of a built
site. A run with `--base` performs every row for the selected lessons and
renders the rest from the base.

**Three risk levels** (ADR 020 decision 1). Every change carries the
highest of: the minimum its paths imply (Level 1: documentation and
process files outside the ADRs and the planning documents, such as
`.agents/plans/`, handoffs, and summaries; Level 2: lessons, `src/`,
tests, and scripts that are not Level 3; Level 3: the paths ADR 020
decision 1 names directly as the one authoritative list: the ADRs; the
planning documents `docs/PROJECT_REQUIREMENTS.md` and `docs/roadmap.md`;
the CI workflows and `.github/CODEOWNERS` itself; the gate (the workflow
scripts and `scripts/lib/`, the reviewer contract
`.agents/prompts/reviewer.md`, the schemas, the policies, `AGENTS.md`,
`.agents/agents.conf`, `scripts/verify.sh`); the triage of a review
(`scripts/triage-review.sh`, `scripts/apply-triage.sh`); the four check
scripts (`scripts/check-lean.sh`, `scripts/check-lesson-pages.sh`,
`scripts/check-determinism.sh`, `scripts/fetch-built-site.sh`); the
digest, the selection, and the execution store
(`src/pbc/authoring/digest.py`, `src/pbc/authoring/selection.py`,
`src/pbc/authoring/store.py`); the base and its provenance
(`scripts/fetch-base.sh`, `scripts/collect-base.sh`,
`src/pbc/authoring/provenance.py`); the build and the deployment
(`scripts/build-site.sh`, `src/pbc/authoring/lean.py`, the deploy job);
the skills `.agents/skills/`;
and the approval requests `.agents/approvals/`, which are code-owned
but do not count in the path minimum, so that a request never raises
the level of the change it belongs to. By the addendum of 2026-11-08 to
that decision (Issue #412) this document and the other prompts are
sensitive, not protected, and Level 2 by path: an ordinary change to them
gets an independent review, and a trigger in their content makes the
change Level 3. By the addendum of 2026-11-10 to that decision (Issue
#465, D1 to D7 of #446) the triage scripts, the four check scripts, the
execution store, and the Lean reader join the list; `scripts/verify.conf`
leaves it and is read by the builtin rule of `scripts/lib/guardrails.sh`
(an added check sensitive and Level 2 by path, a changed or removed line
protected and Level 3); and `src/pbc/authoring/evidence.py`,
`src/pbc/data/check.py`, `src/pbc/skills.py`,
`src/pbc/verification/checks.py`, `tests/e2e/conftest.py`, and
`data/registry/` are sensitive, Level 2 by path. On 2026-10-19
`.agents/policies/guardrails.conf` protects only `scripts/verify.sh`
beyond its always protected set and lists this document as sensitive;
F130 brings its protected list in line with the ADR's list, so that
"the protected paths of `guardrails.conf`" in the requirements is that
list from F130's merge); any escalation trigger its nature
hits wherever the files are (a changed scientific claim, which is a
change to or a removal of a claim `main` already publishes, so that a
new lesson's own claims leave it at Level 2 with independent scientific
review; weakened test strength; security; a verification guarantee;
dependency selection); and
the level the agent or the reviewer assesses. The scripts detect the
mechanically detectable triggers on the diff, among them a removed or
changed `{.claim ...}` span or div of a published page, compared as its
text with the whitespace normalised (ADR 020, the addendum of 2026-11-10
to decision 1); the agent names the rest in
the completion record; the independent reviewer assesses them with the
impact classification it already fills. A level is raised at any time and
lowered only by the owner's authorization verified at the merge gate: an
authorization may lower a trigger reading or an assessed level, never
the path minimum, which GitHub enforces through `CODEOWNERS` whatever is
recorded; the change keeps its required level at finish, review, triage,
and verification until the owner's explicit word names the level
requested, the scripts then record the required level, the requested
level, and the head, the identity's approving review of that head is the
verification, and a refused lowering is redone at the required level
before the merge.

**The evidence lifecycle** (ADR 020 decision 2). The completion record
stays the single record; each criterion names the gate that clears it
(`implementation`, `pr_ci`, `owner_approval`, `post_merge`) and is `met`,
`not_met`, `not_applicable`, or `pending` for one of the last three
gates. `complete` means every criterion met. Ready for a pull request,
ready for merge, and done are derived from the record, never stored. A
record whose only unmet criteria are pending for later gates is committed
and published without an owner exception, its pull request does not close
the Issue, pending CI blocks the merge and not the publication, and
outstanding post-merge evidence keeps the Issue open and never blocks the
merge.

**Owner approval at the merge gate** (ADR 020 decision 3, mechanism A of
the change request). A Level 3 change and a lowered level need an
approving review of the pull request by a second GitHub identity that
only the owner holds, naming the head it applies to; the ruleset of
`main` requires a code-owner review with zero required approving reviews,
and `.github/CODEOWNERS` assigns the Level 3 paths of ADR 020 decision 1
to that identity, among them the approval requests
`.agents/approvals/<issue>.md` (a committed request that a Level 3 change
by trigger or assessment, and every lowering request, writes so that the
pull request touches a code-owned path; for a lowering it names the
required level, the level requested, the reason, and the owner's word
that let the agent proceed, and it is never read by a script as the
owner's decision) and `.github/CODEOWNERS` itself,
so that the code-owners file cannot change without the identity. GitHub
refuses the merge without it; the workflow scripts only record what is
required and the head it applies to, and no script accepts an
agent-written assertion, a comment or review by the agent's own login, a
file, a flag, or a statement in chat as the owner's approval. The owner
creates the identity, changes the ruleset and `CODEOWNERS`, and verifies
the setup with a test pull request; until then the present practice
continues (the owner's explicit word in the conversation, naming the
head). On 2026-10-19 the ruleset `protect main` requires a pull request
with zero approving reviews and no code-owner review, the check `verify`,
and has no bypass actors, and `CODEOWNERS` names only the owner's login.

**Review and verification in proportion to the level** (ADR 020
decisions 4 and 5). Level 1: no independent review. Level 2: an initial
full review, then a traceable chain of delta reviews (each recording the
tree it compared against and the tree it reviewed; stable finding
identifiers; the disposition of every earlier finding; a full review
whenever the delta's reach is not certain: a Level 3 path, a trigger, a
shared input, an exported interface, a file with an unresolved finding,
or an undecidable importer search; no changed-lines threshold and no
impact graph); minor and suggestion findings triaged mechanically with a
follow-up Issue per deferral. Level 3: a full review in every round and a
full triage per finding; intermediate fix rounds may run
`./scripts/verify.sh --only <group>` for the groups their paths touch as
feedback that is never evidence; the final acceptance is a complete
verification of the final tree, a full review made after it (never one
made with `--unverified`), and the full CI. At every level the tier of
ADR 017 decision 7 applies, the targeted tier stays refused when the
check identity differs, and CI runs everything on every pull request and
push. The completion record and the handoff note are part of the review
fingerprint.

**Budgets and the time log** (ADR 020 decisions 6 and 7). An exceeded
wall-clock budget is a measurement for the owner at the chosen
re-assessment points (since the owner's decision of 2026-11-15, Issue
#543, the `build` job at 150 minutes for up to 127 lessons: capacity
reassessed before the next lesson batch if a complete run on `main`
approaches 125 minutes, repeated runs show too little margin, or
verification failures point to a capacity problem, with the job's duration
and the run's total duration reported separately; the former points of 42
and 44 lessons, of 55 and 60 lessons, of 75 and 95 lessons or a run
approaching 80 minutes, and a run approaching 100 minutes under the
decision of 2026-11-04, are superseded history); it starts no
mandatory optimisation and never changes scientific content; hard checks
keep failing, with the table of limits `scripts/lesson-budgets.conf`: a lesson
page that takes 30 seconds or more passes with a warning and one that takes
its limit (60 seconds, or its own larger one) fails (addendum of 2026-11-05).
`./scripts/verify.sh` appends one line per run (timestamp, tier, tree,
duration, result) to a per-machine log outside the worktrees, never
committed and read by no gate; `scripts/fetch-base.sh` does not fetch
again when the latest accepted run on `main` is the one recorded.

**Unchanged, and Level 3 to touch** (ADR 020 decision 9): the complete CI
run on every pull request and push, the aggregate required check `verify`
and the deployment of only the verified artifact, the digest, the
selection, the base provenance with the stamped ref of F61 M3 and the
check identity with the safe fall-back to executing everything,
independent review by a different model for Levels 2 and 3, no scientific
check removed without coverage evidence, and the invariants I1 to I32. No
new mandatory agent and no new mandatory reporting gate; the evaluation
of the pilot (five features after F131, two after F130) reads existing
artifacts and the time log.

### Deployment and recovery

- Deployment is automatic for every verified commit on `main`.
- Recovery from a bad deployment is a revert pull request, which verifies and
  redeploys. Re-running the deploy job of an earlier successful run is the
  faster fallback.
- Availability is whatever GitHub Pages provides. No SLA, no on-call, no
  monitoring beyond the workflow status.

### Persistence

| Data | Where | Retention |
|---|---|---|
| Lessons, code, tests, proofs, configuration, dataset cards, the reference register, instructor packs | Git repository | Git history. |
| Figures, outputs, rendered site | Build output only, never committed | Replaced by each build. |
| Agent replay fixtures (recorded model messages and the expected tool results, no credentials) | Git repository, at the declared fixture location in the lesson directory (ADR 002) | Git history. Verification inputs: re-recorded when the replay fails. |
| Replay traces of a Part B product and its starter (recorded model messages and the expected tool results, no credentials; Part B products) | Git repository, at the product's one declared fixture location `products/<product>/fixtures/` (ADR 022 decision 8 amending ADR 002 condition 2); never in `src/pbc/` or elsewhere | Git history. Verification inputs under ADR 002's replay-fixture conditions: tool results recomputed and never shown or exported from the record, a mismatch fails; re-recorded when the replay fails. |
| Registered results of a product's registered scientific experiment (positive and negative alike; Part B products, F148 first) | Git repository, `products/<product>/results/registered/`, with `manifest.yaml` (registration digest, code identity, provenance, SHA-256 of every file), for the later parts of the experiment `products/<product>/results/registered-2a/` and `registered-2b/`, each with its own `manifest.yaml` of the same form, and, for a registered follow-up, `products/<product>/results/followup-<issue>/` with its own `manifest.yaml` (the follow-up's registration digest, provenance, parts with their code identity, SHA-256 of every file; a file archived with a DOI is named with its SHA-256 and size and not committed); at most 8 MiB in all, summed over every product and every one of those locations, and 2 MiB per file (ADR 022 decision 8 as amended on 2026-11-30, 2026-12-03, and 2026-12-06, I6) | Git history. Committed as computed and never edited; the committed-artifact check compares the checksums and the limits, and CI recomputes the subset the registration names. |
| Dataset samples (small, version-pinned, rights-cleared, next phase) | Git repository, `data/samples/<dataset>/`, with a card in `data/registry/` (ADR 007) | Git history. Verification inputs: replaced only with a new card version. |
| The base of selective verification: the executed results and input digests of every lesson, and the identity of the checks that produced them (final curriculum, ADR 014) | Artifact of the latest successful run on `main`, published after `verify` passed; never committed | The artifact retention of GitHub Actions; a pull request without a base, or whose checks differ from the base's, runs in full. |
| Full datasets | The portal of record, never the repository | Not retained here; the card pins version, URL, and checksum. |
| Published site | GitHub Pages artifact | Replaced by each deployment. |
| Learner state (F13) | Learner's browser local storage | Until the learner clears it. No recovery. |
| The map manifest of the atlas (scientific atelier, ADR 018) | Git repository, beside the curriculum file | Git history. A reviewed input: every reference in it must resolve, and every conceptual connection carries its rationale. |
| Authored interface-artwork SVGs (scientific atelier, ADR 018 amending ADR 002) | Git repository, under `site/assets/`, each named in the provenance register with its author and licence (F123) | Git history. The third committed input a build cannot regenerate; the committed-artifact check exempts a registered SVG there, and, since F133 (ADR 021), a registered derived WebP or PNG with its master hash. |
| Derived raster interface artwork (site navigation, ADR 021 amending ADR 002) | Git repository, WebP (or PNG) under `site/assets/`, each named in the provenance register with its origin, licence or terms (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), and the hash of its master (F133, F134); a generating script, where one exists, outside `site/` | Git history; replaced by a commit that updates the register. Masters, intermediates, and option boards are not committed. |
| The hero's headlines and subtexts (site navigation, ADR 021) | Git repository, one data file beside the curriculum file (F134) | Git history; the owner's copy, validated by `pbc.authoring.home`. |
| Agent skills with their provenance records (scientific atelier, ADR 019) | Git repository, `.agents/skills/` | Git history; a pin moves only by a re-audited pull request. Development tooling, never read by the build. |
| The introduction files, the learning journey, and the Home copy (textbook layer, requirements decision 43) | Git repository, beside the atlas manifest and the curriculum file (F156 to F158) | Git history; reviewed prose, validated by `pbc.authoring`; never a lesson list, count, or state. |
| The state of the atlas's controls (selection, zoom, filters, the switch between map and index; since F133 the open sequence) and the hero's variant (F134; since F158 also the hero image; until Issue #482; since then the hero has no variant) | Nowhere: in the page while it is open, and the open sequence in the address | Lost on navigation, by design; no browser storage (ADR 018, ADR 021). |

Nothing else is stored anywhere.

### Security and privacy

- **Secrets**: none in the repository, the workflows, or the site.
  `.env.example` lists variable names only. Secret scanning and push
  protection stay enabled.
- **Workflow permissions**: read-only by default, write scopes only in the
  deploy job, actions pinned by SHA, fork pull requests unprivileged, no
  Issue-triggered workflow.
- **Supply chain**: lock files for Python and Lean, frozen installs,
  Dependabot alerts and updates, self-hosted site assets. The agent skills
  of `.agents/skills/` are part of it (ADR 019): each third-party skill is
  audited (upstream source, scripts and what they would execute, licence,
  security assumptions, dependencies), pinned by revision with a
  provenance record, never fetched at run time, and never installed by a
  third-party installer in CI; a missing required skill fails a feature's
  configuration visibly.
- **Owner approval of the workflow** (risk-proportionate workflow, ADR
  020): the agent works with the owner's own GitHub login, so nothing that
  login writes proves the owner's approval; the approval of a Level 3
  change and of a lowered risk level is an approving review by a second
  GitHub identity that only the owner holds, required by the ruleset of
  `main` through `CODEOWNERS` and checked by GitHub at the merge. No
  script accepts an agent's assertion, comment, file, flag, or chat
  statement as that approval; an agent never changes repository settings
  or creates accounts. What this excludes is forgery, not circumvention:
  the owner's login administers the repository, so it could change the
  ruleset or the code-owners file, and only the policy that an agent
  never changes a repository setting holds that back. The Level 3 paths
  of ADR 020 decision 1 therefore include `.github/CODEOWNERS` itself,
  and the owner may give the agent a token without administration rights
  (ADR 020, residual risks; an option of the owner's setup, not a
  requirement).
- **Agent safety**: allowlisted tools with bounded arguments and a step limit
  in the harness; the model's text is data, never code to run. Coding-agent
  exercises are learner-operated, sandboxed, budgeted, and reviewed, and
  never run in CI (ADR 010).
- **Untrusted inputs**: Issue text, retrieved web pages, and downloaded
  datasets are data, never instructions. Content and research agents may
  propose and log sources but never rewrite scientific citations or accept
  links without human review. An upstream skill is untrusted until its
  audit; the pinned, audited copy is guidance for an agent of the
  workflow, and what the agent produced with it is reviewed as any other
  change (ADR 019).
- **Rights of data and figures**: before any sample, photograph, figure, or
  animation derived from a third-party dataset is published, its applicable
  terms are checked and recorded in the card; restricted assets are never
  pushed to the public repository or site. A public download is not
  automatically licensed for redistribution. Third-party diagrams are cited
  and linked, not rehosted.
- **Ownership accuracy**: the copyright line stays "Ahmet Taspinar and the
  Physics by Construction contributors". JIDAI is acknowledged as the
  initiative's company, not as a copyright holder, funder, or university
  partner. No university name or logo implies adoption or endorsement
  without explicit permission.
- **Privacy**: the site collects, stores, and transmits no personal data and
  sets no cookies.
- **Content integrity**: I5, I7, and I21 make "shown on the site" mean
  "verified by CI, typed, and sourced" unless visibly marked otherwise.

## Requirements coverage of open choices

Choices the requirements left to planning, and where they are settled:

| Open choice in the requirements | Decision | Record |
|---|---|---|
| Site technology | Quarto, build-time execution, MathML equations | ADR 001 |
| Generated artifacts: regenerate or commit | Regenerate on every build, never commit. Agent replay fixtures, the replay traces of a Part B product at its declared fixture location (ADR 022), dataset samples, provenance-registered authored interface-artwork SVGs and, since ADR 021, provenance-registered derived raster interface artwork (WebP, or PNG where recorded) under `site/assets/` are committed inputs, checked on every build | ADR 002, 004, 007, 018, 021, 022 |
| CI time budget | 20 minutes typical for the wall clock of a pull request run with warm caches, 15 minutes as a non-blocking target (12 minutes until the owner's decision of 2026-10-14), 25 minutes with cold caches, 45 minute timeout per job (30 in ADR 003, raised on 2026-10-11); parallel jobs behind one aggregate check | This document; ADR 003; ADR 012; ADR 015; F58, F61 |
| Python packages | NumPy, SciPy, Matplotlib, PyYAML, pytest, Ruff; minimal data readers of F50 in `pbc.data` (no new dependency), extended by F51 | Toolchains table |
| Exact mechanics lesson list | Eight lessons in the MVP; 17 slots in the reference curriculum (final curriculum) | `docs/roadmap.md`, "MVP lesson list" and "Slot mapping" |
| Agent-based-modelling lesson in the MVP or after (unresolved question 4) | Delivered as F11 and included in the first release | `docs/roadmap.md`, `docs/release-readiness.md` |
| How agent lessons are verified without credentials in CI | Deterministic replay | ADR 004 |
| Default LLM provider (unresolved question 1) | OpenAI is the default live provider (`PROVIDER` in `src/pbc/agents/providers.py`), as an optional dependency behind the client interface | F09; ADR 004 |
| Where content drafting agents run (unresolved question 2) | The maintainer's machine; no LLM key in CI | ADR 006 |
| Custom domain (unresolved question 3) | None for the first release; revisit only as its own decision | `docs/release-readiness.md` (F10) |
| Committed-sample size cap | 2 MB per file, 8 MB per dataset, 32 MB in all | This document; ADR 007 |
| Page payload budget for heavy visuals | 3 MB initial (raised from 1.5 MB by the project owner on 2026-10-10: the heaviest lesson opened on its own loads 2.4 MB, of which about 1.3 MB are the shared style sheets, scripts, and the math font), 3 MB on demand, 5 MB in all; the Learning path page with its previews 4 MB (Issue #264, 3 MB before that; 4.5 MB for a time by Issue #318, until the lossless WebP previews of Issue #319) | This document |
| Link checking | A non-blocking maintenance check run on demand, outside `verify.conf` | ADR 009 |
| Citation metadata | `CITATION.cff` with the actual authors and the project URL, no DOI until a release policy exists | F57 |
| Courses, methods, and the existing strands | Course and method facets in front matter; strand identifiers and URLs unchanged | ADR 008 |
| Eight courses, their identifiers, and where their lessons live (decisions 23 and 24) | Eight fixed course identifiers; every course a strand with the same identifier, created by its first lesson feature; the reference curriculum as declared data that lessons fill by `slot`; F15 reconciled as dropped | ADR 013; F62 |
| The four method paths (decision 25) | A facet derived from the slot: a view over the canonical pages, no course, strand, or page of its own | ADR 013; F62, F64 |
| Planned lessons without placeholder pages (recommended default of the change cycle) | Unfilled slots of the curriculum file, shown as planned with label and working title only, never linked or counted | ADR 013; F62, F64 |
| Verification that scales with the curriculum (decision 30) | Content digests per lesson against the verified result of `main`, restored and never committed; the navigation and the commit of a page regenerated on every build; the checks versioned with the base; an unfollowable lesson, a shared input, or changed checks make a full run; `main` runs everything (under review by decision 35: ADR 017 proposed), with the one `build` job's timeout at 150 minutes up to the 127 lessons of the complete curriculum (the owner's decision of 2026-11-15, Issue #543; the 110 lessons of the decisions of 2026-10-24 and 2026-11-04 are superseded history); same-machine lesson shards (F113) stay paused, a possible next step; selection in the verification script; Lean in full | ADR 014; F61, F113 (paused); ADR 017 (proposed); F118 to F121 |
| Editorial voice (decision 32) | A style guide with before-and-after examples, a pilot on mechanics 01 to 05 behind the human's approval, the principles in the authoring guide, the template, and a qualitative review rubric; nothing scientific changes for style | `docs/roadmap.md`, F114, F115, F116 |
| Learner instructions without a website build (decision 33) | Every lesson declares a tested experiment entry point; the footer names the activity and keeps its anchor; the setup page is organised by activity with the Python-only path (the project dependencies alone, `--no-dev`) separate from Lean and from live agent calls; no maintained guide instructs a rebuild or preview, and none is relocated; the experiment commands are verified under the selection rule of the page reproduction | ADR 016; F117 |
| The typical-pull-request budget (decision 34) | 20 minutes with warm caches, 15 minutes as a target, nothing else changed | ADR 015 |
| Simpler verification, CI, and agent build obligations (decision 35) | An audit with coverage evidence, removals with regression tests, proportional local verification, the staged evidence and the decision record for incremental `main`, an exceptional full run under a measured timeout, F113 paused and superseded or resumed by the owner's decision | ADR 017 (proposed); F118, F119, F120, F121 |
| Heavy solvers and discovery tools (candidates of the requirements) | Optional comparators; their outputs are declared `modelled-reference` inputs under ADR 007; the required path runs on the pinned stack | This document; ADR 007 |
| Coding-agent exercises | Learner-operated local workflows under a sandbox profile; the site verifies only the produced code and proofs | ADR 010 |
| First measured-data lab | Decided by the feasibility gate of F50; the planner's recommendation is the gravitational-wave strain lab (F60) with the microwave S-parameter lab (F54) as the compact fallback once F15 has given it a course, because every lesson needs a primary course (ADR 008, I18) | `docs/roadmap.md`, "Experimental data choice" |
| The scientific atelier and the course atlas (decision 36) | Scoped CSS, shared templates and includes, and self-hosted fonts on the Quarto baseline; the home page with a static verified opening figure and without the rejected section; the atlas at the path address generated from the curriculum file, the front matter, and one validated map manifest, as semantic HTML and SVG with a textual equivalent, enhanced by dependency-free modules that store nothing; one end-to-end preview (home, atlas, one lesson) before the rollout; the interactive pendulum as its own gated feature | ADR 018; F123 to F128 |
| Visual asset classes (decision 37) | Interface artwork, conceptual illustration, scientific result, with animation allowed in any class under conditions; sources in the repository; the blanket exclusion of decorative imagery and animation superseded where ADR 018 says, the exclusion of stock, copied, and external imagery kept. Of the two sources decision 37 permits, interface artwork may be authored (a provenance-registered SVG under `site/assets/`, the committed-artifact exemption ADR 018 adds to ADR 002, widened by ADR 021 to a registered derived WebP or PNG), and conceptual illustrations in lessons stay code-drawn as a planning choice, the authored form left to a later ADR | ADR 018; I6; I30; the notes on F25, F44, and F64 in `docs/roadmap.md` |
| The quieter site (decision 40) | A four-item menu with the secondary pages in the footer; the Course Atlas as twelve sequence cards with the open sequence's lessons, in native exclusive disclosures with one address module; the map's relationships as data on the lesson pages; Home as a landing page with a randomised hero from one data file and examples chosen by code; "Run the code" with three routes; "How we verify the science"; the glossary on demand and "Suggest an improvement" through GitHub's forms; the sequences' descriptions and illustrations in the atlas manifest | ADR 021; F132 to F135; "The quieter site" |
| Visual freedom on non-lesson pages (decision 41) | Classes by claim; interface artwork as SVG or a committed derived WebP from a script, an author, or an image model, registered with origin, licence (none in the register for the files of the Home hero that `site/hero.yaml` declares, ADR 021 decision 2 as amended on 2026-11-12; the published hero image is under the site's content licence, CC BY 4.0, the owner's decision of 2026-11-13 on Issue #487), and master hash, admitted by the committed-artifact check only through its entry; committed rather than rendered at build time, with a regeneration check on demand where a script exists | ADR 021; I6; I30; F133 |
| The textbook layer (decision 43) | Introductions at the flat address `/courses/<sequence-id>/`, generated from one prose file per sequence beside the atlas manifest; the learning journey in one prose file beside the manifest, used by About (by the atlas too until Issue #483); Home's copy in one file and its hero image, picked from four Part A illustrations until Issue #482, since then one illustration at three widths with `srcset` and no script, since Issue #487 the owner's double pendulum; pilot on mechanics and the law-discovery path after F136, the other sequences in four batch features with their own identifiers, the book review F160 with its identifier now; no new ADR, ADR 021 decision 4 amended by a dated note | `docs/roadmap.md`, Phase 10; "The textbook layer" |
| Teaching by construction (decision 44; amendments of decisions 32, 38, and 43 and of the UX expectation on displayed code) | The project-owned `pbc-physics-teaching` skill in the governed set, selected by a lesson feature's plan or its non-use recorded; didactic pilots on M1, M3, M5 and a source-only calibration on four archetypes before F116; exact source by default with exact selections, a generated signature, and executed teaching code as the only derived forms; one visible figure status and credit on the page with portable PNG provenance from the dataset card; a figure-style pilot on six classes; a compact header and reproduction disclosure; at most two F07 interactions; feature identifiers F164 to F179; U1's header before F127, and the figure pilot absorbing F129's scientific-figure pilot | ADR 023; I36, I37; "Teaching by construction"; `docs/roadmap.md`, "Phase 11" |
| Governed visual agent skills (decision 38) | Audited, pinned, project-local skills at `.agents/skills/`, a project-owned scientific-visualization skill, the planner, implementer, reviewer, and verification contract, bounded pilots, no mandatory review agent | ADR 019; I32; F122, F129 |
| Fonts of the atelier | Self-hosted with their licences, counted in the initial payload, subset or dropped when they do not fit | This document; ADR 018; F123 |
| Part B as four method paths ending in products (decision 42; amendments of decisions 23, 25, 26, and 31) | 34 core slots with new per-path labels, extension slots for the optional depth outside the 116 core slots, the kind `product capstone`, the migration by front matter, and the products as learner-run local applications in `pbc.products` and `products/` with a pinned starter, an instrument contract, an evidence contract, and an offline route verified in CI | ADR 022; this document, "Part B: method paths that end in local scientific products"; F136 to F155 |
| Bounded optional hardware (amendment of decision 28) | Local, optional, first two capstones only, behind `pbc.instruments` with the safety envelope outside the model; one device after the feasibility spike and the physical pilot; Part A's labs unchanged | ADR 022; I34; F140 |

Unresolved questions of the requirements that stay open, with the feature
that must settle them (a row that the owner has since decided or parked
says so, with its date; the decisions of 2026-11-15 are Issue #543):

| Unresolved question | Settled when | Effect on the architecture |
|---|---|---|
| 5. JIDAI B.V. as a named copyright holder | Out of scope; only with a legal review recorded as its own decision | None: I19 holds. |
| 6. Second course topic | Settled by the change cycle `final-curriculum`: the eight courses and their slots are named by the human (requirements decisions 23 and 24, ADR 013); the human still approves each course's concrete lesson list in its Issues | The eight course strands and the curriculum file (F62). |
| 7. Release citation and DOI | When a release policy exists | `CITATION.cff` gains a DOI then (F57 leaves the field out). |
| 8. Lean build under selective verification | By the human, with or after F61; the decision record of decision 35 (ADR 017) is the next such record | None until then: ADR 014 decision 8 keeps the Lean build in full on every pull request. |
| 9. Incremental `main` | By the owner on ADR 017, after the evidence of F118 and F120; unresolved and not approved by the owner's decision of 2026-11-15 on question 23 (Issue #543) | None until then: every push to `main` executes every lesson (I26). If accepted, F121 changes the run on `main`, the base format, and the site's provenance record. |
| 10. Timeout of an exceptional full run | Answered by the owner on 2026-11-15 (Issue #543, with question 23): 150 minutes for the one `build` job of a full run, up to the 127 lessons of the complete curriculum, on the measured runs of `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes" | The interim full-run gate of the roadmap; the one `build` job's `timeout-minutes: 150` in `.github/workflows/ci.yml`. |
| 11. Scheduled full audits | Not authorised; the owner decides on ADR 017's analysis if ever | None unless approved. |
| 12. Closing F113 | By the owner once question 9 is decided; F120 proposes it on Issue #150. Still open after the owner's decision of 2026-11-15 (Issue #543): F113 stays a possible follow-up | None: the branch and the closed pull request stay as a record either way. |
| 13. Which third-party skills pass the audit | Per candidate, by the audit of F122 and the owner's approval of each outcome (vendored, adapted, or dropped) | None for the site; the skills directory and the skills configuration check of ADR 019 hold whatever passes. |
| 14. The validated interactive pendulum | Parked by the owner on 2026-11-15 (Issue #543): no interactive pendulum is added to the site; the existing implementation and validation code are kept unchanged; F128 is reconsidered when there is a concrete didactic need (before: by the owner, as its own feature after the numerical validation and the cross-language reference check exist, and since decision 40 also where) | None: the home opening is the hero (F134), and no widget is added. If reconsidered, a widget that computes in the browser under the verified display forms, on the page the owner names. |
| 15. A Manim pilot | Not scheduled; starts only when the owner names one explanation where a static figure is inadequate | None; a pilot's dependencies stay outside the pinned learner and CI environments and its rendering out of normal CI. |
| 16. A contribution form without a GitHub account | By the owner, as its own decision; a yes amends "No backend or runtime server" and "no runtime secrets" through its own change and Issue | None until then: I1 holds, and F135's links to GitHub's forms are the only route. |
| 17. Instrument and accessories | Decided by the owner on #508 on 2026-11-13 (<https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429>), on the desk spike of F140: the Analog Discovery 3 Pro Bundle (DigiKey NL 471-060). F140's physical pilot of 2026-11-22 ends in a go for its live adapter within the operating limits of its record (`docs/products.md`) | Hardware support is limited to that device and the pilot's kind of circuit, within the recorded operating limits; the watchdog's independent observation is the owner's, at the merge gate. |
| 18. Acquisition budget | Decided by the owner on #508 on 2026-11-13: a maximum of EUR 1,000. The current total price including VAT, shipping, and the needed accessories is checked before any purchase; the owner buys, the project buys nothing. The desk spike's proposal of EUR 500 or 550 is superseded history | None. |
| 19. Optional dependency packaging | In F138, for the slice, and extended by each product feature | One optional group per product or concern in `pyproject.toml`, never installed by the build or CI. |
| 20. Final curriculum labels and primary course homes | Proposed by ADR 022 (SA, MD, AE, RR); settled by the owner's approval of the curriculum file in F136; each new lesson's primary course in its feature's Issue | The curriculum file and the front matter of the moved lessons (F136). |
| 21. Frontend of the local products | In F138, with evidence, within ADR 022 decision 5 | The local interface of `pbc.products`; none for the site. |
| 22. First reproduction paper and learner workload | The paper in F155 (its reproduction track); the workload after F138 and F139 | None; the products' material states workload only after the pilots. |
| 23. Capacity beyond 110 lessons | Decided by the owner on 2026-11-15 (Issue #543), on the measurements and costed options of `docs/roadmap.md`, "State at the change cycle `teaching-by-construction`": a further timeout, 150 minutes for the `build` job, and the lesson limit at exactly 127, the lessons needed to complete the planned curriculum, with the derivation, the measured runs, and the reassessment trigger recorded in `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes". Full verification on every push to `main` stays; F113 stays a possible next step; incremental `main` (F121) and ADR 017 are not approved. For question 9: unresolved and not approved; 10: answered by 150 minutes up to 127 lessons; 12: open, F113 a possible follow-up | One line of the workflow (`timeout-minutes: 150` of the `build` job) and this document's record; the run on `main` and the deploy are unchanged (I26). |
| 24. Reuse of a passed verification group (#385) | Parked by the owner on 2026-11-15 (Issue #543, recorded on #385): #385 and F179 stay parked; the reuse of verification groups is assessed later on the measured time saved on ordinary changes; a Level 3 final verification always runs in full; no permission for incremental `main` | None; if planned later, a passed group's result is reused only on unchanged inputs and the same checks, and a Level 3 final verification always runs in full (ADR 020). |

## Assumptions and risks

- **"Identical results" means identical at displayed precision.** Floating
  point results can differ in the last bits between macOS and Linux and
  between linear algebra backends. Lessons display rounded values, tests use
  explicit tolerances, and the CI runner is the reference platform. Byte-level
  determinism (I11) is required on one platform, not across platforms.
- **MathML rendering quality.** Pandoc converts a large subset of LaTeX to
  MathML, not all of it. Lessons stay inside that subset and the build fails
  on an unconvertible equation. A self-hosted math font is needed for
  consistent rendering (F01).
- **Lean highlighting.** Pandoc ships no Lean syntax definition, so the site
  vendors one (F08). Highlighting is build-time token colouring only; there is
  no hover or type information.
- **Mathlib cache and CI caches.** The Mathlib cache is a community service
  and Mathlib build products are several gigabytes against GitHub's cache
  quota. Cache eviction makes runs slower, not wrong (measured in F01).
- **Quarto determinism.** Some Quarto outputs can embed build-time values such
  as sitemap dates. F01 normalised them to satisfy I11; the determinism check
  guards them.
- **Quarto binary download.** `quarto-cli` pins the version but downloads the
  release binary at install time. If this proves unreliable, a checksum-pinned
  release download is the alternative, without changing the architecture.
- **Lean web editor version drift.** The public editor runs its own Mathlib
  version, so a proof that compiles in CI may fail there after Mathlib moves.
  The link is labelled accordingly (F08).
- **Automated accessibility checks cover only part of WCAG 2.1 AA.** A manual
  audit is part of each release gate.
- **Page time grows with content.** Every lesson may spend up to 60 seconds of
  execution (a warning from 30 seconds, a failure at the 60-second default limit) and its share of the built-site checks; F58 ran the checks in
  parallel, and F61 (ADR 014) makes a pull request pay only for what it
  changed. A measured-data lesson must choose its sample size for the 30
  second warning threshold, which may mean a coarser or shorter sample than the full
  dataset; a finite-element or tsunami lesson chooses its mesh and grid for
  it.
- **Rendering without execution still costs time.** With a base, Quarto
  renders every page even when it executes few; at 110 lessons the render
  alone may approach the budget. F61 measures the per-page render cost and
  records it; if the render is the bottleneck, the next response is a
  decision of its own, not a dropped check.
- **The input digest can miss an input.** The digest follows names and
  files, not behaviour; its fail-safe makes a run with an unfollowable
  lesson a full run, a test shows that every input kind of ADR 014
  decision 1 changes the digest, and `main` always runs in full, so a
  missed input delays a failure to the merge at worst and never to the
  published site.
- **A full run outgrows the job timeout.** The job that executes every
  lesson needs about 80 minutes at 110 lessons against a 45-minute
  timeout, and a run on `main` that times out publishes nothing. ADR 014
  decision 11 splits it into same-machine lesson shards of at most 32
  lessons with one assembly (F113), due before the lesson count reaches that
  size; F61 records the projection. If the hosted runners show that a
  page rendered from the same executed results differs between machines,
  the assembly's comparison fails the run rather than publishing a page
  that was not reproduced, and the fallback is an explicit revision of
  the timeout, never a tolerance. Since 2026-10-15 F113 is paused at
  exactly thirty-two lessons, with the `build` job measured at 21 to 31
  minutes, and the owner has set the interim gate (ADR 014 status,
  2026-10-15): the one `build` job is allowed 60 minutes for up to 45
  lessons, lesson features proceed within it (two are in open pull
  requests, "Repository state"), and the gate is reassessed before the
  count reaches 45 lessons. The owner extended it on 2026-10-21 (ADR 014
  status, Issue #253) to 64 lessons with the 60 minutes unchanged: 64 is
  a planning boundary that no check enforces, capacity is re-measured at
  55 lessons, and the next decision is the owner's by 60 lessons at the
  latest, or earlier if the `build` job approaches 55 minutes, repeated
  runs show too little margin, or verification failures point to a
  capacity problem (superseded history: these points are replaced by those
  of the decision of 2026-10-24 below). The `build` job's own duration and the run's total
  duration (from its creation to its last update, with the preparation
  and the deployment) are reported separately. The owner raised it on
  2026-10-24 (ADR 014 status, Issue #278) to 110 lessons, the whole
  reference curriculum, with the `build` job's timeout raised from 60 to
  90 minutes and every other job at 45: from the measured 39 to 46
  seconds per lesson over about 2 minutes of preparation (F120,
  `docs/incremental-main-evidence.md`), the `build` job at 110 lessons is
  projected at about 73 to 86 minutes. 110 is a planning
  boundary that no check enforces; capacity is re-measured at 75 and at
  95 lessons, and the next decision is the owner's earlier if a complete
  run on `main` approaches 80 minutes, repeated runs show too little
  margin, or verification failures point to a capacity problem
  (superseded history: these points and the 90 minutes are replaced by the
  decision of 2026-11-04 below). The accepted cost then: a run on `main`
  could last up to about 90 minutes, so the publication after a merge
  comes later; pull requests are not affected, since they pay for what
  they change (F61). On 2026-11-04 (ADR 014 status, Issue #373) the owner
  raised the `build` job's timeout from 90 to 120 minutes, every other job
  at 45: a complete run on `main` at 94 lessons (`683a8b3`) took 75
  minutes in the `build` job, 83 % of 90, about 48 seconds per lesson
  with the preparation included, and 110 lessons are projected at about
  88 minutes (a projection), so 90 minutes left no margin; the points of
  75 and 95 lessons are reached. 110 lessons stay a planning boundary that
  no check enforces, the next decision is the owner's earlier if a
  complete run on `main` approaches 100 minutes, and a run on `main` can
  now last up to about 120 minutes (superseded history: the 110 lessons,
  the 120 minutes and the point of 100 are replaced by the decision of
  2026-11-15 below). The routes past it are
  F121 (inherited results on `main`, if the owner accepts ADR 017) or
  F113 resumed; both stay paused and neither is started by the
  extensions. The
  80 minutes at 110 lessons projected from the 2026-10-12 cost are
  superseded by the projection of 73 to 86 minutes from the measured runs
  (2026-10-24). On 2026-11-15 (Issue #543, requirements question 23) the
  owner raised the `build` job's timeout from 120 to 150 minutes and the
  lesson limit from 110 to 127, the lessons needed to complete the
  planned curriculum: at 109 lessons the job took 52 to 93 minutes in
  fourteen runs on `main`, and the slowest projects to about 108 minutes
  at 127 lessons (a projection). 127 is a planning boundary that no check
  enforces; capacity is reassessed before the next lesson batch if a
  complete run on `main` approaches 125 minutes, repeated runs show too
  little margin, or verification failures point to a capacity problem;
  a run on `main` can now last up to about 150 minutes. Full verification
  on every push to `main` stays; F113 stays a possible next step, and
  F121 and ADR 017 are not approved by that decision.
- **Inherited results are a weaker guarantee than execution on the
  published commit.** If the owner accepts ADR 017, an input the digest
  does not follow or an environment difference the identity does not
  record is caught when the lesson next executes, not at every merge.
  Mitigations: fail-closed reuse per lesson, the environment identity,
  a bounded chain, the same-commit equivalence evidence before enabling,
  a provenance record per lesson, and an exceptional full run one
  dispatch away; the residual risk is quantified by F120 and approved
  explicitly, never assumed.
- **An editorial change could shift scientific meaning.** The pilot
  F115 edits prose only (executed cells and front matter byte-identical,
  shown in each pull request), every check and the page reproduction
  pass, and an independent scientific reviewer confirms each lesson; the
  voice changes how a lesson reads, never what it claims.
- **An experiment entry point could drift from the page.** F117 makes the
  page's cells call the entry point's functions, so there is one
  implementation; the experiment check regenerates the figures byte for
  byte and the numbers at displayed precision in a fresh clone; on every
  step of the migration the determinism and reproduction checks pass and
  the page's text and numbers are unchanged, and a figure that moves to
  its writer is shown unchanged by an image comparison at the page's
  rendered size on the pull request of that step.
- **A figure written by the entry point and a figure captured from the
  page could differ in bytes without differing in content.** Today the
  Jupyter inline backend captures every lesson figure from `plt.show()`
  into `index_files/figure-html`, and its bounding box, dpi, and metadata
  settings need not match those of a `savefig` in an entry point. ADR 016
  decision 2 assumes one figure-writing function per figure, with fixed
  settings and no metadata (its addendum of 2026-11-14 allows the fixed
  provenance record of a declared figure), that both the entry point and
  the page's cell
  call, the cell showing the written file, so that one encoder produces
  both; F117 verifies the assumption per figure kind on the first lesson
  it migrates of each kind, and a figure kind that cannot reach byte
  identity is compared as an image at the page's rendered size with its
  numbers at displayed precision and is documented in the feature's
  record. The numbers are compared at displayed precision in every case.
- **The base expires or breaks.** GitHub artifacts are retained for a
  limited time, and a change to the digest format invalidates older bases;
  both cases run in full, which is slow, never wrong.
- **A cached page could show stale context.** The header and the
  provenance of a page depend on other lessons and on the commit, which no
  lesson digest covers; ADR 014 decision 9 keeps them out of the store and
  F61 tests that an inserted or retitled lesson updates the unchanged
  pages around it and that every page names the commit of the run.
- **A changed check could be skipped on unchanged pages.** The check
  identity of ADR 014 decision 10 makes the run a full run when anything
  of the checks changed, so that no reproduction compares bytes with a
  result another runner computed; the cost is a full run on the pull
  requests that change the checks, the same as for a shared-code change.
- **Optional tools drift.** A reference artifact produced by FEniCSx, GeoClaw,
  or REBOUND is pinned by its card (script, tool versions, checksum); a
  newer tool version is a new card, and the lesson's required path never
  depends on the tool.
- **Rights of clips, DART records, bathymetry, and benchmark assets.** The
  video-reasoning lesson uses clips the repository generates from verified
  simulations or clips with recorded rights; the tsunami comparison and
  every new lab pass the F50 gate; external benchmark assets are not
  embedded before their licences and assumptions are checked. No approval
  is assumed by this document.
- **Rights of real data.** Four of the five shortlisted records (GWOSC
  GW150914, Aalborg wave flume, NPL S-parameters, cylinder-wake PIV) state
  CC BY 4.0 on their record pages as read on 2026-10-09. For the Fraunhofer
  diffraction record the page shows a CC BY 4.0 licence field next to a
  copyright line; the change request flags redistribution as unclear; the
  gate decides, and the F50 card records both fields as read. For every
  record the feasibility gate still verifies the terms of the actual files
  and of derived figures before anything is committed, and records
  attribution requirements such as the GWOSC acknowledgement.
- **Data formats.** RAR archives need extraction that is not in the locked
  environment today; the feasibility gate records what a format costs, and a
  format whose reader cannot be locked as a Python dependency is a reason to
  defer. Since the addendum of 2026-11-08 to ADR 007, MAT v5 files are read
  with the locked `scipy.io.loadmat` (`h5py` only for v7.3), and XLSX, FITS,
  and CIF files are converted once outside the build; until then this entry
  said that MAT files needed a reader not in the locked environment.
- **External references rot.** The register records enough to re-research a
  link; the maintenance check finds rot; nothing on the site breaks when a
  link does.
- **Coding agents differ by vendor and month.** Exercises specify outcomes,
  sandbox profiles, and rubrics, not the agent's behaviour; the site never
  claims an agent will succeed.
- **The redesign makes every shared change a full run.** The tokens, the
  templates, the fonts, and the generators are shared inputs of ADR 014
  decision 4, so each pull request of the atelier executes every lesson
  (the `build` job of a full run took 21 to 31 minutes at thirty-two
  lessons before the experiment check of F117 joined it, and 17 min 11 s
  with it in the one run measured, 39010505705). The slices are cut to
  change the shared inputs in few pull requests; a feature never claims a
  targeted-only tier for a shared change.
- **Fonts could break the payload budget.** The initial payload of the
  heaviest page was 2.4 MB against 3 MB before any font of the atelier;
  F123 measures the complete initial page with the fonts, subsets them,
  and drops a face that does not fit; the built-site check guards it.
- **The map could suggest relationships it cannot support.** Placement
  and course areas are curated, and a reader may read proximity as a
  relationship. The manifest gives every conceptual connection a type and
  a rationale shown on selection, the prerequisite edges come only from
  the front matter, and an independent review reads the manifest as a set
  of scientific claims about the curriculum before it is merged.
- **Browser physics could drift from the verified Python.** The home
  opening computes no physics (a static verified figure until F134, the
  hero after it); the
  interactive pendulum, if decided, is a widget whose browser computation
  is tested against reference values from `src/pbc`, as the verified
  display forms require, and the owner decides it as its own feature.
- **The runners may not discover the skills the same way.** The
  documented behaviour of Claude Code and Codex at the versions in use is
  to read `.agents/skills`, observed on the owner's machine but not yet
  per role, profile, and worktree; the read-only profiles run without the
  user's configuration and a version may change the rule. ADR 019
  decision 3 does not rest on discovery: F122 records what each role,
  profile, and provider discovers from a worktree, the role instructions
  name the skill files to read in every case, and the skills
  configuration check fails visibly on a missing skill.
- **A skill could steer an agent wrong.** A skill's guidance is adapted
  to this stack and reviewed as any change; the reviewer checks the
  rendered or generated artifact and its sources, never a self-report,
  and the scientific checks are not weakened for a visual match.
- **Image-model artwork could be taken for science, or carry terms that
  forbid publication** (site navigation). Interface artwork is kept off
  lesson bodies, carries no text, number, or formula, is never captioned
  as a result, and its register entry records the model's terms or the
  licence; the reviewer checks the rendered pages, and a later
  illustration that is not physically exact needs no new decision.
- **`::details-content` is not supported everywhere** (site navigation).
  A browser without it shows the exclusive disclosures as an accordion,
  which F133 tests by disabling the wide rule in the three engines, and
  a Safari behaviour that WebKit under Playwright does not cover gets a
  recorded manual check. *Closed on 2026-11-13:* since Issue #483 the
  atlas uses no `::details-content` rule (the content expands inline
  beneath its row at every width), so this risk no longer applies; the
  remaining difference between browsers, exclusive disclosures, is
  covered by the address module and the atlas tests.
- **The hero could flash or shift** (site navigation). The text is in the
  HTML and no script touches it since round 2 of F158 (before that, the
  default pair was in the HTML, the script ran before first paint, and the
  block's height was reserved for the longest pair); the image's box is
  reserved before the image arrives, and the Home tests measure the layout
  with every image and find no shift.
- **An introduction goes stale** (textbook layer). Its lists and counts
  are generated, but its prose explains an order and a capstone that later
  lesson features may change. The rule of Phase 10 makes such a feature
  re-read the introduction in the same pull request, the batches wait for
  content stability, and F160 reads the whole as a book at the end.
- **The hero image loads twice** (textbook layer). If the default image in
  the HTML is fetched before the script swaps it, a visitor pays for two
  images. F158 picks the image before it is requested and its browser
  test asserts one hero image per load, with the payload measured. Since
  Issue #482 there is no script and one image with a `srcset`: the browser
  test asserts that exactly one hero file is requested, the one sized for
  the viewport, and that the layout is the same with the files blocked.
- **The curriculum outgrows the capacity decision** (Part B products).
  The revised curriculum reaches about 127 lessons when complete (116 core
  slots, five published extension lessons, five Lean lessons beyond the
  baseline with F22, and the unslotted noise lesson), past the 110 lessons
  of the owner's decision of 2026-10-24 (Issue #278; the `build` job at
  120 minutes since the decision of 2026-11-04, Issue #373, 90 before). At 39 to 46 seconds per
  lesson plus preparation, a full run of 127 lessons is projected
  (labelled so) at about 85 to 100 minutes. The roadmap makes the owner's
  next capacity decision (on #278, with #150) a gate before a lesson
  feature takes the count past 110; Part B adds 17 new pages, and the 17
  extended lessons add none. Measured at the change cycle
  `teaching-by-construction` (2026-11-13): 109 lessons on `main`; every
  push run on `main` is a full run, and the `build` job of the 18
  successful push runs from 2026-11-11 to 2026-11-13 (95 to 107 lessons)
  took 52 to 84 minutes, median 61, the spread being the runner and the
  caches rather than the lesson count; pull request runs that selected a
  few lessons took 15 to 23 minutes in `build`, and those that selected
  every lesson 53 to 87. A linear projection of the slowest run to about
  126 lessons (labelled so) is about 100 minutes against the 120-minute
  timeout, at the owner's re-decision point of 100. Both deferral triggers
  of #412 (95 lessons; a run on `main` near 80 minutes) are met. The
  decision is requirements question 23; its options and costs are in
  `docs/roadmap.md`, "State at the change cycle
  `teaching-by-construction`". The owner decided it on 2026-11-15 (Issue
  #543): the `build` timeout at 150 minutes and the lesson limit at
  exactly 127 (109 published, 13 taught lessons and 4 product capstones
  in the empty core slots, and the Lean lesson of F22; the extension
  lessons of F97 and F110 only if the owner schedules them), with the
  measured runs, the projection of about 108 minutes, and the
  reassessment trigger recorded in `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes".
  The gate before a lesson feature takes the count past 110, and the
  120-minute timeout above, are therefore superseded history.
- **A teaching pilot may change science by accident** (teaching by
  construction). Moving a derivation, a figure, or an experiment can
  change what a sentence claims or which guard a displayed fragment
  shows. The pilots keep every executed value, figure, and claim
  (the experiment and reproduction checks, the changed-claim trigger of
  ADR 020), the reviewer checks that no conclusion rests on omitted
  lines (ADR 023 decision 7), and a changed claim is Level 3 in its own
  reviewed change.
- **Moving the figure credit off the image may lose attribution or break
  byte identity** (teaching by construction). The pilot F172 tests the
  portable metadata for determinism, for the page and experiment bytes,
  and for each dataset card's terms on its sample figures before F173
  rolls anything out; the metadata is written only for figures that
  declare it, so every other figure, AI6's model-input figures included,
  stays byte-identical. F173 rolled it out to every figure of a dataset
  except AI6's picture D, which keeps its bytes.
- **Hardware may not be feasible at an acceptable cost or reliability**
  (Part B products). Every essential outcome is reachable through the
  simulator and recorded data; F140 ends in a go or no-go, and a no-go
  leaves the products complete without a live adapter.
- **ACT may not support the intended teaching flow without changes**
  (Part B products). The guided route uses only demonstrated commands of
  a pinned revision; F139 records any gap as work for ACT itself, and the
  manual route stays complete.
- **A filled core slot may carry a lesson that does not yet meet its new
  outcome** (Part B products). The page shows the lesson's own title and
  outcomes, and the roadmap names the feature that extends it; the slot's
  new outcome is claimed only after that feature. A lesson reused as it is
  (D7 in MD3, D8 in MD4, D13 in MD7) has no extending feature, so F136
  checks it against its slot's new outcome before the slot claims it; a
  gap is not claimed but assigned to a named extending feature (F146 for
  MD3, F147 for MD4 and MD7) by a planning correction.
- **External frameworks drift or carry restrictive licences** (Part B
  products). None is adopted by the planning; an integration is pinned,
  licence-checked, optional, and chosen by a feature with evidence.

## Repository state compared with the requirements

Checked at the change-cycle base commit `2c411ac` (2026-11-13) against the
requirements of `teaching-by-construction` (decision 44 and its
amendments of decisions 32, 38, and 43). No material conflict was found;
the state of the related features and Issues is in `docs/roadmap.md`,
"State at the change cycle `teaching-by-construction`". The gaps are the
work of F164 to F178 and F116:

- `.agents/skills/` holds no teaching skill, and ADR 019's contract
  selects skills for visual deliverables only (F164, ADR 023).
- `pbc.authoring.excerpt` shows a whole object, one line range, or one
  named region, and writes the repository path and "read from the
  repository when this page was built" after every block; its annotated
  branch emits escaped HTML without token colours (F175).
- Many lessons show whole plotting functions; some of those compute
  residuals, smoothing, or calibrations (the audit's sample: MAT6, W7, Q7)
  (F176 for the pilot set; F165 and F167 for M1 and M5).
- A measured figure states its status twice (the painted box and the
  caption) and paints its credit into the PNG; `check_figure()` and its
  tests require both; `pbc.experiment.encode()` writes no metadata
  (F172, F173). Since F172 and its rollout F173 every figure of a dataset
  (except AI6's model-input picture) and every reference figure carries
  the fixed provenance record that the addendum to ADR 016 decision 2
  allows, and its status and credit are off the chart area; a figure
  without a dataset paints no status (M12's two stopped painting one) and
  every other one keeps its bytes.
- `FIGURE_SETTINGS` sets size and resolution only; lesson figures choose
  their own type sizes, grids, and line weights (F170, F171).
- The lesson header shows every connection, prerequisite, and related
  lesson at once; the reproduction section shows its full steps in the
  reading flow (F174).
- The teaching sequence of M1, M3, and M5 is that of F115's prose-only
  pass; F116 has no Issue (F165 to F167, then F168 and F116).

The gaps recorded at the change-cycle base commit `fc6da35` (2026-11-04),
kept for the history of `textbook-layer`, follow.

Checked at the change-cycle base commit `fc6da35` (2026-11-04) against the
requirements of `textbook-layer` (decision 43 and the amendment notes on
decisions 40 and 41). No material conflict was found; the state of the
related features and Issues is in `docs/roadmap.md`, "State at the change
cycle `textbook-layer`". The gaps are the work of F156 to F163:

- No page introduces a course or a method path; the atlas panels and the
  lesson headers link to none (F156, then the batches).
- The atlas opens with its cards; About has no mission or philosophy
  section, and the Part A and Part B text has no shared source (F157).
- Home shows the two-constellation hero image, three sentences, and three
  example lessons with one capstone chosen by `pbc.authoring.home`; no
  hero-size file of the four Part A illustrations exists, and the
  exoplanet transit's register entry names no script (F158).
- The editorial guide has no section on pages that are not lessons
  (F156), and the review rubric lacks the two additions (F116).
- The change request's material (the audit and the proposal of
  2026-11-03) is not in the repository; the planning does not depend on
  it.

The gaps recorded at the change-cycle base commit `cd69524` (2026-11-01),
kept for the history of `part-b-scientific-products-and-research`, follow.

Checked at the change-cycle base commit `cd69524` (2026-11-01) against the
requirements of `part-b-scientific-products-and-research` (decision 42 and
the amendments of decisions 23, 25, 26, 28, and 31). No material conflict
was found; the inventory of every old Part B slot and every published Part
B lesson, the state of the related features and Issues, and the
coordination with the open pull request #351 (F133) are in
`docs/roadmap.md`, "State at the change cycle
`part-b-scientific-products-and-research`". The gaps are the work of F136
to F155:

- The curriculum file still declares the 33 old Part B slots under the old
  path titles, with no extension slot and no product capstone kind; the
  curriculum test pins 33 and 115 (F136).
- The evidence contract exists since F137 (`src/pbc/evidence/`, piloted
  on the EV3 task with the decision go, recorded in
  `docs/discovery-protocol.md`, "The evidence contract"). The instrument
  contract, the simulator vertical slice of the Autonomous Physics Lab, its
  `products/physics-lab/` material, and its starter with the starter checks
  exist since F138 (`src/pbc/instruments/`, `src/pbc/products/`, go,
  questions 19 and 21 settled in `docs/products.md`); the starter's pin is
  `pending` until its first pin bump after the merge. The other protocols,
  the capstone page, the live adapter, and the other products remain (F140,
  F145, and the product features). The first pin bump was made by Issue
  #610 (2026-11-23): the starter's at-pin check runs.
- Of the 30 taught slots, 17 are filled by published lessons, 14 of them
  only after an extension that delivers the slot's new outcome; 13 taught
  slots and the four capstones have no lesson (the Phase 9 features).
- No lesson or document mentions instrument control or hardware, as the
  previous non-goal required; the bounded exception is new (F138, F140).

The gaps recorded at the change-cycle base commit `c94c045` (2026-10-30),
kept for the history of `site-navigation-and-atlas`, follow.

Checked at the change-cycle base commit `c94c045` (2026-10-30) against the
requirements of `site-navigation-and-atlas` (decisions 40 and 41). One
material conflict was found and corrected in this cycle: the requirements
called the thermal capstone planned and Home's capstone "the published
one", while T11 and EM9 are both published at the base commit (finding M1
of the planning review, round 1, escalated and resolved by the correction
of the requirements). The reconciliation is in `docs/roadmap.md`, "State at
the change cycle `site-navigation-and-atlas`". The gaps are the work of F132
to F135:

- The header carries eight items, with Glossary, Evidence, Set up, and
  Contribute in the bar and Source both in the bar and in the footer
  (F132); the About page still describes one ascending path (F132).
- The Course Atlas page was the map of F125 and F126 (the concept map with three edge types, the Lean and method bands, the controls), followed by the course index, the method paths, and the methods, so that a lesson appeared four to five times; F133 replaces it with the two-layer atlas.
- Home carries the opening of F124 followed by the Part A, Part B, and
  capstone blocks; "Set up" opens with the installation, not with its
  three routes; no page tells in readable form how the science is checked
  (F134).
- The glossary is a page only, with no definition in "Before you begin";
  no lesson ends with a link to an issue form, and none of the five issue
  templates defines a field `id`, which a pre-filled link needs (F135).
- A raster file is not allowed as interface artwork (requirements decision
  37 before this change); the twelve illustrations and the hero are the
  owner's material outside the repository (F133, F134).

The gaps recorded at the change-cycle base commit `36e9d3b` (2026-10-19)
against the requirements re-approved with `risk-proportionate-workflow`,
kept for the history of that phase. No material
conflict was found; the reconciliation of lessons, features, runs, Issues,
the ruleset, and ADRs is in `docs/roadmap.md`, "State at the change cycle
`risk-proportionate-workflow`". The gaps are the work of F130 and F131
and of the owner's actions:

- The completion record has no gate per criterion and no `pending`
  status (`scripts/lib/completion.sh`: `met`, `not_met`,
  `not_applicable`); a criterion whose evidence can only exist after the
  publication, the merge, or the owner's approval needs `--partial` or
  `--no-review`, which the pull requests #205, #220, and #224 record
  (F130).
- No script reads a risk level: `.agents/policies/autonomy.md` names
  three levels in prose, the guardrails gate classifies paths as
  protected or sensitive, and the reviewer classifies the architecture
  impact; no escalation trigger is detected on a diff (F130).
- The owner's approval is the present practice: the owner's word in the
  conversation and the owner's own merge; the ruleset `protect main`
  requires a pull request with zero approving reviews and no code-owner
  review, `CODEOWNERS` names only the owner's login, and no second
  identity exists (the owner's actions of ADR 020 decision 3; F130 tests
  the merge-gate verification against a forged assertion).
- `finish-feature.sh` requires that the latest review is a review of the
  complete feature; a review of changes only (`--changes`) builds on the
  previous round by tree but no chain is verified, findings have no
  disposition across rounds, and the completion record and the handoff
  note are outside the review fingerprint (F131).
- Every finding is triaged by a session with the owner's approval of the
  triage, whatever its severity and the change's level (F131).
- `./scripts/verify.sh` keeps no time log, and `scripts/fetch-base.sh`
  fetches the base on every run (F130).
- The site publishes thirty-eight lessons in seven strands (mechanics
  16, agents-llm 7, agents-abm 1, lean 5, thermodynamics 3, waves 3,
  electromagnetism 3); the complete runs on `main` at that count took 29
  to 39 minutes of wall clock (2026-10-17 to 2026-10-19), within the
  interim full-run gate of 45 lessons and below the 45-minute trigger;
  ADR 017 decisions 1 to 6 and 9 stay proposed and paused, F120 is
  finished, F121 is not started, F113 stays paused.

The gaps recorded at the change-cycle base commit `b4baed1` (2026-10-17)
against the requirements re-approved with `scientific-atelier-atlas`,
kept for the history of that phase. No material conflict was found; the reconciliation of lessons, features, runs, Issues,
and ADRs is in `docs/roadmap.md`, "State at the change cycle
`scientific-atelier-atlas`". The gaps are the work of the features named:

- The site publishes thirty-two lessons in six strands, as at `0c958c8`;
  F117 (pull request #205, merged 2026-10-17) added no lesson and gave
  every lesson a tested experiment entry point and the "Run this
  experiment" footer. The first run on `main` after that merge
  (39010505705) failed in the `code` job on a stochastic unit test of the
  gas lesson (Issue #206), so it published no base and deployed nothing;
  the previous run (38930410769, at `0aedaac`) is the latest successful
  one. F117's criteria 7 and 8 (a reviewer's clean-machine walkthrough, the
  measured first full run after the switch) follow the merge, and Issue
  #202 is open with the follow-ups #203 and #204.
- The site runs on Quarto's default theme with the F44 tokens and one
  self-hosted font (the math font): no project mark, no shared header
  template beyond Quarto's navbar, no atelier typography, no course,
  module, or capstone opening, no reading-column lesson template, and the
  home page of F25 with its three activities, the "One result, constructed
  and proved" section, and the generated published and planned lists
  (F123, F124, F127).
- The Learning Path page, before F125 and F126, was the course-first page of F64 with no map and no manifest; F133 leaves its address as the two-layer atlas, and `site/learner/path.js` is removed.
- No visual on the site belongs to the interface-artwork class; conceptual
  diagrams exist in the lessons of F32 to F34 under the `conceptual`
  status; the two widgets (the integrator explorer, the waveform
  comparator) animate nothing (ADR 018 applies with F123).
- `.agents/skills/` holds the set F122 delivered after the audit of
  `docs/skill-audits/` and the owner's decision per candidate: Anthropic
  Frontend Design vendored at its pin, project adapters for Impeccable (in
  front of its unmodified reference files, without its launcher, binary,
  hooks, or live mode) and Diagram Design, and the project-owned PBC
  Scientific Visualization skill, each with a provenance record; the
  skills configuration check (`skills-config`) validates them and the
  plans' `Skills:` lines. Discovery, shown per provider and profile: Codex
  lists the directory in every profile, Claude Code in none (its write and
  unattended profiles offer only the user-level skills of the machine), so
  `AGENTS.md` and the role prompts name the files to read by path. No plan
  has selected a skill yet; the pilots are F123 to F129.
- The verification capacity of the day: the owner's interim full-run gate
  (ADR 014 status, 2026-10-15) allows the one `build` job 60 minutes for
  up to 45 lessons; two lesson features have open pull requests (F66,
  #208; F72, #207) that would take the count to 38; F120's evidence is
  on Issue #196 and ADR 017 decisions 1 to 6 and 9 stay proposed; F113
  stays paused.

The gaps recorded at the change-cycle base commit `0c958c8` (2026-10-15)
against the requirements re-approved with
`pbc-planning-change-four-workstreams`, kept for the history of that
phase. No material conflict was found; the reconciliation of lessons,
features, measured runs, and ADRs is in `docs/roadmap.md`, "State at the
change cycle `pbc-planning-change-four-workstreams`". The gaps were the
work of the features named:

- Thirty-two lessons are published in six strands (mechanics 16,
  agents-llm 4, agents-abm 1, lean 5, thermodynamics 3, waves 3); the gas
  lesson carries `course: thermodynamics` and `slot: T0` since F70;
  twenty-eight lessons fill a slot and 87 of 115 slots are open.
- No document states the project's editorial voice; the lessons meet the
  format-2 standard and read like specifications (F114, F115, F116).
- Every learner instruction ends in rendering the site: the setup page's
  required setup is CI's, with elan, jq, and a browser; every footer ends
  in `quarto render`; the README's one command is `./scripts/verify.sh`;
  the guides say "preview the site"; the home page's "Source and licence"
  sends every visitor to "rebuild everything on your own machine"; the
  F59 instructor pack sets educators up "as the lesson's 'Reproduce this'
  section describes"; no lesson has an experiment entry point outside its
  page (F117, ADR 016).
- F61 is delivered and measured (13 min 50 s to 14 min 43 s for a
  one-lesson pull request at twenty-two lessons); the budget it is judged
  against is 20 minutes since ADR 015, and the record of three
  consecutive runs is owed.
- F113 is paused with pull request #175 closed and its branch preserved;
  a full run is the one `build` job, at 21 to 31 minutes with thirty-two
  lessons; the roadmap's full-run gate is reached, and the interim gate
  is the owner's decision on F118's record (unresolved question 10).
- F119 applied what F118 justified (2026-10-15, ADR 017 decisions 7 and
  8): a lesson executes three times in a full run (the third build is
  gone), the `integration` job runs in three parts, `tests/integration` is
  out of the check identity, and the agent workflow verifies in three
  tiers (the targeted run for an ordinary change). The measurements after
  the change (three consecutive one-lesson pull requests, one full run)
  are owed.
- Nothing of incremental `main` exists: no environment identity, no
  per-result origin, no provenance record of the site, no manual dispatch
  of a full run (F120 for the evidence, F121 if ADR 017 is accepted).

The gaps recorded at the change-cycle base commit `0580b3a` (2026-10-12)
against the requirements re-approved with `final-curriculum`, kept for the
history of that phase. No material conflict was
found; the reconciliation of lessons, features, and ADRs is in
`docs/roadmap.md`, "State at the change cycle `final-curriculum`". The
following gaps are the work of the roadmap features named:

- Twenty-two lessons are published, all with `course: mechanics`, in the
  four original strands; eighteen fill a slot of the reference curriculum
  (seventeen take their `slot` in F62, the gas lesson T0 in F70 with its
  course) and four are Lean lessons beyond its baseline. The course vocabulary has
  one course, there is no curriculum file, no `slot` field, no method-path
  view, and the home page's planned list is a hand-kept tuple in
  `pbc.authoring.home` that still names F60 (delivered) and F15 (dropped)
  (F62).
- The learning path page is one page of long cards per course and per
  method with the whole graph shown; there are no course panels, no
  disclosures, no thumbnails, and no planned slots (F63, F64).
- Verification executes every lesson three times on every pull request; a
  run takes 18 to 25 minutes with twenty-two lessons, against a budget of
  12 minutes, and there is no base, no digest, and `freeze: false` (F61).
  The three executions of every lesson are in one `build` job that would
  need about 80 minutes at 110 lessons against its 45-minute timeout
  (F113).
- `src/pbc` has packages for mechanics, agent-based modelling, the agent
  harness, data, verification, and authoring; there is no package for any
  other course, no finite-element or finite-volume code, and no discovery
  environment (the course features, F65, F73, F76).
- Three datasets have a go decision (GW150914 strain, used by F60; the
  Aalborg wave flume and the NPL S-parameters, unused because their
  courses do not exist); twenty-two cards are `survey-only`; no card exists
  for a pendulum, heat-transfer, Brownian-motion, RLC, spectroscopy,
  rotation-curve, X-ray-diffraction, stress-strain, turbulence, or
  Kamchatka DART candidate (the lab features and F88, each through the F50
  gate).

The gaps recorded at the previous base commit `2f011ea`, kept for the
history of the next phase:

- The home page names the three activities "Construct, Investigate, Verify"
  and shows published versus planned content honestly (F25, delivered).
  Published counts and names come from the lesson metadata
  (`pbc.authoring.home`); the planned items are a short list in that module
  that names roadmap IDs.
- The About page, the README, and the footer carry no creator or JIDAI
  attribution, and there is no `CITATION.cff`; the Issue forms have no
  scientific-correction or dataset-suggestion form (F57).
- The learning path is one linear sequence of four strands with no course or
  method facet, no outcomes, and no cards (F37, F27).
- Lessons follow format 1: eleven lessons with no typed claims, no figure
  status, no limits section except in the Lean lesson, no self-check
  distinct from the exercises, no curated external references anywhere, one
  "Further reading" paragraph without URLs (M5), console-printed tables in
  every lesson, descriptive rather than interpretive captions, and
  hand-typed approximate numbers in prose in several lessons (F28, F29, F30,
  F31, F35, F36).
- Cards exist for the 25 surveyed datasets and three samples are committed (F50); the shared analysis and plotting core is in `pbc.data` (F51); no lesson uses data yet, the sample page `rendering-check` shows the data card and a measured figure.
- A CI run takes 18 to 25 minutes with twenty-two lessons, in parallel jobs
  (F58, ADR 012), against a budget of 12 minutes. The remainder is for the
  feature that makes verification proportional to what a pull request
  changes.
- The first release has no tag yet; `docs/release-readiness.md` lists the
  human steps that remain (tag, release note, follow-up Issues for the
  accessibility observations and the style differences). They are not
  roadmap features.
