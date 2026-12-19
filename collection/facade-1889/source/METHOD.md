# Facade 1889: source and method

The historical Facade page is printed p. 191, PDF page 197,
Internet Archive leaf 197. The native JP2 and institutional metadata are
retained in `reference/`; `font.json` records the source and rights evidence.

`rows.json` records reviewed transcriptions and preview coordinates. Selection
requires one segmented impression per transcribed character. `selections.json`
records the chosen sorts; `tracing.json` records the final native-pixel crops,
cleanup, target heights and bearings. Larger impressions take priority; smaller
ones supply additional letters. All scaling within an impression is uniform.
Differences between optical sizes remain visible. The tiny punctuation samples
are excluded; punctuation comes from explicit MIT project drawings.

Lowercase input aliases the capitals; the consulted page supplies capitals only.

`companions.json` separates inferred letters and figures from observed crops.
Each companion records its construction. Explicit font-unit paths are sufficient
to repeat preparation without working notebooks. Spacing is new digital work.
The year in the name dates the specimen rather than a claimed first issue.

Use Python 3.12, the pinned repository dependencies and Potrace 1.16:

```sh
python scripts/trace_specimen.py facade-1889 --output workspace/Facade1889-Regular.otf
python scripts/fontrevival.py import facade-1889 workspace/Facade1889-Regular.otf
python scripts/fontrevival.py sizecheck facade-1889
python scripts/fontrevival.py build facade-1889
```

Normal release builds use the canonical `font.ttx`, not the tracing recipe.
Inspect source comparisons, the full inventory and words at several sizes.

## Additional specimen impressions

`4` follow the additional historical impressions listed in `font.json`.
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

Fit the capital K to REMARKABLE on printed page 112. The curved upper arm ends above the cap line with a blunt vertical edge.

Cincinnati Type Foundry, Double Great Primer Facade, printed page 112, REMARKABLE. The 125 by 273 pixel impression is fitted to a width of 311 units with the earlier advance. The upright is centred near 80 units. The top arm climbs in a curve to a blunt end above the cap line. The stem is reduced from about 48 units to 41 to agree with I and H. The lower leg follows the printed diagonal through 213 at a height of 227.

The original binary image, caption and body labels are identified in
`reference/cincinnati-1888.json`. The crop recipe in `tracing.json`
retains the observed silhouette. The final contours follow the measured
centre lines, terminal directions and extent of the print. They have
been redrawn at the weight of the larger display letters in the master.
The source proof labels these measured drawings as redrawn. The same
paths appear in `companions.json` for preparation and in `glyphs/` for
the regular build. The advances and character assignments are unchanged.
The paired words are in `specimens/cincinnati-1888-review.pdf`.
