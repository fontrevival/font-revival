# Boston Cuts 1889

## Expansion from the approved pilot (1.003)

This family contains 478 individually catalogued impressions from printed
pp. 271–276: holiday cuts, animals, emblems, transport, objects, signal flags,
game pieces, pointing hands, moons, medical marks and illustrated billheads.
The wider available Boston range contributes 715 ornaments, 312 initials and
letter parts, and 460 symbols in separate families. The central `inventory.json`
records all 62 surveyed leaves, counts, exclusions and the missing pp. 217–218.
Ordinary text and numerals are excluded. Repeated examples and unobserved pieces
are recorded; absent historical artwork is never invented.

The additional source pages are unchanged Internet Archive JP2 leaves.
`reference/expansion-acquisition.json` records archive members, URLs and hashes.
Small printed labels and illustrations were inspected at native resolution.
Final crops and explicit erasures are authoritative in `tracing.json`, in native
image pixels. Full pages retain context beyond every extracted motif.

Thresholds are selected per impression. The darker paper on pp. 274–276 generally
uses three levels 130/165/185; the holiday plate uses 130/185/210. Pale chess
pieces, hands, script hairlines and p. 271–272 cuts use documented local paper
correction and adjusted levels. Local correction divides gray values by a
maximum-filter/Gaussian estimate of the paper; it adds no drawing or closed gaps.
Reviewed monochrome thresholds retain faint hairlines or open engraved counters
as appropriate. Every final value, blur and erasure is stored in the recipe.

The lightest trace defines a common frame for monochrome and three-tone versions.
The longest dimension fits 1800 units, with uniform scaling and vertical centring
inside the 2048-unit em. Wide cuts keep their proportions. No. 4202 retains its
original contours, coordinate frame, spacing and stable U+E000 assignment.

Some dense outlines expose numerical degeneracies in the PathOps sweep. Failed
operations are retried after exact quarter turns or reflections, then transformed
back. No points are perturbed, engraving simplified or replacement imagery drawn.
Each operation is checked against its operands on a deterministic point grid to
reject silent malformed fills. Difficult curves are subdivided into exact halves
or quarters before retrying, preserving their geometry without flattening. If
every equivalent sweep fails, separation uses
the original fitted curves before integer rounding; only the completed regions
are rounded. This avoids artificial tangencies introduced by premature rounding.
The source masks and monochrome drawings remain unchanged. See the boundary
tolerances and review limits in [TRACING.md](../../../docs/TRACING.md).
The final fallback for unstable cubic intersections uses quadratic curves within
0.05 font units of the fitted contours, ten times finer than release TTF conversion.
It uses the same fill checks and never substitutes a bitmap for the engraving.
Closed quadratic contours with implied on-curve points are preserved when the
boolean result is converted to SVG commands and CFF. Preparation may run with
`--jobs 4 --cache workspace/boston-expansion/trace-cache`; cache keys include the
reference bytes, recipe, layer metadata and preparation code, and output ordering
is deterministic. Neither cache nor Potrace is needed for normal release builds.

## Father Christmas, No. 4202: original pilot measurements

The first pilot follows printed p. 273 (PDF page 281, one-based; Internet Archive leaf
281). The section heading credits the cuts to Central Type Foundry. The title
page establishes Boston, 1889; an individual engraver is not identified.

The supplied PDF was copied from Downloads to `workspace/icon-pilot/`. Its
segmented image layers discard tonal detail, so the corresponding original
Internet Archive JP2 page was obtained and converted losslessly to PNG with
Pillow 12.3.0. The page is 2827 × 3969 native pixels. `reference/acquisition.json`
records the exact URLs, hashes, conversion and PDF identity. The full page and
title image, archive metadata and page map are retained. This is the same
historical impression, not a modern reproduction or digital redrawing.

## Measured preparation

`tracing.json` records the crop `[682, 785, 943, 1034]`, using native image pixels
with y down and exclusive right/bottom edges. It excludes the catalogue number
and neighbouring cuts. The 261 × 249 crop has no added pictorial elements.

Inspect the historical page before changing this recipe. We compared thresholds
135, 150, 165, 175, 180, 185 and 190. Lower values discard the pale swept-hat
strokes and face details; 190 begins closing fine white spaces. The selected
185 threshold, 0.3-pixel blur, two-pixel minimum ink component and no hole filling
preserve detached marks and the tiny open areas. One isolated background speck
at crop pixels x=19–20, y=165 is erased by the documented `[18,164,21,167]`
rectangle. It is detached from the engraving. Other surviving details are kept.

Potrace 1.16 uses turdsize 0, alphamax 1, opttolerance 0.15 and unit 10. Cubic
outlines are uniformly scaled to 1800 units high and rounded to integer units.
The em is 2048 units, the ascent/descent 1900/−148, and the sidebearings 64 units.
There is no horizontal stretching, added engraving, kerning, hinting or simplified
small-size variant. Font-unit rounding explains sub-unit differences in extrema.

The curve fitting and threshold choice are interpretations of the impression;
the SVG cannot recover detail absent from the scan. Paper, background specks,
catalogue number and price are not part of the icon. Labels, tags, spacing and
the Private Use codepoint U+E000 are new project work.

## Limited multi-tone edition (1.002)

The multi-tone companion has exactly three disjoint vector regions, following
observed strengths of ink in the scan. The primary region keeps the darkest hat,
eye, pipe and lower beard marks at full opacity. The secondary region carries
medium engraving and face/beard strokes at 55%. The tertiary region keeps pale
hat and facial strokes at 25%. These assignments are a new interpretation of
the impression, not a claim that the printer used three separate inks.

The recipe traces thresholds 130, 185 and 210, with the same crop, blur, cleanup
and transform as the solid icon. The 130 trace defines primary ink. The primary
region is subtracted from the 185 trace to produce the secondary region; their
union is subtracted from the 210 trace to produce the tertiary region. Boolean
operations use the already pinned skia-pathops 0.9.0. This yields three separate
regions rather than a stack of semi-transparent contours that accumulates shades.
The regions may be coloured independently through the SVG's primary, secondary
and tertiary CSS custom properties. Giving the lighter two regions the same
colour and opacity produces a two-tone appearance.

The monochrome transform is reused for all regions, keeping the portrait aligned
across formats. The CFF master contains unencoded `uniE000.primary`,
`uniE000.secondary` and `uniE000.tertiary` glyphs. Their roles and default opacities
live in `font.json`. They can be exported and revised through the usual `glyph`
command and `source/glyphs/` overrides. They add no user-facing codepoints;
standard icon fonts still show the unchanged solid form at U+E000.

In addition to the shared one-speck erasure, the multi-tone recipe removes an
isolated background smudge to the right of the face with crop rectangle
`[236,114,258,131]`. It does not intersect the portrait or pipe. No engraving is
invented. Threshold choice and curve fitting interpret the scan's limited detail.
The superseded 13-layer grayscale assets are removed from this release.

The build derives a multi-tone SVG, sprite and transparent 1024-pixel-high PNG
from the committed regions. The PNG renderer temporarily maps the unencoded
layers to supplementary Private Use characters in memory for Pillow; these
mappings are never saved in released fonts. PNG pixels use black plus alpha so
the default three ink strengths work against any background. Intermediate edge
pixels are antialiasing, not additional designed tones. Normal builds use only
`requirements.txt`; preparing regions additionally uses `requirements-tracing.txt`.

The gallery places actual SVG paths inline. No external sprite reference or
network request is needed for the previews, so `icons.html` also works when
opened directly as a file. The downloadable sprite remains available for HTTP(S)
use. Individual SVG files can be opened directly or embedded with `<img>`.

## Reproduce the master

Use Python 3.12, `requirements-tracing.txt`, and the documented Potrace 1.16
source-preparation dependency in [TRACING.md](../../../docs/TRACING.md).
The pinned skia-pathops 0.9.0 is used only during multi-tone source preparation.

```sh
python scripts/trace_specimen.py boston-cuts-1889 \
  --output workspace/icon-pilot/BostonCuts1889-Regular.otf
python scripts/fontrevival.py import boston-cuts-1889 \
  workspace/icon-pilot/BostonCuts1889-Regular.otf
python scripts/fontrevival.py build boston-cuts-1889
```

The import intentionally refuses to overwrite an existing master. To repeat the
preparation for an audit, use a different workspace output and compare it with
the existing OTF; do not replace the canonical master automatically. A deliberate
replacement uses `import --replace` after reviewing edits in `source/glyphs/`.

Normal offline builds use `source/font.ttx`, applying any individual glyph JSON
edits before deriving all font and SVG outputs. `companions.json` adds only a
blank space glyph; no companion illustration was drawn. The original pilot has `.notdef`,
space, one encoded icon and three unencoded tone regions; subsequent entries add
their own encoded icon and unencoded regions in the same master. All illustrated
coverage and the multi-tone compositor are declared in `font.json`.

## Review

`specimens/specimen.pdf` and `source-review.pdf` compare the source, multi-tone and
monochrome versions, and show 16, 24, 32, 48, 64, 96 and 192 pt sizes plus an inline
text example. Multi-tone and font size proofs both use the em frame, so wide ornaments
remain on the page. The PNG proof also compares all three. Inspect the multi-tone SVG, solid SVG
sprite and WOFF2 side by side in `icons.html`, including at 64 px and on
mobile. The glyph is detailed display artwork; 64 px is a reviewed recommendation,
not a restriction. Smaller representations are provided in the proof so users
can judge their intended output.

`sizing.json` protects the reviewed source proportions, baseline, height and
advance through CFF-to-quadratic conversion. These are icon-specific bounds;
alphabetic proportion heuristics are not applicable to Private Use characters.

## Rights and credits

The 1889 US publication is public domain under the maximum 95-year term; see the
source record and the U.S. Copyright Office's Circular 15A. The retained archive
metadata credits the Library of Congress and records that it is unaware of
copyright restrictions. The original engraving remains public-domain material.
Original digital project work is Copyright (c) 2026 Harold Lehmann, MIT licensed.

## Font conversion and proof scale

CFF and TrueType retain the same actual outline positions and advances. TrueType
left bearings follow its control-point bounding box, which can differ from a CFF
curve extremum. Recording that bearing prevents FreeType from shifting each tone
independently. Validation compares the actual ink bounds of every layer across
OTF, TTF, WOFF and WOFF2 within two font units. Typeface conversion is unchanged.

Source-comparison PDFs use 800-pixel source crops and 448-pixel three-tone renders;
individual SVGs and the CFF master retain all traced contours. Download PNGs stay
1024 pixels high and use a lossless alpha palette. These settings keep detailed
proofs and web downloads practical without changing delivered vector detail.

## Preferred GPO hand impressions

Boston Nos.2519,2520,4005,4006,4013 and4014 also appear as GPO1904 Index Cuts17,18,34,33,45 and28 respectively. Matching contours, finger positions and cuff construction identify the same designs. The selected GPO impressions restore continuous finger outlines and clearer cuff patterns. The descriptions distinguish folded cuffs from crosshatched cuffs; ink strength alone does not define another design.

The GPO sources are printed pages160–161, PDF pages176–177 and archive leaves176–177. Original native JPEG2000 files and lossless grayscale conversions are retained. Three disjoint native-mask bands use thresholds110/155/210; monochrome uses155 for the engraved hands and195 for the solid hands so that their cuffs remain visible. A measured blank-paper mask removes the top of the No.28 caption without touching the hand. Uniform scaling and the original advances retain the established layout.

`gpo-witness-review.json` preserves the previous metadata and recipe, acquisition hashes, selected source and current recipe. The [comparison proof](../specimens/gpo-witness-review.pdf) shows both historical crops and both vector interpretations. These revisions use the existing glyph-edit mechanism over the unchanged canonical baseline.

Selected matching Bruce1828 impressions improve engraving detail. The exact native crop rectangles, previous and selected witnesses, thresholds and reasons are retained in bruce1828-quality-revisions.json. The glyph overrides preserve each stable ID, codepoint and advance, including all tone regions where applicable. Previous sources remain in reference/. No absent content is reconstructed.

## OpenType drawing-program limits

The downloadable OTF divides drawing programs longer than 60,000 bytes into
shallow CFF subroutines using the shared builder. Drawing instructions and their
operands remain exact; no contour is simplified. The editable master, SVGs,
TrueType and webfont outlines, spacing, and character assignments are unchanged.
This prevents strict font sanitizers from rejecting a drawing program exceeding
the CFF length limit.

The clearer Lindsay impressions come from the 1890 newspaper cuts plate.
They preserve the established codepoints and advances. The inventory records
each earlier Boston impression and describes its sharper Lindsay witness.

The separate 1892 plate preserves the round head and its short, straight-sided stem. The 1889 mark is smaller and its stem blends into the edge of the round head. The earlier advance and vertical placement are kept.

The American Type Founders Company impressions retain the earlier cast proportions and advance widths. The revision record preserves both native sources, traced frame measurements and the replaced recipes.

Nine lunar faces and profiles use MacKellar’s 1892 native plate, which retains inner crescent contours, forehead lines, iris detail and cheek hatching absent in several later printings. The complete 1896 lunar series and the numbers and recipes previously credited to Boston are registered in mackellar-lunar-witnesses.json. Original Boston IDs and advances remain in use.

The matched original impressions preserve the cast proportions and advance widths. The revision record identifies the 1878 or 1896 printing used for each trace, the later catalogue witnesses, traced frame measurements and the replaced recipes.

Numbered original impressions are registered alongside the 1896 catalogue witnesses and the previous trace recipes.

The newspaper-impressions register records paired Philadelphia impressions, native rectangles and registration matrices. The two photographed leaves preserve different densities of ink. Each source crop keeps the separate engraved strokes within the existing advance.

## Cincinnati comparisons

Refine 35 engravings using clearer Cincinnati impressions from 1882. The 1870 catalogue identifies Nos. 4001, 4031, 4033, 4035, 4043, 4046, 4094, 4096, 4102, 4104, 4123, 4130, 4138, 4145, 4154, 4163, 4172, 4174, 4184, 4185, 4191, 4017, 4212, 4214, 4225, 4231, 4296, 4368, 4369, 4378, 4399, 4407, 4615, 4617, 4618. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.

## Source details

No. 2528 shows one high boot and two smaller pieces. Only the centre has a complete shaft, foot, heel and projecting toe. Compare No. 4221 on Cincinnati 1870 PDF page 221 and Cincinnati 1888 No. 221.

## Cincinnati impressions of 1882

Recover the lettering and fine engraved lines of eight commercial headings and twenty-one pictorial cuts. Identify the square piano, cupola, tools and figures. The Cincinnati Type Foundry shows the four Bought of headings on page 106 of the 1882 book and the Office of and Received headings on page 107. The small spaces inside the capitals and the fine strokes around the scroll ends are visible in these settings. The later pages supply clearer portraits, trade scenes and ornaments. No. 1278 on page 128 is a square piano. The long straight case, lid and pedal support distinguish its shape. On page 148 a flag rises above the domed cupola of No. 1322. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.

## Source details

No. 2528 shows one high boot and two smaller pieces. Only the centre has a complete shaft, foot, heel and projecting toe. Compare No. 4221 on Cincinnati 1870 PDF page 221 and Cincinnati 1888 No. 221.

## Palmer & Rey comparisons

Restore fine hatching and open detail in the railway cuts, wheeled vehicles, buildings and other Boston newspaper illustrations. Compare the outlines and interior strokes in the Cast News Cuts on printed pages 175 and 176 of Palmer & Rey’s 1887 specimen. Read faint lines against the local paper and use separate levels for dark and pale ink. Use the long straight edges where present to correct tilt. Fit each drawing proportionally inside the established bounds.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Pointing hands

The small pointing hands on page 480 of the Chicago guide show
how the engraved shading runs across the sleeves. Measure the
repeat on each Boston print. Follow both diagonals and leave
the lozenges open. On striped sleeves follow the bow of the
original ribs. Trace the outlines of the hands separately,
keeping the break at each curved finger crease. The fine strokes
at the folds in the two small outline hands are approximate.

## Five-point stars

Match the sizes individually by their stock numbers and relative
widths. Take the upper tip and the two side points as references.
Normalise the ten corners from each impression by width and height.
For each corner use 68 percent of the Boston position and 32 percent
of its Chicago counterpart. Average the right and left sides and
level the arms. Round each tip on the scale of that print.
The larger Boston stars already have good edges.

## Script initials

The flowing Ms include pale returns lost at the threshold of the
original trace. Follow the grey line at the entrance, the bottom
of the swash and the turns at the top of the stem. In two examples
the thinnest parts are estimated between adjacent fragments.
Chicago No. 114 shows the return in Boston No. 4091 joining the
lower loop. Continue it across the short gap. Remove isolated
spots and fill small pinholes in the heavier strokes.

In hands-and-signs.json each entry gives the Boston crop, the
comparison where applicable, and the transformation or local
adjustments. Geometric and pen drawings in glyphs/ apply to the
single ink. The ink-density layers retain the printed texture.

## Society emblems in the Chicago guide

Compare No. 1231 on printed page 521 with the primary source.
Recover the hatching around the helmet and the lower return of the belt beneath the shield. The tail of the plume stops just short of the inner oval.

See `society-comparisons.json` for the native measurements and
the projection into the earlier frame. Keep the weight of the fine
lines at the ends of each interruption. The corrections are in the
monochrome outline under `glyphs/`. Retain the separate layers of
the original shaded drawing.
