"""No label lies on data, a line, or another label in the figures of Issues
#774 (F160 book read, BR-V-04), #782 and #791 to #795, measured on
the drawing. The tsunami map and the routes of the autonomous lab are measured
in the tests of their lessons, which have their experiments at hand."""

from collections.abc import Callable
from functools import partial

import matplotlib.pyplot as plt
import pytest
from matplotlib.figure import Figure

from pbc.astrophysics.experiments import cosmic_expansion, gravitational_wave_chirp
from pbc.electromagnetism.experiments import (
    faradays_law_and_induction,
    maxwells_equations_and_fdtd,
    measurement_quality,
    rlc_circuits_and_resonance,
)
from pbc.experiment import Experiment
from pbc.figure_audit import label_collisions, measure
from pbc.figure_language import MIN_TEXT, figure_style, reference_slope
from pbc.fluids.experiments import (
    advection_and_diffusion,
    navier_stokes_fundamentals,
    particle_based_fluid_simulation,
    shallow_water_equations,
)
from pbc.materials.experiments import crystal_lattices_and_phonons
from pbc.mechanics.experiments import (
    agent_experiment,
    checkable_reports_and_research_memory,
    discrepancies_and_follow_up_experiments,
    from_question_to_research_plan,
    harmonic_oscillator,
    interactive_discovery_benchmarks,
    numerical_integrators,
    rotational_motion,
    scientific_review,
    verifying_scientific_code,
)
from pbc.thermodynamics.experiments import (
    molecular_dynamics,
    thermal_engineering_of_an_ai_accelerator,
)
from pbc.waves.experiments import refraction_and_snells_law, wave_equation


def convergence() -> Figure:
    errors = numerical_integrators.error_orders(Experiment())
    return numerical_integrators.draw_integrators_convergence(errors)


def noise_and_length() -> Figure:
    rows = measurement_quality.noise_and_length()
    return measurement_quality.draw_noise_and_length(rows)


def drawn_world() -> Figure:
    world = interactive_discovery_benchmarks.drawn_world(Experiment())
    return interactive_discovery_benchmarks.draw_drawn_world(*world)


def distances() -> Figure:
    return cosmic_expansion.draw_distances(cosmic_expansion.distances(Experiment()))


def corrections() -> Figure:
    return gravitational_wave_chirp.run().figures["fig-corrections"]()


# The diagrams in one column (``pbc.authoring.diagrams.column``).
COLUMNS: dict[str, Callable[[], Figure]] = {
    "fig-investigation-roles": scientific_review.draw_investigation_roles,
    "fig-follow-up-chain": (
        discrepancies_and_follow_up_experiments.draw_follow_up_chain
    ),
    "fig-report-trace": checkable_reports_and_research_memory.draw_report_trace,
}

FIGURES: dict[str, Callable[[], Figure]] = {
    "fig-oscillator-energy-ellipse": harmonic_oscillator.draw_oscillator_energy_ellipse,
    "fig-integrators-convergence": convergence,
    "fig-plan-stages": from_question_to_research_plan.draw_plan_stages,
    "fig-noise-and-length": noise_and_length,
    "fig-bench-setup": measurement_quality.draw_bench_setup,
    "fig-replay-check": agent_experiment.draw_replay_check,
    "fig-drawn-world": drawn_world,
    "fig-precession-vectors": rotational_motion.draw_precession_vectors,
    "fig-potential": molecular_dynamics.draw_potential,
    "fig-package": thermal_engineering_of_an_ai_accelerator.draw_package,
    "fig-string-element": wave_equation.draw_string_element,
    "fig-least-time-path": refraction_and_snells_law.draw_least_time_path,
    "fig-swept-strip": faradays_law_and_induction.draw_swept_strip,
    "fig-yee-grid": maxwells_equations_and_fdtd.draw_yee_grid,
    "fig-series-circuit": rlc_circuits_and_resonance.draw_series_circuit,
    "fig-driven-convergence": verifying_scientific_code.draw_driven_convergence,
    "fig-front": advection_and_diffusion.draw_front,
    "fig-face-reconstruction": shallow_water_equations.draw_face_reconstruction,
    "fig-staggered-cell": navier_stokes_fundamentals.draw_staggered_cell,
    "fig-kernel-neighbours": particle_based_fluid_simulation.draw_kernel_neighbours,
    "fig-distances": distances,
    "fig-corrections": corrections,
    "fig-cells": crystal_lattices_and_phonons.draw_cells,
}


def slope(order: float, above: bool = False) -> Figure:
    """A reference line of slope ``order``, with its label, and nothing else."""
    with figure_style():
        fig, ax = plt.subplots()
        reference_slope(ax, [1.0, 2.0, 4.0, 8.0, 16.0], 1.0, order, label_above=above)
    return fig


FIGURES |= COLUMNS
FIGURES |= {f"slope {order}": partial(slope, order) for order in (4, 1, -0.5, -2)}
FIGURES |= {f"slope {order}, above": partial(slope, order, True) for order in (1, -2)}


@pytest.mark.parametrize("label", FIGURES)
def test_no_label_of_the_figure_lies_on_anything(label):
    figure = FIGURES[label]()
    try:
        assert label_collisions(figure) == []
    finally:
        plt.close(figure)


@pytest.mark.parametrize("label", COLUMNS)
def test_a_diagram_in_one_column_is_legible_on_a_phone(label):
    audit = measure(COLUMNS[label])
    assert audit.smallest_text >= MIN_TEXT
    assert audit.smallest_phone_px >= 11.0


def test_the_measurement_finds_a_label_on_a_line_a_marker_and_a_label():
    fig, ax = plt.subplots()
    ax.set_axis_off()
    ax.plot([0, 1], [0.2, 0.2])
    ax.plot([0.5], [0.8], "o")
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.text(0.1, 0.2, "on the line", va="center")
    ax.text(0.5, 0.8, "on the marker", ha="center", va="center")
    ax.text(0.1, 0.5, "one label")
    ax.text(0.12, 0.5, "another")
    ax.text(0.7, 0.5, "clear")
    try:
        assert label_collisions(fig) == [
            "'on the line' lies on a line or on data",
            "'on the marker' lies on a line or on data",
            "'one label' lies on 'another'",
        ]
    finally:
        plt.close(fig)


@pytest.mark.parametrize(
    "label",
    [
        "fig-face-reconstruction",
        "fig-staggered-cell",
        "fig-kernel-neighbours",
        "fig-cells",
    ],
)
def test_the_type_of_a_sketch_is_legible_on_a_phone(label):
    audit = measure(FIGURES[label])
    assert audit.smallest_text >= MIN_TEXT
    assert audit.smallest_phone_px >= 11.0  # CSS px at 375 px
