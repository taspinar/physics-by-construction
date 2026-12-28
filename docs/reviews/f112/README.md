# The curriculum completion audit (F112, Issue #151)

The result stands in `docs/release-readiness.md`, "Curriculum completion
audit (F112)". This directory holds its evidence. The audit repairs nothing
and changes no decision about the curriculum.

| File | What it holds | Made by |
|---|---|---|
| [completion.json](completion.json) | The audited commit, the class of every core slot with its lesson or evidence, the four indicators, and the sixteen labs with their datasets | `uv run python -m pbc.authoring.completion --write`; `tests/unit/test_curriculum_completion.py` fails when it differs from the sources |
| [screen-reader-checklist.md](screen-reader-checklist.md) | The manual pass for F112 and F180: the home page and one lesson, heard by the owner | By hand |

## How a slot gets its class

The rules are in the docstring of `pbc.authoring.completion`. The reference
is the roadmap's slot mapping, so a slot that left `site/curriculum.yaml`
without a decision is still counted, as outstanding.

"Filled" says that a lesson is published. That the lessons are substantive
rests on F160, not on a second didactic review:

- every one of the 127 lessons was assessed, and all 1295 rows of the
  [register](../f160-register/README.md) are `closed`. A lesson with an open
  row would not count in indicator 2;
- the owner accepted the thirteen groups on 2026-12-23, as they were on
  `main` at fd9030e6
  (<https://github.com/taspinar/physics-by-construction/issues/725#issuecomment-7970193401>).
  The later corrections (the book read and the batches C0 to C5) came after
  that acceptance. The owner merged them; no second acceptance per group is on
  record.

## The eleven additions and the seven enhancements

Requirements decision 26. Ten of the eleven additions have a core lesson; AI8
has none. Six of the seven enhancements are in a lesson; the one of R5 is not.

| Addition | Lesson | Why it repeats no other |
|---|---|---|
| M17 | `rotational-motion` | The only lesson on rigid bodies: inertia tensor, torque, precession. M10 and M11 treat point masses and pendulums. |
| T9 | `heat-engines-and-thermodynamic-cycles` | Work and heat along cycles, and the Carnot bound. T3 defines entropy from ensembles and has no cycle. |
| W9 | `sound-and-the-doppler-effect` | Pressure waves in pipes and moving sources. W2 has the string and interference, and no moving source. |
| FL9 | `finite-volume-methods-and-conservation-laws` | The method for any system, with its budgets. FL4 has the shock of one scalar equation, FL5 applies the method to shallow water. |
| AST10 | `special-relativity` | Boosts, intervals, four-momentum. AST4 has the orbits of general relativity. |
| D13 | `discovering-conservation-laws` (now MD7) | Finds what stays constant, without an equation of motion. MD4 finds the equation. |
| T10 | `from-finite-differences-to-finite-elements` | The weak form and a mesh. T6 solves the same equation on a grid, which T10 recovers as a special case. |
| T11 | `thermal-engineering-of-an-ai-accelerator` | A design decision with the method of T10. |
| EM9 | `adaptive-phased-array-beam-steering` | A design decision for an array of antennas. EM6 has a waveguide and the radiation of one and two wires. |
| FL10 | `reconstructing-the-2025-kamchatka-tsunami` | FL5 in two dimensions on a sphere, against ocean records. |
| AI8 | none | **Not present.** Decision 42 made it an exercise of SA4 (`measurement-quality`, which reads a generated clip frame by frame) and an optional extension; decision 45 puts F97 outside 1.0. |

| Enhancement | Lesson | Why it repeats no other |
|---|---|---|
| D6, identifiability | `inverse-physics` (now MD2) | Which parameters the data bound, for a known law. MD5 has a faulty gauge and noise, and a law that is unknown. |
| D9, information gain | `experimental-design-agent` (now MD8) | Chooses the next measurement. No other lesson scores a design before a reading. |
| AI6, still images | `multimodal-physics-reasoning` (extension AI6) | Questions about pictures, counterfactuals included. SA4 reads instruments and one diagram. |
| EV1, physical tools apart from software | `defining-scientific-quality` (AE1) | EV1 is retired. AE1 measures calling a tool correctly and choosing an informative measurement apart. |
| EV2, prior knowledge | `interactive-discovery-benchmarks` (now AE2) and `agent-versus-non-agent-baselines` (AE3) | AE2 compares full, partial, and no prior knowledge; AE3 compares contestants. |
| R5, physical constraints | none | **Not present as a lesson.** It is the optional materials track of RR8, which is a design and not built, and the optional extension R5; decision 45 puts F110 outside 1.0. |
| Q5 and Q8, Bell inequality | `quantum-entanglement`, `quantum-measurement-statistics` | Q5 derives the bound and samples the quantum prediction. Q8 tests both on recorded counts. |

## Six levels (#785, row Y7)

Six lessons were rated easier than one of their prerequisites. The scale is
defined in `pbc.authoring.path`: level 2 "builds on earlier lessons and
combines their ideas", and its exercises "need more than the worked examples
show"; level 3 has "longer derivations, experiments, or proofs, with exercises
that leave the route to you". It rates what the lesson itself asks. The
prerequisites are stated beside it.

| Slot | Level | Prerequisites and their levels | Judgement |
|---|---|---|---|
| AST7 | 2 | M8: 3 | Keep. It uses the circular orbit and Kepler's third law of M8. The geometry is short, and both exercises name what to compute. |
| AST9 | 2 | M8: 3 | Keep. It uses one result of M8, the circular speed; the fits are explained in the lesson, and both exercises give the formula. |
| D1 | 2 | SA5: 2, MD2: 3 | Keep. It fits two parameters. MD2 is needed for the error of a fit, not for its longest part. |
| FL7 | 2 | FL3: 3 | Keep. It measures the wake that FL3 computes and needs its picture and the Strouhal number, not its solver. |
| MAT6 | 2 | MAT3: 3 | Keep. It fits a straight line and integrates a loop; from MAT3 it needs the linear law alone. |
| EM7 | 3 | EM5: 2, EM6: 3 | Nothing left to judge: #792 changed it from 2 to 3. |

No other lesson is rated below one of its prerequisites. One point for the
owner: #792 raised EM7 *because* it requires a lesson of level 3. That reason,
taken as a rule, would raise the other five too. The audit recommends the
definition as it stands and no such rule.

## Navigation and addresses

`tools/audit/walk_site.py` follows "Next" from the first lesson to the last on
a site that CI built. On the site of 86d70c40 (CI run 51925328129) it visits
all 127 lessons once, "Previous" leads back the same way, and the eight
courses, the four method paths, and the Lean lessons are each one unbroken
stretch in the order of the curriculum. All 150 pages that the history of
`main` ever added under `site/` are pages of that site, and on 2026-12-27 each
of the 150 addresses answered with status 200 on the published site. The walk
of the audited commit's own site gives the same result: 127 lessons, unbroken
sequences, 150 of 150 addresses present ([navigation.json](navigation.json)).

## The labs

`completion.json` lists the datasets of each of the sixteen labs. The command
that writes it stops when a lab shows no data card, when a card is invalid or
has no go, when the licence or the dossier is missing, or when no claim of the
lesson names a dataset as its evidence. None of that occurs. On 2026-12-27
every source page and every DOI of the eighteen datasets was opened. All
answered, with one exception, finding 1.

## Reproduction on another machine

`tools/audit/reproduce_lessons.py` clones the audited commit from GitHub,
sets up its own environments and Lean packages, and compares each lesson with
the site CI built for that commit on Linux. Its docstring defines the four
classes. They are never added together. The run of 2026-12-28 compared all 127
lessons of 40ce78d3 on macOS (arm64) with the site of CI run 52190849240
(Linux, x86-64). The record is [reproduction.json](reproduction.json).

| Class | All 127 | The fourteen in detail |
|---|---|---|
| Identical, byte for byte | 0 | 0 |
| Every number equal at the precision shown, other bytes | 113 | 12 |
| A difference beyond that | 14 | 2 (AST1, MAT2) |
| Failed | 0 | 0 |

**So the criterion "the sampled reproductions byte-identical at displayed
precision" holds for twelve of the fourteen, not for all.**
The owner accepted the two explained differences, AST1 and MAT2, as sufficient
on 2026-12-28 (<https://github.com/taspinar/physics-by-construction/issues/151#issuecomment-8139044857>).

The fourteen of all 127 with a difference, by kind
(Mac first, the published site second):

| Kind | Lessons | What differs |
|---|---|---|
| Compression only | SA4 | The frames of the clip viewer are other PNG files with the same pixels. The tool compares the files, so it counts them as a difference. |
| Rounding, or a quantity of the size of round-off | MD7, MAT2, AE6, M10, M16, W3, MD10, and the Lean lesson `collision-momentum-proved` | Residuals near 1e-16; the last digit shown (MAT2 0.999 and 1.000, W3 40.3991 and 40.3990); the sixteenth digit of a number printed in full (AE6); the error of a second difference at a step that is too small (M10); the fifth decimal of a widget's curve (M16); two chi-squares of a refit (MD10: 274,936 and 274,944; 1,978 and 1,971). No statement of a page depends on them. |
| A chaotic motion | M9, AST1, T0, T2, T5 | Rounding grows until the run is another sample of the same system: the exponent of M9 after 50 s is 1.36 and 1.16, the moment ratio of T0 1.987 and 1.976. The prose beside these numbers was read on the published pages: every check passes on both machines and every statement holds. All five tell the reader that rounding changes the run. |

A first run, on 2026-12-27 for b62e25b8 (CI run 52000805604), found the same
fourteen with the same differences and a fifteenth, MD1, whose outcome changed
(finding 3). After its correction MD1 has every number equal.

The fourteen read in detail, with the reason for each, are `DETAILED` in that file: M5, T8,
W5, EM8, FL3, Q1, AST1, and MAT2 for the courses; SA5, MD4, RR4, and AE5 for
the method paths; L1 for Lean; FL7 as one more lab. T8, EM8, and FL7 are labs.

```bash
W=~/pbc-f112        # outside the checkout, about 10 GB with Mathlib
A="--commit <audited commit> --run <its CI run on main> --work $W"
uv run python tools/audit/reproduce_lessons.py $A --all        # resumes
uv run python tools/audit/reproduce_lessons.py $A --in-detail  # resumes
uv run python tools/audit/reproduce_lessons.py $A --collect docs/reviews/f112/reproduction.json
uv run python tools/audit/walk_site.py $W/site --commit <audited commit> --out docs/reviews/f112/navigation.json
```

(Under zsh, run these in `bash`: zsh does not split `$A` into words.) CI keeps
the record of the built site for seven days, so the first command must run
within that time.

**The trial of 2026-12-27**, on macOS (arm64), against the site CI built on
Linux (x86-64) for 86d70c40 (run 51925328129): M15, FL7, and L1, and FL7 once
more in detail.

| Class | Lessons |
|---|---|
| Identical, byte for byte | 0 |
| Every number equal at the precision shown, other bytes | 3 |
| A number that differs | 0 |
| Failed | 0 |

No page can be identical byte for byte. Each names the site's stylesheet, whose
file name differs between the two systems; that name is the only difference in
the HTML of the three. All ten figures have other bytes. Six of them have the
same pixels. Of the other four, three differ by at most 2 of 255 steps, in at
most 394 pixels, and one (`fig-wake-keyframes` of FL7) by up to 77 steps in 6
of 1.7 million pixels. Those six lie at the end of one short streamline in
the recirculation behind the cylinder: the line is drawn a fraction of a pixel
shorter or longer, and no number of the page depends on it.

## Findings

A finding that needs a correction gets an Issue of its own. Findings 3 and
4 had [#809](https://github.com/taspinar/physics-by-construction/issues/809);
pull request #811 corrected both before the audited commit. They are described
as they were found.

1. **The DOI of the GW150914 data ends in a certificate error** (M16).
   `doi.org/10.7935/82H3-HH23` sends the reader to `www.gw-openscience.org`,
   whose certificate does not cover that name. The fault is at the provider.
   The source address on the card, `gwosc.org/events/GW150914/`, works.
   Proposed: nothing on the page; look again before the release.
2. **AI8 and R5 have no lesson**, by decisions 42 and 45. No Issue is needed.
3. **Corrected. MD1, exercise 1: the published table contradicted its text.** The solution
   says that with eight probes "the grid fails". The table on the published site
   says that the grid recovers the law (held-out error 0.00419, "yes"); on macOS
   it fails (0.773, "no"), as the text says. The cause: the grid of eight probes
   measures at the times 0, 1.5, and 3 s only. Two angular frequencies that
   differ by 2 pi / 1.5 s give the same cosine at all three, so two fits have the
   same chi-square, and rounding decides which one `least_squares`
   (`src/pbc/discovery/baselines.py`) keeps. The physics of the text, an alias
   that the chi-square cannot tell from the truth, is right. Issue #809 lets the
   solution show both frequencies with their equal chi-square, so that text and
   table agree on every machine.
4. **Corrected. T2 and T5 did not say that another machine draws another
   sample.** Each now has one sentence that does, as T0 has.
