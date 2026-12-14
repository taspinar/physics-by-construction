# Products history: Decision record: the simulator vertical slice (F138, 2026-11-04)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 147 to 230.
## Decision record: the simulator vertical slice (F138, 2026-11-04)

**Go.** The slice proves the contract on one protocol: the scripted
baseline and the replayed agent reach the same protocol through the same
guarded instrument, the evaluator's check recovers f0 within 0.05 % and Q
within 0.1 % of the closed form on the reference input, by both routes, the same seed gives
byte-identical exports, the recorded mode replays a declared sample and is
never a new experiment, and the safety envelope, the timeout, and the stop
hold with a fake driver that records every call. Later product features
build on it.

**Question 19, optional dependency packaging: one optional group per
product in `pyproject.toml`, locked in `uv.lock`.** The product's group is
`physics-lab`; it holds what the product's optional routes need beyond the
default environment, today the provider SDKs of a live agent run (OpenAI and,
since #615, Claude), and F140
adds the driver of its device there. The simulated and recorded routes and
the local interface need nothing beyond the default environment. The group
is pinned by the lock like every dependency, installed only by a learner
(`--extra physics-lab`), and never by the site build or CI: no command of
the workflow, its runner preparation, the scripts, or the checks installs
an optional group (`tests/unit/test_products_boundary.py`). Evidence: the
existing `openai` group of the agent lessons works the same way; an
extra adds no new tool, and `uv run --locked` without `--extra` leaves it
out. Rejected: a separate requirements file per product (a second lock
outside `uv.lock`) and dependency groups (not part of the package's
metadata, so a starter that installs `pbc` by its Git address could not ask
for them, while it can ask for `pbc[physics-lab]`, as the Physics Lab
starter's extra `live` does).

**Question 21, the frontend of the local products: one server-rendered
page from the standard library's `http.server`, bound to the loopback
interface.** No JavaScript, no framework, no build step, no new
dependency: the page shows the configuration, the progress (it reloads
itself while a run is going), the results with the report's figure, the
failures with what to do, a stop button, and the exported files.
`interface.App.handle` is tested without a socket, so no check starts a
server; `serve` refuses any address that is not loopback. Loopback alone does not
stop another page in the learner's browser from posting to the interface
(cross-site request forgery) or a foreign domain resolved to 127.0.0.1 from
reading it (DNS rebinding), and the interlock `circuit-confirmed` must be
the learner's own confirmation: so every request must name the interface's
loopback address and port in its Host header, and every POST must come from
the interface's own origin (Origin, or else Referer) and carry the random
token of the process that the page embeds in its forms; anything else is
refused and changes nothing (`tests/unit/test_physics_lab.py`). Evidence: the
interface needs nothing a learner must install, works offline, and is
about 500 lines. Rejected for now: a frontend framework or bundler (a
non-goal), and a notebook (the requirements ask for an application). The
design follows the frontend-design skill at its pinned revision: one bold
element, the execution-mode band, whose colour and sentence say whether
the result is a simulation or recorded data.

**Cost.** No model call, no network, no instrument, and no new package in
the default environment; the optional group adds no package beyond the
provider SDKs. A reference run takes about 1 to 2 s on the
maintainer's machine (19 time-domain integrations), the replayed agent run
under 1 s; the new tests take about 25 s together (the starter checks'
temporary repositories most of it), and the check `starters` about 4 s.
About 2,600 lines of code (the instrument contract, the product, the
starter check), 1,000 of tests, and the learner material.

**Limits.** The slice is one protocol; the transient and nonlinear
protocols, campaigns, invalid-measurement detection, and the capstone page
are F145's. The traces are placeholders of a scripted policy, not of a
model, so the slice shows the harness, the allowlist, and the replay, not a
model's behaviour. The simulated bench has ideal channels; the recorded
sample is synthetic, not measured; nothing here shows that a physical
circuit behaves so (F140). The at-pin check runs the pinned source with the
current environment's dependencies, so a pin bump that changes a dependency
is checked by the learner's own installation of the pinned lock. It also
runs the current tree's starter tests and trace against the pinned `src/`,
not the starter as it was at the pin: after a pin bump, a change to the
starter or its trace is tested against the older `pbc`, which can fail
spuriously or hide a difference from what a learner who copies the starter
at the pin receives. The starter cannot be installed outside the repository until its first pin
bump (made by Issue #610, 2026-11-23). The run takes its timestamps from the wall clock; only the results
are reproducible.

**The simplest viable implementation** is the one delivered: plain Python
over the existing harness, replay, evidence ledger, and RLC model, with
the standard library for the interface; no external measurement framework
(Bluesky and QCoDeS are F140's comparison).

