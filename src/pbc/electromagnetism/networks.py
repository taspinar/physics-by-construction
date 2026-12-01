"""Small linear networks behind a series resistor, as rational transfer
functions: the members of the System Discovery Lab's bounded family (F148)
and the out-of-family ladder.

Every network is driven by a source of voltage u (the generator W1) through
the declared series resistor R_s and measured at one node. Its response at
a node is the rational function H(s) = V_node / u, and the current through
R_s is Y(s) u. A ``Rational`` holds the coefficients of the numerator and
the denominator in powers of s, highest first, as ``numpy.polyval`` takes
them.

The closed forms are written out per network (``rc_lowpass`` and the
others); ``solve`` is a plain nodal analysis of a list of elements, which
the tests use to check every closed form against the circuit it names.

A sine of amplitude A at angular frequency w gives, in the steady state,
Re(H(jw) A e^(jwt)) at the node (``sine_response``). A square wave that
steps between 0 V and A, high for the first half of each period, gives a
periodic steady state that ``square_response`` computes exactly from a
state-space form of H: the state is carried over each half period by the
matrix exponential, and the periodic state solves one linear system, so no
transient is integrated and no edge falls inside a step.
"""

import math
import warnings
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.linalg import expm
from scipy.signal import BadCoefficients, tf2ss

TERMINAL = "terminal"  # the node the source's resistor feeds (driving point)
OUT = "out"  # the output node of a three-terminal box (transfer)
INTERNAL = "internal"  # the internal node of the two RC networks


@dataclass(frozen=True)
class Rational:
    """H(s) = num(s) / den(s), coefficients highest power first."""

    num: tuple[float, ...]
    den: tuple[float, ...]

    def __post_init__(self):
        if not self.den or all(c == 0 for c in self.den):
            raise ValueError("the denominator is zero")

    def __call__(self, s: ArrayLike) -> NDArray[np.complex128]:
        s = np.asarray(s, dtype=complex)
        return np.polyval(self.num, s) / np.polyval(self.den, s)

    def at(self, frequency_hz: ArrayLike) -> NDArray[np.complex128]:
        """H(j 2 pi f) at ``frequency_hz`` (Hz)."""
        return self(2j * np.pi * np.asarray(frequency_hz, dtype=float))


def _poly(*coefficients: float) -> tuple[float, ...]:
    """Coefficients given lowest power first, returned highest first, with
    leading zeros dropped."""
    c = list(coefficients)[::-1]
    while len(c) > 1 and c[0] == 0.0:
        c.pop(0)
    return tuple(float(x) for x in c)


def rational(
    num_low_first: Sequence[float], den_low_first: Sequence[float]
) -> Rational:
    """A ``Rational`` from coefficients given lowest power first."""
    return Rational(_poly(*num_low_first), _poly(*den_low_first))


@dataclass(frozen=True)
class Network:
    """A network behind R_s: its name, its element values (SI units), the
    response at each node it exposes, and the current through R_s, each as
    a ``Rational`` in the source voltage."""

    name: str
    elements: Mapping[str, float]
    responses: Mapping[str, Rational]
    current: Rational

    def response(self, node: str) -> Rational:
        if node not in self.responses:
            raise ValueError(f"{self.name} has no node {node!r}")
        return self.responses[node]


# -- the closed forms ---------------------------------------------------------


def resistor(r: float, rs: float) -> Network:
    """F0: a resistor R to ground (driving point)."""
    return Network(
        "resistor",
        {"R": r},
        {TERMINAL: rational([r], [rs + r])},
        rational([1.0], [rs + r]),
    )


def rc_lowpass(r1: float, c: float, rs: float) -> Network:
    """F1: R1 from in to out, C from out to ground (transfer):
    H = 1 / (1 + s (R_s + R1) C)."""
    tau = (rs + r1) * c
    return Network(
        "rc-lowpass",
        {"R1": r1, "C": c},
        {OUT: rational([1.0], [1.0, tau])},
        rational([0.0, c], [1.0, tau]),
    )


def series_rlc(r_l: float, ind: float, c: float, rs: float) -> Network:
    """F2 and F2dp: R_L and L in series from in to out, C from out to
    ground. At out (transfer) H = 1 / (1 + s (R_s + R_L) C + s^2 L C); at
    the terminal (driving point) H = Z / (R_s + Z), Z = R_L + s L + 1/(sC)."""
    den = [1.0, (rs + r_l) * c, ind * c]
    return Network(
        "series-rlc",
        {"R_L": r_l, "L": ind, "C": c},
        {
            OUT: rational([1.0], den),
            TERMINAL: rational([1.0, r_l * c, ind * c], den),
        },
        rational([0.0, c], den),
    )


def parallel_tank(ind: float, c: float, rs: float) -> Network:
    """F3: L and C in parallel to ground, lossless (driving point):
    H = s L / (R_s + s L + s^2 R_s L C)."""
    den = [rs, ind, rs * ind * c]
    return Network(
        "parallel-tank",
        {"L": ind, "C": c},
        {TERMINAL: rational([0.0, ind], den)},
        rational([1.0, 0.0, ind * c], den),
    )


def coupled_resonators(
    r1: float, l1: float, c1: float, cc: float, l2: float, c2: float, rs: float
) -> Network:
    """F4: R1 and L1 from in to node A, C1 from A to ground, Cc from A to B,
    L2 parallel C2 from B to ground; out = A. With R = R_s + R1,
    x = C1 + Cc, y = C2 + Cc, Sigma = x y - Cc^2:
    H = (1 + s^2 L2 y) / (1 + s R x + s^2 (L2 y + L1 x) + s^3 R L2 Sigma
    + s^4 L1 L2 Sigma)."""
    r = rs + r1
    x, y = c1 + cc, c2 + cc
    sigma = x * y - cc * cc
    num = [1.0, 0.0, l2 * y]
    den = [1.0, r * x, l2 * y + l1 * x, r * l2 * sigma, l1 * l2 * sigma]
    h = rational(num, den)
    # I = (u - V_A) / (R + s L1) = u (den - num) / ((R + s L1) den)
    num_i = np.polysub(h.den, h.num)
    den_i = np.polymul([l1, r], h.den)
    return Network(
        "coupled-resonators",
        {"R1": r1, "L1": l1, "C1": c1, "Cc": cc, "L2": l2, "C2": c2},
        {OUT: h},
        _strip(num_i, den_i),
    )


def rc_series_parallel(r1: float, r2: float, c: float, rs: float) -> Network:
    """F5a: R1, then R2 parallel C to ground (driving point; the internal
    node between R1 and R2 || C). Z = (R1 + R2 + s R1 R2 C) / (1 + s R2 C)."""
    den = [rs + r1 + r2, (rs + r1) * r2 * c]
    return Network(
        "rc-series-parallel",
        {"R1": r1, "R2": r2, "C": c},
        {
            TERMINAL: rational([r1 + r2, r1 * r2 * c], den),
            INTERNAL: rational([r2], den),
        },
        rational([1.0, r2 * c], den),
    )


def rc_parallel_series(ra: float, rb: float, cb: float, rs: float) -> Network:
    """F5b: Ra parallel (Rb + Cb) to ground (driving point; the internal
    node between Rb and Cb). Z = Ra (1 + s Rb Cb) / (1 + s (Ra + Rb) Cb)."""
    den = [rs + ra, cb * (rs * (ra + rb) + ra * rb)]
    return Network(
        "rc-parallel-series",
        {"Ra": ra, "Rb": rb, "Cb": cb},
        {
            TERMINAL: rational([ra, ra * rb * cb], den),
            INTERNAL: rational([ra], den),
        },
        rational([1.0, (ra + rb) * cb], den),
    )


def rc_ladder(r1: float, c1: float, r2: float, c2: float, rs: float) -> Network:
    """The RC-RC ladder (not a member): R_s and R1, C1 to ground, R2, C2 to
    ground, out at C2. With R = R_s + R1:
    H = 1 / (1 + s (R C1 + R C2 + R2 C2) + s^2 R R2 C1 C2)."""
    r = rs + r1
    den = [1.0, r * c1 + r * c2 + r2 * c2, r * r2 * c1 * c2]
    # I = (u - V1) / R, V1 = V2 (1 + s R2 C2)
    num_i = np.polysub(_poly(*den), _poly(1.0, r2 * c2))
    den_i = np.polymul([r], _poly(*den))
    return Network(
        "rc-ladder",
        {"R1": r1, "C1": c1, "R2": r2, "C2": c2},
        {OUT: rational([1.0], den)},
        _strip(num_i, den_i),
    )


def _strip(num: ArrayLike, den: ArrayLike) -> Rational:
    n = np.trim_zeros(np.asarray(num, dtype=float), "f")
    d = np.trim_zeros(np.asarray(den, dtype=float), "f")
    return Rational(
        tuple(float(x) for x in (n if len(n) else [0.0])), tuple(map(float, d))
    )


# -- nodal analysis, for the checks of the closed forms ----------------------


@dataclass(frozen=True)
class Element:
    """A resistor ``R``, an inductor ``L``, or a capacitor ``C`` of
    ``value`` (ohm, H, F) between two nodes; ``0`` is ground and ``src``
    the ideal source."""

    kind: str
    a: str
    b: str
    value: float

    def admittance(self, s: complex) -> complex:
        if self.kind == "R":
            return 1.0 / self.value
        if self.kind == "L":
            return 1.0 / (s * self.value)
        if self.kind == "C":
            return s * self.value
        raise ValueError(f"unknown element {self.kind!r}")


def solve(elements: Sequence[Element], s: complex) -> dict[str, complex]:
    """The node voltages at the complex frequency ``s`` for a source of 1 V
    at node ``src`` (ground ``0``), by nodal analysis, and the current out
    of the source under the key ``"I(src)"``."""
    nodes = sorted({n for e in elements for n in (e.a, e.b)} - {"0", "src"})
    index = {n: k for k, n in enumerate(nodes)}
    g = np.zeros((len(nodes), len(nodes)), dtype=complex)
    rhs = np.zeros(len(nodes), dtype=complex)
    for e in elements:
        y = e.admittance(s)
        for p, q in ((e.a, e.b), (e.b, e.a)):
            if p in index:
                g[index[p], index[p]] += y
                if q in index:
                    g[index[p], index[q]] -= y
                elif q == "src":
                    rhs[index[p]] += y
    v = np.linalg.solve(g, rhs)
    found = {n: complex(v[index[n]]) for n in nodes}
    voltage = {**found, "src": 1.0, "0": 0.0}
    found["I(src)"] = sum(
        e.admittance(s) * (1.0 - voltage[e.b if e.a == "src" else e.a])
        for e in elements
        if "src" in (e.a, e.b)
    )
    return found


# -- responses in time ----------------------------------------------------------


def sine_response(
    h: Rational, amplitude_v: float, frequency_hz: float, t: ArrayLike
) -> NDArray[np.float64]:
    """The steady response to amplitude_v cos(2 pi f t) at the times ``t``
    (s)."""
    t = np.asarray(t, dtype=float)
    omega = 2.0 * math.pi * frequency_hz
    phasor = complex(h.at(frequency_hz)) * amplitude_v
    return np.real(phasor * np.exp(1j * omega * t))


def square_response(
    h: Rational, amplitude_v: float, frequency_hz: float, t: ArrayLike
) -> NDArray[np.float64]:
    """The periodic steady response at the times ``t`` (s) to the square
    wave that is ``amplitude_v`` for the first half of each period of
    ``frequency_hz`` and 0 V for the second (as
    ``pbc.instruments.simulated.square_wave``)."""
    t = np.asarray(t, dtype=float)
    period = 1.0 / frequency_hz
    half = 0.5 * period
    # Time in units of 1/omega_ref keeps the state matrices well scaled.
    omega_ref = 2.0 * math.pi * frequency_hz
    num = np.asarray(h.num, dtype=float)
    den = np.asarray(h.den, dtype=float)
    degree = len(den) - 1
    scale = omega_ref ** np.arange(degree, -1, -1)  # s = omega_ref * p
    den_p = den * scale
    num_p = np.concatenate([np.zeros(len(den) - len(num)), num]) * scale
    lead = den_p[0]
    if degree == 0:
        gain = num_p[-1] / lead
        level = np.where(phase_of(t, frequency_hz) < 0.5, amplitude_v, 0.0)
        return gain * level
    with warnings.catch_warnings():
        # Leading zeros of a numerator of lower degree; the scaled
        # coefficients are well conditioned.
        warnings.simplefilter("ignore", BadCoefficients)
        a, b, c, d = tf2ss(num_p / lead, den_p / lead)
    n = a.shape[0]
    augmented = np.zeros((n + 1, n + 1))
    augmented[:n, :n], augmented[:n, n:] = a, b

    def step(tau: float) -> tuple[np.ndarray, np.ndarray]:
        e = expm(augmented * tau * omega_ref)
        return e[:n, :n], e[:n, n]

    phi_h, gamma_h = step(half)
    x0 = np.linalg.solve(np.eye(n) - phi_h @ phi_h, phi_h @ gamma_h * amplitude_v)
    x_half = phi_h @ x0 + gamma_h * amplitude_v
    phase = phase_of(t, frequency_hz)
    out = np.empty(len(t))
    cache: dict[float, tuple[np.ndarray, np.ndarray]] = {}
    for k, ph in enumerate(phase):
        high = ph < 0.5
        tau = (ph if high else ph - 0.5) * period
        key = round(tau / period, 12)
        if key not in cache:
            cache[key] = step(tau)
        phi, gamma = cache[key]
        if high:
            x = phi @ x0 + gamma * amplitude_v
            u = amplitude_v
        else:
            x = phi @ x_half
            u = 0.0
        out[k] = float((c @ x)[0] + d[0, 0] * u)
    return out


def phase_of(t: np.ndarray, frequency_hz: float) -> np.ndarray:
    """The fraction of the period at ``t``, in [0, 1), rounded so that a
    sample on an edge falls on it."""
    phase = np.mod(np.round(t * frequency_hz, 12), 1.0)
    return phase
