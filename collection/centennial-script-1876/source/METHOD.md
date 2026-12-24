# Centennial Script

Peter A. Jordan assigned [design patent 8,420](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420)
to MacKellar, Smiths & Jordan of Philadelphia. The plate shows the
ordinary letters, figures and currency signs. The date on the headings
of the printed specimens agrees with the grant of 22 June 1875.

## Choosing the impressions

The four settings on page 39 of the 1876 Handy Book give the trade
name and the relation between the ordinary writing and the engraved
initials. Compare the V of *Varieties* with the blotted V on the
patent plate. The stroke turns back on itself at the foot. The slash
inside O stands clear of both sides in *Original* and in the patent.

Page 64 of the 1878 and 1885 Eleventh Books supplies a long setting of
the writing. Read the tall I in *Instruction*, the g of *given* and the
B of *Branches* together. The complete fancy alphabet above the text
shows the course of several fine lines in the ordinary capitals.
The scrolls belong to the separate [ornamented initials](../../centennial-ornamented-capitals-1876/).

The largest writing on page 50b of the 1892 Compact Book sets the scale
of the new drawing. *Art Preservative of all the Arts* supplies the
right leg of A, the interior loop of P and the meeting of r and t.
The Great Primer setting provides a continuous row of figures. The
6 and 8 stand well above their neighbours, 4 and 9 descend, and 7
has a shorter projecting foot. These proportions and the elevated
entry of s are intentional.

On page 237 of the 1896 American Type Founders Company book the letter
to the printers opens with *Gentlemen* followed by a colon and a long
rule. The rule is encoded as an em dash. The 1876 letter supplies the
colon, comma, period and ampersand. The exclamation mark follows
*Pedigree* in 1878.

The ordinary F J N Q R X Y Z j z, dollar and pound signs follow the
patent. Breaks in the fine lines of the reproduction are bridged by
following their surviving direction. The shaded ends and cross strokes
of the small z are particularly clear. Its diagonal is very faint.
The relative weights of strokes across the different sizes, the
connecting lines and the spacing are choices in this revival.

## Drawing and composition

In `settings.json` each window is measured from the top left of the
image. Use the baseline at the left edge plus the stated slope times
the horizontal distance into the window. Where letters join, the crop
can also include parts of adjacent strokes. The full scans are in
`reference/`. The PNG of the patent plate is the original raster
extracted from the accompanying PDF.

The paths in `centennial_script.py` use a downward drawing axis.
The nominal capitals run from 0 to 200, the lowercase stems from 97
to 200. The joins meet at 146. Each unit in this drawing corresponds
to six font units. The figures have equal advances. Capitals L, M
and U can lead directly into the following letter. Lowercase z ends
in a separate flick. Leave tracking at zero to keep the other
lowercase joins together. Use at display sizes where the lightest
strokes have room to print.

Four optional endings share their outlines with the
[Centennial flourishes](../../mackellar-centennial-script-flourishes-1876/).
The paths in `swashes.json` are levelled to the adjacent line,
scaled to its capitals and cut back to the join. Select `ss01` for the
stop after *Franklin* in 1892, `ss02` for the open return after
*Manhood*, `ss03` for the upright loop after *Arts* in 1878, and
`ss04` for the comma after *Franklin* in 1878. The `swsh` feature
selects the first stop and the comma together. Allow extra depth
for the lower loop in the third stop.

## Rebuilding

With the repository requirements and skia-pathops 0.9.0 installed,
run the following from the root.

```sh
python collection/centennial-script-1876/source/centennial_script.py --output workspace/centennial-script.otf
python scripts/fontrevival.py import centennial-script-1876 workspace/centennial-script.otf --replace
python scripts/fontrevival.py build centennial-script-1876
python scripts/fontrevival.py check centennial-script-1876
```

The script reads the feature file and the four flourishes beside it.
It exports the drawings for the CFF master. Keep the path records
in `companions.json` aligned with `drawings()` when revising a form.
The routine build starts from `font.ttx`.
