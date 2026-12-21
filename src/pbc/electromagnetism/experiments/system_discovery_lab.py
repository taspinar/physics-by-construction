"""The experiment of the capstone "System Discovery Lab" (MD10, F148).

It runs the product ``pbc.products.discovery_lab`` as a learner runs it
from the command line (``products/discovery-lab/WORKFLOW.md``), one short
session of each kind at seed 1, and reads the registered results that the
product's commands computed once, in the registered order:

- **sessions run now**: a decided case (C2a, the series RLC against the RC
  low-pass), the equivalent networks at their terminal (U1) and with the
  internal node (C1), the coupled pair (C3 at its largest but one
  coupling), the recorded track on R2 (the series RLC export) under the
  registered fit SS, and the thermal transfer (TH-a and TH-b);
- **counts read from the results files**: the controls and the comparison
  of strategies (``results/registered/``), the recorded track under both
  fit methods (``results/registered-2a/``), and the thermal scenarios
  (``results/registered-2b/``). The page never recomputes them: their
  commands take minutes to hours.

Nothing is measured, no model is called, and no key is used. The recorded
track reads the published records of ``ad3-rlc-pilot`` and
``ad3-bench-2026-11`` read only. Run it as a program to write the figures
and numbers of the page:

    uv run --locked --no-dev \\
        python -m pbc.electromagnetism.experiments.system_discovery_lab out
"""

import json
import tempfile
from collections.abc import Mapping, Sequence
from functools import partial
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from pbc.data import REPO_ROOT
from pbc.data.figure_provenance import REFERENCE, role
from pbc.data.plotting import COLOURS
from pbc.experiment import Experiment, main
from pbc.figure_language import LINE, MUTED, figsize, figure_style, finish
from pbc.products.discovery_lab import calibrate, controls, recorded, transfer
from pbc.products.discovery_lab import registration as reg
from pbc.products.discovery_lab.family import f5a_to_f5b, member

RESULTS = REPO_ROOT / "products" / "discovery-lab" / "results"
PART_1 = RESULTS / "registered"
PART_2A = RESULTS / "registered-2a"
PART_2B = RESULTS / "registered-2b"
# The committed files of the recorded track that the page reads: the files
# recorded.FILES and recorded.CALIBRATION_FILES name, written here with
# literal parts so that the lesson's input digest follows them (the test
# checks that they agree).
RECORDED_SS = PART_2A / "recorded-ss.json"
RECORDED_MS5 = PART_2A / "recorded-ms5.json"
RECORDED_CALIBRATION = PART_2A / "calibration-recorded-ss.json"
SEED = 1
# The sessions the page runs now, by the key of their registered run.
DECIDED = "C2a"
EQUIVALENT = "U1"
SECOND_NODE = "C1"
COUPLED = "C3 k=0.022021"
RECORD = "R2"
# The runs whose candidates include F4: their sessions are reproducible bit
# for bit only on the recording environment (the README's limitation 1).
F4_RUNS = ("C3", "C7a", "(b)")
# Registration 10: the C3 couplings, in the order of the results file.
C3 = "C3 k="
# The sine settings of the structural grid G of a driving-point scenario,
# with the internal node (registration 9).
NODES = (reg.TERMINAL, reg.INTERNAL)
# The bounds below which a quantity is round-off: Delta_struct of U1's
# equivalent pair, and the terminal difference of F5a and F5b in units of
# one SE.
ROUND_OFF_DELTA = 1e-15
ROUND_OFF_SE = 1e-9
# The floor of the figure's lower axis, where a difference of exactly zero
# is drawn (in units of one SE).
FLOOR = 1e-12


# -- the registered results, as committed --------------------------------------


def read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def registered() -> dict[str, Any]:
    """The committed results files the page reads (none is recomputed)."""
    return {
        "calibration": read(PART_1 / calibrate.FILE),
        "controls": read(PART_1 / controls.FILE),
        "comparison": read(PART_1 / "comparison.json"),
        "recorded": {reg.SS: read(RECORDED_SS), reg.MS5: read(RECORDED_MS5)},
        "recorded_calibration": read(RECORDED_CALIBRATION),
        "thermal": read(PART_2B / transfer.FILE),
        "thermal_calibration": read(PART_2B / transfer.CALIBRATION_FILE),
    }


def entry(results: Mapping[str, Any], key: str) -> dict[str, Any]:
    return next(e for e in results["entries"] if e["key"] == key)


def registered_session(results: Mapping[str, Any], key: str, seed: int) -> dict:
    """The registered session of ``key`` at ``seed`` in a results file."""
    found = entry(results, key)
    return found["sessions"][list(found["seeds"]).index(seed)]


def is_f4_run(key: str) -> bool:
    return key.startswith(F4_RUNS)


# -- the sessions, as a learner runs them --------------------------------------


def runs() -> dict[str, reg.Run]:
    return {r.key: r for r in (reg.u1(), *reg.controls())}


def run_now(run: reg.Run, calibration: Mapping[str, Any], digest: str):
    """One session of ``run`` at seed 1 with the registered calibration's
    thresholds, as ``controls`` runs it."""
    thresholds = calibrate.thresholds(run.scenario, calibration)
    return controls.session_of(run, SEED, thresholds, digest)


def outcome_text(outcome: str, decided: str | None, group, label: str) -> str:
    text = outcome
    if decided:
        text += f" ({decided})"
    elif group:
        text += " {" + ", ".join(group) + "}"
    if label:
        text += f"; {label}"
    return text


def session_text(result) -> str:
    return outcome_text(result.outcome, result.decided, result.tie_group, result.label)


def summary_text(summary: Mapping[str, Any]) -> str:
    return outcome_text(
        summary["outcome"],
        summary.get("decided"),
        summary.get("tie_group") or (),
        # A recorded analysis names itself in "label"; rule 5.6's label is
        # "label_5_6" there.
        summary.get("label_5_6", summary.get("label", "")),
    )


def withheld_text(result) -> str:
    if not result.frozen:
        return "nothing frozen"
    return "passed" if result.withheld_passed else "failed"


def recorded_now(data: Mapping[str, Any], scratch: Path) -> dict[str, Any]:
    """The recorded track on R2 under SS, run now with the committed
    calibration of the recorded designs (both analyses)."""
    record = next(r for r in recorded.records() if r.key == RECORD)
    digest = calibrate.digest(RECORDED_CALIBRATION)
    return recorded.run_record(record, data, digest, reg.SS, scratch)


def thermal_now(data: Mapping[str, Any]) -> list:
    """One session of TH-a and one of TH-b at seed 1 (strategy S3)."""
    return [
        transfer.run_session(run, SEED, transfer.thresholds(run, data))
        for run in reg.thermal_runs()
    ]


# -- the rows of the tables ----------------------------------------------------


def control_rows(results: Mapping[str, Any]) -> list[tuple]:
    """One row per registered control but C3 (shown in its figure), and one
    row for C3 as a whole."""
    rows = []
    c3 = [e for e in results["entries"] if e["key"].startswith(C3)]
    for e in results["entries"]:
        if e["key"].startswith(C3):
            if e is c3[0]:
                failed = [x for x in c3 if x["passed"] is False]
                rows.append(
                    (
                        "C3",
                        "transfer-f4(k)",
                        "F2, F4",
                        "by band of k (the figure)",
                        f"{len(c3)} couplings",
                        f"failed at {len(failed)}, not banded at "
                        f"{sum(x['passed'] is None for x in c3)}",
                    )
                )
            continue
        if e["key"] == "C5":
            observed = ", ".join(f"{p} {n}" for p, n in e["covered"].items())
            rows.append(
                (
                    "C5",
                    e["scenario"],
                    ", ".join(e["candidates"]),
                    e["correct_is"],
                    f"covered: {observed} of {e['trials']}",
                    "passed" if e["passed"] else "failed",
                )
            )
            continue
        rows.append(
            (
                e["key"],
                e["scenario"],
                ", ".join(e["candidates"]),
                e["correct_is"],
                f"{e['correct']} correct, {e['wrong']} wrong of 40",
                "passed" if e["passed"] else "failed",
            )
        )
    return rows


def comparison_rows(results: Mapping[str, Any]) -> list[tuple]:
    rows = []
    for e in results["entries"]:
        rates = e["rates"]
        rows.append(
            (
                e["key"],
                e["strategy"],
                rates["correct"]["count"],
                rates["wrong"]["count"],
                rates["budget ended"]["count"],
                e["median_readings"],
                e["withheld_pass"]["count"],
            )
        )
    return rows


COMBINATIONS = (
    (reg.SS, "primary", "(i) SS, unscaled: the outcome of record"),
    (reg.SS, "secondary", "(ii) SS, Birge-scaled (secondary)"),
    (reg.MS5, "primary", "(iii) MS5, unscaled (secondary method)"),
    (reg.MS5, "secondary", "(iv) MS5, Birge-scaled"),
)


def frozen_text(analysis: Mapping[str, Any]) -> str:
    return ", ".join(
        f"{f['candidate']} {f['withheld_category']}" for f in analysis["frozen"]
    )


def recorded_rows(results: Mapping[str, Mapping[str, Any]]) -> list[tuple]:
    """One row per record and combination of fit method and analysis."""
    rows = []
    keys = [r["record"] for r in results[reg.SS]["records"]]
    for key in keys:
        for method, analysis, label in COMBINATIONS:
            found = next(r for r in results[method]["records"] if r["record"] == key)
            a = found[analysis]
            rows.append(
                (key, label, summary_text(a), frozen_text(a) or "nothing frozen")
            )
    return rows


def thermal_rows(results: Mapping[str, Any]) -> list[tuple]:
    rows = []
    for e in results["entries"]:
        counts = e["counts"]
        outcomes = ", ".join(f"{o}: {n}" for o, n in counts["outcomes"].items())
        for setting, c in counts["withheld_settings"].items():
            rows.append(
                (
                    e["key"],
                    outcomes,
                    setting,
                    c["passed"],
                    c["failed"],
                    c["not evaluable"],
                )
            )
    return rows


def fit_rows(look: Mapping[str, Any]) -> list[tuple]:
    return [
        (name, f["chi2"], f["dof"], "yes" if f["accepted"] else "no")
        for name, f in look["fits"].items()
    ]


# -- the figures ---------------------------------------------------------------


def c3_series(results: Mapping[str, Any]) -> dict[str, Any]:
    """Per coupling of C3: D_truth, the threshold T(F4, F2), lambda_up, and
    the counts of each outcome, as the controls file holds them."""
    c3 = [e for e in results["entries"] if e["key"].startswith(C3)]
    names = ("decided F4", "inconclusive, F2 suffices", "outside the family")
    return {
        "k": np.array([e["k"] for e in c3]),
        "d_truth": np.array([e["D_truth"] for e in c3]),
        "threshold": c3[0]["T(F4,F2)"],
        "lambda_up": c3[0]["lambda_up"],
        "counts": {n: np.array([e["counts"].get(n, 0) for e in c3]) for n in names},
        "band": [e["band"] for e in c3],
        "passed": [e["passed"] for e in c3],
    }


def draw_discriminability(series: Mapping[str, Any]) -> Figure:
    """C3: the noise-free discriminability D_truth of F4 against F2 at the
    budget, against the coupling k, with the threshold T and lambda_up; and
    the outcomes of the 40 sessions at each k."""
    k = series["k"]
    styles = {
        "decided F4": {"marker": "o", "ls": "-"},
        "inconclusive, F2 suffices": {"marker": "s", "ls": "--", "mfc": "none"},
        "outside the family": {"marker": "^", "ls": ":"},
    }
    # The legend in the words of the page, not the results file's keys.
    words = {
        "decided F4": "decided for the coupled resonators",
        "inconclusive, F2 suffices": "inconclusive, the RLC circuit suffices",
        "outside the family": "outside the family",
    }
    with figure_style():
        fig, (top, bottom) = plt.subplots(
            2, 1, figsize=figsize("pair", legend=6), sharex=True
        )
        (line,) = top.loglog(
            k, series["d_truth"], color=COLOURS[0], marker="o", ms=4.0,
            lw=LINE["model"], label="noise-free distance at the budget",
        )  # fmt: skip
        role(line, "simulated")
        for value, ls, name in (
            (series["threshold"], "--", "threshold $T$"),
            (series["lambda_up"], ":", r"upper band, $\lambda_\mathrm{up}$"),
        ):
            guide = top.axhline(value, color=MUTED, ls=ls, lw=LINE["guide"], label=name)
            role(guide, REFERENCE)
        top.set_ylabel("distance [dimensionless]")
        top.set_title("How far the coupled pair is from the RLC circuit")
        for index, (name, counts) in enumerate(series["counts"].items()):
            (line,) = bottom.plot(
                k, counts, color=COLOURS[index], ms=5.0, lw=LINE["data"],
                label=words[name], **styles[name],
            )  # fmt: skip
            role(line, "simulated")
        bottom.set_xscale("log")
        bottom.set_ylim(-2, 42)
        bottom.set_ylabel("sessions of 40")
        bottom.set_xlabel("coupling k [dimensionless]")
        bottom.set_title("The outcomes of the 40 sessions at each k")
        handles = top.get_legend_handles_labels()
        more = bottom.get_legend_handles_labels()
        bottom.legend(
            handles[0] + more[0], handles[1] + more[1], loc="upper center",
            bbox_to_anchor=(0.5, -0.3), ncols=1,
        )  # fmt: skip
    return finish(fig, grid=True)


def equivalent_series(scale: float) -> dict[str, Any]:
    """The driving-point responses of U1's truth as F5a and of its F5b
    equivalent at the terminal and at the internal node, over the
    structural grid G, and their differences in units of ``scale``."""
    truth = reg.TRUTH_F5A
    natural = {
        "F5a": (truth.value("R1"), truth.value("R2"), truth.value("C")),
        "F5b": f5a_to_f5b(truth.value("R1"), truth.value("R2"), truth.value("C")),
    }
    frequencies = np.array(reg.G_FREQUENCIES)
    found: dict[str, Any] = {"f_khz": frequencies / 1e3, "scale": scale}
    for node_index, node in enumerate(NODES):
        settings = [
            reg.Setting(node_index, float(f), reg.AMPLITUDE_V) for f in frequencies
        ]
        for name, x in natural.items():
            m = member(name)
            found[(name, node)] = m.predict(
                m.fitted(x), settings, NODES, reg.DRIVING_POINT
            )
        difference = found[("F5a", node)] - found[("F5b", node)]
        found[("difference", node)] = np.abs(difference[:, 0]) / scale
    return found


def draw_equivalent_networks(series: Mapping[str, Any]) -> Figure:
    """The gain of the two RC networks at the terminal (one curve) and at
    the internal node (two), and their difference in ln gain over the noise
    of one development reading. A difference of exactly zero is drawn at
    the floor of the lower axis, ``FLOOR``."""
    f = series["f_khz"]
    with figure_style():
        fig, (top, bottom) = plt.subplots(
            2, 1, figsize=figsize("pair", legend=7), sharex=True
        )
        for node, colour in zip(NODES, (COLOURS[0], COLOURS[1]), strict=True):
            for name, ls, marker in (("F5a", "-", None), ("F5b", "--", "o")):
                (line,) = top.semilogx(
                    f, series[(name, node)][:, 0], color=colour, ls=ls,
                    marker=marker, ms=3.0, mfc="none", lw=LINE["model"],
                    label=f"{name}, {node} node",
                )  # fmt: skip
                role(line, "simulated")
        top.set_ylabel("ln gain [dimensionless]")
        top.set_title("Same terminal, different inside")
        for node, colour, marker in (
            (NODES[0], COLOURS[0], "o"),
            (NODES[1], COLOURS[1], "s"),
        ):
            (line,) = bottom.loglog(
                f, np.maximum(series[("difference", node)], FLOOR), color=colour,
                marker=marker, ms=3.0, lw=LINE["data"],
                label=f"|F5a - F5b| / SE, {node} node",
            )  # fmt: skip
            role(line, "simulated")
        guide = bottom.axhline(
            1.0, color=MUTED, ls="--", lw=LINE["guide"],
            label="one SE of a development reading",
        )  # fmt: skip
        role(guide, REFERENCE)
        bottom.set_ylabel("|difference| / SE [dimensionless]")
        bottom.set_xlabel("frequency [kHz]")
        bottom.set_title("The difference in units of the noise")
        handles = top.get_legend_handles_labels()
        more = bottom.get_legend_handles_labels()
        bottom.legend(
            handles[0] + more[0], handles[1] + more[1], loc="upper center",
            bbox_to_anchor=(0.5, -0.3), ncols=1,
        )  # fmt: skip
    return finish(fig, grid=True)


# -- the experiment ------------------------------------------------------------


def run() -> Experiment:
    """Everything the lesson's page shows."""
    experiment = Experiment()
    results = registered()
    calibration = results["calibration"]
    digest = calibrate.digest(PART_1 / calibrate.FILE)
    known = runs()
    sessions = {
        key: run_now(known[key], calibration, digest)
        for key in (DECIDED, EQUIVALENT, SECOND_NODE, COUPLED)
    }
    with tempfile.TemporaryDirectory() as name:
        record = recorded_now(results["recorded_calibration"], Path(name))
    thermal = thermal_now(results["thermal_calibration"])
    sessions_table(experiment, sessions, record, thermal, results)
    simulated(experiment, sessions, known, results)
    recorded_track(experiment, record, results["recorded"])
    thermal_track(experiment, thermal, results["thermal"])
    return experiment


def sessions_table(
    experiment: Experiment,
    sessions: Mapping[str, Any],
    record: Mapping[str, Any],
    thermal: Sequence,
    results: Mapping[str, Any],
) -> None:
    kinds = {
        DECIDED: "decided",
        EQUIVALENT: "equivalent at the terminal",
        SECOND_NODE: "equivalent, with the internal node",
        COUPLED: "coupled pair",
    }
    rows = []
    for key, result in sessions.items():
        stored = registered_session(results["controls"], key, SEED)
        rows.append(
            (
                kinds[key],
                key,
                ", ".join(result.candidates),
                session_text(result),
                result.readings,
                withheld_text(result),
                summary_text(stored),
            )
        )
    stored = next(
        r for r in results["recorded"][reg.SS]["records"] if r["record"] == RECORD
    )
    primary = record["primary"]
    rows.append(
        (
            "recorded (SS, unscaled)",
            RECORD,
            ", ".join(f for f in record["fits"]),
            summary_text(primary),
            record["development"]["readings"],
            primary["withheld_category"] or "nothing frozen",
            summary_text(stored["primary"]),
        )
    )
    scenarios = {r.key: r.scenario for r in reg.thermal_runs()}
    for result in thermal:
        stored = transfer_counts(results["thermal"], result.run)
        rows.append(
            (
                "thermal transfer",
                result.run,
                ", ".join(scenarios[result.run].candidates),
                session_text(result),
                result.readings,
                result.withheld_category or "nothing frozen",
                stored,
            )
        )
    experiment.table(
        "sessions-now",
        rows,
        [
            ("kind", "", ""),
            ("run", "", ""),
            ("candidates", "", ""),
            ("outcome now, seed 1", "", ""),
            ("readings", "", "d"),
            ("withheld", "", ""),
            ("registered", "", ""),
        ],
        "One session of each kind, run now at seed 1 with the registered"
        " thresholds, beside what the registered results hold: the session of"
        " seed 1 for a simulated run and the recorded track, the outcome"
        " counts of 40 sessions for a thermal scenario.",
    )
    same = [
        key
        for key, result in sessions.items()
        if not is_f4_run(key)
        and session_text(result)
        == summary_text(registered_session(results["controls"], key, SEED))
    ]
    experiment.number("same-as-registered", ", ".join(same) if same else "none of them")


def transfer_counts(results: Mapping[str, Any], key: str) -> str:
    counts = entry(results, key)["counts"]
    return ", ".join(
        f"{o}: {n} of {counts['sessions']}" for o, n in counts["outcomes"].items()
    )


def simulated(
    experiment: Experiment,
    sessions: Mapping[str, Any],
    known: Mapping[str, reg.Run],
    results: Mapping[str, Any],
) -> None:
    decided = sessions[DECIDED]
    experiment.number("decided-outcome", session_text(decided))
    experiment.number("decided-readings", decided.readings, "d")
    experiment.number("decided-budget", known[DECIDED].scenario.budget, "d")
    experiment.number("withheld-probed", decided.probed_withheld, "d")
    experiment.number("withheld-settings", len(known[DECIDED].scenario.withheld), "d")
    last = decided.looks[-1]
    experiment.table(
        "decided-fits",
        fit_rows(last),
        [
            ("candidate", "", ""),
            ("chi-square", "", ",.1f"),
            ("dof", "", "d"),
            ("accepted", "", ""),
        ],
        f"The last look of the decided session (C2a, seed {SEED}): each"
        " candidate's chi-square on its degrees of freedom and whether"
        " registration 3 accepts it.",
    )
    th = calibrate.thresholds(known[DECIDED].scenario, results["calibration"])
    experiment.number("threshold-f1-f2", th("F2", "F1"), ".2f")
    experiment.number("threshold-md8", 25, "d")

    u1 = sessions[EQUIVALENT]
    experiment.number("u1-outcome", session_text(u1))
    experiment.number("u1-readings", u1.readings, "d")
    structural = u1.looks[-1]["structural"]
    deltas = [v["delta_struct"] for v in structural.values()]
    limits = [v["limit"] for v in structural.values()]
    # Round-off: shown only against a stated bound (docs/authoring.md,
    # "Numbers in prose").
    if not max(deltas) < ROUND_OFF_DELTA:
        raise AssertionError(f"Delta_struct {max(deltas)} is not below its bound")
    experiment.number("u1-delta-struct", f"below {ROUND_OFF_DELTA:.0e}")
    experiment.number("u1-structural-limit", min(limits), ".1e")
    c1 = sessions[SECOND_NODE]
    experiment.number("c1-outcome", session_text(c1))
    experiment.number("c1-readings", c1.readings, "d")
    scale = float(np.median([r.ses[0] for r in u1.readings_list]))
    equivalent = equivalent_series(scale)
    terminal = float(np.max(equivalent[("difference", reg.TERMINAL)]))
    if not terminal < ROUND_OFF_SE:
        raise AssertionError(f"the terminal difference {terminal} is not round-off")
    experiment.number("terminal-difference", f"below {ROUND_OFF_SE:.0e}")
    experiment.number(
        "internal-difference",
        float(np.max(equivalent[("difference", reg.INTERNAL)])),
        ",.0f",
    )
    experiment.figure(
        "fig-equivalent-networks", partial(draw_equivalent_networks, equivalent)
    )

    table = results["controls"]
    experiment.table(
        "controls",
        control_rows(table),
        [
            ("control", "", ""),
            ("truth", "", ""),
            ("candidates", "", ""),
            ("correct is", "", ""),
            ("count", "", ""),
            ("criterion", "", ""),
        ],
        "The registered controls as computed (results/registered/controls.json):"
        " 40 sessions each, C5 200 trials; C3 is shown per coupling in the"
        " figure below.",
    )
    passed = [e for e in table["entries"] if e["passed"] is True]
    experiment.number("controls-entries", len(table["entries"]), "d")
    experiment.number("controls-passed", len(passed), "d")
    experiment.number(
        "controls-probed",
        sum(e.get("withheld_probed", 0) for e in table["entries"]),
        "d",
    )
    series = c3_series(table)
    failed = [
        k for k, p in zip(series["k"], series["passed"], strict=True) if p is False
    ]
    open_k = [
        k for k, p in zip(series["k"], series["passed"], strict=True) if p is None
    ]
    experiment.number("c3-failed-k", ", ".join(f"{k:.4f}" for k in failed))
    experiment.number("c3-open-k", ", ".join(f"{k:.4f}" for k in open_k))
    at = list(series["k"]).index(failed[0])
    experiment.number("c3-failed-decided", int(series["counts"]["decided F4"][at]), "d")
    experiment.number(
        "c3-failed-outside", int(series["counts"]["outside the family"][at]), "d"
    )
    experiment.number(
        "c3-failed-inconclusive",
        int(series["counts"]["inconclusive, F2 suffices"][at]),
        "d",
    )
    experiment.number("c3-threshold", series["threshold"], ".1f")
    experiment.number("c3-lambda-up", series["lambda_up"], ".1f")
    experiment.number("seeds", len(reg.CONTROL_SEEDS), "d")
    experiment.number("correct-at-least", reg.CORRECT_AT_LEAST, "d")
    experiment.number("wrong-at-most", reg.WRONG_AT_MOST, "d")
    c5 = entry(table, "C5")
    experiment.number("c5-f0", c5["covered"]["f0"], "d")
    experiment.number("c5-q", c5["covered"]["Q"], "d")
    experiment.number("c5-trials", c5["trials"], "d")
    experiment.figure("fig-discriminability", partial(draw_discriminability, series))

    comparison = results["comparison"]
    experiment.table(
        "comparison",
        comparison_rows(comparison),
        [
            ("run", "", ""),
            ("strategy", "", ""),
            ("correct", "", "d"),
            ("wrong", "", "d"),
            ("budget ended", "", "d"),
            ("median readings", "", ".0f"),
            ("withheld passed", "", "d"),
        ],
        "The registered comparison of the fixed (S1), random (S2), and adaptive"
        " (S3) selection under one budget, 40 sessions each, scored by the"
        " evaluator (results/registered/comparison.json); the withheld counts"
        " are part 1's registered score as computed.",
    )
    hypothesis = comparison["hypothesis"]
    experiment.number("hypothesis", hypothesis["statement"])
    experiment.number("n-plus", hypothesis["n_plus"], "d")
    experiment.number("n-minus", hypothesis["n_minus"], "d")
    experiment.number("ties", hypothesis["ties"], "d")
    experiment.number("p", hypothesis["p"], ".2f")
    experiment.number(
        "supported", "supported" if hypothesis["supported"] else "not supported"
    )


def recorded_track(
    experiment: Experiment,
    record: Mapping[str, Any],
    results: Mapping[str, Mapping[str, Any]],
) -> None:
    experiment.table(
        "recorded",
        recorded_rows(results),
        [
            ("record", "", ""),
            ("fit and analysis", "", ""),
            ("outcome", "", ""),
            ("frozen, withheld", "", ""),
        ],
        "The recorded track as computed (results/registered-2a/): each record's"
        " one look under the four registered combinations; (i) is the outcome"
        " of record, the others are labelled and never change it.",
    )
    primary = record["primary"]
    experiment.table(
        "recorded-fits",
        fit_rows(primary["look"]),
        [
            ("candidate", "", ""),
            ("chi-square", "", ",.0f"),
            ("dof", "", "d"),
            ("accepted", "", ""),
        ],
        "R2, the series RLC export, under SS, run now: each candidate's"
        " chi-square on the development readings and whether registration 3"
        " accepts it.",
    )
    experiment.number("r2-outcome", summary_text(primary))
    experiment.number("r2-readings", record["development"]["readings"], "d")
    frozen = primary["frozen"][0]
    assessment = frozen["assessments"][0]
    experiment.number("r2-frozen", frozen["candidate"])
    experiment.number("r2-d2", assessment["d2"], ",.0f")
    experiment.number("r2-limit", assessment["limit"], ".1f")
    experiment.number("r2-birge", record["birge"]["B"], ",.0f")
    ss = results[reg.SS]["records"]
    outside = sum(r["primary"]["outcome"] == "outside the family" for r in ss)
    experiment.number("records", len(ss), "d")
    experiment.number("records-outside", outside, "d")
    best = sorted({r["primary"]["frozen"][0]["candidate"] for r in ss})
    experiment.number("records-best", " and ".join(best))


def thermal_track(
    experiment: Experiment, sessions: Sequence, results: Mapping[str, Any]
) -> None:
    experiment.table(
        "thermal",
        thermal_rows(results),
        [
            ("scenario", "", ""),
            ("outcomes of 40", "", ""),
            ("withheld setting", "", ""),
            ("passed", "", "d"),
            ("failed", "", "d"),
            ("not evaluable", "", "d"),
        ],
        "The thermal transfer as computed (results/registered-2b/thermal.json):"
        " the rule's outcomes over 40 sessions per scenario, and the outcome of"
        " each withheld setting across those sessions.",
    )
    a = entry(results, "TH-a")["counts"]
    hot = next(s for s in a["withheld_settings"] if s.startswith("hot start"))
    experiment.number("hot-failed", a["withheld_settings"][hot]["failed"], "d")
    # The one setting of TH-a, besides the hot start, that failed in a
    # session: its name and counts as the results file holds them.
    (failed,) = (
        s for s, c in a["withheld_settings"].items() if c["failed"] and s != hot
    )
    experiment.number("tha-failed-setting", failed)
    experiment.number("tha-240-passed", a["withheld_settings"][failed]["passed"], "d")
    experiment.number("tha-240-failed", a["withheld_settings"][failed]["failed"], "d")
    experiment.number("th-a-hours", a["simulated_hours_median"], ".1f")
    for result in sessions:
        name = result.run.lower().replace("th-", "th")
        experiment.number(f"{name}-now", session_text(result))


if __name__ == "__main__":
    main(run)
