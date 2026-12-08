"""My candidate: a member of the family's form, in the parameters its port
identifies (``SPECIFICATION.md``, "The candidate").

The worked example is the series RLC circuit read at its transfer port
(across the capacitor). There the transfer function is

    H(s) = 1 / (1 + s / (w0 Q) + s^2 / w0^2),   w0 = 2 pi f0,

so the port identifies f0 and Q, and not the resistance, the inductance,
and the capacitance: two circuits with the same f0 and Q give the same
readings. The candidate is fitted in (f0, Q) and names the three element
values as not identified.
"""

import math

import numpy as np

from pbc.electromagnetism.networks import OUT
from pbc.products.discovery_lab.family import Member, Parameter
from pbc.products.discovery_lab.registration import TRANSFER

# YOUR WORK: the port your candidate is read at, and the node of that port
# (``registration.TRANSFER`` with ``networks.OUT``; ``DRIVING_POINT`` with
# ``networks.TERMINAL``).
PORT = TRANSFER
NODE = OUT


def response(x: np.ndarray, node: str) -> tuple[list, list]:
    """YOUR WORK: the coefficients of H at ``node`` for a batch of natural
    parameter values ``x`` (one row per batch member, one column per
    parameter), numerator and denominator, lowest power of s first."""
    if node != NODE:
        raise ValueError(f"the candidate has no node {node!r}")
    ones = np.ones(len(x))
    w0 = 2.0 * math.pi * x[:, 0]
    q = x[:, 1]
    return [ones], [ones, 1.0 / (w0 * q), 1.0 / w0**2]


def candidate() -> Member:
    """YOUR WORK: the candidate, its parameters with their boxes (each
    fitted as its logarithm unless you say otherwise), and the element
    values its port does not identify."""
    return Member(
        "my-series-rlc",
        "series RLC: R_L and L in to out, C out to ground (the starter's example)",
        (PORT,),
        (Parameter("f0", "Hz", 1e3, 200e3), Parameter("Q", "", 0.5, 10.0)),
        response,
        not_identified=("R_L", "L", "C"),
    )
