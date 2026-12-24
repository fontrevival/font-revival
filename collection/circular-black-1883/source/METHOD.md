# Circular Black

Herman Ihlenburg’s [design patent 13,848](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013848)
of April 10, 1883 gives the two cases, figures and two punctuation
ornaments. The cheque on page 55 of MacKellar, Smiths & Jordan’s
1892 Compact Book supplies the weight of the strokes, the shapes of the
stops, and the placing of the single lozenge and group of four. The
patent calls the groups affixes and prints them between words.
Use the middle dot U+00B7 and four dot punctuation U+2058.

## Evidence

The readings in `settings.json` cover 35 settings and five headings in
seven books. Spaces stand for the gaps between words, including gaps
occupied by the dot ornaments. The examples vary. The Philadelphia
cheque of 1892 names the bank of Cashtown and John Ryan’s 1894 setting
names Newtown. The single apostrophe comes from “Owner’s” on folio 62e
of the 1885 book. The large type of American Type Founders Company on
page 278 of the 1896 specimen gives the two compound vowels in Cæsar
and Crœsus. Its smaller type shows the doubled hyphen in Seventy-eight.
The Desk Book of 1898, page 563, has U in Uriah and q in quality.
The six letters missing from the combined readings are K, Q, X, Z, j
and z. All six occur on the signed plate.

The U.S. Patent Office image is coarse. Several fine lines disappear
between the surviving blocks of ink. The description specifies the light
uprights, interior waves, short bars and dotted ends. For the gaps in
the upright of Q the drawing follows that description and the comparable
vertical in O. The return beneath x is also visible in the word six on
page 278. The dots of i and j share the form in the large Philadelphia
setting. The straight apostrophe key duplicates the curved one.

## Drawing and spacing

The measurement record gives a source window, cap height, baseline
and slope for each character. The baseline correction is local to the
line. A capital occupies 200 drawing units and the short letters about
120. The master scales the coordinates by six and reverses the vertical
axis. The caps have unequal feet and the descenders of H and P run
below the line. The 6 in the date 1846 rises above the 1 and 4, about
as high as the 8. Its head exceeds the general figure height check.
The 9 turns the same bowl about half a turn.

`circular_black.py` draws and unites the strokes with skia-pathops 0.9.0.
The common body serves the settings from 6 to 24 points. The spaces
and pairs in `features.fea` use the clearances between the profiles at
successive heights, allowing room for the hooks and falling strokes.
