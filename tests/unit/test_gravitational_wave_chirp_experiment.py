"""The experiment of "Gravitational-wave chirp simulation" (astrophysics 04)."""

from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

from pbc.astrophysics.experiments import gravitational_wave_chirp
from pbc.experiment import Experiment

MODULE = "pbc.astrophysics.experiments.gravitational_wave_chirp"
PAGE = "astrophysics/07-gravitational-wave-chirp"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("gravitational_wave_chirp")
    return directory, run_entry_point(MODULE, directory)


@pytest.fixture(scope="module")
def experiment() -> Experiment:
    return gravitational_wave_chirp.run()


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_gap_to_the_closed_form_is_its_first_correction(results):
    _, found = results

    rows = found["tables"]["chirp-check"]["rows"]
    slowness = [float(row[2]) for row in rows]
    assert slowness == sorted(slowness)
    # The amplitude gap over eps² is 57/32 throughout, while eps grows.
    for row in rows:
        assert float(row[4]) == pytest.approx(57 / 32, rel=2e-3)
    # Twice the orbital phase is the closed-form phase; the wave leads it
    # by +(5/4) eps, a lead that grows with eps.
    for row in rows:
        assert abs(float(row[5])) < 1e-8
        assert float(row[7]) == pytest.approx(5 / 4, rel=5e-3)
    leads = [float(row[6]) for row in rows]
    assert leads == sorted(leads) and leads[0] > 0
    assert found["numbers"]["orbit-gap"] == "below 1e-08"
    assert found["numbers"]["left"] == found["numbers"]["left-closed"]


def test_the_polarisations_follow_the_inclination(results):
    _, found = results

    for row in found["tables"]["inclinations"]["rows"]:
        assert float(row[1]) == pytest.approx(float(row[2]), abs=1e-5)
        assert float(row[3]) == pytest.approx(float(row[4]), abs=1e-6)


def test_one_chirp_mass_one_waveform_different_ends(results):
    _, found = results

    rows = found["tables"]["same-chirp-mass"]["rows"]
    assert len({row[2] for row in rows}) == 1
    ends = [float(row[4]) for row in rows]
    assert ends == sorted(ends, reverse=True)
    assert found["numbers"]["same-difference"] == "below 1e-06"


def test_the_band_agrees_with_the_closed_forms(results):
    _, found = results

    for row in found["tables"]["band"]["rows"]:
        assert row[3] == row[4]
        assert row[5] == row[6]
    assert found["numbers"]["band-gap"] == "below 1e-08"
    cycles = [float(row[5]) for row in found["tables"]["band"]["rows"]]
    assert cycles == sorted(cycles, reverse=True)


def test_the_three_dropped_ratios_are_those_of_the_page():
    # Issue #794: a² goes as s^(1/2) and omega as s^(-3/8) of the time s left,
    # with eps omega = 1 / (4 s).
    left, step = 1.7, 1e-4
    scale = 9.0  # any orbital rate at left = 1

    def square(s):
        return s**0.5

    def omega(s):
        return scale * s**-0.375

    # The time runs against the time left: the first derivatives change sign.
    first = -(square(left + step) - square(left - step)) / (2 * step)
    second = (square(left + step) - 2 * square(left) + square(left - step)) / step**2
    turn = -(omega(left + step) - omega(left - step)) / (2 * step)
    eps = 1 / (4 * left * omega(left))
    amplitude = second / (4 * omega(left) ** 2 * square(left))
    assert amplitude == pytest.approx(-(eps**2), rel=1e-5)
    assert first / (omega(left) * square(left)) == pytest.approx(-2 * eps, rel=1e-6)
    assert turn / (2 * omega(left) ** 2) == pytest.approx(0.75 * eps, rel=1e-6)


def test_the_figure_of_the_corrections_lies_on_the_two_constants(experiment):
    figure = experiment.figures["fig-corrections"]()
    try:
        amplitude, phase = (
            line.get_ydata()
            for line in figure.axes[0].lines
            if line.get_marker() not in ("None", None, "")
        )
        assert amplitude == pytest.approx(57 / 32, rel=2e-3)
        assert phase == pytest.approx(5 / 4, rel=5e-3)
    finally:
        plt.close(figure)
