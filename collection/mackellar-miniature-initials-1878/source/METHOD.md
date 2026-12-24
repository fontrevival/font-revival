# MacKellar Miniature Initials 1878

## First Series

The upper centre of page 743 in both Eleventh Books shows three rows
of four initials. A single letter appears between H and K. The name J
describes the form on the page. No separate I appears in this row.

## Reading the small scrolls

There are about a hundred pixels across each design in the larger scan.
Match the darker 1885 impression to the lighter 1878 printing by the
stroke edges. See the second crop and its alignment in `inventory.json`.
The registration in `tracing.json` samples both impressions at four
times their original linear scale.

A hand drawing helps to separate faint strokes from the paper. The paths
in `pen-guides.json` are in hundredths of a pixel from the upper left
corner of each crop, with the vertical coordinate increasing downwards.
These are guides to the engraved lines. Use the printed evidence for the
weight and curvature of the strokes.

In the registered image take the local mean over a Gaussian radius of
3.2 original pixels, subtract eight and limit the result to 78–217.
Subtract the grey value at each point. Smooth this contrast at 0.42
pixel. Combine it with the pen guide at the recorded ink weight, using
1.25 times the difference of 147 and the guide grey at 0.41 pixel.
Keep positive values. Remove marks under 6.4 square pixels and close
holes under 3.6. Smooth the mask at 0.55 pixel and apply the recorded
threshold to its ink coverage. Trace the surviving strokes.

Follow the hatching of the G in the clearer diagonal band of the second
impression. Check the long stems of A, B, D, J and M for tilt and turn the
whole design together. The fitted contours in `glyphs` are the final
drawings. See `measurements.json` for their bounds and the transforms
to the font grid.
