"""My selection strategy: which development setting to measure next
(``SPECIFICATION.md``, "The strategy").

The lab calls ``choose`` with the settings measured so far; it returns the
next one. The setting reaches the box only through the candidate's one
tool, which admits development settings only: a withheld setting (a sine
above the development band, a square wave) is refused before the
instrument moves, and the refusal stays in the trace.

The worked example opens with the registered opening settings, then
spreads its readings over the development band on a logarithmic grid, the
widest gaps first.
"""

from collections.abc import Sequence

import numpy as np

from pbc.products.discovery_lab.registration import Scenario, Setting

# YOUR WORK: the registered run your strategy and your candidate are tried
# on: a box whose truth your candidate's structure describes, read at your
# candidate's port. "C2a" holds a series RLC circuit at the transfer port.
RUN = "C2a"


def plan(scenario: Scenario) -> list[Setting]:
    """YOUR WORK: the order of the settings, before any reading."""
    fixed = scenario.development[0]
    low, high = scenario.band
    grid = np.geomspace(low, high, scenario.budget)
    # The widest gaps first: the ends, then the middle, then the quarters.
    order = sorted(range(len(grid)), key=_coarse_to_fine(len(grid)))
    spread = [Setting(fixed.node, float(grid[i]), fixed.amplitude_v) for i in order]
    return list(scenario.opening) + spread


def choose(scenario: Scenario, measured: Sequence[Setting]) -> Setting:
    """The next setting: the first of the plan not yet measured."""
    done = {s.key() for s in measured}
    for setting in plan(scenario):
        if setting.key() not in done:
            return setting
    raise LookupError("every setting of the plan is measured")


def _coarse_to_fine(n: int):
    """The rank of an index in a coarse-to-fine order of ``n`` points."""

    def rank(i: int) -> tuple[int, int]:
        level = 0
        step = n - 1
        while step > 0 and i % step:
            step //= 2
            level += 1
        return level, i

    return rank
