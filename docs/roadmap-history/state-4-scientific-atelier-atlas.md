# Roadmap history: State at the change cycle `scientific-atelier-atlas`
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 374 to 517.
## State at the change cycle `scientific-atelier-atlas`

Checked on 2026-10-17 at the base commit `b4baed1` of the planning branch
`planning/scientific-atelier-atlas`, against the repository, `gh issue
list --state all`, `gh pr list`, and the runs of
`.github/workflows/ci.yml` on `main` read from the Actions API. This is
the refresh that section 10 of `docs/changes/scientific-atelier-atlas.md`
asks for ("all status claims are a dated snapshot and must be refreshed by
the planner before implementation"); the request's reviewed baseline was
`0aedaac`, one merge earlier. The files are the truth, this section is
their summary at that commit.

### Published lessons

Thirty-two lessons in six strands, the same as at `0c958c8` (the tables
under the two previous states): twenty-eight fill a slot of the reference
curriculum, four are Lean lessons beyond the baseline, 87 of 115 slots
are open, and the count when the curriculum is complete stays 119. F117
(pull request #205, merged 2026-10-17) added no lesson: it gave every
lesson a tested experiment entry point and the "Run this experiment"
footer, and changed no lesson text, printed output, number, or figure
(its pull request shows the pages unchanged in text, printed output, and
pixels). Two lesson pull requests are open, both built to the F117
contract: F66 (#208, D1 to D3) and F72 (#207, EM1 to EM3); if both merge
the count is 38, within the interim full-run gate of 45 lessons.

### Features: state

| Feature, Issue | State at `b4baed1` | Note |
|---|---|---|
| F117, #202 | Pull request #205 merged on 2026-10-17 as partial: criteria 7 (a reviewer's clean-machine walkthrough) and 8 (the measured first full run after the switch) follow the merge; the Issue is open with the follow-ups #203 and #204 | The first run on `main` after the merge (39010505705) had a `build` job of 17 min 11 s with the experiment check in it and failed in the `code` job on the stochastic unit test `tests/unit/test_particles_in_a_box_experiment.py` (Issue #206, filed by the owner); it published no base and deployed nothing, so the latest successful run on `main` is 38930410769 at `0aedaac`, whose base pull requests keep using (a base is accepted by the record of its run, never by recency). Until #206 is fixed no run on `main` passes. Criterion 8's record is the first passing full run after the switch. ADR 016's status records the delivery. |
| F114, #181 | Open; the style guide `docs/editorial-voice.md` merged (pull request #183) | The editorial programme is not complete: the guide is a draft until F116, and F115 (the pilot on mechanics 01 to 05 with the owner's approval) and F116 (the integration) have not started. |
| F118, #180; F119, #185 | Delivered; the F119 measurements after the merge are recorded (pull request #199, `docs/release-readiness.md`) | ADR 017 decisions 7 and 8 are accepted and applied; the three tiers are in use. |
| F120, #196 | Open; the staged evidence is recorded on the branch and the Issue; the owner's comment of 2026-10-16 supports incremental `main` in principle and asks for stronger enforced environment identity, runner-equivalence evidence, chain limits, provenance, fail-closed full verification, and a weekly full audit; no pull request is open | F121's preparation is permitted, its activation is not approved; ADR 017 decisions 1 to 6 and 9 stay proposed. `main` is not incremental. |
| F113, #150 | Paused, not closed, not superseded | A fallback decision, not a task to restart. |
| F61, #147 | Open; the selection is delivered and measured | Closure reconciles its remaining evidence on the Issue; the features that depend on F61 depend on the delivered selection. |
| F64, #167 | **Closed**; delivered | The dated four-workstreams state said the manual checks were outstanding; the Issue is closed since. F125 and F126 build on the page, never reopen it. |
| F62, #148; F63, #153; F65, #154; F68, #168; F70, #169; F71, #170 | Delivered | The curriculum file, the slots, the previews, the discovery foundation, and the first lessons of thermodynamics and waves; all built on by this cycle. |
| F25, #56; F26, #53; F44, #45; F57, #49 | Delivered | The home narrative, the prerequisite graph, the visual system, the identity: built on, not reopened (requirements decision 36). Their blocks carry a note where decision 37 supersedes an out-of-scope line. |
| F66, #189; F72, #187 | Open, with the pull requests #208 and #207 | Lesson features of waves C1, within the interim gate. |
| F67, #190; F73, #188 | Open, no pull request | Lesson features of wave C1. |
| F112, #151 | Open as a status report | Cannot declare completion with 87 slots open. |
| The deferred findings #8, #34, #66, #138 and the workflow Issue #165 | Open | Assessed for applicability when relevant; not prerequisites of a lesson or of the atelier. |
| #206 (new, 2026-10-17) | Open; a lesson fix, not a roadmap feature | Replaces the single-sample threshold of the gas lesson's pressure test by a statistically justified verification; until it merges, no run on `main` passes. It precedes the atelier in practice, because every feature of this cycle needs a passing `main` for its base and its deployment. |

### The verification gate

The owner's interim full-run gate (ADR 014 status, decided 2026-10-15):
the one `build` job of a full run has a 60-minute timeout with a
50-minute planning budget, approved for up to 45 lessons. The sentence of
Phase 4 "no lesson feature takes the count past 32 before F113" is
therefore superseded, as the Phase 4 gate paragraph now says: a
dependency entry "F113" or "F113 by the lesson-shard rule" is satisfied
for every lesson feature that keeps the count at or below 45; past 45 the
gate needs a further decision of the owner, or ADR 017 accepted and F121
delivered, or F113 resumed. F117 added a fourth execution of every lesson
to the `build` job; the one measured run (39010505705, 17 min 11 s, cache
state not read) is below the earlier 21 to 31 minutes, and F117's
criterion 8 records the first passing full run. Reassess the capacity
before the count approaches 45, not when the next lesson would exceed it.
The atelier's features change shared inputs and are full runs on every
pull request (ADR 014 decision 4); they add no lesson.

### Architecture decisions of this change cycle

- **ADR 018** records the scientific atelier as scoped CSS, shared
  templates, and self-hosted fonts on the Quarto baseline of ADR 001; the
  three visual asset classes of requirements decision 37 (interface
  artwork, conceptual illustration, scientific result, with animation
  allowed under conditions) with their sources in the repository; the
  course atlas at the existing path address, generated from the
  curriculum file, the front matter, and one validated map manifest,
  with three explicit edge types, planned content never linked or
  counted, every lesson reachable without scripts, and the atlas's
  controls stored nowhere; the home page with a static verified opening
  figure and without the rejected section; and the three-part rendered
  review. It supersedes the blanket exclusion of decorative imagery and
  animation that the earlier non-goal and the out-of-scope lines of F44,
  F64, and F25 recorded (those blocks stay as history and carry a note).
  It amends one decision of an ADR: condition 2 of the replay-fixture
  decision of ADR 002, under which the committed-artifact check exempts
  the fixture location "and nothing else", gains one declared exemption,
  a provenance-registered authored interface-artwork SVG under
  `site/assets/` (ADR 018 decision 2), the third committed input a build
  cannot regenerate after the replay fixture of ADR 002 and the dataset
  samples of ADR 007; no raster and no other image type is exempt
  anywhere. Otherwise it extends ADR 002 and ADR 013 and supersedes no
  other decision of an ADR. F123 to F127 deliver it; F128 the
  interactive pendulum if the owner decides it.
- **ADR 019** records the agent skills of requirements decision 38 as
  audited, pinned, project-local guidance of the development workflow at
  `.agents/skills/`, never a dependency of the site, the build, the
  deployment, or any CI job and never evidence; the provenance record of
  every third-party skill; the planner, implementer, reviewer, and
  verification contract; the skills configuration check, the one check
  that reads the directory, which fails visibly on a missing skill; and
  the bounded pilots. It extends ADR 006 and ADR 010. F122 delivers it; F123
  to F129 apply it.
- No accepted ADR conflicts with the re-approved requirements. ADR 001
  is reaffirmed; ADR 016's footer contract (the experiment section with
  its anchor) is kept by the shared footer of F123; ADR 014 decision 4
  makes every shared change of the atelier a full run, which the slices
  respect.

### Reconciliation notes

- The change request's delivery slices map to features as follows
  (section 8 of the request; IDs allocated here, none reused): slice A
  (reconciliation) is this planning, with its design specification in
  F123, its map data contract in F125, and its skill audit in F122; A2 is
  F122; B is F123; C is F124; D is F125; E is F126; F is F127, which also
  carries the publication-ready polish of G; G's validated pendulum is
  F128; H is F129. The end-to-end preview the request asks for first is
  the state after F123, F124, F125, and F126 (the home page, the atlas,
  and one existing lesson in the new template), inspected by the owner
  before F127 rolls the design out; it is a gate recorded on the Issues,
  not a feature.
- F25, F26, F44, and F64 are delivered and are built on. The out-of-scope
  lines of F25 ("hero imagery"), F44 ("decorative imagery, any branding
  graphic"), and F64 ("images that are not F63 previews; animation") are
  superseded by requirements decision 37 and ADR 018 for interface
  artwork, conceptual illustrations, the one verified opening figure, and
  accessible animation; each block carries a bracketed note and is not
  rewritten. The F63 preview contract is unchanged; map artwork never
  replaces a preview.
- The owner's answers recorded in the requirements (2026-10-17) narrow
  the request: the home opening ships as a static figure from an
  existing verified implementation (F124), the interactive pendulum is
  its own gated feature (F128, unresolved question 14), the Manim pilot
  is not scheduled (question 15), and each third-party skill's outcome is
  the owner's per-candidate approval (question 13, F122).
- The mockups that chose the direction are references; nothing of their
  equations, plots, counts, or six-region structure enters the roadmap,
  the manifest, or a page (ADR 018 decision 2 and 3).
- Lesson authoring is not blocked by the atelier: the lesson features of
  waves C1 to C4 proceed in their own worktrees within the interim gate;
  the coordination rules under "Phase 6" say how a shared-template
  change and a lesson feature in flight rebase, and no feature of this
  cycle changes a scientific claim, a computed number, a figure's data,
  or a verified artifact.
- The "Later phases" bullets of the requirements for decisions 36 to 38
  are covered by F122 to F129; nothing of the request falls outside the
  approved requirements, and nothing of it is planned around them.

