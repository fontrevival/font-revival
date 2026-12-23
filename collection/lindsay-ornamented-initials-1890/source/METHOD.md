# Ornamented No. 2

The Library of Congress specimen shows the capitals in “Splendid Opportunity to Build” and the lines below it. The University of Chicago copy sets “Language of Flowers” above “Reminiscences of Idlewild”. The Chicago F, G and W complete the set of distinct letters visible on the two sheets. The year refers to the Library of Congress specimen. The Chicago cover carries no year.

## Reading the impressions

The inventory groups 53 impressions by letter. Each reading locator gives the approximate place of a letter within its line. Adjacent pieces sometimes meet. Use the native box and rotation in `tracing.json` for the selected comparison crop. The Library of Congress sheet reads after a clockwise quarter turn. The Chicago image, extracted directly from the PDF, reads upright. Pixel boxes are half open with their origin at the upper left.

Each drawing uses a grid centred on the selected impression. The centre in `inventory.json` is measured after turning the page. Subtract 170 from a grid x coordinate and 240 from y, multiply each difference by the recorded pixel scale and add the reading centre to locate a point in the scan. The drawing may project beyond the nominal grid. Compare the outer curls of W.

## Ink and spacing

The letters are drawn by hand. The stems, counters and division of the surrounding scrolls follow the source. The fine strokes are only one or two scan pixels wide in many places. Their widths, breaks, tips and the joins in the knotted ornaments are interpretations. Corresponding ornaments on a symmetrical pair of sides share curves. The F, G and W come from particularly small impressions. The comparison crops preserve their original resolution.

The function `drawing(letter)` in `ornamented.py` unites the strokes, turns the vertical axis upward and maps each grid unit to four font units. It centres the ink vertically at 880 and leaves 72 units on each side. Differences in height reflect the ornaments. The resulting paths in `companions.json` use the Private Use assignments in the inventory. The editable font master is `font.ttx`.
