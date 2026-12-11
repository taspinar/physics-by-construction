# Roadmap history: State at the change cycle `site-navigation-and-atlas`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 728 to 870.
## State at the change cycle `site-navigation-and-atlas`

Checked on 2026-10-30 at the base commit `c94c045` of the planning branch
`planning/site-navigation-and-atlas`, against the repository and `gh issue
list --state all`. The files are the truth, this section is their summary
at that commit. The change request asks for a quieter site (a four-item
menu, the two-layer atlas, Home as a landing page, the glossary in
context, the improvement link) and for raster interface artwork on
non-lesson pages; its requirements decisions are 40 and 41, its decision
record ADR 021, and its features F132 to F135 (the roadmap's last
identifier before this cycle is F131; the four Issues #337 to #340 were
created from the owner's review of 2026-10-29 with these identifiers,
before this planning).

### Published lessons

Ninety-one lesson directories in eleven strands at `c94c045` (mechanics
19, agents-llm 17, thermodynamics 9, astrophysics 8, waves 8,
electromagnetism 7, fluids 7, quantum 6, lean 5, materials 4, agents-abm
1). Nothing of this cycle adds or changes a lesson's content.

### Features: state

| Feature, Issue | State at `c94c045` | Note |
|---|---|---|
| F123, #217 | Merged (pull request #237, partial); Issue open | The owner's pass on the rendered pages (criterion 6) is outstanding. F132 changes the header and footer it built. |
| F124, #238 | Merged (pull request #252); Issue open | F134 replaces its opening, its figure on Home, and its Part A, Part B, and capstone blocks; its block carries a note. |
| F125, #239; F126, #244 | Merged (pull requests #247, #255); Issues open; the follow-up #245 (a validator error on malformed field types) open | F133 replaces the map, the views, and the controls; the manifest's concept rules stay; their blocks carry a note. The owner chose the label "Course Atlas" on #244 (2026-10-22). |
| Capstones T11, EM9, FL10 | T11 (the thermodynamics lesson 09) and EM9 (the electromagnetism lesson 07) published; FL10 planned | Checked against the front matter at `c94c045`. The atlas shows T11 and EM9 as published lessons and FL10 as planned; Home shows one of the published capstones, chosen by code. The requirements' wording of the Course atlas and Home bullets said otherwise; it was corrected on 2026-10-30 as the resolution of escalated finding M1 of planning review round 1, on the owner's instruction in the planning session, and the corrected text is approved with the rest of the planning at `finish-planning.sh`. |
| F127 | No Issue; not started | Its block carries a note: it rolls out after F132 to F135, and its preview gate moves to F133 and F134. |
| F128 | No Issue; gated by question 14 | No longer tied to Home (decision 40); its block carries a note. |
| F129 | No Issue | Unchanged. |
| F130, #236; F131, #241 | Open | Unchanged; their workflow applies to F132 to F135. |
| F132 to F135, #337 to #340 | Open, no pull request | The blocks of Phase 8, written by this planning. |

### Architecture decisions of this change cycle

- **ADR 021** records the classes by claim with interface artwork on
  non-lesson pages allowed as a registered derived raster (WebP, from a
  script, an author, or an image model), committed and never rendered by
  the build, with no text, number, or formula in its pixels; the
  committed-artifact exemption widened to such a file and nothing else;
  the two-layer atlas in native exclusive disclosures with one address
  module, the manifest's sequence entries, and the relationships moved to
  the lesson pages; Home with the hero from one data file; the four-item
  menu and the supporting pages; no contribution form without an account.
  It supersedes ADR 018 decisions 2, 3, and 4 in part (ADR 018's status
  says which parts) and amends ADR 002's exemption once more (ADR 002's
  status says so). It changes the invariants I6, I30, and I31, restated
  in `docs/architecture.md`.
- No other accepted ADR conflicts with the re-approved requirements: ADR
  013 decision 3 (no description in the curriculum file) holds, since the
  descriptions go to the manifest; ADR 014 decision 4 makes each feature
  of the phase a full run; ADR 019 and ADR 020 apply unchanged.

### Reconciliation notes

- **The open questions of the change request**, answered by this planning
  (requirements decision 40, "For the planner"; ADR 021): (1) the
  illustrations are committed as derived WebP files with their scripts
  where they exist, with a regeneration check on demand outside CI, not
  rendered at build time; (2) the contribution form without a GitHub
  account is not part of this change and stays the owner's open decision
  (requirements, unresolved question 16; "Not on the roadmap"); (3) the
  hero's copy lives in one data file beside the curriculum file, and the
  sequences' one-line descriptions and illustrations in the atlas
  manifest, never on a page; which delivered illustrations are used,
  adapted, or replaced is decided by F133's and F134's visual checks and
  the owner's approval on their Issues.
- **Where the Issues differ from the requirements**, the blocks of Phase 8
  follow the requirements (precedence: the requirements before the Issue
  text). Requirements decisions 40 and 41 assign the update of #338 and
  #339 to the planner. The planning revision may edit only the planning
  documents, so the planner applies the edits below to the two Issue
  bodies right after this planning is approved, and the edits are a
  **pre-start gate** of F133 and F134 (their "Dependencies"): neither
  feature starts, and no implementation plan of either is written, until
  its Issue matches its roadmap block. The deferral from this planning to
  the step right after its approval is the planner's, approved by the
  owner with the triage of the first planning review of this cycle
  (2026-10-30, finding M2). The edits, exactly:
  - **#338 (F133).** (a) In "Design", the bullet of the twelve
    illustrations loses "each physically correct" and its parenthesised
    list of relations; it reads that each is checked visually on the card
    (76 px) and the panel (200 px) before acceptance, and that its source
    in the provenance register is a script path, an author, or an image
    model with the model, the prompt, and the date. (b) In "Kept", the
    anchors `#<course-id>` and `#<path-id>` become the existing
    `#course-<id>` and `#path-<id>`, and the bullet gains the three
    relationship types on the lesson pages (the requirements' "Course
    atlas": they "stay in the manifest and on the lesson pages") and the
    progress and recommendation behaviour of F13 and F14 with the learning
    path data `recommend.js` reads. (c) "Dependencies" gains F64, F13, and
    F14. (d) "Acceptance criteria" is replaced by the thirteen criteria of
    F133's block: the scientific-correctness checklist of criteria 5 and 7
    leaves (decision 41 replaces it by the visual check of F133 criterion
    7), criterion 3 names the existing anchor form, and criterion 9 (ADR
    018 amended, the architecture, the notes on F125 and F126) is recorded
    as met by this planning. (e) "Risk" reads High (Level 3, assessed and
    by trigger), as the block says.
  - **#339 (F134).** (a) In "Scope", *Home*, the bullet "Keep the opening:
    the computed double-pendulum figure ..." is replaced by the hero of
    F134's block (the figure leaves Home; its function, energy check, and
    provenance stay in `src/pbc`), and the hero paragraph's last sentence
    ("Whether it replaces or accompanies the computed opening figure is
    decided at planning") reads that the hero replaces it (owner's answer,
    2026-10-30). (b) In "ADR", "the opening figure rule is unchanged"
    becomes "the opening is the hero (ADR 021 decision 4, superseding ADR
    018 decision 4 in part)". (c) "Dependencies" gains F19 and F117, and
    F133 also for the illustrations the hero image is composed from. (d)
    "Acceptance criteria" is replaced by the eight criteria of F134's
    block: criterion 2 (the opening figure unchanged) and the "generous
    room for the opening figure" of criterion 1 leave; the hero criterion
    names the eight identifiers 1a, 1b, 1c, 2a, 2b, 2c, 3a, and 3b; the
    example lessons and the capstone stay chosen by code from data;
    criterion 6 (ADR 018 amended, the note on F124) is recorded as met by
    this planning. (e) "Risk" reads High (Level 3 by trigger: the tests of
    the removed opening and blocks are removed or replaced), not "Level 3
    if the amendment touches the protected paths", since the amendment is
    this planning's.
  - #337 (F132) and #340 (F135) contradict no decision, so they are no
    gate; the planner corrects them in the same pass. #337 names F127 as a
    dependency; F127 has not started and rolls out after this phase, so
    F132 depends on F123 and F57; its risk reads Level 3 by trigger, as
    the block says. #340 names F35 for the lesson's last section; F35 is
    the annotated excerpts, and the last section is F117's footer.
- **The material** the change request names as staged under
  docs/changes/site-navigation-and-atlas/ (the illustrations, their
  scripts, the derived sizes, the text-free Part B masters, the mocks) is
  not in this worktree at `c94c045`; nothing of this planning depends on
  it. The features take what they use from the owner and commit only the
  derived files, their register entries, and the scripts that exist.
- **The F125 and F126 tests** of the map, the views, and the controls are
  replaced by F133's tests, not deleted without replacement; the
  follow-up #245 on the manifest validator stays valid for the concept
  rules that remain.
- **F127's preview gate.** Phase 6 made the owner's review of the preview
  (Home, the atlas, one lesson) on the Issues of F124 and F126 the gate of
  the rollout. Home and the atlas are replaced before any rollout, so the
  gate moves to the owner's rendered pass on F133 and F134 with F123's
  lesson (the note on F127); no delivered criterion of F124 or F126
  changes.

