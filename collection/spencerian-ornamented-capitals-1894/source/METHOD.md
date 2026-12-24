# Spencerian Ornamented Capitals

The John Ryan Foundry lists these capitals separately on printed pages
239–241. MacKellar, Smiths & Jordan shows A–J and K–S on page 43,
T–Z on page 44 and another A–K on page 45. The note at the foot of
pages 43 and 44 specifies that the initials work with the lowercase
of either Spencerian Script series. This alphabet contains only the
separately priced ornamental stock.

## Impressions

| Capitals | Specimen | Setting |
| --- | --- | --- |
| A–K | MacKellar, Smiths & Jordan, 1892, p. 45 | 40 point alphabet line |
| L and Q | MacKellar, Smiths & Jordan, 1892, p. 43 | 22 point alphabet line |
| M, P, Z and R | MacKellar, Smiths & Jordan, 1892, p. 45 | Meeting for Promotion of Zoological Researches |
| N and O | American Type Founders Company, 1896, p. 210 | Nathan Outofcash |
| S | American Type Founders Company, 1896, p. 212 | Softhearted |
| T–Y | MacKellar, Smiths & Jordan, 1892, p. 44 | 28 point alphabet line |

The 1892 references retain the camera samples in lossless greyscale
after the quarter turns given in `font.json`. Turn the page 45 crops
a further quarter turn counterclockwise for reading. The 1896 references
are the embedded images of the numbered pages in part 13. The earlier
Ryan crops in `ryan-1894.json` locate the same letters for comparison.

## Drawing and alignment

The larger letters separate the foliage above K, the wings of the birds
on H, K and R and the spines and bubbles around the fish on S. Retain
the printed dots round C and the short strokes under L. The crop masks
exclude neighbouring type and isolated paper spots. L and Q have a
local threshold over the light fronds below the crossing strokes.

The left curls of D, G and T have short breaks in the MacKellar
impressions. The corresponding Ryan prints show continuous strokes.
The joins in `tracing.json` run between dark samples on either side
of each break. Coordinates for masking and joins are local to the
rotated crop. Each outline fits the bounds of its Ryan counterpart.
The original advances and common baseline keep the different bodies
aligned. In the quadratic formats the left sidebearing uses the minimum
control point of the converted outline. This keeps the ink at its CFF
position, including the long curl of R.

Recreate the drawings with
`PYTHONPATH=scripts python collection/spencerian-ornamented-capitals-1894/source/prepare.py --output workspace/SpencerianOrnamentedCapitals1894-Regular.otf`.
