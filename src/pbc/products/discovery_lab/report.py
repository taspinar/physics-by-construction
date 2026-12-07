"""The export of one discovery session (F145's criterion 3 for this product).

It holds every capture's raw samples (``raw.csv``), the run with the
execution mode of every segment and the rule's evidence at every look
(``run.json``), the ledger of ``pbc.evidence`` (``evidence.json``, written
by the session), the report (``report.md``) with its figures, and the static
view (``view.html``, ``view``).

The figures are drawn from the export's numbers with a fixed hash salt, so
the same seed gives the same bytes. ``fig-candidates``: the measured
ln-gain and phase with their one-standard-error bars, each accepted
candidate's fit as a line apart, and the residuals in units of the SE below.
``fig-withheld``: d^2 of every withheld setting for each frozen candidate,
against its limit. Under the addendum to registration 8.2 ``run.json``
also holds the session's and each candidate's category and every
setting's assessment with its diagnostics, and ``report.md`` shows them.
Both are ``simulated``: the readings come from a simulated bench.
"""

import csv
import json
import math
from dataclasses import asdict
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np
from matplotlib.figure import Figure

from pbc.authoring import FIGURE_COLOURS
from pbc.instruments.contract import SIMULATED, InstrumentRun, utc_now
from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.family import f5a_to_f5b, member
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    AMPLITUDE_V,
    DIGEST,
    EVALUATOR_SEED_OFFSET,
    LED_FREQUENCY_HZ,
    Scenario,
)
from pbc.products.discovery_lab.session import ISOLATION, SessionResult

RAW_FIELDS = (
    "record",
    "segment",
    "valid",
    "waveform",
    "node",
    "amplitude_v",
    "frequency_hz",
    "t_s",
    "source_v",
    "response_v",
)
ALT_CANDIDATES = (
    "Three panels on a shared horizontal axis of the varied quantity"
    " (frequency on a logarithmic axis, or amplitude). Top: the first"
    " observable of each development reading as markers with error bars of"
    " one standard error, and each accepted candidate's fitted curve as a"
    " line, told apart by line style. Middle: the second observable in the"
    " same way. Bottom: the residuals of each accepted candidate in units of"
    " the standard error, as markers of different shapes around a zero line."
)
ALT_WITHHELD = (
    "A bar chart of d squared, on a logarithmic axis, for every withheld"
    " setting and each frozen candidate, the candidates told apart by"
    " hatching; a dashed horizontal mark on each setting shows its limit, so"
    " a bar above its mark is a failed setting."
)


def _number(x: float) -> str:
    return f"{x:.12g}"


def write_raw(path: Path, result: SessionResult, scenario: Scenario) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(RAW_FIELDS)
        for k, (segment, s, c) in enumerate(result.captures, start=1):
            head = [
                f"m{k:03d}",
                segment,
                1,
                s.waveform,
                scenario.nodes[s.node],
                _number(s.amplitude_v),
                _number(s.frequency_hz),
            ]
            for t, a, b in zip(
                c.t, c.channels["source"], c.channels["response"], strict=True
            ):
                writer.writerow([*head, _number(t), _number(a), _number(b)])


def run_data(
    result: SessionResult, scenario: Scenario, calibration: str
) -> dict[str, Any]:
    """Everything the report and the view show, from the session."""
    segments = [
        InstrumentRun(
            mode=SIMULATED,
            device={"bench": f"simulated bench of {scenario.name}"},
            configuration={"segment": name, "seed": seed},
            units={"t": "s", "source": "V", "response": "V"},
            processing=("quality gate", "observables of registration 1"),
            started=utc_now(),
            finished=utc_now(),
            new_experiment=True,
        ).to_dict()
        for name, seed in (
            ("development", result.seed),
            ("withheld evaluation", EVALUATOR_SEED_OFFSET + result.seed),
        )
    ]
    frozen = []
    for f in result.frozen:
        m = member(f.candidate)
        se = np.sqrt(np.diag(np.array(f.fit.covariance)))
        frozen.append(
            {
                "candidate": f.candidate,
                "label": f.label,
                "parameters": [
                    {
                        "name": p.name,
                        "unit": p.unit,
                        "value": v,
                        "fitted_coordinate": u,
                        "se_fitted": s,
                    }
                    for p, v, u, s in zip(
                        m.parameters, m.natural(f.fit.u), f.fit.u, se, strict=True
                    )
                ],
                "not_identified": list(m.not_identified),
                "chi2": f.fit.chi2,
                "dof": f.fit.dof,
                "scores": [asdict(s) for s in f.scores],
                "withheld_passed": f.passed,
            }
        )
        if f.assessments:
            # The addendum to registration 8.2: the candidate's category
            # (N-i) and every setting's outcome, reason, flags, and the
            # numerical diagnostics of its item 5, whatever the outcome.
            frozen[-1]["withheld_category"] = f.category
            frozen[-1]["assessments"] = [_assessment(a) for a in f.assessments]
    data = {
        "registration": DIGEST,
        "calibration": calibration,
        "scenario": {
            "name": scenario.name,
            "port": scenario.port,
            "nodes": list(scenario.nodes),
            "candidates": list(scenario.candidates),
            "budget": scenario.budget,
            "looks": scenario.looks,
        },
        "strategy": result.strategy,
        "seed": result.seed,
        "segments": segments,
        "outcome": result.outcome,
        "decided": result.decided,
        "tie_group": list(result.tie_group),
        "label": result.label,
        "extrapolation": result.extrapolation,
        "readings": result.readings,
        "development": [
            {"setting": asdict(r.setting), "values": list(r.values), "ses": list(r.ses)}
            for r in result.readings_list
        ],
        "trace": [
            {"id": c.id, "arguments": c.arguments, "ok": r.ok} for c, r in result.trace
        ],
        "looks": result.looks,
        "frozen": frozen,
        "withheld": [
            {
                "setting": asdict(m.setting),
                "values": m.values,
                "ses": m.ses,
                "note": m.note,
            }
            for m in result.withheld
        ],
        "never_probed": [
            {"setting": asdict(s), "never_probed": never}
            for s, never in result.never_probed
        ],
        "withheld_probed": result.probed_withheld,
        "largest_current_a": result.largest_current_a,
        "isolation": list(ISOLATION),
    }
    if result.amended:
        data["withheld_category"] = result.withheld_category
    return data


def _assessment(a: rule.Assessment) -> dict[str, Any]:
    """One setting under the addendum to registration 8.2, with every
    diagnostic of its item 5; a value that was not computed (not finite) is
    null."""
    return {
        k: [_finite(x) for x in v] if isinstance(v, tuple) else _finite(v)
        for k, v in asdict(a).items()
    }


def _finite(value: Any) -> Any:
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def draw_candidates(path: Path, data: dict[str, Any]) -> None:
    """``fig-candidates``."""
    matplotlib.rcParams["svg.hashsalt"] = "discovery-lab"
    sc = data["scenario"]
    amplitude = sc["port"] == AMPLITUDE_PORT
    readings = data["development"]
    x = np.array(
        [r["setting"]["amplitude_v" if amplitude else "frequency_hz"] for r in readings]
    )
    node = np.array([r["setting"]["node"] for r in readings])
    values = np.array([r["values"] for r in readings])
    ses = np.array([r["ses"] for r in readings])
    figure = Figure(figsize=(7.0, 7.0), layout="constrained")
    axes = figure.subplots(3, 1, sharex=True)
    names = ("G1", "h3") if amplitude else ("ln|H|", "arg H (rad)")
    markers = ("o", "s")
    for n in sorted(set(node)):
        keep = node == n
        for j in range(2):
            axes[j].errorbar(
                x[keep], values[keep, j], yerr=ses[keep, j], fmt=markers[n % 2],
                color=FIGURE_COLOURS[0], markersize=4, linestyle="none",
                label=f"measured at {sc['nodes'][n]}",
            )  # fmt: skip
    last = data["looks"][-1]["fits"] if data["looks"] else {}
    accepted = [c for c, f in last.items() if f["accepted"]]
    styles = ("-", "--", ":", "-.")
    from pbc.products.discovery_lab.registration import Setting

    grid_x = (
        np.linspace(x.min(), x.max(), 60)
        if amplitude
        else np.geomspace(x.min(), x.max(), 200)
    )
    frozen_u = {
        f["candidate"]: [p["fitted_coordinate"] for p in f["parameters"]]
        for f in data["frozen"]
    }
    for k, c in enumerate(accepted):
        if c not in frozen_u:
            continue
        m = member(c)
        for n in sorted(set(node)):
            settings = [
                Setting(int(n), LED_FREQUENCY_HZ, float(v))
                if amplitude
                else Setting(int(n), float(v), AMPLITUDE_V)
                for v in grid_x
            ]
            o = m.predict(frozen_u[c], settings, tuple(sc["nodes"]), sc["port"])
            for j in range(2):
                axes[j].plot(
                    grid_x,
                    o[:, j],
                    linestyle=styles[k % 4],
                    color=FIGURE_COLOURS[1 + k % 3],
                    label=f"{c} fit" if n == min(node) else None,
                )
        pts = [
            Setting(
                int(r["setting"]["node"]),
                r["setting"]["frequency_hz"],
                r["setting"]["amplitude_v"],
            )
            for r in readings
        ]
        o = m.predict(frozen_u[c], pts, tuple(sc["nodes"]), sc["port"])
        d = o - values
        if not amplitude:
            d[:, 1] = np.pi - np.mod(np.pi - d[:, 1], 2 * np.pi)
        axes[2].plot(
            x,
            (d / ses).ravel()[0::2],
            marker="ov^d"[k % 4],
            linestyle="none",
            color=FIGURE_COLOURS[1 + k % 3],
            label=f"{c}, {names[0]}",
        )
    axes[2].axhline(0.0, color=FIGURE_COLOURS[2], linewidth=0.8)
    axes[0].set_ylabel(f"{names[0]} (dimensionless)")
    axes[1].set_ylabel(names[1] if not amplitude else "h3 (dimensionless)")
    axes[2].set_ylabel("residual (SE)")
    axes[2].set_xlabel("amplitude (V)" if amplitude else "frequency (Hz)")
    if not amplitude:
        axes[2].set_xscale("log")
    axes[0].legend(fontsize=8)
    axes[2].legend(fontsize=8)
    figure.savefig(path, format="svg", metadata={"Date": None})


def draw_withheld(path: Path, data: dict[str, Any]) -> None:
    """``fig-withheld``."""
    matplotlib.rcParams["svg.hashsalt"] = "discovery-lab"
    figure = Figure(figsize=(7.0, 3.8), layout="constrained")
    axes = figure.subplots()
    frozen = data["frozen"]
    rows = [_withheld_rows(f) for f in frozen]
    labels = [s["setting"] for s in rows[0]] if frozen else []
    width = 0.8 / max(len(frozen), 1)
    hatches = ("", "//", "..", "xx")
    for k, f in enumerate(frozen):
        # No bar where d^2 was not computed (the addendum to registration
        # 8.2).
        d2 = [math.nan if s["d2"] is None else max(s["d2"], 1e-3) for s in rows[k]]
        axes.bar(
            np.arange(len(d2)) + k * width,
            d2,
            width,
            color=FIGURE_COLOURS[k % 3],
            hatch=hatches[k % 4],
            label=f["candidate"],
        )
    if frozen:
        limits = [s["limit"] for s in rows[0]]
        for i, lim in enumerate(limits):
            axes.plot(
                [i - 0.1, i + 0.9], [lim, lim], linestyle="--", color=FIGURE_COLOURS[2]
            )
    axes.set_yscale("log")
    axes.set_ylabel("d^2 (dimensionless)")
    axes.set_xticks(
        np.arange(len(labels)) + 0.4 - width / 2,
        labels,
        rotation=60,
        ha="right",
        fontsize=7,
    )
    axes.legend(fontsize=8)
    figure.savefig(path, format="svg", metadata={"Date": None})


def _withheld_rows(f: dict[str, Any]) -> list[dict[str, Any]]:
    """The scored withheld settings of a frozen candidate: part 1's scores,
    or the assessments under the addendum to registration 8.2."""
    return f["assessments"] if "assessments" in f else f["scores"]


def write_report(path: Path, data: dict[str, Any]) -> None:
    sc = data["scenario"]
    lines = [
        f"# System Discovery Lab: {sc['name']}",
        "",
        "Execution mode: **simulated** (a simulated experiment on a deterministic"
        " model, not a measurement). An educational and experimental tool, not"
        " a certified laboratory instrument.",
        "",
        f"- Port: {sc['port']}; nodes: {', '.join(sc['nodes'])}",
        f"- Candidates: {', '.join(sc['candidates'])}",
        f"- Strategy: {data['strategy']}; noise seed {data['seed']}",
        f"- Readings: {data['readings']} of {sc['budget']}",
        f"- Registration: `{DIGEST[:16]}`;"
        f" calibration file `{data['calibration'][:16]}`",
        "",
        "## Outcome",
        "",
        f"**{data['outcome']}**"
        + (f": {data['decided']}" if data["decided"] else "")
        + (
            f" (tie group: {', '.join(data['tie_group'])})"
            if data["tie_group"] and data["outcome"] == rule.NOT_DISTINGUISHABLE
            else ""
        )
        + (f". {data['label']}" if data["label"] else ""),
        "",
    ]
    if "withheld_category" in data:
        lines += [
            "Withheld evaluation over every frozen candidate (the addendum to"
            f" registration 8.2): **{data['withheld_category']}**",
            "",
        ]
    lines += _tie_evidence(data)
    if data["extrapolation"]:
        lines += [f"Readings that would decide, by D(n): {data['extrapolation']}.", ""]
    last = data["looks"][-1] if data["looks"] else None
    if last:
        lines += [
            "## The last look",
            "",
            "| Candidate | chi^2 | dof | p | AICc | accepted | in contention |",
            "|---|---|---|---|---|---|---|",
        ]
        for c, f in last["fits"].items():
            lines.append(
                f"| {c} | {f['chi2']:.4g} | {f['dof']} | {f['p']:.3g} |"
                f" {f['aicc']:.4g} | {_yes_no(f['accepted'])} |"
                f" {_yes_no(f['in_contention'])} |"
            )
        lines.append("")
        for c, why in last["rejected"].items():
            lines.append(f"- {c}: {why}")
        for b, s in last["structural"].items():
            lines.append(
                f"- Delta_struct({last['top']}, {b}) = {s['delta_struct']:.3g}"
                f" (structural below {s['limit']:.3g})"
            )
        if last["D"]:
            lines.append(
                f"- D({last['D']['n']}) = {last['D']['value']:.4g} by the design"
                f" {last['D']['design']}; T = {last['threshold']:.4g}"
            )
        lines.append("")
    lines += ["## Frozen and scored on the withheld settings", ""]
    for f in data["frozen"]:
        lines.append(f"### {f['candidate']} ({f['label']})")
        lines.append("")
        for p in f["parameters"]:
            lines.append(
                f"- {p['name']} = {p['value']:.6g} {p['unit']} (SE of the fitted"
                f" coordinate {p['se_fitted']:.3g})"
            )
        if f["not_identified"]:
            lines.append(
                f"- Not identified at this port: {', '.join(f['not_identified'])}"
            )
        if "assessments" in f:
            lines += ["", *_assessment_lines(f)]
            continue
        lines += [
            "",
            "| Withheld setting | d^2 | dof | limit | passed |",
            "|---|---|---|---|---|",
        ]
        for s in f["scores"]:
            lines.append(
                f"| {s['setting']} | {s['d2']:.4g} | {s['dof']} |"
                f" {s['limit']:.4g} | {_yes_no(s['passed'])} |"
            )
        lines.append("")
    lines += [
        "![fig-candidates: the development readings and the accepted"
        " candidates' fits, simulated](fig-candidates.svg)",
        "",
        ALT_CANDIDATES,
        "",
        "![fig-withheld: d^2 of each withheld setting against its limit,"
        " simulated](fig-withheld.svg)",
        "",
        ALT_WITHHELD,
        "",
        "## The split",
        "",
        f"Withheld settings probed by any accepted call: {data['withheld_probed']}"
        " (it must be 0).",
        "",
        *[f"- {line}" for line in data["isolation"]],
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def _assessment_lines(f: dict[str, Any]) -> list[str]:
    """The withheld settings of a frozen candidate under the addendum to
    registration 8.2: its category, each setting's outcome and reason, d^2
    where computed, the bound b, rho_g, and both flags (run.json keeps every
    diagnostic)."""
    lines = [
        f"Withheld evaluation (the addendum to registration 8.2):"
        f" **{f['withheld_category']}**",
        "",
        "| Withheld setting | outcome | reason | d^2 | dof | limit | b | rho_g |"
        " low power | unresolved direction |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for a in f["assessments"]:
        d2 = "not computed" if a["d2"] is None else f"{a['d2']:.4g}"
        lines.append(
            f"| {a['setting']} | {a['outcome']} | {a['reason'] or ''} | {d2} |"
            f" {a['dof']} | {a['limit']:.4g} | {_g(a['bound'])} |"
            f" {_g(a['rho_g'])} | {_yes_no(a['low_power'])} |"
            f" {_yes_no(a['unresolved_direction'])} |"
        )
    lines.append("")
    return lines


def _g(value: float | None) -> str:
    return "not computed" if value is None else f"{value:.4g}"


def _tie_evidence(data: dict[str, Any]) -> list[str]:
    """For "not distinguishable" between F5a and F5b: the map between the
    two parameter sets and the measurement that would decide (the
    plan's "The underdetermined case"); the networks are not called equal."""
    if data["outcome"] != rule.NOT_DISTINGUISHABLE:
        return []
    if not {"F5a", "F5b"} <= set(data["tie_group"]):
        return [
            "The allowed measurements do not separate the tie group; this says"
            " nothing about whether the networks are the same.",
            "",
        ]
    frozen = {f["candidate"]: f for f in data["frozen"]}
    a = [p["value"] for p in frozen["F5a"]["parameters"]]
    image = f5a_to_f5b(*a)
    return [
        "Every allowed measurement at the driving point is a function of the"
        " impedance Z, and F5a and F5b have the same Z under the map Ra = R1 +"
        " R2, Rb = R1 (R1 + R2) / R2, Cb = C R2^2 / (R1 + R2)^2. F5a's fit maps"
        f" to Ra = {image[0]:.6g} ohm, Rb = {image[1]:.6g} ohm, Cb = {image[2]:.6g} F.",
        "The networks are not shown to be equal: their internal nodes differ,"
        " and a reading at the internal node decides between them (control C1).",
        "",
    ]


def _yes_no(value: bool) -> str:
    return "yes" if value else "no"


def export(
    out_dir: Path, result: SessionResult, scenario: Scenario, calibration: str
) -> dict[str, Path]:
    """Write the export of ``result`` into ``out_dir`` (the ledger is
    already there when the session ran with this directory)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    from pbc.products.discovery_lab.view import write_view

    data = run_data(result, scenario, calibration)
    paths = {
        "raw": out_dir / "raw.csv",
        "run": out_dir / "run.json",
        "report": out_dir / "report.md",
        "candidates": out_dir / "fig-candidates.svg",
        "withheld": out_dir / "fig-withheld.svg",
        "view": out_dir / "view.html",
    }
    write_raw(paths["raw"], result, scenario)
    paths["run"].write_text(
        json.dumps(data, indent=1, default=_plain) + "\n", encoding="utf-8"
    )
    draw_candidates(paths["candidates"], data)
    draw_withheld(paths["withheld"], data)
    write_report(paths["report"], data)
    write_view(paths["view"], data)
    return paths


def _plain(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    raise TypeError(type(value).__name__)
