# MacKellar Clarendon No. 40 1876

## Identification

MacKellar, Smiths & Jordan printed FORTY THOUSAND DOLLARS WANTED
above Security Unlimited in Minion Clarendon in the 1876 Handy
Book, page 125. The label says the face was also available
on Nonpareil. In 1878 and 1885 the firm set a passage about
the American Revolution in eight bodies on page 211. Compare
the shape of the R in YORKTOWN and the open foot of the 2.
Page 187 of the 1892 Compact Book again has Security Unlimited.
The 1896 specimen of the American Type Founders Company calls
the series Clarendon No. 40 on page 140. The New York book
of 1897 labels the smaller settings on page 189 the same way.
The two larger lines there have other numbers.

The commercial pages lack J, Q, j and z. In the 1897 Government
Printing Office Job Division book, page 52, the setting numbered
1–3 gives both alphabets and figures on one line, described as
an eight point body with a six point face. The margin reads
A D F. There is no series number there. The shapes support the
identification. For instance the 44 distinct shared letters and
figures in the Handy Book Minion setting have a median overlap
of 0.970 with the government alphabet after alignment. For each
character the comparison uses the best repeated impression,
a common capital height and a correction for the measured slope
of the type line. Overlap is twice the sum of products of the
softened ink masks divided by the sum of their squared values.

## Drawing and setting

The Minion and six point faces guide the proportions of a
single scalable design. The heavier display lines COSMOGRAPH
and MUDGEON on the 1876 page have much thicker strokes.
Those settings were kept separate. The capitals here are
700 units high and the lowercase line is at 480. The figures
are based on several of the complete runs printed on page 211
and on the other pages listed in inventory.json.

The small alphabet on page 52 has a capital height of 27 pixels.
For Q, j and z this is the only impression used. The feet of
the z and the hook of the j are consequently less certain.
The 1904 Job Room specimen on page 127 supplies a second J
in JETTIED, and the fl in flower on its last line. Compare
the ff of Afford in the 1897 New York book, where its end
projects over the o, and the fi of Magnificent on page 140
of the 1896 specimen. The three ligatures have individual
codes. The liga feature also substitutes them in ordinary text.
The straight apostrophe shares the drawing of the curved mark.
## Source coordinates

In inventory.json, page and character indices begin at zero.
Character indices skip spaces. Each ligature entry points
to its first letter.
Crop coordinates use the upright page, with the right and
bottom limits excluded. To locate an outline point on its
source, subtract drawing_offset_x from x and multiply
(x, y, 1) by drawing_to_image. The upper left is the origin.

The curves in clarendon.json and the substitutions
and pair adjustments in features.fea supply the import master.
Recreate it from the repository root with

    PYTHONPATH=scripts python collection/mackellar-clarendon-no40-1876/source/prepare.py --output Clarendon.otf

Standard builds use font.ttx.
