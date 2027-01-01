# Palmer and Rey Old Style Antique 1887

The seven Palmer & Rey settings lack J, Q, X and Z in both cases.
The Government Printing Office specimen of 1897 prints four full
alphabets on page 69. The middle pair are marked “McK S & J”.
The 12-point alphabet shares the projecting foot of L, the small
turn at the foot of t, the ear of g and the short figures with the
San Francisco type. The printed names alone do not identify a cutter.

## Impressions

Palmer & Rey supply the scale. Great Primer capitals about 70 pixels high
stand at 700 units, with short letters about 47 pixels high. The Pica 0 in
407 stands just above them. The feet of 4 and 7 drop below the line.
All ten figures have an advance of 552 units. The impression in “Age.”
gives the period. The comma follows “despair” and the apostrophe comes
from “MAN’S”. Both apostrophe characters select the same mark.

In Chicago, Marder, Luse & Co. printed “HIGH-PRESSURE POETRY” on page
212 of their 1890 guide. This is the source of the hyphen. Compare the
inner ends of the serifs of x in “Exhibition” with the x in “Excursionists”
on page 112 of the 1896 specimen. The latter shows the lighter crossing.
The Chicago b comes from “Exhibition”, the 3 and M from Double English.
The 1898 Desk Book shows the triangular counter of 4 in the line “Taken 84 Away”.

The 1892 Compact Book shows the low figures in the 18-point line on
page 78. Compare the fi crossbar in “Confidence” with the larger join
in “Scientifically” on page 138 of the 1898 Desk Book. Enable dlig for
the joined form. Default text keeps separate f and i. The settings of
“Hunting Ground” and “Designer of Fashions” on page 79 of the Compact
Book give particularly clear views of g and f.

The broad G in “GENEROUS” on page 112 of the American Type Founders
Company specimen of 1896 has a square spur. The 18-point Q in “Quickly”
shows the turn below the bowl. Compare the ends of the bars of E with
the Palmer & Rey sample. The large impressions resolve corners that
appear rounded in the small alphabets.

## Registration

Each entry in inventory.json counts source, line and letter offsets from
zero. Count lines on the Palmer & Rey page from its first setting. For
the other books count within the indicated size. The boxes use native
pixels in the cited files. Ink bounds are relative to the turned crop.
The Palmer & Rey camera page needs a quarter turn counterclockwise.
The Philadelphia files for 1892 were turned upright without rescaling.

Use the grey values of each original, interpolating the smaller crops
before thresholding. Each filter width is in original pixels. The
tracing record gives the correction for the slope of the type. On page
112, for example, the feet of the flat letters fall near rows 1417 and
1409 at opposite ends of “Benevolent Members”. Rotate in the positive
y-up coordinate system before fitting the recorded ink dimensions.
Retain the original levels and spacing throughout.

## Source preparation

Run from the repository root with the production dependencies available.

    PYTHONPATH=scripts python collection/palmer-rey-old-style-antique-1887/source/prepare.py --output workspace/old-style-antique.otf --potrace potrace

The editable master is source/font.ttx. Individual refinements in
source/glyphs apply at build time. The feature file contains the pair
adjustments and the optional substitution.
