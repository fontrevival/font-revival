# Lightface Celtic 1889

## Reading the MacKellar impressions

Page 148 of the Printers’ Handy Book of 1876 gives Lightface Celtic in both cases. Compare the R and T in the Pica “RECONSTRUCTORS” with the same letters of “IRRITATING” on page 234 of the Compact Book of 1892. The strong stems, wide bowls and low join of R distinguish these letters from the narrow Celtic No. 2 on the next page. The MacKellar examples predate and complement the Boston witness. The family name retains the Boston date.

The Compact Book supplies two impressions of R, T and N and two examples of g in “Nightly Song”. Their repetitions help separate the shape of the type from uneven edges in the scans. The revised F, G, N, R, T, g, h and s follow these twelve-point impressions. The level bar on T, the straight uprights in N, the small turns of R and s and the round descent of g are particularly clear.

The original selection and tracing records describe the base master. The editable Bézier revisions in `source/glyphs` retain its advances and sidebearings. Each entry in `source/mackellar.json` records the impression, the line tilt in pixels down per pixel right, the compensating rotation in degrees counterclockwise and the bounds retained from the master. Pixel boxes have an upper-left origin and exclude the last two coordinates. The review crops in `tracing.json` show the original paper at these positions. Only the drawings are upright.

## Base master and comparison sources

The base master preserves the complete uppercase and lowercase of the labelled
**twelve-point** Light-face Celtic cut, with its ten figures, period, comma,
hyphen and right apostrophe. The only new companion is an empty word space.
The date suffix refers to the 1889 Boston specimen. The designer is unidentified. The Boston and Central specimen
names the type. The GPO document specimen prints the attribution “American.”
The 1896 American Type Founders Company collective specimen labels the design Lightface Celtic No. 40.

The original native scans and institutional metadata are retained in
`reference/`. Printed pages were read from the visible footers. Provider labels
for the 1897 scan can disagree. `selection.json` identifies every selected
character and exact crop. `source-inventories.json` records source-local
coverage, keeping differently named and differently sized samples separate.

The census impressions provide larger matching letters and all figures. The
1897 alphabet supplies complete twelve-point forms missing from the census
sample. Selected job-room and document impressions improve clarity or supply
punctuation. Boston and the American Type Founders Company remain comparison and provenance witnesses. The
larger 1896 scan is more heavily printed and is not the preferred outline source.

`tracing.json` reproduces the outlines with the shared Potrace 1.16 preparation
tool. Local paper illumination is normalised with radius 12, followed by a
0.35-pixel blur. The per-character thresholds are 155 for the census,
150 for the selected 1897 forms except Q at 170, 165 for the document, and 155
for the job-room except n/r/q at 170 and comma/apostrophe at 185. The i and j
retain their two native components. Other letters retain the complete connected
body. All counters remain open. Overlapping horizontal extents were isolated from
separate native components, without slicing the f/g or i/j overhangs.

The lighter thresholds exclude scan fringe. They were rejected wherever a
hairline or component disappeared. A second job-room w supplies a complete
impression at the selected weight. `source-quality.json` records those choices.
Check contour counts alongside the visible strokes.

Capline and baseline regressions determine one uniform physical scale per page
and a rigid rotation per row. Lowercase uses the same page scale as capitals
and its own measured baseline. The nominal cap height is 700 units in a 1000-unit em. Native
overshoots, descenders and the Q tail remain. There is no shear, separate width
scaling, reconstructed stroke or substitution from another point size.

Sidebearings of 35 units and a 300-unit space are modern spacing choices.
`sizing.json` preserves the reviewed individual bounds through format conversion.
Unsupported symbols are omitted and the exact encoded set is in `font.json`.
