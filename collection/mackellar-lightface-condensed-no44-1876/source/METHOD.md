# MacKellar Lightface Condensed No. 44 1876

## Identifying the series

The two columns on page 98 of the Printers’ Handy Book both
show Lightface Condensed. The wider one, at right, begins with
TESTER’S ANALYSIS OF HUMBUG and ends with ROGUISHNESS. MacKellar,
Smiths & Jordan give the top setting as No. 4, then change the
number as the body changes. On page 157 of the Eleventh Book
the right column has a page to itself. In the Compact Book
on page 173, compare EXPERT BAKERS, on the right, with PARLOR
PICTURES on the left.

On page 127 of the American Type Founders Company book, the
right-hand series is No. 44. ROGUISHNESS CHARACTERIZED and
STUDIES IN GREASE provide direct comparisons with the Handy
Book. The next series, No. 47, repeats the narrower lines.

Cabinet 2 of the Census Division specimen shows both complete
alphabets of No. 44 on page 7. Three larger settings on pages
7 and 8 read No. 4. Comparing like letters at a common capital
height in each of the five bodies gives widths within two
percent of the right column of the Compact Book at the median.
The left column is about a sixth narrower. Case 9 prints a
second 9 after the 5. Cases 6 and 7 give the full sequence.

## Drawing and registration

The twelve-point capitals set the proportions. The round
letters extend just beyond the 700-unit capital height.
The figures have a common advance of 440 units in a 1,000-unit
em. The hook of J, inner loop of Q and middle of W can be read
in both full alphabet lines. The apostrophe comes from FROG’S
in the Handy Book. PROF. and KITCHEN-STUDIES in the Eleventh
Book supply the period and hyphen.

In inventory.json the source indices and the letter offsets
start at zero. The offsets omit spaces. Boxes exclude their
right and lower edges. Subtract drawing_offset_x from the
outline x coordinate and multiply (x, y, 1) by the two rows
of drawing_to_image to find the corresponding point on the
page. The image origin is at upper left. The slope is fitted
separately for the letters and figures in each alphabet line.

The paths in condensed-44.json and adjustments in features.fea
generate the import master. From the repository root with the
project dependencies installed, run

    PYTHONPATH=scripts python collection/mackellar-lightface-condensed-no44-1876/source/prepare.py --output LightfaceCondensed.otf

Standard builds use font.ttx.
