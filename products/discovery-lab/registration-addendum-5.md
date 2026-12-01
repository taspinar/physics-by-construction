Addendum to registration 5, written on 2026-12-01 after the results of
part 1 were seen and before any session of part 2a. It amends rules 5.3 and
5.4 of the frozen registration with the digest
06c629fe52ea082442c77064ee43a1337819e5850606082fcd173ab01aa8f2a0, whose text
is not changed, and leaves the addendum to registration 14 (digest
fd50648fd5fb7d709eb0b739c56181b77a1290e7b72416e659ce64cb99df6660) as it is.
It changes no threshold, no other rule, no outcome of 5.8, and no session or
result of part 1.

1. What registration 5 says. 5.3: a candidate A of S is decided only if
every other candidate of the scenario is rejected against it by 5.1 or 5.2
at this look, or has a goodness-of-fit p-value below min(alpha/L, 0.001) at
this look. 5.4: otherwise R is the candidates of C not rejected and A the
candidate of R within S with the smallest AICc; if R holds no nested pair
and every other B in R is structural, the outcome is "not distinguishable by
the allowed measurements" with the tie group R, and the session stops.

2. The case. At a look, R holds exactly one candidate A, A is accepted, and
5.3 is not met for A: another candidate is rejected at this look, but not
against A (for example a smaller nested member rejected by 5.1 against a
larger member that 5.2 then rejects against A), and its p-value is not
below min(alpha/L, 0.001). "Every other B in R is structural" then holds
because R holds no other B, and 5.4 as written yields "not distinguishable"
with a tie group of one. The case needs at least three candidates.

3. The rule. In the case of item 2 the outcome is not "not distinguishable".
The session measures on with the strategy's next setting; when n_left = 0
the outcome is "inconclusive within the budget", and the session stops. In
the recorded track, where no new measurement is available, the outcome is
"inconclusive within the budget" at once. When R holds one candidate that
is not accepted, 5.7 applies as registered. The outcomes stay the four of
5.8.

4. The details, settled closest to registrations 5.6, 5.7, 6.4, and 8.1.
4.1 The next setting: S1 and S2 their next setting as registered; S3 S1's
next setting not yet measured (as 5.7, and as 6.4 where no design
separates), since R holds no rival to design against.
4.2 The report: 5.6's smallest n with D(n - n_used) >= T(A, B) needs a
rival B in R; with A alone none is computed, and neither an n nor "beyond
1024 N" is reported. The look's record names the case and each candidate
for which 5.3 is not met (rejected, but not against A).
4.3 The label: 5.6's label applies to a nested pair in R, which one
candidate cannot hold; the outcome carries no label.
4.4 The freeze: as for every inconclusive outcome (8.1), the top of R and
each member of R, here A alone.

5. Part 1. The rule applies to the looks of part 1 as to every later look.
The evidence that the case arises at no look of part 1's sessions, so that
no session and no result of part 1 changes, is recorded beside this text
(the plan's "Discoveries during the work"), not in it.
