# Roadmap history: the preamble
Copied unchanged from `docs/roadmap.md` at 953d714187cfc20ca937223f2beda2879960c095, lines 1 to 32.
# Roadmap

Project direction for Physics by Construction, derived from the approved
`docs/PROJECT_REQUIREMENTS.md` (approved 2026-10-06, re-approved on
2026-10-09 with the change request `docs/changes/physics-next-phase.md`,
on 2026-10-12 with the change request
`docs/changes/final-curriculum.md`, on 2026-10-15 with the change
request `docs/changes/pbc-planning-change-four-workstreams.md`, on
2026-10-17 with the change request
`docs/changes/scientific-atelier-atlas.md`, on 2026-10-19 with the
change request `docs/changes/risk-proportionate-workflow.md`, on
2026-10-30 with the change request
`docs/changes/site-navigation-and-atlas.md`, on 2026-11-01 with
the change request `docs/changes/part-b-scientific-products-and-research.md`,
on 2026-11-04 with the change request
`docs/changes/textbook-layer.md`, and on 2026-11-13 with the change
request `docs/changes/teaching-by-construction.md`)
and consistent with `docs/architecture.md` and ADRs 001 to 023.

Keep this high-level. GitHub Issues are the actionable backlog and the source
of truth for a feature once its Issue exists. Each feature below has a stable
ID; `./scripts/create-feature-issue.sh <ID>` copies its block into an Issue.
Detailed implementation plans are written just in time under `.agents/plans/`
when a feature becomes active, not here.

This roadmap does not choose which feature is active. It records dependencies;
the human picks the next feature among those whose dependencies are done.
Review the later-phase features against the current architecture before
starting them.

*Note of the owner's decision of 2026-11-15 (https://github.com/taspinar/physics-by-construction/issues/543#issuecomment-6902942907).* Every statement in this roadmap that bounds the lesson count, a full run, or the `build` timeout at 110 lessons, or measures a full run against a projection to 110 lessons, is superseded history wherever it stands, with or without a note beside it: the limit is 127 lessons, the complete planned curriculum, with the one `build` job's timeout at 150 minutes (requirements question 23, Issue #543; `docs/release-readiness.md`, "Capacity at 109 lessons: the timeout raised to 150 minutes"). Same-machine lesson shards (F113) stay paused, a possible next step, and incremental `main` (ADR 017) is not approved. Those statements stay as the record of their day: among them the ADR 014 bullet of "Architecture decisions of this change cycle", the bound of #278, the criteria of F61 and F113, the capacity gate of Phase 9, the option "Keep the cap at 110", and the outcomes of wave C0 and of the Capacity row.

