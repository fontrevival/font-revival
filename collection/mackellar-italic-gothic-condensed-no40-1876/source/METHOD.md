# MacKellar Italic Gothic Condensed No. 40 1876

## Identifying the series

The large capitals on page 115 of the Handy Book of 1876
spell OBLIQUE SQUINTER and EVEN BEND. I based the drawing
on the smaller mixed settings on page 169, including
FINGER-BOARDS and PUBLIC SCHOOL CURRICULUM. Look also at
page 317 in each Eleventh Book, 1878 and 1885, and at
page 224 of the Compact Book of 1892. The American Type
Founders Company gives the number 40 on page 175 of its
1896 collective specimen. On the same page the broader
Italic Gothic also bears the number 40. Its proportions
and lowercase differ.

I levelled each line, removed the inclination of the stems
and scaled the capitals to a common height. The reference
was the sixteen and twenty point type on page 48 of the
Government Printing Office Job Division specimen of 1897.
I compared softened ink masks by twice the sum of products
divided by the sum of squares, allowing translation and
taking the best pair for each character. Median agreement
was 0.97 for 40 characters from the Handy Book and 0.97 for
25 in the Compact Book. For 36 characters in the broader
Italic Gothic it was 0.76.

Case 29 on page 22 of the Census Office list of 1900
begins the lowercase with abca. The d here comes from
page 317 of the 1878 book. The Job Room book of 1904 gives
the period in WASHINGTON, D. C. on the address tag on page
85 and the colon after Gray and Old on the same page.

## Drawing

The stems rise 100 units for every 28 to the right.
The capitals stand 700 units tall. The lowercase line
is about 465 units above the baseline. I kept the high
entry of p, the long f and the loops in g and w.
Figures share an advance of 560 units.

The drawings use a common inclination. I adjusted the
weight of fine strokes and the spacing of pairs. The
photographs retain neighbouring ink where an inclined
stroke reaches over another sort.

## Source coordinates

Each entry in inventory.json identifies a particular impression.
Page images are upright. Source and character indices begin
at zero. Character indices omit spaces. Boxes exclude their
right and bottom edges. To locate a point in a scan, subtract
drawing_offset_x from x and apply drawing_to_image to (x, y, 1).
The origin is the upper left corner of the image.

The drawings are in italic-gothic.json. Pair adjustments are
in features.fea. To assemble the import master run

    PYTHONPATH=scripts python collection/mackellar-italic-gothic-condensed-no40-1876/source/prepare.py --output ItalicGothic.otf

Standard builds use font.ttx.
