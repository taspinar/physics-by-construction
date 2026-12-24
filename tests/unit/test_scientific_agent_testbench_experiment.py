"""The experiment of the capstone "Scientific Agent Testbench" (agents-llm
28, AE7): the live evaluation replayed from its committed traces, the
sealed finals bound to the recorded freeze, and the regression found from
the records, as the page states them."""

import json
from pathlib import Path

import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

MODULE = "pbc.mechanics.experiments.scientific_agent_testbench"
PAGE = "agents-llm/28-scientific-agent-testbench"
ROOT = Path(__file__).resolve().parents[2]
METERING = ROOT / "products/testbench/fixtures/live-metering.json"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("scientific_agent_testbench")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_every_live_run_replays_and_is_metered(results):
    _, found = results
    numbers = found["numbers"]
    assert numbers["runs"] == "36"
    assert (numbers["development-runs"], numbers["sealed-runs"]) == ("28", "8")
    assert numbers["metered-runs"] == "36"
    assert numbers["invalid"] == "0"
    # The cost the page states is the metering file's, summed (bookkeeping,
    # not a score).
    runs = json.loads(METERING.read_text())["runs"].values()
    assert numbers["total-eur"] == f"{sum(r['cost_eur'] for r in runs):.2f}"


def test_every_sealed_final_is_bound_to_the_recorded_freeze(results):
    _, found = results
    rows = found["tables"]["ae7-sealed"]["rows"]
    assert len(rows) == 8
    assert {row[-1] for row in rows} == {"bound to the recorded freeze"}
    assert found["numbers"]["bound-finals"] == "8"
    frozen = json.loads(METERING.read_text())["freeze"]["candidate"]
    assert frozen.startswith(found["numbers"]["candidate-digest"])


def test_no_row_combines_tasks(results):
    """One row per unit in every per-task table, and no row or number
    named for a score over tasks."""
    _, found = results
    for name in ("ae7-development", "ae7-cost"):
        units = [row[1] for row in found["tables"][name]["rows"]]
        assert len(units) == len(set(units)) == 10, name
    words = " ".join(found["numbers"]) + json.dumps(found["tables"])
    for combined in ("overall", "composite", "aggregate score", "average score"):
        assert combined not in words.lower()


def test_the_regression_is_found_on_the_spring_and_nowhere_else(results):
    _, found = results
    rows = {row[1]: row for row in found["tables"]["ae7-regression"]["rows"]}
    assert set(rows) == {"questions-text", "discovery-projectile", "spring-repeated"}
    assert found["numbers"]["regressions"] == "spring-repeated"
    assert "a pass became a failure" in rows["spring-repeated"][-1]
    for unit in ("questions-text", "discovery-projectile"):
        assert rows[unit][-1] == "none"


def test_the_earlier_runs_are_kept_apart_from_the_candidate(results):
    _, found = results
    rows = found["tables"]["ae7-earlier"]["rows"]
    assert len(rows) == int(found["numbers"]["earlier-runs"]) > 0
    assert all("Claude Code session" in row[3] for row in rows)


def test_the_earlier_runs_carry_the_present_slot_labels(results):
    """The projectile and central-force runs are those of the lesson AE2,
    under its present label, not the retired one."""
    _, found = results
    runs = {row[2] for row in found["tables"]["ae7-earlier"]["rows"]}
    assert {"AE2: projectile-none", "AE2: central-none"} <= runs
    assert {run.split(":")[0] for run in runs} == {"AE2", "AE5"}


def test_the_last_section_names_every_run_the_page_replays(results):
    """The closed recording holds the evaluation's runs, all of them and
    nothing else, and ``FIXTURE_PAGES`` the directories the testbench reads
    its earlier runs from (Issue #763)."""
    from pbc.mechanics.experiments import scientific_agent_testbench as s
    from pbc.products.testbench import earlier

    _, found = results
    traces = s.CLOSED_RECORDING.traces()
    assert len(traces) == int(found["numbers"]["runs"])
    metered = json.loads(METERING.read_text())["runs"]
    assert {path.name for path in traces} == set(metered)
    assert {p.relative_to(ROOT).as_posix() for p in s.FIXTURE_PAGES} == {
        earlier.AE2_DIRECTORY,
        earlier.AE5_DIRECTORY,
    }


def test_the_run_shown_is_a_recorded_model_run(results):
    _, found = results
    shown = found["displays"]["live-run"]
    assert "**Recorded run.**" in shown
    assert "claude-opus-5-5" in shown
    assert "placeholder" not in shown.lower()


def _row(found: dict, unit: str) -> list[str]:
    rows = found["tables"]["ae7-development"]["rows"]
    return next(row for row in rows if row[1] == unit)


def test_the_exercise_counts_are_the_development_tables(results):
    """The exercise's passes, runs, and interval on discovery-projectile are
    the evaluator's pass rate of that task's development row, not numbers
    written into the page."""
    _, found = results
    numbers = found["numbers"]
    rate = _row(found, "discovery-projectile")[4]
    passes, runs = numbers["projectile-passes"], numbers["projectile-runs"]
    assert rate.startswith(f"{passes} of {runs} [")
    low, high = (float(x) for x in rate[rate.index("[") + 1 : -1].split(","))
    assert float(numbers["projectile-rate-low"]) == pytest.approx(low, abs=1e-3)
    assert float(numbers["projectile-rate-high"]) == pytest.approx(high, abs=1e-3)


def test_the_prose_about_the_runs_holds_in_the_records(results):
    """Sentences of the page that state results in words: the one development
    run without a submission (the evaluation's coverage list), and the
    self-check on the pictures (every run correct with them, one or two of
    nine questions fewer on every run without them)."""
    _, found = results
    numbers = found["numbers"]
    assert numbers["development-failed"] == "1"
    classes = [
        (row[1], part)
        for row in found["tables"]["ae7-cost"]["rows"]
        for part in row[-1].split("; ")
        if part.startswith("no submission")
    ]
    assert classes == [("discovery-projectile", "no submission: 1")]
    assert _row(found, "questions-pictures")[3].startswith("1 [1, 1],")
    text = _row(found, "questions-text")[3]
    low, high = (
        float(x) for x in text[text.index("[") + 1 : text.index("]")].split(",")
    )
    assert 7 / 9 - 1e-3 <= low <= high <= 8 / 9 + 1e-3


def test_the_zero_error_count_takes_the_hidden_world_experiments_only(results):
    """The page states the count of zero-error development runs for the
    two hidden-world experiments it names (S1 of review 02): a zero error on
    any other unit is not counted, and both named units are tasks of the
    evaluation. Their sealed finals are not zero and pass, as the page says
    after the table."""
    from pbc.mechanics.experiments import scientific_agent_testbench as s

    assert s.HIDDEN_WORLD == ("discovery-projectile", "discovery-central-force")
    development = [
        {"id": "p-1", "unit": "discovery-projectile", "score": 0.0},
        {"id": "p-2", "unit": "discovery-projectile", "score": 0.2},
        {"id": "c-1", "unit": "discovery-central-force", "score": 0},
        {"id": "s-1", "unit": "spring-repeated", "score": 0.0},
        {"id": "w-1", "unit": "discovery-drawn-world", "score": 0},
        {"id": "x-1", "unit": "discovery-projectile", "score": None},
    ]
    assert s.zero_error_runs(development) == ["p-1", "c-1"]
    _, found = results
    rows = {row[1]: row for row in found["tables"]["ae7-sealed"]["rows"]}
    for unit in s.HIDDEN_WORLD:
        _row(found, unit)
        assert float(rows[unit][3]) > 0, unit
        assert rows[unit][4] == "yes", unit
    assert 0 < int(found["numbers"]["zero-error-runs"]) <= 6


def test_the_baselines_computed_ahead_are_those_computed_one_after_the_other(
    tmp_path,
):
    """The baselines the page computes in other processes, while the
    evaluation replays the runs, give the evaluation every number it
    computes alone, for a hidden world and a lab task with their sealed
    instances; after the block nothing is pending."""
    from pbc.mechanics.experiments.scientific_agent_testbench import (
        PLACEHOLDER_EVALUATION,
        BaselinesAhead,
    )
    from pbc.products.testbench import evaluate

    config = evaluate.load_config(PLACEHOLDER_EVALUATION)
    units = ["discovery-projectile", "lab-led-pair"]
    alone = evaluate.evaluate(
        config, tmp_path / "alone", earlier=False, units=units, with_report=False
    )
    with BaselinesAhead(config, workers=2, units=units) as shared:
        ahead = evaluate.evaluate(
            config,
            tmp_path / "ahead",
            earlier=False,
            units=units,
            baselines=shared,
            with_report=False,
        )
    for part in ("baselines", "units", "finals", "attempts"):
        assert ahead[part] == alone[part], part
    assert all(isinstance(found, list) for found in dict.values(shared))
    assert len(shared) == len(evaluate.baseline_jobs(config, units))


def test_an_error_beside_the_baselines_computed_ahead_is_raised():
    from pbc.mechanics.experiments.scientific_agent_testbench import (
        PLACEHOLDER_EVALUATION,
        BaselinesAhead,
    )
    from pbc.products.testbench import evaluate

    config = evaluate.load_config(PLACEHOLDER_EVALUATION)
    ahead = BaselinesAhead(config, workers=2, units=["discovery-projectile"])
    with pytest.raises(RuntimeError, match="the evaluation failed"), ahead:
        raise RuntimeError("the evaluation failed")
