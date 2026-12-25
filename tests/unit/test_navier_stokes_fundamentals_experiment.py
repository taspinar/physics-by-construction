"""The experiment of "Navier-Stokes fundamentals" (fluids 05)."""

import itertools
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

from pbc.fluids.experiments import navier_stokes_fundamentals

MODULE = "pbc.fluids.experiments.navier_stokes_fundamentals"
PAGE = "fluids/05-navier-stokes-fundamentals"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("navier_stokes_fundamentals")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_projection_removes_the_gradient_and_its_energy(results):
    _, found = results
    rows = found["tables"]["projection-run"]["rows"]
    assert rows[0][3] == rows[1][3] == "below 1e-12"
    before, after = float(rows[2][2]), float(rows[2][3])
    assert before - after == pytest.approx(
        float(found["numbers"]["removed-energy"]), abs=2e-4
    )
    # The Taylor-Green vortex on [0, 2 pi)^2 has the energy pi^2.
    assert after == pytest.approx(9.8696, abs=1e-4)


def test_the_solver_converges_at_second_order(results):
    _, found = results
    for name in ("order-vortex", "order-velocity", "order-pressure"):
        assert 1.9 < float(found["numbers"][name]) < 2.1
    rows = found["tables"]["convergence-run"]["rows"]
    for coarse, fine in itertools.pairwise(rows):
        for column in (2, 3, 4):
            assert float(coarse[column]) / float(fine[column]) == pytest.approx(
                4.0, rel=0.15
            )


def test_the_energy_budget_closes(results):
    _, found = results
    numbers = found["numbers"]
    assert 2.7 < float(numbers["inviscid-order"]) < 3.3
    assert float(numbers["budget-mismatch"]) < 1e-6
    assert numbers["budget-lost"] == numbers["budget-dissipated"]


def test_the_exercises(results):
    _, found = results
    reynolds = [float(row[4]) for row in found["tables"]["reynolds-run"]["rows"]]
    assert reynolds == sorted(reynolds) and reynolds[0] < 1 < 1e6 < reynolds[-1]
    rows = found["tables"]["unprojected-run"]["rows"]
    raw = [float(row[1]) for row in rows]
    assert raw[0] / raw[1] == pytest.approx(2.0, rel=1e-3)
    assert all(row[2] == "below 1e-12" for row in rows)


def test_the_quarter_leaves_a_margin_to_the_runge_kutta_limit():
    # Row FL2-4.1 (Issue #793): the third-order Runge-Kutta method stays
    # bounded for real z down to -2.51, a diffusion number r with z = -4 r in
    # two dimensions; the quarter of the page is a margin below it.
    def growth(z):
        return np.abs(1 + z + z**2 / 2 + z**3 / 6)

    z = -np.linspace(0.0, 3.0, 30001)
    limit = -z[growth(z) <= 1 + 1e-12].min()
    assert limit == pytest.approx(2.5127, abs=1e-3)
    assert growth(-4 * 0.25) < 1 and limit > 4 * 0.25
    a, b = np.meshgrid(np.linspace(-1, 0, 101), np.linspace(-1, 1, 201))
    assert growth(a + 1j * b).max() <= 1 + 1e-12


def test_the_staggered_cell_is_drawn_at_the_points_of_the_grid():
    figure = navier_stokes_fundamentals.draw_staggered_cell()
    try:
        grid = navier_stokes_fundamentals.Grid(3, 3, lx=3.0, ly=3.0)
        points = {m.get_marker(): m.get_xydata()[0] for m in figure.axes[0].lines}
        for marker, where in (("o", "p"), ("s", "corner")):
            x, y = grid.points(where)
            assert tuple(points[marker]) == (x[1, 1], y[1, 1])
    finally:
        plt.close(figure)
