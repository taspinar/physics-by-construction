"""The origin of a replay fixture's messages, read from its own record.

Issue #707, the owner's decision of 2026-12-09: messages written by Claude in
a Claude Code session are authored examples, never a recorded model run;
only messages produced by a model through a provider API, which
``save_recording`` writes with the model identifier alone, are a recorded run.
The kind of evidence a page names comes from this record, never from a
default. (Kept apart from ``pbc.agents.replay``, whose file is part of the
frozen identity of the testbench's candidate.)
"""

import re
from dataclasses import dataclass

from pbc.agents.replay import Recording

# The origin of a fixture's messages, read from the fixture's own record
# (Issue #707, the owner's decision of 2026-12-09): never a default.
SESSION = "session"  # written by Claude in a Claude Code session: an authored example
PROVIDER = "provider"  # produced by a model through a provider API: a recorded run
PLACEHOLDER = "placeholder"  # written by hand, standing in for a run
_MODEL = r"(?P<model>[A-Za-z0-9][\w.:/-]*)"
# The two ways the fixtures written in a Claude Code session name it.
_SESSION_FORMS = (
    re.compile(rf"{_MODEL} in a Claude Code session"),
    re.compile(
        rf"{_MODEL} \(run by Claude Code in a session, not through a provider API\)"
    ),
)
# What ``save_recording`` writes for a live run: the provider's model identifier.
_PROVIDER_FORM = re.compile(_MODEL)


@dataclass(frozen=True)
class Origin:
    """Where the messages of a fixture come from, as it records itself."""

    kind: str  # SESSION, PROVIDER, or PLACEHOLDER
    model: str  # the model identifier, without the words on the origin

    @property
    def authored(self) -> bool:
        """True when the messages were not produced through a provider API:
        an authored example (``docs/authoring.md``)."""
        return self.kind != PROVIDER


def origin(recording: Recording) -> Origin:
    """The origin of ``recording``'s messages, from its ``model`` field and its
    placeholder flag. A model field in neither the session's nor the
    provider's form is an error, so that no page names an origin the fixture
    does not record."""
    if recording.placeholder:
        return Origin(PLACEHOLDER, recording.model)
    for form in _SESSION_FORMS:
        found = form.fullmatch(recording.model)
        if found:
            return Origin(SESSION, found["model"])
    if _PROVIDER_FORM.fullmatch(recording.model):
        return Origin(PROVIDER, recording.model)
    raise ValueError(
        f"the model field {recording.model!r} records no origin: a provider"
        " run records the model identifier alone, a Claude Code session"
        " '<model> in a Claude Code session'"
    )
