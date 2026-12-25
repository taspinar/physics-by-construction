"""The experiment of "Lagrangian mechanics" (mechanics 14)."""

from pathlib import Path

import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

MODULE = "pbc.mechanics.experiments.lagrangian_mechanics"
PAGE = "mechanics/14-lagrangian-mechanics"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("lagrangian_mechanics")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_lagrangian_gives_newton_s_equations(results):
    _, found = results

    assert float(found["numbers"]["pendulum-difference"]) < 1e-6
    assert float(found["numbers"]["path-gap"]) < 1e-9


def test_the_planet_keeps_its_angular_momentum_and_closes_its_orbit(results):
    _, found = results

    assert float(found["numbers"]["momentum-change"]) < 1e-6
    assert float(found["numbers"]["turns"]) == pytest.approx(1.0, abs=1e-3)


def test_the_double_pendulum_matches_the_closed_form(results):
    _, found = results
    ((accelerations, angles),) = found["tables"]["double-pendulum-check"]["rows"]

    assert float(accelerations) < 1e-5
    assert float(angles) < 1e-5


def test_the_page_checks_both_normal_modes(results):
    # The text says the page starts the springs in each mode and compares the
    # accelerations with -omega^2 x; the table is that check (finding M10-7.1).
    _, found = results
    rows = found["tables"]["normal-modes"]["rows"]

    assert [row[0] for row in rows] == ["in phase", "out of phase"]
    for _, closed_form, lagrangian, difference in rows:
        assert lagrangian == closed_form
        assert difference.startswith("below")
    assert float(rows[0][1]) == pytest.approx((4.0 / 0.5) ** 0.5, abs=1e-4)
    assert float(rows[1][1]) == pytest.approx(((4.0 + 3.0) / 0.5) ** 0.5, abs=1e-4)


def test_the_marble_in_the_cone_keeps_only_the_momentum_around_the_axis(results):
    _, found = results

    along, around = found["tables"]["cone"]["rows"]
    # The angle is cyclic, the distance from the tip is not.
    assert around[2] == around[3] == around[4]
    assert float(along[3]) < float(along[4])
    # The closest approach against the root of the energy at a turning point.
    assert found["numbers"]["cone-closest"] == found["numbers"]["cone-predicted"]
