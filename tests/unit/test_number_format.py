"""The rules for a number on a page (Issue #783, F160 rows MECH-G7, W1-8.1,
QUANTUM-G7): no e-notation and no negative zero in the prose, no range with
equal ends, and the value and its digits kept."""

import re
from decimal import Decimal

import pytest
from support.paths import REPO_ROOT

from pbc.authoring.tables import table_markup
from pbc.experiment import Experiment
from pbc.number_format import formatted, number_range, prose_number, share

LESSONS = sorted((REPO_ROOT / "site" / "lessons").glob("*/*/index.qmd"))
_SUPERSCRIPT = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
_CELL = re.compile(r"(?ms)^(`{3,}).*?^\1\s*$")
_INLINE = re.compile(r"(?<!`)`\{python\}\s*([^`]*)`")
# A typed number in e-notation: not part of a name, an attribute, or a digest.
_TYPED = re.compile(r"(?<![\w.\"=-])\d+(?:\.\d+)?[eE][+-]?\d+(?![\w.]*\w)")


def _plain(shown: str) -> str:
    return shown.replace("\u00a0", " ").replace("\u00d7", "x")


@pytest.mark.parametrize(
    ("recorded", "shown"),
    [
        ("3e+05", "3 x 10⁵"),
        ("2e-08", "2 x 10⁻⁸"),
        ("1e-12", "10⁻¹²"),
        ("1.0e-04", "1.0 x 10⁻⁴"),
        ("-4.88e-05", "-4.88 x 10⁻⁵"),
        ("8.37e+03", "8.37 x 10³"),
        ("5.9e-03", "0.0059"),
        ("1e-02", "0.01"),
        ("1.23e+02", "123"),
        ("1.23e+01", "12.3"),
        ("1.3e+00", "1.3"),
        ("0.0e+00", "0.0"),
        ("below 1e-9", "below 10⁻⁹"),
        ("2.0e-02 to 6.6e-08", "0.020 to 6.6 x 10⁻⁸"),
        ("0.25", "0.25"),
        ("trial-1e5", "trial-1e5"),
        ("7e604875", "7e604875"),
        ("F5e2a", "F5e2a"),
    ],
)
def test_a_recorded_number_reads_as_a_power_of_ten_or_a_plain_decimal(recorded, shown):
    # "x" stands for the multiplication sign, a space for a no-break space.
    assert _plain(prose_number(recorded)) == shown


def _read_back(shown: str) -> Decimal:
    """The value of a shown number, read as a reader does."""
    found = re.fullmatch(r"(?:([\d.]+)(?: x |$))?(?:10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?", shown)
    assert found, shown
    mantissa, power = found.groups()
    exponent = int((power or "0").translate(_SUPERSCRIPT))
    return Decimal(mantissa or "1").scaleb(exponent)


@pytest.mark.parametrize("digits", range(4))
@pytest.mark.parametrize("exponent", range(-18, 13))
def test_the_value_and_its_digits_are_kept(digits, exponent):
    recorded = f"{Decimal('3.0471').scaleb(exponent):.{digits}e}"
    shown = prose_number(recorded)
    assert "e" not in shown
    assert " " not in shown  # only no-break spaces: the number keeps one line
    assert _read_back(_plain(shown)) == Decimal(recorded)
    mantissa = _plain(shown).partition(" x ")[0]
    assert len(mantissa.replace(".", "").lstrip("0")) == digits + 1


def test_no_format_writes_a_negative_zero():
    assert formatted(-0.001, ".2f") == "0.00"
    assert formatted(-0.001, "+.2f") == "+0.00"
    assert formatted(-0.0, ".1e") == "0.0e+00"
    assert formatted(-0.0001, ".1%") == "0.0%"
    assert formatted(-0.001, "8.2f") == "    0.00"
    assert formatted("-0.00") == "0.00"
    # A number that is not zero as shown keeps its sign.
    assert formatted(-0.01, ".2f") == "-0.01"
    assert formatted(-0.4, ".1f") == "-0.4"
    assert formatted("none") == "none"


def test_an_experiment_records_no_negative_zero_in_a_number_or_a_table():
    experiment = Experiment()
    assert experiment.number("least", -0.0004, ".2f") == "0.00"
    columns = [("offset", "m", ".3f")]
    shown = experiment.table("offsets", [(-0.0004,)], columns, "Offsets.")
    assert '<td class="num">0.000</td>' in shown.markup
    assert "-0.000" not in table_markup([(-0.0004,)], columns, "Offsets.")
    assert experiment.results()["tables"]["offsets"]["rows"] == [["0.000"]]


def test_the_page_reads_a_power_of_ten_and_the_record_keeps_the_e_format():
    experiment = Experiment()
    experiment.number("drift", 3.1e5, ".0e")
    assert experiment.results()["numbers"] == {"drift": "3e+05"}
    assert experiment["drift"] == "3\u00a0\u00d7\u00a010⁵"


def test_an_inline_value_keeps_its_no_break_spaces_through_the_kernel():
    # Quarto shows the text/plain of the kernel, IPython's pretty repr,
    # without the quotes; the repr of a plain str would print \\xa0.
    from IPython.lib.pretty import pretty

    experiment = Experiment()
    experiment.number("drift", 3.1e5, ".0e")
    experiment.number("word", "the page's \\ value")
    shown = "3\u00a0\u00d7\u00a010⁵"
    assert pretty(experiment["drift"]) == f"'{shown}'"
    assert pretty(experiment["word"]) == repr("the page's \\ value")


def test_a_range_with_equal_ends_is_its_one_value():
    assert number_range(3.998, 4.004, ".2f") == "4.00"
    assert number_range(0.28, 0.34, ".2f") == "0.28 to 0.34"
    assert number_range(4.6, 4.7, ".1f", join="and") == "4.6 and 4.7"
    assert number_range(-0.001, 0.001, ".2f") == "0.00"
    experiment = Experiment()
    assert experiment.range("gap", 4.41, 4.43, ".1f") == "4.4"
    assert experiment["gap"] == "4.4"


def test_a_whole_count_is_all_of_it():
    assert share(4, 5) == "4 of the 5"
    assert share(5, 5) == "all 5"
    assert share(0, 5) == "0 of the 5"
    experiment = Experiment()
    assert experiment.share("inside", 5, 5) == experiment["inside"] == "all 5"
    with pytest.raises(ValueError, match="not a part"):
        share(6, 5)


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.parent.name)
def test_no_lesson_shows_an_inline_number_past_the_rule(page):
    """Every inline number is read as ``result["name"]``, which applies the
    rule, and none is typed in e-notation. The exceptions are read here: a
    cell of a recorded table, whose text holds no e-notation."""
    source = _CELL.sub("", page.read_text(encoding="utf-8").split("\n---\n", 1)[1])
    for expression in _INLINE.findall(source):
        read = re.sub(r"""result\[["'][a-z0-9-]+["']\]""", "", expression)
        if page.parent.name == "07-quantum-measurement-statistics":
            read = re.sub(r"first_look\[\d\]", "", read)
        assert "result" not in read and "[" not in read, expression
        assert "format" not in read and 'f"' not in read, expression
    prose = re.sub(r"\{[^{}]*\}", "", _INLINE.sub("", source))
    prose = re.sub(r"`[^`]*`", "", prose)
    assert _TYPED.findall(prose) == []
