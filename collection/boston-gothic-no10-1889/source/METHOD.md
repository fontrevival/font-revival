# Boston Gothic No. 10 source method

The principal source is the ornamented upper half of Boston Type Foundry’s 1889
page 162. The foundry offered several metal body sizes and showed how they could
line as capitals and small capitals. American Type Founders’ 1896 Pacific Coast
Blue Book shows the same Gothic No. 10 at page 304. Its curled A, F, G, L, P, and
R recur in Boston, and the later page supplies J, X, and Z. Matching the same
30-point R from both scans gives a normalized width of 679 units and descender
of 265 units at a nominal cap height of 700. The normalized O and stem profile
also agree within the optical differences expected from individual impressions.

The crop recipe uses the upright Boston image and the raw later scan read
counterclockwise by one quarter turn. The recorded source rows contain exact
transcriptions. Sort measurements retain the selected boxes, ink bounds, and
local cap frame. Main and plain alternate forms have individual crop records.
Minor page lean is corrected from the horizontal cap-line measurement. Curled
descenders and outline proportions are retained. V, W and X use straight
centerlines fitted to their original diagonal strokes. Their stroke width
follows the observed 30-point stems at the common scale. The hyphen and period
retain the measured position and squared shape from surviving impressions.
The adjustment file keeps the fitted measurements and resulting paths. Diagonal pairs have editorial
kerning, and sidebearings allow historic overhangs.

The complete A–Z and 0–9 sequence is witnessed source material. The shown
apostrophe, comma, exclamation mark, hyphen and period are encoded. Lowercase
input uses the capital outlines. The ten plain alternates are accessible
through the OpenType stylistic set `ss01`. The Boston page shows ordinary and
curled A, D, and N in one setting, and the ATF page places both G forms in
one word. Other plain forms are independently cropped from those named specimens.

To reproduce the traced OTF from the repository root with Potrace 1.16:

```sh
PYTHONPATH=scripts python collection/boston-gothic-no10-1889/source/derive.py --output workspace/BostonGothicNo101889-Regular.otf
```

The collection build uses the editable `font.ttx` master for desktop, web and
proof outputs.

The Cincinnati Type Foundry shows the same Gothic No. 10 in 1882. The Great Primer line MODERN DESIGN and Double Small Pica line USEFUL GOTHIC supply plain M, F and H. Native crop recipes preserve those three sorts alongside the existing stylistic set 1 alternates.
