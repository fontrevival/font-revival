# MacKellar Looped Initials 1876

## Roman initials with pen flourishes

The Handy Book of 1876 prints the Thirty-Second, Thirty-Third and
Thirty-Fourth Series together on page 344. Compare page 746 of the
1878 and 1885 Eleventh Books and page 480 of the 1892 Compact Book.

In the Thirty-Fourth Series the Handy Book reaches Q. The two Eleventh
Books supply R, S and T. A to D also appear in the Compact Book.
The small crossed strokes within the O form a lattice.

The nine examples from the Thirty-Second Series change the setting
around the letter. The A has a single arch, the F has a bar below
the foot and the M has a central pointed drop. The O has a single
curl in the counter. The Eleventh Books supply the L, M and O.
Similar settings in the three sizes share one drawing.

## Engraving the lines

Align the impressions by matched points. Use the crops, levels and
weights in the inventory and tracing data. The camera source of 1892
gives the largest images. Refer to the earlier impressions for fine
pen strokes and the open areas near the serifs.

Each matrix in `pen-guides.json` maps the registered image into a
drawing grid, origin at top left. It includes the correction for tilt.
The ink is about 200 grid units tall. The hand-drawn paths are in
hundredths of a grid unit. Each follows the roman, its flourishes
and the individual terminals.

Use cubic interpolation and sample five times per grid unit. Subtract
six from a Gaussian mean at 4.3 grid units. Limit the result to 75–224
and subtract the printed grey. Smooth at 0.44 unit and limit to
−90 through 115. Combine that contrast at the recorded ink fraction
with the difference of 132 and the guide grey smoothed at 0.48 unit.
Keep values above one. Remove marks smaller than 1.4 square units
and fill holes smaller than 1.9. Smooth this mask at 0.41 unit,
threshold at 51 percent ink, and exclude marks under 1.6 and holes
under 2.3 square units. Trace the result.

The final paths are in `glyphs`. Their measured bounds and the map
from drawing grid to font units appear in `measurements.json`.
