"""The figures of measured data drawn for the phone (Issue #783, F160 rows
FLUIDS-G8 and MAT-G5): the shared column of panels and the legend under it,
and the width, the text, the contrast and the labels of every figure of
``DATA_FIGURES``."""

import inspect

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.collections import PathCollection
from matplotlib.text import Text

from pbc.authoring.design import CONTROL_CONTRAST
from pbc.data.figure_provenance import (
    CREDIT_GID,
    RESIDUAL,
    FigureProvenance,
    check_roles,
    role,
)
from pbc.data.plotting import COLOURS, check_figure, data_panels, legend_below
from pbc.experiment import encode
from pbc.figure_audit import (
    DATA_FIGURES,
    label_collisions,
    measure,
    rollout_figures,
)
from pbc.figure_language import MIN_TEXT, WIDTH, figure_style, finish

# CSS px: the project's phone floor for the language at 375 px, and the
# owner's floor at 320 px (test_figure_language.py derives both).
AT_375 = 11.0
AT_320 = 9.0


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


@pytest.fixture(scope="module")
def drawings():
    return {(m, label): draw for m, label, draw in rollout_figures(DATA_FIGURES)}


@pytest.mark.parametrize("key", DATA_FIGURES, ids=lambda key: key[1])
def test_a_data_figure_is_legible_on_a_phone(drawings, key):
    draw = drawings[key]
    audit = measure(draw)
    assert audit.smallest_text >= MIN_TEXT
    assert audit.smallest_phone_px >= AT_375
    assert audit.smallest_small_phone_px >= AT_320
    # An image alone, such as a spectrogram, draws no line.
    if audit.least_line_contrast is not None:
        assert audit.least_line_contrast >= CONTROL_CONTRAST
    figure = draw()
    assert figure.get_figwidth() == WIDTH
    # One column: every panel starts at the same place and none is beside another.
    columns = {ax.get_subplotspec().colspan.start for ax in figure.axes}
    assert columns == {0}
    assert all(ax.get_subplotspec().get_gridspec().ncols == 1 for ax in figure.axes)
    assert label_collisions(figure) == []


# Points inside a panel's range of x and outside its range of y, by figure,
# panel, and the start of the series' name, with the most there may be. Every
# other point of a data figure is in view.
CUT = {
    # The Gaussian falls through the floor of a logarithmic axis.
    ("fig-steps", 0, "Gaussian of the same rms"): 100,
    # Single cadences of 4,819 above 1.002, cut on the published page as well.
    ("fig-transit-fit", 0, "cadences, normalised"): 4,
    # The catalogue writes an inward pull of the gas as a negative speed.
    ("fig-mass-models", 0, "gas (SPARC)"): 6,
    # The first rows, before the load, a little below zero stress.
    ("fig-elastic-regime", 0, "measured first tension"): 2,
    # The panel keeps the start of the lag; fig-stress-strain shows the rest.
    ("fig-unloading", 1, ""): 249,
    # The dark rings of one disk fall through the floor of a logarithmic axis.
    ("fig-halo-model", 0, "one disk of the mean diameter (Airy)"): 14,
    # The circles of the chart's own grid, of which the panel shows the centre.
    ("fig-smith-chart", 0, ""): 165,
    # The enlarged part keeps the starts of the sweeps; the panel above shows all.
    ("fig-smith-chart", 1, ""): 32,
    ("fig-smith-chart", 1, "fitted T networks"): 20,
    # Roshko's fit below Re = 62, away from the measurements; so before C3 too.
    ("fig-strouhal", 0, "Roshko, stable"): 6,
}


def _cut(figure, label):
    """The number of points of each series outside its panel's range of y; of
    the series without a name, the largest number."""
    found = {}
    for index, ax in enumerate(figure.axes):
        series = [
            (line.get_label(), *line.get_data(orig=False))
            for line in ax.lines
            if line.get_transform().contains_branch(ax.transData)
        ]
        series += [
            (dots.get_label(), *np.ma.filled(dots.get_offsets().astype(float)).T)
            for dots in ax.collections
            if isinstance(dots, PathCollection)
        ]
        left, right = sorted(ax.get_xlim())
        low, high = sorted(ax.get_ylim())
        for name, x, y in series:
            x, y = np.asarray(x, float), np.asarray(y, float)
            if len(x) <= 2:  # a guide, or a line drawn from its two ends
                continue
            out = (x >= left) & (x <= right) & ((y < low) | (y > high))
            if out.any():
                name = "" if name.startswith("_") else name
                key = label, index, name
                found[key] = max(found.get(key, 0), int(out.sum()))
    return found


@pytest.mark.parametrize("key", DATA_FIGURES, ids=lambda key: key[1])
def test_the_limits_of_a_data_figure_keep_its_points_in_view(drawings, key):
    for (label, panel, name), count in _cut(drawings[key](), key[1]).items():
        most = [
            allowed
            for (figure, index, start), allowed in CUT.items()
            if (figure, index) == (label, panel)
            and (name.startswith(start) if start else not name)
        ]
        assert most, f"{label}, panel {panel}, {name!r}: {count} points cut"
        assert count <= most[0]


@pytest.mark.parametrize("key", DATA_FIGURES, ids=lambda key: key[1])
def test_a_data_figure_is_drawn_with_the_shared_helpers(drawings, key):
    draw = drawings[key]
    source = inspect.getsource(getattr(draw, "func", draw))
    for used in ("figure_style()", "data_panels(", "finish(fig"):
        assert used in source
    assert "fontsize" not in source


PROVENANCE = FigureProvenance(
    status="processed",
    dataset="nist-srm660c-lab6",
    artifact="processed-measured",
    combines=("simulated",),
    processing="A test figure.",
)


def _two_panels(*, legend: bool = True, other: str = "--"):
    x = np.linspace(0, 1, 5)
    with figure_style():
        fig, (top, bottom) = data_panels(2.2, 2.2, legend=2)
        for ax, style in ((top, "--"), (bottom, other)):
            (points,) = ax.plot(x, x, "o", color=COLOURS[0], label="measured")
            role(points, "processed")
            (line,) = ax.plot(x, x, style, color=COLOURS[1], label="model")
            role(line, "simulated")
            ax.set_xlabel("time [s]")
            ax.set_ylabel("height [m]")
            ax.set_title("a panel")
        if legend:
            legend_below(fig, (top, bottom))
    return finish(fig)


def test_one_legend_below_names_each_series_of_every_panel_once():
    fig = _two_panels()
    (legend,) = fig.legends
    assert [t.get_text() for t in legend.get_texts()] == ["measured", "model"]
    assert check_figure(fig, declared="processed") == []
    assert check_roles(fig, PROVENANCE) == []
    assert min(t.get_fontsize() for t in fig.findobj(Text)) >= MIN_TEXT


def test_the_saved_legend_stays_clear_of_the_credit_line():
    # The tight crop of the saved PNG redraws the figure in a larger box, so
    # the places are read while it is saved, not from the figure before it.
    placed = {}

    def draw():
        fig = _two_panels()
        (legend,) = fig.legends
        drawn = legend.draw

        def record(renderer):
            drawn(renderer)
            # The last draw is the one that is written, with its credit.
            for credit in [t for t in fig.texts if t.get_gid() == CREDIT_GID]:
                placed["legend"] = legend.get_window_extent(renderer)
                placed["credit"] = credit.get_window_extent(renderer)
                placed["panel"] = fig.axes[-1].get_tightbbox(renderer)

        legend.draw = record
        return fig

    encode(draw, credit="Visualization: Physics by Construction · Data: " + "x " * 60)
    assert placed["credit"].y1 <= placed["legend"].y0
    assert placed["legend"].y1 <= placed["panel"].y0


def test_a_panel_without_a_legend_is_still_reported():
    fig = _two_panels(legend=False)
    problems = check_figure(fig, declared="processed")
    assert problems == [
        "panel 1: several series and no legend",
        "panel 2: several series and no legend",
    ]
    assert len(check_roles(fig, PROVENANCE)) == 2


def test_a_figure_legend_that_misses_a_series_is_reported():
    fig = _two_panels()
    (extra,) = fig.axes[1].plot([0, 1], [1, 0], ":", label="another model")
    role(extra, "simulated")
    assert check_figure(fig, declared="processed") == [
        "panel 2: several series and no legend"
    ]
    assert any("another model" in p for p in check_roles(fig, PROVENANCE))


def test_one_legend_entry_has_one_meaning_in_every_panel():
    # The same name for a dashed line above and a dotted one below.
    assert any(
        "'model' stands for 2 kinds" in p
        for p in check_roles(_two_panels(other=":"), PROVENANCE)
    )
    fig = _two_panels()
    fig.legends[0].get_texts()[1].set_text("something else")
    problems = check_roles(fig, PROVENANCE)
    assert any("'something else' stands for 0 kinds" in p for p in problems)


def _shared_name(draw_upper, draw_lower):
    """Two panels whose series share the name "measured", one legend below."""
    x = np.linspace(0, 1, 5)
    with figure_style():
        fig, (top, bottom) = data_panels(2.2, 2.2, legend=1)
        role(draw_upper(top, x), "processed")
        role(draw_lower(bottom, x), "processed")
        legend_below(fig, (top, bottom))
    return finish(fig)


def _points(**look):
    look = {"marker": "o", "color": COLOURS[0], "ls": "", **look}
    return lambda ax, x: ax.plot(x, x, label="measured", **look)[0]


def _bars(**look):
    look = {"fmt": "o", "color": COLOURS[0], **look}
    return lambda ax, x: ax.errorbar(x, x, yerr=0.1, label="measured", **look)


def _scatter(**look):
    look = {"marker": "o", "color": COLOURS[0], **look}
    return lambda ax, x: ax.scatter(x, x, label="measured", **look)


def _band(**look):
    look = {"color": COLOURS[0], **look}
    return lambda ax, x: ax.fill_between(x, x - 0.1, x, label="measured", **look)


MEASURED_ONLY = FigureProvenance(
    status="processed",
    dataset="nist-srm660c-lab6",
    artifact="processed-measured",
    processing="A test figure.",
)


@pytest.mark.parametrize(
    ("series", "other"),
    [
        (_points, {"color": COLOURS[1]}),
        (_points, {"marker": "s"}),
        (_points, {"mfc": "none"}),
        (_bars, {"color": COLOURS[1]}),
        (_bars, {"fmt": "s"}),
        (_scatter, {"color": COLOURS[1]}),
        (_scatter, {"marker": "s"}),
        (_band, {"color": COLOURS[1]}),
    ],
)
def test_a_shared_name_with_another_colour_or_marker_is_reported(series, other):
    # The legend shows the first series only: the second would be misread.
    problems = check_roles(_shared_name(series(), series(**other)), MEASURED_ONLY)
    assert problems == [
        "the figure's legend entry 'measured' stands for 2 kinds of series, not one"
    ]


@pytest.mark.parametrize("series", [_points, _bars, _scatter, _band])
def test_a_shared_name_that_looks_the_same_is_one_entry(series):
    # Another size of the marker, or other data, is the same series to a reader.
    def lower(ax, x):
        return series()(ax, 2 * x + 1)

    assert check_roles(_shared_name(series(), lower), MEASURED_ONLY) == []


def test_a_short_panel_has_few_ticks_and_a_figure_needs_a_panel():
    with figure_style():
        fig, (high, low) = data_panels(2.2, 1.25)
        for ax in (high, low):
            ax.plot([0, 1], [-11, 11])
        finish(fig)
        fig.canvas.draw()
    assert fig.get_size_inches() == pytest.approx((WIDTH, 3.45))
    shown = [t for t in low.get_yticks() if -11 <= t <= 11]
    assert len(shown) <= 4 < len(high.get_yticks())
    with pytest.raises(ValueError, match="at least one panel"):
        data_panels()


def test_a_residual_panel_below_its_own_needs_no_second_label():
    with figure_style():
        fig, (top, rest) = data_panels(2.2, 1.25)
        rest.sharex(top)
        (points,) = top.plot([0, 1], [0, 1], "o")
        role(points, "processed")
        (line,) = rest.plot([0, 1], [0.1, 0.0], "o")
        role(line, RESIDUAL)
        top.set_ylabel("height [m]")
        rest.set_ylabel("residual [m]")
        rest.set_xlabel("time [s]")
        for ax in (top, rest):
            ax.set_title("a panel")
    assert check_figure(finish(fig), residuals=True, declared="processed") == []
