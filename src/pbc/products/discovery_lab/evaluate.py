"""Observables and predictions (registration 1 and 8).

``read_capture`` reads a capture's real observables with their capture SEs:
at a sine setting ln|H| and arg H from
``pbc.products.physics_lab.resonance.analyse_point``; at an amplitude
setting G1 and h3 from ``pbc.products.physics_lab.nonlinear.analyse_amplitude``;
at a square-wave setting the complex transfer at the orders 1, 3, 5 from one
least-squares fit of cosines and sines of the orders 1, 3, 5, 7 and a
constant to each channel, with SEs from the residual variance as
``nonlinear.fit_harmonics`` computes them. Every capture passes the quality
gate first; an invalid one has no observables and is never fitted.

``predict`` gives a frozen candidate's prediction of a withheld setting and
its covariance, propagated from the parameter covariance by finite
differences. A square-wave prediction simulates the candidate's periodic
steady response at the capture's sample times and reads it by the same
harmonic fit, so the measurement and the prediction are read alike.
"""

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

from pbc.electromagnetism.networks import phase_of, square_response
from pbc.instruments import SQUARE, Capture
from pbc.products.discovery_lab.family import Member
from pbc.products.discovery_lab.registration import (
    AMPLITUDE_PORT,
    CAPTURE_SAMPLES,
    LED_FREQUENCY_HZ,
    SAMPLES_PER_PERIOD,
    SQUARE_FIT_ORDERS,
    SQUARE_ORDERS,
    Setting,
)
from pbc.products.physics_lab.nonlinear import NonlinearSettings, analyse_amplitude
from pbc.products.physics_lab.quality import IDEAL_RAILS, Rails, gate
from pbc.products.physics_lab.resonance import analyse_point

LED_SETTINGS = NonlinearSettings(frequency_hz=LED_FREQUENCY_HZ)


@dataclass(frozen=True)
class Measurement:
    """A capture read at its setting: the real observables and their SEs,
    or None with the gate's reasons."""

    setting: Setting
    values: tuple[float, ...] | None
    ses: tuple[float, ...] | None
    note: str


def wrap(x: float) -> float:
    """Into (-pi, pi]."""
    return float(np.pi - np.mod(np.pi - x, 2.0 * np.pi))


def read_capture(
    capture: Capture, setting: Setting, port: str, rails: Rails = IDEAL_RAILS
) -> Measurement:
    """The capture's observables at ``setting``; ``rails`` are the gate's
    (the device's for a recorded live capture, part 2a; ideal for the
    simulated benches, the default)."""
    if setting.waveform == SQUARE:
        return read_square(capture, setting)
    if port == AMPLITUDE_PORT:
        m = analyse_amplitude(capture, setting.amplitude_v, LED_SETTINGS, rails)
        if m.point is None:
            return Measurement(setting, None, None, m.note)
        p = m.point
        return Measurement(setting, (p.gain, p.h3), (p.gain_se, p.h3_se), "read")
    m = analyse_point(capture, setting.frequency_hz, setting.amplitude_v, rails)
    if m.point is None:
        return Measurement(setting, None, None, m.note)
    p = m.point
    return Measurement(
        setting,
        (math.log(p.gain), wrap(math.radians(p.phase_deg))),
        (p.gain_se / p.gain, math.radians(p.phase_se_deg)),
        "read",
    )


def harmonic_phasors(
    t: np.ndarray, v: np.ndarray, frequency_hz: float, valid: np.ndarray
) -> dict[int, tuple[complex, np.ndarray]]:
    """The complex amplitude a - j b of each order of ``SQUARE_FIT_ORDERS``
    (a cos + b sin) and the covariance of (a, b), from one least-squares
    fit with a constant; the covariance from the residual variance, as in
    ``nonlinear.fit_harmonics``."""
    keep = np.asarray(valid) & np.isfinite(v)
    tk, vk = t[keep], v[keep]
    columns = []
    for n in SQUARE_FIT_ORDERS:
        omega = 2.0 * math.pi * n * frequency_hz
        columns += [np.cos(omega * tk), np.sin(omega * tk)]
    design = np.column_stack([*columns, np.ones(len(tk))])
    coefficients, *_ = np.linalg.lstsq(design, vk, rcond=None)
    residuals = vk - design @ coefficients
    variance = float(residuals @ residuals) / (len(tk) - design.shape[1])
    covariance = variance * np.linalg.inv(design.T @ design)
    found = {}
    for k, n in enumerate(SQUARE_FIT_ORDERS):
        a, b = coefficients[2 * k], coefficients[2 * k + 1]
        found[n] = (complex(a, -b), covariance[2 * k : 2 * k + 2, 2 * k : 2 * k + 2])
    return found


def log_and_phase_se(c: complex, block: np.ndarray) -> tuple[float, float]:
    """The SEs of ln|c| and arg c from the covariance ``block`` of (a, b),
    c = a - j b."""
    return _log_and_phase_se(c, block)


def _log_and_phase_se(c: complex, block: np.ndarray) -> tuple[float, float]:
    a, b = c.real, -c.imag
    m2 = a * a + b * b
    g_log = np.array([a, b]) / m2
    g_arg = np.array([b, -a]) / m2
    return (
        math.sqrt(max(float(g_log @ block @ g_log), 0.0)),
        math.sqrt(max(float(g_arg @ block @ g_arg), 0.0)),
    )


def square_observables(
    t: np.ndarray,
    source: np.ndarray,
    response: np.ndarray,
    frequency_hz: float,
    masks: tuple[np.ndarray, np.ndarray] | None = None,
) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """ln|V_n / S_n| and arg(V_n / S_n) for n = 1, 3, 5, and their SEs."""
    keep_s = np.ones(len(t), bool) if masks is None else masks[0]
    keep_r = np.ones(len(t), bool) if masks is None else masks[1]
    s = harmonic_phasors(t, source, frequency_hz, keep_s)
    r = harmonic_phasors(t, response, frequency_hz, keep_r)
    values, ses = [], []
    for n in SQUARE_ORDERS:
        ratio = r[n][0] / s[n][0]
        ls, ps = _log_and_phase_se(*s[n])
        lr, pr = _log_and_phase_se(*r[n])
        values += [math.log(abs(ratio)), wrap(math.atan2(ratio.imag, ratio.real))]
        ses += [math.hypot(ls, lr), math.hypot(ps, pr)]
    return tuple(values), tuple(ses)


def read_square(capture: Capture, setting: Setting) -> Measurement:
    f = setting.frequency_hz
    highest = max(SQUARE_FIT_ORDERS) * f
    verdict = gate(capture, setting.amplitude_v, highest, waveform=SQUARE)
    if not verdict.valid:
        return Measurement(setting, None, None, "; ".join(verdict.reasons))
    t = np.asarray(capture.t, dtype=float)
    values, ses = square_observables(
        t,
        np.asarray(capture.channels["source"], dtype=float),
        np.asarray(capture.channels["response"], dtype=float),
        f,
        (verdict.masks["source"], verdict.masks["response"]),
    )
    return Measurement(setting, values, ses, "read")


def square_times(frequency_hz: float) -> np.ndarray:
    return np.arange(CAPTURE_SAMPLES) / (SAMPLES_PER_PERIOD * frequency_hz)


def predicted_observables(
    member: Member,
    u: Sequence[float],
    setting: Setting,
    nodes: Sequence[str],
    port: str,
) -> np.ndarray:
    """The noise-free observables ``member`` predicts at ``setting``."""
    if setting.waveform != SQUARE:
        return member.predict(u, [setting], nodes, port)[0]
    f, a = setting.frequency_hz, setting.amplitude_v
    t = square_times(f)
    h = member.transfer(member.natural(u), nodes[setting.node])
    source = np.where(phase_of(t, f) < 0.5, a, 0.0)
    response = square_response(h, a, f, t)
    values, _ = square_observables(t, source, response, f)
    return np.array(values)


@dataclass(frozen=True)
class Prediction:
    setting: Setting
    values: tuple[float, ...]
    covariance: tuple[tuple[float, ...], ...]
    jacobian: tuple[tuple[float, ...], ...]


def predict(
    member: Member,
    u: Sequence[float],
    covariance: np.ndarray,
    setting: Setting,
    nodes: Sequence[str],
    port: str,
    observe: Callable[..., np.ndarray] | None = None,
    wrap_odd: bool | None = None,
) -> Prediction:
    """The prediction and its covariance J C J' (J by central differences
    in the fitted coordinates). ``observe(member, u, setting, nodes, port)``
    computes the observables (``predicted_observables`` by default: a sine,
    a square wave, or an amplitude setting); ``wrap_odd`` wraps every second
    observable's difference as a phase (by default at every port but the
    amplitude port, as part 1 computed it)."""
    observe = predicted_observables if observe is None else observe
    wrap = port != AMPLITUDE_PORT if wrap_odd is None else wrap_odd
    u = np.asarray(u, dtype=float)
    centre = observe(member, u, setting, nodes, port)
    low, high = member.box
    jacobian = np.empty((len(centre), len(u)))
    for k in range(len(u)):
        step = 1e-6 * max(1.0, abs(u[k]))
        up, down = u.copy(), u.copy()
        up[k] = min(u[k] + step, high[k])
        down[k] = max(u[k] - step, low[k])
        diff = np.asarray(observe(member, up, setting, nodes, port)) - np.asarray(
            observe(member, down, setting, nodes, port)
        )
        if wrap:
            diff[1::2] = np.pi - np.mod(np.pi - diff[1::2], 2.0 * np.pi)
        jacobian[:, k] = diff / (up[k] - down[k])
    sigma = jacobian @ np.asarray(covariance, dtype=float) @ jacobian.T
    return Prediction(
        setting,
        tuple(float(x) for x in centre),
        tuple(tuple(float(v) for v in row) for row in sigma),
        tuple(tuple(float(v) for v in row) for row in jacobian),
    )
