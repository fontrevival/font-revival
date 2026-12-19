# American Type Founders Company Commercial Trade Cuts 1896

Hardware and retail stock, tea and tobacco advertising, and commercial display emblems.

![Historical scan beside the vector revival](specimens/preview.png)

**37 icon(s) · Version 1.007 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyCommercialTradeCuts1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyCommercialTradeCuts1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyCommercialTradeCuts1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-commercial-trade-cuts-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-commercial-trade-cuts-1896/svg/multitone/american-type-founders-company-1896-p756-general-cut-3765.svg"
     alt="Tobacco figure with a raised leaf, barrel and blank panels" height="96">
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
    width: 0.622000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Tobacco figure with a raised leaf, barrel and blank panels">
  <use href="collection/american-type-founders-company-commercial-trade-cuts-1896/web/icons-multitone.svg#american-type-founders-company-1896-p756-general-cut-3765"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-commercial-trade-cuts-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p756-general-cut-3765" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Tobacco figure with a raised leaf, barrel and blank panels</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
176 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan Foundry, American Type Founders Company

**Designer:** Historical engravers where identified

**Observed:** Original numbered cuts, authentic lettering, and the available fine shading.

**Interpreted or new:** Native ink is isolated with measured masks and traced with original proportions. Separate bands retain light engraving details.

- [American Type Founders Company Collective Specimen Book, printed p. 756, part 31 PDF page 29](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=29) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 757, part 31 PDF page 30](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=30) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, 1878, printed p. 781, Business Cuts](https://archive.org/details/eleventhbookofsp00mack/page/n677/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, printed p. 781, Business Cuts](https://archive.org/details/cu31924032183760/page/n861/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, printed p. 871, Business Cuts](https://archive.org/details/eleventhbookofsp00mack/page/n783/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, printed p. 871, Business Cuts](https://archive.org/details/cu31924032183760/page/n969/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 227](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=227) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 229](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=229) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 237](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=237) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 249](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=249) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 253](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=253) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n167](https://archive.org/details/fifteenthbookofs00cincrich/page/n167/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n169](https://archive.org/details/fifteenthbookofs00cincrich/page/n169/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n165](https://archive.org/details/fifteenthbookofs00cincrich/page/n165/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n182](https://archive.org/details/fifteenthbookofs00cincrich/page/n182/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n186](https://archive.org/details/thirdrevisedspec00palmrich/page/n186/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 267, Google PDF page 268, image 2298, printed page 43.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=267) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-commercial-trade-cuts-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-commercial-trade-cuts-1896
python scripts/fontrevival.py check american-type-founders-company-commercial-trade-cuts-1896
python scripts/fontrevival.py glyph american-type-founders-company-commercial-trade-cuts-1896 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
