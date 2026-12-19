# Palmer and Rey Elzevir Italic 1887

The original scan shows three settings on printed page 26. The page heading reads Elzevir. Each body label adds Italic. The phrases *exquisite* and *a jealous fate* in Long Primer supply the x and j. The Pica setting supplies q and u in *vanquish* and a zero with a closed outline. In the English setting the upper right of the zero prints faintly. The other nine figures come from that line. The short 1 and 2 sit beside the descending 3, 4 and 5.

The English capital row sets the scale. About 60 pixels span a 700-unit upright and 40 pixels span the lowercase. The companion bodies share those lines. Use the cap line for the long stems and the lowercase line for the supporting short letters. The tips of J, N, Q and R descend below the line. Derive side bearings from the projection of the ink along the sloping stems. The ten figures share one advance. The tall loops of 6 and 8 reach the capital line. The extended tails of R, Q and z need room beside descenders. Keep the full spacing in the advances and bring following letters closer with pair adjustments where their strokes clear the tails.

In inventory.json each rectangle refers to the original scan. Rotate the crop through 90 degrees counterclockwise. The 0.24 degree correction in tracing.json follows the slope of the page. Apply it to the outline before scaling, keeping the original slant. Component counts separate the ink from adjoining letters and retain detached dots. Use the higher thresholds for the thin foot of L and the start of the long s paired with i.

## Other forms

Use ss01 to see the plainer A, M, P and V of Long Primer and D, J, N and T from Pica. The Pica D and T have curled entries. The J omits the crossbar. The N ends at the baseline.

The dlig feature follows the final English line. It selects QU, Qu, as, ct, es, is, sp, us, ll, ſi, ſl, ſſ and ſt. The separate long s has its own encoding, U+017F. Some of the pairs print as two distinct outlines. The combination preserves the placement in the specimen.

## Source preparation

Run the following from the repository root with the production dependencies available.

    PYTHONPATH=scripts python collection/palmer-rey-elzevir-italic-1887/source/prepare.py --output /tmp/elzevir-italic.otf --potrace potrace

The script reads the original page and the tracing measurements. It assembles the substitutions from features.fea. The editable master is source/font.ttx.
