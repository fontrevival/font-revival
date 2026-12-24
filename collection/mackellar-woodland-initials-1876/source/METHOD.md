# MacKellar Woodland Initials 1876

## Two settings on page 344

The Thirty-Fifth Series uses lengths of wood to construct the letter
itself. Look for the small cuts across the grain and the hanging points.
The mark near the top left of G stands apart in all three impressions.
In the Thirty-Sixth Series blackletter strokes stand against fine stems,
flowers and scrolls. Compare I and J. They have similar flowers but
different feet.

## Reading the impressions

Use the 1892 Compact Book camera images on page 480 for A to C. Use
the 1876 Handy Book for the remaining letters. The inventory records
the original crop positions. Where a further printing survives, align
it with the primary impression using the maps in `tracing.json`.
Check the detached details against the Eleventh Books of 1878 and
1885. Remove the horizontal rule below G and H in the floral series
and the marked specks in the surrounding paper.

## Drawing the lines

The matrices in `stroke-guides.json` take the registered impressions
into grids with about 200 units of ink height, origin at top left.
They include the measured turns. Interpolate with cubic sampling,
apply the listed local exclusions and sample four times per unit.

For the branches, use a square mean at the indicated radius. For the
floral initials, use a Gaussian mean. Subtract the offset, limit to
the specified low and high values, subtract the grey at each point
and smooth with the contrast sigma. Positive values indicate ink.

Some thin strokes are visible in the grey image but fall below the
local contrast threshold. The recorded guide paths follow these
strokes. Rasterize with round caps and joins. Keep surviving ink
under the guides where the grey value is below 239. The coverage
threshold for the branches is 30 divided by 30 plus the indicated
strength. The floral initials use 21 divided by 41.

For the branches, remove marks under 3.7 square units and fill holes
under 2.9. Smooth the mask with the indicated sigma, retain the ink
at the recorded threshold and remove marks and holes under 3.45 square
units. For the floral initials use 4.5 and 3.45 before smoothing,
then 5.4 and 4.8. Trace the resulting silhouettes and map them into
font units with the transforms in `measurements.json`. Each outline
in `glyphs` contains the final curves.
