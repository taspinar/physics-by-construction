"""How a number reads on a page (Issue #783): one rule for every lesson.

An experiment records a number as the text of its format
(``pbc.experiment.Experiment.number``). Three rules decide how it is shown:

- ``formatted`` writes no negative zero: a value that rounds to zero is
  "0.00", whatever its sign.
- ``prose_number`` turns the e-notation of a recorded number into what a
  sentence shows: a power of ten ("10⁻¹²"), or a plain decimal
  where that keeps exactly the recorded digits. A page's
  ``result["name"]`` applies it; a table and ``results.json`` keep the
  e-format.
- ``number_range`` and ``share`` write a range whose ends read alike as its
  one value, and a whole count as "all 5".

None changes a value or the number of its digits.
"""

import re

_SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
# A no-break space: a power of ten stays on one line.
_TIMES = "\u00a0\u00d7\u00a0"
_NEGATIVE_ZERO = re.compile(r"-(?=0(?:\.0+)?(?:e[+-]?\d+)?%?\Z)")
# A number in e-notation that is a word of its own, not part of a name.
_E_NOTATION = re.compile(
    r"(?<![\w.])(?<!\w[+-])([+-]?)(\d+)(?:\.(\d+))?[eE]([+-]?\d{1,3})(?![\w.]\w|\w)"
)
# From here to a tenth, a small number reads as a plain decimal (0.0024).
_SMALLEST_PLAIN = -3


def formatted(value: object, spec: str = "") -> str:
    """``value`` formatted with ``spec``, without the sign of a zero."""
    text = format(value, spec)  # type: ignore[arg-type]
    if _NEGATIVE_ZERO.match(text.strip()):
        # A specification may ask for a sign or a width: format a true zero.
        return text.replace("-", "", 1) if isinstance(value, str) else format(0.0, spec)
    return text


class InlineText(str):
    """A text an inline expression of a page shows.

    Quarto shows the ``repr`` of an inline value without its quotes, and the
    ``repr`` of a ``str`` writes a no-break space as the four characters
    ``\\xa0``; this one keeps it.
    """

    __slots__ = ()

    def __repr__(self) -> str:
        shown = super().__repr__()
        return shown.replace("\\xa0", "\u00a0")


def _power(match: re.Match) -> str:
    sign, whole, fraction, exponent = match.groups()
    fraction, power = fraction or "", int(exponent)
    digits = whole + fraction
    if not digits.strip("0"):
        return f"{sign}{whole}" + (f".{fraction}" if fraction else "")
    if _SMALLEST_PLAIN <= power < 0:
        shifted = digits.rjust(len(digits) - power, "0")
        point = len(shifted) - len(fraction) + power
        return f"{sign}{shifted[:point]}.{shifted[point:]}"
    if 0 <= power <= len(fraction):
        point = len(whole) + power
        return f"{sign}{digits[:point]}" + (
            f".{digits[point:]}" if digits[point:] else ""
        )
    ten = "10" + str(power).translate(_SUPERSCRIPT)
    if digits == "1":
        return f"{sign}{ten}"
    return f"{sign}{whole}" + (f".{fraction}" if fraction else "") + _TIMES + ten


def prose_number(text: str) -> str:
    """The recorded ``text`` as a sentence shows it: every number in
    e-notation in it as a power of ten or a plain decimal, digits kept."""
    return _E_NOTATION.sub(_power, text)


def number_range(low: object, high: object, spec: str = "", join: str = "to") -> str:
    """ "low to high" in the format ``spec``, or the one value when both ends
    read alike."""
    first, last = formatted(low, spec), formatted(high, spec)
    return first if first == last else f"{first} {join} {last}"


def share(part: int, whole: int) -> str:
    """ "4 of the 5", or "all 5" when the part is the whole."""
    if not 0 <= part <= whole:
        raise ValueError(f"{part} is not a part of {whole}")
    return f"all {whole}" if part == whole > 0 else f"{part} of the {whole}"
