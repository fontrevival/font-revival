# Historical source preparation

Printed pages 10–48 of the 1889 Boston Type Foundry specimen include
illustrated prices for composing-room equipment, pressroom supplies,
printing presses, bindery machines and mailing equipment. Each drawing
links to the corresponding numbered page, PDF location and archive leaf.
The original JP2 leaves preserve printed model names, captions, prices,
and context.

`inventory.json` identifies each reusable design and records its setting.
The equipment sequence numbers are editorial locators. Printed model
numbers and distinct product configurations are recorded separately.
Alternate views of the same basic chase and a dimensional variant of
printers’ furniture refer to their existing drawing within this family.
Image-similarity candidates support manual comparison of source details.

`crops.json` records the exact rectangle in native pixels and any
measured cleanup polygon in an 850-pixel-wide reading copy. These
polygons remove adjacent letterpress or a neighbouring illustration
while preserving the complete original object. Diagram annotations,
maker marks and product lettering stay with the illustration. Geometry
preserves the draughtsman’s perspective, edging, tilt and proportions.

The lossless grayscale drawing crops are the repeatable tracing inputs.
Paper illumination is estimated with a 97-pixel local maximum, a
Gaussian blur of sigma 16, and a floor of the 96th percentile minus 3.
This corrects paper colour and lighting across each crop. Reproduce the
crop pixels with `reproduce_crops.py` using the repository’s optional
`requirements-display.txt` for NumPy and SciPy.

`tracing.json` records the Potrace 1.16 curve fitting, thresholds and
component filtering. The monochrome recipe for some light impressions
uses a higher threshold or a recorded local threshold so fine
structural lines remain visible. The three regions correspond to
strong, intermediate and pale normalized ink. The native masks are
separated before fitting their paths, keeping the three bands in the
same frame. Tonal artwork uses the private glyph overrides.

Very dense canonical paths are also available as SVGs. The font
assembles their overlapping portions through default OpenType
`ccmp` shaping. Only the last part advances. A reviewed compatibility
outline gives unshaped applications the same character code and
spacing. The split preserves the full engraved drawing when shaping
is enabled.

## Cincinnati comparisons

Recover the fine dividers and front rails of thirteen cases, a galley-top cabinet, the Universal rule shaper and the Cincinnati Army press from the 1882 impressions. The Fifteenth Book shows the Army press on xxiii and 8a, the rule shaper on 9a, the cases on 15a and the cabinet on 16a. Separate readings of the top and bottom rails support the small rotations of the cases. The interrupted top edge of the lead case makes its lower rail the better guide. The oblique sides retain the perspective of the original engravings. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.

For the more detailed engravings, the OpenType ccmp feature places sections of the full outline together. Only the final section advances. Applications without shaping can use the base outline at the same width.

## Palmer & Rey comparisons

Restore the full annex type case, finer tool lettering and details of the cabinets, stand, roller, fountain, mailer and cutters from the Palmer & Rey price list of 1887. The annex case shows an additional tier above the edge of the earlier crop. The larger Pica standard stick preserves the scale on the near edge. Compare the horizontal compartments, pulls, body lettering, screw heads and ground lines in the surviving impressions. Read the fine and dark strokes at local thresholds. Fit the drawings proportionally to their established frames after any correction measured on straight members.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Cincinnati machinery in the 1888 Compact Edition

Recover the feed board, cutter frames, composing sticks, padding boxes and galley rack in the printing equipment plate. Compare the surviving impressions in Cincinnati’s Compact Edition of 1888. Use its Country Cylinder and Clipper views, Sanborn cutter and two padding boxes. The Boston scan has the full Boss handle, finer shading on the two composing sticks and the credit beneath the Autocrat stand. Keep the existing Boston crops for those four and trace the details at local thresholds. The comparison inventory records the locations of both printings.

The comparison inventory in `cincinnati-1888-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Chicago equipment impressions

Separate the ink in the kettle, composing sticks, proof planer, Peerless machines and wire binders. The 1890 Chicago guide shows the kettle on page 46 and the composing sticks on pages 48 and 50. Turn the Albion half a revolution to match the catalogue orientation. The Jones proof planer on page 94 has lettering on the curved foot. Peerless appears on the power cutter on page 103 and the job press on page 117. The patent notices beside the binder on page 145 and the Little Office Seeker name on the stitcher on page 151 belong to the illustrations.

The comparison inventory in `marder-luse-1890-comparisons.json` pairs the original citation and tracing settings with the selected Chicago impression. Native coordinates start at the upper left of each HathiTrust page image. Local thresholds separate the hatch lines from their shadows. Fit each drawing proportionally within its previous frame and keep its advance.
