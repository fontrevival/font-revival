# Pencraft

Herman Ihlenburg described this type as a backhand with heavy
upper and lower strokes. His [design patent](../reference/D016294.pdf)
was granted on September 29, 1885. The title of the face comes
from the specimen books. The Philadelphia monogram carries
that design date. The headings also give a mechanical patent date
of March 31, 1885, and registration number 22,315.

## Two lowercases

The notices on page 57 in 1892 and page 275 in 1896 explain that
Pencraft No. 2 provides a smaller lowercase on the original body
and uses the same capitals and mortised initials. This revival
scales the original lowercase across sizes. For No. 2 the
unlocated lowercase letters are **j, q and x**.

The 31 readings from twelve books in [settings.json](settings.json)
include one heading and eleven settings of No. 2. Each edition lists
its own missing letters and figures. Braces distinguish the large
mortised initials from ordinary capitals. Those drawings appear in
[Cincinnati Job Initials](../../cincinnati-job-initials-1888/) and
[MacKellar Pencraft Initials](../../mackellar-pencraft-initials-1892/).
The larger initials still lack I, J, K, O, V, X, Y and Z.

## Drawing sources

- Palmer & Rey, 1887, page 148. The capital stock example shows
  the two full uprights of the dollar and the curve at its foot.
- MacKellar, Smiths & Jordan, 1892, pages 56 and 57. The large
  setting of Typographical Appliances supplies much of the
  ordinary lowercase. Recherché gives the acute accent. The
  figures retain the high 6 and descending 9. The shared capitals
  in Deceptive and Book-Keeping supply D and K.
- American Type Founders Company, collective specimen of 1896,
  page 275. Compare Novelties, Many printers, Labor and Jane.
  The small J touches the following a in the impression. Its
  separate right curl is visible in the patent alphabet.
- American Type Founders Company, Pacific Coast Blue Book, 1896,
  page 522. Gold gives the delicate G. Compare the short return of
  h in the Philadelphia book with the swash in
  Theatrical and the shorter returns in Wheelwrights and This.
  The two apostrophe keys share the mark in whim’s. The hyphen in
  Extensively-Universal has two strokes.
- United States Government Printing Office, 1897, page 59, and
  1904, page 100. The first book gives j, k, x and z in an
  alphabet. The second shows the internal curl of O in Once.
- The signed alphabet supplies Q, V, X, Y and Z. Compare Q in
  the word QUEER below the alphabet. Both impressions show the
  separate line below the bowl. The fine diagonal is clearest
  in the alphabet. Where reproduction has interrupted thin
  strokes, the joins and terminals follow nearby intact strokes.
  In particular the ends of Z are an interpretation of faint arcs.

## Proportions and composition

The image windows in [tracing.json](tracing.json) sometimes include
parts of adjacent sorts. The baseline measurements in settings.json
remove the local scan slope. Design coordinates in [pencraft.py](pencraft.py)
run down from the capital line to the baseline at 200. The short
body occupies the last 116 units. The master multiplies these
measurements by six and reverses the vertical axis.

The drawn gaps in h, m, n, p, q and r follow the large impressions.
The optional OpenType feature `swsh` selects the extended h before
ea and a shorter swash before ee and is. These are the three
sequences seen with the special h on page 522. The feature is
off by default. The substitutions and kerning are editorial.

The imported master is `font.ttx`. From the project root, recreate
its input with
`python collection/pencraft-1885/source/pencraft.py --output Pencraft.otf`.
The path data also appear in `companions.json`.
