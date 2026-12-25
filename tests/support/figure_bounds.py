"""The bytes the figures of each lab may take together, in one place (Issue
#791, F160): a local build and the Linux build of CI write PNGs of different
sizes, so each lab has a limit for both.

A lesson page transfers at most 3 MB (docs/architecture.md), of which the labs
keep 0.75 MB for their figures. The Linux build has come out up to 17 % larger
than the local one, so a lab may hold itself to less locally, where a figure
is drawn, than in CI; ``local`` is that limit. Most of the stricter labs hold
CI to it as well, some to a number of their own. A limit is not raised to let
a figure pass: a figure that needs more is made smaller, or the owner decides.
"""

import sys
from pathlib import Path
from typing import NamedTuple


class FigureBound(NamedTuple):
    """The limits of a lab's figures together, in bytes; the total stays
    below them."""

    local: int
    linux: int


LAB_BYTES = 750_000
# 70 % of it: 17 % more on Linux still leaves room.
REDUCED = 525_000

FIGURE_BOUNDS = {
    "atomic_spectroscopy": FigureBound(REDUCED, REDUCED),
    "autonomous_physics_lab": FigureBound(LAB_BYTES, LAB_BYTES),
    # 85 % of 650,000, the bound of the soil temperatures.
    "brownian_motion_tracking": FigureBound(552_500, 552_500),
    "cylinder_wake_piv_lab": FigureBound(REDUCED, REDUCED),
    "exoplanet_light_curves": FigureBound(LAB_BYTES, LAB_BYTES),
    "galaxy_rotation_curves": FigureBound(REDUCED, REDUCED),
    # 85 % of 550,000.
    "lycopodium_diffraction_lab": FigureBound(467_500, 467_500),
    "microwave_sparameter_lab": FigureBound(REDUCED, REDUCED),
    "pendulum_measurements": FigureBound(LAB_BYTES, LAB_BYTES),
    "reconstructing_the_2025_kamchatka_tsunami": FigureBound(REDUCED, REDUCED),
    "rlc_circuit_measurements": FigureBound(LAB_BYTES, LAB_BYTES),
    # 669,684 bytes on Linux against 580,399 locally, before its figures
    # were made smaller.
    "soil_temperature_measurements": FigureBound(650_000, 650_000),
    "stress_strain_measurements": FigureBound(LAB_BYTES, LAB_BYTES),
    "turbulent_boundary_layer_measurements": FigureBound(REDUCED, REDUCED),
    "wave_flume_lab": FigureBound(LAB_BYTES, LAB_BYTES),
    # The one lab whose reduced share holds only locally (Issue #783).
    "xray_diffraction_lab": FigureBound(REDUCED, LAB_BYTES),
}


def figure_limit(lab: str, platform: str = sys.platform) -> int:
    """The limit of ``lab`` for a build on ``platform`` (``sys.platform``)."""
    bound = FIGURE_BOUNDS[lab]
    return bound.linux if platform == "linux" else bound.local


def assert_figures_within_bound(lab: str, directory: Path) -> None:
    """The figures that the run of ``lab`` wrote to ``directory`` stay
    together below its limit."""
    figures = sorted(directory.glob("fig-*.png"))
    assert figures, f"no figures in {directory}"
    total = sum(p.stat().st_size for p in figures)
    limit = figure_limit(lab)
    assert total < limit, f"{lab}: {total:,} bytes of figures, limit {limit:,}"
