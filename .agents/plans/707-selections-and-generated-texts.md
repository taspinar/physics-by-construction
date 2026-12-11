# Plan: central corrections of the F160 assessment, Parts B and C (Issue #707)

Source: Issue #707 (Parts B and C), the owner's decisions of 2026-12-09 in
its two comments (Part C: the agent recordings are authored examples;
decision 7: a digest per selection), and the assessment's check
(`checks/paths-reasoning-research-check.md`, "Code selections") and group
files kept by the supervisor. Part A (the order and the header's count) is
one pull request under a separate Issue, with the introductions of #674
(the owner's decision "Organisation"); this plan does not touch it. Written
by the implementer at the start (no plan existed).

Skills: none (no new visual deliverable: a generated box, a label, a
collapsed card, and restored listings; no figure, diagram, or page layout).
Skills: none (pbc-physics-teaching not useful: no lesson's sequence,
explanation, or exercise changes; the six restored listings return to what
their sentences already name, and the wording of the agent pages changes
only in how it names the evidence).

Risk: Level 3. Paths: `src/pbc/authoring`, `src/pbc/agents`, lessons, tests,
`data/registry` (sensitive), `docs/authoring.md`. Triggers: a changed
scientific claim `main` publishes (the agent pages stop calling their
messages recorded runs; the data cards stop stating derived results), and a
strengthened verification guarantee (the digest of a selection). No ADR
changes (below). `src/pbc/authoring` is a shared input: CI runs everything.

## Part B. Code selections by line numbers (C3)

### B1. The six restored selections

Ranges checked against today's source (the assessment's restoring ranges,
re-read on `094f0c1`):

| Lesson | Call | Today | Restored |
|---|---|---|---|
| SA3 `electromagnetism/10-simulators-and-instruments` | `contract.Instrument` | `(21, 37)`, ends in `raise InterlockOpen(` | `(21, 51)`: `excite` whole, as SA9 shows it |
| SA3 | `recorded.RecordedBench` | `(26, 49)`, starts on a lone `}` | `[(36, 55), (66, 89)]`: `capture` whole with its refusal, and the loop of `_take` with the `_same` comparisons the next sentence names |
| SA9 `agents-llm/25-autonomous-physics-lab` | `campaign.Campaign` | `(25, 74)`, ends on `elif ...:` | `[(45, 57), (65, 84), (86, 103)]`: the three refusals, the protocol call, the record, `_keep` with the checkpoint; leaves out the version-2 branches and the region markers. Line 57 (`plan = self.plan`) is kept, as the protocol call reads `plan` |
| SA5 `agents-llm/01-an-agent-runs-an-experiment` | `draw_agent_evidence` | `(1, 15)`, ends on the condition of the `if` | `(1, 16)` (an original off-by-one) |
| MAT6 `materials/05-stress-strain-measurements` | `draw_elastic_regime` | 5 of 7 ranges drifted | `[(5, 8), (27, 28), (38, 39), (49, 50), (73, 77), (85, 87), (100, 100)]` |
| W7 `waves/09-lycopodium-diffraction-lab` | `draw_scaling` | 3 of 4 ranges drifted | `[(12, 31), (38, 38), (46, 47), (75, 77)]` |

No other listing changes (criterion 3): every other selection gets only its
digest, which does not change what it shows.

### B2. The guard: a digest per selection (the owner's decision 7)

- `excerpt(obj, lines=..., digest="<12 hex>")`. The digest is the first 12
  hexadecimal digits of the SHA-256 of the text the ranges select, in the
  order given (the lines of the object, each range's lines joined, the ranges
  joined by a newline). It changes when a selected line changes or when
  another line moves into the range; it does not change for edits outside
  the selected lines.
- The build fails when a `lines=` selection names no digest, or a digest
  that is not that of its text today. The message names the object, the
  ranges, the digest written and the one of today, and says to read the
  sentence around the listing first, then move the range or confirm the
  digest. Nothing updates a digest automatically: no script, no flag. The
  digest lives beside the range in the lesson's cell, so confirming it is
  an edit of the lesson that the review reads with the surrounding
  sentence (the owner's wording of decision 7).
- `digest=` without `lines=` is an error (a region is anchored by its
  markers, a whole object by its name).
- A unit test (`tests/unit/test_excerpt_selections.py`) parses every code
  cell of every lesson page with `ast`, runs the page's import statements,
  resolves each `excerpt(..., lines=...)` call's object, and checks its
  digest against the source. It runs with the unit tests on every pull
  request, so a change of `src/pbc` that moves a selected range fails even
  when no lesson is rendered. The build's own check stays as the second
  line.

Alternatives considered and not chosen (the owner chose the digest): a
pattern or marker anchor (changes the source files of 17 lessons and still
does not say the text is the one the prose names); the digest in a separate
file (confirming it would not be read beside the sentence).

ADR 023 decision 7 checks that a listing matches its source and that its
markers and line numbers are accurate. The digest adds one check to the same
display form and changes no decision, so no addendum is written; the rule
goes into `docs/authoring.md` ("Show code by reference"). If the owner wants
it in the ADR, that is a separate Level 3 addendum.

## Part C. Generated texts, data cards, the provenance of agent recordings

### C1. One rule: the origin comes from the fixture's own record

**Superseded by C8** where they differ (C1 to C3): the origin is read from
the registry `site/agent-origins.yaml` by `pbc.fixture_origins.origin`,
never from the fixture's `model` field alone, and there are three
categories, not two. No module `pbc.agents.origin` exists. The text below is
kept as the record of the first design.

Every fixture records its origin in its `model` field. Today:

- 55 lesson fixtures (SA5, SA7, RR5, MD8, D1, MD1, D3, MD7, AE2, AE3, D4,
  D5, AI6, SA8, MD5, MD6, MD9, AE5, AE6, Lean 06): `<model> in a Claude Code
  session`, or (SA5's older fixture and RR5's three)
  `<model> (run by Claude Code in a session, not through a provider API)`;
- the products' live fixtures (`products/testbench`, the Physics Lab): a bare
  model identifier, which `save_recording` writes from a provider client;
- placeholders: `"placeholder": true`.

`pbc.agents.origin.origin(recording)` (a module of its own: `pbc/agents/replay.py` is part of the frozen identity of the testbench candidate and stays unchanged) reads it: `placeholder`, `session`
(either session form: an authored example), or `provider` (a bare model
identifier: a recorded run through a provider API). Any other text fails the
build: there is no default. No fixture changes, none is re-recorded, and no
model is called (the owner's decision).

### C2. The replay display (`pbc.agents.display.RunDisplay`)

The `authored=` argument is removed; the label follows `origin`:

- `session`: "**Authored example, not a recorded model run.** Claude
  (`<model>`) wrote the messages below in a Claude Code session on <date>;
  no model produced them through a provider API, so they show how the
  harness and its checks work, not how a model behaves on its own. This
  build did not call a model. It ran every tool call again; the results
  shown are the ones it computed." Steps are "Message (authored example)";
  the ending is "The example ends with a message that requests no tool."
- `provider`: the existing "Recorded run" text.
- `placeholder`: as today.

The six call sites that passed `authored=True` (SA7 twice, MD8 twice, Lean
06 twice) drop it; every other call site now gets the authored label from
its fixture.

### C3. The last section's box (`pbc.authoring.reproduce`)

`reproduce_this` reads the origins of the fixtures the page replays: the
`replay*.json` next to the page, or, for a lesson that replays the fixtures
of other pages, the pages its experiment module names in `FIXTURE_PAGES`
(AE1, AE4; after review round 1, finding M2, also RR5, AE6, AE2, AE3 and
AE5, each with its own page in the list; a test fails when a replay module
holds the directory of another lesson with fixtures and does not list it). An agent lesson without a fixture fails the build.

- The sentence, the line before the commands, and the paragraph on what the
  replay does name the evidence by its origin: "Replay this page's authored
  agent examples on your own computer", "replay the authored examples";
  "recorded agent run" only where every fixture is `provider`; both named
  when they are mixed.
- The live-run box says, for authored examples, that they were written by
  Claude in a Claude Code session, and that the live run asks a model
  through the OpenAI API in this harness: a new run, neither a repeat of the
  examples nor evidence about them.
- MD8: `LIVE = "pbc.agents.design_lab --rig full"`. A unit test parses every
  agent lesson's `LIVE` command with its module's own argument parser, so a
  required option cannot be missing again.
- The verify page's name of the `replay` evidence kind: "replayed agent run"
  (not "recorded run").

### C4. The data card (`pbc.authoring.datalab`)

- The card is a closed native `<details>` ("Data card: <title>"), so it does
  not stand open before the first observation; no JavaScript.
- The fields calibration, masks, and uncertainty show the record's own
  statement. The part of a field from "Derived (dossier):" on is an estimate
  made when the dataset was accepted; the card does not show it and says
  instead that the estimates made from the data are the lab's own, below.
- The licence `equivalent-permission` (a schema value of ADR 007) is shown as
  "Written permission of the rights holder, equivalent to an open licence for
  this use".
- The sentence on the committed sample names the figures made from it only
  when a figure of the page names the dataset (`fig-dataset`); otherwise it
  says no figure of the page is drawn from it (MD10).
- A unit test renders the card of every `go` dataset a lesson shows and
  fails on developer wording ("spike", "dossier", "F<n>", "Issue #", "plan
  <n>") and on "Derived".

**Registry texts.** What may change: the descriptive fields the card shows
(`calibration`, `masks`, `uncertainty`, an artifact's `description`), reworded
without changing a fact or a number: "this spike" becomes "this project's
inspection", "(dossier)" becomes "(the dataset's notes)", a feature number
is dropped. Two further fields the card shows were reworded in the same way
(corrected after review round 2, MIN2; an earlier version of this plan did
not name them): the `title` of the three AD3 cards (ad3-bench-2026-11,
ad3-rlc-pilot, ad3-rlc-coil-followup: the feature number at its start is
dropped, "the F140 pilot" becomes "the physical pilot") and `source.creator`
of ad3-bench-2026-11 and ad3-rlc-pilot (a feature number dropped; the
person, the instrument and the module named are the same). No fact, date,
number, or identifier of a dataset changes. Not changed, though they still
name a feature: `rights.figure_credit.short` of ad3-bench-2026-11 ("F145
bench sessions") and of ad3-rlc-coil-followup ("F155 coil-loss follow-up").
The card does not show them; they are the credit of figures, and are left
to F160 with the figures of the labs. What is a registration and stays:
`decision`, `rights` (licence, answers, the recorded permission and its
dates), the rest of `source`, `downloads` and
digests, `notes`, `estimates`, the `attribution` text (the citation the
rights holder or the owner wrote; on the AD3 cards it names "F140" in the
title of the owner's own dataset, which stays as the citation is written:
listed as the one exception for the owner).

### C5. The lesson prose and the docs

- "Recorded run(s)", "the recording", "recorded messages" for the agent
  runs on the pages whose fixtures are `session` become "authored
  example(s)" / "authored run(s)"; the pages SA5 and RR5 stop saying that
  the maintainer records their fixtures with `--record` and say who wrote
  them. Instrument recordings ("a recorded run cannot make a new
  measurement", SA3, SA9) are measurements and keep their words.
- Sentences that draw a conclusion about a model's behaviour from authored
  examples are listed below with their routing; they are reworded by F160
  (prose) or Issue #706 (a claim's text), not here, unless the sentence only
  names the evidence.
- `docs/authoring.md`: the rule of C1 to C3 (replaces "the page passes
  `authored=True`"), the digest of B2, the card of C4.
- Plan 88 records the owner's acceptance of the RR5 fixtures as authored
  examples (2026-12-09), the acceptance it recorded as missing.

### C6. The RR5 decision (criterion 4)

Recorded in this plan, in plan 88, and applied by C1 to C3: RR5's three
fixtures are authored examples by Claude in a Claude Code session, shown so,
and never as provider-API recordings or as evidence of independent model
behaviour.

### C7. Sentences that draw a conclusion about a model's behaviour

Found in the sweep of C5 and not reworded here (the owner's routing: F160
for prose, Issue #706 where a claim's text changes). Where the only problem
was the word "recorded", it was changed here.

| Page | Lines (at this change) | Sentence, in short | Routing |
|---|---|---|---|
| SA5 `agents-llm/01` | 671-673 | "the agent, given it, ran it correctly once ... does not show that the agent adds anything" | F160 |
| MD8 `agents-llm/04` | 367-382 | the claim counts the model's sessions as an LLM strategy beside the scripted ones | #706 |
| MD8 | 389-392, 462-464 | "The model's sessions lie between on average ..."; "Five authored sessions measure how this model chose readings" (now contradicts the origin note) | F160 |
| D1 `agents-llm/05` | 244-247, 328-329 | the agent's rounding "happened to agree with the world"; "good judgement from a lucky prior" | F160 |
| MD1 `agents-llm/06` | 260-265, 468-470 | what each agent concluded; "The agents computed without code" | F160 |
| D3 `agents-llm/07` | 229-231 (claim), 235, 317-319 | "did not fall back on the inverse square" | #706 (claim), F160 |
| MD7 `agents-llm/11` | 297-300 | "It read the angular momentum off its first trajectory ..." | F160 |
| AE2 `agents-llm/12` | 245, 265-267, 444-446 | "The agents rounded their estimates"; "physics the model knows" | F160 |
| AE3 `agents-llm/13` | 181-183, 202-204, 368-370 | "The model's knowledge gives it the form of each law" | F160 |
| D4 `agents-llm/14` | 343-347 | "An agent that knows Newton's law and rounds well ..." | F160 |
| AI6 `agents-llm/16` | 227-233, 258-260 | "the model knows the physics of these pictures well" | F160 |
| SA8 `agents-llm/17` | 319-321 | "The model passed every test on a textbook problem" | F160 |
| AE1 `agents-llm/21` | 273-275, 311-313 | "the agents chose large speeds"; "right from general knowledge" | F160 |
| AE5 `agents-llm/23` | 52-55, 188-190, 267, 276 | "they measure how often Claude Opus recovers on this task" (contradicts the origin note); the exercise "The agent recovered the law in four of four" | F160; #706 where a claim |
| AE6 `agents-llm/24` | 171-182 (claim), 211-212 | repeated sessions read as a reviewer's variability | #706 (claim), F160 |

### C8. Three categories (the owner's decision of 2026-12-09, replacing the two-way rule)

The owner's later comment on Issue #707 replaces C1's rule "session =
authored example" with three categories: **authored** (written, composed,
or illustrative, or not established sufficiently as a real model session),
**session** (real model messages generated in a Claude Code session, the
model led through the lesson's harness and responding to its intermediate
results), **provider** (a run through a provider API by the described
protocol). RR5's three fixtures and SA5's older one stay authored.

- **The registry.** `site/agent-origins.yaml`, one entry per fixture a page
  shows (the 55 lesson fixtures and the one live testbench run AE7 shows),
  with the fields the owner listed: `environment`, `model_generated`,
  `responded_to_results`, `results_by_harness`, `steering`, `limits`,
  `sources`, the shown `note`, and `content` (the fixture's
  `content_digest`, by which a page finds its entry). Read by
  `pbc.fixture_origins` (a module outside `pbc.agents`: the agent package
  reads no file but a fixture, ADR 004 and `test_agents_boundary`; and
  `pbc/agents/replay.py` stays unchanged). Under `site/`, it is a shared
  input: a change runs everything.
- **The generator.** `RunDisplay` labels each category with its own words
  ("Authored example, not a model run"; "Model session, not a provider-API
  run", whose meaning holds for that session and its conditions; "Recorded
  run"), with the entry's note. The last section's box names the categories
  of the page's fixtures ("this page's model sessions", "authored
  examples", "the recorded agent run"), says what each may show, and says
  the live run is no repeat of them. A fixture without an entry, an entry
  whose content is not its fixture's, and a category the fixture's `model`
  field contradicts fail the build.
- **The origin check.** From the plans, commit messages, Issue and pull
  request texts, `docs/discovery-protocol.md`, and the owner's local Claude
  Code transcripts of the implementer sessions (not committed: the
  step-by-step evidence that each session's messages equal the fixture's
  rests on them; the committed records state the protocol). No model was
  called and no fixture changed.

**Overview for the pull request.**

| Category | Fixtures | Lessons |
|---|---|---|
| authored | 10 | SA5 (older run), SA7 (2), RR5 (3), MD8 (the two worked runs of F20), Lean 06 (2) |
| session | 45 | SA5 (bounded run), MD8 (five strategy sessions), D1, MD1 (3), D3, MD7, AE2 (8), AE3 (3), D4, D5, AI6 (2), SA8, MD5, MD6, MD9, AE5 (10), AE6 (4) |
| provider | 1 | AE7 (the shown run of the testbench's live evaluation; not a lesson fixture) |

The ten authored lesson fixtures: the implementer wrote the messages into a
scripted client (SA7, RR5, MD8 F20, Lean 06; the records say so), or the
origin cannot be established (SA5's older run: no transcript survives).
AE1 and AE4 replay the fixtures of D1, MD1, AE2, AE3 (sessions).

**Doubtful cases, for the owner.**

1. Eight sessions whose tools only acknowledge an answer (AE2's picture and
   text tasks, AE3's three plain models, AI6's two runs, SA8): real model
   messages in the harness loop, but no intermediate result to respond to.
   Recorded as `session` with `responded_to_results: none offered`, and the
   page says the session shows the answers, not a response to results. If
   the owner reads "responded to intermediate results" strictly, they move
   to `authored` by changing one field each.
2. AE5's first repeated trial ran under other conditions (its messages
   relayed by the implementer's session after a permission check refused its
   own command; the four-call limit told in words). Kept as a session; the
   page now states the difference.
3. Selection: discarded attempts for process faults are recorded (D1: one
   reply that was a summary; MD7: a refused request and a result copied
   wrongly by hand; AE2/AE3: a first round refused by a provider safeguard
   and one retry that returned a summary). None was discarded for its
   outcome, as far as the transcripts show.
4. All session evidence beyond the plans' own statements is in local
   transcripts, not in the repository. If the owner requires committed
   evidence, the plans' "Recording" paragraphs are what remains.

**Prose corrected here** (pages that would otherwise contradict their own
origin note, or conclusions not limited to the sessions run):

- The earlier rewording of this branch, which called the sessions of 18
  lessons and their experiment modules "authored examples", is undone: those
  files are back to `main`'s wording, except the selection digests of Part
  B, `FIXTURE_PAGES`, and `LIVE`.
- SA5: the bounded run is a model session (the replay paragraph, the
  provenance sentence, which no longer says the session could not see the
  page, the limits, the paragraph on the committed fixtures). MD8: the five
  strategy sessions are model sessions, the two worked runs stay authored.
- AE5: the ten trials show how often Claude Opus recovered in these ten
  sessions under their conditions, not a general success rate; assumption
  2 and a new limit name the relayed first trial, the shared seeds, the
  simultaneous runs, and that no session was discarded. AE6: the two
  sessions of a role show that decisions can differ, not how often.
- AI6, AE3, AE2, AE1, SA8: "the model knows the physics" and like sentences
  limited to the sessions run.

**Claim scopes, included after all (the owner, 2026-12-11).** Pull request
712 of Issue #709 did not contain the 41 scopes below; Issue #714 was opened
for them, and the owner decided to take them into this pull request before
its last review round ("neem ze op"). Each scope was checked against the
registry: every evidence fixture of the 41 claims is of category `session`
(SA5's bounded run; MD8's five sessions, not its two authored runs; AE1 and
AE4 through the session fixtures of the pages they replay). Only the
`scope` attribute changes: "recorded run(s)", "recorded trials", and
"recorded sessions" become "model session(s)"; no claim text, type,
evidence, number, or output changes. The paragraph below is the list as it
was written, when they were still left to Issue #709.

**Claim texts listed for Issue #709, not changed here.** The `scope` of 41
claims on session pages names "recorded run(s)", "recorded trials", or
"recorded sessions" where the origin is a model session (SA5 623, 666; MD8
378; D1 218, 243; MD1 232, 258; D3 229; MD7 294; AE2 241, 262, 440, 517;
AE3 198, 206, 289; D4 229, 256; D5 210; AI6 222, 254; SA8 166; MD5 213, 241;
MD6 301, 327; MD9 209, 234, 274; AE1 197, 209, 265, 305; AE4 227; AE5 159,
189, 214; AE6 174, 208, 245, 281; line numbers at this change). Proposed
wording: "model session(s)". MD8's claim counting the sessions as an LLM
strategy (378) and AE6's reading of two sessions as a reviewer's
variability (174) stay with #706 as in C7. The rest of C7 was corrected
here where it is prose, or stays with F160.

### Deferred, with the reason

- `src/pbc/products/testbench/report.py` ("Earlier recorded runs of the
  lessons", the testbench report behind AE7), `earlier.py`, `evaluate.py`,
  `__main__.py`, `docs/products.md`, `docs/modules/products.md`: the
  products' reports are evaluation artifacts; their wording is left to F160
  with the report's own regeneration. The page AE7 itself is not reworded: its
  experiment module calls them "the lessons' earlier recorded runs", and
  that text stays (corrected after review round 2, S1: an earlier version
  of this line named a wording that does not exist).
- `pbc/agents/replay.py` is not changed: it is one of the code files whose
  digests identify the testbench's frozen candidate (`CODE_FILES` of
  `pbc.products.testbench.candidate`); a change unbinds AE7's sealed traces
  from their freeze. The origin rule lives in `pbc.fixture_origins`, with
  the registry `site/agent-origins.yaml`.

- "question = 1, recorded = 1" (an acknowledgement shown as a number, AE5,
  AE6, SA7) and a separate label for an instrument failure: the assessment
  rates them desirable and routes the explanation to a clause of each
  lesson (F160); no criterion of this Issue names them.

## Steps

1. B1 and B2: `excerpt(digest=)`, the digests of all 34 calls, the six
   restorations, the unit tests.
2. C1 to C3: `origin`, `RunDisplay`, `reproduce_this`, `FIXTURE_PAGES`,
   `LIVE` of MD8, the tests.
3. C4: the card, the registry wording, the test.
4. C5: the lesson prose, `docs/authoring.md`, plan 88.
5. Verification: the front matter (descriptions, outcomes) of eight agent
   lessons changes, and `src/pbc/authoring` is a shared input: CI runs
   everything. A session does not run the full `./scripts/verify.sh`; the
   targeted tier runs locally and the full run is recorded as `pr_ci`
   pending.
