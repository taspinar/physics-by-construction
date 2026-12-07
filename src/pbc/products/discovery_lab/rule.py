"""The registered rules, implemented once (the plan's "One source of truth").

They are the sigma model (registration 1.5), acceptance (3), the thresholds
(4), the decision after every look (5), Delta_struct and D(n) (6), the next
setting of the adaptive strategy (6.4), the withheld score d^2 (8.2) and,
from part 2a on, its amended evaluation (the addendum to registration 8.2:
``assess`` and ``withheld_category``), and the comparison's cost and sign
test (11).

Every route calls these functions: the simulated sessions, the controls,
the comparison, the calibration (through ``threshold``), the placeholder's
replay, and later the recorded track and the thermal transfer. None has a
copy of its own.
"""

import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, replace

import numpy as np
import scipy.linalg
from scipy.optimize import brentq
from scipy.stats import binom, ncx2

from pbc.evidence.records import digest_value
from pbc.products.discovery_lab.family import Member, member, nested
from pbc.products.discovery_lab.identify import (
    Fit,
    Reading,
    Target,
    differences,
    minimum_misfit,
)
from pbc.products.discovery_lab.registration import (
    ALPHA,
    AMPLITUDE_PORT,
    AUTOCORRELATION_SETTINGS,
    AUTOCORRELATION_SIGMAS,
    CAPTURE_SAMPLES,
    DESIGN_SPREADS,
    EVALUABILITY_DELTA,
    EVALUABILITY_POWER,
    EXTRAPOLATION_POWERS,
    P_ACCEPT,
    REFINEMENT_BOUND,
    RESOLUTION_LOWER_LIMIT,
    SIGMA_V,
    STRUCTURAL_FRACTION,
    THERMAL_AIR_AMPLITUDE_K,
    THERMAL_NOISE_K,
    THERMAL_PORT,
    THERMAL_READ_INTERVAL_S,
    THERMAL_READ_PERIODS,
    Scenario,
    Setting,
    calibration_scale,
    chi2_quantile,
    withheld_level,
)

# The four outcomes (registration 5.8).
DECIDED = "decided"
NOT_DISTINGUISHABLE = "not distinguishable by the allowed measurements"
INCONCLUSIVE = "inconclusive within the budget"
OUTSIDE = "outside the family"
OUTCOMES = (DECIDED, NOT_DISTINGUISHABLE, INCONCLUSIVE, OUTSIDE)
BEYOND = "beyond 1024 N"
# The case of the addendum to registration 5, named in the look's notes.
ALONE = "R holds the top alone and 5.3 is not met (addendum to registration 5)"
# Registration 12's secondary: when 5.1 to 5.4 do not decide.
SECONDARY_INCONCLUSIVE = "inconclusive (secondary)"
SECONDARY_OUTCOMES = (DECIDED, NOT_DISTINGUISHABLE, SECONDARY_INCONCLUSIVE)


# -- 1.5 the sigma model --------------------------------------------------------


def sigma_model(
    port: str, settings: Sequence[Setting], observables: np.ndarray
) -> np.ndarray:
    """The SEs of the observables at settings not yet measured, at the
    predicted ``observables`` (rows (o1, o2))."""
    root = math.sqrt(2.0 / CAPTURE_SAMPLES)
    o = np.asarray(observables, dtype=float)
    a = np.array([s.amplitude_v for s in settings])
    if port == THERMAL_PORT:
        # sigma_ln = sigma_phase = 0.05 K sqrt(2/M) / (5 K |H|), M = 3P/(10 s);
        # the setting holds the period P.
        period = np.array([s.frequency_hz for s in settings])
        m = THERMAL_READ_PERIODS * period / THERMAL_READ_INTERVAL_S
        gain = np.exp(o[:, 0])
        s = THERMAL_NOISE_K * np.sqrt(2.0 / m) / (THERMAL_AIR_AMPLITUDE_K * gain)
        return np.column_stack([s, s])
    if port == AMPLITUDE_PORT:
        g1 = o[:, 0]
        s_g1 = (SIGMA_V / a) * root * np.sqrt(1.0 + g1**2)
        s_h3 = SIGMA_V * root / (g1 * a)
        return np.column_stack([s_g1, s_h3])
    gain = np.exp(o[:, 0])
    s = SIGMA_V * root * np.sqrt(1.0 / a**2 + 1.0 / (gain * a) ** 2)
    return np.column_stack([s, s])


# -- 3 acceptance -----------------------------------------------------------------


def contention_level(looks: int) -> float:
    """min(alpha / L, 0.001): the p-value below which a candidate is out of
    contention (registration 5)."""
    return min(ALPHA / looks, P_ACCEPT)


@dataclass(frozen=True)
class Acceptance:
    # None: acceptance not applied (registration 12's secondary).
    accepted: bool | None
    in_contention: bool
    reasons: tuple[str, ...]
    autocorrelation_assessed: bool


def accept(fit: Fit, readings: Sequence[Reading], looks: int) -> Acceptance:
    """Registration 3: converged; p >= 0.001; with at least 8 settings, the
    lag-1 residual autocorrelation of each observable within 3 standard
    deviations. In contention: p >= min(alpha/L, 0.001)."""
    reasons = []
    p = fit.p
    if not fit.converged:
        reasons.append(f"the optimiser did not converge ({fit.message})")
    if not p >= P_ACCEPT:
        reasons.append(
            f"chi^2 {fit.chi2:.4g} on {fit.dof} dof has p = {p:.3g} < {P_ACCEPT:g}"
        )
    settings = {r.setting.key() for r in readings}
    assessed = len(settings) >= AUTOCORRELATION_SETTINGS
    if assessed:
        for name, (rho, z) in zip(
            ("first", "second"), fit.autocorrelation, strict=True
        ):
            if not abs(z) <= AUTOCORRELATION_SIGMAS:
                reasons.append(
                    f"the {name} observable's residuals have lag-1 autocorrelation"
                    f" {rho:.3g} ({z:.3g} standard deviations)"
                )
    return Acceptance(
        not reasons, p >= contention_level(looks), tuple(reasons), assessed
    )


def aicc(fit: Fit) -> float:
    return fit.aicc


NOT_APPLIED = "acceptance not applied (registration 12, secondary)"


def not_applied(candidates: Sequence[str]) -> dict[str, Acceptance]:
    """Registration 12's secondary: acceptance is not applied, every
    candidate is in contention, and S is taken as C for 5.1 to 5.4 only,
    inside ``decide``; no candidate is called "accepted", so ``accepted``
    is None (not applied) in every look, ledger, and report."""
    return {c: Acceptance(None, True, (NOT_APPLIED,), False) for c in candidates}


# -- 12 the Birge-ratio secondary ----------------------------------------------------


def birge_ratio(fits: Mapping[str, Fit]) -> tuple[str, float]:
    """B = chi^2 / dof of the candidate with the smallest chi^2 of the
    unscaled analysis (registration 12; the first listed on a tie), with
    its name."""
    best = min(fits, key=lambda c: (fits[c].chi2, list(fits).index(c)))
    return best, fits[best].chi2 / fits[best].dof


def widening(b: float) -> float:
    """The factor every scaled SE is multiplied by: sqrt(B) when B > 1,
    else 1 (registration 12)."""
    return math.sqrt(b) if b > 1.0 else 1.0


def widened(found: Fit, factor: float) -> Fit:
    """``found`` with every SE of its data multiplied by ``factor``: chi^2
    over factor^2, the information and the Jacobian's weights scaled to
    match, the covariance (and so Sigma_pred) times factor^2. The minimum,
    its parameters, and the residuals' autocorrelation do not move, since
    one common factor scales every weighted residual; the fit is not
    repeated. The accuracy of the Jacobian (the addendum to registration
    8.2, item 3) is relative and is recomputed on the scaled readings."""
    if factor == 1.0:
        return found
    f2 = factor * factor
    return replace(
        found,
        chi2=found.chi2 / f2,
        covariance=tuple(tuple(v * f2 for v in row) for row in found.covariance),
        information=tuple(tuple(v / f2 for v in row) for row in found.information),
        jacobian=tuple(tuple(v / factor for v in row) for row in found.jacobian),
        a5=math.nan,
        a6=math.nan,
        conv=math.nan,
    )


def widened_readings(readings: Sequence[Reading], factor: float) -> list[Reading]:
    """The development readings with every SE multiplied by ``factor``."""
    return [
        Reading(r.setting, r.values, (r.ses[0] * factor, r.ses[1] * factor))
        for r in readings
    ]


# -- 4 thresholds -----------------------------------------------------------------


def dk(a: str, b: str) -> int:
    """max(1, k_ident(larger) - k_ident(smaller))."""
    ka, kb = member(a).k, member(b).k
    return max(1, abs(ka - kb))


def t_seq(a: str, b: str, looks: int) -> float:
    """The chi^2 quantile with dk degrees of freedom at 1 - alpha / L."""
    return chi2_quantile(1.0 - ALPHA / looks, dk(a, b))


def t_cal(q: float, a: str, b: str, looks: int) -> float:
    """q chi^2_1^-1(1 - alpha/L) / chi^2_1^-1(0.99) when q > 0, else T_seq."""
    return q * calibration_scale(looks) if q > 0 else t_seq(a, b, looks)


def design_key(port: str, nodes: Sequence[str], settings: Sequence[Setting]) -> str:
    """The identity of a calibration's design: the port, the nodes, and the
    settings in order."""
    return digest_value(
        {
            "port": port,
            "nodes": list(nodes),
            "settings": [list(s.key()) for s in settings],
        }
    )[:16]


@dataclass(frozen=True)
class Thresholds:
    """T(A, B) of one scenario: the null member B tested for rejection
    against A. ``calibrated`` maps (A, B) to q from the calibration at the
    scenario's design; a pair without q uses T_seq (registration 4.3)."""

    looks: int
    calibrated: Mapping[tuple[str, str], float] = field(default_factory=dict)

    def __call__(self, a: str, b: str) -> float:
        seq = t_seq(a, b, self.looks)
        if (a, b) in self.calibrated:
            return max(seq, t_cal(self.calibrated[(a, b)], a, b, self.looks))
        return seq


def calibrated_pair(a: str, b: str) -> bool:
    """Every non-nested pair and every nested pair except F6 within F6'."""
    from pbc.products.discovery_lab.registration import UNCALIBRATED_PAIRS

    return frozenset({a, b}) not in UNCALIBRATED_PAIRS


# -- 6 distinguishability ----------------------------------------------------------


@dataclass
class Model:
    """A candidate at its current fit, with the settings it is compared on."""

    member: Member
    u: tuple[float, ...]

    @property
    def name(self) -> str:
        return self.member.name


def _target(
    model: Model,
    settings: Sequence[Setting],
    counts: Sequence[float],
    scenario: Scenario,
) -> Target:
    o = model.member.predict(model.u, settings, scenario.nodes, scenario.port)
    return Target(
        tuple(settings),
        o,
        sigma_model(scenario.port, settings, o),
        np.asarray(counts, float),
    )


def misfit(
    source: Model,
    other: Member,
    settings: Sequence[Setting],
    counts: Sequence[float],
    scenario: Scenario,
    minimiser: Callable[..., tuple[float, tuple[float, ...]]] = minimum_misfit,
) -> float:
    """Registration 6.1: the misfit of ``other`` on the settings with their
    counts, against ``source`` at its current fit, with sigma from the
    sigma model at ``source``'s fit. ``minimiser`` is the registered
    ``minimum_misfit`` except in the follow-up's diagnostic F.9 (iii)."""
    target = _target(source, settings, counts, scenario)
    value, _ = minimiser(other, target, scenario.nodes, scenario.port)
    return value


@dataclass(frozen=True)
class Structural:
    """Delta_struct of a pair: both directions; ``a_reproduced`` is the
    misfit of B against A's fit."""

    a: str
    b: str
    a_reproduced: float
    b_reproduced: float

    @property
    def value(self) -> float:
        return max(self.a_reproduced, self.b_reproduced)

    @property
    def smaller(self) -> float:
        return min(self.a_reproduced, self.b_reproduced)


def delta_struct(a: Model, b: Model, scenario: Scenario) -> Structural:
    """Registration 6.2: the larger of the two directions of the misfit with
    one reading at every setting of the structural grid G, without the
    development data."""
    g = scenario.structural
    ones = np.ones(len(g))
    return Structural(
        a.name,
        b.name,
        misfit(a, b.member, g, ones, scenario),
        misfit(b, a.member, g, ones, scenario),
    )


def development_counts(readings: Sequence[Reading]) -> dict[Setting, int]:
    counts: dict[Setting, int] = {}
    for r in readings:
        counts[r.setting] = counts.get(r.setting, 0) + 1
    return counts


def discrepancy(
    a: Model, b: Model, settings: Sequence[Setting], scenario: Scenario
) -> np.ndarray:
    """The one-reading discrepancy of each setting at the current fits:
    sum over the observables of (o_A - o_B)^2 / sigma^2, sigma at A's fit."""
    oa = a.member.predict(a.u, settings, scenario.nodes, scenario.port)
    ob = b.member.predict(b.u, settings, scenario.nodes, scenario.port)
    sigma = sigma_model(scenario.port, settings, oa)
    return np.sum((differences(ob, oa, scenario.port) / sigma) ** 2, axis=1)


def designs(
    n: int, a: Model, b: Model, scenario: Scenario
) -> list[tuple[str, dict[Setting, int]]]:
    """The registered designs Xi of n further readings on G_dev
    (registration 6.3): (a) all at one setting, each setting a design; (b)
    spread evenly over the m most discrepant settings, m = 2, 4, 8, the
    remainder to the most discrepant; (c) spread evenly over all of G_dev,
    the remainder to the lowest settings."""
    grid = list(scenario.development)
    found: list[tuple[str, dict[Setting, int]]] = [
        (f"(a) {_label(s)}", {s: n}) for s in grid
    ]
    delta = discrepancy(a, b, grid, scenario)
    # most discrepant first; a tie to the lower setting (grid order)
    ranked = sorted(range(len(grid)), key=lambda i: (-delta[i], i))
    for m in DESIGN_SPREADS:
        chosen = ranked[:m]
        each, rest = divmod(n, m)
        design = {grid[i]: each + (1 if r < rest else 0) for r, i in enumerate(chosen)}
        found.append((f"(b) m = {m}", {s: c for s, c in design.items() if c > 0}))
    each, rest = divmod(n, len(grid))
    lowest = sorted(range(len(grid)), key=lambda i: grid[i])
    design = {grid[i]: each + (1 if r < rest else 0) for r, i in enumerate(lowest)}
    found.append(("(c) all of G_dev", {s: c for s, c in design.items() if c > 0}))
    return found


def _label(s: Setting) -> str:
    return f"node {s.node}, {s.frequency_hz:.6g} Hz, {s.amplitude_v:g} V"


@dataclass(frozen=True)
class Discriminability:
    """D(n) of a pair and its maximising design."""

    n: int
    value: float
    design: str
    counts: tuple[tuple[Setting, int], ...]
    per_design: tuple[tuple[str, float], ...]


def discriminability(
    n: int,
    a: Model,
    b: Model,
    readings: Sequence[Reading],
    scenario: Scenario,
    larger_only: str | None = None,
    minimiser: Callable[..., tuple[float, tuple[float, ...]]] = minimum_misfit,
) -> Discriminability:
    """Registration 6.3: the largest, over the designs, of the smaller of
    the two directions of the misfit on the development settings (counts as
    measured) together with the design, the other member refitted to both.
    ``larger_only`` names the larger member of a nested pair, whose
    direction alone counts. ``minimiser``: as in ``misfit``."""
    measured = development_counts(readings)
    best: tuple[float, str, dict[Setting, int]] | None = None
    per_design = []
    for label, design in designs(n, a, b, scenario):
        counts = dict(measured)
        for s, c in design.items():
            counts[s] = counts.get(s, 0) + c
        settings = sorted(counts)
        weights = [counts[s] for s in settings]
        values = []
        for source, other in ((a, b), (b, a)):
            if larger_only is not None and source.name != larger_only:
                continue
            values.append(
                misfit(source, other.member, settings, weights, scenario, minimiser)
            )
        value = min(values)
        per_design.append((label, value))
        if best is None or value > best[0]:
            best = (value, label, design)
    assert best is not None
    return Discriminability(
        n, best[0], best[1], tuple(sorted(best[2].items())), tuple(per_design)
    )


def next_from_design(
    d: Discriminability, a: Model, b: Model, scenario: Scenario
) -> Setting:
    """Registration 6.4: the setting with the most readings in the
    maximising design; ties to the larger one-reading discrepancy, then the
    lower setting."""
    settings = [s for s, _ in d.counts]
    counts = [c for _, c in d.counts]
    delta = discrepancy(a, b, settings, scenario)
    order = sorted(
        range(len(settings)), key=lambda i: (-counts[i], -delta[i], settings[i])
    )
    return settings[order[0]]


# -- 5 the decision ------------------------------------------------------------------


@dataclass
class Decision:
    """What the rule found at one look."""

    look: int
    readings: int
    n_left: int
    outcome: str | None  # one of OUTCOMES when the session stops
    decided: str | None = None
    tie_group: tuple[str, ...] = ()
    label: str = ""
    contention: tuple[str, ...] = ()
    accepted: tuple[str, ...] = ()
    rejected: dict[str, str] = field(default_factory=dict)
    remaining: tuple[str, ...] = ()
    top: str | None = None
    rival: str | None = None
    nested_in_r: tuple[tuple[str, str], ...] = ()
    structural: dict[str, dict[str, float]] = field(default_factory=dict)
    discriminability: Discriminability | None = None
    # The larger member of a nested (top, rival) pair, whose direction alone
    # counts in D (6.3); None otherwise.
    larger_only: str | None = None
    threshold: float | None = None
    extrapolation: str = ""
    next_rule: str = ""  # "strategy", "s1-unmeasured", "design"
    next_setting: Setting | None = None
    notes: list[str] = field(default_factory=list)


def decide(
    scenario: Scenario,
    fits: Mapping[str, Fit],
    acceptance: Mapping[str, Acceptance],
    readings: Sequence[Reading],
    thresholds: Thresholds,
    look: int,
    adaptive: bool,
    recorded: bool = False,
    secondary: bool = False,
) -> Decision:
    """Registration 5 at one look, with the addendum to registration 5.
    ``adaptive`` asks for the maximising design of 6.4 when the session
    continues (strategy S3); ``recorded`` says that no new measurement is
    available (the recorded track). ``secondary`` is registration 12's
    secondary analysis: every candidate is in contention (``not_applied``),
    so 5.3's goodness-of-fit clause never holds; 5.1 to 5.4 decide as
    registered, and where they do not decide the outcome is "inconclusive
    (secondary)" (5.5 to 5.7 are not applied)."""
    candidates = scenario.candidates
    n_used = len(readings)
    n_left = scenario.budget - n_used
    contention = [c for c in candidates if acceptance[c].in_contention]
    if secondary:
        # Registration 12: S is taken as C for 5.1 to 5.4 only; no candidate
        # is called "accepted" (``decision.accepted`` stays empty).
        accepted = list(contention)
    else:
        accepted = [c for c in contention if acceptance[c].accepted]
    decision = Decision(look, n_used, n_left, None)
    decision.contention = tuple(contention)
    decision.accepted = () if secondary else tuple(accepted)
    x2 = {c: fits[c].chi2 for c in candidates}
    t = thresholds

    # 5.1 nested pairs, both in C: the smaller is rejected or the larger
    # stays as "not required (contains A)".
    rejected: dict[str, str] = {}
    against: dict[str, set[str]] = {c: set() for c in candidates}
    for a in contention:
        for b in contention:
            within = nested(a, b) == (a, b)  # a within b
            if within and x2[a] - x2[b] >= t(b, a):
                rejected[a] = f"rejected against {b} (5.1, nested)"
                against[a].add(b)
    # 5.2 non-nested pairs among the remaining candidates of C.
    remaining = [c for c in contention if c not in rejected]
    for a in remaining:
        for b in remaining:
            if a != b and nested(a, b) is None and x2[b] - x2[a] >= t(a, b):
                against[b].add(a)
    for b in remaining:
        if against[b]:
            rejected[b] = "rejected against " + ", ".join(sorted(against[b])) + " (5.2)"
    decision.rejected = dict(rejected)
    level = contention_level(scenario.looks)

    # 5.3 decided.
    for a in accepted:
        if a in rejected:
            continue
        if all(
            other == a
            or (not secondary and fits[other].p < level)
            or a in against[other]
            for other in candidates
        ):
            decision.outcome, decision.decided = DECIDED, a
            return decision

    # 5.4 the candidates not rejected, and the top among the accepted.
    r = [c for c in contention if c not in rejected]
    decision.remaining = tuple(r)
    r_accepted = [c for c in r if c in accepted]
    if not r_accepted:
        return _no_accepted(decision, scenario)
    top = min(r_accepted, key=lambda c: (fits[c].aicc, candidates.index(c)))
    decision.top = top
    models = {c: Model(member(c), fits[c].u) for c in r}
    nested_pairs: list[tuple[str, str]] = []
    for a in r:
        for b in r:
            pair = nested(a, b)
            if pair is not None and pair == (a, b):
                nested_pairs.append(pair)
    structural_of: dict[str, bool] = {}
    for b in r:
        if b == top:
            continue
        s = delta_struct(models[top], models[b], scenario)
        limit = STRUCTURAL_FRACTION * t(top, b)
        decision.structural[b] = {
            "top_reproduced": s.a_reproduced,
            "rival_reproduced": s.b_reproduced,
            "delta_struct": s.value,
            "limit": limit,
        }
        structural_of[b] = s.value < limit
        if s.smaller < limit <= s.value and nested(top, b) is None:
            # one-sided containment: the member whose fit the other
            # reproduces is the contained one (5.4).
            contained = top if s.a_reproduced < limit else b
            larger = b if contained == top else top
            nested_pairs.append((contained, larger))
            decision.notes.append(
                f"{contained} within {larger} by one-sided containment (5.4)"
            )
    decision.nested_in_r = tuple(nested_pairs)
    others = [b for b in r if b != top]
    if not others:
        found = _alone(decision, against, candidates, top, adaptive, recorded)
        if secondary:
            found.outcome, found.tie_group = SECONDARY_INCONCLUSIVE, (top,)
        return found
    if not nested_pairs and all(structural_of[b] for b in others):
        decision.outcome = NOT_DISTINGUISHABLE
        decision.tie_group = tuple(r)
        return decision
    if secondary:  # 5.1 to 5.4 do not decide (registration 12)
        decision.outcome = SECONDARY_INCONCLUSIVE
        decision.tie_group = tuple(r)
        return decision

    nonstructural = [b for b in others if not structural_of[b]]
    if nested_pairs:
        smaller, larger = nested_pairs[0]
        rival = larger if top == smaller else smaller
        if rival not in others:
            rival = min(
                nonstructural, key=lambda b: (x2[b] - x2[top], candidates.index(b))
            )
    else:
        rival = min(nonstructural, key=lambda b: (x2[b] - x2[top], candidates.index(b)))
    decision.rival = rival
    threshold = t(top, rival)
    decision.threshold = threshold
    pair = nested(top, rival) or next(
        (p for p in nested_pairs if set(p) == {top, rival}), None
    )
    larger_only = pair[1] if pair is not None else None
    decision.larger_only = larger_only

    if nested_pairs and n_left > 0:
        # 5.1: no stop through 5.5 or 5.6 before the budget is spent.
        decision.next_rule = "strategy"
        if adaptive:
            smaller, larger = nested_pairs[0]
            d = discriminability(
                n_left, models[top], models[rival], readings, scenario, larger_only
            )
            decision.discriminability = d
            if d.value < STRUCTURAL_FRACTION * t(larger, smaller):
                decision.next_rule = "s1-unmeasured"
            else:
                decision.next_rule = "design"
                decision.next_setting = next_from_design(
                    d, models[top], models[rival], scenario
                )
        return decision

    if n_left > 0:
        d = discriminability(
            n_left, models[top], models[rival], readings, scenario, larger_only
        )
        decision.discriminability = d
        if d.value >= threshold:  # 5.5
            decision.next_rule = "strategy"
            if adaptive:
                if d.value <= STRUCTURAL_FRACTION * threshold:
                    decision.next_rule = "s1-unmeasured"
                else:
                    decision.next_rule = "design"
                    decision.next_setting = next_from_design(
                        d, models[top], models[rival], scenario
                    )
            return decision

    # 5.6 inconclusive within the budget.
    decision.outcome = INCONCLUSIVE
    decision.extrapolation = extrapolate(
        models[top], models[rival], readings, scenario, threshold, larger_only
    )
    for smaller, larger in nested_pairs:
        if smaller not in rejected:
            decision.label = (
                f"{smaller} suffices for the data; {larger} is not excluded"
            )
            break
    decision.tie_group = tuple(r)
    return decision


def _alone(
    decision: Decision,
    against: Mapping[str, set[str]],
    candidates: Sequence[str],
    top: str,
    adaptive: bool,
    recorded: bool,
) -> Decision:
    """The addendum to registration 5: R holds the accepted top A alone and
    5.3 is not met. The session continues with the strategy's next setting
    (S3: S1's next setting not yet measured, as 5.7); when n_left = 0, or at
    once in the recorded track, "inconclusive within the budget". Without a
    rival in R, 5.6's n is not computed and its label does not apply; the
    look's notes name the case and the candidates for which 5.3 is not met."""
    blocking = [
        c for c in candidates if c in decision.rejected and top not in against[c]
    ]
    decision.notes.append(ALONE)
    decision.notes += [
        f"5.3 not met: {c} is not rejected against {top}" for c in blocking
    ]
    if decision.n_left == 0 or recorded:
        decision.outcome = INCONCLUSIVE
        decision.tie_group = (top,)
    else:
        decision.next_rule = "s1-unmeasured" if adaptive else "strategy"
    return decision


def _no_accepted(decision: Decision, scenario: Scenario) -> Decision:
    """5.7: no candidate accepted; the session continues with the
    strategy's next setting (S3: S1's next setting not yet measured), and
    at the end of the budget the outcome is "outside the family"."""
    if decision.n_left == 0:
        decision.outcome = OUTSIDE
    else:
        decision.next_rule = "s1-unmeasured"
    return decision


def extrapolate(
    a: Model,
    b: Model,
    readings: Sequence[Reading],
    scenario: Scenario,
    threshold: float,
    larger_only: str | None,
) -> str:
    """5.6: the smallest n in N 2^j (j = 1 to 10) for which
    D(n - n_used) >= T(A, B), or "beyond 1024 N"."""
    n_used = len(readings)
    for j in EXTRAPOLATION_POWERS:
        n = scenario.budget * 2**j
        d = discriminability(n - n_used, a, b, readings, scenario, larger_only)
        if d.value >= threshold:
            return f"{n} readings (N 2^{j})"
    return BEYOND


# -- 8.2 the withheld score ------------------------------------------------------------


@dataclass(frozen=True)
class Score:
    setting: str
    d2: float
    dof: int
    limit: float
    passed: bool
    z: tuple[float, ...]


def score(
    label: str,
    measured: np.ndarray,
    predicted: np.ndarray,
    jacobian: np.ndarray,
    information: np.ndarray,
    measurement_se: np.ndarray,
    m: int,
    wrap_odd: bool,
) -> Score:
    """d^2 = r' (Sigma_pred + Sigma_meas)^-1 r, r = measured - predicted (the
    phases wrapped when ``wrap_odd``: every second observable is a phase),
    Sigma_pred = J C J' with J the prediction's Jacobian and C the inverse
    of the fit's ``information`` J_fit' J_fit, Sigma_meas = diag(SE^2); the
    setting passes iff d^2 <= the chi^2 quantile with d_w degrees of
    freedom at (1 - alpha)^(1/m).

    d^2 is computed by the Woodbury identity, (M + J C J')^-1 = M^-1 -
    M^-1 J (C^-1 + J' M^-1 J)^-1 J' M^-1, which stays finite when a frozen
    candidate's unidentified directions make J C J' many orders of
    magnitude above M, where forming the sum loses M to rounding. It is the
    registered number (registration 8.2) only where the fit's information
    is well conditioned: in the 15,440 regular scores of part 1 it equals
    the exact formula to 2.9e-7. Where a direction is practically
    unidentified (relative singular value of the fit's Jacobian 1e-7 to
    1e-13; 2,976 scores of part 1, all of candidate F4), ``lstsq`` with its
    default cutoff drops that direction and computes another number than
    the registered formula, and a setting can fail here that passes by the
    formula computed exactly (265 sessions of part 1, all at 200 kHz; none
    the other way). The registered results keep these scores as computed;
    the exact ones are a supplementary analysis (the product's README, the
    plan's "Discoveries", Issue #642). From part 2a on, ``assess`` (the
    addendum to registration 8.2) evaluates the withheld settings instead;
    this function stays part 1's registered computation."""
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd:
        r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    j = np.asarray(jacobian, float)
    weight = 1.0 / np.asarray(measurement_se, float) ** 2
    b = j.T @ (weight * r)
    inner = np.asarray(information, float) + j.T @ (weight[:, None] * j)
    correction, *_ = np.linalg.lstsq(inner, b, rcond=None)
    d2 = float(r @ (weight * r) - b @ correction)
    dof = len(r)
    limit = chi2_quantile(withheld_level(m), dof)
    try:
        c = np.linalg.inv(np.asarray(information, float))
        variance = np.einsum("ik,kl,il->i", j, c, j) + 1.0 / weight
    except np.linalg.LinAlgError:
        variance = np.full(dof, np.inf)
    z = tuple(float(x) for x in r / np.sqrt(variance))
    return Score(label, d2, dof, limit, bool(d2 <= limit), z)


# -- 8.2 as amended: the addendum to registration 8.2 (from part 2a on) ---------------
#
# Part 1's registered results keep ``score`` above; ``assess`` and
# ``withheld_category`` are the addendum's, which part 2a's sessions use
# (``session.run_session(..., evaluability=True)``).

# The outcomes of a withheld setting (addendum, items 5 and 7).
PASSED = "passed"
FAILED = "failed"
NOT_EVALUABLE = "not evaluable"
NOT_COMPUTABLE = "not computable"
# The reasons, reported apart (addendum, item 5).
UNAVAILABLE = "withheld measurement unavailable"
NOT_CONVERGED = "Jacobian accuracy not established (references not converged)"
UNRESOLVED_WIDTH = "unresolved width above the bound"
NOT_POSITIVE_DEFINITE = "not positive definite"
NON_FINITE = "non-finite"
NEGATIVE = "negative"
UNRELIABLE = "numerically unreliable"
# The categories of a session's withheld evaluation (N-i, addendum, item 7).
PARTLY = "partly not evaluable"
WHOLLY = "wholly not evaluable"
CATEGORIES = (PASSED, PARTLY, WHOLLY, FAILED)


def power_bound(dof: int, m: int) -> float | None:
    """b = sqrt(delta*^2 / lambda - 1) (addendum, item 4): lambda the
    noncentrality at which the noncentral chi^2 with ``dof`` degrees of
    freedom exceeds the setting's registered limit (8.2, with the registered
    m) with probability P; None when delta*^2 <= lambda (P is not reached
    even with no prediction uncertainty; U-b)."""
    limit = chi2_quantile(withheld_level(m), dof)
    high = 1.0
    while ncx2.sf(limit, dof, high) < EVALUABILITY_POWER:
        high *= 2.0
    lam = float(
        brentq(
            lambda x: ncx2.sf(limit, dof, x) - EVALUABILITY_POWER,
            0.0,
            high,
            xtol=1e-12,
            rtol=1e-14,
        )
    )
    if lam >= EVALUABILITY_DELTA**2:
        return None
    return math.sqrt(EVALUABILITY_DELTA**2 / lam - 1.0)


def _widest(a: np.ndarray) -> float:
    """sqrt of the largest eigenvalue of a a' (0 for no columns; nan when an
    entry is not finite, which ``numpy.linalg.eigvalsh`` would not report:
    the setting is then not computable, "non-finite", by check (3))."""
    if a.shape[1] == 0:
        return 0.0
    if not np.all(np.isfinite(a)):
        return math.nan
    return math.sqrt(max(float(np.linalg.eigvalsh(a @ a.T).max()), 0.0))


def _refinement(
    factor: tuple[np.ndarray, bool], inner: np.ndarray, b: np.ndarray, c: np.ndarray
) -> float:
    """|b' (c2 - c)|, c2 = c + one step of iterative refinement by the same
    Cholesky factor (check (iv) of the addendum, item 5)."""
    step = scipy.linalg.cho_solve(factor, b - inner @ c)
    return abs(float(b @ step))


def _c1(
    r: np.ndarray, weight: np.ndarray, j: np.ndarray, information: np.ndarray
) -> tuple[float, float, str | None]:
    """d^2 of 8.2 in the Woodbury form, solved by a Cholesky factorisation
    of the inner matrix without truncation (C-1; addendum, item 5): d^2, the
    refinement change |delta d^2|, and the reason it is not computable, or
    None. Never a least-squares or other truncating solve."""
    dof = len(r)
    b = j.T @ (weight * r)
    inner = information + j.T @ (weight[:, None] * j)
    rwr = float(r @ (weight * r))
    if not (
        np.all(np.isfinite(inner)) and np.all(np.isfinite(b)) and math.isfinite(rwr)
    ):
        return math.nan, math.nan, NON_FINITE
    try:
        factor = scipy.linalg.cho_factor(inner, lower=True)
    except np.linalg.LinAlgError:
        return math.nan, math.nan, NOT_POSITIVE_DEFINITE
    c = scipy.linalg.cho_solve(factor, b)
    d2 = rwr - float(b @ c)
    if not math.isfinite(d2):
        return d2, math.nan, NON_FINITE
    delta = _refinement(factor, inner, b, c)
    if d2 < 0:
        return d2, delta, NEGATIVE
    if not delta <= REFINEMENT_BOUND * max(abs(d2), dof):
        return d2, delta, UNRELIABLE
    return d2, delta, None


@dataclass(frozen=True)
class Resolution:
    """A frozen fit's resolution (addendum, item 3): tau = max(1e-6, a5,
    a6); converged iff conv <= tau; the singular values s (descending) and
    right singular vectors of its Jacobian in the fitted coordinates; a
    direction is unresolved iff s_i < tau s_1."""

    tau: float
    converged: bool
    s: np.ndarray
    vt: np.ndarray

    @property
    def unresolved(self) -> np.ndarray:
        return self.s < self.tau * self.s[0]


def resolution(found: Fit) -> Resolution:
    """The resolution of ``found``; it needs the Jacobian's accuracy
    (``identify.with_accuracy``)."""
    if not found.jacobian or not all(
        math.isfinite(x) for x in (found.a5, found.a6, found.conv)
    ):
        raise ValueError(
            f"the fit of {found.member} carries no Jacobian accuracy"
            " (identify.with_accuracy)"
        )
    tau = max(RESOLUTION_LOWER_LIMIT, found.a5, found.a6)
    _, s, vt = np.linalg.svd(np.asarray(found.jacobian, float), full_matrices=False)
    return Resolution(tau, bool(found.conv <= tau), s, vt)


@dataclass(frozen=True)
class Assessment:
    """A withheld setting under the addendum to registration 8.2: its
    outcome (passed, failed, not evaluable, not computable), the reason when
    it is neither passed nor failed, both reported flags (set only at an
    evaluable setting), and the numerical diagnostics, kept whatever the
    outcome (d2 is C-1's value, nan where it was not computed)."""

    setting: str
    outcome: str
    reason: str | None
    d2: float
    dof: int
    limit: float
    bound: float  # b; 0 when the power is not reachable (U-b)
    power_reachable: bool
    low_power: bool
    unresolved_direction: bool
    tau: float
    a5: float
    a6: float
    conv: float
    n_unresolved: int
    rho_g: float
    rho_f: float
    refinement: float
    z: tuple[float, ...]

    @property
    def passed(self) -> bool:
        return self.outcome == PASSED

    @property
    def evaluable(self) -> bool:
        return self.outcome in (PASSED, FAILED)


def assess(
    label: str,
    measured: np.ndarray,
    predicted: np.ndarray,
    jacobian: np.ndarray,
    found: Fit,
    measurement_se: np.ndarray,
    m: int,
    wrap_odd: bool,
) -> Assessment:
    """The withheld setting under the addendum to registration 8.2, in its
    order (a setting whose measurement is unavailable is ``unavailable``'s,
    item 5 (0), before these): (1) the fit's Jacobian not converged
    (conv > tau): not evaluable;
    (2) rho_g > b (the prediction's width along the unresolved directions,
    their singular values raised to the floor tau s_1, in measurement SEs):
    not evaluable; (3) d^2 by C-1 not computable (not positive definite,
    non-finite, negative, or numerically unreliable); (4) passed iff d^2 is
    at most the registered limit. r, J (``jacobian``, of the prediction),
    the SEs, the limit, and m as in 8.2; the fit's ``information`` and
    Jacobian as stored. The flags at an evaluable setting: low power iff
    rho_f > b (the whole width with the unresolved singular values at the
    floor), or always when b does not exist (U-b, "low power by design");
    unresolved parameter direction iff the fit has one (n_u >= 1)."""
    r = np.asarray(measured, float) - np.asarray(predicted, float)
    if wrap_odd:
        r[1::2] = np.pi - np.mod(np.pi - r[1::2], 2.0 * np.pi)
    j = np.asarray(jacobian, float)
    se = np.asarray(measurement_se, float)
    weight = 1.0 / se**2
    information = np.asarray(found.information, float)
    dof = len(r)
    limit = chi2_quantile(withheld_level(m), dof)
    found_bound = power_bound(dof, m)
    reachable = found_bound is not None
    bound = found_bound if found_bound is not None else 0.0
    res = resolution(found)
    unresolved = res.unresolved
    floor = res.tau * res.s[0]
    a_all = (j / se[:, None]) @ res.vt.T
    rho_g = _widest(a_all[:, unresolved] / floor)
    rho_f = _widest(a_all / np.where(unresolved, floor, res.s))
    n_u = int(unresolved.sum())
    d2, delta, failure = _c1(r, weight, j, information)
    if not res.converged:
        outcome, reason = NOT_EVALUABLE, NOT_CONVERGED
    elif rho_g > bound:
        outcome, reason = NOT_EVALUABLE, UNRESOLVED_WIDTH
    elif failure is not None:
        outcome, reason = NOT_COMPUTABLE, failure
    else:
        outcome, reason = (PASSED if d2 <= limit else FAILED), None
    evaluable = outcome in (PASSED, FAILED)
    try:
        c = np.linalg.inv(information)
        variance = np.einsum("ik,kl,il->i", j, c, j) + 1.0 / weight
    except np.linalg.LinAlgError:
        variance = np.full(dof, np.inf)
    z = tuple(float(x) for x in r / np.sqrt(variance))
    return Assessment(
        setting=label,
        outcome=outcome,
        reason=reason,
        d2=float(d2),
        dof=dof,
        limit=limit,
        bound=bound,
        power_reachable=reachable,
        low_power=evaluable and (not reachable or rho_f > bound),
        unresolved_direction=evaluable and n_u >= 1,
        tau=res.tau,
        a5=found.a5,
        a6=found.a6,
        conv=found.conv,
        n_unresolved=n_u,
        rho_g=rho_g,
        rho_f=rho_f,
        refinement=float(delta),
        z=z,
    )


def unavailable(label: str, dof: int, found: Fit, m: int) -> Assessment:
    """A withheld setting whose measurement is unavailable (missing or
    rejected: no values or no SEs) under the addendum to registration 8.2,
    item 5 (0): not evaluable, reason "withheld measurement unavailable";
    nothing is imputed and the setting is not skipped. ``dof`` is d_w of the
    prediction at the setting; its registered limit and b (with the
    registered m) and the fit's own diagnostics are kept; d^2, rho_g, rho_f,
    and the refinement change need the measurement and are nan; no flag is
    set (the setting is not evaluable)."""
    found_bound = power_bound(dof, m)
    res = resolution(found)
    return Assessment(
        setting=label,
        outcome=NOT_EVALUABLE,
        reason=UNAVAILABLE,
        d2=math.nan,
        dof=dof,
        limit=chi2_quantile(withheld_level(m), dof),
        bound=found_bound if found_bound is not None else 0.0,
        power_reachable=found_bound is not None,
        low_power=False,
        unresolved_direction=False,
        tau=res.tau,
        a5=found.a5,
        a6=found.a6,
        conv=found.conv,
        n_unresolved=int(res.unresolved.sum()),
        rho_g=math.nan,
        rho_f=math.nan,
        refinement=math.nan,
        z=(),
    )


NO_OSCILLATION = "predicts no oscillation (registration 8.3)"


def no_oscillation(label: str, dof: int, found: Fit, m: int) -> Assessment:
    """A withheld setting whose scored observable is a ring-down's f0 and
    Q, where the frozen candidate predicts no oscillation: it fails that
    setting with the reason (registration 8.3). The addendum to
    registration 8.2 changes no other rule, so 8.3 stands; it applies to
    an available measurement (an unavailable one is ``unavailable``'s,
    item 5 (0)) and before the addendum's checks (1) to (4), which need a
    prediction. d^2, rho_g, rho_f, and the refinement are not computed;
    the unresolved-direction flag is the fit's (n_u >= 1), and the
    low-power flag, which needs the prediction's width, is not set."""
    found_bound = power_bound(dof, m)
    res = resolution(found)
    n_u = int(res.unresolved.sum())
    return Assessment(
        setting=label,
        outcome=FAILED,
        reason=NO_OSCILLATION,
        d2=math.nan,
        dof=dof,
        limit=chi2_quantile(withheld_level(m), dof),
        bound=found_bound if found_bound is not None else 0.0,
        power_reachable=found_bound is not None,
        low_power=False,
        unresolved_direction=n_u >= 1,
        tau=res.tau,
        a5=found.a5,
        a6=found.a6,
        conv=found.conv,
        n_unresolved=n_u,
        rho_g=math.nan,
        rho_f=math.nan,
        refinement=math.nan,
        z=(),
    )


def withheld_category(outcomes: Sequence[str]) -> str:
    """A session's withheld evaluation under N-i (addendum, item 7), over
    the outcomes of every withheld setting of every frozen candidate,
    failure first: failed if any setting failed; else passed if every
    setting passed; else wholly not evaluable if none passed (every one not
    evaluable or not computable); else partly not evaluable. No scored
    setting is not a pass, as in 8.2: failed."""
    if not outcomes or FAILED in outcomes:
        return FAILED
    if all(o == PASSED for o in outcomes):
        return PASSED
    if any(o not in (NOT_EVALUABLE, NOT_COMPUTABLE, PASSED) for o in outcomes):
        raise ValueError(f"not an outcome of a withheld setting: {outcomes}")
    return PARTLY if PASSED in outcomes else WHOLLY


# -- 10 and 11 counting ---------------------------------------------------------------


def lambda_up(threshold: float, power: float) -> float:
    """The noncentrality at which the noncentral chi^2 with 2 degrees of
    freedom exceeds ``threshold`` with probability ``power``."""
    low, high = 0.0, 1.0
    while ncx2.sf(threshold, 2, high) < power:
        high *= 2.0
    for _ in range(200):
        middle = 0.5 * (low + high)
        if ncx2.sf(threshold, 2, middle) < power:
            low = middle
        else:
            high = middle
    return high


def sign_test(n_plus: int, n_minus: int) -> float:
    """p = P(Binomial(n_plus + n_minus, 1/2) >= n_plus), ties dropped."""
    n = n_plus + n_minus
    if n == 0:
        return 1.0
    return float(binom.sf(n_plus - 1, n, 0.5))


def wilson(
    successes: int, trials: int, z: float = 1.959963984540054
) -> tuple[float, float]:
    """The Wilson 95 % interval of a rate."""
    if trials == 0:
        return (0.0, 1.0)
    p = successes / trials
    centre = (p + z * z / (2 * trials)) / (1 + z * z / trials)
    half = (
        z
        * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials))
        / (1 + z * z / trials)
    )
    return (max(0.0, centre - half), min(1.0, centre + half))


def cost(readings_at_correct: int | None, wrong: bool, budget: int) -> int:
    """Registration 11: the readings at the look where the correct outcome
    was reached; N + 1 without a correct outcome and not wrong; N + 2 when
    wrong."""
    if readings_at_correct is not None:
        return readings_at_correct
    return budget + 2 if wrong else budget + 1
