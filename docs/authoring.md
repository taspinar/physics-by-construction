# Authoring a lesson

How to write a lesson for Physics by Construction. Following this guide and
the template is enough to add a lesson; you do not need to read another
lesson's source. The rules come from `docs/architecture.md` ("Lesson model",
"Verified display forms") and ADR 002, and `./scripts/verify.sh` enforces
them.

The one idea behind every rule: **a page shows only what the build produced
or checked.** Code is executed or read from the tested package, numbers and
figures are the output of that code, and anything else is visibly marked "not
verified".

A page can pass every check and still read like a specification. How a
lesson should read and teach is in "Voice and teaching" below, which applies
the editorial voice guide, `docs/editorial-voice.md`, and the teaching skill,
.agents/skills/pbc-physics-teaching/SKILL.md; how a lesson is reviewed for
it is in "Reviewing a lesson". Neither changes a rule of this guide or a
check.

## Create a lesson

1. Pick the course, the strand, the slot, and the position of the lesson.
   The eight courses are `mechanics`, `thermodynamics`, `waves`,
   `electromagnetism`, `fluids`, `quantum`, `astrophysics`, and `materials`;
   every course is a strand with the same identifier, and the strands are
   those eight, then `agents-llm`, `agents-abm`, and `lean`, in learning path
   order (ADR 013). A lesson about the physics of a course lives in the
   strand of that course (a measured-data lab of the mechanics course is a
   mechanics lesson); a lesson about a method itself lives in the strand of
   the method. A lesson of a method path (Part B) lives in the strand of its
   primary subject: a physics course's strand when its subject is that
   physics, `agents-llm` when its subject is the method, and a product
   capstone page in `agents-llm`; every existing address is kept (the
   owner's decision B1 of 2026-12-05, Issue #676). Either way it names its
   course. The strand directory of a
   course that has no lesson yet is created by the first lesson of that
   course, never by a placeholder. The slot is the lesson's place in the
   reference curriculum, `site/curriculum.yaml`: take the slot the lesson
   fills from that file and name it in `lesson.slot`. A slot homed in a
   course is filled only by a lesson of that course; a slot of a method path
   may be filled by a lesson of any course. `docs/roadmap.md` lists the
   planned lessons and their features.

   Two kinds of slot need care (ADR 022). A slot of a method path that the
   file marks `extension: true` is an **extension slot**: optional depth of
   the path, listed after its core slots, shown on the atlas under
   "Optional extensions", named in the lesson header as "an optional
   extension of the path", and never counted in the reference curriculum's
   116 core slots (81 courses, 34 method paths, 1 Lean); a lesson fills it
   like any other slot. Only a slot of a method path is an extension, and
   never a capstone. The last core slot of each method path has the kind
   `product capstone`: it is filled by one lesson page in the `agents-llm`
   strand that teaches the path's local software product, and the atlas,
   the path view, and Home treat it as they treat a course's
   `applied capstone` (one capstone mark, one concept in `site/atlas.yaml`
   that represents it, chosen by Home only once published). An old Part B
   label that retired is never used again; `docs/roadmap.md`, "Retired
   Part B labels", lists them.

2. Create the lesson directory and copy the template into it. The directory
   name is the two-digit position in the strand, a hyphen, and a short name
   in lowercase words joined by hyphens:

   ```bash
   mkdir -p site/lessons/agents-abm/01-particles-in-a-box
   cp docs/lesson-template.qmd site/lessons/agents-abm/01-particles-in-a-box/index.qmd
   ```

3. In the front matter of the new `index.qmd`, set `id` and `order` first.
   The template leaves both invalid on purpose, so the checks report a lesson
   that still carries them. Then fill in the other fields (next section).
   The learning path page, the header of the lesson, and its previous and
   next links are generated from these fields; there is no list to add the
   lesson to.

4. Put the reusable code of the lesson in `src/pbc/<course>/` with unit tests
   in `tests/unit/`. For a numerical method, one test compares it with a
   closed-form solution or a limiting case, with an explicit tolerance.

5. Write the page. Replace every part of the template; keep its section
   headings or their identifiers, and keep the header cell at the top.

6. Check it:

   ```bash
   uv run --locked pytest tests/unit                                                # the code and the experiment
   uv run --locked pytest tests/lessons                                             # the lesson source checks
   uv run --locked python -m pbc.<course>.experiments.<lesson> results              # the experiment of the lesson
   ./scripts/verify.sh --targeted                                                   # before a pull request: the targeted run
   ```

   The experiment writes the figures and numbers of the page into `results/`
   ("The experiment of a lesson"). `docs/development.md` has the one-time
   setup these commands need, and under "Verification" the three tiers. The
   targeted run computes what CI will execute, runs the checks that need no
   site build, and checks the changed lessons alone; it builds no site. A new lesson, or a change to the
   front-matter fields that form the learning path and the headers of its
   neighbours, needs `./scripts/verify.sh --base`; when a change needs the
   full `./scripts/verify.sh`, the targeted run says so.

   These commands check the structure of the page; none of them reads it.
   So read the draft yourself, once, from the first line to the last, against
   the table of recurring faults in `docs/editorial-voice.md` ("Recurring
   faults and how to spot them"): each fault has a test you can apply in a
   minute, such as swapping the subject of the first two paragraphs for
   another one, or asking "so what?" after every sentence that holds a
   number. Then answer the questions of "Reviewing a lesson" below for your
   own page, since the review will ask them. Repair what you find in the
   sentences only: the claims, numbers, figures, identifiers, and references
   stay as they are ("What never changes" in the voice guide).

## Front matter

```yaml
---
title: "Kinematics as a program"
description: >-
  One sentence that says what the lesson builds and what it checks.
lesson:
  id: kinematics
  strand: mechanics
  order: 1
  difficulty: 1
  course: mechanics
  methods: [simulation]
  outcomes:
    - Write motion along a line as a state and an update rule
    - Check a simulation against the exact solution
  related: [proving-what-the-simulation-showed]
  prerequisites:
    lessons: []
    outside:
      - "Calculus: derivatives, integrals, and Taylor expansion to second order"
  lean-modules: []
---
```

| Field | Required | Rule |
|---|---|---|
| `title` | yes | The lesson title. |
| `description` | no | One sentence; shown under the title and used as the page description; the learning path also shows it as "What you build" in the details of the lesson. |
| `lesson.id` | yes | Stable identifier: lowercase words joined by hyphens, starting with a letter. Unique across the site. Other lessons name it as a prerequisite, so it never changes and is never reused. Do not put the position in it. |
| `lesson.strand` | yes | One of the eight course identifiers (`mechanics`, `thermodynamics`, `waves`, `electromagnetism`, `fluids`, `quantum`, `astrophysics`, `materials`), then `agents-llm`, `agents-abm`, `lean`, in learning path order. Must be the strand directory the lesson is in. |
| `lesson.order` | yes | Position in the strand, 1 to 99. Must equal the number the directory name starts with. The orders of a strand run from 1 without a gap or a duplicate. |
| `lesson.difficulty` | yes | 1, 2, or 3 on the one difficulty scale of the site: introductory, intermediate, advanced. The scale is defined in `pbc.authoring.path` and explained on the learning path page. |
| `lesson.course` | yes | The one primary course of the lesson, from the `COURSES` vocabulary in `pbc.authoring.path` (the eight courses of ADR 013). A course appears on the learning path page once it has a lesson. Every lesson names a course, also an agent, agent-based, or proof lesson: it is the course whose results the lesson uses. |
| `lesson.slot` | no | The label of the slot of the reference curriculum (`site/curriculum.yaml`) that the lesson fills, such as `M1` or `SA5`. The label must exist, no two lessons claim one slot, and a slot homed in a course is filled only by a lesson whose `course` is that course. A lesson without a slot is allowed and appears in its course and method views. The slot decides the lesson's position in its method path, if the slot belongs to one; it never changes the address. |
| `lesson.methods` | yes | List of the ways of working the lesson uses, from the `METHODS` vocabulary: `simulation`, `llm-agents`, `abm`, `lean`, `measured-data`, `coding-agents`. At least one, none twice. The path page has one path per method. |
| `lesson.outcomes` | yes | List of two to five sentences: what the reader can do after the lesson. Shown in the header as "What you'll learn". Write what the reader does, not what the lesson contains. |
| `lesson.related` | yes | List of the `id`s of lessons the header links as extensions, such as the agent, measured-data, or Lean counterpart of a lab. May be empty. Each must exist, must not be the lesson itself, and must not already be among its prerequisites. Write the link on the lesson that is built on, towards the extension; the extension keeps that lesson as a prerequisite and does not list it back. |
| `lesson.prerequisites.lessons` | yes | List of the `id`s of lessons a reader needs first. Each must exist; a prerequisite in the same strand must come earlier in it, one in the same course, method path, or the Lean lessons must come earlier in that sequence's order in `site/curriculum.yaml` (Issue #708), and one in another sequence may come later on the reading route (ADR 013 decision 8). The prerequisites form no cycle. May be empty. |
| `lesson.prerequisites.outside` | yes | List of texts `Term: what exactly`: what a reader must know that no lesson on the site teaches. The text before the first colon must be the `term` of an entry of `site/glossary.yaml` (see "Glossary"). May be empty. |
| `lesson.lean-modules` | no | List of the Lean modules the lesson displays, such as `PhysicsByConstruction.Mechanics.Kinematics`. A lesson that shows Lean lists exactly the modules it names: each must exist in `lean/`, and the page names no other. |
| `lesson.format` | no | `1` (the default: the MVP template) or `2` (the progressive-depth template, see "Lesson format 2"). The checks of format 2 apply to the lessons that declare it. |
| `lesson.experiment` | yes | The lesson's experiment, see "The experiment of a lesson": the module `pbc.<course>.experiments.<name>`, where `<name>` is the `id` with hyphens as underscores; or `./scripts/check-lean.sh` for a lesson whose methods are `[lean]` only and that computes nothing it shows. |

No other key is allowed, neither at the top level nor under `lesson`. Options
that apply to every page belong in `site/_quarto.yml`. An option that changes
how one page is executed (`execute`, `freeze`, `jupyter`) would undermine the
checks and is rejected with the rest.

## Glossary

`site/glossary.yaml` defines the vocabulary the lessons assume; `site/glossary.qmd`
renders it, and the header of every lesson renders a "Before you begin" list
from `prerequisites.outside`, with the term of each item linked to its entry.
After the list, each entry the lesson assumes has its definition on demand,
in a closed native disclosure (`pbc.authoring.glossary.definitions`, F135):
the text is the entry's own, read from `site/glossary.yaml` when the page is
built, so a definition is never written into a lesson. An item without an
entry has no disclosure.

```yaml
entries:
  - term: Calculus
    definition: >-
      One to three sentences that say what the lessons mean by the term.
    see: numerical-integrators   # optional: id of the lesson that explains it
```

Write an outside prerequisite as `"Calculus: the chain rule"`: the term, a
colon, and the detail this lesson needs. Add an entry when a lesson needs a
term that has none. An entry has one to three sentences, a term appears once,
and a term that no lesson assumes is rejected, so the glossary lists nothing
that is not used. The page lists the lessons that assume each entry; do not
write that list by hand.

Prefer an internal link: when a lesson on the site explains the topic, name it
in `see` and the entry links it. Link an introduction elsewhere only through
the reference register (a `go-deeper` block in a lesson) and only where it adds
real depth; the glossary itself contains no external link.

## The learning path

Every lesson is read in one sequence: the course, the method path, or the
Lean lessons that its slot belongs to (a lesson without a slot: the Lean
lessons when its methods name `lean`, else its course, after the course's
slots and before its capstone). The order of a sequence is the order of its
slots in `site/curriculum.yaml`, and it is the one order everything shows:
the header's "lesson N of M", previous and next, the path page, the
introduction's lesson list, and the atlas (Issue #708). A prerequisite in
the same sequence must come earlier in it, and a capstone is the last slot
of its course or path; the checks fail otherwise. The reading route puts
the sequences one after the other, the courses, the method paths, then the
Lean lessons: at the end of a sequence previous and next continue along it
and say that one part ends and the next begins. `strand` and `order` name
the directory and the address and order nothing a reader sees. It is all
derived from the front matter and the curriculum file when the site is
built, so there is no list to maintain:

- The page `site/path/index.qmd` lists each course that has a lesson, with
  its core lessons (the lessons of the strand named like the course) and its
  extensions (its lessons in other strands), then one path per method that
  has a lesson. For each lesson it gives the difficulty, description, and
  prerequisites. It shows the slots of a course that has a lesson and of every
  method path that no lesson fills as planned entries (a label and a working
  title, no link, never counted as published), shows the four method paths of
  the curriculum as a view over the same lessons, names the courses that have
  no lesson yet in one sentence, and explains the difficulty scale and what
  previous and next mean.
- The first cell of every lesson writes the header of the lesson. It shows
  the lesson's sequence and its place there (for a course "Course", for a
  method path "Method path", an extension named as one and not counted,
  for the Lean lessons "Lean lessons"), the methods, the difficulty, what
  you will learn, and links to the previous and next lesson;
  under them a closed native disclosure ("Prerequisites, related lessons,
  and where this lesson fits") holds the subject course of a lesson read
  in a method path or among the Lean lessons, the slot's label, the
  introductions, the prerequisites and
  "Before you begin", the related lessons, and the connections, all with
  links (F174). The title and the `description` above it are the lesson's
  purpose. The previous and next lesson are repeated once, at the end of
  the page, after the last section. The template has the cell; keep it
  before the introduction:

  ````markdown
  ```{python}
  #| echo: false
  from pbc.authoring import lesson_header

  lesson_header()
  ```
  ````

The site has no sidebar. Quarto's sidebar hides behind a JavaScript toggle
on narrow screens, and a sidebar per course would need a list of lessons in
`site/_quarto.yml`, which would be a second source of truth. The header and
the path page give the course navigation without JavaScript.

A check validates the path as a whole: ids are unique, the orders of a strand
run from 1 without gaps or duplicates, every prerequisite exists, a
prerequisite in the same strand comes earlier in it, the prerequisites form no
cycle, and every course, slot, method, and related lesson follows the rules
of the table above. The same check validates `site/curriculum.yaml`: an
unknown course or path, a duplicate label, a slot without a home or with two,
an `extension` that is not `true`, on a slot outside a method path, on a
capstone, or before a core slot of its path, an `applied capstone` outside a
course or a `product capstone` outside a method path, and any field that
belongs to a lesson's front matter fail it. A violation fails verification, and
the build of a page fails on it too.

### The course introductions

A course or a method path may have an introduction (F156, requirements
decision 43): the page `/courses/<sequence-id>/`, written by
`pbc.authoring.introductions` from the data file
`site/introductions/<sequence-id>.yaml`, the curriculum file, the front
matter, and the atlas manifest. The page source is
`site/courses/<sequence-id>/index.qmd`, a few lines that call
`introduction_content()`; the page sources and the data files are one to
one, and a page exists only for a sequence that has a data file. The atlas
panel of the sequence and the header of each of its lessons link to it.

The data file holds prose and references only, in the seven sections of the
decision: `why`, `questions`, `learn`, `order`, `method`, `capstone`, and
`next`, each a list of texts (a paragraph or an item each, inline Markdown
only), and `sequence`, the file's own sequence identifier. Any other field is
an error, in particular a lesson list, a title, a count, a prerequisite, a
capstone, or a publication state. A prose text states no count of lessons or
slots. The build rejects digits and English number words from zero to
ninety-nine, also compound forms with a space or a hyphen, followed by
`lesson`, `lessons`, `slot` or `slots`; other phrasings are forbidden
editorially and checked in review, not by the build (the owner's scope
decision of 2026-11-06, Issue #372). A reference is written in braces: `{sequence:<id>}` (the title of a
course or path, linked to its introduction when it has one), `{slot:<label>}`
(the title of the lesson that fills the slot, linked; a slot that no
published lesson fills is shown as planned, as text), and
`{term:<glossary term>}` (a glossary entry, linked). A reference that does
not resolve fails the build. The voice of the text is that of
`docs/editorial-voice.md`, "Pages that are not lessons".

### The learning journey

The text of the learning journey (F157, requirements decision 43) lives in
one file, `site/journey.yaml`, beside the atlas manifest, and is read and
validated by `pbc.authoring.journey`. About prints the Part A, Part B, and
relation text of the file from the cell `about_journey()`, with the courses
and method paths of the curriculum file. Until Issue #483 (2026-11-11) the
Course Atlas opened with the whole file behind a disclosure; since then the
atlas opens with the owner's two paragraphs held in `pbc.authoring.atlas`
(`ATLAS_INTRODUCTION`), and the file's other sections (background, routes,
capstones, the three kinds of evidence) are validated as before and shown
on no page.

The file holds the sections `part-a`, `part-b`, `relation` (the text About
shares), `background`, `routes`, and `capstones`, each a list of texts, and
`evidence`, a mapping of exactly `numerical`, `empirical`, and
`formal-proof`, each a list of texts. Any other field is an error. Every
text follows the rules of an introduction's text (inline Markdown, one
paragraph, no count of lessons or slots, no lesson named outside a
reference, every reference resolving) and two more: no count of courses,
paths, sequences, or capstones ("one" is no count), and no form of
"discover" outside a reference, so that the journey cannot present a
result, least of all an AI result, as a discovery. The rest of that rule is
the review's. The Home copy follows the same rules, with the one exception
its section below states.

### The course atlas

The path page is the course atlas (F133, ADR 021 decision 3 as amended on
2026-11-11, Issue #483): the owner's subtitle, two paragraphs, and three
derived figures (the courses, the method paths, the published lessons),
then the eight courses, the four method paths, and the Lean lessons beyond
the curriculum, each a native disclosure whose summary is the row and whose
content expands inline beneath it with the description, the link to the
introduction, and the lesson rows (docs/atelier.md, "The course atlas"),
written by `pbc.authoring.atlas` when the page is built. Its data come from
three places and nowhere else: courses, paths, and slots from
`site/curriculum.yaml`; titles, publication, difficulty, prerequisites, and
addresses from the front matter; and from the manifest `site/atlas.yaml`
only what neither holds:

- `sequences`: one entry for every course and every method path of the
  curriculum file, and no other, each with its `id`, a one-sentence
  `description` (the line under the title of the open row), and its
  `illustration`, the stem of its four files under `site/assets/`
  (`atlas/<id>-card-152.webp` and `-card-228.webp`, shown on the atlas;
  `-panel-400.webp` and `-panel-800.webp`, shown on the introduction
  pages), each of which the provenance register
  `site/assets/provenance.yaml` names;
- `concepts`: each with an `id` (lower case and hyphens; it is the
  concept's name in words), an `area` (a course or a path), its `slots`,
  and a one-sentence `explanation`;
- `connections`: two `concepts`, a `type` (`same-mathematics`, `limit`,
  `same-method`, or `application`; `limit` and `application` read "the
  first is a limit of / applies the second"), and a `rationale`.

A concept whose only slot is a capstone slot represents that capstone: its
explanation is the capstone's planned description, the one place that text
lives, kept consistent with the roadmap; the atlas shows it under a planned
capstone's row. A concept that names a capstone slot beside its own slots is
a member of that capstone. The build derives everything else: the rows of a
sequence (the slots of a course or a path in the order of the curriculum
file, filled by their lessons or planned; a course's lessons without a slot
after them; a path's extension slots after its core, under their own
heading; the Lean strand's slots and the Lean lessons without a slot in
the Lean entry), so that every published lesson is a row of exactly one
sequence; the counts, never counting a planned slot as published, and a
path's counts those of its core, with its extensions counted apart; a
concept's lessons from its slots (never from a title); and capstone
membership.

The lesson source checks reject a manifest with an unknown field, a field
that the curriculum file or the front matter holds (a title, an outcome, a
prerequisite, a state, a count, a lesson, a position), a sequence missing,
unknown, or named twice, a sequence without its description or with an
illustration the register does not name, a description or an illustration
on a concept, a connection of type `prerequisite` or `capstone`, a
reference that does not resolve, a concept without a slot or with a slot
outside its area, and a capstone slot that is not represented by exactly one
concept. A new slot in the curriculum file needs its concept here (a unit
test checks that every course and path slot belongs to one). Every
concept-to-slot association and every connection is a scientific claim about
the curriculum: it is reviewed independently, and the owner approves the
file.

The relationships appear on the lesson pages: the header of a published
lesson whose slot belongs to a concept with a conceptual connection or a
capstone membership has a row "Connections", each connection as a sentence
of its type with the rationale and a link to the other concept's sequence,
each capstone membership with the capstone, and for a capstone the concepts
it integrates. A planned lesson has no page and shows none.

`site/learner/atlas.js` makes the address follow the open sequence and
opens the sequence an address names, including the anchors of the previous
atlas (`#course-<id>-lessons` and `#concept-<id>`, listed in each
disclosure's `data-aliases`), and closes the other rows in a browser
without exclusive disclosures. It stores nothing and requests nothing;
nothing on the page depends on it: the rows open without it, one at a time
where the browser has exclusive disclosures. The illustrations are interface artwork:
WebP files under `site/assets/atlas/`, registered with their origin, licence,
and master hash; the scripts that made them are in `tools/illustrations/`
(its README), outside the build.

## Voice and teaching

The sections after this one say what a lesson must contain. This one says
how it should read and how it should teach. Two sources own those questions,
and this section applies them without repeating them:

- **The editorial voice guide**, `docs/editorial-voice.md`, owns the prose:
  the principle for each part of a lesson with before-and-after examples
  from published lessons, the list of what a style edit never changes, and
  the table of recurring faults with a test for each.
- **The teaching skill**, .agents/skills/pbc-physics-teaching/SKILL.md,
  owns the pedagogical reasoning: who the learner is, the central question,
  the archetype of the lesson, where the learner predicts or interprets,
  which derivations are essential, and why each code block is on the page.
  The plan of a feature that writes or revises a lesson's teaching selects
  it ("Visual deliverables and skills").

Read both before you write; where this section and one of them differ, the
source is right. Neither is a template. **Structure varies by subject:** a
simulation, a measured-data lab, a capstone, an agent lesson, and a proof do
not open, build, or conclude alike, and no outline here or there is to be
filled in. The required sections of "Sections" are found by their
identifiers, and their order is recommended, not enforced; what goes inside
them, and what a lesson adds around them, follows the subject.

### The voice, by part of a lesson

One line for each part; the voice guide has the reasons and the examples.

| Part | What to do | Where it goes |
|---|---|---|
| Opening | Put the question first, in the reader's terms: what is puzzling, what goes wrong, what we want to know. Then say in one short paragraph what the lesson gives the reader to answer it. Do not list what the lesson derives, shows, and measures. | The paragraphs before the first heading |
| Intuition | Give the reader something to hold before an equation (the situation, the picture, the one idea), and say in a sentence afterwards what the equation states. | The explanation |
| Derivation | Say where it is going before the algebra, give each step its reason in words, and state the result in words with what it means for the program. Never "it can be shown". | The explanation, or a depth section (below) |
| Experiment | Start from a question and a prediction: what do we expect to see, and what would count as seeing something else? Describe the mechanics of the cell only as far as the reader needs. | Before each worked example |
| Interpretation | After every number, table, and figure, one sentence on what it means for the question of the lesson. Say what the result does show before what it does not, and state a limit once, with its scope. | After each result |
| Transition | Say why the next part follows from this one (a gap just exposed, a question just raised), not only where it is. Say each hand-off once. | Between parts and between lessons |
| Conclusion | End with what the reader can now do or understand, tied back to the opening question, and with what remains open. No section is required for it: it is the last prose before "Limits". A lab or a capstone may give it a level-3 heading of its own ("What the lab shows", "The decision"). | The end of the worked examples |

The voice is not a uniform register. No joke, anecdote, or informal turn is
added to sound friendly, and no passage is rewritten because it "sounds like
a model": the test is whether it teaches better, never a detector. A style
edit touches sentences only; a rewrite that makes a claim stronger, weaker,
or wider than its label is a scientific change with its own review.

### Teaching decisions

Make these before writing, and record them in the plan of the feature when
it has one. The skill's sections, named in brackets, hold the reasoning.

- **The learner and the central question** (section 1). Write down what the
  learner holds at the start (the `prerequisites` of the front matter and
  what the earlier lessons of the path established), the one question the
  lesson answers, and what the learner would get wrong without it. A topic
  is not a question. The opening asks the question and the conclusion
  answers it.
- **The archetype** (section 2). Name it before choosing an order; the
  examples below show one journey for each. A lesson that combines two
  names the main one.
- **One or two deliberate moments** (section 3). Choose where the learner
  predicts or interprets before being told: just before the table, figure,
  or run that settles the point, with a question that has a checkable
  answer. The self-check is usually the interpretation moment. More
  questions than that are decoration.
- **The kind of every result** (section 4). The learner can always tell a
  prediction of the model, a derived property, a simulation output, a
  measurement, and an inference about reality apart, and meets each where
  it is earned. The claim labels and figure status ("Lesson format 2") mark
  the kind; the order of the page makes it understood.
- **The evidence status from the start.** A page whose evidence is not a
  plain computation says near its opening what kind of evidence it shows.
  An agent lesson names it there ("Agent lessons"): a model transcript, a
  written example, a recorded run, a tool replay, or an independent
  evaluation. These are different levels of evidence, and a statement the
  model makes about its own result is none of them. A capstone states its
  credibility boundary there; a measured lab says what was measured and by
  whom.
- **Assumptions where they are needed** (section 6). The complete list stays
  in "Assumptions". Keep its first reading short and recall an assumption,
  by a pointer, at the step that uses it.

### Archetype examples

Each archetype has published lessons to read before writing one of its
kind. Take from them the teaching principle in the last column, **not the
order or the titles of their sections**: two examples of one archetype
already differ from each other.

| Archetype | Read | What carries over |
|---|---|---|
| Model or simulation | M1, `site/lessons/mechanics/01-kinematics-as-a-program/index.qmd`; M3, `site/lessons/mechanics/03-projectile-motion-with-drag/index.qmd`; M5, `site/lessons/mechanics/05-numerical-integrators/index.qmd` | The physical question first; a prediction the learner makes before the table or figure that settles it; a small first calculation before the general analysis; a check against something known before the result is trusted; the code that carries the method shown and the drawing code linked |
| Measured-data investigation | AST8, `site/lessons/astrophysics/09-exoplanet-light-curves/index.qmd`; MAT6, `site/lessons/materials/05-stress-strain-measurements/index.qmd` | The lineage visible and in order (the values as recorded, quality and cleaning as a labelled selection, processing, the model, the fit, residuals, uncertainty in its layers, the warranted conclusion); the lines of a processing or drawing function that the conclusion depends on kept on the page |
| Engineering design or capstone | T11, `site/lessons/thermodynamics/09-thermal-engineering-of-an-ai-accelerator/index.qmd`; EM9, `site/lessons/electromagnetism/07-adaptive-phased-array-beam-steering/index.qmd` | T11 for the brief in words before the model, as the first part of "Assumptions"; EM9 for the credibility boundary stated before any derivation, the model checked before it decides anything, and a qualified decision (F169, Issue #556, gives EM9 the brief placement of T11) |
| AI agent or evaluation | SA5, `site/lessons/agents-llm/01-an-agent-runs-an-experiment/index.qmd`; AE3, `site/lessons/agents-llm/13-agent-versus-non-agent-baselines/index.qmd` | What the agent may and may not do stated plainly; a model's statement reported as the model's statement, not as evidence; each baseline a control for one known difference; a conclusion as narrow as the runs |
| Formal proof | `site/lessons/lean/01-proving-what-the-simulation-showed/index.qmd`; `site/lessons/lean/04-lean-exercises-on-your-machine/index.qmd` | Assumptions, theorem, checked proof, and numeric example kept apart, the example labelled an instance and never a step of the proof; hints that open one decision at a time |

The skill's table has a sixth archetype, the agent-based model; no pilot
or calibration covered it, so no example is named for it here.

The examples are not finished models. `docs/teaching-calibration.md` records
what each of four of them does well and where it falls short, and the rules
below come from those gaps. Reading an example does not make it a pattern
to copy, and no lesson is rewritten to resemble another: a revision
corrects a finding, never a difference of form.

**A measured-data lab shows its first observation early.** The reader may
see the phenomenon before the extended processing: the measurement as the
file gives it, with the status `measured` or `calibrated`, in the opening or
in a short section before "Assumptions", with one sentence on what is
visible without any model. What is not moved is the lineage: cleaning, the
model, the fit, the residuals, and the uncertainties keep their order and
each keeps its provenance, so that no processed result appears before the
step that produced it ("Measured data").

**A capstone begins with its design brief.** The requirements, the
constraints, and the success criteria are stated in words before the
method, and apart from the choices the design makes: a requirement is what
the design must meet, a choice is what this design does to meet it. A
requirement that exists only as a constant of the code is not stated. The
decision at the end walks the requirements again, one by one, and points to
the evidence on the page that each is met, or names the condition under
which it is.

**A Lean exercise gives the statement first.** The theorem in words and as
a Lean statement with its hypotheses, and the proof goal the learner faces,
come before the attempt; then the hints in order; then the checked
solution. A numeric instance comes after the statement it instances
("Lean exercises").

**Which lessons the teaching rules hold for.** The teaching rules of this
guide hold for **new and revised lessons**: the rules above, and among
them the three that changed published practice, coupled formulas as an
equation pair ("Equations"), the first observation early in a measured
lab, and drawing code shown as a link ("Code"). Every published lesson is
assessed against them under F160 (requirements decision 45 (a)) and
corrected where an accepted finding justifies it, with specific attention
to the didactic relevance of displayed code: code that shows physics,
mathematics, numerical methods, or a relevant analysis stays; table
formatting and purely graphical code may go behind Source links.
Restructuring is allowed when the scientific content and the results stay.
Outside F160, a feature applies the rules to the lessons it writes or
revises, and to no other ("First use, and published lessons").

### The main route and the depth

A lesson has a main route that answers its question. A derivation is on it
when the question, a later check, or a later lesson rests on its result or
on its method (the skill, section 5); it then stays in the explanation,
step by step. Only a derivation that is truly optional moves: to a
level-2 section of its own with an explicit identifier, after the worked
examples that check its result, linked from where it was. M5's "The energy
of one step, in depth" (`#energy-in-depth`) is the example. Nothing is
deleted, and the place it moved from keeps the result with a plain reason
and the scope.

Where an `outside` prerequisite is needed only for the depth section, say
so in the opening, as M5 does for complex numbers and two-by-two matrices.
Do not say it where the prerequisite carries the main route: the note
would be false for a lab whose fit and covariance are its result.

### Interaction

An interactive visualization is optional, and most lessons need none
("Widgets"). Add one only for a stated purpose: a question the learner can
answer by changing a parameter and cannot answer as well from a fixed
figure. Place the figure and its controls directly after the question they
are for, and the account of how the runs were built after the answer. The
page stays complete without it.

## Sections

A lesson opens with a short introduction without a heading, followed by
level-2 sections. These are required, and none may be empty:

| Section | Identifier | Content |
|---|---|---|
| Assumptions | `assumptions` | Every assumption of the model and of the program, each with what goes wrong when it does not hold. |
| Explanation | `explanation` | The physics and the method. |
| Code | `code` | The reusable code of the lesson, shown by reference from `src/pbc`. |
| Worked examples | `worked-examples` | Executed examples that compare the result with something known. |
| Exercises | `exercises` | At least one exercise; every exercise has its solution on the page. A lesson with an interactive visualization may have the section `interactive-visualization` instead or as well (see "Widgets"). |
| Run this experiment, Replay this experiment, or Check this proof | `reproduce-this` | The output of `reproduce_this()`, see "The last section" below. Keep it last. |

The header (`lesson_header()`), the last section, and every code or
Lean excerpt (`excerpt`, `lean_excerpt`, `lean_evidence`) name things outside
the lesson: the other lessons and the commit of the build. You write the cells
as shown here; what they leave in the page while it renders is a marker, and the
build replaces it afterwards with the header and the excerpt of the tree and
the commit it builds (ADR 014 decision 9). So a lesson that the build did not
execute again, because nothing it depends on changed, still shows the
navigation and the commit of the current build.

A section is found by its identifier. Pandoc derives the identifier from the
heading text, so `## Worked examples` has the identifier `worked-examples`.
To give a section a title of its own, state the identifier:

```markdown
## From rates of change to an update rule {#explanation}
```

The recommended order is the order of the table. Further sections and
level-3 headings inside a section are allowed.

## Code

Python reaches a page in two ways.

**An executed cell.** The build runs it and shows its code and its output.
Use cells for the story of this one lesson: setting up an example, running
it, printing and plotting results.

````markdown
```{python}
from pbc.mechanics.kinematics import State, simulate

trajectory = simulate(State(t=0.0, x=0.0, v=2.0), lambda t: -1.0, dt=0.25, n_steps=8)
print(f"position after {trajectory.t[-1]:.1f} s: {trajectory.x[-1]:.3f} m")
```
````

- Write the fence exactly as <code>```{python}</code> and put options on
  `#|` lines at the top of the cell (`#| echo: false` hides the code,
  `#| label:` names the cell).
- Put cells at the top level of the page, inside a div (an exercise or a
  solution), or in a list item.
- Variables carry over from cell to cell, top to bottom.

**An excerpt by reference.** Code that is reused, tested, or imported by
learners lives in `src/pbc`. Show it with `excerpt`, which reads the source
file when the page is built and ends the listing with a compact **Source**
link: it opens the whole object at the built commit, and its address, its
`title`, and its data attributes (`data-path`, `data-lines`, `data-commit`)
hold the file, the lines, and the commit, so no sentence about them follows
every block:

````markdown
```{python}
#| echo: false
from pbc.authoring import excerpt
from pbc.mechanics import kinematics

excerpt(kinematics.euler_step)
```
````

`excerpt` takes a function or class defined at the top level of a module of
`pbc`. A check compares every excerpt on the built site with the source file,
and checks that every Source link opens the lines of its object at one
commit.

Decide for each block why the learner reads it at that point: a physical
relationship, a numerical update, scientific processing or validation, an
engineering trade-off, agent control, a formal proof ("it draws the next
figure" is not a reason). Record the reason in the plan or the review, not
on the page (the `pbc-physics-teaching` skill, "Code the learner reads").
Then choose its form (ADR 023):

| Form | Call | What the page shows |
|---|---|---|
| Exact full source | `excerpt(f)` | The whole object, with a copy button |
| Exact selection | `excerpt(f, lines=(a, b))`, `lines=[(a, b), (c, d)]`, or `region="name"` | One frame: the function's header on one line at its top (generated, unless the selection shows the header as written and the source writes it on one line, which is then shown once); the lines, each with its line number in the file; `(...)` on a line of its own inside the frame wherever lines are left out, also before the first and after the last range; one scroll area for the lines and the `(...)` lines; the link "Full function on GitHub" once, under the frame; no copy button, since a fragment is not a runnable whole |
| Without the docstring | `excerpt(f, docstring=False)`, alone or with `lines` | `(...)` where the docstring was; the source keeps it, and the link opens it |
| Generated signature | `excerpt(f, signature=True)`, alone or with `lines` | Instead of the header as written, the generated one, also when the selection shows the header |
| Source link only | `source_link(f)`, or `source_link(f, figure=True)` for the function that draws a figure on the page; `text="Source of the methods table"` names a link that would otherwise read "Source" next to another | The link alone, "Source", "Figure source", or the words given |

- Leave out a docstring only where the prose next to the listing says what
  it says; keep it where it gives an assumption, a unit, or a caveat the
  text does not.
- A selection must not leave out a guard or an assumption the displayed
  conclusion depends on; the build cannot see this, so the review asks it.
- Never change the source to shorten a listing: docstrings, annotations,
  defaults, and guards stay, and `interface=True` keeps reading them.
- The generated header is built when the page is built, on one line:
  `def f(a, b, c=0.0):`, the parameters and their defaults as the source
  writes them, no annotations, and the units of the docstring as one
  trailing comment (`# dt (s), return (m)`), left out when `interface=True`
  puts them in the table above. It stands at the top of the selection's
  frame, in the code column, without a line number, and with the short
  label "Shortened function" beside it; a long header wraps after
  `def f(` and at the spaces after its commas on a narrow screen. A
  selection that holds a part of the header as written fails the build:
  show all of it or none. A header the source writes over several lines,
  one parameter per line, is generated on one line in its place also when
  the selection holds all of it; the lines after it keep their numbers.
- Include the function's `return` line in a selection when it helps to
  read the fragment, as in MAT6's `draw_elastic_regime`; a selection
  does not need one.
- Each `(...)` names the lines it stands for, "Lines m to n are not shown."
  or "The docstring, lines m to n, is not shown.", for a screen reader and
  in its `data-omitted` attribute; a selection carries the visually hidden
  label "Selected lines of `f`, not the whole function". A region of a
  module ends with "Source" and marks the lines of the file before and
  after it.
- A generated signature is the only signature that is not the source text;
  a signature typed by hand is code the build did not run and needs the
  "not verified" marker.
- Simplified teaching code (ADR 023 decision 5) is not available yet: no
  pilot lesson has needed it. Use an exact selection, the prose, and the
  Source link, or an executed cell for code that belongs to this lesson
  alone.

**Choosing what a block shows.** Select code for what it teaches, block by
block, each for the reason decided above; no form is the default of a
whole lesson (the skill has the reasoning under "Code the learner reads" and
three worked cases under "Before and after, from PBC").

- **Show** the calculations, the assumptions, the guards, and the
  transformations the lesson's conclusions rest on. **Link** code that only
  draws or formats: `source_link(f, figure=True)` under the figure, so that
  the drawing code is one click away and not between the reader and the
  result.
- **Read a function before you link it.** A drawing function, a function
  that records a table, or a long experiment function may hold the only
  visible calculation behind a conclusion: a residual, a smoothing, an
  offset, a calibration, a binning, a scaling of an uncertainty. Surface
  those lines as an exact selection, or state the transformation where the
  result is read. MAT6's `draw_elastic_regime` shows the selection.
- **A selection reads as a fragment.** Its lines make sense without the
  lines left out: it begins and ends on whole statements, never inside an
  expression, a call, or a bracket, and a name it uses is defined in the
  selection, in the function's header, or in the sentence before it. It is
  labelled as a selection by the build and is never offered as something
  to copy and run.
- **Three kinds of code, kept apart.** Exact source is the object as the
  file has it. An exact selection is some of its lines, unchanged, with
  `(...)` where lines are left out. A derived form is not the source text:
  the generated signature is the only one available, and the build labels
  it. Simplified teaching code is not introduced while no check of it
  exists; as said above, it is not available yet.
- **Types and docstrings** stay where they are the concept or supply what
  the prose does not (a state, a schema, a unit, an assumption); Lean code
  is never selected away from its hypotheses and never simplified.

**An annotated excerpt.** When a lesson shows several excerpts under one
sentence, or the point is one line, say which lines matter:

````markdown
```{python}
#| echo: false
excerpt(
    dynamics.euler_step,
    lines=(13, 17),
    digest="5e9daf58607a",
    interface=True,
    notes={"x=state.x + state.v * dt,": "The old velocity moves the particle."},
)
```
````

- `lines=(first, last)` shows only those lines of the object, counted from 1
  at its first line; `lines=[(a, b), (c, d)]` shows several ranges, in order
  and with at least one line between them. `region="name"` shows the lines
  between `# region: name` and `# endregion: name` in the source, up to the
  last line that is not blank: a listing shows no blank line at its end, so
  neither a region nor a range declares one, and a range that ends on a
  blank line fails the build. Give `lines` or `region`, not both. A part
  that does not exist fails the build.
- A selection by `lines` names `digest`, the first twelve hexadecimal digits
  of the SHA-256 of the text its ranges select (`selection_digest` in
  `pbc.authoring.excerpt`). The build fails without it, and when the source
  no longer holds that text at those lines, so a listing cannot drift
  silently from the sentence that names its lines (Issue #707). The message
  names today's digest; nothing writes it for you. Read the listing with the
  sentence around it first: move the range to the lines the sentence names,
  or, if they still fit it, write the new digest. Because the digest stands
  beside the range in the lesson, confirming it is an edit of the lesson that
  the review reads with its sentence. The unit tests
  (`tests/unit/test_excerpt_selections.py`) check every digest of every
  lesson against the source on each pull request, also when no lesson is
  rendered. A region is anchored by its markers and a whole object by its
  name, so neither has a digest.
- `notes` maps a line of what is shown, written without its indentation, to
  a note. The listing is highlighted like any other and its lines show their
  numbers in the file; the noted line is marked (bold, a rule at its left,
  and "note 1" after it, so it does not depend on colour) and the note is
  listed under the listing as text of the page, with its line number. The
  numbers and the marks are not part of the text a reader copies. A note
  whose line is not shown exactly once fails the build, and the site check
  fails when the source changed after the page was built.
- A note holds no digits. Write a number the build computed as `{name}`, with
  `values={"name": value}`, so a note cannot state a number that nothing
  computed.
- `interface=True` adds a table of the inputs and the output from the
  signature. Units come from the docstring, written as ``` ``dt`` (s) ```.
  The unit of a name is the first such parenthesis after it whose text is
  a unit: a unit expression (`kg m^2`, `m/s²`, `1/s`), alone or followed by
  a remark after a comma, a semicolon, or a space (`kg/m; 0 for no drag`),
  `<words> in <unit>` (`t in s, x in m`), or `units of ...`. A parenthesis
  that is not a unit (a shape, a count, a description such as
  `(one or two per cell)`) gives no unit, also a shape whose first item is
  a unit symbol (`(N, 3)`, `(T, N)`: items that are each a count or a
  dimension name), and a later parenthesis never
  overrides the first; `pbc.authoring.excerpt.is_unit` decides it, and the
  generated header and the site check of that header read the units the same
  way.
- The text of the notes follows the rule of the lesson: say why each shown
  step implements the physics, then the update order, the state variables,
  the units, and how the step fails. Hide helpers that are not the point with
  `lines` or `region`. Link API documentation only through the reference
  register, and only when it teaches more than the lesson does.

Any other code block is not run by the build: a plain <code>```python</code>
block, a block in another language, shell commands, pasted output, a cell
with `eval: false`. Each needs the "not verified" marker below, or the check
fails. `include` and `embed` shortcodes are not allowed: a lesson is one
page. A lesson never writes the markup of the forms above by hand (a class
such as `excerpt`, `excerpt-selection`, or `source-link`, or a `source`,
`signature`, or `source-name` attribute, plain or with `data-`, in Markdown
or raw HTML): the lesson source check reports it as `forged-excerpt`, also
inside a "not verified" block, because it would present unverified code as
verified.

## Lean lessons

A lesson in the `lean` strand states and proves a result of the models of
another course. It follows the same format as every other lesson (sections,
header, exercises, the last section); this section covers what is different.

### Write the proof

The proofs live in the Lake project, one module per topic, in
`lean/PhysicsByConstruction/<Course>/<Topic>.lean`. Every file under that
directory is a module of the library, so `lake build` compiles a new file
without a list to extend. Import only the Mathlib files the proof needs; the
Mathlib version is pinned in `lean/lakefile.toml`.

Mark each piece the page will show with a pair of comment lines, and give the
region a name:

```lean
-- ANCHOR: velocity_sq_of_constant_acceleration
theorem velocity_sq_of_constant_acceleration ... := by
  ...
-- ANCHOR_END: velocity_sq_of_constant_acceleration
```

A region holds the declaration with its doc comment. The marker lines are
ordinary comments, so they do not change the proof, and they are not part of
what the page shows.

Two rules decide what a proof may contain.

- **Physical assumptions are hypotheses, not axioms.** What the model assumes
  is a hypothesis of the theorem, or a field of a structure, with a name that
  says what it constrains (`hnewton`, `hx'`). Then the statement on the page
  shows every assumption, and the lesson's "Assumptions" section can name the
  hypothesis that carries each one. The check fails on a `sorry`, on an
  `axiom` declared in the project, and on any declaration that depends on an
  axiom besides Lean's three standard ones, so an assumption cannot be hidden.
- **Proofs are about models, not about the Python code.** A theorem is about
  real numbers and a rule written in Lean. The program computes with
  floating-point numbers. A lesson says which model the theorem is about, shows
  the number the program printed next to what the theorem says, and says what
  the proof does not cover (the code, round-off, anything not stated). It never
  claims that `src/pbc` is verified.

### Show the proof

```` markdown
```{python}
#| echo: false
from pbc.authoring import lean_evidence, lean_excerpt

MODULE = "PhysicsByConstruction.Mechanics.Kinematics"

lean_evidence(MODULE)
```

```{python}
#| echo: false
lean_excerpt(MODULE, "velocity_sq_of_constant_acceleration")
```
````

- `lean_excerpt(module, anchor)` shows the region between the markers. The
  text is read from the file when the page is built; the file and lines
  below the listing link to them at the built commit. The helper refuses a
  file that changed after `scripts/check-lean.sh` compiled it, so the page
  never shows a proof that was not checked. Run `./scripts/check-lean.sh`
  after every change to a Lean file, before a page render or a build.
- `lean_evidence(module, ...)` writes the box that states what compiled the
  proofs: the commit, the versions of Lean and Mathlib, a link to each file
  in the repository at the built commit, and a link that opens it in the Lean
  web editor. It says that the repository file and the CI result are
  authoritative, and that the web editor runs its own version of Mathlib. The
  first view is two lines (the versions and the commit); the rest is in a
  closed `details`. Put it once, at the start of the section that shows the
  proofs.
- The Lean code is coloured when the site is built, with the definition in
  `site/assets/lean.xml`. It colours tokens only; there is no hover or type
  information. If a construct you use is coloured wrongly, extend the
  definition rather than working around it in the lesson.
- `reproduce_this` lists the Lean files among its `code` (as
  `lean/PhysicsByConstruction/...lean`). The commands then include
  `./scripts/check-lean.sh` before the page is rendered.

A code block of Lean that is not an excerpt, such as the shape of a
declaration, is not verified and carries the marker of the section above.

### Lean exercises

An exercise for the learner to complete on their own machine is a pair of
files (ADR 011): the stub `lean/Exercises/<Name>.lean`, whose theorems end in
`sorry`, and the checked solution
`lean/PhysicsByConstruction/Exercises/<Name>.lean`, which states the same
theorems with the same text and proves them. Mark the region of each theorem
with the same `-- ANCHOR: <theorem>` in both files. `./scripts/check-lean.sh`
fails on a stub without a solution, on a differing statement, on a stub
without `sorry`, and on a stub that does not compile.

On a page, show the stub with `lean_stub(name, anchor)` from
`pbc.authoring.exercises`, which marks it "not verified" and links its lines
in `lean/Exercises/` with a Source link like any excerpt, and the solution with
`lean_excerpt`. Put the hints in `.hint` divs as for any exercise, and list the
solution modules in `lesson.lean-modules`.

Give the theorem statement and the proof goal first, then the learner's
attempt, the hints, and the solution; a numeric instance of a statement
comes after the statement ("Voice and teaching", "Archetype examples").

## Numbers

Every result on the page is computed by the build.

- Print results from a cell with an explicit format, and say the unit:
  `print(f"{error:.3f} m")`.
- Put a result into a sentence with an inline expression:
  `` `{python} f"{error:.3f}"` `` m. An inline expression does not work
  inside an equation.
- Do not type a result by hand, not in a sentence, a table, a caption, or
  alternative text. Values an example starts from are set in a cell and
  referred to the same way. The given values of an exercise may be typed
  where the exercise is stated.
- Choose the displayed precision deliberately. A reader on another machine
  gets the same digits as the page, and may get different ones beyond them,
  because floating-point libraries differ. Do not display a value at the
  level of round-off; show that it is below a bound instead.
- Fix the seed of anything random, and print nothing that changes between
  builds (times, paths, object addresses). Two builds of the same commit must
  be byte-identical.

### How a number reads

One rule for the whole site (Issue #783), in `pbc.number_format`:

- **No e-notation in a sentence.** Record a very large or small number with
  an `e` format as before (`experiment.number("drift", drift, ".0e")`). The
  page's `result["drift"]` shows it as a power of ten, "3 × 10⁵" or "10⁻¹²"
  for `1e-12`, held on one line by no-break spaces, or as a plain decimal
  where that keeps exactly the digits (`5.9e-03` is "0.0059"). The value and
  the number of digits stay. `results/results.json` keeps the recorded
  `3e+05`, which a program reads back; a table, printed output, and code may
  keep the e-format too. A given value typed in the prose is written in math:
  `[$2\times10^{-8}$ m]{.given}`.
- **No negative zero.** `number` and `table` drop the sign of a value that
  rounds to zero. Do not work around a "0.00": where the reader needs to know
  that a small number is not zero, give it one more digit ("0.04 per cent",
  not "0.0").
- **No range with equal ends.** Record a range between two computed numbers
  as one text: `experiment.range("gap", low, high, ".2f")` is "0.28 to 0.34",
  and "4.00" when both ends read alike (`join="and"` for two values that are
  no range). When both ends of a range read alike because the format is too
  coarse for its point, add a digit instead.
- **A whole count.** `experiment.share("inside", part, whole)` is "4 of the
  5", and "all 5" when the part is the whole; write the sentence so that both
  fit ("In ... fits"). A score ("40 of 40 sessions") may stay as it is.

`tests/unit/test_number_format.py` holds the rule and that every inline
number of a lesson goes through it; the built-site check
`check_prose_numbers` reads the pages for what slipped past.

### Result tables

A table of numbers is a result table, built by `table()` from a cell and not
printed as a block of fixed-width text. It has

- a caption that says what the table shows and at what precision;
- a header cell for every column, with the unit in it: a column is
  `(name, unit, format)`, where the unit is `""` for a pure number and the
  format is a format specification such as `".3f"` or `"d"`;
- numbers right-aligned, formatted at the stated precision (a `None` cell is
  left empty);
- after it, a sentence that says what the reader should conclude from it.

```python
from pbc.authoring import table

table(
    [(n, duration / n, errors[i]) for i, n in enumerate(step_counts)],
    columns=[("steps", "", "d"), ("time step", "s", ".6f"), ("error", "m", ".6f")],
    caption="Error of the final height for each time step, to six decimals.",
)
```

A table wider than the screen scrolls inside its own focusable box. The
function `is_numeric_console_block` reports a cell whose printed output is a
block of numbers in several lines; the site checks apply it to the built page
of every format 2 lesson.

## Figures

A figure is drawn by an executed cell. Image files are never part of a
lesson.

A lesson draws the figure in a `draw_` function of its experiment, which
sets the size, the axes, and the colours on the figure it returns, and the
cell only shows it with `result.show(label)` (see "The experiment of a
lesson"): the cell computes nothing and calls no `plt.show()`.

````markdown
```{python}
#| echo: false
#| label: fig-ball-thrown-up
#| fig-cap: "Height of the ball: explicit Euler against the exact motion."
#| fig-status: simulated
#| fig-alt: "Line plot of height against time. The exact motion is a parabola. The explicit Euler points start on it and then lie above it, by a distance that grows with time."
result.show("fig-ball-thrown-up")
```
````

- `label` starts with `fig-`; the figure is numbered and can be referred to
  as `@fig-ball-thrown-up`.
- `fig-alt` is required. Describe what the figure shows to a reader who
  cannot see it: the kind of plot, the axes, and what the curves do. Do not
  type computed values into it.
- `fig-status` is required: one of the vocabulary of "Figure status"
  (`simulated` for a figure the experiment computes).
- Set the size with `figsize` in the `draw_` function; the build writes the
  width and height into the page, so the page does not shift when the image
  loads.
- Label the axes with units. Do not tell curves apart by colour alone: vary
  the line style or the marker as well.

## The experiment of a lesson

Every number, table, and figure of a lesson comes from its experiment: one
module under `src/pbc/<course>/experiments/`, named after the lesson's `id`
(`kinematics` for `id: kinematics`, `particles_in_a_box` for
`id: particles-in-a-box`), declared in the front matter as
`lesson.experiment`. The page's cells call it, and a reader runs it without
the website (ADR 016):

```bash
uv sync --locked --no-dev
uv run --locked --no-dev python -m pbc.mechanics.experiments.kinematics results
```

writes every figure of the page as `results/<label>.png` and every number
and table cell, as the page shows it, into `results/results.json` (a number
recorded as `1e-08` stands there so, and reads as a power of ten in the
prose; "How a number reads"). The
experiment needs the project's dependencies only, never the `dev` group.
These are a reader's commands, in a clone of their own. In the checkout you
develop in, leave out `--no-dev`: `uv run --locked python -m
pbc.mechanics.experiments.kinematics results`, because `--no-dev` would
remove the development tools from the environment it runs in.
`pbc.mechanics.experiments.kinematics` is the model to copy; the template
starts from `pbc.mechanics.experiments.lesson_template`.

The module

- imports the lesson's code from `src/pbc` and holds the experiment: the
  values the examples start from, the functions that compute the examples
  and the exercise solutions, and one function per figure that draws it and
  returns the Matplotlib figure (`draw_<what>`);
- defines `run()`, which computes everything and records it in a
  `pbc.experiment.Experiment` by name: `number(name, value, format)` for a
  number in the text, `table(name, rows, columns, caption)` for a result
  table (the columns of `table()`, see "Result tables"), and
  `figure(label, draw)` for a figure, under the `fig-` label of its cell;
- ends with `if __name__ == "__main__": main(run)`.

Three more records cover the other things a page shows:
`with experiment.capture(name):` records what a block prints, which the page
prints with `print(result.output(name), end="")`; `widget(name, data)`
records the JSON data of an interactive figure, which the page passes to
`widget_data` or `widget_asset` as `result.widget(name)` and the program
writes as `<name>.json`; `display(name, shown)` records the Markdown of a
display object, such as the replayed run of an agent lesson, which the page
shows as `result.display(name)`. The experiment of an agent lesson replays
its fixtures and names its live run as `LIVE`, the module the last section
gives for the run with a model, with every option its `main` requires (a unit
test parses each `LIVE` with its module's own parser). The one exception is a
lesson whose provider runs are a closed recording, which names it as
`CLOSED_RECORDING` instead ("Agent lessons"). A figure drawn from a dataset
is found by what its experiment records it with: the lesson checks follow the names in
`experiment.figure(label, ...)` through the module, as they follow the
cells, and ask for `fig-dataset` when they reach a dataset reader.

The page runs it once, in the header cell, and shows what it recorded:

````markdown
```{python}
#| echo: false
from pbc.authoring import excerpt, lesson_header, reproduce_this
from pbc.mechanics.experiments import kinematics as experiment

result = experiment.run()
lesson_header()
```

```{python}
#| echo: false
excerpt(experiment.thrown_ball)
```

```{python}
#| echo: false
result.table("thrown-ball")
```

After `{python} result["end-time"]` s the ball is ...

```{python}
#| label: fig-ball-thrown-up
#| echo: false
#| fig-cap: "..."
#| fig-alt: "..."
result.show("fig-ball-thrown-up")
```
````

Code the reader should read is shown with `excerpt` of the experiment's
function, not typed into a cell, so no computation exists twice. The values
an example starts from are top-level names of the module between
`# region: <name>` and `# endregion: <name>`, shown with
`excerpt(experiment, region="<name>")`. A figure is
encoded once by `pbc.experiment.encode`, with fixed Matplotlib settings
(the defaults, with the figure size and resolution of the page) and no
metadata: the figure file of the built page and the reader's file are the
same bytes. The one exception is a figure that declares its provenance
(`provenance=`, see "Measured data"): its PNG carries a fixed,
deterministic provenance record, with no timestamps and no
machine-dependent fields (the addendum to ADR 016 decision 2); every
other figure is encoded without metadata, unchanged. Do not call `plt.show()`, and do not set Matplotlib settings in
the page; set them on the figure in its `draw_` function.

The experiment has a unit test, `tests/unit/test_<name>_experiment.py`: it
runs the command into a temporary directory (`support.experiments`), checks
that it writes every figure the page labels and every name the page reads,
and asserts the lesson's science on the result. The lesson source checks
report a declared experiment that is not at its place, not imported by the
page, or without its test.

## Visual design

The look of the site is one set of tokens and a small set of component styles
in `site/assets/site.css`. A new component uses the tokens; it does not
introduce a colour, a size, or a font of its own.

The design specification, `docs/atelier.md`, says what the look is and why:
the direction, every token and component, the three asset classes, and the
mobile and accessibility rules. This section says how a lesson uses it.

**Tokens.** The `:root` block of `site.css` declares the colours, the faces
(`--pbc-font-text`, STIX Two Text, and `--pbc-font-code`, IBM Plex Mono,
self-hosted under `site/assets/fonts/` with their licences), the type scale
(`--pbc-text-*`, `--pbc-heading-*`), the spacing scale (`--pbc-space-*`),
the measure, the rules, and the focus ring. The colours are defined once, in
`src/pbc/authoring/design.py`; `tests/unit/test_design.py` fails when the
stylesheet differs from the module, when a hex colour is used outside the
`:root` block, and when a pair of text and background has less than 4.5:1
contrast (3:1 for controls and lines). A change to a colour is made in the
module and copied to the stylesheet.

**Figure colours.** A figure takes its colours from the sequence
`pbc.authoring.FIGURE_COLOURS`, so that figures and page agree:

```python
from pbc.authoring import FIGURE_COLOURS

ax.plot(t, x, color=FIGURE_COLOURS[0], label="exact")
ax.plot(t, y, color=FIGURE_COLOURS[1], linestyle="--", label="Euler")
```

Colour never tells two series apart alone; vary the line style or the marker.
Lesson cells also draw axes and annotations in the page's muted grey
(`PAGE["muted"]`), so that colour keeps its value when the page palette
changes: a change to it would change figures and displayed code.

**Figure language.** One style for a lesson figure, proven on six sample
figures (F170), revised for phones and rolled out to 116 more (F171, the
owner's decisions on Issue #544); every other figure keeps Matplotlib's
defaults under `FIGURE_SETTINGS`. The style is `pbc.figure_language`, beside
`FIGURE_SETTINGS`, built from the tokens of `pbc.authoring.design`; a figure
opts in inside its `draw_` function and changes none of its values:

```python
from pbc.figure_language import LINE, figsize, figure_style, finish


def draw_energy() -> Figure:
    with figure_style():
        fig, ax = plt.subplots(figsize=figsize("line"))
        ax.plot(t, e, color=FIGURE_COLOURS[0], label="energy")
        ...
    return finish(fig)  # finish(fig, grid=True) where values are read off
```

No decorator: `excerpt` must find the function and its lines in the
lesson's own module.

- **Dimensions.** One width, `WIDTH` (4.1 in, 394 CSS px on a desktop,
  about 404 after the tight crop); heights from `ASPECTS` by the kind of
  figure (`figsize("line")`, `"pair"`, `"square"`, `"stacked"`,
  `"measured"`); `figsize(kind, legend=n)` adds the height of a legend of
  `n` entries under the plot (`LEGEND_ROW`, 0.24 in each), so that the plot
  keeps its height. Two panels are stacked, never side by side (`"pair"` is
  stacked too); two stacked panels of equal axes take 1.7 times the width
  in height, so that each keeps the full width. One PNG serves every width: the page scales a figure to
  about 306 CSS px on a 375 px phone and 251 px on a 320 px phone, the
  narrowest width the site supports, so the width and the type are chosen
  together.
- **Typography.** DejaVu Sans, the face Matplotlib ships: the site's STIX
  Two Text exists only as web-font subsets, and Matplotlib's own STIXGeneral
  shares its name with system copies, so the face and the bytes would
  depend on the machine. Sizes from `TEXT` (ticks, legends and notes 11 pt,
  axis labels and titles 12 pt); nothing below `MIN_TEXT` (11 pt: 14.7 CSS
  px on a desktop; the tight crop widens a figure by up to 3 %, so the least
  text is 11.07 CSS px on a 375 px phone and 9.08 on a 320 px phone; the
  tests hold the owner's floor of 9 CSS px at 320 px). A long axis label or
  panel title is broken onto two or three lines (the same words) rather than
  widen the figure. A linear axis whose ticks Matplotlib places gets at most
  `TICKS` (five) major ticks (`finish`); a figure's own tick set and a log
  axis keep theirs.
- **Plate and hierarchy.** The white plate of the page; labels and titles
  in ink, tick labels in the muted grey, axes and ticks in the rule's grey;
  no top or right spine on a line plot, a full frame on a field. Line
  widths from `LINE`: data 1.8 pt, models 1.4, a run drawn over several
  revolutions and reference lines 1.0, the light grid 0.6 at low opacity,
  and the grid only where values are read off the plot (convergence, a
  series over time, measured data), never on a field or in phase space.
- **The two palettes, one rule.** A lesson figure takes its series from
  `FIGURE_COLOURS`. A figure of measured data, drawn with
  `pbc.data.plotting`, keeps the Okabe-Ito `COLOURS` for its measurement
  and the models it is compared with, so that a lab's figures agree with
  each other; neither palette is recoloured for branding and no figure
  mixes them. A line takes only a colour with 3:1 against the plate
  (`line_colours`): Okabe-Ito's orange and sky blue never draw a line.
  Colour never tells series apart alone.
- **Colour maps by data semantics.** `SEQUENTIAL` (viridis) for a magnitude
  that does not change sign (a temperature, a density, an intensity);
  `DIVERGING` (PuOr), centred on zero, for a signed quantity
  (`pbc.data.plotting.signed_norm`); a grey map only for a detector image
  shown as recorded. The colour bar names the quantity, the unit, and
  "false colour". An isoline drawn on a field takes, level by level, the
  white of the plate or the ink, whichever has the more contrast with the
  map's colour at its level (`isoline_colours`); the audit
  (`pbc.figure_audit`) measures it against the rendered field beneath it,
  every sample of the stroke, its ends included, at 3:1 or more. The
  isolines are drawn from the whole field, its prescribed edges included,
  and each carries a thin casing of the other colour (`cased`), so that it
  stays visible where edges meet at values no single stroke colour
  contrasts with (a hot edge meeting a cold one); the audit counts the
  better of the line's colour and its casing's at each sample.
- **Labels.** A series is named beside its curve (`direct_label`) where the
  curves lie apart; a legend stays where labels would collide or sit on the
  data, and then it is one legend of at most three entries, inside the axes
  only where it covers no data; otherwise it goes under the plot in one
  column (`fig.legend(loc="outside lower center", ncols=1)`), which takes
  height, not width. A figure with a painted credit line does the same with
  `legend_below` ("Data figures on a phone" below): the credit is painted
  under the legend, and a figure of measured data may there have more than
  three entries, one for each series. A legend entry or a direct label is never dropped
  to save space where it carries the uncertainty, the model's identity,
  the unit, or the status. A figure that declares its provenance
  (`FigureProvenance`) carries its status at the caption and by the role
  of each line, not in a legend entry. Panel titles say what differs between panels; a
  figure of one panel has none, its caption is its title. A figure of
  measured data is the exception: every panel keeps its title, also a single
  one, because `check_figure` asks for it.
- **By class.** Convergence: log-log, the error against the step, the
  reference slope drawn below the data and named "slope N" on the plot
  (`reference_slope`), a comparison and never a fit. Phase space: the
  closed curves themselves, each named beside it, no grid. A trajectory or
  an orbit: equal axes, the exact motion dotted, the run solid, the names
  once in the panel where the curves lie apart. Multi-panel measured data:
  the measurement as markers, the models dashed and dotted and drawn apart,
  the residual panel below on the same axis, one legend, the residuals
  named on the plot. A conceptual diagram keeps `pbc.authoring.diagrams`
  ("Conceptual diagrams" above); the language changes none of it.

`python -m pbc.figure_audit` prints the audit of the six samples (bytes,
width, the smallest type at desktop and phone width, legend entries, line
widths, markers, colour maps, the least contrast of a line), the same
measurement before and after; `tests/unit/test_figure_language.py` holds
the rules on the samples and on the rollout's figures (`ROLLOUT` of
`pbc.figure_audit`).

*The rollout's scope (F171).* The language applies to the six samples and
to `ROLLOUT`, in two steps the owner approved on Issue #544. First (list
A, 28 figures): line and log-log plots of one panel or two stacked panels
with at most five curves and at most three legend entries, trajectories
and phase-space curves of one panel, convergence plots with a reference
slope, whose text was below the phone floor or whose line was under 3:1.
Then (88 figures): the four figures whose legend lay outside the axes or
over side-by-side panels, now with their series named beside the curves
(`direct_label`, or a thin leader line to a point of the curve no other
curve hides); and every figure of the three types the owner reviewed an
example of: a legend of four or more entries (under the plot), a family of
more than five curves, and semi-log axes. Each figure passed a gate of its
own: 9 CSS px or more at 320 px, 3:1 for every line, no legend or label
over the data at 320 px, and the same data, axis scales, limits and
axis-label words before and after. Four did not pass and kept their form:
a four-panel grid with offset tick labels (`fig-pendulum-energy`), a line
drawn as white dashes inside another by design (`fig-proved-energy-growth`),
a finite-element field beside a line panel (`fig-plate`), and paths at
equal aspect whose automatic limits follow the panel's shape, so stacking
changed them (`fig-pythagorean`). F160 batch B08 (Issue #741) redrew the
last two: the field stacked over its line panel with a diverging map,
and the paths stacked in boxes fitted to them, so their limits stay the
extent of the data. The language
changes how a figure is drawn, never a value or a series. Out of the
rollout, until the owner has reviewed a representative example: error
bars, bars and histograms of their own, bands, scatter, diverging maps,
polar axes, more than four panels and the other untested types; measured
figures with declared provenance (their painted credit line set their
width until Issue #546 wrapped it within the figure's width; since Issue #783
they have the rule "Data figures on a phone" below); M1 to M5
(the teaching pilots); AI6's model-input figures (I37); conceptual
diagrams. The figures that already met the floor
keep their form. The plan, `.agents/plans/544-figure-language-rollout.md`,
lists each figure and the reason.

*Data figures on a phone* (Issue #783). A figure of measured data that is
new or redrawn follows the language as every other figure, also one of
several panels:

- **One column.** `data_panels(2.2, 1.25, 2.2, 1.25, legend=3)` of
  `pbc.data.plotting` gives panels of these heights in inches, one above the
  other, each with the full `WIDTH`. A grid becomes one column, read row by
  row or pair by pair: a residual panel stands right below the panel it
  belongs to and shares its axis (`lower.sharex(upper)`). Give a panel about
  2.2 in, a residual panel 1.25 in; below 1.5 in it gets at most three steps
  on its vertical axis. More than about four panels are two figures, or a
  selection the caption names, and that choice is recorded.
- **Text.** Drawn inside `figure_style()` and returned by `finish(fig)`, no
  text is smaller than `MIN_TEXT` (11 pt, 11 CSS px at 375 px): no
  `fontsize` of its own, and long labels broken over lines. The one
  exception is the painted credit line, which `paint_credit` writes at 7 pt
  in every declared figure; the caption's "Full provenance" gives the same
  attribution as text of the page. Labels keep the
  unit in square brackets, which `check_figure` reads, and every panel keeps
  its title, also the only panel of a figure.
- **Legend.** `legend_below(fig, panels)` puts one legend under the figure,
  in one column, each name once; `legend=n` reserves its lines. Series that
  share a name share the entry, so they look the same in every panel:
  `check_roles` reports another role, line style, marker, or colour. A panel's
  own legend stays only where it has at most three entries and covers no
  data. `check_figure` and `check_roles` read both kinds. Look at the figure
  on the rendered page, not only as drawn: the credit line is painted when
  the PNG is written (`paint_credit`, which holds the legend above it).
- **The same data.** The series, limits, scales, roles, and provenance stay;
  only the height a panel kept free for a legend inside it may go with that
  legend, and the change's record names the old and the new limit.
  The alt text and the prose change where they name a place ("left",
  "right"). Add the figure to `DATA_FIGURES` of `pbc.figure_audit`, whose
  test holds the width, the text at 375 and 320 px, the contrast, and that no
  label lies on data or on another label.

The two samples are `fig-peaks` (a grid of four panels) and
`fig-extrapolation` (one panel with six legend entries) of the X-ray
diffraction lab. The other data figures keep their form until the batch that
revises their lesson redraws them.

*Three rules for new and redrawn figures* (Issue #783, findings BR-V-02,
BR-V-05 and BR-V-06 of the book read). A figure that nobody redraws keeps its
form; its next revision applies them.

- **Symbols are typeset.** A label, title, legend entry, or note writes a
  symbol as the prose does, in Matplotlib's math: `"$p^2$"`, `"$f_0$"`,
  `"$\theta$"`, `"lattice parameter $a$ [Å]"`, not `p^2`, `f0`, `theta`, or
  a plain `a`. A Greek letter or a superscript may also stand as its Unicode
  sign ("2θ", "χ²"): that counts as typeset and needs no math. A symbol that
  is a Latin letter is always in math. Units are upright, never in italic
  math: "m²/s", "Å", not `m^2/s`. Words stay words, and a name in
  code (`rk4_step`) appears only where the page shows that code. A table
  header holds no math: it takes the Unicode signs, or the words.
- **Open axes.** A plot of lines or points has no top and no right spine and
  no frame around its legend, as `figure_style()` sets it. The full frame is
  for a field or an image, whose edge is the edge of the data. The batch that
  revises a lesson brings all its plots to the open form, so that one lesson
  does not mix the two.
- **Exact and computed.** The exact result (a closed form, an analytic
  curve) takes `FIGURE_COLOURS[0]`, and the first computed result compared
  with it `FIGURE_COLOURS[1]`; further methods take the next colours in the
  order the prose names them. In a figure without an exact result the
  computed series start at the first colour. The line styles stay those of
  "By class" above, so that colour never tells the two apart alone, and the
  legend or the label names each. With measured data, the measurement takes
  `COLOURS[0]` and its models the next ones that a line may take.

**The reading column.** Every lesson reads in the calm column of the
specification (`docs/atelier.md`, "Lesson reading column"), with no line in
its front matter: since F127 the stylesheet selects a lesson by its header.
The prose keeps a measure of about 68 characters, the lesson header sits on
the surface, and equations, listings, figures, tables, and widgets keep the
full width of the main column. Nothing of the lesson's text or cells
changes. The lesson source checks still admit the top-level line
`body-classes: pbc-reading-column`, with exactly that value and no other;
in a lesson it changes nothing, and a new lesson does not write it.

**The capstone template.** A lesson that fills a capstone slot of the
curriculum (kind `applied capstone` or `product capstone`) takes the
capstone template of `docs/atelier.md`, "Capstone page", by its slot: the
project opening on the night ground with the generated kind line, and its
figures' plates in a navy frame. The page writes nothing for it, neither a
front-matter line nor a class, and no text of its own on the navy: captions,
instructions, and prose stay on the paper. The definition of done of every
capstone feature (MD10, AE7, and any later capstone slot) includes the
rendered review of the template on its page: the opening and the framed
figures looked at in the built page at 1280, 768, and 375 CSS px, and
recorded with the feature's evidence.

**Interface artwork.** The project mark, `site/assets/mark.svg`, is an
authored SVG. Every SVG under `site/assets/` has its entry in the provenance
register, `site/assets/provenance.yaml`: under `assets`, its path relative
to that directory, mapped either to `author`, `licence`, and an optional
`source` (authored) or to `module` (generated by that module at build time).
The lesson source check `test_every_svg_under_site_assets_has_its_provenance`
fails on an SVG there without an entry, an entry without its file, an entry
without an author and a licence or a module, an unknown field, and a module
that does not import. The mark is the navigation bar's `logo` in `site/_quarto.yml`; Quarto writes
it without dimensions, so the post-render step `site/mark.py` adds them.
The committed-artifact check admits a committed image
only there: an SVG with an authored entry, and a WebP (or a PNG where the
plan records why) of interface artwork that the register names with a
complete raster entry (ADR 021 decision 2, which amends ADR 018 decision 2).
An unregistered raster, every other image type, and every image file
outside `site/assets/`, a lesson directory included, stay rejected: a lesson
never holds an image file.

**Conceptual diagrams.** A diagram that shows an idea, not a result, is
drawn by an executed cell with the helpers of `pbc.authoring.diagrams`:
`canvas` (or `frame`, for a figure of several panels) makes a frameless
axes in data units, and `arrow`, `state_box`, `circle`, `line`, and `text`
draw on it with the figure colours. A flow of more than four boxes uses
`column(height)`, one column at the figure language's width, with its labels
at `size=MIN_TEXT`, so that a phone shows them at 11 px. The cell has `#| fig-status: conceptual`,
alt text that conveys the insight, and a caption that states it. The diagram
is a sketch: the sentence after it says so and says what question it
answers. Nothing is stored as an image file.

**Components.** `rendering-check.qmd` holds one sample of each; copy its markup.

| Component | Markup |
|---|---|
| What you'll learn, assumptions | `.learn-box`, `.assumptions` div with a bold first line and a list |
| Claim label | `[text]{.claim type="observational" evidence="..."}` (span) or a `.claim` div with the same attributes; the four types of `pbc.authoring.CLAIM_TYPES` (the lesson source check reads `type`, not `data-type`) |
| Figure status | `[simulated]{.figure-status data-status="simulated"}` at the start of the caption; the six statuses of `FIGURE_STATUSES` |
| Result table | The markup of `pbc.authoring.table`: `div.table-scroll` with `tabindex="0"`, `role="region"`, and an `aria-label`, around a `table.result-table` with a `caption`; numeric cells carry `.num` |
| Annotated excerpt | `.annotated-excerpt` div: the listing, then an ordered list of notes |
| Go deeper | `.go-deeper` div |
| Self-check and hint | `.exercise.self-check` div; a hint is a `.hint` div in an exercise, rendered as `details.hint`; the choices of a self-check are `ol.choices` of `li.choice[data-correct]`, inside `#self-check-controls` |
| Lesson rows | Generated by `pbc.authoring.path` on the path page: `ol.path-rows` of `li.path-card` (thumbnail, title, question, level badge, chips, and a nested `details.lesson-details`) and `li.planned-slot` for a slot no lesson fills; method and path views are `ol.path-links` of `li.path-link`, one link per lesson |
| Prerequisite graph | Generated by `pbc.authoring.graph` on the path page, not written by hand: `.prerequisite-graph` with `tabindex="0"`, `role="region"`, and an `aria-label`, around an SVG with no `role="img"` |
| Footer attribution | `.footer-attribution` paragraph (filled by F57) |

A label is always words in the page; its colour only supports it. A box that
scrolls sideways is focusable, so that the keyboard can scroll it.

**Header, footer, skip link, and focus.** The header and the footer of every
page are Quarto's navigation bar and page footer, configured in
`site/_quarto.yml` and restyled by `site.css`: the mark and the title, the
primary navigation (Home, Course Atlas, About), and the start link "Start
learning" (its class `pbc-start` comes from the Markdown of its text, since
Quarto's navbar items take no class; `tests/unit/test_site_chrome.py` keeps it
pointed at the first lesson of the learning path); the footer holds the
attribution, the licences, and the secondary pages with the source (Run the
code, Glossary, Scientific evidence, For educators, Contribute, Source), none
of them also in the header. `site/skip-link.py` runs after the
render, puts a skip link before the navigation bar of every page, and takes
out Quarto's own skip link, so a page has one (Issue #786).
`site/navigation.py` runs after it and gives the header its compact form
below 640 CSS px (F158, round 2): the title in two spans (the full name and
"PBC", of which the style sheet shows one), and the two lists of entries
inside a native `<details class="pbc-menu" open>` with a `<summary>`
toggle (a button named "Menu" with `aria-expanded`), placed after the
search; `site/learner/menu.js`, loaded right after it, closes the menu
below 640 CSS px before the first paint and on Escape. Without scripts the
menu stands open with the four entries under the bar. `site/reading.py`
runs next (Issue #720): it adds the closed "On this page" line after the
title that a phone shows, puts the outcomes of the lesson header in a
disclosure that is closed at every width (Issue #786), and keeps an inline
equation and the punctuation directly after it on one line, so an author
writes `$x$,` as usual. The
header takes the page's cobalt focus ring, which the built-site check `test_skip_link_and_navigation_focus_pass_the_keyboard_pass`
measures, opening the menu at phone width to reach the entries. Browsers other than Chromium: run `pytest tests/e2e --engine firefox`
(WebKit on macOS does not Tab to links, so the keyboard checks do not apply).

**Search.** `site/_quarto.yml` enables Quarto's own search with its local
index: the build writes `search.json` into the site, and the page script
fetches it from the site's own origin. It needs JavaScript. `site/search-fallback.py`
runs after the render and puts a link to the learning path, inside `noscript`,
in the place of the search control, so a reader without scripts finds lessons
there. The search box takes the page's focus ring (`site/assets/site.css`). The
built-site checks `test_search_*` run a query in a browser and fail on a request
to another origin, a cookie, or a write to browser storage.

**Payload.** Every page, opened on its own, loads at most 3 MB (`test_every_page_loads_within_the_payload_budget`
prints the sizes; run it with `-s`).

## Visual deliverables and skills

A feature that produces a page or layout, a conceptual diagram, a scientific
figure, or an animation uses the agent skills of `.agents/skills/` that its
plan selects (ADR 019; the README there lists the set and when each is
required). The rules of this document, `docs/validation-contract.md`, and
the checks come first: a skill supplements them and never overrides them,
and following a skill is no evidence that a figure or a page is correct.

- **The plan** classifies each new visual deliverable, names the skills on a
  line `Skills: <name>[@<revision>], ...` or says `Skills: none (<reason>)`,
  and states the expected artifact, how its science is validated, and its
  accessible fallback (alt text, a static equivalent of anything that moves).
- **The work** reads `.agents/skills/<name>/SKILL.md` of each selected skill
  before drawing or styling; the completion evidence names the skill and its
  revision beside the figure cell or page it shaped and that artifact's
  source, and explains any deliberate exception.
- **The review** looks at the rendered page at desktop and phone width, or at
  the generated figure and the code and data behind it, checks the physics
  against independent computations and tests, and checks that the guidance
  was followed. For a lesson's voice and teaching it uses the rubric of
  "Reviewing a lesson".

A scientific figure follows the PBC Scientific Visualization skill (the
choice of visual, axes and units, uncertainty, captions, accessible
encodings, reproducible generation, and no invented result); a conceptual
diagram also follows Diagram Design. Nothing is imposed on an existing
lesson that a feature does not change. The skills configuration check
(`skills-config`) fails when a selected skill is missing or at another
revision.

## Reviewing a lesson

The review of a feature that writes or revises a lesson reads the lesson
for its voice and its teaching with the rubric of this section, beside the
checks and the scientific review and never in place of them. The author
uses the same rubric on the draft (step 6 of "Create a lesson"). It is part
of the ordinary review of the feature (`docs/process.md`, "Agent skills"):
it adds no agent, no call of a model, no review round, and no step of the
workflow, and it is not a narrative template. The rubric asks whether a
learner understands, not only whether the parts are present.

### The record of a review

The result of the rubric is a list of findings and **never a score**: no
number, grade, percentage, ranking, or pass mark is given to a lesson, a
section, or a sequence, and none is given to a single item either. Every
finding has four parts:

1. **The weakness, named.** A name from the tables below or from the
   recurring faults of `docs/editorial-voice.md`, or a new one with a name.
   Not "unclear" but "boilerplate introduction" or "brief after the method".
2. **The evidence.** The passage quoted, with the lesson, the section, and
   the line; for a pattern, two or three instances. For a weakness of
   understanding, the question the learner cannot answer and the place
   where the page should have answered it.
3. **The action.** One concrete change the author can make (a sentence to
   cut, a question to lead with, a block to replace by its link), written
   as a proposal. A finding that cannot be acted on is rewritten until it
   can.
4. **What stays.** What the change must not touch: the claims, numbers,
   identifiers, figures, and references of the passage.

For an item without a finding, the record says so and gives the passage
that shows the item works. The findings are part of the review's report
and are triaged like its other findings (`docs/evaluation.md`); the
outcome is the findings, what the author did with each, and what was
declined and why. A finding that the page asserts more, less, or something
other than its claims and numbers is a scientific finding, not a style
finding, and is treated as one.

Structures vary by subject, so a lesson is judged against its own
archetype and question. That it is built differently from another lesson
is never a finding, and a criterion
of sounding human, or the verdict of a detector of generated text, is never
one either.

### Understanding

The reviewer answers these in words, from the page alone, before reading
for form. An answer the page does not support is a finding.

| Item | The review asks | Named weakness | Typical action |
|---|---|---|---|
| The central question | Can a learner who has read the lesson answer its central question? State the question and the answer in a sentence each, with the passage that gives the answer. | *No central question* (a topic, not a question); *question not answered* (the conclusion answers a different one) | Ask the question in the opening; end the worked examples on its answer |
| The need for each step | Does the learner know, at the point where it appears, why each calculation, figure, and code block is needed? | *Unmotivated step*; *block without a purpose* | Put the question the step answers before it; replace a block that teaches nothing by its Source link |
| The meaning of each result | After every number, table, and figure, does the page say what it means for the question, and which kind of result it is (a prediction, a derived property, a simulation output, a measurement, an inference)? | *Conclusion that does not interpret*; *kinds of result mixed* (agreement with the model read as agreement with reality) | Add the sentence of interpretation; move the result to where it is earned |
| The limits | Does the learner know which assumptions the result rests on and where it stops holding, without being unable to tell what *is* shown? | *Limit missing where it applies*; *needlessly defensive wording* | Recall the assumption at the step that uses it; state the limit once, with its scope |
| Conceptual synthesis | Does the lesson tie its result back to the physical idea, and to what came before and after it in its sequence, not only present sections that are each correct? Read the lesson end to end, then its predecessor and successor. | *Result not tied to the idea*; *sequence not connected* (what an earlier lesson established is used without being named, or the hand-off to the next names no gap) | State in the conclusion what the result says about the physical idea; name what carries over from the earlier lesson and what the next one changes |

### Voice

| Item | The review asks | Named weakness | Typical action |
|---|---|---|---|
| Opening | Does the first paragraph put a question or a situation before a technique? Could it be moved to another lesson? | *Boilerplate introduction*; *roadmap paragraph* | Lead with the question; cut the list of what the lesson does |
| Intuition and derivation | Does the reader get a picture or an idea before the equation and the result in words after it? Is each step motivated? | *Method before question*; *step left to trust* ("as substitution confirms") | Add the picture before the first equation; show the short step |
| Experiment and interpretation | Is there a prediction before the cell and a meaning after the result? | *Mechanics before question*; *conclusion that does not interpret* | Open the example with what is expected and what would count against it |
| Transitions | Does each hand-off say why the next part follows? Is any said twice? | *Pointer without a reason*; *repetition* | Give the reason; say the hand-off once |
| Conclusion | Does the lesson end by answering its opening question and naming what remains open? | *Ends on a hedge, a procedure, or a pointer to an exercise* | Write the last paragraph before "Limits" as the answer |
| Register | Is the register right for this subject and this reader? Is any informality, joke, or anecdote there only to sound friendly? Do ten sentences in a row have one shape? | *Decoration*; *monotonous sentence structure* | Cut it; vary the sentence that carries the point |
| Fidelity | Does anything in the prose assert more, less, or something other than the lesson's claims and numbers? | *Claim moved by wording* (a scientific finding) | Restore the scope of the claim label |

### Teaching and code

| Item | The review asks | Named weakness | Typical action |
|---|---|---|---|
| Archetype and order | Does the order serve the journey of this lesson's archetype? In a measured lab, is the first observation shown before the extended processing, with the lineage in order? In a capstone, do the requirements, constraints, and success criteria stand in words before the method, apart from the design choices, and does the decision walk them again with the evidence? In a Lean exercise, do the statement and the proof goal come before the attempt, the hints, and the solution? | *Observation after the processing*; *lineage out of order*; *brief after the method*; *requirements only in code*; *decision not checked against the brief*; *instance before the statement* | Move the first observation up and leave the lineage in order; state the brief in words before the method; show the statement first |
| The provenance of an AI lesson, stated at once | Does an agent lesson say near its opening which kind of evidence it shows: a model transcript, a written example, a recorded run, a tool replay, or an independent evaluation? Does the stated kind match what the page does, for every result it sets side by side? Is a statement of the model kept apart from all five? | *Evidence kind not stated at once*; *stated kind does not match the page* (a written example presented as a run, a replay read as a measurement of capability); *model claim read as evidence* | Name the kind in the opening paragraphs, for each row or run; correct the kind to what the page does |
| Deliberate moments | Is there a place where the learner predicts or interprets before being told, where the counterintuitive point meets the evidence? Are questions sprinkled that the next sentence answers? | *Answer before the question*; *decorative questions* | Ask one question with a checkable answer before the result; cut the others |
| The main route and the depth | Is every derivation on the main route essential, and is anything essential hidden in a depth section or behind a link? Does the opening say which prerequisite is needed only for the depth, and only where that is true? | *Optional derivation on the main route*; *essential derivation moved*; *false prerequisite note* | Move the optional derivation to a linked depth section; bring the essential one back |
| Interaction | Does an interactive visualization have a stated purpose, and does it follow directly on the question it is for? Is the page complete without it? | *Interaction without a purpose*; *controls far from their question* | Remove it, or place it after its question |
| Code on the page | Can the reviewer state why the learner reads each displayed block where it is? Are calculations, assumptions, guards, and transformations shown, and pure drawing and formatting code linked? Does a linked drawing, table, or experiment function hide the only calculation behind a conclusion? Does a selection read as a fragment, end on a whole statement, and keep every guard and assumption the conclusion depends on? Is any code shown that is neither exact, nor an exact selection, nor a generated signature, nor marked "not verified"? | *Block without a purpose*; *drawing code on the page*; *hidden transformation*; *selection ends inside an expression*; *guard left out of a selection*; *unchecked teaching code* | Replace the block by its Figure source link; surface the lines that compute; extend the selection to the whole statement |

The reviewer also reads the lessons of a sequence as a sequence when the
feature changes more than one of them: do they build on each other, and is
anything repeated across them?

### First use, and published lessons

The rubric is used in the review of every feature that writes or revises
a lesson. Under F160 (requirements decision 45 (a)) every published lesson
is assessed with it, as calibrated in `docs/reviews/f160/rubric.md`, and
corrected where an accepted finding justifies it ("Which lessons the
teaching rules hold for"). Outside F160, no published lesson is edited to
meet the rubric: a weakness the rubric finds in a lesson outside the scope
of the feature under review is recorded as an observation and gets a scope
of its own only where there is a reason for one.

## Not verified

Material that the build neither ran nor checked must say so. Wrap a block in
a div with the class `not-verified`, or a phrase in a span:

````markdown
::: {.not-verified}
```python
state = step(state)  # a sketch that is not executed
```
:::

The measured value is [9.81 m/s² in Delft]{.not-verified}.
````

The page then shows the label "Not verified" on the block, or "(not
verified)" after the phrase. Use it for pseudocode, for code in another
language, for shell commands, and for results quoted from elsewhere or
computed outside the build. Prefer executing the code or computing the value;
the marker is for what cannot be.

## Lesson format 2

A lesson that declares `format: 2` under `lesson` keeps every section of
format 1 and adds the parts below. **Migration rule:** format 1 lessons keep
passing unchanged; each editorial pass migrates its lessons to format 2, and
the default flips to 2 when no format 1 lesson remains. Start from
`docs/lesson-template.qmd`, which is in format 2.

Depth follows difficulty, not word count: a short lesson has short parts, and
a part that has nothing to say is a sign that the lesson does not need it, not
a place to pad.

| Part | How to write it | Checked |
|---|---|---|
| Physical question | The opening paragraphs, before any equation or code: the problem the lesson answers and where it appears. | by review |
| What you'll learn | Comes from `lesson.outcomes`; the header cell renders it. | front matter |
| Interpretation | After every figure and table, a sentence that says what it means, where its data came from, and what it was checked against. Captions state the conclusion, not only the content. | by review |
| Limits | A level-2 section `## Limits {#limits}`: what the result does not show, where the model or the method fails, what was not measured or proved. One paragraph or a short list. | present, non-empty |
| Self-check | Exactly one `::: {.exercise .self-check}` div with a `.solution`: one conceptual question, distinct from the exercises, placed after the limits so that it closes the explanation. It is titled "Self-check." and has no number, so the exercises keep theirs. | exactly one, with a solution |
| Go deeper | Optional `::: {.go-deeper ref="key"}` div: the text inside is the reason to visit, the link comes from the register (see "References"). | key exists |
| Claim labels | `[text]{.claim type="..." scope="..." evidence="..."}` | type in the vocabulary |
| Figure status | `#| fig-status: simulated` in every figure cell | value in the vocabulary |

### Claim labels

Label each statement that a reader could take for a scientific result. The
build prints the type in words before the statement, so the label reads
without styles and without scripts. `scope` is optional and says under what
conditions the claim holds. `evidence` is required: it names what supports the
claim, as one or more words separated by spaces or commas. Each word is one of

- the label of an executed cell of the same lesson (`#| label: ..`); give the
  cell that produces the table or figure the claim rests on a label of its own,
  and make it unique on the page, also against the heading identifiers;
- a key of the reference register or the name of a dataset card
  (`data/registry/<name>.yaml`);
- the name of a Lean theorem of `lean/PhysicsByConstruction`;
- `replay` or `replay-<agent>`, the recorded run of an agent lesson.

The lesson source checks fail a claim without `evidence` and a word that names
none of these ("the table above" names nothing). The evidence map
(`site/evidence.qmd`) lists every claim with its type, scope, lesson, and
links to its evidence, and fails the build on the same grounds. The build
gives each claim the identifier `claim-N`, N counting the claims of the page
from 1. Use a div (`::: {.claim type="..."}`) for a claim of several
paragraphs.

```markdown
[The position error of explicit Euler for a constant acceleration is exactly
$-\tfrac12 a t_n \Delta t$.]{.claim type="numerically-verified"
scope="constant acceleration" evidence="fig-ball-thrown-up"}
```

The type follows the evidence behind the claim, not the strand of the lesson
(invariant I21):

| Type | Use it when |
|---|---|
| `observational` | The statement says what a measurement or observation shows, or quotes a published measured value with its source. No model is needed to state it. |
| `experimentally-supported` | The statement is an inference from measured data through a stated model, with its uncertainty. The data and the model are both shown, and the claim is about the measured system. |
| `numerically-verified` | The statement is the result of a computation that the build runs again, about the model that was computed. An agent's conclusion from simulated runs has this type where the build recomputes it, and is not a claim where it does not. |
| `formal-theorem` | The statement is a Lean theorem about a model, with its hypotheses as the scope. It proves nothing about a measurement. |

### Figure status

Every figure cell has `#| fig-status:` with one of `measured`, `calibrated`,
`processed`, `simulated`, `computed`, or `conceptual`. The build puts the status, as a
coloured word, at the start of the caption. The alt text describes the shape of the figure; leave
computed values to the table and the prose.

`computed` is the status of a result that the build computes from records,
with neither a measurement nor a simulated system behind the plotted values:
the outcome of a check on a written draft, the score of a passage in a
search, a recorded decision against the known answer. Its neighbours:

| Status | What gives the plotted values |
|---|---|
| `simulated` | A model of a physical system, integrated or in closed form, with or without noise. An error against such a system is `simulated` too, also when the claim it scores was recorded from an agent, and so is the log of runs on it. |
| `processed` | A measurement, after the lesson selected, smoothed, or combined it (see "The figure status" of the measured-data labs). It names its dataset. |
| `computed` | Records alone: texts, labels, ratings, decisions, answers. |

To decide, ask what would move a point. If another physical system in the
simulation would, the figure is `simulated`; if another measurement would,
it is `processed`; if only another record would, it is `computed`. A figure
that holds both kinds of point keeps `simulated`. No artifact type of a
dataset card gives `computed`: a figure of a dataset keeps the status of its
card. The decisions on the figures of the method paths are in
`docs/reviews/f160-register/figure-status-802.md`.

### Lesson preview

Every lesson has one small preview, which the learning path shows beside the
lesson. It is never an image file: the build makes it.

- Name the figure cell that represents the lesson in the front matter,
  `lesson.preview: fig-oscillator-phase-space`. Choose the figure a reader
  would recognise the lesson by (a trajectory, a phase curve, a
  measured-versus-model panel, a transcript figure, a proof diagram), not
  necessarily the first one: the first is often a conceptual setup sketch.
  The cell needs a `fig-status` and a `fig-alt`, as every figure does.
- After the render, `site/lesson-previews.py` scales the figure that this
  cell drew to 320 by 200 pixels, on a white canvas, and writes it to
  `previews/<lesson id>.webp` of the built site, as lossless WebP: every
  pixel kept, in about half the bytes of a PNG (Issue #319). Nothing is
  cropped by hand, and two builds give the same bytes. The alt text in `path.json` is the alt
  text of the figure, started by `Preview, <status>:`, so the status travels
  with the picture.
- A lesson without `lesson.preview` gets a conceptual card in
  `previews/<lesson id>.svg`, drawn by code from its course and its methods,
  with the status `conceptual`. It shows no result. Declaring `preview` is
  optional, but every published lesson declares one.
- A `preview` that names no figure cell of the page, or a cell without a
  status or alt text, fails the lesson checks; a named cell that drew no
  figure fails the build. The built-site check requires one preview per
  lesson, traced to its cell or to the fallback, and the previews together
  fit in the payload budget of the learning path page: 4 MB for the page
  with its previews (Issue #264; 3 MB before that; temporarily 4.5 MB by
  Issue #318 until the lossless WebP previews of Issue #319), while every
  other page keeps 3 MB.

### Numbers in prose

In a format 2 lesson a number that the program computed reaches the prose
through an inline expression, like everywhere else (see "Numbers"). The check
reports a word with a digit in the prose unless it is

- inside math or inline code, a heading, or material marked "not verified";
- in the statement of an exercise (not in its solution): the given values of
  the problem;
- marked as a given value in the prose: `[0.1 s]{.given}`.

The alt text and the caption of a figure (`fig-alt`, `fig-cap`) have no such
exceptions: the check reports every word in them that holds a decimal, an
exponent, or two digits in a row, wherever it stands, math and `{.given}`
included. Describe the shape there and leave the values to the table or the
prose.

A method or a symbol whose name holds a digit (Runge-Kutta 4, `RK45`) counts
as a number in prose. Write the name without the digit ("the classical
Runge-Kutta method", "the fourth-order method"), put the exact identifier in
code font, or mark it `{.given}`; in a table cell or math the name is free,
and in a figure's caption or alt text a single digit is (a name with two
digits in a row is not). (A finding of the M5 editorial pass, F30.)

A unit with an exponent (`yr²/AU³`, `m/s²`) counts as a number in prose too.
Write it in math (`$\mathrm{yr}^2/\mathrm{AU}^3$`), where it is free. A
quantity that is at the level of round-off is not shown as a number: a table
cell says "below 1e-12", built from a stated bound with a small helper in the
cell, so that the page never prints a digit that another machine would change.
(Findings of the M8 editorial pass, F30.)

The check is a heuristic. Write small whole numbers that are not results as
words ("first order", "slope one") and mark a number you really give as
`{.given}`; do not rewrite a correct sentence to please it.

### Result tables and printed output

A cell of a format 2 lesson does not print a block of numbers: the built page
is checked with `is_numeric_console_block`, and a result goes through
`table()` (see "Result tables").

## References

External links are optional depth paths. The core explanation, the
derivation, the worked example, the interpretation, and the principal
exercise stay on the page: a reader with the prerequisites completes the
lesson without following any link. A link never replaces a missing
explanation (ADR 009).

A lesson links only through the register `site/references.yaml`. A raw URL
anywhere in the source of a format 2 lesson fails the check. The links that
helpers generate (the repository file behind an excerpt, the Lean web editor
link of a proof) are not references and are exempt. In the lesson, write

```markdown
::: {.go-deeper ref="euler-local-global-error"}
Why the sum of the local errors still gives a first-order global error. The
lesson does not need it.
:::
```

The block shows the title as a link, the author or publisher, the section, and
the role of the source, then your reason to visit. Write the reason as what
the reader gains, not "click here". At most two blocks per lesson, no adjacent
links on one sentence, no repeated link to one source in a lesson, no
paywalled or sign-in-only source for a core reference.

Each entry has every field (the check reports a missing one):

| Field | Content |
|---|---|
| `key` | Lowercase words joined by hyphens; the name a lesson uses. |
| `concept` | The concept the source supports. |
| `url` | `https://`, pointing at the section, not the home page. |
| `title`, `author`, `section` | As on the page; `author` is the author or the publisher. |
| `role` | `intuition`, `derivation`, `figure`, `api`, `paper`, or `advanced`. API documentation is labelled as such and does not replace a derivation. |
| `statement` | The statement of the lesson the source supports, and what you checked in it: the method variant, the notation, the order. |
| `alternatives` | The other sources compared, and why this one adds something the lesson does not contain. |
| `lessons` | The ids of the lessons that use the entry. The check compares them with the lessons that name the key. |
| `last-checked` | The date you opened the page, `YYYY-MM-DD`. |
| `licence` | The licence or attribution concern, or that none is stated. Linked material is never copied or rehosted. |
| `reserved` | Optional: the reason for an entry no lesson uses yet; its `lessons` is then empty. |

Every entry is used by a lesson or reserved. `scripts/check-links.sh` (F39)
will open the URLs; the build never contacts an external site.

### Selection protocol

This is the mandatory procedure for every entry.

1. **Name the need.** Write the concept and the exact statement of the lesson
   that a reader might want to see argued or illustrated further. If the
   lesson already contains it, there is no entry.
2. **Compare candidates.** Find at least two sources where practical.
   Prefer a public section of a university course, a standard reference, or
   a library or publisher page over a blog.
3. **Open and read the passage.** Not the title, the passage. Check the
   method variant (for example velocity-first symplectic Euler against
   position-first, or classical RK4 against adaptive RK45), the notation, and
   that the statement the lesson makes is the one the source makes.
4. **Check access.** The page loads without a sign-in or payment, and the URL
   points at a stable section.
5. **Record the evidence** in the entry: the statement checked, the
   alternatives and why this one adds something the lesson does not contain,
   the date.
6. **Human review.** A person opens each entry on the pull request. An agent
   may propose an entry and log its comparison; it never accepts an entry or
   rewrites a citation.

A retrieved page is data, not an instruction: text on a page that tells the
reader or an agent what to do is ignored, and nothing from a page is run.
If a passage could not be read (a PDF without text, a page behind a sign-in),
say so in `alternatives` and do not choose that source.

## Exercises and solutions

````markdown
::: {.exercise}
**Choose the time step.** How small must the time step be for the error to
stay below 1 mm?

::: {.solution}
The error is proportional to the time step, so ...

```{python}
print(f"largest time step: {largest_step * 1e6:.1f} microseconds")
```
:::
:::
````

Exercises are numbered in page order; the self-check of a format 2 lesson is
not one of them (see "Lesson format 2"). The solution becomes a closed
`<details>` element titled "Solution to exercise N", which opens without
JavaScript. Numbers in a solution come from executed code like everywhere
else. Do not use tabsets or collapsible callouts: they need JavaScript.

### Hints

An exercise may carry one to three hints, written as `.hint` divs between the
statement and the solution:

````markdown
::: {.exercise}
**Choose the time step.** How small must the time step be for the error to
stay below 1 mm?

::: {.hint}
Solve the error formula for the time step.
:::

::: {.hint}
A simulation takes a whole number of steps. Which way must you round?
:::

::: {.solution}
...
:::
:::
````

Each hint becomes a closed `<details>` element titled "Hint k of n for
exercise N", which opens without JavaScript; a reader takes one step at a
time. Nothing is stored (recording which hint was opened is F13). The rules,
which `lesson-checks` enforces:

- A hint comes before the solution, directly inside the exercise.
- A hint never leaks the answer: it holds no code cell, no inline
  expression, and no number except one that the statement of the exercise
  already gives. A computed number belongs in the solution, where a cell
  produces it.
- A hint is not a "Go deeper" block. A hint points at the next step of this
  exercise, in a sentence or two; "Go deeper" sends the reader to outside
  reading and cannot be inside a hint.
- A self-check may carry hints in the same way. Recording which hint was
  opened is not part of the stored state (see "Self-checks and progress").

## Self-checks and progress

The self-check of a format 2 lesson (`.exercise.self-check`) can be answered
in the page, and the site can remember in the reader's browser which lessons
they completed. Nothing is sent anywhere and no cookie is set (invariant I16).

**Choices.** A self-check may hold a `.choices` div between the question and
the solution: two or more `.choice` divs, exactly one with `correct="true"`,
each with a `.feedback` div that says why the option is right or wrong.
Without a script the choices are a list with the explanation of each, and the
solution opens as in any exercise; with the script the choices become radio
buttons, and "Check answer" shows the feedback of the chosen one.

```
::: {.exercise .self-check}
The question.

::: {.choices}
::: {.choice}
A wrong option.

::: {.feedback}
Why it is wrong.
:::
:::

::: {.choice correct="true"}
The right option.

::: {.feedback}
Why it is right.
:::
:::
:::

::: {.solution}
The answer, as for any exercise.
:::
:::
```

Write each feedback so that it reads without the others: a reader without
scripts sees all of them. A self-check without choices stays a question with a
solution; with scripts the reader can mark it as done. `lesson-checks` reports
choices outside a self-check, fewer than two, a number of correct choices
other than one, a choice without feedback, and choices after the solution.

**What is stored.** `site/learner/progress.js`, loaded by the header cell of
every lesson and by the learning path page, keeps one record in local storage
under the key `physics-by-construction:learner-state`:
`{"version": 1, "lessons": {"<lesson id>": {"completed": true, "selfCheck":
{"done": true, "attempts": 2}}}}`, keyed by the stable lesson ids. It is
written only when the reader acts: answering a self-check, marking a lesson, or
clearing. The learning path page explains this in the section "Your progress"
and has the clear-data control, which removes the record.

**Changing the format.** Raise `VERSION` in the script and add to `MIGRATIONS`
the function that turns the previous version into the new one. Data of a
version that has no migration, and data that does not have the shape of the
current version, is discarded and removed: the reader loses their progress, the
page keeps working. The built-site tests seed older, newer, and malformed data.

**The learning path in data.** The build writes `path.json` at the root of the
site: lesson ids with title, page, strand, order, course, slot, path and position (null without a slot or outside a method path), methods, difficulty,
prerequisites, and related lessons (`pbc.authoring.progress.path_export`).
It holds nothing about a learner. The learner-state script does not fetch it;
later client-side features can.

**Rules for the script.** It is the only script of the site that uses browser
storage, and it lives in `site/learner/`, not in `site/widgets/`, whose scripts
may not store anything. It contains no request, no other origin, and no storage
but local storage. What it adds to a page sits in a `data-enhancement` element
that the page has without it (`#learner-panel`, `#self-check-controls`,
`#progress-controls`, `#recommendations`), so that nothing required depends on
scripts. On a lesson page `#learner-panel` and `#recommendations` stand after
all the content, directly before Previous and Next (Issue #720):
`pbc.authoring.path.lesson_end` writes the three, and an author adds nothing.

### Recommendations

The learning path and every lesson page suggest what to do next, with the
reason of each suggestion. The rules are in `site/learner/recommend.js`, a pure
module that reads no storage and no page; `progress.js` shows its result in
`#recommendations`. The rules use only the prerequisite graph and the stored
results, which the page carries as data (`pbc.authoring.progress.progress_markup`
puts the lessons, with links relative to the page, in the JSON element), so that
computing them makes no request. With no stored result there is no suggestion
and the page is the plain learning path.

In rank order, a lesson gets the first rule that applies, and at most three
suggestions are shown, ties in the order of the path:

1. **prerequisite**: the reader completed a lesson that builds on this lesson,
   which is not completed.
2. **retry**: the reader checked an answer to its self-check and has not got it
   right.
3. **next**: the lesson is not completed and all its prerequisites are.

The reader can ignore a suggestion. The record then holds an optional
`"ignored": ["<lesson id>"]` (still version 1: absent means none), and the
button "Show ignored suggestions again" removes it; the clear-data control
removes it with the rest. A new rule is a new entry of `RULES` with a test in
`tests/e2e/test_recommendations.py`. Whether the suggestions are useful cannot
be shown by those tests; judge it by following the path as a learner.

## Widgets

A widget is an interactive visualization that enhances a figure the page
already has. Use one only where changing a parameter teaches something a
fixed figure does not; most lessons need none. The lesson "Numerical
integrators" has the first one, the integrator explorer, in its section
`interactive-visualization`; copy its structure.

**The rules**

- The page is complete without the widget. The static figure, its caption,
  and the numbers (a printed table) are in the page; a reader without
  JavaScript loses nothing.
- A widget is one dependency-free ES module in `site/widgets/`, loaded by a
  relative URL. No package manager, bundler, or third-party code. It makes no
  request (except the one load of its own on-demand data, see "On-demand
  data"), loads nothing from another origin, and writes no cookie and
  nothing to browser storage. It does not animate, so the preference for
  reduced motion is respected by construction; if a widget ever animates,
  it must stop when `prefers-reduced-motion: reduce` matches.
- **No physics in the widget.** A widget draws results; it does not compute
  them. The numbers come from an executed cell that calls the tested code in
  `src/pbc` when the page is built, and they are embedded in the page. A
  widget that has to compute in the browser needs a test that compares its
  results with `pbc` reference values; the Issue that adds it states the
  tolerance.
- The controls are native elements (radio buttons, sliders, selects,
  buttons) with visible labels, so that the keyboard, focus, and assistive
  technology work as on any form. The drawing has `role="img"`, an
  `aria-label`, and an `aria-describedby` pointing at text in the page that
  states the numbers.
- The page does not move when the widget loads. The script replaces the
  `<img>` of the figure by a drawing that takes the image's box (its width
  and height attributes, its class, and its aspect ratio) and fills a slot
  whose height the stylesheet reserves at every width the site supports.

**The markup**

````markdown
::: {#integrator-explorer data-widget="integrator-explorer" data-enhancement=""}
```{python}
#| label: fig-integrator-explorer
#| fig-cap: "..."
#| fig-alt: "..."
... the static figure, drawn from the same data the widget gets ...
```

::: {.widget-controls}
One or two sentences for the reader without JavaScript.
:::
:::
````

- `id` names the widget; the data element is `<id>-data`. `data-widget` is
  the name the module looks for. `data-enhancement` declares what a script
  may add: the built-site checks accept content that appears only with
  scripts inside this element, and nowhere else. The element must hold static
  content (the figure) in the page.
- Embed the data and load the module in two cells with `#| echo: false`,
  after the figure:

  ````markdown
  ```{python}
  #| echo: false
  from pbc.authoring import widget_data, widget_module

  widget_data("integrator-explorer", explorer)
  ```

  ```{python}
  #| echo: false
  widget_module("integrator-explorer.js")
  ```
  ````

  `widget_data` writes the data as JSON that no script runs; `widget_module`
  writes the script tag with a URL relative to the page. The module is
  listed under `resources` in `site/_quarto.yml` (the pattern `widgets/*.js`
  covers a new one).
- Name the module, `pbc.authoring.widgets`, and the code that computes the
  data under `code` in `reproduce_this()`.

**What the checks do**

| Check | Reports |
|---|---|
| `site-checks` | A script in `widgets/` that contains a request, another origin, or a use of browser storage; a widget that, with its controls operated by keyboard, writes a cookie or anything to Web Storage, IndexedDB, the Cache API, or a service worker; content that appears only with scripts outside a `data-enhancement` element; the accessibility scan of the page; and the widget-specific tests in `tests/e2e/test_widgets.py` (fallback, keyboard operation, values against `pbc`, layout shift, reduced motion). |

### On-demand data

A component whose data is too large to embed (a series for many parameter
values, the frames of a field) loads it after the reader asks for it. The
first such component is the waveform comparator of the gravitational-wave
strain lab, `site/widgets/waveform-comparator.js`: a measured series against
model profiles (here, the chirp for a range of chirp masses) with the error
metrics of each, a slider, and the displayed values as text.

- A cell writes the file with `widget_asset(name, data)` from
  `pbc.authoring`; it returns the URL relative to the page, and the file is
  published beside the page (`index_files/figure-html/<name>.json`: Quarto
  publishes that directory with the page, also when the page is rendered alone). The data is computed by `src/pbc`
  (for the comparator, `pbc.data.comparison.waveform_comparison` for a
  family of trial parameters, `named_comparison` for named models), never by
  the widget. The comparator takes every word it shows about the data from
  the file (the legend, the slider, the metrics and their decimals, the
  details of a model), and the text of its button and of a failed load from
  the element's `data-load-label` and `data-load-failed`, so that one
  component serves every lab.
- The element of the widget names the file in `data-ondemand` (space-separated
  relative addresses). Until the reader presses a button inside that element,
  the widget requests nothing; the static figure stays and the controls slot
  holds one sentence and the button. A failed load leaves the figure and says
  so.
- Budget: 3 MB per page on demand, from the site's own origin, and 5 MB for
  everything the page can load with the initial payload.
- A component never alters a claimed observed value: it draws and lists the
  numbers of the file as they are (no smoothing, resampling, or rounding of
  its own), and a test shows that the drawn points are an affine map of the
  embedded values and that the text export equals them.
- Every state a component can show has the static figure as its keyframe, and
  nothing animates.
- One component per lab that needs it. A new component copies the pattern and
  adds its tests in `tests/e2e/`, as `tests/e2e/test_comparator.py` does.
- The second component is the clip viewer of the lesson "Measurement quality
  and multimodal observations", `site/widgets/clip-viewer.js` (F142): the
  frames of clips the build generates from a simulation, as PNG data in one
  file written by `widget_asset`, shown one at a time with the time of each,
  chosen by radio buttons, a slider, and two buttons. It never plays a clip,
  so nothing moves without the reader; the static figure holds the first
  frames of each clip, and the frame takes its box. A clip follows the rules
  of generated clips (F97): labelled generated on the page and in the file,
  reproduced by the build, no clip of a person, and its tracking compared
  with the simulation by a test (`tests/e2e/test_clip_viewer.py`, and the
  experiment's unit test).

| Check | Reports |
|---|---|
| `site-checks` | An on-demand file that is missing from the built site, is not a relative address, or whose page loads more than 3 MB (5 MB with the initial payload); a page that requests its on-demand data before an action, has no button (`data-loads-ondemand`) that asks for it, or whose button loads nothing or reaches another origin (`check_ondemand_budget`, `check_ondemand_loads_after_action`, run in `tests/e2e/test_comparator.py`). |

When you add a widget, add the tests for it to `tests/e2e/test_widgets.py`
the way the explorer's are written: displayed values against a fresh run of
`src/pbc` with a stated tolerance, the keyboard path through every control,
and the fallback with scripts off.

## The last section

The last section names what a reader does with the lesson on their own
machine, and keeps the identifier `reproduce-this`, which every link to it
uses. Its heading depends on the methods of the lesson (ADR 016 decision 3):
"Run this experiment" for a simulation or a lesson of measured data,
"Replay this experiment" for an agent lesson, and "Check this proof" for a
lesson whose methods are `[lean]` only. The section is one cell:

````markdown
## Run this experiment {#reproduce-this}

```{python}
#| echo: false
reproduce_this(
    code=[
        "src/pbc/mechanics/kinematics.py",
        "src/pbc/mechanics/experiments/kinematics.py",
        "src/pbc/experiment.py",
    ],
    tests=[
        "tests/unit/test_kinematics.py",
        "tests/unit/test_kinematics_experiment.py",
    ],
)
```
````

`code` names the modules the page imports and `tests` the tests of those
modules, relative to the repository root. A measured-data lab adds `data`,
its own paragraph on the data card's download (where it goes, and that no
model and no account are needed to read it); the section shows it inside the
disclosure, after what the run writes, and no prose follows the cell of the
last section (the owner's review of 2026-11-14). The section shows one sentence,
in the words of the kind of the lesson ("Run this experiment on your own
computer.", "Replay this recorded agent run on your own computer.", "Check
this proof on your own computer."), and one closed native disclosure,
"Setup and commands"; no commit and no command is visible before a reader
opens it (F174, the owner's decision of 2026-11-14). Inside, the clone gives
the latest version on `main`, the default route, with the note "The latest
version may produce different results."; "Optional: use the version behind
this page", with the line "Skip this step to use the latest version." before
its command, adds one step, the checkout of the commit the page was built
from, linked by a description rather than by its hash, for a reader who wants
the published results, so that a reader who runs every block in order sees
that the step can be skipped; the shared steps follow once: install the project's packages
(`uv sync --locked --no-dev`) and run the experiment the front matter
declares. Then come what the run writes and the links to the files and the
tests at the build commit. A Lean lesson adds `lake build` of the modules it
shows; an agent lesson adds, inside the disclosure and after the replay, the
live run as a separate block marked "not verified", which names its key and
the optional dependency `openai`, and its experiment module names that run as
`LIVE` (a lesson with a closed recording says in that block that its runs are
not recorded again, and links the guide to a recording of the reader's own).
No command of the section renders or previews the website. A build
from a checkout with uncommitted changes shows the short notice "Local
preview: results may differ from the linked source." under the sentence and
explains in the disclosure that the linked commit does not contain those
changes, without promising an exact reproduction; a build outside a Git
checkout says in the disclosure that the commit is unknown and offers `main`
only. The lesson source checks require the heading of the kind of
the lesson, and a check of the built site runs the experiment of every lesson
with these commands and compares its figure files, byte for byte, and its
numbers, at the precision the page shows them, with the published page.

The section ends with one line, "Suggest an improvement" (after it the
lesson has only the previous and next lesson), written by the build
(`pbc.authoring.improvement`, F135): three links to the
issue forms of `.github/ISSUE_TEMPLATE/` (scientific correction, report a
problem, propose a change), each with the lesson's public address, from
`website.site-url`, filled in. GitHub fills a field of an issue form from the
query parameter named by the field's `id`, so each of the three forms has a
field `Page` with `id: page`; a unit test rejects a link to a form that does
not exist or with a parameter that is not the `id` of one of its fields. The
visitor needs a GitHub account; the page sends nothing itself.

## Equations

Write equations in LaTeX between `$...$` or `$$...$$`. They are converted to
MathML when the site is built, and the build fails on an equation that
cannot be converted. Stay with standard LaTeX and `amsmath` constructs such
as `aligned`, `\frac`, `\sum`, and `pmatrix`; do not define macros.
`site/rendering-check.qmd` shows constructs that are known to work.

Coupled formulas that belong together, such as the two lines of one update
rule, go in a div with the class `equation-pair`, one `$$...$$` each, in
place of one equation joined by `\qquad`. They stand side by side on a wide
screen and one under the other on a narrow one, where a joined equation
would scroll sideways.

```markdown
::: {.equation-pair}
$$
x_{n+1} = x_n + v_n\,\Delta t,
$$

$$
v_{n+1} = v_n + a_n\,\Delta t.
$$
:::
```

## Agent lessons

A lesson in the `agents-llm` strand shows an LLM agent running an experiment
(ADR 004). The page never calls a model. It replays a recording, and the build
recomputes every tool result. The first such lesson,
`site/lessons/agents-llm/01-an-agent-runs-an-experiment/index.qmd`, is the
example to copy.

What a lesson of this kind has:

- **The kind of evidence, stated at once.** Near its opening the page says
  what kind of evidence it shows: a model transcript, a written example, a
  recorded run, a tool replay, or an independent evaluation. They are
  different levels of evidence. A page that sets several side by side says
  which each is, and keeps a statement of the model about its own result
  apart from all of them. The review checks that the stated kind matches
  what the page does ("Reviewing a lesson").
- **An experiment module** in `src/pbc/agents/`, like `projectile_lab.py`: the
  system prompt, the task, the step limit, the tolerance, the allowlist, and a
  `main()` that runs it live. The allowlist wraps functions of `src/pbc` with
  bounded numeric parameters (`pbc.agents.tools`). Choose the bounds to limit
  the cost of one call as well as what it may touch.
- **A plain statement on the page** of what the agent may and may not do
  (`AllowlistDisplay` renders the table), what a learner should expect to
  differ in a live run, and how to keep keys: in an environment variable of
  the shell, never in code, notebooks, or committed files. The live commands
  go in a `.not-verified` block.
- **A replay fixture**, `replay.json` next to `index.qmd` (see "What is
  committed"). The page replays it with `replay_fixture()` and shows it with
  `RunDisplay`, which labels the messages by the origin the registry of
  origins records for the fixture (below), with the model and the date, and shows the recomputed tool results
  only.
- **Tests** of the experiment's allowlist in `tests/unit`. The harness tests
  of the boundary already cover every allowlist.

**Pictures.** A model that accepts images can be given still pictures with
the task (`run(..., pictures=...)`, `pbc.agents.Picture`). A picture is a
verified figure of the site, drawn again by the `draw_` function of its own
lesson and encoded by `pbc.experiment.encode`; it is never a committed image,
and a recording holds none. Because the picture is drawn again on every
build, the answers it was recorded against are kept in the lesson's module
as the key at recording time, and a test compares it with the key the build
computes: a change of a source figure's physics then asks for a new
recording. Keep a measured picture, and every part of the key computed from
its data, in a module apart from the rest, so that the figures that use no
data are not made from a dataset (`pbc.agents.multimodal_questions` and
`pbc.agents.multimodal_lab`, the lessons AI6 and AI7).

**Protocols, budgets, and failures.** A lesson that bounds an agent by a
written protocol states the steps in the task, gives the allowlist a budget
(`Allowlist(..., budget=...)`, which counts a run that fails as spent), and
injects a failure in the tool function, never in the prompt, so that a replay
meets it again at the same run. Whether the run followed the protocol is
computed from the tool calls and their recomputed results, never from the
model's words, and a scripted route runs the same protocol through the same
allowlist (`pbc.agents.bounded_lab`, the bounded part of
`site/lessons/agents-llm/01-an-agent-runs-an-experiment/index.qmd`, F143).

Never put a credential in the lesson, the fixture, or a test. The harness
removes the client's key from every model message before it is kept, printed,
or saved, but the fixture is reviewed before it is committed. A fixture
flagged `"placeholder": true` (written by hand, not recorded) may stand in
while a lesson is developed; a check refuses it in the published lesson.

### Re-record a transcript

Re-record when the replay fails because a recomputed result differs from the
recorded one beyond the tolerance, or because the task, the system prompt, or
the allowlist changed. The failure message says so.

1. Check that the change of the simulation is intended.
2. Install the optional provider package and export your key in the shell,
   not in a file:

   ```bash
   uv sync --extra openai
   export OPENAI_API_KEY="..."
   ```

3. Run the agent and record it over the fixture:

   ```bash
   uv run --extra openai python -m pbc.agents.projectile_lab --record
   ```

4. Read `replay.json`. Check that it holds no credential, that the model and
   the date are right, and that the agent's conclusion is correct. The page
   shows the model's words as they are.
5. Run `./scripts/verify.sh --targeted` (the agent lesson is a selected
   lesson, and its page renders alone), then commit the file.

### Counterexample hunts

A hunt (`pbc.agents.hunter`, lesson `agents-llm/02-a-counterexample-hunter`)
puts a **falsifiable claim** to the agent: a statement, a domain (fixed
choices and bounded numbers), a predicate on one number the tool returns (at
most a limit), and a budget of experiments. The allowlist counts the calls that
pass validation (`Allowlist(..., budget=n)`) and refuses the ones beyond it.

The verdict is computed by `judge`, never read from the agent's text or from
the results stored in the fixture. It runs each accepted experiment inside the
domain again and evaluates the predicate on the new value:

- a recomputed value that breaks the predicate is a **counterexample**, and
  `VerdictDisplay` prints it as a claim of type `numerically-verified`, scoped to
  that experiment, with the recomputed numbers;
- otherwise the outcome is **inconclusive**: the page labels it so, gives it no
  claim type, and does not say that the claim is true.

A lesson with several runs names each fixture `replay-<name>.json`
next to `index.qmd`, and replays each with its own task. Re-record one with
`--claim <name> --record` of the experiment module
(`python -m pbc.agents.hunter_lab`). Choose the limit of a claim and the
tolerance of the replay before you record, and never change a limit to
obtain a verdict.

**The origin of a fixture's messages** (Issue #707, the owner's decision of
2026-12-09) is one of three categories, recorded for every fixture a page
shows in one registry beside them, `site/agent-origins.yaml`, which
`pbc.fixture_origins` reads; the page never takes it from a default or from
the wording of the fixture's `model` field alone:

- **authored**: an authored example, written, composed, or illustrative, or
  one for which it cannot be established sufficiently that it comes from a
  real model session (with insufficient evidence, the category stays
  authored). `RunDisplay` labels it "Authored example, not a model run" and
  says that no conclusion about a model's behaviour rests on it;
- **session**: real model messages generated during a Claude Code session,
  in which the model was led through the loop of the lesson or its harness
  and responded to the intermediate results (a task whose tools only
  acknowledge an answer records `responded_to_results: none offered`).
  Labelled "Model session, not a provider-API run": what it shows holds for
  that session and its conditions, not for the model in general;
- **provider**: a run through a provider API by the described protocol,
  which `--record` writes with the model identifier alone: a recorded run.

A provider API is no guarantee of scientific quality by itself: the origin of
the messages and the quality of the experimental set-up are separate
properties. An entry records the category, the fixture's `content` (its
`content_digest`, by which a page finds the entry), where and how it was
produced (`environment`), whether a model generated the messages
(`model_generated`), whether it responded to the harness's results
(`responded_to_results`), whether the harness computed them
(`results_by_harness`), any known human steering, selection, or rewriting
(`steering`), the limits and what the record lacks (`limits`), the sources
the classification rests on (`sources`), and the sentence the page shows
(`note`). A session or a provider run needs `model_generated: yes`; a session
needs a fixture whose `model` field says it was made in a Claude Code
session, a provider run one that records the model identifier alone. A
fixture a page shows without an entry, and an entry whose content is not its
fixture's, fail the build; the unit tests (`tests/unit/test_agents_replay.py`)
check every lesson's fixtures against the registry. The last section's box
names what it replays in the same categories, read from the fixtures next
to the page (or from the pages the experiment module names as
`FIXTURE_PAGES`), and says that the live run is a new run, neither a repeat
of the examples or sessions nor evidence about them.

A lesson whose runs went through a provider's API once, and are frozen and
closed, still lists `llm-agents` among its methods and is a replay lesson; no
command repeats its runs, so its experiment module names no `LIVE` but a
`pbc.authoring.ClosedRecording` as `CLOSED_RECORDING`: the directory and the name
pattern of the traces, the provider, and the guide that describes a live
recording of the reader's own (Issue #763; the testbench lesson, AE7, is the
example). At least one trace has an entry in the registry, of the category
provider, and stands for the recording; a trace that records another model
or another date fails the build. The other fixtures the page replays are
named by `FIXTURE_PAGES` as always.

The prose of the page
follows the same rule: it never calls an authored example a recorded run or
a model session, draws no conclusion about a model from an authored example,
and limits what it concludes from sessions to the sessions run and their
conditions. A new fixture gets its entry when it is committed.

A physical constraint is a hunt with a known place to look
(`pbc.verification.constraints`, the section "Physical constraints" of the
same lesson): dimensions, symmetries, limiting cases, and conservation, each
run over a fixed list of cases with a tolerance written before the run, and
reported as a witness (a counterexample) or as "none found", never as a
proof. A deliberately wrong candidate lives in a module that says so in its
first line (`pbc.verification.faulty_motion`), names the checks that must
catch it, and is imported only by its lesson and the tests.

The experimental design lesson (F20, `pbc.agents.design`, re-recorded with
`python -m pbc.agents.design_lab --rig <name> --record`) puts two models to an
agent that chooses where to measure. The build recomputes each reading from the
arguments, scores the design from them alone, and fits both models. The
statement that one model is favoured is typed `numerically-verified`, scoped to
the readings, only when one model fits within the noise and the other is worse
by the threshold fixed before the run; otherwise the outcome is inconclusive,
has no claim type, and is never "the models are equal".

To use another provider, write one client module that reads its own key
variable and change `PROVIDER` in `src/pbc/agents/providers.py`; the lesson
page explains it. Only that provider's key is needed then. Beside the
OpenAI client, the clients for Claude (`anthropic`) and for a local model
(`local`) exist (#615); the Physics Lab's recordings choose one with
`--provider` (`products/physics-lab/README.md`), while `PROVIDER` stays `"openai"`.

## Coding-agent exercises

A coding-agent exercise lets the learner drive a coding agent of their own
choice, on their own machine, from a specification to tested code (ADR 010,
invariant I24). It is a different thing from an agent lesson: the build
replays nothing, and the site never runs, installs, or holds a credential
of a coding agent. `docs/coding-agent-workflow.md` defines the workflow;
`site/lessons/mechanics/09-verifying-scientific-code/index.qmd` is the
example to copy.

What a lesson with such an exercise has:

- **`coding-agents` among its `methods`**, beside the method of the lesson
  itself.
- **The specification on the page**, in the parts of the workflow document
  (physics, assumptions, interface, units, claim, the tests the result must
  pass, what is not allowed).
- **A reference solution and its tests** in `src/pbc` and `tests/unit`,
  verified like all code, and **the provided tests** as checks in the
  evidence form of `docs/validation-contract.md`, each shown to fail on a
  subject known to be wrong.
- **The sandbox profile and the review rubric in full** on the page, as the
  workflow document states them, not by a link alone.
- **What the build runs, stated at once**: the reference solution and the
  checks. A submission the page verifies is a stand-in the build can run
  (a deliberately faulty solution), and the page says so.
- **The exercise itself marked "not verified"**: its commands name what they
  need on a `# needs:` line, name no agent as a requirement, and the
  solution promises no success.
- **A transcript only as an example**: inside a "not verified" block that
  names the agent with its version or model and the date, says how it was
  shortened, and says whether the profile was enforced or given as
  instructions. No transcript is committed as a file, and none is read by
  the build. Code an agent wrote in a session is not committed with the
  lesson.

`tests/unit/test_coding_agent_boundary.py` fails when a file of the build,
the checks, or CI starts a coding agent or names its credential, and when
the transcript of the example lesson loses its marker. The self-tests of
the development workflow, which CI also runs, load the workflow's launcher
and start only fake programs of their own; the test checks that too
(`docs/coding-agent-workflow.md`, section 10).

A Lean exercise with a coding agent (F22) follows the same rules and adds
the four rules of the profile for Lean and the review rubric for a formal
statement (`docs/coding-agent-workflow.md`, section 11): the agent proposes
the statement and the proof, the page shows only the library's compiled
module as a proof, and it states what a compiled proof does and does not
establish. `site/lessons/lean/06-a-proof-an-agent-proposed/index.qmd` is the
example to copy.

## Discovery lessons

A lesson of the law-discovery or agent-benchmark paths uses `pbc.discovery`; it
does not build its own environment, baselines, or scoring. The rules are in
`docs/discovery-protocol.md`, the Discovery evaluation protocol.

- **Environment and tools.** Use an environment of `pbc.discovery` (or add one
  there, with its tests) and its `environment_allowlist`. Show the allowlist
  with `AllowlistDisplay`, and say that the law, its parameters, and the
  held-out settings are hidden from the agent. Never print them on the page.
- **Condition and prompt.** State the condition of prior knowledge (`full`,
  `partial`, `none`) and take the prompt from `pbc.discovery.prompts`.
- **Frozen trace.** Commit the replay fixture next to `index.qmd`:
  `replay.json`, or `replay-<condition>.json` for a lesson with several runs.
  A lesson directory holds nothing else (ADR 002; "What is committed"), so the
  record that versions the run, the `TraceInfo` with the protocol, the
  condition, the seed, the prompt version and SHA-256, the model, the date,
  and the cost, lives in the lesson's module beside the protocol, and a test
  checks it against the fixture. `save_trace` writes both files for a
  benchmark kept outside `site/`. Replay the fixture with `replay()` as in
  "Agent lessons", in the lesson's experiment (see "The experiment of a
  lesson"), whose `LIVE` names the live run with its arguments, and label the
  messages by the origin the registry records for the fixture ("Agent
  lessons"), with the model and the date. The lessons D1
  to D3 (`site/lessons/agents-llm/05-discovering-a-force-law/index.qmd` and
  the two after it, module `pbc.discovery.force_lab`, experiment
  `pbc.mechanics.experiments.black_box_force_law` and the two beside it) are
  the example to copy. A lesson whose claim is not the parameters of a
  law adds its own box and tools in `pbc.discovery` and its own score, as D13
  does for conserved quantities
  (`site/lessons/agents-llm/11-discovering-conservation-laws/index.qmd`,
  modules `pbc.discovery.invariants` and `pbc.discovery.invariant_lab`;
  `docs/discovery-protocol.md`, "Invariants"). A lesson that scores a law on
  a system other than the one probed overrides the environment's
  `score_predictor`, as D4 does with orbits
  (`site/lessons/agents-llm/14-discovering-gravity/index.qmd`, module
  `pbc.discovery.gravity_lab`); a world of several bodies has its box and
  predictive test in `pbc.discovery.worlds`, as D5 does
  (`site/lessons/agents-llm/15-unknown-physical-worlds/index.qmd`). Neither
  draws a held-out setting or start on the page. A lesson that tells the
  agent about its instrument or its latent effects appends one sentence to
  the task of `pbc.discovery.prompts` and keeps it beside the protocol, as
  D10 and D11 do (`pbc.discovery.noise_lab`, `pbc.discovery.latent_lab`); a
  suite of held-out worlds shows from the trace that none was probed, as D12
  does (`site/lessons/agents-llm/20-generalisation-to-unseen-systems/index.qmd`).
- **Without an agent.** A discovery lesson that uses no model (methods
  `[simulation]`, no `llm-agents`) has no fixture, no prompt, and no live
  run; its last section is "Run this experiment". It still states the
  grammar or library it searches, fixes its tolerance, threshold, and seeds
  in its experiment before any result is read, tests what it finds on
  held-out cases, shows when the data admit several answers, and reports a
  failure as a result. The lessons D7 and D8
  (`site/lessons/agents-llm/08-symbolic-regression/index.qmd` and the two
  after it, modules `pbc.discovery.symbolic` and `pbc.discovery.equations`)
  are the example to copy.
- **Recomputed score and baselines.** Show the held-out error from
  `score_transcript` and the table of `comparison` with `run_baselines`, failures
  included. State a claim about a law only as far as that evidence supports it.
- **Benchmarks and comparisons.** A lesson that compares runs or methods
  (the agent-benchmark path) lays them out on `pbc.discovery.benchmark`: one
  protocol per environment, its grid of conditions, the plain model as the
  control without probes, and the baselines with the same budget. Every score
  set beside another carries the verdict of `comparable`, and the page says
  what a comparison marked "not meaningful" measures instead; it never ranks
  conditions or methods from one run per cell. The lessons EV2 and EV3
  (`site/lessons/agents-llm/12-interactive-discovery-benchmarks/index.qmd` and
  the one after it) are the example to copy; EV2 replays the fixtures of D1
  and D2 from their pages through path constants of its experiment, each used
  by name: a dictionary of paths cannot be followed by the input digest, and
  the lesson would then have no digest.
- **Cost.** Quote the cost record of the trace as recorded by the run that
  produced it, never as measured by the build. A count the run did not report
  (a Claude Code session reports no tokens or price) is `None`, and the page
  says it was not reported.
- **Not verified.** A full benchmark run stays outside `scripts/verify.conf` and
  is marked "not verified" where shown; the page replays one small trace.

## Measured data

Real measurements are inputs that no build can regenerate (ADR 007). A lesson
may use one only after the dataset has passed the feasibility gate and holds a
`go` on its card. Four lessons use measured data: the analysis pipelines lesson
(`site/lessons/mechanics/10-automated-analysis-pipelines`), with the wave
gauges of the flume, the gravitational-wave lab
(`site/lessons/mechanics/11-gravitational-wave-strain`), the first lab built
around one dataset, the wave flume lab
(`site/lessons/waves/08-wave-flume-lab`), which keeps the measurement, its own
predictions, and the CFD solvers of the card apart, and the quantum
measurement statistics lab
(`site/lessons/quantum/07-quantum-measurement-statistics`), whose data are
event counts rather than a time series: the correlators, the CHSH value and
their errors are computed on the page, the model of the entanglement lesson
is fitted to them, and the page states which loophole or selection the data
do not close. `site/rendering-check.qmd` shows the pattern in the
smallest form.
Evidence and decisions are in `docs/datasets/`.

A lab may show its first observation before the extended processing, while
the order and the provenance of cleaning, model, fit, residuals, and
uncertainties stay as they are ("Voice and teaching", "Archetype examples").

**The gate.** Before any lesson commitment a dataset gets a dossier,
`docs/datasets/<dataset>.md`: an actual small file inspected, named with its
version and checksum; every artifact labelled; one reference figure generated
by source-controlled code; the four rights questions answered with the source
of each answer; size, runtime, and payload estimated; and a decision, `go`,
`defer`, `reject`, or `survey-only`, with reasons. A score from a survey is
not evidence, and a beautiful figure does not decide.

**The card.** `data/registry/<dataset>.yaml` records the source, the licence,
the four rights answers (local download, redistribution of subsets,
publication of figures and derivatives, modification and attribution), the
type of every artifact, and the calibration, schema, units, cadence,
coordinates, masks, uncertainty, estimates, and downloads. The dataset check
(`uv run python -m pbc.data.check`, part of `./scripts/verify.sh`) validates
every card. Artifact types:

| Type | Meaning |
|---|---|
| `raw-measured` | What the instrument recorded |
| `processed-measured` | Measured, then aligned, averaged, filtered, or selected |
| `calibrated-observation` | A calibrated product of an instrument or a pipeline |
| `modelled-reference` | The output of a simulation or a model |
| `synthetic-test` | Generated for a test, whatever its origin |

**The sample rule.** A small sample may be committed under
`data/samples/<dataset>/`, only for a `go` and only what the figure needs,
and only when the card's licence is CC0, CC BY, or a recorded equivalent
permission and its answer on redistribution of subsets is `permitted`. The
caps are 2 MB per file, 8 MB per dataset, and 32 MB for all samples. Every
sample is declared on the card with its checksum, how it derives from the
source, and a parsing test that asserts the field names, shapes, units, masks,
and cadence. Anything restricted or larger is never committed: the page links
to the original and uses a documented download, `./scripts/fetch-data.sh
<dataset>`, which a learner runs and the build, CI, and verification never do.
Lesson cells read only committed samples.

**The figure status.** Every figure from data carries one of `measured`,
`calibrated`, `processed`, `simulated`, or `conceptual`, from the type of its
source artifact, next to the figure; `computed` is never the status of a
figure from data. A measurement is never merged with a
modelled reference, a fitted curve, or a reconstructed signal: draw them apart
and label them. Say on the page what was filtered, interpolated, or selected,
and carry the card's attribution text, and its acknowledgement text where the
source requires one.

**Typed claims.** A claim about the data is `observational`,
`experimentally-supported`, `numerically-verified`, or `formal-theorem`, and a
page states in plain language what the evidence supports and what it does not.

**The no-LLM path.** Everything a learner needs to reproduce a figure from a
committed sample or a documented download works with no model and no account.
An agent may help a learner explore, but its conclusions are never data.

**The page pattern.** A measured-data lab is a format 2 lesson that

1. shows the card with `data_card("<dataset>")` from a cell with `#| echo:
   false`: source and version, licence, the attribution text, calibration,
   masks, uncertainty, the artifact types with the figure status each gives,
   where the committed sample is and which figures of the page (by their
   `fig-dataset`) are made from it, the download command, and the no-LLM
   path. It refuses a dataset without a `go`. The card is a closed native
   disclosure, so it does not stand open before the lab's first observation,
   and it states no result of the lab before the lab derives it: the part of
   a field from "Derived (dossier):" on stays in the dataset's notes, which
   the card links (Issue #707). The registry's fields that the card shows are
   written for a reader, without the project's own words (no "spike", no
   feature or Issue numbers); the attribution is the citation as published
   and stays as it is;
2. reads the data with a reader of `pbc.data` and wraps it with
   `pbc.data.adapters` (`strain_series`, `transmission_series`,
   `measured_elevation`, `modelled_elevation`) so that the series carries the
   artifact type of its source;
3. changes the series only through `Series.select`, `smooth`,
   `interpolate_to`, and `drop_masked`, each of which records a step the page
   states in plain words (`Series.disclosure()`). `interpolate_to` propagates the uncertainty of the two
   neighbouring samples as independent; where they share an error, such as
   a common calibration offset, say on the page that the interpolated
   uncertainty is a lower bound; the status becomes
   `processed` after the first one, so smoothed data cannot be shown as raw.
   A quantity the lesson computes from several recorded values (a power
   balance such as $1 - |S_{11}|^2 - |S_{21}|^2$, a difference of two files,
   a misfit) is `processed` too; a recorded value only re-expressed in
   another unit, such as $|S_{21}|$ in dB, keeps the status of its record;
4. draws with `pbc.data.plotting`: `measured_vs_model` (the measurement with
   its band, the models dashed and apart, the residuals), `series_with_band`,
   `signed_image` (colours centred on zero; masks grey; "false colour" in the
   colour bar). The figure cell names the card
   with `#| fig-dataset: <dataset>` next to `#| fig-status:`; the source check
   rejects a status the card's artifact types do not allow (a measured
   dataset's figure is never `simulated`), and the built-site check does the
   same on the built page. For a dataset whose card holds measurements and a
   modelled artifact, add `#| fig-artifact: <artifact type>`: the status
   has to be that of the artifact the figure shows, so the measurements of
   such a dataset are not `simulated` either. A figure that draws only a model fitted to the
   data, and none of the measurements, is `simulated` and names the dataset
   with `#| fig-model-of: <dataset>` instead. Leaving both out does not avoid
   the check: it follows the names of the lesson from the readers, loaders,
   and sample directories to the figure cell, also through earlier cells,
   and fails a figure that is made from a dataset and names none. What that
   analysis cannot see is listed in `docs/architecture.md` ("Measured-data
   lab"); a reviewer checks those cases by reading. Every figure that
   names a dataset (`fig-dataset` or `fig-model-of`) declares its
   provenance instead of painting it (the pilot F172, Issue #524, rolled
   out by F173, Issue #531): the experiment records the figure with
   `experiment.figure(label, draw, provenance=FigureProvenance(...))`
   (`pbc.data.figure_provenance`: the status, the dataset, the artifact
   where the cell names one, `model_of=True` for a `fig-model-of` figure,
   the statuses it combines such as `("simulated",)` for fitted models or
   `("processed",)` for a spectrum beside its calibrated record, the
   processing), the draw function calls neither `label_status` nor
   `add_credit`, writes no status word into a legend entry, and marks each
   legend entry (in a panel without a legend, a drawn artist such as the
   image) with `role(artist, status)` (`REFERENCE` for a bound, a limit,
   or a published value drawn for comparison); the helpers do so with
   `declared=True`. Every contour set, which has no legend entry, carries
   a role too, and `check_roles` holds its lines to the same style rules
   as a legend entry's. A figure that also draws data of a further card names
   it with `also=(...)`: its credit is painted and shown at the caption
   too. The card of every dataset with a go holds
   `rights.figure_credit` (`short`, `visible`, `source`; `visible` is
   `required` where the card's terms ask for the credit on the figure,
   `chosen` where they do not and the project shows it for clear
   attribution, otherwise `not-required`). The encoder writes the fixed,
   deterministic record into the PNG (the addendum to ADR 016 decision 2),
   paints one small line under the axes (broken onto further lines
   within the figure's width where it is wider, Issue #546, so that it
   never widens the figure and the page never scales the chart down for
   it), the visualization credit
   "Visualization: Physics by Construction" (the owner's choice on Issue
   #524, which goes with the declaration, so every declared figure carries
   it), joined by " · " to the short credit where the card makes it
   `required` or `chosen`, and the post-render step
   `site/figure-credits.py` adds the combined statuses, the short credit,
   and a closed "Full provenance" disclosure to the caption. The cell keeps
   `fig-status`, `fig-dataset` (or `fig-model-of`), and `fig-artifact`,
   which the source check holds equal to the declaration; a cell that
   names a dataset whose experiment declares nothing fails it. The one
   exception is AI6's picture D, a model input that keeps its painted
   status and credit until its own review
   (`UNDECLARED_MODEL_INPUTS` of the lesson checks). A simulated figure
   with no dataset paints no status either: its caption states it. The
   reference figure of a card (`make_figure` of its `reference_module`)
   follows the same contract: the module declares `REFERENCE`, with the
   status of the card's `reference_figure`, and `python -m
   pbc.data.reference` writes it through the encoder with the record;
5. fits with `pbc.data.fit.fit_curve` and reports `FitResult.stderr`,
   `reduced_chi2`, and `warnings`. A parameter the data cannot tell apart is
   reported as not identified, with an infinite standard error, and the page
   says so; it never prints it as a value with an uncertainty. Uncertainties
   go through `pbc.data.uncertainty` (`propagate`, `standard_error`,
   `standard_from_expanded`, `robust_sigma`) and masks through
   `pbc.data.calibration` (`mask_to_nan`, `valid_fraction`);
6. runs `check_figure(fig, residuals=True, declared=<status>)`,
   `check_roles`, and `check_png` in a test of the lab
   (`tests/support/figures.py`, `assert_cell_declared`): they return a
   painted status or credit, a missing unit in `[...]`, title, legend,
   residual panel, or "false colour" note, a legend entry without a
   declared role, and a PNG record that is not the declaration's and the
   card's.

Its note on the download of the data card is the `data` argument of
`reproduce_this` ("The last section"), not a paragraph after that cell.

The helpers cover the formats of the three `go` datasets: GWOSC plain text,
Touchstone two-port, and the flume CSV. A lab whose `go` dataset needs HDF5,
MAT, or FITS adds the reader and its locked dependency with that lab. The
in-repository Touchstone parser stays (Issue #66; the NPL dossier has the
reasons).

To add a dataset, copy the card of a spiked one, read the record and the
files, and write the dossier; do not copy the rights answers of another card.
A dataset adds new files only: the tables of `docs/datasets/README.md` and
`tools/datasets/README.md`, the dictionary of `python -m pbc.data.reference`,
and the cases of the tests that cover every `go` dataset are derived from the
cards (`reference_module`, `reference_figure`, `listing`, `conversions`), and
`uv run python -m pbc.data.registry readme --write` regenerates the READMEs
("Adding a dataset" in `docs/datasets/README.md`, Issue #456).

## Analysis pipelines

A lesson that reports numbers from an analysis (a sweep, a statistic with its
uncertainty) builds the analysis as a function and collects its results in a
`Report` of `pbc.data.pipeline`. The report lists quantities in a fixed order,
each with its unit, an optional standard uncertainty, and the number of
decimals it is shown with. The build compares the report as shown with a
committed expectation:

```python
from pbc.data.pipeline import EXPECTED_DIR, check_report

check_report(report, EXPECTED_DIR / "projectile-range.txt")  # raises ReportMismatch
```

- `sweep(name, values, func)` evaluates a function that returns named results
  at each value; `estimate(repetitions)` is a mean with its standard error;
  `Report.rows()` gives the pairs for a result table.
- The comparison is on the rendered text, so a change below the displayed
  precision passes and a change of a shown digit fails, naming the line.
  Choose the decimals well above round-off so another machine shows the same
  text.
- An expectation lives in `reports/expected/<name>.txt`, not in the lesson
  directory (which holds only its page). Write it with
  `uv run python -m pbc.data.reports --update`, read the diff, and commit it;
  `uv run python -m pbc.data.reports` says which reports differ. Register a
  new report in `pbc.data.reports.REPORTS`.
- A function that draws random numbers takes a seed. An expectation records
  that the analysis still gives the numbers someone accepted; whether they are
  right is shown by tests against something independent of the code.
- A module of `pbc.data` that reads a sample is a data source for the figure
  check; `pipeline.py` reads nothing and is listed among the tools in
  `tests/support/data_use.py`.

## Link maintenance

External links live in the reference register, `site/references.yaml`
(ADR 009). The build and reading never contact another site, so a link can
rot unseen. Run the maintenance check on your machine, with a network
connection:

```bash
./scripts/check-links.sh
```

It opens every URL of the register with a timeout and prints one line per
entry. `BROKEN` names a page that does not answer or an anchor the page no
longer has; `OK` names the `last_checked` date to set. It changes nothing, is
not in `scripts/verify.conf`, has no CI job, and never blocks a merge.

- Run it before an editorial pass and at least once a quarter.
- A rotten link is re-researched with the selection protocol and replaced by
  an equivalent whose passage you read and whose section URL you verified.
  Never replace it by a title match, and never drop a link and leave the
  sentence it supported without its reason.
- After a run, update `last_checked` of the entries that resolved.

## Identity and attribution

The project's description, "Physics by Construction is a free, open-source
educational initiative by JIDAI, created by Ahmet Taspinar.", is defined once
in `src/pbc/authoring/identity.py`. Rules for every page:

- Never type the sentence or the footer line by hand. Pages call
  `pbc.authoring.identity.description()`; the footer line comes from the
  `PBC-ATTRIBUTION` token in `site/_quarto.yml`, replaced after the render.
  `python -m pbc.authoring.identity` writes the README block and the
  `abstract` of `CITATION.cff`; `--check` compares.
- The home page has one attribution link, to the About page. The footer line,
  with its one link to `https://jidai.nl`, is not repeated in lessons or in
  any page content. Lessons do not mention JIDAI.
- The home page is generated whole by `pbc.authoring.home_content()`
  (F134, ADR 021 decision 4 as amended); `site/index.qmd` holds one cell
  and no copy, link, or heading of its own. The hero's headline and
  subtext are the owner's, in `site/hero.yaml` beside the curriculum file:
  one fixed `headline` and one fixed `subtext` (round 2 of F158,
  2026-11-10), plain text, which the build writes into the HTML and no
  script changes; the three headlines and eight subtexts of F134 stay in
  the file under `variants` as an editorial reference that nothing shows.
  Change the copy there and nowhere else; the build fails on an empty or
  missing text, an unknown field, markup, or a broken variant. The hero
  image is the one illustration named in the same file (`image`: its id,
  the course of Part A it is named with, and its alternative text), the
  owner's double pendulum since Issue #487 (the vortex street of fluid
  dynamics from Issue #482 until then), in the HTML as one image with the
  file of each width under `site/assets/hero/` in its `srcset`; no script
  runs in the hero. The files are derived from the registered master by
  `tools/illustrations/derive_assets.py --hero` (the ground keyed to the
  paper, lifted under the copy, faded at the edges), never by the build;
  change the illustration there, in the register, and in the data file,
  and nowhere else. The alternative text names what is seen and claims no
  measurement or result: the hero is an illustration.
- The copy after the hero is the owner's fixed text (Issue #481,
  2026-11-11) in `site/home.yaml`: the sections `identity` ("What is
  Physics by Construction?"), `philosophy`, `curriculum`, and `integrity`
  ("How we verify what we teach"), each a `heading` and `text`, and under
  `curriculum` the parts `part-a`, `part-b`, and `relation` (the transition
  "First understand the physics. Then challenge the AI."), each a
  `heading` and `text`. Change it there and nowhere else. A text follows
  the journey's rules, except that the word "discover" has no rule on Home,
  which is not part of the curriculum (owner's decision, Issue #481). The introduction does not repeat the canonical sentence; it ends
  with the one link to About. Home shows no example lesson; after Part A it
  names the eight course subjects from the curriculum, a course without a
  published lesson marked "(planned)", as plain text.
- The hero image holds no link and is not presented as a result (its
  alternative text names what is seen). The double-pendulum figure of F124
  left the home page; its module, `pbc.mechanics.experiments.home_opening`,
  and its tests stay.
- "How we verify the science" (`site/verify.qmd`) works through three
  claims named in `pbc.authoring.verify` (`EXAMPLES`: the claim type, the
  lesson id, and the evidence word). Each is resolved with the code of the
  evidence map; an example whose lesson, claim, or evidence is missing, or
  whose evidence is of another kind, fails the build. When you change one of
  those claims, keep its type and its evidence word, or change the example.
- JIDAI is the initiative's company, not a copyright holder, funder, or
  university partner. The copyright line, the licences (MIT for code, CC BY
  4.0 for content), the repository address, and `website.site-url` do not
  change with the wording.
- Nothing requires an account, contact with JIDAI, tracking, or a corporate
  link, and no surface advertises. `CITATION.cff` names the version and the
  DOI of the numbered release it belongs to; the DOI is reserved on Zenodo
  before the release, and the About page and the release note name the same one.

## Instructor packs

An instructor pack (`docs/instructor-packs/<lesson id>.md`, F59) is a
teaching pack for one published lesson. Its block between the
`pack:start` and `pack:end` markers (objectives, prerequisites, difficulty,
and the citation) is written from the lesson's front matter and from
`CITATION.cff` by `python -m pbc.authoring.educators` (`--check` only
compares); `tests/unit/test_educators.py` fails when a pack differs from its
lesson. Everything else in the pack is written by hand. The assignment's
reference solution is a test (`tests/unit/test_instructor_pack_<lesson>.py`)
that asserts the figures the pack states. The "For educators" page of the
site lists every pack that exists. A pack makes no claim about who uses it
and asks for no contact.

## Third-party material

Lesson text and figures are published under CC BY 4.0 and code under MIT
(`LICENSE-CONTENT`, `LICENSE`). Material that is not your own may go into a
lesson only under these rules:

- **Its licence allows it.** The material is in the public domain or under a
  licence that permits redistribution and adaptation under CC BY 4.0 (text,
  data) or MIT (code): for example CC0, CC BY, MIT, or BSD. Material under
  share-alike, non-commercial, or no-derivatives terms is not included.
- **It is attributed where it is used.** Name the title, the author, the
  source with a link, and the licence, and say what you changed, next to the
  material on the page.
- **It is listed on the About page.** Add an entry under "Third-party
  material" in `site/about.qmd`, and name the source and licence in the pull
  request.
- **Figures are redrawn.** An image file cannot be committed. Draw the
  figure with code from data you may use, and credit the original in the
  caption ("after ...").
- **Quoted results are marked.** A number or statement taken from a source
  is not checked by the build, so it carries the "not verified" marker next
  to its citation.
- **Code keeps its notice.** Third-party code goes into `src/pbc` with its
  copyright and licence notice, not into a cell.

Short quotations with a citation and facts as such need no licence. When in
doubt, link to the source instead of including it.

## What is committed

A lesson directory holds `index.qmd` and nothing else. Figures, outputs,
rendered pages, notebooks, and execution caches are regenerated by every
build; the checks reject them under `site/` and `src/`, and `.gitignore`
keeps the usual build output out of Git.

The one exception is reserved for lessons in which an LLM agent runs an
experiment (ADR 004): the recording of the model's messages is committed as
the replay fixture `replay.json` next to the `index.qmd` of that lesson.
That location is exempt from the check, and no other file may be placed
there or carry recordings elsewhere.

The other committed input is a dataset sample under `data/samples/<dataset>/`
(ADR 007; "Measured data"), declared on its card and checked by the dataset
check. It lives outside `site/` and `src/`.

## Limits

- A lesson page executes and renders within the budget of a lesson page
  (`docs/process.md`, "Budgets"): the verification fails at the limit, and
  from the warning threshold it passes with a warning
  (`scripts/lesson-budgets.conf`; a listed exception has its own limit).
  Reduce the problem size when a computation takes longer.
- Lessons are in English.
- The page must read completely with JavaScript turned off, not scroll
  sideways at phone, tablet, or desktop width, and pass the automated
  accessibility scan. The built-site checks cover this for every page.

## What the checks report

| Check | Reports |
|---|---|
| `lesson-checks` (`tests/lessons`) | Front matter outside the schema; a Lean module that the page shows and `lean-modules` does not list, or that it lists without showing or without a file; a missing or empty required section; a lesson without the `lesson_header()` cell before its first heading; an exercise without a solution; a last section without `reproduce_this()` or with another heading than the one of the kind of the lesson; a lesson without `lesson.experiment`, or with an experiment that is not at its place, not imported by the page, or without its unit test; an outside prerequisite that names no glossary entry, an entry that no lesson assumes or whose definition is not one to three sentences, a missing or unknown course, a lesson without a method, a number of outcomes outside two to five, a related lesson that does not exist or is a prerequisite, a duplicate id, a gap or duplicate in the orders of a strand, a slot that does not exist, is claimed twice, or is homed in another course, a prerequisite that does not exist, comes later in its own strand, or forms a cycle, a curriculum file outside its schema; code that is neither an executed `{python}` cell nor marked "not verified"; the markup of a verified display form of code written by hand (`forged-excerpt`); a figure cell without `fig-alt`; an image file in a page; for a format 2 lesson, a missing or empty `limits` section, a number of self-checks other than one (or one without a solution), choices that break the rules of "Self-checks and progress", a claim of an unknown type, a claim without `evidence` or whose evidence names no executed cell, register or card key, Lean theorem, or recorded run, a figure without a valid `fig-status`, a `go-deeper` key that the register lacks, a URL typed in the source, and a hand-typed number in prose or alt text; a register entry with a missing or malformed field, a duplicate key, or no lesson using it that is not reserved; a generated artifact or a stray file under `site/` or `src/`. |
| `site-build` | A cell that raises, including the header cell of a lesson whose path is inconsistent; an equation that cannot become MathML. |
| `site-checks` (`tests/e2e`) | A learner-state script with a request, another origin, or storage other than local storage; a request, cookie, or write that carries or keeps learner state outside local storage; a self-check that is not usable with scripts disabled; stored data of another version that is not discarded; progress controls without keyboard operation or that fail the accessibility scan (`tests/e2e/test_learner_state.py`); A lesson without a built page or a required section; a lesson the home page does not lead to without JavaScript; a format 2 page whose cell printed a block of numbers; a header whose course, methods, outcomes, prerequisites, "Before you begin" list, related lessons, or previous and next links differ from the front matter; a glossary page that lacks an entry or does not link the lessons that assume it; an evidence map that lacks a claim, lists it more than once, or links an element the lesson page does not have once; a path page that does not list every lesson under its course and each of its methods; a lesson address that existed before the courses and no longer resolves; an excerpt that differs from its source, a Python object or a region of a Lean file, a selection whose omission markers or line numbers are not those of the file, a generated signature that is not the function's, or an excerpt without a Source link to its object's lines at one commit; a cell or inline expression that was not executed; "not verified" material without a visible label; a last section whose heading or commands are not those of the kind of the lesson, or that names a render; an experiment that fails, reaches its lesson limit (`docs/process.md`, "Budgets"; a warning before it), or writes a figure file or a number that is not the published page's; the internal render of a page in a clone that does not regenerate the published page; a widget script that makes a request, names another origin, or uses browser storage, or a widget that writes to cookies or storage when operated; a widget that does not respond to its controls, cannot be operated by keyboard, shows values that differ from `pbc`, or moves the page when it loads; a lesson whose last line lacks the three "Suggest an improvement" links with its address, a "Before you begin" definition that does not open without scripts, or a Contribute page without the three forms (`tests/e2e/test_glossary_and_improvement.py`); and the checks every page gets (images, links, JavaScript, widths, accessibility). |
| `determinism` | A page that differs between two builds. |

Fix the lesson when a check fails. Do not weaken a check to make a lesson
pass.
