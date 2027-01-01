# Page ornament sources

The 1878 and 1885 frontispieces share the same picture and framing. The lighter scrolls survive clearly in the Library of Congress copy. The preparation script separates these strokes from the paper tint before a slight clockwise rotation squares the horizontal and vertical rails. It also isolates the two foliate sprays on the 1885 brass-braces page by removing connected ink from the adjacent rules and wording. The engraving itself supplies both sprays and the middle pendant. Run the included source preparation script to reproduce these two working images from the archived originals.

The frames on pages 226, 237 and 250 each repeat one piece four times. The inventory gives the individual positions. See the entries for Nos. 177 and 171 below for the two corners also printed on the stock plate.

The 1878 quadrate plate preserves the thin open loops and small central dots cleanly. Two opposite impressions on the middle diagram and the repeated rim on the outer diagrams also appear in 1885. The individual native rectangles and deskew angle are in quadrate-ornaments.json. Run prepare_quadrate_ornaments.py to regenerate both registered images.

Glyptic’s companion sorts occur in the original design patent and on three later specimen plates. The 1892 printing preserves the fine rays and spindle beads, and the narrow lance points. The 1885 trefoil preserves the central open ring and both curled terminals. The 1878 print separates the two clusters of three small beads from the divergent strokes. Local exposure in the two bead regions preserves the ink edge, while a lighter exposure recovers the thin strokes. Native rectangles, exposures and comparison locations are in glyptic-ornament-registration.json. Run source/register_glyptic.py to regenerate the registered impressions.

## Cincinnati comparisons

Recover the separate terminals of the floral corner on page 250 from a Cincinnati impression without the adjoining rules. The ornamental corners on page 195 of the 1870 HathiTrust PDF identify the same engraved elements. The 1882 catalogue shows them again at printed 83c, archive leaf n116. The inked shapes from those later Cincinnati impressions are fitted to the established frames and advances. The inventory in `cincinnati-impressions.json` preserves the earlier recipes and identifies both Cincinnati showings.

## Garibaldi Script

Compare the last line of Garibaldi Script on page 72 of the 1878 and
1885 editions. At the end of *Chin* the hairline continues past the
letter, curves above the full stop and returns in a tight spiral. The
pointed stroke crosses the outer loop on the right. Compare the ordinary
exit of n in *Admission* on the same line.

Follow the uninterrupted curve in the 1878 copy. The first stroke begins
at the fine join beyond the n. The measurements in `inventory.json` give
the lower edges of the letters beside the ornament in native pixels.
Level the rising line by turning the drawing 0.83 degrees clockwise.
The widths of the finest strokes and the contact at the crossing are
approximate. The fitted outline is in `glyphs/uniE00E.json`.

## Branch border

On page 97 of the 1878 book the blank joints separate thirteen long
pieces across the top of the frame. Immediately below the upper left
corner a short piece fills the space before the first long upright.
It has its own grain and a single arched knot. Check the opposite
short piece at the lower right. The other corners repeat the crossing
of the two twigs and their diagonal binding.

Compare the top of page 88 in the same volume and the stronger ink
on page 96 of the 1885 printing. The opening below the first knot and
the small projections in the grain are clearest when the impressions
are examined together. The two cuts of Lindsay’s Long Primer Border
No. 1 have a different joint and a rectangular step on the repeat.

The top rule slopes down to the right by 0.585 degrees. The fitted
paths set the pieces square and continue each edge at the join.
The short and long pieces occupy 520 and 1040 font units. Both have
their axes 425 units above the baseline. The corner meets them at
its right edge. Its lower join is centred at (285, 335). The
three strokes at every join have the same spacing.

The native rectangles, joint positions and other printings are in
`branch-frame.json` and `inventory.json`. Run `register_branch.py`
to reproduce the comparison crops. The editable curves are in
`glyphs/uniE00F.json`, `glyphs/uniE010.json` and `glyphs/uniE011.json`.

## Lady Text

The numbers on page 515 of the 1885 Eleventh Book label separate
pieces used beside and below the letters. See the dividing rule
on Ronaldson pages 99 and 99a. No. 5 sits at the foot. The two
downward arms above an open ring at the other end of the rule
correspond to the head of No. 7.

Read both rows on page 377 of the 1892 Compact Book. The order
from the left is 2, 3, 4, 6, 9, 8, 7, 5, 1. The 24 point row
shows the two loops at the ends of No. 5, the open triangle of
No. 2 and the diagonal across No. 8. The 1897 New York impression
on page 384 confirms these strokes. The same Nos. 1 to 9 appear
on page 538 in the 1896 collective specimen. In that setting
No. 8 is turned halfway around and some openings fill with ink.

The recipes use native rectangles with right and bottom edges
excluded. See `lady-text.json` for measurements and the order of
the other impressions. The centre lines follow the larger 1892
setting, with the slight lean removed. The small spaces within
the loops and the change of weight at the terminal dots are
fitted against the clearer impressions. Edit the fitted paths
in `glyphs/uniE012.json` through `glyphs/uniE01A.json`.

## The divider on page 543

Look between Wassail and Tankard on page 543 of the 1878 and
1885 Eleventh Books. The same setting on page 264 of the 1876
Handy Book omits the divider. The point above W on all three
pages supplies a further impression of the upper terminal.
See MacKellar Handy Book Ornaments 1876 for the initials.

The inventory gives both rectangles in the original scans.
The clearer 1885 impression supplies the major curves, with
the lighter 1878 printing used to separate filled triangles.
Use half turns of the upper terminal and one hooked side
spray to recover broken lines in the other half. The wiggle
at each end belongs to the piece. The two terminals share
one vertical axis. Edit the curves in `glyphs/uniE01B.json`.

## The curled C on page 208

The heading reads Condensed Clarendon. The projecting arm
on the left, the short spur at the top and the curled foot
recur in each word in 1878 and 1885. The upright and the
curl meet above the lower curve of C. The right side stays
open. The type below the heading has simpler capitals.

I fitted a single outline to the four positions. The right
initial in the 1885 book has the clearest outline. I used
the left one and the lighter printing of 1878 to check the
opening above the round drop at the foot. The exact width
of the thinnest stroke is approximate.

Use glyphs/uniE01C.json for the curves. In the inventory each
scale and translation gives a placement on its upright page.
Subtract 42 from the outline x and subtract the outline y
from 842. Multiply the resulting coordinates by the two
scale values and add the corresponding translations.

## Corner on page 226

The frame around Antique Condensed repeats a numbered ornament.
Compare No. 177 on page 593 of the same volume. The two diagonal
bars, the three-lobed drop and the pointed outer leaf agree even
where extra ink joins the small central marks on page 226.

Use `mackellar-1885-p593-corner-177` from
`mackellar-corners-and-centre-pieces-1885` at U+E025.
The upper left impression on page 226 is a quarter turn
anticlockwise from that drawing. The former identifier
`mackellar-1885-p226-rule-corner` and U+E007 are reserved
in this family. Its source, positions and earlier recipe
are retained under reservations in inventory.json. All
other positions keep their previous codepoints.

## Corner on page 237

The Antiques frame repeats No. 171 on page 593. The two
swells on the outside arcs and the small inward turns at
the ends of the crossed oval agree in all four positions.
For the upright ornament use `mackellar-1885-p593-corner-171`
in `mackellar-corners-and-centre-pieces-1885` at U+E018.
Its orientation matches the upper left corner of this page.

The earlier drawing followed the lower left print turned
clockwise and included a fleck from the adjacent rule.
Its source positions, tracing recipe, former identifier
`mackellar-1885-p237-rule-corner` and reserved U+E008
are recorded under reservations in inventory.json.
