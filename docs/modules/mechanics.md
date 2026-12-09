# `pbc.mechanics`

The mechanics course's models and integrators, and the experiments of its
lessons and of the lessons of other courses that reuse them (`experiments/`).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.mechanics`: Models and integrators of the mechanics course.
- `pbc.mechanics.analysis`: An analysis pipeline for a simulated problem: how far a thrown ball goes.
- `pbc.mechanics.bifurcation`: Attractors and bifurcations of two nonlinear mechanical systems.
- `pbc.mechanics.chaos`: The double pendulum, and the Lyapunov exponent as the measure of chaos.
- `pbc.mechanics.chirp`: The Newtonian-order chirp of two bodies that spiral together.
- `pbc.mechanics.damped_pendulum`: The damped pendulum: the model that the pendulum lab tests against a measured record.
- `pbc.mechanics.drag`: Drag: the force of a fluid on a body that moves through it, in the two models the mechanics course uses.
- `pbc.mechanics.dynamics`: Newton's second law as a first-order system, and a generic stepper.
- `pbc.mechanics.energy`: The energy of a simulated particle, and its drift as the diagnostic of a simulation.
- `pbc.mechanics.experiments`: The experiments of the mechanics lessons, one module per lesson.
- `pbc.mechanics.experiments.agent_experiment`: The experiment of the lesson "An agent runs an experiment".
- `pbc.mechanics.experiments.agent_proposed_proof`: The experiment of the lesson "A proof an agent proposed".
- `pbc.mechanics.experiments.agent_versus_non_agent_baselines`: The experiment of the lesson "The agent against methods without one".
- `pbc.mechanics.experiments.automated_analysis_pipelines`: The experiment of the lesson "Automated analysis pipelines".
- `pbc.mechanics.experiments.black_box_force_law`: The experiment of the lesson "Discovering a force law with controlled probes".
- `pbc.mechanics.experiments.checkable_reports_and_research_memory`: The experiment of the lesson "Independently checkable reports and research memory".
- `pbc.mechanics.experiments.chirp_law_proved`: The experiment of the lesson "The chirp law, proved".
- `pbc.mechanics.experiments.collision_momentum_proved`: The experiment of the lesson "Momentum in a collision, proved".
- `pbc.mechanics.experiments.counterexample_hunter`: The experiment of the lesson "A counterexample hunter".
- `pbc.mechanics.experiments.defining_scientific_quality`: The experiment of the lesson "Defining scientific quality".
- `pbc.mechanics.experiments.design_strategies`: The part of the experiment of lesson A4 (MD8) that compares four ways of choosing the readings under one budget (F147; `pbc.agents.strategy_lab`).
- `pbc.mechanics.experiments.discovering_conservation_laws`: The experiment of the lesson "Discovering conservation laws and invariants".
- `pbc.mechanics.experiments.discovering_differential_equations`: The experiment of the lesson "Discovering differential equations".
- `pbc.mechanics.experiments.discovering_gravity`: The experiment of the lesson "Discovering gravity from experiments".
- `pbc.mechanics.experiments.discovery_under_noise`: The experiment of the lesson "Scientific discovery under measurement noise".
- `pbc.mechanics.experiments.discrepancies_and_follow_up_experiments`: The experiment of the lesson "Discrepancies, ablations, and follow-up experiments".
- `pbc.mechanics.experiments.double_pendulum_chaos`: The experiment of the lesson "The double pendulum and chaos".
- `pbc.mechanics.experiments.energy_conservation`: The experiment of the lesson "Energy conservation".
- `pbc.mechanics.experiments.equations_from_noisy_trajectories`: The experiment of the lesson "Equations from noisy trajectories".
- `pbc.mechanics.experiments.experiment_specification`: The experiment of the lesson "From research question to experiment specification".
- `pbc.mechanics.experiments.experimental_design_agent`: The experiment of the lesson "An experimental design agent".
- `pbc.mechanics.experiments.failing_law`: The part of the experiment of lesson D11 (MD6) where a known law fails and is extended (F147; D3's outcome as an exercise of MD6).
- `pbc.mechanics.experiments.failure_analysis_and_reviewer_evaluation`: The experiment of the lesson "Failure analysis, reviewer evaluation, and regressions".
- `pbc.mechanics.experiments.from_question_to_research_plan`: The experiment of the lesson "From a question or publication to a research plan".
- `pbc.mechanics.experiments.generalisation_to_unseen_systems`: The experiment of the lesson "Generalisation to unseen physical systems".
- `pbc.mechanics.experiments.generating_and_selecting_research_ideas`: The experiment of the lesson "Generating and selecting research ideas".
- `pbc.mechanics.experiments.gravitational_wave_strain`: The experiment of the lesson "Gravitational-wave strain".
- `pbc.mechanics.experiments.hamiltonian_mechanics`: The experiment of the lesson "Hamiltonian mechanics".
- `pbc.mechanics.experiments.harmonic_oscillator`: The experiment of the lesson "The harmonic oscillator".
- `pbc.mechanics.experiments.hidden_variables`: The experiment of the lesson "Hidden forces and unobserved variables".
- `pbc.mechanics.experiments.home_opening`: The opening figure of the home page: a double pendulum, simulated, with the change of its energy as a second figure.
- `pbc.mechanics.experiments.independent_scoring_and_sealed_evaluation`: The experiment of the lesson "Independent scoring, sealed evaluation, and provenance".
- `pbc.mechanics.experiments.interactive_discovery_benchmarks`: The experiment of the lesson "An interactive discovery benchmark".
- `pbc.mechanics.experiments.interpretable_physics_explanations`: The experiment of the lesson "A prediction and its explanation".
- `pbc.mechanics.experiments.inverse_physics`: The experiment of the lesson "Inverse physics: discovering parameters".
- `pbc.mechanics.experiments.kepler_orbit`: The experiment of the lesson "The Kepler orbit".
- `pbc.mechanics.experiments.kinematics`: The experiment of the lesson "Kinematics as a program".
- `pbc.mechanics.experiments.lagrangian_mechanics`: The experiment of the lesson "Lagrangian mechanics".
- `pbc.mechanics.experiments.lean_exercises_on_your_machine`: The experiment of the lesson "Lean exercises on your machine".
- `pbc.mechanics.experiments.lesson_template`: The experiment of the lesson template, `docs/lesson-template.qmd`.
- `pbc.mechanics.experiments.literature_and_evidence_maps`: The experiment of the lesson "Literature, novelty assessment, and evidence maps".
- `pbc.mechanics.experiments.many_body_gravitation`: The experiment of the lesson "Many-body gravitation".
- `pbc.mechanics.experiments.modified_force_law`: The experiment of the lesson "Unlearning a familiar law: a modified force".
- `pbc.mechanics.experiments.momentum_and_collisions`: The experiment of the lesson "Momentum and collisions".
- `pbc.mechanics.experiments.multimodal_physics_reasoning`: The experiment of the lesson "Reading physics from pictures".
- `pbc.mechanics.experiments.newtons_laws`: The experiment of the lesson "Newton's laws".
- `pbc.mechanics.experiments.nonlinear_dynamics_and_bifurcations`: The experiment of the lesson "Nonlinear dynamics and bifurcations".
- `pbc.mechanics.experiments.numerical_integrators`: The experiment of the lesson "Numerical integrators".
- `pbc.mechanics.experiments.pendulum_measurements`: The experiment of the lesson "Pendulum measurements lab".
- `pbc.mechanics.experiments.prior_knowledge_in_discovery`: The experiment of the lesson "Full, partial, and no prior knowledge under one protocol".
- `pbc.mechanics.experiments.projectile_with_drag`: The experiment of the lesson "Projectile motion with drag".
- `pbc.mechanics.experiments.proving_what_the_simulation_showed`: The experiment of the lesson "Proving what the simulation showed".
- `pbc.mechanics.experiments.resonance`: The experiment of the lesson "Resonance".
- `pbc.mechanics.experiments.robustness_and_statistical_uncertainty`: The experiment of the lesson "Robustness and statistical uncertainty".
- `pbc.mechanics.experiments.rotational_motion`: The experiment of the lesson "Rotational motion, torque, and angular momentum".
- `pbc.mechanics.experiments.scientific_agent_testbench`: The experiment of the capstone "Scientific Agent Testbench" (AE7, F151).
- `pbc.mechanics.experiments.scientific_review`: The experiment of the lesson "Three reviewers".
- `pbc.mechanics.experiments.state_selection`: The part of the experiment of lesson D8 (MD4) that tests the choice of state variables (F147; `pbc.discovery.state_selection`).
- `pbc.mechanics.experiments.symbolic_regression`: The experiment of the lesson "Symbolic regression for physical laws".
- `pbc.mechanics.experiments.symplectic_euler_conserved_energy`: The experiment of the lesson "What symplectic Euler conserves".
- `pbc.mechanics.experiments.thermal_transfer`: The part of the experiment of lesson D12 (MD9) that carries a thermal law to held-out worlds of every level of transfer (F147; `pbc.discovery.thermal_transfer`).
- `pbc.mechanics.experiments.verifying_scientific_code`: The experiment of the lesson "Verifying scientific code".
- `pbc.mechanics.explorer`: The data of the integrator explorer, the interactive figure of the numerical-integrators lesson.
- `pbc.mechanics.hamiltonian`: Hamiltonian mechanics: phase space, the Legendre transform, and what a symplectic step preserves.
- `pbc.mechanics.integrators`: The integrators of the mechanics course, behind one stepping interface.
- `pbc.mechanics.kinematics`: Kinematics on a line: motion under an acceleration that is a known function of time.
- `pbc.mechanics.lagrangian`: Lagrangian mechanics: the equations of motion from one function.
- `pbc.mechanics.nbody`: Many bodies under their mutual gravity, in the plane.
- `pbc.mechanics.orbit`: Two bodies under their mutual gravity, and the orbit of one about the other.
- `pbc.mechanics.oscillator`: The harmonic oscillator: a particle pulled back to the origin by a force proportional to its displacement, F = -k x.
- `pbc.mechanics.particles`: Several particles that act on one another in pairs, on the stepping interface of one particle.
- `pbc.mechanics.pendulum`: The pendulum: a particle on a rigid, massless rod of fixed length, swinging in a vertical plane under its weight.
- `pbc.mechanics.projectile`: Projectile motion in a vertical plane: launch, flight until landing, and the range.
- `pbc.mechanics.resonance`: The damped, driven oscillator and its resonance curve.
- `pbc.mechanics.rigid_body`: Rigid bodies that turn: the inertia tensor, torque, angular momentum, and the heavy symmetric top.
<!-- end generated: modules -->
