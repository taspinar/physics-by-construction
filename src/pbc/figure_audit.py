"""The audit of a lesson figure at desktop and phone widths (F170).

The figure-language pilot measures its sample figures before and after the
style, with the same code, so that the comparison is a measurement and not an
impression. ``measure(draw)`` draws a figure as the page does
(``pbc.experiment.encode``) and reports what a reader meets: the size of the
file, the width the page shows it at on a desktop and on a phone, the
smallest text at both widths in CSS pixels (the status label and the
credit left out: they are F172's), the legend entries, the line
widths, the markers drawn, the colour maps, and the least contrast of a
stroke: a data line against the white plate, and a stroke of a collection
(an isoline, a line collection) against what lies beneath it, the rendered
field where an image is drawn under it and the plate elsewhere; a stroke
with a casing (a ``Stroke`` path effect beneath it) counts the better of its
colour and its casing's at each sample. Run it as
a program to print the audit of the pilot's samples:

    uv run --locked python -m pbc.figure_audit

``label_collisions(fig)`` finds the labels of a figure that lie on data, on a
line, on the edge of a box, or on another label (Issue #774).

The audit is a tool of the pilot; no lesson imports it.
"""

from __future__ import annotations

import argparse
import importlib
import itertools
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import matplotlib
import numpy as np
from matplotlib.collections import Collection, PolyCollection, QuadMesh
from matplotlib.colors import to_hex
from matplotlib.contour import ContourSet
from matplotlib.figure import Figure
from matplotlib.image import AxesImage
from matplotlib.lines import Line2D
from matplotlib.patheffects import Stroke
from matplotlib.text import Text
from scipy.ndimage import binary_dilation

from pbc.authoring.design import PAGE, contrast_ratio
from pbc.data.plotting import CREDIT_GID, STATUS_GID
from pbc.experiment import FIGURE_SETTINGS, PIXEL_RATIO, encode, png_size

# CSS pixels per point of a figure shown at its natural size: the page shows
# a figure at its dpi (FIGURE_SETTINGS) over the 72 points of an inch.
PIXELS_PER_POINT = FIGURE_SETTINGS["figure.dpi"] / 72
# The width a figure image has on a phone of 375 CSS px: the content column
# measured on a built lesson page (324 px), less the plate's padding (two
# times --pbc-space-2) and its rule (two times 1 px).
PHONE_WIDTH = 324 - 2 * 8 - 2 * 1
# The same on a phone of 320 CSS px, the narrowest the site supports: the
# column is about the viewport less 51 px (F171).
SMALL_PHONE_WIDTH = 320 - 51 - 2 * 8 - 2 * 1
# Wider than any figure: on a desktop the page shows a figure at its
# natural size (measured: half its pixel width, at 1280 CSS px).
DESKTOP_WIDTH = 760

# The clear space a label needs around its ink, in points.
LABEL_CLEARANCE = 1.0
# The resolution of the check, in pixels per inch.
LABEL_DPI = 144
# A difference between two pixels, of 255, that a reader could see.
VISIBLE_DIFFERENCE = 8

# The pilot's samples: the class of figure, the experiment module, and the
# figure's label (docs/authoring.md, "Figure language").
SAMPLES = (
    ("trajectory", "pbc.mechanics.experiments.kepler_orbit", "fig-orbit-four-methods"),
    (
        "multi-series numerical comparison",
        "pbc.mechanics.experiments.kepler_orbit",
        "fig-orbit-thousand",
    ),
    (
        "phase space",
        "pbc.mechanics.experiments.hamiltonian_mechanics",
        "fig-phase-blob",
    ),
    (
        "convergence, log-log",
        "pbc.thermodynamics.experiments.heat_conduction_and_diffusion",
        "fig-heat-convergence",
    ),
    (
        "field",
        "pbc.thermodynamics.experiments.heat_conduction_and_diffusion",
        "fig-plate-temperature",
    ),
    (
        "measured against model, residuals",
        "pbc.electromagnetism.experiments.rlc_circuit_measurements",
        "fig-impedance-fit",
    ),
)


# The figures F171 opted in beyond the samples (list A of its plan, approved
# by the owner on Issue #544): the experiment module and the figure's label.
ROLLOUT = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("astrophysics.experiments.exoplanet_transit", "fig-limb"),
        ("astrophysics.experiments.gravitational_lensing", "fig-light-curves"),
        ("astrophysics.experiments.modified_gravity", "fig-power-law"),
        ("astrophysics.experiments.modified_gravity", "fig-yukawa"),
        ("astrophysics.experiments.special_relativity", "fig-collision"),
        (
            "electromagnetism.experiments.adaptive_phased_array_beam_steering",
            "fig-quantisation",
        ),
        ("electromagnetism.experiments.faradays_law_and_induction", "fig-moving-loop"),
        (
            "electromagnetism.experiments.maxwells_equations_and_fdtd",
            "fig-fdtd-dispersion",
        ),
        (
            "electromagnetism.experiments.maxwells_equations_and_fdtd",
            "fig-pulse-at-interface",
        ),
        (
            "electromagnetism.experiments.rlc_circuits_and_resonance",
            "fig-rlc-resonance",
        ),
        (
            "electromagnetism.experiments.waveguides_and_antenna_basics",
            "fig-cutoff-convergence",
        ),
        ("fluids.experiments.navier_stokes_fundamentals", "fig-energy-budget"),
        (
            "fluids.experiments.vortex_formation_and_flow_around_obstacles",
            "fig-wake-signal",
        ),
        ("materials.experiments.defects_and_material_properties", "fig-msd"),
        ("materials.experiments.electronic_band_structure", "fig-bloch"),
        ("materials.experiments.electronic_band_structure", "fig-counting"),
        ("mechanics.experiments.discovering_differential_equations", "fig-held-out"),
        ("mechanics.experiments.inverse_physics", "fig-residuals"),
        ("mechanics.experiments.rotational_motion", "fig-precession-rate"),
        ("quantum.experiments.open_quantum_systems", "fig-convergence"),
        ("thermodynamics.experiments.entropy_from_ensembles", "fig-entropy-growth"),
        (
            "thermodynamics.experiments.heat_engines_and_thermodynamic_cycles",
            "fig-otto-against-carnot",
        ),
        ("waves.experiments.diffraction_and_imaging", "fig-doublet"),
        ("waves.experiments.diffraction_and_imaging", "fig-fraunhofer-limit"),
        ("waves.experiments.interference_and_resonance", "fig-interference"),
        ("waves.experiments.interference_and_resonance", "fig-resonance"),
        ("waves.experiments.inverse_optics", "fig-fit"),
        ("waves.experiments.refraction_and_snells_law", "fig-interface-pulse"),
    )
)


# Phase 2c (the owner's decisions 7 and 8 on Issue #544): list B with
# direct labels, and the figures of the three tested types (a legend of
# four or more entries, a family of more than five curves, semi-log axes)
# that passed the gate per figure.
ROLLOUT_LIST_B_AND_TYPES = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("astrophysics.experiments.cosmic_expansion", "fig-angular"),
        ("astrophysics.experiments.cosmic_expansion", "fig-distances"),
        ("astrophysics.experiments.cosmic_expansion", "fig-expansion"),
        ("astrophysics.experiments.exoplanet_transit", "fig-impacts"),
        ("astrophysics.experiments.exoplanet_transit", "fig-transit"),
        ("astrophysics.experiments.gravitational_lensing", "fig-deflection"),
        ("astrophysics.experiments.gravitational_lensing", "fig-images"),
        ("astrophysics.experiments.gravitational_wave_chirp", "fig-same-chirp-mass"),
        ("astrophysics.experiments.gravitational_wave_chirp", "fig-waveform"),
        ("astrophysics.experiments.modified_gravity", "fig-rosette"),
        ("astrophysics.experiments.relativistic_orbits", "fig-orbit"),
        ("astrophysics.experiments.relativistic_orbits", "fig-potential"),
        ("astrophysics.experiments.relativistic_orbits", "fig-precession"),
        ("astrophysics.experiments.special_relativity", "fig-limit"),
        ("astrophysics.experiments.special_relativity", "fig-spacetime"),
        ("astrophysics.experiments.three_body_problem", "fig-divergence"),
        ("astrophysics.experiments.three_body_problem", "fig-stability"),
        ("astrophysics.experiments.unknown_physical_worlds", "fig-predictive-test"),
        (
            "electromagnetism.experiments.adaptive_phased_array_beam_steering",
            "fig-grating-lobes",
        ),
        (
            "electromagnetism.experiments.adaptive_phased_array_beam_steering",
            "fig-steered-pattern",
        ),
        (
            "electromagnetism.experiments.adaptive_phased_array_beam_steering",
            "fig-taper-and-null",
        ),
        ("electromagnetism.experiments.charged_particles_in_fields", "fig-drift"),
        (
            "electromagnetism.experiments.maxwells_equations_and_fdtd",
            "fig-fdtd-stability",
        ),
        (
            "electromagnetism.experiments.rlc_circuits_and_resonance",
            "fig-step-response",
        ),
        (
            "electromagnetism.experiments.waveguides_and_antenna_basics",
            "fig-guide-dispersion",
        ),
        ("fluids.experiments.navier_stokes_fundamentals", "fig-ns-convergence"),
        ("fluids.experiments.particle_based_fluid_simulation", "fig-particle-gradient"),
        (
            "fluids.experiments.reconstructing_the_2025_kamchatka_tsunami",
            "fig-tsunami-benchmarks",
        ),
        ("fluids.experiments.shallow_water_equations", "fig-dam-break"),
        (
            "fluids.experiments.shock_waves_and_burgers_equation",
            "fig-burgers-steepening",
        ),
        ("materials.experiments.crystal_lattices_and_phonons", "fig-dispersion"),
        ("materials.experiments.crystal_lattices_and_phonons", "fig-packet"),
        ("materials.experiments.defects_and_material_properties", "fig-free-energy"),
        ("materials.experiments.elasticity_and_deformation", "fig-bar"),
        ("materials.experiments.electronic_band_structure", "fig-bands"),
        ("mechanics.experiments.black_box_force_law", "fig-force-probes"),
        ("mechanics.experiments.counterexample_hunter", "fig-hunt"),
        ("mechanics.experiments.discovering_conservation_laws", "fig-burgers-totals"),
        ("mechanics.experiments.discovering_conservation_laws", "fig-verdicts"),
        (
            "mechanics.experiments.discovering_differential_equations",
            "fig-singular-values",
        ),
        ("mechanics.experiments.discovering_gravity", "fig-transfer"),
        ("mechanics.experiments.discovery_under_noise", "fig-degradation"),
        ("mechanics.experiments.double_pendulum_chaos", "fig-separation"),
        ("mechanics.experiments.equations_from_noisy_trajectories", "fig-step-errors"),
        ("mechanics.experiments.equations_from_noisy_trajectories", "fig-sweep"),
        ("mechanics.experiments.experimental_design_agent", "fig-design"),
        ("mechanics.experiments.hidden_variables", "fig-disambiguation"),
        ("mechanics.experiments.inverse_physics", "fig-profiles"),
        ("mechanics.experiments.many_body_gravitation", "fig-energy-drift"),
        ("mechanics.experiments.many_body_gravitation", "fig-figure-eight"),
        ("mechanics.experiments.many_body_gravitation", "fig-solar-system"),
        ("mechanics.experiments.modified_force_law", "fig-unlearning"),
        ("mechanics.experiments.momentum_and_collisions", "fig-glancing-collision"),
        ("mechanics.experiments.momentum_and_collisions", "fig-head-on-collision"),
        (
            "mechanics.experiments.nonlinear_dynamics_and_bifurcations",
            "fig-critical-slowing",
        ),
        (
            "mechanics.experiments.nonlinear_dynamics_and_bifurcations",
            "fig-hoop-bifurcation",
        ),
        (
            "mechanics.experiments.nonlinear_dynamics_and_bifurcations",
            "fig-limit-cycle",
        ),
        ("mechanics.experiments.symbolic_regression", "fig-noise-sweep"),
        ("mechanics.experiments.symbolic_regression", "fig-pareto"),
        (
            "mechanics.experiments.verifying_scientific_code",
            "fig-verification-convergence",
        ),
        ("quantum.experiments.open_quantum_systems", "fig-bloch-length"),
        ("quantum.experiments.open_quantum_systems", "fig-ramsey"),
        ("quantum.experiments.quantum_harmonic_oscillator", "fig-convergence"),
        ("quantum.experiments.quantum_harmonic_oscillator", "fig-levels"),
        ("quantum.experiments.quantum_tunnelling", "fig-transmission"),
        ("quantum.experiments.quantum_tunnelling", "fig-widths"),
        ("quantum.experiments.schrodinger_equation", "fig-dispersion"),
        ("quantum.experiments.schrodinger_equation", "fig-packet"),
        (
            "thermodynamics.experiments.from_finite_differences_to_finite_elements",
            "fig-annulus-mesh",
        ),
        (
            "thermodynamics.experiments.from_finite_differences_to_finite_elements",
            "fig-fem-convergence",
        ),
        (
            "thermodynamics.experiments.heat_conduction_and_diffusion",
            "fig-lumped-against-slab",
        ),
        (
            "thermodynamics.experiments.heat_conduction_and_diffusion",
            "fig-stability-limit",
        ),
        ("thermodynamics.experiments.molecular_dynamics", "fig-energy-drift"),
        (
            "thermodynamics.experiments.thermal_engineering_of_an_ai_accelerator",
            "fig-package-layout",
        ),
        (
            "thermodynamics.experiments.thermal_engineering_of_an_ai_accelerator",
            "fig-package-refinement",
        ),
        (
            "thermodynamics.experiments.thermal_engineering_of_an_ai_accelerator",
            "fig-package-transient",
        ),
        ("waves.experiments.diffraction_and_imaging", "fig-airy-rayleigh"),
        ("waves.experiments.diffraction_and_imaging", "fig-slits"),
        ("waves.experiments.interference_and_resonance", "fig-modes-spectrum"),
        ("waves.experiments.polarisation_and_maluss_law", "fig-malus"),
        ("waves.experiments.polarisation_and_maluss_law", "fig-polariser-chain"),
        ("waves.experiments.polarisation_and_maluss_law", "fig-wave-plate"),
        ("waves.experiments.refraction_and_snells_law", "fig-fresnel"),
        ("waves.experiments.refraction_and_snells_law", "fig-refraction"),
        ("waves.experiments.sound_and_the_doppler_effect", "fig-doppler"),
        ("waves.experiments.wave_equation", "fig-cfl"),
        ("waves.experiments.wave_equation", "fig-convergence"),
        ("waves.experiments.wave_equation", "fig-pulse-reflections"),
    )
)
ROLLOUT += ROLLOUT_LIST_B_AND_TYPES


# F160, batch B01 (Issue #734): the thermodynamics figures redrawn in the
# figure language with the same values.
ROLLOUT_F160_B01 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("thermodynamics.experiments.particles_in_a_box", "fig-relaxation"),
        ("thermodynamics.experiments.particles_in_a_box", "fig-speeds"),
        ("thermodynamics.experiments.random_walks_and_diffusion", "fig-msd"),
        (
            "thermodynamics.experiments.kinetic_theory_of_gases",
            "fig-speed-distribution",
        ),
        (
            "thermodynamics.experiments.ising_model_and_phase_transitions",
            "fig-ising-magnetisation",
        ),
        (
            "thermodynamics.experiments.ising_model_and_phase_transitions",
            "fig-binder-crossing",
        ),
        ("thermodynamics.experiments.molecular_dynamics", "fig-equipartition"),
        (
            "thermodynamics.experiments.heat_engines_and_thermodynamic_cycles",
            "fig-cycles-pv",
        ),
        (
            "thermodynamics.experiments.thermal_engineering_of_an_ai_accelerator",
            "fig-package-sensitivity",
        ),
        (
            "thermodynamics.experiments.thermal_engineering_of_an_ai_accelerator",
            "fig-package-temperature",
        ),
    )
)
ROLLOUT += ROLLOUT_F160_B01

# F160, batch B04 (Issue #737): the waves figures redrawn in the figure
# language with the same values.
ROLLOUT_F160_B04 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("waves.experiments.interference_and_resonance", "fig-superposition"),
        ("waves.experiments.sound_and_the_doppler_effect", "fig-sweep"),
        ("waves.experiments.inverse_optics", "fig-pulls"),
        ("waves.experiments.inverse_optics", "fig-degeneracy"),
    )
)
ROLLOUT += ROLLOUT_F160_B04

# F160, batch B05 (Issue #738): the electromagnetism figure redrawn in the
# figure language with the same values.
ROLLOUT_F160_B05 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("electromagnetism.experiments.maxwells_equations_and_fdtd", "fig-fdtd-plane"),
    )
)
ROLLOUT += ROLLOUT_F160_B05

# F160, batch B03 (Issue #736): the mechanics figures redrawn in the figure
# language with the same values.
ROLLOUT_F160_B03 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("mechanics.experiments.resonance", "fig-transient"),
        ("mechanics.experiments.resonance", "fig-resonance-curve"),
        ("mechanics.experiments.rotational_motion", "fig-axis-path"),
    )
)
ROLLOUT += ROLLOUT_F160_B03

# F160, batch B06 (Issue #739): the fluid-dynamics figures redrawn in the
# figure language with the same values.
ROLLOUT_F160_B06 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("fluids.experiments.advection_and_diffusion", "fig-advected-pulse"),
        (
            "fluids.experiments.finite_volume_methods_and_conservation_laws",
            "fig-conservative-and-not",
        ),
        ("fluids.experiments.navier_stokes_fundamentals", "fig-projection"),
        (
            "fluids.experiments.vortex_formation_and_flow_around_obstacles",
            "fig-shear-layer",
        ),
        (
            "fluids.experiments.vortex_formation_and_flow_around_obstacles",
            "fig-karman-street",
        ),
        ("fluids.experiments.particle_based_fluid_simulation", "fig-elliptical-drop"),
    )
)
ROLLOUT += ROLLOUT_F160_B06

# F160, batch B07 (Issue #740): the quantum figures redrawn in the figure
# language with the same values. The redrawn histogram and error-bar figures
# of the batch are types outside the rollout.
ROLLOUT_F160_B07 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("quantum.experiments.schrodinger_equation", "fig-convergence"),
        ("quantum.experiments.quantum_tunnelling", "fig-packet"),
    )
)
ROLLOUT += ROLLOUT_F160_B07

# F160, batch B08 (Issue #741): the astrophysics and materials figures
# redrawn in the figure language with the same values.
ROLLOUT_F160_B08 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("astrophysics.experiments.three_body_problem", "fig-pythagorean"),
        ("materials.experiments.elasticity_and_deformation", "fig-plate"),
        ("materials.experiments.defects_and_material_properties", "fig-arrhenius"),
    )
)
ROLLOUT += ROLLOUT_F160_B08

# F160, batch B09 (Issue #742): the reasoning and autonomous-research
# figures redrawn in the figure language with the same values.
ROLLOUT_F160_B09 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        (
            "electromagnetism.experiments.simulators_and_instruments",
            "fig-response-through-the-contract",
        ),
        ("mechanics.experiments.agent_experiment", "fig-agent-evidence"),
        ("mechanics.experiments.scientific_review", "fig-review-evidence"),
        ("mechanics.experiments.automated_analysis_pipelines", "fig-range-sweep"),
        ("mechanics.experiments.automated_analysis_pipelines", "fig-window-sweep"),
    )
)
ROLLOUT += ROLLOUT_F160_B09

# F160, batch C1 (Issue #791): the mechanics and thermodynamics figures
# redrawn in the figure language with the same values, and the new figure of
# the pair potential and its force.
ROLLOUT_F160_C1 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("mechanics.experiments.momentum_and_collisions", "fig-pair-on-a-spring"),
        ("mechanics.experiments.kepler_orbit", "fig-two-bodies"),
        (
            "mechanics.experiments.hamiltonian_mechanics",
            "fig-modified-energy-pendulum",
        ),
        ("mechanics.experiments.lagrangian_mechanics", "fig-planet-orbit"),
        ("thermodynamics.experiments.molecular_dynamics", "fig-potential"),
    )
)
ROLLOUT += ROLLOUT_F160_C1

# Batch C2 of the deferred rows (Issue #792): the older electromagnetism plots
# it redrew.
ROLLOUT_F160_C2 = tuple(
    (f"pbc.electromagnetism.experiments.{module}", label)
    for module, label in (
        ("electric_fields_and_potential", "fig-dipole-field"),
        ("charged_particles_in_fields", "fig-gyration"),
        ("faradays_law_and_induction", "fig-tube"),
        ("waveguides_and_antenna_basics", "fig-guide-field"),
        ("waveguides_and_antenna_basics", "fig-dipole-patterns"),
        ("adaptive_phased_array_beam_steering", "fig-tracking-sequence"),
        ("adaptive_phased_array_beam_steering", "fig-tracking-history"),
    )
)
ROLLOUT += ROLLOUT_F160_C2
# The model figure that batch C3 added (Issue #793). Its three sketches have no
# axes: tests/unit/test_label_collisions.py holds them.
ROLLOUT_F160_C3 = (("pbc.fluids.experiments.advection_and_diffusion", "fig-front"),)
ROLLOUT += ROLLOUT_F160_C3
# The model figure that batch C4 added (Issue #794). Its sketch has no axes:
# tests/unit/test_label_collisions.py holds it.
ROLLOUT_F160_C4 = (
    ("pbc.astrophysics.experiments.gravitational_wave_chirp", "fig-corrections"),
)
ROLLOUT += ROLLOUT_F160_C4
# F160, batch C5 (Issue #795): the figures of the four method paths and of the
# Lean lessons redrawn in the figure language, or with their labels typeset,
# with the same values.
ROLLOUT_F160_C5 = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        (
            "electromagnetism.experiments.autonomous_physics_lab",
            "fig-amplitude-response",
        ),
        (
            "electromagnetism.experiments.autonomous_physics_lab",
            "fig-pilot-discrepancy",
        ),
        ("electromagnetism.experiments.autonomous_physics_lab", "fig-routes"),
        (
            "electromagnetism.experiments.measurement_campaigns",
            "fig-adaptive-against-sweep",
        ),
        ("electromagnetism.experiments.measurement_campaigns", "fig-campaign-steps"),
        ("mechanics.experiments.agent_experiment", "fig-two-routes"),
        ("mechanics.experiments.agent_proposed_proof", "fig-energy-change"),
        (
            "mechanics.experiments.agent_versus_non_agent_baselines",
            "fig-agent-versus-baselines",
        ),
        (
            "mechanics.experiments.agent_versus_non_agent_baselines",
            "fig-knowledge-control",
        ),
        ("mechanics.experiments.automated_analysis_pipelines", "fig-branch-shifts"),
        (
            "mechanics.experiments.checkable_reports_and_research_memory",
            "fig-report-checks",
        ),
        ("mechanics.experiments.chirp_law_proved", "fig-countdown"),
        ("mechanics.experiments.defining_scientific_quality", "fig-probe-information"),
        (
            "mechanics.experiments.discovering_differential_equations",
            "fig-missing-state",
        ),
        (
            "mechanics.experiments.discrepancies_and_follow_up_experiments",
            "fig-ablation-brackets",
        ),
        ("mechanics.experiments.from_question_to_research_plan", "fig-plan-results"),
        (
            "mechanics.experiments.independent_scoring_and_sealed_evaluation",
            "fig-evaluator-scores",
        ),
        (
            "mechanics.experiments.interactive_discovery_benchmarks",
            "fig-benchmark-errors",
        ),
        ("mechanics.experiments.lean_exercises_on_your_machine", "fig-two-sides"),
        ("mechanics.experiments.literature_and_evidence_maps", "fig-retrieval-ranks"),
        ("mechanics.experiments.scientific_agent_testbench", "fig-testbench-per-task"),
    )
)
ROLLOUT += ROLLOUT_F160_C5

# The figures of measured data drawn for the phone (Issue #783, F160 rows
# FLUIDS-G8 and MAT-G5): panels in one column, one legend under them
# (``pbc.data.plotting.data_panels``, ``legend_below``). The batches C1 to C5
# add theirs.
DATA_FIGURES = tuple(
    (f"pbc.{module}", label)
    for module, label in (
        ("materials.experiments.xray_diffraction_lab", "fig-extrapolation"),
        ("materials.experiments.xray_diffraction_lab", "fig-peaks"),
        # Batch C1 (Issue #791).
        ("thermodynamics.experiments.brownian_motion_tracking", "fig-frame"),
        ("thermodynamics.experiments.brownian_motion_tracking", "fig-tracks"),
        ("thermodynamics.experiments.brownian_motion_tracking", "fig-msd"),
        ("thermodynamics.experiments.brownian_motion_tracking", "fig-steps"),
        ("mechanics.experiments.pendulum_measurements", "fig-record"),
        ("mechanics.experiments.pendulum_measurements", "fig-period-amplitude"),
        ("mechanics.experiments.pendulum_measurements", "fig-length"),
        ("mechanics.experiments.pendulum_measurements", "fig-damping"),
        ("mechanics.experiments.gravitational_wave_strain", "fig-calibrated-strain"),
        ("mechanics.experiments.gravitational_wave_strain", "fig-spectrogram"),
        ("mechanics.experiments.gravitational_wave_strain", "fig-measured-vs-model"),
        ("mechanics.experiments.gravitational_wave_strain", "fig-profile"),
        # Batch C2 (Issue #792).
        ("waves.experiments.wave_flume_lab", "fig-records"),
        ("waves.experiments.wave_flume_lab", "fig-arrival"),
        ("waves.experiments.wave_flume_lab", "fig-phase"),
        ("waves.experiments.wave_flume_lab", "fig-waveform"),
        ("waves.experiments.lycopodium_diffraction_lab", "fig-profiles"),
        ("waves.experiments.lycopodium_diffraction_lab", "fig-diameters"),
        ("waves.experiments.lycopodium_diffraction_lab", "fig-halo-model"),
        ("waves.experiments.lycopodium_diffraction_lab", "fig-scaling"),
        ("electromagnetism.experiments.microwave_sparameter_lab", "fig-transmission"),
        ("electromagnetism.experiments.microwave_sparameter_lab", "fig-smith-chart"),
        ("electromagnetism.experiments.microwave_sparameter_lab", "fig-wideband"),
        ("electromagnetism.experiments.rlc_circuit_measurements", "fig-impedance-fit"),
        (
            "electromagnetism.experiments.rlc_circuit_measurements",
            "fig-resonance-detail",
        ),
        # Batch C3 (Issue #793).
        *(
            (f"fluids.experiments.{module}", label)
            for module, labels in (
                (
                    "turbulent_boundary_layer_measurements",
                    (
                        "fig-outer-profiles",
                        "fig-wall-units",
                        "fig-turbulence-intensity",
                    ),
                ),
                (
                    "cylinder_wake_piv_lab",
                    (
                        "fig-wake-keyframes",
                        "fig-vorticity-stencils",
                        "fig-shedding",
                        "fig-strouhal",
                    ),
                ),
                (
                    "reconstructing_the_2025_kamchatka_tsunami",
                    ("fig-tsunami-map", "fig-tsunami-comparison"),
                ),
            )
            for label in labels
        ),
        *(
            (f"quantum.experiments.{module}", label)
            for module, labels in (
                (
                    "quantum_measurement_statistics",
                    ("fig-run", "fig-running-s", "fig-correlators"),
                ),
                (
                    "atomic_spectroscopy",
                    (
                        "fig-spectrum",
                        "fig-balmer-fits",
                        "fig-balmer-fits-blue",
                        "fig-calibration",
                        "fig-rydberg-law",
                    ),
                ),
            )
            for label in labels
        ),
        # Batch C4 (Issue #794).
        ("astrophysics.experiments.exoplanet_light_curves", "fig-light-curve"),
        ("astrophysics.experiments.exoplanet_light_curves", "fig-detrending"),
        ("astrophysics.experiments.exoplanet_light_curves", "fig-transit-fit"),
        ("astrophysics.experiments.exoplanet_light_curves", "fig-mid-times"),
        ("astrophysics.experiments.galaxy_rotation_curves", "fig-curves"),
        ("astrophysics.experiments.galaxy_rotation_curves", "fig-mass-models"),
        ("astrophysics.experiments.galaxy_rotation_curves", "fig-degeneracy"),
        ("materials.experiments.stress_strain_measurements", "fig-stress-strain"),
        ("materials.experiments.stress_strain_measurements", "fig-elastic-regime"),
        ("materials.experiments.stress_strain_measurements", "fig-unloading"),
        ("materials.experiments.xray_diffraction_lab", "fig-pattern"),
        ("materials.experiments.xray_diffraction_lab", "fig-specimens"),
        # Batch C5 (Issue #795).
        ("mechanics.experiments.automated_analysis_pipelines", "fig-flume-record"),
        (
            "electromagnetism.experiments.scientific_research_workspace",
            "fig-firas-spectrum",
        ),
    )
)


@dataclass(frozen=True)
class Audit:
    """What a reader meets in one figure."""

    bytes: int
    natural_width: int  # CSS px
    desktop_scale: float
    phone_scale: float
    smallest_text: float  # pt
    largest_text: float  # pt
    legend_entries: int
    # The most entries of one legend inside an axes; a legend under the plot
    # (a figure legend) is not counted here (F171).
    axes_legend_entries: int
    titles: int
    line_widths: tuple[float, ...]
    markers: int
    colour_maps: tuple[str, ...]
    # The least contrast of a stroke inside the plot, every sample of every
    # stroke counted (None: no stroke).
    least_line_contrast: float | None

    def text_px(self, points: float, scale: float) -> float:
        return points * PIXELS_PER_POINT * scale

    @property
    def smallest_desktop_px(self) -> float:
        return self.text_px(self.smallest_text, self.desktop_scale)

    @property
    def smallest_phone_px(self) -> float:
        return self.text_px(self.smallest_text, self.phone_scale)

    @property
    def smallest_small_phone_px(self) -> float:
        """The smallest text on a phone of 320 CSS px."""
        return self.text_px(
            self.smallest_text, min(1.0, SMALL_PHONE_WIDTH / self.natural_width)
        )


def _texts(fig: Figure) -> list[Text]:
    return [
        t
        for t in fig.findobj(Text)
        if t.get_visible()
        and t.get_text().strip()
        and t.get_figure() is not None
        # The status label and the credit are F172's, not the language's.
        and t.get_gid() not in (STATUS_GID, CREDIT_GID)
    ]


def _beneath(ax, points: np.ndarray, plate: str) -> list[str]:
    """The colour drawn under each of ``points`` (data coordinates): the
    pixel of the topmost image of ``ax`` that holds the point, rendered
    through its colour map, or the plate."""
    found = [plate] * len(points)
    for image in ax.images:
        data = np.asarray(image.get_array())
        rows, columns = data.shape[:2]
        left, right, bottom, top = image.get_extent()
        if image.origin == "upper":
            bottom, top = top, bottom
        for k, (x, y) in enumerate(points):
            u = (x - left) / (right - left)
            v = (y - bottom) / (top - bottom)
            if not (0.0 <= u <= 1.0 and 0.0 <= v <= 1.0):
                continue
            column = min(int(u * columns), columns - 1)
            row = min(int(v * rows), rows - 1)
            found[k] = to_hex(image.to_rgba(data[row, column]))
    return found


# Samples per segment of a stroke: its two ends and three points between.
SAMPLES_PER_SEGMENT = 5


def _casings(collection: Collection) -> list[str]:
    """The colours of the casings of ``collection``: its ``Stroke`` path
    effects that set a colour of their own (Matplotlib keeps their graphics
    settings in ``_gc``)."""
    return [
        to_hex(effect._gc["foreground"])
        for effect in collection.get_path_effects() or []
        if isinstance(effect, Stroke) and "foreground" in effect._gc
    ]


def _stroke_contrasts(ax, collection: Collection, plate: str) -> list[float]:
    """The contrast of the strokes of ``collection`` (an isoline, a line
    collection) against what lies under them, sampled along every segment,
    the ends included; a cased stroke takes, at each sample, the better of
    its colour and its casing's (the casing gives it its edge where the
    field matches its colour). Filled
    areas (a colour mesh, a filled contour, a band) are not strokes."""
    if not collection.get_visible() or isinstance(
        collection, QuadMesh | PolyCollection
    ):
        return []
    if isinstance(collection, ContourSet) and collection.filled:
        return []
    widths = np.atleast_1d(collection.get_linewidth())
    edges = collection.get_edgecolor()
    if len(edges) == 0 or not np.any(widths > 0):
        return []
    to_data = collection.get_transform() - ax.transData
    casings = _casings(collection)
    steps = np.linspace(0.0, 1.0, SAMPLES_PER_SEGMENT)[:, None, None]
    contrasts = []
    for k, path in enumerate(collection.get_paths()):
        if len(path.vertices) == 0 or widths[k % len(widths)] <= 0:
            continue
        stroke = to_hex(edges[k % len(edges)])
        for piece in path.to_polygons(closed_only=False):
            points = to_data.transform(piece)
            if len(points) > 1:
                points = (points[:-1] + steps * (points[1:] - points[:-1])).reshape(
                    -1, 2
                )
            contrasts += [
                max(contrast_ratio(colour, under) for colour in (stroke, *casings))
                for under in _beneath(ax, points, plate)
            ]
    return contrasts


def _inspect(fig: Figure) -> dict:
    fig.canvas.draw()  # creates the tick labels the page shows
    sizes = [t.get_fontsize() for t in _texts(fig)]
    inside = [ax.get_legend() for ax in fig.axes if ax.get_legend() is not None]
    legends = [*inside, *fig.legends]
    lines = [
        line
        for ax in fig.axes
        for line in ax.get_lines()
        if line.get_visible() and len(line.get_xdata()) > 0
    ]
    widths = sorted(
        {
            round(line.get_linewidth(), 2)
            for line in lines
            if line.get_linestyle() != "None"
        }
    )
    markers = sum(
        len(line.get_xdata())
        for line in lines
        if line.get_marker() not in (None, "None", "", " ")
    )
    maps = sorted(
        {
            image.get_cmap().name
            for ax in fig.axes
            for image in [*ax.images, *ax.collections]
            if isinstance(image, AxesImage | QuadMesh)
        }
    )
    plate = PAGE["plate"]
    contrasts = [
        contrast_ratio(to_hex(line.get_color()), plate)
        for line in lines
        if isinstance(line, Line2D)
    ]
    strokes = [
        sample
        for ax in fig.axes
        for collection in ax.collections
        for sample in _stroke_contrasts(ax, collection, plate)
    ]
    contrasts += strokes
    return {
        "smallest_text": min(sizes),
        "largest_text": max(sizes),
        "legend_entries": sum(len(legend.get_texts()) for legend in legends),
        "axes_legend_entries": max(
            (len(legend.get_texts()) for legend in inside), default=0
        ),
        "titles": sum(1 for ax in fig.axes if ax.get_title()),
        "line_widths": tuple(widths),
        "markers": markers,
        "colour_maps": tuple(maps),
        "least_line_contrast": min(contrasts) if contrasts else None,
    }


def measure(draw: Callable[[], Figure]) -> Audit:
    """The audit of the figure ``draw`` returns, drawn as the page draws it."""
    import matplotlib.pyplot as plt

    png = encode(draw)
    width, _ = png_size(png)
    natural = width // PIXEL_RATIO
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        matplotlib.rcParams.update(FIGURE_SETTINGS)
        fig = draw()
        try:
            found = _inspect(fig)
        finally:
            plt.close(fig)
    return Audit(
        bytes=len(png),
        natural_width=natural,
        desktop_scale=min(1.0, DESKTOP_WIDTH / natural),
        phone_scale=min(1.0, PHONE_WIDTH / natural),
        **found,
    )


def _drawing(fig: Figure) -> np.ndarray:
    fig.canvas.draw()
    return np.asarray(fig.canvas.buffer_rgba())[..., :3].astype(int)


def label_collisions(fig: Figure) -> list[str]:
    """What the labels of ``fig`` lie on, one line per collision.

    Measured on the drawing itself: everything under the ink of a label and
    within ``LABEL_CLEARANCE`` of it must have one colour, and the inks of two
    labels stay as far apart. A background box of a label counts as what is
    beneath it. A false-colour field is taken away first, since the labels of
    a map lie on it by design; the lines and markers on the field stay. The
    figure is changed: draw it for the check alone."""
    fig.set_dpi(LABEL_DPI)
    fig.canvas.draw()
    # The layout is the one the reader sees; what is hidden must not move it.
    fig.set_layout_engine("none")
    for ax in fig.axes:
        for image in ax.images:
            image.set_visible(False)
    texts = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
    for text in texts:
        text.set_alpha(0.0)
        text.set_path_effects([])
    beneath = _drawing(fig)

    found, inks = [], []
    for text in texts:
        # In a colour that no figure uses, so that all of its ink is seen.
        colour = text.get_color()
        text.set_alpha(1.0)
        text.set_color("#ff00ff")
        ink = np.abs(_drawing(fig) - beneath).max(axis=-1) > VISIBLE_DIFFERENCE
        text.set_color(colour)
        text.set_alpha(0.0)
        if not ink.any():  # a tick label outside the limits of its axis
            continue
        near = binary_dilation(ink, iterations=round(LABEL_CLEARANCE * LABEL_DPI / 72))
        under = beneath[near]
        if (np.ptp(under, axis=0) > VISIBLE_DIFFERENCE).any():
            found.append(f"{text.get_text()!r} lies on a line or on data")
        inks.append((text.get_text(), near))
    for (one, first), (other, second) in itertools.combinations(inks, 2):
        if (first & second).any():
            found.append(f"{one!r} lies on {other!r}")
    return found


def sample_figures() -> list[tuple[str, str, Callable[[], Figure]]]:
    """The class, the label, and the drawing of every sample figure."""
    runs: dict = {}
    out = []
    for kind, module, label in SAMPLES:
        if module not in runs:
            runs[module] = importlib.import_module(module).run()
        out.append((kind, label, runs[module].figures[label]))
    return out


def rollout_figures(
    figures: tuple[tuple[str, str], ...] = ROLLOUT,
) -> list[tuple[str, str, Callable[[], Figure]]]:
    """The module, the label, and the drawing of every figure of ``figures``,
    those of ``ROLLOUT`` unless others are given."""
    runs: dict = {}
    out = []
    for module, label in figures:
        if module not in runs:
            # A run that sets a style of its own leaves the next one alone.
            with matplotlib.rc_context():
                runs[module] = importlib.import_module(module).run()
        out.append((module, label, runs[module].figures[label]))
    return out


def _contrast(value: float | None) -> str:
    return "no line" if value is None else f"{value:.2f}"


def table(rows: list[tuple[str, str, Audit]]) -> str:
    """The audit as a Markdown table."""
    lines = [
        "| Class | Figure | Bytes | Width (px) | Text (pt) | Smallest text, "
        "desktop / phone (CSS px) | Legend entries | Titles | Line widths | "
        "Markers | Colour maps | Least line contrast |",
        "|---|---|--:|--:|---|---|--:|--:|---|--:|---|--:|",
    ]
    for kind, label, a in rows:
        lines.append(
            f"| {kind} | `{label}` | {a.bytes} | {a.natural_width} | "
            f"{a.smallest_text:g} to {a.largest_text:g} | "
            f"{a.smallest_desktop_px:.1f} / {a.smallest_phone_px:.1f} | "
            f"{a.legend_entries} | {a.titles} | "
            f"{', '.join(f'{w:g}' for w in a.line_widths)} | {a.markers} | "
            f"{', '.join(a.colour_maps) or 'none'} | "
            f"{_contrast(a.least_line_contrast)} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "--write", metavar="DIRECTORY", help="also write every sample as <label>.png"
    )
    args = parser.parse_args(argv)
    figures = sample_figures()
    if args.write:
        directory = Path(args.write)
        directory.mkdir(parents=True, exist_ok=True)
        for _, label, draw in figures:
            (directory / f"{label}.png").write_bytes(encode(draw))
    rows = [(kind, label, measure(draw)) for kind, label, draw in figures]
    print(table(rows))
    total = sum(a.bytes for _, _, a in rows)
    print(f"\nTotal bytes of the samples: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
