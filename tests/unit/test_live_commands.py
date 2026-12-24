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

import pytest

from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.authoring.reproduce import declaration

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
