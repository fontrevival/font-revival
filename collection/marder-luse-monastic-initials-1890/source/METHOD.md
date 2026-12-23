# Monastic Shaded initials

The lower half of printed page 372 shows initials on four bodies, from
two-line Brevier through two-line Paragon. Compare the short stems in
FIRST MORNING KISS at the top of the page with the long tapering strokes
in the initials. The latter extend well below the line of a word.

The inventory gives all thirty-eight impressions. Crop the primary
impression for each design at its recorded study box. Set the ink height
to 320 units and retain the proportions. Coordinates in
`monastic_initials.py` run right and down from the upper left of the box.
The key `?` denotes the upright between H and K. It appears three times.
No word on this page settles whether the printer intended I or J.

Draw the dark stroke and the centre line of each shadow on the same
grid. Compare the four impressions of E and F to distinguish filled
spaces from broken strokes. Follow the cleaner Columbian K where the
Paragon top serif is obscured by ink. The smaller R, T and U occur only
in the Brevier line. The channels between their stems and shadows have
partly filled. Continue the surviving lines down the stems using the
wider separations on B, P and the single upright as guides. Omit an
isolated speck beside U.

With the tracing dependencies installed, `drawing(key)` returns the
outline and advance in font units. The outlines are stored under their
private-use characters in `companions.json`. Ordinary builds start with
the imported master in `font.ttx`.
