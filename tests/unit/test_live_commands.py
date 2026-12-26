"""The live-run command of every agent lesson is complete (Issue #707).

The last section of an agent lesson shows ``python -m <LIVE>``. Each live
module's ``main`` reads its options with ``argparse``; a required option
missing from ``LIVE`` would make the command stop with a usage error, as
MD8's did. The test runs each ``main`` with the arguments of ``LIVE`` up to
the parse and stops it there, so no model is called and no key is read.
"""

import argparse
import importlib
import re
import shutil
from pathlib import Path

import pytest

from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.authoring.reproduce import declaration
from pbc.products.physics_lab.agent_campaign import Prices
from pbc.products.testbench import evaluate, record
from pbc.products.testbench.candidate import ScriptedClient
from pbc.products.testbench.tasks import DEVELOPMENT, SEALED

PAGES = sorted((REPOSITORY_ROOT / "site" / "lessons").glob("*/*/index.qmd"))
AGENT_LESSONS = [
    (page, experiment)
    for page in PAGES
    for experiment, kind, _ in [declaration(page)]
    if kind == "replay"
]
# A lesson whose provider runs are one closed recording names no live run
# (Issue #763): its last section points to the guide of a recording instead.
CLOSED = [
    (page, experiment)
    for page, experiment in AGENT_LESSONS
    if hasattr(importlib.import_module(experiment), "CLOSED_RECORDING")
]


class _Parsed(Exception):
    """Raised in place of the live run once the options are parsed."""


def test_there_are_agent_lessons():
    assert len(AGENT_LESSONS) >= 20


@pytest.mark.parametrize(
    ("page", "experiment"),
    [lesson for lesson in AGENT_LESSONS if lesson not in CLOSED],
    ids=lambda v: getattr(v, "name", v),
)
def test_the_live_command_parses(page, experiment, monkeypatch: pytest.MonkeyPatch):
    live = str(importlib.import_module(experiment).LIVE)
    module, *arguments = live.split()
    assert re.fullmatch(r"pbc(\.\w+)+", module), live
    original = argparse.ArgumentParser.parse_args

    def parse_and_stop(self, args=None, namespace=None):
        original(self, args, namespace)
        raise _Parsed

    monkeypatch.setattr(argparse.ArgumentParser, "parse_args", parse_and_stop)
    with pytest.raises(_Parsed):
        importlib.import_module(module).main(arguments)


def test_only_the_testbench_has_a_closed_recording_and_its_guide_records():
    """The one lesson without a live command is the testbench: its module
    names no ``LIVE``, and the guide its last section links holds the
    commands of a live recording, their key's extra, and the refusal to
    record the committed traces again."""
    assert [page.parent.name for page, _ in CLOSED] == ["28-scientific-agent-testbench"]
    ((_, experiment),) = CLOSED
    module = importlib.import_module(experiment)
    assert not hasattr(module, "LIVE")
    recording = module.CLOSED_RECORDING
    guide = (REPOSITORY_ROOT / recording.guide).read_text(encoding="utf-8")
    command = "python -m pbc.products.testbench record"
    assert f"--extra {recording.provider} {command}" in guide
    assert "`record` and `freeze` refuse to run again" in " ".join(guide.split())


TESTBENCH = REPOSITORY_ROOT / "products" / "testbench"
OWN_FILE = "own evaluation file, with its own trace prefix and"


def test_the_guide_and_the_box_say_that_an_own_recording_needs_its_own_file():
    """Issue #789: the commands of the closed recording refuse to run again, so
    the guide and the live-run box of the page both name what a reader's own
    recording needs, and the guide names it for every record and freeze."""
    ((_, experiment),) = CLOSED
    recording = importlib.import_module(experiment).CLOSED_RECORDING
    guide = " ".join((REPOSITORY_ROOT / recording.guide).read_text("utf-8").split())
    assert f"needs its {OWN_FILE} its own metering file" in guide
    assert "both files to every `record` and `freeze` command" in guide
    for option in (
        "--evaluation products/testbench/examples/evaluation-own.toml",
        "--metering products/testbench/fixtures/own-metering.json",
    ):
        assert option in guide
    box = (REPOSITORY_ROOT / "src/pbc/authoring/reproduce.py").read_text("utf-8")
    shown = "".join(re.findall(r'"([^"\n]*)"', box))
    assert f"needs its {OWN_FILE} metering file" in shown
    workflow = " ".join((TESTBENCH / "WORKFLOW.md").read_text("utf-8").split())
    assert '"A recording of your own"' in workflow


class _NoProvider:
    """A client that calls no provider: the scripted policy of each run."""

    model = "scripted policy (a test, not a provider)"
    secrets = ()
    last_usage = None

    def __init__(self, unit: str):
        self.unit, self.runs = unit, 0

    def complete(self, system, conversation, tools):
        if len(conversation) == 1:
            self.runs += 1
            self.policy = ScriptedClient(self.unit, self.runs)
        self.last_usage = {"input_tokens": 1000, "output_tokens": 200}
        return self.policy.complete(system, conversation, tools)


@pytest.fixture
def testbench(tmp_path: Path) -> Path:
    """The evaluation files and every committed trace, copied out of the
    repository, so that nothing is recorded into it."""
    shutil.copytree(TESTBENCH / "examples", tmp_path / "examples")
    shutil.copytree(TESTBENCH / "fixtures", tmp_path / "fixtures")
    return tmp_path


def _record(config, split: str, directory: Path, digest: str | None = None):
    unit = "spring-repeated"
    return record.record_live(
        _NoProvider(unit),
        config,
        split=split,
        units=(unit,),
        prices=Prices(4.0, 20.0),
        spend_ledger=directory / "spend.json",
        metering=config.metering,
        frozen_digest=digest,
    )


def test_the_guides_route_to_an_own_recording_is_not_refused(testbench: Path):
    """The steps of the guide beside the closed recording's own traces and
    freeze: the published file is refused, and the copy with another prefix and
    metering file records, freezes, and records its sealed run."""
    examples = testbench / "examples"
    published = examples / "evaluation-live.toml"
    closed = evaluate.load_config(published)
    with pytest.raises(record.RecordingRefused, match="a freeze is recorded"):
        _record(closed, DEVELOPMENT, testbench)
    with pytest.raises(record.RecordingRefused, match="already recorded"):
        record.freeze(closed, metering=closed.metering)

    text = published.read_text("utf-8")
    for old, new in (
        ('prefix = "live"', 'prefix = "own"'),
        ('../fixtures/live-metering.json"', '../fixtures/own-metering.json"'),
    ):
        assert text.count(old) == 1
        text = text.replace(old, new)
    (examples / "evaluation-own.toml").write_text(text, "utf-8")
    own = evaluate.load_config(examples / "evaluation-own.toml")

    done = _record(own, DEVELOPMENT, testbench)
    assert [d["repeat"] for d in done] == [1, 2, 3]
    frozen = record.freeze(own, metering=own.metering)
    assert {d["fixture"] for d in done} <= set(frozen["development"])
    assert all(name.startswith("own-") for name in frozen["development"])
    (sealed,) = _record(own, SEALED, testbench, frozen["candidate"])
    assert sealed["frozen_digest"] == frozen["candidate"]
    assert all(d["fixture"].startswith("own-") for d in (*done, sealed))
