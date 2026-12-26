"""The colours of the site are defined once, agree with the stylesheet, and
have the contrast the accessibility criteria ask for."""

import re
from itertools import combinations

import pytest
from support import lesson_checks
from support.paths import SITE_SOURCE

from pbc.authoring import CLAIM_TYPES, FIGURE_COLOURS, FIGURE_STATUSES
from pbc.authoring.design import (
    CLAIM_LABELS,
    PAGE,
    STATUS_LABELS,
    colour_pairs,
    contrast_ratio,
    custom_properties,
)
from pbc.data import status as data_status

STYLESHEET = (SITE_SOURCE / "assets" / "site.css").read_text()
ROOT_BLOCK = re.search(r":root \{(.*?)\n\}", STYLESHEET, re.DOTALL)
assert ROOT_BLOCK, "site.css has no :root block of tokens"


def declared() -> dict[str, str]:
    return dict(re.findall(r"(--pbc-[\w-]+):\s*([^;]+);", ROOT_BLOCK.group(1)))


def test_contrast_ratio_matches_the_wcag_extremes_and_a_known_pair():
    assert contrast_ratio("#000000", "#ffffff") == pytest.approx(21.0)
    assert contrast_ratio("#ffffff", "#ffffff") == pytest.approx(1.0)
    # The grey #767676 is the lightest grey with 4.5:1 on white.
    assert contrast_ratio("#767676", "#ffffff") == pytest.approx(4.54, abs=0.01)


@pytest.mark.parametrize(
    ("name", "colour", "background", "minimum"),
    colour_pairs(),
    ids=[pair[0] for pair in colour_pairs()],
)
def test_every_pair_has_enough_contrast(name, colour, background, minimum):
    ratio = contrast_ratio(colour, background)
    assert ratio >= minimum, f"{name}: {colour} on {background} is {ratio:.2f}:1"


def test_a_label_exists_for_every_claim_type_and_figure_status():
    assert set(CLAIM_LABELS) == set(CLAIM_TYPES)
    assert set(STATUS_LABELS) == set(FIGURE_STATUSES)
    assert len(CLAIM_TYPES) == 4 and len(FIGURE_STATUSES) == 6


def test_every_place_that_holds_the_figure_statuses_holds_the_same():
    """The build filter, the source check, and the data module each hold the
    vocabulary; a status missing in one would fail or pass a page wrongly."""
    lesson_filter = (SITE_SOURCE / "_filters" / "lesson.lua").read_text()
    table = re.search(r"FIGURE_STATUSES = \{(.*?)\}", lesson_filter, re.DOTALL)
    assert table
    assert set(re.findall(r"(\w+) = true", table.group(1))) == set(FIGURE_STATUSES)
    assert lesson_checks.FIGURE_STATUSES == FIGURE_STATUSES
    assert data_status.FIGURE_STATUSES == FIGURE_STATUSES


def test_no_two_figure_statuses_look_alike():
    """Both colours of a label differ from those of every other status by a
    visible step of at least one channel."""

    def step(one: str, other: str) -> int:
        return max(
            abs(int(one[i : i + 2], 16) - int(other[i : i + 2], 16)) for i in (1, 3, 5)
        )

    for (a, first), (b, second) in combinations(STATUS_LABELS.items(), 2):
        assert step(first.background, second.background) >= 8, (a, b)
        assert step(first.foreground, second.foreground) >= 24, (a, b)


def test_the_figure_colours_are_distinct():
    assert len(set(FIGURE_COLOURS)) == len(FIGURE_COLOURS) >= 6


def test_the_stylesheet_declares_exactly_the_colours_of_the_module():
    colours = {
        name: value for name, value in declared().items() if value.startswith("#")
    }
    assert colours == custom_properties()


def hex_colours_in_declarations(css: str) -> list[str]:
    return re.findall(r":[^;{}]*?(#[0-9a-fA-F]{3,8})\b[^;{}]*;", css)


def test_the_stylesheet_uses_a_colour_only_through_a_token():
    assert hex_colours_in_declarations("a { color: #123456; }") == ["#123456"]
    outside = STYLESHEET.replace(ROOT_BLOCK.group(0), "")
    assert hex_colours_in_declarations(outside) == []


def test_every_token_the_stylesheet_uses_is_declared():
    used = set(re.findall(r"var\((--pbc-[\w-]+)\)", STYLESHEET))
    assert used <= set(declared()), sorted(used - set(declared()))


def test_every_page_colour_is_checked_in_a_pair():
    checked = {colour for _, colour, background, _ in colour_pairs()} | {
        background for _, _, background, _ in colour_pairs()
    }
    assert set(PAGE.values()) <= checked, sorted(set(PAGE.values()) - checked)


@pytest.mark.parametrize(
    "name",
    [
        "accent",
        "accent on surface",
        "text on plate",
        "link on plate",
        "rule on plate",
        "start link",
        "header text",
        "header focus ring",
        "text on night",
        "muted text on night",
        "line on night",
    ],
)
def test_the_atelier_pairs_are_checked(name):
    assert name in {pair[0] for pair in colour_pairs()}


@pytest.mark.parametrize(
    "name",
    [
        "text on night",
        "line on night",
        "night frame on paper",
        "night frame on plate",
    ],
)
def test_the_pairs_of_the_capstone_template_are_checked(name):
    """F127: the opening's text and hairline on night, and the navy frame of
    a figure against the paper and against its plate."""
    pair = next(pair for pair in colour_pairs() if pair[0] == name)
    _, colour, background, minimum = pair
    assert contrast_ratio(colour, background) >= minimum
