"""The static view of one session (decision 2 a): one HTML file, no
server, no JavaScript, written from ``run.json`` alone.

It reads as a laboratory record: the outcome first, with the evidence the
rule used for it; then the question (port, nodes, candidates); the
development readings in the order they were taken with the rule's reasons
at every look; the freeze; the withheld scores; and the split's check that
no withheld setting was probed. Every number it shows is a value of
``run.json`` in a cell that names its source (``data-source``), so a test
can compare each with the file.

The design follows the site's tokens (``site/assets/site.css``) in light and
dark, one sans family with tabular numerals, a single reading column for
the prose and full-width tables for the data; no motion.
"""

import html
import math
from pathlib import Path
from typing import Any

CSS = """
:root { --text: #1c1b19; --bg: #faf8f3; --muted: #57606a; --rule: #857f73;
  --surface: #f1ede4; --plate: #ffffff; --link: #0047ab; --pass: #1d5c2e;
  --fail: #9c2a12; --focus: #0047ab; }
@media (prefers-color-scheme: dark) {
  :root { --text: #ece8df; --bg: #15171b; --muted: #a8b0ba; --rule: #6f6a60;
    --surface: #1f2228; --plate: #1a1d22; --link: #8fb4ff; --pass: #8fd19e;
    --fail: #ff9b85; --focus: #8fb4ff; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text);
  font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif;
  font-variant-numeric: tabular-nums; }
main { max-width: 64rem; margin: 0 auto; padding: 2rem 1rem 4rem; }
p, li { max-width: 70ch; }
h1 { font-size: 1.6rem; line-height: 1.25; margin: 0 0 0.5rem; }
h2 { font-size: 1.2rem; margin: 2.5rem 0 0.75rem; }
.outcome { font-size: 1.35rem; font-weight: 600; margin: 1rem 0 0.25rem; }
.mode { color: var(--muted); }
table { border-collapse: collapse; width: 100%; margin: 0.75rem 0; font-size: 0.92rem; }
caption { text-align: left; color: var(--muted); padding-bottom: 0.25rem; }
th, td { text-align: left; padding: 0.3rem 0.6rem; vertical-align: top;
  border-bottom: 1px solid var(--rule); }
th { background: var(--surface); font-weight: 600; }
td.n { text-align: right; }
.pass { color: var(--pass); font-weight: 600; }
.fail { color: var(--fail); font-weight: 600; }
.scroll { overflow-x: auto; }
figure { margin: 1.5rem 0; background: var(--plate); padding: 0.5rem; }
figure img { max-width: 100%; height: auto; }
a { color: var(--link); }
a:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
::selection { background: var(--link); color: var(--bg); }
"""


def fmt(value: Any) -> str:
    """The one number format of the view."""
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return "nan" if not math.isfinite(value) else f"{value:.6g}"
    return str(value)


def _e(text: Any) -> str:
    return html.escape(str(text))


def _num(value: Any, source: str) -> str:
    return f'<td class="n" data-source="{_e(source)}">{_e(fmt(value))}</td>'


def _yes(passed: bool) -> str:
    return (
        '<span class="pass">passed</span>'
        if passed
        else '<span class="fail">failed</span>'
    )


def _acceptance(f: dict[str, Any]) -> str:
    return "yes" if f["accepted"] else _e("no: " + "; ".join(f["reasons"]))


def render(data: dict[str, Any]) -> str:
    sc = data["scenario"]
    out = [
        "<!doctype html>",
        '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>Discovery session: {_e(sc['name'])}</title>",
        f"<style>{CSS}</style></head><body><main>",
        f"<h1>Discovery session on {_e(sc['name'])}</h1>",
        '<p class="mode">Simulated experiment on a deterministic model, not a'
        " measurement. An educational and experimental tool, not a certified"
        " laboratory instrument.</p>",
    ]
    outcome = data["outcome"]
    if data["decided"]:
        outcome += f": {data['decided']}"
    elif data["tie_group"]:
        outcome += f" ({', '.join(data['tie_group'])})"
    out.append(f'<p class="outcome">{_e(outcome)}</p>')
    if data["label"]:
        out.append(f"<p>{_e(data['label'])}.</p>")
    if data["extrapolation"]:
        out.append(
            f"<p>Readings that would decide, by D(n): {_e(data['extrapolation'])}.</p>"
        )

    out.append("<h2>The question</h2>")
    out.append(
        f"<p>Which of {_e(', '.join(sc['candidates']))} is in the box at the"
        f" {_e(sc['port'])} port (nodes: {_e(', '.join(sc['nodes']))}), or can"
        " the allowed measurements not tell, or does none fit? Strategy"
        f" {_e(data['strategy'])}, noise seed {_e(data['seed'])}, at most"
        f" {_e(sc['budget'])} readings.</p>"
    )

    out.append("<h2>The rule at every look</h2>")
    out.append(
        '<div class="scroll"><table>'
        "<caption>One row per look after the opening.</caption>"
    )
    out.append(
        "<tr><th>Look</th><th>Readings</th><th>Accepted</th><th>Rejected</th><th>Top</th><th>Rival</th><th>D(n_left)</th><th>T</th><th>Next</th></tr>"
    )
    for k, look in enumerate(data["looks"]):
        accepted = [c for c, f in look["fits"].items() if f["accepted"]]
        rejected = "; ".join(f"{c}: {why}" for c, why in look["rejected"].items())
        d = look["D"]
        out.append(
            "<tr>"
            + _num(look["look"], f"looks.{k}.look")
            + _num(look["readings"], f"looks.{k}.readings")
            + f"<td>{_e(', '.join(accepted) or 'none')}</td>"
            + f"<td>{_e(rejected or '-')}</td>"
            + f"<td>{_e(look['top'] or '-')}</td><td>{_e(look['rival'] or '-')}</td>"
            + (_num(d["value"], f"looks.{k}.D.value") if d else "<td>-</td>")
            + (
                _num(look["threshold"], f"looks.{k}.threshold")
                if look["threshold"] is not None
                else "<td>-</td>"
            )
            + f"<td>{_e(look['outcome'] or look['next_rule'] or '-')}</td>"
            + "</tr>"
        )
    out.append("</table></div>")
    if data["looks"]:
        k = len(data["looks"]) - 1
        last = data["looks"][-1]
        out.append(
            '<div class="scroll"><table><caption>The fits at the last look.</caption>'
        )
        out.append(
            "<tr><th>Candidate</th><th>chi^2</th><th>dof</th><th>p</th><th>AICc</th><th>Accepted</th></tr>"
        )
        for c, f in last["fits"].items():
            out.append(
                f"<tr><td>{_e(c)}</td>"
                + _num(f["chi2"], f"looks.{k}.fits.{c}.chi2")
                + _num(f["dof"], f"looks.{k}.fits.{c}.dof")
                + _num(f["p"], f"looks.{k}.fits.{c}.p")
                + _num(f["aicc"], f"looks.{k}.fits.{c}.aicc")
                + f"<td>{_acceptance(f)}</td></tr>"
            )
        out.append("</table></div>")
        if last["structural"]:
            out.append(
                '<div class="scroll"><table><caption>Delta_struct against the'
                " top, on the structural grid G.</caption>"
            )
            out.append(
                "<tr><th>Rival</th><th>Delta_struct</th><th>Structural below</th></tr>"
            )
            for b, s in last["structural"].items():
                out.append(
                    f"<tr><td>{_e(b)}</td>"
                    + _num(s["delta_struct"], f"looks.{k}.structural.{b}.delta_struct")
                    + _num(s["limit"], f"looks.{k}.structural.{b}.limit")
                    + "</tr>"
                )
            out.append("</table></div>")

    out.append("<h2>The development readings</h2>")
    out.append(
        '<div class="scroll"><table><caption>In the order taken; values'
        " with their capture SEs.</caption>"
    )
    out.append(
        "<tr><th>#</th><th>Node</th><th>Frequency (Hz)</th><th>Amplitude (V)</th>"
        "<th>First</th><th>SE</th><th>Second</th><th>SE</th></tr>"
    )
    for k, r in enumerate(data["development"]):
        s = r["setting"]
        out.append(
            "<tr>"
            + f"<td>{k + 1}</td><td>{_e(sc['nodes'][s['node']])}</td>"
            + _num(s["frequency_hz"], f"development.{k}.setting.frequency_hz")
            + _num(s["amplitude_v"], f"development.{k}.setting.amplitude_v")
            + _num(r["values"][0], f"development.{k}.values.0")
            + _num(r["ses"][0], f"development.{k}.ses.0")
            + _num(r["values"][1], f"development.{k}.values.1")
            + _num(r["ses"][1], f"development.{k}.ses.1")
            + "</tr>"
        )
    out.append("</table></div>")

    out.append("<h2>Frozen, then scored on the withheld settings</h2>")
    for i, f in enumerate(data["frozen"]):
        out.append(f"<h3>{_e(f['candidate'])}: {_e(f['label'])}</h3>")
        out.append("<ul>")
        for j, p in enumerate(f["parameters"]):
            out.append(
                f"<li>{_e(p['name'])} = "
                f'<span data-source="frozen.{i}.parameters.{j}.value">'
                f"{_e(fmt(p['value']))}</span> {_e(p['unit'])}</li>"
            )
        if f["not_identified"]:
            out.append(
                "<li>Not identified at this port:"
                f" {_e(', '.join(f['not_identified']))}</li>"
            )
        out.append("</ul>")
        out.append(
            '<div class="scroll"><table><tr><th>Withheld setting</th>'
            "<th>d^2</th><th>Limit</th><th>Verdict</th></tr>"
        )
        for j, s in enumerate(f["scores"]):
            out.append(
                f"<tr><td>{_e(s['setting'])}</td>"
                + _num(s["d2"], f"frozen.{i}.scores.{j}.d2")
                + _num(s["limit"], f"frozen.{i}.scores.{j}.limit")
                + f"<td>{_yes(s['passed'])}</td></tr>"
            )
        out.append("</table></div>")
    out.append(
        '<figure><img src="fig-candidates.svg" alt="The development readings with their'
        " error bars, the accepted candidates' fits as lines, and their residuals in"
        ' units of the standard error.">'
        "<figcaption>fig-candidates, simulated.</figcaption></figure>"
    )
    out.append(
        '<figure><img src="fig-withheld.svg" alt="d squared of every withheld setting'
        ' for each frozen candidate against its limit."><figcaption>fig-withheld,'
        " simulated.</figcaption></figure>"
    )

    out.append("<h2>The split</h2>")
    out.append(
        "<p>Withheld settings probed by an accepted call: "
        '<span data-source="withheld_probed">'
        f"{_e(fmt(data['withheld_probed']))}</span> of {len(data['never_probed'])}.</p>"
    )
    out.append(
        "<ul>" + "".join(f"<li>{_e(x)}</li>" for x in data["isolation"]) + "</ul>"
    )
    out.append("</main></body></html>")
    return "\n".join(out) + "\n"


def write_view(path: Path, data: dict[str, Any]) -> None:
    path.write_text(render(data), encoding="utf-8")
