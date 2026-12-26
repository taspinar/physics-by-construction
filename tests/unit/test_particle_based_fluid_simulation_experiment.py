"""The experiment of "Particle-based fluid simulation" (fluids 07)."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

from pbc.fluids.experiments import particle_based_fluid_simulation as sph_lesson
from pbc.fluids.experiments.particle_based_fluid_simulation import (
    WAVENUMBER,
    gradient_cells,
    square_particles,
)

MODULE = "pbc.fluids.experiments.particle_based_fluid_simulation"
PAGE = "fluids/07-particle-based-fluid-simulation"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("particle_based_fluid_simulation")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_particles_converge_on_a_lattice_and_not_when_disordered(results):
    _, found = results
    assert found["numbers"]["kernel-integral"] == "1.000000"
    rows = found["tables"]["gradient-run"]["rows"]
    central, lattice, plain, difference = (
        [float(row[k]) for row in rows] for k in (1, 2, 3, 4)
    )
    assert central == sorted(central, reverse=True)
    assert lattice == sorted(lattice, reverse=True)
    assert plain == sorted(plain)
    assert difference[-1] > 5 * lattice[-1]
    assert 1.8 < float(found["numbers"]["lattice-order"]) < 2.2


def test_the_grid_column_is_the_central_difference_on_the_same_points(results):
    # F160 finding FL6 6.1: the grid column was k times too large (k**2
    # times the relative error). A direct central difference of the same
    # function on the same lattice points, in the same middle region, is
    # the reference; it lies a few per cent below k (1 - sinc(k d)) because
    # no lattice point sits exactly where the derivative is largest.
    _, found = results
    rows = found["tables"]["gradient-run"]["rows"]
    k = WAVENUMBER
    for n, row in zip(gradient_cells, rows, strict=True):
        d = 1.0 / n
        x = square_particles(n, disordered=False)
        middle = np.all((x > 0.3) & (x < 0.7), axis=1)
        x, y = x[middle, 0], x[middle, 1]
        dx = (np.sin(k * (x + d)) - np.sin(k * (x - d))) / (2 * d) * np.cos(k * y)
        dy = np.sin(k * x) * (np.cos(k * (y + d)) - np.cos(k * (y - d))) / (2 * d)
        error = max(
            np.max(np.abs(dx - k * np.cos(k * x) * np.cos(k * y))),
            np.max(np.abs(dy + k * np.sin(k * x) * np.sin(k * y))),
        )
        # The table rounds to three decimals; the finest row is 0.006.
        assert float(row[1]) == pytest.approx(error, rel=0.05, abs=6e-4)
        # The caption: on a lattice the particles have the larger error.
        assert float(row[2]) > 5 * float(row[1])


def test_the_drop_follows_the_exact_ellipse(results):
    _, found = results
    for row in found["tables"]["drop-run"]["rows"]:
        assert abs(float(row[3])) < 1.0 and abs(float(row[5])) < 1.0
    exact_a, exact_b = (
        float(found["numbers"]["exact-a"]),
        float(found["numbers"]["exact-b"]),
    )
    assert exact_a * exact_b == pytest.approx(1.0, abs=2e-4)


def test_conservation(results):
    _, found = results
    rows = found["tables"]["conservation-run"]["rows"]
    assert all(row[1] == "below 1e-12" for row in rows)
    angular = [float(row[2]) for row in rows]
    energies = [float(row[3]) for row in rows]
    assert angular == sorted(angular, reverse=True)
    assert energies == sorted(energies, reverse=True)
    assert float(found["numbers"]["angular-order"]) > 1.8
    assert float(found["numbers"]["energy-order"]) > 1.8
    assert len({row[4] for row in rows}) == 1


def test_the_exercises(results):
    _, found = results
    numbers = found["numbers"]
    assert 1.7 < float(numbers["mean-power"]) < 2.3
    assert 0.8 < float(numbers["noise-power"]) < 1.4
    start, end = found["tables"]["long-run"]["rows"]
    assert abs(float(end[2])) > 3 * abs(float(start[2]))
    assert float(end[3]) < float(start[3])


def test_the_sketch_of_the_kernel_fills_the_particles_within_its_reach():
    # Row FL6-3.1 (Issue #793): the filled markers are the ones inside the
    # circle where the kernel ends, the open ones outside it.
    figure = sph_lesson.draw_kernel_neighbours()
    try:
        (ax,) = figure.axes
        (circle,) = [p for p in ax.patches if hasattr(p, "get_radius")]
        groups = [m for m in ax.lines if m.get_marker() == "o"]
        assert len(groups) == 3
        for group in groups:
            distance = np.linalg.norm(
                group.get_xydata() - np.array(circle.center), axis=1
            )
            outside = group.get_markerfacecolor() == "none"
            assert np.all((distance >= circle.get_radius()) == outside)
    finally:
        plt.close(figure)
