"""The experiment of the capstone "Scientific Agent Testbench" (agents-llm
27, AE7): the live evaluation replayed from its committed traces, the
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


def test_the_run_shown_is_a_recorded_model_run(results):
    _, found = results
    shown = found["displays"]["live-run"]
    assert "**Recorded run.**" in shown
    assert "claude-opus-5-5" in shown
    assert "placeholder" not in shown.lower()
