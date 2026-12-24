# Centennial Ornamented Capitals

The English Centennial Script setting on page 64 of the *Eleventh Book*
(1878) gives all twenty-six initials in order. The 1885 printing repeats
the same line. In the Handy Book of 1876 the alphabet runs in separate
groups at different sizes. These impressions reveal the hatching between
the strokes, particularly on the left of C and in the lower bowl of B.
The dark reproduction of page 237 of the American Type Founders Company
specimen of 1896 confirms the silhouette of sixteen of the initials.

The script has the characteristic proportions of Peter A. Jordan’s
United States design patent 8,420 of June 22, 1875. His plate shows
the ordinary letters. The foundry specimen supplies each engraved
surround. The identity of its engraver remains uncertain.

## Sources of the outlines

| Letters | Printed page | Setting |
| --- | --- | --- |
| A–F | Handy Book, 1876, page 39 | Largest alphabet row |
| G–J | Handy Book, 1876, page 39 | Row following the Bachelor and Gentleman example |
| K–L, N–T | Handy Book, 1876, page 39 | Row below the Manhood example |
| M | Compact Book, 1892, page 50b | Manhood |
| U, W | Eleventh Book, 1878, page 64 | Uncorrupted and Works |
| V | Compact Book, 1892, page 50b | Varieties |
| X–Z | Eleventh Book, 1878, page 64 | English alphabet row |

Each crop in `tracing.json` uses the full reference image, with the
origin at upper left. The cap line runs through the recorded ordinate
at the left of the crop. Its slope describes the local skew of the
printing. The measured height belongs to the script within the panel.

## Letter and ground

The ordinary [Centennial Script](../../centennial-script-1876/) gives
the common pen strokes. The decorated sorts have their own details,
including the cross strokes of H, the lower loop of P, the open return
of Q, the rising diagonal of S and the pointed base of U. Follow the
inner letter separately from the outlines of the cartouche. Retain the
ring over B, the deep turn of J and the pointed drops under N and W.

The thin lines are reconstructions. The direction and density of the
hatching follow the better preserved panels. The intervals repeat
evenly across gaps where the paper has faded. Lines stop at the
clearance around the letter and at the outer scrolls. The tiny balls,
curls and counters use the visible endpoints and the matching settings
to resolve breaks. The outside bounds and advance of each letter keep
the alignment of the complete alphabet.

The editable paths in `glyphs/` use font coordinates, positive upwards.
To prepare the master from the root of the repository run
`PYTHONPATH=scripts python collection/centennial-ornamented-capitals-1876/source/prepare.py --output workspace/CentennialOrnamentedCapitals1876-Regular.otf`.

For comparison, `engraving-impressions.json` locates the earlier
photographic outlines. The script `legacy_trace.py` reads those regions
and requires the display tracing tools and Potrace 1.16.
