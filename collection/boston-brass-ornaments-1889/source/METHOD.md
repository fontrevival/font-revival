# Historical source and tracing

The Boston Type Foundry's 1889 printing material price list shows rolls of
brass rule, cast decorative dashes, centered braces and formed oval and circular
rules. The retained archive leaf images show the distinct catalogue faces and
historic body dimensions. Printed pages, PDF positions and archive leaves are
cited separately.

The crop settings preserve native boxes and paper correction. Selected dashes
are aligned by a rigid rotation fitted to ink on both of their straight arms.
Stock-rule runs use the observed horizontal baseline and a measured segment of
repeat. They preserve each strip's vertical printing face. The crop boundary
defines its ends and does not establish a separately cast terminal or a
seamless tiling interval. Circle styles were isolated in wide annular bands
through blank paper between the successive cast rules. The printed lettering is
page context. The masks preserve each contour, including its native ink variation.

Prepared greyscale crops are the direct inputs to the shared tracing tool.
Thresholds were reviewed against each source. Uniform scaling fits the complete
design to the em while preserving proportions. The CFF master is canonical.
Run `python source/reproduce_crops.py` from the family directory to compare
every prepared crop with the corresponding native leaf and stored settings.

The inventory records matches in construction, related impressions awaiting
stronger evidence and directly revived artwork. A construction link preserves
the historic source form, size and role and makes no claim that the same matrix
printed both showings.

The straight profiles on pp. 51–52 preserve the ordered widths and count
of distinct rails. Their ends mark the central native inspection strip.
The labor-saving corners on p. 50 retain the witness's actual turn,
rail positions and handedness. The other lengths and weights remain
in the inventory with their corresponding scalable constructions.

## Straightening the dashes on page 55

Work from each prepared crop before thresholding. Sum its ink
vertically. Take the widths of the straight rules from the two
ends and measure the peaks above them at the diamond or bead
centres. Fit the repeated details at the average distance on
each side of the centre. Use the original placement for each
complete rule. The small ends of the arrows and some changes
between pointed and rounded tips are approximate.

The Chicago guide on page 482 separates several details which
run into the line in the Boston printing. Compare the round
centre in Chicago Nos. 6 and 9 with Job No. 63 and the inward
points in No. 38 with Job No. 54. The three beads of No. 47 sit
between relatively short shoulders. The similar beads on No. 57
have longer surrounding darts. Keep the distinction in the two
Boston forms.

The wave between the plain arms of Brass No. 6 shows seventeen
crests and sixteen intervening troughs. Follow that count with
a common amplitude and taper the entry and exit into the arms.

The measurements in brass-dashes.json refer to the prepared
crops for Boston and to full page coordinates for Chicago. The
drawing origin is at the midpoint of each rule. Round the placed coordinates to whole font units so that the long,
thin rules keep a common weight across formats. The final paths
in glyphs/ retain the original advances.

## Comparing the straight and patterned rules

Read the runs in the prepared Boston crops on pages 51 and 52.
Use the average height and interval of the straight strokes.
In No. B688 keep the partial diagonal hatching at both ends.
In No. B689 keep the last narrow upright bar. The Chicago
series from Nos. 346 to 362 clarifies which white spaces
separate the strokes.

For the waves, fit the upper and lower rows independently.
Measure the distance between consecutive crests before
matching the phase. In No. 313 both rows run in the same
direction, with a small difference in pitch. No. 330 shows
flattened stretches between the shoulders. No. 331 has softer
turns. Measure the rows of each face separately.

In No. 305 the flat parts of the wave are much lighter than
the slopes and almost disappear near the ends. The centre of
the strip retains thin connections on both edges. Compare
the runs in MacKellar, Smiths & Jordan No. 476 and Marder,
Luse & Co. No. 370. The Boston run records the same construction
at its own pitch.

The segments in stock-measures.json give vertical intervals in
the prepared crops. The fitted values are pitch, height of the
axis from the top of the interval, amplitude, phase in pixels
and slope. Only the wave rows use the sinusoidal fits. Small
fluctuations along straight lines record surface variations.
Read the hatches and blocks by their edges and intervals. The
final paths in glyphs/ retain the original spacing and use
coordinates rounded to whole units.
