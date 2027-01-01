# MacKellar Condensed Clarendon No. 40 1876

## Identification

The Handy Book of 1876 shows nine bodies on page 124. Compare
WEATHERCOCK over Political Turnaround with the same words in
reverse order on page 139 of the 1896 collective specimen of
the American Type Founders Company. The latter calls this
series Condensed Clarendon No. 40. The words GOFFERING and
WORTHLESS on page 186 of the 1892 Compact Book recur on
page 133 of the American Type Founders Company Handy Specimen
Book of 1897. That page labels the larger Latest CARD as No. 10.
The drawings here use the settings of No. 40 on that page.

The Job Division alphabets of 1897 on pages 52 and 53 carry
the marginal letters A D F. These settings supply, among others,
the j and z missing from the Philadelphia pages. Compare the
hook inside Q, the curl at the end of R and the broad lower
loop on g. At the larger sizes even the proportions agree closely.
On reducing the ink of both settings to the same capital height
and correcting the line slope, the 19 shared letters in CALUMNY
POWDERS and its accompanying lines on page 209 of the 1878
book give a median overlap of 0.978 with the 48 point alphabet.
The overlap is twice the sum of products of the softened ink
masks divided by the sum of their squared values. Repeated
letters use the best matching impression after translation.

## Drawing and setting

Flat capitals reach 700 units. The lowercase line is at 480,
with overshoot for the curves. The smaller government bodies
have a relatively high lowercase. I used the proportions of the
larger lettering. Compare the f in Freedom of the Ballot with
the f immediately before g in the alphabet. The former shows
the complete terminal in isolation.

The separate small capitals on page 52 measure 29, 36 and 47
pixels in rows whose full capitals measure 37, 47 and 61.
Their common digital height is 540 units. Widths follow the
smaller letters. The small K, L, M, U, W, X and Z have their
own stroke arrangements. The others use the full capitals as
a guide to curves obscured in the smaller impressions. Use
smcp for lowercase letters and c2sc for capitals.

The Handy Book of 1876 supplies fl in Trifler and ffl in
Baffled. The Eleventh Books of 1878 and 1885 show the ffi
of Office-Seekers on page 208 and ff in Effectual on page
209. The second f extends above the next e. Page 54 of the
1904 Government Printing Office Job Room book supplies fi
in figures, the ampersand in CAXTON & CO. and the semicolon
after England. The five ligatures have individual codes and
ordinary sequences also select them through liga.

## Source coordinates

In inventory.json, page and character indices begin at zero.
Character indices skip spaces and the braces marking small
capitals. Each ligature entry points to its first letter.
Crop coordinates use the upright page, with the right and
bottom limits excluded. To locate an outline point on its
source, subtract drawing_offset_x from x and multiply
(x, y, 1) by drawing_to_image. The upper left is the origin.

The curves in condensed-clarendon.json and the substitutions
and pair adjustments in features.fea supply the import master.
Recreate it from the repository root with

    PYTHONPATH=scripts python collection/mackellar-condensed-clarendon-no40-1876/source/prepare.py --output CondensedClarendon.otf

Standard builds use font.ttx.
