"""The experiment of "Resonance" (mechanics 16)."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point

from pbc.mechanics.experiments import resonance as lab

MODULE = "pbc.mechanics.experiments.resonance"
PAGE = "mechanics/16-resonance"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("resonance")
    return directory, run_entry_point(MODULE, directory)


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_simulation_follows_the_exact_driven_motion(results):
    _, found = results

    assert float(found["numbers"]["largest"]) < 1e-6
    for row in found["tables"]["resonance-curve"]["rows"]:
        assert float(row[2]) == pytest.approx(float(row[1]), rel=1e-2)


def test_the_peak_lies_below_the_natural_frequency(results):
    _, found = results

    assert float(found["numbers"]["w-peak"]) < float(found["numbers"]["w0"])


def test_doubling_the_damping_about_halves_the_peak(results):
    _, found = results

    assert float(found["numbers"]["height-ratio"]) == pytest.approx(0.5, abs=0.05)


def test_the_power_peaks_at_the_natural_frequency_and_its_width_is_exact():
    # The derivation of the page (F160, X12): with A the closed amplitude,
    # the mean power taken up is (b/2) Omega^2 A^2.
    b = 3.0  # kg/s, strong damping: the width is no small-damping limit
    w0, gamma = np.sqrt(lab.k / lab.mass), b / (2 * lab.mass)

    def power(frequency):
        amplitude = lab.steady_state_amplitude(lab.mass, lab.k, b, lab.force, frequency)
        return 0.5 * b * (frequency * amplitude) ** 2

    frequencies = np.linspace(0.5 * w0, 1.5 * w0, 100_001)
    peak = frequencies[np.argmax(power(frequencies))]
    assert peak == pytest.approx(w0, abs=2e-5 * w0)
    half = [np.sqrt(w0**2 + gamma**2) + sign * gamma for sign in (-1, 1)]
    assert [power(w) / power(w0) for w in half] == pytest.approx([0.5, 0.5])
    assert half[1] - half[0] == pytest.approx(b / lab.mass)


def test_the_curve_shows_the_phase_lag_of_the_table_below_the_amplitude(results):
    _, found = results
    figure = lab.run().figures["fig-resonance-curve"]()
    try:
        _, lower = figure.axes
        assert "phase lag" in lower.get_ylabel()
        (points,) = [
            line for line in lower.get_lines() if line.get_label() == "simulation"
        ]
        # The table shows some of the frequencies, with the same lag.
        for row in found["tables"]["resonance-curve"]["rows"]:
            nearest = np.argmin(np.abs(points.get_xdata() - float(row[0])))
            assert points.get_ydata()[nearest] == pytest.approx(float(row[4]), abs=1e-3)
        assert np.all(np.diff(points.get_ydata()) > 0)
        assert points.get_ydata()[0] < np.pi / 2 < points.get_ydata()[-1] < np.pi
    finally:
        plt.close(figure)
