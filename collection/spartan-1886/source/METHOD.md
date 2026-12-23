# Spartan 1886

William F. Capitain’s design patent D17,013 was issued on December 7,
1886 and assigned to Marder, Luse & Co. in Chicago. The drawing gives
all the capitals, all ten figures and nine marks. Its pointed notch inside R,
coiled 2 and nearly full-height loop on 5 agree with the named specimen
on page 366 of the Chicago purchasing guide.

## Construction

The design sheet locates each form. A local drawing grid has its top at 0
and the bottom of the solid letter at 120. The round projection across I,
the left side of B and the stems of T sits just above the middle. The thin
diagonals in M and N follow the original contrast. Curved letters extend
past the two alignment lines. The tail of Q and the double stroke of the
dollar sign extend further.

Use *BRIM 5* and *PRINTER* for the weight of the border and the white
interval. On the largest B the letter body is about 345 image pixels high.
The border and the space beside it each take about nine pixels. A 3.35-step
white interval separates the solid strokes from a 2.9-step black line.
Carry both lines into the counters. Slightly soften the outermost turns as
in the printed examples. Very close lines meet at the curl of 5.

## Preparation

The drawing program records pixel windows on the first patent sheet,
the paths, proportional spacing and pair adjustments. To prepare the OTF
for import, install the packages in `requirements-tracing.txt` and run

```sh
python collection/spartan-1886/source/spartan_ink.py workspace/Spartan1886-Regular.otf
```

Normal builds use the editable master in `font.ttx`. The positioned
drawings in `companions.json` correspond to the windows in `tracing.json`.
