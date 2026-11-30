# System Discovery Lab

A local application that characterises an unknown system from a bounded
family of candidate structures: it chooses measurements, fits and ranks the
candidates, says which one is in the box, that the allowed measurements
cannot tell, or that none of them fits, and then scores the frozen answer
on experiments it never had.

F148 (Issue #642), part 1: the product on the simulator. The recorded track
(the published bench datasets) and the thermal transfer exercise follow in
parts 2a and 2b; the capstone page MD10, the reference workflow, the
rubric, the routes, and the starter in part 3. The rules, every constant,
scenario, control, and comparison are registered in advance:
`registration.md` is a byte copy of the plan's registration, frozen on
`main` by its digest, and a test holds the copy to it.

## Product brief

- **Who:** a learner who has finished the law-discovery path (MD1 to MD9)
  and wants to see when a program may name a structure, when it must say
  that it cannot tell, and when it must say that none of its candidates
  fits.
- **The family:** passive networks behind the declared series resistor
  R_s = 100 ohm, each measured at one declared port (transfer, driving
  point, or the amplitude port of an LED pair): a resistor (F0), an RC
  low-pass (F1), the series RLC (F2, and F2 at the driving point, F2dp), a
  lossless parallel tank (F3), two coupled resonators (F4), two RC networks
  that are equivalent at their terminals (F5a, F5b), and the LED pair with
  and without a series resistance (F6, F6'). Each is fitted only in the
  parameters its port identifies; the element values the port cannot fix
  are reported as not identified.
- **What it is not:** a reconstruction of arbitrary circuits, a discovery of
  laws, or a certified laboratory instrument. It is an educational and
  experimental tool.

## The four outcomes

1. **Decided:** one accepted candidate, every other rejected against it.
2. **Not distinguishable by the allowed measurements:** the remaining
   candidates reproduce one another over the whole allowed space (the
   structural measure Delta_struct), with both fits and the evidence; never
   a forced choice.
3. **Inconclusive within the budget:** the rule cannot decide with the
   readings left, with the number of readings that would (D(n)); with a
   nested pair, "the smaller member suffices; the larger is not excluded".
4. **Outside the family:** no candidate is accepted; the best member is
   frozen and scored, labelled "not accepted".

## Scientific acceptance criteria (as registered)

1. The withheld experiments (sines outside the development band, square
   waves; amplitudes above 1.6 V at the LED port) are never available to
   the candidate: its only tool is bounded to the development space and
   has no waveform argument, the development bench refuses a withheld
   setting before the instrument, and the evaluator's bench exists only
   after the frozen candidates are in the ledger. The trace shows that no
   withheld setting was probed.
2. Every prediction is scored by the evaluator with d^2 against the chi^2
   quantile at (1 - alpha)^(1/m), alpha = 0.0027, m the number of withheld
   settings.
3. The underdetermined case U1 (F5a at the driving point, candidates F2dp,
   F3, F5a, F5b) ends "not distinguishable" with a tie group holding F5a
   and F5b; the control C1 decides it with the internal node.
4. The controls' counts (at least 38 of 40 correct, at most 1 of 40 wrong;
   registration 10) are regression and scenario-acceptance criteria for
   these registered scenarios, not estimates of a general error rate. A
   failed control is kept and shown.

## Run it

From a clone of the repository, with the default environment (no optional
group, no model account, no network). The registered order is the
calibration first. The commands write to `results/`, which is yours and
never committed; the registered results as computed are committed in
`results/registered/`, with `results/registered/manifest.yaml` naming the
registration digest, the code identity, the provenance, and the SHA-256 of
each file, so you can compare your run with them (`discover`, `placeholder`,
and `replay` read the registered calibration there unless `--results`
names another directory):

```sh
uv run python -m pbc.products.discovery_lab calibrate   # results/calibration.json
uv run python -m pbc.products.discovery_lab controls    # results/controls.json
uv run python -m pbc.products.discovery_lab compare     # results/comparison.json
```

One session from an example, with its export (raw samples, `run.json`,
the evidence ledger, `report.md` with its figures, and the static view
`view.html`):

```sh
uv run python -m pbc.products.discovery_lab discover \
  products/discovery-lab/examples/u1.toml --out /tmp/u1
```

The agent route is shown only as the replay of a scripted placeholder (a
policy equal to the fixed strategy S1, through the same tool), never as a
model run:

```sh
uv run python -m pbc.products.discovery_lab replay --out /tmp/placeholder
```

## Limits

- Every scenario of part 1 is **simulated**: a simulated experiment on a
  deterministic model, not a measurement. Live support exists only for the
  series RLC (F2) and the LED pair (F6), as F140 and F145 measured them;
  every other member is simulation-only.
- The simulated benches run under the live envelope `live_envelope(100
  ohm)`, unchanged. For a sine into a passive network the current is at
  most the amplitude over R_s; for the square wave's steady state each
  bench reports the largest current it computed, and nothing is claimed
  for hardware.
- The split and the truth of a simulated scenario are in this repository:
  withheld from the candidate's tool, not secret from a reader of the
  source.
- The fits start from the registered start grid; where a fit misses its
  global minimum, the outcome is reported as computed (the plan,
  "Discoveries").
