# MacKellar Forty-Third Series Initials

The Eleventh Book of Specimens, printed page 748 in the 1885 issue,
shows the complete alphabet. Several initials hold smaller type on
the projecting arm. The Compact Book, page 481, shows A–H in separate
settings, with registration number 24,024 and a mechanical patent
date of March 31, 1885.

## Reading the face

The thin black outline encloses a field of horizontal lines. A solid
shadow extends to the right and below the letter. The teeth along the
projecting arms belong to the engraving. Exclude the fine vertical
rules between examples and the neighbouring type in the settings
of Jordan, MacKellar, Smiths and To Fred Henson.

Use the upright 1892 camera image for A–H. It distinguishes the
shaded left side of C from the adjacent solid stroke. Refer to the
1885 impression for I–Z. Give each stem and extension its own angle
measurement. The long edges in the corrected drawings follow the
axes recorded in `impressions.json`. The short breaks in C, E, F,
J and M are joined between the surviving ends.

## Shading

The strong horizontal bands in the upright 1892 A, D, E, F, G and H
repeat at intervals of about 2.8 pixels. A straight stem contains
about 87 lines in its 244 pixels of shading. In the smaller 1885 I
and K that interval measures about 1.67 pixels, visible as a beat
pattern where the scan undersamples the lines. Follow the shape of
each letter's own shading and clip the new horizontal lines to that
shape. The spacing follows the strongest local frequency when it
agrees with the full stems. The phase and width are interpretive,
especially in the smaller printing. Rounding leaves two or three
units of ink per line and open spaces on both sides.

The shading is clearest at display sizes and in high resolution
printing. At small sizes it can merge to grey or show banding.
The TrueType version uses collinear points along these fine rules
to keep both edges distinct under automatic hinting. Both web formats
carry the same CFF outlines as the OpenType file.

## Reproduction

The native boxes in `tracing.json` and `prepare.py` reproduce the base
study. The collection build applies the individual pen drawings in
`glyphs/` to `font.ttx`. The coordinates there are font units with
positive y upward. The space and sidebearings are digital additions.
