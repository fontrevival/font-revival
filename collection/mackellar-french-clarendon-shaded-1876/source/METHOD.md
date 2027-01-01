# MacKellar French Clarendon Shaded 1876

## Summer resorts for everybody

The Handy Book opens the series on page 196 with a choice of the
mountains, the seaside and the valleys. A pneumatic tunnel carries
hundreds of passengers a minute. In the 1878 and 1885 books on
page 392 the number rises to thousands. The Cincinnati Type Foundry
prints a different selection on page 52 in 1882. The J comes from
JOCKEYMEN on that page.

## The patent drawing

The ribbon on the Handy Book page gives the same date as Richard
Smith’s US design patent D004743, March 28, 1871. Compare the tail
that turns up under Q, the long horizontal bar on G and the flat
lower loop on g. The drawing supplies Z, j, q and the ampersand.
There are flecks across the diagonal of Z and a fair amount of
filled ink in j, q and the ampersand. I followed the visible edges
and used the thickness of the printed strokes to open the small
spaces and complete the fine lines. Compare the dot of j with the
one on i and the foot of q with the foot of p.

## The fine lines

In the 1896 American Type Founders Company specimen on page 493,
METROPOLITAN Government gives a clear view of the lines that run
under each foot and rise beside the stems. The fine line inside O
stops short of the curve. Some impressions lose parts of that line.
I compared the books, measured the tops and bottoms of the heavy
slabs and drew each thin stroke separately. The capitals stand 700
units high and the lowercase slabs reach 460. The fine lines are
10 units thick. They typically sit about 44 units below a foot or
37 units to the right of a stem.

The 1892 Compact Book on page 298 supplies the figures. In the
larger sizes 41 stands a little below the top of the A in Academies
and 23 falls short of the S in Speaker. I set the flat tops of the
figures at 660. I spaced the letters taking both layers of ink
into account, including the long drop of the lowercase g.

## One line under two feet

In the 1897 New York specimen from the American Type Founders
Company, page 368, compare Profitable at 28 points and Magnificent
at 12. The f arches over the i. The dot gives way to the end of
the hook, and one fine line runs under both feet. The drawing
follows the larger impression. Switch off standard ligatures
to set the two letters separately.

The fitted outlines are in outlines.json. The inventory gives the
model for each character. Count letters and punctuation from zero
and omit spaces. Subtract drawing_offset_x from x, then apply the
two rows of drawing_to_image to (x, y, 1) for the original pixel
position. Each scan starts at the upper left. Margins may include
part of an adjacent sort.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-french-clarendon-shaded-1876/source/prepare.py --output FrenchClarendonShaded.otf

Standard builds use font.ttx.
