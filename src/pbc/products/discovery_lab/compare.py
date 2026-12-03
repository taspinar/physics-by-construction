"""The comparison of strategies (registration 11): S1, S2, and S3 with the
same opening and budget, paired by the noise seeds 1 to 40, on four
scenarios; the one registered hypothesis and its sign test; the rest
descriptive.

The couplings of scenario (b) are found by bisection in ln k over
[ln 0.001, ln 0.03] to a relative tolerance of 1e-3, after the calibration
and before any comparison run, so that D_truth(N, k) = 0.5, 1.5, and 4
times T(F4, F2).

Cost of a run: the readings at the look where the correct outcome was
reached; N + 1 when the run ends without a correct outcome and not wrong;
N + 2 when it ends wrong. A strategy is never rewarded for stopping without
a correct outcome. An outcome that is neither correct nor wrong is counted
as "inconclusive" when the run stopped before its budget was spent and as
"budget ended" when it was spent.
"""

import json
import math
import statistics
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.calibrate import thresholds
from pbc.products.discovery_lab.controls import _plain, d_truth, refuse_another_method
from pbc.products.discovery_lab.registration import (
    BISECTION_RANGE,
    BISECTION_TOLERANCE,
    COMPARISON_MULTIPLES,
    DIGEST,
    FOLLOWUP_647_DIGEST,
    SIGN_TEST_LEVEL,
    SS,
    STRATEGIES,
    Private,
    Run,
    comparison_runs,
    transfer,
    truth_f4,
)
from pbc.products.discovery_lab.session import SessionResult, run_session

FILE = "comparison.json"
HYPOTHESIS = (
    "On (b) at 1.5 T, S3 reaches the correct outcome with a lower cost than"
    " S1 in more seeds than the reverse (exact one-sided sign test on the 40"
    " paired costs, ties dropped; supported iff p <= 0.05)."
)


def couplings(calibration: dict[str, Any]) -> dict[float, dict[str, float]]:
    """The coupling k of each multiple, by bisection in ln k."""
    scenario = transfer(("F2", "F4"), "transfer-f4")
    t = thresholds(scenario, calibration)("F4", "F2")
    found = {}
    for multiple in COMPARISON_MULTIPLES:
        target = multiple * t
        low, high = (math.log(x) for x in BISECTION_RANGE)

        def excess(log_k: float, target: float = target) -> float:
            values = dict(truth_f4(math.exp(log_k)).values)
            return d_truth(scenario, values) - target

        steps = 0
        while math.exp(high) - math.exp(low) > BISECTION_TOLERANCE * math.exp(low):
            middle = 0.5 * (low + high)
            if excess(middle) < 0:
                low = middle
            else:
                high = middle
            steps += 1
        k = math.exp(0.5 * (low + high))
        bracketed = (
            excess(math.log(BISECTION_RANGE[0]))
            < 0
            < excess(math.log(BISECTION_RANGE[1]))
        )
        found[multiple] = {
            "bracketed": bracketed,
            "k": k,
            "target": target,
            "D_truth": d_truth(scenario, dict(truth_f4(k).values)),
            "T(F4,F2)": t,
            "steps": steps,
        }
    return found


def classify(run: Run, result: SessionResult) -> tuple[bool, bool]:
    """(correct, wrong) of one run of registration 11."""
    key, outcome, decided = run.key, result.outcome, result.decided
    if key == "(a)":
        correct = outcome == rule.DECIDED and decided == "F2"
        wrong = (outcome == rule.DECIDED and decided != "F2") or outcome in (
            rule.NOT_DISTINGUISHABLE,
            rule.OUTSIDE,
        )
    elif key.startswith("(b)"):
        multiple = dict(run.extra)["multiple"]
        correct = (outcome == rule.DECIDED and decided == "F4") or (
            multiple == 0.5
            and outcome == rule.INCONCLUSIVE
            and result.label.startswith("F2 suffices")
        )
        wrong = (outcome == rule.DECIDED and decided != "F4") or outcome in (
            rule.NOT_DISTINGUISHABLE,
            rule.OUTSIDE,
        )
    elif key == "(c)":
        correct = outcome == rule.NOT_DISTINGUISHABLE
        wrong = outcome in (rule.DECIDED, rule.OUTSIDE)
    elif key == "(d)":
        correct = outcome == rule.OUTSIDE
        wrong = outcome in (rule.DECIDED, rule.NOT_DISTINGUISHABLE)
    else:
        raise ValueError(f"no classification for {key}")
    return correct, wrong


def category(run: Run, result: SessionResult) -> str:
    correct, wrong = classify(run, result)
    if correct:
        return "correct"
    if wrong:
        return "wrong"
    return "budget ended" if result.readings >= run.scenario.budget else "inconclusive"


def run_cost(run: Run, result: SessionResult) -> int:
    correct, wrong = classify(run, result)
    return rule.cost(result.readings if correct else None, wrong, run.scenario.budget)


def describe(run: Run, results: Sequence[SessionResult]) -> dict[str, Any]:
    n = len(results)
    categories = [category(run, r) for r in results]
    rates = {}
    for c in ("correct", "wrong", "inconclusive", "budget ended"):
        k = categories.count(c)
        rates[c] = {
            "count": k,
            "rate": k / n if n else math.nan,
            "wilson": rule.wilson(k, n),
        }
    passed = sum(1 for r in results if r.withheld_passed)
    amended = (
        {"withheld_counting": withheld_counting(results)}
        if any(r.amended for r in results)
        else {}
    )
    return amended | {
        "rates": rates,
        "median_readings": statistics.median(r.readings for r in results)
        if n
        else None,
        "withheld_pass": {
            "count": passed,
            "rate": passed / n if n else math.nan,
            "wilson": rule.wilson(passed, n),
        },
        "sessions": [
            r.summary() | {"category": c, "cost": run_cost(run, r)}
            for r, c in zip(results, categories, strict=True)
        ],
    }


def withheld_counting(results: Sequence[SessionResult]) -> dict[str, Any]:
    """N-i under the addendum to registration 8.2 (item 7): the sessions by
    category, failure first, over every session of the run (the registered
    denominator); the not-evaluable and not-computable settings by their
    reason; the unavailable withheld measurements and both flags per setting
    and per session, apart."""
    n = len(results)
    categories = [r.withheld_category for r in results]
    settings = [a for r in results for f in r.frozen for a in f.assessments]
    held = [a for a in settings if not a.evaluable]
    return {
        "sessions": n,
        "categories": {
            c: {
                "count": categories.count(c),
                "rate": categories.count(c) / n if n else math.nan,
                "wilson": rule.wilson(categories.count(c), n),
            }
            for c in rule.CATEGORIES
        },
        "settings": {
            o: sum(1 for a in settings if a.outcome == o)
            for o in (rule.PASSED, rule.FAILED, rule.NOT_EVALUABLE, rule.NOT_COMPUTABLE)
        },
        "reasons": {
            reason: sum(1 for a in held if a.reason == reason)
            for reason in sorted({a.reason for a in held if a.reason is not None})
        },
        # Unavailable withheld measurements, apart, also in failed
        # sessions (item 7).
        "unavailable": {
            "settings": sum(a.reason == rule.UNAVAILABLE for a in settings),
            "sessions": sum(
                any(
                    a.reason == rule.UNAVAILABLE
                    for f in r.frozen
                    for a in f.assessments
                )
                for r in results
            ),
        },
        "flags": {
            "low power": {
                "settings": sum(a.low_power for a in settings),
                "sessions": sum(
                    any(a.low_power for f in r.frozen for a in f.assessments)
                    for r in results
                ),
            },
            "unresolved parameter direction": {
                "settings": sum(a.unresolved_direction for a in settings),
                "sessions": sum(
                    any(a.unresolved_direction for f in r.frozen for a in f.assessments)
                    for r in results
                ),
            },
        },
    }


def hypothesis(s1: Sequence[int], s3: Sequence[int]) -> dict[str, Any]:
    plus = sum(1 for a, b in zip(s1, s3, strict=True) if b < a)
    minus = sum(1 for a, b in zip(s1, s3, strict=True) if b > a)
    p = rule.sign_test(plus, minus)
    return {
        "statement": HYPOTHESIS,
        "n_plus": plus,
        "n_minus": minus,
        "ties": len(s1) - plus - minus,
        "p": p,
        "supported": bool(p <= SIGN_TEST_LEVEL),
    }


def run(
    path: Path,
    calibration: dict[str, Any],
    calibration_digest: str,
    seeds: Sequence[int] | None = None,
    log=print,
    method: str = SS,
    fixed_couplings: dict[str, Any] | None = None,
    evaluability: bool = False,
    on_session: Callable[[Run, str, SessionResult], None] | None = None,
    header: dict[str, Any] | None = None,
    keys: Sequence[str] | None = None,
) -> dict[str, Any]:
    """The bisection, then every scenario under every strategy, writing
    ``path`` after each; an entry already there is not run again.
    ``method`` fits the sessions (SS by default) and must be
    ``calibration``'s. ``fixed_couplings``, a comparison file's
    ``couplings``, are used instead of the bisection, which is then
    computed under ``calibration`` and reported as ``own_couplings`` only
    (the follow-up's F.5, the owner's choice 8a). ``evaluability``,
    ``on_session``, and ``header`` as in ``controls.run``; ``keys`` limits
    the scenarios (the follow-up's tests). The defaults are part 1's."""
    refuse_another_method(calibration, method)
    data = json.loads(path.read_text()) if path.is_file() else {"entries": []}
    data |= {"registration": DIGEST, "calibration": calibration_digest}
    if method != SS or fixed_couplings is not None:
        data |= {"followup": FOLLOWUP_647_DIGEST, "method": method}
    if header is not None:
        data |= header
    if fixed_couplings is not None and "couplings" not in data:
        data["couplings"] = dict(fixed_couplings)
        own = couplings(calibration)
        data["own_couplings"] = {str(m): v for m, v in own.items()}
        log(f"own couplings (reported): { {m: v['k'] for m, v in own.items()} }")
        _write(path, data)
    if "couplings" not in data:
        data["couplings"] = {str(m): v for m, v in couplings(calibration).items()}
        log(f"couplings: { {m: v['k'] for m, v in data['couplings'].items()} }")
        _write(path, data)
    ks = {float(m): v["k"] for m, v in data["couplings"].items()}
    done = {(e["key"], e["strategy"]) for e in data["entries"]}
    for r in comparison_runs(ks):
        if keys is not None and r.key not in keys:
            continue
        th = thresholds(r.scenario, calibration)
        for strategy in STRATEGIES:
            if (r.key, strategy) in done:
                continue
            started = time.perf_counter()
            results = []
            for s in r.seeds if seeds is None else seeds:
                result = run_session(
                    r.scenario,
                    Private(r.truth, s),
                    strategy,
                    th,
                    calibration_digest,
                    method=method,
                    evaluability=evaluability,
                )
                if on_session is not None:
                    on_session(r, strategy, result)
                results.append(result)
            entry = {
                "key": r.key,
                "strategy": strategy,
                "correct_is": r.correct,
                **describe(r, results),
            }
            entry["seconds"] = round(time.perf_counter() - started, 1)
            data["entries"].append(entry)
            log(
                f"{r.key} {strategy}:"
                f" {[(c, v['count']) for c, v in entry['rates'].items()]}"
                f" ({entry['seconds']} s)"
            )
            _write(path, data)
    by = {(e["key"], e["strategy"]): e for e in data["entries"]}
    key = "(b) 1.5 T"
    if (key, "S1") in by and (key, "S3") in by:
        s1 = [x["cost"] for x in by[(key, "S1")]["sessions"]]
        s3 = [x["cost"] for x in by[(key, "S3")]["sessions"]]
        data["hypothesis"] = hypothesis(s1, s3)
        _write(path, data)
    return data


def _write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, default=_plain) + "\n")
