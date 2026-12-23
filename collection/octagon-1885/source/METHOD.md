# Octagon 1885

William F. Capitain’s United States design patent D16,105 of May 26,
1885 shows two alphabets, four paired vowels, the figures and marks.
Palmer & Rey print the same letters as Octagon Inclined on page 162 of
their 1887 specimen. Compare the crossing of M in *Mining*, the X in
*MEXICAN* and the long bar in 7. Marder, Luse & Co. give the patent
date beside Octagon on page 51 of their 1889 abridgement.

## Outline construction

The 1890 guide, page 354, specifies that the sizes align at both the top
and the bottom. The large E in *EAGER* has a left edge advancing about
0.323 pixel to the right for each row downwards. The F in *Fate* gives
0.325 and the stem of p in *Anticipating* gives 0.325. The incline of
the face is to the left. The top bar of E and its lower arm run parallel.

Follow the centre of each stroke. The ordinates in the drawing program
run from 0 to 100 through the capital and from 33 to 100 in the short
lowercase. Keep the flat edges and diagonal corners in the bowls of
B, O, D, 6 and 8. The small triangles in M and W are open. The tail of
g ends parallel to the line beneath its own bowl. The paired vowels have
shared stems. The ruled AND and Co. are separately catalogued logotypes.

Fit the centre lines before applying the pen. Use a nominal stem slope
of 0.32, a rule of 36 font units, and a heavier 44-unit period and hyphen.
Extend open strokes to the lines and cut them off square there. The
capital height is 694 units and the lowercase body is 458. Preserve the
individual advances of the first edition, the longer tails and the
raised apostrophe. These are editorial measurements. The straight and
curved apostrophe keys share the single printed form.

## Records and preparation

Each box in `tracing.json` points to the reference impression for a
drawing in `companions.json`. The San Francisco boxes precede the
90 degree counterclockwise turn. The Chicago pages and patent sheet
are upright. The evidence windows include minor stray marks where ink
from adjacent characters runs into the rectangle.

To prepare an OTF for import, install `requirements-tracing.txt` and run

```sh
PYTHONPATH=scripts python collection/octagon-1885/source/prepare.py --output workspace/Octagon1885-Regular.otf
```

Regular builds use the editable `font.ttx` master and the individual
outlines under `glyphs/`.
