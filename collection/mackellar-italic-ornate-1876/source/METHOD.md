# MacKellar Italic Ornate 1876

## A summer excursion

The Handy Book follows an unfortunate traveller from COGITATION
ON SUMMER JAUNTING to MIDNIGHT THINKINGS. The six sizes share
a lettering design. I compared the page with the revised account
on page 324 of the 1878 and 1885 books. The 1878 printing shows
the q in Mosquitos and a particularly clear row of ten figures.
The 1892 Compact Book supplies the Y in VALLEYS and the small
J in JAUNTINGS. The 1896 American Type Founders Company printing
on page 192 gives larger models for most of the lowercase.

## Richard Smith’s drawing

The patent date in the heading of the Handy Book agrees with the
issue date of US design patent D007154. Both the first line of
capitals and the row beginning W show the distinctive turns of
the swashes. Smith assigned the design to MacKellar, Smiths &
Jordan.

X, Z, j, the ampersand and the dollar sign come from that sheet.
The scan is speckled. I followed the surviving strokes and used
the proportions of the printed serifs, the dot of i and the
taper of the printed flourishes to guide the joins. The small
terminals, especially the ends of the swashes on X, Z and the
ampersand, are interpretations. The ampersand is distinct from
the diagonal word printed at each end of many rows of figures.

## Fitting the lines

I measured the slope of each printed line and the lean of
the stems separately. I drew the letters upright and restored
a lean of 240 units to the right per 1000 units up. The cap
height is 700 units and the x-height is 483. The weight of the
large letters follows the clearer of the repeat impressions.
A few small letters, such as b and q, have heavier stems than
their lightest printing. I preserved the crossing loops, the
turn below the S and the little fork to the right of M.

The advances and kerning are new. Both apostrophe keys bring
up the mark in EMPIRE’S. The optional dlig feature sets the
three lowercase letters a n d as the foundry’s diagonal word.
This drawing also appears as american-type-founders-company-1896-p192-italic-ornate-and
in the collection. I put it back on the scale and baseline of
the line beginning Harmonious. The feature operates on the
sequence of letters even within a longer word. Apply it just
to the intended text.

## Checking a printed model

The source crops keep the paper and occasional parts of nearby
letters at the corners of the bounding box. The stored curves
are in ornate.json. Each entry in inventory.json identifies a
model. Source and character indices start at zero. Skip spaces
and count [and] as a single sort. Subtract drawing_offset_x from
x and apply drawing_to_image to (x, y, 1) to locate a point in
the original pixels measured from the upper left.

To reproduce the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-italic-ornate-1876/source/prepare.py --output ItalicOrnate.otf

Standard builds use font.ttx.
