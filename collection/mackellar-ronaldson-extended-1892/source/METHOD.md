# MacKellar Ronaldson Extended 1892

## Reading the sources

On page 96 of the Philadelphia Compact Book, the line under “MINUTES” includes a round 0 among the figures. The wide O and sweeping M appear at large scale on page 91 of the American Type Founders Company specimen of 1896. Compare the Pacific Coast book on page 198. The Handy specimen in the Brigham Young University copy has the high-contrast Q of “Quaint”, the fine crossbar on R in “Red” and a small Z inside “ORGANIZING”.

The United States Government Printing Office Job Division setting on page 33 gives the small letters q, x and z. The 1900 Desk Book has a clear V in “WAVE”. The 1900 Government Printing Office specimen supplies A and j, along with several figures. Its eighteen-point line reads 12245678. Use the larger row for 3. The later Job Room pages give the loop of y in “easy”, the separate serifs of w in “winner”, the hyphen at the line end in “enjoy-” and the exclamation mark following “Poca!” The short break in the middle hairline of w in “winner” closes in the smaller “with” on the same page. Follow that join in the fitted drawing.

## Drawing the letters

Use the individual word, point label and box in inventory.json to find each impression. Source indices begin at zero. Coordinates start at the upper left of the supplied image and exclude the lower and right edges. The point labels identify specimens. They all contribute to one scalable face.

For the automatic traces, prepare.py samples each crop by bicubic interpolation, filters the paper, selects the ink components and fits the contours with Potrace. The measured local inclination applies to the curves in positive-up coordinates. In the small alphabets, ink spread appreciably thickens the thin strokes. Compare q with the larger p. For the entries marked fitted in tracing.json, use the Bézier drawings in fine-strokes.json. They follow the individual crops, including the shape of the terminals and the direction of the joins. The source-review PDF identifies these with the word redrawn.

The baseline is zero. Most capitals rise to 700 units and the lowercase body reaches about 475. All ten figures share an advance and retain the ascenders on 6 and 8 and the descents of 3, 4, 5, 7 and 9. The bearings, space and pair adjustments suit the different widths of the letters.

## Reproducing the master

From the repository root, use the pinned dependencies and Potrace 1.16.

    PYTHONPATH=scripts python collection/mackellar-ronaldson-extended-1892/source/prepare.py --output extended.otf

The import command converts that CFF OpenType master into source/font.ttx. Subsequent builds read the editable TTX directly.
