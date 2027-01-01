# MacKellar Old Style

The 1892 Compact Book calls the settings on pages 114–116 the MacKellar
Series, Old Style No. 9. The American Type Founders Company specimen of
1896 names the MacKellar Series on page 81 and numbers it Old Style No. 70.
Both show 6, 8, 10, 11 and 12 point. Compare the low bowl and sweeping tail
of Q, the hook on J and the short curved foot of R in both alphabets.

## The text

The biography of Thomas MacKellar on page 116 gives the capitals, figures
and the lowercase through y, including q in “question”, x in “except” and
j in “job”. The z follows the one in “recognized” in the large setting on
page 81. Page 37 provides a second x in “Mexico”. Compare the colon after
“importance” on page 81 with the full stop after “type” on page 116.

Retain the ampersand between the two initials in “J. & J. Harper”, the
quotation marks and question mark in the opening lines, and the four joined
forms in “five”, “Cliff”, “office” and “gruffly”. Use dlig to select the
ligatures, smcp for small capitals from lowercase or c2sc to convert capitals.
The two straight keyboard quotes share the closing quotation shapes.

## Small capitals and fitting

The small-cap line under the six-point setting on page 81 gives the entire
alphabet. The eight-point line reaches U and the twelve-point reaches N.
Compare both with the nine small capitals of “YOUNGSTER” on page 116. The
source box for each letter appears in inventory.json. The larger words and
alphabet rows show the serifs and counters more clearly. Small Q retains the
separate sweep under the bowl. Fine strokes of the small Q, V, W, X and Z
and the ordinary z are fitted directly to their impressions in fine-strokes.json.

Read coordinates from the top left of the supplied image with the far edges
excluded. Bicubic enlargement precedes filtering, thresholding and selection
of components. Local inclinations follow the bottom edges of the type along each line,
using the median slope from five ink thresholds. Use the adjacent capitals
for the figures with their mixed baselines. Apply these rotations to the
traced curves before scaling and rounding. The original character advances and glyph order
are preserved. The body height is about 467 units and the nominal cap height
is 700. The 6 and 8 rise above the other figures.

To reproduce the CFF OpenType master, use the pinned dependencies and
Potrace 1.16 from the repository root.

    PYTHONPATH=scripts python collection/american-type-founders-company-mackellar-old-style-1896/source/prepare.py --output mackellar.otf

The import command converts that master to source/font.ttx for normal builds.
