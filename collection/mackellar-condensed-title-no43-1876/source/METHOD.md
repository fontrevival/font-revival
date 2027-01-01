# MacKellar Condensed Title No. 43 1876

## Finding the same design

On page 108 of the Philadelphia Handy Book, CAPITOL PORTENTS
sits over Suggestive Cabinet Whistles. On page 134 of the
American Type Founders Company specimen of 1896, the same
lines appear in reverse order. The Handy Book calls this
Condensed Title No. 3. The later book gives it the number 43.
The Compact Book of 1892 uses the older number on page 181.
Compare the R in PORTENTS and the large loop of the g in
Suggestive. The American Type Founders Company Handy Specimen
Book of 1897 repeats PORTENTS on page 121.

The Government Printing Office shows the face under No. 3 on
page 55 in 1897, with the credit M L & Co. The 48-point letters
on page 73 and figures on page 79 carry the credit McK S & J.
The credits are kept with the individual settings. A match
of letterforms does not establish who made the punches.

To check the smaller alphabet, I compared the shared letters of
the 18-point line with the corresponding bodies in the four
foundry specimens above and in the Eleventh Book of 1878.
The comparison used centred ink masks at equal capital height.
It allowed small shifts but preserved the widths. With a single
best impression for each shared character, the median overlap
was 96 to 97 percent. The neighbouring designs on page 182 of
the Compact Book gave 84 and 85 percent by the same measure.

## From print to outlines

The 18-point alphabet supplies Q, V, X, Z, q, w and z. The
large lowercase line on page 73 supplies the j and the narrow
m. The m in Humours on Handy Book page 108 has almost the
same width relative to its capitals. The models for the large
lowercase letters on page 134 include the d of Childish and
the g of Frolicking. The exclamation mark and comma come
from Interlopers, Beware! in the Eleventh Book. Compare the
lining figures on page 79 of the government book with the
second showing on page 124 in 1904.

The drawing uses a 1,000-unit em, a capital height of 700
and a lowercase height of 444. Each figure occupies 490
units. I adjusted narrow gaps in the serifs and opened the
space next to the ear of g for reproduction at smaller sizes.

Each entry in inventory.json identifies an impression.
Source and character indices start at zero. Character indices
omit spaces. The image boxes refer to the upright page, with
exclusive right and lower edges. To locate a point in the
image, subtract drawing_offset_x from the x coordinate and
apply drawing_to_image to (x, y, 1). The origin of the image
is its upper left corner.

The curves are in condensed-title-43.json. Spacing adjustments
are in features.fea. To assemble the import master run

    PYTHONPATH=scripts python collection/mackellar-condensed-title-no43-1876/source/prepare.py --output CondensedTitle.otf

Standard builds use font.ttx.
