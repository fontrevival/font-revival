# MacKellar Antique No. 46 1876

## Following the settings

The 1876 Handy Book shows Antique No. 6 in eight sizes on
page 137. In the largest size UNCHARITABLENESS heads two
lines about breakfast and supper. In 1878 and 1885 the words
Cold and Hot become Choleric and Petulant on page 235.
The high crossbar of the e, the shape of the g and the
curl of the capital R stay the same. The 1892 Compact Book
prints CHARITABLE and Scolding Helpmeets on page 195.

The American Type Founders Company shows the same eight
sizes as Antique No. 46 in 1896 on page 147. The 24 point
Acquaintances gives the q. Compare the foot and shoulder of
that letter with the p in Helpmeets. The Pacific specimen
of the same year retains No. 6 on pages 266 and 267.
The y of Honestly and the w of Between are useful here.
The period comes from Etc. at the end of the line with
Couplings. The apostrophe follows Legislators in 1878.

In the 1897 copy at Brigham Young University, pages 214 and
215 carry the number 126. Compare the leg of R in MODERN
with the R in UNCHARITABLENESS. The Q of Quotations on
page 215 has an external hook. The j in Subjects bends
under the preceding b. The z comes from Fossilized.
The Z in FOSSILIZED in the 1898 Desk Book on page 203
gives a larger model for the capital. The J follows
Jurisprudence in the Compact Book.

## Fitting the type

I used the large sizes to set the weight and width, then
adjusted the smaller settings to match. The letters stand
700 units high and flat lowercase tops reach 496. The ten
figures share a 495 unit advance. The head of the f in
Breakfast projects above the following a. Affectionate
on page 235 in 1878 shows ff and Officials on page 215
in 1897 shows ffi. Both have a common crossbar. The
standard ligature feature substitutes the longer sequence
first. Ordinary letters are also spaced for use without it.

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

    PYTHONPATH=scripts python collection/mackellar-antique-no46-1876/source/prepare.py --output Antique.otf

Standard builds use font.ttx.
