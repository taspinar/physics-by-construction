"""The System Discovery Lab, the product of the capstone MD10 (F148,
``docs/products.md``): a local application that characterises an unknown
system from a bounded family and validates the identified model on
withheld experiments.

``registration`` (the registered constants and scenarios as data, the
text frozen by its digest), ``rule`` (the only implementation of the
registered rules), ``family`` (the members in their identifiable
parametrisations), ``identify`` (the fits), ``space`` (the split, the
development bench, the candidate's one tool), ``select`` (S1, S2, S3),
``evaluate`` (observables and predictions), ``session`` (develop, freeze,
evaluate), ``calibrate``, ``controls``, ``compare`` (the registered
procedures and their results files), ``agent`` (the scripted placeholder's
replay), ``report`` and ``view`` (the export and its static view),
``followup`` (the reports of the follow-up of Issue #647, whose
multi-start fit MS5 is ``identify.fit(method="MS5")``; the registered fit
SS stays the default), and ``__main__`` (the command line). The networks are
``pbc.electromagnetism.networks``; the benches are ``pbc.instruments``.
"""
