"""Independent check of b = sqrt(delta^2/lambda(P) - 1) (plan section 3)."""
import math
from scipy.stats import chi2, ncx2
from scipy.optimize import bisect

A = 0.0027


def lim(d, m):
    return chi2.isf(1 - (1 - A) ** (1 / m), d)


def lam(d, m, P):
    L = lim(d, m)
    return bisect(lambda x: ncx2.sf(L, d, x) - P, 1e-9, 2000.0, xtol=1e-13)


def b(d, m, delta, P):
    l = lam(d, m, P)
    return "none" if delta ** 2 <= l else f"{math.sqrt(delta**2 / l - 1):.3f}"


cells = [("LED d2 m4", 2, 4, 10, .8), ("LED d2 m4", 2, 4, 6, .5), ("R2 d2 m1", 2, 1, 10, .8), ("R2 d2 m1", 2, 1, 20, .5),
         ("2-node square d6 m14", 6, 14, 6, .9), ("1-node square d6 m8", 6, 8, 6, .95), ("2-node sine d2 m14", 2, 14, 20, .95),
         ("1-node sine d2 m8", 2, 8, 15, .8), ("2b d60 m4", 60, 4, 10, .8), ("2b d60 m5", 60, 5, 10, .8), ("2b d60 m4", 60, 4, 6, .5),
         ("R3 d2 m5", 2, 5, 10, .8), ("1-node square d6 m8", 6, 8, 10, .8)]
for name, d, m, de, P in cells:
    print(f"{name}: limit {lim(d, m):.3f}, delta {de}, P {P}: b = {b(d, m, de, P)}")
bb = math.sqrt(100 / lam(2, 8, .8) - 1)
print("power at rho=b(10,.8) d2 m8:", {de: round(ncx2.sf(lim(2, 8), 2, de**2 / (1 + bb**2)), 4) for de in (6, 10, 15, 20)})
for d, ms in ((2, (1, 4, 5, 8, 14)), (6, (8, 14)), (60, (4, 5))):
    v = [math.sqrt(lam(d, m, P)) for m in ms for P in (.5, .8, .9, .95)]
    print(f"smallest delta at rho=0, d_w {d}, m {ms}: {min(v):.2f} .. {max(v):.2f}")
