# MacKellar Bradford 1876

## Reading the sources

The Handy Book names Old Style No. 2 the Bradford Series and sets a life of Andrew Bradford. The year in the family name identifies the Handy Book. The Philadelphia specimen gives the name of its subject without identifying the designer. The 1878 and 1885 books show the same text alongside alphabets of regular capitals and small capitals. The Compact Book has two runs of the biography. Use the standard series on pages 87–88. The page with “Antiquarians” provides the lowercase q. The title and the same setting appear under the number 76 in the American Type Founders Company specimen. Page 50 of the 1904 Government Printing Office book identifies a solid and a leaded setting as Bradford Old Style No. 76. Use the z in “citizen” in the leaded setting.

## Drawings

Page 51 in the Handy Book supplies the figures. The Two-Line Small Pica on page 97 of the 1878 book is unusually clear through U. The Pica on page 96 completes the alphabet and prints the separate small capitals. Compare the Q tails and the hooks on J. G, H and S in the small capitals use the clearer impressions on the corresponding 1885 page. The Nonpareil setting on page 95 of the 1878 book gives j in “Majesty”. The semicolon in “father” and opening quotation mark before “with” come from the Nonpareil and Pearl settings on page 95 of the 1885 book. Only the opening form is visible. The joined ct comes from “connected” on the next page, fi from “first” and ffi from “office”.

The inventory gives the word, body and coordinates for each drawing. Read each rectangle from the top left of the supplied image, excluding the far edge. Each recipe enlarges that crop by bicubic interpolation before filtering and separating ink from paper. The letter and its counters must survive together. Local line slopes are corrected on the traced curves in the positive-up coordinate system. The regular capitals share a nominal height of 700 units. The small capitals reach about 450. The ten figures share a width and keep the varying ascents and descents of the 1876 row. The bearings, kerning and space are editorial. The ASCII apostrophe shares the shape from “father’s”.

## Reproducing the master

Run the following from the repository root with the project dependencies and Potrace 1.16.

    PYTHONPATH=scripts python collection/mackellar-bradford-1876/source/prepare.py --output bradford.otf

The import command converts the CFF OpenType master to source/font.ttx. Normal builds use that editable source directly. The feature file keeps the joined forms discretionary and permits separate conversion of lowercase and capital letters to small capitals.
