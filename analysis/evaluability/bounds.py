"""The power-derived bound b per setting type (Issue 648, step 3a).

A discrepancy of delta measurement SEs along the widest direction of the
prediction (relative to the SEs), whose linearised prediction SD there is
rho SEs, gives d^2 a noncentral chi^2 with d_w degrees of freedom and
noncentrality delta^2 / (1 + rho^2). The setting has power at least P
against delta iff the noncentrality is at least lambda(P), the value at
which the noncentral chi^2 exceeds the registered limit with probability P;
so b = sqrt(delta^2 / lambda(P) - 1), and b does not exist when
delta^2 < lambda(P) (P is not reached even with no prediction uncertainty).
The limit is the chi^2 quantile with d_w degrees of freedom at
(1 - alpha)^(1/m), alpha = 0.0027 (registration 8.2).

    python analysis/evaluability/bounds.py > OUT.txt

Prints the sensitivity tables; reads no data. The (d_w, m) of part 1 come
from the registration in code; those of part 2a from the registration text
(registration 12): R1 four sine settings, R2 one ring-down setting, R3 five
amplitudes; part 2b is illustrative (registration 13; its m and the d_w of
the hot start are not examined).
"""

import functools
import math

from scipy.optimize import brentq
from scipy.stats import chi2, ncx2

ALPHA = 0.0027


def limit(d_w: int, m: int) -> float:
    return float(chi2.ppf((1.0 - ALPHA) ** (1.0 / m), d_w))


@functools.lru_cache(maxsize=None)
def noncentrality(d_w: int, m: int, power: float) -> float:
    """lambda(P): the noncentrality at which P(ncx2 > limit) = power."""
    lim = limit(d_w, m)
    hi = 1.0
    while ncx2.sf(lim, d_w, hi) < power:
        hi *= 2.0
    return float(brentq(lambda x: ncx2.sf(lim, d_w, x) - power, 0.0, hi, xtol=1e-12, rtol=1e-14))


def bound(d_w: int, m: int, delta: float, power: float) -> float:
    """b, or nan when the power is not reachable at rho = 0."""
    lam = noncentrality(int(d_w), int(m), float(power))
    if delta * delta <= lam:
        return math.nan
    return math.sqrt(delta * delta / lam - 1.0)


def power_at(d_w: int, m: int, delta: float, rho: float) -> float:
    return float(ncx2.sf(limit(d_w, m), d_w, delta * delta / (1.0 + rho * rho)))


TYPES = [
    # (label, d_w, m)
    ("part 1, LED (C2e, C7a, C7b), d_w 2", 2, 4),
    ("part 1, one-node sine, d_w 2", 2, 8),
    ("part 1, one-node square (orders 1, 3, 5), d_w 6", 6, 8),
    ("part 1, two-node sine (C1), d_w 2", 2, 14),
    ("part 1, two-node square (C1), d_w 6", 6, 14),
    ("part 2a, R1 sine at the capacitor, d_w 2", 2, 4),
    ("part 2a, R2 ring-down (f0, Q), d_w 2", 2, 1),
    ("part 2a, R3 LED amplitudes, d_w 2", 2, 5),
    ("part 2b, the 60-observable step, illustrative, m 4", 60, 4),
    ("part 2b, the 60-observable step, illustrative, m 5", 60, 5),
]
DELTAS = (6.0, 10.0, 15.0, 20.0)
POWERS = (0.5, 0.8, 0.9, 0.95)


def fmt(x: float) -> str:
    return "none" if math.isnan(x) else f"{x:.2f}"


def main() -> int:
    print("# The bound b per setting type (delta* in measurement SEs, power P)")
    print("# 'none': P is not reached against delta* even with no prediction uncertainty")
    for label, d_w, m in TYPES:
        print(f"\n## {label}; m = {m}; limit {limit(d_w, m):.3f}")
        print("smallest delta reaching P at rho = 0: " + ", ".join(
            f"P {p:.2f}: {math.sqrt(noncentrality(d_w, m, p)):.2f}" for p in POWERS))
        print("| delta* | " + " | ".join(f"P {p:.2f}" for p in POWERS) + " |")
        for d in DELTAS:
            print(f"| {d:g} | " + " | ".join(fmt(bound(d_w, m, d, p)) for p in POWERS) + " |")
    print("\n# The power table of the assessment, B(a): d_w 2, m 8 (limit 15.99)")
    print("| rho | delta 3 | delta 6 | delta 10 | delta 20 |")
    for rho in (0, 1, 2, 3, 5, 10):
        print(f"| {rho} | " + " | ".join(f"{power_at(2, 8, d, rho):.3f}" for d in (3, 6, 10, 20)) + " |")
    print("\n# Power at rho = b(10, 0.8) against other discrepancies (d_w 2, m 8)")
    b = bound(2, 8, 10.0, 0.8)
    print(f"b = {b:.3f}: " + ", ".join(f"delta {d:g}: {power_at(2, 8, d, b):.3f}" for d in (6, 10, 15, 20)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
