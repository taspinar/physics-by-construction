"""My candidate: a client in the shape of a model client, run by the
testbench's harness on one task (``README.md``, "Your candidate").

The harness calls ``complete(system, conversation, tools)`` once per step
and runs the tool calls of the message it returns; the run ends with a
message without tool calls. The candidate sees only the task's prompt, the
tools' specifications, and the results of its own calls.

The worked example is a policy written by hand for the projectile task
(``discovery-projectile``, the testbench's T3): it spends its budget of
measurements on an even grid of speeds and angles, four calls a message,
then submits the least-squares fit of the public family to its own
readings. It is not a model, and its runs are recorded as such.
"""

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np

from pbc.agents.messages import ModelMessage, ToolCall, ToolResult, ToolSpec, Turn
from pbc.discovery.baselines import Dataset, least_squares
from pbc.discovery.environment import ENVIRONMENTS
from pbc.discovery.tools import MEASURE, SUBMIT
from pbc.products.testbench.tasks import UNITS

# YOUR WORK: the task your candidate is run on, one unit of
# ``pbc.products.testbench.tasks.UNITS``.
UNIT = "discovery-projectile"
# The harness's limit of tool calls per message.
PER_MESSAGE = 4


@dataclass
class MyClient:
    """YOUR WORK: the candidate's client. ``model`` names it in its
    recordings; ``secrets`` is what the recording must never contain (a
    client that holds a key lists it there)."""

    repeat: int
    model: str = "my-scripted-candidate"
    secrets: tuple = ()

    def complete(
        self, system: str, conversation: Sequence[Turn], tools: Sequence[ToolSpec]
    ) -> ModelMessage:
        unit = UNITS[UNIT]
        environment = ENVIRONMENTS[unit.development.environment]
        settings = grid(environment, unit.budget())
        step = sum(isinstance(t, ModelMessage) for t in conversation)
        start = step * PER_MESSAGE
        if start < len(settings):
            return ModelMessage(
                "",
                tuple(
                    ToolCall(id=f"m{start + n}", name=MEASURE, arguments=s)
                    for n, s in enumerate(settings[start : start + PER_MESSAGE])
                ),
            )
        if not any(
            c.name == SUBMIT
            for t in conversation
            if isinstance(t, ModelMessage)
            for c in t.tool_calls
        ):
            claim = fit(environment, conversation)
            return ModelMessage(
                "", (ToolCall(id="submit", name=SUBMIT, arguments=claim),)
            )
        return ModelMessage("Submitted the least-squares fit of my readings.", ())


def grid(environment, budget: int) -> list[dict[str, float]]:
    """An even grid of the controls, ``budget`` settings in all."""
    first, second = environment.controls
    rows = 4
    columns = budget // rows
    return [
        {
            first.name: round(float(a), 4),
            second.name: round(float(b), 4),
        }
        for a in np.linspace(first.low, first.high, rows)
        for b in np.linspace(second.low, second.high, columns)
    ]


def fit(environment, conversation: Sequence[Turn]) -> dict[str, float]:
    """The least-squares fit of the public family to the readings of the
    admitted measurements in ``conversation``."""
    results = {t.call_id: t for t in conversation if isinstance(t, ToolResult)}
    public = environment(budget=1)  # the public family; its world unused
    settings, values = [], []
    for turn in conversation:
        if isinstance(turn, ModelMessage):
            for call in turn.tool_calls:
                result = results.get(call.id)
                if call.name == MEASURE and result is not None and result.ok:
                    settings.append(dict(call.arguments))
                    values.append(result.content[public.observation.name])
    found = least_squares(
        public, Dataset(tuple(settings), np.array(values), public.observation.sigma)
    )
    return {c.name: round(float(found.claim[c.name]), 6) for c in public.claim}
