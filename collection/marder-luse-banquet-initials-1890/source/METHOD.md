# Banquet initials

The 1890 Chicago guide lists ornamental caps alongside the plain Banquet
type. Printing Types on the second title shows a P and a T. The display on
page 348 shows P, S, M and W. John Ryan’s page 90 supplies D, E and Q
alongside another P. The American Type Founders Company credits the design
to Marder, Luse & Co. on page 328. That page shows two different settings
of A and supplies B, L, M, O, P and S. The A at the left edge of the Chicago
greeting is clipped and was excluded from the twenty-five complete impressions.
The Pacific Coast Blue Book shows M and W in *Modern Women*. Its line
*Elegant Receipt Printer* supplies R alongside further examples of E and P.
The underside of R has a hanging leaf with fine vertical strokes. Compare
the long side curls and the open gap between the left curl and the stem.

## Drawing

The inventory gives the page, word and crop for each impression. The
selected image is marked `primary`. In the drawing study the top of the
ink sits at y = 10, the bottom at y = 290. The width follows the proportions
of the original. Compare the small internal leaves of P with the lighter
Ryan impression to distinguish the fine engraved strokes from solid ink.

The outlines in `banquet_initials.py` follow those studies. The repeated
sides of M and W share reflected curves, with different outer flourishes.
The darkest parts of the leaves are solid. Short tapered strokes restore
the shading where it breaks into flecks. The number and length of those
strokes are approximate. Small irregularities between impressions are
resolved in favour of continuous curves and clear openings.

With `requirements-tracing.txt` installed, `drawing(letter)` in that file
returns the path and advance in font units. The drawings stored in
`companions.json` are keyed by private-use characters. Normal builds
read the imported `font.ttx` master.
