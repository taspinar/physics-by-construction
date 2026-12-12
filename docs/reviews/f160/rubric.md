# F160: the assessment rubric (agreed by the owner on 2026-12-09, with the clarifications of section 0)

Draft of 2026-12-09. It adds nothing new to the approved principles: it
arranges the existing rubric of `docs/authoring.md` ("Reviewing a
lesson"), the fault table of `docs/editorial-voice.md`, the teaching
skill, the visualization skill and the code-display rules of ADR 023 into
one record per lesson, and adds the rendered page, which the existing
rubric does not name. The assessment reads only; no lesson changes until
the formal scope change is approved.

## 0. The owner's clarifications (2026-12-09), which govern the items below

- **Reading pleasure is assessed explicitly.** A lesson must be correct and
  understandable, and also interesting and inviting to read. The whole
  must feel like an interesting physics textbook, not like technical
  documentation.
- A good introduction **need not contain a literal question sentence**.
- The order intuition, equation, interpretation is a **starting point**,
  not a structure every lesson must follow.
- In derivations, the **important and non-trivial steps** must be
  understandable and motivated. Not every elementary intermediate step has
  to be shown.
- For source code, assess **both** the relevance of long listings **and**
  the use of omissions in short functions.
- Conceptual diagrams are also assessed by the **Diagram Design** guidance
  where relevant (`.agents/skills/diagram-design/`).
- **No forced connections** between lessons. Necessary scientific nuances
  and limitations are **kept**: a hedge that names a real condition is not
  a fault.
- On the rendered page, also assess the **balance between text, code,
  equations and figures**.
- **No finding is a full outcome.** Good passages and lessons are kept.
- The records live in `docs/reviews/f160/<group>.md`, one file per group,
  with the owner's triage decisions; after F160 they are closed historical
  review records, not maintained documentation.
- The eleven thermodynamics lessons are the first assessment, to calibrate
  depth, strictness and usability of the rubric; no separate pilot track.

## 0b. Calibration after the thermodynamics assessment (the owner, 2026-12-09); overrides the sections below where they differ

1. **Group and site findings are recorded once**, in a block at the top of
   the group's record ("Group and site findings"), not repeated per
   lesson. A lesson's record names only the concrete instance that hurts
   there, with a pointer to the group finding. Site findings are those
   caused by generated parts or shared templates (the pager, the header
   metadata, the place of the opening on a phone, wide tables, the figure
   style): they are solved centrally, never lesson by lesson.
2. **Code weight belongs to item 5.** Item 10 carries the measured page
   balance as a fact (page height, share of code, share of figures, items
   that scroll sideways at 375 px) and judges the reading experience from
   it; it does not count the listings again.
3. **A named pattern: "table formatting on the page"** (an experiment
   function shown whole, of which a large part is the table call, its row
   tuples, formats and caption).
4. **Reading pleasure is a fixed line** in every record, after item 10:
   "Reading pleasure:" with one or two sentences and what most helps or
   hurts it.
5. **Scientific wording.** Restoring the scope of a claim in prose or a
   caption is a text or display correction (class A or B). Changing an
   equation, a value, an output, or the content of an assumption or claim
   is class E and separately scoped.
6. **New conceptual diagrams and new visualisations of existing results
   are inside F160 (class D)** when they make existing physics easier to
   understand and the scientific content and results do not change; the
   Diagram Design guidance and the Scientific Visualization skill apply.
   New experiments, new models and changed scientific claims stay class E.
   No required number of diagrams, no fixed maximum share of code: the
   didactic relevance decides.
7. **Every finding has a priority and a status.** Priority: *necessary*
   (an error, a broken rendering, something that blocks understanding),
   *desirable* (clearly improves the lesson), or *optional*. Status:
   *unconfirmed* (as the reader found it), *confirmed* or *rejected*
   (after a check or the owner's triage). A reader writes "unconfirmed"
   unless the finding is a directly observable fact, which is "confirmed"
   with the observation. No numerical quality score.
8. **Source code (the owner's direction).** Keep the code that shows
   physics, mathematics, numerical methods, or a relevant analysis. Table
   formatting and purely graphical code can in principle go behind Source
   links. For every drawing function, check whether it contains a relevant
   calculation (as the Binder cumulants in T4's drawing function): such a
   calculation must stay visible. Do not shorten short functions
   needlessly.
9. **A compact triage table per group** closes the group's record: the
   most important findings, the recurring patterns, the proposed actions
   with class and priority, and the scientific escalations, so that the
   owner can triage without reading every record.
10. The header's "earlier revisions under the principles" counts only
    F115, F116, F165 to F169, F175, F176 (and F171 for a figure); a lesson
    used as a calibration example without being revised is named as such.

## 1. What is read for each lesson

1. The **rendered page** of the published site, at a desktop width and a
   phone width, from the first line to the footer, as a learner reads it.
2. The **source** (`index.qmd`) and the functions behind each displayed
   code block and figure.
3. The **neighbours**: the previous and next lesson of its course or
   path, and the introduction of that course or path.

A lesson is read against its own archetype and question. That it is built
differently from another lesson is never a finding. There is no score, no
grade and no ranking.

## 2. The record of one lesson

A header: lesson, slot, archetype, earlier revisions under the principles
(which feature), the reader's one-sentence statement of the lesson's
central question and of its answer.

Then the ten items below. For each item, either **findings** or the line
"no finding", with the passage that shows the item works. Every finding
has four parts, as the existing rubric requires:

- **Weakness**, named (from the tables of the authoring guide and the
  voice guide, or a new name).
- **Evidence**: the quoted passage, the block, or the place on the
  rendered page.
- **Action**: one concrete change, with its class (see section 4).
- **What stays**: the claims, numbers, equations, identifiers, figures and
  references the change must not touch.

A closing line: what is good in this lesson and must be kept.

## 3. The ten items

| # | Item | The reader asks | Source of the criteria |
|---|---|---|---|
| 1 | **Introduction** | Does the opening raise curiosity with a question or a situation, name the physical question, and say why it matters? Could it be pasted onto another lesson? Is there a roadmap paragraph? | Authoring rubric "Opening", "The central question"; voice guide "Boilerplate introduction", "Roadmap paragraph" |
| 2 | **Language** | Is the prose natural and inviting? Any cryptic sentence, copied stock sentence, repetition, hedge without a stated condition, run of sentences of one shape? | Voice guide fault table; authoring rubric "Register", "Transitions" |
| 3 | **Physical intuition** | Does the learner get a picture or an idea before the equation, and the result in words after it? Is the result tied back to the physical idea? | Authoring rubric "Intuition and derivation", "Conceptual synthesis"; teaching skill |
| 4 | **Mathematics** | Is each step of a derivation motivated and shown, or honestly marked as optional depth? Is anything left to trust? Are paired equations readable (`equation-pair`)? Is an essential derivation hidden, or an optional one on the main route? | Authoring rubric "The need for each step", "The main route and the depth"; authoring guide on equation pairs |
| 5 | **Displayed code** | Can the reader say why the learner reads each block where it stands? Are calculations, assumptions, guards and transformations shown, and pure drawing and formatting code linked? Any pointless elision in a short function, any long listing that teaches no physics, any hidden transformation? | Authoring rubric "Code on the page"; ADR 023 decisions 3 to 7 |
| 6 | **Figures** | Does each figure answer a stated question, stand next to it, and get interpreted after it? Axes, units, labels, uncertainty, colour and caption per the design language? For a conceptual diagram: does it explain, or decorate? | Visualization skill; diagram guidance; authoring rubric "The meaning of each result" |
| 7 | **Experiments and results** | Is there a prediction before the result and a meaning after it? Is the kind of each result clear (prediction, derived property, simulation, measurement, inference)? Are the limits stated once, with their scope, where they apply? | Authoring rubric "Experiment and interpretation", "The meaning of each result", "The limits", "Deliberate moments" |
| 8 | **Exercises** | Does each exercise test the lesson's central idea and not a detail? Do they differ in kind? Is a solution or hint path still right? | Teaching skill; authoring guide on exercises |
| 9 | **Connections** | Does the lesson name what it takes from the earlier lesson and what the next one changes? Is the terminology the same as in its neighbours and its course introduction? Does an introduction sentence about this lesson still hold? | Authoring rubric "Conceptual synthesis", "Transitions"; the sequence reading |
| 10 | **The rendered page** | Read as a page: is the order on screen the order of the argument? Is a figure or table far from the text that uses it? Any block that dominates the page (a long listing, a wide table), any overflow or broken layout at the phone width, any heading that says nothing? Does the page look like one book with its neighbours? | New in this rubric; the design specification and the reading-column template (F127) |

Items by archetype, added where they apply (already in the authoring
rubric): a measured lab shows its first observation early; a capstone
states its brief before the method and checks the decision against it; an
agent lesson names its kind of evidence at once; a Lean exercise gives the
statement and the goal before the attempt.

A finding that the page asserts more, less or something other than its
claims and numbers is a **scientific** finding and is marked as one, not
as style.

## 4. Classes of action

Every proposed action carries one class, which decides its route.

| Class | What | Route |
|---|---|---|
| **A. Text** | Opening, wording, transitions, interpretation sentences, stock sentences, hedges | F160 correction batch, Level 2 |
| **B. Display** | `equation-pair`, a listing replaced by its link, a selection widened or narrowed, a caption or alt text | F160 correction batch, Level 2 |
| **C. Order** | Existing figures, experiments, explanations or derivations moved; a conceptual bridge added; the science and the results unchanged | F160 correction batch, Level 2, with the executed-output diff recorded |
| **D. Figure** | An existing figure or diagram redrawn with the same values (the before and after recorded) | F160 correction batch; the visualization or diagram skill selected |
| **E. Outside F160** | A new experiment, model or lesson; a change of a registration; a change of the content of a claim | Recorded as an observation; separately scoped under the existing risk procedure |

The mechanical counts of the baseline (roadmap phrases in openings,
`\qquad` pairs, whole drawing listings, repeated sentences, lessons with no
reference to a neighbour) are given to the reader as **pointers**. A
pointer is never a finding by itself; the reader decides.

## 5. Order, groups and the owner's acceptance

The assessment goes per group, in reading order inside the group. The
owner's triage and the later didactic and visual acceptance use the same
thirteen groups.

| Group | Lessons |
|---|---|
| Classical mechanics | 20 (mechanics 01 to 20) |
| Thermodynamics and statistical physics | 11 |
| Waves | 9 |
| Electromagnetism | 9 (01 to 09) |
| Fluid dynamics | 10 |
| Quantum physics | 8 |
| Astrophysics | 10 |
| Condensed matter and materials | 6 |
| The four method paths | The Part B lessons by path, wherever their files live (mechanics 21 to 26, electromagnetism 10 to 12, agents-llm, agents-abm), each path ending in its capstone |
| **Lean** | The six Lean lessons as a group of their own |

The exact membership of each group is taken from `site/curriculum.yaml`
and listed in the plan, so that the 127 lessons are counted once each.

**The Lean lessons.** They are their own acceptance group, the thirteenth,
because they share a reader's task (a statement, a goal, a proof) that no
course has. Each is also read beside the physics lesson whose result it
proves, so its connection is judged in both directions. Items 1 to 4 and
8 to 10 apply as written; item 5 reads the Lean source as the displayed
code (statement before the attempt, no proof step hidden that the
conclusion needs); items 6 and 7 apply only where the lesson has a figure
or a run. Visually, the Lean pages are accepted with the same reading
column and at the same two widths as every lesson.

## 6. What the record is not

- Not a rewrite plan: "no finding" is a normal outcome for an item and for
  a whole lesson.
- Not a template: no section order is prescribed.
- Not a check of generated-sounding text: a criterion of "sounding human"
  is never a finding (the authoring guide's rule).

## 7. For agreement

1. The ten items and the four parts of a finding.
2. The action classes A to E and their routes.
3. The thirteen groups, with Lean as its own group.
4. Where the records live: proposed `docs/reviews/f160/<group>.md`, plain
   Level 1 files, one per group, written on a branch and merged per group
   after your triage (so that the record and your decisions are in the
   repository, not only on the Issue).
5. One assessment trial first: the eleven thermodynamics lessons, so that
   you can judge the depth and tone of the records before the other groups
   are read.
