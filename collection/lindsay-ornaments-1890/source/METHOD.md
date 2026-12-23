# Source preparation

The unnumbered Lindsay plates were scanned with one page axis turned. The
recipes record the native crop and quarter turn. The source plate, the printed
type body and the archival leaf are intentionally kept distinct.

The centre of the border plate shows separately printed repeats, corners and
connectors. Their names refer to those independent impressions. Some also
occur in the composed Boston frames indicated in the inventory. The two
Pica No. 4 pieces have different leaf interiors. The reflected Nonpareil
No. 1 and Pica No. 3 examples point to the same outline.

The weather page describes the inked square as a blue flag for rain or snow.
Its solid shape and staff come from the four-line specimen. The recipe
removes the nearby caption and small voids caused by weak ink in the square.
The floral cross has plain lower and right tips and two fleur-de-lis tips.

The ivy corner was blind stamped into the cloth covering the boards. The measured leaf edges, veins and coil paths are in `derive_cloth_corner.py` and the editable outline is in `font.ttx`. The registered overlay uses the lower-right front impression. The rear and other corners confirm repeated die geometry. The photographed light and pebbled cloth serve as evidence of the relief and are outside the drawing.

## Nonpareil Border No. 2

Two loose sorts inside the frame on page 203 establish the ends of the repeat and the orientation of the corner. The Chicago setting on page 49 shows them in reverse order. Boston’s 6-Point Border No. 24 preserves the same design as a composed frame on printed page 266.

The [comparison](../reference/nonpareil-2-comparison.jpg) shows the repeat above the corner. The source columns register the four petals by their ink centres. Each horizontal sample is the median of 64 Lindsay impressions or 74 Boston impressions. Twelve more repeats on each frame run vertically. The corner averages use all four corners reflected to the upper left. Coordinates in `nonpareil-2.json` are pixels from the upper left after the stated page rotation. The native Boston page is in `boston-ornaments-1889/reference/boston-266.jp2`.

The pitch in Lindsay is 29 pixels. The four petal centres fall about seven pixels from the centre. The central dot, shallow outer rails, diagonal sprig and narrow opening at the turn survive in different impressions. The drawing in `nonpareil.py` regularises the petals, light terminals and fine joins where the ink varies. Each piece occupies the same 1,800-unit square. The final column reduces the drawing to the original pitch.

## Long Primer No. 1 and Pica Nos. 1–3

The isolated pieces on page 203 have lighter details than the assembled settings. The straight branch and the joint show the grain on each stick. Each turn of the Pica No. 1 ribbon carries seven tapered bars. The detached corner shows the fine marks around the central ring. On Pica No. 2 the diagonal ties end in open loops. The little teeth in Pica No. 3 follow the lower rim of the arch. The left setting preserves the complete curve.

The [measurement register](border-measurements.json) gives the individual boxes and the centres used to compare both rows of fifteen repeats for each of Pica Nos. 1 and 2. The curves in `pica.py` and `carved.py` use `outline` from `nonpareil.py` as the drawing function. In each module, `drawing(unit, outline, bounds, advance)` takes the unit name and dimensions in the register. Curves, the spacing of the hatching and reflected parts of paired curls are interpretations of the repeated marks. The editable glyph files preserve the established positions and advance widths.
