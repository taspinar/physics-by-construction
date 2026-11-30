Addendum to registration 14 (temporary), written on 2026-11-30 after the
results of part 1 were seen. It amends registration 14 of the frozen
registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and changes no rule, threshold, or result of registrations 1
to 13.

1. What registration 14 registered. CI recomputes, and compares with the
committed results files: the calibration of one pair (F1 against F2 at the
transfer design) on its first 200 data sets of its first null point, against
the same subset in the file; and noise seeds 1 and 2 of every control, of
the comparison, and of the thermal scenarios.

2. The finding. Recomputed on Linux x86 (OpenBLAS), the CI subset differs
from the committed results only in sessions of runs whose registered
candidates include F4 (C3, C7a, comparison (b)); every other run is
identical on every platform examined, and Linux runners with different
processors also differ from one another in those sessions. The divergence
starts in floating-point differences of F4's fit and of the adaptive choice
of settings, not in a registered rule; the registered conclusions are the
same on every platform examined (Issue #642, the platform and score report
and the owner's decisions of 2026-11-30).

3. The temporary rule. The CI subset of registration 14 is recomputed in
full on every platform. A run whose registered candidates do not include F4
is compared strictly, as registered. A run whose registered candidates
include F4 is recomputed and compared in the same way, and every deviation
is reported explicitly and does not fail the check; each of its sessions
must still end with one of the registered outcomes. Whether a run includes
F4 is decided by its registered scenario's candidates, never by an observed
outcome. The calibration subset and the null points stay strict.

4. The committed results of part 1 stay the registered results as computed
on the recording environment: macOS arm64, Python 3.14.7, NumPy 2.5.5, SciPy
1.18.1, Accelerate. No platform-specific reference file is added.

5. This limitation ends by a later addendum when Issue #647 restores a
strict check, or when the owner decides otherwise.
