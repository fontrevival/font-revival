# MacKellar Gothic No. 47 1876

## Identifying the cut

The opening page of Gothics in the 1876 Handy Book carries
several sizes of a light face. The Nonpareil is Gothic No. 7
and the Brevier through Two-Line Pica are No. 4. Look for
PHYLLIS CONGOLIP and MUTTONCHOP, BUTCHER. Page 302 of the
Eleventh Book expands the butcher’s advertisement and adds
a full row of figures. The American Type Founders Company
prints both advertisements on page 158 in 1896, in Gothic
No. 47. The Pacific Coast Blue Book retains No. 4.

The large round O, the narrow bar of G and the low bend of Q
make useful comparisons. In the Brevier setting of 1876 look
for Q in Quality. I used the larger Q in the alphabet
on page 42 of the Government Printing Office book. That page
also supplies the j. The type there bears the initials A D F
and the larger sizes carry No. 3. The numbers refer to
the individual cases in that book.

## Drawing the letters

I used F and L from the Two-Line Pica of 1876. The letters
in RAIN DROPS on the Chicago page show the width of the
capitals and the low crossbar of A particularly well. The
descender of g in Declining on page 158 in 1896 folds into
a wide closed loop. The z comes from Organized Hunters in
the New York specimen and the T from MUNIFICENT in the
Cornell copy of the Handy Specimen Book.

The figures shift in height along the line. Compare 852
and 930 on page 216 of the Compact Book with 782 and $356
in the Pacific Coast Blue Book. The 1 is a single stroke
and 2 has an open curl. The 6 and 8 rise towards the cap
line. The 3, 4, 5, 7 and 9 descend. I retained that pattern
and spaced the figures for columns. The straight apostrophe
uses the printed apostrophe drawing.

## Rebuilding

The outlines in gothic.json use a cap height of 700 and a
lowercase height of 460. I measured the slope of each line
in the photographs. The matrices in inventory.json map the
drawing back to the source after the left bearing adjustment
is removed. Character offsets ignore spaces and start at zero.

To assemble the import font from the repository root run

    PYTHONPATH=scripts python collection/mackellar-gothic-no47-1876/source/prepare.py --output Gothic47.otf

Standard builds use font.ttx.
