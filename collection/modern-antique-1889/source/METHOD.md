# Modern Antique 1889: source and method

The historical Modern Antique page is printed p. 141, PDF page 147,
Internet Archive leaf 147. The native JP2 and institutional metadata are
retained in `reference/`; `font.json` records the source and rights evidence.

`rows.json` records reviewed transcriptions and preview coordinates. Selection
requires one segmented impression per transcribed character. `selections.json`
records the chosen sorts; `tracing.json` records the final native-pixel crops,
cleanup, target heights and bearings. Larger impressions take priority; smaller
ones supply additional letters. All scaling within an impression is uniform.
Differences between optical sizes remain visible. The tiny punctuation samples
are excluded; punctuation comes from explicit MIT project drawings.

The historical lowercase is retained, including dots and descenders. Measured
baselines preserve ascenders and descenders independently of the body height.

`companions.json` separates inferred letters and figures from observed crops.
Each companion records its construction. Explicit font-unit paths are sufficient
to repeat preparation without working notebooks. Spacing is new digital work.
The year in the name dates the specimen rather than a claimed first issue.

Use Python 3.12, the pinned repository dependencies and Potrace 1.16:

```sh
python scripts/trace_specimen.py modern-antique-1889 --output workspace/ModernAntique1889-Regular.otf
python scripts/fontrevival.py import modern-antique-1889 workspace/ModernAntique1889-Regular.otf
python scripts/fontrevival.py sizecheck modern-antique-1889
python scripts/fontrevival.py build modern-antique-1889
```

Normal release builds use the canonical `font.ttx`, not the tracing recipe.
Inspect source comparisons, the full inventory and words at several sizes.

## Measurements and reconstructed companions

Ordinary cap bodies provide the scale of each row. The measured baseline and
page slope preserve the position of lowercase descenders and the Q tail. The
exact row settings and selected native crops are retained for independent review.
Differences in width and contrast between metal sizes remain visible.

The original crop for `Q` are retained as evidence, but its coarse
small-size outline is replaced by an explicit drawing. Each entry in
`companions.json` explains its construction. Source comparisons label these
letters and figures as redrawn. Missing letters are inferred separately.

## Additional specimen impressions

`79` follow the additional historical impressions listed in `font.json`.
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

## Lindsay observations

`0`, `3` and `p` follow matching impressions from Lindsay archive leaf 155. Each crop uses a single scale measured from its nearby lining figures or capitals. The measured width of `3` requires a wider advance. The other two advances are retained. The archive leaf also prints `J` in a small text body and uses joined `ff` and `fl` ligatures. The existing `J` and `f` drawings remain pending a clearer or independent impression.

## Cincinnati source, American Type Founders Company Collective Specimen pp. 468–469

The 1896 display pages name Cincinnati Type Foundry as the original
manufacturer. The 48-point E, N and T from p. 468 align with the same nominal
size in the Boston specimen of 1889 and the American Type Founders Company Desk Book of 1898, p. 244.
The Desk Book lists the stock under branches 1 and 11.

Original J, Q, Z and f replace the earlier companion drawings. Collective
pp. 468–469 furnish J and f. Desk Book p. 245 gives the more open letter Q,
and Pacific p. 402 gives a finer, larger Z which retains both sharp serifs.
The four impressions use their adjacent letters as scale and baseline
anchors. Outlines retain the source proportions. Advance
widths allow 35 units at each side.

## The lowercase z in Prize

Palmer & Rey set “Prize Composition by Harrison” in Long Primer Modern
Antique in 1884 (PDF page 82). The same words appear in 1887 on printed
page 70. The earlier impression has clearer separation where the rising
serif meets the foot. The later one confirms the tips of both serifs.

The 1884 crop is 28 by 38 pixels after the quarter turn. A counterclockwise
correction of 0.60 degrees levels the line for measurement. At a grey
threshold of 113, the two bars lie near rows 4.2 and 32.5. The outer
edges span columns 3.3 to 24.5. A scale of 485 / 28.3 gives a width of
363 units. At half height the diagonal runs from about 173 to 284. This
threshold keeps the neighbouring i close to the stem weight in the digital
font. A darker rendering would thicken the printed i by a quarter. The top bar is lighter than the lower one and the lower right
serif reaches higher than the depth of its upper left counterpart.

The trace in `tracing.json` provides the source silhouette. The final
`glyphs/z.json` fits level bars and straight sides to the measured edges,
with short curves at the inside joins. Both side bearings and the original
advance were checked in Prize and jazz. The inferred letters remaining
in this family are j and q.
