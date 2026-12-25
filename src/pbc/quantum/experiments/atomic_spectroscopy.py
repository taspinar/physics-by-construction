"""The experiment of the lesson "Atomic spectroscopy lab".

The level model of hydrogen with the reduced mass (``pbc.quantum.hydrogen``),
checked on the grid of the quantum course, against a measured spectrum (the
committed sample of the card ``sdss-balmer-spectrum``): the SDSS co-added
spectrum of a starburst galaxy, with four Balmer lines of hydrogen and nine
forbidden lines of other elements. The experiment fits the lines, reads their
widths, calibrates the redshift on the forbidden lines, infers the Rydberg
constant of hydrogen from the Balmer lines, compares it with the laboratory
value, and checks the assumptions of its uncertainty. Run it as a program to
write the figures and the numbers of the page:

    uv run --locked --no-dev python -m \\
        pbc.quantum.experiments.atomic_spectroscopy out
"""

from functools import partial

import numpy as np
from matplotlib.figure import Figure
from matplotlib.ticker import LogLocator, MaxNLocator

from pbc.data import SAMPLES_DIR
from pbc.data.adapters import sdss_flux_series
from pbc.data.figure_provenance import REFERENCE, RESIDUAL, FigureProvenance, role
from pbc.data.plotting import COLOURS, data_panels, legend_below
from pbc.data.reference.sdss_balmer import (
    BALMER,
    C_KMS,
    DLOGLAM,
    FORBIDDEN,
    ME_OVER_MP,
    R_H,
    R_INF,
    Analysis,
    Spectrum,
    analyse,
    bohr_lab_rydberg,
    good,
    load,
    pipeline_value,
    rydberg,
    sensitivity,
)
from pbc.experiment import Experiment, main
from pbc.figure_language import INK, LINE, MARKER, MUTED, RULE, figure_style, finish
from pbc.quantum.hydrogen import (
    level,
    radial_levels,
    reduced_mass_ratio,
    richardson,
)

DATASET = "sdss-balmer-spectrum"
# region: choices
GRID = {"r_max": 250.0, "n_cells": 10000}  # a_0; h = 0.025 a_0, then h / 2
LEVELS = 6  # n = 1 to 6: the upper levels of the four Balmer lines and below
GAS_TEMPERATURE = 1.0e4  # K, assumed for the thermal width, not measured
# endregion: choices
BOLTZMANN = 1.380649e-23  # J/K
HYDROGEN_MASS = 1.6735575e-27  # kg, the hydrogen atom
# The provenance each figure of the spectrum declares (Issue #531): its
# status and credit at the caption and in its PNG, from the card.
SPECTRUM = FigureProvenance(
    status="calibrated",
    dataset=DATASET,
    processing="The record's calibrated flux density and pixel mask of"
    " spec-1949-53433-0480.fits, unmodified; the names of the fitted lines: this"
    " lesson's code, not part of the record.",
)
BALMER_FITS = FigureProvenance(
    status="processed",
    dataset=DATASET,
    combines=("simulated",),
    processing="The record's pixels around two of the Balmer lines with their errors;"
    " the Gaussian on a straight continuum fitted to each and the residuals: this"
    " lesson's code, not part of the record.",
)
CALIBRATION = FigureProvenance(
    status="processed",
    dataset=DATASET,
    combines=("simulated",),
    processing="The fitted centres of the forbidden lines in the record's"
    " spectrum, the calibration z(lambda) fitted to them, one z for all lines,"
    " and the offsets: this lesson's code, not part of the record.",
)
RYDBERG_LAW = FigureProvenance(
    status="processed",
    dataset=DATASET,
    combines=("simulated",),
    processing="The rest wavenumbers of the Balmer lines fitted in the record's"
    " spectrum and calibrated, the Rydberg formula fitted to them, and their"
    " offsets from the formula with R_H: this lesson's code, not part of the"
    " record.",
)
MARKERS = ("o", "s", "^", "D")
# The labels of fig-calibration: one per ion, placed above its lines.
CALIBRATION_LABELS = (
    ("[Ne III]", ("[Ne III] 3870",), 10, 10),
    ("[O III]", ("[O III] 4960", "[O III] 5008"), 0, 12),
    ("[O I]", ("[O I] 6302",), -16, 28),
    ("[N II]", ("[N II] 6550", "[N II] 6585"), 0, 52),
    ("[S II]", ("[S II] 6718", "[S II] 6733"), 18, 20),
    ("[Ar III]", ("[Ar III] 7138",), 0, -34),
)


def load_spectrum() -> Spectrum:
    """The committed sample: every pixel of the co-added spectrum."""
    return load(SAMPLES_DIR / DATASET)


def velocity_width(sigma: float, centre: float) -> float:
    """A Gaussian width in wavelength as a velocity [km/s]."""
    return sigma / centre * C_KMS


def instrument_width(spectrum: Spectrum, centre: float) -> float:
    """The line-spread sigma of the spectrograph at ``centre`` [km/s]: the
    pipeline's ``wdisp`` in pixels times the velocity width of a pixel."""
    k = int(np.argmin(np.abs(spectrum.wavelength - centre)))
    return float(spectrum.wdisp[k] * DLOGLAM * np.log(10.0) * C_KMS)


def thermal_width(temperature: float, mass: float) -> float:
    """sqrt(k T / m), the thermal velocity sigma along the line of sight [km/s]."""
    return float(np.sqrt(BOLTZMANN * temperature / mass) / 1e3)


# The record without a model.


def record_landmarks(spectrum: Spectrum) -> dict:
    """What the sample shows without a model: its pixels, the masked ones,
    the wavelength range, the signal-to-noise, and the pipeline's values."""
    series = sdss_flux_series(spectrum)
    ok = good(spectrum)
    return {
        "series": series,
        "pixels": int(series.x.size),
        "good": int(ok.sum()),
        "masked": int((spectrum.and_mask != 0).sum()),
        "lowest": float(series.x.min()),
        "highest": float(series.x.max()),
        "snr": float(np.median(series.y / series.sigma)),
        "pipeline-z": float(pipeline_value(spectrum, "Z")),
        "pixel-kms": float(DLOGLAM * np.log(10.0) * C_KMS),
    }


# The model on the grid.


def level_check(experiment: Experiment) -> dict:
    """The radial equation of hydrogen with the reduced mass on the grid of
    the quantum course, on two steps, against E_n = -(mu/m_e) / 2 n^2."""
    mu = reduced_mass_ratio(ME_OVER_MP)
    n = np.arange(1, LEVELS + 1)
    exact = level(n, mu)
    coarse = radial_levels(0, LEVELS, GRID["r_max"], GRID["n_cells"], mu)
    fine = radial_levels(0, LEVELS, GRID["r_max"], 2 * GRID["n_cells"], mu)
    extrapolated = richardson(coarse, fine)
    p_coarse = radial_levels(1, LEVELS - 1, GRID["r_max"], GRID["n_cells"], mu)
    p_fine = radial_levels(1, LEVELS - 1, GRID["r_max"], 2 * GRID["n_cells"], mu)
    p_extrapolated = richardson(p_coarse, p_fine)
    error_coarse = coarse / exact - 1
    error_fine = fine / exact - 1
    rows = []
    for k in range(LEVELS):
        p_error = "" if k == 0 else f"{p_coarse[k - 1] / exact[k] - 1:.2e}"
        rows.append((str(n[k]), exact[k], error_coarse[k], error_fine[k], p_error))
    experiment.table(
        "level-check",
        rows,
        columns=[
            ("n", "", "s"),
            ("E_n = -(mu/m_e)/2n^2", "Hartree", ".8f"),
            ("grid error, l = 0, h", "relative", ".2e"),
            ("grid error, l = 0, h/2", "relative", ".2e"),
            ("grid error, l = 1, h", "relative", "s"),
        ],
        caption="The radial equation of hydrogen with the reduced mass on the grid "
        "of the quantum course (step h = 0.025 Bohr radii and half of it, a wall "
        "at 250 Bohr radii), against the level formula.",
    )
    # The Balmer terms (E_n - E_2) / (-E_1) = 1/4 - 1/n^2 from the levels.
    balmer = (extrapolated[2:] - extrapolated[1]) / (-extrapolated[0])
    terms = 0.25 - 1.0 / n[2:] ** 2
    return {
        "ratio": float(np.min(error_coarse / error_fine)),
        "ratio-high": float(np.max(error_coarse / error_fine)),
        "worst-coarse": float(np.max(np.abs(error_coarse))),
        "worst-extrapolated": float(
            max(
                np.max(np.abs(extrapolated / exact - 1)),
                np.max(np.abs(p_extrapolated / exact[1:] - 1)),
            )
        ),
        "worst-term": float(np.max(np.abs(balmer / terms - 1))),
        "degeneracy": float(np.max(np.abs(p_extrapolated / extrapolated[1:] - 1))),
    }


# The lines.


def line_table(experiment: Experiment, spectrum: Spectrum, analysis: Analysis) -> dict:
    """Every fitted line: its centre with the scaled error, its width, the
    instrument's width there, the width of the gas, the fit's chi-square."""
    rows, intrinsic = [], {}
    order = list(BALMER.values()) + list(FORBIDDEN)
    for name in order:
        line = analysis.lines[name]
        observed = velocity_width(line.sigma, line.centre)
        instrument = instrument_width(spectrum, line.centre)
        gas = float(np.sqrt(observed**2 - instrument**2))
        intrinsic[name] = gas
        rows.append(
            (
                name,
                line.centre,
                line.error,
                observed,
                instrument,
                gas,
                line.reduced_chi2,
            )
        )
    experiment.table(
        "lines",
        rows,
        columns=[
            ("line", "", "s"),
            ("observed centre", "Angstrom", ".3f"),
            ("scaled error", "Angstrom", ".3f"),
            ("width sigma", "km/s", ".0f"),
            ("instrument sigma", "km/s", ".0f"),
            ("gas sigma", "km/s", ".0f"),
            ("reduced chi-square", "", ".1f"),
        ],
        caption="The four Balmer lines and the nine forbidden lines, each fitted as "
        "a Gaussian on a straight continuum (H alpha with the two [N II] lines, the "
        "[S II] doublet together); the error is scaled by the square root of the "
        "reduced chi-square where that is above one; the gas sigma removes the "
        "instrument's sigma in quadrature.",
    )
    return intrinsic


def calibration_table(experiment: Experiment, analysis: Analysis) -> None:
    """The forbidden lines' redshifts and their offsets from the calibration."""
    cal = analysis.rydberg.calibration
    rows = []
    for name, rest in FORBIDDEN.items():
        error = analysis.lines[name].error / cal.wavelength[name] * C_KMS
        rows.append(
            (name, rest, cal.wavelength[name], cal.z[name], cal.velocity(name), error)
        )
    experiment.table(
        "calibration",
        rows,
        columns=[
            ("line", "", "s"),
            ("rest wavelength", "Angstrom", ".3f"),
            ("observed", "Angstrom", ".3f"),
            ("z", "", ".7f"),
            ("offset from z(lambda)", "km/s", "+.1f"),
            ("error", "km/s", ".1f"),
        ],
        caption="The forbidden lines, their laboratory vacuum wavelengths (the SDSS "
        "line list), their redshifts, and their velocities about the fitted "
        "calibration z(lambda), with the scaled error of each line.",
    )


def rydberg_table(experiment: Experiment, analysis: Analysis) -> None:
    """Each Balmer line: its observed and calibrated rest wavelength, its R,
    and its offset from the Rydberg formula with R_H."""
    ryd = analysis.rydberg
    rows = []
    for n, name in BALMER.items():
        observed = analysis.lines[name].centre
        rest = observed / (1 + float(ryd.calibration.at(observed)))
        per = ryd.per_line[n]
        rows.append(
            (
                name,
                str(n),
                observed,
                rest,
                per,
                ryd.per_line_err[n],
                (R_H / per - 1) * C_KMS,
            )
        )
    experiment.table(
        "rydberg",
        rows,
        columns=[
            ("line", "", "s"),
            ("n", "", "s"),
            ("observed", "Angstrom", ".3f"),
            ("rest, calibrated", "Angstrom", ".3f"),
            ("R from the line", "1/m", ",.0f"),
            ("error", "1/m", ",.0f"),
            ("offset from R_H", "km/s", "+.1f"),
        ],
        caption="Each Balmer line's rest wavelength from the calibration z(lambda), "
        "its Rydberg constant from 1/lambda = R (1/4 - 1/n^2), and how far it lies "
        "from the line the formula gives with the laboratory R_H.",
    )


# Are the errors honest?


def neighbour_correlation(normalised: np.ndarray) -> float:
    """The correlation of each residual with the next pixel's."""
    return float(np.corrcoef(normalised[:-1], normalised[1:])[0, 1])


def independence_table(experiment: Experiment, analysis: Analysis) -> dict:
    """For each fit window: the pixels, the reduced chi-square, and the
    correlation of neighbouring normalised residuals against the band
    2 / sqrt(N) that independent residuals would fill."""
    rows, found = [], {}
    for fit in analysis.fits:
        normalised = fit.result.residuals / fit.error
        rho = neighbour_correlation(normalised)
        band = 2 / np.sqrt(normalised.size)
        name = " + ".join(fit.names)
        found[name] = (fit.result.reduced_chi2, rho, band)
        rows.append(
            (
                name,
                int(normalised.size),
                fit.result.reduced_chi2,
                rho,
                band,
                "yes" if abs(rho) < band else "no",
            )
        )
    experiment.table(
        "independence",
        rows,
        columns=[
            ("fit", "", "s"),
            ("pixels", "", "d"),
            ("reduced chi-square", "", ".1f"),
            ("neighbour correlation", "", "+.2f"),
            ("band", "", ".2f"),
            ("inside", "", "s"),
        ],
        caption="The residuals of each line fit over the pixel error: the "
        "correlation of every residual with its neighbour's, and the band of "
        "plus or minus 2 / sqrt(N) that independent residuals would fill.",
    )
    return found


def sensitivity_table(experiment: Experiment, spectrum: Spectrum) -> dict:
    """R with the other choices of the reference module."""
    variants = sensitivity(spectrum)
    rows = [
        (name, v.r, v.r_err, v.chi2, v.calibration.chi2, v.calibration.dof)
        for name, v in variants.items()
    ]
    experiment.table(
        "sensitivity",
        rows,
        columns=[
            ("choice", "", "s"),
            ("R", "1/m", ",.0f"),
            ("error", "1/m", ",.0f"),
            ("chi-square of the lines", "", ".2f"),
            ("chi-square of the calibration", "", ".1f"),
            ("its degrees of freedom", "", "d"),
        ],
        caption="The Rydberg constant when one choice changes: the fit window, "
        "the lines used, the calibration. A sensitivity range of the choices, not "
        "an uncertainty interval.",
    )
    return variants


# The figures.


def _crisp(fig: Figure) -> None:
    """Draw the lines, the markers, and the error bars of ``fig`` without
    antialiasing: their blended edges take a tenth of the file."""
    for ax in fig.axes:
        for artist in (*ax.lines, *ax.collections):
            artist.set_antialiased(False)


def _greek(name: str) -> str:
    """The name of a Balmer line as the page writes it: ``H alpha`` has its Greek
    letter."""
    return "H$\\" + name.removeprefix("H ") + "$"


# The heights of the names over the spectrum, in fractions of the panel, and the
# side of its line on which each starts, so that no two of them touch.
SPECTRUM_LABELS = {
    "H alpha": (0.99, "center"),
    "H beta": (0.99, "center"),
    "H gamma": (0.99, "center"),
    "H delta": (0.925, "center"),
    "[O III] 5008": (0.925, "left"),
    "[S II] 6718": (0.86, "center"),
    "[Ne III] 3870": (0.86, "left"),
}


def draw_spectrum(spectrum: Spectrum, analysis: Analysis) -> Figure:
    """The whole spectrum as released, the masked pixels marked, the fitted
    lines named."""
    series = sdss_flux_series(spectrum)
    masked = spectrum.and_mask != 0
    with figure_style():
        fig, (ax,) = data_panels(4.4, legend=2)
        (line,) = ax.plot(
            series.x,
            series.y,
            color=COLOURS[0],
            lw=LINE["grid"],
            label="measured, every pixel",
        )
        role(line, series.status)
        (marks,) = ax.plot(
            series.x[masked],
            series.y[masked],
            ls="none",
            marker="x",
            ms=MARKER,
            color=INK,
            label="masked by the pipeline",
        )
        role(marks, series.status)
        balmer = set(BALMER.values())
        for name, (height, side) in SPECTRUM_LABELS.items():
            ax.annotate(
                _greek(name) if name in balmer else name,
                (analysis.lines[name].centre, height),
                xycoords=("data", "axes fraction"),
                ha=side,
                va="top",
                color=COLOURS[1] if name in balmer else INK,
            )
        ax.set_yscale("log")
        ax.set_ylim(8, 30000)
        ax.yaxis.set_major_locator(LogLocator(100))
        ax.set_xlabel("observed wavelength in vacuum [Å]")
        ax.set_ylabel("flux [$10^{-17}$ cgs/Å]")
        ax.set_title("SDSS spectrum 1949-53433-0480")
        legend_below(fig, (ax,))
    _crisp(fig)
    return finish(fig)


def draw_balmer_fits(analysis: Analysis, names: tuple[str, str]) -> Figure:
    """The pixels of two Balmer lines with one sigma, the fitted Gaussian on a
    straight continuum, and right below each the residuals over the pixel
    error."""
    by_name = {name: fit for fit in analysis.fits for name in fit.names}
    order = list(BALMER.values())
    with figure_style():
        fig, panels = data_panels(2.4, 1.5, 2.4, 1.5, legend=2)
        for k, name in enumerate(names):
            ax, res = panels[2 * k : 2 * k + 2]
            res.sharex(ax)
            fit = by_name[name]
            line = analysis.lines[name]
            x = (fit.wavelength - line.centre) / line.centre * C_KMS
            bars = ax.errorbar(
                x,
                fit.flux,
                yerr=fit.error,
                ls="none",
                marker="o",
                ms=3.5,
                elinewidth=LINE["guide"],
                color=COLOURS[0],
                label="measured pixels",
            )
            role(bars, "processed")
            dense = np.linspace(np.log10(fit.lo), np.log10(fit.hi), 240)
            (curve,) = ax.plot(
                (10**dense - line.centre) / line.centre * C_KMS,
                fit.model(dense),
                color=COLOURS[1],
                ls="--",
                lw=LINE["model"],
                label="Gaussian on a line",
            )
            role(curve, "simulated")
            ax.set_title(_greek(name))
            ax.tick_params(labelbottom=False)
            ax.set_ylabel("flux [$10^{-17}$ cgs/Å]")
            ax.yaxis.set_major_locator(MaxNLocator(4))
            (points,) = res.plot(
                x,
                fit.result.residuals / fit.error,
                ls="none",
                marker=MARKERS[order.index(name)],
                ms=3.5,
                color=COLOURS[2],
            )
            role(points, RESIDUAL)
            res.axhline(0, color=RULE, lw=LINE["axis"])
            res.set_title("Residual")
            if k == 1:  # both residual panels have the axis named below the last
                res.set_xlabel("velocity [km/s]")
            res.set_ylabel("residual [$\\sigma$]")
        legend_below(fig, panels)
    _crisp(fig)
    return finish(fig)


def draw_calibration(analysis: Analysis) -> Figure:
    """The forbidden lines' velocities about z0, with the fitted z(lambda)
    and the single z."""
    ryd = analysis.rydberg
    cal = ryd.calibration
    flat = rydberg(analysis.lines, ryd.levels, slope=False).calibration
    names = list(FORBIDDEN)
    observed = np.array([cal.wavelength[n] for n in names])
    z = np.array([cal.z[n] for n in names])
    zerr = np.array([analysis.lines[n].error / FORBIDDEN[n] for n in names])
    z0 = float(cal.params[0])
    to_kms = C_KMS / (1 + z0)
    velocity = (z - z0) * to_kms
    with figure_style():
        fig, (ax, res) = data_panels(3.0, 1.7, legend=3)
        res.sharex(ax)
        bars = ax.errorbar(
            observed,
            velocity,
            yerr=zerr * to_kms,
            ls="none",
            marker="o",
            color=COLOURS[0],
            label=r"fitted centres, scaled 1 $\sigma$",
        )
        role(bars, "processed")
        for text, members, dx, dy in CALIBRATION_LABELS:
            k = [names.index(m) for m in members]
            ax.annotate(
                text,
                (float(np.mean(observed[k])), float(np.max(velocity[k]))),
                xytext=(dx, dy),
                textcoords="offset points",
                ha="center",
            )
        ends = np.array([3800.0, 7400.0])
        (curve,) = ax.plot(
            ends,
            (cal.at(ends) - z0) * to_kms,
            color=COLOURS[1],
            ls="--",
            lw=LINE["model"],
            label=r"calibration $z(\lambda)$",
        )
        role(curve, "simulated")
        (curve,) = ax.plot(
            ends,
            np.full(2, (float(flat.params[0]) - z0) * to_kms),
            color=MUTED,
            ls=":",
            lw=LINE["model"],
            label="one $z$ for all lines",
        )
        role(curve, "simulated")
        ax.set_ylabel("velocity about $z_0$ [km/s]")
        ax.set_ylim(-22, 22)
        ax.set_title("The redshift of the forbidden lines")
        ax.tick_params(labelbottom=False)
        bars = res.errorbar(
            observed,
            [cal.velocity(n) for n in names],
            yerr=zerr * to_kms,
            ls="none",
            marker="s",
            color=COLOURS[2],
        )
        role(bars, RESIDUAL)
        res.axhline(0, color=RULE, lw=LINE["axis"])
        res.set_xlabel("observed wavelength [Å]")
        res.set_ylabel("residual [km/s]")
        res.set_title("Offsets from the calibration")
        legend_below(fig, (ax,))
    _crisp(fig)
    return finish(fig)


def draw_rydberg_law(analysis: Analysis) -> Figure:
    """The rest wavenumber of each Balmer line against 1/4 - 1/n^2 with the
    Rydberg formula and, below, each line's offset from the formula with
    R_H."""
    ryd = analysis.rydberg
    flat = rydberg(analysis.lines, ryd.levels, slope=False)
    levels = np.array(ryd.levels)
    terms = 0.25 - 1.0 / levels**2
    per = np.array([ryd.per_line[n] for n in levels])
    err = np.array([ryd.per_line_err[n] for n in levels])
    fitted = {
        "color": COLOURS[1],
        "ls": "--",
        "lw": LINE["model"],
        "label": "Rydberg formula, fitted $R$",
    }
    with figure_style():
        fig, (ax, res) = data_panels(2.8, 2.8, legend=6)
        (points,) = ax.plot(
            terms,
            per * terms / 1e6,
            ls="none",
            marker="o",
            ms=5,
            color=COLOURS[0],
            label="Balmer lines, calibrated",
        )
        role(points, "processed")
        ends = np.array([0.0, 0.25])
        role(ax.plot(ends, ends * ryd.r / 1e6, **fitted)[0], "simulated")
        for n, x, y in zip(levels, terms, per * terms / 1e6, strict=True):
            ax.annotate(
                f"$n$ = {n}",
                (x, y),
                xytext=(-26, 2) if n == 5 else (26, -9),
                textcoords="offset points",
                ha="center",
            )
        ax.set_xlim(0, 0.28)
        ax.set_xlabel("$1/4 - 1/n^2$ [dimensionless]")
        ax.set_ylabel("rest wavenumber [1/µm]")
        ax.set_title("The Balmer series")

        bars = res.errorbar(
            levels,
            (R_H / per - 1) * C_KMS,
            yerr=err / per * C_KMS,
            ls="none",
            marker="o",
            color=COLOURS[0],
            label=r"offset, calibrated $z(\lambda)$",
        )
        role(bars, RESIDUAL)
        (points,) = res.plot(
            levels + 0.12,
            [(R_H / flat.per_line[n] - 1) * C_KMS for n in levels],
            ls="none",
            marker="s",
            mfc="none",
            color=MUTED,
            label="offset, one $z$",
        )
        role(points, RESIDUAL)
        span = np.array([2.7, 6.3])
        offset = np.full(2, (R_H / ryd.r - 1) * C_KMS)
        role(res.plot(span, offset, **fitted)[0], "simulated")
        (curve,) = res.plot(
            span,
            np.full(2, (R_H / bohr_lab_rydberg(ryd.levels) - 1) * C_KMS),
            color=COLOURS[2],
            ls="-.",
            lw=LINE["model"],
            label="laboratory hydrogen",
        )
        role(curve, "simulated")
        # The zero of the offsets: the formula with R_H, a reference.
        zero = res.axhline(
            0, color=INK, lw=LINE["guide"], label=r"$R_\mathrm{H}$ (CODATA)"
        )
        role(zero, REFERENCE)
        res.set_xticks(levels)
        res.set_xlabel("upper level $n$ [dimensionless]")
        res.set_ylabel("residual [km/s]")
        res.set_title(r"Offsets from $R_\mathrm{H}$")
        res.set_ylim(-20, 6)
        legend_below(fig, (ax, res))
    _crisp(fig)
    return finish(fig)


# The exercises.


def proton_exercise(fit) -> None:
    """Exercise 1: the electron-proton mass ratio that the measured R of the
    fit ``fit`` implies, if R_inf is known and the velocity offset is
    ignored."""
    measured, error = fit.r, fit.r_err
    ratio = R_INF / measured - 1
    print(f"m_e/m_p from R: {ratio:.4e} (CODATA {ME_OVER_MP:.4e})")
    print(f"m_p/m_e from R: {1 / ratio:.0f} (CODATA {1 / ME_OVER_MP:.0f})")
    print(
        f"its error from the {error:.0f} 1/m alone: "
        f"{R_INF / measured**2 * error / ratio:.1%}"
    )


def deuterium_exercise() -> None:
    """Exercise 2: the shift of H alpha for deuterium against the line width."""
    me_over_md = ME_OVER_MP / 1.99900750  # m_d / m_p, given
    r_d = R_INF / (1 + me_over_md)
    lam_h = 1 / (R_H * (0.25 - 1 / 9)) * 1e10
    lam_d = 1 / (r_d * (0.25 - 1 / 9)) * 1e10
    shift = lam_h - lam_d
    print(f"H alpha of hydrogen, Bohr formula: {lam_h:.2f} A")
    print(f"H alpha of deuterium, Bohr formula: {lam_d:.2f} A")
    print(f"shift to the blue: {shift:.2f} A")
    print(f"as a velocity: {shift / lam_h * C_KMS:.0f} km/s")


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    spectrum = load_spectrum()

    found = record_landmarks(spectrum)
    experiment.number("pixels", found["pixels"], ",d")
    experiment.number("good", found["good"], ",d")
    experiment.number("masked", found["masked"])
    experiment.number("lowest", found["lowest"], ".0f")
    experiment.number("highest", found["highest"], ".0f")
    experiment.number("snr", found["snr"], ".0f")
    experiment.number("pixel-kms", found["pixel-kms"], ".1f")

    check = level_check(experiment)
    experiment.number("level-worst", check["worst-coarse"], ".1e")
    experiment.range("level-ratio", check["ratio"], check["ratio-high"], ".2f")
    experiment.number("level-bound", "1e-7")
    experiment.number("mass-ratio", reduced_mass_ratio(ME_OVER_MP), ".6f")

    analysis = analyse(spectrum)
    ryd = analysis.rydberg
    cal = ryd.calibration
    intrinsic = line_table(experiment, spectrum, analysis)
    balmer_gas = [intrinsic[name] for name in BALMER.values()]
    forbidden_gas = [intrinsic[name] for name in FORBIDDEN]
    experiment.number("gas-low", min(balmer_gas + forbidden_gas), ".0f")
    experiment.number("gas-high", max(balmer_gas + forbidden_gas), ".0f")
    experiment.number("gas-balmer-low", min(balmer_gas), ".0f")
    experiment.number("gas-balmer-high", max(balmer_gas), ".0f")
    experiment.number("thermal-h", thermal_width(GAS_TEMPERATURE, HYDROGEN_MASS), ".0f")
    experiment.number(
        "thermal-o", thermal_width(GAS_TEMPERATURE, 16 * HYDROGEN_MASS), ".0f"
    )
    experiment.number("ha-error", analysis.lines["H alpha"].error, ".3f")
    experiment.number("ha-raw-error", analysis.lines["H alpha"].centre_err, ".3f")
    experiment.number("ha-chi2", analysis.lines["H alpha"].reduced_chi2, ".1f")

    calibration_table(experiment, analysis)
    z0, z0_err = float(cal.params[0]), float(np.sqrt(cal.covariance[0, 0]))
    experiment.number("z0", z0, ".7f")
    experiment.number("z0-err", z0_err, ".7f")
    experiment.number("cz", z0 * C_KMS, ",.0f")
    experiment.number("slope", cal.slope_kms, ".1f")
    slope_err = float(np.sqrt(cal.covariance[1, 1]) / (1 + z0) * C_KMS)
    experiment.number("slope-err", slope_err, ".1f")
    experiment.number("cal-chi2", cal.chi2, ".1f")
    experiment.number("cal-dof", cal.dof)
    experiment.number("cal-birge", np.sqrt(cal.chi2 / cal.dof), ".1f")
    experiment.number(
        "pipeline-offset", (found["pipeline-z"] - z0) / (1 + z0) * C_KMS, "+.1f"
    )

    rydberg_table(experiment, analysis)
    experiment.number("r", ryd.r, ",.0f")
    experiment.number("r-err", ryd.r_err, ",.0f")
    experiment.number("r-chi2", ryd.chi2, ".2f")
    experiment.number("r-dof", ryd.dof)
    experiment.number("r-h", R_H, ",.0f")
    experiment.number("r-inf", R_INF, ",.0f")
    experiment.number("rel-h", 1e5 * ryd.relative, ".2f")
    experiment.number("rel-h-sigma", (ryd.r - R_H) / ryd.r_err, ".1f")
    lab = bohr_lab_rydberg(ryd.levels)
    experiment.number("rel-fine", 1e5 * (lab / R_H - 1), ".2f")
    experiment.number("rel-lab", 1e5 * ryd.relative_lab, ".2f")
    experiment.number("rel-lab-kms", ryd.relative_lab * C_KMS, ".1f")
    experiment.number("rel-lab-sigma", (ryd.r - lab) / ryd.r_err, ".1f")
    experiment.number("rel-inf", 1e4 * (1 - ryd.r / R_INF), ".2f")
    experiment.number("rel-inf-sigma", (R_INF - ryd.r) / ryd.r_err, ".0f")
    experiment.number("recoil", 1e4 * ME_OVER_MP, ".2f")
    flat = rydberg(analysis.lines, ryd.levels, slope=False)
    experiment.number("flat-chi2", flat.chi2, ".1f")
    experiment.number("flat-r", flat.r, ",.0f")
    experiment.number("flat-r-err", flat.r_err, ",.0f")
    experiment.number("flat-cal-chi2", flat.calibration.chi2, ".0f")
    experiment.number("flat-cal-dof", flat.calibration.dof)

    independence = independence_table(experiment, analysis)
    inside = [k for k, (_, rho, band) in independence.items() if abs(rho) < band]
    near_one = [k for k, (chi2, _, _) in independence.items() if chi2 < 1.5]
    experiment.share(
        "near-one-inside", sum(1 for k in near_one if k in inside), len(near_one)
    )
    experiment.number("hd-rho", independence["H delta"][1], "+.2f")
    experiment.number("oi-rho", independence["[O I] 6302"][1], "+.2f")

    variants = sensitivity_table(experiment, spectrum)
    shifts = {name: abs(v.r - ryd.r) for name, v in variants.items() if name != "one z"}
    experiment.number(
        "window-shift",
        max(shifts["window 9 A"], shifts["window 16 A"], shifts["no H delta"]),
        ".0f",
    )
    experiment.number("neiii-shift", shifts["no [Ne III]"], ".0f")

    experiment.figure(
        "fig-spectrum",
        partial(draw_spectrum, spectrum, analysis),
        provenance=SPECTRUM,
    )
    experiment.figure(
        "fig-balmer-fits",
        partial(draw_balmer_fits, analysis, ("H alpha", "H beta")),
        provenance=BALMER_FITS,
    )
    experiment.figure(
        "fig-balmer-fits-blue",
        partial(draw_balmer_fits, analysis, ("H gamma", "H delta")),
        provenance=BALMER_FITS,
    )
    experiment.figure(
        "fig-calibration",
        partial(draw_calibration, analysis),
        provenance=CALIBRATION,
    )
    experiment.figure(
        "fig-rydberg-law",
        partial(draw_rydberg_law, analysis),
        provenance=RYDBERG_LAW,
    )

    with experiment.capture("proton-exercise"):
        proton_exercise(ryd)
    with experiment.capture("deuterium-exercise"):
        deuterium_exercise()
    return experiment


if __name__ == "__main__":
    main(run)
