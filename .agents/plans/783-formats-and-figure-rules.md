# Plan: number formats, data figures on a phone, figure conventions (Issue #783, batch C0)

Source: Issue #783 and its rows of `docs/reviews/f160-register/register.csv`.
Read at `main` a4efaa6c. Written by the implementing session; no planner ran.

**Level 3**, by triggers: the shown text of published claims changes (a
number's format, never its content), and two assertions follow renamed
recorded numbers.

Skills: pbc-scientific-visualization
Skills: none (`pbc-physics-teaching`: no lesson's teaching changes)

Visual deliverables: two existing scientific figures redrawn, `fig-peaks`
(several panels) and `fig-extrapolation` (one panel) of
`site/lessons/materials/06-xray-diffraction-lab/index.qmd`. Scientific validation:
every series, error bar, limit and scale compared before and after.
Accessible fallback: the captions, and the alt text of `fig-peaks`, which now
names the pairs of panels as they stand.

## Decisions

- **The record keeps e-notation, the page does not show it.** All 3,185
  inline numbers are read as `result["name"]`, so the rule of
  `pbc.number_format` applies there (`Experiment.__getitem__`) and no lesson
  is edited for it. `results.json` stays readable by a program; the check of
  the experiment against its page applies the same rule before it compares.
- **A plain decimal where it keeps the digits** (exponents from minus three
  to minus one, and small positive ones), a power of ten otherwise. Unicode
  superscripts, since an inline value cannot stand in math; the text fonts
  hold them.
- Quarto shows the `repr` of an inline value, which writes a no-break space
  as an escape: `InlineText` keeps it, and the built-site check reports an
  escape on a page.
- **Negative zero** is dropped where a number or a table cell is formatted.
- **Ranges and whole counts** are recorded as one text (`Experiment.range`,
  `Experiment.share`), so the page and the checks read them as any number.
- **Data figures**: `data_panels` and `legend_below` in
  `pbc.data.plotting`, drawn in the figure language; `check_figure` and
  `check_roles` read a legend of the figure as they read one of a panel, and
  report an entry with two meanings. Both sample figures are of one lesson,
  so one lab page changes.
- **Legend and credit**: the tight crop of the saved PNG moved a figure
  legend down over the painted credit line, seen on the rendered page only.
  `paint_credit` now holds such a legend where the layout put it; a test
  reads the places while the PNG is written. The outputs of the two other
  modules with both a credit and a figure legend are byte-identical.
- **Exact and computed**: the rule takes the form most figures have already
  (the exact result in the first colour).

## Steps

1. Count the defects in the executed pages of `main` (the verified base).
2. The rule, its use in `Experiment`, tables and checks; the lessons with a
   range or a coarse digit.
3. The two figures and the shared helpers; the data compared.
4. The rules in `docs/authoring.md`; the register, its README, and the list
   of changed numbers.
5. Single-page renders, images at both widths, unit and lesson tests. The
   full `./scripts/verify.sh` is not run by the session (the Issue).

## Left to later batches

- C1 to C5: the other data figures (FLUIDS-G8, MAT-G5) and the labels, axes
  and colours of the older figures (BR-V-02, BR-V-05, BR-V-06).
- C5: "All 8 of the 8 records" and its like in
  agents-llm/12, 17 and 27 and mechanics/26, with `Experiment.share`.
- The scope text of a claim keeps `1e-12`: it quotes the program's settings.
