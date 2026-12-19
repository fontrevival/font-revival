# Palmer and Rey Medieval Initials Series 100 1887

Mediæval Initials, Series No. 100, on printed page 222. The original scan supplies all letter outlines. Turn the source crop 90 degrees counterclockwise, then correct the measured slope of the rows by 0.4 degrees counterclockwise. The printer sets A to U, then W, X and Z. The V and Y flank a small rosette in the last row. The T has a round bowl and a curled centre. The specimen prices a set of 27 characters and shows 26 letters. The intervening rosette is catalogued as an ornament. The identity of any further sort is uncertain.

Series 100 and 101 share the diamond points but use different drawings. The double diagonal lies in D in Series 100 and C in Series 101. The shape of E, the leg of L, the curl inside P and the terminals of S also change.

The boxes in `inventory.json` use the original scan coordinates in pixels. The upright ink bounds refer to the page after the quarter turn. Row slopes were measured across the tops of the letters, excluding the short last pair of Series 100 when estimating the angle. The common scale maps 232 native pixels to 640 font units. The tracing recipe records the local ink thresholds, rotations, placement and spacing. The five lines define a common cap line and baseline. Uniform scaling preserves the unequal widths and the tails beneath the line. Spacing and line metrics are editorial. A lighter threshold at the upper tip of Y recovers the thin ink beside its ball terminal. A small enclosed break in the stroke is filled. The horizontal bars of V and Y align with the other letters, allowing their curled tips to rise above the capitals.

To reproduce the outlines, run the following command from the repository root using the project environment and Potrace 1.16.

```sh
PYTHONPATH=scripts python collection/palmer-rey-medieval-initials-series-100-1887/source/prepare.py --output workspace/palmer-rey-medieval-initials-series-100-1887.otf
```

The editable master is `source/font.ttx`.
