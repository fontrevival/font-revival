# MacKellar Condensed Runic 1876

## The case

On page 145 of the Printers’ Handy Book, BAPTISMAL RECORD shows
the low, slightly cupped bar of A and the long spreading leg of R.
The figures run from 1 to 0 under TIGHT-TROUSERED SWELL. Compare
the complete line on page 232 of the Compact Book, where the
baptismal record now begins with CITY and ends with 878. Both
pages show Condensed Runic in capitals with figures. The regular
Runic on the next leaf has its own lowercase and a different width.

The newspaper on page 84 of the Handy Book uses a taller P, M
and B at the start of the three words. The final square stop of
PUFFTOWN MORNING BLOWPIPE supplies the period. The hyphen comes
from TIGHT-TROUSERED and the apostrophe from TODDISWEET’S.

In Chicago, Marder, Luse & Co. show the design as Runic Condensed
No. 2. Compare the hook of J in JUMBO on page 32 of the Abridged
Specimen Book with JOYFUL on page 272 of the Purchasing Guide.
Compare the curved bar in H, the cut of G and the raised toe
of L across the settings of 16 and 20 point. The two instances
of Z in FIZZLE, the ampersand on the next line and the X in
EXPECT below them complete the reading. The Z terminals are blunt
in this small impression. Their digital weight follows the larger
letters. Page 182 of the American Type Founders Company book
gives the K in SKIRT and the low curl of Q in PICTURESQUE. The
point sizes describe the sources of a single scalable design.

## Measurements and editing

The upright drawing has a cap height of 700 units in a 1,000-unit
em. Curves and pointed vertices project slightly past the cap and
base lines. The ten figures share a 454-unit advance.

The index into the source list in font.json starts at zero.
Crop coordinates in inventory.json use pixels in the referenced
page image, with the origin at the upper left. Right and lower
limits are exclusive. The setting text and zero-based letter
index omit spaces for counting. The two rows of drawing_to_image
map (x, y, 1) from the outline to page coordinates. Subtract
drawing_offset_x from x first. The registration fits the width
of the printed mark and follows the measured tilt of the line.
Its vertical scale uses the median printed letter height. For
small marks it balances that height with the width of the mark.

The master paths in condensed-runic.json are cubic Bézier
curves. features.fea gives the pair adjustments. From the
repository root with the project dependencies installed, run

    PYTHONPATH=scripts python collection/mackellar-condensed-runic-1876/source/prepare.py --output CondensedRunic.otf

This assembles the import master. Standard builds use font.ttx.
