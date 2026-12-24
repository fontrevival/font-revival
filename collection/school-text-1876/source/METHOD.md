# School Text

Herman Ihlenburg’s drawing for United States Design Patent D8,897,
granted January 11, 1876, supplies the full alphabet. The grant names
MacKellar, Smiths & Jordan as assignees. The same date accompanies the
Two-line Great Primer face. Compare the forked M, the narrow hanging
stroke through the curls of C and T, and the double return on y.

## Reading the impressions

- The 1876 Handy Book gives the heading on page 30 and two lines on
  page 242. The latter show the hyphen of Early-Rising, the bar of R
  and the open interior of C in Commonwealth.
- Page 76 in the 1878 and 1885 books repeats the heading. The larger
  1878 impression shows the terminal of T and the two curves under y.
  The small diamond after Type is especially clear in 1876.
- Page 516a in 1885 shows the sloping left strokes of A, the deep curl
  on G in Guild and a line of ten evenly spaced figures.
- Young Maiden Hopes on page 390 in 1892 shows the two rising strokes
  of Y, the middle of M and the tall stroke of d.
- The 1896 American Type Founders Company specimen, part 21, page 492b,
  shows the short letters of Signatures and the fine strokes of E, D and H.
- The patent supplies B, F, I, J, K, L, N, O, Q, U, V, W, X, Z, j, q,
  x and z. These letters sit close together on the plate. The reference
  windows retain adjoining ink at some edges. Follow the same stems and
  fine lines through the clearer printed examples where the patent is worn.
  The longer 1 and 4 on the plate are available in stylistic set 1.

See `tracing.json` for a primary reference and box for each drawing and
`settings.json` for complete lines. The boxes use pixel coordinates in
the named image with the origin at upper left. The patent plate is the
first image in the grant. The 1892 reading copy is upright.

## Drawing and fitting

In `school_text.py` the nominal top is zero and the baseline is 200.
The short letters begin near 69. Measure the long uprights separately
on each line. The median tilts run from −0.65° to +0.32°. Set the
uprights vertical on the drawing grid, preserving the deliberately
sloping strokes of letters such as A and d. Trace the shaded side as
a second line and keep the space between it and the heavy stroke open.
Shared stems, dots and curved endings supply the detail where the ink
breaks or fills in on the page.

One drawing division gives six font units. Convert to upward coordinates
at the baseline. Fit each pair against the facing outlines, allowing
room for the extended capitals and for the right-hand shading. The
figures share an advance of 888 units in both sets. The space and
kerning values are digital settings.

To make a new CFF master from the drawings, run the drawing script from the
repository root with the project Python environment.

```sh
.venv/bin/python collection/school-text-1876/source/school_text.py --output workspace/school-text-1876.otf
```

The normal collection build uses the imported `font.ttx`. The paths and
advances in `companions.json` refer to the same drawing grid after conversion.
