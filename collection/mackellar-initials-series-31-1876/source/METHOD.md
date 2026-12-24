# Thirty-First Series

The *Printers’ Handy Book* of 1876 shows the first ten initials on
page 344. The Boston Type Foundry prints a complete setting on page
238 of its 1889 specimen, under Series 11. In both books the ninth
design falls between H and K. I and J share that drawing in the font.

## Reading the impressions

`impressions.json` records 51 locations in five books. The three Boston
rows provide all 25 designs. The Handy Book, the two Eleventh Books
and the Compact Book provide comparisons. The curl in the left bowl
of B and the dots in its shaded strokes are useful points of comparison.
The Compact Book's A has oval marks in the shading, a different tip
on the middle stem and a different arrangement of the lower leaves.
The drawing here follows the earlier diagonal hatching and the Boston
terminals.

The transforms in the register correct the small tilt of the Boston
rows. Each uses the mean slope of two lines fitted through the tops
and feet of that row. Study coordinates increase downwards.

## Drawing and spacing

I drew the letter bodies and the surrounding vines on the same grid,
with the baseline at 181 and twelve font units per division. The shaded
strokes include diagonal hatching, dots and small open chevrons. The
engraving on Y is cut out of two curved black bands. I interpreted
pale joins from their surviving curves and repeated patterns, especially
the fine lines below H, L, Q and the last row. The tips of the leaves,
the lengths of the individual hatch marks and the spaces between
neighbouring strokes are approximations.

Allow 120 units beyond the outermost curls on each side. N is shifted
five sixteenths of a unit to the right and one eighth of a unit up
to keep the fine edges separate when rounding to quadratic outlines.
The word space is a modern fitting.

Run `initials_31.py --output /path/to/master.otf` in the project
environment to reproduce the input for import. The regular build
reads `font.ttx`.
