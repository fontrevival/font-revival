# Stylus

Herman Ihlenburg assigned the design to MacKellar, Smiths & Jordan
in Philadelphia. The stamp over the settings on page 54 of the
1892 Compact Book gives April 17, 1883. Compare both sheets of
United States design patent 13,859. The first has a signed alphabet
and the combinations Th and Wh. The second describes the contrasting
strokes, the dots on the cross strokes and the tail of Q.

## Comparing impressions

The eleven entries in `settings.json` under `editions` point into
the list of settings by zero-based index. They record the letters
and figures present and absent in each book. The six pages used for
drawing are in the reference folder alongside the grant and a bitmap
of its first sheet.

- MacKellar, Smiths & Jordan, 1885, page 62d. The capital O of
  Outdone shows the spiral clearly. The reset passage in 1892 has
  a small o.
- Palmer & Rey, 1887, page 140. Compare the joined Æ in Ætna,
  the short bar across the z of Utilized and the apostrophe in
  Grandma’s. Look below Life’s Summation for the dollar sign,
  the descending 4 and the pound sign. The scan is turned a
  quarter turn counterclockwise for reading.
- MacKellar, Smiths & Jordan, 1892, page 54. Compare the pointed
  heads in the large name of the firm with the smaller impressions
  above. The break after novel has a two-stroke hyphen. A single
  fine rule precedes Sentinel.
- American Type Founders Company, 1896, page 252. The first line
  gives A and H with broad loops, and q in Equal. The quotation
  marks come from the small line with American Printer.
- American Type Founders Company, Desk Book, 1898. Page 564 shows
  x in expect and j in uninjured. The New York Public Library copy
  has a different arrangement. Its page 487 shows the tall I of
  Inform and W of Wisdom.

Stylus No. 2 has heavier strokes and different feet on f, p and y.
The settings in this record all belong to the lighter design.

## Drawing and spacing

The signed alphabet supplies Q, X, Y and Z. Compare the central
turn of Q with the larger printed O. The cut ends of the hairlines
and their precise thickness need interpretation at this resolution.
The downward page axis in `stylus.py` places the baseline at 200 and
the short body at 100. The drawing retains the slope of the pen.
To compare the source windows, correct for the slope of each line
of type before scaling the capital to 200. Windows may show part
of an adjacent sort. Multiply the drawing by six and turn the
vertical axis up at the baseline for the master.

The two combinations share the curves of the separate letters.
The h in Wh is shorter to clear the top loop of W. Turn off
`liga` for the separate letters. The straight apostrophe and
quotation keys repeat the curved closing marks.

The master is `font.ttx`. Recreate its input with
`python collection/stylus-1883/source/stylus.py --output Stylus.otf`
from the project root. The outlines are also in `companions.json`.
