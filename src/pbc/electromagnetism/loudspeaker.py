"""The electrical impedance of a moving-coil loudspeaker near its
mechanical resonance: the standard lumped model (Issue #691).

The voice coil is a resistance R_e in series with an inductance L_e. The
moving system (the mass of the cone and coil, the compliance of the
suspension, and the mechanical losses) is seen at the coil's terminals,
through the force factor B l, as a parallel resonant branch: a resistance
R_es, an inductance (the compliance), and a capacitance (the mass). With
the branch's resonance f_s and quality factor Q_ms,

    Z(f) = R_e + j 2 pi f L_e + R_es / (1 + j Q_ms (f / f_s - f_s / f)).

Far below and far above f_s the branch vanishes and Z is the coil alone;
at f_s it is purely resistive, R_e + R_es, the impedance peak. The model
is linear (small excursions) and has one mechanical mode; the cone's
break-up and the coil's eddy-current losses at high frequency are outside
it, and a measurement's validity check is where they show.

Behind a series resistor R_s the voltage across the speaker over the
source's is H = Z / (R_s + Z); ``impedance_from_ratio`` inverts it.
"""

from dataclasses import asdict, dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray

PARAMETERS = ("re_ohm", "le_h", "res_ohm", "fs_hz", "qms")


@dataclass(frozen=True)
class LumpedSpeaker:
    """The five parameters of the lumped model: ``re_ohm`` (ohm),
    ``le_h`` (H), ``res_ohm`` (ohm), ``fs_hz`` (Hz), ``qms``
    (dimensionless), all positive."""

    re_ohm: float
    le_h: float
    res_ohm: float
    fs_hz: float
    qms: float

    def __post_init__(self):
        if not all(v > 0 and np.isfinite(v) for v in asdict(self).values()):
            raise ValueError("every parameter of the speaker must be positive")

    def impedance(self, frequency_hz: ArrayLike) -> NDArray[np.complex128]:
        """Z (ohm, complex) at ``frequency_hz`` (Hz)."""
        f = np.asarray(frequency_hz, dtype=float)
        motional = self.res_ohm / (
            1.0 + 1j * self.qms * (f / self.fs_hz - self.fs_hz / f)
        )
        return self.re_ohm + 2j * np.pi * f * self.le_h + motional

    def to_dict(self) -> dict[str, float]:
        return asdict(self)


def ratio(z: ArrayLike, series_ohm: float) -> NDArray[np.complex128]:
    """H = Z / (R_s + Z): the speaker's voltage over the source's behind
    the series resistor ``series_ohm`` (ohm)."""
    z = np.asarray(z, dtype=complex)
    return z / (series_ohm + z)


def impedance_from_ratio(h: ArrayLike, series_ohm: float) -> NDArray[np.complex128]:
    """Z = R_s H / (1 - H), the inverse of ``ratio``."""
    h = np.asarray(h, dtype=complex)
    return series_ohm * h / (1.0 - h)
