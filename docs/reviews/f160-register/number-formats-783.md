# The numbers Issue #783 shows in another format

Issue #783 (batch C0 of the deferred F160 rows) changes how a number is
shown and no value. This is the list of every displayed number that changes,
old beside new, against the site built from `main` at a4efaa6 (CI run
51477031415), read from its pages.

## Numbers whose digits, sign, or wording change

These are the only differences of the experiments' `results.json`
(MECH-G7 changes none: the record keeps its e-notation). The only pictures
that differ are `fig-peaks` and `fig-extrapolation` of
materials/06-xray-diffraction-lab, redrawn with the same data.

| Lesson | Recorded name | Old | New | In a claim |
|---|---|---|---|---|
| waves/01-the-wave-equation | `returned-min` | -0.00 | 0.00 | no |
| waves/08-wave-flume-lab | a cell of the table of the measured fundamental, gauge 3 | -0.000 | 0.000 | no |
| electromagnetism/07-adaptive-phased-array-beam-steering | a cell of the table of the steered pattern, equal amplitudes; the sign appears on the CI machine only | -0.00 | 0.00 | no |
| fluids/02-shock-waves-and-burgers-equation | `dissipation-gap` | 0.0 per cent | 0.04 per cent | no |
| fluids/08-turbulent-boundary-layer-measurements | `ti-gap-low`, `ti-gap-high` | 0.3 to 0.3 | 0.28 to 0.34 | yes |
| quantum/07-quantum-measurement-statistics | `size-gap-low`, `size-gap-high`, now `size-gap` | 4.4 to 4.4 | 4.4 | yes |
| quantum/08-atomic-spectroscopy | `level-ratio-low`, `level-ratio-high`, now `level-ratio` | 4.00 to 4.00 | 4.00 | yes |
| quantum/08-atomic-spectroscopy | `near-one-inside`, `near-one`, now `near-one-inside` | 5 of the 5 | all 5 | yes |
| mechanics/16-resonance | `settling-decays-1`, `settling-decays-2`, now `settling-decays` | 4.6 and 4.6 | 4.6 | no |

**Claims.** The four claims above say the same as before. FL8's gap was
rounded so coarsely that its range had no width; it now shows the digits its
finding asks for (0.28 to 0.34). The claims of Q7 and Q8 state one value once
instead of twice. Each is the correction its register row asks for (FL8-7.2,
QUANTUM-G7).

## Numbers in e-notation

239 numbers in 74 lessons, 66 of them inside a claim (last column). The value
and the digits are the recorded ones. The claims that hold such a number are
changed for the same reason as the prose (MECH-G7): one rule for every
sentence, and no claim's content, scope, or evidence changes. The scope of a
claim, a table, code, printed output, and a recorded run keep the e-format.

Two are no computed results: the unit u in electromagnetism/02 is a typed
constant, now set in math, and lean/06 quotes its two tested claims, whose
bound `1e-9` reads 10⁻⁹ in the sentence and stays as registered in the
recorded runs and the verdicts.

| Lesson | Words before it | Old | New | In a claim |
|---|---|---|---|---|
| agents-llm/01-an-agent-runs-an-experiment | one and allows a relative difference of | 1e-06 | 10⁻⁶ | no |
| agents-llm/02-a-counterexample-hunter | its constraint by more than a relative | 1e-08 | 10⁻⁸ | no |
| agents-llm/02-a-counterexample-hunter | start itself; on a spring with … = | 1e-12 | 10⁻¹² | no |
| agents-llm/03-three-reviewers | whose energy band grows by a factor of | 9.1e+49 | 9.1 × 10⁴⁹ | no |
| agents-llm/03-three-reviewers | to a relative and absolute difference of | 1e-06 | 10⁻⁶ | no |
| agents-llm/06-prior-knowledge-in-discovery | consistent: the best has a chi-square of | 8.37e+03 | 8.37 × 10³ | no |
| agents-llm/08-symbolic-regression | amplitude, to a relative difference below | 2e-08 | 2 × 10⁻⁸ | no |
| agents-llm/08-symbolic-regression | consistent: the best has a chi-square of | 2.2e+04 | 2.2 × 10⁴ | no |
| agents-llm/08-symbolic-regression | consistent: the best has a chi-square of | 3.9e+06 | 3.9 × 10⁶ | no |
| agents-llm/09-discovering-differential-equations | the true motion over ten seconds within | 2.5e-04 | 2.5 × 10⁻⁴ | yes |
| agents-llm/09-discovering-differential-equations | 3 singular values of the library are below | 1e-08 | 10⁻⁸ | yes |
| agents-llm/09-discovering-differential-equations | the two-mass state follow the truth within | 1.9e-03 | 0.0019 | yes |
| agents-llm/17-interpretable-physics-explanations | with the verified result within a relative | 1e-06 | 10⁻⁶ | no |
| agents-llm/25-autonomous-physics-lab | , the widest final width among them, here | 7.93e-05 | 7.93 × 10⁻⁵ | no |
| agents-llm/27-system-discovery-lab | readings, with a structural measure below | 1e-15 | 10⁻¹⁵ | yes |
| agents-llm/27-system-discovery-lab | measure below 1e-15 against its limit of | 1.5e-05 | 1.5 × 10⁻⁵ | yes |
| agents-llm/27-system-discovery-lab | terminal the two formulas differ by below | 1e-09 | 10⁻⁹ | no |
| astrophysics/01-the-three-body-problem | energy error of the reference run is about | 1e-09 | 10⁻⁹ | no |
| astrophysics/01-the-three-body-problem | energy changes by up to | 1e-02 | 0.01 | no |
| astrophysics/02-modified-gravity | to the orbit. The largest relative gap is | 5.9e-03 | 0.0059 | no |
| astrophysics/02-modified-gravity | relative gap is 5.9e-03 at … and | 5.6e-02 | 0.056 | no |
| astrophysics/02-modified-gravity | and the exponent would be two plus | 1.58e-07 | 1.58 × 10⁻⁷ | no |
| astrophysics/03-gravitational-lensing | largest relative gap between the two is | 9.9e-04 | 9.9 × 10⁻⁴ | no |
| astrophysics/03-gravitational-lensing | the mass. The three curves differ by below | 1e-12 | 10⁻¹² | no |
| astrophysics/03-gravitational-lensing | the Newtonian one 0.876. With … | 2.1e-06 | 2.1 × 10⁻⁶ | no |
| astrophysics/04-special-relativity | of 655 m. Without dilation a fraction | 1.1e-10 | 1.1 × 10⁻¹⁰ | no |
| astrophysics/05-relativistic-orbits | formula with a relative gap below | 1e-10 | 10⁻¹⁰ | no |
| astrophysics/05-relativistic-orbits | turn is | 5.019e-07 | 5.019 × 10⁻⁷ | no |
| astrophysics/05-relativistic-orbits | Mercury’s field strength … is only | 2.66e-08 | 2.66 × 10⁻⁸ | no |
| astrophysics/07-gravitational-wave-chirp | gap divided by … stays within | 8e-04 | 8 × 10⁻⁴ | no |
| astrophysics/07-gravitational-wave-chirp | all the way. The slowness grows from | 4.2e-03 | 0.0042 | no |
| astrophysics/07-gravitational-wave-chirp | orbit, where the amplitude is off by | 2.3e-03 | 0.0023 | no |
| astrophysics/07-gravitational-wave-chirp | from the closed-form phase by below | 1e-08 | 10⁻⁸ | no |
| astrophysics/07-gravitational-wave-chirp | a lead divided by … that stays within | 2e-03 | 0.002 | no |
| astrophysics/07-gravitational-wave-chirp | the closed form agree. The peak strain is | 1.2e-21 | 1.2 × 10⁻²¹ | no |
| astrophysics/07-gravitational-wave-chirp | and … . The largest gap is | 4e-06 | 4 × 10⁻⁶ | no |
| astrophysics/07-gravitational-wave-chirp | three plus polarisations differ by below | 1e-06 | 10⁻⁶ | no |
| astrophysics/07-gravitational-wave-chirp | chirp. The largest relative gap is below | 1e-08 | 10⁻⁸ | no |
| astrophysics/07-gravitational-wave-chirp | amplitude is | 8.9e-23 | 8.9 × 10⁻²³ | no |
| astrophysics/07-gravitational-wave-chirp | is 8.9e-23, and the arm changes by | 3.6e-19 | 3.6 × 10⁻¹⁹ | no |
| astrophysics/08-exoplanet-transit | between the grid and the closed form is | 1e-04 | 10⁻⁴ | no |
| astrophysics/08-exoplanet-transit | not grazing. The durations agree to below | 1e-09 | 10⁻⁹ | no |
| astrophysics/08-exoplanet-transit | is refined. On the finest grid the gap is | 1e-04 | 10⁻⁴ | no |
| astrophysics/09-exoplanet-light-curves | flux of a uniform star to below | 1e-12 | 10⁻¹² | yes |
| astrophysics/09-exoplanet-light-curves | of a limb-darkened star to a relative | 9e-07 | 9 × 10⁻⁷ | yes |
| astrophysics/09-exoplanet-light-curves | the grid count over the planet’s disk to | 1e-06 | 10⁻⁶ | yes |
| astrophysics/10-galaxy-rotation-curves | speed squared to within a relative | 1e-9 | 10⁻⁹ | yes |
| astrophysics/10-galaxy-rotation-curves | shells outside the radius add less than | 1e-9 | 10⁻⁹ | yes |
| electromagnetism/01-electric-fields-and-potential | inside it: the largest difference is below | 1e-08 | 10⁻⁸ | no |
| electromagnetism/02-charged-particles-in-fields | The cyclotron frequency of the proton is | 9.5788e+07 | 9.5788 × 10⁷ | no |
| electromagnetism/02-charged-particles-in-fields | slow, and with the finest step the gap is | 3.2e-05 | 3.2 × 10⁻⁵ | no |
| electromagnetism/02-charged-particles-in-fields | of the pusher, … and … , to within | 1e-10 | 10⁻¹⁰ | no |
| electromagnetism/02-charged-particles-in-fields | The Boris energy has moved by less than | 1e-12 | 10⁻¹² | no |
| electromagnetism/02-charged-particles-in-fields | … to a relative difference below | 1e-08 | 10⁻⁸ | no |
| electromagnetism/02-charged-particles-in-fields | (masses 12.000 u and 13.003 u, with 1 u = | 1.66054e-27 | 1.66054 × 10⁻²⁷ | no |
| electromagnetism/03-faradays-law-and-induction | one of the 241 times the two agree to | 1.1e-07 | 1.1 × 10⁻⁷ | no |
| electromagnetism/03-faradays-law-and-induction | EMF, inside the chosen tolerance of | 1e-06 | 10⁻⁶ | no |
| electromagnetism/03-faradays-law-and-induction | . The three agree over the whole turn to | 1.8e-10 | 1.8 × 10⁻¹⁰ | no |
| electromagnetism/03-faradays-law-and-induction | the flux agree, to the chosen tolerance of | 1e-06 | 10⁻⁶ | no |
| electromagnetism/03-faradays-law-and-induction | row, and fall by orders of magnitude, from | 2.0e-02 | 0.020 | no |
| electromagnetism/03-faradays-law-and-induction | by orders of magnitude, from 2.0e-02 mV to | 6.6e-08 | 6.6 × 10⁻⁸ | no |
| electromagnetism/04-maxwells-equations-and-fdtd | grid’s dispersion relation to a relative | 1e-04 | 10⁻⁴ | yes |
| electromagnetism/04-maxwells-equations-and-fdtd | per wavelength the pulse is still up to | 7.2e-04 | 7.2 × 10⁻⁴ | no |
| electromagnetism/04-maxwells-equations-and-fdtd | agree with the Fresnel coefficients to | 2e-04 | 2 × 10⁻⁴ | yes |
| electromagnetism/04-maxwells-equations-and-fdtd | energies add up to the starting energy to | 4e-07 | 4 × 10⁻⁷ | yes |
| electromagnetism/04-maxwells-equations-and-fdtd | the highest mode of the grid to a relative | 3e-05 | 3 × 10⁻⁵ | yes |
| electromagnetism/04-maxwells-equations-and-fdtd | the discrete divergence of … stays below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/05-rlc-circuits-and-resonance | agrees with its closed form, the gap below | 1e-09 | 10⁻⁹ | yes |
| electromagnetism/05-rlc-circuits-and-resonance | with … , its relative gap below | 1e-09 | 10⁻⁹ | yes |
| electromagnetism/05-rlc-circuits-and-resonance | the argument of … , its gap below | 1e-06 | 10⁻⁶ | yes |
| electromagnetism/05-rlc-circuits-and-resonance | , each with a gap below | 1e-06 | 10⁻⁶ | yes |
| electromagnetism/06-waveguides-and-antenna-basics | agree with the closed form to a relative | 2e-04 | 2 × 10⁻⁴ | yes |
| electromagnetism/06-waveguides-and-antenna-basics | relation of the grid to a relative | 3e-04 | 3 × 10⁻⁴ | yes |
| electromagnetism/06-waveguides-and-antenna-basics | wavenumber with the continuum relation to | 8e-04 | 8 × 10⁻⁴ | yes |
| electromagnetism/06-waveguides-and-antenna-basics | measurement implies lies within a relative | 2e-03 | 0.002 | yes |
| electromagnetism/06-waveguides-and-antenna-basics | pattern of the half-wave dipole to | 8e-07 | 8 × 10⁻⁷ | yes |
| electromagnetism/06-waveguides-and-antenna-basics | the … pattern of the short dipole by | 3.2e-03 | 0.0032 | yes |
| electromagnetism/06-waveguides-and-antenna-basics | times the array factor differ by below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | with the closed-form array factor to below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | lies at the commanded angle to below | 1e-09 | 10⁻⁹ | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | at the closed-form directions to below | 1e-09 | 10⁻⁹ | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | to … mirrors the pattern to below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | is a pure translation in … to below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | … by the relative | 4.88e-05 | 4.88 × 10⁻⁵ | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | a lobe early; the remainder is below | 1e-08 | 10⁻⁸ | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | taper lies at the design level to below | 1e-06 | 10⁻⁶ | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | The ideal null is deep to round-off, below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | amplitudes agrees with … to below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/07-adaptive-phased-array-beam-steering | … to below | 1e-09 | 10⁻⁹ | yes |
| electromagnetism/08-rlc-circuit-measurements | with the root search to a relative below | 1e-9 | 10⁻⁹ | yes |
| electromagnetism/09-microwave-sparameter-lab | of … or of the loss in dB is below | 1e-12 | 10⁻¹² | yes |
| electromagnetism/09-microwave-sparameter-lab | coaxial files … is at most | 1.3e-03 | 0.0013 | yes |
| fluids/01-advection-and-diffusion | sets the step. The numerical diffusion is | 9.091e-04 | 9.091 × 10⁻⁴ | no |
| fluids/01-advection-and-diffusion | 9.091e-04 … , and the run measures | 1.0909e-02 | 0.010909 | no |
| fluids/01-advection-and-diffusion | the amplitude of the sine by less than | 1e-12 | 10⁻¹² | no |
| fluids/02-shock-waves-and-burgers-equation | stands still. The run measures a speed of | 0.0e+00 | 0.0 | no |
| fluids/03-finite-volume-methods-and-conservation-laws | ones included, closes its budget below | 1e-13 | 10⁻¹³ | no |
| fluids/04-shallow-water-equations | keeps every speed and the surface within | 1e-12 | 10⁻¹² | no |
| fluids/05-navier-stokes-fundamentals | field differs from the vortex by less than | 1e-12 | 10⁻¹² | no |
| fluids/05-navier-stokes-fundamentals | adds up to 1.6328; they differ by | 6e-08 | 6 × 10⁻⁸ | no |
| fluids/06-vortex-formation-and-flow-around-obstacles | has settled. The circulation stays below | 1e-12 | 10⁻¹² | no |
| fluids/07-particle-based-fluid-simulation | or lost. The momentum changes by less than | 1e-12 | 10⁻¹² | no |
| fluids/10-reconstructing-the-2025-kamchatka-tsunami | the surface and the velocity stay below | 1e-09 | 10⁻⁹ | yes |
| fluids/10-reconstructing-the-2025-kamchatka-tsunami | and the root-mean-square error is at most | 2.4e-03 | 0.0024 | yes |
| fluids/10-reconstructing-the-2025-kamchatka-tsunami | what leaves through the boundary to below | 1e-12 | 10⁻¹² | yes |
| lean/01-proving-what-the-simulation-showed | absolute value in the table is below | 1e-12 | 10⁻¹² | no |
| lean/01-proving-what-the-simulation-showed | difference over all 17 instants is below | 1e-12 | 10⁻¹² | no |
| lean/01-proving-what-the-simulation-showed | the largest relative difference is below | 1e-12 | 10⁻¹² | no |
| lean/03-what-symplectic-euler-conserves | (the relative change over the run is | 8e-16 | 8 × 10⁻¹⁶ | no |
| lean/06-a-proof-an-agent-proposed | predicate (the relative change is at most | 1e-09 | 10⁻⁹ | no |
| lean/06-a-proof-an-agent-proposed | energy, to a relative change of at most | 1e-9 | 10⁻⁹ | no |
| lean/06-a-proof-an-agent-proposed | energy, to a relative change of at most | 1e-9 | 10⁻⁹ | no |
| lean/06-a-proof-an-agent-proposed | make. The tools report a change below | 1e-12 | 10⁻¹² | no |
| lean/06-a-proof-an-agent-proposed | collision of the program lies within | 1e-10 | 10⁻¹⁰ | yes |
| materials/01-crystal-lattices-and-phonons | , a relative excess of | 2.5e-05 | 2.5 × 10⁻⁵ | no |
| materials/01-crystal-lattices-and-phonons | gap of the ring with equal masses is below | 1e-12 | 10⁻¹² | no |
| materials/01-crystal-lattices-and-phonons | monatomic one of half the spacing to below | 1e-12 | 10⁻¹² | no |
| materials/03-elasticity-and-deformation | clamp and agrees with it at two heights to | 1.0e-04 | 1.0 × 10⁻⁴ | yes |
| materials/03-elasticity-and-deformation | from the wall their values differ by | 4.8e-04 | 4.8 × 10⁻⁴ | no |
| materials/03-elasticity-and-deformation | 1.9286 mm, the same to a relative below | 1e-12 | 10⁻¹² | no |
| materials/03-elasticity-and-deformation | is the same, to a relative spread of below | 1e-12 | 10⁻¹² | no |
| materials/03-elasticity-and-deformation | two solutions agree to below | 1e-12 | 10⁻¹² | no |
| materials/04-defects-and-material-properties | … the vacancy fraction is … = | 9.1e-06 | 9.1 × 10⁻⁶ | no |
| materials/04-defects-and-material-properties | the vacancy diffuses with … = | 1.85e-06 | 1.85 × 10⁻⁶ | no |
| materials/04-defects-and-material-properties | … and the atoms with … = | 7.90e-12 | 7.90 × 10⁻¹² | no |
| materials/04-defects-and-material-properties | … , slower by a factor of | 2.3e+05 | 2.3 × 10⁵ | no |
| mechanics/01-kinematics-as-a-program | numbers at the height of the ball is | 1.8e-15 | 1.8 × 10⁻¹⁵ | no |
| mechanics/01-kinematics-as-a-program | m, and the smallest error of the table is | 3.7e-02 | 0.037 | no |
| mechanics/01-kinematics-as-a-program | error of the table is 3.7e-02 m, which is | 2.1e+13 | 2.1 × 10¹³ | no |
| mechanics/02-newtons-laws | simulation and the formula for … is | 1.1e-14 | 1.1 × 10⁻¹⁴ | no |
| mechanics/03-projectile-motion-with-drag | drag constant is … = | 1.06e-03 | 0.00106 | no |
| mechanics/03-projectile-motion-with-drag | is 1.16. The Reynolds number at launch is | 1.1e+05 | 1.1 × 10⁵ | no |
| mechanics/03-projectile-motion-with-drag | at the smallest step the two differ by | 6.2e-07 | 6.2 × 10⁻⁷ | no |
| mechanics/04-harmonic-oscillator | largest deviation of any ratio from it is | 4.4e-16 | 4.4 × 10⁻¹⁶ | no |
| mechanics/04-harmonic-oscillator | of an energy ratio from the factor is | 4.4e-16 | 4.4 × 10⁻¹⁶ | no |
| mechanics/05-numerical-integrators | Velocity Verlet has the energy back to | 6.1e-07 | 6.1 × 10⁻⁷ | no |
| mechanics/05-numerical-integrators | conserve their modified energies to about | 4e-15 | 4 × 10⁻¹⁵ | no |
| mechanics/06-energy-conservation | the one-term series is already within | 6.7e-06 | 6.7 × 10⁻⁶ | no |
| mechanics/06-energy-conservation | exact period, the second term takes it to | 1.3e-08 | 1.3 × 10⁻⁸ | no |
| mechanics/06-energy-conservation | order: the relative difference is at most | 3e-02 | 0.03 | no |
| mechanics/06-energy-conservation | table, and falls as the step falls, from - | -3.0e-02 | -0.030 | no |
| mechanics/06-energy-conservation | falls as the step falls, from -3.0e-02 to - | -7.4e-03 | -0.0074 | no |
| mechanics/06-energy-conservation | Verlet keeps the energy within a band of | 7e-04 | 7 × 10⁻⁴ | no |
| mechanics/06-energy-conservation | results: the smallest drift of the tables, | 1.5e-09 | 1.5 × 10⁻⁹ | no |
| mechanics/06-energy-conservation | smallest drift of the tables, 1.5e-09, is | 7e+06 | 7 × 10⁶ | no |
| mechanics/07-momentum-and-collisions | and the centre of mass against a bound of | 1e-12 | 10⁻¹² | no |
| mechanics/07-momentum-and-collisions | between the stretch and the oscillator is | 6.6e-08 | 6.6 × 10⁻⁸ | no |
| mechanics/07-momentum-and-collisions | rows differ from their mean by at most | 7e-05 | 7 × 10⁻⁵ | no |
| mechanics/11-gravitational-wave-strain | inspiral and the closed form agree to | 3e-08 | 3 × 10⁻⁸ | yes |
| mechanics/11-gravitational-wave-strain | and calls a combination undetermined below | 1e-04 | 10⁻⁴ | no |
| mechanics/12-inverse-physics-parameter-discovery | of the fit has a singular value of ratio | 3e-08 | 3 × 10⁻⁸ | no |
| mechanics/12-inverse-physics-parameter-discovery | identified: none, with a singular ratio of | 6e-09 | 6 × 10⁻⁹ | no |
| mechanics/12-inverse-physics-parameter-discovery | time, and the singular ratio of | 1.6e-05 | 1.6 × 10⁻⁵ | no |
| mechanics/13-double-pendulum-chaos | start in both regimes, but the drift is | 3e+05 | 3 × 10⁵ | no |
| mechanics/13-double-pendulum-chaos | estimates. The regular separation reaches | 7e-08 | 7 × 10⁻⁸ | no |
| mechanics/13-double-pendulum-chaos | of the motion itself: the starts began | 1e-08 | 10⁻⁸ | no |
| mechanics/14-lagrangian-mechanics | one: the largest relative difference is | 2e-07 | 2 × 10⁻⁷ | no |
| mechanics/14-lagrangian-mechanics | is the closed-form one, to a relative | 3e-07 | 3 × 10⁻⁷ | no |
| mechanics/14-lagrangian-mechanics | and with the forces, differ by at most | 2e-12 | 2 × 10⁻¹² | no |
| mechanics/14-lagrangian-mechanics | from it, and it changes by a relative | 2e-08 | 2 × 10⁻⁸ | no |
| mechanics/14-lagrangian-mechanics | the square of it, down to a step of about | 1e-03 | 0.001 | no |
| mechanics/15-hamiltonian-mechanics | momenta: the largest difference is below | 1e-12 | 10⁻¹² | no |
| mechanics/15-hamiltonian-mechanics | determinant of explicit Euler minus one is | 4.45e-02 | 0.0445 | no |
| mechanics/15-hamiltonian-mechanics | explicit Euler minus one is 4.45e-02 and | 1.11e+00 | 1.11 | no |
| mechanics/15-hamiltonian-mechanics | one is 4.45e-02 and 1.11e+00, against | 4.45e-02 | 0.0445 | no |
| mechanics/15-hamiltonian-mechanics | and 1.11e+00, against 4.45e-02 and | 1.11e+00 | 1.11 | no |
| mechanics/15-hamiltonian-mechanics | determinant differs from one by | 1e-02 | 0.01 | no |
| mechanics/15-hamiltonian-mechanics | methods. The Runge-Kutta area is within | 4e-05 | 4 × 10⁻⁵ | no |
| mechanics/15-hamiltonian-mechanics | of both modified energies are below | 1e-12 | 10⁻¹² | no |
| mechanics/16-resonance | included: the largest difference is | 8e-10 | 8 × 10⁻¹⁰ | no |
| mechanics/16-resonance | relative difference of the amplitude is | 4e-05 | 4 × 10⁻⁵ | no |
| mechanics/16-resonance | and the largest difference of the phase is | 3e-05 | 3 × 10⁻⁵ | no |
| mechanics/16-resonance | follows from it; they agree to a relative | 4e-05 | 4 × 10⁻⁵ | no |
| mechanics/17-many-body-gravitation | largest error of the relative position is | 3e-03 | 0.003 | no |
| mechanics/17-many-body-gravitation | in the units of the problem, to within | 1e-09 | 10⁻⁹ | yes |
| mechanics/17-many-body-gravitation | stand where the others started, to within | 1e-08 | 10⁻⁸ | yes |
| mechanics/17-many-body-gravitation | at its starting value, zero, to within | 6e-05 | 6 × 10⁻⁵ | no |
| mechanics/18-nonlinear-dynamics-and-bifurcations | over every rate and both sides, is below | 1e-06 | 10⁻⁶ | no |
| mechanics/18-nonlinear-dynamics-and-bifurcations | the cubic term, a relative difference of | 4e-03 | 0.004 | yes |
| mechanics/18-nonlinear-dynamics-and-bifurcations | along a line that crosses zero at … | 2e-05 | 2 × 10⁻⁵ | yes |
| mechanics/18-nonlinear-dynamics-and-bifurcations | linearised frequencies agree to a relative | 5e-05 | 5 × 10⁻⁵ | no |
| mechanics/19-rotational-motion | to the moment across the axis, is below | 1e-12 | 10⁻¹² | no |
| mechanics/19-rotational-motion | of the spin to the power 2.02, down to | 3e-03 | 0.003 | yes |
| mechanics/19-rotational-motion | form, with a relative difference below | 1e-06 | 10⁻⁶ | yes |
| mechanics/19-rotational-motion | metres, with a relative difference below | 1e-09 | 10⁻⁹ | yes |
| quantum/01-the-schrodinger-equation | change of the norm over the run is below | 1e-12 | 10⁻¹² | no |
| quantum/01-the-schrodinger-equation | and the predicted frequencies is below | 1e-09 | 10⁻⁹ | no |
| quantum/01-the-schrodinger-equation | change of the norm is still below | 1e-12 | 10⁻¹² | no |
| quantum/02-quantum-tunnelling | difference from the closed form is below | 1e-06 | 10⁻⁶ | no |
| quantum/02-quantum-tunnelling | and the largest … is below | 1e-06 | 10⁻⁶ | no |
| quantum/02-quantum-tunnelling | transmission falls from | 9.085e-05 | 9.085 × 10⁻⁵ | no |
| quantum/02-quantum-tunnelling | transmission falls from 9.085e-05 to | 1.170e-05 | 1.170 × 10⁻⁵ | no |
| quantum/02-quantum-tunnelling | 7.016 eV predicted; there … is below | 1e-06 | 10⁻⁶ | no |
| quantum/02-quantum-tunnelling | there … is below 1e-06 and below | 1e-06 | 10⁻⁶ | no |
| quantum/03-the-quantum-harmonic-oscillator | error of the explanation, for level three - | -3.13e-04 | -3.13 × 10⁻⁴ | no |
| quantum/03-the-quantum-harmonic-oscillator | the sine modes, with a relative gap below | 1e-10 | 10⁻¹⁰ | no |
| quantum/03-the-quantum-harmonic-oscillator | two errors are - | -1.91e-02 | -0.0191 | no |
| quantum/03-the-quantum-harmonic-oscillator | two errors are -1.91e-02 and - | -4.77e-03 | -0.00477 | no |
| quantum/03-the-quantum-harmonic-oscillator | -4.77e-03; the combination is off by only | 1.7e-05 | 1.7 × 10⁻⁵ | no |
| quantum/04-spin-and-stern-gerlach | electron. Its size along any axis is … , | 9.2848e-24 | 9.2848 × 10⁻²⁴ | no |
| quantum/06-open-quantum-systems | from the closed form over the run is below | 1e-12 | 10⁻¹² | no |
| quantum/06-open-quantum-systems | the fully mixed state … by below | 1e-12 | 10⁻¹² | no |
| quantum/08-atomic-spectroscopy | … to within | 1.6e-04 | 1.6 × 10⁻⁴ | yes |
| quantum/08-atomic-spectroscopy | for … and … , to better than | 1e-7 | 10⁻⁷ | yes |
| thermodynamics/06-heat-engines-and-thermodynamic-cycles | as … , to a residual of at most | 7.8e-07 | 7.8 × 10⁻⁷ | yes |
| thermodynamics/07-heat-conduction-and-diffusion | heat that left through its faces is below | 1e-12 | 10⁻¹² | yes |
| thermodynamics/07-heat-conduction-and-diffusion | from the steady sparse solve by below | 1e-09 | 10⁻⁹ | yes |
| thermodynamics/08-from-finite-differences-to-finite-elements | node and the five-point stencil is below | 1e-12 | 10⁻¹² | yes |
| thermodynamics/08-from-finite-differences-to-finite-elements | into the air differ by a relative below | 1e-10 | 10⁻¹⁰ | yes |
| thermodynamics/08-from-finite-differences-to-finite-elements | order 2.18, with a relative error of | 6.0e-06 | 6.0 × 10⁻⁶ | yes |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | equal the dies’ power to a relative below | 1e-10 | 10⁻¹⁰ | yes |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | junctions falls at the order 2.00 and is | 1.8e-03 | 0.0018 | yes |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | the hottest junction changes by only | 3.8e-04 | 3.8 × 10⁻⁴ | yes |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | solutions also closes, to a relative below | 1e-10 | 10⁻¹⁰ | no |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | while the cross-section changes by at most | 1.5e-03 | 0.0015 | yes |
| thermodynamics/09-thermal-engineering-of-an-ai-accelerator | conserves energy to a relative below | 1e-10 | 10⁻¹⁰ | yes |
| waves/01-the-wave-equation | error is below | 1e-12 | 10⁻¹² | no |
| waves/02-interference-and-resonance | point and every step of the run, is below | 1e-12 | 10⁻¹² | no |
| waves/02-interference-and-resonance | away from it the amplitude never exceeds | 4.0e-05 | 4.0 × 10⁻⁵ | no |
| waves/02-interference-and-resonance | agrees with the formula of the grid to | 2.6e-06 | 2.6 × 10⁻⁶ | no |
| waves/02-interference-and-resonance | the summed intensity and the formula is | 1.1e-07 | 1.1 × 10⁻⁷ | no |
| waves/03-sound-and-the-doppler-effect | the computed and the formula value is | 6.0e-11 | 6.0 × 10⁻¹¹ | no |
| waves/03-sound-and-the-doppler-effect | is 6.0e-11, inside the chosen tolerance of | 1e-04 | 10⁻⁴ | no |
| waves/04-refraction-and-snells-law | tolerance. The largest difference is below | 1e-07 | 10⁻⁷ | no |
| waves/04-refraction-and-snells-law | 1e-07 rad, inside the chosen tolerance of | 1e-06 | 10⁻⁶ | no |
| waves/04-refraction-and-snells-law | fraction departs from one by below | 1e-12 | 10⁻¹² | no |
| waves/04-refraction-and-snells-law | degrees from the normal, … is below | 1e-12 | 10⁻¹² | no |
| waves/05-polarisation-and-maluss-law | and then it lets through the fraction | 1e-03 | 0.001 | no |
| waves/05-polarisation-and-maluss-law | difference from the closed forms is below | 1e-12 | 10⁻¹² | no |
| waves/05-polarisation-and-maluss-law | of it. The largest difference is below | 1e-12 | 10⁻¹² | no |
| waves/05-polarisation-and-maluss-law | vector. The largest difference is below | 1e-12 | 10⁻¹² | no |
| waves/05-polarisation-and-maluss-law | . The largest difference is below | 1e-12 | 10⁻¹² | no |
| waves/06-diffraction-and-imaging | relative difference of the zeros is below | 1e-11 | 10⁻¹¹ | no |
| waves/06-diffraction-and-imaging | 1e-11, within the chosen tolerance of | 1e-09 | 10⁻⁹ | no |
| waves/06-diffraction-and-imaging | At the fourth order the intensity is below | 1e-6 | 10⁻⁶ | no |
| waves/06-diffraction-and-imaging | number of one tenth the departure is | 3e-04 | 3 × 10⁻⁴ | no |
| waves/07-inverse-optics | singular value of the scaled Jacobian is | 1.5e-02 | 0.015 | no |
| waves/07-inverse-optics | With the wavelength free it is below | 1e-8 | 10⁻⁸ | no |
| waves/07-inverse-optics | at a finite distance they differ, by | 7e-03 | 0.007 | no |
