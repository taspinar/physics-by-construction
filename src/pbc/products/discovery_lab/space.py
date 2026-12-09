"""The split and the development tools (criterion 2; the plan's "The
split").

A scenario's split is registered numerically (registration 9): the
development settings and the withheld ones. The candidate is kept from the
withheld settings by layers in code, none in a prompt:

1. the tool ``measure_response``, the only tool of the candidate's
   allowlist, whose ``Parameter`` bounds are the development space and
   which has no waveform argument, so a withheld setting is a
   ``ToolRejected`` before anything runs;
2. ``DevelopmentBench``, which checks ``Split.admits`` before
   ``Instrument.excite`` (the product's split, not a safety limit; the
   envelope stays the outer guard);
3. the freeze, in ``session``: the evaluator's bench is built only after
   the candidates are frozen in the ledger.

``never_probed`` reads a trace and reports, for each withheld setting,
whether any accepted call had it (the rule of
``pbc.discovery.thermal_transfer.never_probed``, written for settings).
"""

from collections.abc import Callable, Mapping
from dataclasses import dataclass, replace

from pbc.agents.messages import ToolCall, ToolResult
from pbc.agents.tools import Allowlist, Choice, Parameter, Tool
from pbc.instruments import SINE, SQUARE, Capture, Envelope, Instrument
from pbc.products.discovery_lab.evaluate import Measurement, read_capture
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    CAPTURE_SAMPLES,
    ENVELOPE_SERIES_OHM,
    SAMPLES_PER_PERIOD,
    Scenario,
    Setting,
)
from pbc.products.physics_lab.protocol import live_envelope
from pbc.products.physics_lab.quality import IDEAL_RAILS, Rails

TOOL = "measure_response"


def envelope() -> Envelope:
    """``live_envelope(100 ohm)``, unchanged (registration 1.6), with the
    square wave permitted as F145's ``lab_envelope`` permits it: the same
    limits; the development bench never asks for a square wave."""
    return replace(live_envelope(ENVELOPE_SERIES_OHM), waveforms=(SINE, SQUARE))


class Refused(RuntimeError):
    """A setting the split does not admit, refused before the instrument."""


@dataclass(frozen=True)
class Split:
    """The development space of a scenario: sines at the scenario's nodes,
    the varied quantity within its band, the other fixed."""

    scenario: Scenario

    def admits(self, setting: Setting) -> bool:
        s, sc = setting, self.scenario
        if s.waveform != SINE or not 0 <= s.node < len(sc.nodes):
            return False
        low, high = sc.band
        fixed = sc.development[0]
        if sc.varies == "amplitude":
            return s.frequency_hz == fixed.frequency_hz and low <= s.amplitude_v <= high
        return s.amplitude_v == fixed.amplitude_v and low <= s.frequency_hz <= high

    def withheld(self) -> tuple[Setting, ...]:
        return self.scenario.withheld


def capture_rate(setting: Setting) -> float:
    return SAMPLES_PER_PERIOD * setting.frequency_hz


class DevelopmentBench:
    """The development bench: the guarded instruments of the scenario's
    nodes (one per probe position), behind the split. Every capture it
    makes is kept for the export, with its setting. ``rails`` are the
    quality gate's: ideal for the simulated benches (the default), the
    device's for a live bench (Issue #644)."""

    def __init__(
        self,
        instruments: Mapping[int, Instrument],
        split: Split,
        rails: Rails = IDEAL_RAILS,
    ):
        self._instruments = dict(instruments)
        self.split = split
        self.rails = rails
        self.captures: list[tuple[Setting, Capture]] = []
        self.refused: list[tuple[Setting, str]] = []

    def largest_current_a(self) -> float:
        """The largest current through R_s the benches report (A)."""
        return max(
            (
                float(i.snapshot()["device"].get("largest_current_a", 0.0))
                for i in self._instruments.values()
            ),
            default=0.0,
        )

    def measure(self, setting: Setting) -> Measurement:
        if not self.split.admits(setting):
            reason = f"the setting {setting} is not in the development space"
            self.refused.append((setting, reason))
            raise Refused(reason)
        instrument = self._instruments[setting.node]
        instrument.excite(setting.amplitude_v, setting.frequency_hz)
        capture = instrument.acquire(capture_rate(setting), CAPTURE_SAMPLES)
        instrument.output_off()
        self.captures.append((setting, capture))
        return read_capture(capture, setting, self.split.scenario.port, self.rails)


def development_tools(
    bench: DevelopmentBench, budget: int
) -> tuple[Allowlist, Callable[[Setting], dict]]:
    """The candidate's allowlist: one tool, ``measure_response``, bounded to
    the development space; and the function that turns a setting into the
    tool's arguments."""
    sc = bench.split.scenario
    low, high = sc.band
    fixed = sc.development[0]
    if sc.varies == "amplitude":
        frequency = Parameter(
            "frequency_hz",
            "the sine's frequency (Hz)",
            fixed.frequency_hz,
            fixed.frequency_hz,
        )
        amplitude = Parameter("amplitude_v", "the sine's amplitude (V)", low, high)
    else:
        frequency = Parameter("frequency_hz", "the sine's frequency (Hz)", low, high)
        amplitude = Parameter(
            "amplitude_v",
            "the sine's amplitude (V)",
            fixed.amplitude_v,
            fixed.amplitude_v,
        )
    parameters: tuple = (frequency, amplitude)
    if len(sc.nodes) > 1:
        parameters += (Choice("node", "the node the response probe reads", sc.nodes),)

    def measure_response(frequency_hz, amplitude_v, node=None) -> dict[str, float]:
        index = 0 if node is None else sc.nodes.index(node)
        m = bench.measure(Setting(index, float(frequency_hz), float(amplitude_v)))
        if m.values is None:
            return {"valid": 0.0}
        names = ("g1", "h3") if sc.port == AMPLITUDE_PORT else ("ln_gain", "phase_rad")
        return {
            "valid": 1.0,
            names[0]: m.values[0],
            names[1]: m.values[1],
            names[0] + "_se": m.ses[0],
            names[1] + "_se": m.ses[1],
        }

    tool = Tool(
        TOOL,
        "Measure the response of the box at one development setting: a sine of"
        " the given frequency and amplitude, read at the given node.",
        parameters,
        measure_response,
    )

    def arguments(setting: Setting) -> dict:
        found = {
            "frequency_hz": setting.frequency_hz,
            "amplitude_v": setting.amplitude_v,
        }
        if len(sc.nodes) > 1:
            found["node"] = sc.nodes[setting.node]
        return found

    return Allowlist((tool,), budget=budget), arguments


Trace = list[tuple[ToolCall, ToolResult]]


def setting_of_call(call: ToolCall, scenario: Scenario) -> Setting | None:
    """The setting a call names, or None when it names none."""
    a = call.arguments if isinstance(call.arguments, dict) else {}
    try:
        node = scenario.nodes.index(a["node"]) if "node" in a else 0
        return Setting(node, float(a["frequency_hz"]), float(a["amplitude_v"]))
    except KeyError, ValueError, TypeError:
        return None


def never_probed(trace: Trace, scenario: Scenario) -> list[tuple[Setting, bool]]:
    """For each withheld setting, whether no accepted call of the trace had
    it (True: never probed). A withheld square wave cannot be named by the
    tool at all."""
    accepted = [setting_of_call(call, scenario) for call, result in trace if result.ok]
    keys = {s.key() for s in accepted if s is not None}
    return [(w, w.key() not in keys) for w in scenario.withheld]
