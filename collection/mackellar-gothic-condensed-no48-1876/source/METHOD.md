# MacKellar Gothic Condensed No. 48 1876

## From BRUSHMAKER to SEWING MACHINES

On page 158 in the Handy Book of 1876, the Long Primer carries
the number 3, the Two-Line English the number 2. The Two-Line
Minion in BRUSHMAKER CONFECTIONER has no number. On page 296 of
both the 1878 and 1885 books the latter has become TOBACCONIST
PAWNBROKER. On page 202 of the 1892 Compact Book the line is
SEWING MACHINES 84. It bears two sizes, 16 point and Two-Line
Minion. The 1896 collective specimen brings the series together
under No. 48 on page 155. The line at 16 points reads INVENTING
SUPERIOR MACHINERY.

## The missing Q

Compare page 156 of John Ryan’s Baltimore specimen of 1894.
The 18-point Great Primer, stock No. 1663, shows WANE OF
GORY-MINDED DYNAMITERS. I compared the ink after levelling the
lines at the same height. The closest match among the MacKellar
settings is the Two-Line Minion. It shares fourteen different
capitals with the Ryan example. A second check against the
1878 TOBACCONIST line gives twelve shared capitals.

At 700 units high the two outer stems of the M in BRUSHMAKER
are about 355 units apart at their centres. In Ryan’s MINDED
the distance is about 359. In the 1876 Great Primer the distance
is closer to 380. Compare also the low crossbar of A, the angle
at each end of S and the bend of the leg of R. The match is
specific to this setting. Ryan’s Pica is appreciably narrower.

I used the Q in SQUADS and the Z in ORGANIZATION on the next
line of the Ryan setting. The 1896 specimen has a heavily inked
Z in DISORGANIZED. The clean J in JOHNNY-CAKE is from the
1876 Long Primer. The V in INVENTING and the narrow X in
EXPERIENCED are from the 1896 sheet.

## Drawing and spacing

I used the proportions of the middle settings. The largest
capitals have a different treatment of S and a narrower bowl
on O. The short prongs on Q project 106 units below the line.
The common capital height is 700. The word space is 250 and
the figure advance is 432. The 1885 figure lines give the
diagonal head of 1 and the slant of 7. The 4 stands open to
the right at the top. The apostrophe in LABOUR’S supplies
the curved and straight apostrophe positions.

The curves are in condensed.json. The selected setting, printed
name and crop for each sort are in inventory.json. Character
indices start at zero and omit spaces. Subtract drawing_offset_x
from the final x coordinate before applying the two rows of
drawing_to_image to (x, y, 1). The result is a point on the
upright source page in pixels measured from the top left.

To assemble the import font from the project root run

    PYTHONPATH=scripts python collection/mackellar-gothic-condensed-no48-1876/source/prepare.py --output GothicCondensed48.otf

Standard builds use font.ttx.
