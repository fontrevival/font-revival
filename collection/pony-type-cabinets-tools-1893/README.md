# Pony Type Cabinets and Tools 1893

Illustrated tools, composing furniture and type cabinets from the Pony equipment price list.

![Historical scan beside the vector revival](specimens/preview.png)

**33 icon(s) · Version 1.007 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyTypeCabinetsAndTools1893-Regular.otf) · [TTF](fonts/PonyTypeCabinetsAndTools1893-Regular.ttf) · [WOFF2](web/PonyTypeCabinetsAndTools1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-type-cabinets-tools-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/pony-type-cabinets-tools-1893/svg/multitone/pony-1893-p406-annex-type-boxes.svg"
     alt="Two annex type boxes mounted on type cases" height="96">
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
    width: 0.793000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Two annex type boxes mounted on type cases">
  <use href="collection/pony-type-cabinets-tools-1893/web/icons-multitone.svg#pony-1893-p406-annex-type-boxes"></use>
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
<link rel="stylesheet" href="collection/pony-type-cabinets-tools-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p406-annex-type-boxes" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Two annex type boxes mounted on type cases</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
150 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Historical engravers credited where legible

**Observed:** The manufacturer's illustrations show bodkins and tweezers, pressroom accessories, cabinets and cases sold by the Great Western Type Foundry.

**Interpreted or new:** The outlines follow the complete printing equipment drawing and its proportions. Separate masks carry observed tonal levels in the SVG and PNG suite.

- [Pony Specimen Book and Price List, printed p. 406](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA406) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 407](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA407) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 408](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA408) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 409](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA409) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 410](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA410) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 411](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA411) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 412](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA412) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 413](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA413) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 414](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA414) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 415](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA415) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 416](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA416) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 417](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA417) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 418](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA418) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 419](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA419) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 429](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA429) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Latest and Standard Faces in Type, printed p. 389](https://archive.org/details/lateststandardfa00ryan/page/n295/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 415](https://archive.org/details/lateststandardfa00ryan/page/n321/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 416](https://archive.org/details/lateststandardfa00ryan/page/n322/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Pacific Coast Blue Book, American Type Founders Company, 1896, p. 8](https://archive.org/details/pacificcoastblue00amerrich/page/n12/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, p. 16, Labor-Saving Brass Leaders](https://archive.org/details/pacificcoastblue00amerrich/page/n20/mode/1up) — Original United States catalogue published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n125](https://archive.org/details/fifteenthbookofs00cincrich/page/n125/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n299](https://archive.org/details/thirdrevisedspec00palmrich/page/n299/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n313](https://archive.org/details/thirdrevisedspec00palmrich/page/n313/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 36, Google PDF page 37, image 273, printed page xxx.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=36) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 14, Google PDF page 15, image 131, printed page 8.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=14) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 32, printed page 26.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=32) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 36, printed page 30.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=36) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 37, printed page 31.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=37) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 91, printed page 85.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=91) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-type-cabinets-tools-1893
python scripts/fontrevival.py sizecheck pony-type-cabinets-tools-1893
python scripts/fontrevival.py check pony-type-cabinets-tools-1893
python scripts/fontrevival.py glyph pony-type-cabinets-tools-1893 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
