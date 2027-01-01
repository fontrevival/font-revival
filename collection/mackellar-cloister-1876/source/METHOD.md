# MacKellar Cloister 1876

## From CHAINS OF LOVE to EARTHQUAKE

In the Handy Book, the A in CHAINS and the H in the same word
have a sharply folded crossbar. The M in MODERN has a small
central foot above the baseline. In the 1878 book on page 358,
WOOL-GATHERING shows the extra width of W and the low middle
serif. The two books give almost the same height for their
largest capitals, about 162 pixels. I compared them with the
1885 printing on page 358 and with the much larger setting of
IMPORTED ESSENCE on page 397 of the 1896 American Type Founders
Company specimen. The latter page also shows Q in EARTHQUAKE.
There is a narrow opening where the tail curls into the bowl.

The groups of large figures in Cincinnati’s 1882 book and in
the Compact Book of 1892 helped me follow the curved top of 4
and the turned foot of 7. I took 0 from the second figure row
on page 249. The Z in PRIZES comes from page 254 of the 1897
New York book. The period follows the heading on page 174 of
the Handy Book.

## The missing J

The ribbon above the settings in the Handy Book matches the
issue date of Richard Smith’s US design patent D006893.
J appears between I and K in the top row of the patent sheet.
I followed the solid letter inside its white margin. The dots
surrounding the alphabet belong to the background. I used the
other capitals to set the stem width and the size of the
serif. The curve of the terminal is my reading of the small,
speckled drawing.

## Repeating the work

I set the spacing and pair adjustments for these outlines.
The capitals are 700 units high. The curved letters extend
a little beyond the flat strokes. The figures have individual
widths. All the printed sizes inform one scalable design.

The curves are in cloister.json. In inventory.json, source and
character indices start at zero. Skip spaces when counting in
a setting. Subtract drawing_offset_x from a point’s horizontal
coordinate and apply drawing_to_image to (x, y, 1). This gives
the corresponding position in pixels from the top left corner
of the upright reference.

To repeat the import from the project root run

    PYTHONPATH=scripts python collection/mackellar-cloister-1876/source/prepare.py --output Cloister.otf

Standard builds use font.ttx.
