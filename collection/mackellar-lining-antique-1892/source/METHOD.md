# MacKellar Lining Antique 1892

## Reading the case

MacKellar, Smiths & Jordan printed FREIGHT STATION, MINIMENT and
CHECKERED on page 189 of the 1892 Compact Book. At the foot of
the page the Hs share a baseline and the Ns hang from a single
line at the top. Five heights of face on Nonpareil continue the
sequence below Brevier. This revival takes its proportions from
the larger cuts.

The American Type Founders Company gives the display face the
number 40 on page 150 of its 1896 specimen. The Pacific Coast
Blue Book has MOTIVES on page 248. The 1897 setting on page 208
in the Brigham Young University copy has MOTIONS in the same
place. The V comes from the former, the A and X from the latter.
Compare the shape of the Q in CONQUERORS on page 150 and in
TRANQUIL WOMEN on page 561 of the 1900 Desk Book.

In the Government Printing Office specimen for the Census
Division, compare cases 17 to 20 on page 9. The fifth Nonpareil
face in case 18 skips L. Case 19 has UXWXYZ at the end of its
alphabet. Case 20 gives A to Z in order and all the digits.
I used these last two rows for J, Z and the figures. The two
sides of 0 are more nearly vertical than the sides of O.

## Drawing and measurements

The flat capitals are 700 units high. Most straight stems are
50 units wide and the flat serifs are 36 units thick. The
lining figures have an advance of 642 units. The flat top of
7 sits a little below cap height. Compare 6 and 9 in each
Census row. Their turned forms share a curve in the revival.

In inventory.json, source indices and character offsets start at
zero. Offsets omit spaces. The crop boxes enclose the ink on the
upright page. Their right and bottom edges are exclusive. Subtract
drawing_offset_x from the glyph x coordinate before applying the
two rows of drawing_to_image to (x, y, 1). The result is a point
in pixels measured from the top left of the upright page.

The cubic outlines in lining-antique.json and the pair adjustments
in features.fea generate the import master. From the repository
root with the project dependencies installed, run

    PYTHONPATH=scripts python collection/mackellar-lining-antique-1892/source/prepare.py --output LiningAntique.otf

Standard builds use font.ttx.
