# MacKellar Antique No. 45 1876

## Five numbers for one face

In the 1876 Handy Book, page 134, look for Antique No. 5.
The q comes from Liquors and the z from Buzzards.
The 1878 and 1885 books place the same face on pages 232
and 233. Compare the two settings of LUXURIOUS RELISHES
for the J in Jelly and Jam and the x in Flaxseed. The j
in Dejection reaches back under the e. The 1892 Compact
Book prints LIQUID on page 194. The tail of Q loops
inside the bowl before turning up outside it.

The American Type Founders Company calls the face Antique
No. 45 on page 146 of its 1896 book. Manifestation gives
a clear model for the overhanging f. The New York book of
1897 calls it No. 15 on page 181. The Brigham Young University
copy of a different 1897 specimen calls it No. 125 on pages
212 and 213. Compare the shape of the R and the wide feet
of the capitals there and in the 1898 Desk Book on page 202.

On page 524 of the 1906 American Line Type Book, the name
is Lining Antique No. 525. The letter Z appears in Zion
under CALEDONIAN SPORT. MARKET REPORT supplies the dollar
sign. The model title page opposite supplies the Y and
the point in DR. ROYAL HYDE.

## Fitting the type

I set the capitals to 700 units and the lowercase to 500
at the flat tops. The figures share an advance of 706.
The joined fl follows Reflection on page 233 in 1878,
fi comes from Confiscated on page 213 in 1897 and ff
from Effects on page 524 in 1906. Each pair has a common
bar. In the 1897 line with Difficulties the first f is
damaged. I left a separate ffi ligature for a clearer
impression. With ligatures enabled, ffi sets as ff and i.

The review crops show original ink. At j, f and ff they
include a little of the preceding or following letter.
The corresponding excluded_boxes record the parts of the
crop omitted when matching each drawing to the page.
The boxes in inventory.json are measured on the original
upright pages. Coordinates start at the upper left and
exclude the right and bottom limits. Indices start at zero.
The character index ignores spaces and points to the first
letter of a ligature. Numerical equivalents for old body
names are approximate. For each curve in antique.json,
subtract drawing_offset_x from x, then multiply (x, y, 1)
by drawing_to_image to locate it on the page. The matrix
includes the measured slope of the line and the horizontal
scale used in matching it.

To recreate the import master from the repository root, run

    PYTHONPATH=scripts python collection/mackellar-antique-no45-1876/source/prepare.py --output Antique.otf

Standard builds use font.ttx.
