# Boston Ornaments 1889

Original JP2 leaves from the 1889 Boston specimen are retained unchanged. Acquisition URLs, archive members and hashes are in reference/acquisition.json. The requested Boston survey is tracked centrally in ../../boston-cuts-1889/source/inventory.json.

Individual word ornaments and border components are isolated from catalogue numbers, prices and sample text. Repeated compositions demonstrate the same parts and are retained on full source pages. Native crop coordinates, explicit erase rectangles and all preparation settings are in tracing.json. PUA assignments are stable within this font family; icon IDs are globally unique.

Potrace 1.16 fits cubic curves after optional local paper correction: a 25-pixel maximum filter and radius-4 Gaussian estimate paper illumination; each native gray value is divided by that estimate. This does not add strokes or close gaps. Three thresholds make nested masks; exact PathOps differences create disjoint primary, secondary and tertiary regions. Opacities are 1, 0.55 and 0.25. These tones are modern interpretations of the scanned impressions.

Uniform scaling retains source aspect ratios, fits the longest ink dimension within 1800 units of the 2048-unit em, and centres short ornaments vertically. Sidebearings are 64 units. Paper and neighbouring labels are removed only with recorded crop boundaries or explicit rectangles. No pictorial content is invented. Normal builds use the committed CFF TTX master and do not need Potrace or the network.

Prepare with scripts/trace_specimen.py boston-ornaments-1889 --jobs 4 --cache workspace/boston-expansion/trace-cache, then import and build through scripts/fontrevival.py.

The 715 exports cover printed pp. 258–270. Complete frames and separable printing components retain their distinct uses. Connected repeats that cannot be isolated without slicing artwork are recorded in inventory.json and preserved in the complete frame. Recorded threshold overrides preserve thin K-series curls, fine corner lines and engraved counters. The repeated publisher emblem is exported once from p. 258.

## Border boundary review

`border-cleanup.json` records native source crops and measured cleanup regions.
They remove neighbouring-cut fragments or isolated paper flecks after the existing
alignment transform, without changing the normalisation or advance. This revision
removes only complete disconnected contours from the right edge of Corner 119; the corner itself is unchanged. Historical worn impressions
and shared joins are retained. `specimens/border-review.pdf` records before/after
proofs. Layout recipes in `site/icon-layout.json` distinguish printing components
from complete frames and strips.

Native group context distinguishes the fine-and-heavy bracket pairs in Word
Ornaments Nos. 10 and 11 from ordinary parallel hairlines. Each pair remains one
complete historical specimen. Combination Ornament L2 and Santa Claus border
component 2 each contain three strokes, with a heavier middle stroke. Combination
Ornaments K2 and K3 retain their left- and right-curled ball terminals. These
six descriptions and their subject tags follow the observed shapes; the IDs,
character assignments, component grouping, source contours and spacing remain
unchanged. `rule-classification.json` retains the previous descriptions and the
source evidence, with a native-context review PDF.

The four straight strokes in Series E, specimens 1–4 on printed page 260,
carry straight and horizontal subject tags. They have no curled terminals.
`plain-rule-classification.json` retains the former tags and source evidence;
artwork, character assignments, names and spacing remain unchanged.

## OpenType drawing-program limits

The downloadable OTF divides drawing programs longer than 60,000 bytes into
shallow CFF subroutines using the shared builder. Drawing instructions and their
operands remain exact; no contour is simplified. The editable master, SVGs,
TrueType and webfont outlines, spacing, and character assignments are unchanged.
This prevents strict font sanitizers from rejecting a drawing program exceeding
the CFF length limit.

The two recurved Santa Claus corners use the detached source impressions on
printed p. 205. Their longest pointed loops are fully visible beside the rest
of the numbered border stock. The distinct p. 268 impressions remain in the
inventory. Three source-derived threshold bands retain the lighter ink at the
edge of each corner. The CFF glyphs keep their established codepoints and
advance widths.

Thirteen existing corners also appear in the Lindsay Type Foundry specimen
of 1890. Its clearer native examples restore engraved hairlines, shaded
leaf details, ring openings and rounded terminal loops. Each recipe records
the exact crop and quarter turn. The Boston source settings remain in the
inventory. All glyph names, codepoints and advances are preserved.

The 1892 Central and Boston specimen provides the preferred detached impressions
for six Series K Combination Ornaments. Rotation preserves the existing
orientation. The original Boston witness and native 1892 crop both remain
documented. Direct readings of the Boston labels also correct nine stock
numbers while preserving established IDs, codepoints and advances.

The Ryan revisions preserve encoded IDs and advance widths. Exact original scan rectangles and native ink band thresholds are recorded in ryan-1894-revisions.json.

Four Boston ornamental dashes recur under different numbers in three MacKellar editions. The 1892 plate supplies the finished ink contours. The registration file keeps all three crop rectangles and the original Boston citation for each design. The preparation script rotates and levels each photographed impression, normalizes the paper around its ink, and removes one isolated paper speck outside the tips of No. 12. The advance widths and assigned characters follow the Boston family.

The 1878 and 1885 MacKellar p. 593 Corner plates corroborate the same stock. The selected 1885 impressions preserve the open hairlines, counters, engraved leaf strokes, and the complete starting curl where they are stronger. Each replacement remains within the original approved Boston frame and uses its assigned character and advance.

## Cincinnati comparisons

Restore the continuous curves of both No. 50 corners and the left spiral of No. 28 using sharper Cincinnati impressions. The 1870 HathiTrust PDF on page 195 identifies the same engraved elements. The 1882 catalogue shows them again at printed page 83c, archive leaf n116. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.

## Source details

Combination Ornament L2 is a triple rule. The upper hairline has light ink at column 24 and the lower at columns 22 and 40. Small threshold windows retain the three faint passages. A detached three-pixel fleck above the lower stroke belongs to the paper.

## Palmer & Rey comparisons

Recover the outer folds and shaded returns of the two striped ribbon ends from the numbered Motto row. Recover petal hatching and the two centres of Series D, No. 5 from clearer impressions in Harper. Motto Nos. 1 and 11 on Palmer & Rey PDF page 126 show the lettering-free ribbon ends below BRIGHTEST DECEMBER MORNINGS. Compare both with printed page 145 of the 1887 edition. The first end has a continuous fine arc across each fold. The last has three dark lines on the middle fold and a curled outer point. A local threshold separates the hatch marks on the shaded backs. The bottom rule of the assembled ribbon gives the angle of the page. The Great Primer setting in Palmer & Rey on PDF page 132 shows two prints of the smaller flower. The one before An adjourned retains the pierced centre and the petal marks. Read its last upper hatch at a local threshold to retain the narrow gap to the rim. In the Double Pica setting the cross has rounded arms, each with a short inner stroke. Read the pale lower return against its immediate surroundings. Preserve the three ink densities as separate layers and fit each flower proportionally within the Boston outline.

The comparison inventory in `palmer-rey-1884-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Palmer & Rey comparisons

Restore the fine rings of three fasteners and the continuous edges of two horizontal pins. Compare the screw and nail heads in the Palmer & Rey 1887 price table with those alongside its pointing hands. The first setting separates the rings of the slotted screw. The second shows the plain heads with even spacing between the inner circles. Use the numbered shafts for the long point and the straight short shaft, checking both against other impressions. Turn No. 17 through a half circle to keep the shadow along the upper edge. Measure the slope of each shaft. Keep the three ink densities separate and retain each Boston advance.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Pins, nails and screws

On Boston page 270, the screw between Nos. 6 and 20 is No. 2. The
historical number 9 belongs to the straight shaft in the next row. The
identifier for the first row retains its original spelling. Read the pin
pieces as a head, shaft and point. The diagonals are intentional. Nos.
20 to 22 descend to the right and Nos. 23 to 25 descend to the left.
The Chicago setting on printed page 411 shows the same construction.
There the pieces are grouped under Nos. 11 and 12. The slots and the
shadows in the Chicago setting are useful checks on orientation. The
Boston impressions show the individual rings more clearly.

The measurements in `fasteners.json` refer to the Boston crops. Fit
a straight line to the long axis of each pin. Follow the two outer edges
as far as the point or end face and take out the narrow highlight. The
heads have oval openings. For the screws, space the circles from the
separate dark peaks on the light side. Displace the openings opposite
the recorded phase to broaden the shadows. Join the two sets of arcs
with the dark bar and cut a notch at each end. Keep the plain nail
head round. Some small gaps run together in the lower half. Their
widths follow the spacing of the clearer lines above. The editable
monochrome paths are in `source/glyphs`. The three tone layers
preserve the original scan densities.

## Dotted lace leaf, right corner

The two impressions of No. 78 on Boston page 269 show opposite hands.
The heavy rule, three small diamonds and thin outer curve meet at the
same points as on MacKellar page 593, No. 202. The Chicago specimen of
1890, printed page 452, shows the corner loose as character 5 of
Combination Border No. 9. The upper right of its frame confirms where
the second rule meets the curl. The lighter MacKellar print preserves
the tiny white lines in both leaves.

Reflect the MacKellar impression about the vertical axis and fit it
to the width of the Boston right corner. Keep the original advance,
centre line and sidebearings. Apply the same transform to all three
ink densities. The original Boston crop and the two Chicago positions
are recorded in `lace-corner.json`.

## Paired corners on pages 269 and 270

On page 269 the fine lines of five small pairs are far lighter than
the black terminals beside them. The first single-ink reading showed
only pieces of each design. Read the circles, flared tips and pierced
leaves from both impressions. The small square ornaments are related.
One has solid black leaves, another has open leaves and a third has
short lines of shading. On page 270 follow each striped leaf around
its bend. The shading differs between the two impressions. The width
and spacing of the finest lines are approximate.

The Chicago specimen of 1890 shows the full path through the two
interlocking loops of Boston No. 45 on printed page 461, No. 281.
Its metal corners on pages 460 and 461 also show how the ruled bands
pass above and below one another. Measure the bands in the Boston
impressions. Intersect each group of parallel lines with the square
of the sort. The sequence of crossings reverses at the other hand.
The diagonal in the left print passes over the horizontal stroke.
In the right print the horizontal stroke passes over the diagonal.
The two heavier single rules on page 269 show a slight trace of a
neighbouring cut at the edge of the crop. Exclude the stray ink.

The entries in `corner-pairs.json` identify both pieces, the comparisons
and the fitted dimensions. Each pair retains the individual character
advances. The three tone layers still follow the photographic
impressions. The revised single-ink drawings are in `source/glyphs`.

## Curled and fretted corners on pages 269 and 270

The Chicago metal and electrotyped corners show these patterns in
different sizes. The clearest open details are in four electrotypes
on printed page 464 of the Chicago specimen of 1890.

- No. 209 gives the three lobes in the middle of Boston No. 106.
  Preserve the square meeting of the two little stems on the Boston
  pair. The three surrounding dots form a triangle in Chicago.
- No. 224 shows the return of the fine lines round the small squares
  in the fret of Boston No. 108.
- No. 227 distinguishes the rings at the ends of the pointed arms
  and the tiny openings in the side leaves of Boston No. 109.
- No. 226 has a sharp impression of the two curls, small hooks
  and split stems of Boston No. 103.

Measure long straight edges on the Chicago prints, align the arms
and reflect the drawing for the opposite hand. The finest tips and
the diameters of the rings are approximate. Fit each single-ink
drawing to its earlier frame. The comparisons and measurements are
in `electrotyped-corners.json`. The three tonal drawings follow the
original prints.

## Rule ends and the fine wave border

Compare the thin rules with both ends of the heavy stroke. The
fine lines in the triple rule on page 262 are weak in several
places. The column and heading widths in Marder, Luse & Co.
confirm the construction with square ends. Check all four
strokes on the longer dotted rule. Between the two heavier
strokes ten faint dots have individual positions. In the two
Grimaldi strips the spots meet a separate fine rule. Keep the
unequal intervals between them.

On page 268 the four fine border pieces under the setting show
the short turn and three lengths of the same small wave. Count
one, two and four open waves respectively and fit their crests
at the common pitch of 29.12 pixels. Compare the continuous edge
of Chicago Nos. 364 and 365. The widths and the contact of the
small dots with the rule are estimates from the Boston sheet.

The observations in rule-measures.json identify the boxes,
comparisons and placement of each path. The outlines in glyphs/
are rounded to whole font units for the single ink impression.
The density layers keep the original surface of the print.

## MacKellar impressions of 1892

Restore the shaded bead of No. 72 and complete the two arms of No. 58 on Boston page 270. Compare MacKellar ornamental dashes Nos. 13 and 17 on page 21. These are larger impressions of the Boston designs.

The comparison inventory in `mackellar-1892-comparisons.json` pairs the original citation and tracing settings with the selected Philadelphia impression. Native coordinates start at the upper left of each reference image. Fit each drawing proportionally within its previous frame and keep its advance.

### Beads and diamonds

Read the 1892 dashes on page 21 after a clockwise quarter turn.
The comparison gives the original locator, the left and right shifts
in reading order and a crop with six pixels of extra margin on both
ends. At each sampled column take the ninetieth percentile along the
column as paper, smooth those paper values horizontally with a Gaussian
of radius 12 pixels, then mark ink at least 60 grey levels darker.
The upper endpoint of a recorded interval is exclusive.

Place the origin at the measured centre of each dash. The two pairs
of rings in No. 13 have unequal weights, with their heavier sides
toward the centre. The four curved stems end separately above and
below the crescent. Check the open space between the crescent and
the outer rim against the smaller Boston printing. In No. 17 take
the centres of the two rings for the axis. Use the complete right
terminal beyond the earlier registration and keep the lower edges
of the diamonds lighter than their upper sides.

The measured contours in glyphs/ supersede both threshold studies
and the earlier crop of No. 17 in mackellar-brass-dash-impressions.json.
The three tone bands interpret the ink on the arms, rings and other
details within the same contours. They do not imply multiple inks.

## MacKellar impressions of 1878

Restore the crossed curves and diagonal shading of the paired leaves of Boston corner No. 62. Compare the upper corners of page 78. Each shows the fine diagonal strokes, the small returns at the outline and the open spaces in the middle of the knot.

Both hands share a square grid. The diagonal cuts reverse with the leaves. The monochrome silhouette combines the main strokes, fine curves and hatch lines. The three tones distinguish these elements in that order. Keep five decimal places at the shared edges before CFF conversion. The open areas between the strokes remain transparent.

See `mackellar-1878-comparisons.json` for the earlier impressions
and the transform to font units. Measure native boxes from the upper
left of each leaf. Keep the original specimen numbers, advances
and encoded positions. The fitted paths in `glyphs/` take precedence
over the original threshold studies.

## The broad arrows in Series G

The two sizes on Boston page 259 differ at the ends of the arms.
In 36–1 the horizontal stroke flares abruptly at the outer edge.
In 24–1 the widening is gradual. The larger pair appears again
beside SPURNED on page 379 of the American Type Founders Company
Desk Book of 1898. The smaller pair flanks COMFORTS.

Compare the two hands at each size by turning one across the
vertical axis. Scale the four resulting images to an ink width of
1780 and centre the ink on (964, 900). The central axis follows
the long stroke. Average the silhouettes above and below it.
Use the Boston tips to check the ends of the broad strokes.
The larger later examples show the spaces between the three
dots, the upright and the head of each arrow. The tiny hole in
the left Boston upright is absent in the other three examples.

The outlines in glyphs/ use a separate drawing for each pair.
Keep the original advances of 1928. The fine bands at the edge
model the proportions of dark and light ink in the original
scan. Measure the areas of the earlier three regions and
average the shares across each pair. Inset the outline by
the two distances in series-g.json. The largest inset gives
the dark interior and the smaller inset divides the two
lighter bands. Round the coordinates to 1/64 of a font unit.
The scan and its tracing settings remain available alongside
the fitted curves.
