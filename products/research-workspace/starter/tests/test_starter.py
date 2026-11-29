"""The starter's own tests. Physics by Construction runs them against its
current tree and, once the starter is pinned, at its pin (ADR 022 decision
5); run them in your copy with ``uv run pytest``. They read only what
``SPECIFICATION.md`` asks of any question, so they hold for yours as well
as for the example."""

import dataclasses
from pathlib import Path

import pytest
from my_workspace import analysis

from pbc.data.reference.cobe_firas import FILE
from pbc.products.research_workspace import registration

DATASET = "cobe-firas-monopole"


def sample() -> Path:
    """The LAMBDA file: in ``data/`` next to the starter in your copy, or
    the committed sample in the repository."""
    here = Path(__file__).resolve()
    for directory in here.parents:
        for path in (
            directory / "data" / FILE,
            directory / "data" / "samples" / DATASET / FILE,
        ):
            if path.is_file():
                return path
    raise FileNotFoundError(f"no data/{FILE} next to the starter")


def test_the_registration_is_accepted_by_the_workspace():
    registered = analysis.load()
    assert registration.discriminates(registered) == []
    assert registration.problems(registered) == []


def test_the_rule_returns_exactly_the_registered_outcomes():
    registered = analysis.load()
    assert set(analysis.OUTCOMES) == set(registered.outcomes)
    predicted = {o for e in registered.explanations for o in e.predicts}
    assert predicted <= set(analysis.OUTCOMES)


@pytest.mark.parametrize("case", analysis.BOUNDARY_CASES, ids=str)
def test_each_boundary_case_gives_the_outcome_the_registration_states(case):
    inputs, expected = case
    assert analysis.rule(*inputs) == expected


def test_the_boundary_cases_reach_every_outcome():
    reached = {expected for _, expected in analysis.BOUNDARY_CASES}
    assert reached == set(analysis.OUTCOMES)


def test_the_analysis_on_the_data_gives_a_registered_outcome():
    result = analysis.evaluate(sample())
    assert result.outcome in analysis.OUTCOMES
    assert result.outcome == analysis.rule(
        result.delta_chi2, result.value, result.sigma
    )
    assert result.sigma > 0


def test_two_explanations_that_predict_one_outcome_are_refused():
    """The rule your registration is held to, shown on a broken copy of it."""
    registered = analysis.load()
    first = registered.explanations[0]
    twin = dataclasses.replace(first, name=first.name + "-TWIN")
    broken = dataclasses.replace(
        registered, explanations=(*registered.explanations, twin)
    )
    with pytest.raises(registration.RegistrationRefused):
        registration.check(broken)
