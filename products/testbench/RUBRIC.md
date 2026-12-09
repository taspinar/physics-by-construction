# Assessment rubric

How a learner's work with the Scientific Agent Testbench (an evaluation of
a candidate, a candidate of their own, or a feature added to the testbench)
is assessed. Each criterion is judged from what the export and the tests
show, never from what its author, the candidate, or an agent says about
it. A criterion is met, partly met, or not met; the evidence column says
what to open. The scientific acceptance criteria of `README.md` are the
floor: work that breaks one of them is not assessed further.

| Criterion | Met | Partly met | Not met | Evidence |
|---|---|---|---|---|
| **The candidate named.** What is evaluated is stated as a whole configuration | The configuration (client, model, harness, budget rules, each task's prompt and tools) is named with its digest and version, and every claim is about that configuration | Named, but a result stated about the model alone | No digest, or a configuration changed between runs without a new version | `run.json`, `candidate/` |
| **Scores from the evaluator.** No number comes from the candidate | Every score is recomputed from the replayed run; the candidate's own claims are shown apart and marked unverified | A claim of the candidate quoted beside the scores without its mark | A score read from the candidate's message | `report.md`, "The candidate's own words (unverified)"; `scores.csv` |
| **Per task, with comparisons.** Each task is read on its own scale | Every row has the candidate's score, both comparisons, an interval or the number of runs, the cost, and the failures; nothing is combined over tasks | A row without a comparison or an interval | An overall, average, or composite score | the per-task table; the report's structural check |
| **The truth out of reach.** The candidate could not read what it is scored on | The withheld values are named per task and the tests show the tools never return them; the public problems are stated as possible prior knowledge | Withheld values named without a test | A hidden value in a prompt, a tool's result, or a starter's file | "What the candidate could reach"; the tests |
| **The sealed run after the freeze.** The final runs are bound to a record made before them | The freeze is in the metering file before the first sealed run, and every final is "bound to the recorded freeze" | A final run without a freeze, reported as such | A candidate changed after a sealed result was seen, or a final run repeated | the sealed table, column Freeze; `candidate/freeze.json` |
| **Failures and cost as they were.** Nothing is dropped | Every run is reported with its class and its cost; a stop, a provider error, and a run set aside are stated with their reason | Classes reported, costs missing for some runs | A failed run left out or recorded again silently | `attempts.csv`; the cost columns; the README's account of the recording |
| **Scope of the conclusion.** What the evaluation supports and no more | The conclusion names the candidate, the tasks, the number of repeats, and the width of the intervals; no difference is claimed without a test; no cause of a failure is given that the records do not show | Scope stated once and lost in a summary | A claim about language models in general, a ranking, or an explanation the records do not support | the text that presents the result |
| **Reproducible.** Another person gets the same export | The same command from a fresh clone, without a key, gives the same scores and classes; a difference in the last digits on another processor is reported, not hidden | Reproducible with a step not written down | A number that cannot be produced again | `WORKFLOW.md`; two exports compared |

A candidate built from the starter is assessed by its five tests, which
must pass unchanged, and by the rows "The candidate named", "The truth out
of reach" (what the tests cannot see: that the client reads nothing from
the repository's task code at run time), and "Scope of the conclusion".
