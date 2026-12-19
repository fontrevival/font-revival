# Geometric Italic

The Double Pica lines “PLEASING SCENES” and “Taking Retrospective Glances”
on Palmer & Rey p. 107 establish the principal proportions. Their capitals
measure about 93 pixels, including the ink. Short lowercase letters are
61–63 pixels tall. The stems of G, I, P, R and o shift to the right by
about 24 pixels per 100 pixels of rise. The hook on Q appears in both
“Quickly” and “Quick” on Cincinnati’s job type p. 107. Boston’s 5-point
line “RELATIONSHIP BETWEEN TEXT AND THE DECORATION” supplies the capital X.
The small source shows four serifs and two crossing diagonals. Their exact
lengths follow the larger capitals. The 1896 plate supplies j, q and 7
and explicitly names the originating foundry.

## Reading the sources

The source index in `inventory.json` starts at zero in `font.json`. Boxes
start at the upper left of each original page and exclude their right
and bottom coordinates. Rotate crops counterclockwise by the recorded
angle. To inspect the straightened stems, add 0.24 times the downward
pixel coordinate to each column position. Read the black runs below
the recorded grayscale threshold. In a crowded setting the native box
can contain a tip of an adjacent serif. The inventory records the
isolated ink in the aligned row, with dimensions in pixels. Character
offsets within a line exclude spaces and count the joined fi as one sort.

## Drawing the letters

The first two entries in `centres` in `tracing.json` hold upright
sidebearings. Each remaining list is a connected series of pen centres
in alternating x and y values, in units of one thousandth of an em,
with positive y upwards. They are hand measurements of the actual
letters. A repeated first and last point closes the line. The drawings
retain the flat foot on V, the short upper stem at the centre of W and
the cross-stroke through the base of Q. The joined fi on Boston p. 93
comes from “significance”. Its crossbar continues through to the i.

Straight strokes repair gaps in the impression. The common 20-unit pen
corresponds to about 2.7 pixels on a 93-pixel capital. Ascenders rise to
659 units and short letters to 461 against 700-unit capitals. The joined
strokes use mitred corners and a shared slope of 0.24. The figures sit
centred on 582-unit widths. The word space, sidebearings and pair
adjustments are editorial. The historical body labels identify the
impressions used to draw a single scalable family.

## Preparing the master

With the project's `requirements-tracing.txt` environment and `scripts`
on `PYTHONPATH`, run `prepare.py --output geometric.otf` from this
directory. It expands the pen lines with skia-pathops 0.9.0 and checks
the encoded outlines against `companions.json` before assembly.
The regular build uses `font.ttx`. The proof in
`../specimens/source-review.pdf` pairs each printed character with
its redrawn outline. Use a text shaper with standard ligatures enabled
to compare the joined fi with Boston’s setting.
