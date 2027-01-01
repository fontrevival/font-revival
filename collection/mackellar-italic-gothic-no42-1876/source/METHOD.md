# MacKellar Italic Gothic No. 42 1876

## Identifying the series

The 1876 Handy Book calls this Italic Gothic No. 2. The
settings on page 170 include Type-Founders’ Artillery and
ORTHOGRAPHICAL HUMMERS. The 1878 and 1885 Eleventh Books
show the series on page 317 and the Compact Book of 1892
shows it on page 225. In the 1896 collective specimen the
American Type Founders Company uses No. 42 on page 176.
The Census Office uses No. 42 for the alphabets on pages
21 and 22 of its 1900 list. The 1897 Job Division book
retains No. 2 and gives different credits at eight and
ten points.

To check the identification I levelled each printed line,
removed the inclination of its principal stems and scaled
the capitals to a common height. I compared softened ink
masks by twice the sum of products divided by the sum of
squares, allowing translation and taking the best pair for
each character. Against the ten point Census Office setting
the median agreement was 0.97 for 57 characters in the small
Handy Book sizes and 0.97 for 52 in the Compact Book.

Page 88 of the 1904 Job Room book shows the short foot on
a, the single-storey g and the same leg on R under the
number 5. The median agreement with the Census Office was
0.98 for 44 characters at eight points and 0.97 for 42 at
ten. I used the semicolon after Charms and the dollar sign
in Pay $2 from this page. The eight point Handy Book
setting gives the period in Co., and the Compact Book
supplies the apostrophe in BLACKSTONE’S.

## Drawing

The stems rise 100 units for every 30 to the right.
The capitals stand 700 units tall. The lowercase line is
425 units above the baseline and the long stems of p and
q reach 260 below. I retained the small tail on Q, the
opening at the top of 4 and the crossing in the middle
of 8. Figures share an advance of 625 units.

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

    PYTHONPATH=scripts python collection/mackellar-italic-gothic-no42-1876/source/prepare.py --output ItalicGothic.otf

Standard builds use font.ttx.
