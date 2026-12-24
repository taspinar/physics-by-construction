"""Recording and replaying: the replay recomputes and compares."""

import json
from dataclasses import replace

import pytest

from pbc.agents import (
    Allowlist,
    ModelMessage,
    Parameter,
    ReplayMismatch,
    Tool,
    ToolCall,
    load_recording,
    replay,
    run,
    save_recording,
)

SYSTEM, TASK = "system", "task"
RERECORD = "the-re-record-command"


def make_allowlist(factor=2.0):
    return Allowlist(
        (
            Tool(
                "scale",
                "multiplies",
                (Parameter("x", "a number", 0, 10),),
                lambda x: {"y": factor * x},
            ),
        )
    )


class Scripted:
    model = "scripted-model"
    secrets = ()

    def __init__(self):
        self.messages = [
            ModelMessage("try", (ToolCall("c1", "scale", {"x": 3}),)),
            ModelMessage("too big", (ToolCall("c2", "scale", {"x": 99}),)),
            ModelMessage("done"),
        ]

    def complete(self, *args):
        return self.messages.pop(0)


@pytest.fixture
def recording(tmp_path):
    transcript = run(Scripted(), make_allowlist(), SYSTEM, TASK, 5)
    path = tmp_path / "replay.json"
    save_recording(path, transcript, "2026-10-08")
    return load_recording(path)


def check(recording, allowlist, **changes):
    options = {
        "system": SYSTEM,
        "task": TASK,
        "tolerance": 1e-6,
        "max_steps": 5,
        "rerecord": RERECORD,
    }
    return replay(recording, allowlist, **(options | changes))


def test_recording_round_trips(recording):
    assert recording.model == "scripted-model"
    assert recording.recorded == "2026-10-08"
    assert [s.message.text for s in recording.steps] == ["try", "too big", "done"]
    assert recording.steps[0].results[0].content == {"y": 6.0}
    assert not recording.steps[1].results[0].ok


def test_replay_of_unchanged_code_passes_and_returns_recomputed_results(recording):
    transcript = check(recording, make_allowlist())
    assert transcript.finished
    assert transcript.model == "scripted-model"
    assert transcript.steps[0].results[0].content == {"y": 6.0}


def test_replay_recomputes_instead_of_trusting_the_fixture(recording):
    """A fixture whose recorded value is wrong does not reach the page."""
    forged = replace(
        recording,
        steps=(
            replace(
                recording.steps[0],
                results=(replace(recording.steps[0].results[0], content={"y": 7.0}),),
            ),
            *recording.steps[1:],
        ),
    )
    with pytest.raises(ReplayMismatch, match="step 1"):
        check(forged, make_allowlist())


def test_a_changed_result_beyond_tolerance_fails_and_says_how_to_rerecord(recording):
    with pytest.raises(ReplayMismatch) as info:
        check(recording, make_allowlist(factor=2.001))
    message = str(info.value)
    assert "step 1" in message
    assert "scale" in message
    assert "y was 6.0" in message
    assert RERECORD in message
    assert "record the run again" in message


def test_a_change_within_tolerance_passes(recording):
    check(recording, make_allowlist(factor=2.0 + 1e-9))


def test_a_call_that_is_accepted_now_fails(recording):
    wider = Allowlist(
        (Tool("scale", "m", (Parameter("x", "x", 0, 100),), lambda x: {"y": 2 * x}),)
    )
    with pytest.raises(ReplayMismatch, match="rejected when recorded"):
        check(recording, wider)


def test_a_call_that_is_rejected_now_fails(recording):
    narrower = Allowlist(
        (Tool("scale", "m", (Parameter("x", "x", 0, 2),), lambda x: {"y": 2 * x}),)
    )
    with pytest.raises(ReplayMismatch, match="accepted when recorded"):
        check(recording, narrower)


def test_a_changed_task_fails(recording):
    with pytest.raises(ReplayMismatch, match=RERECORD):
        check(recording, make_allowlist(), task="another task")


def test_a_run_longer_than_the_step_limit_fails(recording):
    with pytest.raises(ReplayMismatch, match="steps"):
        check(recording, make_allowlist(), max_steps=2)


def test_a_fixture_with_an_unknown_key_is_refused(tmp_path, recording):
    path = tmp_path / "replay.json"
    save_recording(path, run(Scripted(), make_allowlist(), SYSTEM, TASK, 5), "d")
    data = json.loads(path.read_text())
    data["api_key"] = "x"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="unknown keys"):
        load_recording(path)


# The origin of a fixture's messages, from the registry of origins (Issue #707,
# the owner's decision of 2026-12-09: three categories).
@pytest.mark.parametrize(
    ("model", "placeholder", "form", "name"),
    [
        (
            "claude-opus-5-5 in a Claude Code session",
            False,
            "session",
            "claude-opus-5-5",
        ),
        (
            "claude-sonnet-5-5 (run by Claude Code in a session,"
            " not through a provider API)",
            False,
            "session",
            "claude-sonnet-5-5",
        ),
        ("gpt-4o-mini", False, "provider", "gpt-4o-mini"),
        ("placeholder: scripted policy, not a model", True, "placeholder", None),
    ],
)
def test_the_model_field_names_its_form(model, placeholder, form, name):
    from pbc.agents.replay import Recording
    from pbc.fixture_origins import model_of

    found, kind = model_of(Recording(model, "2026-12-09", "s", "t", (), placeholder))
    assert kind == form
    if name is not None:
        assert found == name


def test_a_model_field_without_an_origin_fails():
    from pbc.agents.replay import Recording
    from pbc.fixture_origins import model_of

    with pytest.raises(ValueError, match="names no origin"):
        model_of(Recording("a model of some kind", "2026-12-09", "s", "t", ()))


def _lesson_fixtures():
    from pbc.authoring.repository import REPOSITORY_ROOT

    return sorted((REPOSITORY_ROOT / "site" / "lessons").glob("*/*/replay*.json"))


def test_every_lesson_fixture_has_an_entry_that_describes_it():
    """No fixture of a lesson falls back to a default: each has an entry
    whose content is the fixture's and whose category its model field allows;
    every entry names a fixture that exists."""
    from pbc.agents.replay import load_recording
    from pbc.authoring.repository import REPOSITORY_ROOT
    from pbc.fixture_origins import check_entry, entry_for, registry

    paths = _lesson_fixtures()
    assert len(paths) == 55
    for path in paths:
        key = path.relative_to(REPOSITORY_ROOT).as_posix()
        check_entry(entry_for(key), load_recording(path))
    for key, entry in registry().items():
        check_entry(entry, load_recording(REPOSITORY_ROOT / key))


def test_the_owner_s_fixed_cases_stay_authored_examples():
    """RR5's three fixtures and SA5's older one stay authored examples (the
    owner's decision of 2026-12-09)."""
    from pbc.fixture_origins import AUTHORED, entry_for

    lessons = "site/lessons/agents-llm"
    for key in [
        f"{lessons}/01-an-agent-runs-an-experiment/replay.json",
        *(
            f"{lessons}/03-three-reviewers/replay-{n}.json"
            for n in ("evidence", "numerics", "physics")
        ),
    ]:
        assert entry_for(key).category == AUTHORED


def test_a_page_finds_its_fixture_s_origin_by_content():
    from pbc.agents.replay import Recording, load_recording
    from pbc.fixture_origins import SESSION, origin

    path = next(p for p in _lesson_fixtures() if "23-robustness" in str(p))
    found = origin(load_recording(path))
    assert found.category == SESSION
    assert found.model == "claude-opus-5-5"
    assert found.note
    with pytest.raises(KeyError, match="record its origin"):
        origin(Recording("claude-opus-5-5 in a Claude Code session", "x", "s", "t", ()))


@pytest.mark.parametrize(
    ("change", "problem"),
    [
        ({"category": "recorded"}, "is none of"),
        ({"model_generated": "unknown"}, "needs model_generated: yes"),
        ({"responded_to_results": "no"}, "needs responded_to_results"),
        ({"sources": []}, "sources is not a list"),
        ({"note": " "}, "note is not a text"),
    ],
)
def test_a_session_entry_must_rest_on_what_the_record_shows(tmp_path, change, problem):
    """A session needs a model that generated the messages and responded to
    the results (or had none offered); every entry names its sources."""
    from pbc.fixture_origins import registry

    entry = {
        "category": "session",
        "content": "0" * 16,
        "environment": "e",
        "model_generated": "yes",
        "responded_to_results": "yes",
        "results_by_harness": "yes",
        "steering": "s",
        "limits": "l",
        "note": "n",
        "sources": ["a"],
        **change,
    }
    path = tmp_path / "origins.yaml"
    path.write_text(
        json.dumps({"format": 1, "fixtures": {"a/replay.json": entry}}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match=problem):
        registry(path)


def test_an_entry_must_agree_with_its_fixture():
    """A fixture written in a Claude Code session is never a provider run,
    and an entry whose content is not the fixture's fails."""
    import dataclasses

    from pbc.agents.replay import load_recording
    from pbc.authoring.repository import REPOSITORY_ROOT
    from pbc.fixture_origins import PROVIDER, check_entry, entry_for

    path = _lesson_fixtures()[0]
    key = path.relative_to(REPOSITORY_ROOT).as_posix()
    entry = entry_for(key)
    recording = load_recording(path)
    with pytest.raises(ValueError, match="provider API"):
        check_entry(dataclasses.replace(entry, category=PROVIDER), recording)
    with pytest.raises(ValueError, match="content is not the one"):
        check_entry(dataclasses.replace(entry, content="0" * 16), recording)


@pytest.mark.parametrize(
    ("category", "label", "absent"),
    [
        ("authored", "Authored example, not a model run", "Model message"),
        ("session", "Model session, not a provider-API run", "Authored example"),
        ("provider", "Recorded run.", "Claude Code session"),
    ],
)
def test_the_display_labels_a_run_by_its_category(category, label, absent):
    """Each category has its own words, and none borrows another's."""
    from pbc.agents.display import RunDisplay
    from pbc.agents.loop import Transcript
    from pbc.agents.replay import Recording
    from pbc.fixture_origins import Origin

    recording = Recording("claude-opus-5-5", "2026-12-09", "s", "t", ())
    found = Origin(category, "claude-opus-5-5", "2026-12-09", "The note.")
    text = RunDisplay(
        recording, Transcript("m", "s", "t", (), True), found
    )._repr_markdown_()
    assert label in text
    assert "The note." in text
    assert absent not in text
    if category == "session":
        assert "not for the model in general" in text


def _fixture_directories(module) -> set:
    """The lesson directories with replay fixtures that ``module`` holds as a
    module-level path."""
    from pathlib import Path

    from pbc.authoring.repository import REPOSITORY_ROOT

    lessons = REPOSITORY_ROOT / "site/lessons"
    return {
        value
        for value in vars(module).values()
        if isinstance(value, Path)
        and value.is_dir()
        and lessons in value.parents
        and any(value.glob("replay*.json"))
    }


def test_a_replay_module_lists_every_page_whose_fixtures_it_names():
    """The last section of an agent lesson names the origin of what the page
    replays from ``FIXTURE_PAGES``, or from the page's own directory when the
    module has none. A module that holds the directory of another lesson with
    replay fixtures and does not list it would name the origin of a part of
    its replays only (review of Issue 707, finding M2). The test reads the
    module-level paths; a directory built inside a function escapes it."""
    import importlib
    import pkgutil
    from pathlib import Path

    import pbc.mechanics.experiments as experiments

    checked = 0
    for info in pkgutil.iter_modules(experiments.__path__):
        source = (Path(experiments.__path__[0]) / f"{info.name}.py").read_text(
            encoding="utf-8"
        )
        if "\nLIVE = " not in source and "\nCLOSED_RECORDING = " not in source:
            continue
        module = importlib.import_module(f"{experiments.__name__}.{info.name}")
        named = _fixture_directories(module)
        listed = {Path(p) for p in getattr(module, "FIXTURE_PAGES", ())}
        if listed:
            assert named <= listed, (info.name, sorted(map(str, named - listed)))
        else:
            assert len(named) <= 1, (info.name, sorted(map(str, named)))
        checked += 1
    assert checked >= 20


def test_the_review_lesson_names_both_origins_it_replays():
    """RR5 replays its own authored examples and the model sessions of the
    panel of AE6; AE6 replays its sessions and RR5's examples."""
    from pbc.authoring.reproduce import fixture_origins
    from pbc.fixture_origins import AUTHORED, SESSION
    from pbc.mechanics.experiments import (
        failure_analysis_and_reviewer_evaluation as ae6,
    )
    from pbc.mechanics.experiments import scientific_review as rr5

    for module in (rr5, ae6):
        categories, models = fixture_origins(module.FIXTURE_PAGES)
        assert set(categories) == {AUTHORED, SESSION}
        assert models
