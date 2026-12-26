"""The experiment of "Stress-strain measurements lab" (materials 05): what
the page claims is what the committed sample gives, the fit, the yield and
the loop are the dossier's, and the figures follow the conventions of a
measured-data lab."""

import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.text import Text
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point
from support.figure_bounds import assert_figures_within_bound
from support.figures import assert_cell_declared, assert_declared, dataset_figures

from pbc.authoring.tables import is_numeric_console_block
from pbc.data import SAMPLES_DIR
from pbc.data.adapters import stress_strain_series
from pbc.data.figure_provenance import RESIDUAL, role_of
from pbc.data.reference import nist_numisheet
from pbc.experiment import encode
from pbc.materials.experiments import stress_strain_measurements as lab

MODULE = "pbc.materials.experiments.stress_strain_measurements"
PAGE = "materials/05-stress-strain-measurements"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("stress_strain_measurements")
    return directory, run_entry_point(MODULE, directory)


@pytest.fixture(scope="module")
def experiment():
    return lab.run()


@pytest.fixture(scope="module")
def test_r01():
    return lab.load_test()


def _number(found: dict, name: str) -> float:
    return float(found["numbers"][name])


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_series_carries_the_status_of_the_card(test_r01):
    series = stress_strain_series(test_r01)
    assert series.artifact == "processed-measured"
    assert series.status == "processed"
    assert series.x_unit == "mm/mm" and series.y_unit == "MPa"
    assert series.sigma is None  # the record gives no uncertainty per point


def test_the_fit_yield_and_loop_are_the_dossiers(test_r01):
    # Two implementations, the lab's through pbc.materials.stress_strain
    # and the reference figure's of the dossier, give the same numbers.
    theirs = nist_numisheet.load(SAMPLES_DIR / lab.DATASET)
    ours_fit = lab.fit_modulus(test_r01)
    their_fit = nist_numisheet.elastic_fit(theirs)
    np.testing.assert_allclose(ours_fit.params, their_fit.params, rtol=1e-9)
    np.testing.assert_allclose(ours_fit.stderr, their_fit.stderr, rtol=1e-6)
    assert lab.offset_yields(test_r01, ours_fit)[-1] == pytest.approx(
        nist_numisheet.offset_yield(theirs, their_fit), rel=1e-12
    )
    cycle = lab.loop(test_r01)
    reference = nist_numisheet.loop(theirs)
    assert (cycle["start"], cycle["end"]) == (reference.start, reference.end)
    assert cycle["work"] == pytest.approx(reference.work, rel=1e-12)
    assert cycle["closing"] == pytest.approx(reference.closing, rel=1e-12)
    assert lab.WINDOWS == nist_numisheet.WINDOWS


def test_the_landmarks_are_those_of_the_observational_claim(results):
    _, found = results
    # The dossier: 991.3 MPa at e = 0.0575, hold end 970.3 MPa, -1006.6 MPa,
    # necking at 981.2 MPa and e = 0.0910, fracture at e = 0.1771.
    assert found["numbers"]["peak-stress"] == "991"
    assert found["numbers"]["peak-strain"] == "5.75"
    assert found["numbers"]["hold-stress"] == "970"
    assert found["numbers"]["min-stress"] == "-1007"
    assert found["numbers"]["neck-stress"] == "981"
    assert found["numbers"]["neck-strain"] == "9.1"
    assert found["numbers"]["fracture-strain"] == "17.7"
    assert found["numbers"]["rows"] == "1607"
    assert _number(found, "strain-noise") == pytest.approx(25, abs=1)


def test_the_modulus_and_its_comparison_with_the_model_are_those_of_the_claims(
    results,
):
    _, found = results
    assert _number(found, "e-fit") == pytest.approx(196.3, abs=0.05)
    assert _number(found, "e-err") == pytest.approx(1.1, abs=0.05)
    assert _number(found, "s0") == pytest.approx(7.4, abs=0.05)
    assert found["numbers"]["fit-warnings"] == "none"
    # The scatter in the window is the strain noise times E, to 15 %, as
    # the page says.
    assert _number(found, "rms") == pytest.approx(
        _number(found, "noise-times-e"), rel=0.15
    )
    # The model's 200 GPa: above the fit by a few standard errors, a larger
    # rms in the window than the fitted line.
    assert _number(found, "model-e") == 200
    assert 2 < _number(found, "model-sigmas") < 5
    assert _number(found, "model-rms") > _number(found, "rms")


def test_the_newey_west_error_follows_the_true_scatter_of_the_slope():
    # Many lines with noise of known correlation: the actual scatter of the
    # fitted slope against the ordinary error and the lagged one.
    rng = np.random.default_rng(421)
    x = np.linspace(0.0, 1.0, 84)

    def errors(phi: float) -> tuple[float, float, float]:
        slopes, ordinary, lagged = [], [], []
        for _ in range(400):
            noise = np.zeros(x.size)
            noise[0] = rng.normal()
            for i in range(1, x.size):
                noise[i] = phi * noise[i - 1] + rng.normal()
            y = 3 * x + noise
            fit = lab.fit_curve(
                lambda t, a, b: a * t + b, x, y, [1.0, 0.0], names=("a", "b")
            )
            slopes.append(fit.value("a"))
            ordinary.append(float(fit.stderr[0]))
            lagged.append(lab.newey_west_slope_error(x, y, lab.CORRELATION_LAGS))
        return float(np.std(slopes)), float(np.mean(ordinary)), float(np.mean(lagged))

    # Independent noise: both estimates agree with the scatter, the lagged
    # one about a tenth low with 84 points, as the page says.
    actual, ordinary, lagged = errors(0.0)
    assert ordinary == pytest.approx(actual, rel=0.15)
    assert lagged == pytest.approx(actual, rel=0.25)
    assert 0.8 * ordinary < lagged < 0.95 * ordinary
    # Positively correlated noise: the ordinary error falls short of the
    # scatter, and the lagged one is larger and closer to it.
    actual, ordinary, lagged = errors(0.6)
    assert ordinary < 0.7 * actual
    assert ordinary < lagged
    assert abs(lagged - actual) < abs(ordinary - actual)


def test_the_residuals_of_the_fit_show_no_correlation_that_shrinks_its_error(results):
    _, found = results
    rows = found["tables"]["residual-dependence"]["rows"]
    rho = [float(row[2]) for row in rows]
    band = _number(found, "rho-band")
    assert len(rho) == lab.CORRELATION_LAGS == 8
    assert _number(found, "correlation-seconds") == 2
    # Lag 1 within the noise, no positive autocorrelation outside the band,
    # the largest in size negative, as the claim says.
    assert abs(_number(found, "rho1")) < band
    assert _number(found, "rho1") == pytest.approx(rho[0], abs=0.005)
    assert max(rho) < band
    assert _number(found, "rho-max-positive") == pytest.approx(max(rho), abs=0.005)
    largest = max(rho, key=abs)
    assert largest < 0
    assert _number(found, "rho-max-abs") == pytest.approx(abs(largest), abs=0.005)
    # The error allowing for correlation is not larger than the ordinary one.
    assert _number(found, "e-err-correlated") <= _number(found, "e-err")


def test_the_sensitivity_table_brackets_the_model_as_the_page_says(results):
    _, found = results
    rows = found["tables"]["modulus-sensitivity"]["rows"]
    windows = [float(row[2]) for row in rows[:-1]]
    origin = float(rows[-1][2])
    standard_errors = [float(row[3]) for row in rows]
    model = _number(found, "model-e")
    # Inside the range of all the choices, outside the window fits alone.
    assert min(windows) < model < origin
    assert max(windows) < model
    # The spread is several times the standard error of any one fit.
    assert (origin - min(windows)) > 3 * max(standard_errors)
    # Higher windows give lower moduli.
    assert windows[-1] == min(windows)


def test_the_curve_leaves_the_line_gradually(results, test_r01):
    _, found = results
    rows = found["tables"]["offsets"]["rows"]
    stresses = [float(row[2]) for row in rows]
    assert stresses == sorted(stresses) and len(set(stresses)) == len(stresses)
    assert _number(found, "yield") == pytest.approx(775, abs=1)
    assert _number(found, "yield-small") == pytest.approx(542, abs=1)
    # The smallest offset is several times the strain noise.
    assert float(rows[0][1]) > 5
    # Above the window the residuals leave the noise (the page: the line
    # holds at least to the top of the window, about half the yield).
    result = lab.fit_modulus(test_r01)
    e, s = lab.first_loading(test_r01)
    residual = s - result.value("E") * 1e3 * e - result.value("S0")
    band = (s > 500) & (s < 650)
    assert np.mean(residual[band]) < -5 * _number(found, "rms")
    assert lab.WINDOW[1] / _number(found, "yield") == pytest.approx(0.5, abs=0.05)


def test_the_unloading_is_not_elastic(results):
    _, found = results
    assert _number(found, "recovered") == pytest.approx(6.82, abs=0.01)
    assert _number(found, "predicted") == pytest.approx(4.94, abs=0.01)
    assert _number(found, "recovered-ratio") > 1.3
    assert _number(found, "chord") == pytest.approx(142, abs=1)
    # Reverse yield barely past zero stress: far less compressive than the
    # tensile yield and than the most compressive stress.
    reverse = _number(found, "reverse-yield")
    assert -100 < reverse < 0
    assert abs(reverse) < 0.1 * _number(found, "yield")
    assert _number(found, "reverse-drop") == pytest.approx(
        _number(found, "hold-stress") - reverse, abs=1
    )


def test_the_loop_and_the_ellipse_check(results, test_r01):
    _, found = results
    assert _number(found, "loop-work") == pytest.approx(75.8, abs=0.05)
    assert _number(found, "loop-closing") == pytest.approx(-0.1, abs=0.05)
    cycle = lab.loop(test_r01)
    # Clockwise and simple: the integral is the shoelace area.
    assert cycle["work"] == pytest.approx(cycle["shoelace"], rel=1e-9)
    assert _number(found, "ellipse-ratio") == pytest.approx(4.0, abs=0.05)


def test_the_true_stress_at_the_neck_is_nists_column(test_r01):
    neck = nist_numisheet.reload_maximum(test_r01)
    true_e, true_s = lab.neck_true_stress(test_r01)
    assert true_e == pytest.approx(test_r01.true_strain[neck], abs=1e-12)
    assert true_s == pytest.approx(test_r01.true_stress[neck], rel=1e-9)


@pytest.mark.parametrize("label", sorted(lab.run().figures))
def test_every_figure_is_the_same_bytes_on_every_draw(experiment, label):
    # The page's figure must be regenerated byte for byte. A straight line
    # drawn through a hundred collinear points made fig-unloading come out
    # in one of two rasters, about one draw in five; twelve draws find that
    # nineteen times in twenty.
    drawings = {encode(experiment.figures[label]) for _ in range(12)}
    assert len(drawings) == 1


def test_every_dataset_figure_declares_its_provenance(experiment):
    # Issues #524, #531: every figure of the test states its status and
    # credit at its caption and in its PNG, from the card; the stress-strain
    # path is a measurement alone.
    assert set(experiment.provenance) == set(dataset_figures(PAGE))
    assert experiment.provenance["fig-stress-strain"] == lab.STRESS_STRAIN
    assert lab.STRESS_STRAIN.combines == ()


@pytest.mark.parametrize("label", sorted(dataset_figures(PAGE)))
def test_each_dataset_figure_states_one_status_and_carries_its_provenance(
    experiment, label
):
    assert_cell_declared(
        experiment, PAGE, label, residuals=label == "fig-elastic-regime"
    )


@pytest.mark.parametrize("label", sorted(lab.run().figures))
def test_every_figure_is_processed_measurement_and_follows_the_conventions(
    experiment, label
):
    figure = experiment.figures[label]()
    try:
        residuals = label == "fig-elastic-regime"
        # Issues #524, #531: every figure is declared; it states its status
        # at the caption and in its PNG, and its legend entries carry roles,
        # not status words.
        assert_declared(experiment, label, figure, "processed", residuals)
        for ax in figure.axes:
            handles, labels = ax.get_legend_handles_labels()
            for handle, text in zip(handles, labels, strict=True):
                assert "[" not in text, (label, text)
                if text.startswith("measured"):
                    # The measurement, or its residual against a model.
                    expected = (
                        RESIDUAL if " minus " in text or "behind" in text else None
                    )
                    assert role_of(handle) == (expected or "processed"), (label, text)
                if "Hooke" in text or "elastic unloading," in text or "shifted" in text:
                    assert role_of(handle) == "simulated", (label, text)
    finally:
        plt.close(figure)


def test_no_printed_output_is_a_block_of_numbers(experiment):
    for name, text in experiment.outputs.items():
        assert not is_numeric_console_block(text), name


def test_the_figures_leave_room_in_the_payload_budget_of_the_page(results):
    directory, _ = results
    assert_figures_within_bound("stress_strain_measurements", directory)


def test_a_chord_that_ends_earlier_is_steeper():
    # The self-check (Issue #794): at half the stress the chord is steeper than
    # at zero, and both are less steep than the fitted line.
    test = lab.load_test()
    seg = lab.segments(test)
    rows = slice(seg.hold_end, seg.compression + 1)
    e, s = test.strain[rows], test.stress[rows]

    def chord(stress):
        k = int(np.argmax(s < stress))
        return (s[0] - s[k]) / (e[0] - e[k]) / 1e3

    assert 140 < chord(0) < chord(s[0] / 2) - 10 < 196


def test_no_figure_names_a_lesson_by_its_slot(experiment):
    # BR-V-03 (Issue #794).
    for label, draw in experiment.figures.items():
        figure = draw()
        try:
            texts = [t.get_text() for t in figure.findobj(Text)]
            assert not re.search(r"\bMAT\d\b", " ".join(texts)), label
        finally:
            plt.close(figure)
