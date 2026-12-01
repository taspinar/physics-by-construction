"""The agent route, as the replay of a scripted placeholder only
(registration 7; choices 7 a and D).

The placeholder is a scripted policy equal to S1 that calls the same
``measure_response`` tool as every other route. Its trace is recorded once
into ``products/discovery-lab/fixtures/`` (the one replay location, ADR 022
decision 8), labelled as a scripted placeholder, and re-executed against
the seeded bench: every recorded call is dispatched again through the
allowlist, and every result must agree with the recording. It is never
presented as a model run, and no model's selection is compared with
anything. No model, key, or network is used.
"""

import json
import math
from pathlib import Path
from typing import Any

from pbc.products.discovery_lab import rule
from pbc.products.discovery_lab.registration import DIGEST, Private, Run, Setting, u1
from pbc.products.discovery_lab.session import SessionResult, run_session
from pbc.products.discovery_lab.space import setting_of_call

FORMAT = 1
LABEL = (
    "scripted placeholder: a policy equal to S1 through the same tool; not a"
    " model run, and no model's selection"
)
FIXTURE = "placeholder-u1-seed-1.json"
RUN = u1
SEED = 1
TOLERANCE = 1e-9  # relative, between a recorded and a recomputed result


class ReplayMismatch(AssertionError):
    """A replayed call whose result differs from the recording."""


def record(path: Path, calibration: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run the placeholder once on U1 with seed 1 and write its trace."""
    run: Run = RUN()
    th = _thresholds(run, calibration)
    result = run_session(run.scenario, Private(run.truth, SEED), "S1", th)
    data = {
        "format": FORMAT,
        "label": LABEL,
        "registration": DIGEST,
        "run": run.key,
        "seed": SEED,
        "calls": [
            {
                "id": c.id,
                "name": c.name,
                "arguments": c.arguments,
                "ok": r.ok,
                "result": dict(r.content),
            }
            for c, r in result.trace
        ],
        "outcome": result.outcome,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    return data


def _thresholds(run: Run, calibration: dict[str, Any] | None) -> rule.Thresholds:
    if calibration is None:
        return rule.Thresholds(run.scenario.looks)
    from pbc.products.discovery_lab.calibrate import thresholds

    return thresholds(run.scenario, calibration)


def replay(path: Path, calibration: dict[str, Any] | None = None) -> SessionResult:
    """Re-execute the recorded calls against the seeded bench through the
    same tool and rule; raise ``ReplayMismatch`` when a result differs."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("format") != FORMAT or data.get("label") != LABEL:
        raise ReplayMismatch(f"{path} is not a placeholder fixture of format {FORMAT}")
    run: Run = RUN()
    if data["run"] != run.key:
        raise ReplayMismatch(f"{path} records the run {data['run']}, not {run.key}")
    from pbc.agents.messages import ToolCall

    recorded = data["calls"]
    settings: list[Setting] = []
    for call in recorded:
        s = setting_of_call(
            ToolCall(call["id"], call["name"], call["arguments"]), run.scenario
        )
        if s is None:
            raise ReplayMismatch(f"the recorded call {call['id']} names no setting")
        settings.append(s)

    def policy(measured):
        return settings[len(measured)]

    result = run_session(
        run.scenario,
        Private(run.truth, data["seed"]),
        "S1",
        _thresholds(run, calibration),
        policy=policy,
    )
    for (call, got), want in zip(result.trace, recorded, strict=False):
        if got.ok != want["ok"] or set(got.content) != set(want["result"]):
            raise ReplayMismatch(
                f"call {call.id}: {dict(got.content)} != {want['result']}"
            )
        for key, value in want["result"].items():
            if not math.isclose(
                got.content[key], value, rel_tol=TOLERANCE, abs_tol=1e-15
            ):
                raise ReplayMismatch(
                    f"call {call.id}: {key} {got.content[key]!r} != {value!r}"
                )
    if len(result.trace) != len(recorded):
        raise ReplayMismatch(
            f"{len(result.trace)} calls replayed, {len(recorded)} recorded"
        )
    return result
