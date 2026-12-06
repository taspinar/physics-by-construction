Addendum to registration 12, written on 2026-12-05 after the results of
part 1 and of the follow-up of Issue #647 were seen and before any session
of part 2a. No recorded data of part 2a were read before it was written. It
amends registration 12 (the recorded track) of the frozen registration
with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose
text is not changed. It leaves as they are the addendum to registration 14
(digest fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660),
the addendum to registration 5 (digest
47e9c0896ea7986db5761761bedf45d7f2f7ba4c29482965523d6a5aa701235d), the
addendum to registration 8.2 (digest
ba839e77afc7b3441da83013befd5df642fda966fc09b21e6c60def63abaa786), and the
registration of the follow-up of Issue #647 (digest
e80b1e2f930ff43f06e1ba24608a32030b6db66f3cac80a2999171639d1c50fd). It
applies to the recorded track of part 2a only. It changes no result of
part 1 or of the follow-up, no threshold, alpha, candidate, record, split,
or seed, and it adds no hypothesis.

1. The primary method. SS, the registered fit (registration 2; F.1 of the
follow-up's registration), stays the registered method of the recorded
track. Registration 12's primary and its Birge-ratio secondary are
computed as registered, with SS fits and with the calibration of the
recorded designs that registration 4.2 computes with SS fits (the
primary's calibration). The outcome of record of each record is the
primary outcome under SS. The addenda to registrations 5 and 8.2 apply as
they state.

2. MS5, a secondary method. Every quantity of registration 12 is also
computed with every fit by MS5, the multi-start fit of F.1 of the
follow-up's registration, and labelled "MS5, secondary method (Issue
#647)". As in F.1, MS5 applies to the fits only; the minimisations of
registration 6 stay as registered. MS5 has its own calibration of the
recorded designs, as rule F.3 of the follow-up's registration defines it:
registration 4.2 computed with every fit by MS5, with the same pairs,
designs, order, generator, null points, and data sets as the primary's
calibration of the recorded designs. Its file is its own, it is computed
before any result that uses it, and its digest is recorded in every MS5
result. The MS5 results use MS5's calibration; the primary's results use
the primary's calibration; both calibrations' T are reported side by
side. Under MS5 the frozen fit of the addendum to registration 8.2 is the
winning refinement, and every quantity of that addendum is computed from
it as the addendum states. An MS5 result never replaces the primary's,
never changes the outcome of record, and never makes a candidate
"accepted" where the primary does not: a candidate that the rule accepts
under MS5 is reported as accepted within MS5's secondary analysis only.

3. The Birge-ratio secondary under both methods. Registration 12's
secondary ("secondary, conditional on the family") is computed under each
method from that method's own fits: B = chi^2 / dof of the candidate with
the smallest chi^2 of that method's unscaled analysis, the scaling,
the exceptions (R2's ring-down record), and the rules 5.1 to 5.4 exactly
as registration 12 states them, with that method's calibration. For each
record (R1, R2, R3's two runs) the four combinations are presented side
by side, each labelled:
(i) SS, unscaled: the primary, the outcome of record;
(ii) SS, Birge-scaled: registration 12's secondary as registered;
(iii) MS5, unscaled: MS5, secondary method;
(iv) MS5, Birge-scaled: MS5, secondary method, secondary conditional on
the family.
With them: B under each method, and each candidate's chi^2 under SS and
under MS5. The effect of the fit method is presented only between
combinations with the same treatment of the SEs ((i) against (iii),
(ii) against (iv)). The effect of the Birge widening is presented only
between combinations with the same method ((i) against (ii), (iii)
against (iv)). The pairs (i) against (iv) and (ii) against (iii) are
presented as the effect of neither. Only (i) is the outcome of record;
(ii), (iii), and (iv) never change it and never make a candidate
"accepted".

4. MS5's limits, reported beside its results. Wherever an MS5 result of
part 2a is shown, these are shown with it, from the follow-up's committed
results (`products/discovery-lab/results/followup-647/`, manifest SHA-256
91fd6de2ebea1509ec9ba9424e940b8f42fe590328488df5955c36f47e7836b0) and its
report:
(a) MS5 is post hoc; the follow-up's primary is supported on the
confirmatory seeds 41 to 80 (p = 0.0045) and not supported at the
registered level on seeds 1 to 40 (p = 0.25), on simulated sessions
only;
(b) under MS5 with its own calibration, control C3 fails at k = 0.0087
and 0.0119 on both seed sets and at k = 0.0162 on seeds 41 to 80, where
it passes under SS; C3 at k = 0.0064 fails under both methods; the
follow-up's primary and secondary test the MS5 fit together with its own
calibration and do not separate the effect of the fit from the effect of
the thresholds, and no registered analysis establishes the cause of
these failures; under MS5 the comparison's hypothesis (registration 11)
is not supported either (p = 0.066 on seeds 41 to 80 and 0.155 on seeds
1 to 40), so MS5 reverses neither negative result of part 1;
(c) MS5 is less reproducible across processor environments: of 966
simulated sessions, 621, 639, and 627 are strictly identical to the
recording platform under MS5 against 875, 877, and 867 under SS; the
reproducibility of the recorded track was not examined;
(d) MS5's computing time per fit is 3.7 to 5.1 times SS's on the same
data; the computing time of both methods on the recorded track is
reported;
(e) MS5's own calibration differs from SS's: T(F4, F2) 22.83 against 18.33,
and T(F2, F4) 17.918 against 66,809,070.1 at the transfer design of part
1; the two calibration files differ in the fit method and also in their
recorded code identity (SS's records
28e136eed6f21387b0f646f1af338c1d8143a675505a32c5089d70195107d8fd, MS5's
d9a24c62c9be58064e4853aed0e423f6a793cef2fd52e40ac1f9aea97b24b135), and
SS's calibration was not recomputed under the follow-up's code; no
registered analysis establishes the cause.

5. Parts 2a and 2b may be delivered in one pull request, provided that
their results, their acceptance criteria, and their verification stay
separately recognisable. This addendum changes nothing of part 2b
(registration 13): its fits stay SS as registered.
