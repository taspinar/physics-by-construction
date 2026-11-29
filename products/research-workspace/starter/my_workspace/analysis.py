"""The analysis of my registered question (``registration.toml``): the rule
that turns the measured quantities into an outcome, and the analysis that
computes those quantities from the data (SPECIFICATION.md).

YOUR WORK: replace the example (a chemical-potential distortion in the COBE
FIRAS monopole) by your own question. Keep the names the tests read:
``OUTCOMES``, ``BOUNDARY_CASES``, ``rule``, ``evaluate``, and ``Result``.
"""

from dataclasses import dataclass
from pathlib import Path

from pbc.data.reference.cobe_firas import read_spectrum
from pbc.products.research_workspace import firas, registration

REGISTRATION = Path(__file__).with_name("registration.toml")
# The file's reference temperature (K), as the dataset's card records it.
T_REF = 2.725
# The rule's thresholds, written into the registration before the analysis.
DELTA_CHI2 = 4.0
SIGMAS = 2.0
NO_DISTORTION = "no distortion"
DISTORTION = "distortion"
INCONCLUSIVE = "inconclusive"
OUTCOMES = (NO_DISTORTION, DISTORTION, INCONCLUSIVE)
# Constructed inputs (dchi2, mu, s) and the outcome the registration's words
# give for each: every outcome at least once, and each threshold met exactly
# and passed by a little.
BOUNDARY_CASES = (
    ((0.0, 0.0, 1.0), NO_DISTORTION),
    ((4.0, 2.0, 1.0), NO_DISTORTION),
    ((4.001, 2.001, 1.0), DISTORTION),
    ((4.001, 2.0, 1.0), INCONCLUSIVE),
    ((4.0, 2.001, 1.0), INCONCLUSIVE),
)


def load() -> registration.Registration:
    """The registration, refused by the workspace's rules when it breaks
    one (``registration.check``)."""
    registered = registration.load(REGISTRATION)
    registration.check(registered)
    return registered


def rule(delta_chi2: float, value: float, sigma: float) -> str:
    """The registered rule: the outcome for the drop of chi-square
    ``delta_chi2`` (dimensionless) when the parameter is added, and its
    fitted ``value`` with its standard error ``sigma``."""
    small = abs(value) <= SIGMAS * sigma
    if delta_chi2 <= DELTA_CHI2 and small:
        return NO_DISTORTION
    if delta_chi2 > DELTA_CHI2 and not small:
        return DISTORTION
    return INCONCLUSIVE


@dataclass(frozen=True)
class Result:
    """What the analysis computed, and the outcome the rule gives."""

    delta_chi2: float
    value: float
    sigma: float
    outcome: str


def evaluate(sample: Path) -> Result:
    """The two nested fits on the LAMBDA file at ``sample``, with the
    workspace's verified weighted fit, and the rule applied to them."""
    spectrum = read_spectrum(sample, t_ref=T_REF)
    base = firas.fit(spectrum, (firas.TEMPERATURE, firas.GALAXY))
    wider = firas.fit(spectrum, (firas.TEMPERATURE, firas.GALAXY, firas.CHEMICAL))
    drop = base.chi2 - wider.chi2
    value = wider.parameters[firas.CHEMICAL]
    sigma = wider.errors[firas.CHEMICAL]
    return Result(drop, value, sigma, rule(drop, value, sigma))
