# MacKellar French Clarendon Italic 1876

## Summertide lectures

The lecturer on page 178 of the Handy Book offers a course
in the art of sticking one’s friends and creditors. His successors
include Professor Lightfinger and Mr. Quacktone. The five sizes
share a narrow O and a projecting crossbar on the G. The 1878 and 1885
settings on page 322 extend the text and add figure rows to the
larger sizes. In 1892 the Compact Book puts the face on page 349,
above Italic Ornate. In 1896 the American Type Founders Company
puts the two faces in reverse order on page 192.

## The patent and the printed letters

The patent ribbon in the early books reads March 30, 1875.
Peter A. Jordan’s US design patent D008245 gives the same date.
Compare the low hook on Q and the feet of M and W with the
printed alphabet. His drawing supplies V and lowercase j. I
followed the surviving diagonals of V, the curl of j and the
shape of the printed dot on i. Speckles along these strokes
and the size of the dot call for some interpretation.

The q in Esquire comes from the 1878 book. Mr. supplies a period
in 1876. The Z in MOZAMBIQUE comes from the 1896 line of capitals.
Look at the two arches above ffi in Officeholder and the single
arch above fi in Pocketfilling. Each arch takes the place of a dot.
Both groups are standard ligatures. Turning off liga gives the
individual letters.

## Proportions and spacing

I measured the tilt of each line before measuring the lean of
the stems. I drew the lettering upright and gave it a lean of
one unit to the right for four units up. Capitals stand 700 units
high and the lowercase slabs come to 465. The tall curve on f
stops a little below the capitals. Advances and pair adjustments
were made for these drawings.

The fitted outlines are in outlines.json. The inventory gives
the model for each character. Count letters and punctuation from
zero and omit spaces. For a ligature the index gives the first
letter. Subtract drawing_offset_x from x, then apply the two rows
of drawing_to_image to (x, y, 1) for the original pixel position.
Each scan starts at the upper left. Margins may include part of
an adjacent sort.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-french-clarendon-italic-1876/source/prepare.py --output FrenchClarendonItalic.otf

Standard builds use font.ttx.
