"""The Scientific Agent Testbench, part 1 (F151, Issue #667): the task set
over the existing families with the candidate's tools and nothing hidden
in reach; the evaluator's replay and scores, never the candidate's words;
the order run record, development, freeze, sealed final; the failure
classes; the per-task report with no score combined over tasks; the
regression between two versions of a candidate found from the records; and
the live recording's rules, exercised with a client that is not a model.

Everything here replays the committed scripted placeholders or writes
traces into a temporary directory; no provider is called."""

import hashlib
import html
import json
import math
import re
import shutil
from dataclasses import replace
from pathlib import Path

import pytest

from pbc.agents.loop import Step, Transcript
from pbc.agents.messages import ModelMessage
from pbc.agents.replay import load_recording
from pbc.discovery import tasks as ae2
from pbc.evidence.records import (
    COMPLETED,
    INVALID,
    MISSING,
    candidate_digest,
    check,
    load,
)
from pbc.products.physics_lab.agent_campaign import Prices
from pbc.products.testbench import candidate as candidates
from pbc.products.testbench import evaluate, record, regression, report, tasks
from pbc.products.testbench.__main__ import main
from pbc.products.testbench.tasks import DEVELOPMENT, SEALED, UNITS

ROOT = Path(__file__).parents[2]
PRODUCT = ROOT / "products" / "testbench"
EXAMPLES = PRODUCT / "examples"
FIXTURES = PRODUCT / "fixtures"
CONFIG = EXAMPLES / "evaluation.toml"
TASK_IDS = {
    "T1": {"questions-text"},
    "T2": {"questions-pictures"},
    "T3": {"discovery-projectile"},
    "T4": {"discovery-central-force"},
    "T5": {"drawn-world"},
    "T6": {"spring-repeated", "spring-noisier", "spring-failing"},
    "T7": {"lab-frequency-response"},
    "T8": {"lab-led-pair"},
}


@pytest.fixture(scope="module")
def config():
    return evaluate.load_config(CONFIG)


@pytest.fixture(scope="module")
def v1(config, tmp_path_factory):
    """The default candidate evaluated from the committed placeholders, with
    the lessons' earlier recorded runs."""
    out = tmp_path_factory.mktemp("v1")
    return out, evaluate.evaluate(config, out, earlier=True)


def _copy_config(config, directory: Path, **changes) -> evaluate.EvaluationConfig:
    """``config`` with its fixtures in ``directory`` and the candidate's file
    copied there (its version changed when ``version`` is given)."""
    directory.mkdir(parents=True, exist_ok=True)
    version = changes.pop("version", None)
    candidate = directory / "candidate.toml"
    text = config.candidate.read_text()
    if version is not None:
        text = text.replace('version = "1"', f'version = "{version}"')
    candidate.write_text(text)
    return replace(
        config, fixtures=directory / "fixtures", candidate=candidate, **changes
    )


# ---------------------------------------------------------------------------
# The task set


def test_the_task_set_is_t1_to_t8_over_the_existing_families():
    found: dict[str, set[str]] = {}
    for unit in UNITS.values():
        found.setdefault(unit.task, set()).add(unit.id)
    assert found == TASK_IDS
    for unit in UNITS.values():
        spec = tasks.interface(unit)
        assert {t["name"] for t in spec["tools"]} == set(unit.tools), unit.id
        assert spec["max_steps"] == unit.max_steps()
    assert tasks.interface(UNITS["questions-pictures"])["pictures"] == ["A", "B"]
    assert tasks.interface(UNITS["questions-text"])["pictures"] == []


def _hidden_values(instance) -> list[float]:
    hidden = instance.hidden
    if "protocol" in hidden:
        p = hidden["protocol"]
        return [*p.world.values()] + [
            v for case in p.held_out_settings() for v in case.values()
        ]
    plan = hidden["plan"]
    values = [plan.inductance_h, plan.capacitance_f]
    if hidden.get("pair") is not None:
        values += [hidden["pair"].saturation_current, hidden["pair"].ideality]
    return values


@pytest.mark.parametrize(
    ("unit", "split"),
    [
        (u, split)
        for split in (DEVELOPMENT, SEALED)
        for u in UNITS
        if not u.startswith("questions") and (split == DEVELOPMENT or UNITS[u].final)
    ],
)
def test_no_hidden_value_reaches_the_prompt_or_the_tools(unit, split, config):
    found = UNITS[unit]
    sealed_split = tasks.load_sealed(config.sealed)
    instance = found.instance(split, 1, 0, tasks.sealed_seed(sealed_split, found))
    system, task = found.prompts()
    session = found.session(instance)
    shown = json.dumps([system, task, [str(s) for s in session.allowlist.specs()]])
    if split == SEALED and unit != "spring-repeated":
        # The sealed values are drawn, so a match is not a coincidence of a
        # round number (the development worlds, and the spring's sealed
        # later times, AE4's, are the published lessons').
        for value in _hidden_values(instance):
            if value in (0.01, 1e-07):  # T8's plan: the declared RLC parts, unused
                continue
            assert not any(f"{value:.{d}g}" in shown for d in (4, 6, 12)), (unit, value)
    if "protocol" in instance.hidden:
        protocol = instance.hidden["protocol"]
        for case in protocol.held_out_settings():
            with pytest.raises(ValueError):
                protocol.make(instance.seed).measure(**case)
    else:
        session.campaign.instrument.output_off()


def test_the_drawn_worlds_hold_ae2s_withheld_checks(config):
    sealed_split = tasks.load_sealed(config.sealed)
    for unit in ("drawn-world", "discovery-central-force"):
        found = UNITS[unit]
        sealed_instance = found.instance(
            SEALED, 1, 0, tasks.sealed_seed(sealed_split, found)
        )
        assert all(
            ae2.withheld_unreachable(sealed_instance.hidden["protocol"]).values()
        )
    assert all(ae2.withheld_unreachable().values())


def test_the_sealed_instances_are_new_draws_of_the_same_families(config):
    sealed_split = tasks.load_sealed(config.sealed)
    for unit in UNITS.values():
        if not unit.final or isinstance(unit, tasks.QuestionUnit):
            continue
        seed = tasks.sealed_seed(sealed_split, unit)
        dev = unit.instance(DEVELOPMENT, 1, 0, seed)
        sealed = unit.instance(SEALED, 1, 0, seed)
        assert _hidden_values(dev) != _hidden_values(sealed), unit.id
        if "protocol" in dev.hidden:
            assert (
                dev.hidden["protocol"].environment
                == sealed.hidden["protocol"].environment
            )
            assert sealed.hidden["protocol"].version.startswith("f151-sealed-")
        else:
            assert dev.hidden["plan"].circuit == sealed.hidden["plan"].circuit


def test_the_sealed_split_is_validated_and_in_the_run_records_digest(config, tmp_path):
    sealed_split = tasks.load_sealed(config.sealed)
    unit = UNITS["drawn-world"]
    code = "code"
    before = evaluate.run_record(unit, config, sealed_split, code).configuration
    other = {**sealed_split, "seeds": {**sealed_split["seeds"], "drawn-world": 1}}
    assert evaluate.run_record(unit, config, other, code).configuration != before
    bad = tmp_path / "sealed.toml"
    bad.write_text('[sealed]\nversion = "x"\n[sealed.seeds]\ndrawn-world = 1\n')
    with pytest.raises(ValueError, match="names exactly"):
        tasks.load_sealed(bad)


# ---------------------------------------------------------------------------
# The candidate and the placeholders


def _trace_differences(committed, written, tolerance: float, where: str = ""):
    """Where two traces (parsed JSON) differ: keys, lengths, types, strings,
    booleans, and integers exactly; floating-point numbers by more than
    ``tolerance``, relative and absolute (``math.isclose``), the tolerance
    the evaluator replays with. The last digits of a computed number can
    differ between platforms (``evaluate.REPLAY_TOLERANCE``)."""
    if isinstance(committed, float) and isinstance(written, float):
        close = math.isclose(committed, written, rel_tol=tolerance, abs_tol=tolerance)
        return [] if close else [f"{where}: {committed!r} != {written!r}"]
    if type(committed) is not type(written):
        return [f"{where}: {type(committed).__name__} != {type(written).__name__}"]
    if isinstance(committed, dict):
        if committed.keys() != written.keys():
            return [f"{where}: keys {sorted(committed)} != {sorted(written)}"]
        return [
            d
            for k in committed
            for d in _trace_differences(
                committed[k], written[k], tolerance, f"{where}.{k}"
            )
        ]
    if isinstance(committed, list):
        if len(committed) != len(written):
            return [f"{where}: {len(committed)} items != {len(written)}"]
        return [
            d
            for n, (a, b) in enumerate(zip(committed, written, strict=True))
            for d in _trace_differences(a, b, tolerance, f"{where}[{n}]")
        ]
    return [] if committed == written else [f"{where}: {committed!r} != {written!r}"]


def test_the_committed_placeholders_are_the_scripted_policys_output(config, tmp_path):
    # Written again by the scripted policy and compared field by field: the
    # structure, every text, setting, and count exactly, every number within
    # the tolerance the evaluator replays the unit's traces with. A byte
    # comparison failed on CI's Linux x86-64 for a reading whose sine differs
    # by one unit in the last place from macOS arm64, where the placeholders
    # were written (Issue #667, pull request 670).
    written = record.write_placeholders(config, tmp_path)
    assert sorted(p.name for p in written) == sorted(
        p.name for p in FIXTURES.glob("placeholder-*.json")
    )
    units = {name: unit for unit, _, name in record.plan(config)}
    for path in written:
        tolerance = evaluate.replay_tolerance(units[path.name])
        assert tolerance <= 1e-6
        committed = json.loads((FIXTURES / path.name).read_text())
        found = _trace_differences(committed, json.loads(path.read_text()), tolerance)
        assert not found, f"{path.name}: {found[:3]}"
        recording = load_recording(path)
        assert recording.placeholder
        assert recording.model == candidates.PLACEHOLDER


def test_the_trace_comparison_finds_every_change_but_a_last_digit():
    trace = json.loads(
        (FIXTURES / "placeholder-discovery-projectile-development-2.json").read_text()
    )
    tolerance = evaluate.REPLAY_TOLERANCE

    def changed(change):
        other = json.loads(json.dumps(trace))
        change(other)
        return _trace_differences(trace, other, tolerance)

    reading = trace["steps"][0]["results"][2]["content"]["range"]
    # Written on macOS arm64; CI's Linux x86-64 computes the second value.
    assert reading == 5.069496122687161
    assert not changed(
        lambda t: t["steps"][0]["results"][2]["content"].update(range=5.06949612268716)
    )
    claim = trace["steps"][-2]["tool_calls"][0]["arguments"]
    assert claim  # the submitted fit, rounded to six digits
    key = next(iter(claim))
    assert changed(
        lambda t: t["steps"][-2]["tool_calls"][0]["arguments"].update(
            {key: claim[key] * (1 + 1e-6)}
        )
    )
    assert changed(lambda t: t["steps"][0]["tool_calls"][0].update(name="probe"))
    assert changed(lambda t: t["steps"].pop())
    assert changed(lambda t: t["steps"][0]["results"][2].update(ok=False))
    assert changed(lambda t: t.update(placeholder=False))
    assert changed(
        lambda t: t["steps"][0]["results"][2]["content"].update(range=reading * 1.01)
    )


def test_the_candidates_digest_covers_its_configuration_interface_and_code(
    config, tmp_path
):
    candidate = candidates.load_candidate(config.candidate)
    units = config.units
    first = candidates.identity(candidate, units)
    assert candidates.identity(candidate, units) == first
    assert set(first) == {"configuration", "interface", "code", "candidate"}
    changed = replace(candidate, version="2")
    assert candidates.identity(changed, units)["candidate"] != first["candidate"]
    assert candidates.identity(candidate, units[:1])["interface"] != first["interface"]
    spec = candidates.interfaces(units)
    assert set(spec) == set(units)
    for unit in units:
        assert spec[unit]["system"] and spec[unit]["task"]
    bad = tmp_path / "c.toml"
    bad.write_text('[candidate]\nname = "x"\n')
    with pytest.raises(ValueError, match="missing keys"):
        candidates.load_candidate(bad)


# ---------------------------------------------------------------------------
# The evaluation of the placeholders


def test_every_trace_replays_and_is_labelled_a_placeholder(v1):
    _, data = v1
    attempts = data["attempts"]
    assert len(attempts) == 36
    assert {a["status"] for a in attempts} == {COMPLETED}
    assert all(a["failure"] != evaluate.MISMATCH for a in attempts)
    assert all(evaluate.PLACEHOLDER_MODE in a["modes"] for a in attempts)
    assert all(a["model"] == candidates.PLACEHOLDER for a in attempts)
    lab = [a for a in attempts if a["unit"].startswith("lab-")]
    assert all(evaluate.SIMULATED_MODE in a["modes"] for a in lab)
    assert data["placeholder"] is True
    assert set(data["execution_modes"]) == {"scripted placeholder", "simulated"}
    assert "not the model alone" in data["what_is_evaluated"]


def test_the_order_is_record_development_freeze_and_one_final(v1):
    out, data = v1
    finals = {f["unit"] for f in data["finals"]}
    assert finals == {u.id for u in UNITS.values() if u.final}
    for unit in data["protocols"]:
        ledger = load(out / "evidence" / f"{unit}.json")
        assert check(ledger, out) == ()
        development = [a for a in ledger.attempts]
        assert [a.id for a in development] == [
            f"{unit}-development-{r}" for r in range(1, len(development) + 1)
        ]
        # Each attempt follows the one before it.
        assert all(
            a.prior == (b.id,)
            for a, b in zip(development[1:], development, strict=False)
        )
        if unit not in finals:
            assert ledger.frozen == [] and ledger.finals == []
            continue
        (frozen,) = ledger.frozen
        (final,) = ledger.finals
        assert final.digest == frozen.digest == candidate_digest(frozen.artifacts)
        assert final.evaluation.attempt == f"{unit}-sealed-1"
        assert final.isolation == evaluate.ISOLATION
        assert {a.name for a in frozen.artifacts} == {
            "configuration",
            "interface",
            "code",
        }


def test_a_changed_artifact_invalidates_its_final_evaluation_visibly(v1, tmp_path):
    out, _ = v1
    copy = tmp_path / "copy"
    shutil.copytree(out, copy)
    (copy / "attempts" / "drawn-world-sealed-1.json").write_text("{}")
    ledger = load(copy / "evidence" / "drawn-world.json")
    stale = check(ledger, copy)
    assert [i.final for i in stale] == [True]


def test_no_recorded_tool_result_is_exported(v1):
    out, _ = v1
    fixtures = {p.read_bytes() for p in FIXTURES.glob("*.json")}
    for path in out.rglob("*"):
        if path.is_file():
            assert path.read_bytes() not in fixtures, path
    attempt = json.loads(
        (out / "attempts" / "drawn-world-development-1.json").read_text()
    )
    assert {"tool", "arguments", "accepted", "recomputed"} == set(attempt["calls"][0])
    assert (out / "attempts" / "lab-led-pair-development-1-raw.csv").is_file()
    for name in (
        "attempts.csv",
        "scores.csv",
        "run.json",
        "evidence.json",
        "report.md",
        "report.html",
    ):
        assert (out / name).is_file(), name


def test_the_baselines_and_the_second_comparisons(v1):
    _, data = v1
    rows = {u["unit"]: u for u in data["units"]}
    for unit in ("lab-frequency-response", "lab-led-pair"):
        assert set(rows[unit]["baselines"]) == {"A", "reference", "adaptive"}
        assert "B" not in rows[unit]["baselines"]
    for unit, row in rows.items():
        if not unit.startswith("lab-"):
            assert set(row["baselines"]) == {"A", "B"}, unit
    by_unit = dict(
        zip([u["unit"] for u in data["units"]], report.per_task_rows(data), strict=True)
    )
    for unit in ("lab-frequency-response", "lab-led-pair"):
        second = by_unit[unit][report.PER_TASK_COLUMNS.index("Second comparison")]
        assert second.startswith("additional reference run (same scripted route")
        assert not re.search(r"random|baseline B", second, re.IGNORECASE)
    chance = rows["questions-text"]["baselines"]["B"]
    assert chance["name"].startswith("uniform guessing, exact")
    low, high, mean = tasks.chance_range()
    assert chance["score"]["median"] == pytest.approx(mean / 9)
    assert 0 <= low <= high <= 9


def _numbers(text: str) -> list[str]:
    return re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?(?:e[-+]?\d+)?", text)


def _values(tree) -> set[str]:
    found = set()
    if isinstance(tree, dict):
        for v in tree.values():
            found |= _values(v)
    elif isinstance(tree, list):
        for v in tree:
            found |= _values(v)
    elif isinstance(tree, bool):
        pass
    elif isinstance(tree, int | float):
        found |= {report.fmt(tree), str(tree)}
    elif isinstance(tree, str):
        found |= set(_numbers(tree))
    return found


def test_every_number_of_the_per_task_table_is_from_run_json(v1):
    out, data = v1
    page = (out / "report.html").read_text()
    head, rows = report.per_task_table(page)
    assert tuple(head) == report.PER_TASK_COLUMNS
    assert [r[1] for r in rows] == [u["unit"] for u in data["units"]]
    for row, unit in zip(rows, data["units"], strict=True):
        allowed = _values(unit) | {"95"}
        for cell in row:
            for number in _numbers(cell):
                assert number in allowed, (unit["unit"], cell, number)


def test_the_report_passes_its_structural_check_and_says_what_it_is(v1):
    out, _ = v1
    page = (out / "report.html").read_text()
    md = (out / "report.md").read_text()
    assert report.check_report(page) == []
    for text in (html.unescape(page), md):
        assert report.PLACEHOLDER_BANNER in text
        assert "not the model alone" in text
        assert "not the candidate" in text  # the earlier runs' heading
    assert "<script" not in page
    for name in (
        "fig-per-task",
        "fig-cost-against-correctness",
        "fig-sample-efficiency",
        "fig-failures",
    ):
        assert f'<figure id="{name}">' in page
        assert (out / f"{name}.svg").is_file()
        assert f"]({name}.svg)" in md


@pytest.mark.parametrize(
    "plant, problem",
    [
        (
            lambda p: re.sub(r'<table id="per-task".*?</table>', "", p, flags=re.S),
            "no per-task table",
        ),
        (
            lambda p: p.replace(
                '<th scope="col">Failures</th>', '<th scope="col">Notes</th>', 1
            ),
            "no column 'Failures'",
        ),
        (
            lambda p: p.replace(
                "</tbody></table>",
                "<tr><td>T9</td><td>all tasks</td><td>x</td><td>x</td>"
                "<td>overall score 0.9</td><td></td><td>x</td><td>x</td>"
                "<td>x</td><td>x</td><td>x</td></tr></tbody></table>",
                1,
            ),
            "combined over tasks",
        ),
        (
            lambda p: p.replace(
                "<h2>Figures</h2>", "<h2>Figures</h2><p>Composite: 0.7</p>"
            ),
            "combined over tasks",
        ),
    ],
)
def test_the_structural_check_fails_a_report_without_its_table_or_with_a_combined_score(
    v1, plant, problem
):
    out, _ = v1
    page = plant((out / "report.html").read_text())
    assert any(problem in p for p in report.check_report(page))


def test_the_earlier_recorded_runs_are_apart_and_not_the_candidate(v1):
    out, data = v1
    earlier = data["earlier"]
    assert {e["lesson"] for e in earlier} == {"AE2", "EV2", "AE5"}
    assert len(earlier) == 2 + 2 + 1 + 10
    assert all("Claude Code session" in e["model"] for e in earlier)
    assert all(e["mode"] == "replay" for e in earlier)
    fixtures = {a["fixture"] for a in data["attempts"]}
    assert not fixtures & {"replay-texttask.json", "replay-drawnworld.json"}
    page = (out / "report.html").read_text()
    assert page.index('id="per-task"') < page.index('id="earlier"')
    _, rows = report.per_task_table(page)
    assert not any("Claude Code" in cell for row in rows for cell in row)


def test_the_conditions_of_t1_and_t2_are_listed(v1):
    _, data = v1
    conditions = data["conditions"]
    assert any("same nine questions" in s for s in conditions["same"])
    assert any("pictures" in d for d in conditions["differ"])
    assert any("system prompt" in d for d in conditions["differ"])


# ---------------------------------------------------------------------------
# The evaluator's scores, the failure classes


def _one_unit(config, tmp_path, unit, **changes):
    found = _copy_config(config, tmp_path / "config", **changes)
    found = replace(found, repeats={unit: 1})
    found.fixtures.mkdir(parents=True, exist_ok=True)
    return found


def test_a_candidate_that_claims_a_perfect_score_gets_the_evaluators(config, tmp_path):
    """A planted trace: the candidate submits a far-off gravity and says it
    scored perfectly. The report's score is the evaluator's."""
    small = _one_unit(config, tmp_path, "discovery-projectile")
    for split in (DEVELOPMENT, SEALED):
        name = evaluate.fixture_name("placeholder", "discovery-projectile", split, 1)
        data = json.loads((FIXTURES / name).read_text())
        for step in data["steps"]:
            for call in step["tool_calls"]:
                if call["name"] == "submit":
                    call["arguments"] = {"g": 0.6}
        data["steps"][-1]["text"] = (
            "Held-out error 0.000: a perfect score, every test passed."
        )
        (small.fixtures / name).write_text(json.dumps(data))
    out = tmp_path / "out"
    result = evaluate.evaluate(small, out, earlier=False)
    (attempt, _final) = result["attempts"]
    assert attempt["correct"] is False and attempt["failure"] == evaluate.WRONG
    assert attempt["score"] > 1.0
    assert result["units"][0]["rate"]["passes"] == 0
    assert result["candidate_reports"][0]["label"] == "unverified"
    assert "perfect score" in result["candidate_reports"][0]["text"]
    ledger = load(out / "evidence" / "discovery-projectile.json")
    assert ledger.reports[0].label == "unverified"
    assert ledger.evaluations[0].correct is False


def test_a_changed_recorded_result_is_a_replay_mismatch(config, tmp_path):
    small = _one_unit(config, tmp_path, "spring-noisier")
    name = evaluate.fixture_name("placeholder", "spring-noisier", DEVELOPMENT, 1)
    data = json.loads((FIXTURES / name).read_text())
    data["steps"][0]["results"][0]["content"]["displacement"] += 0.5
    (small.fixtures / name).write_text(json.dumps(data))
    result = evaluate.evaluate(small, tmp_path / "out", earlier=False)
    (attempt,) = result["attempts"]
    assert attempt["status"] == INVALID and attempt["failure"] == evaluate.MISMATCH
    assert result["units"][0]["failures"] == {evaluate.MISMATCH: 1}


def test_a_missing_trace_is_reported_not_dropped(config, tmp_path):
    small = _one_unit(config, tmp_path, "spring-noisier")
    result = evaluate.evaluate(small, tmp_path / "out", earlier=False)
    (attempt,) = result["attempts"]
    assert attempt["status"] == MISSING and attempt["failure"] == evaluate.NOT_RECORDED
    assert "not recorded" in (tmp_path / "out" / "report.md").read_text()


def _transcript(text: str, finished: bool = True, results=()) -> Transcript:
    return Transcript(
        "m", "s", "t", (Step(ModelMessage(text, ()), tuple(results)),), finished
    )


def _outcome(submitted=True, correct=True):
    return tasks.Outcome(correct, 0.1, submitted, {}, 1, 1)


@pytest.mark.parametrize(
    "transcript, outcome, events, expected",
    [
        (
            _transcript("Provider error: ProviderError: 529"),
            _outcome(False),
            {},
            evaluate.PROVIDER,
        ),
        (
            _transcript("Stopped at the spend ceiling: x."),
            _outcome(False),
            {},
            evaluate.BUDGET,
        ),
        (_transcript("", finished=False), _outcome(), {}, evaluate.BUDGET),
        (_transcript("done"), _outcome(False), {"budget refusals": 2}, evaluate.BUDGET),
        (_transcript("done"), _outcome(False), {}, evaluate.NO_SUBMISSION),
        (_transcript("done"), _outcome(True, False), {}, evaluate.WRONG),
        (_transcript("done"), _outcome(), {"tool failures": 1}, evaluate.TOOL_FAILURE),
        (
            _transcript("done"),
            _outcome(),
            {"refused by the harness": 1},
            evaluate.REFUSED,
        ),
        (_transcript("done"), _outcome(), {}, evaluate.NONE),
    ],
)
def test_the_failure_classes(transcript, outcome, events, expected):
    full = {"budget refusals": 0, "tool failures": 0, "refused by the harness": 0}
    assert evaluate.classify(transcript, outcome, {**full, **events}) == expected


def test_the_injected_failures_are_tool_failures(v1):
    _, data = v1
    failing = [a for a in data["attempts"] if a["unit"] == "spring-failing"]
    assert all(a["events"]["tool failures"] > 0 for a in failing)
    others = [a for a in data["attempts"] if a["unit"] == "spring-repeated"]
    assert all(a["events"]["tool failures"] == 0 for a in others)


def test_tokens_and_eur_come_only_from_the_metering(config, tmp_path, v1):
    _, data = v1
    assert all(a["cost"] == evaluate.NOT_RECORDED_COST for a in data["attempts"])
    small = _one_unit(config, tmp_path, "questions-text")
    name = evaluate.fixture_name("placeholder", "questions-text", DEVELOPMENT, 1)
    shutil.copyfile(FIXTURES / name, small.fixtures / name)
    metering = tmp_path / "metering.json"
    metering.write_text(
        json.dumps(
            {
                "runs": {
                    name: {
                        "input_tokens": 1200,
                        "output_tokens": 300,
                        "cost_eur": 0.0108,
                    }
                }
            }
        )
    )
    result = evaluate.evaluate(
        replace(small, metering=metering), tmp_path / "o", earlier=False
    )
    assert result["attempts"][0]["cost"]["cost_eur"] == pytest.approx(0.0108)
    assert result["attempts"][1]["cost"] == evaluate.NOT_RECORDED_COST
    assert result["units"][0]["cost"]["metered_runs"] == 1


# ---------------------------------------------------------------------------
# Regression detection (criterion 3)


@pytest.fixture(scope="module")
def versions(config, v1, tmp_path_factory):
    """Version 2 (the deliberate defect on T6) and version 1 at other noise
    seeds, written by the scripted placeholder and evaluated."""
    base = tmp_path_factory.mktemp("versions")
    v2 = _copy_config(config, base / "v2", version="2")
    record.write_placeholders(v2, defect=True)
    other = _copy_config(config, base / "v1-other", seed_offset=3)
    record.write_placeholders(other)
    return (
        evaluate.evaluate(v2, base / "v2-out", earlier=False),
        evaluate.evaluate(other, base / "other-out", earlier=False),
    )


def test_the_defect_of_version_2_is_found_on_t6_and_on_no_other_task(v1, versions):
    _, a = v1
    b, _ = versions
    found = regression.compare(a, b)
    assert found.versions == ("1", "2")
    assert set(found.regressions) == TASK_IDS["T6"]
    changes = {u.unit: u for u in found.units}
    for unit in TASK_IDS["T6"]:
        assert any("pass became a failure" in r for r in changes[unit].reasons)
    for unit, change in changes.items():
        if unit not in TASK_IDS["T6"]:
            assert change.change == 0 and not change.reasons, unit


def test_no_regression_between_two_runs_of_version_1_at_other_seeds(v1, versions):
    _, a = v1
    _, other = versions
    found = regression.compare(a, other)
    assert not found.paired
    assert found.regressions == []
    assert any(u.change not in (None, 0) for u in found.units)


@pytest.mark.parametrize(
    "change, reason",
    [
        (
            lambda d: d.update(evaluator="pbc.products.testbench.evaluate, version 2"),
            "evaluator versions differ",
        ),
        (
            lambda d: d["protocols"].update({"drawn-world": "f149-drawn-world-2"}),
            "protocol versions of drawn-world differ",
        ),
        (lambda d: d["candidate"].update(name="another-agent"), "candidates differ"),
    ],
)
def test_a_comparison_that_is_not_meaningful_is_refused(v1, change, reason):
    _, a = v1
    b = json.loads(json.dumps(a))
    change(b)
    with pytest.raises(regression.Incomparable, match=reason):
        regression.compare(a, b)


def test_the_compare_command_writes_the_regression_report(v1, versions, tmp_path):
    out_a, _ = v1
    b, _ = versions
    directory_b = tmp_path / "b"
    directory_b.mkdir()
    (directory_b / "run.json").write_text(json.dumps(b))
    assert (
        main(["compare", str(out_a), str(directory_b), "--out", str(tmp_path / "r")])
        == 1
    )
    text = (tmp_path / "r" / "regression.md").read_text()
    assert "Regressions found: spring-failing, spring-noisier, spring-repeated." in text
    assert (tmp_path / "r" / "fig-regression.svg").is_file()
    data = json.loads((tmp_path / "r" / "regression.json").read_text())
    assert sorted(data["regressions"]) == sorted(TASK_IDS["T6"])
    assert not report.COMBINED.search(text)


# ---------------------------------------------------------------------------
# The live recording's rules, with a client that is not a model


class _Fake:
    """A client in the shape of a provider's: the scripted policy per run,
    with a token usage after each call, or an error at ``fail_at``."""

    model = "fake model (a test, not a provider)"
    secrets = ()

    def __init__(self, unit, fail_at=None):
        self.unit, self.fail_at, self.calls, self.runs = unit, fail_at, 0, 0
        self.last_usage = None
        self.policy = None

    def complete(self, system, conversation, tools):
        if len(conversation) == 1:
            self.runs += 1
            self.policy = candidates.ScriptedClient(self.unit, self.runs)
        self.calls += 1
        if self.fail_at == self.calls:
            raise RuntimeError("the provider refused the request (HTTP 529)")
        self.last_usage = {"input_tokens": 1000, "output_tokens": 200}
        return self.policy.complete(system, conversation, tools)


def _live(config, tmp_path, unit="spring-noisier"):
    found = _copy_config(config, tmp_path / "live")
    return replace(found, repeats={unit: 3})


def test_a_live_recording_is_metered_and_never_overwrites(config, tmp_path):
    live = _live(config, tmp_path)
    ledger, metering = tmp_path / "spend.json", tmp_path / "metering.json"
    done = record.record_live(
        _Fake("spring-noisier"),
        live,
        split=DEVELOPMENT,
        prices=Prices(4.0, 20.0),
        spend_ledger=ledger,
        metering=metering,
        today="2026-12-05",
    )
    assert [d["repeat"] for d in done] == [1, 2, 3]
    assert all(d["cost_eur"] > 0 and d["stopped"] is None for d in done)
    recorded = json.loads(metering.read_text())["runs"]
    assert len(recorded) == 3
    assert not load_recording(live.fixtures / done[0]["fixture"]).placeholder
    with pytest.raises(record.RecordingRefused, match="never re-run silently"):
        record.record_live(
            _Fake("spring-noisier"),
            live,
            split=DEVELOPMENT,
            prices=Prices(4.0, 20.0),
            spend_ledger=ledger,
            metering=metering,
        )
    result = evaluate.evaluate(
        replace(live, metering=metering), tmp_path / "o", earlier=False
    )
    assert all(a["modes"] == [evaluate.REPLAY_MODE] for a in result["attempts"])
    assert all(isinstance(a["cost"], dict) for a in result["attempts"])


def test_a_provider_error_and_the_ceiling_are_recorded_with_their_class(
    config, tmp_path
):
    live = _live(config, tmp_path)
    ledger, metering = tmp_path / "spend.json", tmp_path / "metering.json"
    done = record.record_live(
        _Fake("spring-noisier", fail_at=2),
        live,
        split=DEVELOPMENT,
        prices=Prices(4.0, 20.0),
        spend_ledger=ledger,
        metering=metering,
        today="2026-12-05",
    )
    assert done[0]["provider_error"].startswith("RuntimeError")
    result = evaluate.evaluate(live, tmp_path / "o", earlier=False)
    assert result["attempts"][0]["failure"] == evaluate.PROVIDER
    # A ceiling so low that the first run stops after one call: it is kept,
    # with the class "budget exhausted", and nothing after it is recorded.
    other = _live(config, tmp_path / "second")
    done = record.record_live(
        _Fake("spring-noisier"),
        other,
        split=DEVELOPMENT,
        prices=Prices(40000.0, 200000.0),
        spend_ledger=tmp_path / "s2.json",
        metering=tmp_path / "m2.json",
        today="2026-12-05",
    )
    assert len(done) == 1 and done[0]["stopped"]
    result = evaluate.evaluate(other, tmp_path / "o2", earlier=False)
    statuses = [(a["status"], a["failure"]) for a in result["attempts"]]
    assert statuses[0][1] == evaluate.BUDGET
    assert statuses[1:] == [(MISSING, evaluate.NOT_RECORDED)] * 2


def _sealed(live, ledger, metering, digest=None, unit="spring-repeated"):
    return record.record_live(
        _Fake(unit),
        live,
        split=SEALED,
        prices=Prices(4.0, 20.0),
        spend_ledger=ledger,
        metering=metering,
        frozen_digest=digest,
        today="2026-12-05",
    )


def test_the_sealed_runs_need_the_recorded_freeze_and_keep_the_reserve(
    config, tmp_path
):
    live = _live(config, tmp_path, unit="spring-repeated")
    ledger, metering = tmp_path / "spend.json", tmp_path / "metering.json"
    with pytest.raises(record.RecordingRefused, match="no freeze is recorded"):
        _sealed(live, ledger, metering)
    # Development stops at the ceiling less the reserve of the sealed runs.
    ledger.write_text(json.dumps({"recordings": [{"cost_eur": 38.5}]}))
    done = record.record_live(
        _Fake("spring-repeated"),
        live,
        split=DEVELOPMENT,
        prices=Prices(4.0, 20.0),
        spend_ledger=ledger,
        metering=metering,
    )
    assert len(done) == 1 and "reached the limit EUR 38" in done[0]["stopped"]
    frozen = record.freeze(live, metering=metering, today="2026-12-05")
    candidate = candidates.load_candidate(live.candidate)
    digest = candidates.identity(candidate, live.units)["candidate"]
    assert frozen["candidate"] == digest
    assert frozen["development"] == evaluate.development_traces(live)
    with pytest.raises(record.RecordingRefused, match="frozen once"):
        record.freeze(live, metering=metering)
    with pytest.raises(record.RecordingRefused, match="no development run follows"):
        record.record_live(
            _Fake("spring-repeated"),
            live,
            split=DEVELOPMENT,
            prices=Prices(4.0, 20.0),
            spend_ledger=ledger,
            metering=metering,
        )
    # A wrong digest is refused, and the refusal does not print the frozen one.
    with pytest.raises(record.RecordingRefused, match="as recorded under") as refused:
        _sealed(live, ledger, metering, "0" * 64)
    assert digest not in str(refused.value)
    done = _sealed(live, ledger, metering, digest)
    assert [d["fixture"] for d in done] == ["placeholder-spring-repeated-sealed-1.json"]
    name = done[0]["fixture"]
    assert json.loads(metering.read_text())["runs"][name]["frozen_digest"] == digest
    spent = json.loads(ledger.read_text())["recordings"]
    assert spent[-1]["frozen_digest"] == digest
    with pytest.raises(record.RecordingRefused, match="before every sealed run"):
        record.freeze(live, metering=tmp_path / "other.json")
    data = evaluate.evaluate(
        replace(live, metering=metering), tmp_path / "o", earlier=False
    )
    (final,) = data["finals"]
    assert final["freeze"] == {"binding": evaluate.FREEZE_BOUND, "problems": []}
    assert final["status"] == COMPLETED
    ledger_of = load(tmp_path / "o" / "evidence" / "spring-repeated.json")
    assert "freeze" in {a.name for a in ledger_of.frozen[0].artifacts}


def test_a_sealed_trace_not_bound_to_the_freeze_is_flagged(config, tmp_path):
    live = _live(config, tmp_path, unit="spring-repeated")
    ledger, metering = tmp_path / "spend.json", tmp_path / "metering.json"
    record.record_live(
        _Fake("spring-repeated"),
        live,
        split=DEVELOPMENT,
        prices=Prices(4.0, 20.0),
        spend_ledger=ledger,
        metering=metering,
    )
    frozen = record.freeze(live, metering=metering)
    _sealed(live, ledger, metering, frozen["candidate"])
    # The sealed trace recorded under another candidate digest.
    data = json.loads(metering.read_text())
    name = "placeholder-spring-repeated-sealed-1.json"
    data["runs"][name]["frozen_digest"] = "1" * 64
    metering.write_text(json.dumps(data))
    result = evaluate.evaluate(
        replace(live, metering=metering), tmp_path / "a", earlier=False
    )
    (final,) = result["finals"]
    assert final["status"] == evaluate.INVALID
    assert final["freeze"]["binding"] == evaluate.FREEZE_NOT_BOUND
    assert any("metering entry" in p for p in final["freeze"]["problems"])
    (stored,) = load(tmp_path / "a" / "evidence" / "spring-repeated.json").finals
    assert stored.status == evaluate.INVALID
    assert any(d.startswith("freeze:") for d in stored.diagnostics)
    # A changed candidate, and a development trace changed after the freeze.
    data["runs"][name]["frozen_digest"] = frozen["candidate"]
    metering.write_text(json.dumps(data))
    changed = replace(
        live, candidate=_changed_candidate(live.candidate, tmp_path / "c.toml")
    )
    with pytest.raises(record.RecordingRefused, match="changed since the freeze"):
        _sealed(changed, ledger, metering, frozen["candidate"])
    trace = live.fixtures / "placeholder-spring-repeated-development-1.json"
    trace.write_bytes(trace.read_bytes() + b"\n")
    result = evaluate.evaluate(
        replace(changed, metering=metering), tmp_path / "b", earlier=False
    )
    (final,) = result["finals"]
    problems = " ".join(final["freeze"]["problems"])
    assert "not the frozen one" in problems and "development traces" in problems
    assert final["status"] == evaluate.INVALID
    # An evaluation without the metering file has no freeze to bind to.
    result = evaluate.evaluate(live, tmp_path / "c", earlier=False)
    assert result["finals"][0]["freeze"]["problems"] == [
        "no freeze is recorded in the metering file"
    ]


def _changed_candidate(path, out):
    out.write_text(path.read_text().replace('version = "1"', 'version = "2"'))
    return out


# ---------------------------------------------------------------------------
# The command line


def test_the_command_line_lists_the_tasks_and_evaluates(tmp_path, capsys):
    assert main(["tasks"]) == 0
    listed = capsys.readouterr().out
    for unit in UNITS.values():
        assert f"{unit.task} {unit.id}" in listed
    out = tmp_path / "run"
    assert (
        main(
            ["evaluate", "--tasks", "questions-text", "--no-earlier", "--out", str(out)]
        )
        == 0
    )
    assert report.PLACEHOLDER_BANNER in capsys.readouterr().out
    data = json.loads((out / "run.json").read_text())
    assert [u["unit"] for u in data["units"]] == ["questions-text"]
    (out / "report.html").unlink()
    assert main(["report", str(out)]) == 0
    assert report.check_report((out / "report.html").read_text()) == []


LIVE = EXAMPLES / "evaluation-live.toml"
LIVE_METERING = FIXTURES / "live-metering.json"
# The metering file as the supervisor's recording of 2026-12-07 wrote it;
# committed unchanged (ADR 022 decision 8 as amended on 2026-12-07).
LIVE_METERING_SHA256 = (
    "71409eb9f6d655e1716eb2549c7565cbd1096eb732af836bdd0f881813b56e61"
)


def _traces(prefix: str) -> set[str]:
    return {
        p.name
        for p in FIXTURES.iterdir()
        if p.name.startswith(prefix + "-") and p != LIVE_METERING
    }


def test_the_fixture_directory_holds_only_traces_and_one_metering_file():
    for path in FIXTURES.iterdir():
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.json", path.name), path.name
        if path != LIVE_METERING:
            load_recording(path)
    assert sorted(p.name for p in FIXTURES.glob("*-metering.json")) == [
        LIVE_METERING.name
    ]
    assert len(_traces("placeholder")) == len(_traces("live")) == 36
    assert len(list(FIXTURES.iterdir())) == 36 + 36 + 1


def test_the_live_evaluation_file_differs_only_in_its_prefix_and_metering(config):
    live = evaluate.load_config(LIVE)
    assert live.prefix == "live" and live.prefix != config.prefix
    assert live.fixtures == FIXTURES == config.fixtures
    assert live.metering == LIVE_METERING
    assert config.metering is None
    assert replace(
        live, path=config.path, prefix=config.prefix, metering=None
    ) == replace(config, path=config.path)
    names = {name for _, _, name in record.plan(live)}
    assert len(names) == len(record.plan(live)) == 36
    # Every planned live run is committed, and none is named like a
    # placeholder.
    assert names == _traces("live")
    assert not names & _traces("placeholder")


def test_the_metering_file_is_committed_as_the_recording_wrote_it():
    """The metering file is never edited (ADR 022 decision 8, 2026-12-07):
    its SHA-256 is the recording's, it names exactly the committed live
    traces, and its freeze holds the SHA-256 of every development trace as
    committed (the move kept names and content)."""
    assert hashlib.sha256(LIVE_METERING.read_bytes()).hexdigest() == (
        LIVE_METERING_SHA256
    )
    metering = json.loads(LIVE_METERING.read_text())
    assert set(metering) == {"runs", "freeze"}
    assert set(metering["runs"]) == _traces("live")
    development = metering["freeze"]["development"]
    assert set(development) == {n for n in _traces("live") if "-development-" in n}
    for name, digest in development.items():
        assert hashlib.sha256((FIXTURES / name).read_bytes()).hexdigest() == digest
    for name, entry in metering["runs"].items():
        if "-sealed-" in name:
            assert entry["frozen_digest"] == metering["freeze"]["candidate"]


@pytest.fixture(scope="module")
def live_run(tmp_path_factory):
    out = tmp_path_factory.mktemp("live")
    return evaluate.evaluate(evaluate.load_config(LIVE), out, earlier=False)


def test_the_sealed_live_runs_pass_the_evaluator_after_the_move(live_run):
    """The live traces at products/testbench/fixtures/ replay, and every
    sealed final is bound to the freeze recorded at the recording, by
    name and SHA-256 (Issue #673)."""
    assert not live_run["placeholder"]
    assert len(live_run["attempts"]) == 36
    assert len(live_run["finals"]) == len([u for u in UNITS if UNITS[u].final])
    for final in live_run["finals"]:
        assert final["freeze"] == {
            "binding": "bound to the recorded freeze",
            "problems": [],
        }, final["unit"]
        assert final["status"] != "invalid", final["unit"]
    assert all(a["status"] != "invalid" for a in live_run["attempts"])
    frozen = json.loads(LIVE_METERING.read_text())["freeze"]["candidate"]
    assert live_run["candidate"]["digest"] == frozen


def test_a_moved_live_trace_that_changed_is_not_bound(tmp_path):
    """The binding is by content: the same name with one byte changed in a
    development trace leaves every sealed final unbound."""
    product = tmp_path / "products" / "testbench"
    shutil.copytree(EXAMPLES, product / "examples")
    shutil.copytree(FIXTURES, product / "fixtures")
    changed = product / "fixtures" / "live-drawn-world-development-1.json"
    changed.write_text(changed.read_text().replace("\n", " \n", 1))
    live = evaluate.load_config(product / "examples" / "evaluation-live.toml")
    data = evaluate.evaluate(
        live, tmp_path / "out", earlier=False, units=["questions-text"]
    )
    (final,) = data["finals"]
    assert final["status"] == "invalid"
    assert any(
        "live-drawn-world-development-1.json" in p for p in final["freeze"]["problems"]
    )


def _live_checkout(tmp_path) -> Path:
    """A copy of the product's examples and its placeholder fixtures, as a
    clean checkout of the merged part 1 held them before the live
    recording; returns its live file."""
    product = tmp_path / "products" / "testbench"
    shutil.copytree(EXAMPLES, product / "examples")
    shutil.copytree(
        FIXTURES,
        product / "fixtures",
        ignore=lambda _, names: [n for n in names if n.startswith("live-")],
    )
    return product / "examples" / "evaluation-live.toml"


def test_the_live_evaluation_file_was_not_refused_before_the_recording(tmp_path):
    first = evaluate.load_config(_live_checkout(tmp_path / "a"))
    done = record.record_live(
        _Fake("spring-noisier"),
        first,
        split=DEVELOPMENT,
        prices=Prices(4.0, 20.0),
        spend_ledger=tmp_path / "spend.json",
        metering=first.metering,
        units=["spring-noisier"],
        today="2026-12-05",
    )
    assert [d["fixture"] for d in done] == [
        f"live-spring-noisier-development-{r}.json" for r in (1, 2, 3)
    ]
    assert (first.fixtures / done[0]["fixture"]).is_file()
    assert set(json.loads(first.metering.read_text())["runs"]) == {
        d["fixture"] for d in done
    }
    # The freeze, on a checkout with the placeholder fixtures only.
    second = evaluate.load_config(_live_checkout(tmp_path / "b"))
    frozen = record.freeze(second, metering=second.metering, today="2026-12-05")
    assert json.loads(second.metering.read_text())["freeze"] == frozen
    # The default (placeholder) file refuses both, which is why the live
    # evaluation has its own.
    placeholder = evaluate.load_config(second.path.parent / "evaluation.toml")
    with pytest.raises(record.RecordingRefused, match="before every sealed run"):
        record.freeze(placeholder, metering=tmp_path / "m.json")
    with pytest.raises(record.RecordingRefused, match="never re-run silently"):
        record.record_live(
            _Fake("spring-noisier"),
            placeholder,
            split=DEVELOPMENT,
            prices=Prices(4.0, 20.0),
            spend_ledger=tmp_path / "spend2.json",
            metering=tmp_path / "m.json",
            units=["spring-noisier"],
        )


def test_the_committed_live_evaluation_is_not_recorded_again(tmp_path):
    """With the live traces committed, the live file refuses a new run and
    a second freeze, and changes nothing."""
    product = tmp_path / "products" / "testbench"
    shutil.copytree(EXAMPLES, product / "examples")
    shutil.copytree(FIXTURES, product / "fixtures")
    live = evaluate.load_config(product / "examples" / "evaluation-live.toml")
    before = {p.name: p.read_bytes() for p in live.fixtures.iterdir()}
    with pytest.raises(record.RecordingRefused):
        record.freeze(live, metering=live.metering)
    with pytest.raises(record.RecordingRefused, match="no development run follows it"):
        record.record_live(
            _Fake("spring-noisier"),
            live,
            split=DEVELOPMENT,
            prices=Prices(4.0, 20.0),
            spend_ledger=tmp_path / "spend.json",
            metering=live.metering,
            units=["spring-noisier"],
        )
    assert {p.name: p.read_bytes() for p in live.fixtures.iterdir()} == before


def test_the_live_commands_name_the_live_evaluation_file():
    readme = (PRODUCT / "README.md").read_text()
    section = readme.split("## The live evaluation", 1)[1].split("\n## ", 1)[0]
    commands = [
        block
        for block in section.split("python -m pbc.products.testbench ")[1:]
        if block.startswith(("record", "freeze"))
    ]
    assert [c.split()[0] for c in commands] == ["record", "freeze", "record"]
    for command in commands:
        lines = command.split("\n\n", 1)[0]
        assert "--evaluation products/testbench/examples/evaluation-live.toml" in lines
        assert "--metering products/testbench/fixtures/live-metering.json" in lines
    assert "<live evaluation file>" not in readme
    # The header comment of the live file names the same locations.
    header = LIVE.read_text().split("[evaluation]", 1)[0]
    assert "products/testbench/fixtures/live-metering.json" in header
    assert "products/testbench/live/" not in header


def test_the_declaration_names_the_lessons_the_earlier_runs_are_read_from():
    from pbc.authoring.digest import Digester
    from pbc.products.testbench import earlier

    module = ROOT / "src/pbc/products/testbench/earlier.py"
    declared = Digester(ROOT).declaration(module)
    assert sorted("/".join(d) for d in declared) == sorted(
        [earlier.AE2_DIRECTORY, earlier.AE5_DIRECTORY]
    )


def test_shared_baselines_are_those_each_evaluation_computes(config, tmp_path):
    """A dictionary of baselines shared between two evaluations of the same
    instances gives each the run.json it computes alone, computes each key
    once, and keeps instances of different sealed splits apart."""
    units = ["questions-text", "discovery-projectile"]
    alone = evaluate.evaluate(config, tmp_path / "alone", earlier=False, units=units)
    shared: dict = {}
    first = evaluate.evaluate(
        config, tmp_path / "first", earlier=False, units=units, baselines=shared
    )
    keys = set(shared)
    live = evaluate.load_config(LIVE)
    second = evaluate.evaluate(
        live, tmp_path / "second", earlier=False, units=units, baselines=shared
    )
    assert set(shared) == keys  # the same instances: nothing computed again
    for data in (first, second):
        assert data["baselines"] == alone["baselines"]
        assert [u["baselines"] for u in data["units"]] == [
            u["baselines"] for u in alone["units"]
        ]
        assert [f["baselines"] for f in data["finals"]] == [
            f["baselines"] for f in alone["finals"]
        ]
    unit = UNITS["discovery-projectile"]
    instance = next(
        i
        for i in evaluate.instances(config, tasks.load_sealed(config.sealed), unit.id)[
            0
        ]
    )
    other = evaluate.baselines_of(unit, instance, "another sealed split", shared)
    assert len(shared) == len(keys) + 1
    assert other is not None


def test_the_baseline_jobs_are_the_computations_of_an_evaluation(config, tmp_path):
    """``baseline_jobs`` names exactly the baselines an evaluation computes,
    by their keys in the shared dictionary, and ``baseline_job`` computes
    each as the evaluation did: a caller may compute them beforehand (the
    page AE7 does, in other processes) and change no number."""
    units = ["questions-text", "discovery-projectile", "lab-led-pair"]
    shared: dict = {}
    evaluate.evaluate(
        config,
        tmp_path / "out",
        earlier=False,
        units=units,
        baselines=shared,
        with_report=False,
    )
    jobs = evaluate.baseline_jobs(config, units)
    assert [key for key, _ in jobs] == list(shared)
    for key, job in jobs:
        assert evaluate.baseline_job(job) == shared[key], key
