# Ornamental brass dashes

Each numbered piece was located in the 1878 and 1885 editions. Thirty-two numbers are also individually registered in the 1892 book. The complete outline determines the chosen impression, including terminals, narrow connections, shading, and open counters. The registered crops retain separate internal details and are squared to the measured terminal inclination. The inventory records shorter gauges, previously released equivalents and improved impressions under their existing identifiers. Run `python source/prepare_dashes.py` in the family directory to regenerate the threshold studies registered in dash-registration.json.

## MacKellar impressions of 1892

Recover the full terminal waves and refine the shading, rings and hairlines of fifteen dashes from page 21 of the 1892 specimen. The longer view of No. 27 reveals a further 73 pixels at the left. Compare the 1878 and 1885 impressions of No. 34 with the larger graduated rings in 1892.

The comparison inventory in `mackellar-1892-comparisons.json` pairs the original citation and tracing settings with the selected Philadelphia impression. Native coordinates start at the upper left of each reference image. Fit each drawing proportionally within its previous frame and keep its advance.

### Whole strokes and shaded beads

The comparison boxes include both ends of the rule. In reading
orientation the extent shifts give the offsets of the left and right
ends from the first locator. The larger crop adds six pixels of paper
at each end. Turn the upright page clockwise to read these dashes.
The earlier registered images remain available for comparison.

For each sampled column, take the ninetieth percentile of the grey
values as paper and smooth this paper profile across the width with
a Gaussian of radius 12 pixels. Intervals list the rows where the ink
falls at least 56 levels below local paper. The next sample after
each run gives its far edge. The columns include the full crop margin.

Dimensions in the fitted paths use source pixels about the centre of
the ornament, or the complete crop for No. 26. No. 27 uses the level
of the terminal arms as its vertical origin. Level the arms and pair
corresponding strokes. Keep the shaded sides of the eleven rings in
No. 34 facing the same way. The half array gives the horizontal
distance from the central ring and the horizontal and vertical radii.

In No. 16 the short divisions in the left spear run together. Follow
the clearer right side for their spacing and count. The shading,
paired curves and bead openings are fitted interpretations of the ink.
The editable drawings in glyphs/ take precedence over the tracing
settings for these numbers. The transform in each comparison maps
the fitted coordinates to font units.
