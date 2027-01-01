# MacKellar Ronaldson Condensed 1892

## Reading the sources

On page 95 of the Philadelphia Compact Book, compare the pointed ends of W and Y in “RAILWAY”, the ampersand between “INTIMIDATE” and “TERRIFY” and the raised apostrophe in “Mediocrity’s”. The 1896 American Type Founders Company specimen on page 89 gives a particularly clear large lowercase in “Pantomimic Rehearsals”. The serifs at the top of w meet in “Renewed”, enclosing a small triangular space. Compare the open top of the capital W. The Pacific Coast book gives H in “HOUSE”, p and x in “Explosions”.

The Desk Book on page 153 shows the swash of Q crossing the bowl and rising to the right. The sterling sign in “£25” has a separate loop at bottom left. The 1900 Government Printing Office specimen on page 12 prints the last capital Z and the lowercase q complete in the ten-point row. Use the larger rows for the figures. The 1904 settings of the correspondence about Marmaduke Johnson supply punctuation, including both quotation marks in “Woe to Drunkards,” and the lower-case v of “very”. The straight keyboard quotes use the closing forms.

## Drawing the letters

Use the individual word, point label and box in inventory.json to find each impression. Source indices begin at zero. Coordinates start at the upper left of the supplied image and exclude the lower and right edges. The point labels identify specimens. They all contribute to one scalable face.

For the automatic traces, prepare.py samples each crop by bicubic interpolation, filters the paper, selects the ink components and fits the contours with Potrace. The measured local inclination applies to the curves in positive-up coordinates. In the small alphabets, ink spread appreciably thickens the thin strokes. Compare q with the larger p. For the entries marked fitted in tracing.json, use the Bézier drawings in fine-strokes.json. They follow the individual crops, including the shape of the terminals and the direction of the joins. The source-review PDF identifies these with the word redrawn.

The baseline is zero. Most capitals rise to 700 units and the lowercase body reaches about 475. All ten figures share an advance and retain the ascenders on 6 and 8 and the descents of 3, 4, 5, 7 and 9. The bearings, space and pair adjustments suit the different widths of the letters.

## Reproducing the master

From the repository root, use the pinned dependencies and Potrace 1.16.

    PYTHONPATH=scripts python collection/mackellar-ronaldson-condensed-1892/source/prepare.py --output condensed.otf

The import command converts that CFF OpenType master into source/font.ttx. Subsequent builds read the editable TTX directly.
