# Latin Antique 1889: source and method

The historical Latin Antique page is printed p. 139, PDF page 145,
Internet Archive leaf 145. The native JP2 and institutional metadata are
retained in `reference/`; `font.json` records the source and rights evidence.

`rows.json` records reviewed transcriptions and preview coordinates. Selection
requires one segmented impression per transcribed character. `selections.json`
records the chosen sorts; `tracing.json` records the final native-pixel crops,
cleanup, target heights and bearings. Larger impressions take priority; smaller
ones supply additional letters. The Boston crops use uniform scales.
Differences between optical sizes remain visible. The Pacific and Chicago sources supply the comma and hyphen.
Project drawings supply the remaining punctuation.

The historical lowercase is retained, including dots and descenders. Measured
baselines preserve ascenders and descenders independently of the body height.

`companions.json` separates inferred letters and figures from observed crops.
Each companion records its construction. Explicit font-unit paths are sufficient
to repeat preparation without working notebooks. Spacing is new digital work.
The year in the name dates the specimen rather than a claimed first issue.

Use Python 3.12, the pinned repository dependencies and Potrace 1.16:

```sh
python scripts/trace_specimen.py latin-antique-1889 --output workspace/LatinAntique1889-Regular.otf
python scripts/fontrevival.py import latin-antique-1889 workspace/LatinAntique1889-Regular.otf
python scripts/fontrevival.py sizecheck latin-antique-1889
python scripts/fontrevival.py build latin-antique-1889
```

Normal release builds use the canonical `font.ttx`, not the tracing recipe.
Inspect source comparisons, the full inventory and words at several sizes.

## Measurements and reconstructed companions

Ordinary cap bodies provide the scale of each row. The measured baseline and
page slope preserve the position of lowercase descenders and the Q tail. The
exact row settings and selected native crops are retained for independent review.
Differences in width and contrast between metal sizes remain visible.

## Additional specimen impressions

`8VWYZbhjpqxz` follow the additional historical impressions listed in `font.json`.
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

Pacific Coast Blue Book p. 405 supplies original 10-point dollar, pound sterling and comma impressions. The first complete currency line and following Marie text give the design scale from 0 and E. The established dollar and comma advances are preserved.

## Chicago impressions

The Nonpareil “Full-point” on page 286 of the 1890 guide supplies
the hyphen. Its impression spans 31 by 12 pixels. Scale the stroke
to fit the existing 265-unit ink width with the centre at the level
of the adjoining lowercase. Retain the advance of 345 units.

On page 287 the Double Pica g in “Thought” stands 144 pixels high.
Compare its separate loops, narrow link and turned ear with the small
Boston impression. The Four-Line Pica setting “TINder 3” shows the
end of e, the shoulder of r and the short central bar of 3. Place
these contours at the existing ink widths, heights and baselines.
The tracing file gives the native pixel boxes for both pages.

The single quotation marks use their own project outlines. Their shapes are independent of the Pacific comma.
