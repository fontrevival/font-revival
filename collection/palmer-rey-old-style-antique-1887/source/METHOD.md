# Palmer and Rey Old Style Antique 1887

Palmer & Rey printed Old Style Antique on page 118 of their 1887 specimen book. The Great Primer line “EVERY MAN WILL BE THY” shows the broad capitals and the rising foot of L. The next line includes the short lowercase and a single tall 8. The seven settings together lack J, Q, X and Z in both cases.

Page 69 of the United States Government Printing Office’s 1897 specimen carries four alphabets headed Old Style Antique. The 12 point alphabet agrees with the Palmer & Rey Pica and Great Primer settings. Compare the projecting foot of the L, the small turn at the lower end of t, the ear and lower loop of g and the position of the short figures. The two books document the same design. Their respective headings do not establish who cut the punches.

The 12 point alphabet supplies J, Q, X, Z, j, q and z and clear impressions of C, G, K, P, g, y, 0, 1 and 2. The Chicago specimen supplies six letters and figures and a hyphen. Palmer & Rey supply the rest. The period and semicolon are small Nonpareil impressions in “Age.” and “stage”. Long Primer supplies the comma after “despair” and Paragon supplies the apostrophe in “MAN’S”.

## Measurements

The 70 pixel Great Primer caps set the 700 unit cap height. Its short lowercase stands about 47 pixels tall. On the Pica line the 0 in 407 rises a little above the short letters. The feet of 4 and 7 drop below the line. Use the corresponding levels for 1 and 2 and for the other descending figures in the Government Printing Office row. Set 6 and 8 to the tall figure line. All the figures share an advance of 552 units. The side bearings and kerning follow the projected ink edges. The pair adjustments allow extra room for the adjoining ascenders and descenders.

Each entry in inventory.json refers to a rectangle in the original scan. The source, line and character offsets start at zero. Count lines among the settings on the selected page for Palmer & Rey and within the 12 point alphabet for the Government Printing Office. Count letters within the indicated word or alphabet row. The government figures run from 1 through 9 followed by 0.

Turn the Palmer & Rey crops 90 degrees counterclockwise. The Government Printing Office scan is upright. Trace from the original greyscale page with the recorded thresholds. Keep the detached dots on i, j and the semicolon. Rotate each outline through the measured page correction before scaling. For the Palmer & Rey page this is 0.74 degrees. For the government alphabet the capital line gives a correction of 0.017 degrees. Use each crop’s measured proportions at its assigned height. Round widths to whole units.

## Source preparation

Run this command from the repository root with the production dependencies available.

    PYTHONPATH=scripts python collection/palmer-rey-old-style-antique-1887/source/prepare.py --output /tmp/old-style-antique.otf --potrace potrace

The script reads the three original scans, the tracing recipes and the feature file. The editable master is source/font.ttx.

## The Chicago impressions

The guide of Marder, Luse & Co. for 1890 shows a hyphen in the Pica
line “HIGH-PRESSURE POETRY” on page 212. The Great Primer x in
“Exhibition” is 69 pixels high before filtering. Compare the short inner ends of its
four serifs with the small alphabet impression in the government book.
A light threshold keeps the serifs apart and leaves the thinner stroke
open on either side of the crossing. The b and t in the same word show
the join at the bowl and the blunt top of t. The 4 at the end of that
line and the 3 in Double English restore the flat ends of both figures.
The latter setting also gives the square feet of M in “MUCH”.

Use the original advances and levels for these six characters. For
the Chicago entries the word and setting identify the printed line,
and the box gives its location on the upright page. The prior comma,
semicolon and full stop retain their places. Both keyboard apostrophe
and right single quotation mark select the Paragon apostrophe.
