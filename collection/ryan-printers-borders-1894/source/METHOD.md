# Stock impressions and tracing

Central, Stellar, Ipsen, Nonpareil, Pica, Penstroke and other independently recoverable ornament stock.

Each design follows a bounded native source impression. The associated inventory keeps the larger plate context, stock numbers, contact proof locations and source decisions. Left and right versions of the same cast design can be recovered by reflection where indicated in the inventory.

All glyphs are assigned to Private Use Area codepoints. For repeating designs the source measurements show the columns spanned by one historically printed period.

The Pacific Coast Blue Book supplies stronger original impressions of the exact castings. The source records retain both native witnesses, positions, measured outlines and chosen threshold.

## Cincinnati comparisons

Recover the fine hairlines, links, spirals, beads and hatching of 29 border pieces on Ryan pages 366 and 367. Identify the shaded bead in No. 63 and the bevelled faces of No. 96. The Half Nonpareil and Nonpareil settings on pages 80 and 81 of the Cincinnati Type Foundry’s 1882 Fifteenth Book have their own numbers. Matching the curls, corners and spacing identifies the corresponding cuts. The Cincinnati printing in the American Type Founders Company specimen of 1896, part 29, printed folio 684, supplies the square bead of Nonpareil No. 217 and the separate double spiral at the end of No. 223. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.

The original Ryan crops, edge warnings and period readings in `inventory.json` describe that printing. For the revised entries, `current_impression` identifies the impression used for the drawing. The signed turns, reflection and line thresholds are retained with each recipe.

## Palmer & Rey comparisons

Recover the open links and ring corner of No. 284 and the fine stems, dots and crossing strokes of nineteen pieces from Nonpareil Borders Nos. 25 to 31. The double pica links and ring appear separately in Combination Border No. 3. Use the right link of the pair in the second position after checking the single first link. Compare the joining bars with both smaller settings. Trace the link and ring without including the adjoining pieces of the chain. Keep the two existing widths and the direction in which the corner turns. Match the nonpareil impressions on page 367 to the loose sorts below the two settings of Picturesque Combination Border No. 24 on pages 214 and 215. Character 14 repeats 17, a wave, and does not supply the single leaf and bead unit of No. 29. Read the slope from equal-height rows on each page. Turn the corner pieces to the Ryan orientation. Trace each stroke against the surrounding ink, keeping open the small counters and the thin rules. Keep the proportions of each impression within the previous drawing area.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Marder, Luse & Co. comparisons

Recover the scalloped turn, the narrow shaded corner and the open Greek key. The loose pieces on printed page 73 show the complete arc of Half Nonpareil Border No. 55 and its junction at the tip. The corner of No. 64 preserves all four notches on each arm. On printed page 74, Nonpareil Border No. 122 has the same open key as the smaller No. 86. It separates the straight flanks and keeps the horizontal ends square.

The comparison inventory in `marder-luse-1889-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Half Nonpareil waves

The two short waves share a 25-pixel period. No. 57 is deeper than
No. 62. The three long waves measure 50 pixels per period and about
six pixels from centre to crest. No. 58 is fine, No. 65 medium and
No. 87 heavy. Keep the light corner with the light row. The longer
corners appear in the Ryan book facing the other way.

The five strips each fill one advance. Start and end at the same
height with level tangents. Set another copy directly beside the
first. The corners are separate illustrations drawn to fit their
original frames. Match the scale of their waves when combining them
with the strips.

For a raster line, align copies to whole pixels. Some text renderers
round the origin of each character independently and can leave a faint
one-pixel seam. In a vector layout the periods meet exactly. For raster
output, render a line at 1,024 pixels per em before reducing it as one
image. At that scale each of these five periods has a whole-pixel width.

In the 1890 Chicago specimen use the detached turns for the corner
profiles. Check both full edges of the frame for each period and
amplitude. Remove the small slope of the scan before fitting a wave
to the middle of the stroke. Divide the ink area by the fitted centre
line length to estimate the line weight. Repeated scans show the same
impression. The narrow gaps and weights are approximate.

The measurements, crops and transforms are in `chicago-waves.json`.
The angles in degrees increase clockwise. The deviation is the root
mean square distance from the fitted wave along the vertical axis.
For each half wave draw a cubic from one extremum to the next with
horizontal handles of 36.5 percent of its length. At the turn place
a quarter circle between two such runs. Expand the centre line by
half the recorded width on either side. The editable final outlines
are in `source/glyphs`.

## Leaves and beads in Nonpareil No. 29

The single square above the Ryan caption for No. 29 has a straight
stem. Compare Chicago page 429 in the 1890 guide. In this setting
characters 13, 14 and 15 are the corner, the short section and a
strip four times as long. The separate No. 14 has a pair of beads
at the right, one on each side of the stem. In the Palmer & Rey
assortment on page 215, the character numbered 14 repeats the
curved stem of No. 17. Keep the two forms distinct.

Use the slender outer rules and small dots of the paler settings.
Rotate the detached Chicago corner clockwise to compare the two
round beads at the foot. Keep the opening around the right angle
and the two large dots separate. For a repeated line, use copies
of the same sort with no added tracking. To combine the short
and long pieces, set the short one at a quarter of the point size
of the long one and align the central stems.

The source boxes and transforms are in `chicago-border-comparisons.json`.
The outlines are in `source/glyphs`. Place repeated copies side by side
with no extra tracking. For raster output, set the line at 1,024 pixels
per em and reduce it as a unit to avoid fractional rounding at joins.

## Nonpareil R 114

The diamonds on page 368 surround a small open diamond. Set them on the two axes and retain the fine diagonals between them.

The frame contains 60 impressions. For each one, centre the
ink by its first moments and resample a square one repeat wide.
The median of the impressions and their quarter turns shows the
common outline. A single pen drawing of one arm supplies the
other three by rotation. The white centre stays open. The
horizontal advance is 1650 units.

The same arrangement appears on the insurance card on page 40 and as Unique Border No. 111 on page 135 of the 1904 Government Printing Office Job Room book. The joins on the Ryan page print more finely. Compare gpo-1904-unique-border-111.

The measurements are in `diamond-repeat.json`. The source
boxes use top-left image coordinates with exclusive right
and lower limits. The edits in `glyphs/` replace the outline
of the individual sample in the tracing recipe.

## Nonpareil R 104

Sixty squares enclose the R 104 label on page 368. A second setting in
the American Line Type Book of 1906 shows 26 squares in the six-point
row numbered 3J and one at each end of 2J. The stronger lines of the
later impression close the gaps in the fine outer rule on the Ryan page.

The entries in `square-repeat.json` give the centre of each cell and
the correlation with a common template. The boxes include a little
surrounding paper or the edge of the next impression. The coordinates
start at the top left, with right and lower limits excluded. Fit the
slope of the rows through the measured centres. Level each impression
and sample one pitch on a 198 by 198 grid. Take the median of the
impressions and their quarter turns separately for each book, then
give both examples equal weight.

Draw an eleven-unit rule with outer edges 94 units from the centre
on that grid. The four petals meet on the axes around a round opening
41 units across. Scale to the original advance of 1611 font units.
The before and after correlations compare the rendered outlines,
on white paper with a Gaussian of standard deviation 5.5 grid units,
with the median for each book. Set successive squares without tracking.
