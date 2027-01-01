# MacKellar Half Title 1876

## Identifying the case

On page 100 of the Printers’ Handy Book, MacKellar, Smiths & Jordan
put Half-Title above Lightface No. 4. The two-line
specimens show the low crossbar of A, the hook on R and the
twin points of W. The smaller settings add figures.
On page 176 of the Compact Book, compare the R and S in LOVERS’
LETTERS with the same capitals in TRIPHAMMER ON FIRST IMPRESSIONS
in the Handy Book.

The American Type Founders Company calls the capitals Half-Title
No. 40 on page 132 of its 1896 book. The first two bodies repeat
the lines about the triphammer and the chopstick. Below them,
No. 42 includes lowercase type. Its letters form a separate case.

The Census Division specimen printed in Washington opens cabinet 3
to cases 25 and 26 on page 14. Each line shows a complete alphabet
beside a row of figures. Look at the hairline leg of N, the round
toe of 7 and the nearly vertical inner sides of 0. The two
impressions preserve the thin strokes differently. The alphabet
supplies Q, V, X, Y and Z, all absent from the Handy Book setting.

## Measurements

The eight-point lines give the proportions of one scalable face.
The median ink height is about 41 pixels. A local straight line
through the centres of the letters sets the slope of each row.
The adjacent figures have their own fitted line. The 700-unit
cap height leaves room below the baseline for the tail of Q.
The figures have a common advance of 728 units.

The ampersand and hyphen come from the Handy Book. The Compact
Book supplies the apostrophe. The comma follows SCALPLOCK in the
American Type Founders Company book and the period follows
MISSOURI in the 1904 Government Printing Office book on page 7.

The source indices in inventory.json start at zero. The crop boxes
exclude the right and bottom edges. Text offsets omit spaces.
Subtract drawing_offset_x from the outline x coordinate and
apply the two rows of drawing_to_image to (x, y, 1) to locate
the drawing in the upright page. Units on the page are pixels
measured from the top left.

The cubic paths in half-title.json and the adjustments in
features.fea generate the import master. From the repository
root with the project dependencies installed, run

    PYTHONPATH=scripts python collection/mackellar-half-title-1876/source/prepare.py --output HalfTitle.otf

Standard builds use font.ttx.
