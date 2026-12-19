# Atlanta 1889: source and method

The historical Atlanta page is printed p. 187, PDF page 193,
Internet Archive leaf 193. Retain the native JP2 and institutional metadata;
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
python scripts/trace_specimen.py atlanta-1889 --output workspace/Atlanta1889-Regular.otf
python scripts/fontrevival.py import atlanta-1889 workspace/Atlanta1889-Regular.otf
python scripts/fontrevival.py sizecheck atlanta-1889
python scripts/fontrevival.py build atlanta-1889
```

Normal release builds use the canonical `font.ttx`, not this tracing recipe.
Inspect the source comparison, full inventory and words at several sizes.

Optional selection review uses `requirements-display.txt` and the local `select.py` wrapper. It writes candidate crops to a working directory only; inspect them before changing the final tracing recipe. The committed native crops and explicit companion paths remain sufficient for preparation.

## Additional specimen impressions

`3679W` follow the additional historical impressions listed in `font.json`.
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

Use CHORUS 16 and VOICE on printed page 121 for the figure 1 and capital V. The flag on 1 rises from the left. The two arms of V share a long baseline serif.

Cincinnati Type Foundry, Three-Line Nonpareil Atlanta, printed page 121, CHORUS 16. The 51 by 137 pixel impression is fitted to a width of 262 units with the earlier advance. The long rising flag begins at about 620 units and the stem is centred near 173. Reduce its horizontal extent from 128 to 99 units in line with the stems of 8. Retain the asymmetrical foot and its tapered ends.

Cincinnati Type Foundry, Three-Line Nonpareil Atlanta, printed page 121, VOICE. The 198 by 137 pixel impression is fitted to a width of 932 units with the earlier advance. The left and right strokes pass near 327 and 694 at half height. Equalize the printed spans of 132 and 132 units to about 100 against A. Keep the wide straight foot with two pointed ends.

The O in VOICE is plain. The example in SON has a central dot. The plain O remains the default.

The original binary image, caption and body labels are identified in
`reference/cincinnati-1888.json`. The crop recipe in `tracing.json`
retains the observed silhouette. The final contours follow the measured
centre lines, terminal directions and extent of the print. They have
been redrawn at the weight of the larger display letters in the master.
The source proof labels these measured drawings as redrawn. The same
paths appear in `companions.json` for preparation and in `glyphs/` for
the regular build. The advances and character assignments are unchanged.
The paired words are in `specimens/cincinnati-1888-review.pdf`.
