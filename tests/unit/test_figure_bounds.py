"""The byte limits of the labs' figures (``tests/support/figure_bounds.py``,
Issue #791)."""

import re

import pytest
from support.figure_bounds import (
    FIGURE_BOUNDS,
    LAB_BYTES,
    assert_figures_within_bound,
    figure_limit,
)
from support.paths import REPO_ROOT

UNIT = REPO_ROOT / "tests" / "unit"


def test_no_limit_is_above_the_share_of_the_labs_or_looser_locally():
    for lab, bound in FIGURE_BOUNDS.items():
        assert bound.local <= bound.linux <= LAB_BYTES, lab


def test_the_platform_chooses_the_limit():
    assert figure_limit("xray_diffraction_lab", "darwin") == 525_000
    assert figure_limit("xray_diffraction_lab", "linux") == 750_000
    assert figure_limit("cylinder_wake_piv_lab", "linux") == 525_000


def test_the_limits_are_those_the_labs_had_before_they_stood_in_one_place():
    # Issue #791 moved the numbers and changed none of them.
    limits = {(lab, bound.local) for lab, bound in FIGURE_BOUNDS.items()}
    stricter = {lab: local for lab, local in limits if local < LAB_BYTES}
    assert stricter == {
        "atomic_spectroscopy": 525_000,
        "brownian_motion_tracking": 552_500,
        "cylinder_wake_piv_lab": 525_000,
        "galaxy_rotation_curves": 525_000,
        "lycopodium_diffraction_lab": 467_500,
        "microwave_sparameter_lab": 525_000,
        "reconstructing_the_2025_kamchatka_tsunami": 525_000,
        "soil_temperature_measurements": 650_000,
        "turbulent_boundary_layer_measurements": 525_000,
        "xray_diffraction_lab": 525_000,
    }
    apart = [lab for lab, (local, linux) in FIGURE_BOUNDS.items() if local != linux]
    assert apart == ["xray_diffraction_lab"]


@pytest.mark.parametrize("lab", sorted(FIGURE_BOUNDS))
def test_every_lab_uses_the_limit_of_its_name(lab):
    source = (UNIT / f"test_{lab}_experiment.py").read_text()
    assert f'assert_figures_within_bound("{lab}", directory)' in source


def test_no_experiment_test_keeps_a_limit_of_its_own():
    for path in UNIT.glob("test_*_experiment.py"):
        assert not re.search(r'glob\("fig-\*\.png"\)', path.read_text()), path.name


def test_figures_at_the_limit_fail_and_a_run_without_figures_fails(tmp_path):
    with pytest.raises(AssertionError, match="no figures"):
        assert_figures_within_bound("xray_diffraction_lab", tmp_path)
    limit = figure_limit("xray_diffraction_lab")
    (tmp_path / "fig-a.png").write_bytes(b"x" * (limit - 1))
    assert_figures_within_bound("xray_diffraction_lab", tmp_path)
    (tmp_path / "fig-b.png").write_bytes(b"x")
    with pytest.raises(AssertionError, match="xray_diffraction_lab"):
        assert_figures_within_bound("xray_diffraction_lab", tmp_path)
