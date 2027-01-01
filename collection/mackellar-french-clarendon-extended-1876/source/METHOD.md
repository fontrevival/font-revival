# MacKellar French Clarendon Extended 1876

## Cranberry patches

The 1876 Handy Book shows nine sizes on page 177. The last two
examples read “FLATBOTTOMS Rich Cranberry Patches” and “ENCIRCLED
Purse-Filling Rings”. Page 353 in both the 1878 and 1885 books
adds QUEER CIRCLES. The 1878 Q shows how the tail makes a little
arch inside the bowl before curling up on the right.

Page 191 of the American Type Founders Company specimen of 1896
calls this face French Clarendon Extended No. 40. The word Eloquence
supplies the lowercase q. Further down the page the small line
with “Conference Adjourned” supplies j. At this scale its hook is
just fifteen pixels wide. I compared the stem with i and used the
printed hook and dot to place the two parts. Compare the capital J
in JONATHAN on page 397 of the Pacific Coast Blue Book. The same
page supplies Œ in KŒPPER and the ampersand between PARTRIDGE and
DAVALOS. I opened the two loops in the ampersand and separated its
crossbar from the top loop.

## Changes between sizes

Compare the broad B, E, N and I and the shoulders of n across the
unnumbered series and No. 120. The large print of BENZINE on page
221 of the New York Public Library copy of the 1898 Desk Book gives
a clear Z. The second A of FATAL on page 396 of the Pacific book has
a plain peak. MUSICIAN on the Desk Book page has a slab across the
top. The two forms share the same width in the font.

Use OpenType stylistic set 1 (`ss01`) for that second A, the wedge
in the middle of M and the slabs across the feet of W, v and w.
The forms occur in different combinations in print. For example,
compare WINDS on Pacific page 397 with WEATHER on Desk Book page 221.
The w of Nowhere has two feet. On the same page, the fi of Confidence
has one crossbar and a long head. The font selects this drawing with
standard ligatures (`liga`).

## Drawing and registration

I measured the slope of each line and the common cap and baseline
positions. Capitals stand 700 units high. The large slabs are 146
units deep and the upright strokes about 64 units wide. The lowercase
has an x-height of 500. The advancing widths reflect the space
between the slabs and the overlap possible between diagonals. The
figures have individual widths.

The finished curves are in outlines.json. The inventory names each
printed setting and gives the position of the first letter of each
drawing. Positions start at zero and omit spaces. To locate a point
in the scan, subtract drawing_offset_x from its x coordinate and
apply the two rows of drawing_to_image to (x, y, 1). Pixels start
at the upper left. The margins of a crop can include adjacent type.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-french-clarendon-extended-1876/source/prepare.py --output FrenchClarendonExtended.otf

Standard builds use font.ttx.
