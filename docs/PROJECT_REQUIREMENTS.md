# Project Requirements

Status: Approved
Approved at: 2026-12-12T12:37:09Z
Owner decisions recorded in the text since the approval of 2026-11-13
(dated notes): Issues #462 (2026-11-10), #481, #482 and #483
(2026-11-11), and #487 (2026-11-12 and 2026-11-13); re-approved by the
planning re-approval of 2026-11-13 (`planning/reapproval-2026-11-13`).
Changed by the change cycle `current-state-and-history` (decision 45).

Project Grill owns the Draft content. `scripts/start-planning.sh` records human
approval before project architecture and roadmap planning begins.

Source: `docs/PROJECT_DESCRIPTION.md` (human-supplied, authoritative), the
change requests `docs/changes/physics-next-phase.md` (human-supplied,
2026-10-09), `docs/changes/final-curriculum.md` (human-supplied,
2026-10-10, revision 3), and
`docs/changes/pbc-planning-change-four-workstreams.md` (human-supplied,
2026-10-14), `docs/changes/scientific-atelier-atlas.md` (human-supplied,
2026-10-17), and `docs/changes/risk-proportionate-workflow.md`
(human-supplied, 2026-10-18), and
`docs/changes/site-navigation-and-atlas.md` (human-supplied, 2026-10-30),
and `docs/changes/part-b-scientific-products-and-research.md`
(human-supplied, 2026-11-01), and `docs/changes/textbook-layer.md`
(human-supplied, 2026-11-03), and
`docs/changes/teaching-by-construction.md` (human-supplied, 2026-11-13,
revised draft v3 with the owner's Appendix A), and
`docs/changes/current-state-and-history.md` (human-supplied, 2026-12-12),
plus the decisions recorded in "Major product decisions" below.

## Rules in force

The rules that hold now, each with the decision, ADR, or document that
sets it; the numbers are in `docs/process.md`, which is kept current. The
sections below remain the full statement, including their history
(change cycle `current-state-and-history`, decision 45).

- **Scope until PBC 1.0**: no new large feature; the existing product is
  corrected and finished; PBC 1.0 is declared on the criteria of
  decision 45 (b).
- **Lessons**: every lesson is assessed and, where an accepted finding
  justifies it, corrected under F160 (decision 45 (a)); the teaching rules
  hold for new and revised lessons (decision 44 as amended by decision
  45); a change of scientific content is Level 3 under ADR 020 and stays
  outside F160.
- **Capacity**: at most 127 published lessons, the complete planned
  curriculum (question 23); every push to `main` executes and checks every
  lesson (question 9 stays open); a pull request verifies what it changes
  and what depends on it (decision 30, ADR 017 decision 7).
- **CI timeouts**: `build` 150 minutes (question 23, 2026-11-15); `code`
  60 minutes (Issue #695, 2026-12-07); the other check jobs 45 minutes
  (`docs/process.md`, "Budgets").

  *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  The limit of the CI job `code` is 90 minutes since 2026-12-26 (Issue #804),
  no longer 60.

- **Verification tiers**: targeted, base, and full, run last (ADR 017
  decision 7; `docs/development.md`, "Verification").
- **Risk levels and evidence**: Levels 1 to 3 and the gate of each
  acceptance criterion (decision 39, ADR 020); `complete` means every
  criterion `met` or `not_applicable` (decision 39 as amended by
  decision 45).
- **Merges**: only the owner initiates and authorises a merge, possibly
  through `scripts/merge-feature.sh` (decision 39 as amended by
  decision 45).
- **Agent skills**: audited, pinned, and project-local in
  `.agents/skills/`, guidance and never evidence (decision 38, ADR 019,
  ADR 023, the README of .agents/skills); a lesson plan selects
  `pbc-physics-teaching` or records why not (decision 44).
- **Lesson homes and addresses**: a Part B lesson lives in the strand of
  its primary subject, and every published URL is kept (Issue #676,
  decision B1 of 2026-12-05).
- **Method paths**: read in the order reasoning, law discovery,
  autonomous research, benchmarking, recommended and never required
  (decision 42 as amended by decision 45).
- **The site**: static, no accounts, no analytics or tracking, no backend
  or runtime secrets (decisions 4, 11, 13; "Non-goals").
- **Datasets**: the feasibility gate before any lesson commitment
  (decision 18); the project's measured datasets are published with a DOI
  before 1.0 (decision 45 (b), criterion 6).

## Project goal

Build **Physics by Construction**, a free, open-source, English-language
educational website that teaches physics by constructing it: every concept is
accompanied by runnable code, and learners construct models, analyse real
experiments, and verify what can actually be established, with Python, bounded
AI agents, and formal proofs in Lean 4 where they add scientific value.

Three scientific activities run through the content:

1. **Construct**: derive physical models, implement and compare numerical
   simulations.
2. **Investigate**: process genuine experimental measurements, quantify
   uncertainty, fit models, and design experiments.
3. **Verify**: check code, numerical results, scientific conclusions, and
   selected mathematical properties with Lean 4.

A real-data lesson follows one loop: start from an actual measurement or
calibrated observational product, disclose preprocessing and calibration,
construct a model, produce a scientifically informative comparison of
measurement and model, test discrepancies and uncertainty, and state exactly
what the evidence supports. A beautiful plot is a means to understanding, not
evidence by itself.

Why it matters: existing physics material is either prose-and-equations or
code-only. This site makes the assumptions, models, and claims of each lesson
explicit and machine-checkable, so a reader can reproduce every result,
interrogate it with agents, and, at the top of the path, see it proved.

Success for the project means a published static site with a complete,
CI-verified first mechanics course that already exercises all three pillars
(code, agents, Lean), and a repeatable workflow for growing the content.
Beyond that first release, success means lessons that are self-contained and
research-backed, and at least one lesson built on real measured data that has
passed the dataset feasibility gate described under "Data and persistence".

The long-term target is the reference curriculum of decision 23: eight
physics courses with genuine published lessons, two authentic measured-data
labs per course as a target that the dataset gate decides, four
physics-and-AI method paths with valid lessons, each ending in a capstone
that delivers a usable local software product (decision 42), and the formal-verification
strand, navigable from a course-first learning path, with every published
address intact. A curriculum is complete when the actual lesson inventory
reconciles to that set with substantive lessons, not placeholder cards.

## Target users

Primary user: **advanced self-directed learners**, including undergraduate and
graduate physics students, who already have both undergraduate-level physics
(classical mechanics, calculus, linear algebra) and solid programming skills.
Lessons do not re-teach either; they teach the combination: modelling,
numerical methods, experimental analysis, agentic experimentation, and formal
verification applied to physics. Each lesson is self-contained at its declared
prerequisite level: a reader with the stated prerequisites can follow the main
physical argument, derivations, worked examples, code, and figures without
leaving the site. Lessons do not assume advanced knowledge unnecessarily when
a concept can be explained clearly, and they offer optional deeper reading
rather than a beginner textbook.

Secondary roles:

- **University educator**: reuses published lessons in teaching through
  instructor packs (lecturer guide, objectives, prerequisites, assignment,
  rubric, reference solution, a no-AI pathway), cites the project, and gives
  feedback through Issues. Educators are an important audience, never a
  mailing list.
- **Maintainer/author** (the project owner, assisted by AI agents): writes and
  reviews lessons, operates CI, merges content.
- **Outside contributor**: proposes, assesses, or drafts content through
  GitHub Issues and reviewed pull requests (later phase, see MVP scope).

There are no administrator or signed-in learner roles.

## Primary use cases and journeys

1. **Follow the learning path.** A learner opens the site, sees the ordered
   path: physics courses organised by subject (classical mechanics first;
   then thermodynamics and statistical physics, waves and optics,
   electromagnetism, fluid dynamics, quantum physics, astrophysics with
   cosmology and relativity, and condensed matter and materials physics, as
   each gains a lesson), with AI-assisted research and formal verification
   exposed as cross-cutting methods through tags, related lessons, and
   cross-links rather than as physics subjects. A secondary view shows the
   four physics-and-AI method paths (since decision 42, in the reading
   order of decision 45: reliable scientific agents and experiment
   automation, physical model discovery through active experiments,
   reproducible research with agents, and scientific agent evaluation and
   improvement, under their existing stable keys and B-numbers) over the
   same lessons, never as duplicate pages.

   *Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* The method
   paths are read in the order of `site/curriculum.yaml`, the one reading
   route: reproducible research with agents comes before scientific agent
   evaluation and improvement, whose lessons build on it.

   Since decision 36 the same page is also the course atlas, and since
   decision 40 a two-layer navigation page: twelve sequence cards (the
   eight courses and the four method paths) and the lessons of the
   selected one, generated from the curriculum file and the lesson
   metadata, from which a learner reaches every published lesson with or
   without JavaScript.
   The learner picks a course, expands it, picks the next lesson, reads it,
   runs or inspects the code, works the exercises or plays with the
   interactive visualization, and moves on. The existing strand identifiers
   (`mechanics`, `agents-llm`, `agents-abm`, `lean`) and published URLs stay
   until an approved migration plan exists; new courses receive stable
   identifiers and route rules through an approved architecture decision.
2. **Run a lesson's experiment locally.** A learner clones the repository,
   installs the pinned Python environment, and re-runs any lesson's
   experiment with the exact commands the lesson gives, regenerating its
   numerical results and figures with identical results to those shown on
   the site; optionally, with the Lean toolchain, the learner checks the
   lesson's proofs. Neither activity requires rendering, rebuilding, or
   previewing the website (decision 33).
3. **Run an agent-driven experiment.** In the agents strand, a learner runs a
   provided LLM agent locally with their own API key; the agent proposes
   hypotheses, runs the lesson's simulation code, and reports results. A
   separate strand uses agent-based modelling (multi-agent simulations without
   LLMs) as a modelling technique.
4. **Read and check a formal proof.** In the Lean strand, a learner follows a
   proof of a physics result on the site, opens it in the Lean web editor or
   locally, and sees CI evidence that it compiles.
5. **Author a lesson** (maintainer): write a lesson in the repository's lesson
   format, add its code and tests (and Lean file if any), open a pull request,
   let CI execute the code and build the proofs, review, merge; the site
   republishes automatically.
6. **Propose new content** (later phase): an outside contributor or agent opens
   a GitHub Issue proposing a lesson; it is assessed, drafted, and merged via a
   reviewed pull request.
7. **Adaptive learning** (later phase): the site recommends the next lesson or
   extra exercises based on quiz/self-check results stored only in the
   learner's browser.
8. **Investigate a real measurement** (later phase): a learner opens a lab
   built on a real dataset, reads where the data came from and what was done
   to it, reproduces the measured-versus-model comparison and its residuals
   locally from a small committed sample or a documented download, and reads
   a plain-language statement of what the evidence supports. A no-LLM path
   always exists.
9. **Build a simulation with a coding agent** (later phase, optional): a
   learner drives a coding agent (for example Claude Code or Codex) on their
   own machine with their own account, from an approved physical
   specification to a tested Python simulation, under a sandbox, an
   allowlist, a budget, and their own review. The lesson teaches how to
   verify the agent's code, assumptions, and units.
10. **Go deeper** (any lesson): a learner who wants more follows a curated
    external reference placed at the relevant concept, with a short note on
    why it is worth visiting; the lesson's principal exercise never requires
    it.
11. **Teach with a lesson** (later phase): an educator downloads a published
    lesson's instructor pack, adapts it under the content licence, cites the
    project, and reports improvements through an Issue.
12. **Build and run a Part B capstone product** (later phase, decision 42):
    a learner with the path's declared prerequisites starts their own
    project from the pinned ACT workflow or the equivalent manual route and
    the path's version-pinned starter in this repository, builds the
    product (Autonomous Physics Lab, System Discovery Lab, Scientific Agent
    Testbench, or Scientific Research Workspace) on their own machine, runs
    it against the interactive deterministic simulator, recorded measured
    data, or, optionally, their own local instrument, and exports raw data,
    a report, and a reproducible evidence package. No hardware, paid model
    account, or hosted service is needed for any essential learning
    objective.

## MVP scope

The first usable release is a **thin vertical slice of all three pillars**:

- A small mechanics course of roughly 6 to 10 lessons with numerical
  simulations (for example kinematics, Newton's laws, projectile motion with
  drag, energy and momentum conservation, the harmonic oscillator, and the
  numerical integrators used to simulate them). Exact lesson list is decided
  during planning.
- At least one agents lesson: an LLM agent that designs and runs an
  experiment on one of the mechanics simulations, runnable locally with the
  learner's own API key.
- At least one agent-based-modelling lesson (multi-agent simulation without
  LLMs), or an explicit roadmap slot for it if it does not fit the first
  release.
- At least one Lean 4 + Mathlib lesson proving a physics result from the
  course (for example a kinematic identity or a conservation law for a simple
  system), with CI running `lake build`.
- Every lesson contains: clear explanation, explicit assumptions, worked
  examples, reproducible code, and exercises or an interactive visualization
  where useful.
- The site is published as a static site on GitHub Pages and rebuilt from
  `main` by CI.
- CI executes all lesson Python code and builds all Lean proofs on every pull
  request and on `main`; a lesson whose code fails or whose proof does not
  compile cannot be merged.
- A documented authoring workflow (lesson template, local verification
  command) so the maintainer and agents can add lessons consistently.
- A public repository with licenses: MIT for code, CC BY 4.0 for lesson text
  and figures.

Later phases (in scope for the project, out of scope for the MVP):

- Adaptive learning (browser-local, no accounts).
- GitHub Issue workflow for proposing, assessing, and drafting new content
  through reviewed pull requests, including agent-assisted drafting.
- The reference curriculum of decision 23: the remaining seven physics
  courses and the growth of mechanics to the slots the change request
  `docs/changes/final-curriculum.md` enumerates, including the
  fundamental and numerical additions of its revision 2 (rotational motion,
  thermodynamic cycles, acoustics, finite-volume methods, special
  relativity), the finite-element bridge from the finite-difference heat
  solver, and the three applied capstones of its revision 3 (thermal
  engineering of a hypothetical AI accelerator; adaptive phased-array beam
  steering; propagation of the 2025 Kamchatka tsunami), each the culminating
  application of its own course. Lessons are delivered in dependency order
  through independently verifiable features; there is no rule that a slot
  is a feature (decision 31).
- The four physics-and-AI method paths of decision 25, reusing the models
  and measured datasets of the physics courses, including the video
  reasoning and conservation-law discovery lessons of revision 2; since
  decision 42, 30 taught slots and four capstone products, with video
  inference, gravity discovery, and materials discovery as deliberate
  extensions.
- The Learning Path page redesign of decision 29, as its own feature before
  the bulk of the new lessons.
- Verification that scales with the curriculum (decision 30, delivered for
  pull requests as F61; its budget is the 20 minutes of decision 34).
- Clarity and usability of the published site: honest homepage narrative,
  a generated prerequisite graph, learning-path cards with a difficulty
  scale, a reusable lesson template, course navigation from one source of
  truth, a unified tested local-setup guide organised around running
  experiments, a glossary, self-hosted search.
- The research-backed editorial standard below, applied first as a pilot on
  the numerical-integrators lesson and one introductory mechanics lesson,
  then as lesson-by-lesson editorial and figure passes.
- The editorial voice of decision 32: an editorial style guide with
  before-and-after examples, a pilot on mechanics lessons 01 to 05 that a
  human approves before the voice reaches the rest of the curriculum, and
  the integration of the approved principles into the authoring guide, the
  lesson template, and a qualitative editorial review rubric.
- Learner instructions without a website build (decision 33): the public
  setup page, lesson footers, README, and the authoring templates that
  generate them give experiment-execution instructions, with a runnable
  entry point for every published lesson.
- The simplification of scientific verification, CI, and the agents' build
  obligations of decision 35, planned and critically reviewed before any
  change to what a push to `main` executes.
- The scientific atelier and the course atlas of decision 36: the visual
  direction, the homepage, the atlas at the existing path address, and
  the shared templates, delivered in bounded slices after one end-to-end
  preview of Home, the atlas, and one existing lesson, with the asset
  classes of decision 37 as amended by decision 41; the validated
  interactive pendulum is a separate later feature, no longer tied to the
  homepage (decision 40).
- The quieter site of decision 40: the four-item menu with the secondary
  pages in the footer, the two-layer course atlas, Home as a landing page
  with the hero, "Run the code" with three routes, the page "How we verify
  the science", the glossary in context, and the "Suggest an improvement"
  link on every lesson.
- The textbook layer of decision 43: introductions that open each course
  and method path like the first chapter of a textbook, the learning
  journey at the head of the course atlas and on About (since Issue #483
  on About only), and Home as an
  orientation for a first-time visitor, introduced in phases (set the
  standard on one Part A course and one Part B path; extend it per course
  once the course is content-stable; one review of the whole material as
  a book at the end), never as a rewrite of the published lessons.
- The governed visual agent skills of decision 38: audited, pinned,
  project-local skills for visual and scientific-illustration work, a
  project-owned scientific-visualization skill, and the planner,
  implementer, reviewer, and verification contract that makes their use
  traceable, piloted on bounded features before any wider adoption; since
  decision 44 also the project-owned Physics Teaching skill under the same
  contract.
- The risk-proportionate verification and review workflow of decision 39:
  three risk levels, an evidence lifecycle with per-criterion gates, a
  traceable chain of delta reviews for medium-risk changes, and owner
  approval that GitHub enforces at the merge, delivered as two bounded
  workflow features in strict order and evaluated on a pilot of features
  from existing artifacts.
- Trustworthy scientific coding: agent-assisted simulation development,
  independent code verification and review, a counterexample-hunting agent,
  further Lean proofs and local Lean exercises.
- Real experimental measurements: a dataset registry with a feasibility
  gate, shared experimental-methods and visualization foundations, and labs
  on measured data (candidates: gravitational-wave strain, a wave flume,
  optical diffraction, flow fields, microwave S-parameters), one lab at a
  time after a go decision.
- Instructor packs for published lessons.
- Open-source identity: discreet creator and JIDAI attribution, an About
  page, README and citation metadata, and contribution paths.
- Research capstones: autonomous experimental design, agent-assisted theorem
  proving, reproduction of an open physics paper, an optional local tutor.
  Since decision 42, autonomous experimental design and the reproduction
  of a paper are delivered through the Part B capstone products; the
  others are unchanged.

## Non-goals

- No user accounts, sign-in, or server-side learner data, now or in the
  adaptive-learning phase.
- No backend or runtime server: the site is static. LLM agents run on the
  learner's machine with the learner's credentials; the site never calls an
  LLM at runtime and never holds API keys. The Part B capstone products of
  decision 42 are local applications the learner runs; their upload or
  import, instrument control, and local interface belong to the learner's
  machine, not to the hosted site, and introduce no compulsory cloud
  deployment, user management, billing, or hosted service.
- No analytics, tracking, cookies, or third-party telemetry.
- No re-teaching of prerequisite physics or programming; the audience is
  advanced, and lessons may state prerequisites and link out instead. This
  does not license terse lessons: the concepts a lesson itself teaches are
  explained on the site, and a glossary defines assumed vocabulary concisely.
- No hosted or runtime LLM calls, no required model account, and no LLM
  tutor or chat on the site; any AI assistance is an optional local workflow.
- No marketing: no intrusive logos, banners, splash screens, mailing-list
  gates, lead forms, sponsor or endorsement claims, automated e-mail
  campaigns, or user-data harvesting. University adoption means teaching
  materials and feedback, not outreach campaigns.
- No repository transfer, no change of GitHub Pages URL, and no change of
  copyright or licence holders as a side effect of attribution or branding.
- No bundling of large or restricted datasets, photographs, or figures
  derived from restricted data into the repository or the site.
- No claim that a Lean proof establishes the physical accuracy of a
  measurement or the correctness of Python code, and no claim that every
  experiment has an LLM or Lean counterpart.
- No languages other than English.
- No in-browser Python execution (Pyodide) and no hosted notebook
  infrastructure for the MVP; links to external notebook services are allowed
  but not required.
- No formal verification of the Python simulation code itself; Lean proofs are
  about the physics models, not the programs.
- No certification, grading, or assessment that leaves the learner's browser.
- No mobile app.
- No lessons that build sensor experiments, record audio, collect classroom
  or smartphone data, control laboratory instruments remotely, or operate an
  autonomous physical laboratory. Measured-data labs analyse authentic,
  properly licensed, already-collected data; the acoustics lesson is
  numerical, and the video-reasoning lesson uses approved existing clips or
  reproducible generated clips, with no webcam, upload service, or
  device-control backend. *Bounded exception since decision 42:* the first
  two Part B capstones (the Autonomous Physics Lab and the System Discovery
  Lab) may control a learner's own low-voltage instrument locally, as an
  optional extension of the learner-run product, under the hardware rules
  of decision 42; buying hardware is never required, no autonomous mains
  voltage work or unrestricted actuation is included, and nothing of it
  reaches the site, the build, or CI. The rest of this non-goal stands.
- No standalone mathematics curriculum, no physics-informed machine-learning
  track, and no generic AI-engineering or machine-learning curriculum. The
  nuclear and particle, plasma, and geophysics and climate expansions are
  outside the core curriculum until a separate decision adds them.
- No applied capstone presented as a calibrated digital twin of real
  hardware, as a fabricated or validated device, or as an operational
  forecast: the accelerator model is a digital-twin-style teaching prototype
  with hypothetical loads, the phased-array model is an array-factor model
  and not a full-wave or metasurface design, and the tsunami model is
  teaching-scale and not for warning, inundation, or hazard forecasting.
  Part A's applied capstones are limited to the three the change request
  selects; no other Part A course adopts a capstone requirement. Part B's
  four method-path capstones of decision 42 are learner-run educational
  and experimental software products with documented operating limits,
  never certified laboratory instruments, and a capstone's hardware
  dataset is not a seventeenth designated lab.
- No heavyweight solver (CAD, meshing, finite-element, full-wave,
  geophysical, or high-performance computing packages) as a mandatory build
  or CI dependency; such tools are optional local comparators.
- No stock, hand-copied, or externally hosted images anywhere on the site;
  every lesson preview derives from a verified generated figure or a
  repository-generated conceptual fallback (the F63 contract). The earlier
  blanket exclusion of decorative imagery and animation (this non-goal
  before decision 37, and the out-of-scope lines of F44 and F64) is
  superseded by the asset classes of decision 37, as amended by decision
  41: interface artwork on non-lesson pages (computed, authored, or made
  with an image model, as SVG or committed raster, with its provenance
  registered), conceptual illustrations in lessons, and animations are
  allowed where those decisions say, and nothing visual is added to a
  lesson for decoration's own sake, presented anywhere as a scientific
  evidence claim it cannot support, or made a mandatory element of every
  lesson.
- No new frontend framework, Node or JavaScript bundler, second site
  generator, KaTeX or other equation renderer in place of native MathML,
  backend, authentication, hosting migration, runtime service, or paid
  model or API requirement for the atelier, the atlas, or the visual
  skills; no CAD or parametric-modelling tool (FreeCAD, OpenSCAD) as a
  skill or dependency; no routine animation rendering in CI; no generated
  image as the only navigation surface of the atlas or the hero (every
  link is an HTML link); no browser storage for the atlas's controls or
  the hero's variant; no experiment gallery, empty or linking to
  experiments that do not exist, before enough real browser experiments
  exist; no JavaScript physics simulation on the homepage that the build
  did not verify.
- No measurement of which hero headline or hero image works better (it
  would need a collector), and no form on the site that creates GitHub issues for a
  visitor without a GitHub account (it would need a server and a stored
  credential); the latter stays an open decision of the owner (question
  16).
- No editorial voice imposed as a uniform register: no rewrite of the
  whole curriculum in one feature, no conversational or informal tone
  forced on every lesson, no artificially added jokes or anecdotes, no
  identical narrative structure for every lesson, no rigid narrative
  template, no mandatory additional editorial agent, no relaxation of
  scientific standards, and no optimisation against AI-content detectors.
  The editorial voice replaces no part of the verification pipeline.
- No instruction to a learner, contributor, author, or developer in
  maintained documentation to rebuild or preview the website locally, and
  no relocation of such instructions to contributor documentation.
  Technical references to internal build behaviour, script names,
  architecture, and verification evidence may remain.
- No automatic scheduled full verification audit (nightly, weekly, or
  rotating), no new sharding mechanism, and no substantial verification
  infrastructure without separate evidence and explicit owner approval.
- No removal of the internal CI site build, the deployment of the verified
  artifact, provenance, accessibility, scientific checks, or the ability
  to run complete verification, under any verification simplification.
- No weakening of the digest, selection, base provenance, build,
  deployment, or determinism guarantees, of the complete CI run on every
  pull request and push, or of independent review by a different model,
  for the sake of lead time; no new mandatory agent and no new mandatory
  reporting gate in the feature workflow; and no workflow rule that an
  agent can satisfy with its own assertion of the owner's approval
  (decision 39).

## UX expectations

- Static, fast, readable pages; works without JavaScript for all text, code,
  equations, diagrams, proof explanations, and static figures. JavaScript is
  required only for optional enhancements (interactive visualizations,
  self-checks, self-hosted search), each of which must degrade gracefully
  (static figure, plain exercise, or navigational fallback when scripts are
  unavailable). Heavy interactive visuals load only when needed and within a
  page payload budget the planner sets.
- Responsive layout usable on phone, tablet, and desktop.
- Accessibility target: WCAG 2.1 AA for site chrome and lesson content;
  equations are rendered with accessible markup; figures have alt text.
- A visible learning path with ordering, difficulty, and prerequisites per
  lesson, so learners always know where they are and what comes next.
- Learning Path page: since decision 40 the page at the existing path
  address is the two-layer course atlas of the bullet "Course atlas"
  below, which replaces the earlier course index with its expandable
  lesson cards, method-path view, filters, and optional dependency-map
  disclosure. What stays: a calm, course-first page generated from the
  validated lesson front matter and the curriculum file, with no second
  hand-maintained catalogue; native, accessible progressive disclosure
  reachable without JavaScript; a planned lesson visibly distinguished
  and never shown as published; every existing link, bookmark, and anchor
  valid; the responsive, accessibility, payload, and determinism rules of
  this section; no frontend framework. Prerequisites are shown on each
  lesson page; the prerequisite data, its generation code where it has
  other consumers, and its checks stay; site-wide search stays available.
  A dedicated dependency visualisation elsewhere is possible later, as its
  own decision, and is not added now.
- Visual direction, the scientific atelier (decision 36): every page has
  the quality of a carefully designed scientific publication with optional
  interactive experiments: warm paper-white backgrounds, nearly black
  text, cobalt blue and vermilion accents, elegant serif headings,
  readable body typography, precise monospaced annotations, thin rules,
  and generous whitespace. The direction is implemented with scoped CSS
  and shared templates and includes on the existing Quarto site, with
  self-hosted fonts whose licences are recorded, within the existing
  payload budgets measured for the complete initial page and the atlas
  enhancement, meeting WCAG 2.1 AA and the 320 CSS px reflow rule, with
  visible keyboard focus and respect for reduced motion. The mockups that
  chose the direction are visual references, not curriculum data or
  validated figures; the owner reviews a rendered preview of Home, the
  atlas, and one existing lesson at desktop, tablet, and phone widths
  before final visual acceptance.
- Visual asset classes (decision 37, amended by decision 41): every visual
  on the site belongs to one of three classes, decided by what it claims,
  not by the page alone.
  *A. Scientific results and evidence* (plots, simulations, measurements,
  scientific comparisons, and any figure presented as one) keep the
  reproducible generation and the verification of this document on every
  page that shows them, including Home and the page "How we verify the
  science"; the rules under "Scientifically faithful figures" and the F63
  preview contract are unchanged.
  *B. Explanations in lessons* (conceptual illustrations that teach a
  physical relationship) represent that relationship correctly, are not
  presented as numerical or experimental results, are generated by
  repository code or authored as committed SVG, and keep the existing
  scientific and editorial review; they are allowed in lessons when they
  genuinely improve understanding.
  *C. Interface artwork* (visual identity, navigation, atmosphere) is
  allowed in the site chrome and on non-lesson pages: Home and its hero,
  the course atlas, course and method-path introductions, module and
  capstone openings, About, and
  other informational pages. It may be computed, stylised, abstract,
  symbolic, authored, or made with an image model, as SVG or as a
  committed raster file (WebP, PNG), and needs no numerical simulation,
  scientific validation, physical fidelity, diagnostic plate, visible
  disclaimer, or generating script; scientific fidelity stays welcome
  where it fits. It is never placed in a lesson, never presented as a
  verified result, and fabricates no measurement, equation, or evidence:
  it carries no formula, number, or text in its pixels (text is set as
  HTML), and decorative connections between subjects do not imply
  prerequisites or scientific relationships the curriculum does not
  hold. It keeps its provenance (origin: a script, an author, or an image
  model with its prompt and date; a licence or terms that permit
  publication, except for the Home hero files that `site/hero.yaml`
  declares, which carry no licence or terms entry (owner's decision of
  2026-11-12 on Issue #487, ADR 021 decision 2 as amended), the published
  hero image being under the site's content licence, CC BY 4.0 (owner's
  decision of 2026-11-13, https://github.com/taspinar/physics-by-construction/issues/487#issuecomment-6860915639); the hash of
  its master) in the repository's provenance register, alt text or an empty alternative where it is purely
  decorative, and the payload budgets; stock, hand-copied, and externally
  hosted images stay excluded. Interface artwork may be adapted, cropped,
  restyled, or replaced for visual quality without a new requirement
  change, as long as these rules hold.
  An animation is allowed in any class when it is pedagogically or
  visually justified, accessible, and accompanied by a meaningful static
  alternative: it starts paused or respects the reduced-motion
  preference, has play, pause, and reset controls with units and
  sensible parameter limits where it has parameters, and is never
  mandatory for a lesson. No mockup equation, plot, or illustrated
  measurement ships as verified science.
- Site navigation (decision 40, amended by decision 43): a shared header with a small project
  mark, a primary menu of exactly four items (Home, Course Atlas, About,
  and the Start learning button), and the site search; a footer with
  attribution, licences, and the secondary pages (Run the code, Glossary,
  Scientific evidence, For educators, Contribute, Source), with no link
  shown twice. Below 640 CSS px (the owner's decision of 2026-11-10,
  round 2 of the Home feature) the header is one compact line, the mark,
  the site name shortened visually to "PBC" with the full name as the home
  link's accessible name, the search control, and a menu toggle; the four
  items are in a native menu that is usable by touch and keyboard, named,
  with its open or closed state exposed, closed by Escape, and reachable
  without a script (the menu then stands open). Nothing in the header
  overlaps at 200 % text. Every page stays reachable and every existing address
  valid. About states plainly who makes PBC, why it exists, who it is
  for, and, since decision 43, its mission and educational philosophy;
  it keeps the attribution to JIDAI and Ahmet Taspinar, describes the
  eight courses and four method paths rather than one ascending path,
  with the Part A and Part B text from the one source of the learning
  journey, and refers to "How we verify the science" for how results are
  verified instead of repeating it.
  "Run the code" (the setup page, address unchanged) opens with three
  routes (run a simulation, replay an AI experiment, verify a formal
  proof) before the shared installation. A page "How we verify the
  science" explains the four claim types with worked examples from
  published lessons, whose targets the build checks, and leads to the
  generated Evidence map.
- Home page (decision 36, amended by decisions 40 and 43): a landing page
  that orients a first-time visitor: what PBC is, how physics is learned
  here, what a visitor can learn, and where to begin. It opens with a
  hero: the owner's headline and subtext
  copy, held as data in one file and never written on the page. Since the
  owner's decision of 2026-11-10 (round 2 of the Home feature) the text is
  one fixed headline and one fixed subtext, the same with and without
  scripts and after a reload, with one `<h1>` that does not change after
  load; no text is chosen at random, and the earlier headline and subtext
  variants stay in the data file as an unused editorial reference (before
  that decision a pair was shown at random per visit by a small module,
  with a fixed default pair in the HTML and a parameter that forced one).
  Beside the text the hero
  image. Since decision 43 the hero image is one of a small set of
  existing Part A illustrations, interface artwork of decision 41
  already in the provenance register, each made at hero size from its
  master: the double pendulum (classical mechanics), the vortex street
  (fluid dynamics), the hot and cold gas (thermodynamics), and the
  exoplanet transit (astrophysics); the owner may still change the set
  when the Home feature starts. The double pendulum is the one fixed
  default in the HTML; a small script picks one image at random per
  visit, independently of the headline pair, before the image is
  requested; a parameter forces one for tests; no storage, no request,
  no animation, and no measurement of which works better. Every image
  has its own alt text, its own registration, and its own test, and none
  is presented as a verified result. (Since Issues #482 and #487, 2026-11-11 and
  2026-11-12: the hero image is one illustration, the owner's double
  pendulum, as derived WebP files at three widths with `srcset`; no
  script, no parameter, and no default to swap; its register entry
  carries no licence field, and it is under the site's content licence,
  CC BY 4.0, the owner's decision of 2026-11-13.) The hero replaces the
  opening "Build a world. See if it obeys physics." and the verified
  double-pendulum opening figure; that figure's implementation, energy
  check, and provenance stay and may be reused in the classical mechanics
  course or on "How we verify the science". The copy follows the order
  identity, educational philosophy (how physics is learned here: building
  models, predicting, measuring, interpreting), the curriculum (Part A
  and Part B), and integrity last, with no sentence limit. "What you can
  learn" explains the educational content and learning outcomes, not a
  selection of lessons: a coherent explanation of Part A (computational
  physics) and Part B (AI for physics), how they relate, and what a
  learner learns, from the one source of the learning journey. It may
  show one carefully selected, representative published lesson from each
  part, chosen by the owner for its educational and illustrative value
  and named in the Home copy file; each reference resolves through the
  curriculum file and the lesson metadata and is validated against the
  published lessons at build time. Examples are omitted when they add
  little or clutter the section; the selection mechanism never dictates
  the narrative. Home does not repeat the atlas's per-course overview.
  The first step is two distinct actions, the same destinations on Home
  and in the header: the Course Atlas (primary on Home) and the first
  lesson of Part A (secondary); their labels are settled in the Home
  feature, and the header keeps its four items of "Site navigation" (the
  Course Atlas menu link and the Start learning button). The hero is
  responsive and content-first: on desktop the identity message and
  both actions are visible without scrolling; on a phone the identity
  message and the primary action are, and the secondary action should
  be but may fall just below the fold on smaller screens; the hero image
  is not weakened (shrunk, cropped, hidden) to satisfy a rigid
  above-the-fold rule: it is in view on desktops and tablets, and at 390
  by 844 CSS px a substantial, recognisable part of it is above the fold
  (at least 40 % of its height; a few pixels do not count), and on the
  smallest phones (360 by 640, 320 by 568) it may follow the actions below
  the fold, whole and unshrunk (the owner's decisions of 2026-11-10,
  Issue #462); the identity message and the primary action are in view
  down to 320 by 568, with a reasonable margin above the fold, by the
  compact header and the natural document flow of the hero, without
  shrinking the headline for the image's sake. The layout is validated at representative desktop
  and phone sizes, including small phones and increased text scaling,
  with readability, accessibility, and visual quality before any
  pixel rule, and the owner approves the hero on the rendered page. The
  section "From a question to a working model"
  stays absent and is not replaced by a renamed teaching formula. No fake
  metrics, testimonials, or inferred learner progress. Since the owner's
  copy of 2026-11-11 (Issue #481) the hero's subtext and the copy after the
  hero are the owner's fixed text, held in the data files: "What is
  Physics by Construction?" (without the canonical attribution, which
  About and the footer carry, and with the one link to About), "Build.
  Experiment. Understand.", "From computational physics to artificial
  intelligence" (in place of "What you can learn": Part A, Part B, and the
  transition "First understand the physics. Then challenge the AI.", each
  from the Home copy file), and "How we verify what we teach" (in place of
  "How the results are kept honest"), the quietest section. Home shows no
  example lesson (the representative lesson per part above is withdrawn:
  lesson discovery belongs to the Course Atlas); after Part A the eight
  course subjects are named compactly from the curriculum, a course without
  a published lesson marked as planned. Since the owner's decision of
  2026-11-11 on Issue #482 the hero image is one illustration, the vortex
  street of fluid dynamics, derived from its registered master as a
  mirrored (the flow from right to left, the cylinder toward the right),
  edge-faded 2:1 band at three widths, in the HTML as one image with no
  script and no parameter (the random choice among four images is
  withdrawn): from 992 CSS px it is the ground of the hero at 78 % of its
  width with the headline, the subtext, and the actions over the faint end
  of its trail, the text's contrast measured on the render; below that
  the copy, the actions, and then the image at the full width of the
  column. Static only, no new dependency; no visible rectangular boundary;
  one hero file requested per load, sized for the viewport; the
  above-the-fold rule above stands. Since the owner's request of 2026-11-12
  on Issue #487 the hero image is the owner's own illustration of a double
  pendulum, a dotted trace with a dashed curve, and a ball in a glowing
  well, in place of the vortex street (an illustration, not a result;
  registered as a derived raster from the owner's master by its author and
  date, with no statement of how it was made); from 992 CSS px it runs
  from the left edge of the content column to the right edge of the
  viewport, wider than before, and under the copy it is lifted toward the
  paper by what the text's contrast needs, measured on the render as
  before; the rest stands.
- Course atlas (decision 36, amended by decisions 40 and 43), at the existing path
  address with "Course Atlas" as its display label and every existing
  anchor and bookmark valid (`#<course-id>` and `#<path-id>` open their
  sequence): a two-layer navigation page. Since decision 43 it offers,
  before the cards, the learning journey (behind a native disclosure that is
  closed at load, with its summary line always visible; the owner's decision
  of 2026-11-09 clarifies the earlier wording "opens with") from computational physics
  to AI-supported scientific investigation, from the one source of the
  Part A and Part B text that About also uses: how Part A leads to Part
  B, the expected background, that a route needs only its stated
  prerequisites, how a capstone fits, and the difference between
  numerical evidence, empirical evidence, and formal proof, without
  implying that an AI result is a discovery. Twelve sequence cards, the
  eight Part A courses and the four Part B method paths, each with an
  illustration (interface artwork of decision 41), its title, its count
  of published lessons, and the learner's progress; beside them the panel
  of the one selected sequence, with a larger illustration, a one-line
  description from the atlas manifest, its published and planned counts,
  and its lesson rows (label, title, and only the marks that matter:
  measured-data lab, capstone, Lean). A smaller entry holds the Lean
  lessons without a curriculum slot. On a phone the same structure is an
  accordion with the open panel under its card. It is built from native
  disclosures that open one sequence at a time without scripts; a small
  dependency-free module lets the address follow the open sequence; no
  storage and no request. Every published lesson is reachable without
  JavaScript and by keyboard alone, with visible focus and a semantic
  textual equivalent; published and planned lessons are distinguishable
  without colour alone, and a planned slot is never a lesson link and
  never counted as published. A published capstone is shown as published
  with a link to its lesson (the thermal T11 and the phased-array EM9 at
  the time of this change; the thermal project is a hypothetical
  accelerator, not a named commercial chip); a capstone that has no lesson
  yet (the tsunami FL10 at that time) is shown as planned with the
  roadmap's description from the atlas manifest. The concept map with its three edge
  types, its legend and modes, the Lean and method view bands, the
  standalone concept, method-path, and methods sections, the filters, the
  dependency-map disclosure, and the lesson previews leave the atlas (the
  previews stay on course pages and Home). The three relationship types
  (conceptual connection with its rationale, prerequisite from the
  existing data, capstone membership) stay in the manifest and on the
  lesson pages, with their checks, and are never invented for a planned
  lesson. The existing progress and recommendation behaviour keeps its
  contract.

  *Note of Issue #483 (2026-11-11, the owner's redesign decision; ADR 021
  decision 3 as amended that day).* The two-layer layout is reversed: every
  sequence expands inline beneath its own row on every viewport, none open
  at load, one open at most, without a sticky panel; the learning journey
  leaves the atlas (About keeps its Part A and Part B text), replaced by the
  owner's subtitle, two fixed paragraphs, and three derived figures (the
  courses, the method paths, the published lessons); the rows show the
  difficulty of the front matter and the marks in words, a planned lesson
  stays no link; the open sequence links its introduction before its
  lessons; "Your progress" keeps its anchor, storage, and clear control with
  a compact presentation, and "How the lessons work" keeps the anchors of
  the difficulty, the methods, and the order. Everything else of this bullet
  stands.
- Shared templates (decision 36, amended by decision 43): course and
  method-path introductions and module openings with one
  relevant illustration (interface artwork or a scientific figure of
  decision 41), an introduction, prerequisites, and a
  compact lesson list, reusing existing course sections and adding routes
  only for a clear purpose within the migration plan. Since decision 43
  each course and method path opens with an introduction that reads like
  the first chapter of a textbook: why the subject matters, its central
  questions, what the reader learns, why the lessons come in this order,
  which method (numerical experiment or AI) is used and why, the capstone
  as the culmination, what comes next, and the prerequisites, linked and
  not copied. Its editorial text is held in one data file per sequence;
  the lessons, prerequisites, counts, the capstone, and published or
  planned state come from the curriculum file and the front matter, with
  no second lesson list. It is linked from the atlas panel and from the
  lesson header; a reference that does not resolve fails the build; a
  planned lesson is not a link and is not counted; the page is complete
  without scripts, readable at 320 CSS px, and found by the site search;
  every lesson address, bookmark, and the learner state stay unchanged.
  Transitions between lessons are written only in new or revised lessons,
  never as a boilerplate paragraph on every page. The editorial guide
  gains a short section on the editorial rules for pages that are not
  lessons. The shared templates also cover lessons with a
  calm reading column of appropriate line length, a table of contents,
  legible code and MathML, larger figures where useful, the current
  prerequisites, and previous and next navigation, preserving section
  identifiers, claims, calculations, results, references, and experiment
  commands; capstones with a strong project opening and a spacious model
  and results presentation, where dark navy may frame visualizations
  while instructions stay readable, and where a standalone interactive
  lab is separately scoped additional functionality; About and
  supporting pages in the same language with the glossary, evidence map,
  setup, contribution, search, and licence access preserved (from the
  footer, decision 40). In "Before you begin", each outside prerequisite
  that has a glossary entry shows its short definition on demand without a
  script, from the glossary file, with a link to the glossary page. Every
  published lesson ends with a discreet "Suggest an improvement" link to
  the matching GitHub issue forms (scientific correction, report a
  problem, propose a change) with the lesson's address pre-filled; it
  needs a GitHub account, issues are public, and the Contribute page says
  so and offers the same links. The
  redesign is presentation and navigation, not a curriculum rewrite:
  lesson text, scientific code, computed values, units, reference keys,
  and claims change only through a separate reviewed change, and no
  "Observe, Predict, Build, Explain" or other narrative structure is
  imposed on lessons; the editorial programme of decision 32 is
  coordinated with, not merged into, the redesign. Lesson rows reuse the
  F63 previews; atlas and hero artwork is a distinct asset class, not a
  replacement for them.
- Consistent lesson structure: explanation, assumptions, worked examples, code,
  exercises/visualizations, and a "Run this experiment" section (or an
  equivalently clear label) pointing at the exact files, source revision,
  and commands that regenerate the lesson's numerical results and figures
  without generating HTML. Where a lesson's runnable experiment exists only
  in the cells of its page, the lesson provides a runnable entry point, a
  script or notebook that calls the authoritative lesson implementation,
  without duplicating scientific logic.
- Learner setup around experiments: the public setup page describes the
  repository clone or download, the pinned Python environment, and the
  experiment commands; the optional Lean setup for checking proofs and
  exercises is clearly separated from the Python-only path; replaying a
  recorded agent experiment is distinguished from a live provider call,
  which requires explicitly documented credentials and dependencies, so
  that ordinary reproduction never calls a paid model. A Python learner
  needs no elan, Mathlib, browser-test installation, workflow tooling, or
  LLM credential unless the activity they chose needs it. The full
  verification pipeline, Quarto rendering, and the website preview are
  not presented as learner setup.
- Editorial voice: a recognisable authorial voice that combines the
  curiosity and accessibility of a personal technical blog, the
  mathematical rigour of a university-level textbook, and the
  reproducibility and verification standards of this project. The style
  guide gives principles for lesson openings, intuition, derivations,
  computational experiments, the interpretation of results, transitions,
  and conclusions, with before-and-after examples drawn from existing
  lessons and from the author's earlier articles at ataspinar.com, and
  names the recurring faults to remove: boilerplate introductions,
  repetition, needlessly defensive wording, monotonous sentence structure,
  and conclusions that do not interpret the significance of a result.
  Lessons keep structures and narratives appropriate to their subject.
  Editorial review is qualitative, naming specific weaknesses with
  evidence and actionable feedback, never only a score. No scientific
  claim, result, formula, or verified artifact changes for a stylistic
  reason; the required section identifiers, lesson contracts, and
  verification guarantees stay.
- Progressive depth, self-contained: for each major concept a lesson gives the
  physical question and why it matters, the core explanation on the site
  (intuition, definitions, assumptions, essential derivation steps, units,
  limits of applicability), a worked example that bridges the mathematics to
  the specific code (state variables, update order, tests, observable
  results), an interpretation of what each figure or table means, and one
  concise self-check. The depth of each layer follows intellectual
  difficulty, not a word count, and short lessons do not need every section.
- Purposeful external references: an external link is an optional depth path
  at the relevant concept, never a substitute for a missing core explanation.
  Every proposed link is researched at edit time (at least two candidate
  sources compared where practical, the passages opened and read, the exact
  method variant and notation checked, access and stable section URL
  verified) and its selection evidence recorded (concept, URL, author or
  publisher, section, pedagogical role, statement checked, alternatives,
  last-checked date, licence concerns). No automatic linking of technical
  nouns, no link quotas, no paywalled or sign-in-only core references, no
  "click here" link text, no rehosted third-party diagrams without permission.
- Scientifically faithful figures: every scientific figure or animation
  (classes A and B of decision 41) states its source status (measured, calibrated, processed, simulated, or conceptual),
  has labelled axes with units, a legend, a caption that answers what the
  experiment or simulation showed, and, where relevant, measured-versus-model
  panels with residuals or uncertainties. Colour scales are accessible and do
  not conceal sign; false-colour images are never presented as natural
  colour; smoothed or interpolated data is never presented as raw. Every
  animation has a static keyframe, and browser interactions cannot alter the
  claimed observed values. Numeric outputs appear as tables with units and a
  plain-English interpretation, not console dumps.
- Typed claims: each scientific claim is marked as observational,
  experimentally supported, numerically verified, or a formal theorem, with
  its declared scope.
- Lesson navigation, course membership, and prerequisite data come from one
  source of truth; a lab belongs to one primary physics course and links to
  its AI, experimental, and Lean extensions instead of being duplicated.
- Identity: Physics by Construction is the brand, heading, and focus of every
  page. Creator and JIDAI attribution is discreet and consistent (one
  canonical description for home, footer, About, README, instructor packs,
  and citation metadata), stays legible on mobile and without JavaScript,
  and is not repeated in every lesson.
- Code shown on the site is the code that CI ran (no hand-copied snippets that
  can drift), and figures on the site are the figures that code produced.
  *Amended by decision 44 (2026-11-13):* exact source fragments stay the
  default; a derived signature generated from the source, or simplified
  teaching code that CI executes exactly as shown and checks, is allowed
  where it demonstrably clarifies, as that decision states.
- Lean proofs are displayed with syntax highlighting and link to the Lean web
  editor or the repository file for exploration.
- Exercises provide self-check answers or solutions on the page.
- Reading experience targets, to be verified by CI where practical: pages
  render without layout shift on figure load, and the site builds deterministic
  output.

## Data and persistence

- The repository is the single source of truth: lessons, code, tests, Lean
  sources, figures (or the code that generates them), and site configuration.
- Published site data is the static build output; it holds no learner data.
- Learner state (progress, quiz results, adaptive recommendations) exists only
  in the learner's browser (local storage) and only once the adaptive-learning
  phase lands. It is never transmitted. Clearing browser data clears it;
  no recovery is offered.
- Reproducibility requires pinned toolchains: Python version and dependency
  lock file, Lean toolchain and Mathlib version pinned per release, and any
  JavaScript dependencies locked.
- Generated artifacts (figures, simulation outputs used in lessons) are either
  regenerated by CI at build time or committed alongside the code that
  produced them with a check that they are up to date; the planner chooses.
- Retention: Git history is the retention policy; nothing else is stored.
- Real datasets are inputs, not generated artifacts. Before a dataset is
  committed to in a lesson it passes a feasibility gate: an actual small file
  has been inspected, its schema, units, calibration, and time coverage
  validated, one reproducible scientifically meaningful plot produced, its
  provenance and rights established, and its download, build, and site
  payload sizes estimated. A catalogue entry is not a validated lab.
- Every dataset a lesson uses has a metadata card: source DOI or URL,
  creator, licence or permission status (including redistribution of subsets
  and of derived figures), measurement type (raw, processed, calibrated,
  modelled reference, or synthetic test, assigned per data artifact),
  calibration details, version, units, cadence, access method, documented
  uncertainty, and checksum where available. A public download is not
  automatically licensed for redistribution.
- A small, version-pinned, rights-cleared sample may be committed at a
  declared location with its metadata card, under a size cap the planner
  sets; tests parse it and assert field names, shapes, units, masks, and
  cadence. Large or restricted datasets are never committed; learners fetch
  them locally with versioned, tested instructions, and the site links to the
  original data when redistribution is not allowed.
- The curated external-reference register (selection evidence per link) lives
  in the repository as a small maintainable file or lesson-level notes.
- The course atlas has one source of truth and one small addition: course,
  path, and slot information comes from `site/curriculum.yaml`, and
  publication state, titles, prerequisites, and canonical URLs from the
  current lesson metadata; a small validated map manifest holds only what
  those do not represent (concept identifiers, display placement,
  concept-to-slot associations, curated conceptual connections with
  their rationale, and, since decision 40, the one-line description and
  illustration of each sequence; the curriculum file gains no
  description field). The hero's headline and subtext live in one data
  file, never on a page (since 2026-11-10 one fixed pair, with the earlier
  variants kept in the same file as an unused reference). Since decision 43 the editorial text of each
  course and method-path introduction lives in one data file per sequence
  beside the atlas manifest, and the Part A and Part B text of the
  learning journey in one source used by About (since Issue #483 the
  atlas no longer shows it; its exact
  location is the planner's, the recommendation being beside the atlas
  manifest and validated like it); these hold prose only, never a lesson
  list, count, or publication state. Every course, path, slot, and lesson reference in it
  resolves, concept membership is never inferred from lesson titles
  alone, and no second hand-written lesson catalogue exists.
- Visual and scientific-illustration assets keep their sources: a
  conceptual diagram, a scientific figure, or an animation has its source
  in the repository (the generating code, or, for conceptual
  illustrations, an authored SVG with its author and licence recorded),
  with the figure's data and seeds where applicable, and the completion
  evidence of the feature links the rendered or generated artifact to
  that source. Interface artwork (decision 41) may instead be a committed
  derived raster file (WebP preferred), registered in the provenance
  register with its origin (script, author, or image model with prompt
  and date), licence (none for the Home hero files that `site/hero.yaml`
  declares, which are under the site's content licence, CC BY 4.0: the
  owner's decisions of 2026-11-12 and 2026-11-13 on Issue #487), and the
  hash of its master; its generating script
  is committed where one exists and is not required. The
  committed-artifact check admits such a file only through its register
  entry, as it admits a registered SVG; large masters, intermediates, and
  option boards are not committed.
- Measured-data target: every mature physics course aims at two designated
  authentic-data labs, sixteen in all, as a curricular target that the
  feasibility gate decides case by case; a course may launch with
  simulations first, and no dataset is accepted because the curriculum names
  it. An applied capstone's comparison with historical observations (for
  the tsunami capstone, DART station records and bathymetry) passes the
  same gate before publication and is a validation component of the
  capstone, not a seventeenth designated lab; the capstone's simulation and
  benchmark core does not depend on that approval and is published as
  clearly simulated until it is granted.
- Part B execution modes (decision 42) are kept distinct in data and in
  claims: interactive deterministic simulation (new experiments, hidden
  systems, active selection, and full assessment without equipment);
  recorded measured data (real noise and reproducible analysis, never
  represented as a new physical experiment); and optional live hardware
  (new local measurements, varying results with declared tolerances and
  uncertainty). A live run records device, calibration, configuration,
  timestamps, units, processing, and operating conditions; captured data
  pass the existing provenance, licensing, and feasibility review before
  anything derived from them is published. Experimental outputs of local
  products are distinct from the deterministic published lesson
  artifacts, and no global reproducibility tolerance is introduced for
  live measurements.
- The capstone evidence contract (decision 42) extends the existing
  protocols only where the products need it, after a pilot on one
  existing task: task, hypothesis, assumptions, protocol version, dataset
  split, seeds, budgets, code and configuration identities, and
  environment; per-attempt status, failure diagnostics, artifact
  references, and links to prior attempts; evaluator-computed correctness
  and performance kept apart from candidate-reported diagnostics;
  claim-to-run and claim-to-source links with an evidence status
  (completed, failed, inconclusive, not evaluated, or independently
  checked) and scope; and a frozen selected candidate with a versioned
  final evaluation whose feedback never tunes that candidate. A digest
  establishes identity, not scientific truth.

## Authentication and authorization

- Learners: none. The site is anonymous and public.
- Maintainers and contributors: GitHub repository permissions. `main` is
  protected; changes land via pull requests with passing CI. Outside
  contributions arrive as Issues and pull requests under the repository's
  CODEOWNERS and review rules.
- Owner approval of a Level 3 change and of a lowered risk level
  (decision 39): a second GitHub identity, held only by the owner and
  never used by an agent, gives an approving review of the pull request;
  the ruleset of `main` requires a code-owner review, and `CODEOWNERS`
  assigns the protected paths of `guardrails.conf` to that identity, so
  GitHub itself refuses the merge without it. The agent's `gh` login is
  the owner's account, so nothing that login writes (a comment, a review,
  a file, a flag, or a statement in chat) is proof of the owner's
  approval. The owner creates the identity, grants it access, and changes
  the ruleset and `CODEOWNERS`; an agent never changes repository
  settings or creates accounts.
- CI: GitHub Actions deploys to GitHub Pages using the workflow's own
  short-lived token with least-privilege permissions; no long-lived deploy
  credentials.
- LLM credentials: never stored in the repository or in CI for the MVP.
  Learners supply their own API key locally for agent lessons. The
  content-drafting workflow holds no LLM API key as a GitHub secret either:
  drafting runs on the maintainer's machine (ADR 006).
- Coding-agent and Lean-generation exercises use the learner's own accounts
  and credentials on the learner's machine; none is required to read, build,
  or reproduce any lesson. No paid-model token or secret appears in static
  web assets or CI.

## External integrations

- **GitHub**: repository, Issues, pull requests, Actions (CI and deployment),
  Pages (hosting). Required.
- **Lean 4 toolchain and Mathlib**: fetched in CI for proof checking. Required.
- **Python ecosystem** (scientific stack, exact packages chosen in planning):
  fetched in CI and by learners locally. Required.
- **LLM provider API** (for agent lessons): used only on learners' machines
  with their own keys. Lesson code should isolate the provider behind a thin
  interface so switching providers is cheap; the default live provider is
  OpenAI, as an optional dependency (settled in F09). Not a site dependency.
  The required route of every Part B lesson and capstone needs no model
  (decision 42): a deterministic scripted baseline and recorded replay
  traces; a live provider and a local open-weights model are both optional
  behind the same interface.
- **Agentic Coding Template (ACT)** (`taspinar/agentic-coding-template`):
  the guided development workflow a learner may use to build a Part B
  capstone product, at a pinned, demonstrated version, with an equivalent
  manual route; only the commands a learner needs are documented, no
  unimplemented ACT capability is assumed, and ACT support work PBC would
  need is scoped separately. A learner-side tool, not a site, build, or CI
  dependency, and never evidence of scientific truth.
- **Instrument drivers and measurement frameworks** (decision 42): optional
  local dependencies of the first two capstone products, never required by
  the site, the build, or ordinary CI; no device is selected from a product
  description alone, and real hardware support is labelled demonstrated
  only after a physical pilot.
- **External scientific-agent and research repositories** (the candidates
  of the change request's section 10, such as AI-Scientist, Agent
  Laboratory, Robin, Aviary, PaperQA, Bluesky, Bluesky Adaptive, QCoDeS,
  PySINDy, PySR, Jobflow, Atomate2, R&D-Agent, ShinkaEvolve): guidance for
  the planner, not mandatory dependencies or mandatory comparisons. Any
  actual reuse is selective: a pinned version, inspected licences and
  dependencies, preserved citation and attribution, and no assumption
  that a wrapper's licence grants rights to datasets, papers, model
  services, or external scientific software; no external framework,
  benchmark, paper asset, skill, cloud service, or copied implementation
  is adopted by decision 42 alone, and existing PBC components are not
  replaced merely to align with one.
- **Lean web editor** (live.lean-lang.org or equivalent): optional outbound
  links for exploring proofs. No integration beyond links.
- External notebook services (Colab/Binder): optional outbound links only.
- **Open-data portals** (for example Zenodo, GWOSC, CERN Open Data, NASA and
  ESA archives, as recorded in the dataset registry): read by the maintainer
  when curating and by learners locally when a lesson documents a download.
  Never contacted by the site, by the build, or by CI.
- **Coding agents** (for example Claude Code, Codex): optional tools learners
  run locally with their own accounts in agent-assisted exercises. Not a site
  or CI dependency; the site verifies only the code and tests they produce.
- **Reference solvers and discovery tools** (candidates: REBOUND, QuTiP,
  FEniCSx, Gmsh, PhiFlow, Clawpack, GeoClaw, Dedalus, PySR, PySINDy):
  optional local comparators or producers of reference artifacts with
  recorded provenance, adopted only where they improve teaching and
  verification. The required, deterministic path of every lesson runs on
  the pinned scientific Python stack; none of these tools is a mandatory
  build or CI dependency. External benchmark assets are not embedded before
  their licences and scientific assumptions are checked.
- **Curated external references**: outbound links only. Link validity is a
  separate, resilient maintenance check run periodically or on demand, never
  a build or merge requirement; builds and reading never depend on an
  external site.
- **JIDAI website** (`jidai.nl`): outbound attribution link only. The JIDAI
  portfolio or case-study page is a separate company-site task outside this
  repository.
- **Visual agent skills** (decision 38): guidance and tooling for the
  agents of the planning, implementation, and review workflow, never a
  site, build, or CI dependency and never evidence that physics is
  correct. Candidates are Impeccable (typography, layout, hierarchy, and
  interface refinement), Anthropic Frontend Design (shared interface
  elements, responsive presentation, and interactive components within
  Quarto), Diagram Design (conceptual physics illustrations), and,
  optionally, Manim (mathematical or physics animations), plus the
  project-owned PBC Scientific Visualization skill. A third-party skill
  is used only after an audit of its exact upstream `SKILL.md`, scripts,
  references, licence, security assumptions, pinned revision, and
  dependencies; it is pinned and kept in a project-local, versioned
  location that the actual runner finds in every feature worktree, or
  replaced by a thin project-owned adapter that references approved
  source material when vendoring is unsuitable; it is never a globally
  installed skill on the owner's machine, never fetched as mutable
  instructions, and never installed by a third-party installer in CI.
  Its suggestions are adapted to the Quarto, `.qmd`, CSS, SVG, native
  MathML, Python, and GitHub Pages stack. Manim, if ever piloted, is a
  local pilot dependency outside the pinned learner and CI environments.
  The project-owned PBC Physics Teaching skill (decision 44) is governed
  the same way, though it is not a visual skill.
- No analytics, comment, search-as-a-service, or auth providers; search, if
  offered, is a self-hosted index built at build time.

## Runtime and deployment constraints

- Hosting: GitHub Pages, served from a GitHub Actions build of `main`.
  Public repository (required for free Pages).
- Site is fully static: HTML, CSS, JavaScript, images, and downloadable
  source. No server-side code, no runtime secrets.
- CI on every pull request and on `main`: lint/format checks, execution of all
  lesson Python code with tests, `lake build` for all Lean sources, and the
  site build. Deployment runs only from `main` after these pass. The existing
  `./scripts/verify.sh` must run the same checks locally.
- Verification that scales with the curriculum (decision 30), refining the
  rule above for lessons: the time a pull request waits depends on what it
  changes, not on the size of the curriculum. A pull request that changes
  one lesson executes and checks that lesson and every lesson that depends
  on what it changed; a pull request that changes shared code, the locked
  environment, the site configuration, or a toolchain executes and checks
  every lesson; every push to `main` executes and checks every lesson, so
  nothing is published that was not fully verified. A lesson counts as
  unchanged only when none of its inputs changed (its source, the modules
  of `src/pbc` it imports, its dataset samples, the lock file, the Lean
  toolchain and manifest, the site configuration, and shared templates), and
  the rule fails safe: when the inputs cannot be determined with certainty,
  everything runs. No check is dropped; a check runs less often only where
  a decision record says so and always on `main`. The selection is made by
  `./scripts/verify.sh`, so a local run and CI select the same lessons; a
  local run without options still verifies everything; the published site
  is still the site that was verified. The Lean build keeps running in full
  on every pull request (unresolved question 8). The budget of 20 minutes
  for a typical pull request with warm caches holds at 110 lessons
  (decision 34); 15 minutes is a non-blocking optimisation target, and a
  run above 15 but within 20 minutes meets the budget; every measurement
  records the actual duration and whether the target was met. The
  25-minute budget for cold caches and the 45-minute timeout per job are
  unchanged by that decision. The full run at 110 lessons and the retrieval
  of the base by a pull request from a fork are unmeasured and stay
  outstanding; no budget statement rests on an estimate.
  *Superseded by decision 45 (2026-12-12):* the limit is 127 lessons, the
  complete planned curriculum, with the `build` timeout of 150 minutes
  (question 23, 2026-11-15) and the `code` timeout of 60 minutes
  (2026-12-07, Issue #695); the other check jobs keep 45 minutes
  (`docs/process.md`, "Budgets").

  *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
  The limit of the CI job `code` is 90 minutes since 2026-12-26 (Issue #804),
  no longer 60.

- Verification simplification under review (decision 35): the rule that
  every push to `main` executes and checks every lesson stands until the
  decision record of decision 35 is accepted. That record may let a push
  to `main` inherit content-addressed scientific results from a previous
  successfully verified `main` base, only with proof of their validity for
  the current commit (lesson inputs, shared dependencies, verification
  logic, and the relevant execution environment accounted for), failing
  closed or running complete verification whenever reuse cannot be
  established, always rebuilding the publishable site and verifying its
  actual output, and always deploying exactly the artifact CI verified.
  A directly invocable complete verification path is preserved. The
  guarantee of inherited results is weaker than, and different from,
  executing everything on the current commit; the owner approves that
  difference and its minimum mitigations explicitly before `main` becomes
  incremental, after the staged evidence of decision 35.
- Agents' local verification before a pull request is proportional to the
  change: targeted tests, the execution and rendering of the lessons the
  change affects, Lean checks for affected proofs, and a local page or
  site render only for the change types that the decision record of
  decision 35 lists (rendering, templates, navigation, site
  configuration). CI owns the validation of the publishable site and
  remains the publication gate; `./scripts/verify.sh` without options
  still runs everything.
- Risk-proportionate verification and review (decision 39): every change
  carries one of three risk levels, the highest of the minimum its paths
  imply, the escalation triggers its nature hits, and the level an agent
  or the reviewer assesses; a level is raised freely and lowered only by
  the owner's authorization verified at the merge gate. Intermediate
  rounds of a Level 3 change may run targeted partial verification as
  feedback that is never evidence; the final acceptance is the
  verification tier the change needs on the final tree (a complete
  verification for Level 3), an independent review made after it, and the
  full CI, which stays the publication gate. Each acceptance criterion of
  a feature names the gate that clears it (implementation, pull-request
  CI, owner approval, or post-merge); a criterion whose evidence belongs
  to a later gate is pending, never a met criterion and never a reason for
  an owner exception. The complete CI run on every pull request and push,
  the aggregate required check `verify`, the deployment of only the
  verified artifact, the digest, selection, base provenance, check
  identity, and the safe fall-back to executing everything are unchanged.
- CI cost and time: Mathlib builds are heavy; the pipeline must use the
  Mathlib cache (or equivalent) and dependency caching so a typical pull
  request verifies in minutes, not hours. The planner must set a concrete
  budget.
- Verification of the atelier and the atlas: a change to shared CSS,
  templates, assets, or checks may invalidate every reused result and
  require the full verification tier; the redesign is not promised to be
  a targeted-only change, no check is weakened for a visual match, and
  scientific determinism and provenance are preserved. Regression checks
  are meaningful data, link, reference, and interaction checks plus
  visual review, not tests that reproduce CSS values, screenshot pixel
  comparisons, or full renders on every ordinary lesson change. Rendered
  visual review has three parts: the implementer records rendered
  screenshots at desktop, tablet, and phone widths as evidence artifacts;
  the independent reviewer assesses them with the built HTML and the
  sources; the owner's manual pass on the preview is the final visual
  acceptance.
- Reproducibility: pinned Python, Lean, and Mathlib versions; a single
  documented command reproduces the whole site and all lesson outputs locally
  on macOS and Linux, for maintainers, agents, and CI. A learner regenerates
  a lesson's results and figures with the lesson's experiment commands and
  is never instructed to build the site (decision 33); the new experiment
  commands are exercised by verification that they regenerate the intended
  results and figures.
- Part B capstone products (decision 42): the reference product and the
  version-pinned learner starter of each path live in this repository,
  with their extra dependencies in an optional group; CI verifies their
  offline simulator route deterministically, within the existing
  verification contracts, from committed fixtures and replay evidence.
  Live hardware, paid models, and heavy live evaluations are never
  required by site builds or ordinary CI and are evidenced separately; no
  check is weakened to accommodate them.
- Availability: best effort, as provided by GitHub Pages; no SLA, no on-call.
- Domain: the GitHub Pages default URL. No custom domain for the first
  release; a custom domain is revisited only as its own decision.
- Repository and URL continuity: the public repository stays at
  `github.com/taspinar/physics-by-construction` under the creator's personal
  account, and the published Pages URL stays unchanged. A transfer to the
  `jidai-nl` organization or a project subdomain is a separate migration
  decision covering permissions, Issues and pull-request continuity, Pages
  settings, base path, CI, branch protection, and links; it is not implied by
  attribution.
- Offline builds: the build, every check, and every lesson work with no
  access to external websites, data portals, or model APIs; CI never fetches
  large or mutable remote datasets.
- Browser support: current versions of mainstream evergreen browsers.

## Security and privacy constraints

- No personal data is collected, stored, or transmitted by the site. No
  cookies, no analytics, no third-party scripts beyond what the site build
  itself serves (prefer self-hosted assets over third-party CDNs).
- No secrets in the repository or in the published site; `.env.example` only.
  Secret scanning and push protection stay enabled.
- Agent lessons must instruct learners to keep API keys in local environment
  variables, never in notebooks, code, or committed files, and lesson code
  must not log or print keys.
- Agent lesson code that executes model-generated actions runs only on the
  learner's machine; lessons must state what the agent is allowed to do (for
  example run the provided simulation functions) and must not grant it
  arbitrary shell or network access by default.
- Exercises that let a coding agent write and run code (agent-assisted
  simulation development, Lean proof generation) are optional local workflows
  under learner-controlled credentials. They require
  sandboxing, an explicit tool and command allowlist, budgets (steps, time,
  cost), and human review of the result before it is trusted. The site
  verifies the produced code, tests, and proofs in CI; an agent session shown
  on a page is either a replay fixture whose tool results CI recomputes or is
  visibly marked as not verified.
- Counterexample hunting is not such an exercise: its agent writes no code.
  It runs in the agent harness over an explicit allowlist of simulation and
  analysis functions, and is replayed deterministically in CI like the other
  harness agents (ADR 004).
- Local instrument control (decision 42): permitted operating ranges,
  interlocks, timeouts, and stop behaviour are enforced outside the
  language model; an agent can request only validated, bounded
  operations; the instrument adapter is a layer separate from the
  physical models and the agent orchestration; a prepared circuit is
  never rewired automatically without separately scoped switching
  hardware; and unreviewed generated code never gains direct instrument
  access. A guided exercise may let an agent change experiment code only
  in an isolated simulator workspace, validated independently before the
  code joins a scientific workflow.
- Hidden and final evaluations state their actual isolation assumptions:
  a test is not private if the agent can read its inputs, labels,
  evaluator answers, or aliases; hidden-value access in a run is kept
  apart from possible prior knowledge of public problems; the evaluator
  recomputes scores and resource use, and candidate logs and
  self-reported costs are not trusted evaluation.
- Content and research agents treat retrieved web pages and datasets as
  untrusted data, never as instructions. They may propose and log sources but
  never rewrite scientific citations or accept links without human review.
- CI workflows use least-privilege `permissions`; deployment uses the
  GitHub-provided OIDC/Pages token. Pull requests from forks must not receive
  write permissions or secrets.
- Supply chain: dependency lock files, Dependabot alerts enabled, pinned
  GitHub Actions versions. Agent skills are part of the supply chain:
  each third-party skill in use has a documented upstream source, pinned
  revision, licence decision, and dependency and security assessment
  before use, and a missing required skill fails a feature's
  configuration visibly or is replaced by an explicitly approved
  alternative, never omitted silently.
- Licensing compliance: code MIT, content CC BY 4.0, with attribution for any
  third-party material included in lessons; contributor submissions accepted
  under the same licenses.
- Rights of data and figures: before any sample, photograph, figure, or
  animation derived from a third-party dataset is published, its applicable
  terms are checked and recorded; restricted assets are never pushed to the
  public repository or site. Third-party diagrams are cited and linked, not
  rehosted without permission.
- Ownership accuracy: the copyright line stays "Ahmet Taspinar and the
  Physics by Construction contributors". JIDAI is acknowledged as the
  initiative's company, not as a copyright holder, funder, or university
  partner. Legal notices change only after a review of the actual code,
  content, and asset licences and with contributor consent; no university
  name or logo implies adoption or endorsement without explicit permission.
- Content integrity: a claim on the site is backed by code or proof that CI
  verified; lessons must mark anything not verified as such. Claims are
  typed (observational, experimentally supported, numerically verified,
  formal theorem). Lean never proves the physical accuracy of a measurement
  or the correctness of Python; a claim made by an LLM is tested against
  independent code or data before it is presented; measurements stay distinct
  from modelled references, fitted curves, reconstructed signals, and agent
  conclusions, with filtering, interpolation, and selection disclosed.
  A capstone's figures are generated by verified physics code, compare with
  an analytical, manufactured, independent, or trusted numerical reference,
  show refinement and genuine failure modes, and state which aspects are
  physically validated and which are only numerically checked; solver
  convergence, a colourful plot, or a digital-twin label is never physical
  validation, and model fit alone never proves a physical law.

## Major product decisions

Taken from `docs/PROJECT_DESCRIPTION.md` (given, not reopened):

1. English-language educational website about physics through programming,
   AI agents, and formal proofs in Lean.
2. Content organized as a learning path of increasing difficulty: basic
   mechanics and numerical simulation, then agent-driven experiments, then
   formal verification.
3. Every lesson has clear explanations, explicit assumptions, worked
   examples, reproducible code, and exercises or interactive visualizations
   where useful.
4. Static site on GitHub Pages; code and Lean proofs checked in CI.
5. First release is a small mechanics course; adaptive learning and the
   GitHub-Issue content workflow with reviewed pull requests come later.

Decided during Project Grill (2026-10-06):

6. **Audience is advanced**: undergraduate physics plus solid programming are
   assumed. Lessons do not re-teach prerequisites.
7. **"AI agents" means both strands**: (a) learners build LLM agents that run
   experiments against the lesson simulations, locally with their own API
   keys; and (b) agent-based modelling (multi-agent simulation without LLMs)
   as a modelling technique. They are separate strands in the learning path.
8. **MVP is a thin vertical slice**: roughly 6 to 10 mechanics lessons plus at
   least one LLM-agent lesson and at least one Lean lesson, so the full CI
   pipeline exists from day one.
9. **Python for lesson code, JavaScript for in-browser interactives**: all
   reproducible code is Python executed in CI; interactive visualizations are
   small embedded JavaScript widgets used only where they add value. No
   Pyodide, no in-browser Python.
10. **Lean scope**: Lean 4 with Mathlib, proving physics results about the
    models (kinematic identities, conservation laws, properties of integrators
    on simple systems). Proofs are shown on the site and linkable to the Lean
    web editor; CI runs `lake build`. Not verification of the Python code.
11. **No accounts; learner state stays in the browser**: progress and future
    adaptive learning use browser local storage only. No backend, no auth, no
    personal data, no sync.
12. **Public repository, open licenses, contributions welcome**: MIT for code,
    CC BY 4.0 for lesson text and figures. Outside proposals via Issues and
    reviewed pull requests.
13. **No analytics or tracking** of any kind.

Recommended defaults adopted without a separate question (reversible during
planning): WCAG 2.1 AA accessibility target; site must work without JavaScript
except for optional interactives; pinned toolchains with a single local
reproduce command; exercises carry self-check solutions on the page.

Decided during the change cycle `physics-next-phase` (2026-10-09), from
`docs/changes/physics-next-phase.md` and the answers recorded there:

14. **Three activities, real data included**: the mission is Construct,
    Investigate, Verify. Real experimental measurements and calibrated
    observations join simulation, agents, and proofs as first-class content,
    each lesson following the measurement-to-model loop under "Project goal".
15. **Courses by subject, methods cross-cutting**: physics courses are
    organised around subject matter (mechanics now, later candidates such as
    waves and optics). AI-assisted research, agent-based modelling, and
    formal verification are methods exposed through tags and cross-links,
    not physics subjects. Existing strand identifiers and URLs stay until an
    approved migration plan exists; a lab belongs to one primary course. This
    refines decision 2 without reopening it.
16. **Audience refined**: self-directed learners, including undergraduate and
    graduate physics students with the stated prerequisites, stay primary.
    University educators are an important secondary audience served through
    instructor packs. Lessons are self-contained at their declared
    prerequisite level and do not re-teach all prerequisites, but do not
    assume advanced knowledge unnecessarily.
17. **Research-backed editorial standard**: progressive-depth, self-contained
    lessons with purposeful, researched external references and recorded
    selection evidence, as specified under "UX expectations". The standard is
    piloted on the numerical-integrators lesson and one introductory
    mechanics lesson before bulk editing, with independent physics and
    pedagogy review.
18. **Dataset policy**: a feasibility gate before any lesson commitment,
    typed data artifacts, full provenance and rights cards, small
    rights-cleared samples committed under a size cap, no bulk or restricted
    data, no live portal access in builds or CI, and a visualization quality
    gate for every figure.
19. **Coding agents as optional local workflows**: learners may drive coding
    agents and Lean generation on their own machines with their own
    credentials, under sandboxing, allowlists, budgets, and human review; the
    site verifies the produced code, tests, and proofs. The allowlist model
    of decision 7 remains the default for agents shown on the site.
20. **Identity**: Physics by Construction is "an open-source educational
    initiative by JIDAI", created by Ahmet Taspinar (TU Delft Applied
    Physics alumnus, founder of JIDAI). Attribution is discreet and truthful,
    with one canonical description across home, footer, About, README,
    instructor packs, and citation metadata. The copyright line, the
    personal repository, and the Pages URL stay unchanged; JIDAI is not a
    rights holder. The `jidai-nl` GitHub organization exists with the creator
    as owner; its profile may link to the repository, and no transfer
    follows from that.
21. **Open-source-first community**: everything stays usable without an
    account, contact with JIDAI, tracking, or corporate links. No marketing
    surfaces, lead forms, mailing lists, or outreach campaigns. Contribution
    paths reuse the existing Issue workflow; instructor packs carry accurate
    citation and reuse terms.
22. **Scope controls for planning**: approved feature IDs F01 to F15 keep
    their meaning and active work on F10 to F12 is preserved; the candidate
    numbers in the change request are provisional until the roadmap is
    approved; the planner produces a deduplicated feature set, a mapping of
    every candidate to its outcome, and a first wave specified in detail,
    without creating 25 new features or strands for the dataset survey.

Recommended defaults adopted in this change cycle (reversible during
planning): the planner sets the committed-sample size cap and the page payload
budget for heavy visuals; link checking is a non-blocking maintenance check;
citation metadata (`CITATION.cff`) names the actual authors and the project
URL, without a DOI until a release policy supports one.

Decided during the change cycle `final-curriculum` (2026-10-12), from
`docs/changes/final-curriculum.md` (revision 3, 2026-10-10):

23. **Two complementary parts and a reference curriculum of 115 slots.**
    Part A, computational and experimental physics: eight subject courses
    with 81 lesson slots (classical mechanics 17, thermodynamics and
    statistical physics 12, waves and optics 9, electromagnetism 9, fluid
    dynamics 10, quantum physics 8, astrophysics with cosmology and
    relativity 10, condensed matter and materials physics 6), of which 16
    are designated measured-data labs. Part B, physics with LLMs and AI
    agents: four method paths with 33 slots. Plus the one existing Lean
    lesson. The slot labels of the change request are curriculum labels,
    not lesson identifiers or feature IDs. The planner reconciles the
    actual inventory against this structure and reports delivered and new
    totals; at this cycle 22 lessons are published, including five Lean
    lessons where the baseline counts one and agent, pipeline, and
    inverse-physics lessons that map to slots. Published lessons beyond the
    baseline are mapped to the structure, never deleted, hidden, or
    rebuilt; 115 stays the reference structure unless a real conflict
    requires a documented human decision. The 11 optional expansion slots
    (nuclear and particle, plasma, geophysics and climate) are outside the
    core curriculum.
    *Amended by decision 42 (2026-11-01):* Part B has 34 core slots (30
    taught and four capstones) in place of 33, so the reference curriculum
    has 116 slots (81 Part A, 34 Part B, one Lean); actual published
    totals, including retained legacy pages beyond the revised slots, are
    reported separately and honestly; Part A and Lean are unchanged.
24. **Eight physics courses, with stable identifiers.** Decision 15 is
    extended from "later candidates such as waves and optics" to the eight
    courses of decision 23. Every published URL, lesson identifier, strand
    identifier, and internal link keeps working; the course, methods, and
    strand facets of ADR 008 stay; new courses need approved stable
    identifiers and placement rules through a superseding or new ADR that
    the planner proposes, with a transparent transition from ADR 008's
    single-additional-course rule and from F15, which is reconciled through
    planning rather than rewritten or worked around. Legacy lessons map by
    metadata and cross-links only: mechanics M1 to M8 into the mechanics
    course, the published gas lesson as the thermodynamics course's T0 under
    its `agents-abm` address, the LLM projectile experiment as AI0 under its
    `agents-llm` address, and the first Lean lesson as L1 under its `lean`
    address; already delivered agent, pipeline, lab, and Lean content is
    mapped rather than rebuilt.
25. **Part B is a method view, not a set of courses.** The four paths
    (physics reasoning and scientific agents, 9 slots; scientific law
    discovery, 13; physics agent benchmarking, 5; autonomous scientific
    research, 6) are learning paths over lessons that each keep one primary
    physics course, reuse the simulation environments and measured datasets
    of Part A, and keep the legacy `agents-llm` addresses. The paths
    progressively distinguish solving a known problem, running a
    tool-assisted experiment, identifying parameters in a known model,
    discovering an unknown functional form, active experiment selection,
    inference with hidden variables, explanation and falsification, robust
    generalisation, agent benchmarking, and independent report
    verification. Agents stay bounded, independently checked, and optional;
    the agent's hypotheses are separated from the simulator truth, withheld
    answers, and measured evidence; benchmarks have non-agent baselines,
    hold-outs, budgets, frozen replay traces, and no build-time or runtime
    dependence on hosted models; heavy benchmark runs stay outside the
    pull-request critical path. External benchmark projects are
    inspiration for original contained tasks, not embedded assets.
    *Amended by decision 42 (2026-11-01):* the four stable path keys, the
    single primary physics-course placement, the method-view principle,
    and the bounded, checked, optional agents stay; the paths' names,
    teaching order, slot counts, and outcomes are replaced by those of
    decision 42, and each path gains a capstone product.
26. **Revision-2 and revision-3 additions.** Seven new slots from
    revision 2 (rotational motion M17, heat engines T9, acoustics W9,
    finite-volume methods FL9, special relativity AST10, physical reasoning
    from video AI8, conservation-law discovery D13) and seven enhancements
    of existing slots without new slots (D6 identifiability, D9
    hypothesis-discriminating information gain, AI6 still-image affordances
    and counterfactuals, EV1 physical-tool understanding, EV2 controlled
    prior-knowledge comparisons, R5 physical multi-objective constraints,
    the linked Q5/Q8 Bell-inequality and eligible-data enhancement).
    Revision 3 adds exactly four Part A slots: T10, a finite-element and
    meshing bridge from the finite-difference heat solver (a shared
    computational method, not a capstone and not a mathematics course), and
    the three applied capstones T11 (thermal engineering of a hypothetical
    AI accelerator), EM9 (adaptive phased-array beam steering), and FL10
    (reconstructing the 2025 Kamchatka tsunami). Each capstone teaches a
    bounded professional workflow from physical requirements to a
    qualified decision, with the deliverables and credibility boundaries of
    the change request's section 4.1, and is displayed as the culminating
    application of its own course. The learning sequences T6 to T10 to
    T11, EM4 and EM6 with W2 to EM9, and FL1 to FL4 to FL9 to FL5 to FL10
    are preserved. Battery thermal runaway, Formula 1 aerodynamics, and
    JWST atmospheric retrieval are deferred inspiration, not features.
    *Amended by decision 42 (2026-11-01):* the Part B outcomes of revision
    2 and the Part B enhancements are preserved as mapped there; video
    inference (AI8) becomes an exercise or extension of B1.4 rather than a
    dedicated core slot, conservation-law discovery (D13) keeps a dedicated
    lesson (B2.7), and the R5 physical multi-objective constraints stay in
    the optional materials track. Part A additions and capstones are
    unaffected.
27. **Measured-data labs stay sixteen and gated.** Two per course as a
    target; the feasibility gate (decision 18, F50) decides every dataset,
    the shared experimental-methods foundations (F51) are reused, the
    already planned labs (optical diffraction, PIV, microwave S-parameters,
    gravitational-wave strain, agent-assisted measured data) are mapped and
    not cloned, and no dataset approval is claimed that was not granted.
    A capstone's historical-observation comparison is gated the same way
    and is not a designated lab.
28. **No hardware expansion.** No sensor, recording, instrument-control, or
    physical-laboratory lessons; the labs use already-collected licensed
    data (non-goals).
    *Amended by decision 42 (2026-11-01):* the blanket exclusion is
    replaced by the bounded, optional, local instrument-control exception
    for the first two Part B capstones; Part A's measured-data labs keep
    using already-collected licensed data.
29. **Learning Path redesign as an independent feature.** The course-first,
    accessible, no-JavaScript page of "UX expectations" is one explicit
    follow-on feature with a new ID, delivered before the bulk of the new
    lessons, built on the delivered path, graph, cards, metadata, and visual
    system features rather than reopening them, generated from the
    validated front matter, with verified deterministic thumbnails and a
    planned schema for an optional thumbnail reference only if required.
30. **Verification scales with the curriculum.** The rule under "Runtime and
    deployment constraints": a pull request verifies what it changes and
    what depends on it, `main` always verifies everything (under review by
    decision 35), no check is dropped, the selection lives in
    `./scripts/verify.sh`, and the budget for a typical pull request,
    20 minutes since decision 34, holds at 110 lessons. This changes what
    ADR 002 and ADR 003 decided and needs a new decision record that
    settles what "unchanged" means, where the earlier result comes from,
    what stays
    unconditional, and how the three executions per lesson reduce; it
    follows F58 and precedes the first block of new lessons.
    *Superseded by decision 45 (2026-12-12):* "holds at 110 lessons" now
    reads up to the limit of 127 lessons, with the `build` timeout of
    150 minutes (question 23, 2026-11-15) and the `code` timeout of
    60 minutes (2026-12-07, Issue #695).

    *Note of the owner's decision of 2026-12-26 (https://github.com/taspinar/physics-by-construction/issues/804#issuecomment-8123667876).*
    The limit of the CI job `code` is 90 minutes since 2026-12-26 (Issue
    #804), no longer 60.

31. **Delivery and quality.** The planner produces a dependency-ordered
    backlog with Issues created just in time, each independently
    demonstrable; no rule that a slot is a feature, shared environments,
    readers, harnesses, and figures are reused, retired IDs (including F24
    and F48) are never reassigned, delivered feature blocks stay history,
    and a scope change to a delivered feature is a new dependent feature.
    Every new lesson meets the definition of done in the change request's
    section 11: substantive physics at its stated level, runnable pinned
    code, interpreted figures with provenance labels, honest limitations,
    front-matter integration, exercises and a tested reproduce path,
    focused tests, independent scientific review, and, for data and agent
    work, the gate and boundary rules of this document. The site stays
    static, English, open, free of accounts, analytics, uploads, and
    runtime LLM backends; creator and JIDAI attribution and legal notices do
    not change with this cycle.
    *Clarified by decision 42 (2026-11-01):* scientific quality, the
    static-site boundaries, and historical feature records stay; "free of
    uploads" applies to the hosted site, while upload or import and
    instrument control in learner-run local products are allowed.

Recommended defaults adopted in this change cycle (reversible during
planning): the planner allocates the next free feature IDs after a live
reconciliation of lessons, features, Issues, and ADRs against `main`;
planned lessons are shown on the path, if at all, through metadata rather
than placeholder lesson pages; capstone and FEM lessons use small meshes and
bounded tests in ordinary CI, with heavier reruns outside pull-request
checks.

Decided during the change cycle `pbc-planning-change-four-workstreams`
(2026-10-15), from `docs/changes/pbc-planning-change-four-workstreams.md`
(human-supplied, 2026-10-14). The four changes are independently
reviewable workstreams of one planning request; existing features are
amended where they exist, and new features are proposed only where
necessary.

32. **Editorial voice and pedagogical storytelling** (change 1). The
    project develops the recognisable editorial voice of "UX expectations"
    in three steps that keep decision 17 and extend it: an editorial style
    guide with concrete before-and-after examples; a pilot on mechanics
    lessons 01 to 05, with targeted editorial changes rather than
    regeneration, reviewed individually and as a connected sequence, with
    the successful changes, the unsuccessful ones, and the adjustments to
    the guide documented, and expanded beyond the pilot only after
    explicit human review and approval; and the integration of the
    approved principles into the authoring guide, the lesson template, and
    reviews through a qualitative editorial rubric, so that future lessons
    inherit the voice through the normal authoring workflow. Technical
    content, lesson contracts, section identifiers, and every existing
    verification requirement are preserved; nothing scientific changes
    silently for style. The objective is better teaching, not optimisation
    against AI-content detectors. The labels F1 to F3 of the proposal are
    local labels, not repository feature identifiers.
    *Amended by decision 44 (2026-11-13):* a didactic pilot on M1, M3, and
    M5 may change the teaching sequence beyond prose, and the integration
    follows that pilot and its calibration; the rest stands.
33. **Learner instructions without a website build** (change 2). Every
    instruction to rebuild or preview the website locally is removed from
    maintained documentation (the public setup page, lesson footers,
    README, development and contributor documentation, authoring guidance,
    and the templates that generate such instructions) and not relocated.
    Readers read lessons, run and modify Python experiments, and
    optionally check Lean proofs, none of which requires rebuilding the
    website; the setup page is rewritten around running experiments and
    the "Reproduce this" footers become "Run this experiment"
    instructions, as "UX expectations" specifies. The existing contracts
    that tie learner instructions to regenerating a page (ADR 002's and
    ADR 014's reproduce contracts, the setup-page tests, the footer
    generation, the authoring templates, the reproduction tests) are
    identified and explicitly superseded through the ADR process, with
    verification that the new experiment commands reproduce the intended
    numerical results and figures. Internal website generation,
    publishing, Lean verification, scientific tests, provenance, and
    accessibility stay operational; internal tests may still render pages
    and compare website artifacts. Historical decision records and
    completed feature records remain history: superseded decisions are
    marked, obsolete walkthroughs are removed from current guides, and
    past acceptance evidence is not falsified.
34. **The budget of a typical pull request is 20 minutes** (change 3,
    owner decision of 2026-10-14). The wall-clock budget of a typical pull
    request with warm caches is 20 minutes in place of 12, with 15
    minutes retained as a non-blocking optimisation target, as "Runtime
    and deployment constraints" states; the F61 acceptance criterion
    becomes three consecutive one-lesson pull requests within 20 minutes
    with recorded evidence. The basis is the measurement of F61 recorded
    in `docs/release-readiness.md` on 2026-10-14 (three one-lesson pull
    requests at twenty-two lessons in 13 min 50 s to 14 min 43 s, against
    22 min 56 s and 25 min 00 s without a base), which stays exactly as
    measured; the remaining fixed costs (runner preparation in each job,
    the full Lean build, the checks that are not per lesson) stay
    eligible for later optimisation, and a later owner decision may lower
    the budget again; the 20 minutes have no automatic expiry. Only the
    budget number and its current statements change: in these
    requirements, the roadmap, the architecture, and ADR 003 decision 5
    and ADR 014 decision 7 through a status line that references this
    decision and keeps the older wording as history. No check is dropped,
    no guarantee changes, and the cold-cache budget and the job timeout
    are not touched by this decision. The published-lesson inventory is
    reconciled with `main`: F70 delivered T0 to T3 on 2026-10-14 (the
    `agents-abm/01-particles-in-a-box` row now carries `slot: T0` and
    `course: thermodynamics`), and `main` publishes 32 lessons at this
    cycle (the change request's count of 25 predates the merged mechanics
    M9 to M12 and waves W1 to W3 lessons); the planner reconciles against
    `main` rather than replacing numbers.
35. **Simpler scientific verification, CI, and agent build obligations**
    (change 4). F113 (Issue #150, the closed pull request #175, and its
    branch) is paused and is not merged as designed; its work stays
    inspectable until a replacement decision is accepted, and its Issue
    and pull request are closed or superseded through the normal process,
    non-destructively, never restarted or duplicated. The planner plans
    and critically reviews, without implementing or declaring equivalence
    proven, a simpler F61-based architecture in which every published
    version has a complete, traceable verification basis without
    executing every unchanged lesson on every merge, under the conditions
    of "Runtime and deployment constraints": trusted-base retrieval and
    selection extended to pushes on `main` with a chain of incremental
    bases whose per-result provenance, validity, retention, expiry,
    supersession, and failure recovery are defined, inherited scientific
    results distinguished from checks executed on the new commit, the
    execution environment part of the reuse decision, fail-closed
    behaviour, the site rebuilt and its output verified, and exactly the
    verified artifact deployed; a directly invocable exceptional full
    verification without default sharding, with a single job under a
    measured and explicitly approved timeout, sharding only if
    measurements demonstrably justify it, and no scheduled audit unless
    its precise defect, cost, and residual risk are shown and the owner
    approves; and the removal of redundant verification and local build
    obligations after an audit of the verification call graph (the second
    preview render against `check-determinism.sh`, the check identity's
    validity domains, the integration job's critical path, the agents'
    blanket full-site build demands), with coverage evidence before any
    check is removed and no independent scientific check removed. The
    staged evidence of the change request (equivalence of full and
    selective verification on the same commit, fail-closed demonstrations,
    chained-base provenance, one production build, redundancy by coverage,
    the inventory of replaced local build obligations, cost measurements
    at warm caches and a defensible full-run fallback at larger lesson
    counts, explicit updates of decision 30, ADR 003, ADR 014, roadmap F61
    and F113, and the agent-workflow instructions, and a short decision
    record that states the weaker guarantee for owner approval) gates each
    step; all 110- and 125-lesson durations are projections until
    measured. A risky CI redesign is never combined with the editorial
    pilot in one feature.

Recommended defaults adopted in this change cycle (reversible during
planning): the planner names the style guide and the editorial pilot as
amendments of or successors to the existing editorial features rather than
new strands; the budget and documentation work does not wait for the
approval that expands the editorial pilot; the planner chooses the form of
the budget amendment (a short ADR or status-line amendments of ADR 003 and
ADR 014) by the repository convention.

Decided during the change cycle `scientific-atelier-atlas` (2026-10-17),
from `docs/changes/scientific-atelier-atlas.md` (human-supplied,
2026-10-17) and the owner's answers recorded here. The change is a
product and design requirement change; it amends no accepted ADR by
itself, and the planner reconciles the roadmap, the architecture, and the
decision records through the existing change cycle rather than through
one oversized styling feature.

36. **The scientific atelier and the course atlas.** The owner adopts
    visual proposal 1, a scientific atelier with the quality of a
    carefully designed scientific publication and optional interactive
    experiments, as "UX expectations" describes, and the physics-map
    concept as the direction for the atlas. The homepage, the course
    atlas at the existing path address, and the shared templates are
    specified under "UX expectations" (the bullets "Visual direction",
    "Home page", "Course atlas", and "Shared templates"); the rejected
    homepage section "From a question to a working model" is removed and
    not replaced by a renamed teaching formula. The technical baseline
    stays: the Quarto site of ADR 001, `.qmd` lessons, the Python
    generators, native MathML, GitHub Pages, and the scientific
    verification pipeline; the visual system is scoped CSS with shared
    templates and includes, the map is build-generated semantic HTML and
    SVG enhanced by small dependency-free JavaScript modules, and
    canvas, if used at all, serves only an optional animated experiment
    with a static equivalent and accessible controls. The atlas uses the
    real eight-course structure and the four method paths (never the
    six-region mockup), keeps the Lean and method views, is generated
    from the curriculum file and the lesson metadata with the small map
    manifest of "Data and persistence", and keeps every existing route,
    anchor, search, progress, recommendation, setup link, experiment
    command, attribution, and licence working. Delivered F25, F26, F44,
    and F64 are built on, not reopened; the planner allocates new
    feature identifiers and reuses no existing or retired one. The work
    is delivered in bounded slices, starting with one end-to-end preview
    of Home, the atlas, and one existing lesson inspected at desktop, tablet, and
    phone widths (for example 1440, 768, and 375 CSS pixels) before any
    broad rollout, visual acceptance requiring all three; the experiment gallery is
    deferred until enough real browser experiments exist; lesson
    authoring is not blocked on the redesign, with shared template and
    metadata changes coordinated. The homepage opening ships with a
    static figure from an existing verified Python implementation
    (owner's answer, 2026-10-17): the double-pendulum lesson if its
    implementation is sufficiently validated, otherwise another verified
    mechanics figure, styled in the atelier language with its scientific
    content faithful to the model; no temporary JavaScript physics or
    illustrative motion is introduced to meet the design, and the
    validated interactive pendulum is a separate later feature after
    numerical validation and the cross-language consistency checks.
    *Amended by decision 40 (2026-10-30):* the homepage opening, the map
    with its edge types and views, and the Lean and method views of the
    atlas are replaced as that decision says; the rest stands.
37. **Three visual asset classes; the F44 and F64 restrictions
    superseded** (owner's answer, 2026-10-17). The blanket restrictions
    on decorative imagery and animation (the earlier non-goal, the
    out-of-scope lines of F44 and F64) are reconsidered: their purpose,
    preventing misleading, irrelevant, or unverifiable visual material,
    stands, but they are too broad for the atelier direction and are
    superseded where "Non-goals" and "UX expectations" say. Three asset
    classes are distinguished: interface artwork (visual identity and
    navigation, no scientific evidence claim), allowed on Home, the
    atlas, and course, module, and capstone openings; conceptual
    illustrations (scientifically sound explanatory diagrams, not
    presented as numerical or experimental results), allowed inside
    lessons when they genuinely improve understanding; and scientific
    results (plots, simulations, measurements), which keep reproducible
    generation and the existing scientific verification. Interface
    artwork and conceptual illustrations may be either generated by
    repository code or authored as an SVG source committed in the
    repository with its author and licence recorded (owner's decision,
    2026-10-17, in the review of the change request
    `docs/changes/scientific-atelier-atlas.md`); a raster file stays
    excluded, and a scientific result is never an authored drawing. Stock,
    hand-copied, and externally hosted imagery stay prohibited; the F63
    lesson-preview contract is preserved; animations are permitted when
    pedagogically justified, accessible, and accompanied by a meaningful
    static alternative, and are mandated in no lesson. The objective is
    visual explanation that improves physics education, not decoration.
    The planner updates the relevant requirements, roadmap entries, and
    decision records explicitly: the historical decisions of F44 and F64
    stay as history, and the record states which restrictions are
    superseded.
    *Amended by decision 41 (2026-10-30):* "a raster file stays excluded"
    and the source rule for interface artwork are superseded on non-lesson
    pages; the rest stands.
38. **Governed visual agent skills.** A small, maintained set of agent
    skills helps the planning, implementation, and independent-review
    workflow produce coherent visual design and reliable scientific
    illustrations. A skill is guidance and tooling, not evidence that the
    physics is correct; its use is traceable and its output is reviewed
    against the scientific and accessibility requirements of this
    document. The candidates, their scope, and their selection policy
    are those of the change request's section 7: Impeccable, required
    once approved when a feature changes a major user-facing visual
    surface; Anthropic Frontend Design, required for relevant frontend
    changes once approved, never introducing a framework or bundled
    toolchain; Diagram Design, required once approved when a conceptual
    diagram is produced or substantially changed, with science and
    semantics checked independently; Manim, optional, never required for
    ordinary lessons or the site build; and the project-owned PBC
    Scientific Visualization skill, required for new or substantially
    revised scientific figures, with exceptions justified in the feature
    plan. FreeCAD and OpenSCAD are not included. Installation,
    provenance, and compatibility follow "External integrations" and
    "Security and privacy constraints". The project-owned skill is a
    concise, practical `SKILL.md` with representative good and bad
    examples, covering the choice of visual, axes, units, scales,
    legends, symbols, uncertainty, captions, accessible palettes and
    colour-independent encodings, comparisons of numerical, analytic,
    and experimental results with convergence, conserved quantities,
    error sources, and stability, reproducible Python generation with
    authoritative inputs and deterministic seeds, retained sources and
    provenance, the explicit separation of decorative illustration from
    validated model or measurement with no invented results, and
    accessible static equivalents and reduced-motion controls; it
    supplements, never supersedes, the accepted visual quality gate,
    authoring rules, and scientific contracts. The workflow contract: the
    planner classifies every new visual deliverable (page or layout,
    conceptual diagram, scientific figure, animation, or none), selects
    the applicable approved skills, marks non-applicability explicitly,
    and defines the expected artifact, scientific validation, and
    accessible fallback in the feature plan; the implementer reads and
    applies the selected skills before producing the artifact, links
    output and source in the completion evidence, and explains any
    exception, since listing a skill without observable output is not
    compliance; the independent reviewer assesses the rendered interface
    or generated artifact and its sources under the three-part rendered
    review of "Runtime and deployment constraints", verifies scientific
    claims against independent computations and tests, accessibility,
    and source-of-truth constraints, and checks that the selected skills
    were followed or an exception approved, accepting no self-report;
    verification adds lightweight targeted checks for missing
    references, missing artifact sources, accessible alternatives, and
    metadata consistency, and no brittle pixel or full-render checks on
    ordinary lesson changes; governance introduces the contract through
    `AGENTS.md`, `docs/authoring.md`, the planner, implementer, and
    reviewer instructions, and the feature-plan schema and templates
    only where supported and needed, with no additional mandatory review
    agent and no change to the owner approval hierarchy. Bounded pilots
    precede any wider adoption: the Home, atlas, and one-lesson preview
    with Impeccable and Frontend Design guidance; one existing mechanics
    concept with Diagram Design against a simpler verified SVG; one
    existing mechanics or numerical-integration plot with the
    project-owned skill, preserving verified values and commands; each
    with before-and-after artifacts, qualitative rubric findings, build
    and runtime cost, known limitations, and the owner's decision, and
    none imposed retroactively on existing lessons, blocking independent
    lesson features, or expanding to lesson templates before the owner
    approves and the editorial work of decision 32 is coordinated. The
    Manim feasibility pilot is not scheduled (owner's answer,
    2026-10-17): it starts only when the owner names one concrete
    explanation where a static figure is inadequate, and its
    dependencies stay outside the pinned learner and CI environments.
    The acceptance criteria of the change request's section 7 (documented
    provenance of every used third-party skill, at least one feature plan
    with deliberate skill selection, evidence that names what was changed
    and what artifact was evaluated, scientific correctness of pilot
    figures with the skill unable to override tests, a Home and atlas
    pilot that is Quarto, semantic HTML, and SVG with the published and
    planned safeguards, no unapproved dependency, and reviewable slices
    with a fallback when a candidate fails review) apply.
    *Amended by decision 44 (2026-11-13):* the governed set also holds the
    project-owned PBC Physics Teaching skill, which is not a visual skill;
    a lesson feature's plan selects it or records why it is not useful,
    under the same workflow contract; the rest stands.
    *Amended by decision 45 (2026-12-12):* the bounded pilot of "one
    existing mechanics concept with Diagram Design against a simpler
    verified SVG" (F129) is not carried out as a pilot, and F129 is
    retired (decision 45 (c)); the rest of this decision stands.

Recommended defaults adopted in this change cycle (reversible during
planning): the planner allocates the feature identifiers of the delivery
slices after refreshing the change request's dated state against `main`
(F117's pull request #205 has since merged; the request's reviewed
baseline predates it); the display label of the atlas and the exact
navigation wording are settled in the first preview under the owner's
visual review, with the address unchanged; the planner chooses the
project-local skill location after checking what each configured runner
(Claude Code for the implementing roles, Codex for the reviewing roles)
discovers from a worktree, so that every role reads the same pinned
files; the skill audit of slice A2 decides each candidate individually,
and a candidate that fails licensing, security, or quality review gets a
project-owned adapter or is dropped, without blocking the other slices;
the three-part rendered review records its screenshots as evidence
artifacts of the feature, not as committed site assets.

Decided during the change cycle `risk-proportionate-workflow` (2026-10-19),
from `docs/changes/risk-proportionate-workflow.md` (human-supplied,
2026-10-18, version 2 of the workflow proposal with the owner's four
refinements R1 to R4) and the owner's answers recorded here. The change is
a workflow requirement change: one planning change delivered as two bounded
features; nothing of it is implemented before the planning and its decision
record are approved; features already in progress finish under the
contracts they started with; and two changes to the workflow scripts are
never in flight together.

39. **Risk-proportionate verification and review.** The objective is a
    shorter feature lead time and less rework without weakening
    scientific correctness, reproducibility, security, or independent
    review. The measured baseline is the table of the change request's
    section 1, and the exact verification matrix of that section (per
    lesson in a full run, three pages, one experiment through the
    learner path, and one experiment in the unit tests; about 68 minutes
    sequentially at 38 lessons) is recorded in the architecture as the
    standing reference. One new decision record, ADR 020, is the only
    authoritative place for the rules; the process statements of ADR
    002, 003, 005, 012, 014, 015, and 017 are amended through status
    lines, never their invariants; `AGENTS.md` and
    `.agents/policies/autonomy.md` refer to ADR 020 and define the
    levels and the evidence states.
    - *Three risk levels.* The level of a change is the highest of the
      minimum its paths imply (Level 1: documentation and process files
      outside the ADRs and the planning documents, such as plans,
      handoffs, and summaries; Level 2: lessons, `src/`, tests, and
      unprotected scripts; Level 3: the protected paths of
      `guardrails.conf`: ADRs, planning documents, workflows, gate
      scripts, prompts, `agents.conf`, `verify.conf` and `verify.sh`,
      digest, selection, `fetch-base.sh`, provenance, build and deploy,
      skills), any escalation trigger its nature hits wherever the files
      are (a changed scientific claim; weakened test strength; security;
      verification guarantees; dependency selection, as the change
      request's section 3.1 lists them), and the level an agent or the
      reviewer assesses. The scripts detect the mechanically detectable
      triggers on the diff; the agent names the rest in the completion
      record, and the independent reviewer assesses them with the impact
      classification it already fills, with no new agent and no new
      report. A level is raised at any time and never lowered without
      the owner's authorization, verified only at the merge gate.
    - *Evidence lifecycle.* The completion record stays the single
      record with its three statuses and their present meaning. Each
      criterion names the gate that clears it (`implementation`,
      `pr_ci`, `owner_approval`, or `post_merge`) and is `met`,
      `not_met`, `not_applicable`, or `pending`; `pending` names one of
      the last three gates and is never allowed for `implementation`.
      `complete` keeps one meaning: every acceptance criterion `met` or
      `not_applicable` (amended by decision 45); a record with a
      pending criterion is `partial`. Three readiness points are derived
      from the record, never stored: ready for a pull request (every
      implementation criterion met), ready for merge (additionally CI
      green on the exact published head, a current review chain, no
      open major finding, and for Level 3 the verified owner approval),
      and done (every criterion met, the Issue may close). A record
      whose only unmet criteria are pending for later gates is committed
      and published without `--partial`, `--no-review`, or any owner
      exception; its pull request does not close the Issue; pending CI
      blocks the merge, not the publication; outstanding post-merge
      evidence keeps the Issue open and never blocks the merge; an open
      major finding is never a pending criterion, and criteria whose
      evidence belongs to a later gate are not review findings.
    - *Review.* Level 1 needs no review. Level 2 allows an initial full
      review followed by a traceable chain of delta reviews: each review
      records the tree it compared against and the tree it reviewed; the
      chain begins with a full review and ends at exactly the current
      tree, and a gap or a break means a full review; every finding has
      a stable identifier; every later review gives the disposition of
      every earlier open finding (resolved with evidence, still open, or
      accepted); finish requires no open finding. A delta review is
      allowed only when the delta is confined to kinds of change whose
      reach is certain (tests, documentation, lesson content, and one
      source module whose importers are all among the files the
      baseline review covered, found by a plain textual search with the
      import knowledge of the digest); a Level 3 path, an escalation
      trigger, a shared input, a changed exported interface, a file with
      an unresolved finding, or an undecidable search requires a full
      review; there is no changed-lines threshold and no general-purpose
      impact graph. Level 3 keeps a full review in every round. Minor
      and suggestion findings at Levels 1 and 2 are triaged mechanically
      (an accept or a deferral with a reason, published once, with a
      follow-up Issue for every deferral); Level 3 keeps a full triage
      per finding. The completion record and the handoff note are part
      of the review fingerprint.
    - *Owner approval* (owner's answer, 2026-10-19): mechanism A of the
      change request. The approval of a Level 3 change and the
      authorization to lower a level are pre-merge requirements, given
      as an approving review of the pull request by a second GitHub
      identity held only by the owner, naming the head commit it applies
      to and, for a lowering, the level; GitHub enforces it at the merge
      through the ruleset of `main` and `CODEOWNERS`, as "Authentication
      and authorization" states, and the workflow scripts (finish,
      review, triage, publish) only record what is required and the head
      it applies to, without repeated network requests. No script
      accepts an agent-written assertion, a comment or review by the
      agent's own login, a flag, or a statement in chat as the owner's
      approval, and the merge-gate verification is tested with a forged
      assertion that it refuses. Until the identity, the code-owner rule,
      and the ruleset change exist, the present practice continues: only
      the owner initiates and authorises a merge, possibly through
      `scripts/merge-feature.sh` (amended by decision 45, from Issue #676,
      decision B2 of 2026-12-05).
    - *Verification.* Intermediate rounds of a Level 3 change may use
      targeted partial verification (`verify.sh --only <group>` for the
      groups the changed paths touch, plus the unit tests of the changed
      modules) as quick feedback that is never evidence; the final
      acceptance is always a complete verification of the final tree,
      then a complete independent review of that tree made after the
      verification (a review made with `--unverified` never counts as
      the final review), then the full CI, which stays the publication
      gate. The targeted tier stays refused when the check identity
      differs. An exceeded time budget is a measurement for the owner at
      the re-assessment points already chosen (re-measure at 42 lessons,
      decide the capacity at 44 at the latest, or earlier if a complete
      `main` run exceeds 45 minutes); it starts no mandatory optimisation
      and never changes scientific content; hard checks such as the
      lesson page limit (a warning from 30 seconds, a failure at 60 by default,
      ADR 020 addendum, Issue #383) keep failing, with the documented
      exception table. A small time log appended by `verify.sh`
      (timestamp, tier, tree, duration, result) serves the evaluation and
      is read by no gate; the base is not re-fetched when the latest
      accepted `main` run is the one recorded.
    - *ADR 017 and F113 stay paused.* Neither is justified by lead-time
      evidence: ADR 017 decisions 1 to 6 and 9 are not accepted, its
      status records the pause and the triggers, F113 and Issue #150
      stay paused and open, F121 is not started, and F120 is finished
      (its evidence was published by pull request #224 and Issue #196
      closed on 2026-10-19, after the change request was written). They
      are reopened only at the owner's triggers above.
    - *Unchanged.* The complete CI run on every pull request and push;
      the aggregate required check `verify` and the deployment of only
      the verified artifact; the digest, selection, base provenance (with
      the stamped ref of F61 M3) and check identity, with the safe
      fall-back to executing everything; independent review by a
      different model for Levels 2 and 3; and no scientific check removed
      without coverage evidence (ADR 017 decision 8). Any change to these
      is Level 3. No new mandatory agent and no new mandatory reporting
      gate.
    - *Delivery and evaluation.* Two roadmap features with the next free
      identifiers, F130 and F131 at this cycle: F130 delivers the
      evidence lifecycle, the risk level, the merge-gate verification,
      the intermediate Level 3 verification, the budget policy where the
      checks read their budgets, the time log, and the base re-fetch
      rule; F131 delivers the review chain, the fingerprint of the
      completion record and the handoff, and the mechanical triage. Each
      is Level 3 with the owner's approval of its diff, strictly one
      after the other; F131 starts only after F130 is merged and two
      features have run under it with their effect observed (owner's
      answer, 2026-10-19). The new rules apply to features started after
      F130 is merged, for its part, and after F131 is merged, for the
      rest. The evaluation is a pilot of five features after F131 (two
      after F130 for its own effect), with six measurements derived
      afterwards from existing artifacts and no new report, agent, or
      gate: lead time, repeated verification from the time log, review
      rounds, owner waiting time, defects missed by the reduced process
      under the Issue label `process-miss`, and the baseline; a miss in
      an escalation-trigger category stops the pilot and restores full
      strictness at that level until the owner decides. The acceptance
      criteria of the change request's section 7 apply to the planning
      change and to each deliverable.

Recommended defaults adopted in this change cycle (reversible during
planning): the planner verifies on the real ruleset of `main`, with a test
pull request, that a required code-owner review with zero required
approving reviews leaves Level 1 and 2 pull requests without a GitHub
review requirement, and records the owner actions mechanism A needs; the
lists and thresholds of the change request's section 3 are the owner's
decisions, not planning questions; the status claims of the change request
are refreshed against `main` (the roadmap's last identifier is F129; Issue
#196 closed on 2026-10-19; the ruleset of `main` requires a pull request
and the check `verify` with zero approving reviews and no code-owner
review; `CODEOWNERS` names only the owner's own login).

Decided during the change cycle `site-navigation-and-atlas` (2026-10-30),
from `docs/changes/site-navigation-and-atlas.md` (human-supplied,
2026-10-30), Issues #337 to #340 (F132 to F135), and the owner's answers
recorded here. Decisions 36 and 37 stay as history with the amendment
notes above; the planner amends ADR 018 decisions 2, 3, and 4 explicitly,
records the roadmap blocks of F132 to F135 with their Issue numbers, adds
a note naming the replacing feature to the blocks of F124, F125, F126,
and F128, and updates #338 and #339 where their criteria contradict
these decisions, without rewriting delivered history.

40. **A quieter site, a two-layer atlas, and Home as a landing page.**
    Navigation, documentation, and scientific accountability are not
    equally important to every visitor, and the site is reorganised for
    that, as "UX expectations" describes (the bullets "Site navigation",
    "Home page", "Course atlas", "Learning Path page", and "Shared
    templates"):
    - *Menu* (F132): Home, Course Atlas, About, and Start learning; the
      secondary pages in the footer; About corrected and refocused.
    - *Atlas* (F133): the owner's mocks 3 and 4 are the design: twelve
      sequence cards and the open panel beside them, native exclusive
      disclosures with an accordion fallback, one small module for the
      address. The concept map, the view bands, the filters, and the
      dependency-map disclosure leave the atlas (owner's answer,
      2026-10-30); the prerequisite data, its checks, and the generation
      code that has other consumers stay, prerequisites are shown on the
      lesson pages, and obsolete graph and filter tests are replaced by
      tests of the new interaction, accessibility, navigation, and data
      integrity, with no check of scientific or curriculum correctness
      weakened.
    - *Home* (F134): the hero replaces the verified double-pendulum
      opening figure and the opening headline (owner's answer,
      2026-10-30, superseding the scope line of #339 that kept it). The
      hero image is the approved two-constellation direction, interface
      artwork of decision 41, with its labels as text, not the delivered
      composite with labels in its pixels. The headlines and subtexts are
      the owner's, shown at random per visit; no measurement of which
      works better. The pendulum's verified implementation, energy check,
      and provenance are kept and may be reused in the mechanics course or
      on "How we verify the science". Three example lessons and one
      capstone, chosen by code, replace the Part A, Part B, and capstone
      blocks. "Run the code" opens with three routes; "How we verify the
      science" is a new readable page with the Evidence map as its
      appendix.
    - *Glossary and contribution* (F135): glossary definitions on demand
      in "Before you begin", and a "Suggest an improvement" link on every
      lesson to the pre-filled GitHub issue forms. A form that creates
      issues without a GitHub account is not part of this change
      (question 16).
    - *The validated interactive pendulum* (F128, question 14) is no
      longer tied to Home; it is neither cancelled nor deleted, and its
      place is reconsidered as its own decision.
    - *Order*: F132 first, then F133, then F134; F135 is independent but
      shares the lesson template and the shared CSS with F133, so the two
      are not written in parallel in one worktree.
    - *For the planner* (not requirement questions): whether the
      illustrations are rendered at build time or committed as derived
      files with a regeneration check on demand where a script exists
      (recommended: committed); where exactly the hero copy file and the
      sequence descriptions live within the rule of "Data and
      persistence"; which of the delivered illustrations are used, adapted,
      or replaced.
    *Amended by decision 43 (2026-11-03):* on Home, the two-constellation
    hero image, the three sentences, and the three example lessons with
    one capstone chosen by code are replaced as that decision says; the
    rest of this decision stands.
41. **Visual freedom on non-lesson pages; scientific rigour where the site
    teaches or claims** (owner's decision, 2026-10-30, a permanent design
    principle, not an exception for one page). Three cases, decided by
    what a visual claims: *A. scientific results and evidence* stay
    correct, reproducible, and verified on whatever page they appear;
    *B. explanations in lessons* represent the physical relationship they
    teach correctly, under the existing scientific and editorial review;
    *C. interface artwork* on non-lesson pages (Home and its hero, the
    atlas, course, module, and capstone openings, About, and other
    informational pages, navigation and backgrounds) may be artistic,
    abstract, conceptual, symbolic, stylised, or made with an image
    model, as SVG, PNG, or WebP, without numerical simulation,
    scientific validation, or strict physical fidelity, and is never
    presented as verified science or used to fabricate measurements,
    equations, or evidence. Accessibility, provenance, licensing,
    performance budgets, and asset-source controls (no stock, hand-copied,
    or externally hosted images; registered committed files) stay. (Since
    2026-11-12, Issue #487: the Home hero files that `site/hero.yaml`
    declares carry no licence entry in the provenance register; the
    published hero image is under the site's content licence, CC BY 4.0,
    the owner's decision of 2026-11-13.) The
    twelve delivered illustrations are valuable and reused where suitable,
    but are not mandatory or immutable: they may be cropped, simplified,
    stylised, replaced, or arranged more artistically on the hero than on
    the atlas, and the hero's decorative connections between Part A and
    Part B convey a conceptual link without implying curriculum
    prerequisites or evidence. Consequently the scientific-correctness
    checklist of #338 is no longer an acceptance criterion for interface
    artwork (a visual check of composition, legibility at its sizes, and
    consistency remains), and a later interface illustration that is not
    physically exact needs no new requirement change. ADR 018 decision 2,
    the committed-artifact check, and their tests are amended explicitly
    and narrowly through planning, not bypassed; the change is not
    implemented before the revised planning and the ADR amendments are
    approved.
    *Amended by decision 43 (2026-11-03):* the hero no longer shows
    decorative connections between Part A and Part B; its image is one of
    four Part A illustrations (since Issues #482 and #487, 2026-11-11 and
    2026-11-12, one illustration, the owner's double pendulum, without a
    script). The principle of this decision and its
    three cases are unchanged.

Decided during the change cycle `part-b-scientific-products-and-research`
(2026-11-01), from `docs/changes/part-b-scientific-products-and-research.md`
(human-supplied, 2026-11-01) and the owner's answers recorded here. The
owner adopts the curriculum, the capstone products, the hardware boundary,
and the scientific evidence requirements of the change request; its
section 10 is adopted as the selective-adoption rules of "External
integrations", with the repository candidates as guidance only. Decisions
23, 25, 26, 28, and 31 stay as history with the amendment notes above; the
planner proposes the amendment of ADR 013, or a new ADR, and of any
related metadata and count decisions, without inventing the next ADR
number, and reconciles requirements, ADRs, curriculum, roadmap, and the
generators and count assertions as one internally consistent planning
change.

42. **Part B as four method paths that end in scientific software
    products.** The progression is experiment execution, model discovery,
    reproducible research, system evaluation; the reading route reasoning,
    law discovery, autonomous research, benchmarking (Path 1 to 2 to 4 to
    3, since benchmarking builds on autonomous research; amended by
    decision 45, from the owner's decision of 2026-12-09 on Issue #708) is
    recommended, never required, and each path is independently accessible
    at its declared prerequisites, with one curated independent-entry
    starter of already-verified lower-level components.

    *Note of the owner's decision of 2026-12-09 (https://github.com/taspinar/physics-by-construction/issues/708#issuecomment-7565970528).* The didactic
    order of the method paths puts reproducible research with agents
    (`autonomous-research`) before scientific agent evaluation and
    improvement (`benchmarking`), whose lessons build on it; the order in
    which `site/curriculum.yaml` lists the paths and their slots is the one
    reading route that every page shows, Previous and Next included
    (ADR 013, addendum to decision 8).

    - *Curriculum* (the change request's section 3): reliable scientific
      agents and experiment automation (`reasoning`, B1.1 to B1.8 and the
      capstone B1.C, Autonomous Physics Lab, 9 slots); physical model
      discovery through active experiments (`law-discovery`, B2.1 to B2.9
      and B2.C, System Discovery Lab, 10); scientific agent evaluation and
      improvement (`benchmarking`, B3.1 to B3.6 and B3.C, Scientific Agent
      Testbench, 7); and reproducible research with agents
      (`autonomous-research`, B4.1 to B4.7 and B4.C, Scientific Research
      Workspace with a reproduction track and an original-investigation
      track, 8): 30 taught slots and four capstones, 34 in all. The
      required outcomes and capstone requirements are those of the change
      request's sections 3.1 to 3.4, including the path boundary between
      B1.6 (refining a known protocol) and B2.8 (discriminating
      explanations), the underdetermined case and withheld-prediction
      tests of the discovery capstone, a transfer exercise outside
      electronics, and non-agent baselines and uncertainty in evaluation.
      The B-codes are temporary references, not lesson IDs, URLs, feature
      IDs, or curriculum labels; final labels are allocated after the
      inventory, old slot labels never silently change meaning, and
      retired IDs are never reused.
    - *Breadth.* Electronics (circuits and signals) is the first reference
      capstone context, never the whole of Part B: mechanics and numerical
      methods for the first agent and verification exercises, circuits and
      waves for the lab product, and a thermal or other context for
      transfer; equation and invariant discovery may use systems other
      than the capstone's. Simple oscillators are exercises, not a whole
      capstone.
    - *Coverage of the 33 old slots* (the change request's section 6):
      every old slot and every published Part B lesson (22 at this cycle:
      AI0, AI2 to AI4, AI6, AI7, D1 to D13, EV2, EV3, R1) gets an explicit
      disposition (reuse, extend, link, retain as extension, or replace
      unimplemented scope); no published address disappears; delivered
      lessons are reused where they meet an outcome and extended by new
      dependent work, never by rewriting delivered feature history. Full
      video-based inference, gravity discovery, and materials discovery are
      deliberate optional extensions whose published pages stay
      accessible; core objectives and optional depth are visibly
      distinguished, and identical coverage is never claimed from a
      cross-link alone.
    - *Lessons stay lessons.* Published lessons remain substantial and
      self-contained at their stated prerequisite level; a README,
      installation guide, or external tutorial never replaces the physical
      argument, worked examples, and interpreted results. Each capstone
      names the lesson outcomes each product feature exercises, and
      advanced variants never silently become core prerequisites.
    - *Products* (owner's answer, 2026-11-01). Each capstone delivers a
      usable local application, not a notebook with a product name: an
      end-to-end workflow, a thin local interface, a useful export,
      documented failures, a reproducible installation, a product brief,
      scientific acceptance criteria, example inputs, a local run command,
      a reference workflow, an assessment rubric, and a manual route. The
      reference product and the version-pinned starter live in this
      repository; the learner starts their own project from them. Shared
      components are extracted only when actual reuse warrants it; no
      microservices or general scientific platform are prerequisites.
      Existing PBC components (the bounded agent loop, tool allowlists,
      replay, experimental-design scoring, discovery protocols, hidden
      worlds, baselines, power-law symbolic regression, and the scientific
      review lab) are the starting point and are extended, not replaced.
    - *ACT and the manual route.* ACT is the guided development workflow
      of the capstones with increasing learner independence (guided
      specification in Path 1, learner-defined features and validation in
      Path 2, evaluation evidence against regressions in Path 3,
      independent bounded delivery in Path 4); an equivalent manual route
      always exists; ACT internals are never a prerequisite; ACT's
      applicable approval rules are followed without repeated gates on
      ordinary learner actions. A coding agent that builds a product is
      distinguished from the scientific agent the product runs.
    - *No paid model required* (owner's answer, 2026-11-01): every
      essential learning objective is achievable with the interactive
      deterministic simulator, a scripted baseline, and recorded replay
      traces, without hardware or a model account; a live provider and a
      local open-weights model are optional.
    - *Hardware* (the change request's section 5): optional, local, and
      bounded to the first two capstones, with the safety rules of
      "Security and privacy constraints" and the execution modes of "Data
      and persistence". No purchase is authorised by this decision; a
      feasibility spike (supported OS and drivers, Python access,
      acquisition and excitation limits, calibration, bill of materials,
      total cost, realistic duration, failure handling, and a successful
      physical pilot) precedes any device commitment, starting with one
      device in electronics; thermal hardware and drones are alternatives
      or extensions, not simultaneous commitments. Simulator success alone
      is never evidence of physical operation.
    - *Evidence.* The capstone evidence contract of "Data and persistence"
      and the isolation rules of "Security and privacy constraints". After
      a change based on final-test feedback, the next result belongs to a
      new development and evaluation cycle. Producing a paper is not proof
      that an investigation succeeded; revising prose does not resolve a
      request for new evidence; a negative or non-reproduced result passes
      when its evidence and analysis justify it; novelty is never
      guaranteed and a limited search cannot certify it; no public
      preprint platform is required.
    - *Pilots* (owner's answer, 2026-11-01), each a bounded task with
      explicit compute and time limits in its plan, ending in a go or
      no-go recommendation, evidence, its cost, and the simplest viable
      implementation; exhausting the limit produces an honest partial
      result and a decision, never automatic expansion. Required: the
      minimal evidence-contract and final-evaluation pilot on one existing
      task, first, together with the minimal simulator vertical slice;
      these two are the only common prerequisites of core Part B delivery.
      Required before any claim of hardware support, and gating only live
      hardware delivery: the one-instrument measurement pilot.
      Integration-specific validation (for example a model-discovery
      comparison with PySR or PySINDy, or a literature-evidence comparison
      with PaperQA) is required only for an integration actually chosen.
      The solver-optimisation exercise stays optional. ACT is piloted on
      one small real capstone feature with the manual route verified,
      before learner workload is promised.
    - *Delivery* (the change request's section 8): Stage A reconciles and
      approves the planning change (an inventory of old slot, published
      lesson ID and URL, feature or Issue, status, destination, and
      action); Stage B builds the evidence pilot and one vertical slice;
      Stage C delivers Path 1, then Path 2; Stage D delivers the
      evaluation and research products, with baselines and scientific
      checks present from Stage B. Issues are created just in time in
      dependency order, a slot is not a feature, superseded unimplemented
      Issues are updated or closed with successor links, and an unfilled
      new slot is never labelled published. The verification cost at the
      revised lesson count is projected only after rechecking the capacity
      work (#150, F113; #278).
    - *Unchanged.* Part A's eight courses and sixteen designated
      measured-data labs, Lean's lessons, the site's visual design and
      atlas (twelve sequence cards; Part B capstones carry the existing
      capstone mark), no-JavaScript access to lesson content, the dataset
      gates, optional agent execution, and every verification obligation;
      the atlas and Home generators are adapted from canonical metadata,
      never from a second hand-written curriculum.
    - *Acceptance of the planning change and of delivered content*: the
      criteria of the change request's section 9 apply.

Recommended defaults adopted in this change cycle (reversible during
planning): the four existing path keys are retained; electronics is the
first reference hardware context with one device initially; interfaces
stay local; a pinned ACT starter with a manual equivalent. In-flight Part
B work (owner's answer, 2026-11-01): no new Part B feature starts before
this planning change is approved; F100 (Issue #352, EV1, opened on
2026-11-01) is not started or is paused and is then updated with a
successor link by the planner; F98 (Issue #345) was merged by pull request
#350 and closes normally as delivered, so its lessons D10 to D12 are
reused, not in flight; the atlas work of F133 (pull request #351, open at
this cycle) continues, and curriculum metadata and sequence descriptions
are coordinated with it without recreating the navigation. The status
claims of the change request are refreshed against `main` by the planner.

Decided during the change cycle `textbook-layer` (2026-11-04), from
`docs/changes/textbook-layer.md` (human-supplied, 2026-11-03) and the
owner's answers recorded here. Decisions 40 and 41 stay as history with
the amendment notes above; the planner brings ADR 021 decision 4 in line
in the same cycle, takes no new ADR (the change is content and
presentation inside ADR 018 and ADR 021), and changes nothing of
decisions 36 to 42 beyond what decision 43 says.

43. **A textbook layer on top of the curriculum.** The site reads as one
    online physics textbook rather than a collection of lessons, without
    touching the scientific content, the curriculum, the lessons, or the
    verification guarantees. The missing layer is the educational
    narrative: why the curriculum is organised as it is and how a course,
    a lesson, and a capstone contribute to a learning journey. It is
    neither the curriculum nor the editorial voice of a lesson (decision
    32), as "UX expectations" describes (the bullets "Shared templates",
    "Course atlas", "Site navigation", and "Home page") and "Data and
    persistence" records:
    - *Course and method-path introductions*: a source, a generator, and
      a pilot on Classical mechanics and the method path Scientific law
      discovery (published lessons), then the remaining courses and paths
      in batches of about three, each batch after its sequence is
      content-stable and with the scientific review of a lesson feature;
      the Part B introductions follow the re-slotting of Part B. The
      "course openings" leave the earlier rollout feature, which keeps the
      reading-column rollout, the capstone template, and the supporting
      pages.
    - *The learning journey*: one source for the Part A and Part B text,
      used by the course atlas, which offers it before the cards behind a
      disclosure closed at load, and by About, which
      explains the mission and the philosophy and refers to "How we
      verify the science". (Since Issue #483, 2026-11-11, the atlas
      no longer shows the journey; About alone uses it.)
    - *Home*: orientation for a first-time visitor in the order identity,
      educational philosophy, curriculum, integrity, with no sentence
      limit; the hero image picked at random from four Part A
      illustrations with the double pendulum as the default in the HTML
      (owner's confirmation, 2026-11-03); (since Issues #482 and #487, 2026-11-11
      and 2026-11-12, one illustration, the owner's double pendulum,
      without a script; it carries no licence entry in the provenance
      register and is under the site's content licence, CC BY 4.0, the
      owner's decision of 2026-11-13); "What you can learn" explains
      Part A, Part B, and their relation, with at most one representative
      published lesson per part, chosen by the owner for its educational
      value and validated at build time, or none (owner's answer,
      2026-11-04; withdrawn by the owner's copy of 2026-11-11, Issue #481,
      which fixes the text of Home and shows no example lesson); two
      first-step actions, the Course Atlas primary and
      the first lesson of Part A secondary, with the header's four items
      kept as they are (owner's answers, 2026-11-04); a responsive,
      content-first hero whose above-the-fold rule is as "Home page"
      states (owner's answer, 2026-11-04). The hero is completed last and
      approved by the owner on the rendered page.
    - *Phases* (the audit of 2026-11-03): phase 1, set the standard (the
      editorial-voice work of decision 32 and the textbook structure on
      one Part A course and one Part B path); phase 2, during development,
      new lessons follow the standard and the introductions and existing
      lessons are improved per course when the course is content-stable;
      phase 3, at the end, one review of the whole material as a book
      (transitions, terminology, references, figures, the learning
      progression), correcting only what needs it.
    - *The editorial review rubric* gains two additions: conceptual
      synthesis in the lesson review, and the provenance of an AI lesson
      stated at once, since a model transcript, a written example, a
      recorded run, a tool replay, and an independent evaluation are
      different levels of evidence.
    - *Not in this change*: new capstones or lessons, a rewrite of the
      published lessons (the audit's per-lesson suggestions are
      hypotheses, not defects; its two real corrections are handled as
      their own Issues), a change of an equation or a verified output, a
      CMS, a backend, runtime AI content, new state or telemetry, the
      validated interactive pendulum (question 14), and the legacy-format
      migration of three lessons, which follows the Part B re-slotting as
      its own Issue. (*Amended by decision 44, 2026-11-13:* the didactic
      pilots on M1, M3, and M5, and at most one approved calibration
      lesson, revise their sequence without changing their science.)
      (*Amended by decision 45, 2026-12-12:* "a rewrite of the published
      lessons" no longer excludes F160, which assesses every lesson and
      corrects it where an accepted finding justifies it, as decision
      45 (a) states.)
    - *For the planner* (not requirement questions): the address of the
      introductions (a flat tree per sequence or a tree under the existing
      course path; the change request recommends the flat form, within
      the route rules of the migration plan); where the learning-journey
      text lives; the feature identifiers, confirmed from the next free
      one, and whether the final book review takes its identifier now or
      later; the material of the change request (the audit and the
      proposal of 2026-11-03), which is to be staged in a folder
      textbook-layer beside the change request and was not present when
      this decision was recorded.

Decided during the change cycle `teaching-by-construction` (2026-11-13),
from `docs/changes/teaching-by-construction.md` (human-supplied,
2026-11-13, revised draft v3, with its Appendix A of owner additions and
its Appendix B, the cross-curriculum teaching and figure audit, inlined)
and the owner's answers recorded here. The change improves how the site
teaches and presents physics; it replaces no curriculum, scientific claim,
verification guarantee, or site technology. Decisions 17, 32, 36 to 38,
and 40 to 43 stay with the amendments this decision states; nothing else
of them changes.

44. **Teaching by construction.** Seven workstreams, approved at the
    planning level and delivered in independently reviewable slices, with
    any broad rollout conditional on the owner's review of the pilots. The
    product character stays: physics is taught by constructing models,
    running code and experiments, comparing with theory and measurement,
    and stating what the evidence warrants; progressive disclosure never
    deletes mathematics (an essential derivation stays in the main text, an
    optional one moves to a labelled, linkable depth section); no
    compulsory narrative recipe is imposed on any lesson; and the change
    adds no mandatory agent, model invocation, review round, frontend
    framework, backend, external CDN, or runtime AI service.
    - *Physics Teaching skill (T1)*: a project-owned skill,
      `pbc-physics-teaching`, under the governance of decision 38 and
      ADR 019 (provenance record, pinned and versioned, project-local,
      guidance and never evidence, never a build or site dependency). It
      owns only the pedagogical reasoning layer, beside the editorial
      voice guide (sentences and register), the authoring guide (scientific
      and lesson-format rules), and the scientific-visualization skill
      (figures): the target learner, the central physical question,
      prerequisite gaps, one or two deliberate prediction or interpretation
      moments, the distinction between prediction, derived property,
      simulation output, measurement, and inference, essential versus
      optional derivations, the purpose of every displayed code block, and
      the lesson archetype (model or simulation, measured-data
      investigation, engineering design or capstone, AI agent or
      evaluation, agent-based model, formal proof). It distils the
      teaching practice of named sources (Feynman, Chabay and Sherwood,
      Taylor, OpenStax, McDermott and Shaffer, MIT OpenCourseWare and PhET)
      with specific references and original examples, copying no diagram
      or long extract, and includes PBC before-and-after examples, one of
      them a case where no restructuring is right. *Amends decision 38:*
      the governed skills are no longer only visual; the plan of a lesson
      feature selects the teaching skill or records why it is not useful,
      under the same plan, implementer, and reviewer contract, with no new
      mandatory review role. The slice changes no published lesson.
    - *Mechanics didactic pilot (T2)*: the teaching sequence, not only the
      wording, of M1, M3, and M5 (`mechanics/01-…`, `03-…`, `05-…`) is
      redesigned, one pull request per lesson with independent scientific
      and editorial review and a before-and-after reading map; the owner
      accepts or rejects the approach on the rendered pages at desktop and
      phone widths. M2 and M4 are comparison cases; after the three pilots
      the whole M1 to M5 sequence is reviewed before any wider rollout.
      Canonical addresses, curriculum slots, outcomes, scientific content,
      and the reproduction contract stay; moved sections keep their
      documented anchors or provide compatible links. No comprehension
      statistics are claimed; observations are concrete. *Amends
      decision 32:* the pilot may move sections, figures, experiments, and
      derivations, beyond the prose-only changes of F115; section
      identifiers are preserved as stated here.
    - *Cross-course calibration (T3)*: before the integration, the skill is
      evaluated as a source-only diagnostic on at least four archetypes (a
      measured-data lab, an engineering capstone, an AI-evidence agent
      lesson, and a Lean lesson), recording good existing practice as well
      as gaps; at most one further lesson redesign follows, as its own
      Issue, only with an identified learner-facing problem and the
      owner's approval of its scope. No mass migration of lessons.
      (*Amended by decision 45, 2026-12-12:* the extended F160 of
      decision 45 (a) assesses all lessons and corrects them where an
      accepted finding justifies it.)
    - *Figure language (V1)*: an audit of six figure classes, then a
      bounded style pilot that extends the existing design tokens and
      figure settings rather than adding a palette; the two palettes (the
      site's figure colours and the measurement palette, Okabe–Ito) are
      coordinated under one documented usage rule, neither deleted for
      branding. Rollout to all figures, or a selective migration, is the
      owner's decision after the pilot, under the full verification a
      shared-input change requires.
    - *Figure status, credits, and portable provenance (V2)*: status and
      third-party credit need not be painted inside the chart area, but
      every figure keeps one clearly visible source status on the page,
      and every figure that declares a dataset also keeps its
      dataset-specific credit there (short credit at the caption, full
      provenance on demand; a simulated or conceptual figure has no
      dataset card and needs no credit; this narrowing of the credit
      clause to figures that declare a dataset was made after the grill's
      approval and confirmed by the owner on 2026-11-13, "Ja, bevestigd",
      in the supervisor session), and an exported or saved PNG carries its
      status, identity, and required attribution portably and
      deterministically, consistent with the dataset card and with the
      same image bytes on the page and in the experiment output. The
      validation of the figure checks is migrated to equally strong or
      stronger assertions, never dropped; rights are evaluated per dataset
      card; figures used as model inputs (AI6,
      `agents-llm/16-multimodal-physics-reasoning`) and their replay
      evidence do not change without separate review. A small optional
      visualization credit (for example "Visualization: Physics by
      Construction · Data: TESS/MAST") on portable figures is the owner's
      choice on examples; a watermark, a mark over data, a mandatory
      brand, and any wording that claims ownership of external
      measurements are not allowed. The pilot covers AST8 and MAT6 and one
      mixed measured-and-model figure of another course.
    - *Selective interactions (I1)*: at most two new lesson interactions,
      chosen after T2 and T3 by a misconception or prediction a static
      figure cannot address, on the existing widget convention of F07
      (static first, dependency-free module, Python-precomputed data,
      accessible controls, no network, storage, or layout shift); the
      integrator explorer of M5 is repositioned, not rebuilt. F128
      (question 14) is neither started nor changed; no ECharts or Plotly.
    - *Reading experience and code presentation (U1)*: a compact lesson
      header (title, position, difficulty and method, purpose, key
      outcomes visible; full connections, prerequisites, and related
      lessons in a native closed disclosure, still on the lesson page,
      with previous and next easy to find); a terse Source link beside an
      excerpt with the full path, line range, and commit in the link and
      metadata; a short reproduction summary with the full commands and
      files in a closed native disclosure, the section, its anchor, and
      the reproduction contract kept; figure status presentation belongs
      to V2. Every displayed code block has a stated teaching purpose:
      core physical and numerical code is visible by default, pure plot
      formatting is a Source link by default, and a scientific
      transformation inside plotting code (a residual, smoothing,
      calibration, or offset) is never hidden behind a link because of a
      function's name. Docstrings, type annotations, and guards in the
      Python source are never changed to shorten a lesson; the display may
      omit a docstring the prose already states. Plain and annotated
      Python excerpts get the same deterministic build-time syntax
      highlighting, with no runtime CDN, and copied code is never polluted
      by line numbers or annotation glyphs. Lean code is never simplified.

      *Note of the owner's decision of 2026-12-25 (https://github.com/taspinar/physics-by-construction/issues/786#issuecomment-8051012810).* The key
      outcomes of the header may stand in a closed native disclosure at
      every screen width: a closed "What you'll learn" whose summary gives
      the number of outcomes meets "key outcomes visible". The list opens
      by keyboard and is complete in print and without JavaScript. The note
      also covers the form on a phone since #720.

    - *Derived code on the page* (owner's answer, 2026-11-13; amends the
      UX expectation "Code shown on the site is the code that CI ran"):
      exact fragments taken automatically from the source are the
      default (the full function, or selected lines with visible omission
      markers and source line numbers). A derived presentation is allowed
      only where it demonstrably clarifies the explanation, and only in
      two forms. A *derived interface or signature* is generated
      automatically from the source, with no hand-copied parameter or
      default value. *Simplified runnable teaching code* is executed
      exactly as shown by CI, which checks the stated properties within
      explicitly stated assumptions, against an analytical solution or an
      independent reference where possible. Simplified code states what
      was left out, what was checked, and where the full implementation
      is, and claims no full equivalence on the strength of a few tests.
      Only the minimal support the concrete pilot lessons need is built,
      with no general framework for simplifying arbitrary code; where no
      suitable check exists yet, the lesson uses exact source fragments,
      plain-prose explanation, and a Source link. Reviewer-checked but
      unexecuted simplified code is not part of this route.
    - *Integration (F116)*: F116 stays the integration point for the
      authoring guide, the lesson template, and the review rubric, keeps
      its scope and the two rubric additions of decision 43, and follows
      T1, T2, and T3 and the owner's decision on them, incorporating the
      approved teaching principles and code-selection rules (with archetype
      examples rather than one template, and named weakness, evidence,
      and action in review rather than a score). Interactions are optional
      and purpose-driven. Lessons outside the pilots are not rewritten as
      a consequence; the principles apply to new lessons and to separately
      scoped course reviews. *Amends decision 43* only in that the three
      pilot lessons, and at most one approved calibration lesson, are
      revised in sequence; their scientific content is unchanged.
      (*Amended by decision 45, 2026-12-12:* "Lessons outside the pilots
      are not rewritten as a consequence" no longer holds for F160, which
      applies the principles to every lesson under decision 45 (a).)
    - *Unchanged*: the asset classes of decisions 37 and 41 and ADR 021 (no
      new raster permission, no AVIF), every scientific, reproducibility,
      attribution, accessibility, performance, determinism, and
      no-external-request guarantee, the risk levels and owner gates of
      decision 39 (no level is pre-assigned), and the out-of-scope list of
      the change request's section 16.
    - *Lesson names*: approved documents and Issues name a lesson by its
      slot label and its path, never by its directory number alone (the
      mapping of the change request's Appendix A4).
    - *For the planner* (not requirement questions): the feature
      identifiers of the slices; whether U1 replaces, absorbs, or precedes
      F127, and how the figure pilot V1 relates to F129; the roadmap
      corrections of Appendix A1 (the outcome check of F136, #370, the
      stale F136 sentence, the 120-minute `build` timeout of #373); the
      reconciliation of Appendix A2 with the work delivered since
      2026-11-04; committing Appendix B as the dated audit snapshot
      (104 lessons, 255 figure declarations) without recounting it; the
      fresh measurements and costed options of questions 23 and 24.
    - *Acceptance*: the criteria of the change request's section 15 apply.

Decided during the change cycle `current-state-and-history` (2026-12-12),
from `docs/changes/current-state-and-history.md` (human-supplied,
2026-12-12; part D2b of Issue #676) and the owner's answers recorded here.
The change records the owner's decisions of 2026-12-05 to 2026-12-12 on
Issues #676, #708, and #675 (the request's section 2), which are binding
and not reopened. It adds no large feature: the existing product is
corrected and finished (the scope freeze of 2026-12-09). Decisions 30,
38, 39, 42, 43, and 44, "Primary use cases and journeys", and "Runtime and
deployment constraints" change only where their amendment notes say;
nothing else of them changes. A short section "Rules in force" lists the
rules that hold now, and the open questions are a table.

45. **The finishing scope up to PBC 1.0.**
    - *(a) F160 extended*: all 127 lessons are assessed one by one (done
      read-only on 2026-12-09, the records in `docs/reviews/f160/`) with
      the editorial voice guide, the `pbc-physics-teaching` skill, the
      `pbc-scientific-visualization` skill where a figure is concerned,
      and the code-presentation rules, under the rubric of
      `docs/reviews/f160/rubric.md` as calibrated (a finding is a
      weakness, its evidence, an action, and what stays, with a priority
      and a status; no numerical score); every lesson is assessed
      explicitly on its introduction, natural and interesting language,
      physical intuition, the understandability of the mathematics, the
      relevance of displayed code, and the reading experience and visual
      coherence of the rendered page, not the sources alone. Every lesson
      is corrected where an accepted finding justifies it, and every
      lesson has a fitting introduction; good passages and lessons
      stay. Restructuring is allowed (moving existing figures,
      experiments, explanations, and derivations; a better teaching order;
      necessary conceptual bridges) when the scientific content and
      results stay, as are new conceptual diagrams and new visualisations
      of existing results; a small restructuring needs no Issue or cycle
      of its own; no number of diagrams and no share of code is required.
      Code that shows physics, mathematics, numerical methods, or a
      relevant analysis stays; table formatting and purely graphical code
      may go behind Source links. The triage rule of 2026-12-09 applies
      (confirmed errors, concrete didactic improvements, irrelevant code,
      missing conclusions, and demonstrable display problems are
      corrected; subjective preferences without clear added value and
      optional extensions may be rejected or deferred; the owner sees the
      exceptions, the scientific escalations, the architecture decisions,
      and the cases with several solutions), and every finding gets a
      disposition in the register. New experiments, models, or lessons, a
      changed registration, and a changed scientific claim stay outside
      F160, separately scoped under the existing risk procedures (Level 3
      for a changed claim, ADR 020); scientific and central corrections
      go to their own Issues (#706, #707, #708, #709). Corrections are
      made in batches of 4 to 10 lessons per pull request by complexity,
      a starting point rather than a rule, with the required review and
      verification of each pull request; one pull request per working day
      is a planning assumption, not a limit. Every revision pull request
      records the diff of the executed outputs; no new permanent
      verification gate is added. The owner accepts the result
      didactically and visually per course or method path, not per batch:
      thirteen groups, the eight courses, the four method paths, and the
      Lean lessons as a group of their own (owner's answer, 2026-12-12).
      The working register is a tracked file outside the frozen
      `docs/reviews/f160/`, updated by each batch pull request; the copy
      in `docs/reviews/f160/register/` stays the record of 2026-12-11
      (owner's answer, 2026-12-12). No correction merges before this
      change is approved; their preparation may run in parallel. All
      scientific and verification guarantees stay. This replaces "with no
      separate large migration" of the owner's decision B4 (Issue #676,
      2026-12-05), and amends decision 43 ("a rewrite of the published
      lessons"), decision 44 ("Lessons outside the pilots are not
      rewritten as a consequence" and the T3 line "No mass migration of
      lessons"), as their notes say.
    - *(b) PBC 1.0* is declared when: (1) F112 has run and declares the
      curriculum complete; (2) F160 is closed: every lesson assessed
      didactically and editorially, every accepted finding corrected,
      every lesson with a fitting introduction; (3) F127 part 2 has the
      owner's visual acceptance, including the mobile presentation of
      #720 (owner's answer, 2026-12-12); (4) the documentation shows one
      current state; (5) CI on `main` is green without a rerun; (6) the
      measured datasets are published with a DOI; (7) the accessibility
      audit is completed; (8) a tag, a release note, and a DOI policy
      exist (question 7); and all four scientific products are usable.
      The release work (the tag, the release note, the DOI policy, and
      the remaining MVP steps of `docs/release-readiness.md`, the
      accessibility audit included) is one new small feature with the
      next free feature ID, not part of F112 (owner's answer,
      2026-12-12). The loudspeaker measurement is a bonus and blocks
      nothing; a negative or inconclusive scientific outcome blocks
      nothing when it is reported correctly. Outside the required scope
      of 1.0: F177, F178, F128, F97, F110, F113, F121, and F179. No new
      large feature starts before 1.0.
    - *(c) F129 retired.* Decision 38's bounded pilot of one existing
      mechanics concept with Diagram Design against a simpler verified
      SVG is not carried out. The question it was to answer, whether the
      guidance reaches the material, was decided and applied: the
      Diagram Design guidance is required wherever a conceptual diagram
      is produced (ADR 019, ADR 023, the README of .agents/skills), eleven
      merged features selected it, each reviewed against the rendered
      result; the scientific-figure pilot went to F170 (closed complete);
      and the extended F160 assesses every existing diagram under that
      guidance and may record a before-and-after comparison of a diagram
      it improves, with no separate pilot and no required diagram change.
      The rest of decision 38 stands.
    - *(d) Amended statements*: the `complete` status of decision 39 (a
      criterion `met` or `not_applicable`); the merge statement of
      decision 39 (only the owner initiates and authorises a merge,
      Issue #676, decision B2); the reading order of the method paths in
      decision 42 and "Primary use cases and journeys" (the owner's
      decision of 2026-12-09 on Issue #708; still recommended, never
      required; the path names, keys, and B-numbers stay; the sentence on
      ACT's growing learner independence from Path 1 to Path 4 is left as
      it is); the capacity statements of decision 30 and "Runtime and
      deployment constraints" (127 lessons, `build` 150 minutes, `code`
      60 minutes).
    - *Routed outside this change* (taken as recommended in the change
      request, section 6, choices 4 and 5): the verification sections of
      `docs/architecture.md` are reduced in D3a; the authoring guide and
      the teaching skill follow decision 45 (a) in a small Level 3 part
      of D3 that merges before the first F160 batch.

## Unresolved questions

The state of every question (change cycle `current-state-and-history`,
decision 45). "Open" means the question is still to be decided; the
numbered text below keeps each question with its notes, because other
documents cite the numbers.

| Question | Answered by | Date |
|---|---|---|
| 1. Default LLM provider | Settled in F09 (ADR 004) | — |
| 2. LLM credentials in CI | Settled in the planning of F12 (ADR 006) | 2026-10-09 |
| 3. Custom domain | Settled in F10: none for the first release | 2026-10-09 |
| 4. ABM lesson in the MVP | Settled: F11, in the first release | 2026-10-08 |
| 5. JIDAI B.V. as copyright holder | Open (only with a legal review) | — |
| 6. Second course topic | Settled by the change cycle `final-curriculum` (decisions 23, 24) | 2026-10-12 |
| 7. Release citation and DOI | Open; a criterion of PBC 1.0 (decision 45 (b), criterion 8), carried by the 1.0 release feature | — |
| 8. Lean build under selective verification | Open; every pull request builds all Lean sources | — |
| 9. Incremental `main` | Open, not approved (owner's decision on question 23) | 2026-11-15 |
| 10. Timeout of an exceptional full run | Decided with question 23: `build` 150 minutes up to 127 lessons | 2026-11-15 |
| 11. Scheduled full audits | Open; not authorised | — |
| 12. Closing F113 | Open; F113 a possible follow-up, outside 1.0 | 2026-11-15 |
| 13. Third-party skills that pass the audit | Answered by F122 (ADR 019, `.agents/skills/`) | 2026-10-18 |
| 14. The validated interactive pendulum | Parked; F128 outside 1.0 | 2026-11-15 |
| 15. A Manim pilot | Open; not scheduled | — |
| 16. A contribution form without a GitHub account | Open; the owner's own decision | — |
| 17. Instrument and accessories | Decided: Analog Discovery 3 Pro Bundle (#508); F140's go for the live adapter (`docs/products.md`) | 2026-11-13, 2026-11-22 |
| 18. Acquisition budget | Decided: at most EUR 1,000, the owner buys (#508) | 2026-11-13 |
| 19. Optional dependency packaging | Answered by `docs/products.md` (the decision record of F138's slice) | 2026-11-06 |
| 20. Final curriculum labels and course homes | Answered with F136 (the Part B curriculum migration) | 2026-11-05 |
| 21. Frontend of the local products | Answered by `docs/products.md` (the decision record of F138's slice) | 2026-11-06 |
| 22. First reproduction paper and learner workload | Open | — |
| 23. Capacity beyond 110 lessons | Decided: 127 lessons, `build` 150 minutes | 2026-11-15 |
| 24. Reuse of a passed verification group | Parked; #385 and F179 outside 1.0 | 2026-11-15 |

Questions 1 to 4 and 6 are settled. They keep their numbers, because other
documents refer to them; questions 5, 7, 8, 9 to 12, 13 to 16, and 17 to
24 are open. (*Superseded by decision 45, 2026-12-12:* the table above
states which questions are open now.)

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Questions 10 and 23 are
decided, 14 and 24 are parked, and 17 and 18 were decided on #508 on
2026-11-13 (the notes under each question); 9 and 12 stay open.

1. **Default LLM provider for agent lessons.** Settled in F09: OpenAI is the
   default live provider, as an optional dependency behind the thin provider
   interface, which stays the swap point (ADR 004).
2. **LLM credentials in CI for the content workflow.** Settled in the
   planning of F12: content drafting runs on the maintainer's machine, and CI
   holds no LLM key (ADR 006).
3. **Custom domain.** Settled in F10: none for the first release, which uses
   the GitHub Pages default URL. A custom domain is revisited only as its own
   decision (`docs/release-readiness.md`).
4. **Agent-based-modelling lesson in the MVP or immediately after.** Settled:
   delivered as F11 and included in the first release.
5. **JIDAI B.V. as a named copyright holder.** Out of this change: decision
   20 keeps the copyright line as it is. Revisit only with a legal review of
   company formation, contributor rights, and consent, recorded as its own
   decision.
6. **Second course topic.** Settled by the change cycle `final-curriculum`
   (decisions 23 and 24): the eight courses and their reference lesson
   slots are named by the human; the planner reconciles F15 and ADR 008
   with them through a superseding ADR, and the human still approves each
   course's concrete lesson list in its Issues before drafting.
7. **Release citation and DOI.** Whether releases get a Zenodo DOI depends
   on a release policy that does not exist yet; `CITATION.cff` carries no DOI
   until then.

   *Note of the owner's decision of 2026-12-28 (https://github.com/taspinar/physics-by-construction/issues/816#issuecomment-8123720849).*
   Answered: every numbered release gets its own Zenodo record, made by hand
   by the owner. Its DOI is reserved before the release, so that
   `CITATION.cff` of the tagged commit holds its own DOI.

8. **Lean build under selective verification.** The change request's
   verification rule names the lessons, their inputs, and the Lean toolchain
   and manifest as inputs, but not the Lean build itself. Until the decision
   record of decision 30 says otherwise, every pull request keeps building
   all Lean sources, as ADR 003 decided; whether the Lean build may follow
   the same selection is for the human to decide with that record. The
   decision record of decision 35 is the next such record.
9. **Incremental `main`.** Whether the owner accepts the weaker guarantee
   of inherited scientific results in place of executing every lesson on
   the current commit, and with which minimum mitigations, is decided on
   the decision record that decision 35 requires, after the staged
   evidence exists. Until then every push to `main` executes and checks
   every lesson. The staged evidence of F120 exists (pull request #224,
   2026-10-19), the record was amended without being accepted, and by
   decision 39 it stays paused until the owner's triggers (42 lessons
   measured, 44 decided, or a complete `main` run above 45 minutes).

   *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Not approved by the
   decision on question 23: question 9 stays unresolved, and every push
   to `main` keeps executing every lesson.
10. **Timeout of an exceptional full run.** The per-job timeout and the
    budget of a complete verification at representative larger lesson
    counts are set from measurements under decision 35, not from the
    45-minute timeout alone and not from projections; the owner approves
    the value.

    *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Answered with question
    23: 150 minutes for the one `build` job of a full run, up to the 127
    lessons of the complete curriculum, on the measured runs of
    `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes".
11. **Scheduled full audits.** Not authorised. If the planner recommends
    one, it names the precise defect it detects, why event-driven checks
    cannot detect it, its cost, and the residual risk, and the owner
    decides.
12. **Closing F113.** Pull request #175 is closed and Issue #150 is open
    with its branch preserved; the planner proposes how the Issue is
    closed or superseded, non-destructively, once the replacement decision
    of question 9 is taken.

    *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Still open after the
    decision on question 23: F113 stays a possible follow-up.
13. **Which third-party skills pass the audit.** Decision 38 names the
    candidates and their policy; whether Impeccable, Anthropic Frontend
    Design, and Diagram Design are vendored, adapted, or dropped is
    decided per candidate on the audit of slice A2 (upstream source,
    pinned revision, licence, dependencies, security, compatibility with
    the configured runners), and the owner approves each outcome before
    the skill becomes required for a feature.
14. **The validated interactive pendulum.** Since decision 40 the
    homepage opening is the hero, not the pendulum figure. Whether the
    validated interactive pendulum (F128) is still wanted, and where (the
    classical mechanics course or "How we verify the science"), is decided
    as its own feature after the numerical validation and the
    cross-language reference check of decision 36 exist; the verified
    implementation is kept meanwhile.

    *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked: the interactive
    pendulum has no priority now; no interactive pendulum is added to the
    site; the existing implementation and validation code are kept
    unchanged; F128 is reconsidered when there is a concrete didactic
    need.
15. **A Manim pilot.** Not scheduled. It starts only when the owner names
    one concrete explanation where a static figure is inadequate
    (decision 38), with its rendering time, dependency burden, asset
    size, static fallback, and instructional value measured and the
    rendering kept out of normal CI unless specifically justified.
16. **A contribution form without a GitHub account.** Whether the site
    offers a form that creates GitHub issues for a visitor without an
    account is the owner's own decision. It needs a server or serverless
    endpoint and a stored credential, which "No backend or runtime server"
    and "no runtime secrets" exclude today, so a yes amends those
    requirements through its own change and Issue. Until then F135's
    links to GitHub's forms are the only route.

Questions 17 to 22 come from section 11 of the change request
`part-b-scientific-products-and-research` (decision 42). Each is settled
with evidence, none is approved by that decision, and none blocks writing
the curriculum mapping.

17. **Instrument and accessories.** The exact device (for example Analog
    Discovery or Red Pitaya) and its accessories, decided on the
    feasibility spike and the physical pilot.

    *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* Decided on the desk
    spike: the Analog Discovery 3 Pro Bundle (DigiKey NL 471-060). Recorded
    by Issue #543 on 2026-11-15: the physical pilot of F140 starts only
    after the owner confirms the device is available.
    (*Superseded by decision 45, 2026-12-12:* the physical pilot ran;
    F140 recorded a go for the live adapter of the Analog Discovery 3
    within its operating limits on 2026-11-22, `docs/products.md`.)
18. **Acquisition budget.** The total hardware cost the owner accepts;
    no purchase is authorised until the owner decides it.

    *Note of the owner's decision of 2026-11-13 (https://github.com/taspinar/physics-by-construction/issues/508#issuecomment-6865116429).* A maximum of EUR 1,000.
    Recorded by Issue #543 on 2026-11-15: the current total price
    including VAT, shipping, and the needed accessories is checked before
    any purchase; the owner buys, the project buys nothing. The desk
    spike's proposal (EUR 500, or EUR 550 for the Pro Bundle) is
    superseded history.
19. **Optional dependency packaging.** How the optional dependencies of the
    products (drivers, measurement frameworks, discovery engines, model
    providers) are grouped and pinned without entering the required
    learner and CI environments.
20. **Final curriculum labels and primary course homes.** The final labels
    of the 34 Part B slots and the primary physics course of each new
    lesson and capstone, allocated after the Stage A inventory.
21. **Frontend of the local products.** The thin local interface each
    product uses; it is never a dependency of the hosted site, whose own
    frontend non-goals are unchanged.
22. **First reproduction paper and learner workload.** The curated
    feasible paper of the reproduction track, and realistic learner
    workload per path, set after the ACT and vertical-slice pilots rather
    than promised before them.

Questions 23 and 24 come from Appendix A of the change request
`teaching-by-construction` (decision 44). The owner decides both together
at the review of the planning, on the planner's fresh measurements
(owner's answers, 2026-11-13).

23. **Capacity beyond 110 lessons.** The capacity gate keeps any lesson
    feature from taking the published lessons past 110 before the owner's
    next capacity decision (#278 with #150). On 2026-11-13 there are 107
    lessons on `main`, 109 after FL10 (#444) and EM7 (#507), and about 126
    after Part B stages C and D; the `build` timeout is 120 minutes
    (#373), and the deferral triggers of F113 (#150, lesson shards,
    ADR 014 decision 11) and the paused part of ADR 017 (incremental
    `main`, question 9) set by #412 are both met. The planner measures the
    current `build` durations (selective and full runs apart) and costs
    the options: shards, incremental `main`, a further timeout, or keeping
    the cap. The decision is needed before Part B stages C and D, and it
    also settles how questions 9, 10, and 12 proceed.

    *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* The `build` timeout is
    raised to 150 minutes, and the lesson limit becomes 127 in place of
    110, the exact number of lessons needed to complete the planned
    curriculum (109 published, 17 for the empty core slots, and the Lean
    lesson of F22; derived line by line, with the measured run times, in
    `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes"). Full verification on every push to `main` stays. Capacity is
    reassessed before the next lesson batch if the margin becomes
    insufficient. F113 stays a possible next step; incremental `main`
    (F121) and ADR 017 are not approved. So question 9 stays unresolved
    and not approved; question 10 is answered by 150 minutes for the one
    `build` job up to 127 lessons; question 12 stays open, F113 remaining
    a possible follow-up.
24. **Reuse of a passed verification group (#385).** Whether the parked
    proposal is planned: what counts as a group's inputs, where passes are
    stored, and when reuse is forbidden, with a Level 3 final verification
    always running in full. The planner presents it with question 23.

    *Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Parked: #385 and F179
    stay parked; the reuse of verification groups is assessed later on
    the measured time saved on ordinary changes; a Level 3 final
    verification always runs in full; the decision gives no permission
    for incremental `main`.
