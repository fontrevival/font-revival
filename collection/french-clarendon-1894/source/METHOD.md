# French Clarendon 1894

## The two tails of Q

John Ryan’s specimen of 1894 names this French Clarendon on pages
195 and 196. The Q of MOQUETTE has a small loop at the bottom of
the bowl. Compare QUOIN on page 392 of the Pacific Coast Blue Book
of 1896. The tail goes down much further. Choose stylistic set 1
(`ss01`) for this second Q. Both occupy the same space.

The Desk Book of the American Type Founders Company, 1898, shows
the broad, almost flat curves at the top and bottom of the bowls.
I used the New York Public Library copy at page 220 for much of
the alphabet. The two strokes of the lower x are easiest to see
in Examination, on page 190 of the company’s 1896 specimen.
The letter q follows Picturesque in MacKellar’s 1876 Handy Book,
page 176. The j comes from “a jack rabbit” in the United States
Government Printing Office book, page 128.

## Figures and small marks

Compare 4 and y in “Ornamental Types BORDERS 4” on Ryan’s page 196.
The figures at the foot of page 237 of the 1892 Compact Book and
the large 2 and 8 on page 240 of the 1897 specimen help separate
the heads and feet. The earlier proof used the 1890 Marder, Luse
& Co. guide, page 275, for several figures, F and M. That page
is here for comparison. Page 34 of the firm’s 1889 specimen supplies
the question mark at the end of “Where was his Step-Mother?”.
I used the printed height to place its dot and interpreted the hook
at the weight of the capitals.

The exclamation point follows BUTTERNUT on Pacific page 392.
The next page has “Pleasing & Refined”, with a clear ampersand and
a joined fi. Effects on page 241 of the 1897 book gives ff.
Standard ligatures (`liga`) select both joined forms.

## Drawing and spacing

I levelled the lines, drew the large strokes against a cap height
of 700 and kept the x-height at 493. I fitted the new outlines to
the existing advances and adjusted the gaps between pairs. Both
apostrophe keys share a single drawing. The lining figures retain
their individual widths without pair adjustments between digits.

The curves are in outlines.json. The inventory records the setting
and position in the scan for each drawing. Count from zero and skip
spaces. Subtract drawing_offset_x from x, then apply the two rows
of drawing_to_image to (x, y, 1) to obtain pixel coordinates from
the top left of the reference. The two earlier comparison sheets
show the work on letters and figures in version 1.002. The regular
comparison shows the revision from 1.002 to 1.003.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/french-clarendon-1894/source/prepare.py --output FrenchClarendon.otf

Standard builds use font.ttx.
