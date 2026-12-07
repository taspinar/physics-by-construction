"""The starter's own tests. Physics by Construction runs them against its
current tree and, once the starter is pinned, at its pin (ADR 022 decision
5); run them in your copy with ``uv run pytest``. They read only what
``SPECIFICATION.md`` asks of any candidate and any strategy, so they hold
for yours as well as for the example: the split, the freeze before the
evaluation, and the rule's outcomes are the lab's own."""

import json
import math
from pathlib import Path

import numpy as np
import pytest
from my_lab import candidate as mine
from my_lab import strategy

from pbc.products.discovery_lab import calibrate, rule, session, space
from pbc.products.discovery_lab.identify import fit
from pbc.products.discovery_lab.registration import Private, controls, u1

CALIBRATION = calibrate.FILE  # calibration.json
OUTCOMES = (rule.DECIDED, rule.NOT_DISTINGUISHABLE, rule.INCONCLUSIVE, rule.OUTSIDE)
SEEDS = (1, 2, 3)


def calibration_file() -> Path:
    """The registered calibration of the thresholds: in ``data/`` next to the
    starter in your copy, or the committed results in the repository."""
    here = Path(__file__).resolve()
    for directory in here.parents:
        for path in (
            directory / "data" / CALIBRATION,
            directory / "products/discovery-lab/results/registered" / CALIBRATION,
        ):
            if path.is_file():
                return path
    raise FileNotFoundError(f"no data/{CALIBRATION} next to the starter")


@pytest.fixture(scope="module")
def run():
    runs = {r.key: r for r in (u1(), *controls())}
    return runs[strategy.RUN]


@pytest.fixture(scope="module")
def thresholds(run):
    path = calibration_file()
    data = json.loads(path.read_text(encoding="utf-8"))
    return calibrate.thresholds(run.scenario, data), calibrate.digest(path)


def session_of(run, thresholds, seed, on_freeze=None):
    def policy(measured):
        return strategy.choose(run.scenario, measured)

    found, digest = thresholds
    return session.run_session(
        run.scenario,
        Private(run.truth, seed),
        "S1",
        found,
        digest,
        policy=policy,
        on_freeze=on_freeze,
    )


def test_the_candidate_is_in_the_familys_form(run):
    """A member at the run's port, each parameter in a box, the fitted and
    the natural coordinates each other's inverse, finite predictions over
    the whole allowed grid, and the element values it does not identify
    named."""
    found = mine.candidate()
    assert run.scenario.port in found.ports
    assert found.k >= 1
    for p in found.parameters:
        assert 0 < p.low < p.high
        for x in (p.low, math.sqrt(p.low * p.high), p.high):
            assert math.isclose(p.from_fitted(p.to_fitted(x)), x, rel_tol=1e-12)
    low, high = found.box
    middle = (low + high) / 2
    predicted = found.predict(
        middle, run.scenario.structural, run.scenario.nodes, run.scenario.port
    )
    assert predicted.shape == (len(run.scenario.structural), 2)
    assert np.isfinite(predicted).all()
    assert isinstance(found.not_identified, tuple)


@pytest.mark.parametrize("seed", SEEDS)
def test_the_strategy_asks_only_development_settings(run, thresholds, seed):
    """Every setting the strategy names is admitted by the split: nothing is
    refused, no withheld setting is probed, and the budget holds."""
    result = session_of(run, thresholds, seed)
    assert result.refused_calls == 0
    assert all(never for _, never in result.never_probed)
    assert result.readings <= run.scenario.budget
    split = space.Split(run.scenario)
    assert all(split.admits(r.setting) for r in result.readings_list)


def test_a_withheld_setting_is_refused_before_the_instrument(run):
    """The development bench refuses a withheld setting before any
    instrument is excited, whatever strategy asks for it."""
    bench = space.DevelopmentBench(
        session.instruments(run.scenario, Private(run.truth, 1), 1),
        space.Split(run.scenario),
    )
    for withheld in run.scenario.withheld:
        with pytest.raises(space.Refused):
            bench.measure(withheld)
    assert bench.captures == []
    assert len(bench.refused) == len(run.scenario.withheld)


def test_the_answer_is_frozen_before_the_evaluator_exists(run, thresholds, monkeypatch):
    """When the frozen candidates enter the ledger, only the development
    bench has been built; the evaluator's bench comes after."""
    built = []
    original = session.instruments

    def counting(*args, **kwargs):
        built.append(args[2])
        return original(*args, **kwargs)

    monkeypatch.setattr(session, "instruments", counting)
    at_freeze = []
    result = session_of(
        run, thresholds, 1, on_freeze=lambda ledger: at_freeze.append(len(built))
    )
    assert at_freeze == [1]
    assert len(built) == 2
    assert result.frozen
    assert result.withheld


@pytest.mark.parametrize("seed", SEEDS)
def test_the_rule_ends_with_one_of_its_outcomes(run, thresholds, seed):
    """The session ends with an outcome of the lab's rule, never a choice of
    the strategy's, and its frozen candidates are scored."""
    result = session_of(run, thresholds, seed)
    assert result.outcome in OUTCOMES
    if result.outcome == rule.DECIDED:
        assert result.decided in run.scenario.candidates
    for frozen in result.frozen:
        assert frozen.scores


def test_the_candidate_is_accepted_on_its_box(run, thresholds):
    """Fitted to the readings the strategy took, the candidate passes the
    lab's acceptance test (registration 3) on a box its structure
    describes."""
    result = session_of(run, thresholds, 1)
    scenario = run.scenario
    found = fit(mine.candidate(), result.readings_list, scenario.nodes, scenario.port)
    assert found.converged
    assert rule.accept(found, result.readings_list, scenario.looks).accepted
