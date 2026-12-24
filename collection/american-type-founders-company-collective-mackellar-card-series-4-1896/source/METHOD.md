# Card Ornaments Series 4

Herman Ihlenburg assigned the design to MacKellar, Smiths & Jordan.
The specification for [US design 13,951](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013951)
of 29 May 1883 identifies twenty-one pieces. The patent sheet places
the owl sixth and the hanging censer twentieth. In the specimen books
these are Nos. 13 and 16. The few marks in the second position on the
sheet are insufficient to recover its outline. Compare the open diamond
in the numbered lists.

The Eleventh Book of 1885, page 605f, shows individual impressions and
arrangements around sample cards. The Compact Book of 1892, page 423,
makes the line work unusually clear. The American Type Founders Company
specimen of 1896, page 632, fixes the order and orientation used here.
Its impression of the book fills many of the ruled lines, and the names
on the medallion are clearest in the two earlier books.

## Working from page 423

Numbered positions on page 632 and the first comparison are in
`inventory.json`. See `mackellar-1892-comparisons.json` for the
other impressions, original bounds, fitting matrices and ink studies.
Coordinates start at the upper left of the unscaled images. The camera
image is turned upright before measuring.

The upper and lower rules of the inner frame fall to the right by about
1.1 and 0.93 degrees. The left and right rules lean to the left by 1.19
and 1.23 degrees at the bottom. Invert the two local axes about the
centre of each crop. The medallion has its own bevelled frame. Its long
inner edges give 0.97 and 1.02 degrees.

Draw Nos. 3, 4, 5 and 16 with fitted curves. Keep the two tips of the
open diamond separate and the three cords of the censer distinct. For
the other drawings sample the corrected crop at four or six times its
native resolution. Compare each point to the local mean minus the
recorded offset, clamped between the lower and upper limits. Radius,
blur and component area refer to the native crop. Light and dark limits
vary within the feathered bodies and portraits to preserve the engraved
shading. Correct broken joins and isolate the white cuts across acorns.
The guide paths follow the corrected crop with positive y downwards.
The final curves in `glyphs/` take precedence over the threshold studies.

Turn seven of the sprigs to match page 632. Scale the drawings
proportionally within their existing frames and preserve their advances.
The two portrait pieces are most legible at large sizes. The three names
on No. 21 follow the spelling on the medallion.
