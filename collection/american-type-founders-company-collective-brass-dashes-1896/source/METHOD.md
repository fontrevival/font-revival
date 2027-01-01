# Brass Dashes

Each design is traced from the clearer of the registered Philadelphia impressions. The original 1878 and 1885 catalogues show all 106 numbers on their brass dash plates. The 1892 setting supplies higher-resolution impressions for a group of smaller numbers. The two American Type Founders Company plates locate each item in the 1896 collective specimen.

The stock register records each source rectangle in reading orientation. For each delivered dash it records the angle of the original straight arms, the rigid grayscale rotation and the bounds of the aligned crop. Run python source/reproduce_crops.py from the family to compare every extracted pixel against the original plate. The font tracing recipe records each ink threshold and exclusion. The source impressions determine the relative proportions of the ornament and its arms.

Forty further order numbers share an ornamental design with a different body, rule length or a previous collection entry. Their canonical links are recorded in the stock register.

## Fine rules

Some faint sections fall just below the contrast of the rest of the dash. Nos. 86 and 90, for example, have a fine rule between the centre and the small beads. These same arrangements appear as Nos. 217 and 214 on printed page 90 of the Cincinnati Type Foundry specimen of 1882. The Philadelphia impressions preserve a faint line all the way across.

The local thresholds in `tracing.json` follow the darker row of pixels in each weak section. Each new adjustment is confined to three rows of the aligned crop, with two columns of overlap on each side. The measurements and earlier recipes are in `fine-rules.json`. The separated elements in Nos. 70 and 78 retain the spaces seen in the repeated impressions. The primary sources, registered crops, advances and encodings are unchanged.

## MacKellar impressions of 1892

Complete the left terminal of brass dash No. 16. Keep both diamonds clear of the larger centre. Distinguish five related numbers in the stock register. Compare No. 16 on page 22 of the 1892 MacKellar specimen and page 28 of the 1878 and 1885 specimens.

The comparison inventory in `mackellar-1892-comparisons.json` pairs the original citation and tracing settings with the selected Philadelphia impression. Native coordinates start at the upper left of each reference image. Fit each drawing proportionally within its previous frame and keep its advance.

### Terminals and centre stops

In the stock register Nos. 31, 53, 60, 63 and 69 refer to MacKellar
Brass Dashes 1892. Their four occurrences distinguish the triangular
stops, round beads, small inward points, tapered drops and capped
ends. Use the complete 1892 rectangles for these five and for No. 16.
The crop reproduction script retains the earlier alignment of No. 16
as a threshold study. Its left boundary cuts through the hairline.
The full arm starts at column 3132 after a counterclockwise quarter
turn of the original page.

Read the numbered impressions in the direction given by reading_rotation,
in degrees counterclockwise. Leave six pixels at either end of the ink.
At grey level 133, project the central 27 rows along the line and take
the longest run, bridging gaps of up to eight pixels for this measurement.
The intervals for ink_span are half open.

The sections list each sample column and the count of pixels darker
than 130. The terminal centres give the average coordinates of the ink
in 77 columns beginning eight pixels in from each end. Their joining
line gives the slope in degrees before correction. Set the ends on one
axis, pair the two measured halves and retain the fine connecting rules.
Coordinates in the fitted paths use the centre of the dash as origin.
The transform takes these local coordinates into font units.

For No. 16 the path in glyphs/ follows the full span and supersedes
the short left arm in the threshold study. The slight separation
between the diamonds and the central bead is visible in both the
1878 and 1892 impressions.

## Rules in newspaper columns

The Printers’ Handy Book of Specimens shows the numbered dashes on
page 23 and the same centres on rules of varying length in the sample
newspapers. The `handy_book` entries in `registered-stock.json` locate
29 impressions. Compare each group at the same scale using the outer
stops, the central figure and the distance between them.

The diamond of No. 6 is higher and broader than the beads on either
side. Compare dashes A and H in the [Government Printing Office specimen
of 1904, page 66](https://archive.org/details/specimenbookofty00unit_0/page/n137/mode/1up).
Boston Job Dash No. 53 has a narrow diamond the height of its neighbours.
In No. 18 the centre is round. The height and spacing of all three beads
on page 23 recur on pages 71 and 79.
