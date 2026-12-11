"""The registration of F148 as data: every registered constant, setting,
scenario, control, and comparison, in one place (the plan's "One source of
truth"; the text is ``products/discovery-lab/registration.md``, a byte copy
of the plan's registration, frozen on ``main`` with the digest ``DIGEST``).

Nothing here is computed from a result. A number that the registration
leaves to a registered procedure (a calibrated threshold, a coupling found
by bisection) is computed by ``calibrate`` and ``compare`` and written to
the results files; it is never typed here. ``rule`` is the only
implementation of the rules that use these constants.
"""

from dataclasses import dataclass, field

import numpy as np

from pbc.electromagnetism.networks import INTERNAL, OUT, TERMINAL

# The digest of the frozen text between the markers (registration 0, the
# plan's digest line); the copy in products/discovery-lab/ must match it.
DIGEST = "06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0"
REGISTRATION_FILE = "products/discovery-lab/registration.md"
VERSION = "f148-registration-1"

# The temporary addendum to registration 14 (the plan's "Addendum to
# registration 14", written after the results of part 1 were seen): its own
# text, a byte copy in products/discovery-lab/, and its own digest. It
# changes no rule, threshold, or result of registrations 1 to 13.
ADDENDUM_14_DIGEST = "fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660"
ADDENDUM_14_FILE = "products/discovery-lab/registration-addendum-14.md"
# A run whose registered candidates include this member is recomputed in the
# CI subset with every deviation reported, not failed (addendum 14, item 3).
ADDENDUM_14_CANDIDATE = "F4"

# The addendum to registration 5 (the plan's "Addendum to registration 5",
# written after the results of part 1 were seen and before part 2a): when R
# holds the accepted top alone and 5.3 is not met, the session measures on
# and ends "inconclusive within the budget" (``rule.decide``).
ADDENDUM_5_DIGEST = "47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d"
ADDENDUM_5_FILE = "products/discovery-lab/registration-addendum-5.md"

# The addendum to registration 8.2 (the plan's "Addendum to registration
# 8.2", Issue #648, written after the results of part 1 were seen and before
# part 2a; it applies from part 2a on): the outcomes "not evaluable" and "not
# computable" of a withheld setting, d^2 without truncation, both flags, and
# the counting N-i (``rule.assess``, ``rule.unavailable``,
# ``rule.withheld_category``). Supplemented on 2026-12-02 for an unavailable
# withheld measurement (review round 8, M1; the digest before it was
# 9ccd9cf87fb2...).
ADDENDUM_8_2_DIGEST = "ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786"
ADDENDUM_8_2_FILE = "products/discovery-lab/registration-addendum-8-2.md"
# Its values (addendum to registration 8.2, items 3 to 5).
EVALUABILITY_DELTA = 10.0  # delta*, in measurement SEs
EVALUABILITY_POWER = 0.8
RESOLUTION_LOWER_LIMIT = 1e-6  # tau = max(1e-6, a5, a6)
REFERENCE_STEP = 1e-5  # R5: Richardson central difference, relative step
CHECK_STEP = 1e-6  # C6: central difference, relative step
REFINEMENT_BOUND = 1e-6  # check (iv): |delta d^2| <= 1e-6 max(|d^2|, d_w)

# The registration of the follow-up of Issue #647 (multi-start least squares
# against the registered fit; post hoc, written after the results of part 1
# were seen): its own text, a byte copy in products/discovery-lab/ of the
# text between the markers of .agents/plans/647-multi-start.md, frozen on
# ``main`` with its own digest. It changes no rule, threshold, scenario,
# seed, start grid, or result of F148; the registered fit (SS) stays the
# default and MS5 is a named variant (``identify.fit``).
FOLLOWUP_647_DIGEST = "e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd"
FOLLOWUP_647_FILE = "products/discovery-lab/registration-647.md"
# F.1: the two methods, and the tie rule anchored to the lowest chi^2.
SS = "SS"  # the registered fit, the default
MS5 = "MS5"  # the multi-start fit
METHODS = (SS, MS5)
MULTI_STARTS = 5
TIE_TOLERANCE = 1e-9  # tied iff chi^2 - chi^2_min <= 1e-9 max(1, chi^2_min)
# F.7: another point at the winner's chi^2 level, and SS missing a lower
# minimum.
SAME_LEVEL_DISTANCE = 1e-3  # Euclidean, in the fitted coordinates
MISSED_MINIMUM = 1e-6  # chi^2_SS - chi^2_MS5 > 1e-6 max(1, chi^2_MS5)
# F.4: the confirmatory seeds (the exploratory ones are F148's).
FOLLOWUP_SEEDS = tuple(range(41, 81))
FOLLOWUP_COVERAGE_SEEDS = tuple(range(1201, 1401))
# F.6: the primary test and its descriptive intervals.
FOLLOWUP_LEVEL = 0.05
BOOTSTRAP_SEED = 647
BOOTSTRAP_RESAMPLES = 10_000
INTERVAL_CONFIDENCE = 0.95
# F.9 (iii): classes (a) and (b), in the form of F.1's tie rule.
DIVERGENCE_TOLERANCE = 1e-6  # 1e-6 max(1, D), D the smaller value

# The addendum to registration 12 (the owner's decisions of 2026-12-05 on
# part 2a, written after the follow-up of Issue #647 was computed and before
# any session of part 2a): SS stays the primary method of the recorded
# track; MS5 is a labelled secondary method with its own calibration of the
# recorded designs; the Birge-ratio secondary is computed under both methods
# and the four combinations are presented apart. Its own text, a byte copy
# in products/discovery-lab/, and its own digest. No route computes with it
# yet; part 2a implements it.
ADDENDUM_12_DIGEST = "1e257472e2d5dfe16031d46352bcff462cfc67f898fd97b3cb135b79bbb003cb"
ADDENDUM_12_FILE = "products/discovery-lab/registration-addendum-12.md"

# The registration of the live blind run (Issue #644): its own text, a byte
# copy in products/discovery-lab/ of the text between the markers of
# .agents/plans/644-live-blind-discovery.md, frozen when the owner approves
# the exact head of the pull request that carries it. It uses this
# registration and its addenda by reference and changes none of them
# (``blind``).
BLIND_644_DIGEST = "d7d5d5563263442a6c4b30fa2f12fc5cc65be06ab9e7e1bd65f2b19c160fd97f"
BLIND_644_FILE = "products/discovery-lab/registration-644.md"

# The registration of the second live blind run (Issue #699), series RLC
# boxes only: its own text, a byte copy in products/discovery-lab/ of the
# text between the markers of .agents/plans/699-blind-rlc-second-run.md,
# frozen when the owner approves the exact head of the pull request that
# carries it. It uses the registration of Issue #644 by reference and
# changes none of it (``blind_rlc``).
BLIND_699_DIGEST = "0c9ce33b742e617e919455178d4b5e257a3e429b48b6950af743ca43d2e1f7de"
BLIND_699_FILE = "products/discovery-lab/registration-699.md"

# -- 1. Observables and noise ------------------------------------------------
PERIODS = 8
SAMPLES_PER_PERIOD = 64
CAPTURE_SAMPLES = PERIODS * SAMPLES_PER_PERIOD + 1  # 513
AMPLITUDE_V = 1.0  # every sine and square-wave setting of the linear scenarios
SQUARE_ORDERS = (1, 3, 5)  # scored
SQUARE_FIT_ORDERS = (1, 3, 5, 7)  # fitted, with a constant
LED_FREQUENCY_HZ = 1_000.0
SIGMA_V = 0.002  # V, the sigma model's channel noise
SERIES_RESISTANCE_OHM = 100.0  # R_s, declared
ENVELOPE_SERIES_OHM = 100.0  # live_envelope(100 ohm), registration 1.6

# -- 3. Acceptance -------------------------------------------------------------
P_ACCEPT = 0.001
AUTOCORRELATION_SIGMAS = 3.0
AUTOCORRELATION_SETTINGS = 8  # (iii) is assessed from this many settings

# -- 2. The fits -----------------------------------------------------------------
START_POINTS = 5  # per parameter, across the box in fitted coordinates
MAX_STARTS = 625
STRICT_TOLERANCE = 1e-12  # ftol = xtol = gtol of the fits of registration 6

# -- 4. Thresholds -----------------------------------------------------------------
ALPHA = 0.0027
CALIBRATION_QUANTILE = 0.99
CALIBRATION_NULL_POINTS = 3
CALIBRATION_DATASETS = 1000
CALIBRATION_SEED = 7
CALIBRATION_NOISE_SEED = 900_001  # + 1000 (j - 1), j = 1, 2, 3
# Pairs calibrated: every non-nested pair and every nested pair except this.
UNCALIBRATED_PAIRS = (frozenset({"F6", "F6'"}),)

# -- 5. and 6. The decision and distinguishability -------------------------------------
STRUCTURAL_FRACTION = 1e-6  # structural iff Delta_struct < 1e-6 T
EXTRAPOLATION_POWERS = tuple(range(1, 11))  # n = N 2^j
DESIGN_SPREADS = (2, 4, 8)  # designs (b)

# -- 8. The withheld evaluation ----------------------------------------------------
EVALUATOR_SEED_OFFSET = 1_000_000

# -- 7. Selection -------------------------------------------------------------------
OPENING_SETTINGS = 4
RANDOM_SEED_OFFSET = 500_000

# -- 10. Controls -------------------------------------------------------------------
CONTROL_SEEDS = tuple(range(1, 41))
CORRECT_AT_LEAST = 38
WRONG_AT_MOST = 1
COVERAGE_SEEDS = tuple(range(1001, 1201))
COVERAGE_RANGE = (176, 198)
COVERAGE_Z = 1.96
C3_COUPLINGS = tuple(float(k) for k in np.geomspace(0.001, 0.03, 12))
C3_POWER = 0.99  # lambda_up: P(noncentral chi^2_2 > T) = 0.99

# -- 11. The comparison --------------------------------------------------------------
COMPARISON_SEEDS = tuple(range(1, 41))
COMPARISON_MULTIPLES = (0.5, 1.5, 4.0)  # D_truth(N, k) = m T(F4, F2)
BISECTION_RANGE = (0.001, 0.03)
BISECTION_TOLERANCE = 1e-3  # relative, in k
SIGN_TEST_LEVEL = 0.05

# -- 14. The CI subset -------------------------------------------------------------
CI_SEEDS = (1, 2)
CI_CALIBRATION_DATASETS = 200


# -- settings -------------------------------------------------------------------------

SINE = "sine"
SQUARE = "square"
TRANSFER = "transfer"
DRIVING_POINT = "driving point"
AMPLITUDE_PORT = "amplitude"


@dataclass(frozen=True, order=True)
class Setting:
    """One setting: the node (its index in the scenario's node list orders
    it first, registration 3), the frequency (Hz) or amplitude (V) it
    varies, the waveform, and the fixed other quantity.

    At the thermal port (registration 13, part 2b) the varied quantity is
    the period of the air's oscillation, and ``frequency_hz`` holds the
    period P in seconds, so that the settings order by node, then period,
    as registration 3 orders them; ``amplitude_v`` holds the air's
    amplitude in kelvin (``THERMAL_AIR_AMPLITUDE_K``). The withheld air step
    and hot start hold their duration there and name themselves by their
    waveform (``AIR_STEP``, ``HOT_START``)."""

    node: int
    frequency_hz: float
    amplitude_v: float
    waveform: str = SINE

    def key(self) -> tuple:
        return (
            self.waveform,
            self.node,
            round(self.frequency_hz, 9),
            round(self.amplitude_v, 9),
        )


def log_spaced(low: float, high: float, count: int) -> tuple[float, ...]:
    return tuple(float(x) for x in np.geomspace(low, high, count))


# 9. Common to the transfer and driving-point scenarios.
DEVELOPMENT_BAND_HZ = (1_000.0, 80_000.0)
G_DEV_FREQUENCIES = log_spaced(1_000.0, 80_000.0, 25)
G_FREQUENCIES = log_spaced(1_000.0, 200_000.0, 41)
OPENING_FREQUENCIES = log_spaced(1_000.0, 80_000.0, 4)  # 1, 4.309, 18.566, 80 kHz
S1_FREQUENCIES = log_spaced(1_000.0, 80_000.0, 20)
WITHHELD_SINE_FREQUENCIES = log_spaced(90_000.0, 200_000.0, 6)
WITHHELD_SQUARE_FREQUENCIES = (5_000.0, 12_500.0)
LINEAR_N = 24

# led-f6
LED_G_DEV = (0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6)
LED_G = (0.2, 0.5, 1.0, 1.2, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0)
LED_OPENING = (0.2, 1.0, 1.4, 1.6)
LED_S1 = (1.6, 1.5, 1.4, 1.2, 1.0, 0.5, 0.2, 1.6, 1.5, 1.4)
LED_WITHHELD = (1.7, 1.8, 1.9, 2.0)
LED_N = 14
LED_A_DEV = 1.6


@dataclass(frozen=True)
class Truth:
    """The private part's truth: the network (or the LED pair) and its
    element values in SI units. ``kind`` names the builder."""

    kind: str
    values: tuple[tuple[str, float], ...]

    def value(self, name: str) -> float:
        return dict(self.values)[name]


@dataclass(frozen=True)
class Scenario:
    """The public part of a scenario (registration 9; the plan's "The
    scenario's public and private parts"): what selection and
    identification may see. The truth is apart (``Private``)."""

    name: str
    port: str
    nodes: tuple[str, ...]
    candidates: tuple[str, ...]
    development: tuple[Setting, ...]  # G_dev
    structural: tuple[Setting, ...]  # G
    opening: tuple[Setting, ...]
    s1: tuple[Setting, ...]  # after the opening
    withheld: tuple[Setting, ...]
    budget: int  # N
    band: tuple[float, float]  # of the varied quantity, for S2
    varies: str  # "frequency" or "amplitude"

    @property
    def looks(self) -> int:
        """L = N - 3 (registration 4)."""
        return self.budget - (OPENING_SETTINGS - 1)

    @property
    def s1_design(self) -> tuple[Setting, ...]:
        """The S1 design: the opening and the fixed sequence, N readings."""
        return self.opening + self.s1


@dataclass(frozen=True)
class Private:
    """The private part: the truth (``None`` when unknown) and the noise
    seed. Only the bench factories and the evaluator receive it."""

    truth: Truth | None
    seed: int


def _linear(
    name: str,
    port: str,
    candidates: tuple[str, ...],
    nodes: tuple[str, ...],
    alternate: bool = False,
) -> Scenario:
    every = range(len(nodes))
    development = tuple(
        Setting(n, f, AMPLITUDE_V) for n in every for f in G_DEV_FREQUENCIES
    )
    structural = tuple(Setting(n, f, AMPLITUDE_V) for n in every for f in G_FREQUENCIES)
    opening = tuple(Setting(0, f, AMPLITUDE_V) for f in OPENING_FREQUENCIES)
    if alternate:  # C1: alternating nodes, starting with the internal node
        internal = nodes.index(INTERNAL)
        other = 1 - internal
        s1 = tuple(
            Setting(internal if k % 2 == 0 else other, f, AMPLITUDE_V)
            for k, f in enumerate(S1_FREQUENCIES)
        )
    else:
        s1 = tuple(Setting(0, f, AMPLITUDE_V) for f in S1_FREQUENCIES)
    withheld = tuple(
        Setting(n, f, AMPLITUDE_V) for n in every for f in WITHHELD_SINE_FREQUENCIES
    ) + tuple(Setting(0, f, AMPLITUDE_V, SQUARE) for f in WITHHELD_SQUARE_FREQUENCIES)
    return Scenario(
        name,
        port,
        nodes,
        candidates,
        development,
        structural,
        opening,
        s1,
        withheld,
        LINEAR_N,
        DEVELOPMENT_BAND_HZ,
        "frequency",
    )


def _led(name: str, candidates: tuple[str, ...]) -> Scenario:
    def at(a: float) -> Setting:
        return Setting(0, LED_FREQUENCY_HZ, a)

    return Scenario(
        name,
        AMPLITUDE_PORT,
        (TERMINAL,),
        candidates,
        tuple(at(a) for a in LED_G_DEV),
        tuple(at(a) for a in LED_G),
        tuple(at(a) for a in LED_OPENING),
        tuple(at(a) for a in LED_S1),
        tuple(at(a) for a in LED_WITHHELD),
        LED_N,
        (min(LED_G_DEV), LED_A_DEV),
        "amplitude",
    )


def transfer(candidates: tuple[str, ...], name: str = "transfer") -> Scenario:
    return _linear(name, TRANSFER, candidates, (OUT,))


def driving(candidates: tuple[str, ...], name: str = "driving") -> Scenario:
    return _linear(name, DRIVING_POINT, candidates, (TERMINAL,))


def two_node(candidates: tuple[str, ...]) -> Scenario:
    return _linear(
        "two-node-f5a", DRIVING_POINT, candidates, (TERMINAL, INTERNAL), alternate=True
    )


def led(candidates: tuple[str, ...]) -> Scenario:
    return _led("led-f6", candidates)


# The truths of registration 9 (element values in SI units).
TRUTH_F2 = Truth("series-rlc", (("R_L", 20.0), ("L", 1e-3), ("C", 10e-9)))
TRUTH_F1 = Truth("rc-lowpass", (("R1", 1e3), ("C", 10e-9)))
TRUTH_LADDER = Truth(
    "rc-ladder", (("R1", 1e3), ("C1", 10e-9), ("R2", 1e3), ("C2", 10e-9))
)
TRUTH_F3 = Truth("parallel-tank", (("L", 1e-3), ("C", 10e-9)))
TRUTH_F5A = Truth("rc-series-parallel", (("R1", 1e3), ("R2", 4.7e3), ("C", 10e-9)))
TRUTH_F6 = Truth(
    "led-pair", (("R", 100.0), ("I_s", 1e-17), ("n", 2.0))
)  # LED_BENCH_PAIR


def truth_f4(k: float) -> Truth:
    """transfer-f4(k): R1 = 20 ohm, L1 = 1 mH, C1 = C2 = 10 nF, L2 = 0.9 mH,
    Cc = k C1 / (1 - k)."""
    c1 = 10e-9
    return Truth(
        "coupled-resonators",
        (
            ("R1", 20.0),
            ("L1", 1e-3),
            ("C1", c1),
            ("Cc", k * c1 / (1.0 - k)),
            ("L2", 0.9e-3),
            ("C2", c1),
        ),
    )


@dataclass(frozen=True)
class Run:
    """A registered configuration of scenario, candidates, and truth: the
    unit in which registrations 9 to 11 name their cases. ``truth_name``
    names the scenario of registration 9 it is built on."""

    key: str
    truth_name: str
    scenario: Scenario
    truth: Truth
    correct: str = ""  # in words, as registered
    seeds: tuple[int, ...] = CONTROL_SEEDS
    strategy: str = "S3"
    extra: tuple[tuple[str, float], ...] = field(default=())


def u1() -> Run:
    return Run(
        "U1",
        "driving-f5a",
        driving(("F2dp", "F3", "F5a", "F5b"), "driving-f5a"),
        TRUTH_F5A,
        "not distinguishable by the allowed measurements, with a tie group"
        " holding F5a and F5b, in at least 38 of 40; any decided outcome"
        " in at most 1 of 40",
    )


def controls() -> tuple[Run, ...]:
    """Registration 10, in its order (C3 one run per coupling)."""
    runs = [
        Run(
            "C1",
            "two-node-f5a",
            two_node(("F5a", "F5b")),
            TRUTH_F5A,
            "decided for F5a",
        ),
        Run(
            "C2a",
            "transfer-f2",
            transfer(("F1", "F2"), "transfer-f2"),
            TRUTH_F2,
            "decided for F2",
        ),
        Run(
            "C2b",
            "transfer-f1",
            transfer(("F1", "F2"), "transfer-f1"),
            TRUTH_F1,
            "decided for F1",
        ),
        Run(
            "C2c",
            "driving-f2dp",
            driving(("F2dp", "F3"), "driving-f2dp"),
            TRUTH_F2,
            "decided for F2dp",
        ),
        Run(
            "C2d",
            "driving-f3",
            driving(("F2dp", "F3"), "driving-f3"),
            TRUTH_F3,
            "decided for F3",
        ),
        Run("C2e", "led-f6", led(("F0", "F6")), TRUTH_F6, "decided for F6"),
    ]
    for k in C3_COUPLINGS:
        runs.append(
            Run(
                f"C3 k={k:.6g}",
                "transfer-f4(k)",
                transfer(("F2", "F4"), "transfer-f4"),
                truth_f4(k),
                "upper band: decided for F4; lower band: not distinguishable"
                " in at most 1 of 40",
                extra=(("k", k),),
            )
        )
    runs += [
        Run(
            "C4",
            "transfer-f2",
            transfer(("F2", "F2'"), "transfer-f2"),
            TRUTH_F2,
            "not distinguishable by the allowed measurements",
        ),
        Run(
            "C5",
            "transfer-f2",
            transfer(("F2",), "transfer-f2"),
            TRUTH_F2,
            "the 95 % intervals of f0 and of Q each cover the truth in 176 to"
            " 198 of 200 trials",
            seeds=COVERAGE_SEEDS,
            strategy="S1 without stopping",
        ),
        Run(
            "C6a",
            "transfer-f4(0.2)",
            transfer(("F1", "F2"), "transfer-f4"),
            truth_f4(0.2),
            "outside the family",
            extra=(("k", 0.2),),
        ),
        Run(
            "C6b",
            "transfer-ladder",
            transfer(("F1", "F2"), "transfer-ladder"),
            TRUTH_LADDER,
            "outside the family",
        ),
        Run(
            "C7a",
            "transfer-f2",
            transfer(("F2", "F4"), "transfer-f2"),
            TRUTH_F2,
            "inconclusive within the budget, the smaller member suffices",
        ),
        Run(
            "C7b",
            "led-f6",
            led(("F6", "F6'")),
            TRUTH_F6,
            "inconclusive within the budget, the smaller member suffices",
        ),
    ]
    return tuple(runs)


# 11. The comparison: the scenarios (b) at three couplings found by
# bisection, given to ``comparison_runs`` once computed.
STRATEGIES = ("S1", "S2", "S3")


def comparison_runs(couplings: dict[float, float]) -> tuple[Run, ...]:
    """The scenarios (a) to (d) of registration 11; ``couplings`` maps each
    multiple of T(F4, F2) to the coupling the bisection found."""
    runs = [
        Run(
            "(a)",
            "transfer-f2",
            transfer(("F1", "F2"), "transfer-f2"),
            TRUTH_F2,
            "decided for F2",
            COMPARISON_SEEDS,
        ),
    ]
    for multiple in COMPARISON_MULTIPLES:
        k = couplings[multiple]
        runs.append(
            Run(
                f"(b) {multiple:g} T",
                "transfer-f4(k)",
                transfer(("F2", "F4"), "transfer-f4"),
                truth_f4(k),
                "decided for F4"
                + (
                    ", or inconclusive within the budget, F2 suffices"
                    if multiple == 0.5
                    else ""
                ),
                COMPARISON_SEEDS,
                extra=(("k", k), ("multiple", multiple)),
            )
        )
    runs += [
        Run(
            "(c)",
            "driving-f5a",
            driving(("F5a", "F5b"), "driving-f5a"),
            TRUTH_F5A,
            "not distinguishable",
            COMPARISON_SEEDS,
        ),
        Run(
            "(d)",
            "transfer-ladder",
            transfer(("F1", "F2"), "transfer-ladder"),
            TRUTH_LADDER,
            "outside the family",
            COMPARISON_SEEDS,
        ),
    ]
    return tuple(runs)


def chi2_quantile(probability: float, dof: int) -> float:
    from scipy.stats import chi2

    return float(chi2.ppf(probability, dof))


def withheld_level(m: int) -> float:
    """(1 - alpha)^(1/m), registration 8.2."""
    return (1.0 - ALPHA) ** (1.0 / m)


def calibration_scale(looks: int) -> float:
    """chi^2_1^-1(1 - alpha/L) / chi^2_1^-1(0.99) (2.210 for L = 21)."""
    return chi2_quantile(1.0 - ALPHA / looks, 1) / chi2_quantile(
        CALIBRATION_QUANTILE, 1
    )


# -- 12. The recorded track (part 2a) ---------------------------------------------
#
# The published records, read only (ADR 007; CI never depends on Zenodo).
# One look on the whole development set (L = 1), no selection.

RECORDED_LOOKS = 1
R1_DIRECTORY = "data/samples/ad3-rlc-pilot/capacitor"
R2_DIRECTORY = "data/samples/ad3-bench-2026-11/exports/2026-11-26-series-rlc"
R3_DIRECTORIES = (
    "data/samples/ad3-bench-2026-11/exports/2026-11-26-led-pair",
    "data/samples/ad3-bench-2026-11/exports/2026-11-26-led-pair-run2",
)
RECORDED_RLC_CANDIDATES = ("F1", "F2", "F4")  # R1 and R2, transfer at the capacitor
RECORDED_LED_CANDIDATES = ("F0", "F6", "F6'")  # R3, the amplitude port
# R1: development the frequencies below 60 kHz, withheld those above.
R1_SPLIT_HZ = 60_000.0
R1_DEVELOPMENT_COUNT = 15
R1_WITHHELD_COUNT = 4


def _records(first: int, last: int) -> tuple[str, ...]:
    return tuple(f"m{i:03d}" for i in range(first, last + 1))


# R2: development m001 to m031; withheld the ring-down m032 to m036 as one
# setting (derived record, f0 and Q from measurements.csv).
R2_DEVELOPMENT = _records(1, 31)
R2_RINGDOWN = _records(32, 36)
RINGDOWN_OBSERVABLES = 2  # f0 and Q, d_w = 2
DERIVED_LABEL = "derived record, not recomputed from raw"
# R3, each run separately: development m001 to m007 and m012 (0.2 to 1.6 V,
# and 0.35 V); withheld m008 to m011 and m013 (1.7, 1.8, 1.9, 2.0, 1.95 V).
R3_DEVELOPMENT = (*_records(1, 7), "m012")
R3_WITHHELD = (*_records(8, 11), "m013")
SECONDARY_LABEL = "secondary, conditional on the family"
MS5_LABEL = "MS5, secondary method (Issue #647)"


# -- 13. The thermal scenarios (part 2b) ------------------------------------------
#
# The thermal bench over pbc.discovery.thermal_transfer. A thermal setting
# holds the period P (s) in Setting.frequency_hz (see ``Setting``).

THERMAL_PORT = "thermal"
THERMAL_NODE = "body"
THERMAL_AIR_C = 20.0  # degC, the mean of the air and both starts
THERMAL_AIR_AMPLITUDE_K = 5.0  # 20 + 5 sin(2 pi t / P) degC
THERMAL_READ_INTERVAL_S = 10.0
THERMAL_SETTLE_PERIODS = 3
THERMAL_READ_PERIODS = 3
THERMAL_NOISE_K = 0.05  # the thermometer's noise, per reading
THERMAL_CANDIDATES = ("Th1", "Th2", "Th-res")
THERMAL_BAND_S = (600.0, 3600.0)
THERMAL_G_DEV = log_spaced(600.0, 3600.0, 13)
THERMAL_G = log_spaced(120.0, 7200.0, 25)
THERMAL_OPENING = log_spaced(600.0, 3600.0, 4)  # 600, 1090.3, 1981.2, 3600 s
THERMAL_S1 = log_spaced(600.0, 3600.0, 12)
THERMAL_N = 16  # L = 13
THERMAL_WITHHELD_PERIODS = (120.0, 240.0, 7200.0)
# The withheld air step: from 20 to 30 degC at t = 0 with the body at 20 degC,
# read every 30 s for 1800 s (60 observables, sigma 0.05 K each).
AIR_STEP = "air step"
AIR_STEP_TO_C = 30.0
# The withheld hot start (TH-a only): the bare sphere at 600 degC in still
# air at 20 degC, read every 30 s for 1800 s (60 observables).
HOT_START = "hot start"
HOT_START_C = 600.0
STEP_INTERVAL_S = 30.0
STEP_DURATION_S = 1800.0
THERMAL_SEEDS = CONTROL_SEEDS


def thermal_scenario(name: str, hot_start: bool) -> Scenario:
    """TH-a (``hot_start``) or TH-b: the thermal port at the body, the
    candidates Th1, Th2, Th-res, the registered periods, and the withheld
    oscillations, the air step, and (TH-a only) the hot start."""

    def at(period: float) -> Setting:
        return Setting(0, period, THERMAL_AIR_AMPLITUDE_K)

    withheld = (
        *(at(p) for p in THERMAL_WITHHELD_PERIODS),
        Setting(0, STEP_DURATION_S, AIR_STEP_TO_C - THERMAL_AIR_C, AIR_STEP),
    )
    if hot_start:
        withheld += (Setting(0, STEP_DURATION_S, HOT_START_C, HOT_START),)
    return Scenario(
        name,
        THERMAL_PORT,
        (THERMAL_NODE,),
        THERMAL_CANDIDATES,
        tuple(at(p) for p in THERMAL_G_DEV),
        tuple(at(p) for p in THERMAL_G),
        tuple(at(p) for p in THERMAL_OPENING),
        tuple(at(p) for p in THERMAL_S1),
        withheld,
        THERMAL_N,
        THERMAL_BAND_S,
        "period",
    )


def thermal_runs() -> tuple[Run, ...]:
    """Registration 13, in its order: TH-a the bare sphere, TH-b the
    sheathed sphere, noise seeds 1 to 40, strategy S3 (registration 7)."""
    return (
        Run(
            "TH-a",
            "the bare sphere",
            thermal_scenario("TH-a", hot_start=True),
            Truth("bare", ()),
            "no count is a requirement (registration 13)",
            THERMAL_SEEDS,
        ),
        Run(
            "TH-b",
            "the sheathed sphere",
            thermal_scenario("TH-b", hot_start=False),
            Truth("sheathed", ()),
            "no count is a requirement (registration 13)",
            THERMAL_SEEDS,
        ),
    )
