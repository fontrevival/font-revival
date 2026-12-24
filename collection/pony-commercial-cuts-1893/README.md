# Pony Commercial Cuts 1893

Pointing hands, advertising illustrations and an engraved divider from the Pony Specimen Book.

![Historical scan beside the vector revival](specimens/preview.png)

**20 icon(s) · Version 1.010 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyCommercialCuts1893-Regular.otf) · [TTF](fonts/PonyCommercialCuts1893-Regular.ttf) · [WOFF2](web/PonyCommercialCuts1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-commercial-cuts-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/pony-commercial-cuts-1893/svg/pony-1893-p393-cut-a218.svg"
     alt="Open pointing hand with rolled cuff" height="96">
```

An `<img>` has its own colour context: page CSS cannot recolour its internal
regions. For a decorative image beside a text label, use `alt=""` instead.

### Three-tone sprite — customise every tone

Copy `web/icons-multitone.svg` and use the following complete example on an
HTTP(S) page served from the same origin as the sprite. It draws dark primary ink
and two strengths of red. Each colour and opacity can be changed independently.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 1.360000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Open pointing hand with rolled cuff">
  <use href="collection/pony-commercial-cuts-1893/web/icons.svg#pony-1893-p393-cut-a218"></use>
</svg>
```

Use the same secondary and tertiary colour and opacity for a two-tone appearance.
The defaults are primary 100%, secondary 55% and tertiary 25%; these are separate
vector regions, not a gradient. The tone assignments interpret the historical
impression. A transparent PNG of the default tones is also provided.

External SVG sprites can be blocked on `file://` pages. To customise tones on a
page opened from disk, open the individual SVG in a text editor, copy its complete
`<svg>…</svg>` markup into your HTML, and add `class="revival-cut"` to that SVG.
The same CSS above then applies to its inline paths. Keep its `viewBox` and paths.
The gallery itself uses inline SVG so its previews work directly from disk.

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts. Standard icon fonts show
the solid artwork; use the SVG examples above for three-tone artwork.

```html
<link rel="stylesheet" href="collection/pony-commercial-cuts-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p393-cut-a218" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Open pointing hand with rolled cuff</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
116 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Unrecorded

**Observed:** The catalogue presents numbered trade cuts and manicule stock. A paired-scroll divider recurs in the later Babcock press advertisements.

**Interpreted or new:** The full impressions use a common scalable design height within a maximum artwork span. The contours preserve the printed marks and linework. Join the interrupted sling and bring out the long barrels and powder horn in No. A624. Local monochrome repairs use the surviving lines and Chicago comparisons. The joins are estimates.

- [Pony Specimen Book and Price List, printed p. 393](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA393) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 395](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA395) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 449](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA449) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 473](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA473) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 474](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA474) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 476](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA476) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), Newspaper Cuts, printed p. 388, archive leaf 294](https://archive.org/details/lateststandardfa00ryan/page/n294/mode/1up) — United States publication of 1894, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [American Type Founders Company Collective Specimen Book, printed p. 712, part 31 PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=1) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 802, part 34 PDF page 4](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-34-emblems-publicdomain.pdf#page=4) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, printed p. 737](https://archive.org/details/eleventhbookofsp00mack/page/n643/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [American Type Founders Company Collective Specimen Book, printed p. 776, part 32 PDF page 8](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-32-cuts-publicdomain.pdf#page=8) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, printed p. 905](https://archive.org/details/eleventhbookofsp00mack/page/n815/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), newspaper cuts, p. 765](https://archive.org/details/eleventhbookofsp00mack/page/n665/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), newspaper cuts, p. 765](https://archive.org/details/cu31924032183760/page/n849/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), newspaper cuts, p. 766](https://archive.org/details/eleventhbookofsp00mack/page/n667/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), newspaper cuts, p. 766](https://archive.org/details/cu31924032183760/page/n851/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, printed p. 874, nineteenth-century trade cuts](https://archive.org/details/eleventhbookofsp00mack/page/n789/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, printed p. 874, nineteenth-century trade cuts](https://archive.org/details/cu31924032183760/page/n975/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 223](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=223) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n154](https://archive.org/details/fifteenthbookofs00cincrich/page/n154/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n170](https://archive.org/details/fifteenthbookofs00cincrich/page/n170/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 524, printed page 514.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=524) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-commercial-cuts-1893
python scripts/fontrevival.py sizecheck pony-commercial-cuts-1893
python scripts/fontrevival.py check pony-commercial-cuts-1893
python scripts/fontrevival.py glyph pony-commercial-cuts-1893 uniE000
```
