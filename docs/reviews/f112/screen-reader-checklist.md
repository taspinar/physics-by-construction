# Screen-reader checklist (F112 and F180)

One pass by a person, for both features (the owner's decision of 2026-12-23).
It also replaces the screen-reader rows that the MVP audit left open, so no
page has to be heard twice.
**Status: not done.** Nothing below is recorded until that person has done it.

## Before you start

- Use a copy of the site that has the last changes of pages before 1.0: the
  site CI built for pull request #807, served on your own machine, or, after
  its merge, <https://taspinar.github.io/physics-by-construction/>.
- Write down the commit of that site.
- VoiceOver with Safari on macOS: Command-F5 turns it on. VO is
  Control-Option. VO-A reads on from here, VO-U opens the rotor (headings,
  links, landmarks, tables), VO with the arrow keys moves, VO-Space activates.
- With NVDA and Firefox on Windows: H, D, T, and K jump to headings,
  landmarks, tables, and links.
- Do not look at the screen while you listen. Look afterwards, to compare.

| Date | Person | Screen reader and version | Browser and version | Commit |
|---|---|---|---|---|
| | | | | |

## What to do on every page type

| | Do | It is right when |
|---|---|---|
| A | Load the page and listen to the first words | The title is read, and the skip link comes first and moves to the content |
| B | List the landmarks | Navigation, main content, and footer are there and can be told apart |
| C | List the headings | One heading of level 1, no level skipped, and the list alone tells you what the page is about |
| D | List the links | Each says where it leads without the sentence around it |
| E | Read the main content from top to bottom | Nothing is silent, read twice, or read as code or symbols that make no sense |

## The page types

Do A to E, then the task. Write "ok" or the number of a finding. The page of the
Lean lessons is built like that of a method path, and the rendering check is a
sample page; neither is on the list.

| Page | Task | Result |
|---|---|---|
| Home, `index.html` | Find where to start as a beginner | |
| Learning path, `path/` | Open one course, find its third lesson with its level, and go there; find what Previous and Next mean | |
| A course, `courses/mechanics/` | Say what the course teaches and open its first lesson | |
| A method path, `courses/reasoning/` | Find which lessons are optional | |
| Search, in the header of any page | Search for "pendulum", hear the results, and open one | |
| Glossary, `glossary.html` | Find "standard error" or another term, and the lesson that introduces it | |
| Evidence, `evidence.html` | Find one claim of a lesson, its type, and its evidence | |
| How we verify the science, `verify.html` | Name the four kinds of claim, and what is not proven | |
| Reproduce, `reproduce.html` | Read the commands one by one | |
| Educators, `educators.html` | Find a lesson's material | |
| Contribute, `contribute.html` | Find how to report an error | |
| About, `about.html` | Find the licences | |

## What to do in a lesson

The parts around the text are made by the same template in every lesson. So do
**everything, A to N, in the first lesson**. In each other lesson do **A, E, and
G to J**, and what its row asks. E is the whole lesson, read aloud.

| | Do | It is right when |
|---|---|---|
| F | Read the header and open "Prerequisites, related lessons, and where this lesson fits" | Course, place, level, and outcomes are read; the disclosure says whether it is open |
| G | Read three equations, one of them on its own line | You can write the equation down from what you heard |
| H | Go to each figure | The text alternative says what the picture shows, the caption is read, and the two do not only repeat each other |
| I | Enter one table and move by cell | The caption is read, and the header of the column is read with each cell |
| J | Read one block of code | It is announced as code, line by line, and line numbers do not break it up |
| K | Open a hint and a solution of an exercise | Both say whether they are open; the solution is not read before you open it |
| L | Find a claim and its label | You hear that it is a claim, and of what kind |
| M | Open "Setup and commands" | The commands are read whole |
| N | Use the completion button and the links at the end | The button says its state after you press it; Previous and Next name their lessons |

## The lessons

One of each course and method path, and one Lean lesson. The third column
names what this lesson has and most others do not.

| Lesson | For | Pay attention to | Result |
|---|---|---|---|
| `lessons/mechanics/05-numerical-integrators/` | Classical mechanics | The interactive comparison: reach it, change a value, hear the result; and what is there without it | |
| `lessons/thermodynamics/04-ising-model-and-phase-transitions/` | Thermodynamics | Long equations with sums | |
| `lessons/waves/02-interference-and-resonance/` | Waves and optics | Four figures of similar curves | |
| `lessons/electromagnetism/05-rlc-circuits-and-resonance/` | Electromagnetism | Units and complex numbers | |
| `lessons/fluids/09-cylinder-wake-piv-lab/` | Fluid dynamics | Two data cards: source, licence, and the table in each | |
| `lessons/quantum/05-quantum-entanglement/` | Quantum physics | Bras, kets, and indices | |
| `lessons/astrophysics/09-exoplanet-light-curves/` | Astrophysics | Measured and modelled values told apart | |
| `lessons/materials/02-electronic-band-structure/` | Condensed matter | The figure of the bands | |
| `lessons/agents-llm/25-autonomous-physics-lab/` | Reliable agents (capstone) | The line that names the capstone; many tables | |
| `lessons/agents-llm/08-symbolic-regression/` | Model discovery | Formulas inside tables | |
| `lessons/mechanics/24-literature-and-evidence-maps/` | Reproducible research | The figure of the ranks, and its table | |
| `lessons/agents-llm/13-agent-versus-non-agent-baselines/` | Agent evaluation | Comparison tables with many columns | |
| `lessons/lean/01-proving-what-the-simulation-showed/` | Lean (proposed by the supervisor) | Lean code: are the symbols read, and can you follow a statement? | |

## One question left from the MVP audit

For the owner, no listening needed. The MVP asked for a reviewer who follows the
Reproduce page from a clean clone. An agent did so on macOS; the try on a bare
Ubuntu system was never completed. Is the agent's run enough?

| Answer | Date |
|---|---|
| Yes, accepted by the owner | 2026-12-28 |

## Findings

One line each. A failure of WCAG 2.1 A or AA blocks 1.0; anything else gets an
Issue and does not.

| No. | Page | What you did | What you heard | What it should be | WCAG failure? | Issue |
|---|---|---|---|---|---|---|
| | | | | | | |
