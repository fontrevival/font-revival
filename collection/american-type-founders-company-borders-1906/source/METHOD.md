# American Type Founders Company Borders 1906

## Bulfinch Borders

The American Line Type Book identifies the two characters on page 729.
The archive labels that leaf 725. The printed foot reads 729. The
smallest setting is 10 point. At 12 point the printer shows the books
and the flowers each forming an independent border. The interleaved
rows above and below demonstrate how the two pieces fit together.

The page 525 arrangement with the imprint of the United States Friendly
Company leaves clear space between the larger impressions. Use the
second book and second flower in the upper row as the two primary crops.
Compare the other three isolated examples of each and the five characters
in the 48 point line on page 729. The two references are upright archive
images. The inventory records the page numbers, crops and ink extents
separately for each repeat.

## Drawing the characters

For comparison, separate the largest connected ink shape at grey level
118. Measure the top and bottom at each end of the shape within strips
16 pixels wide. Take the mean of the two right-minus-left differences,
divide by the distance between the strip centres and take the arctangent
to find the rotation. Register each example on its centre with a mean
ink dimension of 264 pixels. The inventory gives the small counterclockwise
turns used in this comparison. Keep the original scans and proof crops
in their printed orientation.

The editable contours in `glyphs/` refine the initial tracing from
`tracing.json`. The book has fifteen short and long marks on the right
page. Retain the uneven lengths and the wavy page edges. Follow the
straight sides of the cover through the slight wavering in the ink.
The flower has overlapping tiers of pointed petals. Draw the visible
edge of each petal up to the next one. The four-lobed pendant and the
paired curled feet recur on both pieces.

The large line on page 729 spans about 265.25 pixels per character.
Ink height is about 264 pixels. Both pieces have a 1740-unit advance
and 1728 units of ink height. Set consecutive pieces without spaces
for a repeating border. Set the line advance to 1740 units for a
square grid.

## Arlington Borders

Page 730 gives seven pieces in each of two sizes. The 6 point panel
numbers the pieces. The 12 point panel leaves them unnumbered. The
letters A and B in the inventory distinguish these two panels, and the
B suffixes give the corresponding positions in the key. Use the larger
impressions for the bead, short bar and three corners. The dotted corner
is a single group in the numbered key. Its top arm supplies a clear large
example of the short bar. The longer bars occupy three and six units in
the large key and four and eight units in the small one. Keep all four
lengths. A unit is one bead including its space.

The caption under the Chapmans advertisement on page 391 names No. 234.
The long bars there span about 256 pixels, the shorter ones about 128,
and the corner about 94. These dimensions agree with the smaller setting
of No. 255 on page 730. The inventory keeps the caption and the measured
match separately. In the inner double frame on page 730 the circular dots
are flanked by beads. The inventory records those dots as partial examples.
A few corner crops enclose parts of adjoining frames. Exclusion boxes
identify that ink in the original page coordinates.

## Colonial Border

The lower panel on page 730 numbers nine pieces. The C prefix refers
to this panel. The straight link (1) is a plain rectangle also present
in the Boston book. For a matching join use a rectangle 576 units wide
from y = 1280 to y = 1664, or extend a straight end by 576 units.
Pieces 2 through 9 include a terminal, four different repeats, two
corners and a fork. The fork joins the two compartments on the page.
The small open frame on the left shows a pair of button terminals.

## Setting the two borders

Both sets use 576 font units per square. The top row is centred at
y = 1472 and a three-row corner spans y = 32 to 1760. Place consecutive
pieces without spaces. Arlington leaves daylight between the pieces.
Colonial joins on a 384-unit edge. Rotate corner pieces about the
centre of their 1728-unit square. The fork's stem is central.

The printed bars rise or fall slightly across a run. Centre each
piece and compare it to the key with a single scale and a small
rotation. The drawing grids have 66 units per square for Arlington and
33 for Colonial, measured right and down. The inventory records the
affine maps from this grid into the original crops and into the font.
The overlap is the Dice coefficient for the registered ink masks. Use
the repeated bars to distinguish shallow changes of stroke from isolated
edge damage. The finished cubic paths straighten the rows and square the
terminals while retaining the small swells visible in the key.

## Frames on pages 380 and 388

The Printer and His Towel has six rectangular rules. From outside to
inside the first five are closely spaced. A wide band of paper separates
the innermost from these five. The two heaviest lines are the second
and third. Keep them distinct even where the ink spreads at the gutter.
The woman and towel belong to the separate cut numbered 5785A.

The Dresswell advertisement has a uniform rule across the top and on
the left. The bottom edge starts at the same weight and broadens after
about a sixth of the width. The right edge begins to widen almost at
once. They meet in a dark point at the lower right.

Remove the copy inside each frame. Coordinates in erase refer to the
unturned crop and include both endpoints. Sample each side across
47 strips, each 29 pixels along the rule. Measure the width of the
outer shadow from the two crossings of grey level 115. For the six
rules measure the centres of successive dark bands and estimate the
ink widths from their integrated darkness. The inventory records the
47 positions with the centre and width of each stroke in source pixels.

Use straight lines fitted to the inside of the shadow frame and the
outermost rule of the tall frame to find the four corners. Square each
opening before drawing the rules. Preserve the different distances
between adjacent rules. Round the fine intervals on a sixteenth-unit
grid and check that all six remain distinct after conversion to the
integer TrueType grid. All six rules separate at 2048 px in the desktop
proofs. Use the vector artwork for print. At smaller screen sizes, the
closest rules may merge. These are complete frames. The Gothic headings
locate the examples in the book.

## Chap-Book Borders

Pages 772 and 773 give the numbers. A number can mean different
things at different sizes. For example, 10J is a striped arch at
18 points and a round-centred rosette at 12 points. The numbers
in the J series therefore include the historical body. In contrast,
51D, 52D, 53D and 54D at 12, 18, 24, 30 and 36 points have the same
forms. Draw each once from the largest setting. A separate impression
of the vase marked 54D accompanies the three narrower pieces. The
rightmost vase beside the row of 30 point 54D ends abruptly in print.
The inventory marks this fragment separately.

The inventory locates 1,352 whole impressions across eight leaves.
The entry for each drawing lists its observations. A further entry
under shared_designs locates the square numbered 3J, also printed at
the ends of the neighbouring 2J row. The same square appears in John
Ryan’s 1894 specimen as Nonpareil R 104 on page 368. Its drawing and
the comparison of both settings belong to Ryan Printers’ Borders.

Use the following settings to check the common elements.

- Page 73 uses the striped 6J scroll 192 times around the copy.
- Page 151 gives two rows for the headpiece and a small initial frame.
  The small frame has four steps numbered 11J and eight arches
  numbered 10J.
- Page 169 uses 296 pendant buds and four corner leaves. The printed
  page number differs from the archive metadata.
- Page 244 groups the saws in fours and turns alternate groups.
- Page 381 supplies another seventeen impressions of the hourglass.
- Page 412 gives a frame of 120 knotted leaves. The ends of the
  eighteen-point 8J setting show two further orientations.

### Measuring a repeat

Coordinates start at the upper left of the native greyscale scan with
pixel centres at integers. Right and bottom limits of boxes are excluded.
The primary box gives one tile at the largest body, generally an isolated
impression when available. Observation boxes retain some surrounding
paper and sometimes the edge of a neighbour. Each grey_sha256 covers
the uncompressed eight-bit pixels of the indicated box in row order.

Start at the centre of a tile of the indicated grid size. To place it on
the page, reflect left to right when recorded, multiply by scale, then
rotate clockwise by turn plus skew in degrees and add centre. A setting
label names the printed group, including any use as a corner for a
different number. Bare numbers before frame, initial, headpiece or order
refer to printed pages.

Fit a template in each observed orientation by normalized correlation.
Estimate the skew from the slope of each row of centres, using the page
median for short rows. At the largest body refine the fits against the
median of the registered impressions. Sample at four pixels per grid
unit with cubic interpolation. Map grey 38 to black and 202 to white
and take the median at each position. Compare opposed turns of the
rosettes, the rows of dots and the pairs of narrow openings to recover
weak details.

The drawing in each glyph file follows these measurements. The single
trace shows the primary impression before the outline corrections.
Straighten the rules, open the fine engraving, retain distinct tips and
leave the curls free of the adjacent pieces. The smallest apertures in
the striped scroll, dotted rosettes and dotted pod are approximate.
The saw occupies four squares of 864 units each, centred vertically.
Other squares are 1728 units high. The three narrow D designs each
occupy half a square in width. Wide designs have double width.

Set the repeating pieces without added tracking. In the eighteen-point
rows alternate 8J and 9J with their respective reflections. The end
pieces are 13J and 14J respectively. In the twelve-point group, 9J
also serves for the ends of 6J and 7J. The two trefoils for 8J differ
by a quarter turn. In the six-point group, reflect the corner leaf
of 1J and turn the end of 4J halfway around to close the opposite end.
