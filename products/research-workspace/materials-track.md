# The optional materials track (a design)

**Optional.** An extension of the capstone RR8, not one of its outcomes:
criterion 5 of F155 (requirements decision 26 as amended, R5). Nothing of
it is built. The core criteria of the capstone (both tracks end to end,
the typed discrepancies, the claims with their evidence statuses) never
depend on it. It is implemented only when the owner schedules F110 (the
extension lesson R5, "Agent-driven materials discovery") or asks for it.

## The example question

Which of a small, declared set of model crystals is best for a material
that is stiff, light, insulating, and stable at its operating temperature?
Every property is computed with the materials course's own models, never
looked up and never taken from an agent's answer:

| Property | Model | Course lesson and module |
|---|---|---|
| The speed of sound, a sqrt(K/m) of the chain | the harmonic chain and its dispersion | MAT1, `pbc.materials.phonons` |
| The band gap | the alternating tight-binding chain | MAT2, `pbc.materials.bands` |
| The stiffness of a bar | finite elements | MAT3, `pbc.materials.elasticity` |
| The vacancy fraction at the operating temperature | the equilibrium of vacancies | MAT4, `pbc.materials.defects` |

## The constraints, recomputed for every candidate

Each is explicit and physical, declared with its threshold before any
candidate is ranked:

- the band gap at least a stated value (insulating);
- the vacancy fraction at the operating temperature at most a stated value
  (stable);
- a positive, finite stiffness (a solid);
- the objectives, stiffness per mass and speed of sound, both maximised
  with no weighting assumed: the recomputed Pareto front, not a score.

## The comparison

An agent proposes a ranking of the candidates (recorded once, replayed from
its fixture at `products/research-workspace/fixtures/`, as every agent
session of the workspace). The workspace recomputes every constraint and
the Pareto front for every candidate and shows the agent's ranking beside
them. A candidate the agent ranks first that fails a recomputed constraint
is shown as such; an agreement of the ranking with the front is evidence
about this set and these models only.

## Its lesson and its place

R5 (F110), if it exists, is reused and linked; otherwise the track stays
this design. R5 would be a lesson beyond the site's limit of 127 lessons
and needs the owner's decision on that limit first. The capstone page RR8
names this track once, as optional, under "Explore and extend".
