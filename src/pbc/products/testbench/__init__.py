"""The Scientific Agent Testbench, the product of the capstone AE7 (F151,
``docs/products.md``): an evaluation instrument for agents on a small
public task set, with baselines, uncertainty, failures, a sealed final
evaluation, and regression detection between versions of a candidate.

``tasks`` (the task set T1 to T8: an adapter per existing family, and the
sealed instances), ``candidate`` (the candidate's configuration and
identity, and the scripted placeholder), ``evaluate`` (the evaluator: the
replay, the scores, the failure classes, the ledgers of ``pbc.evidence``,
the freeze and the final run, and the export), ``earlier`` (the lessons'
earlier recorded runs, read in place), ``regression`` (the comparison of two
versions), ``report`` (the Markdown and the static HTML report with its
figures), ``record`` (the placeholders, and the live recording of the owner
or the supervisor), and ``__main__`` (the command line).

What is evaluated is the full agent configuration, not the model alone; no
report shows a score combined over tasks.
"""
