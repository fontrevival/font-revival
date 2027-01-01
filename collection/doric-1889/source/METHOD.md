# Doric 1889

The family takes its name from the Boston and Central Type Foundries specimen of 1889. Printed page 138 is archive leaf 144. The earlier MacKellar impressions establish that the design circulated by 1876. They do not identify its original designer.

## Reading the type

The Boston display sizes establish the capitals, figures and lowercase. The original line readings and selections are in `rows.json` and `selections.json`. The native impressions and institutional records are in `../reference`. The cut of g on page 75 of the 1897 Government Printing Office book has a flat lower terminal and a high ear. The Pacific Coast specimen supplies y. MacKellar’s 1885 impression on page 214 supplies P, W, p and w. The letters in these settings retain differences between metal sizes.

The eight-point Doric on page 69 of the 1897 Job Division book names MacKellar, Smiths & Jordan. Compare the round counters, the angled leg of R and the wide terminals of W with the Brevier line “GULLIBLENESS” and its text in the editions of 1876, 1878 and 1885. The Job Division shows both cases and all ten figures. Its Z and z show the depth of the serif brackets and the slope of the diagonal. For X use the larger “EXCITING” on page 248 of the Compact Book. For x use “Extension” on page 411 of the Pacific Coast book. The advances of all four letters are unchanged.

## Marks and fractions

Page 126 of the 1876 Handy Book gives three examples of the exclamation mark in “Police! Stop Thief! Fire!” and the looped ampersand in “Burr & Brier”. On page 214 of the 1878 book the comma follows SPOUTS, the hyphen joins Eaves-Dropping, and the apostrophe is in Mosquito’s. Compare each with the 1885 reprint. The dollar sign comes from the Boston price in “Influence versus Worth $75”. The semicolon is in “others” on page 89 of the 1904 Job Room book. The Pacific Coast page gives the long dash between Bar and Wrought.

The 1890 Chicago guide prints the quarter and half on page 251. The Pacific Coast book prints three-quarters on page 410 and seven-eighths on page 411. In the 1906 American Line book, use the printed number 700 on archive leaf 648. The upper examples on the page belong to Ionic. The lower group headed “Doric Fractions” gives all nine forms together. The first line has separated diagonals, repeated figures and open counters in 4 and 8. Fit the strokes to the repeated impressions and keep the diagonal clear at both ends. These nine characters share a single width. The remaining project marks and digital spaces are recorded in `companions.json`.

## Measurement and builds

`doric.json` gives the selected boxes, line readings, tilt and adjustments for version 1.006. Boxes address the original page in pixels. The upper left corner is the origin, and the right and lower coordinates are exclusive. Measure the baseline from ordinary letters, excluding descenders. For Z use the nearby end of the capital line. The separate run of figures sits beyond a wide gap in the page. For fractions measure the axis through the centres of the nine impressions.

`tracing.json` supplies the comparison traces. Each new pen path in `glyphs` levels the line and follows its observed edges. The fraction rule in `sizing.json` checks the common body. The canonical master in `font.ttx` keeps the original glyph order and appends the five new fractions. Normal builds apply the editable glyphs over that master. The earlier restoration review in the specimens directory records an intermediate state.

Run the following in the collection with the pinned dependencies.

```sh
python scripts/fontrevival.py sizecheck doric-1889
python scripts/fontrevival.py build doric-1889
```

Compare the complete inventory and the scan pairs in `../specimens/source-review.pdf`. For a separate comparison of the original thresholds use Potrace 1.16 and `python scripts/trace_specimen.py doric-1889 --output workspace/Doric-comparison.otf`. That comparison omits the later pen edits.
