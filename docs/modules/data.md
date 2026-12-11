# `pbc.data`

Real datasets as declared inputs ([ADR
007](../decisions/007-real-datasets-as-declared-inputs.md)): the card schema
and the dataset check, the readers, the analysis core of the measured-data
labs, the reference figure of each spiked dataset (`reference/`), and the
packager of a measured dataset. The datasets and their decisions are listed in
[`docs/datasets/README.md`](../datasets/README.md).

One line per module, from the first sentence of its docstring, written by
`uv run python -m pbc.authoring.modules --write`; see [the index](README.md).

<!-- generated: modules -->
- `pbc.data`: Real datasets as declared inputs (ADR 007).
- `pbc.data.adapters`: The readers' results as `Series`, with the artifact type of their source.
- `pbc.data.calibration`: Calibration and mask handling for measured arrays.
- `pbc.data.card`: The dataset card: schema, loading, and validation (ADR 007, decision 2).
- `pbc.data.check`: The dataset check: cards, committed samples, caps, rights, checksums, tests, reference modules, and the generated lists of the READMEs.
- `pbc.data.comparison`: The data of the waveform comparator, a browser component of the labs.
- `pbc.data.figure_provenance`: The provenance of a figure of a dataset, off its chart area (F172, Issue #524; rolled out by F173, Issue #531).
- `pbc.data.fit`: Curve fitting with the diagnostics that say whether the result means anything.
- `pbc.data.flume`: Reader for the surface-elevation CSV files of the Aalborg submerged-bar flume.
- `pbc.data.flume_analysis`: An analysis pipeline for a measured problem: waves over a submerged bar.
- `pbc.data.flume_stages`: The flume analysis of the lesson "Automated analysis pipelines" as the stages of a resumable pipeline (F153, lesson RR4; `pbc.evidence.resumable`).
- `pbc.data.gwinjection`: Injection into off-source noise: the control for the chirp fit of the lab.
- `pbc.data.gwosc`: Reader for the plain-text strain product of GWOSC (gzip, one value per line).
- `pbc.data.gwstrain`: Processing of the GW150914 strain for the gravitational-wave lab.
- `pbc.data.inverse`: Inverse problems: recover parameters, say how sure, say when a fit is not evidence.
- `pbc.data.pipeline`: Analysis pipelines: parameter sweeps, repeated results, and a report that is compared with a committed expectation.
- `pbc.data.plotting`: Science-first plotting helpers and the figure conventions they enforce.
- `pbc.data.publish`: Package a measured dataset for an archive and for the repository (F145 part 3, Issue #614).
- `pbc.data.reference`: Reference figures of the feasibility spikes (F50).
- `pbc.data.reference.__main__`: `python -m pbc.data.reference <dataset> [--data-dir DIR] [--out FILE]`.
- `pbc.data.reference.aalborg_flume`: Submerged-bar wave flume: measured surface elevation against three CFD models.
- `pbc.data.reference.ad3_bench_2026_11`: The owner's bench sessions of 2026-11-25 and 2026-11-26 (F145 part 3, Issue #614): 27 live campaigns on the series RLC circuit of the F140 pilot and 2 on a red LED pair, measured with an Analog Discovery 3.
- `pbc.data.reference.ad3_blind_discovery_2026_12`: The two live blind runs of the System Discovery Lab (Issue #644, part 3; Issue #699): one hidden box each, measured with an Analog Discovery 3.
- `pbc.data.reference.ad3_led_v2_2026_12`: The three live LED campaigns of 2026-12-08, version 2 of the amplitude response (Issue #633; declared under Issue #644, part 3): two red LED pairs measured with an Analog Discovery 3.
- `pbc.data.reference.ad3_rlc_coil_followup`: The coil-loss follow-up's bench session of 2026-11-28 (F155 part 2b, Issue #619).
- `pbc.data.reference.ad3_rlc_pilot`: The F140 pilot: a series RLC circuit measured with an Analog Discovery 3.
- `pbc.data.reference.bayreuth_rlc`: Bayreuth RLC circuit: measured impedance and a fit of C parallel to (R + jwL).
- `pbc.data.reference.cobe_firas`: COBE FIRAS, the CMB monopole spectrum: the measured spectrum, a blackbody, and the residuals of Fixsen et al. (1996), Table 4.
- `pbc.data.reference.cylinder_wake`: Shang and Tu cylinder-wake PIV: vorticity, mean flow, and shedding frequency.
- `pbc.data.reference.dwd_soil`: DWD Potsdam soil temperature: the thermal diffusivity of the soil from the annual and the daily temperature wave.
- `pbc.data.reference.grazing_flow_hwa`: Grazing-flow benchmark (TU Delft, Zenodo 15044105): hot-wire profiles of a turbulent boundary layer over a solid wall and over two porous inserts.
- `pbc.data.reference.gw150914`: GW150914: whitened strain, spectrogram, and the chirp mass the signal implies.
- `pbc.data.reference.kamchatka_tsunami`: The inputs of the 2025 Kamchatka tsunami capstone (FL10): DART bottom-pressure records, the USGS finite-fault model, and the ETOPO 2022 bathymetry.
- `pbc.data.reference.lycopodium`: Lycopodium spores: the dark ring of the diffraction halo at two wavelengths, against the spore diameters measured under the microscope.
- `pbc.data.reference.munich_bell`: Munich event-ready Bell test: the CHSH correlators of the run of 15 April 2016.
- `pbc.data.reference.nist_numisheet`: NIST Numisheet 2020 DP980: a tension, compression, tension test of a sheet steel.
- `pbc.data.reference.npl_sparameters`: NPL on-wafer attenuators: transmission, reflection, passivity, and cross-check.
- `pbc.data.reference.ost_hotwire`: Ost, de Paula and Möller hot-wire cylinder wakes: the Strouhal number.
- `pbc.data.reference.sdss_balmer`: SDSS spectrum of a starburst galaxy: the Balmer series and the Rydberg constant.
- `pbc.data.reference.sparc_rotmod`: SPARC rotation curves: the measured curve against mass models with a halo.
- `pbc.data.reference.srm660c`: NIST SRM 660c (LaB6): Bragg peaks of the certification data, the lattice parameter by a Nelson-Riley extrapolation, and the same analysis of NIST's own model pattern.
- `pbc.data.reference.tess_wasp18`: TESS WASP-18, sector 29: the measured light curve and a fitted transit model.
- `pbc.data.reference.trackpy_bulk_water`: trackpy-examples `bulk_water`: tracked 1 µm spheres and their diffusion.
- `pbc.data.reference.tudelft_boundary_layer`: TU Delft turbulent boundary layer: mean velocity and Reynolds stresses by PIV and PTV at four free-stream speeds, against the laminar (Blasius) boundary layer and the law of the wall.
- `pbc.data.reference.xu_pendulum`: Xu et al. damped pendulum: the period against amplitude and against length.
- `pbc.data.registry`: What the cards decide: the reference modules and the generated dataset lists.
- `pbc.data.reports`: The reports of the lesson on analysis pipelines and their expectations.
- `pbc.data.series`: A measured or modelled series that remembers what was done to it.
- `pbc.data.status`: The figure status that follows from the type of an artifact (ADR 007).
- `pbc.data.touchstone`: Minimal reader for two-port Touchstone (`.s2p`) files in RI, MA, or DB format.
- `pbc.data.tracking`: Particle tracking in video microscopy with NumPy and SciPy alone.
- `pbc.data.uncertainty`: Noise and uncertainty: what the data say about their own scatter.
<!-- end generated: modules -->
