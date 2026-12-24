# Ryan Newspaper Cuts 1894

Individually numbered advertising, trade, pictorial and emblematic engravings.

![Historical scan beside the vector revival](specimens/preview.png)

**260 icon(s) · Version 1.010 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanNewspaperCuts1894-Regular.otf) · [TTF](fonts/RyanNewspaperCuts1894-Regular.ttf) · [WOFF2](web/RyanNewspaperCuts1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-newspaper-cuts-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-newspaper-cuts-1894/svg/multitone/ryan-1894-p385-6100.svg"
     alt="Picket fence panel with scrollwork" height="96">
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
    width: 0.837891em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Picket fence panel with scrollwork">
  <use href="collection/ryan-newspaper-cuts-1894/web/icons-multitone.svg#ryan-1894-p385-6100"></use>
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
<link rel="stylesheet" href="collection/ryan-newspaper-cuts-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p385-6100" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Picket fence panel with scrollwork</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
64 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Engravers unidentified in the historic specimen

**Observed:** The published drawings follow the numbered original impressions. The inventory retains each source location and design decision. The 1885 MacKellar devotional plates provide a stronger ink edge for the cuts identified in the source register.

**Interpreted or new:** Contours follow native impressions with digital edge fitting, three discrete engraving tones and margins. Restore the long guns and target, the score and piano feet, the cords of the scales and the upper trefoil and rays of the cross. Local monochrome repairs use the surviving lines and Chicago comparisons. The joins are estimates.

- [John Ryan Foundry, Latest and Standard Faces in Type (1894), Newspaper Cuts, printed p. 385, archive leaf 291](https://archive.org/details/lateststandardfa00ryan/page/n291/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), Newspaper Cuts, printed p. 386, archive leaf 292](https://archive.org/details/lateststandardfa00ryan/page/n292/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), Newspaper Cuts, printed p. 387, archive leaf 293](https://archive.org/details/lateststandardfa00ryan/page/n293/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), Newspaper Cuts, printed p. 388, archive leaf 294](https://archive.org/details/lateststandardfa00ryan/page/n294/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [American Type Founders Company Collective Specimen Book, printed p. 712, part 31 PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=1) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 713, part 31 PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=2) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 803, part 34 PDF page 5](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-34-emblems-publicdomain.pdf#page=5) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, printed p. 933](https://archive.org/details/eleventhbookofsp00mack/page/n855/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [American Type Founders Company Collective Specimen Book, printed p. 712, part 31 PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=1) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), devotional cuts, p. 943](https://archive.org/details/eleventhbookofsp00mack/page/n865/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), devotional cuts, p. 943](https://archive.org/details/cu31924032183760/page/n1051/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 765](https://archive.org/details/eleventhbookofsp00mack/page/n665/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 765](https://archive.org/details/cu31924032183760/page/n849/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 766](https://archive.org/details/eleventhbookofsp00mack/page/n667/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 766](https://archive.org/details/cu31924032183760/page/n851/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 871](https://archive.org/details/eleventhbookofsp00mack/page/n783/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 871](https://archive.org/details/cu31924032183760/page/n969/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 872](https://archive.org/details/eleventhbookofsp00mack/page/n785/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 872](https://archive.org/details/cu31924032183760/page/n971/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 874](https://archive.org/details/eleventhbookofsp00mack/page/n789/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 874](https://archive.org/details/cu31924032183760/page/n975/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1878), engraved cuts, p. 923](https://archive.org/details/eleventhbookofsp00mack/page/n847/mode/1up) — Original United States publication of 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan (1885), engraved cuts, p. 923](https://archive.org/details/cu31924032183760/page/n1033/mode/1up) — Original United States publication of 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 219](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=219) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 221](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=221) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 223](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=223) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 257](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=257) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n139](https://archive.org/details/fifteenthbookofs00cincrich/page/n139/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n146](https://archive.org/details/fifteenthbookofs00cincrich/page/n146/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n152](https://archive.org/details/fifteenthbookofs00cincrich/page/n152/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n162](https://archive.org/details/fifteenthbookofs00cincrich/page/n162/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n164](https://archive.org/details/fifteenthbookofs00cincrich/page/n164/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n165](https://archive.org/details/fifteenthbookofs00cincrich/page/n165/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n170](https://archive.org/details/fifteenthbookofs00cincrich/page/n170/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n172](https://archive.org/details/fifteenthbookofs00cincrich/page/n172/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n173](https://archive.org/details/fifteenthbookofs00cincrich/page/n173/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n175](https://archive.org/details/fifteenthbookofs00cincrich/page/n175/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n181](https://archive.org/details/fifteenthbookofs00cincrich/page/n181/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n157](https://archive.org/details/fifteenthbookofs00cincrich/page/n157/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n161](https://archive.org/details/fifteenthbookofs00cincrich/page/n161/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n168](https://archive.org/details/fifteenthbookofs00cincrich/page/n168/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n185](https://archive.org/details/thirdrevisedspec00palmrich/page/n185/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n186](https://archive.org/details/thirdrevisedspec00palmrich/page/n186/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 522, printed page 512.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=522) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 524, printed page 514.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=524) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 525, printed page 515.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=525) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-newspaper-cuts-1894
python scripts/fontrevival.py sizecheck ryan-newspaper-cuts-1894
python scripts/fontrevival.py check ryan-newspaper-cuts-1894
python scripts/fontrevival.py glyph ryan-newspaper-cuts-1894 uniE000
```
