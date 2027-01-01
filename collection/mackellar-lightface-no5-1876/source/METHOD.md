# MacKellar Lightface No. 5 1876

## Identifying the case

Compare “OBJECT OF INTEREST” at the foot of page 118 of the 1876 Printers’ Handy Book with the same line on page 131 of the 1896 American Type Founders Company specimen. The narrow J has a hanging ball at its left, the C has a long top spur and the foot of R curls up. MacKellar calls the face Lightface No. 5. The later page calls it Lightface No. 45.

Page 177 of the 1892 Compact Book shows the full range from 6 to 36 point. The broadest letters in “Moneys on Deposit ’87” establish the proportions of the case. The larger examples give a clear view of the shoulders, ball terminals and slight brackets where the long hairlines grow into the stems. The 1896 setting of “Fine Scenery in Fairmount Park” supplies most of the small round letters.

The Job Division specimen of the United States Government Printing Office shows alphabets headed “Light Face” on printed page 27. The cases are numbered 29, 30, 31, 32, 33, 35, 37 and 39. On page 32 of Job Room Type Faces the same eight cases bear the name Lightface No. 5. The widths and construction of the B, E, G, I and N agree with the Philadelphia settings. The 1897 page carries the mark “A D F”. The comparison identifies a shared letter design. The origin of the Office’s matrices remains uncertain.

The Office alphabet completes K, Q, Z and j. The loop inside Q can be seen at 28 and 22 point. In the smaller capitals the diagonals are comparatively heavier. Their weights here follow those of the larger impressions. The comma comes from “40,000” in the Handy Book, the period from “work.” on the 1904 page and the hyphen from “HALF-AND-HALF” in the Compact Book.

## Reading the drawings

The cap line is 700 and the small body is 465 units high on a 1,000-unit em. Rounded forms project slightly above and below their lines. The ten figures share a 606-unit advance. The curved apostrophe also serves the straight apostrophe key.

The source indices in inventory.json start at zero in font.json. Crop coordinates refer to the supplied upright images. The origin is at upper left and the lower and right limits are excluded. The two rows of each registration matrix transform a point (x, y, 1) on the drawing before sidebearings to a pixel position on the complete page. Subtract the recorded horizontal offset from the coordinates in lightface.json to recover that drawing. The registrations include the small tilts of the printed lines. They align the impressions for comparison and leave the finished letters upright.

## Reproducing the master

With the project dependencies installed, run from the repository root

    PYTHONPATH=scripts python collection/mackellar-lightface-no5-1876/source/prepare.py --output Lightface.otf

The script combines the Bézier outlines, space, apostrophe mapping, metrics and kerning in a CFF OpenType font for import. Subsequent builds use the editable source/font.ttx.
