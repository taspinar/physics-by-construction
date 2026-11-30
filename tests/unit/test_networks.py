"""The networks of the System Discovery Lab (F148) and their simulated bench:
every closed form against a nodal analysis of the circuit it names, the
square wave's periodic steady state against a direct integration, the
identifiable parametrisations of the family against the element networks,
the F5 equivalence, and the bench against the conformance suite."""

import math

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.signal import tf2ss

from pbc.electromagnetism import networks as nw
from pbc.electromagnetism.led_pair import LEDPair, harmonics
from pbc.instruments.conformance import (
    NOT_APPLICABLE,
    PASSED,
    Setting,
    SquareSetting,
    check_driver,
    check_waveforms,
)
from pbc.instruments.simulated import SimulatedNetworkBench
from pbc.products.discovery_lab import family as fm
from pbc.products.discovery_lab import registration as rg

RS = 100.0
E = nw.Element
CIRCUITS = [
    (
        nw.rc_lowpass(1e3, 10e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "out", 1e3), E("C", "out", "0", 10e-9)],
        {nw.OUT: "out"},
    ),
    (
        nw.series_rlc(20, 1e-3, 10e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "m", 20), E("L", "m", "out", 1e-3),
         E("C", "out", "0", 10e-9)],
        {nw.OUT: "out", nw.TERMINAL: "in"},
    ),
    (
        nw.parallel_tank(1e-3, 10e-9, RS),
        [E("R", "src", "in", RS), E("L", "in", "0", 1e-3), E("C", "in", "0", 10e-9)],
        {nw.TERMINAL: "in"},
    ),
    (
        nw.coupled_resonators(20, 1e-3, 10e-9, 2.2e-9, 0.9e-3, 10e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "m", 20), E("L", "m", "A", 1e-3),
         E("C", "A", "0", 10e-9), E("C", "A", "B", 2.2e-9), E("L", "B", "0", 0.9e-3),
         E("C", "B", "0", 10e-9)],
        {nw.OUT: "A"},
    ),
    (
        nw.rc_series_parallel(1e3, 4.7e3, 10e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "i", 1e3), E("R", "i", "0", 4.7e3),
         E("C", "i", "0", 10e-9)],
        {nw.TERMINAL: "in", nw.INTERNAL: "i"},
    ),
    (
        nw.rc_parallel_series(5.7e3, 3e3, 2e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "0", 5.7e3), E("R", "in", "i", 3e3),
         E("C", "i", "0", 2e-9)],
        {nw.TERMINAL: "in", nw.INTERNAL: "i"},
    ),
    (
        nw.rc_ladder(1e3, 10e-9, 1e3, 10e-9, RS),
        [E("R", "src", "in", RS), E("R", "in", "n1", 1e3), E("C", "n1", "0", 10e-9),
         E("R", "n1", "out", 1e3), E("C", "out", "0", 10e-9)],
        {nw.OUT: "out"},
    ),
]  # fmt: skip


@pytest.mark.parametrize(
    "network,elements,nodes", CIRCUITS, ids=lambda x: getattr(x, "name", "")
)
def test_every_closed_form_matches_the_nodal_analysis_of_its_circuit(
    network, elements, nodes
):
    for f in np.geomspace(1e3, 2e5, 9):
        s = 2j * math.pi * f
        v = nw.solve(elements, s)
        for node, name in nodes.items():
            assert network.response(node)(s) == pytest.approx(v[name], rel=1e-10)
        assert network.current(s) == pytest.approx(v["I(src)"], rel=1e-10)


def test_the_square_response_is_the_periodic_steady_state():
    """Against a direct integration of the state equations over 400
    periods from rest, sampled over the next period."""
    h = nw.series_rlc(20, 1e-3, 10e-9, RS).response(nw.OUT)
    f, amplitude = 5e3, 1.0
    period = 1.0 / f
    a, b, c, d = tf2ss(h.num, h.den)
    x = np.zeros(a.shape[0])
    for _ in range(400):
        for level in (amplitude, 0.0):
            x = solve_ivp(
                lambda t, z, u=level: a @ z + b[:, 0] * u,
                (0.0, period / 2),
                x,
                rtol=1e-11,
                atol=1e-14,
                method="DOP853",
            ).y[:, -1]
    times = np.array([0.1, 0.3, 0.6, 0.9]) * period
    expected = []
    for t in times:
        z = solve_ivp(lambda q, z: a @ z + b[:, 0] * amplitude, (0, min(t, period / 2)),
                      x,
                      rtol=1e-11, atol=1e-14, method="DOP853").y[:, -1]  # fmt: skip
        u = amplitude
        if t > period / 2:
            z = solve_ivp(lambda q, z: a @ z, (0, t - period / 2), z, rtol=1e-11,
                          atol=1e-14, method="DOP853").y[:, -1]  # fmt: skip
            u = 0.0
        expected.append(float((c @ z)[0] + d[0, 0] * u))
    found = nw.square_response(h, amplitude, f, times)
    assert found == pytest.approx(expected, abs=1e-8)


def test_the_family_responses_equal_the_element_networks():
    """Each identifiable parametrisation, at the map of a truth, gives the
    response of the element network (F2, F4 at the transfer port; F2dp,
    F3, F5a, F5b at the driving point and the internal node)."""
    for name, kind, values, port, nodes in (
        ("F2", "series-rlc", rg.TRUTH_F2, rg.TRANSFER, (nw.OUT,)),
        ("F4", "coupled-resonators", rg.truth_f4(0.01), rg.TRANSFER, (nw.OUT,)),
        ("F2dp", "series-rlc", rg.TRUTH_F2, rg.DRIVING_POINT, (nw.TERMINAL,)),
        ("F3", "parallel-tank", rg.TRUTH_F3, rg.DRIVING_POINT, (nw.TERMINAL,)),
        (
            "F5a",
            "rc-series-parallel",
            rg.TRUTH_F5A,
            rg.DRIVING_POINT,
            (nw.TERMINAL, nw.INTERNAL),
        ),
        ("F1", "rc-lowpass", rg.TRUTH_F1, rg.TRANSFER, (nw.OUT,)),
    ):
        m = fm.member(name)
        u = m.fitted(fm.identifiable_of_truth(name, kind, dict(values.values)))
        network = fm.truth_network(kind, dict(values.values))
        for k, node in enumerate(nodes):
            settings = [rg.Setting(k, f, 1.0) for f in rg.G_FREQUENCIES]
            o = m.predict(u, settings, nodes, port)
            h = network.response(node).at(rg.G_FREQUENCIES)
            assert o[:, 0] == pytest.approx(np.log(np.abs(h)), abs=1e-9), name
            assert o[:, 1] == pytest.approx(np.angle(h), abs=1e-9), name


def test_f4_identifies_four_combinations_and_contains_f2_at_k_zero():
    """F4's response depends on the elements only through f1, Q1, f2, k
    (two element sets with the same four give the same response), and at
    k = 0 it is F2's."""
    one = {"R1": 20.0, "L1": 1e-3, "C1": 10e-9, "Cc": 2.2e-9, "L2": 0.9e-3, "C2": 10e-9}
    ident = fm.identifiable_of_truth("F4", "coupled-resonators", one)
    # Scale the second tank's impedance by 2 at fixed f2 and k (L2 doubled,
    # y = C2 + Cc halved, Cc over the root of 2), keeping x = C1 + Cc.
    x, y = one["C1"] + one["Cc"], one["C2"] + one["Cc"]
    cc = one["Cc"] / math.sqrt(2.0)
    two = dict(one, L2=one["L2"] * 2.0, Cc=cc, C2=y / 2.0 - cc, C1=x - cc)
    f = np.array(rg.G_FREQUENCIES)
    other = fm.identifiable_of_truth("F4", "coupled-resonators", two)
    assert other == pytest.approx(ident, rel=1e-12)
    h1 = fm.truth_network("coupled-resonators", one).response(nw.OUT).at(f)
    h2 = fm.truth_network("coupled-resonators", two).response(nw.OUT).at(f)
    assert h2 == pytest.approx(h1, rel=1e-9)
    f4, f2 = fm.member("F4"), fm.member("F2")
    settings = [rg.Setting(0, q, 1.0) for q in f]
    at_zero = f4.predict(
        np.log([ident[0], 30e3, ident[2], 1e-12]),
        settings, (nw.OUT,), rg.TRANSFER,
    )  # fmt: skip
    plain = f2.predict(np.log([ident[0], ident[2]]), settings, (nw.OUT,), rg.TRANSFER)
    assert at_zero == pytest.approx(plain, abs=1e-9)


def test_the_f5_networks_are_equivalent_at_the_driving_point_only():
    """Z_a and Z_b are the same function under the map; the internal nodes
    differ (C1's second node)."""
    a = (1e3, 4.7e3, 10e-9)
    b = fm.f5a_to_f5b(*a)
    assert fm.f5b_to_f5a(*b) == pytest.approx(a, rel=1e-12)
    na = nw.rc_series_parallel(*a, RS)
    nb = nw.rc_parallel_series(*b, RS)
    f = np.geomspace(1e3, 2e5, 41)
    assert nb.response(nw.TERMINAL).at(f) == pytest.approx(
        na.response(nw.TERMINAL).at(f), rel=1e-12
    )
    assert (
        np.max(np.abs(nb.response(nw.INTERNAL).at(f) - na.response(nw.INTERNAL).at(f)))
        > 0.05
    )
    # The box of F5b is the bounding box of F5a's image (registration 2).
    corners = [
        fm.f5a_to_f5b(r1, r2, c)
        for r1 in (470.0, 10e3) for r2 in (470.0, 10e3) for c in (1e-9, 100e-9)
    ]  # fmt: skip
    for k, p in enumerate(fm.member("F5b").parameters):
        assert min(x[k] for x in corners) == pytest.approx(p.low, rel=1e-3)
        assert max(x[k] for x in corners) == pytest.approx(p.high, rel=1e-3)


def test_the_led_observables_agree_with_the_led_pair_model():
    pair = LEDPair(100.0, 1e-17, 2.0)
    for amplitude in (0.2, 1.4, 1.6, 2.0):
        h = harmonics(pair, amplitude, (1, 3))
        g1, h3 = fm.led_observables(np.array([amplitude]), 2.0, math.log(1e-17))[0]
        assert g1 == pytest.approx(h[1] / amplitude, abs=1e-12)
        assert h3 == pytest.approx(h[3] / h[1], abs=1e-12)


def _bench(node=nw.OUT):
    return SimulatedNetworkBench(nw.series_rlc(20, 1e-3, 10e-9, RS), node, seed=3)


def test_the_network_bench_passes_the_conformance_suite():
    findings = check_driver(_bench, Setting(1.0, 4_000.0, 256_000.0, 513))
    assert {f.check: f.status for f in findings} == {f.check: PASSED for f in findings}
    square = check_waveforms(_bench, SquareSetting(1.0, 4_000.0, 256_000.0, 513))
    # "undeclared-waveform" does not apply: the bench declares the square.
    assert {f.check: f.status for f in square} == {
        "square-on-source": PASSED,
        "waveform-before-adapter": PASSED,
        "undeclared-waveform": NOT_APPLICABLE,
    }


def test_the_network_bench_reports_its_largest_current():
    bench = _bench()
    bench.set_output(1.0, 50e3)
    bench.capture(64 * 50e3, 513)
    # At resonance the series circuit passes about 1 V / (R_s + R_L).
    assert float(bench.identity()["largest_current_a"]) == pytest.approx(
        1.0 / 120.0, rel=0.02
    )
    assert bench.largest_current_a <= 1.0 / RS
