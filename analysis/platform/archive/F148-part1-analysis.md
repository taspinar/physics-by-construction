# F148 part 1 — analysis after the owner's decisions (2026-11-30)

*English translation of the earlier analysis written in Dutch for the
project's owner (`F148-deel1-analyse.md`, kept beside it as the original).
It precedes the platform and score report, which corrects its section 3.
"I" is the analyst, "you" the owner.*

Everything below was done read-only: the recorded results, the
registration, the calibration files, and the code were not touched. The
review of part 1 was still running.

## 1. "Not distinguishable" with one candidate

**Judgement: a shortcoming of the registration.** The code follows the text
literally; it is not an implementation error.

The cause is a gap between two rules:

- **5.3 (decided)** requires every other candidate to be rejected *against
  the winner itself*.
- **5.4** builds the tie group R from the candidates rejected by *no one*.

With three candidates a candidate can therefore be rejected by a third, not
by the winner. Then the winner remains alone in R, but 5.3 does not decide.
5.4 then says "every other in R is structural"; without others that is
vacuously true, and the outcome becomes "not distinguishable" with a group
of one.

Concretely for F1, F2, F4 (R1 and R2): F2 is rejected against F4 (nested,
5.1), F4 is rejected against F1 (5.2), and F1 was never compared with F2
because F2 was already gone. The gap also exists without a nested pair, with
three non-nested candidates and unequal calibrated thresholds.

**Impact on the existing results: none.** In all 1,680 recorded sessions
(960 controls, 720 comparison) the case occurs 0 times. Only U1 has more
than two candidates in part 1, and there the group is always F5a + F5b.

**Expectation for part 2a:** on resonance data F1 (an RC filter) fits so
badly that it falls out of contention. The case is therefore unlikely there,
but not excluded, least of all in the conditional second analysis.

### Options

| | Option | Consequence |
|---|---|---|
| A | Change nothing; the report names the case | The inconsistent outcome can appear in 2a |
| B | A separately registered clarification before 2a: when the winner remains alone without 5.3 deciding, the session continues and ends, where needed, "inconclusive within the budget" | Cautious; never makes a decision that would not otherwise exist; part 1 demonstrably does not change |
| C | Read the case as "decided" | Lowers the bar afterwards; with calibrated thresholds rejection is not transitive |

**My advice: B**, as an addendum with its own digest beside the frozen
registration (which itself stays unchanged), merged before 2a computes
anything, with a test that all 1,680 sessions of part 1 stay identical.

## 2. Is the F4 fit the cause of both negative results?

I replayed the 120 sessions concerned with the unchanged code (C3 at
k = 0.0064; comparison (b) at 1.5 T under S1 and S3). All 120 give exactly
the recorded outcome.

| Run | "Outside the family" | χ² of F4 in those (44 degrees of freedom) | F4 worse than F2 |
|---|---|---|---|
| C3, k = 0.0064 | 6 of 40 | 130–205 | 6 of 6 |
| Comparison, S1 | 6 of 40 | 82–97 | 6 of 6 |
| Comparison, S3 | 16 of 40 | 92–170 | 16 of 16 |

**What is established.** In all 28 sessions that end "outside the family"
F4 is rejected on its χ², not on convergence or the residual check. F4 is
the true system here, so a fit that reaches its minimum would come out near
44. Moreover F4 fits worse there than F2, while F4 nearly contains the
system F2. So the registered fit does not reach its minimum there.

**What is not established.**

- *That the start grid is the mechanism.* That is the session's explanation;
  my replay shows only that the minimum is missed. One remark: F4's range
  starts at k = 0.0003, so F2 is just not exactly inside it.
- *That C3 would otherwise have passed.* Without the 6 missed fits there
  remain 2 sessions in which F4 fits well but F2 is not rejected. That could
  give 38 of 40, exactly the bound. Not demonstrable without a new
  computation.
- *That the hypothesis would otherwise have been supported.* The adaptive
  strategy misses the minimum more often (16 against 6). That can be due to
  the grid, but also to the adaptive choice itself.

**Conclusion:** the missed fit is the direct cause of every outcome
"outside the family". Whether it is the only cause of both negative results
is not confirmed. The text in the plan and the pull request then still said
"mostly from" and "main cause"; that was weakened to "to be confirmed".

A by-catch: in the sessions that did decide, F4 is also worse than F2 at
one interim look or more (62 of 69). So the problem is wider than the
failed sessions.

## 3. The repaired withheld score

*Corrected by the later report: the statement below holds for well-determined
fits only; at practically unidentified directions the code deviates from the
registered formula.*

The reviewer was given this point explicitly (it is on the Issue). My own
check, apart from that:

- **Mathematically:** the new form is the Woodbury identity of the
  registered formula and is exactly equal as long as the information matrix
  is invertible.
- **Numerically:** against an exact reference (rational arithmetic) the new
  code agrees to 10 digits at every conditioning I tried. The old form
  deviates as the matrix gets worse conditioned (0.3 % and 3 % in my two
  worst cases).
- **One remark:** at an *exactly* singular matrix the fit's covariance falls
  back to a pseudo-inverse. The new score then computes with infinite
  uncertainty in the undetermined direction and gives a smaller d² (in my
  example 0.0016 against 0.0062). That is defensible, but it is then not
  "the same number". Whether this occurs in the results I do not know; the
  reviewer has to assess it.

## 4. Proposal: a separately registered follow-up with multi-start

Not built, not run.

**Method.** Least squares from the five best grid points instead of only
the best; the smallest χ² wins, the first on a tie. Same grid, same ranges,
same tolerances. The same for every member, so that one rule remains.

**Design.**

| Part | Proposal |
|---|---|
| Registration | Its own registration with its own digest, through its own pull request before the first computation |
| Original results | Stay the primary result of part 1; own files for the follow-up |
| Code | The new fit as a named variant; the default stays the registered one |
| Calibration | Again under the new fit, same seeds, in its own file |
| Old seeds (1–40) | Both methods, labelled exploratory: the method was conceived after seeing these seeds |
| New seeds | Both methods on 40 new seeds; this is the confirmatory test |
| Primary measure | Number of "outside the family" with true system F4, paired per seed |
| Secondary | C3 at k = 0.0064 and the comparison's hypothesis on the new seeds |
| Guard | All other controls again; a control that fails under the new fit stays |

Running both methods on both sets of seeds separates the effect of the
method from the effect of the seeds.

**Computing time.** The fit becomes about five times more expensive. Rough
estimate: 3 to 5 hours in total; not measured.

**Choices for you, if you want it:**

1. The five best grid points, or all grid points (surer, much slower)?
2. For all members, or only F4?
3. Does the page of part 3 show only the original result, or both side by side?
4. Before part 2a, or only after part 4?

**My advice:** five points, all members, show both, and after part 2a/2b as
its own Issue. Part 2a does not depend on it.
