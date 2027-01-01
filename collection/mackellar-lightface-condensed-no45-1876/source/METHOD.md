# MacKellar Lightface Condensed No. 45 1876

## Identifying the series

The Philadelphia Handy Book places several numbered bodies
on page 102 under the heading Lightface Condensed. The two
lines at the foot read GENTEEL MODELS and MANNERED.
In the Eleventh Book on page 165 the same letters appear in
MODEL GENTLEMEN and REFINED MANNER. Compare the taper of
M, the curl of the leg of R and the long lower arm of L.
The Compact Book on page 172 identifies these as Four-Line
Pica No. 2 and Six-Line Pica No. 3, respectively.

In the American Type Founders Company specimen of 1896,
page 128 collects the series as No. 45. Several lines repeat
the words of 1876. The 28-point FUSTIGATED SCAMPS adds an
S to FUSTIGATED SCAMP. At the foot of the page the two
smallest bodies repeat the first two lines of the Handy Book.
At the top the capitals in HOUSES RENTED and PICTURE MOULDING
match the two large bodies at the foot of page 102.

## Drawing the letters

The model for M is MANNERED. The figures and Z are on the
last two lines of page 164 in the Eleventh Book. The same
page shows a Q in SQUATTER and an ampersand between COMB
and BRUSH. The curl of Q is clearer in PICTURESQUE in the
New York specimen on page 173. The Compact Book supplies
K from BUCKETS and V from MUSCOVIES. J is particularly
clear in FINE JUGS in the 1896 specimen.

Capitals rise to 700 units on an em of 1,000. The straight
stems are about 74 units wide. The hairlines have been made
slightly heavier to hold the joins in print. The lining
figures have an advance of 419 units.

The source and character indices in inventory.json begin at
zero. Character indices omit spaces. Bounds in the upright
image exclude the right and lower edges. Each line has its
own measured slope. Subtract drawing_offset_x from the outline
x coordinate, then apply drawing_to_image to (x, y, 1) for
pixel coordinates from the top left of the page.

The outlines are in condensed-45.json, with spacing adjustments
in features.fea. To prepare the import master from the repository
root, run

    PYTHONPATH=scripts python collection/mackellar-lightface-condensed-no45-1876/source/prepare.py --output LightfaceCondensed.otf

Standard builds use font.ttx.
