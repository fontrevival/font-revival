# Marder Luse Piece Fractions 1890

## The printed pieces

The six body sizes are witnesses to a single series.
Follow the Pica setting for the letter shapes and the
proportions. The other rows and the stacked examples show
the connecting hairlines on 3, 5, 6, 8 and 9. Compare
the turned foot of 2 with the short diagonal of the 2
on page 694 in Barnhart Brothers & Spindler’s Specimen
No. 9**. The Chicago 7 has a waved top and a swollen
foot. The Chicago 1 has a narrow base.

## Two ways to place the rule

The Bourgeois row begins with the figures carrying a line
underneath. In the remaining rows the barred figures come
second and carry the line above. The same plain figure
supplies the outline in each position. Carry the straight
rule to both sides of each cell. The pitch of the large
examples is about 50 pixels, half an em. Use 500 units on
a 1,000-unit em and centre each figure on the interval.

## Setting fractions

Set two lines with baselines half an em apart. Select
denominators (`dnom` or `ss01`) on the bottom line to print
the bar above its digits. For a wider top line, select
numerators (`numr` or `ss02`) on the top line instead.
This prints the same rule below the digits. Apply the
feature to the longer line. Centre the shorter line using
the quarter-em word space or the half-em figure space.

The two rule positions differ by 500 units. Their height
is 36 units. Draw each rule before the numeral so the
integer end points meet precisely. The centres are 435 units above and
65 units below the baseline. The clearance on each side
is an optical allowance for the small printed sizes.

## Editable drawings

The source rectangles in tracing.json and measurements.json
use the native scan and an upper-left origin. The paths in
companions.json are in font units with y increasing upward.
Split the curves at their extrema so the TrueType control
bounds follow the printed outline. Store coordinates on a
1/64-unit grid before conversion to cubic curves.
The file font.ttx is the imported master. To assemble the
initial OTF again, set PYTHONPATH to the repository scripts
directory and run `python source/reproduce.py output.otf`
from the family directory.
