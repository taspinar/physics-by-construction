# Assessment rubric

How a learner's work with the System Discovery Lab (a candidate, a
selection strategy, or a feature added to the lab) is assessed. Each
criterion is judged from what the export and the tests show, never from
what its author or an agent says about it. A criterion is met, partly met,
or not met; the evidence column says what to open. The scientific
acceptance criteria of `README.md` are the floor: work that breaks one of
them is not assessed further.

| Criterion | Met | Partly met | Not met | Evidence |
|---|---|---|---|---|
| **A bounded question.** The system's boundary, its port, and its candidates are stated before any reading | The run, the port, the nodes, and the candidates are named before the session; each candidate is a member of the family's form | Stated, but a candidate outside the family's form | The structure chosen after the readings were seen | `run.json`; the starter's `RUN` and `candidate.py` |
| **Identifiable parameters.** Each candidate is fitted only in what its port fixes | Every parameter is identified at the port, each with a box; the element values the port does not fix are named as not identified | A parameter that the port does not fix fitted anyway, with its standard error reported | Element values reported as measured where the port cannot fix them | `candidate.py`; the report's parameter table |
| **The split held.** No withheld experiment was available to the candidate | The trace shows every call admitted, no withheld setting probed, and the frozen candidates written before the evaluator's bench | A refused call in the trace, with no withheld setting probed | A withheld setting measured during development | `development.json`, `evidence.json`; the starter's split and freeze tests |
| **The rule's outcome, as it is.** The answer is the registered rule's | The outcome is one of the four, with its evidence: the thresholds, the structural measure for "not distinguishable", the extrapolation for "inconclusive"; "outside the family" is reported as a result | The outcome reported without its evidence | A forced choice where the rule did not decide, or a threshold changed after a look | `report.md`, the looks in `development.json` |
| **The withheld evaluation.** The frozen answer is scored on what it never had | Every withheld setting has its score and its limit; a failed setting is reported with the frozen candidate | Scores reported without their limits | A failed setting left out | `withheld.json`, `fig-withheld.svg` |
| **Counts as computed.** A comparison or a control is shown as it came out | Every count of a registered computation is shown as computed, a failed control and an unsupported hypothesis included, with what the counts are (acceptance criteria of the scenarios, not error rates) | Counts shown with a selective summary | A negative result selected away | the results files and their manifests |
| **Scope of the conclusion.** What the result supports and no more | The conclusion names the family, the port, and the data; a simulated result is called simulated, a replay of published data is not called blind, and no cause of a misfit is introduced that no rule decided | The scope is stated once but lost in the summary | A claim about circuits in general, about a real system from a simulation, or about a cause | the report and the text that presents it |
| **Reproducible.** Another person gets the same export | The same example and seed give the same outcome from a fresh clone, without a model account or a bench; a difference on another processor is reported, not hidden | Reproducible with a step not written down | Results that cannot be produced again | `WORKFLOW.md`; two runs compared |

A candidate and a strategy built from the starter are assessed by its ten
tests, which must pass unchanged, and by the rows "Identifiable
parameters" (whether each parameter is one the port fixes, which the tests
cannot tell), "The split held", and "Scope of the conclusion".
