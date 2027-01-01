# MacKellar Lightface Extended No. 40 1876

## Identifying the series

Wide Extended Fertile Plains on page 119 of the 1876 Handy Book
gives the W with its narrow second downstroke. The E and L have
long flat serifs and the lowercase d a high, square head.
Compare the setting of Governor’s Proclamation on page 200 in
the Eleventh Books of 1878 and 1885. In the Compact Book of 1892
the same series appears above Title Extended on page 180.
The heavier face has much larger stems.

On page 133 of the 1896 American Type Founders Company book,
the series beginning Cold Evening carries the number 40. The
two larger settings above it carry number 30. Page 179 of the
New York book of 1897 makes the same distinction. The Pacific
Coast book shows NICER BOYS under Light-Face Extended on page
244. The R has the same curved leg with a short, rising tip.
The next page shows LAND OFFER and the price per acre.

In 1897 the Government Printing Office credits Light Face
Extended to M L & Co on page 32. The 18-point setting begins
the lowercase with a, c, b, d. Its alphabet through M and v
shares 22 distinct letters with the 18-point No. 40 on page
133. Their median overlap is about 95 percent. For this check
the impressions were deskewed to the measured line slopes and
scaled uniformly to the same capital height. I used the best
matching impression per letter and measured twice the product
of the two softened masks divided by the sum of their squared
intensities. The 20-point setting on Pacific Coast page 244
agrees closely with the 18-point government letters as well.
The comparison establishes a match in appearance. The credit
alone does not establish who made the punches.

## Drawing and spacing

The large settings give the proportions of the stems. The
government alphabet gives the full shapes of V, X, Z and j.
The width of the crossbar on 4 follows 4283 LEAGUES. The 9
in Museum 9 has a shallower bowl than the 6 in Amid 67.
The 4 advances 997 units and the other digits advance 797.

The small œ in Homœopathic comes from the 1876 Handy Book.
The 1904 Job Room setting of Cæsar on page 40 supplies æ
and the parentheses. The joins of both letters use the curves
of the separate lowercase letters as guides. The ampersand
with a ball terminal comes from URSA & MAJOR in the 1885
book. The insurance card in the Job Room book shows a second
form with a horizontal stroke that is absent here.

One em is 1,000 units. The capitals stand at 700 and the
lowercase at 447 with a small allowance for curved letters.
The fine lines are usually 18 to 22 units thick. The spacing
takes its cue from the gaps in OBEDIENT CHILDREN and Contented
Families. The kerning table brings diagonals and projecting
arms closer where the contours allow it.

Each entry in inventory.json records a particular impression.
Source and character indices start at zero. Character indices
omit spaces. The boxes refer to the upright image. The right
and lower limits are exclusive. To locate a point in the scan,
subtract drawing_offset_x from x, then apply drawing_to_image
to (x, y, 1). The origin of the scan is the upper left corner.
The crop of j includes the right edge of i so the curved
descender can be seen in full.

The drawings are in lightface-extended-40.json. Pair adjustments
are in features.fea. To assemble the import master run

    PYTHONPATH=scripts python collection/mackellar-lightface-extended-no40-1876/source/prepare.py --output LightfaceExtended.otf

Standard builds use font.ttx.
