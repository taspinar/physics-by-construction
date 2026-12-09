# `pbc.electromagnetism`

The electromagnetism course's models and the experiments of its lessons, among
them the capstone pages of the Part B products, which run the product code of
`pbc.products` on committed samples.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.electromagnetism`: Models of the electromagnetism course: the fields of charges, the motion of charged particles in given fields, and induction, each checked against its analytic solution.
- `pbc.electromagnetism.antennas`: The far field of a thin wire antenna, built by superposition of short current elements.
- `pbc.electromagnetism.arrays`: A finite linear phased array: the complex array factor of its elements, steered by their phases, with a null toward an interferer, and the effect of quantised phase shifters, channel errors, the frequency, and the element pattern.
- `pbc.electromagnetism.campaign`: Adaptive and resumable measurement campaigns on the frequency-response protocol of F138 (lesson SA6, F143).
- `pbc.electromagnetism.circuits`: The series RLC circuit: its transient in time and its response in frequency.
- `pbc.electromagnetism.experiments`: The experiments of the electromagnetism lessons, one module per lesson.
- `pbc.electromagnetism.experiments.adaptive_phased_array_beam_steering`: The experiment of the lesson "Applied capstone: adaptive phased-array beam steering".
- `pbc.electromagnetism.experiments.autonomous_physics_lab`: The experiment of the capstone "Autonomous Physics Lab" (SA9, F145).
- `pbc.electromagnetism.experiments.charged_particles_in_fields`: The experiment of the lesson "Charged particles in electric and magnetic fields".
- `pbc.electromagnetism.experiments.electric_fields_and_potential`: The experiment of the lesson "Electric fields, superposition, and the potential".
- `pbc.electromagnetism.experiments.faradays_law_and_induction`: The experiment of the lesson "Faraday's law and induction".
- `pbc.electromagnetism.experiments.maxwells_equations_and_fdtd`: The experiment of the lesson "Maxwell's equations and FDTD".
- `pbc.electromagnetism.experiments.measurement_campaigns`: The experiment of the lesson "Running adaptive and resumable measurement campaigns".
- `pbc.electromagnetism.experiments.measurement_quality`: The experiment of the lesson "Measurement quality and multimodal observations".
- `pbc.electromagnetism.experiments.microwave_sparameter_lab`: The experiment of the lesson "Microwave S-parameter lab".
- `pbc.electromagnetism.experiments.rlc_circuit_measurements`: The experiment of the lesson "RLC circuit measurements".
- `pbc.electromagnetism.experiments.rlc_circuits_and_resonance`: The experiment of the lesson "RLC circuits and resonance".
- `pbc.electromagnetism.experiments.scientific_research_workspace`: The experiment of the capstone "Scientific Research Workspace" (RR8, F155).
- `pbc.electromagnetism.experiments.simulators_and_instruments`: The experiment of the lesson "Connecting simulators and instruments".
- `pbc.electromagnetism.experiments.system_discovery_lab`: The experiment of the capstone "System Discovery Lab" (MD10, F148).
- `pbc.electromagnetism.experiments.waveguides_and_antenna_basics`: The experiment of the lesson "Waveguides and antenna basics".
- `pbc.electromagnetism.fdtd`: Maxwell's equations in time on a grid: the finite-difference time-domain (FDTD) scheme of Yee.
- `pbc.electromagnetism.fields`: The electric field of point charges: Coulomb's law, superposition, the potential, the dipole, and the flux through a sphere.
- `pbc.electromagnetism.induction`: Magnetic flux through a loop and the electromotive force around it.
- `pbc.electromagnetism.led_pair`: Two LEDs of one colour in anti-parallel behind a series resistor: the bounded nonlinear circuit of the Autonomous Physics Lab (F145).
- `pbc.electromagnetism.loudspeaker`: The electrical impedance of a moving-coil loudspeaker near its mechanical resonance: the standard lumped model (Issue #691).
- `pbc.electromagnetism.measurement`: Measurement quality of a sampled sinusoid (F142, the lesson "Measurement quality and multimodal observations").
- `pbc.electromagnetism.motion`: A charged particle in given electric and magnetic fields: the Lorentz force, the Boris pusher, and the closed forms it is compared with.
- `pbc.electromagnetism.needle`: A compass needle in a uniform magnetic field, filmed (F142, the generated clips of the lesson "Measurement quality and multimodal observations").
- `pbc.electromagnetism.networks`: Small linear networks behind a series resistor, as rational transfer functions: the members of the System Discovery Lab's bounded family (F148) and the out-of-family ladder.
- `pbc.electromagnetism.observations`: Interpretations of a picture, typed by how certain they are (F142, the lesson "Measurement quality and multimodal observations").
- `pbc.electromagnetism.pilot_record`: The record of the physical pilot of the Autonomous Physics Lab, as the capstone SA9 shows it: the declared dataset `ad3-rlc-pilot` replayed by the recorded adapter, and its capacitor sweep drawn against the closed form of the parts' labels.
- `pbc.electromagnetism.two_port`: Two-ports described by scattering parameters, and a lumped attenuator.
- `pbc.electromagnetism.waveguides`: Modes of a hollow rectangular waveguide with perfectly conducting walls.
<!-- end generated: modules -->
