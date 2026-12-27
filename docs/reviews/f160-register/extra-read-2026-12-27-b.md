# Extra read of the lessons, 2026-12-27, part b

This is an extra read of the lessons of the F160 batches B08 to B11 and of
Issue #760, whose first reviews were thin. Each finding was checked against
the source or recomputed before it was disposed of (Issue #814).

| ID | Lesson | Severity | Error | Disposition |
|---|---|---|---|---|
| Xb-01 | astrophysics/01-the-three-body-problem | minor | The limit on the Trojan mass ratio was given as a fraction of the star's mass, while the computed ratio is a fraction of the total mass. | corrected |
| Xb-02 | astrophysics/01-the-three-body-problem | minor | The alternative text placed the stacked panels side by side. | corrected |
| Xb-03 | astrophysics/02-modified-gravity | major | The direction of the turn was tied to a pull stronger close in, while it depends on whether the pull falls off faster than the inverse square. | corrected |
| Xb-04 | astrophysics/02-modified-gravity | minor | The fall from the peak was computed from the largest value of the table, not from the peak the sentence names. | corrected |
| Xb-05 | astrophysics/02-modified-gravity | minor | The orbit was said to stay unchanged whatever the strength of the term, while the turn is proportional to the strength. | corrected |
| Xb-06 | astrophysics/03-gravitational-lensing | minor | The page referred to an equation for 1/r that the Kepler lesson does not contain. | corrected otherwise: the light ray's equation was also called the same with one extra term, while the constant of the Kepler equation is absent from it; both are now said |
| Xb-07 | astrophysics/04-special-relativity | minor | The figure's speeds span two and a half decades, not three. | corrected |
| Xb-08 | astrophysics/05-relativistic-orbits | minor | The ratio of the second-order to the first-order term was given as m/p instead of about 4.5 m/p. | corrected |
| Xb-09 | astrophysics/05-relativistic-orbits | minor | The alternative text described a peak that lies above the top of the plot. | corrected |
| Xb-10 | astrophysics/06-cosmic-expansion | minor | Distances beyond the Hubble law were attributed to acceleration, while every model with a deceleration parameter below one shows them. | corrected |
| Xb-11 | astrophysics/07-gravitational-wave-chirp | major | The strain times the arm length was given as the change of one arm, while it is the largest difference between the two arms. | corrected |
| Xb-12 | astrophysics/07-gravitational-wave-chirp | minor | Two relative deviations read as absolute ones. | corrected |
| Xb-13 | astrophysics/08-exoplanet-transit | minor | A star was said to be eclipsed by a companion behind it. | corrected |
| Xb-14 | astrophysics/09-exoplanet-light-curves | major | The effect of the baseline was understated as one standard error, while the table shows about three for the radius ratio and almost seven for the depth. | corrected, also in the summary section |
| Xb-15 | astrophysics/09-exoplanet-light-curves | minor | The record was dated late 2020 instead of August and September 2020. | corrected |
| Xb-16 | astrophysics/10-galaxy-rotation-curves | minor | A floor of a few per cent was said to reverse or remove the dwarf's difference, which no floor of the table does. | corrected |
| Xb-17 | electromagnetism/11-measurement-quality | minor | The caption and alternative text of the needle frames did not match the simulated angles. | corrected |
| Xb-18 | electromagnetism/11-measurement-quality | minor | Every defect was said to leave a trace in the quality report, while gain and offset leave none and noise has no item there. | corrected |
| Xb-19 | electromagnetism/12-measurement-campaigns | minor | Every refinement was said to land within a few per cent of the resonance, while the first is about twenty per cent away. | corrected |
| Xb-20 | electromagnetism/12-measurement-campaigns | minor | A crash in a resumed segment also loses the recorded checkpoint, which the limit did not say. | corrected |
| Xb-21 | fluids/01-advection-and-diffusion | minor | The second-order fall of the relative deviation did not follow from the reason given. | corrected |
| Xb-22 | fluids/01-advection-and-diffusion | minor | The relation between the second derivatives holds only without diffusion. | corrected |
| Xb-23 | fluids/01-advection-and-diffusion | minor | The smallest diffusion coefficient of the table is zero, not the one the ratio belongs to. | corrected |
| Xb-24 | fluids/05-navier-stokes-fundamentals | minor | The Reynolds numbers span nine orders of magnitude, not ten. | corrected |
| Xb-25 | fluids/07-particle-based-fluid-simulation | minor | The estimates of the derivative example were said to conserve momentum, which they do not. | corrected |
| Xb-26 | fluids/07-particle-based-fluid-simulation | minor | The error of the difference form was said to stall, while it still falls over the spacings shown. | corrected |
| Xb-27 | fluids/10-reconstructing-the-2025-kamchatka-tsunami | minor | The larger domain was called twice as large in each direction. | corrected |
| Xb-28 | fluids/10-reconstructing-the-2025-kamchatka-tsunami | minor | Eight minutes from crest to trough were read as a period of nearly twenty minutes. | corrected |
| Xb-29 | lean/01-proving-what-the-simulation-showed | minor | Three tactics were said to be enough, while the oscillator proofs use seven others. | corrected |
| Xb-30 | lean/02-momentum-in-a-collision-proved | minor | Each mass, not the mass ratio, spans six orders of magnitude. | corrected |
| Xb-31 | lean/02-momentum-in-a-collision-proved | minor | A direction of length two was said to create or destroy energy, while it can only create it. | corrected |
| Xb-32 | lean/03-what-symplectic-euler-conserves | minor | The energy was said to oscillate once per period instead of twice. | corrected |
| Xb-33 | lean/04-lean-exercises-on-your-machine | major | The displacement was called the distance covered. | corrected, also in the Lean docstrings the page shows and in the same statement of lean/01 |
| Xb-34 | lean/04-lean-exercises-on-your-machine | major | The change of velocity was called the change of speed. | corrected, also in the Lean docstrings the page shows |
| Xb-35 | lean/04-lean-exercises-on-your-machine | minor | A proof that compiles was called complete, while a stub with `sorry` compiles too. | corrected |
| Xb-36 | lean/06-a-proof-an-agent-proposed | minor | The review entry named a definition that the agent's file did not contain. | corrected: the recorded session shows a file without a definition |
| Xb-37 | materials/05-stress-strain-measurements | minor | A stress of 300 MPa was called the middle of a fit window that runs from 100 to 400 MPa. | corrected |
| Xb-38 | materials/05-stress-strain-measurements | minor | The sign of the work was tied to a returning branch, which holds only for a loop that starts at its highest strain. | corrected |
| Xb-39 | materials/06-xray-diffraction-lab | minor | The pair of values quoted for the drift falls with the angle, opposite to the drift the extrapolation removes. | corrected |
| Xb-40 | mechanics/04-harmonic-oscillator | minor | The claim's scope was any step, while its evidence holds one step size. | corrected |
| Xb-41 | mechanics/05-numerical-integrators | major | Updating the position first was called explicit Euler, while with the force at the new position it is the other symplectic Euler. | corrected |
| Xb-42 | mechanics/05-numerical-integrators | minor | A kink was said to lower every method to first order, which holds only for a jump. | corrected |
| Xb-43 | mechanics/05-numerical-integrators | minor | A lower order was said to win at equal cost in one case only, while it also wins with coarse steps. | corrected |
| Xb-44 | mechanics/07-momentum-and-collisions | minor | Methods with several force evaluations in a step were excluded, while the page proves the result for Runge-Kutta. | corrected |
| Xb-45 | mechanics/09-verifying-scientific-code | minor | Two failure patterns were attributed to the table that it does not show. | corrected |
| Xb-46 | mechanics/10-automated-analysis-pipelines | minor | The agreement of the five periods was attributed to the resolution of the window. | corrected |
| Xb-47 | mechanics/11-gravitational-wave-strain | major | The amplitude at a known distance was said to separate the masses, while at leading order it gives the chirp mass again. | corrected |
| Xb-48 | mechanics/11-gravitational-wave-strain | minor | The window was said to end before the Newtonian orbit stops being credible. | corrected |
| Xb-49 | mechanics/12-inverse-physics-parameter-discovery | minor | Three of four intervals holding the truth was read as too few, while a 68 % interval gives about that. | corrected |
| Xb-50 | mechanics/12-inverse-physics-parameter-discovery | minor | The scatter of the injections was given as a lower bound that is smaller than the interval it replaces. | corrected |
| Xb-51 | mechanics/21-experiment-specification | minor | The route was said never to see the hypothesis, while it reads the prediction for the verdict. | corrected |
| Xb-52 | mechanics/22-generating-and-selecting-research-ideas | minor | The archive said that ideas which fail the check for novelty pass every check. | corrected |
| Xb-53 | mechanics/24-literature-and-evidence-maps | minor | The word "bracket" was named as shared with a claim that does not contain it. | corrected |
| Xb-54 | mechanics/26-checkable-reports-and-research-memory | minor | The transposed digit was said to be findable only with the record, while another sentence of the report contradicts it. | corrected |
| Xb-55 | materials/04-defects-and-material-properties | minor | The slopes in the legend of the Arrhenius figure did not say that they are against 1/T. | corrected |
| Xb-56 | materials/04-defects-and-material-properties | minor | A finite crystal was said to hold vacancies at every temperature above zero. | corrected, also in the derivation |
