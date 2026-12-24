# Metal and quotation furniture

The two original plates give each item’s dimensions. Their different cavity widths, divisions, engraved measurements and rim treatments identify the cuts. All 26 positions are recorded in the inventory. Seven refer to an engraving already represented by a stable catalogue ID. Traces use the original ink and retain three measured density bands for the shaded metal.

## MacKellar impressions of 1892

Restore the hatching of the quotation blocks with three and four openings from the larger Philadelphia impressions. The first illustration leaf of the Philadelphia Compact Book of Specimens shows the quotation blocks with three and four openings. Their long dimensions are 144 and 192 points. The fine vertical strokes distinguish the side wall from the open front. Compare the same blocks in the Eleventh Book of Specimens of 1885, archive image n23.

The comparison inventory in `mackellar-1892-comparisons.json` pairs the original citation and tracing settings with the selected Philadelphia impression. Native coordinates start at the upper left of each reference image. Fit each drawing proportionally within its previous frame and keep its advance.

### Measuring the hatching

The straight edges and the narrow strokes inside each recess are fitted
from the larger impression. The measurement record gives the upper left,
front left and lower right coordinates of the aligned block, in that order.
The oblique edges retain the perspective of the engraving. Each opening
has its own eight measured corners. Align the long edges while keeping
the two unequal bevels at each end.

For each vertical stroke the four values give the column, grey level,
local contrast and width at half contrast. Read the median of a band
across the opening and check the short lines on the bevel against a
second sample three pixels inside the rim. Carry the end hatching down
to the sloping foot. Exclude stains on the blank face. The tone layers
separate the outlines and the darkest strokes from the middle and pale
hatching. The positions and widths are measured in pixels from the upper
left of the crop. The final drawings in glyphs/ take precedence over
the threshold study in tracing.json.
