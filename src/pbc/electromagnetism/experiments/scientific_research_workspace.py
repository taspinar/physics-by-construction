"""The experiment of the capstone "Scientific Research Workspace" (RR8, F155).

It runs the product ``pbc.products.research_workspace`` on its two prepared
examples, as a learner runs them from the command line
(``products/research-workspace/WORKFLOW.md``):

- the **reproduction track**: the spectrum fit of Fixsen et al. (1996)
  regenerated from the committed sample of ``cobe-firas-monopole``, with its
  question archive, its registered criteria, the run graph and its branch
  decisions, the positive control, and the typed rows of the reproduction;
- the **original track**: the coil-loss question on ``ad3-rlc-pilot``, its
  frozen registration, and the registered rules applied to the owner's bench
  session of 2026-11-28, the repository's part of ``ad3-rlc-coil-followup``,
  copied beside the example as the product's README says.

Every number comes from the workspace's own records. Nothing is measured,
no model is called, and no key is used; the rules and the outcome code are
those of the product, unchanged (the follow-up's pin). Run it as a program
to write the figures and numbers of the page:

    uv run --locked --no-dev \\
        python -m pbc.electromagnetism.experiments.scientific_research_workspace out
"""

import shutil
import tempfile
import tomllib
from functools import partial
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from pbc.data import REPO_ROOT, SAMPLES_DIR
from pbc.data.figure_provenance import REFERENCE, FigureProvenance, role
from pbc.data.plotting import COLOURS, data_panels, legend_below
from pbc.data.reference import ad3_rlc_coil_followup, cobe_firas
from pbc.experiment import Experiment, main
from pbc.figure_language import LINE, MUTED, figsize, figure_style, finish
from pbc.products.research_workspace import coil, firas, original, project, registration
from pbc.products.research_workspace import discrepancy as d

EXAMPLES = REPO_ROOT / "products" / "research-workspace" / "examples"
FIRAS_EXAMPLE = EXAMPLES / "firas"
COIL_EXAMPLE = EXAMPLES / "coil-loss"
FOLLOWUP_DATA = SAMPLES_DIR / ad3_rlc_coil_followup.DATASET
# The records of the bench session the workspace reads (the product's
# README, "The follow-up's evidence"): the two templates and every sweep
# attempt's export, the early M0 included.
SESSION_FILES = ("session.toml", "readings.toml")
SESSION_SWEEPS = ("M0", "M0-repeat", "M1", "M2", "M3", "M5")
VERDICTS = COIL_EXAMPLE / "followup-2026-11-28.toml"
# The meter's readings of M4, in the order the registration names them.
READING_NAMES = {
    coil.ZERO_BEFORE: "the shorted leads, before",
    coil.DC_BB: "the coil in the breadboard",
    coil.DC_OUT: "the coil out of the breadboard",
    coil.RS_BB: "the 100 ohm resistor in the breadboard",
    coil.ZERO_AFTER: "the shorted leads, after",
}

# The highest wavenumbers the enlarged residual panel leaves out: their one-sigma
# bars are the longest and set the scale of the full panel.
FAR = 2

# The branch every nested branch is compared with: it is not decided.
BASELINE = {"b0": "the baseline of b1"}
SPECTRUM_FIGURE = FigureProvenance(
    status="processed",
    dataset="cobe-firas-monopole",
    artifact="calibrated-observation",
    combines=("simulated",),
    processing="The file firas_monopole_spec_v1.txt of LAMBDA, unmodified (the"
    " monopole of column 2, the residual of Table 4 in column 3 with its"
    " 1-sigma column 4); the blackbody at the fitted temperature, the residual"
    " left by the workspace's refit of dT and the Galactic term (branch b1), and"
    " the shape of a Compton distortion at the regenerated 95 % bound on y"
    " (branch b2): the workspace's analysis, not part of the record.",
)
CHANNELS_FIGURE = FigureProvenance(
    status="processed",
    dataset="ad3-rlc-coil-followup",
    processing="The same-node sweep M3 of the session of 2026-11-28 (both"
    " probes at W1), as the workspace reads it at the 13 coarse frequencies of"
    " the registration: the phase and the gain of channel 2 over channel 1 from"
    " the phasor fits of the physics lab's records, drawn as the phase"
    " difference and the gain minus one. The registered thresholds of a"
    " measurable mismatch are reference lines. No multimeter reading enters.",
)


# -- the two tracks, as a learner runs them -------------------------------------


def run_reproduction(directory: Path) -> dict:
    """The reproduction track on its example, and the project's summary."""
    project.run(FIRAS_EXAMPLE, directory)
    return project.summary(directory)


def copy_session(example: Path) -> Path:
    """The coil-loss example with the bench session beside it, in
    ``example``: the steps of the product's README, done in Python."""
    shutil.copytree(COIL_EXAMPLE, example)
    session = example / "session"
    session.mkdir()
    recorded = ad3_rlc_coil_followup.session_dir(FOLLOWUP_DATA)
    for name in SESSION_FILES:
        shutil.copy2(recorded / name, session / name)
    for name in SESSION_SWEEPS:
        shutil.copytree(recorded / name, session / name)
    return example


def run_original(scratch: Path) -> dict:
    """The original track on the coil-loss example with the owner's session,
    and the project's summary."""
    example = copy_session(scratch / "coil-example")
    directory = scratch / "coil-followup"
    original.run(example, directory)
    return original.summary(directory)


def recorded_verdicts() -> dict:
    """The verdicts and the revised claim of part 2b, as recorded."""
    return tomllib.loads(VERDICTS.read_text(encoding="utf-8"))


# -- the rows of the tables -------------------------------------------------------


def question_rows(archive) -> list[tuple[str, str, str, str]]:
    """The last decision on each question of an archive, in its order."""
    last = {}
    for entry in archive:
        last[entry.idea.key] = entry
    return [
        (key, entry.decision, entry.reason, entry.revisit)
        for key, entry in last.items()
    ]


def branch_rows(summary: dict) -> list[tuple[str, str, str, str, str]]:
    fits = summary["fits"]
    decided = {b.branch: b for b in firas.decide(fits)}
    rows = []
    for branch in ("b0", "b1", "b2", "b3", "b4", "b5"):
        first = fits[branch][0]
        fitted = ", ".join(p for p in firas.PARAMETERS if p in first.parameters)
        rows.append(
            (
                branch,
                fitted,
                f"{first.chi2:.2f} / {first.dof}",
                f"{first.temperature:.6f}",
                decided[branch].decision
                if branch in decided
                else BASELINE.get(branch, "reported"),
            )
        )
    return rows


def reproduction_rows(summary: dict) -> list[tuple[str, str, str, str, str]]:
    rows = []
    status = summary["status"]
    for number, row in enumerate(summary["rows"], start=1):
        rows.append(
            (
                row.quantity,
                d.verdict_text(row),
                row.type or "",
                row.check.name if row.check else "",
                status[f"row-{number}"],
            )
        )
    return rows


def explanation_rows(registered) -> list[tuple[str, str, str]]:
    return [
        (e.name, e.statement, ", ".join(e.predicts)) for e in registered.explanations
    ]


def control_rows(controls: dict) -> list[tuple[str, int, str, str, str]]:
    """Per control: the seeds, and the outcomes they gave (one value when all
    seeds agree)."""
    rows = []
    for name, results in controls["results"].items():

        def seen(field, results=results):
            return ", ".join(sorted({str(r[field]) for r in results}))

        rows.append((name, len(results), seen("g1"), seen("g2"), seen("precondition")))
    return rows


def reading_rows(data_dir: Path) -> list[tuple[str, str, float, str]]:
    """One row per quantity of M4: its three readings, as recorded."""
    by_quantity: dict[str, list] = {}
    for reading in ad3_rlc_coil_followup.readings(data_dir):
        by_quantity.setdefault(reading.quantity, []).append(reading)
    return [
        (
            quantity,
            READING_NAMES[quantity],
            readings[0].range_ohm,
            ", ".join(f"{r.value_ohm:.1f}" for r in readings),
        )
        for quantity, readings in by_quantity.items()
    ]


def attempt_rows(data_dir: Path) -> list[tuple[str, int, str, str]]:
    return [
        (a.measurement, a.attempt, a.outcome, a.reason or "")
        for a in ad3_rlc_coil_followup.attempts(data_dir)
    ]


# -- the figures --------------------------------------------------------------


def draw_spectrum(summary: dict) -> Figure:
    """The monopole against the blackbody at the fitted temperature, and the
    residuals: Table 4's with their 1-sigma bars, the one the workspace's
    refit (b1) leaves, and a Compton distortion at the regenerated 95 % bound
    on y (b2), for scale. The last panel leaves out the FAR highest
    wavenumbers, whose long bars set the scale of the panel above it."""
    spectrum = cobe_firas.read_spectrum(SAMPLES_DIR / cobe_firas.DATASET)
    b1 = summary["fits"]["b1"][0]
    b2 = summary["fits"]["b2"][0]
    nu = spectrum.wavenumber
    templates = firas.shapes(spectrum, spectrum.t_ref)
    # The residual the refit leaves: Table 4's minus the fitted templates.
    model = sum(b1.parameters[name] * templates[name] for name in b1.parameters)
    left = spectrum.residual - model
    distortion = b2.bound(firas.COMPTON) * templates[firas.COMPTON]
    fine = np.linspace(nu.min(), nu.max(), 300)
    most = slice(None, -FAR)
    with figure_style():
        fig, (top, every, near) = data_panels(2.0, 1.7, 2.4, legend=5)
        points = {"color": COLOURS[0], "marker": "o", "ms": 3.0, "ls": "none"}
        bars = top.errorbar(
            nu, spectrum.monopole, yerr=spectrum.sigma / cobe_firas.KJY_PER_MJY,
            label="FIRAS monopole", **points,
        )  # fmt: skip
        role(bars, "processed")
        (line,) = top.plot(
            fine, cobe_firas.planck(fine, b1.temperature), ls="--",
            color=COLOURS[1], lw=LINE["model"],
            label="blackbody at the fitted $T_0$",
        )  # fmt: skip
        role(line, "simulated")
        top.set_ylabel("intensity [MJy/sr]")
        top.set_title("Monopole and blackbody")
        for ax, shown in ((every, slice(None)), (near, most)):
            ax.sharex(top)
            bars = ax.errorbar(
                nu[shown], spectrum.residual[shown], yerr=spectrum.sigma[shown],
                label="Table 4 residual, one sigma",
                **{**points, "color": COLOURS[3], "marker": "D"},
            )  # fmt: skip
            role(bars, "processed")
            (line,) = ax.plot(
                nu[shown], left[shown], ls="none", marker="s", mfc="none", ms=6.0,
                color=COLOURS[2], label="residual after the refit",
            )  # fmt: skip
            role(line, "processed")
            (line,) = ax.plot(
                nu[shown], distortion[shown], ls=":", color=MUTED, lw=LINE["model"],
                label="$y$ at its 95 % bound",
            )  # fmt: skip
            role(line, "simulated")
            ax.axhline(0.0, color=MUTED, lw=LINE["axis"])
            ax.set_ylabel("residual [kJy/sr]")
        every.set_title("Residuals, by construction alike")
        near.set_title("The same, without the last two")
        near.set_xlabel("wavenumber [cm$^{-1}$]")
        legend_below(fig, (top, every, near))
    return finish(fig)


def draw_channels(summary: dict) -> Figure:
    """The two channels' relative response on one node (M3), as the
    workspace reads it, against the registered thresholds."""
    series = summary["followup"]["outcome"]["series"]
    khz = coil.coarse_frequencies() / 1e3
    with figure_style():
        fig, (top, bottom) = plt.subplots(
            2, 1, figsize=figsize("pair", legend=2), sharex=True
        )
        marks = {"color": COLOURS[0], "marker": "o", "ms": 4.0, "lw": LINE["data"]}
        (line,) = top.plot(khz, series["dphi_deg"], label="measured, M3", **marks)
        role(line, "processed")
        (bottom_line,) = bottom.plot(khz, series["dg"], **marks)
        role(bottom_line, "processed")
        for ax, threshold in (
            (top, coil.MISMATCH_PHASE_DEG),
            (bottom, coil.MISMATCH_GAIN),
        ):
            for sign in (1.0, -1.0):
                guide = ax.axhline(
                    sign * threshold, color=MUTED, ls="--", lw=LINE["guide"],
                    label="registered threshold" if sign > 0 and ax is top else None,
                )  # fmt: skip
                role(guide, REFERENCE)
            ax.axhline(0.0, color=MUTED, lw=LINE["axis"])
            ax.set_xscale("log")
        top.set_ylabel("phase difference [deg]")
        top.set_title("Channel 2 against channel 1: phase")
        bottom.set_ylabel("gain minus one [dimensionless]")
        bottom.set_xlabel("frequency [kHz]")
        bottom.set_title("Channel 2 against channel 1: gain")
        top.legend(loc="lower center", bbox_to_anchor=(0.5, 1.2), ncols=1)
    return finish(fig, grid=True)


# -- the experiment -------------------------------------------------------------


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    with tempfile.TemporaryDirectory() as name:
        scratch = Path(name)
        firas_summary = run_reproduction(scratch / "firas")
        coil_summary = run_original(scratch)
    reproduction(experiment, firas_summary)
    original_track(experiment, coil_summary)
    return experiment


def reproduction(experiment: Experiment, summary: dict) -> None:
    sources = {s.id: s for s in summary["sources"]}
    records = summary["records"]
    b1, b4 = records["b1/fit"], records["b4/fit"]
    experiment.table(
        "firas-questions",
        question_rows(summary["archive"]),
        [
            ("question", "", ""),
            ("decision", "", ""),
            ("reason", "", ""),
            ("revisit when", "", ""),
        ],
        "The questions the reproduction track considered, each assessed before"
        " any run and archived with its decision.",
    )
    experiment.number("t-ref", summary["fits"]["b1"][0].t_ref, ".3f")
    experiment.number("t-published", sources["t0"].value, ".3f")
    experiment.number("t-published-error", sources["t0"].uncertainty, ".3f")
    experiment.number("t-fit", b1["t_fit_K"], ".6f")
    experiment.number("t-fit-b4", b4["t_fit_K"], ".6f")
    experiment.number("b4-reference", firas.BRANCHES["b4"]["reference"], ".3f")
    experiment.number("dt", b1["dT_microK"], ".2f")
    experiment.number("sigma-dt", b1["sigma_dT_microK"], ".2f")
    experiment.number("rms", b1["rms_ppm"], ".2f")
    experiment.number("rms-published", sources["rms"].value, ".0f")
    experiment.number("delta-chi2", firas.DELTA_CHI2, ".0f")
    experiment.number("points", int(b1["points"]), "d")
    experiment.table(
        "firas-branches",
        branch_rows(summary),
        [
            ("branch", "", ""),
            ("fitted", "", ""),
            ("chi-square / dof", "", ""),
            ("T_fit (K)", "", ""),
            ("decision", "", ""),
        ],
        "The branches of the stage fit and the decision the declared criterion"
        " gives: a branch that adds a parameter continues only when it lowers"
        " chi-square by more than its threshold; b4 (another reference) and b5"
        " (the high frequencies left out) add none and are always reported.",
    )
    control = summary["control"]
    experiment.number("control-seeds", control.seeds, "d")
    experiment.number("control-t", control.recovered_t, "d")
    experiment.number("control-y", control.recovered_y, "d")
    experiment.number("control-required", control.required, "d")
    experiment.number(
        "control-verdict",
        "passed"
        if min(control.recovered_t, control.recovered_y) >= control.required
        else "failed",
    )
    experiment.table(
        "firas-rows",
        reproduction_rows(summary),
        [
            ("quantity", "", ""),
            ("verdict", "", ""),
            ("type", "", ""),
            ("supporting check", "", ""),
            ("claim status", "", ""),
        ],
        "The rows of the reproduction, each decided by its registered criterion:"
        " a verdict other than reproduced carries a type and the recorded check"
        " that supports it.",
    )
    status = summary["status"]
    counts = {s: list(status.values()).count(s) for s in sorted(set(status.values()))}
    experiment.number("firas-claims", len(status), "d")
    experiment.number(
        "firas-claim-counts", ", ".join(f"{n} {s}" for s, n in counts.items())
    )
    reproduced = [r for r in summary["rows"] if r.verdict == d.REPRODUCED]
    experiment.number("rows", len(summary["rows"]), "d")
    experiment.number("rows-reproduced", len(reproduced), "d")
    experiment.number(
        "rows-not-reproduced",
        sum(r.verdict == d.NOT_REPRODUCED for r in summary["rows"]),
        "d",
    )
    experiment.number(
        "rows-post-hoc", sum(bool(r.post_hoc) for r in summary["rows"]), "d"
    )
    findings = [
        e.content
        for e in summary["log"].entries
        if e.kind == "finding" and e.content.get("kind") == "evidence"
    ]
    experiment.number("open-finding", findings[-1]["key"])
    experiment.number("problems", len(summary["problems"]), "d")
    experiment.figure(
        "fig-firas-spectrum",
        partial(draw_spectrum, summary),
        provenance=SPECTRUM_FIGURE,
    )


def original_track(experiment: Experiment, summary: dict) -> None:
    registered = registration_of(summary)
    freeze = summary["freeze"]
    follow = summary["followup"]
    outcome = follow["outcome"]
    values = outcome["values"]
    experiment.table(
        "coil-explanations",
        explanation_rows(registered),
        [
            ("explanation", "", ""),
            ("what it says", "", ""),
            ("the outcome it predicts", "", ""),
        ],
        "The five explanations of the frozen registration and the one outcome of"
        " its rules each predicts; no outcome is predicted by two.",
    )
    problems = registration.discriminates(registered)
    experiment.number(
        "discriminates", "; ".join(problems) if problems else "no problem"
    )
    experiment.number("freeze-commit", freeze.commit[:12])
    experiment.number("freeze-digest", freeze.digest[:16])
    pilot = summary["pilot"]
    experiment.number("pilot-r-l0", pilot["R_L0"], ".1f")
    trial = summary["controls"]
    experiment.table(
        "coil-controls",
        control_rows(trial),
        [
            ("control", "", ""),
            ("seeds", "", "d"),
            ("G1", "", ""),
            ("G2", "", ""),
            ("precondition met", "", ""),
        ],
        "The simulated positive controls: whole sessions written in the owner's"
        " format under each explanation and read by the same code; the outcomes"
        " their seeds gave.",
    )
    cases = summary["boundaries"]["cases"]
    experiment.number("boundary-cases", len(cases), "d")
    experiment.number("boundary-passed", sum(c["passed"] for c in cases), "d")
    experiment.table(
        "coil-attempts",
        attempt_rows(FOLLOWUP_DATA),
        [
            ("measurement", "", ""),
            ("attempt", "", "d"),
            ("outcome", "", ""),
            ("reason", "", ""),
        ],
        "Every sweep attempt of the session of 2026-11-28, as the owner recorded"
        " it in session.toml; the early M0 is kept.",
    )
    experiment.table(
        "coil-readings",
        reading_rows(FOLLOWUP_DATA),
        [
            ("quantity", "", ""),
            ("what was read", "", ""),
            ("range", "ohm", ",.0f"),
            ("readings", "ohm", ""),
        ],
        "The multimeter's readings of M4 as recorded in readings.toml (the second"
        " set, on the 200 ohm range).",
    )
    low, high = values["resistor_band_low"], values["resistor_band_high"]
    experiment.number("r-s-bb", values["R_s_bb"], ".2f")
    experiment.number("zero", values["z"], ".2f")
    experiment.number("band-low", low, ".1f")
    experiment.number("band-high", high, ".1f")
    experiment.number("d", values["D"], ".2f")
    experiment.number("u", values["u_G1"], ".2f")
    experiment.number("crossing-shift", values["crossing_M1_minus_M0_hz"], ".1f")
    experiment.number("max-dphi", values["max_abs_dphi_deg"], ".2f")
    experiment.number("max-dg", values["max_abs_dg"], ".3f")
    experiment.number("phase-threshold", coil.MISMATCH_PHASE_DEG, "g")
    experiment.number("gain-threshold", coil.MISMATCH_GAIN, "g")
    experiment.number("g1", outcome["g1"])
    experiment.number("g2", outcome["g2"])
    experiment.number("g1-pilot", outcome["g1_pilot"])
    experiment.number("precondition", "met" if outcome["precondition"] else "not met")
    experiment.number("deviations", "; ".join(follow["deviations"]))
    experiment.number("exploratory", len(follow["exploratory"]), "d")
    experiment.table(
        "coil-outcomes",
        [
            ("G1", "D, u (ohm)", f"{values['D']:.2f}, {values['u_G1']:.2f}",
             outcome["g1"]),
            ("G2", "Rise, u_hi (ohm)",
             f"{values['Rise']:.2f}, {values['u_hi']:.2f}", outcome["g2"]),
            ("G2", "P0, P1 (deg)", f"{values['P0_deg']:.2f}, {values['P1_deg']:.2f}",
             outcome["g2"]),
            ("G2", "largest |dphi| (deg), |dg|",
             f"{values['max_abs_dphi_deg']:.2f}, {values['max_abs_dg']:.3f}",
             outcome["g2"]),
            ("precondition", "L, C against pilot run 3 (%)",
             f"{100 * values['identity_L_relative']:.1f},"
             f" {100 * values['identity_C_relative']:.1f}",
             "met" if outcome["precondition"] else "not met"),
        ],
        [
            ("rule", "", ""),
            ("quantities", "", ""),
            ("values", "", ""),
            ("outcome", "", ""),
        ],
        "The registered rules applied by the pinned outcome code to the session"
        " of 2026-11-28: the quantities each rule reads, and its outcome.",
    )  # fmt: skip
    verdicts = recorded_verdicts()
    experiment.table(
        "coil-decisions",
        [(v["subject"], v["decision"], v["by"]) for v in verdicts["decision"]],
        [("subject", "", ""), ("decision", "", ""), ("by", "", "")],
        "The verdicts and the revised claim of the follow-up, as recorded in"
        " followup-2026-11-28.toml and entered into the project's log.",
    )
    claim = next(
        v["reason"] for v in verdicts["decision"] if v["decision"] == "revised"
    )
    # As the page prints it: Pandoc's smart punctuation turns the recorded
    # apostrophes into typographic ones, and the page is compared by its text.
    experiment.number("revised-claim", claim.replace("'", "\u2019"))
    status = summary["status"]
    experiment.number("coil-claims", len(status), "d")
    experiment.number("coil-problems", len(summary["problems"]), "d")
    experiment.figure(
        "fig-channels", partial(draw_channels, summary), provenance=CHANNELS_FIGURE
    )


def registration_of(summary: dict) -> registration.Registration:
    return summary["registration"]


if __name__ == "__main__":
    main(run)
