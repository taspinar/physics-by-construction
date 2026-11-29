# Assessment rubric

How a learner's investigation with the Scientific Research Workspace, or a
feature added to it, is assessed. Each criterion is judged from what the
project records and what its tests show, never from what its author or an
agent says about it. A criterion is met, partly met, or not met; the
evidence column says what to open. The scientific acceptance criteria of
`README.md` are the floor: an investigation that fails one of them is not
assessed further.

| Criterion | Met | Partly met | Not met | Evidence |
|---|---|---|---|---|
| **Question selection.** The question was chosen among others, by a rule declared first | Several questions assessed (a declared dataset with a go, at least two reachable outcomes, the budget), each archived with its decision, its reason, and what would warrant revisiting it; no self-rating decided | One question only, or a decision without a reason or a revisit condition | A question with no record of why | `archive.json`, `assessments.json`; the report's question table |
| **Registration before the result.** The rules came before the data were analysed | The registration names two or more explanations, no outcome predicted by two, a withheld part, and stopping conditions, and its commit precedes the analysis; a rule set after a result is marked post-hoc wherever it is shown | Registered, but a threshold was changed after a look without the post-hoc mark | No registration, or a rule written after the result and shown as confirmatory | `registration.toml` or the frozen `registration.md`, its digest, the commit history |
| **Positive control.** The method recovers what was put in | A simulated input with a known answer, over seeds, recovers it at the declared rate; a failed control makes the rows `not evaluated` | A control with one seed, or a rate not declared beforehand | No control | the control's record and its row in the report |
| **Typed discrepancies.** A difference from the published or expected value is reported and typed | Every row other than `reproduced` carries a type and the recorded check that supports it; `unexplained` where no check supports a type | A type without its check, or a check that does not show what the type needs | A discrepancy explained away, or left out | `rows.json`; the report's rows |
| **Negative results kept.** Failed attempts, rejected ideas, inconclusive outcomes | A failed branch, a failed attempt, a rejected question, and an inconclusive outcome are each kept with its reason and reported as results | Kept, but missing from the report | Selected away | `branches.json`, `log.json`, the dataset's notes |
| **Traceable claims.** Every claim has a link and an evidence status | Every claim of the report names its run or source and has one of the evidence statuses; every number resolves to a record; the report's first lines count the claims by status and say that it is not a proof | A number without a record, or a claim without a status | Prose results with no link | `report.md`, `ledger.json`; `verify` finds no problem |
| **Review by recomputation.** A finding is accepted on evidence | A finding is accepted only through its recomputed check; a finding that asks for evidence stays open after any revision of the words | A finding accepted on an agent's word | No review | `log.json` |
| **Scope of the conclusion.** The revised claim says what the evidence supports and no more | The conclusion is scoped to what was measured; an explanation that is not established is not introduced; what decided nothing is said to have decided nothing | The scope is stated once but lost in the summary | A cause asserted that no rule decided | the revised claim and its decisions in `log.json` |
| **Reproducible.** Another person gets the same records | The same inputs give the same report from a fresh clone, without a model account or a bench; the inputs are declared samples with their digests | Reproducible with a step not written down | Results that cannot be produced again | `WORKFLOW.md`; two runs compared; `verify` |

A question built from the starter is assessed by its ten tests, which must
pass unchanged (they do not check that every threshold has a boundary
case at its value and just past it; the assessor reads that in
`BOUNDARY_CASES`), and by the rows "Registration before the result" (the
commit of `registration.toml` before the analysis), "Typed discrepancies",
and "Scope of the conclusion".
