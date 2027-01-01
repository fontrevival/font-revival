# American Type Founders Company Gothic No. 127 1897

## Two names for the same capitals

The 1897 specimen shows Gothic No. 127 at fourteen sizes on
pages 276 and 277. The four shortest settings fit a six-point
body. Page 273 shows the same four heights as Telescopic
Gothic Nos. 158 through 155. In that order the capitals measure
about 53, 41, 33 and 26 pixels in the original scan. Compare
the G in JUDGES with the G in ANGELIQUE and the 8 in 980 with
the 8 in 486.

I levelled each line and compared the shapes of the letters
shared by the two pages. At each height the closest match on
the opposite page was the corresponding setting. Each comparison
included 15 to 19 different characters. The J in JUDGES and the
9 and 0 in 980 come from No. 158. Farmer’s similarly named series
has a loop inside Q and different proportions.

The 1898 Desk Book on page 277 numbers the four heights 28
through 25. Both sequences of M at the foot of the specimen
show how the sizes line up. I took the single-bar dollar sign
from $345 in the smallest setting. The 1904 Government Printing
Office book has another full page of Gothic No. 127. Its Q in
HERALD SQUARE shows the bend of the tail particularly clearly.

## One scalable font

The large capitals set the weight. I used the centre of each
stroke to allow for ink spread in the smaller sizes. I kept
the open top of J, the low arm of F, the sharp corners of Z
and the simple stroke of 1. The 7 in HEROICS has a speck of
ink below it. I checked the foot against the smaller figures
on page 277. The apostrophe in MAN’S and the semicolon after
STEADILY are small. Their proportions also follow the period
after CAPT. and the comma after TELL. The two apostrophe keys
share a glyph. The spacing and pair adjustments are new.

The cap height is 700 units. The curved letters extend six units
beyond the flat tops and feet. The tail of Q reaches 195 units
below the baseline. The flat figures are slightly shorter than
the capitals.

The curves are in gothic.json. The entries in inventory.json
identify each printed model. The source index and the position
in a setting both start at zero. Ignore spaces when counting.
Subtract drawing_offset_x from the final x coordinate, then
apply drawing_to_image to (x, y, 1) to locate the point on the
source page in pixels measured from the top left.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/american-type-founders-company-gothic-no127-1897/source/prepare.py --output Gothic127.otf

Standard builds use font.ttx.
