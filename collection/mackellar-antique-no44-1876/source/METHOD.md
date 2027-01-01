# MacKellar Antique No. 44 1876

## Identifying the series

Page 135 of the 1876 Handy Book opens with MODEL SHOEMAKER’S
SIGNBOARD. Petroleus Brad’s advertisement gets shorter as the
type gets larger. BRIEF and GOOD SIGN close the page. Captions
include Antique, Antique No. 2, No. 3 and No. 4. The American
Type Founders Company lists the corresponding sizes as Antique
Series No. 44 on page 145 in 1896. Compare the flat extended
serifs, the hooked leg of R and the ball terminals on a and f.
A separate line on that page, Trained MINER, belongs to No. 42.

The 1878 and 1885 Eleventh Books show these letters in running
text. The Great Primer and Two-Line Small Pica settings on
page 238 guide the weight and the proportions. The figures
follow the rows below BALTIMORE RICHMOND and MOHEGAN
KENNEBUNK in 1878. All ten occupy the same width here.
The Z is visible in MODERNIZED on page 239 in 1885.
The lowercase z follows Amazons on page 193 of the 1892
Compact Book. The z in Economize on page 526 of the 1906
American Line Type Book is a little shorter.

## Comparing settings

Numbering also varies between American Type Founders Company
books. On page 182 in the New York volume of 1897 the letters
of EVENTS and MUSICALE under No. 33 match the Philadelphia
cuts. Bad Pens on the same page has a different design.
The setting with 5 PINE Knots belongs with that second cut.
The No. 124 specimens on page 211 of the 1897 Brigham Young
University copy and page 201 of the 1898 Desk Book include
several closer matches. Note especially the Q in Questionable.
It has a broad bowl at six points. The revival fits the bowl
to the capital O while retaining the internal loop and upturn.

The 1906 book calls the matching face Lining Antique No. 524.
Compare Honey and Jersey Milk and the lines above it with
the Great Primer text on page 238 in 1885. They share 24
different letters, including the distinctive R and g.
The 1906 setting gives the capital J. The q of Request can
be checked against Unequivocally in 1897. Compare the x
of Sixty with Experts at the foot of page 182 in 1897.
The separate No. 526 at the foot of the 1906 page has
different proportions.

## Measurements

The coordinates in inventory.json start at the upper left
of each original page. The right and lower limits are exclusive.
Indices start at zero. The character index omits spaces.
Older captions give traditional bodies. Their numerical
equivalents in the inventory are approximate. To map each
curve in antique.json to the page, subtract drawing_offset_x
from x and multiply (x, y, 1) by drawing_to_image. The matrix
incorporates horizontal_scale, the correction for line slope
and the position of the letter on the page.

To recreate the import master from the repository root, run

    PYTHONPATH=scripts python collection/mackellar-antique-no44-1876/source/prepare.py --output Antique.otf

Standard builds use font.ttx.
