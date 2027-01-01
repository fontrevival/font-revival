# MacKellar Cloister Shaded 1876

## A second set of strokes

The fine lines of Cloister Shaded run along the right and
bottom edges of the letters. They turn into counters, stop
short of some junctions and leave the upper left edges bare.
The A in MARGINS shows the turn under the crossbar. The open
space around its point is visible again on page 380 of the
1878 and 1885 books. In the latter book the J in BIJOUX
shows the line continuing below the hook.

I matched the wide capitals against their plain counterparts
and drew the shade lines stroke by stroke. I used the heavy
strokes to level the rows. The fine lines are ten units thick
against a cap height of 700. I measured their separation from
the letters in the larger settings in the Compact Book and
the 1896 American Type Founders Company specimen on page 502.
I compared the figures with the Cincinnati specimen on page
61, especially the 5 in MEN 5. The period comes from the
heading in the Handy Book, the comma from the 1885 book and
the apostrophe from DAY’S in the 1878 book.

## The New York V and the patent alphabet

The V in ENGRAVING on page 369 of the 1897 New York specimen
is only 37 pixels tall. I checked the branches and the shade
line against Richard Smith’s alphabet in US design patent
D006351. The ribbon in the Handy Book agrees with the issue
date of January 21, 1873. The Z and ampersand come from the
right end of the second row on that sheet. The ampersand
has a steeply sloping arm. The tiny line inside the upper
loop and the ends of the broken shade under its foot are
interpretations. The narrower face printed as Condensed
Cloister Shaded has its own proportions and letterforms.

## Repeating the work

I set the spacing and pair adjustments for these outlines.
The capitals are 700 units high. The curved letters extend
a little beyond the flat strokes. The figures have individual
widths. All the printed sizes inform one scalable design.

The curves are in cloister.json. In inventory.json, source and
character indices start at zero. Skip spaces when counting in
a setting. Subtract drawing_offset_x from a point’s horizontal
coordinate and apply drawing_to_image to (x, y, 1). This gives
the corresponding position in pixels from the top left corner
of the upright reference.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-cloister-shaded-1876/source/prepare.py --output Cloister.otf

Standard builds use font.ttx.
