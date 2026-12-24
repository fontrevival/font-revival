# Boston Initials 1889

The 312 drawings follow individual impressions on pages 237–241.
The inventory distinguishes the six repeated demonstration letters
from the pieces offered separately. The heading sizes identify the
historical showings. The page 240 list omits parts 24 and 25.
Part 34 occurs early on page 241.

The native JP2 windows are recorded in `tracing.json`. A 65-pixel
maximum filter estimates paper around the broad strokes. Separate
thresholds describe the solid drawing and three regions by ink
strength. Potrace 1.16 fits the original contours. Local erasures
remove isolated specks beside Series 12 L and Series 15 V.

The standard fit uses 1,800 units for the longer dimension, with
64-unit sidebearings in a 2,048-unit em. The scale is uniform.
The three-tone treatment interprets the strength of a single ink.

## Series 11 and 12

Boston gives 25 initials in each series. Each has a single long
initial with a turned foot between H and K. The icon retains the I
assignment. The corresponding alphabets also accept J for that design.

| Page 238 | Philadelphia equivalent | Drawing and comparison records |
| --- | --- | --- |
| Series 11 | Thirty-First Series | [Drawings](../../mackellar-initials-series-31-1876/source/initials_31.py) · [Impressions](../../mackellar-initials-series-31-1876/source/impressions.json) |
| Series 12 | Thirtieth Series | [Drawings](../../mackellar-initials-series-30-1876/source/initials_30.py) · [Impressions](../../mackellar-initials-series-30-1876/source/impressions.json) |

The pen drawings follow the Boston impressions and use the Philadelphia
showings to resolve faint details. The earlier A of Series 11 has
diagonal strokes across its shading. The A in the 1892 Compact Book
has ovals in the shading and a different set of tendrils underneath.

The editable outlines in `glyphs/` replace the threshold studies for
these 50 initials. The solid drawing and all three layers share the same
transform. It centres the ink within the former bounds and preserves the
advance. A shift of less than half a font unit on either axis keeps the
fine joins open after rounding.

### Reading the register

`engraved-initials.json` gives the Boston crop in page pixels from the
upper left. The crop hash covers eight-bit greyscale pixels in row order.
The six values of `study_transform` map local crop coordinates to the
study grid as (ax + by + c, dx + ey + f). The measured slope comes
from the tops and feet in each Boston row. The later `transform` maps
study coordinates to font units as (ax + cy + e, bx + dy + f).
This second transform includes the rounding adjustment.

For the three-tone drawings, read the fine pen strokes in drawing order,
splitting at each move. Compare strokes up to 2.4 study units wide,
excluding the shading masks, leaf templates and transformed stem or
foot components. Compare each stroke with the darkest nearby ink within
2.5 study units of the corrected impression, using a smoothed greyscale
image at double scale. The recorded means run from black at zero to
white at 255. They guide the choice of whole strokes, keeping faint
curls continuous. Width also influences the choice. Values 0, 1 and 2
in `stroke_tones` specify the dark, middle and light layers.

The separation masks add the recorded width to the selected pen
strokes. Intersect each with the ink and remove it before taking the
next layer, starting with the lightest. The remainder supplies the dark
strokes. The final contours omit tiny fragments at intersections.
The strokes, tone boundaries and widths are interpretations.

The regular build reads the CFF master and individual editable outlines.
The source book is the 1889 Boston Type Foundry specimen. Its acquisition
records and rights evidence are in `reference/`. See the family license
files for terms covering artwork, fonts and editable font data.
