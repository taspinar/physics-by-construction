"""The experiment of the lesson "Galaxy rotation curves lab".

The Newtonian circular-speed model of a disk galaxy
(``pbc.astrophysics.rotation_curves``), checked by summing the pull of thin
shells, against measured rotation curves (the committed sample of the card
``sparc-rotation-curves``): five SPARC galaxies with the team's speeds of
their gas and stars. The experiment fits the mass models of the reference
module with and without a dark halo, tests whether the residuals are
independent, varies the inclination, the distance, and the error floor that
the files do not carry, compares a cusp with a core, and shows the
degeneracy of the stellar mass-to-light ratio. Run it as a program to write
the figures and the numbers of the page:

    uv run --locked --no-dev python -m \\
        pbc.astrophysics.experiments.galaxy_rotation_curves out
"""

from dataclasses import replace
from functools import partial

import numpy as np
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

from pbc.astrophysics.rotation_curves import (
    G_KPC,
    circular_speed_squared,
    enclosed_mass,
    iso_density,
    nfw_density,
    shell_sum_speed_squared,
)
from pbc.data import SAMPLES_DIR
from pbc.data.adapters import rotation_curve_series
from pbc.data.figure_provenance import REFERENCE, RESIDUAL, FigureProvenance, role
from pbc.data.plotting import COLOURS, SHORT_TICKS, data_panels, legend_below
from pbc.data.reference.sparc_rotmod import (
    GALAXIES,
    HALOS,
    PROFILE_VALUES,
    Galaxy,
    MassModel,
    fit_mass_model,
    iso_squared,
    load,
    maximum_disk,
    nfw_squared,
    stellar_profile,
)
from pbc.experiment import Experiment, main
from pbc.figure_language import INK, LINE, MUTED, figure_style, finish

DATASET = "sparc-rotation-curves"
# region: choices
FLOORS = (0.05, 0.10)  # error floors, a fraction of Vobs in quadrature
SPEED_SCALES = (0.9, 1.1)  # a common scale of Vobs and errV: the inclination
DISTANCE_SCALES = (0.8, 1.25)  # the distance: radii x k, baryon speeds x sqrt(k)
BAR_RADIUS = 1.0  # kpc; NGC 2903 refitted without the points inside it
# endregion: choices
# The model check: two halos with given parameters (radius in kpc, density
# in M_sun/pc^3), at given radii, the shells summed out to OUTER.
CHECK_HALOS = (
    ("NFW", nfw_density, nfw_squared, 10.0, 0.01),
    ("pseudo-isothermal", iso_density, iso_squared, 2.0, 0.05),
)
CHECK_RADII = (0.5, 2.0, 10.0, 40.0)
OUTER = 100.0  # kpc
CHECK_BOUND = 1e-9
# The provenance each figure of the rotation curves declares (Issue #531):
# its status and credit at the caption and in its PNG, from the card.
ARTIFACT = "processed-measured"
CURVES = FigureProvenance(
    status="processed",
    dataset=DATASET,
    artifact=ARTIFACT,
    combines=("simulated",),
    processing="The Rotmod files' Vobs and errV of five galaxies, unmodified;"
    " Vgas and Vdisk and Vbul at a mass-to-light ratio of one are the SPARC team's"
    " models in the files. The selection of the five and the stars' speed at that"
    " ratio: this lesson's code, not part of the record.",
)
MASS_MODELS = FigureProvenance(
    status="processed",
    dataset=DATASET,
    artifact=ARTIFACT,
    combines=("simulated",),
    processing="The Rotmod files' Vobs and errV of NGC 3198 and DDO 154 with the"
    " SPARC team's speeds of the gas and stars; the three mass models fitted to"
    " them and their residuals: this lesson's code, not part of the record.",
)
DEGENERACY = FigureProvenance(
    status="processed",
    dataset=DATASET,
    artifact=ARTIFACT,
    combines=("simulated",),
    processing="The Rotmod file's Vobs and errV of NGC 2403 with the SPARC team's"
    " speeds of the gas and stars; two core fits at a fixed mass-to-light ratio, their"
    " residuals, the reduced chi-square of the best halo at each fixed ratio, and the"
    " maximum disk: this lesson's code, not part of the record.",
)

STYLES = {
    "none": {"color": "0.35", "ls": "-.", "marker": "D"},
    "nfw": {"color": COLOURS[0], "ls": "--", "marker": "s"},
    "iso": {"color": COLOURS[1], "ls": "-", "marker": "^"},
}
# A fitted model is never drawn solid beside the measurement (Issue #531):
# the core's fit is dash-dot-dotted where it is drawn with the points.
FIT_LS = {"iso": (0, (4, 1.5, 1, 1.5, 1, 1.5))}
MARK = {"none": "\u25c6", "nfw": "\u25a0", "iso": "\u25b2"}  # residual markers
FIT_LABEL = {
    "none": "fit: baryons only",
    "nfw": "fit: NFW, cusp",
    "iso": "fit: isothermal, core",
}
SHORT = {"none": "baryons only", "nfw": "NFW halo", "iso": "isothermal halo"}
PROFILE_LABEL = {"nfw": "NFW", "iso": "core"}


def load_sample() -> dict[str, Galaxy]:
    """The committed sample: five Rotmod files, unmodified."""
    return load(SAMPLES_DIR / DATASET)


def at_least(value: float, decimals: int) -> str:
    """``value`` rounded down, for a statement "at least ..."."""
    scale = 10**decimals
    return f"{np.floor(value * scale) / scale:.{decimals}f}"


def pretty(name: str) -> str:
    """NGC3198 as NGC 3198."""
    return name.replace("NGC", "NGC ").replace("DDO", "DDO ")


# The systematics the files do not carry.


def scaled_speed(galaxy: Galaxy, k: float) -> Galaxy:
    """Vobs and errV times ``k``: a different inclination, since the
    deprojected speed is the measured one over sin i."""
    return replace(galaxy, v_obs=galaxy.v_obs * k, v_err=galaxy.v_err * k)


def at_distance(galaxy: Galaxy, k: float) -> Galaxy:
    """The galaxy ``k`` times farther: radii times k, and the light and the
    gas mass times k^2, so the speeds of the baryons times sqrt(k)."""
    q = np.sqrt(k)
    return replace(
        galaxy,
        distance=galaxy.distance * k,
        radius=galaxy.radius * k,
        v_gas=galaxy.v_gas * q,
        v_disk=galaxy.v_disk * q,
        v_bulge=galaxy.v_bulge * q,
    )


def outside(galaxy: Galaxy, radius: float) -> Galaxy:
    """The rows of the file beyond ``radius``."""
    keep = galaxy.radius > radius
    columns = ("radius", "v_obs", "v_err", "v_gas", "v_disk", "v_bulge")
    rows = {c: getattr(galaxy, c)[keep] for c in (*columns, "sb_disk", "sb_bulge")}
    return replace(galaxy, **rows)


def fit_all(galaxy: Galaxy, floor: float = 0.0) -> dict[str, MassModel]:
    """The three mass models of one galaxy."""
    return {halo: fit_mass_model(galaxy, halo, floor=floor) for halo in HALOS}


def normalised_residuals(galaxy: Galaxy, model: MassModel) -> np.ndarray:
    return (galaxy.v_obs - model.total(galaxy)) / galaxy.sigma(model.floor)


def neighbour_correlation(galaxy: Galaxy, model: MassModel) -> float:
    """The correlation of each normalised residual with the next point's."""
    r = normalised_residuals(galaxy, model)
    return float(np.corrcoef(r[:-1], r[1:])[0, 1])


# The model before the data.


def model_check(experiment: Experiment) -> dict:
    """The circular speed of two halos three ways: the closed form the fits
    use, G M(<r)/r with M integrated from the density, and the pull of
    every thin shell summed numerically, with the part of the outer shells."""
    rows, worst, worst_outer = [], 0.0, 0.0

    def below(value: float) -> str:
        return "below 1e-9" if abs(value) < CHECK_BOUND else f"{value:.1e}"

    for name, density, closed, radius, rho in CHECK_HALOS:
        profile = (
            partial(density, r_s=radius, rho_s=rho)
            if density is nfw_density
            else partial(density, r_c=radius, rho_0=rho)
        )
        for r in CHECK_RADII:
            exact = float(closed(np.array(r), radius, rho))
            from_mass = circular_speed_squared(enclosed_mass(profile, r), r)
            summed, outer = shell_sum_speed_squared(profile, r, OUTER)
            d_mass = from_mass / exact - 1
            d_sum = summed / exact - 1
            share = outer / exact
            worst = max(worst, abs(d_mass), abs(d_sum))
            worst_outer = max(worst_outer, abs(share))
            rows.append(
                (name, r, np.sqrt(exact), below(d_mass), below(d_sum), below(share))
            )
    experiment.table(
        "model-check",
        rows,
        columns=[
            ("halo", "", "s"),
            ("radius", "kpc", "g"),
            ("closed form", "km/s", ".2f"),
            ("G M(<r)/r, relative difference", "", "s"),
            ("shell sum, relative difference", "", "s"),
            ("outer shells' share", "", "s"),
        ],
        caption="The circular speed of an NFW halo (scale radius 10 kpc, density "
        "0.01 M_sun/pc^3) and a pseudo-isothermal halo (core 2 kpc, 0.05 "
        "M_sun/pc^3): the closed form of the fits, G M(<r)/r with the mass "
        "integrated from the density, and the pull of every thin shell out to "
        "100 kpc summed numerically; the last column is the part of v^2 from the "
        "shells outside r.",
    )
    return {"worst": worst, "worst-outer": worst_outer}


# The record.


def record_table(experiment: Experiment, sample: dict[str, Galaxy]) -> dict:
    """What the files hold, without a model."""
    rows = []
    for name in GALAXIES:
        g = sample[name]
        series = rotation_curve_series(g)
        rows.append(
            (
                pretty(name),
                g.distance,
                int(series.x.size),
                float(series.x[0]),
                float(series.x[-1]),
                float(series.y.max()),
                float(series.sigma.min()),
                float(np.median(series.sigma)),
                float(series.sigma.max()),
                "yes" if g.v_bulge.max() > 0 else "no",
            )
        )
    experiment.table(
        "record",
        rows,
        columns=[
            ("galaxy", "", "s"),
            ("distance", "Mpc", "g"),
            ("points", "", "d"),
            ("first radius", "kpc", ".2f"),
            ("last radius", "kpc", ".2f"),
            ("highest Vobs", "km/s", ".0f"),
            ("smallest errV", "km/s", ".2f"),
            ("median errV", "km/s", ".2f"),
            ("largest errV", "km/s", ".2f"),
            ("bulge", "", "s"),
        ],
        caption="The five Rotmod files of the sample: the adopted distance, the "
        "points of the rotation curve, their radii, the highest speed, and errV.",
    )
    every = np.concatenate([sample[n].v_err for n in GALAXIES])
    radii = np.concatenate([sample[n].radius for n in GALAXIES])
    return {
        "points": sum(int(sample[n].radius.size) for n in GALAXIES),
        "errv-low": float(every.min()),
        "errv-high": float(every.max()),
        "radius-low": float(radii.min()),
        "radius-high": float(radii.max()),
    }


# The fits.


def stellar_text(model: MassModel) -> tuple[str, str]:
    """Y and its standard error as the page shows them."""
    i = model.fit.names.index("Y")
    if model.stellar < 0.005:
        return "0.00", "at the bound"
    error = float(model.fit.stderr[i])
    return f"{model.stellar:.2f}", "not identified" if not np.isfinite(error) else (
        f"{error:.2f}"
    )


def fit_table(experiment: Experiment, sample: dict, fits: dict) -> None:
    """Every galaxy with the three mass models: Y, the halo, the reduced
    chi-square with errV, and the correlation of neighbouring residuals."""
    rows = []
    for name in GALAXIES:
        g = sample[name]
        for halo in HALOS:
            m = fits[name][halo]
            y, y_err = stellar_text(m)
            radius = "" if halo == "none" else f"{m.halo_radius:.2f}"
            density = "" if halo == "none" else f"{m.halo_density:.4f}"
            rows.append(
                (
                    pretty(name),
                    SHORT[halo],
                    y,
                    y_err,
                    radius,
                    density,
                    m.reduced_chi2,
                    neighbour_correlation(g, m),
                )
            )
    experiment.table(
        "fits",
        rows,
        columns=[
            ("galaxy", "", "s"),
            ("model", "", "s"),
            ("Y", "M_sun/L_sun", "s"),
            ("standard error", "M_sun/L_sun", "s"),
            ("halo radius", "kpc", "s"),
            ("halo density", "M_sun/pc^3", "s"),
            ("reduced chi-square", "", ".2f"),
            ("neighbour correlation", "", "+.2f"),
        ],
        caption="The mass models fitted to Vobs with errV: the stellar "
        "mass-to-light ratio Y at 3.6 micron with the fit's standard error, the "
        "halo's radius (NFW scale radius, isothermal core) and central density "
        "scale, the reduced chi-square, and the correlation of each normalised "
        "residual with the next point's.",
    )


def variants(sample: dict) -> dict[str, tuple[dict[str, Galaxy], float]]:
    """The record as given and with each systematic it does not carry."""
    out = {"errV as given": (sample, 0.0)}
    for floor in FLOORS:
        out[f"errV + {100 * floor:.0f} % floor"] = (sample, floor)
    for k in SPEED_SCALES:
        out[f"Vobs x {k:g} (inclination)"] = (
            {n: scaled_speed(g, k) for n, g in sample.items()},
            0.0,
        )
    for k in DISTANCE_SCALES:
        out[f"distance x {k:g}"] = (
            {n: at_distance(g, k) for n, g in sample.items()},
            0.0,
        )
    return out


def robustness_table(experiment: Experiment, sample: dict) -> dict:
    """For each variant: how far the baryons alone stay from the best halo,
    the cusp and the core of DDO 154, and Y of NGC 2403 with each halo."""
    rows, found = [], {}
    for label, (galaxies, floor) in variants(sample).items():
        fits = {n: fit_all(g, floor) for n, g in galaxies.items()}
        none = [fits[n]["none"].reduced_chi2 for n in GALAXIES]
        best = [
            min(fits[n]["nfw"].reduced_chi2, fits[n]["iso"].reduced_chi2)
            for n in GALAXIES
        ]
        ratio = min(a / b for a, b in zip(none, best, strict=True))
        ddo = fits["DDO154"]
        n2403 = fits["NGC2403"]
        row = (
            label,
            min(none),
            max(best),
            ratio,
            ddo["nfw"].reduced_chi2,
            ddo["iso"].reduced_chi2,
            n2403["nfw"].stellar,
            n2403["iso"].stellar,
        )
        found[label] = row
        rows.append(row)
    experiment.table(
        "robustness",
        rows,
        columns=[
            ("variant", "", "s"),
            ("baryons only, lowest", "chi2/dof", ".1f"),
            ("best halo, highest", "chi2/dof", ".2f"),
            ("baryons over best halo, smallest", "", ".1f"),
            ("DDO 154, cusp", "chi2/dof", ".2f"),
            ("DDO 154, core", "chi2/dof", ".2f"),
            ("NGC 2403, Y with the cusp", "M_sun/L_sun", ".2f"),
            ("NGC 2403, Y with the core", "M_sun/L_sun", ".2f"),
        ],
        caption="The fits redone with each systematic that the files do not "
        "carry: an error floor added to errV, a common scale of the speeds (a "
        "different inclination), and a different distance. Over the five "
        "galaxies: the lowest reduced chi-square of the baryons alone, the "
        "highest of the better halo, and the smallest ratio of the two for one "
        "galaxy; then the two halos of DDO 154 and Y of NGC 2403. A range of "
        "the choices, not an uncertainty interval.",
    )
    return found


# The figures.


def _lighten(fig: Figure) -> None:
    """Fewer bytes for ``fig``: at most four steps on an axis, and lines
    without antialiasing. At twice the screen's resolution the lines look the
    same, and their blended edges take a sixth of the lab's bytes; the
    markers keep theirs."""
    for ax in fig.axes:
        ax.xaxis.set_major_locator(MaxNLocator(4))
        if ax.get_yscale() == "linear":
            ax.yaxis.set_major_locator(MaxNLocator(SHORT_TICKS))
        for line in ax.lines:
            if line.get_linestyle() != "None":
                line.set_antialiased(False)


def _curve(ax, galaxy: Galaxy) -> None:
    """The measured points of ``galaxy`` with their errors."""
    measured = ax.errorbar(
        galaxy.radius,
        galaxy.v_obs,
        yerr=galaxy.v_err,
        color=INK,
        marker="o",
        ms=3,
        ls="none",
        elinewidth=0.8,
        label="measured ± errV",
    )
    role(measured, "processed")
    ax.set_xlim(0, galaxy.radius.max() * 1.04)
    ax.set_ylabel("speed [km/s]")


def draw_curves(sample: dict[str, Galaxy]) -> Figure:
    """The five rotation curves with errV, and the team's speeds of the gas
    and of the stars at a mass-to-light ratio of one. One figure of five
    small panels and not two: a second legend and credit would not fit the
    lab's limit of bytes."""
    with figure_style():
        fig, panels = data_panels(*[1.75] * len(GALAXIES), legend=3)
        for ax, name in zip(panels, GALAXIES, strict=True):
            g = sample[name]
            _curve(ax, g)
            (gas,) = ax.plot(
                g.radius,
                g.v_gas,
                color=COLOURS[2],
                ls=":",
                lw=LINE["data"],
                label="gas (SPARC)",
            )
            role(gas, "simulated")
            (stars,) = ax.plot(
                g.radius,
                np.sqrt(g.stars_squared(1.0)),
                color=COLOURS[3],
                ls="-.",
                lw=LINE["model"],
                label="stars, $\\Upsilon$ = 1 (SPARC)",
            )
            role(stars, "simulated")
            ax.axhline(0, color=MUTED, lw=LINE["grid"])
            ax.set_title(pretty(name))
            ax.set_xlabel("radius [kpc]")
        _lighten(fig)
        legend_below(fig, panels)
    return finish(fig)


def _models_panel(ax, res, galaxy: Galaxy, fits: dict) -> None:
    _curve(ax, galaxy)
    r = galaxy.radius
    iso = fits["iso"]
    (gas,) = ax.plot(
        r,
        galaxy.v_gas,
        color=COLOURS[2],
        ls=":",
        lw=LINE["model"],
        label="gas (SPARC)",
    )
    role(gas, "simulated")
    (stars,) = ax.plot(
        r,
        np.sqrt(galaxy.stars_squared(iso.stellar)),
        color=COLOURS[3],
        ls=":",
        lw=LINE["data"],
        label="stars, core fit's $\\Upsilon$",
    )
    role(stars, "simulated")
    for halo in HALOS:
        m = fits[halo]
        style = STYLES[halo]
        (fit,) = ax.plot(
            r,
            m.total(galaxy),
            color=style["color"],
            ls=FIT_LS.get(halo, style["ls"]),
            lw=LINE["model"],
            label=f"{FIT_LABEL[halo]} ({MARK[halo]})",
        )
        role(fit, "simulated")
        (rest,) = res.plot(
            r,
            galaxy.v_obs - m.total(galaxy),
            ls="none",
            ms=3.5,
            marker=style["marker"],
            color=style["color"],
        )
        role(rest, RESIDUAL)
    res.errorbar(
        r, np.zeros_like(r), yerr=galaxy.v_err, color=INK, ls="none", elinewidth=0.8
    )
    res.axhline(0, color=MUTED, lw=LINE["axis"])
    top = max(
        float(galaxy.v_obs.max()),
        max(float(fits[h].total(galaxy).max()) for h in HALOS),
    )
    ax.set_ylim(0, 1.15 * top)
    res.sharex(ax)
    res.set_ylabel("residual [km/s]")
    res.set_xlabel("radius [kpc]")
    ax.tick_params(labelbottom=False)


def draw_mass_models(sample: dict[str, Galaxy], fits: dict) -> Figure:
    """NGC 3198 and DDO 154 with the three fitted mass models and their
    residuals."""
    titles = {
        "NGC3198": "NGC 3198",
        "DDO154": "DDO 154",
    }
    with figure_style():
        fig, panels = data_panels(2.1, 1.4, 2.1, 1.4, legend=6)
        pairs = (panels[:2], panels[2:])
        for (ax, res), name in zip(pairs, ("NGC3198", "DDO154"), strict=True):
            _models_panel(ax, res, sample[name], fits[name])
            ax.set_title(titles[name])
            res.set_title("measured minus fits")
        _lighten(fig)
        legend_below(fig, panels)
    return finish(fig)


def draw_degeneracy(
    galaxy: Galaxy,
    low: MassModel,
    high: MassModel,
    profiles: dict,
    best: dict,
    y_max: float,
) -> Figure:
    """NGC 2403 with a halo-dominated and a near-maximum disk, both with the
    core, the residuals of both, and the reduced chi-square of the best halo
    at each fixed mass-to-light ratio, with the record's errors and with a
    floor, each curve's minimum, and the maximum disk."""
    r = galaxy.radius
    with figure_style():
        fig, panels = data_panels(2.0, 2.0, 1.6, 2.8, legend=9)
        (first, second, res, chi) = panels
        for ax, model, title, marker, mfc in (
            (first, low, "halo-dominated", "^", COLOURS[0]),
            (second, high, "near-maximum", "o", "none"),
        ):
            _curve(ax, galaxy)
            for speed, name, colour, style, width in (
                (
                    np.sqrt(galaxy.stars_squared(model.stellar)),
                    "stars",
                    COLOURS[3],
                    ":",
                    LINE["data"],
                ),
                (
                    np.sqrt(model.halo_squared(r)),
                    "halo (core)",
                    COLOURS[1],
                    (0, (5, 2, 1, 2)),
                    LINE["model"],
                ),
                (model.total(galaxy), "fit, total", COLOURS[0], "--", LINE["model"]),
            ):
                (line,) = ax.plot(
                    r, speed, color=colour, ls=style, lw=width, label=name
                )
                role(line, "simulated")
            (rest,) = res.plot(
                r,
                galaxy.v_obs - model.total(galaxy),
                ls="none",
                marker=marker,
                ms=3,
                mfc=mfc,
                color=COLOURS[0],
            )
            role(rest, RESIDUAL)
            ax.set_ylim(0, 1.15 * float(galaxy.v_obs.max()))
            ax.set_title(f"{title}, $\\Upsilon$ = {model.stellar:.2f}")
            ax.sharex(first)
            ax.tick_params(labelbottom=False)
        res.sharex(first)
        res.axhline(0, color=MUTED, lw=LINE["axis"])
        res.set_title("first fit ▲, second fit ○")
        res.set_ylabel("residual [km/s]")
        res.set_xlabel("radius [kpc]")
        res.set_ylim(-12, 12)
        for (halo, floor), chi2 in profiles.items():
            style = STYLES[halo]
            thin = floor > 0
            which = f"{100 * floor:.0f} % floor" if thin else "errV"
            # The chi-square profile is processed from the measurement; the
            # panel draws no model beside it (Issue #531). A thin line and an
            # open marker mean the floor.
            (profile,) = chi.plot(
                PROFILE_VALUES,
                chi2,
                color=style["color"],
                ls=style["ls"],
                lw=LINE["guide"] if thin else 2.2,
                label=f"{PROFILE_LABEL[halo]}, {which}",
            )
            role(profile, "processed")
            m = best[(halo, floor)]
            chi.plot(
                m.stellar,
                m.reduced_chi2,
                ls="none",
                marker=style["marker"],
                ms=6,
                mfc="white" if thin else style["color"],
                color=style["color"],
            )
        # The maximum disk, a limit drawn for comparison: a reference
        # (Issue #531).
        limit = chi.axvline(
            y_max, color=MUTED, ls=":", lw=LINE["model"], label="maximum disk"
        )
        role(limit, REFERENCE)
        chi.set_yscale("log")
        chi.set_ylim(0.3, 150)
        chi.set_xlabel("$\\Upsilon$ held fixed [$M_\\odot/L_\\odot$]")
        chi.set_ylabel("reduced χ² [1]")
        chi.set_title("the best halo at each $\\Upsilon$")
        _lighten(fig)
        legend_below(fig, panels)
    return finish(fig)


# The exercises.


def distance_exercise(galaxy: Galaxy) -> None:
    """Exercise 1: NGC 2841 at its adopted distance and a quarter farther."""
    fits = []
    for k, where in ((1.0, "as adopted"), (1.25, "a quarter farther")):
        moved = at_distance(galaxy, k)
        m = fit_mass_model(moved, "iso")
        fits.append(m.stellar)
        print(f"distance {where}: {moved.distance:.1f} Mpc")
        print(f"  core fit: Y = {m.stellar:.2f}")
        print(f"  its reduced chi-square: {m.reduced_chi2:.2f}")
        print(f"  maximum disk: Y = {maximum_disk(moved):.2f}")
    print(f"ratio of the two fitted Y: {fits[1] / fits[0]:.2f}")


def mass_exercise(galaxy: Galaxy, model: MassModel) -> None:
    """Exercise 2: the mass that the last point needs against the mass the
    stars and gas of the core fit supply, both as v^2 r / G."""
    r = float(galaxy.radius[-1])
    needed = galaxy.v_obs[-1] ** 2 * r / G_KPC
    baryons = float(galaxy.baryons_squared(model.stellar)[-1]) * r / G_KPC
    print(f"last point: r = {r:.1f} kpc")
    print(f"its speed: Vobs = {galaxy.v_obs[-1]:.0f} km/s")
    print(f"mass inside it, Vobs^2 r / G: {needed:.2e} M_sun")
    print(f"stars and gas at Y = {model.stellar:.2f}: {baryons:.2e} M_sun")
    print(f"share of the baryons: {baryons / needed:.0%}")


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    sample = load_sample()

    model_check(experiment)
    experiment.number("check-bound", "1e-9")
    experiment.number("check-outer", OUTER, ".0f")

    found = record_table(experiment, sample)
    experiment.number("points", found["points"])
    experiment.number("errv-low", found["errv-low"], ".2f")
    experiment.number("errv-high", found["errv-high"], ".2f")
    experiment.number("radius-low", found["radius-low"], ".2f")
    experiment.number("radius-high", found["radius-high"], ".2f")

    fits = {name: fit_all(sample[name]) for name in GALAXIES}
    fit_table(experiment, sample, fits)
    none = {n: fits[n]["none"] for n in GALAXIES}
    experiment.number("none-low", min(m.reduced_chi2 for m in none.values()), ".0f")
    experiment.number("none-high", max(m.reduced_chi2 for m in none.values()), ".0f")
    short = {
        n: 1 - none[n].total(sample[n])[-1] / sample[n].v_obs[-1] for n in GALAXIES
    }
    experiment.number("short-low", 100 * min(short.values()), ".0f")
    experiment.number("short-high", 100 * max(short.values()), ".0f")
    n3198 = sample["NGC3198"]
    over = none["NGC3198"].total(n3198) - n3198.v_obs
    inner = (n3198.radius >= 4) & (n3198.radius <= 7)
    experiment.number("n3198-y", none["NGC3198"].stellar, ".2f")
    experiment.number("n3198-over-low", over[inner].min(), ".0f")
    experiment.number("n3198-over-high", over[inner].max(), ".0f")
    experiment.number(
        "n3198-over-sigma", at_least((over[inner] / n3198.v_err[inner]).min(), 0)
    )
    experiment.number("n3198-short", -over[-1], ".0f")
    experiment.number("ddo-none-y", none["DDO154"].stellar, ".0f")

    halo_fits = [fits[n][h] for n in GALAXIES for h in ("nfw", "iso")]
    good = [
        fits[n][h].reduced_chi2 for n in ("NGC3198", "NGC2841") for h in ("nfw", "iso")
    ]
    experiment.number("good-low", min(good), ".1f")
    experiment.number("good-high", max(good), ".1f")
    experiment.number("halo-high", max(m.reduced_chi2 for m in halo_fits), ".1f")
    corr = [
        float(fits[n][h].fit.correlation[0, 2])
        for n in GALAXIES
        if n != "DDO154"
        for h in ("nfw", "iso")
    ]
    experiment.number("y-rho-low", min(corr), "+.2f")
    experiment.number("y-rho-high", max(corr), "+.2f")

    rhos = [
        neighbour_correlation(sample[n], fits[n][h]) for n in GALAXIES for h in HALOS
    ]
    bands = [2 / np.sqrt(sample[n].radius.size) for n in GALAXIES]
    experiment.number("rho-low", min(rhos), ".2f")
    experiment.number("rho-high", max(rhos), ".2f")
    experiment.number("band-low", min(bands), ".2f")
    experiment.number("band-high", max(bands), ".2f")

    robust = robustness_table(experiment, sample)
    floor10 = robust["errV + 10 % floor"]
    experiment.number("robust-none", min(row[1] for row in robust.values()), ".1f")
    experiment.number(
        "robust-ratio", at_least(min(row[3] for row in robust.values()), 0)
    )
    systematic = [row for label, row in robust.items() if "floor" not in label]
    experiment.number(
        "robust-none-systematic", at_least(min(row[1] for row in systematic), 0)
    )
    experiment.number(
        "cusp-core-low", at_least(min(row[4] / row[5] for row in robust.values()), 1)
    )
    experiment.number("floor10-cusp", floor10[4], ".2f")
    experiment.number("floor10-core", floor10[5], ".2f")
    y_core = [row[7] for row in systematic]
    y_cusp = [row[6] for row in systematic]
    experiment.number("y-core-low", min(y_core), ".2f")
    experiment.number("y-core-high", max(y_core), ".2f")
    experiment.number("y-cusp-low", min(y_cusp), ".2f")
    experiment.number("y-cusp-high", max(y_cusp), ".2f")

    ddo = sample["DDO154"]
    cusp = fits["DDO154"]["nfw"]
    miss = cusp.total(ddo)[:2] - ddo.v_obs[:2]
    experiment.number("ddo-miss-1", miss[0], ".1f")
    experiment.number("ddo-miss-2", miss[1], ".1f")
    experiment.number("ddo-miss-1-sigma", miss[0] / ddo.v_err[0], ".1f")
    experiment.number("ddo-miss-2-sigma", miss[1] / ddo.v_err[1], ".1f")
    experiment.number("ddo-cusp", cusp.reduced_chi2, ".2f")
    experiment.number("ddo-core", fits["DDO154"]["iso"].reduced_chi2, ".2f")
    gas_share = ddo.gas_squared()[-1] / ddo.v_obs[-1] ** 2
    experiment.number("ddo-gas-share", 100 * gas_share, ".0f")

    bar = sample["NGC2903"]
    bar_fits = fits["NGC2903"]
    below = [bar_fits[h].total(bar)[:2] - bar.v_obs[:2] for h in ("nfw", "iso")]
    experiment.number("bar-low", min(float(b.min()) for b in below), ".0f")
    experiment.number("bar-high", max(float(b.max()) for b in below), ".0f")
    trimmed = outside(bar, BAR_RADIUS)
    trimmed_fits = fit_all(trimmed)
    experiment.number("bar-left-out", int(bar.radius.size - trimmed.radius.size))
    experiment.number("bar-cusp", trimmed_fits["nfw"].reduced_chi2, ".2f")
    experiment.number("bar-core", trimmed_fits["iso"].reduced_chi2, ".2f")
    experiment.number("bar-cusp-all", bar_fits["nfw"].reduced_chi2, ".2f")
    experiment.number("bar-core-all", bar_fits["iso"].reduced_chi2, ".2f")
    experiment.number("bar-max-disk", maximum_disk(bar), ".2f")
    experiment.number("bar-max-disk-trimmed", maximum_disk(trimmed), ".2f")

    n2403 = sample["NGC2403"]
    profiles = {
        (h, f): stellar_profile(n2403, h, PROFILE_VALUES, floor=f)
        / (n2403.radius.size - 3)
        for h in ("nfw", "iso")
        for f in (0.0, FLOORS[0])
    }
    best = {(h, f): fit_mass_model(n2403, h, floor=f) for h, f in profiles}
    core = profiles[("iso", 0.0)]
    minima = [
        k
        for k in range(1, core.size - 1)
        if core[k] < core[k - 1] and core[k] < core[k + 1]
    ]
    low_y = float(PROFILE_VALUES[minima[0]])
    low = fit_mass_model(n2403, "iso", stellar=low_y)
    high = fits["NGC2403"]["iso"]
    y_max = maximum_disk(n2403)
    experiment.number("n2403-y-cusp", fits["NGC2403"]["nfw"].stellar, ".2f")
    experiment.number("n2403-y-core", high.stellar, ".2f")
    experiment.number("n2403-y-low", low_y, ".2f")
    experiment.number("n2403-low-chi2", low.reduced_chi2, ".1f")
    experiment.number("n2403-high-chi2", high.reduced_chi2, ".1f")
    experiment.number("n2403-max-disk", y_max, ".2f")
    experiment.number("n2403-y-cusp-floor", best[("nfw", FLOORS[0])].stellar, ".2f")
    experiment.number("n2403-y-core-floor", best[("iso", FLOORS[0])].stellar, ".2f")
    experiment.number("n2841-y", fits["NGC2841"]["iso"].stellar, ".2f")
    experiment.number("n2841-max-disk", maximum_disk(sample["NGC2841"]), ".2f")

    experiment.figure("fig-curves", partial(draw_curves, sample), provenance=CURVES)
    experiment.figure(
        "fig-mass-models",
        partial(draw_mass_models, sample, fits),
        provenance=MASS_MODELS,
    )
    experiment.figure(
        "fig-degeneracy",
        partial(draw_degeneracy, n2403, low, high, profiles, best, y_max),
        provenance=DEGENERACY,
    )

    with experiment.capture("distance-exercise"):
        distance_exercise(sample["NGC2841"])
    with experiment.capture("mass-exercise"):
        mass_exercise(n3198, fits["NGC3198"]["iso"])
    return experiment


if __name__ == "__main__":
    main(run)
