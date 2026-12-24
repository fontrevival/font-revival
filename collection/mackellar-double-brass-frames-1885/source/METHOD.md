# Double brass frames

Centre the paired rings of the two double circles and level the axes of the two double ovals. The 1876 Handy Book supplies two comparisons on page 26 and two on page 27. Its small circles and ovals show clear separation of the outer and inner rules.

The original 1885 plate supplies the weight, spacing and oval
proportions. Compare the two closed strokes at the earlier gauges.
The numbers on each plate identify sizes in that edition.
The four drawings retain the two circular weights and the two
oval proportions selected from the Eleventh Book.

## Paired outlines

Read `mackellar-1876-comparisons.json` with the earlier isolated
impressions in `reference/`. The primary box belongs to the
threshold study. The comparison box belongs to the unturned
Handy Book leaf. All measurements start at the upper left.

On the isolated greyscale image, use pixels below 128 and follow
all four boundaries. Use every pixel of each boundary in an OpenCV
ellipse fit. The measurements record the centres, the short and long
diameters and the major axis in degrees clockwise from horizontal.
For each boundary divide local coordinates along the fitted axes by
the respective radii. Subtract one from the radius in that space
and multiply by the shorter radius in pixels. The table gives the
fifth and ninety-fifth percentiles of these residuals.

Add one pixel to exterior diameters and subtract one from interior
diameters to account for the half pixel between the boundary sample
and its neighbour. For the circles average the two diameters. For
the ovals keep both exterior diameters, removing the inclination of
the axes. In the wide No. 6 the major axis descends very little.
In No. 41 it rises by 0.72 degrees from left to right.

The three widths give the outer stroke, space and inner stroke
in that order. Each is half the mean reduction in diameter from
one boundary to the next. Draw the four concentric ellipses about
the origin, in eight equal arcs each. Round each width once at
its final scale, then use the cumulative widths as insets on both
axes. This keeps the fine rules equally thick at opposite poles. The transform fits these curves into the
earlier frame with its original advance. Use the paths in `glyphs/`
for the final outlines.

## Earlier examples

In each Handy Book group sample at half-degree intervals around
the bounding ellipse of the selected frame. Test pixels at quarter
pixel steps along the normal. Locate the outer edge and the next
three transitions at grey level 181. Count only divided pairs with
a measurable gap. The table gives the median and quartiles of those
three widths in page pixels. Circle No. 1 and oval No. 2 in this
copy show both strokes where the small later impressions are faint.
