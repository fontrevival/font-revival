# Cincinnati English Roman 1888

The Cincinnati Type Foundry printed English No. 2 and Three-Line Nonpareil
No. 4 on page 17 of its Seventeenth Book of Specimens. The two scans of
this page are parallel binary encodings. Both show a loop inside the tail
of Q, a short rising stroke on the foot of R, a complete lowercase row and
small capitals with a separate J. Each figure row divides after 5 to make
room for the lowercase alphabet.

## Comparing the settings

On page 14 of the Cincinnati book of 1882 the two larger sizes are English
No. 2 and Great Primer No. 4. The Great Primer small capitals skip J.
Compare this row with English immediately above and both rows on the
1888 page. The two MacKellar, Smiths & Jordan settings on page 116 of
the 1878 Eleventh Book and page 150 of the 1892 Compact Book are English
No. 4 and Great Primer No. 3 in the Scotch-Face series. The numbers differ
between foundries. Compare the openings of C and G, the proportions of
M and the two curves of Q. After fitting a single horizontal scale and
offset, the positions of A through V in the two largest rows of 1888
and 1892 agree to within two percent of the mean pitch, measured as
the root mean square residual of the ink centres.

The 1892 impression preserves the contrast of the stems and hairlines.
Great Primer supplies A through V, the figures and most of the lowercase.
English supplies W through Z, q in “acquire” and z in “lazy”. The 1882
text supplies x in “proxima” and æ in “vigilæ”. Its Great Primer small
capitals supply the row except for J, which comes from English.

## Marks and joining forms

The 1876 Handy Book supplies the dollar sign in the advertised price
of The American Printer, both parentheses around “Screw or Lever,” and
the ampersand in the signature under the ink prices on page 59. The
double stroke of the dollar sign repeats in the prices on pages 57–59.
The paragraph sign occurs in Genesis on page 110 in 1878. Compare the
quotation and apostrophe in the verses on page 114 with the exclamation
point and long dash on page 115. The two straight keyboard quotes select
the corresponding closing marks.

The standard ligatures follow “effrenata” and “finem” in the Latin
passage on page 116, “flower” on page 112 and “sufficiently” on page 61
of the Handy Book. The OpenType features are liga for ff, fi, fl and ffi,
smcp for small capitals from lowercase and c2sc for small capitals from
uppercase. The 26 small capitals have their own drawings.

## Fitting and reproduction

The inventory gives native rectangles from the upper left, excluding
the right and lower edges. Turn a landscape crop clockwise by 90 degrees
to read it. For the fine adjustment, fit the bottom edges of letters on
the same line, excluding descenders and isolated specks. The angle follows
the median of the fitted slopes at five ink cutoffs. Angles below half
a pixel across the line are left at zero. Sampling and filtering precede
selection of the ink components. Correct the small inclination on the
curves before scaling and rounding.

The fitted contours in fine-strokes.json follow the same crops as the
tracings. They restore broken diagonals, separate touching serifs and
clarify small marks and joins. The body height is 450 units and nominal
capital height is 700. The original advances and glyph indices are retained.
The figures have a common width. Kerning leaves room for the tail of small Q
before A and small X.

To reproduce the CFF OpenType master with the repository dependencies and
Potrace 1.16, run this command at the repository root.

    PYTHONPATH=scripts python collection/cincinnati-english-roman-1888/source/prepare.py --output cincinnati.otf

The import command writes the editable source/font.ttx for ordinary builds.
