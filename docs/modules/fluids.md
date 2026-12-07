# `pbc.fluids`

The fluids course's models and the experiments of its lessons, among them the
shared conservative finite-volume method and the shallow-water model of the
tsunami capstone.

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.fluids`: Models of the fluids course.
- `pbc.fluids.advection`: Advection and diffusion of a quantity u carried by a flow of constant speed a > 0 (lesson FL1), u_t + a u_x = nu u_xx, on a grid of spacing dx with steps dt.
- `pbc.fluids.boundary_layer`: The boundary layer on a flat plate: the laminar Blasius layer, the integral thicknesses, and the law of the wall of a turbulent layer.
- `pbc.fluids.burgers`: The inviscid Burgers equation u_t + (u^2 / 2)_x = 0 (lessons FL4 and FL9): the simplest conservation law whose waves steepen into shocks.
- `pbc.fluids.experiments`: The experiments of the fluids lessons, one module per lesson.
- `pbc.fluids.experiments.advection_and_diffusion`: The experiment of the lesson "Advection and diffusion: schemes, stability, and the diffusion a grid adds".
- `pbc.fluids.experiments.cylinder_wake_piv_lab`: The experiment of the lesson "Cylinder wake PIV lab".
- `pbc.fluids.experiments.finite_volume_methods_and_conservation_laws`: The experiment of the lesson "Finite-volume methods and conservation laws".
- `pbc.fluids.experiments.navier_stokes_fundamentals`: The experiment of the lesson "Navier-Stokes fundamentals: pressure, projection, and a solver checked".
- `pbc.fluids.experiments.particle_based_fluid_simulation`: The experiment of the lesson "Particle-based fluid simulation".
- `pbc.fluids.experiments.reconstructing_the_2025_kamchatka_tsunami`: The experiment of the lesson "Applied capstone: reconstructing the 2025 Kamchatka tsunami".
- `pbc.fluids.experiments.shallow_water_equations`: The experiment of the lesson "Shallow-water equations: still water and the dam break".
- `pbc.fluids.experiments.shock_waves_and_burgers_equation`: The experiment of the lesson "Shock waves and the Burgers equation".
- `pbc.fluids.experiments.turbulent_boundary_layer_measurements`: The experiment of the lesson "Turbulent boundary layer measurements lab".
- `pbc.fluids.experiments.vortex_formation_and_flow_around_obstacles`: The experiment of the lesson "Vortex formation and flow around obstacles".
- `pbc.fluids.finite_volume`: The conservative finite-volume method in one dimension: the interface that the Burgers and shallow-water lessons share (FL9, FL5, and the capstone FL10).
- `pbc.fluids.navier_stokes`: The incompressible Navier-Stokes equations in two dimensions (lesson FL2).
- `pbc.fluids.piv`: Vorticity from a measured velocity grid, and the tests of a vortex street (lesson FL7, the cylinder-wake PIV lab).
- `pbc.fluids.shallow_water`: The one-dimensional shallow-water equations (lesson FL5): water of depth h and depth-averaged velocity u over a bed of height b(x), h_t + (h u)_x = 0, (h u)_t + (h u^2 + g h^2 / 2)_x = -g h b_x.
- `pbc.fluids.sph`: Smoothed particle hydrodynamics in two dimensions (lesson FL6).
- `pbc.fluids.tsunami`: The two-dimensional shallow-water equations on a grid of cells (capstone FL10): the HLL flux and the hydrostatic reconstruction of FL5 (`pbc.fluids.shallow_water`) through the faces of a rectangular grid, in a plane or on a sphere.
- `pbc.fluids.tsunami_benchmarks`: Benchmarks of the two-dimensional shallow-water model of the capstone FL10 (`pbc.fluids.tsunami`) against exact solutions of linear long waves on a flat bed.
- `pbc.fluids.vortices`: Vortices and the flow around an obstacle (lesson FL3), on the solver of `pbc.fluids.navier_stokes`.
<!-- end generated: modules -->
