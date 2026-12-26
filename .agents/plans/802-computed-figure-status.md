# Plan: the figure status `computed` (Issue #802)

Source: Issue #802 and the row RESEARCH-P1-G8 of
`docs/reviews/f160-register/register.csv`. Read at `main` 86d70c40. Written by
the implementing session; no planner ran.

**Level 3**, by the trigger "assertion changed": `tests/unit/test_design.py`
counted five statuses and now counts six. No protected path but the approval
request changes, no claim, and no test is weakened.

Skills: pbc-scientific-visualization
Skills: none (no lesson's teaching changes; the teaching skill is not applicable)

## Visual deliverable

| Deliverable | Kind | Validation | Fallback |
|---|---|---|---|
| The label `computed` at the caption of four figures | interface label | contrast at least 4.5:1 and a visible step from the other five labels (`tests/unit/test_design.py`); the browser's colours (`tests/e2e/test_built_site.py`, on the rendering check page) | the word itself carries the meaning |

## Decisions

- **The rule.** What would move a plotted point: another physical system
  (`simulated`), another measurement (`processed`), or another record alone
  (`computed`). A figure with both kinds of point keeps `simulated`.
- **AE4 stays `simulated`**: its errors are taken against the noise-free law
  of a simulated system. RR1, RR3, RR7, and AE6 become `computed`.
- **Data figures never carry it.** `pbc.data.status` names `computed` beside
  `conceptual` as `NOT_OF_DATA`, so no card allows it and no declared
  provenance combines it.
- **The colour** is a teal, `#00574b` on `#d9f2ec`; no other status is green.

## Steps

1. The vocabulary in every place that holds it, with a test that they agree.
2. The definition in `docs/authoring.md`; `docs/architecture.md` and
   `docs/lesson-template.qmd` name the status.
3. The four pages; the record of every decision; the register.
4. The four pages rendered on the base and here, and compared.
5. Images at 1280 and 375 px outside the repository, for the owner.
