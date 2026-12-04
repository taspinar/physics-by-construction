"""Regression detection between two versions of a candidate (F151,
criterion 3; the plan's "Regression detection").

``compare(a, b)`` reads two evaluations (their ``run.json``) of the same
candidate on the same units, under the same protocol versions and the same
evaluator version; otherwise it refuses, with the reasons, as
``pbc.discovery.benchmark.comparable`` refuses a comparison that is not
meaningful. Per unit, on the development split, it reports the outcome of
each version and the change, and flags a regression when:

- a pass became a failure: on the same instance (the same noise seed and
  repeat) a run of ``a`` passed and the run of ``b`` did not; when the two
  evaluations ran on other instances, when the exact intervals of the two
  pass rates do not overlap and ``b``'s is the lower;
- a failure class appeared in ``b`` that ``a`` did not have (a wrong
  answer is the pass rule's matter, above, not a new class);
- the score moved the wrong way by more than ``K`` times the combined
  uncertainty of the repeats: the uncertainty of a version's score is the
  sample standard deviation of its repeats, combined in quadrature; when
  both are zero (identical repeats) any change counts.

It is the idea of ``pbc.evidence.reviewers.regressions`` (AE6) extended
from reviewer cases to tasks; that module is not changed. The comparison
sees only the records: it never replays, and it judges no candidate as a
whole, only each unit.
"""

import json
import math
import statistics
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pbc.evidence.robustness import success_interval

K = 2.0
NEW_CLASS_IGNORED = ("none", "wrong answer")


class Incomparable(ValueError):
    """Two evaluations that may not be compared, with the reasons."""

    def __init__(self, reasons: list[str]):
        super().__init__("; ".join(reasons))
        self.reasons = reasons


@dataclass
class UnitChange:
    unit: str
    task: str
    score_name: str
    lower_is_better: bool
    passes: tuple[int | None, int | None]
    runs: tuple[int, int]
    scores: tuple[float | None, float | None]  # the mean of the repeats
    spread: tuple[float, float]  # the standard deviation of the repeats
    change: float | None
    threshold: float | None
    classes: tuple[dict[str, int], dict[str, int]]
    reasons: list[str] = field(default_factory=list)

    @property
    def regression(self) -> bool:
        return bool(self.reasons)


@dataclass
class Comparison:
    candidate: str
    versions: tuple[str, str]
    digests: tuple[str, str]
    paired: bool
    k: float
    units: list[UnitChange]

    @property
    def regressions(self) -> list[str]:
        return [u.unit for u in self.units if u.regression]


def load(directory: Path) -> dict[str, Any]:
    return json.loads((directory / "run.json").read_text(encoding="utf-8"))


def _development(data: dict[str, Any], unit: str) -> list[dict[str, Any]]:
    return [
        a for a in data["attempts"] if a["unit"] == unit and a["split"] == "development"
    ]


def _reasons(a: dict[str, Any], b: dict[str, Any]) -> list[str]:
    reasons = []
    if a["evaluator"] != b["evaluator"]:
        reasons.append(
            f"the evaluator versions differ ({a['evaluator']}; {b['evaluator']})"
        )
    if a["candidate"]["name"] != b["candidate"]["name"]:
        reasons.append(
            f"the candidates differ ({a['candidate']['name']},"
            f" {b['candidate']['name']}): a regression is between versions of one"
        )
    units_a, units_b = set(a["protocols"]), set(b["protocols"])
    if units_a != units_b:
        reasons.append(
            f"the units differ ({sorted(units_a ^ units_b)} in one evaluation only)"
        )
    for unit in sorted(units_a & units_b):
        if a["protocols"][unit] != b["protocols"][unit]:
            reasons.append(
                f"the protocol versions of {unit} differ ({a['protocols'][unit]},"
                f" {b['protocols'][unit]})"
            )
    return reasons


def _mean_sd(values: list[float]) -> tuple[float | None, float]:
    if not values:
        return None, 0.0
    mean = statistics.fmean(values)
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return mean, sd


def _classes(attempts: list[dict[str, Any]]) -> dict[str, int]:
    found: dict[str, int] = {}
    for x in attempts:
        found[x["failure"]] = found.get(x["failure"], 0) + 1
    return found


def compare(a: dict[str, Any], b: dict[str, Any], k: float = K) -> Comparison:
    """Compare evaluation ``a`` (the earlier version) with ``b``."""
    reasons = _reasons(a, b)
    if reasons:
        raise Incomparable(reasons)
    paired = a["configuration"]["seed_offset"] == b["configuration"]["seed_offset"]
    rows = {u["unit"]: u for u in a["units"]}
    changes = []
    for unit in sorted(a["protocols"]):
        if unit not in rows:
            continue
        row = rows[unit]
        da, db = _development(a, unit), _development(b, unit)
        change = _unit_change(unit, row, da, db, paired, k)
        changes.append(change)
    return Comparison(
        candidate=a["candidate"]["name"],
        versions=(a["candidate"]["version"], b["candidate"]["version"]),
        digests=(a["candidate"]["digest"], b["candidate"]["digest"]),
        paired=paired,
        k=k,
        units=changes,
    )


def _unit_change(unit, row, da, db, paired, k) -> UnitChange:
    lower = row["lower_is_better"]
    sa = [x["score"] for x in da if x["score"] is not None]
    sb = [x["score"] for x in db if x["score"] is not None]
    ma, sda = _mean_sd(sa)
    mb, sdb = _mean_sd(sb)
    decided_a = [x for x in da if x["correct"] is not None]
    decided_b = [x for x in db if x["correct"] is not None]
    pass_a = sum(bool(x["correct"]) for x in decided_a) if decided_a else None
    pass_b = sum(bool(x["correct"]) for x in decided_b) if decided_b else None
    ca, cb = _classes(da), _classes(db)
    reasons = []
    if paired and decided_a and decided_b:
        by_repeat = {x["repeat"]: x for x in decided_b}
        lost = [
            x["repeat"]
            for x in decided_a
            if x["correct"] and not by_repeat.get(x["repeat"], {}).get("correct", False)
        ]
        if lost:
            reasons.append(
                f"a pass became a failure (repeat {', '.join(map(str, lost))})"
            )
    elif decided_a and decided_b:
        ia = success_interval(pass_a, len(decided_a))
        ib = success_interval(pass_b, len(decided_b))
        if ib[1] < ia[0]:
            reasons.append(
                f"the pass rate fell: {pass_b} of {len(decided_b)} against"
                f" {pass_a} of {len(decided_a)}, the exact intervals apart"
            )
    new = sorted(c for c in cb if c not in ca and c not in NEW_CLASS_IGNORED)
    if new:
        reasons.append(f"a failure class appeared: {', '.join(new)}")
    change = threshold = None
    if ma is not None and mb is not None:
        change = mb - ma
        threshold = k * math.hypot(sda, sdb)
        worse = change > 0 if lower else change < 0
        tiny = 1e-12 * max(abs(ma), abs(mb), 1.0)
        if worse and abs(change) > max(threshold, tiny):
            reasons.append(
                f"the score moved the wrong way by {abs(change):.3g}, more than"
                f" {k:g} times the combined spread of the repeats ({threshold:.3g})"
            )
    elif ma is not None and mb is None and sa:
        reasons.append("no repeat of the later version has a score")
    return UnitChange(
        unit=unit,
        task=row["task"],
        score_name=row["score_name"],
        lower_is_better=lower,
        passes=(pass_a, pass_b),
        runs=(len(da), len(db)),
        scores=(ma, mb),
        spread=(sda, sdb),
        change=change,
        threshold=threshold,
        classes=(ca, cb),
        reasons=reasons,
    )


def text(comparison: Comparison) -> str:
    """The comparison as Markdown: a table per unit, no aggregate."""
    va, vb = comparison.versions
    lines = [
        f"# Regression report: {comparison.candidate}, version {va} against {vb}",
        "",
        f"Digests: {comparison.digests[0][:12]} (a), {comparison.digests[1][:12]} (b).",
        "Instances: "
        + (
            "the same noise seeds (paired by repeat)."
            if comparison.paired
            else "other noise seeds (compared by rate and spread, not paired)."
        ),
        f"A score change counts when it exceeds k = {comparison.k:g} times the"
        " combined standard deviation of the repeats. No row combines units.",
        "",
        "| Unit | Task | Passes a | Passes b | Score a | Score b | Change |"
        " Threshold | Regression |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for u in comparison.units:
        lines.append(
            f"| {u.unit} | {u.task} | {_passes(u.passes[0], u.runs[0])} |"
            f" {_passes(u.passes[1], u.runs[1])} | {_num(u.scores[0])} |"
            f" {_num(u.scores[1])} | {_num(u.change)} | {_num(u.threshold)} |"
            f" {'; '.join(u.reasons) if u.reasons else 'none'} |"
        )
    found = comparison.regressions
    lines += [
        "",
        "Regressions found: " + (", ".join(found) if found else "none") + ".",
    ]
    return "\n".join(lines) + "\n"


def _passes(passes: int | None, runs: int) -> str:
    return "no pass rule" if passes is None else f"{passes} of {runs}"


def _num(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.3g}"


ALT_REGRESSION = (
    "One row per task. Each row shows how far the later version's score,"
    " averaged over its repeats, moved from the earlier one's, divided by k"
    " times the combined standard deviation of the repeats, as a round marker,"
    " on a horizontal axis with"
    " dashed lines at minus one and plus one; a marker beyond the line on the"
    " side where the score worsens is a regression by the score. Rows whose"
    " repeats had no spread are marked in words."
)


def draw(comparison: Comparison) -> str:
    """``fig-regression``: per unit, the change in units of its threshold;
    no row combines units."""
    from pbc.products.testbench.report import _figure, _svg

    units = comparison.units
    figure, axes = _figure(0.32 * len(units) + 1.2)
    ax = axes[0, 0]
    for i, u in enumerate(units):
        if u.change is None:
            ax.text(0, i, "no score", ha="center", va="center", fontsize=7)
        elif not u.threshold:
            word = "no change" if u.change == 0 else "changed, no spread"
            ax.text(0, i, word, ha="center", va="center", fontsize=7)
        else:
            sign = 1 if u.lower_is_better else -1
            ax.plot([sign * u.change / u.threshold], [i], marker="o", linestyle="")
    for x in (-1, 1):
        ax.axvline(x, linestyle="--", linewidth=0.8)
    ax.set_yticks(range(len(units)), [f"{u.task} {u.unit}" for u in units], fontsize=7)
    ax.set_ylim(len(units) - 0.5, -0.5)
    ax.set_xlabel("worsening of the score / (k x combined spread)  (dimensionless)")
    return _svg(figure)


def write(comparison: Comparison, out: Path) -> dict[str, Path]:
    """Write ``regression.md``, ``regression.json``, and
    ``fig-regression.svg`` to ``out``."""
    from dataclasses import asdict

    out.mkdir(parents=True, exist_ok=True)
    files = {
        "report": out / "regression.md",
        "data": out / "regression.json",
        "figure": out / "fig-regression.svg",
    }
    files["figure"].write_text(draw(comparison), encoding="utf-8")
    body = text(comparison) + f"\n![{ALT_REGRESSION}](fig-regression.svg)\n"
    files["report"].write_text(body, encoding="utf-8")
    data = {**asdict(comparison), "regressions": comparison.regressions}
    files["data"].write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    return files
