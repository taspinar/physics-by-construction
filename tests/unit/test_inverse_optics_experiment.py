"""The experiment of "Inverse optics" (waves 07)."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

from pbc.experiment import Experiment
from pbc.waves.experiments.inverse_optics import draw_degeneracy, fit_run

MODULE = "pbc.waves.experiments.inverse_optics"
PAGE = "waves/07-inverse-optics"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("inverse_optics")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_slits_are_recovered_within_four_standard_errors(results):
    _, found = results
    for row in found["tables"]["fit-run"]["rows"]:
        assert abs(float(row[4])) < 4.0


def test_a_wrong_wavelength_fits_equally_well(results):
    _, found = results
    rows = found["tables"]["degeneracy-run"]["rows"]

    assert len({row[3] for row in rows}) == 1
    assert len({row[4] for row in rows}) == 1
    assert len({row[2] for row in rows}) == 3


def test_the_degeneracy_map_lies_inside_its_axes():
    # F160 finding W6 6.1: the limits were set in metres on an axis drawn
    # in micrometres, and the figure was an empty box.
    s, counts, result = fit_run(Experiment())
    fig = draw_degeneracy(s, counts, result)
    ax = fig.axes[0]
    low, high = ax.get_ylim()
    assert (low, high) == pytest.approx((180.0, 220.0))
    (line,) = ax.get_lines()
    inside = (line.get_ydata() >= low) & (line.get_ydata() <= high)
    assert np.count_nonzero(inside) > len(inside) // 2
    plt.close(fig)


def test_the_background_alone_is_biased_by_half_a_photon(results):
    # Issue #792 (finding X2 of #785): chi squared weighs each pixel by its own
    # estimate, which raises the fitted background by half a photon.
    _, found = results
    rows = {row[0]: float(row[1]) for row in found["tables"]["pulls-run"]["rows"]}

    assert set(rows) == {"width", "separation", "amplitude", "background"}
    assert rows.pop("background") == pytest.approx(3.0, abs=0.2)
    assert all(abs(mean) < 0.13 for mean in rows.values())
    assert float(found["numbers"]["background-shift"]) == pytest.approx(0.5, abs=0.05)
