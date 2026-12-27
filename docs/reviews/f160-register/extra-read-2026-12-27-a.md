# Extra read of the agent lessons, part a (Issue #814)

An extra read, on 2026-12-27, of the lessons of F160 batches B08 to B11 and of Issue #760, whose first reviews were thin.
Every finding was checked against the source, and by computation where a number decides, before it was corrected.

| ID | Lesson | Severity | Error | Disposition |
|---|---|---|---|---|
| Xa-01 | 01-an-agent-runs-an-experiment | Minor | The page said that none of the example calls reaches a simulation; the first, a valid one, does. | corrected |
| Xa-02 | 01-an-agent-runs-an-experiment | Minor | A caption said that every step of the protocol is checked from the runs; the plan is not. | corrected |
| Xa-03 | 03-three-reviewers | Minor | A caption said that only the failed checks reach the human, who reads everything. | corrected |
| Xa-04 | 04-an-experimental-design-agent | Major | The noise-free score of a design was read as a guarantee about noisy readings, in three places. | corrected |
| Xa-05 | 04-an-experimental-design-agent | Major | The score of one design was said to show that no eight readings of the slow rig reach the threshold. | corrected |
| Xa-06 | 04-an-experimental-design-agent | Minor | A launcher with a top speed was said to give the allowlist a lower bound. | corrected |
| Xa-07 | 05-discovering-a-force-law | Major | The slope of the logarithmic plot was called the exponent; it is minus the exponent. | corrected |
| Xa-08 | 05-discovering-a-force-law | Minor | The chi-square was said to reveal any law outside the family, also one that differs by less than the noise. | corrected |
| Xa-09 | 06-prior-knowledge-in-discovery | Major | A late reading was said to constrain the frequency more than an early one, also at a turning point, where it says nothing. | corrected |
| Xa-10 | 08-symbolic-regression | Minor | The simpler form that comes closest to passing was called the simplest rejected form. | corrected |
| Xa-11 | 08-symbolic-regression | Minor | A table caption put the gravities of two held-out pendulums outside the probed range; only their lengths are. | corrected |
| Xa-12 | 08-symbolic-regression | Minor | The fitted constant was said to be 2π; it lies slightly above it. | corrected |
| Xa-13 | 09-discovering-differential-equations | Minor | The cancelling of the odd and the even Taylor terms was stated the wrong way round. | corrected |
| Xa-14 | 09-discovering-differential-equations | Minor | The minus signs of the stiffness and damping coefficients were left out. | corrected |
| Xa-15 | 10-equations-from-noisy-trajectories | Minor | The duration of a window was computed as samples times the interval, one interval too long. | corrected |
| Xa-16 | 10-equations-from-noisy-trajectories | Minor | Faster sampling was said to help only a method that averages, also where truncation dominates. | corrected |
| Xa-17 | 11-discovering-conservation-laws | Major | A symplectic method was said to conserve a modified energy exactly for every system. | corrected otherwise: exactly for a harmonic oscillator, very nearly for other motions at a small step |
| Xa-18 | 11-discovering-conservation-laws | Major | Noether's theorem was stated for a symmetry of the dynamics instead of the action, and the test's inference without its condition. | corrected |
| Xa-19 | 11-discovering-conservation-laws | Minor | The time of the shock was given as one over a negative slope. | corrected |
| Xa-20 | 11-discovering-conservation-laws | Major | A fourfold fall of the ratio in one halving of the step was said to prove an invariant. | corrected otherwise: the round-off at the reference, which the page already shows, supplies what the factor cannot |
| Xa-21 | 12-interactive-discovery-benchmarks | Minor | Rounding was said to be unable to produce the recovery on the drawn world. | corrected |
| Xa-22 | 12-interactive-discovery-benchmarks | Minor | A Fisher probability of one was read as what chance gives most of the time. | corrected otherwise: the page now says why the probability is one, given five recoveries in six runs |
| Xa-23 | 13-agent-versus-non-agent-baselines | Major | Comparisons with least squares, which is told the form of the law, were said to measure the choice of experiments alone. | corrected |
| Xa-24 | 13-agent-versus-non-agent-baselines | Major | All baselines were said to recover every law; sparse identification makes no claim on the spring. | corrected |
| Xa-25 | 13-agent-versus-non-agent-baselines | Minor | The twenty seeds of random selection were left out of the evidence. | corrected |
| Xa-26 | 14-discovering-gravity | Major | A transfer error of zero was said to show that the claim is the hidden law. | corrected otherwise: the claim does equal the hidden law (compared in the source), so the page now gives that as the cause of the zero |
| Xa-27 | 14-discovering-gravity | Minor | A coefficient of more digits was said to give an error near that of the fit. | corrected otherwise: the same rounding would have left an error, of no stated size |
| Xa-28 | 15-unknown-physical-worlds | Minor | One configuration was said to give three independent numbers, also when the bodies lie on a line. | corrected |
| Xa-29 | 15-unknown-physical-worlds | Minor | Errors were said to grow faster over a longer time; computed to 30 s on the held-out starts, they do not. | corrected |
| Xa-30 | 16-multimodal-physics-reasoning | Major | Smaller errors were read as proof that the model read the numbers off the pictures. | corrected |
| Xa-31 | 16-multimodal-physics-reasoning | Minor | A tolerance chosen afterwards was said to be able to make either run win; the run without pictures can only tie or lose. | corrected |
| Xa-32 | 17-interpretable-physics-explanations | Minor | The self-check named neither the unit nor the interval that its answer needs. | corrected |
| Xa-33 | 17-interpretable-physics-explanations | Minor | A statement marked observed ranked the intervals, which is a computation. | corrected |
| Xa-34 | 18-discovery-under-noise | Minor | Any constant offset was said to make the exponent too small; only a positive one does. | corrected |
| Xa-35 | 18-discovery-under-noise | Major | The noise at which the expected chi-square passes the limit was given as the noise at which B is rejected. | corrected |
| Xa-36 | 18-discovery-under-noise | Minor | The derivative of the soft L1 loss lacked its factor two. | corrected |
| Xa-37 | 18-discovery-under-noise | Minor | The first of five tried numbers of readings was given as the number needed. | corrected |
| Xa-38 | 19-hidden-variables | Major | The power law was said to reduce to Stokes' law at small speeds. | corrected otherwise: both extensions contain Stokes' law as a special case, which holds for both |
| Xa-39 | 19-hidden-variables | Minor | An exercise asked about a held-out error that the table withholds. | corrected |
| Xa-40 | 20-generalisation-to-unseen-systems | Major | A passed test was said to warrant every world of the kind it tested. | corrected |
| Xa-41 | 20-generalisation-to-unseen-systems | Major | A term below the noise was said to leave no trace in any number of readings. | corrected |
| Xa-42 | 20-generalisation-to-unseen-systems | Minor | Heavier bodies and farther distances were put under levels whose definitions they do not meet. | corrected |
| Xa-43 | 21-defining-scientific-quality | Minor | The root of the determinant was called a scale of the uncertainty; it is one over its square. | corrected |
| Xa-44 | 21-defining-scientific-quality | Minor | An upper bound of the sensitivity was read as the sensitivity. | corrected |
| Xa-45 | 21-defining-scientific-quality | Minor | The two runs were said to differ in one kind of understanding; they differ in two. | corrected |
| Xa-46 | 21-defining-scientific-quality | Minor | Agreement with the readings was said to show that the claim was earned. | corrected |
| Xa-47 | 22-independent-scoring-and-sealed-evaluation | Minor | Two files with the same wrong claim were said to have the same digest; only identical files do. | corrected |
| Xa-48 | 22-independent-scoring-and-sealed-evaluation | Major | Luck in the selection was said to have raised the sealed error, and to be small among three candidates; neither was measured. | corrected |
| Xa-49 | 22-independent-scoring-and-sealed-evaluation | Minor | The false report written for the lesson was attributed to the candidate, in the text, the caption, and the legend. | corrected |
| Xa-50 | 23-robustness-and-statistical-uncertainty | Minor | A caption gave rounding as the cause of the claims' values. | corrected |
| Xa-51 | 23-robustness-and-statistical-uncertainty | Minor | More digits or an uncertainty was said to separate finding the law from reporting it. | corrected |
| Xa-52 | 25-autonomous-physics-lab | Minor | The lab was said to be trusted on a circuit on which its check fails. | corrected |
| Xa-53 | 26-scientific-research-workspace | Minor | The check of a chain was said to find every deleted entry; it does not find the last one removed, nor a chain computed again. | corrected |
| Xa-54 | 27-system-discovery-lab | Minor | The adaptive design was said to need fewer readings and be wrong more often on the coupled pair as a whole. | corrected otherwise: the sentence now holds for the coupling of the hypothesis, 1.5 T, where both parts are true |
| Xa-55 | 27-system-discovery-lab | Minor | The thermal transfer was said to have success criteria; its registration has none. | corrected |
| Xa-56 | 27-system-discovery-lab | Minor | A structural measure below a millionth of the threshold was said to be beyond any budget. | corrected |
| Xa-57 | 27-system-discovery-lab | Minor | The wrong assertion was named as the one that fails for a refused setting. | corrected |
| Xa-58 | 28-scientific-agent-testbench | Minor | The errors of all experiment tasks were said to vary; on two they are zero in every scored run. | corrected |
