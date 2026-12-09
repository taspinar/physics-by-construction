# `pbc.products`

The reference code of the Part B capstone products: the Autonomous Physics Lab
(`physics_lab`), the System Discovery Lab (`discovery_lab`), the Scientific
Agent Testbench (`testbench`), and the Scientific Research Workspace
(`research_workspace`), and the starter checks. The products, their learner
material under `products/`, and their decisions are specified in [the products
document](../products.md) and [the discovery
protocol](../discovery-protocol.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.products`: The reference products of the Part B capstones (ADR 022 decision 5; `docs/products.md`): learner-run local applications built on `src/pbc`.
- `pbc.products.discovery_lab`: The System Discovery Lab, the product of the capstone MD10 (F148, `docs/products.md`): a local application that characterises an unknown system from a bounded family and validates the identified model on withheld experiments.
- `pbc.products.discovery_lab.__main__`: The command line of the System Discovery Lab.
- `pbc.products.discovery_lab.agent`: The agent route, as the replay of a scripted placeholder only (registration 7; choices 7 a and D).
- `pbc.products.discovery_lab.blind`: The live blind run of the System Discovery Lab (Issue #644).
- `pbc.products.discovery_lab.blind_rlc`: The second live blind run of the System Discovery Lab (Issue #699): series RLC boxes only.
- `pbc.products.discovery_lab.calibrate`: The calibration of the thresholds (registration 4.2).
- `pbc.products.discovery_lab.compare`: The comparison of strategies (registration 11): S1, S2, and S3 with the same opening and budget, paired by the noise seeds 1 to 40, on four scenarios; the one registered hypothesis and its sign test; the rest descriptive.
- `pbc.products.discovery_lab.controls`: The controls (registration 10) and the underdetermined case U1 (registration 9), each over its noise seeds, with the counts the registration fixes.
- `pbc.products.discovery_lab.evaluate`: Observables and predictions (registration 1 and 8).
- `pbc.products.discovery_lab.family`: The bounded family (registration 2): each member at its port, fitted in its identifiable parameters, in the coordinates of registration 2 (the logarithm of each positive parameter; ln I_s itself; R_L + 1 ohm and R_d + 1 ohm in logarithm), within its box.
- `pbc.products.discovery_lab.followup`: The follow-up of F148 (Issue #647): multi-start least squares against the registered fit, under its own registration (`products/discovery-lab/registration-647.md`, digest `FOLLOWUP_647_DIGEST`).
- `pbc.products.discovery_lab.followup_runs`: The orchestration of the follow-up's registered computations (Issue #647, the follow-up's registration F.10).
- `pbc.products.discovery_lab.identify`: The fits (registration 2 and 3) and the minimum misfit between two members.
- `pbc.products.discovery_lab.manifest`: The manifests of the registered results of parts 2a and 2b (F148).
- `pbc.products.discovery_lab.recorded`: The recorded track (part 2a): registration 12 and its addendum, the published records R1 to R3 replayed through the product.
- `pbc.products.discovery_lab.registration`: The registration of F148 as data: every registered constant, setting, scenario, control, and comparison, in one place (the plan's "One source of truth"; the text is `products/discovery-lab/registration.md`, a byte copy of the plan's registration, frozen on `main` with the digest `DIGEST`).
- `pbc.products.discovery_lab.report`: The export of one discovery session (F145's criterion 3 for this product).
- `pbc.products.discovery_lab.rule`: The registered rules, implemented once (the plan's "One source of truth").
- `pbc.products.discovery_lab.select`: Selection (registration 7): every simulated session starts with the same opening of 4 settings, then N - 4 settings by its strategy.
- `pbc.products.discovery_lab.session`: One discovery session: develop, freeze, evaluate (registrations 5 to 8).
- `pbc.products.discovery_lab.space`: The split and the development tools (criterion 2; the plan's "The split").
- `pbc.products.discovery_lab.transfer`: The transfer exercise (part 2b): registration 13, the method carried to a thermal system in simulation.
- `pbc.products.discovery_lab.view`: The static view of one session (decision 2 a): one HTML file, no server, no JavaScript, written from `run.json` alone.
- `pbc.products.physics_lab`: The Autonomous Physics Lab, the product of the capstone SA9: the simulator vertical slice of F138 (`docs/products.md`).
- `pbc.products.physics_lab.__main__`: The command line of the Autonomous Physics Lab slice.
- `pbc.products.physics_lab.agent`: The bounded agent route of the frequency-response protocol (ADR 004 harness).
- `pbc.products.physics_lab.agent_campaign`: The bounded agent route of a campaign (F145; ADR 004 harness, ADR 022 decision 8).
- `pbc.products.physics_lab.baseline`: The scripted baseline: the frequency-response protocol without a model.
- `pbc.products.physics_lab.bench`: The lab's guarded instrument for a campaign (F145): the envelope of the execution mode with both waveforms of the contract, the declared circuit, and the interlock of the learner's confirmation of that circuit.
- `pbc.products.physics_lab.campaign`: The campaigns of the Autonomous Physics Lab (F145): a plan over the three protocols, executed step by step through the guarded instrument, with a checkpoint after every measurement and a resume that accepts only a valid checkpoint.
- `pbc.products.physics_lab.campaign_interface`: The campaign section of the local interface (F145).
- `pbc.products.physics_lab.campaign_report`: The report of a campaign and its figures (F145), drawn from the evaluator's numbers, which come from the exported raw samples.
- `pbc.products.physics_lab.estimates`: Estimates with standard errors, the comparison of repetitions, and the consistency check of two protocols (F145).
- `pbc.products.physics_lab.interface`: The thin local interface of the product (unresolved question 21, settled in F138; `docs/products.md`).
- `pbc.products.physics_lab.lab`: A campaign of the Autonomous Physics Lab, end to end (F145): the instrument of the execution mode, the route, the checkpoints, the export, and the evaluator's checks recomputed from the exported raw samples.
- `pbc.products.physics_lab.led_reference`: Version 2 of the LED pair's amplitude response (Issue #633): a verified instrument zero, two linear references, a pre-check, and an analysis that keeps the fit's precision, its systematics, and the model's validity apart.
- `pbc.products.physics_lab.nonlinear`: The amplitude-dependent response of a bounded nonlinear example (F145): two LEDs of one colour in anti-parallel behind a series resistor (`pbc.electromagnetism.led_pair`), channel `response` across the pair.
- `pbc.products.physics_lab.protocol`: The frequency-response protocol of the Autonomous Physics Lab slice.
- `pbc.products.physics_lab.quality`: The measurement-quality gate of the Autonomous Physics Lab (F145): every capture of every protocol passes it before a number is read from it.
- `pbc.products.physics_lab.report`: The report of a run and its figure, the frequency response.
- `pbc.products.physics_lab.resonance`: The frequency-response protocol with intervals (F145).
- `pbc.products.physics_lab.ringdown`: The ring-down fit of the transient-response protocol (F145): the resonance frequency and the quality factor of a series RLC circuit from the capacitor voltage after a step, each with its standard error.
- `pbc.products.physics_lab.speaker`: The impedance of a small loudspeaker around its mechanical resonance (Issue #691): a mechanical resonance read electrically, through a known series resistor, with the registration of `.agents/plans/691-speaker-impedance.md` fixed in the constants below.
- `pbc.products.physics_lab.transient`: The transient-response protocol of the Autonomous Physics Lab (F145).
- `pbc.products.physics_lab.workflow`: One run of the slice, end to end: the instrument of the chosen execution mode behind its envelope, the chosen route, the evaluator's check recomputed from the exported raw samples, the evidence ledger, and the export.
- `pbc.products.research_workspace`: The Scientific Research Workspace (F155, Issue #619): a local research application with a reproduction track and an original-investigation track.
- `pbc.products.research_workspace.__main__`: `python -m pbc.products.research_workspace <command>`.
- `pbc.products.research_workspace.agent`: The agent reviewer of the workspace (ADR 004 harness), its placeholder policy, its recording, and its replay.
- `pbc.products.research_workspace.coil`: The original track's analysis: the coil-loss follow-up of `ad3-rlc-pilot` (F155 part 2), as the frozen registration states it (`products/research-workspace/examples/coil-loss/registration.md`).
- `pbc.products.research_workspace.controls`: The positive controls of the coil-loss registration (F155 part 2): simulated sessions under each explanation, and constructed values at every threshold of the rules.
- `pbc.products.research_workspace.discrepancy`: Typed discrepancies between a published and a regenerated value.
- `pbc.products.research_workspace.firas`: The reproduction track's analysis: the spectrum fit of Fixsen et al. (1996) regenerated from the LAMBDA file, its branches, and its positive control.
- `pbc.products.research_workspace.followup`: The follow-up's inputs: the owner's bench session of the coil-loss registration, read, checked, admitted, and evaluated (F155 part 2).
- `pbc.products.research_workspace.graph`: The run graph of the reproduction track over `pbc.evidence.resumable`, and the guided branch comparison.
- `pbc.products.research_workspace.log`: The follow-up log of the workspace: findings, the evidence that answers them, revisions of the wording, and the human's decisions, in one chain.
- `pbc.products.research_workspace.original`: The original track as a project: the coil-loss follow-up of `ad3-rlc-pilot` (F155 part 2), run end to end without a bench session and without a model account.
- `pbc.products.research_workspace.original_view`: The static view of an original-track project (F155 part 2): one HTML file written from the project state, in the style of the reproduction's view.
- `pbc.products.research_workspace.project`: The project: a directory that lives across sessions, with append-only chains (the question archive, the follow-up log, the evidence ledger), the run graph's states, and the exports.
- `pbc.products.research_workspace.questions`: The assessment and selection of a data question before any run, and the archive of every question with its decision.
- `pbc.products.research_workspace.registration`: A registered plan: the question, the explanations and the outcomes each predicts, the outcome rule, the withheld part, the success criteria, the stopping conditions, and its freeze.
- `pbc.products.research_workspace.report`: The report export: every claim with its run or source link and its evidence status, every number resolved to a record's field, and a first line that says what a report is.
- `pbc.products.research_workspace.reproduction`: The rows of the reproduction: the registered criteria applied to the fits of the run graph, each a typed `Discrepancy` with its check.
- `pbc.products.research_workspace.review`: The scripted reviewer: a fixed list of checks, each recomputed from the project's records, never read from a report.
- `pbc.products.research_workspace.sources`: Source evidence: a published value, the register key of its source, the words a person checked, and the place in the paper.
- `pbc.products.research_workspace.view`: The static workspace view: one HTML file written from the project state.
- `pbc.products.starters`: The starter checks of ADR 022 decision 5 (`docs/products.md`, "The starter and its pin").
- `pbc.products.testbench`: The Scientific Agent Testbench, the product of the capstone AE7 (F151, `docs/products.md`): an evaluation instrument for agents on a small public task set, with baselines, uncertainty, failures, a sealed final evaluation, and regression detection between versions of a candidate.
- `pbc.products.testbench.__main__`: The command line of the Scientific Agent Testbench (F151).
- `pbc.products.testbench.candidate`: The candidate: an agent configuration, its identity, and the scripted placeholder that writes the part 1 traces (F151; the plan's "The candidate interface", the owner's decision Q1).
- `pbc.products.testbench.earlier`: The lessons' earlier recorded runs, read in place (the owner's decision Q6).
- `pbc.products.testbench.evaluate`: The evaluator of the testbench and the export of an evaluation (F151; the plan's "The evaluator and the records", "The sealed final evaluation", and "The report and the export").
- `pbc.products.testbench.record`: Writing traces: the scripted placeholders, and the live recording of the owner or the supervisor (F151; the plan's "The live evaluation").
- `pbc.products.testbench.regression`: Regression detection between two versions of a candidate (F151, criterion 3; the plan's "Regression detection").
- `pbc.products.testbench.report`: The report of an evaluation: `report.md` and `report.html` with the figures, written from `run.json` alone (F151; the plan's "The report and the export", "Skills").
- `pbc.products.testbench.tasks`: The task set of the testbench (F151; `.agents/plans/667-testbench.md`, "The task set").
<!-- end generated: modules -->
