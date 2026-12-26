"""The colours of the site, defined once.

``site/assets/site.css`` declares these values as custom properties of the
page, and lesson code takes the figure colours from ``FIGURE_COLOURS``, so a
figure and the page around it use one palette. A test compares the stylesheet
with this module and checks the contrast of every pair that sets text or a
control against its background (WCAG 2.1: 4.5:1 for text, 3:1 for large text
and controls). ``docs/authoring.md`` ("Visual design") describes the system.
"""

from dataclasses import dataclass

TEXT_CONTRAST = 4.5
CONTROL_CONTRAST = 3.0

# The sequence of line and marker colours of a Matplotlib figure, in the order
# a figure uses them. Each is at least 3:1 against white, and the first three
# are the colours the lessons already use. Colour never tells two series apart
# alone: a figure also varies the line style or the marker (docs/authoring.md).
FIGURE_COLOURS = (
    "#00429d",  # blue
    "#93003a",  # crimson
    "#555555",  # grey
    "#8a5a00",  # ochre
    "#006b5c",  # teal
    "#6a3d9a",  # violet
)

CLAIM_TYPES = (
    "observational",
    "experimentally-supported",
    "numerically-verified",
    "formal-theorem",
)

FIGURE_STATUSES = (
    "measured",
    "calibrated",
    "processed",
    "simulated",
    "computed",
    "conceptual",
)


@dataclass(frozen=True)
class Label:
    """The text and background colour of one label."""

    foreground: str
    background: str


CLAIM_LABELS = {
    "observational": Label("#0b4f6c", "#e3f1f7"),
    "experimentally-supported": Label("#5b2a86", "#efe6f6"),
    "numerically-verified": Label("#00429d", "#e6edf8"),
    "formal-theorem": Label("#1d5c2e", "#e5f2e8"),
}

STATUS_LABELS = {
    "measured": Label("#7a2e00", "#fdebdc"),
    "calibrated": Label("#6a4a00", "#fbf1d3"),
    "processed": Label("#3b4252", "#eaecf0"),
    "simulated": Label("#00429d", "#e6edf8"),
    "computed": Label("#00574b", "#d9f2ec"),
    "conceptual": Label("#5a2a5a", "#f3e8f3"),
}

# The base palette of the page: the scientific atelier (docs/atelier.md,
# "Tokens"). Paper and ink, cobalt for links and the construction rules,
# vermilion for the current position only, and the white plate figures sit on.
PAGE = {
    "text": "#1c1b19",
    "background": "#faf8f3",
    # Also the grey of axes and annotations that lesson cells draw (and show
    # as code), so it keeps its value: no figure changes with the palette.
    "muted": "#57606a",
    "link": "#0047ab",
    "accent": "#c2381d",
    "rule": "#857f73",
    "surface": "#f1ede4",
    "plate": "#ffffff",
    "focus": "#0047ab",
    "warning": "#7a4100",
    "warning-surface": "#fbf0dc",
    # The header is on paper with ink entries; the start link is the one
    # filled control, paper on cobalt.
    "header": "#faf8f3",
    "header-text": "#1c1b19",
    "start": "#0047ab",
    "start-text": "#faf8f3",
    # The dark navy ground a capstone may frame its visual in (ADR 018
    # decision 5): paper text on it, a pale secondary text, and the pale
    # cobalt of lines and the focus ring there.
    "night": "#0f2240",
    "night-text": "#faf8f3",
    "night-muted": "#b4c2d9",
    "night-line": "#7ea6e0",
    # The ink of Part B, the four method paths, in the course atlas (ADR 021
    # decision 3): the same drawing style as Part A's cobalt, a copper ink,
    # and the pale surface of its open card.
    "copper": "#8a4b1f",
    "copper-surface": "#f4ebe0",
    # The tint of a marked line of an annotated excerpt (F175): every token
    # colour of the highlight style keeps 4.5:1 on it.
    "marked-line": "#f2f6fa",
}

# The token colours of Quarto's a11y highlight style (site/_quarto.yml,
# highlight-style), which colours every Python listing at build time, the
# default text included; the marked line of an excerpt is checked with each.
HIGHLIGHT_COLOURS = (
    "#545454",
    "#d91e18",
    "#a55a00",
    "#008000",
    "#696969",
    "#06287e",
    "#00769e",
    "#7928a1",
)


def custom_properties() -> dict[str, str]:
    """Every colour as the custom property that site.css declares for it."""
    properties = {f"--pbc-{name}": value for name, value in PAGE.items()}
    for kind, labels in (("claim", CLAIM_LABELS), ("status", STATUS_LABELS)):
        for name, label in labels.items():
            properties[f"--pbc-{kind}-{name}-fg"] = label.foreground
            properties[f"--pbc-{kind}-{name}-bg"] = label.background
    for number, colour in enumerate(FIGURE_COLOURS, start=1):
        properties[f"--pbc-figure-{number}"] = colour
    return properties


def _channel(value: int) -> float:
    scaled = value / 255
    if scaled <= 0.03928:
        return scaled / 12.92
    return ((scaled + 0.055) / 1.055) ** 2.4


def luminance(colour: str) -> float:
    """Relative luminance of ``#rrggbb`` (WCAG 2.1)."""
    red, green, blue = (int(colour[i : i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _channel(red) + 0.7152 * _channel(green) + 0.0722 * _channel(blue)


def contrast_ratio(first: str, second: str) -> float:
    lighter, darker = sorted((luminance(first), luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def colour_pairs() -> list[tuple[str, str, str, float]]:
    """Every pair that sets something on a background: its name, the colour,
    the background, and the least contrast ratio it needs."""
    page = PAGE["background"]
    pairs = [
        ("text", PAGE["text"], page, TEXT_CONTRAST),
        ("muted text", PAGE["muted"], page, TEXT_CONTRAST),
        ("link", PAGE["link"], page, TEXT_CONTRAST),
        ("link on surface", PAGE["link"], PAGE["surface"], TEXT_CONTRAST),
        ("text on surface", PAGE["text"], PAGE["surface"], TEXT_CONTRAST),
        ("warning text", PAGE["warning"], PAGE["warning-surface"], TEXT_CONTRAST),
        ("text on warning", PAGE["text"], PAGE["warning-surface"], TEXT_CONTRAST),
        ("rule", PAGE["rule"], page, CONTROL_CONTRAST),
        ("focus ring", PAGE["focus"], page, CONTROL_CONTRAST),
        ("focus ring on surface", PAGE["focus"], PAGE["surface"], CONTROL_CONTRAST),
        ("accent", PAGE["accent"], page, TEXT_CONTRAST),
        ("accent on surface", PAGE["accent"], PAGE["surface"], TEXT_CONTRAST),
        ("text on plate", PAGE["text"], PAGE["plate"], TEXT_CONTRAST),
        ("link on plate", PAGE["link"], PAGE["plate"], TEXT_CONTRAST),
        ("rule on surface", PAGE["rule"], PAGE["surface"], CONTROL_CONTRAST),
        ("rule on plate", PAGE["rule"], PAGE["plate"], CONTROL_CONTRAST),
        ("start link", PAGE["start-text"], PAGE["start"], TEXT_CONTRAST),
        ("start link on paper", PAGE["start"], page, CONTROL_CONTRAST),
        ("header text", PAGE["header-text"], PAGE["header"], TEXT_CONTRAST),
        ("header link", PAGE["link"], PAGE["header"], TEXT_CONTRAST),
        ("header accent", PAGE["accent"], PAGE["header"], CONTROL_CONTRAST),
        ("header focus ring", PAGE["focus"], PAGE["header"], CONTROL_CONTRAST),
        ("text on night", PAGE["night-text"], PAGE["night"], TEXT_CONTRAST),
        ("muted text on night", PAGE["night-muted"], PAGE["night"], TEXT_CONTRAST),
        ("line on night", PAGE["night-line"], PAGE["night"], CONTROL_CONTRAST),
        # The capstone template (F127): the navy frame of a figure's plate
        # against the paper around it and the plate inside it.
        ("night frame on paper", PAGE["night"], page, CONTROL_CONTRAST),
        ("night frame on plate", PAGE["night"], PAGE["plate"], CONTROL_CONTRAST),
        ("copper", PAGE["copper"], page, TEXT_CONTRAST),
        (
            "copper on its surface",
            PAGE["copper"],
            PAGE["copper-surface"],
            TEXT_CONTRAST,
        ),
        ("text on copper surface", PAGE["text"], PAGE["copper-surface"], TEXT_CONTRAST),
        (
            "muted text on copper surface",
            PAGE["muted"],
            PAGE["copper-surface"],
            TEXT_CONTRAST,
        ),
        (
            "focus ring on copper surface",
            PAGE["focus"],
            PAGE["copper-surface"],
            CONTROL_CONTRAST,
        ),
    ]
    pairs.append(
        (
            "line number on marked line",
            PAGE["muted"],
            PAGE["marked-line"],
            TEXT_CONTRAST,
        )
    )
    for colour in HIGHLIGHT_COLOURS:
        pairs.append(
            (
                f"code {colour} on marked line",
                colour,
                PAGE["marked-line"],
                TEXT_CONTRAST,
            )
        )
    for kind, labels in (("claim", CLAIM_LABELS), ("status", STATUS_LABELS)):
        for name, label in labels.items():
            pairs.append(
                (f"{kind} {name}", label.foreground, label.background, TEXT_CONTRAST)
            )
    for number, colour in enumerate(FIGURE_COLOURS, start=1):
        pairs.append((f"figure colour {number}", colour, page, CONTROL_CONTRAST))
        pairs.append(
            (
                f"figure colour {number} on plate",
                colour,
                PAGE["plate"],
                CONTROL_CONTRAST,
            )
        )
    return pairs
