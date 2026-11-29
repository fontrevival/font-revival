# Condensed Geometric source preparation

The 1883 patent plate D13,557 contains the complete design. The Boston 1889 showing p. 156, Central and Boston 1892 showing at archive leaf 49, and ATF Pacific 1896 showing p. 367 corroborate the square counters and the original connecting strokes. ATF lists the design as Geometric Condensed.

`native-crops.json` records the registered ink crop of every sort from the patent inventory. The untouched original PDF and extracted plate remain in `reference`. The fits use a deskewed copy with a vertical correction of 0.0105 pixels per horizontal pixel. The larger native Central and Boston 1892 press impression provides the heavier vertical and lighter horizontal strokes. Measurements of the 36-point B in `BREAK MARBLE` at a luminance threshold of 126 show median vertical widths of about 19 normalized units and horizontal widths between 13 and 19 units. The model uses a 19-unit vertical and 15-unit horizontal stroke.

`companions.json` places the stroke centerlines at the observed joints, counters, and serif positions. Horizontal coordinates are percentages of each sort’s recorded width. Vertical coordinates use the common baseline and normalized 700-unit cap height. `tracing.json` records the individual outline widths, with separate spacing for the small marks. The source keeps the full joint of each angular stroke and cleanly merges its overlapping serifs.

The historical ascending and descending alternatives for H, J, K, M, N, P, and R share one scalable font and can be selected with `ss01`. Boston’s companion hairline ornaments are documented with the display-ornament collection.

```sh
PYTHONPATH=scripts .venv/bin/python collection/condensed-geometric-1883/source/derive.py \
  --output /tmp/CondensedGeometric1883-Regular.otf
```
