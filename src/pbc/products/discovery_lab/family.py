"""The bounded family (registration 2): each member at its port, fitted in
its identifiable parameters, in the coordinates of registration 2 (the
logarithm of each positive parameter; ln I_s itself; R_L + 1 ohm and
R_d + 1 ohm in logarithm), within its box.

A member predicts the real observables of a setting (registration 1): at a
sine setting ln|H| and arg H (radians, in (-pi, pi]) of H = V_node / u; at
an amplitude setting G1 and h3 of the LED port. The responses of the
linear members are the closed forms of ``pbc.electromagnetism.networks``
written in the identifiable parameters; ``elements`` maps the parameters to
a network for the benches and the maps of the reports.
"""

import itertools
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

from pbc.electromagnetism import networks as nw
from pbc.electromagnetism.led_pair import THERMAL_VOLTAGE_V
from pbc.electromagnetism.networks import INTERNAL, OUT, TERMINAL, Rational
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    DRIVING_POINT,
    MAX_STARTS,
    SERIES_RESISTANCE_OHM,
    START_POINTS,
    THERMAL_NODE,
    THERMAL_PORT,
    TRANSFER,
    Setting,
)

RS = SERIES_RESISTANCE_OHM
LOG = "log"  # fitted as ln x
SHIFT = "log of x + 1 ohm"  # fitted as ln(x + 1 ohm)
SELF = "itself"  # already a logarithm (ln I_s)
TWO_PI = 2.0 * math.pi


@dataclass(frozen=True)
class Parameter:
    name: str
    unit: str
    low: float
    high: float
    coordinate: str = LOG

    def to_fitted(self, x: float) -> float:
        if self.coordinate == LOG:
            return math.log(x)
        if self.coordinate == SHIFT:
            return math.log(x + 1.0)
        return float(x)

    def from_fitted(self, u: float) -> float:
        if self.coordinate == LOG:
            return math.exp(u)
        if self.coordinate == SHIFT:
            return math.exp(u) - 1.0
        return float(u)

    @property
    def fitted_box(self) -> tuple[float, float]:
        return self.to_fitted(self.low), self.to_fitted(self.high)


@dataclass(frozen=True)
class Member:
    """A member of the family at its port(s)."""

    name: str
    structure: str
    ports: tuple[str, ...]
    parameters: tuple[Parameter, ...]
    # The coefficients of H at a node for a batch of natural values (rows),
    # lowest power first; None for a member of the amplitude port only.
    response: Callable[[np.ndarray, str], tuple[list, list]] | None = None
    # The amplitude port's (G1, h3) at amplitudes for the natural values.
    amplitude: Callable[[Sequence[float], np.ndarray], np.ndarray] | None = None
    not_identified: tuple[str, ...] = ()  # element values the port does not fix

    @property
    def k(self) -> int:
        """The number of identifiable parameters."""
        return len(self.parameters)

    @property
    def names(self) -> tuple[str, ...]:
        return tuple(p.name for p in self.parameters)

    def natural(self, u: Sequence[float]) -> tuple[float, ...]:
        return tuple(p.from_fitted(x) for p, x in zip(self.parameters, u, strict=True))

    def fitted(self, x: Sequence[float]) -> np.ndarray:
        return np.array(
            [p.to_fitted(v) for p, v in zip(self.parameters, x, strict=True)]
        )

    @property
    def box(self) -> tuple[np.ndarray, np.ndarray]:
        low = np.array([p.fitted_box[0] for p in self.parameters])
        high = np.array([p.fitted_box[1] for p in self.parameters])
        return low, high

    def starts(self) -> np.ndarray:
        """The registered start grid: 5 values per parameter across the box
        in fitted coordinates, at most 625 combinations, the first in
        lexicographic order."""
        axes = [
            np.linspace(lo, hi, START_POINTS) for lo, hi in zip(*self.box, strict=True)
        ]
        grid = itertools.islice(itertools.product(*axes), MAX_STARTS)
        return np.array(list(grid))

    def predict(
        self,
        u: Sequence[float],
        settings: Sequence[Setting],
        nodes: Sequence[str],
        port: str,
    ) -> np.ndarray:
        """The real observables (one row of two per setting) at the fitted
        coordinates ``u`` at ``port``. A square-wave setting is not
        predicted here (``evaluate`` simulates it)."""
        x = self.natural(u)
        if port == AMPLITUDE_PORT:
            if self.amplitude is None:
                raise ValueError(f"{self.name} has no amplitude port")
            amplitudes = np.array([s.amplitude_v for s in settings])
            return self.amplitude(x, amplitudes)
        return self.predict_many(
            np.asarray(u, dtype=float)[None, :], settings, nodes, port
        )[0]

    def predict_many(
        self,
        u: np.ndarray,
        settings: Sequence[Setting],
        nodes: Sequence[str],
        port: str,
    ) -> np.ndarray:
        """``predict`` for a batch of fitted coordinates (rows of ``u``):
        shape (batch, settings, 2)."""
        u = np.atleast_2d(np.asarray(u, dtype=float))
        x = np.column_stack(
            [
                np.vectorize(p.from_fitted)(u[:, k])
                if p.coordinate != LOG
                else np.exp(u[:, k])
                for k, p in enumerate(self.parameters)
            ]
        )
        if port == AMPLITUDE_PORT:
            if self.amplitude is None:
                raise ValueError(f"{self.name} has no amplitude port")
            amplitudes = np.array([s.amplitude_v for s in settings])
            return np.stack([self.amplitude(row, amplitudes) for row in x])
        if self.response is None:
            raise ValueError(f"{self.name} has no linear response")
        out = np.empty((len(u), len(settings), 2))
        by_node: dict[int, list[int]] = {}
        for k, s in enumerate(settings):
            by_node.setdefault(s.node, []).append(k)
        for node, rows in by_node.items():
            f = np.array([settings[k].frequency_hz for k in rows])
            if port == THERMAL_PORT:  # the setting holds the period (s)
                f = 1.0 / f
            values = evaluate(self.response(x, nodes[node]), 2j * np.pi * f)
            out[:, rows, 0] = np.log(np.abs(values))
            out[:, rows, 1] = np.angle(values)
        return out

    def transfer(self, x: Sequence[float], node: str) -> Rational:
        """H at ``node`` for the natural values ``x``, as a ``Rational``."""
        if self.response is None:
            raise ValueError(f"{self.name} has no linear response")
        num, den = self.response(np.asarray(x, dtype=float)[None, :], node)
        return nw.rational(
            [float(np.asarray(c)[0]) for c in num],
            [float(np.asarray(c)[0]) for c in den],
        )


# -- the linear members -------------------------------------------------------
#
# Each linear member gives the coefficients of H at a node for a batch of
# natural parameter values X (rows), numerator and denominator lowest power
# first; ``evaluate`` computes H at complex frequencies for the batch.


def _node(node: str, allowed: tuple[str, ...], member: str) -> None:
    if node not in allowed:
        raise ValueError(f"{member} has no node {node!r}")


def _ones(x: np.ndarray) -> np.ndarray:
    return np.ones(len(x))


def _f0(x, node):  # F0 at the driving point
    _node(node, (TERMINAL,), "F0")
    r = x[:, 0]
    return [r], [RS + r]


def _f1(x, node):
    _node(node, (OUT,), "F1")
    return [_ones(x)], [_ones(x), x[:, 0]]


def _f2(x, node):
    _node(node, (OUT,), "F2")
    w0 = TWO_PI * x[:, 0]
    return [_ones(x)], [_ones(x), 1.0 / (w0 * x[:, 1]), 1.0 / w0**2]


def _f2_prime(x, node):
    _node(node, (OUT,), "F2'")
    w0, d = x[:, 0], x[:, 1]
    return [_ones(x)], [_ones(x), d / w0, 1.0 / w0**2]


def _f2dp(x, node):
    _node(node, (TERMINAL,), "F2dp")
    r_l, ind, c = x[:, 0], x[:, 1], x[:, 2]
    return [_ones(x), r_l * c, ind * c], [_ones(x), (RS + r_l) * c, ind * c]


def _f3(x, node):
    _node(node, (TERMINAL,), "F3")
    ind, c = x[:, 0], x[:, 1]
    return [0.0 * ind, ind], [RS + 0.0 * ind, ind, RS * ind * c]


def _f4(x, node):
    _node(node, (OUT,), "F4")
    w1, w2 = TWO_PI * x[:, 0], TWO_PI * x[:, 1]
    q1, k = x[:, 2], x[:, 3]
    g = 1.0 - k * k
    return (
        [_ones(x), 0.0 * k, 1.0 / w2**2],
        [
            _ones(x),
            1.0 / (w1 * q1),
            1.0 / w2**2 + 1.0 / w1**2,
            g / (w1 * q1 * w2**2),
            g / (w1**2 * w2**2),
        ],
    )


def _f5a(x, node):
    _node(node, (TERMINAL, INTERNAL), "F5a")
    r1, r2, c = x[:, 0], x[:, 1], x[:, 2]
    den = [RS + r1 + r2, (RS + r1) * r2 * c]
    if node == TERMINAL:
        return [r1 + r2, r1 * r2 * c], den
    return [r2], den


def _f5b(x, node):
    _node(node, (TERMINAL, INTERNAL), "F5b")
    ra, rb, cb = x[:, 0], x[:, 1], x[:, 2]
    den = [RS + ra, cb * (RS * (ra + rb) + ra * rb)]
    if node == TERMINAL:
        return [ra, ra * rb * cb], den
    return [ra], den


def evaluate(coefficients, s: np.ndarray) -> np.ndarray:
    """H at the complex frequencies ``s`` (columns) for each row of the
    batch: coefficients lowest power first, by Horner's rule."""
    num, den = coefficients
    s = np.asarray(s, dtype=complex)[None, :]

    def horner(columns):
        value = np.zeros((len(columns[0]), s.shape[1]), dtype=complex)
        for c in reversed(columns):
            value = value * s + np.asarray(c, dtype=float)[:, None]
        return value

    return horner(num) / horner(den)


# -- the LED members ------------------------------------------------------------

LED_POINTS = 512  # phases per period of the steady response
NEWTON_STEPS = 12  # 8 reach the root to rounding over the boxes


def led_box_voltage(
    source_v: np.ndarray, n: float, log_is: float, r_d: float = 0.0, rs: float = RS
) -> np.ndarray:
    """The voltage across the box (the pair and a series R_d) for the source
    voltages ``source_v``: the root of n V_T x + 2 (R_s + R_d) I_s sinh(x)
    = |v_s| for x = v_pair / (n V_T), by Newton's method from above (the
    function is convex and increasing for x >= 0, so the iterates fall
    monotonically to the root), then v_box = v_s - R_s i."""
    vt = n * THERMAL_VOLTAGE_V
    r = rs + r_d
    two_r_is = 2.0 * r * math.exp(log_is)
    v = np.abs(np.asarray(source_v, dtype=float))
    x = np.minimum(v / vt, np.arcsinh(v / two_r_is))
    for _ in range(NEWTON_STEPS):
        f = vt * x + two_r_is * np.sinh(x) - v
        x = x - f / (vt + two_r_is * np.cosh(x))
        x = np.maximum(x, 0.0)
    v_pair = vt * x
    i = (v - v_pair) / r
    return np.sign(source_v) * (v - rs * i)


_K = np.arange(LED_POINTS)
_FOLD = np.minimum(_K % (LED_POINTS // 2), LED_POINTS // 2 - _K % (LED_POINTS // 2))
_SIGN = np.sign(np.cos(2.0 * math.pi * _K / LED_POINTS))
_QUARTER = np.cos(2.0 * math.pi * np.arange(LED_POINTS // 4 + 1) / LED_POINTS)


def led_observables(
    amplitudes: np.ndarray, n: float, log_is: float, r_d: float = 0.0
) -> np.ndarray:
    """(G1, h3) at each amplitude: the fundamental of the box voltage over
    the source amplitude, and the third harmonic over the fundamental, of
    the steady response to A cos(theta). The box is odd and memoryless, so
    the response is solved on a quarter period and unfolded."""
    a = np.asarray(amplitudes, dtype=float)
    quarter = led_box_voltage(a[:, None] * _QUARTER[None, :], n, log_is, r_d)
    v = quarter[:, _FOLD] * _SIGN[None, :]
    spectrum = np.fft.rfft(v, axis=1) * 2.0 / LED_POINTS
    v1, v3 = np.abs(spectrum[:, 1]), np.abs(spectrum[:, 3])
    return np.column_stack([v1 / a, v3 / v1])


def _f0_amplitude(x, amplitudes):
    (r,) = x
    g = r / (RS + r)
    return np.column_stack([np.full(len(amplitudes), g), np.zeros(len(amplitudes))])


def _f6(x, amplitudes):
    n, log_is = x
    return led_observables(amplitudes, n, log_is)


def _f6_prime(x, amplitudes):
    n, log_is, r_d = x
    return led_observables(amplitudes, n, log_is, r_d)


# -- the members ---------------------------------------------------------------

MEMBERS: dict[str, Member] = {
    m.name: m
    for m in (
        Member(
            "F0",
            "resistor: one resistor R",
            (DRIVING_POINT, AMPLITUDE_PORT),
            (Parameter("R", "ohm", 10.0, 1e6),),
            _f0,
            _f0_amplitude,
        ),
        Member(
            "F1",
            "rc-lowpass: R1 in to out, C out to ground",
            (TRANSFER,),
            (Parameter("tau", "s", 0.796e-6, 159e-6),),
            _f1,
            not_identified=("R1", "C"),
        ),
        Member(
            "F2",
            "series-rlc: R_L and L in to out, C out to ground",
            (TRANSFER,),
            (Parameter("f0", "Hz", 1e3, 200e3), Parameter("Q", "", 0.5, 10.0)),
            _f2,
            not_identified=("R_L", "L", "C"),
        ),
        Member(
            "F2'",
            "series-rlc with the parameters named (w0, d)",
            (TRANSFER,),
            (
                Parameter("w0", "rad/s", TWO_PI * 1e3, TWO_PI * 200e3),
                Parameter("d", "", 0.1, 2.0),
            ),
            _f2_prime,
            not_identified=("R_L", "L", "C"),
        ),
        Member(
            "F2dp",
            "series-rlc at the driving point: R_L, L, C in series to ground",
            (DRIVING_POINT,),
            (
                Parameter("R_L", "ohm", 0.0, 300.0, SHIFT),
                Parameter("L", "H", 0.1e-3, 1e-3),
                Parameter("C", "F", 1e-9, 100e-9),
            ),
            _f2dp,
        ),
        Member(
            "F3",
            "parallel-tank: L and C in parallel to ground, lossless",
            (DRIVING_POINT,),
            (Parameter("L", "H", 0.1e-3, 1e-3), Parameter("C", "F", 1e-9, 100e-9)),
            _f3,
        ),
        Member(
            "F4",
            "coupled-resonators: R1 and L1 in to A, C1 A to ground, Cc A to B,"
            " L2 parallel C2 B to ground, out = A",
            (TRANSFER,),
            (
                Parameter("f1", "Hz", 1e3, 200e3),
                Parameter("f2", "Hz", 1e3, 200e3),
                Parameter("Q1", "", 0.5, 10.0),
                Parameter("k", "", 0.0003, 0.3),
            ),
            _f4,
            not_identified=("R1", "L1", "C1", "Cc", "L2", "C2"),
        ),
        Member(
            "F5a",
            "rc-series-parallel: R1, then R2 parallel C to ground",
            (DRIVING_POINT,),
            (
                Parameter("R1", "ohm", 470.0, 10e3),
                Parameter("R2", "ohm", 470.0, 10e3),
                Parameter("C", "F", 1e-9, 100e-9),
            ),
            _f5a,
        ),
        Member(
            "F5b",
            "rc-parallel-series: Ra parallel (Rb + Cb) to ground",
            (DRIVING_POINT,),
            (
                Parameter("Ra", "ohm", 940.0, 20e3),
                Parameter("Rb", "ohm", 492.1, 222.8e3),
                Parameter("Cb", "F", 2.015e-12, 91.22e-9),
            ),
            _f5b,
        ),
        Member(
            "F6",
            "led-pair: two LEDs in anti-parallel, v = n V_T asinh(i / 2 I_s)",
            (AMPLITUDE_PORT,),
            (
                Parameter("n", "", 1.0, 4.0),
                Parameter("ln_Is", "ln A", math.log(1e-22), math.log(1e-12), SELF),
            ),
            amplitude=_f6,
        ),
        Member(
            "F6'",
            "led-pair-series: F6 with a series resistance R_d",
            (AMPLITUDE_PORT,),
            (
                Parameter("n", "", 1.0, 4.0),
                Parameter("ln_Is", "ln A", math.log(1e-22), math.log(1e-12), SELF),
                Parameter("R_d", "ohm", 0.0, 50.0, SHIFT),
            ),
            amplitude=_f6_prime,
            not_identified=("R_d",),
        ),
    )
}

# -- the thermal members (registration 2 and 13, part 2b) -------------------------
#
# The air temperature drives the body through a linear, passive heat flow,
# H(s) = T_body / T_air, s in rad/s and the time constants in seconds: Th1,
# first order; Th2, two real poles (the analogue of the RC-RC ladder, an
# overdamped second-order form); Th-res, the circuit's resonant second-order
# form with w0 and the circuit's range of Q. They are kept apart from
# ``MEMBERS`` (the electrical family); ``member`` finds both.


def _th1(x, node):
    _node(node, (THERMAL_NODE,), "Th1")
    return [_ones(x)], [_ones(x), x[:, 0]]


def _th2(x, node):
    _node(node, (THERMAL_NODE,), "Th2")
    ta, tb = x[:, 0], x[:, 1]
    return [_ones(x)], [_ones(x), ta + tb, ta * tb]


def _th_res(x, node):
    _node(node, (THERMAL_NODE,), "Th-res")
    w0, q = x[:, 0], x[:, 1]
    return [_ones(x)], [_ones(x), 1.0 / (w0 * q), 1.0 / w0**2]


THERMAL_MEMBERS: dict[str, Member] = {
    m.name: m
    for m in (
        Member(
            "Th1",
            "first order: one heat capacity behind one conductance (tau)",
            (THERMAL_PORT,),
            (Parameter("tau", "s", 30.0, 3000.0),),
            _th1,
        ),
        Member(
            "Th2",
            "two real poles (tau_a >= tau_b): two heat capacities in a ladder",
            (THERMAL_PORT,),
            (
                Parameter("tau_a", "s", 10.0, 3000.0),
                Parameter("tau_b", "s", 10.0, 3000.0),
            ),
            _th2,
        ),
        Member(
            "Th-res",
            "the resonant second-order form of the circuit (w0, Q)",
            (THERMAL_PORT,),
            (
                Parameter("w0", "rad/s", TWO_PI / 7200.0, TWO_PI / 60.0),
                Parameter("Q", "", 0.5, 10.0),
            ),
            _th_res,
        ),
    )
}

# Declared nesting (registration 2): (smaller, larger).
NESTED = (("F2", "F4"), ("F6", "F6'"))
THERMAL_NESTED = (("Th1", "Th2"),)  # tau_b -> 0, a limit outside the range


def nested(a: str, b: str) -> tuple[str, str] | None:
    """(smaller, larger) when a and b are a declared nested pair."""
    for small, large in NESTED + THERMAL_NESTED:
        if {a, b} == {small, large}:
            return small, large
    return None


def member(name: str) -> Member:
    if name in THERMAL_MEMBERS:
        return THERMAL_MEMBERS[name]
    return MEMBERS[name]


def ordered_time_constants(u: Sequence[float]) -> tuple[float, ...]:
    """Th2's fitted coordinates with tau_a >= tau_b (registration 2): the
    member is symmetric in its two time constants, so a fit may end with
    them in either order; the larger is reported as tau_a."""
    return tuple(sorted((float(x) for x in u), reverse=True))


# -- maps between elements and identifiable parameters -------------------------


def identifiable_of_truth(
    name: str, kind: str, values: dict[str, float]
) -> tuple[float, ...]:
    """The identifiable parameters of member ``name`` that equal a truth of
    ``kind`` with element ``values`` (for the reports and the coverage
    control)."""
    if kind == "series-rlc" and name == "F2":
        r_l, ind, c = values["R_L"], values["L"], values["C"]
        return (
            1.0 / (TWO_PI * math.sqrt(ind * c)),
            math.sqrt(ind / c) / (RS + r_l),
        )
    if kind == "series-rlc" and name == "F2dp":
        return (values["R_L"], values["L"], values["C"])
    if kind == "coupled-resonators" and name == "F4":
        r1, l1, c1, cc, l2, c2 = (
            values[k] for k in ("R1", "L1", "C1", "Cc", "L2", "C2")
        )
        x, y = c1 + cc, c2 + cc
        return (
            1.0 / (TWO_PI * math.sqrt(l1 * x)),
            1.0 / (TWO_PI * math.sqrt(l2 * y)),
            math.sqrt(l1 / x) / (RS + r1),
            cc / math.sqrt(x * y),
        )
    if kind == "rc-series-parallel" and name == "F5a":
        return (values["R1"], values["R2"], values["C"])
    if kind == "rc-series-parallel" and name == "F5b":
        return f5a_to_f5b(values["R1"], values["R2"], values["C"])
    if kind == "parallel-tank" and name == "F3":
        return (values["L"], values["C"])
    if kind == "rc-lowpass" and name == "F1":
        return ((RS + values["R1"]) * values["C"],)
    if kind == "led-pair" and name == "F6":
        return (values["n"], math.log(values["I_s"]))
    raise ValueError(f"no map from a {kind} truth to {name}")


def f5a_to_f5b(r1: float, r2: float, c: float) -> tuple[float, float, float]:
    """The F5 equivalence: Ra = R1 + R2, Rb = R1 (R1 + R2) / R2,
    Cb = C R2^2 / (R1 + R2)^2."""
    return (r1 + r2, r1 * (r1 + r2) / r2, c * r2 * r2 / (r1 + r2) ** 2)


def f5b_to_f5a(ra: float, rb: float, cb: float) -> tuple[float, float, float]:
    """The inverse of ``f5a_to_f5b``: R1 = Ra Rb / (Ra + Rb),
    R2 = Ra^2 / (Ra + Rb), C = Cb (Ra + Rb)^2 / Ra^2."""
    return (ra * rb / (ra + rb), ra * ra / (ra + rb), cb * (ra + rb) ** 2 / ra**2)


def truth_network(kind: str, values: dict[str, float]) -> nw.Network:
    """The network of a truth, for the simulated bench."""
    if kind == "series-rlc":
        return nw.series_rlc(values["R_L"], values["L"], values["C"], RS)
    if kind == "rc-lowpass":
        return nw.rc_lowpass(values["R1"], values["C"], RS)
    if kind == "parallel-tank":
        return nw.parallel_tank(values["L"], values["C"], RS)
    if kind == "coupled-resonators":
        return nw.coupled_resonators(
            *(values[k] for k in ("R1", "L1", "C1", "Cc", "L2", "C2")), RS
        )
    if kind == "rc-series-parallel":
        return nw.rc_series_parallel(values["R1"], values["R2"], values["C"], RS)
    if kind == "rc-ladder":
        return nw.rc_ladder(values["R1"], values["C1"], values["R2"], values["C2"], RS)
    raise ValueError(f"no network for a truth of kind {kind!r}")
