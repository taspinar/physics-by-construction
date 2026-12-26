"""The experiment of "Automated analysis pipelines" (mechanics 10)."""

import importlib
from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point
from support.figures import assert_cell_declared, dataset_figures

from pbc.data import figure_provenance as portable
from pbc.data.plotting import figure_status
from pbc.experiment import encode

MODULE = "pbc.mechanics.experiments.automated_analysis_pipelines"
PAGE = "mechanics/10-automated-analysis-pipelines"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("automated_analysis_pipelines")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_both_reports_match_their_committed_expectations(results):
    _, found = results

    assert found["numbers"]["report-differences"] == "0"
    assert found["outputs"]["flume-expectation"].strip().endswith(": 0")


def test_the_propagated_uncertainty_matches_the_monte_carlo_spread(results):
    _, found = results
    (row,) = found["tables"]["monte-carlo-check"]["rows"]

    # Within the uncertainty of a standard deviation from the samples.
    assert abs(float(row[2])) <= float(found["numbers"]["spread-uncertainty"])


def test_halving_the_speed_uncertainty_halves_the_range_uncertainty(results):
    _, found = results

    assert found["outputs"]["halved-speed-uncertainty"].strip().endswith("ratio 0.50")


def test_the_tangent_overestimates_the_spread_of_large_uncertainties(results):
    _, found = results
    rows = found["tables"]["large-uncertainties"]["rows"]
    sigmas = [float(row[0]) for row in rows]
    differences = [float(row[3]) for row in rows]
    share = float(found["numbers"]["spread-uncertainty"])

    # The first row is the check of the page, 200 launches; the tangent is
    # scaled from it, and leaves the spread only at the largest uncertainty.
    assert sigmas[0] == float(found["numbers"]["speed-sigma"])
    assert differences == sorted(differences, reverse=True)
    # The page: a tenth of a per cent in the first row, negative below it.
    assert abs(differences[0]) <= 0.1
    assert all(difference < 0 for difference in differences[1:])
    assert [s for s, d in zip(sigmas, differences, strict=True) if abs(d) > share] == [
        float(found["numbers"]["parting-sigma"])
    ]
    assert float(found["numbers"]["parting-share"]) == pytest.approx(
        100 * sigmas[-1] / float(found["numbers"]["speed"]), abs=0.5
    )


@pytest.fixture(scope="module")
def experiment():
    return importlib.import_module(MODULE).run()


def test_the_record_of_the_flume_follows_the_conventions(experiment):
    assert_cell_declared(experiment, PAGE, "fig-flume-record")


def test_every_dataset_figure_declares_its_provenance(experiment):
    # Issue #531: the window sweep of the flume record states its status and
    # credit at its caption and in its PNG, from the card; the simulated
    # range sweep declares nothing.
    assert set(experiment.provenance) == set(dataset_figures(PAGE))
    assert "fig-range-sweep" not in experiment.provenance


@pytest.mark.parametrize("label", sorted(dataset_figures(PAGE)))
def test_each_dataset_figure_states_one_status_and_carries_its_provenance(
    experiment, label
):
    # The window sweep is a lesson figure (units in parentheses, no title),
    # not one of pbc.data.plotting's, so of check_figure (and so of
    # assert_cell_declared) only the rules of a declared figure apply: no
    # painted status, no painted credit. Everything else is assert_declared.
    options = dataset_figures(PAGE)[label]
    provenance = experiment.provenance[label]
    assert not provenance.model_of
    assert provenance.dataset == options["fig-dataset"]
    assert provenance.artifact == options.get("fig-artifact")
    assert provenance.status == options["fig-status"]
    figure = experiment.figures[label]()
    try:
        assert figure_status(figure) is None
        assert not any(t.get_gid() == portable.CREDIT_GID for t in figure.texts)
        assert portable.check_roles(figure, provenance) == []
    finally:
        plt.close(figure)
    card = portable.card_of(provenance.dataset)
    identity = experiment.identity(label)
    png = experiment.png(label)
    assert portable.check_png(png, provenance, card, identity) == []
    assert png == encode(
        experiment.figures[label],
        metadata=portable.metadata(provenance, card, identity),
        credit=portable.visible_credit(card),
    )
    credit = card["rights"]["figure_credit"]
    painted = portable.read_metadata(png)["pbc:visible-credit"]
    shown = credit["visible"] in ("required", "chosen")
    data = f" · {credit['short']}" if shown else ""
    assert painted == portable.VISUALIZATION_PREFIX + data


def test_only_the_untouched_state_resumes(results):
    _, found = results
    outcomes = dict(found["tables"]["pipeline-resumes"]["rows"])

    assert outcomes.pop("untouched") == "resumed"
    assert len(outcomes) == 4
    assert all(outcome.startswith("refused: ") for outcome in outcomes.values())


def test_the_lineage_keeps_the_failed_branch_and_leads_back_to_the_record(results):
    _, found = results
    rows = found["tables"]["pipeline-lineage"]["rows"]

    failed = [row for row in rows if row[2] == "failed"]
    assert [row[0] for row in failed] == ["end-40/window"]
    assert all(row[1] == "main/load" for row in rows if row[0].endswith("/window"))


def test_the_report_claim_holds_and_the_negative_claim_is_kept_failed(results):
    _, found = results
    statuses = [row[2] for row in found["tables"]["pipeline-claims"]["rows"]]

    assert statuses == ["completed", "failed"]


def test_the_figure_plots_the_shifts_of_the_branch_table(experiment):
    rows = experiment.tables["pipeline-branches"].text()["rows"]
    table = {row[0]: float(row[3]) for row in rows if row[3] != "none"}
    figure = experiment.figures["fig-branch-shifts"]()
    try:
        lines = figure.axes[0].get_lines()
        plotted = sorted(float(y) for line in lines[:2] for y in line.get_ydata())
    finally:
        plt.close(figure)

    assert [round(y, 1) for y in plotted] == sorted(table.values())
