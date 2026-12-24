# Grolier

Herman Ihlenburg assigned the design to MacKellar, Smiths & Jordan
Company. The paired dates and registration in the 1892 book refer
to different things. The script follows the design patent granted
on May 17, 1887. Its drawing shows the rightward return into a dot
on B, D, P and R, the crossbar with two dots on G and H, the narrow
loops of M, U and W, and the figure of eight beneath A. Compare
the description on the second sheet of United States design patent
17,346. The original bitmap is included alongside the grant.

## Reading across books

The ten entries in `settings.json` under `editions` link to the
thirty settings and one heading by zero-based index. Each records
the characters present and missing. The five trade pages in the
reference folder supplied the following details.

- MacKellar, Smiths & Jordan, 1892, pages 52 and 53. Compare the
  pointed o in Knowing and the joined œ in Manœuvring. The small
  p extends above the line of the short letters in employed.
- John Ryan Foundry, 1894, page 214. Luck, Prize, 15th and hours
  show L, z, the descending 1 and the semicolon.
- American Type Founders Company, 1896, page 274. The line with
  John Fitch’s gives J, F and the raised apostrophe. Ocean gives
  the small wave inside O. Compare the long lead into w in was
  with the short curl in Knowing in the 1892 book.
- American Type Founders Company, 1898, Desk Book, page 566.
  Wanted 25, object and example give W, 2, 5, j and x.

The coarse patent sheet supplies Q, V, X, Y, Z, q and the figures
0, 3, 4, 6, 7, 8 and 9. The outer strokes of Q follow the printed
O. A long tail takes the place of the central wave. The position of the cross strokes in X
and Z and the lower flourishes on X and Y follow the plate. The
fine portions of the lines require interpretation. The bowls of
6 and 9 turn in opposite directions. Their curves share a drawing.

Braces in the readings identify the larger ornamental initials.
These have separate entries in Cincinnati Job Initials 1888 and
MacKellar Grolier Initials 1892. The initial before mportant on
page 545 in the Brigham Young University copy differs from the
other I. Its identity as a sort remains uncertain. The ornamental
G, J, K, N, O, Q, V, X, Y and Z remain unlocated in these settings.

## Drawing and spacing

The source windows in `tracing.json` sometimes include the edge of
a neighbouring letter. To compare sizes, correct each baseline
by its measured slope and scale its capital height to 200. The
script retains its own slant. The short body is 96 units high.
The designs in `grolier.py` use a downward page axis. Multiply
coordinates by six and turn the vertical axis up at the baseline
for the master.

The pair spacing takes the low loops and long heads into account.
The choice of form after a space is editorial. Disable `calt` for
the short w throughout. Both apostrophe keys give the printed
curved form.

The imported master is `font.ttx`. Recreate its input with
`python collection/grolier-1887/source/grolier.py --output Grolier.otf`
from the project root. The path data are also in `companions.json`.
