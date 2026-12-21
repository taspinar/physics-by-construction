"""One discovery session: develop, freeze, evaluate (registrations 5 to 8).

Development: the strategy names settings, the candidate's one tool measures
them through the development bench, and after every reading from the
opening's last on (a look) every candidate is fitted and ``rule.decide``
says whether the session stops and with which outcome. The freeze: the
frozen candidates of registration 8.1 enter the ledger of ``pbc.evidence``
with the digest of their files. Only then is the evaluator's bench built
(a fresh simulated bench with the scenario's private part, noise seed
1000000 + the session's), which measures every withheld setting once; each
frozen candidate is scored by ``rule.score``, and the final evaluation is
recorded against the frozen digest. With ``evaluability=True`` (part 2a on,
the addendum to registration 8.2) each withheld setting is assessed by
``rule.assess`` instead, after the frozen fit's Jacobian accuracy is
computed (``identify.with_accuracy``), and the session's withheld
evaluation is counted by ``rule.withheld_category``; part 1's registered
results keep ``rule.score``, the default.

The scenario's public part goes to the strategy, the tools, and the fits;
the private part (the truth and the seed) only to the bench factories.
"""

import json
import math
import tempfile
import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from pbc.agents.messages import ToolCall
from pbc.electromagnetism.led_pair import LEDPair
from pbc.evidence.pilot import environment
from pbc.evidence.records import (
    COMPLETED,
    DERIVED,
    RAW,
    Artifact,
    Attempt,
    Evaluation,
    FinalEvaluation,
    Ledger,
    RunRecord,
    digest_bytes,
    digest_files,
    digest_value,
    save,
)
from pbc.instruments import Instrument
from pbc.instruments.simulated import SimulatedLEDBench, SimulatedNetworkBench
from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.evaluate import Measurement, predict, read_capture
from pbc.products.discovery_lab.family import member, truth_network
from pbc.products.discovery_lab.identify import (
    Fit,
    Reading,
    fit,
    multi_start,
    start_index,
    with_accuracy,
)
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    CAPTURE_SAMPLES,
    DIGEST,
    EVALUATOR_SEED_OFFSET,
    FOLLOWUP_647_DIGEST,
    MS5,
    OPENING_SETTINGS,
    SS,
    VERSION,
    Private,
    Scenario,
    Setting,
)
from pbc.products.discovery_lab.select import Strategy
from pbc.products.discovery_lab.space import (
    TOOL,
    DevelopmentBench,
    Split,
    Trace,
    capture_rate,
    development_tools,
    envelope,
    never_probed,
)
from pbc.products.physics_lab.quality import IDEAL_RAILS, Rails

EVALUATOR = "pbc.products.discovery_lab withheld evaluation, version 1"
# The addendum to registration 8.2 (``evaluability=True``).
EVALUATOR_AMENDED = (
    "pbc.products.discovery_lab withheld evaluation, version 2"
    " (the addendum to registration 8.2)"
)
ISOLATION = (
    "The candidate's only tool, measure_response, is bounded to the"
    " development space and has no waveform argument; a withheld setting is"
    " refused by the tool and again by the development bench before the"
    " instrument.",
    "The frozen candidates entered the ledger before the evaluator's bench"
    " existed; the evaluator measured each withheld setting once, after the"
    " freeze, with its own noise seed.",
    "The split and the truth of a simulated scenario are in this repository"
    " (pbc.products.discovery_lab.registration) and are not secret: they are"
    " out of the candidate's tool, its prompt, and its recorded sample, not"
    " out of a reader's view of the source.",
)


def _code_identity() -> str:
    src = Path(__file__).parents[3]
    files = [
        *sorted((src / "pbc/products/discovery_lab").glob("*.py")),
        src / "pbc/electromagnetism/networks.py",
        src / "pbc/instruments/simulated.py",
    ]
    return digest_files(files, src)


def instruments(
    scenario: Scenario,
    private: Private,
    seed: int,
    wrap_driver: Callable[[Any], Any] | None = None,
) -> dict[int, Instrument]:
    """The guarded instruments of the scenario's nodes over the private
    truth, under ``live_envelope(100 ohm)``. ``wrap_driver`` receives each
    simulated driver before its ``Instrument`` is built (a call log, for
    the tests), as ``physics_lab.bench.make_instrument`` allows."""
    truth = private.truth
    if truth is None:
        raise ValueError("a simulated bench needs the scenario's truth")
    values = dict(truth.values)
    wrap = (lambda d: d) if wrap_driver is None else wrap_driver
    if scenario.port == AMPLITUDE_PORT:
        pair = LEDPair(values["R"], values["I_s"], values["n"])
        return {
            0: Instrument(wrap(SimulatedLEDBench(pair=pair, seed=seed)), envelope())
        }
    network = truth_network(truth.kind, values)
    return {
        index: Instrument(
            wrap(SimulatedNetworkBench(network, node, seed, stream=index)), envelope()
        )
        for index, node in enumerate(scenario.nodes)
    }


@dataclass
class Frozen:
    candidate: str
    label: str
    fit: Fit
    scores: list[rule.Score] = field(default_factory=list)
    # Under the addendum to registration 8.2 (``evaluability=True``) instead
    # of ``scores``.
    assessments: list[rule.Assessment] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        if self.assessments:
            return all(a.passed for a in self.assessments)
        return bool(self.scores) and all(s.passed for s in self.scores)

    @property
    def category(self) -> str:
        """N-i of this candidate's settings (the addendum to registration
        8.2)."""
        return rule.withheld_category([a.outcome for a in self.assessments])


@dataclass
class SessionResult:
    scenario: str
    strategy: str
    seed: int
    candidates: tuple[str, ...]
    outcome: str
    decided: str | None
    tie_group: tuple[str, ...]
    label: str
    readings: int
    looks: list[dict[str, Any]]
    frozen: list[Frozen]
    never_probed: list[tuple[Setting, bool]]
    refused_calls: int
    largest_current_a: float
    extrapolation: str
    seconds: float
    readings_list: list[Reading]
    trace: Trace
    withheld: list[Measurement]
    ledger: Ledger | None = None
    final_fits: dict[str, Fit] = field(default_factory=dict)
    captures: list[tuple[str, Setting, Any]] = field(default_factory=list)
    root: Path | None = None
    # The fitting method (the follow-up's registration, F.1): SS, the
    # registered fit, unless MS5 is named.
    method: str = SS
    # One record per fit at every look (``log_fits``; by default under MS5
    # only): the follow-up's per-fit quantities of F.7 for full sessions.
    # Never part of ``summary``, the ledger, or a decision.
    fit_log: list[dict[str, Any]] = field(default_factory=list)

    @property
    def probed_withheld(self) -> int:
        return sum(1 for _, never in self.never_probed if not never)

    @property
    def amended(self) -> bool:
        """Whether the withheld evaluation is the addendum's to registration
        8.2."""
        return any(f.assessments for f in self.frozen)

    @property
    def withheld_category(self) -> str | None:
        """N-i over every withheld setting of every frozen candidate (the
        addendum to registration 8.2); None for part 1's registered
        evaluation."""
        if not self.amended:
            return None
        return rule.withheld_category(
            [a.outcome for f in self.frozen for a in f.assessments]
        )

    @property
    def withheld_passed(self) -> bool:
        if self.amended:
            return self.withheld_category == rule.PASSED
        return bool(self.frozen) and all(f.passed for f in self.frozen)

    def summary(self) -> dict[str, Any]:
        """The compact record a results file keeps per session (part 1's
        keys unchanged; under the addendum to registration 8.2 also the
        category, each setting's outcome, reason, and flags)."""
        record = self._summary()
        if self.method != SS:
            record["method"] = self.method
        if self.amended:
            record["withheld_category"] = self.withheld_category
            for entry, f in zip(record["frozen"], self.frozen, strict=True):
                entry["withheld_category"] = f.category
                entry["failed_settings"] = [
                    a.setting for a in f.assessments if a.outcome == rule.FAILED
                ]
                entry["settings"] = [
                    {
                        "setting": a.setting,
                        "outcome": a.outcome,
                        "reason": a.reason,
                        "low_power": a.low_power,
                        "unresolved_direction": a.unresolved_direction,
                    }
                    for a in f.assessments
                ]
        return record

    def _summary(self) -> dict[str, Any]:
        return {
            "seed": self.seed,
            "strategy": self.strategy,
            "outcome": self.outcome,
            "decided": self.decided,
            "tie_group": list(self.tie_group),
            "label": self.label,
            "readings": self.readings,
            "extrapolation": self.extrapolation,
            "frozen": [
                {
                    "candidate": f.candidate,
                    "label": f.label,
                    "withheld_passed": f.passed,
                    "failed_settings": [s.setting for s in f.scores if not s.passed],
                }
                for f in self.frozen
            ],
            "withheld_passed": self.withheld_passed,
            "withheld_probed": self.probed_withheld,
            "refused_calls": self.refused_calls,
            "largest_current_a": round(self.largest_current_a, 9),
        }


def _reading(m: Measurement) -> Reading | None:
    if m.values is None or m.ses is None:
        return None
    return Reading(m.setting, (m.values[0], m.values[1]), (m.ses[0], m.ses[1]))


def run_record(
    scenario: Scenario,
    strategy: str,
    seed: int,
    thresholds: rule.Thresholds,
    calibration: str,
    method: str = SS,
    assumptions: tuple[str, ...] | None = None,
) -> RunRecord:
    configuration: dict[str, Any] = {
        "registration": DIGEST,
        "scenario": asdict(scenario),
        "strategy": strategy,
        "thresholds": {f"{a}|{b}": v for (a, b), v in thresholds.calibrated.items()},
        "calibration": calibration,
    }
    if method != SS:  # part 1's configuration digest unchanged under SS
        configuration |= {"method": method, "followup": FOLLOWUP_647_DIGEST}
    return RunRecord(
        task=(
            f"Say which of {', '.join(scenario.candidates)} is in the box at the"
            f" {scenario.port} port, that the allowed measurements cannot tell,"
            " or that none fits, from at most"
            f" {scenario.budget} development readings."
        ),
        hypothesis="the registered rule's outcome, scored on the withheld settings",
        assumptions=(
            (
                "The box is one of the scenario's candidates or outside the family.",
                "Noise: Gaussian on each channel, 2 mV, from a seeded generator.",
            )
            if assumptions is None
            else assumptions
        ),
        protocol_version=VERSION,
        split={
            "development": f"sines within {scenario.band} ({scenario.varies})",
            "withheld": "sines outside the development band or above A_dev,"
            " and square waves; registered in registration 9",
        },
        seeds=(seed, EVALUATOR_SEED_OFFSET + seed),
        budgets={"readings": scenario.budget, "looks": scenario.looks},
        code=_code_identity(),
        configuration=digest_value(configuration),
        environment=environment(),
    )


def _write(path: Path, data: Any) -> Path:
    path.write_text(json.dumps(data, indent=1, sort_keys=True, default=_json) + "\n")
    return path


def _json(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Setting):
        return asdict(value)
    if hasattr(value, "__dataclass_fields__"):
        return asdict(value)
    raise TypeError(type(value).__name__)


def run_session(
    scenario: Scenario,
    private: Private,
    strategy: str,
    thresholds: rule.Thresholds,
    calibration: str = "",
    out_dir: Path | None = None,
    policy: Callable[[Sequence[Setting]], Setting] | None = None,
    stop: bool = True,
    on_freeze: Callable[[Ledger], None] | None = None,
    evaluability: bool = False,
    method: str = SS,
    log_fits: bool | None = None,
    bench: Callable[[Scenario, Private, int], dict[int, Instrument]] | None = None,
    rails: Rails = IDEAL_RAILS,
    assumptions: tuple[str, ...] | None = None,
) -> SessionResult:
    """One session of ``strategy`` on ``scenario`` with the private part
    ``private``. ``policy``, when given, names the settings instead of the
    strategy (the placeholder's replay). ``stop=False`` runs the whole S1
    design without stopping (control C5). The files of the ledger are
    written to ``out_dir``, or to a temporary directory when it is None.
    ``evaluability=True`` evaluates the withheld settings by the addendum to
    registration 8.2 (part 2a on); the default is part 1's registered
    ``rule.score``. ``method`` fits every candidate at every look by SS,
    the registered fit and the default, or by MS5 (the follow-up's
    registration, F.1). ``log_fits``, by default under MS5, keeps one
    record per fit at every look in ``SessionResult.fit_log``
    (``logged_fit``); the fits, and so the session, are the same with or
    without it.

    ``bench`` builds the guarded instruments of the scenario's nodes from
    the private part and a seed, for the development and again, after the
    freeze, for the withheld evaluation (by default ``instruments``, the
    simulated benches over the truth); ``rails`` are the quality gate's
    (ideal for the simulated benches, the default; the device's for a live
    bench); ``assumptions`` replace the run record's (the live blind run of
    Issue #644). The defaults leave every registered route as it was."""
    started = time.perf_counter()
    build = instruments if bench is None else bench
    logging = method == MS5 if log_fits is None else log_fits
    fit_log: list[dict[str, Any]] = []
    seed = private.seed
    bench = DevelopmentBench(build(scenario, private, seed), Split(scenario), rails)
    tools, arguments = development_tools(bench, scenario.budget)
    chooser = Strategy(strategy if policy is None else "S1", scenario, seed)
    trace: Trace = []
    readings: list[Reading] = []
    measured: list[Setting] = []
    looks: list[dict[str, Any]] = []
    decision: rule.Decision | None = None
    fits: dict[str, Fit] = {}
    refused = 0
    for call_number in range(scenario.budget):
        setting = (
            policy(measured) if policy is not None else chooser.next(measured, decision)
        )
        call = ToolCall(f"call-{call_number + 1}", TOOL, arguments(setting))
        result = tools.dispatch(call)
        trace.append((call, result))
        if not result.ok:
            refused += 1
            continue
        measured.append(setting)
        m = _read(bench.captures[-1][1], setting, scenario.port, rails)
        reading = _reading(m)
        if reading is not None:
            readings.append(reading)
        if len(measured) < OPENING_SETTINGS or (
            not stop and len(measured) < scenario.budget
        ):
            continue
        if logging:
            fits = {}
            for c in scenario.candidates:
                fits[c], entry = logged_fit(member(c), readings, scenario, method)
                where = {"look": len(looks) + 1 if stop else None}
                where |= {"measured": len(measured), "readings": len(readings)}
                fit_log.append(where | entry)
        else:
            fits = {
                c: fit(
                    member(c), readings, scenario.nodes, scenario.port, method=method
                )
                for c in scenario.candidates
            }
        if not stop:
            continue
        acceptance = {c: rule.accept(fits[c], readings, scenario.looks) for c in fits}
        decision = rule.decide(
            scenario,
            fits,
            acceptance,
            readings,
            thresholds,
            len(looks) + 1,
            adaptive=chooser.adaptive and policy is None,
        )
        looks.append(_look(decision, fits, acceptance))
        if decision.outcome is not None:
            break
    if not stop:
        unstopped = _unstopped(scenario, strategy, seed, readings, trace, fits, started)
        unstopped.method = method
        unstopped.fit_log = fit_log
        return unstopped
    assert decision is not None and decision.outcome is not None
    root = Path(tempfile.mkdtemp(prefix="discovery-")) if out_dir is None else out_dir
    root.mkdir(parents=True, exist_ok=True)
    ledger = Ledger(
        run_record(
            scenario, strategy, seed, thresholds, calibration, method, assumptions
        )
    )
    development = _write(
        root / "development.json",
        {
            "scenario": scenario.name,
            "readings": [asdict(r) for r in readings],
            "trace": [
                {"call": asdict(c), "ok": r.ok, "result": dict(r.content)}
                for c, r in trace
            ],
            "looks": looks,
        },
    )
    dev_artifact = Artifact.of("development readings and trace", development, root, RAW)
    dev_digest = digest_bytes(development.read_bytes())
    for c in scenario.candidates:
        ledger.add_attempt(
            Attempt(f"development-{c}", c, ledger.cycle, COMPLETED, (), (dev_artifact,))
        )
    frozen = _frozen(decision, fits)
    for f in frozen:
        path = _write(
            root / f"candidate-{_safe(f.candidate)}.json",
            {
                "candidate": f.candidate,
                "label": f.label,
                "parameters": dict(
                    zip(
                        member(f.candidate).names,
                        member(f.candidate).natural(f.fit.u),
                        strict=True,
                    )
                ),
                "fitted_coordinates": list(f.fit.u),
                "covariance": [list(r) for r in f.fit.covariance],
                "chi2": f.fit.chi2,
                "dof": f.fit.dof,
                "development_digest": dev_digest,
            },
        )
        ledger.freeze(
            f.candidate, "1", (Artifact.of("frozen candidate", path, root, DERIVED),)
        )
    if on_freeze is not None:
        on_freeze(ledger)
    # Only now does the evaluator's bench exist.
    evaluator = build(scenario, private, EVALUATOR_SEED_OFFSET + seed)
    withheld = []
    for w in scenario.withheld:
        instrument = evaluator[w.node]
        instrument.excite(w.amplitude_v, w.frequency_hz, w.waveform)
        capture = instrument.acquire(capture_rate(w), CAPTURE_SAMPLES)
        instrument.output_off()
        bench.captures.append((w, capture))
        withheld.append(_read(capture, w, scenario.port, rails))
    withheld_path = _write(
        root / "withheld.json",
        [
            {
                "setting": asdict(m.setting),
                "values": m.values,
                "ses": m.ses,
                "note": m.note,
            }
            for m in withheld
        ],
    )
    withheld_artifact = Artifact.of("withheld measurements", withheld_path, root, RAW)
    m_count = len(scenario.withheld)
    for f in frozen:
        mem = member(f.candidate)
        cov = np.array(f.fit.covariance)
        if evaluability:
            # The frozen fit was fitted to exactly these readings (the last
            # look's).
            f.fit = with_accuracy(f.fit, mem, readings, scenario.nodes, scenario.port)
        for m in withheld:
            if m.values is None or m.ses is None:
                if evaluability:
                    # Not evaluable with its reason, never skipped (the
                    # addendum to registration 8.2, item 5 (0)); part 1's
                    # registered route skips it, as registered.
                    p = predict(
                        mem, f.fit.u, cov, m.setting, scenario.nodes, scenario.port
                    )
                    f.assessments.append(
                        rule.unavailable(
                            _setting_label(m.setting, scenario),
                            len(p.values),
                            f.fit,
                            m_count,
                        )
                    )
                continue
            p = predict(mem, f.fit.u, cov, m.setting, scenario.nodes, scenario.port)
            label = _setting_label(m.setting, scenario)
            wrap_odd = scenario.port != AMPLITUDE_PORT
            if evaluability:
                f.assessments.append(
                    rule.assess(
                        label,
                        np.array(m.values),
                        np.array(p.values),
                        np.array(p.jacobian),
                        f.fit,
                        np.array(m.ses),
                        m_count,
                        wrap_odd=wrap_odd,
                    )
                )
                continue
            f.scores.append(
                rule.score(
                    label,
                    np.array(m.values),
                    np.array(p.values),
                    np.array(p.jacobian),
                    np.array(f.fit.information),
                    np.array(m.ses),
                    m_count,
                    wrap_odd=wrap_odd,
                )
            )
        frozen_record = ledger.frozen_of(f.candidate, ledger.cycle)
        assert frozen_record is not None
        if evaluability:
            # Not evaluable or not computable decides nothing (None); d^2
            # where C-1 computed a finite value.
            category = f.category
            correct = None if category in (rule.PARTLY, rule.WHOLLY) else f.passed
            metrics = {a.setting: a.d2 for a in f.assessments if math.isfinite(a.d2)}
        else:
            correct = f.passed
            metrics = {s.setting: s.d2 for s in f.scores}
        evaluation = Evaluation(
            f"final evaluation of {f.candidate}",
            EVALUATOR_AMENDED if evaluability else EVALUATOR,
            correct,
            metrics,
            {"withheld settings": m_count},
            (withheld_artifact, *frozen_record.artifacts),
            _code_identity(),
            ledger.record.configuration,
        )
        ledger.add_final(
            FinalEvaluation(
                f.candidate,
                frozen_record.version,
                frozen_record.cycle,
                frozen_record.digest,
                evaluation,
                ISOLATION,
            ),
            root,
        )
    save(ledger, root / "evidence.json")
    largest = bench.largest_current_a()
    return SessionResult(
        scenario=scenario.name,
        strategy=strategy if policy is None else "scripted placeholder",
        seed=seed,
        candidates=scenario.candidates,
        outcome=decision.outcome,
        decided=decision.decided,
        tie_group=decision.tie_group,
        label=decision.label,
        readings=len(measured),
        looks=looks,
        frozen=frozen,
        never_probed=never_probed(trace, scenario),
        refused_calls=refused,
        largest_current_a=largest,
        extrapolation=decision.extrapolation,
        seconds=time.perf_counter() - started,
        readings_list=readings,
        trace=trace,
        withheld=withheld,
        ledger=ledger,
        final_fits=fits,
        captures=[
            ("development" if k < len(measured) else "withheld", st, cap)
            for k, (st, cap) in enumerate(bench.captures)
        ],
        root=root,
        method=method,
        fit_log=fit_log,
    )


def _read(capture: Any, setting: Setting, port: str, rails: Rails) -> Measurement:
    """``read_capture`` as every registered route calls it; the rails are
    passed only when they are not the default (a live bench)."""
    if rails is IDEAL_RAILS:
        return read_capture(capture, setting, port)
    return read_capture(capture, setting, port, rails)


def logged_fit(
    mem: Any, readings: Sequence[Reading], scenario: Scenario, method: str
) -> tuple[Fit, dict[str, Any]]:
    """The fit ``run_session`` makes, with its record (the follow-up's F.7
    for full sessions): the member, chi^2, the fitted coordinates,
    convergence, the grid index of the start the fit came from, and the
    wall-clock seconds of the fit (the grid evaluation included); under MS5
    also chi^2 of SS's refinement, the winning start's rank, the tie flag,
    and the chi^2 levels (``followup.minima``). The seconds are reported
    only, never an input of a decision."""
    from pbc.products.discovery_lab.followup import minima

    nodes, port = scenario.nodes, scenario.port
    began = time.perf_counter()
    if method == MS5:
        found = multi_start(mem, readings, nodes, port)
        seconds = time.perf_counter() - began
        chosen = found.fit
        start = found.starts[found.winner]
        extra = minima(found, mem).record()
    else:
        chosen = fit(mem, readings, nodes, port, method=method)
        seconds = time.perf_counter() - began
        start = start_index(mem, readings, nodes, port)  # after the timing
        extra = {"member": mem.name}
    return chosen, extra | {
        "method": method,
        "chi2": chosen.chi2,
        "u": list(chosen.u),
        "converged": bool(chosen.converged),
        "start": int(start),
        "seconds": seconds,
    }


def _safe(name: str) -> str:
    return name.replace("'", "-prime")


def _setting_label(s: Setting, scenario: Scenario) -> str:
    if scenario.port == AMPLITUDE_PORT:
        return f"{s.amplitude_v:g} V"
    return f"{s.waveform} {s.frequency_hz:.6g} Hz at {scenario.nodes[s.node]}"


def _frozen(decision: rule.Decision, fits: Mapping[str, Fit]) -> list[Frozen]:
    """Registration 8.1 (and, for registration 12's secondary, its
    "inconclusive (secondary)" as an inconclusive outcome)."""
    if decision.outcome == rule.DECIDED:
        assert decision.decided is not None
        return [Frozen(decision.decided, "decided", fits[decision.decided])]
    if decision.outcome == rule.NOT_DISTINGUISHABLE:
        return [
            Frozen(c, "member of the tie group", fits[c]) for c in decision.tie_group
        ]
    if decision.outcome in (rule.INCONCLUSIVE, rule.SECONDARY_INCONCLUSIVE):
        names = list(decision.tie_group)
        if decision.top in names:
            names.remove(decision.top)
            names.insert(0, decision.top)
        return [
            Frozen(c, "top of R" if c == decision.top else "member of R", fits[c])
            for c in names
        ]
    best = min(fits, key=lambda c: fits[c].chi2)
    return [
        Frozen(best, "not accepted (the best member, outside the family)", fits[best])
    ]


def _look(
    decision: rule.Decision, fits: Mapping[str, Fit], acceptance
) -> dict[str, Any]:
    d = decision.discriminability
    return {
        "look": decision.look,
        "readings": decision.readings,
        "n_left": decision.n_left,
        "fits": {
            c: {
                "chi2": round(f.chi2, 6),
                "dof": f.dof,
                "p": f.p,
                "aicc": round(f.aicc, 6),
                "accepted": acceptance[c].accepted,
                "in_contention": acceptance[c].in_contention,
                "reasons": list(acceptance[c].reasons),
            }
            for c, f in fits.items()
        },
        "rejected": decision.rejected,
        "remaining": list(decision.remaining),
        "top": decision.top,
        "rival": decision.rival,
        "threshold": decision.threshold,
        "structural": decision.structural,
        "D": None if d is None else {"n": d.n, "value": d.value, "design": d.design},
        "outcome": decision.outcome,
        "decided": decision.decided,
        "tie_group": list(decision.tie_group),
        "label": decision.label,
        "extrapolation": decision.extrapolation,
        "next_rule": decision.next_rule,
        "notes": decision.notes,
    }


def _unstopped(
    scenario, strategy, seed, readings, trace, fits, started
) -> SessionResult:
    return SessionResult(
        scenario=scenario.name,
        strategy=f"{strategy} without stopping",
        seed=seed,
        candidates=scenario.candidates,
        outcome="",
        decided=None,
        tie_group=(),
        label="",
        readings=len(readings),
        looks=[],
        frozen=[],
        never_probed=never_probed(trace, scenario),
        refused_calls=0,
        largest_current_a=0.0,
        extrapolation="",
        seconds=time.perf_counter() - started,
        readings_list=list(readings),
        trace=trace,
        withheld=[],
        final_fits=dict(fits),
    )
