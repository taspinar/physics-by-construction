# Plan: labels that collide in nine figures (Issue #774)

Source: Issue #774, finding BR-V-04 of the F160 book read. Read at `main`
060e81b8, after #772 and #773 merged.

Skills: pbc-scientific-visualization, diagram-design@550fd66

Skills: none (no lesson's teaching changes: `pbc-physics-teaching` does not apply)

Visual deliverables: nine existing figures with labels moved, no new one.
Conceptual diagrams: `fig-oscillator-energy-ellipse`, `fig-plan-stages`,
`fig-bench-setup`, `fig-replay-check`. Scientific figures:
`fig-integrators-convergence`, `fig-noise-and-length`, `fig-tsunami-map`,
`fig-drawn-world`, `fig-routes`. Scientific validation: the plotted data,
limits, and scales compared before and after. Accessible fallback: the
captions and `fig-alt` texts, which describe no label's place and stay.

## Decisions

- One PNG serves every width and theme (the site has one, light, theme), so
  one layout is found for each figure and looked at on the page at 1280 and
  375 px, with both colour-scheme preferences of the browser.
- `reference_slope` puts the label of a falling line to the left of its
  middle; for a rising line nothing changes, so its other figures keep their
  bytes.
- The bench's wire is drawn in pieces that end at each part. The helper
  `state_box` stays as it is, since many diagrams use it.
- The map names each arrival contour once, in the open ocean: the automatic
  labels lay on each other in the Sea of Okhotsk. Its white labels get a dark
  casing.
- `label_collisions` of `pbc.figure_audit` measures collisions on the
  drawing, so that they cannot come back unseen in these figures.

## Steps

1. Baseline of the eight experiments; images before.
2. The nine figures; the collision check, with the old code as its control.
3. Comparison of outputs and plotted data; the other figures of
   `reference_slope` looked at.
4. Pages at both widths; images after.
5. Register row BR-V-04, closed with this pull request (#778); the register's
   README is in the supervisor's register step (#781). `./scripts/verify.sh
   --targeted`.
