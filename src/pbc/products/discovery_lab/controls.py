"""The controls (registration 10) and the underdetermined case U1
(registration 9), each over its noise seeds, with the counts the
registration fixes.

The counts are regression and scenario-acceptance criteria for these
registered scenarios: they show that the rule, as built, behaves as
registered on these cases. They are not estimates of a general error rate
(0 of 40 wrong bounds the rate on that scenario only to about 7 %,
one-sided 95 %). A failed control is kept and shown, never retuned.

Under the follow-up's registration (Issue #647) the sessions may fit by
MS5 with MS5's own thresholds (``method``), while C3's bands are set by
part 1's T(F4, F2) (F.5, the owner's choice 11a, ``bands``); the bands
under the sessions' own T are then reported beside them, deciding nothing.
"""

import json
import math
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import numpy as np

from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.calibrate import method_of, thresholds
from pbc.products.discovery_lab.family import identifiable_of_truth, member
from pbc.products.discovery_lab.registration import (
    C3_POWER,
    CORRECT_AT_LEAST,
    COVERAGE_RANGE,
    COVERAGE_Z,
    DIGEST,
    FOLLOWUP_647_DIGEST,
    SS,
    WRONG_AT_MOST,
    Private,
    Run,
    Scenario,
    controls,
    u1,
)
from pbc.products.discovery_lab.session import SessionResult, run_session

FILE = "controls.json"
STATEMENT = (
    "The counts are regression and scenario-acceptance criteria for these"
    " registered scenarios, not estimates of a general error rate."
)


def d_truth(scenario: Scenario, truth_values: dict[str, float]) -> float:
    """D_truth(N, k): the misfit of F2 against F4's truth on the S1 design
    (the opening and S1, N readings), noise-free, sigma at F4's truth."""
    f4 = member("F4")
    u = f4.fitted(identifiable_of_truth("F4", "coupled-resonators", truth_values))
    counts: dict = {}
    for s in scenario.s1_design:
        counts[s] = counts.get(s, 0) + 1
    settings = sorted(counts)
    return rule.misfit(
        rule.Model(f4, tuple(u)),
        member("F2"),
        settings,
        [counts[s] for s in settings],
        scenario,
    )


def classify(run: Run, result: SessionResult) -> str:
    """ "correct", "wrong", or "neither" for one session of a control."""
    key = run.key
    outcome, decided = result.outcome, result.decided
    truth_member = {
        "C1": "F5a", "C2a": "F2", "C2b": "F1", "C2c": "F2dp", "C2d": "F3", "C2e": "F6",
    }  # fmt: skip
    if key in truth_member:
        if outcome == rule.DECIDED:
            return "correct" if decided == truth_member[key] else "wrong"
        return "wrong" if outcome == rule.NOT_DISTINGUISHABLE else "neither"
    if key == "U1":
        if outcome == rule.NOT_DISTINGUISHABLE and {"F5a", "F5b"} <= set(
            result.tie_group
        ):
            return "correct"
        return "wrong" if outcome == rule.DECIDED else "neither"
    if key == "C4":
        if outcome == rule.NOT_DISTINGUISHABLE:
            return "correct"
        return "wrong" if outcome == rule.DECIDED else "neither"
    if key in ("C6a", "C6b"):
        if outcome == rule.OUTSIDE:
            return "correct"
        return "wrong" if outcome == rule.DECIDED else "neither"
    if key in ("C7a", "C7b"):
        smaller, larger = ("F2", "F4") if key == "C7a" else ("F6", "F6'")
        if outcome == rule.INCONCLUSIVE and result.label.startswith(
            f"{smaller} suffices"
        ):
            return "correct"
        return "wrong" if outcome == rule.DECIDED and decided == larger else "neither"
    if key.startswith("C3"):
        if outcome == rule.DECIDED and decided == "F4":
            return "decided F4"
        if outcome == rule.NOT_DISTINGUISHABLE:
            return "not distinguishable"
        if outcome == rule.INCONCLUSIVE and result.label.startswith("F2 suffices"):
            return "inconclusive, F2 suffices"
        if outcome == rule.INCONCLUSIVE:
            return "other inconclusive"
        return outcome if outcome != rule.DECIDED else f"decided {decided}"
    raise ValueError(f"no classification for {key}")


def coverage(run: Run, results: Sequence[SessionResult]) -> dict[str, Any]:
    """C5: the 95 % intervals (estimate +/- 1.96 SE from the fit's unscaled
    covariance) of f0 and of Q over all trials; a failed or unconverged
    trial is a miss."""
    truth = identifiable_of_truth("F2", run.truth.kind, dict(run.truth.values))
    f2 = member("F2")
    covered = {"f0": 0, "Q": 0}
    trials = []
    for r in results:
        f = r.final_fits.get("F2")
        row: dict[str, Any] = {"seed": r.seed}
        if f is None or not f.converged:
            row["covered"] = {"f0": False, "Q": False}
        else:
            x = f2.natural(f.u)
            se_log = np.sqrt(np.diag(np.array(f.covariance)))
            row["covered"] = {}
            for k, name in enumerate(("f0", "Q")):
                se = x[k] * se_log[k]  # the fitted coordinate is ln x
                hit = abs(x[k] - truth[k]) <= COVERAGE_Z * se
                row["covered"][name] = bool(hit)
                covered[name] += int(hit)
            row["estimate"] = {"f0": x[0], "Q": x[1]}
        trials.append(row)
    low, high = COVERAGE_RANGE
    return {
        "truth": {"f0": truth[0], "Q": truth[1]},
        "covered": covered,
        "trials": len(results),
        "range": [low, high],
        "passed": (
            all(low <= covered[n] <= high for n in covered)
            if len(results) == len(run.seeds)
            else None
        ),
        "not_identified": "R_L, L, C: a property of the transfer port (only f0"
        " and Q are identifiable there), in every trial",
        "per_trial": trials,
    }


def _c3_band(
    run: Run, t: float, d: float, classes: Sequence[str], full: bool
) -> dict[str, Any]:
    """C3's band at T(F4, F2) = ``t`` and its criterion (registration 10)."""
    lam = rule.lambda_up(t, C3_POWER)
    band = "upper" if d >= lam else ("lower" if d < t / 2 else "between")
    found: dict[str, Any] = {"T(F4,F2)": t, "lambda_up": lam, "band": band}
    if band == "upper":
        found["passed"] = (
            classes.count("decided F4") >= CORRECT_AT_LEAST if full else None
        )
        found["criterion"] = f"decided for F4 in at least {CORRECT_AT_LEAST} of 40"
    elif band == "lower":
        found["passed"] = (
            classes.count("not distinguishable") <= WRONG_AT_MOST if full else None
        )
        found["criterion"] = f'"not distinguishable" in at most {WRONG_AT_MOST} of 40'
    else:
        found["passed"] = None
        found["criterion"] = "between the bands: shown only"
    return found


def evaluate_control(
    run: Run,
    results: Sequence[SessionResult],
    th: rule.Thresholds,
    bands: rule.Thresholds | None = None,
) -> dict[str, Any]:
    """The counts of one control and whether it meets its registered
    criterion. ``bands``, when given, are the thresholds whose T(F4, F2)
    sets C3's bands (the follow-up's F.5: part 1's); the bands under
    ``th`` are then reported as a diagnostic."""
    entry: dict[str, Any] = {
        "key": run.key,
        "scenario": run.truth_name,
        "candidates": list(run.scenario.candidates),
        "correct_is": run.correct,
        "seeds": [r.seed for r in results],
    }
    if run.key == "C5":
        entry |= coverage(run, results)
        return entry
    classes = [classify(run, r) for r in results]
    entry["sessions"] = [
        r.summary() | {"class": c} for r, c in zip(results, classes, strict=True)
    ]
    entry["counts"] = {c: classes.count(c) for c in sorted(set(classes))}
    entry["withheld_probed"] = sum(r.probed_withheld for r in results)
    entry["thresholds"] = {
        f"{a}|{b}": th(a, b)
        for a in run.scenario.candidates
        for b in run.scenario.candidates
        if a != b
    }
    if run.key.startswith("C3"):
        values = dict(run.truth.values)
        d = d_truth(run.scenario, values)
        full = len(results) == 40
        setting = th if bands is None else bands
        found = _c3_band(run, setting("F4", "F2"), d, classes, full)
        entry |= {
            "k": dict(run.extra)["k"],
            "D_truth": d,
            "T(F4,F2)": found["T(F4,F2)"],
            "lambda_up": found["lambda_up"],
            "band": found["band"],
            "passed": found["passed"],
            "criterion": found["criterion"],
        }
        if bands is not None:
            entry["bands_under_the_sessions_T"] = _c3_band(
                run, th("F4", "F2"), d, classes, full
            )
        return entry
    n = len(results)
    correct, wrong = classes.count("correct"), classes.count("wrong")
    entry["correct"], entry["wrong"] = correct, wrong
    entry["criterion"] = (
        f"correct in at least {CORRECT_AT_LEAST} of 40 and wrong in at most"
        f" {WRONG_AT_MOST} of 40"
    )
    entry["passed"] = (
        bool(correct >= CORRECT_AT_LEAST and wrong <= WRONG_AT_MOST)
        if n == 40
        else None
    )
    if run.key == "C6b":
        entry["note"] = (
            "C6b passes only because F2's box stops at Q = 0.5 (the ladder's Q"
            " is 0.33)."
        )
    return entry


def all_runs() -> tuple[Run, ...]:
    return (u1(), *controls())


def session_of(
    run: Run,
    seed: int,
    th: rule.Thresholds,
    calibration: str,
    method: str = SS,
    evaluability: bool = False,
) -> SessionResult:
    stop = run.key != "C5"
    strategy = "S1" if run.key == "C5" else "S3"
    return run_session(
        run.scenario,
        Private(run.truth, seed),
        strategy,
        th,
        calibration,
        stop=stop,
        method=method,
        evaluability=evaluability,
    )


def refuse_another_method(calibration: dict[str, Any], method: str) -> None:
    """The follow-up's F.3: sessions under a method use that method's
    calibration. A calibration file of another method is refused (the
    review of step 4, MIN1); ``bands`` and ``fixed_couplings`` are exempt,
    since they take part 1's data on purpose (F.5, O-11 and O-8)."""
    if method_of(calibration) != method:
        raise ValueError(
            f"a calibration by {method_of(calibration)} cannot set the thresholds"
            f" of sessions under {method}"
        )


def run(
    path: Path,
    calibration: dict[str, Any],
    calibration_digest: str,
    seeds: Callable[[Run], Sequence[int]] | None = None,
    keys: Sequence[str] | None = None,
    log=print,
    method: str = SS,
    bands: dict[str, Any] | None = None,
    evaluability: bool = False,
    on_session: Callable[[Run, str, SessionResult], None] | None = None,
    header: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run U1 and every control over their seeds, writing ``path`` after
    each; an entry already in the file is not run again. ``method`` fits
    the sessions (SS by default) and must be ``calibration``'s; ``bands``,
    a calibration file's data, sets C3's bands (the follow-up's F.5)
    instead of ``calibration``. ``evaluability`` evaluates the withheld
    settings by the addendum to registration 8.2 (the follow-up's choice
    9a); ``on_session`` receives every session as it ends (the follow-up's
    per-fit records); ``header`` is written into the file (the follow-up's
    record of code, platform, and seeds). The defaults are part 1's."""
    refuse_another_method(calibration, method)
    data = json.loads(path.read_text()) if path.is_file() else {"entries": []}
    data |= {
        "registration": DIGEST,
        "calibration": calibration_digest,
        "statement": STATEMENT,
    }
    if method != SS or bands is not None:
        data |= {"followup": FOLLOWUP_647_DIGEST, "method": method}
    if header is not None:
        data |= header
    done = {e["key"] for e in data["entries"]}
    for r in all_runs():
        if r.key in done or (keys is not None and r.key not in keys):
            continue
        th = thresholds(r.scenario, calibration)
        band_th = None if bands is None else thresholds(r.scenario, bands)
        chosen = list(r.seeds if seeds is None else seeds(r))
        started = time.perf_counter()
        results = []
        for s in chosen:
            result = session_of(r, s, th, calibration_digest, method, evaluability)
            if on_session is not None:
                on_session(r, r.strategy, result)
            results.append(result)
        entry = evaluate_control(r, results, th, band_th)
        entry["seconds"] = round(time.perf_counter() - started, 1)
        data["entries"].append(entry)
        log(
            f"{r.key}: {entry.get('counts', entry.get('covered'))}"
            f" passed={entry.get('passed')} ({entry['seconds']} s)"
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=1, default=_plain) + "\n")
    return data


def _plain(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    raise TypeError(type(value).__name__)
