# Lining Gothic Condensed No. 521

## Two facing pages

The American Type Founders Company printed AMPHIBIOUS MONSTERS
in the largest setting on page 388 of the American Line Type Book
of 1906. The long sides of the O run straight for more than half
the height of the letter. The counters of B are narrow, with
a little more space below the middle join. The diagonal of Q in
GRANDILOQUENT projects a short way below the baseline. Compare
this with the curved return of Q in SQUARE in the earlier
Gothic Condensed No. 127.

The dressmaker’s advertisement between the large and small
settings provides the ampersand and period in DRESSWELL & CO.
and the Z in KALAMAZOO. The short foot of J can be seen in
MAJORITY on the right of page 389. The coach club invitation
below provides the X in SIXTEENTH, the hyphen and the comma.
Its date belongs to the sample copy. I used the book date for
the family name.

## A single alphabet

I drew one weight for the whole series. The H has stems 97
units wide. Flat capitals stand 700 units high and round letters
reach 706. The 12-point setting of INEBRIATED MOON on page 388
includes a dollar sign and all ten figures. The figure 1 is a
single vertical stroke in this setting. The smaller setting at
the foot of the page has a flag on the same figure. The revival
uses the plain form and sets each figure on 424 units. The word
space is 228 units. The apostrophe in LIGHTFOOT’S supplies both
the straight and the curved apostrophe positions.

## Checking the drawings

The curves are in condensed.json. The selected setting and crop
for each sort are in inventory.json. Character indices start at
zero and omit spaces. Subtract drawing_offset_x from the final
x coordinate before applying the two rows of drawing_to_image
to (x, y, 1). The result is a point on the upright source page
in pixels measured from the top left.

To assemble the import font from the project root run

    PYTHONPATH=scripts python collection/american-type-founders-company-lining-gothic-condensed-no521-1906/source/prepare.py --output LiningGothic521.otf

Standard builds use font.ttx.
