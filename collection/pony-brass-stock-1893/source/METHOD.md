# Historical source and outline method

The original brass catalogues describe these pieces as individually supplied stock. The native page crop preserves the published design. Thin plain extensions and named heights of a repeated construction appear in the original inventory. Distinct centre details provide the basis for each divider, and the separately ordered ordinary page of electrotyped braces is recorded with their earlier equivalents.

The original reader images and native coordinates are retained. The inventory records each represented or unresolved impression and the nearest catalogue shapes.

## Fitting the brass dashes

Restore the continuous hairlines of seventeen brass dashes on page 372. Identify the centre marks, bead counts and direction of the points. The Handy Book of 1876 on page 23 provides additional impressions of the forms in Nos. 61, 78 and 83. The measurements and the published numbers follow the Pony specimen.

The file `mackellar-1876-comparisons.json` records all seventeen
measurements. The original numbered Pony strip remains the primary
source in each case. Compare its centre and taper with the 1876
Brass Dashes Nos. 52, 50 and 8 respectively. The Philadelphia numbers
identify that book's stock. The left end of Pony No. 78 has a gap
where its ink fades. Both editions have an unbroken right arm.

Coordinates are relative to the upper left pixel of the original
study box on page 372. For each pixel subtract its grey level from
240 and clip negative results to zero. Fit a straight line by weighted
least squares on the outer quarters, outside the central 50.6 per cent
of the strip and within four pixels of the mean height of the ink.
Sum the weights within twelve pixels of that line in each column.
Divide by 240. The intervals give runs of at least two columns
above 2.45 pixels in this profile, with the end column excluded.
Find the centre by minimizing the absolute difference between the
left and right profiles over their inner 111 columns.

Place the two arms on one axis and pair their widths about the centre.
The measurements give the half span and the width of the ruled line.
The shapes of the cusps, the corner radii, the inner beads and the
smallest triangular stops interpret the printed edges. Carry the
line through faint impressions to the observed ends. In No. 88 the
larger box includes the full line at both ends. The fitted paths
in `glyphs/` supersede the threshold studies.
