"""The experiment of the capstone "Scientific Research Workspace" (agents-llm
26, slot RR8, F155 part 3, Issue #619): every claim of the page is asserted
here as the page states it, the outcomes of the follow-up equal those part
2b recorded, the figures of the two datasets follow the conventions of
measured data, and nothing reaches a device or a model."""

import tomllib
from pathlib import Path

import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point
from support.figures import assert_cell_declared, dataset_figures

from pbc.electromagnetism.experiments import scientific_research_workspace as rr8
from pbc.products.research_workspace import graph

MODULE = "pbc.electromagnetism.experiments.scientific_research_workspace"
PAGE = "agents-llm/26-scientific-research-workspace"
PIN = rr8.COIL_EXAMPLE / "outcome-code.toml"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("scientific-research-workspace")
    return directory, run_entry_point(MODULE, directory)


@pytest.fixture(scope="module")
def experiment():
    return rr8.run()


def rows(results, name):
    return results[1]["tables"][name]["rows"]


def numbers(results):
    return results[1]["numbers"]


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_page_runs_the_pinned_outcome_code():
    """The page shows the follow-up's outcomes only as the pinned code
    computes them: a change of an outcome module would make them
    exploratory (the plan of Issue #619, "The page RR8")."""
    pin = tomllib.loads(PIN.read_text(encoding="utf-8"))
    assert graph.outcome_code_digest() == pin["digest"]


def test_the_reproduction_reports_its_rows_typed_and_by_construction(results):
    """Claims 'firas-branches fig-firas-spectrum' and 'firas-rows'."""
    found = numbers(results)
    assert found["control-verdict"] == "passed"
    assert int(found["control-t"]) >= int(found["control-required"])
    assert int(found["control-y"]) >= int(found["control-required"])
    assert float(found["rms"]) < float(found["rms-published"])
    # dT within its statistical error of the file's reference
    assert abs(float(found["dt"])) < float(found["sigma-dt"])
    table = rows(results, "firas-rows")
    assert len(table) == int(found["rows"])
    verdicts = [r[1].split(" (")[0] for r in table]
    assert verdicts.count("reproduced") == int(found["rows-reproduced"])
    assert verdicts.count("not-reproduced") == int(found["rows-not-reproduced"])
    assert sum("post-hoc" in r[1] for r in table) == int(found["rows-post-hoc"])
    # every row that did not reproduce has a type and its supporting check
    for row in table:
        if row[1].startswith("not-reproduced"):
            assert row[2] and row[3], row
    t0 = next(r for r in table if r[0].startswith("T0"))
    assert (t0[2], t0[3]) == ("method", "b4-follows-reference")
    assert found["open-finding"] == "review-covariance-weighting"
    assert found["problems"] == "0"


def test_the_fitted_temperature_follows_the_files_reference(results):
    """The page: whatever the reference of the fit, T_fit comes back to the
    file's 2.725 K (the self-check's answer)."""
    found = numbers(results)
    t_ref = float(found["t-ref"])
    assert abs(float(found["t-fit"]) - t_ref) < 1e-5
    assert abs(float(found["t-fit-b4"]) - t_ref) < 1e-5
    assert abs(float(found["b4-reference"]) - t_ref) > 1e-3


def test_no_added_parameter_passes_the_declared_criterion(results):
    """The page: no added parameter lowers chi-square by more than the
    threshold; b6 is the failed branch kept."""
    decisions = {r[0]: r[4] for r in rows(results, "firas-branches")}
    assert [decisions[b] for b in ("b1", "b2", "b3")] == ["stop"] * 3
    assert decisions["b0"] == rr8.BASELINE["b0"]
    assert {decisions["b4"], decisions["b5"]} == {"reported"}


def test_the_controls_reach_every_predicted_outcome(results):
    """Claim 'coil-controls': each explanation's control gives its outcome,
    the steep loss gives the undecidable case, every boundary case holds."""
    table = {r[0]: r for r in rows(results, "coil-controls")}
    assert table["DC"][2] == "accounted"
    assert table["AC"][2] == "short"
    assert table["AC-steep"][2] == "inconclusive"
    assert table["MISMATCH"][3] == "artefact"
    assert table["AC"][3] == "remains"
    assert table["BOTH"][3] == "mixed"
    found = numbers(results)
    assert found["boundary-passed"] == found["boundary-cases"]
    assert found["discriminates"] == "no problem"


def test_the_follow_up_gives_the_outcomes_part_2b_recorded(results):
    """Claims 'coil-readings', 'coil-outcomes', 'fig-channels': the outcomes
    equal followup-2026-11-28.toml, the deviation is reported, nothing is
    exploratory, and the readings are those recorded."""
    found = numbers(results)
    recorded = rr8.recorded_verdicts()["outcomes"]
    assert found["g1"] == recorded["g1"] == "inconclusive"
    assert found["g2"] == recorded["g2"] == "inconclusive"
    assert found["g1-pilot"] == recorded["g1_pilot"]
    assert found["precondition"] == "not met" and recorded["precondition"] is False
    assert found["deviations"] == "; ".join(recorded["deviations"])
    assert found["exploratory"] == "0"
    # The resistor reading outside its band (observational claim).
    assert (
        not float(found["band-low"])
        <= float(found["r-s-bb"])
        <= float(found["band-high"])
    )
    # G1 between its outcomes: |D| > 2u, and D <= 3u (not short).
    d, u = float(found["d"]), float(found["u"])
    assert abs(d) > 2 * u and d <= 3 * u
    # The channels exceed the registered thresholds on one node.
    assert float(found["max-dphi"]) > float(found["phase-threshold"])
    assert float(found["max-dg"]) > float(found["gain-threshold"])
    attempts = rows(results, "coil-attempts")
    assert tuple(attempts[0][:3]) == ("M0", "1", "failed")
    assert all(r[2] == "valid" for r in attempts[1:])
    readings = {r[0]: r for r in rows(results, "coil-readings")}
    assert readings["R_s_bb"][3] == "8.3, 7.6, 8.8"
    assert found["coil-problems"] == "0"


def test_the_revised_claim_introduces_no_cause(results):
    claim = numbers(results)["revised-claim"]
    assert "the cause is not established" in claim
    assert "does not decide" in claim
    # Shown as the page prints it, with typographic apostrophes; the words
    # are those recorded in followup-2026-11-28.toml.
    recorded = next(
        v["reason"]
        for v in rr8.recorded_verdicts()["decision"]
        if v["decision"] == "revised"
    )
    assert "'" in recorded and "'" not in claim
    assert claim == recorded.replace("'", "\u2019")


@pytest.mark.parametrize("label", sorted(dataset_figures(PAGE)))
def test_the_figures_of_the_datasets_follow_the_conventions(experiment, label):
    assert dataset_figures(PAGE)[label]["fig-status"] == "processed"
    assert_cell_declared(
        experiment, PAGE, label, residuals=label == "fig-firas-spectrum"
    )


def test_the_dataset_figures_are_both_declared():
    assert set(dataset_figures(PAGE)) == {"fig-firas-spectrum", "fig-channels"}
