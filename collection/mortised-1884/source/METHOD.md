# Mortised 1884

Herman Ihlenburg’s design patent D15,556 of November 18,
1884 shows the alphabet, with the two forms of Q side by
side. The date of the mechanical patent given on page 179
of the Compact Book is March 31, 1885.

## Reading the settings

MacKellar, Smiths & Jordan show Mortised in the Compact
Book of 1892 on pages 178 and 179. Compare the settings in
the John Ryan Foundry book of 1894 on pages 94 and 95.
The words and arrangement recur, down to the group of
eleven M sorts with the largest in the centre. On page 375
of the 1898 American Type Founders Company Desk Book, the
same large M opens MORTISED.

The wide initials allow an adjacent letter to fit inside
their reach. In EUREKA and CIRCLE the smaller letters have
a different design. Compare their R with the one in MORTISED.
The smaller letters flanking X also have distinctive serifs.
The four-pointed joint on the bar of H in COUGH, in contrast,
recurs in VANISHMENT. The Compact Book identifies two widths
of C, E, F, L, Q and T. Select the wide letters with OpenType
stylistic set 1. The two Q settings have different tails.

## Drawing

The upper case follows the clearer edges of the Compact Book.
Use the patent plate for the display proportions of B, G, U
and Z. The coils on P and Q, the small hook on S and the
diamond centres of the bars on A and H are intentional. The
smaller letters inform the width of the standard F, L and C.
The tall thin strokes are strengthened for digital use.
The straight-sided capitals rise to 700 units. Round sides
overhang slightly and the long tail of the wide Q descends
92 units below the baseline.

The nine-point figure line supplies 1 to 8. Only the six-point
line gives 9 and 0. Compare both lines in the Desk Book before
drawing their counters. The finer details of the terminals,
including the return on 9, are interpretive at these sizes.
The stock notice mentions points. The settings here give
no clear examples of them.

The separate ornaments can be found in Mortised Extensions 1884.
Design patent D15,557 describes a different type.

## Sources and outlines

The base master preserves the Ryan, patent and Desk Book traces.
To reproduce that master run the following from the repository
root with Potrace available.

```sh
PYTHONPATH=scripts python collection/mortised-1884/source/prepare.py --output workspace/Mortised1884-Regular.otf
```

The build applies the pen drawings in `glyphs/` to the master.
For the current measurements see `inventory.json`. Boxes use the
upper left origin of the upright image and exclude the far edges.
To map a point in the drawing to the scan, subtract `left` from
its x coordinate, then apply `units_to_native` in fontTools
transform order. Slopes follow the original rows. Measurements
for the patent refer to the saved plate image.
