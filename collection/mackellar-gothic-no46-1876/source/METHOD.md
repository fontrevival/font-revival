# MacKellar Gothic No. 46 1876

## Reading the series

The lower half of page 161 and all of page 162 in the 1876
Handy Book show a run of mixed-case Gothics. The faces have
different numbers from one body to another. The Nonpareil is
No. 6. The Brevier, Long Primer and Pica are No. 3. Larger
settings include No. 2 and some carry no number. Compare
the lines headed FRIENDLINESS and SHORTNESS with the same
words on page 305 of the Eleventh Book.

In the 1892 Compact Book these settings fall below the lighter
Gothic on page 216. The American Type Founders Company brings
them together on page 157 in 1896, in reverse order of size,
as Gothic No. 46. That page also repeats the barometric
vaticinator and the impending domestic thunderstorm from
the Nonpareil setting.

## Selecting letters

The Eleventh Book supplies an unusually clear Q in
UNCONQUERABLENESS. The bottom of the bowl meets a short arch
with two feet. Compare the rising spur at the bottom right of G
in PLOUGH, page 268 of the 1898 Desk Book, with the G of
CONSIGNMENTS in 1896. Both lack a horizontal bar.
I used the g of Brigadier in 1896. Its lower counter is
long and narrow.

The Desk Book changes the number on page 268, immediately
after the 48-point line. The K is from MARK PEARL on the next
page. I compared this 36-point No. 27 setting with the 36-point
examples in the earlier books. The capitals and lowercase
agree in cut and proportion. This comparison concerns that
particular setting.

The 1876 Brevier line supplies q in Liquors. Lowercase x
appears in Explosions in 1876, 1878 and 1885. I followed the
1878 impression. On page 68 of the Government Printing Office
book the 6-point No. 6 case bears the initials McK S & J.
Its alphabet supplies the missing j and confirms x. These
small impressions show the direction and extent of each stroke
more clearly than its exact thickness. I drew them at the weight
of the display letters. The straight apostrophe shares the curve
of the printed apostrophe.

## Rebuilding

The outlines in gothic.json are in font units. The flat capitals
reach 700 and the flat lowercase 460. I measured the slope of
each line and registered the drawings against the original
photographs. The matrices in inventory.json map a drawing to
the image after its left bearing adjustment is removed.
Character offsets in a setting ignore spaces and start at zero.

To assemble the import font from the repository root run

    PYTHONPATH=scripts python collection/mackellar-gothic-no46-1876/source/prepare.py --output Gothic46.otf

Standard builds use font.ttx.
