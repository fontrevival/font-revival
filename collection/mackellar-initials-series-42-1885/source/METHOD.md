# MacKellar Forty-Second Series Initials

Page 747 of the Eleventh Book, 1885, prints all twenty-six letters.
The height of each capital body sets the scale. Its engraved figure
may project above the top serif or well below the baseline.

## Three impressions of A and B

The 1892 Compact Book prints A and B on page 480. The larger upright
camera image resolves the fine threads of the ornament in A and the
folds of the ribbon in B. The same two letters appear as Series 442
on page 709 of the 1896 American Type Founders Company volume. The
heavier inking there helps distinguish faint strokes from the paper.

Register both additional impressions to the 1892 image with the
affine maps in `impressions.json`. For a study at three times the
camera dimensions, take black and paper levels of 43 and 174 for
1892, 10 and 253 for 1885, and 37 and 228 for 1896. Mix the ink
densities in proportions of 58, 23 and 19 percent respectively.
After a Gaussian blur of 0.48 camera pixel, follow the contour at
38.3 percent ink. Smooth the feet and apex of A and the two bowls
of B by hand. Preserve the lightly engraved leaves, staff and wings.

## Upright stems

Use the 1885 image to measure horizontal and vertical edges separately.
For example the two sides of the F stem lean by 1.07 and 0.88 degrees
while the long top edge is nearly level. Straighten the long edges
in the lettering without squaring the leaves or the folds of the
ribbons. Keep a narrow gap between the right stem of N and the frond.

TrueType and both web fonts keep the origin of each OpenType outline.
Some control points extend beyond the visible edge of the curve.

## Reproduction

The native boxes in `tracing.json` and `prepare.py` reproduce the base
study. The collection build applies the individual pen drawings in
`glyphs/` to `font.ttx`. The coordinates there are font units with
positive y upward. The space and sidebearings are digital additions.
