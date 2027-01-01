# MacKellar Sloping Black 1876

## Reading the two cases

On printed page 255 of the Printers’ Handy Book, the white strokes of the shaded letters distinguish them from the solid letters of “Gold Room Bull-Baiting Arena”. Compare the solid headline “Universal Typographic Journal.” on page 65 and the larger “Weather Chronicler” and “Daily Gazette” on page 273. This revival follows the solid case.

George William Witham’s design patent D003730, dated 26 October 1869, shows the alphabet and figures above several settings of “Bank”. The specification on its second page names MacKellar, Smiths & Jordan as assignees and describes the open and closed letters. The Handy Book repeats the date on page 255.

The patent shows one capital between H and K. The long stroke and the turn below the baseline agree in the J of “Journal” and the I of “Daily Item” on page 408 of the Compact Book. Both keys use one outline. The drawing supplies Q, V, X, Z, the ampersand and the joined vowels æ and œ. The speckled field interrupts several hairlines. At these breaks the curves continue the directions on either side, with the lower curls checked against clearer printed capitals.

Compare the dollar sign in the Cincinnati specimen of 1870 with the figure row on page 384 of the Compact Book. The Government Printing Office alphabet on page 62 of the Job Division specimen supplies j, q and w, and the Job Room setting on page 100 supplies the K and O in “Kentucky” and “Orleans”.

## Reading the measurements

The source numbers in inventory.json start at zero in font.json. The boxes refer to the supplied images with the origin at upper left and the right and lower limits excluded. The recorded baseline slopes give downward pixels per pixel to the right. Each affine matrix maps the upright drawing grid back to its source in pixels, with the top of the capitals at zero and the baseline at 700. The two rows give the x and y coefficients and the translation for each output coordinate.

The fitted outlines in fine-strokes.json include the bearings and a common twelve-degree inclination. They use font coordinates, with a baseline at zero and y increasing upwards. The body of the small letters reaches about 440 units. The capitals rise to 700 and flourish below the baseline. All ten figures have the same advance. The pair adjustments include the alternate letters.

## Setting the headlines

Apply the swash feature (swsh) to the last letter of “Typographic”, “Tribune”, “Recorder” or “Exhibits” to see the c, e, r and s variants. Compare the ordinary r in the middle of “Recorder” with the last r. Stylistic set 1 (ss01) gives the m at the end of “Item” and the n within “Universal”. Keep the features off for the ordinary letters. The changes are selective because the choice varies with the setting.

## Reproducing the master

From the repository root, with the pinned Python dependencies installed, run

    PYTHONPATH=scripts python collection/mackellar-sloping-black-1876/source/prepare.py --output SlopingBlack.otf

The script assembles the fitted curves, space, shared character mapping and OpenType features into a CFF OpenType master. The import command produces source/font.ttx. Subsequent builds use that editable master.
