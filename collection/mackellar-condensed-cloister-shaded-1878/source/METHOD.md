# MacKellar Condensed Cloister Shaded 1878

## Separating the letters from the shade

The name follows page 379 of MacKellar’s 1878 Eleventh Book.
Page 216 of the 1876 Handy Book shows the design two years
earlier. The date on its heading agrees with Richard Smith’s
US design patent D006351. The drawing in the patent shows
the wide Cloister Shaded alphabet. Every narrow form here
comes from a printed specimen.

The foot of each straight stem sits on the baseline. A short
horizontal stroke floats below it. These strokes show up well
in the 1878 book, especially on the W of WASHINGTONIAN and
the K of BACKGROUND. The breaks in some of the finer lines
differ between copies. I levelled the lines of type and used
the best surviving segments to draw each shade separately,
allowing about 49 units for the offset at a cap height of 700.

The 1892 Compact Book on page 289 shows the hook below the
line in JARDINIERES. The 1878 AJAR confirms the small change
in direction at the foot of the descending stroke. The 1892
page also gives clear figures in 31, 25, 98 and 1876. The 4
and 7 follow TRIPS 34 and 78 CARS on page 61 of the Cincinnati
book. The zero comes from the 1878 row under PRELIMINARY
PRELIBATIONS.

## The two Xs

On page 503 of the 1896 American Type Founders Company book
the ink of X in EXHAUSTING measures 109 pixels across. The
same letter further along the line in EXPERIMENTS measures
131 pixels. The first E measures 80 pixels, against 100 or
101 for the later examples in that line. The left edge of
the image is compressed. I followed the second X and checked
the width against EXHIBITION in the Compact Book. The two
letters Z in BLIZZARDS agree with each other. I took U from
NURSED on page 369 of the 1897 New York book.

The period in the 1876 heading and the comma after JUSTMANTOWN
in 1878 are small. I interpreted their shade lines with the
help of the apostrophe in BUSINESS-MAN’S. Both apostrophe
keys share one outline. The hyphen in that word comes from
the 1885 impression on page 379.

## Spacing and import

The X has an advance of 690 units. The other existing advances
and the family’s vertical metrics are unchanged. I fitted the
drawings to those widths and paired the pointed serifs. The
digits keep their individual advances in either direction
without pair adjustments.

The curves are in cloister.json. In inventory.json the source
and character indices start at zero. Skip spaces in a setting.
Subtract drawing_offset_x from a point’s horizontal coordinate
and apply drawing_to_image to (x, y, 1) for the corresponding
pixel position from the top left of the upright reference.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-condensed-cloister-shaded-1878/source/prepare.py --output CondensedCloister.otf

Standard builds use font.ttx.
