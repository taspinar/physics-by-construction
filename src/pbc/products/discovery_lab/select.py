"""Selection (registration 7): every simulated session starts with the
same opening of 4 settings, then N - 4 settings by its strategy.

- S1, fixed: the scenario's registered sequence, fixed before any reading.
- S2, random: N - 4 settings drawn before any reading, log-uniformly over
  the development band (the amplitude port: uniformly over G_dev; the node
  uniformly where there are two), from ``numpy.random.default_rng(500000 +
  the noise seed)``: first the N - 4 frequencies (or the indices into
  G_dev), then the N - 4 nodes.
- S3, adaptive: the setting ``rule`` names (registration 6.4), or S1's next
  setting not yet measured where the rule says so.
- The agent's placeholder: a scripted policy equal to S1, through the same
  tool, labelled as a scripted placeholder (``agent``).
"""

import math
from collections.abc import Sequence

import numpy as np

from pbc.products.discovery_lab.registration import (
    RANDOM_SEED_OFFSET,
    Scenario,
    Setting,
)
from pbc.products.discovery_lab.rule import Decision

S1, S2, S3, PLACEHOLDER = "S1", "S2", "S3", "scripted placeholder"


def fixed(scenario: Scenario) -> tuple[Setting, ...]:
    return scenario.opening + scenario.s1


def random_plan(scenario: Scenario, seed: int) -> tuple[Setting, ...]:
    """S2's settings, drawn before any reading."""
    rng = np.random.default_rng(RANDOM_SEED_OFFSET + seed)
    count = scenario.budget - len(scenario.opening)
    if scenario.varies == "amplitude":
        grid = scenario.development
        drawn = [grid[int(i)] for i in rng.integers(0, len(grid), size=count)]
        return scenario.opening + tuple(drawn)
    low, high = scenario.band
    frequencies = np.exp(rng.uniform(math.log(low), math.log(high), size=count))
    if len(scenario.nodes) > 1:
        nodes = rng.integers(0, len(scenario.nodes), size=count)
    else:
        nodes = np.zeros(count, dtype=int)
    amplitude = scenario.development[0].amplitude_v
    return scenario.opening + tuple(
        Setting(int(n), float(f), amplitude)
        for f, n in zip(frequencies, nodes, strict=True)
    )


def s1_unmeasured(scenario: Scenario, measured: Sequence[Setting]) -> Setting:
    """S1's next setting not yet measured: the first of S1's sequence after
    the opening whose setting has no reading; when every one has, the S1
    setting with the fewest readings (the first on a tie)."""
    keys = [m.key() for m in measured]
    for s in scenario.s1:
        if s.key() not in keys:
            return s
    return min(scenario.s1, key=lambda s: keys.count(s.key()))


class Strategy:
    """The next setting of a session under one strategy."""

    def __init__(self, name: str, scenario: Scenario, seed: int):
        self.name = name
        self.scenario = scenario
        if name in (S1, PLACEHOLDER):
            self.plan = fixed(scenario)
        elif name == S2:
            self.plan = random_plan(scenario, seed)
        elif name == S3:
            self.plan = scenario.opening
        else:
            raise ValueError(f"unknown strategy {name!r}")

    @property
    def adaptive(self) -> bool:
        return self.name == S3

    def next(self, measured: Sequence[Setting], decision: Decision | None) -> Setting:
        k = len(measured)
        if k < len(self.scenario.opening) or not self.adaptive:
            return self.plan[k]
        assert decision is not None
        if decision.next_rule == "design" and decision.next_setting is not None:
            return decision.next_setting
        return s1_unmeasured(self.scenario, measured)
