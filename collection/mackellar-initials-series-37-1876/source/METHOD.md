# Thirty-Seventh Series

Page 345 of MacKellar, Smiths & Jordan’s 1876 *Printers’ Handy Book* sets
all twenty-six initials in a single row. Each drawing follows the corresponding
letter in that row. The two Eleventh Books repeat A through L on page 746.
The Compact Book repeats A through D on page 480. The larger Thirty-Eighth
Series gives a useful second reading wherever curls almost touch. It has
small engraving differences, including another curl to the left of D.
The scalable revival follows Series 37 throughout.

## Reading the page

`impressions.json` records the location of each example in the four scans.
On the study grid the main letter sits between 54 and 110. Round letters can
cross these guides. Individual fits correct small changes in the angle and
placement of the type. The long curls retain their individual heights.
The lettering and the curves of the pen work were drawn separately by hand.

The lower left stroke of B connects in both sizes on the 1876 page. A break
in the later Compact Book appears to be a weakness in the impression. The
short returns near the shaft and lower bowl of T are inferred from faint
marks. On Z a pale diagonal runs from about (40, 106) to (37, 114), joining
the lower loop to the foot. For thin lines the pen follows the middle of
the visible stroke. The radii of small end curls and the joins across gaps
in the ink are estimates.

## Drawing and spacing

`initials_37.py` uses twenty font units per study division. It expands the
fine strokes, unites them with the letter bodies and moves the baseline
to zero. Each initial has 158 units of clearance on either side of its
outermost curves. The space is a modern fitting.

Run `initials_37.py --output /path/to/master.otf` in the project environment
to recreate the input for the import command. The regular build reads
`font.ttx`.
