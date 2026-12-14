# Products history: The System Discovery Lab: the second live blind run (Issue #699, 2026-12-08)
Copied unchanged from `docs/products.md` at 3cf4ca64ae1d4960b8ff76484c6d4050af313c0f, lines 1936 to 1965.
## The System Discovery Lab: the second live blind run, series RLC boxes only (Issue #699, 2026-12-08)

The one registered attempt of Issue #644 drew the LED pair; both scenarios
ended "outside the family", and its blind result, "no type named", stands.
Issue #699 registers a second, separate experiment, conceived after that
outcome was known: the plan (`.agents/plans/699-blind-rlc-second-run.md`)
with its registration, the byte copy
`products/discovery-lab/registration-699.md`, and
`pbc.products.discovery_lab.blind_rlc`. It uses the registration of Issue
#644 as revised on 2026-12-08 by reference and changes none of it. The lot
draws one of RLC-1 to RLC-6 (1/6 each). What is judged was fixed before the
lot: whether blind-transfer accepts F2, and then whether the fitted f0
lies within 0.80 to 1.20 times the drawn configuration's nominal f0 and Q
within 0.25 to 1.10 times its Q_nom; the result is "agrees", "values not
in agreement", "wrong", or "no decision", and blind-amplitude is reported
as B.8 (b) of Issue #644 judges it. `blind.run` takes the registration it
runs under (`blind.Under`; the default keeps Issue #644's session, export,
and report unchanged), and every `blind-` command takes `--registration
644` or `--registration 699`, with no default. The command lines quoted in
`products/discovery-lab/registration-644.md` (`blind-lot --note PATH`,
`blind-session ...`, `blind-reveal --session DIR --note PATH`) therefore no
longer run as written: they now need `--registration 644`, and without it
they exit with a usage error. This is a deviation from the registered text
of Issue #644, which stays byte-unchanged; the run it registers is
reproduced with `--registration 644`, under the same rules. There is no
default so that no lot is drawn, and no session or reveal is run, under a
registration nobody chose. No envelope, limit, rule, or
registration of Issue #644, F148, F145, or F155 changes. The run, the
reveal, and the dataset of both runs are later steps.

