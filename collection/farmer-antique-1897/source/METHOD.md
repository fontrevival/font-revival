# Farmer Antique 1897

## The seven cases

On page 34 of the 1897 Job Division book, the line called
Antique No. 4 is six point. The other six lines are called
Antique No. 6. They range from eight to twenty-eight point.
The marks at the left read 25–4, 27–4, 29–4, 31–4, 33–4, 37–4
and 39–4. Each carries the initials A D F. The attribution to
A. D. Farmer & Son follows this mark. The firm appears in
full in a Roman caption on [page 1 of the same book](https://archive.org/details/specimensofjobdi00unit/page/n11/mode/1up).
The case marks are evidence of supply. The original designer
is unknown.

In the 1904 Job Room specimen, page 48 groups the same seven
sizes as Antique No. 4. The left margin identifies them by
the same numbers in cabinet 15. Compare the capital J, the
R with its turned leg, the short plain foot of b and the
two loops of the g in the wide setting FARMERS IN JAPAN
with case 39–4 on the earlier page. Twenty different letters
occur in both. Their proportions agree after levelling the
two lines and matching the capital height.

## Drawing

The large cases guide the proportions. The flat capitals
reach 700 units and the lowercase reaches 526. The last
line on the 1897 page rises to the right by about 11 pixels
in 1,000. The measurements preserve that slope. The digital
baseline is level. The 1897 page gives the whole alphabet,
including the loop inside Q. Its longest figure rows stop
at nine. The 1904 display shows the zero twice, in 50 and
10. The 5 in that setting has a shallow curve at the top.

The fi in first comes from the small block about paper at
the upper left of the 1904 page. Its details are less clear
than the larger fl in flesh, at the lower right. The fi has
an open join above the crossbar and the fl closes at the top.
Both are available through the standard liga feature and
as individual characters.

## Source coordinates

In inventory.json the source index and the character index
start at zero. Character indices omit spaces and refer to
the first character of each ligature. The native box is in
page pixels, excluding the lower and right bounds. The origin
is at the upper left of the page. To map a point of antique.json
to the scan, subtract drawing_offset_x from x, then multiply
(x, y, 1) by drawing_to_image. The matrix includes the recorded
horizontal scale.

To recreate the import master from the repository root, run

    PYTHONPATH=scripts python collection/farmer-antique-1897/source/prepare.py --output Farmer.otf

Standard builds use font.ttx.
