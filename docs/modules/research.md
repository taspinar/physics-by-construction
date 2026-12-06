# `pbc.research`

Research with bounded assistance, path 4 of Part B: the records of the lessons
RR1 to RR7. The path is specified in [ADR
022](../decisions/022-part-b-method-paths-with-capstone-products.md) and its
capstone product in `pbc.products.research_workspace`.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.research`: Research with bounded assistance: the records of path 4 of Part B (F152).
- `pbc.research.corpus`: A small local literature: quoted passages checked against their pages, one annotator's reading of each, and the claims they are compared with.
- `pbc.research.followup`: Review findings, the experiments that answer them, and the claim they revise (lesson RR6).
- `pbc.research.ideas`: Candidate research questions, assessed before any run, and their archive.
- `pbc.research.literature`: Claims against a local literature: labels, a retrieval baseline, the log of proposals, and what an empty search may say.
- `pbc.research.memory`: A research memory: what an investigation leaves for the next one, and the check of a reuse (lesson RR7).
- `pbc.research.plan`: A research plan, declared before execution and run by the scripted route.
- `pbc.research.report`: A report whose every number and citation can be checked, and the bundle of records it rests on (lesson RR7).
<!-- end generated: modules -->
