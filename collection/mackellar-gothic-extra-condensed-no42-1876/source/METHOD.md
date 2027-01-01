# MacKellar Gothic Extra Condensed No. 42 1876

## The printed cases

The [Cincinnati Type Foundry specimen of 1870](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=133)
already shows Gothic Extra Condensed No. 2 at Two-Line Pica.
Compare its USEFUL, COMPREHENSIVE WORK with FIRESIDE ORNAMENTS
at the same body in the Handy Book. The common capitals have the
same construction, as do the lowercase letters below them. Neither
specimen identifies who cut the type.

The Printers’ Handy Book of 1876 calls the face Gothic Extra
Condensed No. 2. Page 152 runs from Pica to Seven-Line Pica.
The X in HOUSEHOLD FIXINGS and the little q in Antique Goods
come from this page. The Eleventh Book of 1878 repeats much of
the setting on page 285 and gives the larger sizes a page of
their own. The ten figures on page 286, below ANTIQUARIAN
RARITIES, provide the model for the numerals.

In 1892 the Compact Book still calls it No. 2. Page 198 supplies
the f in Playful. The American Type Founders Company calls the
face No. 42 on page 151 in 1896. Its SHAKESPEARIAN Performance
line gives a large, clear K and shows the upright lower leg of R.
Page 297 of the 1897 specimen has the same narrow shapes under
No. 122. Quartz on that page shows both the short bent tail on
Q and the diagonal of the lowercase z. The Q agrees with the
one in ANTIQUARIAN, including the turn to the right below the
baseline.

## Completing the alphabet

The capital J is scarce. Compare the word Journal below BLACK
AND COLORED PRINTING INKS at Great Primer in
[Cincinnati, 1882, page 31](https://archive.org/details/fifteenthbookofs00cincrich/page/n61/mode/1up)
and [Palmer & Rey, 1887, page 93](https://archive.org/details/thirdrevisedspec00palmrich/page/n103/mode/1up).
The J in Jewelers on Cincinnati page 60 of 1888 prints larger
and shows the same short upturned hook. The shared sorts in
SPECIMENS OF PRECIOUS STONES and its two lines of lowercase
match MacKellar in width, the cross strokes and the long sides
of the bowls. I used this J and the full stop after Association
from the same page. The J is Four-Line Brevier and the full stop
is Double Pica.

Marder, Luse & Co. printed Gothic Extra Condensed No. 2 on page
310 in 1890. The exclamation mark comes from LOCHIEL! and the
question mark from Whipping? I kept their different dots and
left enough clearance for the point of the exclamation mark.

## Drawing and spacing

I levelled each line against its own baseline, then measured the
letters at a capital height of 700. Stems in the larger cases are
about 52 units in the capitals and 45 in the lowercase. I kept
the low bar in A, the little spur on G and the deep dot of i.
The lower loop of g is round in Religion on page 285. Later
settings also show a flatter bowl. The figures under ANTIQUARIAN
RARITIES average close to 292 units from centre to centre.
All ten have that advance. The word space is 225 units.

The curves are in condensed.json. The selected word, body and
crop for each drawn sort are in inventory.json. Character indices
start at zero and omit spaces. Subtract drawing_offset_x from
the final x coordinate before applying the two rows of
drawing_to_image to (x, y, 1). The result is a point on the
upright source page in pixels measured from the top left.

To assemble the import font from the project root run

    PYTHONPATH=scripts python collection/mackellar-gothic-extra-condensed-no42-1876/source/prepare.py --output GothicExtraCondensed.otf

Standard builds use font.ttx.
