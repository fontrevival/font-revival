# Bruce Antique 1897

## The two alphabets

The Government Printing Office lists forty pounds of 8 point
Antique from Bruce on printed page 69 of its 1897 Job Division
book. The entry between Old Style Antique and Ionic prints
the complete alphabets of capitals and small capitals. The
page number appears below the Doric setting. The number
attached to the scan in the archive differs from that footer.

A second setting appears at the top right of the Job Room
book of 1904 on page 128. Under Antique No. 2 it gives
the same weight and body. Compare the long slabs of the W,
the leg of R and the bar of G in the opening line. In the
small capitals below, compare the arm of K with the 1897
alphabet. The paragraph ends with the words “No figures”.
Its punctuation supplies both stops in this revival.

## Reading the impressions

On the 1897 page the upright capitals measure about 26 pixels
and the small capitals a little over 21 pixels. The two rows
rise slightly towards the right. In 1904 the lines descend
by about six pixels across the column. I fitted the baseline
of each row separately and used the longer setting to check
the serifs and the weight of strokes obscured by ink spread.
The curved letters overshoot the flat tops and baseline a
little. The cap heights are 700 and 574 in a thousand-unit em.

The small capitals have their own proportions. The large K
has a continuous diagonal, the smaller one a short horizontal
bar. The small S has a steeper spine. The two Qs have different
tails. Typing lowercase selects the small capitals directly.
The OpenType feature c2sc selects them for uppercase as well.

## Source coordinates

The setting in inventory.json uses braces for small capitals.
The source index counts from zero in font.json. The character
index counts from zero, omitting braces and spaces. Each
native_box excludes its right and lower limits. To map a point
from antique.json back to the upright scan, subtract
drawing_offset_x from its x coordinate and apply the two rows
of drawing_to_image to (x, y, 1). The matrix includes the
difference in height between the alphabets.

To prepare the CFF master for import from the repository root,
run

    PYTHONPATH=scripts python collection/bruce-antique-1897/source/prepare.py --output BruceAntique.otf

Standard builds use font.ttx.
