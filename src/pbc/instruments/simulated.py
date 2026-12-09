"""The simulated adapter: a bench with a series RLC circuit (execution mode
*simulated*).

A function generator drives the circuit of ``pbc.electromagnetism.circuits``
with V cos(2 pi f t), or with a square wave that steps between 0 V and V
(high for the first half of each period, F145), switched on from rest; a
two-channel oscilloscope
samples the source (channel ``source``) and the capacitor voltage (channel
``response``). Each acquisition integrates the state equations from the
moment the output was set, through a settling time of a number of decay
times 1 / alpha, and samples the record after it, with Gaussian noise of a
stated level drawn from a seeded generator. The same seed and the same
sequence of operations give the same samples. A square drive is integrated
piece by piece between its edges, the state carried across each edge, so
that no edge falls inside an integration step.

``SimulatedNetworkBench`` (F148) drives a linear network of
``pbc.electromagnetism.networks`` behind the series resistor, and channel
``response`` reads one of its nodes: the benches of the System Discovery
Lab's simulated scenarios.

``SimulatedLEDBench`` is the bench of the nonlinear protocol (F145): the
generator drives two LEDs in anti-parallel behind a series resistor
(``pbc.electromagnetism.led_pair``), and channel ``response`` reads the
pair's voltage.

``SimulatedSpeakerBench`` is the bench of the speaker's impedance (Issue
#691): the generator drives a loudspeaker (``pbc.electromagnetism.
loudspeaker``) or the reference resistor that replaces it behind the
series resistor, and channel ``response`` reads the node between them.

The model is the physics layer; this module is only the adapter, and it is
reached only through ``pbc.instruments.Instrument``.
"""

from collections.abc import Mapping
from typing import Any

import numpy as np

from pbc.electromagnetism.circuits import SeriesRLC, simulate
from pbc.electromagnetism.led_pair import LEDPair, RealLEDPair
from pbc.electromagnetism.loudspeaker import LumpedSpeaker, ratio
from pbc.electromagnetism.networks import (
    Network,
    phase_of,
    sine_response,
    square_response,
)
from pbc.instruments.contract import SIMULATED, SINE, SQUARE, Capture, InputRanges

# The circuit of EM5 ("RLC circuits and resonance"): L = 10 mH, C = 100 nF,
# with R = 100 ohm, so that f0 is about 5.03 kHz and Q about 3.16.
BENCH_CIRCUIT = SeriesRLC(resistance=100.0, inductance=10e-3, capacitance=100e-9)
NOISE_V = 0.002  # V, one standard deviation, on each channel
# The noise of a channel on the Analog Discovery 3's 5 V range: 0.13 to
# 0.36 mV rms on the owner's bench (Issue #633), the LED bench of version 2.
RANGE_5V_NOISE_V = 0.0003
SETTLE_DECAYS = 12.0  # the transient falls by e^-12 before the record starts

UNITS = {"t": "s", "source": "V", "response": "V"}


class SimulatedRLCBench:
    """A driver over a deterministic model of the series RLC circuit."""

    mode = SIMULATED
    waveforms = (SINE, SQUARE)

    def __init__(
        self,
        circuit: SeriesRLC = BENCH_CIRCUIT,
        seed: int = 0,
        noise_v: float = NOISE_V,
        settle_decays: float = SETTLE_DECAYS,
    ):
        if noise_v < 0 or settle_decays <= 0:
            raise ValueError("need noise_v >= 0 and settle_decays > 0")
        self.circuit = circuit
        self.seed = seed
        self.noise_v = noise_v
        self.settle_decays = settle_decays
        self._amplitude = 0.0
        self._frequency = 0.0
        self._waveform = SINE
        self._captures = 0

    def identity(self) -> Mapping[str, str]:
        c = self.circuit
        return {
            "device": "simulated bench: function generator, series RLC,"
            " two-channel oscilloscope",
            "model": "pbc.electromagnetism.circuits.SeriesRLC with simulate",
            "resistance_ohm": f"{c.resistance:g}",
            "inductance_h": f"{c.inductance:g}",
            "capacitance_f": f"{c.capacitance:g}",
            "noise_v": f"{self.noise_v:g}",
            "seed": str(self.seed),
            "calibration": "ideal channels: gain 1, no offset, no delay",
        }

    def set_output(
        self, amplitude_v: float, frequency_hz: float, waveform: str = SINE
    ) -> None:
        if waveform not in self.waveforms:
            raise ValueError(f"the simulated bench has no waveform {waveform!r}")
        self._amplitude = float(amplitude_v)
        self._frequency = float(frequency_hz)
        self._waveform = waveform

    def output_off(self) -> None:
        self._amplitude = 0.0

    def capture(self, sample_rate_hz: float, samples: int) -> Capture:
        record = np.arange(samples) / sample_rate_hz
        rng = np.random.default_rng([self.seed, self._captures])
        self._captures += 1
        if self._amplitude == 0.0:
            source = np.zeros(samples)
            response = np.zeros(samples)
        elif self._waveform == SQUARE:
            settle = self.settle_decays / self.circuit.damping_rate
            times = settle + record
            source = square_wave(self._amplitude, self._frequency, times)
            charge, current = self._square_response(times)
            response = self._probe(charge, current)
        else:
            amplitude, omega = self._amplitude, 2.0 * np.pi * self._frequency
            settle = self.settle_decays / self.circuit.damping_rate
            times = np.concatenate([[0.0], settle + record])
            charge, current = simulate(
                self.circuit, lambda t: amplitude * np.cos(omega * t), times
            )
            source = amplitude * np.cos(omega * times[1:])
            response = self._probe(charge[1:], current[1:])
        return Capture(
            sample_rate_hz=sample_rate_hz,
            t=record,
            channels={
                "source": source + rng.normal(0.0, self.noise_v, samples),
                "response": response + rng.normal(0.0, self.noise_v, samples),
            },
            units=UNITS,
        )

    def _square_response(self, times: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """The charge (C) and the current (A) at ``times`` (s, from the
        moment the output was set) under the square drive: integrated from
        rest over each half period at its constant level in turn."""
        half = 0.5 / self._frequency
        charge = np.empty(len(times))
        current = np.empty(len(times))
        state = (0.0, 0.0)
        edge = 0
        while edge * half <= times[-1]:  # a sample on the last edge too
            start, end = edge * half, (edge + 1) * half
            level = self._amplitude if edge % 2 == 0 else 0.0
            inside = (times >= start) & (times < end)
            grid = np.unique(np.concatenate([[start], times[inside], [end]]))
            q, i = simulate(
                self.circuit, lambda t, v=level: v, grid, state[0], state[1]
            )
            at = np.searchsorted(grid, times[inside])
            charge[inside], current[inside] = q[at], i[at]
            state = (float(q[-1]), float(i[-1]))
            edge += 1
        return charge, current

    def _probe(self, charge: np.ndarray, current: np.ndarray) -> np.ndarray:
        """The voltage the response probe reads (V): across the capacitor."""
        return charge / self.circuit.capacitance


def square_wave(
    amplitude_v: float, frequency_hz: float, times: np.ndarray
) -> np.ndarray:
    """The square wave of the contract at ``times`` (s, from the moment the
    output was set): ``amplitude_v`` (V) for the first half of each period
    at ``frequency_hz`` (Hz), 0 V for the second."""
    phase = np.mod(np.asarray(times, dtype=float) * frequency_hz, 1.0)
    return np.where(phase < 0.5, amplitude_v, 0.0)


class ResistorProbeBench(SimulatedRLCBench):
    """The same bench with the response probe moved from the capacitor to
    the resistor: channel ``response`` reads R i (F142, the still-image
    exercise of "Measurement quality and multimodal observations")."""

    def identity(self) -> Mapping[str, str]:
        return {**super().identity(), "probe": "response across the resistor"}

    def _probe(self, charge: np.ndarray, current: np.ndarray) -> np.ndarray:
        """The voltage the response probe reads (V): across the resistor."""
        return self.circuit.resistance * current


# The LED pair of F145's nonlinear protocol: two red LEDs in anti-parallel
# behind 100 ohm; the pair passes 1 mA at about 1.67 V and 10 mA at about
# 1.79 V, typical of a red 5 mm LED.
LED_BENCH_PAIR = LEDPair(resistance=100.0, saturation_current=1e-17, ideality=2.0)


# The bench configurations of version 2 of the amplitude response (Issue
# #633): the LEDs in place, both inputs at ground with the output off (the
# instrument zero), the LEDs removed (channel 2 reads the source through the
# resistor), and the LEDs replaced by a known resistor to ground (a divider).
LED, ZERO, OPEN, DIVIDER = "led", "zero", "open", "divider"
CONFIGURATIONS = (LED, ZERO, OPEN, DIVIDER)
# The wiring faults a pre-check must see, simulated.
MISSING_RESISTOR, SHORTED_RESISTOR, SWAPPED_INPUTS = (
    "missing-resistor",
    "shorted-resistor",
    "swapped-inputs",
)
FAULTS = (MISSING_RESISTOR, SHORTED_RESISTOR, SWAPPED_INPUTS)


class SimulatedLEDBench:
    """A driver over a deterministic model of the LED pair behind its series
    resistor (``pbc.electromagnetism.led_pair``): channel ``source`` reads
    the generator, channel ``response`` the pair's voltage, each with
    Gaussian noise from a seeded generator. The circuit is memoryless, so
    there is no settling; it takes a sine only.

    For version 2 of the amplitude response (Issue #633) the bench also
    has: ``configure``, which the simulated learner calls to rewire it
    (``CONFIGURATIONS``); an instrument offset of each channel
    (``offsets_v``) and a gain of channel 2 relative to channel 1
    (``response_gain``); the divider's resistor ``reference_ohm``; a wiring
    ``fault`` (``FAULTS``); the input ``ranges`` it reports back; and any
    pair with ``pair_voltage`` and ``resistance``
    (``led_pair.RealLEDPair``: unequal LEDs, a series resistance of their
    own). With none of these it is the bench of F145, sample for sample."""

    mode = SIMULATED
    waveforms = (SINE,)

    def __init__(
        self,
        pair: Any = LED_BENCH_PAIR,
        seed: int = 0,
        noise_v: float = NOISE_V,
        *,
        offsets_v: tuple[float, float] = (0.0, 0.0),
        response_gain: float = 1.0,
        reference_ohm: float = 1000.0,
        fault: str | None = None,
        ranges: InputRanges | None = None,
    ):
        if noise_v < 0:
            raise ValueError("need noise_v >= 0")
        if fault is not None and fault not in FAULTS:
            raise ValueError(f"unknown fault {fault!r}; one of {FAULTS}")
        self.pair = pair
        self.seed = seed
        self.noise_v = noise_v
        self.offsets_v = offsets_v
        self.response_gain = response_gain
        self.reference_ohm = reference_ohm
        self.fault = fault
        self.ranges = ranges
        self.configuration = LED
        self._amplitude = 0.0
        self._frequency = 0.0
        self._captures = 0

    def identity(self) -> Mapping[str, str]:
        p = self.pair
        found = {
            "device": "simulated bench: function generator, series resistor and"
            " two LEDs in anti-parallel, two-channel oscilloscope",
            "model": f"pbc.electromagnetism.led_pair.{type(p).__name__}",
            "resistance_ohm": f"{p.resistance:g}",
            "saturation_current_a": f"{p.saturation_current:g}",
            "ideality": f"{p.ideality:g}",
            "noise_v": f"{self.noise_v:g}",
            "seed": str(self.seed),
            "calibration": "ideal channels: gain 1, no offset, no delay",
        }
        if isinstance(p, RealLEDPair):
            found["reverse_saturation_current_a"] = f"{p.reverse_saturation_current:g}"
            found["led_resistance_ohm"] = f"{p.led_resistance:g}"
        if self.offsets_v != (0.0, 0.0) or self.response_gain != 1.0:
            found["calibration"] = (
                f"simulated channels: offsets {self.offsets_v[0]:g} V and"
                f" {self.offsets_v[1]:g} V, gain of channel 2 relative to"
                f" channel 1 {self.response_gain:g}, no delay"
            )
        if self.ranges is not None:
            found["input_ranges_v"] = (
                f"{self.ranges.source_v:g} V and {self.ranges.response_v:g} V"
            )
        if self.fault is not None:
            found["fault"] = self.fault
        return found

    def configure(self, configuration: str) -> None:
        """Rewire the bench, as the learner does by hand (the simulated
        learner of Issue #633)."""
        if configuration not in CONFIGURATIONS:
            raise ValueError(f"unknown configuration {configuration!r}")
        self.configuration = configuration

    def input_ranges(self) -> InputRanges | None:
        return self.ranges

    def set_output(self, amplitude_v: float, frequency_hz: float) -> None:
        self._amplitude = float(amplitude_v)
        self._frequency = float(frequency_hz)

    def output_off(self) -> None:
        self._amplitude = 0.0

    def _node(self, source: np.ndarray) -> np.ndarray:
        """The voltage at channel 2's node for the generator's ``source``."""
        configuration, fault = self.configuration, self.fault
        if configuration == ZERO:
            return np.zeros_like(source)
        if fault == MISSING_RESISTOR:
            return np.zeros_like(source)  # the node hangs on its load only
        if fault == SHORTED_RESISTOR or configuration == OPEN:
            return source
        if configuration == DIVIDER:
            r, rd = self.pair.resistance, self.reference_ohm
            return source * rd / (rd + r)
        return self.pair.pair_voltage(source)

    def capture(self, sample_rate_hz: float, samples: int) -> Capture:
        t = np.arange(samples) / sample_rate_hz
        rng = np.random.default_rng([self.seed, self._captures])
        self._captures += 1
        source = self._amplitude * np.cos(2.0 * np.pi * self._frequency * t)
        response = self._node(source)
        if self.configuration == ZERO:
            source = np.zeros_like(source)  # both inputs at ground
        channels = {
            "source": source + rng.normal(0.0, self.noise_v, samples),
            "response": self.response_gain * response
            + rng.normal(0.0, self.noise_v, samples),
        }
        if self.offsets_v != (0.0, 0.0):
            channels["source"] = channels["source"] + self.offsets_v[0]
            channels["response"] = channels["response"] + self.offsets_v[1]
        if self.fault == SWAPPED_INPUTS:
            channels = {"source": channels["response"], "response": channels["source"]}
        return Capture(
            sample_rate_hz=sample_rate_hz,
            t=t,
            channels=channels,
            units=UNITS,
        )


class SimulatedNetworkBench:
    """A driver over a linear network behind the series resistor R_s
    (``pbc.electromagnetism.networks``, F148): channel ``source`` reads the
    generator, channel ``response`` the network's node ``node``, each with
    Gaussian noise from a seeded generator. The sine and the square wave
    are their periodic steady states, computed in closed form (the square
    wave from a state-space form of the network, ``square_response``), so
    there is no settling time to wait.

    The bench keeps the largest current through R_s of every capture it
    has made (``largest_current_a``, also in its identity): for a sine into
    a passive network it is at most the amplitude over R_s; for the square
    wave's steady state the bench reports it and nothing is claimed for
    hardware. ``stream`` separates the noise of two benches with the same
    seed, for example two probe positions of one session."""

    mode = SIMULATED
    waveforms = (SINE, SQUARE)

    def __init__(
        self,
        network: Network,
        node: str,
        seed: int = 0,
        noise_v: float = NOISE_V,
        stream: int = 0,
    ):
        if noise_v < 0:
            raise ValueError("need noise_v >= 0")
        network.response(node)  # refuses a node the network does not have
        self.network = network
        self.node = node
        self.seed = seed
        self.stream = stream
        self.noise_v = noise_v
        self._amplitude = 0.0
        self._frequency = 0.0
        self._waveform = SINE
        self._captures = 0
        self.largest_current_a = 0.0

    def identity(self) -> Mapping[str, str]:
        values = ", ".join(f"{k} = {v:g}" for k, v in self.network.elements.items())
        return {
            "device": "simulated bench: function generator, series resistor and"
            f" the network {self.network.name}, two-channel oscilloscope",
            "model": "pbc.electromagnetism.networks (steady state)",
            "elements": values,
            "probe": f"response at the node {self.node}",
            "noise_v": f"{self.noise_v:g}",
            "seed": str(self.seed),
            "stream": str(self.stream),
            "largest_current_a": f"{self.largest_current_a:.6g}",
            "calibration": "ideal channels: gain 1, no offset, no delay",
        }

    def set_output(
        self, amplitude_v: float, frequency_hz: float, waveform: str = SINE
    ) -> None:
        if waveform not in self.waveforms:
            raise ValueError(f"the simulated bench has no waveform {waveform!r}")
        self._amplitude = float(amplitude_v)
        self._frequency = float(frequency_hz)
        self._waveform = waveform

    def output_off(self) -> None:
        self._amplitude = 0.0

    def capture(self, sample_rate_hz: float, samples: int) -> Capture:
        t = np.arange(samples) / sample_rate_hz
        rng = np.random.default_rng([self.seed, self.stream, self._captures])
        self._captures += 1
        a, f = self._amplitude, self._frequency
        h = self.network.response(self.node)
        if a == 0.0:
            source = np.zeros(samples)
            response = np.zeros(samples)
            current = np.zeros(samples)
        elif self._waveform == SQUARE:
            source = np.where(phase_of(t, f) < 0.5, a, 0.0)
            response = square_response(h, a, f, t)
            current = square_response(self.network.current, a, f, t)
        else:
            source = a * np.cos(2.0 * np.pi * f * t)
            response = sine_response(h, a, f, t)
            current = sine_response(self.network.current, a, f, t)
        self.largest_current_a = max(
            self.largest_current_a, float(np.max(np.abs(current)))
        )
        return Capture(
            sample_rate_hz=sample_rate_hz,
            t=t,
            channels={
                "source": source + rng.normal(0.0, self.noise_v, samples),
                "response": response + rng.normal(0.0, self.noise_v, samples),
            },
            units=UNITS,
        )


# The speaker of the impedance protocol's simulated bench (Issue #691): a
# small 8 ohm speaker of the kind on the owner's bench, a resonance near
# 450 Hz; not the measured speaker, whose values the data determine.
SPEAKER_BENCH_SPEAKER = LumpedSpeaker(
    re_ohm=7.2, le_h=60e-6, res_ohm=22.0, fs_hz=450.0, qms=3.5
)
# Its two configurations: the speaker in place, and the reference resistor
# in its place.
SPEAKER, REFERENCE = "speaker", "reference"
SPEAKER_CONFIGURATIONS = (SPEAKER, REFERENCE)


class SimulatedSpeakerBench:
    """A driver over the series resistor ``series_ohm`` and a load, the
    ``speaker`` (any object with ``impedance(f)``) or, after
    ``configure(REFERENCE)``, the resistor ``reference_ohm``: channel
    ``source`` reads the generator, channel ``response`` the node between
    the resistor and the load, each with Gaussian noise from a seeded
    generator. The sine is the steady state in closed form, so there is no
    settling; channel 2 may have a ``response_gain`` (complex: a gain and a
    phase) relative to channel 1."""

    mode = SIMULATED
    waveforms = (SINE,)

    def __init__(
        self,
        speaker: Any = SPEAKER_BENCH_SPEAKER,
        series_ohm: float = 100.0,
        reference_ohm: float = 22.0,
        seed: int = 0,
        noise_v: float = RANGE_5V_NOISE_V,
        *,
        response_gain: complex = 1.0,
        ranges: InputRanges | None = None,
    ):
        if noise_v < 0 or not series_ohm > 0 or not reference_ohm > 0:
            raise ValueError("need noise_v >= 0 and positive resistors")
        self.speaker = speaker
        self.series_ohm = series_ohm
        self.reference_ohm = reference_ohm
        self.seed = seed
        self.noise_v = noise_v
        self.response_gain = complex(response_gain)
        self.ranges = ranges
        self.configuration = SPEAKER
        self._amplitude = 0.0
        self._frequency = 0.0
        self._captures = 0

    def identity(self) -> Mapping[str, str]:
        values = ", ".join(
            f"{k} = {v:g}" for k, v in getattr(self.speaker, "to_dict", dict)().items()
        )
        found = {
            "device": "simulated bench: function generator, series resistor and"
            " a loudspeaker or its reference resistor, two-channel oscilloscope",
            "model": f"pbc.electromagnetism.loudspeaker.{type(self.speaker).__name__}",
            "speaker": values,
            "series_resistance_ohm": f"{self.series_ohm:g}",
            "reference_resistance_ohm": f"{self.reference_ohm:g}",
            "noise_v": f"{self.noise_v:g}",
            "seed": str(self.seed),
            "calibration": "ideal channels: gain 1, no offset, no delay",
        }
        if self.response_gain != 1.0:
            found["calibration"] = (
                f"simulated channels: gain of channel 2 relative to channel 1"
                f" {abs(self.response_gain):g} at"
                f" {np.degrees(np.angle(self.response_gain)):g} degrees"
            )
        if self.ranges is not None:
            found["input_ranges_v"] = (
                f"{self.ranges.source_v:g} V and {self.ranges.response_v:g} V"
            )
        return found

    def configure(self, configuration: str) -> None:
        """Rewire the bench, as the learner does by hand."""
        if configuration not in SPEAKER_CONFIGURATIONS:
            raise ValueError(f"unknown configuration {configuration!r}")
        self.configuration = configuration

    def input_ranges(self) -> InputRanges | None:
        return self.ranges

    def set_output(self, amplitude_v: float, frequency_hz: float) -> None:
        self._amplitude = float(amplitude_v)
        self._frequency = float(frequency_hz)

    def output_off(self) -> None:
        self._amplitude = 0.0

    def capture(self, sample_rate_hz: float, samples: int) -> Capture:
        t = np.arange(samples) / sample_rate_hz
        rng = np.random.default_rng([self.seed, self._captures])
        self._captures += 1
        a, f = self._amplitude, self._frequency
        source = a * np.cos(2.0 * np.pi * f * t)
        if a == 0.0:
            response = np.zeros(samples)
        else:
            if self.configuration == REFERENCE:
                z = complex(self.reference_ohm)
            else:
                z = complex(self.speaker.impedance(f))
            h = complex(ratio(z, self.series_ohm)) * self.response_gain
            response = a * abs(h) * np.cos(2.0 * np.pi * f * t + np.angle(h))
        return Capture(
            sample_rate_hz=sample_rate_hz,
            t=t,
            channels={
                "source": source + rng.normal(0.0, self.noise_v, samples),
                "response": response + rng.normal(0.0, self.noise_v, samples),
            },
            units=UNITS,
        )
