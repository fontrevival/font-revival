# Victoria 1889: source and method

The historical Victoria page is printed p. 186, PDF page 192,
Internet Archive leaf 192. Retain the native JP2 and institutional metadata;
`font.json` records the source and public-domain evidence.

`rows.json` records visually inspected transcriptions and preview coordinates.
The final `tracing.json` records native-pixel crop rectangles, thresholds,
cleanup, target heights and bearings. Larger impressions have priority; smaller
ones provide missing sorts. Scaling is uniform within each row, retaining
observed proportions. The Q tail is measured below its neighbours' baseline.
Point-size-specific features are not interpreted as a complete alternate set.

`companions.json` separates all inferred and newly drawn glyphs from the crops.
Its explicit font-unit paths are sufficient to repeat preparation without the
working notebooks. Lowercase aliases the capitals. Spacing is new digital work.
The year in the name dates the specimen rather than a claimed first issue.

Use Python 3.12, the pinned repository dependencies and Potrace 1.16:

```sh
python scripts/trace_specimen.py victoria-1889 --output workspace/Victoria1889-Regular.otf
python scripts/fontrevival.py import victoria-1889 workspace/Victoria1889-Regular.otf
python scripts/fontrevival.py sizecheck victoria-1889
python scripts/fontrevival.py build victoria-1889
```

Normal release builds use the canonical `font.ttx`, not this tracing recipe.
Inspect the source comparison, full inventory and words at several sizes.

Optional selection review uses `requirements-display.txt` and the local `select.py` wrapper. It writes candidate crops to a working directory only; inspect them before changing the final tracing recipe. The committed native crops and explicit companion paths remain sufficient for preparation.

## Additional specimen impressions

`379Y` follow the additional historical impressions listed in `font.json`.
Their native crops, row transcriptions, cap-body scale anchors, baseline positions
and cleanup are recorded in `tracing.json`. Each crop uses a uniform scale;
small optical-size differences remain visible. These forms replace companion
drawings or coarser traces. The corresponding entries are removed from
`companions.json`; editable final paths are in `glyphs/`. Normal builds apply
those paths over `font.ttx`.

Digital advances are retained except where the source-proportioned outline
needs additional sidebearings, as recorded per glyph. Compare the retained
source crops with `../specimens/source-review.pdf` and the revision with
`../specimens/specimen-restoration-review.pdf`.

## Cincinnati Type Foundry, 1888

Replace the inferred J, V and Z with forms from JOURNEYINGS, LOVES and GAZETTEER on printed page 120.

Cincinnati Type Foundry, Nonpareil Victoria, printed page 120, JOURNEYINGS. The 28 by 34 pixel impression is fitted to a width of 451 units with the earlier advance. The small impression locates the flared head, the right stem near 400 and the raised hook on the left. The printed stem spans roughly 9 pixels of the 28 pixel crop. The fitted stem measures 87 units, between the weights of I and H. The bowl uses the depth and weight of U.

Cincinnati Type Foundry, Three-Line Nonpareil Victoria, printed page 120, LOVES. The 138 by 137 pixel impression is fitted to a width of 655 units with the earlier advance. Both diagonal strokes carry nearly equal weight. At the middle of the impression they lie near 224 and 490 units. The flared foot runs continuously between both upturned ends. The cross section of the diagonals is reduced from about 124 to 90 units at the weight of A.

Cincinnati Type Foundry, Pica Victoria, printed page 120, GAZETTEER. The 74 by 84 pixel impression is fitted to a width of 614 units with the earlier advance. The diagonal follows the printed line through 355 at half height. A descending wedge at the left end and an ascending wedge on the right distinguish the terminals. The bars reduce from about 126 units on the Pica impression to 81 in the display E.

The O in LOVES and BOYS has a central dot. The larger O in SOLD confirms the plain O used in this font. The round second E in SERIES is another variant.

The original binary image, caption and body labels are identified in
`reference/cincinnati-1888.json`. The crop recipe in `tracing.json`
retains the observed silhouette. The final contours follow the measured
centre lines, terminal directions and extent of the print. They have
been redrawn at the weight of the larger display letters in the master.
The source proof labels these measured drawings as redrawn. The same
paths appear in `companions.json` for preparation and in `glyphs/` for
the regular build. The advances and character assignments are unchanged.
The paired words are in `specimens/cincinnati-1888-review.pdf`.
