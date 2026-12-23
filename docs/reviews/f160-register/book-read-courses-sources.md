# Sources of the thirteen changed statements of batch BR-A

Thirteen rows of the book read (#772) change a statement about physics or
evidence. Each is given here with its text now, its source, and, where the
source is a computed value, that value as the page shows it. Read on
2026-12-23 on the branch of #772; line numbers are of that day. Every place
is an `index.qmd` below `site/lessons/`, named by its lesson directory. The
quotations are verbatim, with `[...]` where text is left out and line breaks
removed.

## Computed values

Three rows rest on values that the source text holds only as inline results.
They were read from the pages rendered with this command, run in `site/` for
each of the three lessons:

```bash
uv run quarto render lessons/<lesson directory>/index.qmd
```

The rendering executes the lesson's code. The built pages are not committed;
the same command, or the site artifact of CI, shows the values again.

### BR-R1-06: `mechanics/11-gravitational-wave-strain`

Rendered from lines 186 to 188: "The separation in the last column ends near
423 km, while the horizon of a black hole of the total mass has a radius of
192 km." The ratio is 2.2. The table above that sentence, as rendered:

| time (s) | frequency, integrated orbit (Hz) | frequency, closed form (Hz) | separation (km) |
|---|---|---|---|
| 0.000 | 35.0 | 35.0 | 894 |
| 0.095 | 45.4 | 45.4 | 751 |
| 0.171 | 83.0 | 83.0 | 502 |
| 0.181 | 107.6 | 107.6 | 423 |

The values are `last-separation` and `horizon` in
`src/pbc/mechanics/experiments/gravitational_wave_strain.py`.

- Now, lines 73-74: "the separation comes down to about twice the horizon
  radius of a black hole of the total mass."
- Now, lines 590-592: "the integration of the example stops with the
  separation at about twice the horizon radius, already too close for a
  Newtonian orbit to be trusted."

### BR-R1-08: `mechanics/04-harmonic-oscillator`

Source: `mechanics/05-numerical-integrators`, the table
`long-run-energy-bands` (lines 693-697), a thousand periods at 32 steps per
period, as rendered:

| method | lowest energy / initial | highest energy / initial | energy / initial at the end | largest state error (m) | calls |
|---|---|---|---|---|---|
| symplectic Euler | 0.91060 | 1.10886 | 0.91071 | 2.053 | 32000 |
| velocity Verlet | 0.99036 | 1.00000 | 0.99588 | 2.000 | 64000 |
| Runge-Kutta 4 | 0.97497 | 1.00000 | 0.97497 | 0.077 | 128000 |

The thousand periods of 32 steps are 32000 steps, so velocity Verlet as run
takes two evaluations per step. Lines 699-700: "The symplectic methods are
still within their bands, which are no wider after a thousand periods than
after one."

- Now, lines 560-561: "The next lesson keeps the energy in a fixed band for a
  thousand periods, with a few dozen steps per period." The earlier clause
  about an equal cost per step is gone.

### BR-R4-01: `astrophysics/09-exoplanet-light-curves`

Rendered from line 337: "strongly correlated: $a$ with $b$ -0.98". The value
is `corr-a-b` in `src/pbc/astrophysics/experiments/exoplanet_light_curves.py`.
A negative correlation means that a smaller $a$ goes with a larger $b$, the
direction of the sentence. Lines 175-176 say the same: "a smaller orbit and a
larger impact parameter give nearly the same dip."

- Now, lines 414-415: "a smaller orbit and a larger impact parameter make
  nearly the same dip."

## Statements with a source in the text

### BR-R1-07: `mechanics/18-nonlinear-dynamics-and-bifurcations`

- Now, lines 458-460: "in contrast with the free oscillator without friction,
  whose amplitude was whatever it started with, and with the driven one, whose
  steady amplitude an outside force sets."
- Source, `mechanics/16-resonance`, lines 137-140: the steady amplitude is
  $A(\Omega) = (F_0/m)/\sqrt{(\omega_0^2 - \Omega^2)^2 + 4\gamma^2\Omega^2}$,
  which holds the force, the frequencies, and the damping, and no initial
  value.

### BR-R1-15: `mechanics/06-energy-conservation`

- Now, line 51: "A pendulum clock and a swing are pendulums of this kind."
- Source for leaving out the escapement,
  `mechanics/18-nonlinear-dynamics-and-bifurcations`, lines 207-209: "a small
  motion is pumped up, a large one is damped. A bowed string and the
  escapement of a clock behave this way."

### BR-R2-10: `thermodynamics/04-ising-model-and-phase-transitions`

- Now, lines 88-92: "The weight is quoted here, not derived. The equal chances
  of every microstate in the entropy lesson hold for an isolated system. A
  lattice that exchanges energy with surroundings at the temperature $T$ has
  this weight instead, and for the kinetic energy of a disc it is the
  exponential of the kinetic-theory lesson."
- Source, `thermodynamics/03-entropy-from-ensembles`, line 67: "Every
  microstate of a macrostate is equally likely."
- Source, `thermodynamics/02-kinetic-theory-of-gases`, lines 114-116:
  $h(v_x) \propto \exp(-m v_x^2 / (2 k_B T))$ for each component.
- Not in a lesson: the word "isolated". It is the standard condition of equal
  chances in statistical mechanics; the entropy lesson does not name it, and
  the bridge says that the weight is quoted.

### BR-R3-01: `electromagnetism/03-faradays-law-and-induction`

- Now, lines 370-371: "The loops are open, or have a resistance so large that
  the current is negligible."
- Source, the same lesson, lines 66-67: "The voltage is computed for an open
  loop, or one with a very large resistance."

### BR-R3-03: `electromagnetism/06-waveguides-and-antenna-basics`

- Now, lines 375-378: "twenty cells across the width, half a wavelength of the
  transverse sine, lower the cut-off of the grid slightly"
- Source, the same lesson, line 143: "a field $E_y \propto \sin(\pi x/a)$ that
  does not depend on $y$", which is half a wavelength over the width $a$; and
  line 304: "The guide's width and length, twenty cells across". The code sets
  `ACROSS = 20`, the cells across the width, in
  `src/pbc/electromagnetism/experiments/waveguides_and_antenna_basics.py`.

### BR-R3-04: `fluids/10-reconstructing-the-2025-kamchatka-tsunami`

- Now, lines 213-215: "In the advection lesson this numerical diffusion
  smeared a front over a width that grew as the square root of the time, and
  so of the number of cells crossed."
- Source, `fluids/01-advection-and-diffusion`, lines 392-393: "the width of
  the smeared front, $\sqrt{\nu_{\text{num}} t}$". At a constant speed the
  number of cells crossed grows in proportion to the time.

### BR-R3-06: `electromagnetism/02-charged-particles-in-fields` and `fluids/07-particle-based-fluid-simulation`

- Now, the first, lines 133-136: "The pusher keeps the position at whole steps
  and the velocity half a step later, a staggered form called leapfrog.
  Without a magnetic field it gives the same positions as the velocity Verlet
  of the numerical integrators lesson, which keeps both at whole steps."
- Now, the second, lines 159-161: "The velocity Verlet of the mechanics
  lessons keeps angular momentum exactly when the forces depend on the
  positions alone"
- Source, `mechanics/05-numerical-integrators`, lines 145-151:
  $x_{n+1} = x_n + v_n\,\Delta t + \tfrac12 a_n\,\Delta t^2$ and
  $v_{n+1} = v_n + \tfrac12(a_n + a_{n+1})\,\Delta t$, both at whole steps.
  With $v_{n+1/2} = v_n + \tfrac12 a_n\,\Delta t$ these become
  $x_{n+1} = x_n + v_{n+1/2}\,\Delta t$ and
  $v_{n+3/2} = v_{n+1/2} + a_{n+1}\,\Delta t$, the staggered form.
- Source, `mechanics/17-many-body-gravitation`, lines 161-162: "Velocity
  Verlet is a half kick, a drift, and a half kick, so it keeps $L$ the same
  way." `mechanics/08-kepler-orbit`, lines 368-369, for one body: "The angular
  momentum is conserved **exactly** at every step, for every step size, for
  any central force." Both derivations are for central or pair forces along
  the line between the bodies. The condition of the second sentence, "when the
  forces depend on the positions alone", is unchanged from the base; the row
  changed the name of the method only.

### BR-R3-07: `fluids/05-navier-stokes-fundamentals`

- Now, lines 204-206: "Without viscosity, central differences of advection
  taken with a single forward step are unstable for every step, as the
  advection lesson showed, and a small viscosity allows only small steps."
- Source, `fluids/01-advection-and-diffusion`, lines 178-180: "The central
  scheme is stable for $C^2 \le 2r \le 1$: [...] Without diffusion it grows
  for every $C > 0$". With $C = a\,\Delta t/\Delta x$ and
  $r = \nu\,\Delta t/\Delta x^2$, $C^2 \le 2r$ reads
  $\Delta t \le 2\nu/a^2$: the smaller the viscosity, the smaller the step.

### BR-R3-16: `fluids/08-turbulent-boundary-layer-measurements`

- Now, lines 55-56: "the equations of the course reduce to one ordinary
  differential equation that predicts it."
- Source, the same lesson, lines 114-121: "the boundary-layer equations become
  the **Blasius equation** [...] It is solved by shooting", that is,
  $f''' + \tfrac12 f f'' = 0$, solved numerically.

### BR-R4-10: `quantum/08-atomic-spectroscopy`

- Now, lines 178-180: "The cause is the expansion of space while the light is
  on its way, the subject of the cosmic expansion lesson; at the small $z$ of
  this galaxy it can be read as a speed of recession."
- Now, the caption at line 75: "all shifted to the red by the same factor",
  and the opening question, lines 62-64: "when every line of a distant galaxy
  arrives shifted to the red, how can one tell the shift from the atom?"
- Source, `astrophysics/06-cosmic-expansion`, lines 46-48: "The shift is not a
  Doppler shift of galaxies flying through space: space itself stretches while
  the light is on its way, and the light's wavelength stretches with it."
- "Small": the page's rendered value (line 413) is $z_0 = 0.0149937$.

## The tolerance of the kinetic-theory lesson (BR-R2-22)

Not one of the thirteen, and named because the scripts report it as a
trigger. The tolerance is still 4 standard errors.

- Now, `thermodynamics/02-kinetic-theory-of-gases`, lines 155-161: "agreement
  within $4$ standard errors, the tolerance chosen in the random-walks lesson.
  As there, with six independent runs whose values are close to Gaussian, chance
  alone exceeds it in about one case in a hundred. New here is that five points
  are tested at once: that rate is the rate of one point, not of the whole
  check, and the five fractions come from the same runs, so they are not
  independent of each other."
- Source, `thermodynamics/01-random-walks-and-diffusion`, lines 153-155: "A
  result agrees with the prediction within $4$ standard errors if the
  difference is at most $4$ times the standard error. Four is a chosen
  tolerance, not a law, and with only six runs the standard error is itself
  uncertain, so the discrepancy follows a Student $t$ distribution with five
  degrees of freedom: chance alone exceeds four standard errors in about one
  case in a hundred."
- The rate computed: the two-sided probability beyond 4 for Student t with five
  degrees of freedom is 0.0103. The lesson gives no rate for the five points
  together, since none was computed.
