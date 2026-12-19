# Palmer and Rey Medieval Initials Series 101 1887

Mediæval Initials, Series No. 101, on printed page 223. The original scan supplies all letter outlines. Turn the source crop 270 degrees counterclockwise, then correct the measured slope of the rows by 0.95 degrees counterclockwise. The five rows run from A to Z with two successive forms of T. A forked crossbar, a straight outer stem and a descending stroke distinguish E from the rounded letter in Series 100. The specimen shows all 27 initials in the priced set. Stylistic set 1 selects the spiral T.

Series 100 and 101 share the diamond points but use different drawings. The double diagonal lies in D in Series 100 and C in Series 101. The shape of E, the leg of L, the curl inside P and the terminals of S also change.

The boxes in `inventory.json` use the original scan coordinates in pixels. The upright ink bounds refer to the page after the quarter turn. Row slopes were measured across the tops of the letters, excluding the short last pair of Series 100 when estimating the angle. The common scale maps 273 native pixels to 640 font units. The tracing recipe records the local ink thresholds, rotations, placement and spacing. The five lines define a common cap line and baseline. Uniform scaling preserves the unequal widths and the tails beneath the line. Spacing and line metrics are editorial.

To reproduce the outlines, run the following command from the repository root using the project environment and Potrace 1.16.

```sh
PYTHONPATH=scripts python collection/palmer-rey-medieval-initials-series-101-1887/source/prepare.py --output workspace/palmer-rey-medieval-initials-series-101-1887.otf
```

The editable master is `source/font.ttx`.
