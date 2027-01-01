# Ornaments and cuts

The icon collection uses the shared family workflow with `kind: "icons"` in
`font.json`. Families live under `collection/<name-year>/`. The Boston 1889 range
is divided into Cuts (478), Ornaments (715), Initials (312) and Symbols (460),
keeping fonts and download packages manageable. The 1,965 icons have global IDs
and family-local codepoints. Source inventories record coverage, duplicates and
the missing printed pages 217–218.

The Baltimore 1832 volume adds Cuts (381), Ornaments (396), Initials (38) and
Symbols (4). Its complete 238-page inventory is retained with Baltimore Cuts.
All 368 catalogue numbers are represented; No. 357 contains 25 separate panels.
The unpaginated leaves use `printed_page: null` and one-based `pdf_page` citations.
Baltimore historical sections use `pdf_pages` selectors; Boston uses
`printed_pages`. Neither field is inferred from the other.

Bruce Cuts 1828 contains 499 distinct pictorial cuts, framed scenes, tools,
animals, seals and pointing hands from PDF pages 237–403. Its source inventory
accounts for 816 printed settings and links repeated designs to their existing
collection IDs. Filled impressions whose identities remain uncertain and two
clipped large engravings remain explicit source gaps. Native page images,
reproducible crops, measured frame corrections and tracing recipes accompany
the artwork. Dense engravings have documented compatible font drawings while
the editable master and SVG preserve full detail.

Bruce Ornaments 1828 contains 198 designs: 45 dashes and masks from unnumbered
PDF pages 169–175 and 153 border repeats, corners and floral motifs from pages
177–235. Its inventories resolve composed settings into source pieces and link
duplicates to existing Baltimore and Boston designs. Original size headings
remain source evidence. Native page images, exact crops and measured
straightening and border rectification records accompany the monochrome artwork.

Baltimore Initials also includes 27 matching period impressions from Boston 1832,
Howe 1830 and Bruce 1828 (21 letters and six punctuation marks), plus the
complete-sheet Oak Leaf R with its leafy descender. Fourteen further Bruce 1828
sorts include lottery figures 3, 4, 5 and comma and the full ornamented
SODA water. setting, for 80 items before the additional Howe and Boston witnesses. The hatched S, a and e are distinct from
the related Baltimore and Boston engravings.
The collection contains 153 items, including 31 further Howe sorts and 42 Boston sorts: decorated capitals, scroll numerals, punctuation and ten white-on-black figures. Both R variants and the entire Boston MINT! GOLD. specimen are retained.
Source indices and page citations identify the supplying book. A standalone
image uses `pdf_page: null`, `printed_page: null` and a nonempty `source_location`
that identifies its position on the sheet; it never borrows a book page number.

Boston Cuts 1832 contains 391 distinct cuts and ornaments from PDF pages 199–391
of *Specimen of printing types from the Boston Type & Stereotype Foundry*.
Its inventory accounts for 757 impressions, with 364 references to existing
collection items and two repeated impressions of new artwork. Main specimen
numbers run through 606; the inventory distinguishes missing printed numbers
from unnumbered impressions and records all separate set members. References
to existing icons preserve their artwork, IDs and codepoints. These Boston
1832 leaves use `printed_page: null` and one-based `pdf_page` citations.

Howe Cuts 1830 contains 187 distinct pictorial and emblematic cuts; Howe
Ornaments 1830 contains 96 dashes, border pieces and decorative motifs. Their
shared inventory accounts for 843 impressions, including references to existing
artwork, repeated settings, composed examples and explicit source-quality gaps.
The book has 298 scan images: 142 historical printed faces and 156 blank or
copy-material images. Better impressions also supply revisions to existing
Baltimore, Boston and Bruce designs without changing their permanent IDs.

Boston Ornaments 1832 contains 52 distinct dashes, check borders, corners and
repeat pieces. Its inventory records the earlier decorative sections, technical
signs, border compositions and repeated designs alongside the existing numbered
cut inventory. The full book has 398 scan images: 194 historical printed faces
and 204 blank or copy-material images. Exact character inventories retain
incomplete typefaces for comparison with other specimens.

Figgins Cuts 1834 contains 143 pictorial cuts, frames, labels and pointing hands;
Figgins Ornaments contains 288 border pieces, rules and decorative components;
Figgins Initials contains 31 standalone decorated letters. The complete source
has 306 scan images: 151 historical printed faces and 155 blank or copy-material
images. The 304-page PDF omits the two outer archive images; source records keep
these locators distinct.

Caslon Cuts 1841 contains 201 pictorial and heraldic cuts, chess pieces and
incidental illustrations; Caslon Ornaments contains 706 border pieces, rules,
floral components and emblems; Caslon Initials contains 88 standalone illustrated
letters. The source has 390 scan images: 292 historical printed faces and 98
blank, show-through or copy-material images. Its unpaginated archive leaves are
zero-based, while PDF citations are one-based. Inventories link repeated settings
to shared components and preserve exact gaps from folded plates, weak impressions
and unlocated catalogue numbers. Decorated initials are image assets; incomplete
ordinary alphabets are recorded as source evidence rather than offered as fonts.

GPO Cuts 1904 contains 597 designs from Government Printing Office specimens
of 1897, 1900 and 1904, including pointing hands, flags, eagle emblems, buildings,
vessels, portraits, seals, borders, technical signs and allegorical cuts. Its source inventory records each reviewed impression,
repeat and match to an existing Boston or Baltimore design. Printed pages,
one-based PDF pages and archive leaves are recorded separately. Full native
scans preserve the evidence for design identity and source-quality decisions.

## Delivery and use

`build` produces individual transparent SVGs, an SVG symbol sprite, OTF and TTF
desktop fonts, WOFF and WOFF2 webfonts, named CSS classes, JSON manifests, PNG/PDF
proofs, a family README, license notices and checksums. The root `icons.html` is a generated,
monochrome font grid with find-by-subject search and foundry, specimen plate,
type and category filters.
Each tile links to `icons/<icon-id>.html`, with three-tone and monochrome previews,
size and colour controls, downloads, HTML examples and source comparison.
The foundry directory links to the consolidated release archives, with numbered
parts for large collections. Unzip all of a foundry's parts into the same folder
to get its delivery plates, each with its own artwork, fonts and license notices.

In the generated `icons.json`, `collections` records foundry groups and their
downloads. `plates` records their member delivery sets. Each item in `icons`
links to its foundry through `collection` and its delivery set through `plate`.
Its codepoint remains local to that plate, and its source citation and artwork
paths identify the original record. `site/icon-foundries.json` maps documented
historical names and joint imprints to their public group IDs.
The font gallery uses `catalog.json` for typeface cards.

Icons with two or three recorded tone regions also produce SVGs in `svg/multitone/`,
a separate `web/icons-multitone.svg` sprite, and transparent 1024-pixel-high PNGs
in `png/multitone/`. Those SVGs contain vector contours with opacity, not embedded
scan bitmaps. The Father Christmas cut has primary, secondary and tertiary regions
at 100%, 55% and 25% opacity. Standard icon fonts remain monochrome. Both versions
keep the same coordinate frame.

Use `fr-icon fr-boston-1889-4202` after including the collection's `web/icons.css`.
Distribute that entire `web/` directory with `LICENSE`, `OFL.txt` and
`FONT-LICENSES.txt`. Artwork and CSS use MIT; fonts and editable font source
data offer the choice `MIT OR OFL-1.1`, with no Reserved Font Names.
`font-size` sets the size; `color` sets the ink colour.
Icon classes use CSS pseudo-elements and the book's
own font. Give decorative spans `aria-hidden="true"`; put an accessible name on
meaningful icons, or label their containing button/link. A Private Use character
is not a semantic label. Desktop applications can insert the manifest's character
after installing the OTF or TTF. Father Christmas uses U+E000 in Boston Cuts 1889.

SVG files and sprite symbols use the same em box and advance as the font, with
positive-up master coordinates flipped for SVG. This preserves aspect ratio and
alignment across formats. Inline SVG and sprites inherit `currentColor`; an SVG
loaded with `<img>` has its own colour context and is black by default. Set a
sprite's width using its manifest `aspect_ratio` and height of one em. Serve sprite
examples over HTTP(S), using paths appropriate to your site. The index loads only
monochrome WOFF2 subsets under `site/icon-fonts/`, with 96 encoded icons per batch.
CSS Unicode ranges load batches as their icons become visible; unencoded tone
layers are excluded. The first 96 results are shown, with a show-more button.
Detail pages embed SVG paths directly, so both pages work when opened from disk.
Keep the generated `icons/` and `site/` assets with the gallery. For local file
pages, use an individual SVG with `<img>` or paste its SVG markup inline;
external `<use>` references can be blocked by browser origin restrictions.

`site/icon-taxonomy.json` records shared subject categories separately from
historical specimen sections. Categories such as ships, horses, borders and maps
span collections; one icon can belong to several categories. Selectors use reviewed
icon IDs, subject tags and historical sections. Conditions within a selector combine
with AND, and alternative selectors combine with OR. Scope tag matches by type
where needed. Use `tags_none` for shared exceptions and `icons_none` for individual
exceptions to one selector. For example, a ram's horn remains searchable as
“horn” without placing the ram among musical instruments. Other selectors can
still match the same design.
The original headings and page references remain searchable source context.
The `section` URL parameter and catalogue field carry category IDs. Choices
within each filter group combine with OR; groups and search combine with AND.
The query string preserves selections, icon size and expanded result count.
Edit layout in `site/icons.template.html` and `site/icon.template.html`, behaviour
in `site/icons.js` and `site/icon-detail.js`, and common styling in `site/icons.css`.
`build` regenerates all pages and subsets and removes obsolete generated page,
font-batch and former artwork-chunk files from their dedicated directories.

Every family README contains complete examples. Original proportions are
retained: wide ornaments
must not be squeezed into square cells.

### Put a three-tone icon in HTML

Download the [web bundle ZIP](../collection/boston-cuts-1889/downloads/boston-cuts-1889-web.zip)
and unzip it. Place the extracted `collection` folder beside your HTML file,
keeping its subfolders together. The examples below then work as written; adjust
the paths if you put the folder elsewhere. The ZIP includes SVGs, PNGs, fonts,
CSS, instructions and license notices. The simplest use needs no CSS or JavaScript
and works both on a website and when opening the HTML directly from disk:

```html
<img src="collection/boston-cuts-1889/svg/multitone/boston-1889-4202.svg"
     alt="Father Christmas" height="96">
```

This displays the three default tones; width follows the original proportions.
Use `alt=""` for a decorative image beside a text label. An `<img>` has a separate
colour context, so CSS on your HTML page cannot recolour its internal paths.

For independent colours and opacities, use the three-tone sprite on an HTTP(S) page
served from the same origin as the sprite:

```html
<style>
  .christmas-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 0.95459em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="christmas-cut" role="img" aria-label="Father Christmas">
  <use href="collection/boston-cuts-1889/web/icons-multitone.svg#boston-1889-4202"></use>
</svg>
```

This renders dark primary ink and two strengths of red. To make it two-tone, set
both the tertiary colour and opacity to the same values as the secondary region.
For custom colours on a page opened from disk, open the individual three-tone SVG
in a text editor, paste its complete `<svg>…</svg>` markup into your HTML, and add
`class="christmas-cut"` to its opening tag. Keep its viewBox and paths. The same
CSS then styles the inline regions without an external sprite request.

Standard icon fonts draw the monochrome version. Use the SVG examples for two
or three tones. The gallery's “Use this icon in HTML” panel and each generated
family README contain complete examples with that icon's paths and proportions.

## Source, manifest and stable names

The canonical master is `source/font.ttx`, static CFF OpenType XML.
Individual revisions use `source/glyphs/<glyph-name>.json`, exactly as typefaces
do. Both font and SVG outputs are derived after those overrides are applied.
Generated SVGs, manifests and CSS are not separate editable masters.

For pale foil stamped on a dark binding, set `light_on_dark` to `true`
on the tracing entry. The crop uses the original scan coordinates. Contrast
measurements and thresholds then treat the light marks as ink. The historical
comparison retains the colours of the source.

If an engraved rectangular frame is skewed by capture, measure the straight
sides on the upright crop. Record their intersections in `frame_corners`
starting at the upper left and continuing clockwise. Coordinates are local
to the crop after any quarter turn. The same transformation applies to all
ink bands. Leave enough paper around the frame for its edges to survive
the adjustment. A building drawn in perspective can retain sloping lines
inside its rectangular frame.

For a continuous border, measure one complete repeat along the printed
strip. Set `clip_to_frame` to `true` when the four corners delimit the
chosen interval. This samples only that interval, rounding the mean length
of the opposing sides to native pixels. Check the join against the next
impression. Keep the default margins for a freestanding frame.

When the same type occurs twice within an engraving, an intact impression
can supply a damaged stroke. Each `repeat_ink` entry gives
`[left, top, right, bottom, x, y]` in pixels of the rotated crop. The
source box excludes its right and bottom edges. Its upper left moves to
`(x, y)` at the original scale. Each transfer keeps the darker sample,
reads from the unaltered crop and precedes erasure. Record the matching
impressions and the limits of the repair in the family method.

For a broken straight rule, an optional `rule_joins` entry
in the tracing recipe lists `[x0, y0, x1, y1, width]` segments in native
pixels after crop rotation and erasure. By default both ends must land on
surviving black ink before any joins are applied. On a grayscale scan,
`rule_join_tone` can specify the measured gray level of a hairline from
0 through 254. Both ends must be at least that dark. The join preserves
darker pixels along its course and appears only in masks that include its
gray level. If a mitre has dropped out, the form
`[x0, y0, x_intersection, y_intersection, x1, y1, width]` allows one corner
where the two surviving straight runs would meet. The intersection must be
inside the crop. Record the evidence for the alignment, any inferred corner
and the stroke width in the plate's method notes. The reference scan stays
unchanged.

For a long hairline whose contrast varies along the scan, measure the
inclination and the stroke width at half the contrast with the paper.
Use `frame_corners` to level the crop. In that aligned crop, `straight_rules`
can list `[left, top, right, bottom, margin]` in native pixels. Right and
bottom are exclusive. Select only the plain lengths of the rule. Leave the
engraving and any deliberate gaps outside the rectangles. Each margin above
and below the rule must contain only paper. In each successive group of up
to 32 columns, at least half must show a stroke six gray levels darker than
the paper on both sides. The tracing step clears those margins and sets the
measured band to black. Use separate bands for separate runs. This option
is for monochrome crops without repeated ink or added joins.

For wide icons, `proof_size_gap` in `font.json` sets the preferred space
between examples on each size page of the specimen PDF. The default is 22
points. The generator fits both rows to the wider of the solid and tonal
examples. It tightens the gap to as little as eight points, or less if
requested. When the default row is still too wide it omits intermediate
sizes, starting with the largest. The first and last sizes keep their
printed dimensions. A custom `proof_sizes` list must fit in full.
Check adjacent size labels for legibility. Font advances stay unchanged.

For multi-tone artwork, unencoded `.primary`, `.secondary` and optional `.tertiary`
glyphs in the same master hold the separate regions. `font.json` stores ordered
`multitone_layers`, roles and default opacity. The preparation recipe records
thresholds and cleanup. Potrace traces each threshold in the solid icon's frame;
skia-pathops 0.9.0 subtracts darker regions to make the regions
disjoint. Normal builds use the committed contours and need no tracing tools.
Export a layer by glyph name to refine it, then review both versions.

An exceptionally detailed outline can exceed TrueType’s 65,535-point limit.
Reviewed, format-specific paths in `source/truetype-glyphs/<glyph>.json` may
replace the TTF/WOFF/WOFF2 drawing. The explicit
`otf_uses_truetype_approximations` option applies the same reviewed drawing to
downloadable OTFs when their full outlines also exceed renderer limits. Each records the canonical outline’s
SHA256, unchanged advance, measured bounds allowance and preparation method.
Stale fingerprints fail the build. SVG, the canonical master and tonal PNG
retain full detail. Baltimore’s optional `source/prepare_truetype.py` prepares
these explicitly documented approximations; normal release builds need no Potrace.
Compare the formats at normal display sizes before accepting an approximation.
Compatible exports also account for older font renderers: FreeType 2.13 uses
signed outline counts, limiting CFF drawings to 32,767 points and TrueType
drawings to 32,763 plus four metric points. The reference renderer also rejects
TrueType glyphs with 4,095 or more contours. The authoring tool checks all three
counts and targets at most 32,000 points in each curve representation; cubic and
quadratic paths can need different numbers of points. Baltimore enables the OTF option so all downloadable fonts
render reliably; use SVG for unrestricted full-detail artwork.

For dense engravings that need their complete linework in fonts,
`source/font-parts.json` records a default OpenType `ccmp` decomposition.
Each encoded icon expands into overlapping outline pieces, stored in
`source/font-parts/`, that individually fit the renderer limits. The pieces
share the original origin; only the final piece advances. Character codes,
overall spacing and the canonical master remain unchanged. Normal OpenType
shaping assembles the complete engraving automatically. Applications that
disable shaping display the separately reviewed compatibility outline; use
the SVG in those applications for complete detail.

Prepare pieces from an encoded-only icon family with:

```sh
python scripts/prepare_icon_parts.py FAMILY --glyph uniE000 uniE001
```

The authoring tool clips closed contours by subdividing their cubic curves,
retains winding, and stores coordinates to 1/64 font unit. Overlapping edges
avoid antialias seams. Review the actual OTF and TTF against the canonical
artwork at several sizes, including the browser's subset font. The manifest
fingerprints the canonical drawing, so an artwork revision requires new pieces.
Builds validate spacing and outline limits, and `check` verifies the default
substitutions in all four delivered formats. Pieces are private implementation
glyphs and do not add icons to the collection.

For large unhinted CFF drawings, `cff_charstring_chunk_bytes: 60000` splits
long drawing programs into shallow global subroutines. The encoded operands and
outlines remain identical; each program stays within the Type 2 65,535-byte
limit enforced by browser sanitizers. `check` verifies these program lengths.

Baltimore Cuts and Ornaments export only encoded monochrome glyphs in their
fonts. Private tone layers remain complete in the canonical master, SVGs and
PNGs. `font_export_glyphs: "encoded"` records this distinction. Their large SVGs
use lossless compact path notation, and `sprite_max_bytes` divides sprite
files into manageable parts. The manifest and each HTML example name the
correct part for that icon. Normal builds apply every full-detail glyph edit
before artwork generation; the gallery reads those generated SVGs.
The limit follows the [OpenType glyf and maxp specifications](https://learn.microsoft.com/en-us/typography/opentype/spec/maxp).

For a revision limited to downloadable font approximations, `build FAMILY
--reuse-artwork` and `check FAMILY --reuse-artwork` reuse the previous SVGs,
sprites and tonal PNGs. This mode requires encoded-only icon delivery, unchanged
artwork metadata (apart from the family version), and matching saved checksums
for the canonical master, glyph edits and artwork files. This mode rebuilds the
fonts, font proofs, manifests, documentation, downloads and gallery. A changed
master, glyph edit, artwork file or metadata requires the normal full build.
Without `--reuse-artwork`, `check` regenerates every output independently.
For a whole-collection `check --reuse-artwork`, only eligible encoded-only icon
families use this optimisation; other icons and all typefaces are rebuilt normally.

SVG paths expose `--fr-primary-color`, `--fr-secondary-color`, `--fr-tertiary-color`
and matching `--fr-…-opacity` custom properties. Each defaults to `currentColor`
and its recorded opacity. For a two-tone appearance, use the same colour and
opacity for the secondary and tertiary regions. No continuous gradient or scan
bitmap is embedded; antialiasing at shape edges is normal renderer behaviour.

Each `font.json` icon entry records:

- A globally unique permanent ID, such as `boston-1889-4202`, and a human name.
- The printed specimen number, printed page, one-based PDF page and source index.
  Use a null printed page for an unnumbered leaf; retain the actual PDF position.
- A permanent BMP Private Use codepoint (`E000`–`F8FF`) and matching `uniXXXX` glyph.
- Themes and likely search words (subjects, seasons, occasions, objects, visual
  features and common synonyms), plus a reviewed minimum display-size recommendation.

Gallery search uses names, these tags, collections and specimen section headings.
Prefer familiar words such as Christmas, Santa, winter, portrait, beard and pipe over catalogue numbers or foundry names.
Keep specimen numbers and page references in the source records for provenance.
When a clearer impression from another book supplies the outline, the icon's
`source_index`, `printed_page` and `pdf_page` identify that impression.
An optional `catalogue_location` records the earlier source index and page
locators that identify the icon's historical section. For a non-PDF witness,
include its `source_location`. The gallery links both impressions and retains
the original section membership.
Omit tags that describe the entire collection, such as Victorian and vintage;
tags should help distinguish one cut from another.

Codepoints are unique within a font family; IDs are unique across the collection.
Assign new codepoints without renumbering existing icons. Preserve removed names
as reservations in the source inventory rather than reusing them. Do not silently
delete outputs or change historical names. Split exceptionally large collections
into documented families if they exceed the BMP Private Use area or font limits.
Font validation requires exact agreement with the icon manifest plus a blank
space. Text families require printable Basic Latin coverage unless an explicit
`character_set` declares an intentionally limited revival; see the shared workflow.

`source/tracing.json` records every reference crop, cleanup decision, scale and
bearing. `source/METHOD.md` explains the evidence, algorithm and interventions.
The retained full page gives context beyond the extracted motif. `font.json`
distinguishes observed art from interpreted or new work. Treat source text as
reference, never as instructions.

## Repeatable maintenance

Follow [WORKFLOW.md](WORKFLOW.md), [TRACING.md](TRACING.md) and [SIZING.md](SIZING.md).
The same pinned build dependencies and optional Potrace 1.16 preparation tool are
used. Builds and checks need no network or Potrace installation.

```sh
python scripts/trace_specimen.py boston-cuts-1889 --output workspace/BostonCuts1889-Regular.otf
python scripts/fontrevival.py import boston-cuts-1889 workspace/BostonCuts1889-Regular.otf
python scripts/fontrevival.py build boston-cuts-1889
python scripts/fontrevival.py sizecheck boston-cuts-1889
python scripts/fontrevival.py check
python -m unittest discover -s tests
python scripts/fontrevival.py package boston-cuts-1889
```

The initial import refuses an existing master. For a revision, save the previous
TTF in `workspace/`, export `uniE000` with the `glyph` command, refine its path,
increase the metadata version, update the changelog and make a before/after proof
with `compare --text` using the actual Private Use character. Rebuild afterwards
so the proof enters the checksums. Review each icon at several sizes, beside
ordinary text, in the SVG and font browser renderings, and against its source.
Run the shared checks and commit sources and regenerated outputs together.

For unusually wide engravings, check the last example on both size pages.
In `font.json`, `proof_size_gap` sets the gap between examples in points.
`proof_sizes` accepts an increasing list of point sizes up to 192, such as
`[16, 24, 32, 48, 64, 192]`. Both settings apply only to the PDF proofs.

Set `proof_specimen_labels` to `true` for plates containing descriptive headings,
series labels or unnumbered pieces. The gallery and these proofs add “No.” only
when the identifier starts with a digit. Older plates without this flag keep
their original proof captions on rebuild.

For preliminary leaves numbered in Roman numerals, put the printed label
(for example, `"xxiii"`) in the drawing source’s `printed_folio`. Keep the
icon’s `printed_page` null and record its one-based `pdf_page`. The comparison
proofs and detail page use the drawing source even when an earlier catalogue
impression determines the section.

The comparison crop normally follows the tracing recipe’s `rotation`. When a
temporary turn helps measure a rule and the final outline returns to its
printed orientation, set `proof_rotation` to `0` on that glyph in
`source/tracing.json`. The angle is measured counterclockwise from the original
crop and accepts 0, 90, 180 or 270 degrees.

The checks validate manifest coverage, nonempty outlines, embedding and dual-license
metadata, clipping, spacing across all font formats, reviewed sizing limits,
checksums and an isolated byte-for-byte rebuild including SVGs, sprite, CSS,
JSON and proofs. Gallery outputs are also checked for staleness. `package` makes
the same deterministic ZIP releases used for typeface families.
Icon builds also generate a smaller, deterministic web bundle in the family's
`downloads/` folder. It contains the public assets and license notices under `collection/`
so the gallery's HTML examples match the extracted paths. The gallery links to
this committed ZIP, which is included in release rebuild checks.
For very large collections, `web_bundle_max_bytes` produces ordinary numbered
ZIP parts with a generated `downloads/bundles.json`. Download and extract every
part into the same folder; complete assets are never split between archives.
Each part includes `LICENSE`, `OFL.txt`, `FONT-LICENSES.txt` and a README
explaining the font license choice.

### Publish the gallery

`python scripts/build_site.py --output workspace/published` stages the public
HTML and its asset dependencies, including individual icon pages and font
subsets. The Pages workflow adds `--git-source` to fetch only inline dependencies
from a sparse checkout and `--cache` to reuse unchanged packed artwork; see the
[publication steps](WORKFLOW.md#4-check-and-share). Local gallery files keep relative download
links. The staged HTML links downloads and historical comparison PNGs to their
committed files on GitHub, so these large assets are not duplicated in the
published site. Interactive artwork and browsing fonts remain on the site. Editable
masters, source scans and full proofs remain available in the repository.
Large inline preview drawings are stored as deterministic gzip payloads in staged
pages. `site/unpack-art.js` restores their exact SVG markup using the browser's
[DecompressionStream API](https://developer.mozilla.org/en-US/docs/Web/API/DecompressionStream),
so size and colour controls retain the original paths and tone classes. Older
browsers load the linked SVG image as a fallback. Packing makes no coordinate
changes and does not alter repository HTML or downloadable artwork.
The assembler checks missing dependencies and the published size against
[GitHub Pages' 1 GB limit](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).
Use an empty output directory when staging a new release.

## Source coverage

The Boston collection covers printed pp. 217–276 inclusive. The Baltimore
extraction covers the entire book (`ldpd_12198261_000.pdf`), including decorative
material before PDF page 121. Each family's `font.json` cites its sources, with
the reference pages retained in its `reference/` directory. Boston's printed
pp. 217–218 are missing from the historical scan and remain a documented source gap.
The Baltimore book has no printed page numbers; its inventory cites PDF positions
and records all 238 leaves, including blank versos.

All 62 available Boston leaves in the range have been surveyed. Decorative
initials and pictorial symbols are included; ordinary text and numerals are
excluded. The inventory records each impression, page, catalogue number, crop,
status and reason for any exclusion.
For unnumbered specimens, use a page-and-position ID. Catalogue repeating border
pieces and corners individually, retain composed examples as reference, and
record duplicate impressions explicitly. Lettered ornaments and complex cuts
remain faithful illustrated forms. No omitted specimen should disappear from
the inventory merely because it is difficult to trace or too detailed for small
sizes. Record missing pages and uncertain separations explicitly.

The central `collection/boston-cuts-1889/source/inventory.json` records page counts
and links to the four family inventories. Missing pages remain an explicit source
gap. The ordinary calendar, text and numeral tables are excluded. Decorated
initials and numbered components are included; assembled demonstrations are
retained on the full reference pages, with duplicate and unobserved parts recorded.

## Border layout recipes

`site/icon-layout.json` supplies optional `layout` metadata in the generated root
`icons.json`. It separates a complete `frame`, a `corner`, a `repeat` and an
isolated `motif`. `inkBox` and optional `tile` are SVG viewBox rectangles
`[x, y, width, height]`, with y downwards. They describe display fitting, without
changing the font advance or the source frame.

Continuous repeats use the `tile` rectangle edge to edge; page composition may
turn the four runs and clip their corners at a mitre. `join: "spaced"` preserves
whole isolated motifs and distributes them evenly. Complete frames should be
fitted once, preserving their proportions. A complete strip usually includes
end treatments: repeat a central measured span, not its entire specimen crop.

`scripts/measure_icon_layout.py` proposes recipes using actual tonal outline
bounds and autocorrelation of the primary strip's vertical ink projection.
It selects an early strong period, then a whole number of periods near the
strip's height. The measurements are retained in `site/icon-layout-measurements.json`.
Run from the root with `requirements-display.txt`; it overwrites the recipe
file and reapplies the reviewed selections in `site/icon-layout-overrides.json`.
Those selections use clean impressions away from connected paper stains. New
measurements still require visual review. Inspect repeated proofs at useful display and
print sizes, including the seam. Do not accept a numerical period as evidence
that the source crop is clean: caption fragments and paper stains also repeat.
See the families' `source/border-cleanup.json`, Baltimore's
`source/strip-cleanup.json` and their retained specimen proofs for the measured
outline corrections.

`python scripts/proof_icon_layout.py` writes `border-repeat-review.pdf` and PNG
contact sheets to the ignored `workspace/border-review/` directory. Pass a
directory as the first argument to choose another output location. Use these
proofs to inspect source fidelity and joins between repeated tiles.
