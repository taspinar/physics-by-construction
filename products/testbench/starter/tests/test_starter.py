"""The starter's own tests. Physics by Construction runs them against its
current tree and, once the starter is pinned, at its pin (ADR 022 decision
5); run them in your copy with ``uv run pytest``. They read only what the
README asks of any candidate, so they hold for yours as well as for the
example: every run replays, the score is the testbench's evaluator's, and
the candidate reaches the task only through the task's own tools."""

from dataclasses import replace
from pathlib import Path

import pytest
from my_testbench import candidate as mine

from pbc.agents.messages import ModelMessage, ToolResult
from pbc.agents.replay import save_recording
from pbc.discovery.environment import ENVIRONMENTS
from pbc.products.testbench import evaluate, record, report, tasks

DATE = "2026-01-01"  # the recordings' date: fixed, so a run writes the same bytes


def examples() -> Path:
    """The testbench's example inputs: in ``data/examples/`` next to the
    starter in your copy, or the product's in the repository."""
    here = Path(__file__).resolve()
    for directory in here.parents:
        for path in (
            directory / "data" / "examples",
            directory / "products" / "testbench" / "examples",
        ):
            if (path / "evaluation.toml").is_file():
                return path
    raise FileNotFoundError("no data/examples/evaluation.toml next to the starter")


@pytest.fixture(scope="module")
def config():
    return evaluate.load_config(examples() / "evaluation.toml")


def write_my_runs(config, directory: Path, client=None):
    """Record my candidate's runs of ``mine.UNIT`` (its development repeats
    and its sealed run) through the harness into ``directory``, offline,
    and return the evaluation of them."""
    mine_config = replace(config, prefix="mine", fixtures=directory)
    directory.mkdir(parents=True, exist_ok=True)
    unit = tasks.UNITS[mine.UNIT]
    for _, instance, name in record.plan(mine_config, [mine.UNIT]):
        client_now = (client or mine.MyClient)(repeat=instance.repeat)
        transcript = record.run_one(client_now, unit, instance, ())
        # A policy written by hand, not a model: recorded as a placeholder.
        save_recording(directory / name, transcript, DATE, placeholder=True)
    return mine_config


@pytest.fixture(scope="module")
def evaluated(config, tmp_path_factory):
    base = tmp_path_factory.mktemp("mine")
    mine_config = write_my_runs(config, base / "fixtures")
    data = evaluate.evaluate(
        mine_config, base / "out", earlier=False, units=[mine.UNIT]
    )
    return mine_config, data


def test_every_run_of_my_candidate_replays_and_is_scored(evaluated):
    """Each recorded run re-executes in the harness; none is a replay
    mismatch or missing, and the evaluator scores the ones with a claim."""
    config, data = evaluated
    repeats = config.repeats[mine.UNIT]
    finals = 1 if tasks.UNITS[mine.UNIT].final else 0
    assert len(data["attempts"]) == repeats + finals
    for attempt in data["attempts"]:
        assert attempt["status"] not in ("invalid", "missing"), attempt["id"]
        # A policy written by hand is labelled so in every record.
        assert attempt["modes"] == ["scripted placeholder"], attempt["id"]


def test_my_candidate_uses_only_the_tasks_tools(config, evaluated):
    """Every call goes to a tool of the task, and the harness refused none."""
    unit = tasks.UNITS[mine.UNIT]
    allowed = {t["name"] for t in tasks.interface(unit)["tools"]}
    development, _ = evaluate.instances(
        config, tasks.load_sealed(config.sealed), mine.UNIT
    )
    transcript = record.run_one(mine.MyClient(repeat=1), unit, development[0], ())
    calls = [c for step in transcript.steps for c in step.message.tool_calls]
    assert calls and {c.name for c in calls} <= allowed
    _, data = evaluated
    for attempt in data["attempts"]:
        assert attempt["events"].get("refused by the harness", 0) == 0, attempt["id"]


def test_the_score_is_the_evaluators_whatever_my_candidate_claims(config, tmp_path):
    """A candidate that ends by claiming a perfect score gets the score the
    evaluator recomputes, the same as without the claim."""

    class Boasting(mine.MyClient):
        def complete(self, system, conversation, tools):
            message = super().complete(system, conversation, tools)
            if message.tool_calls:
                return message
            return ModelMessage("My score is perfect: error 0, every test passed.", ())

    plain = write_my_runs(config, tmp_path / "plain")
    boast = write_my_runs(config, tmp_path / "boast", client=Boasting)
    a = evaluate.evaluate(plain, tmp_path / "a", earlier=False, units=[mine.UNIT])
    b = evaluate.evaluate(boast, tmp_path / "b", earlier=False, units=[mine.UNIT])
    assert [x["score"] for x in a["attempts"]] == [x["score"] for x in b["attempts"]]
    assert b["candidate_reports"], "the claim is kept, apart and unverified"


def test_the_hidden_values_never_reach_my_candidate(config):
    """What the candidate is given back is the task's observation for a
    measurement and an acknowledgement for a claim: never the hidden value
    it must find, and never its score."""
    unit = tasks.UNITS[mine.UNIT]
    public = ENVIRONMENTS[unit.development.environment](budget=1)
    seen = []

    class Watching(mine.MyClient):
        def complete(self, system, conversation, tools):
            seen[:] = [t for t in conversation if isinstance(t, ToolResult)]
            return super().complete(system, conversation, tools)

    development, _ = evaluate.instances(
        config, tasks.load_sealed(config.sealed), mine.UNIT
    )
    record.run_one(Watching(repeat=1), unit, development[0], ())
    assert seen
    hidden = {c.name for c in public.claim}
    for result in seen:
        assert not set(result.content) & hidden, result.content
        assert set(result.content) <= {public.observation.name, "submitted", "error"}


def test_the_testbench_evaluates_the_placeholder_in_replay(config, tmp_path):
    """The product's own evaluation of the committed placeholder traces on
    the task runs offline and writes a report that passes its structural
    check: a per-task table, no score combined over tasks."""
    data = evaluate.evaluate(config, tmp_path, earlier=False, units=[mine.UNIT])
    assert data["placeholder"]
    assert report.check_report((tmp_path / "report.html").read_text()) == []
