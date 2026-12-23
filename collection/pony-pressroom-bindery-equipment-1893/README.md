# Pony Pressroom and Bindery Equipment 1893

Engraved paper cutters, illustrated presses, overhead fittings and bindery machinery from the Pony price list.

![Historical scan beside the vector revival](specimens/preview.png)

**37 icon(s) · Version 1.005 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyPressroomAndBinderyEquipment1893-Regular.otf) · [TTF](fonts/PonyPressroomAndBinderyEquipment1893-Regular.ttf) · [WOFF2](web/PonyPressroomAndBinderyEquipment1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-pressroom-bindery-equipment-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/pony-pressroom-bindery-equipment-1893/svg/multitone/pony-1893-p457-gem-paper-cutter.svg"
     alt="Gem paper cutter with finger gauge" height="96">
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
    width: 0.849000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Gem paper cutter with finger gauge">
  <use href="collection/pony-pressroom-bindery-equipment-1893/web/icons-multitone.svg#pony-1893-p457-gem-paper-cutter"></use>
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
<link rel="stylesheet" href="collection/pony-pressroom-bindery-equipment-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p457-gem-paper-cutter" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Gem paper cutter with finger gauge</span>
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

**Observed:** The final equipment plates show commercially available cutters, perforators, Babcock presses, overhead fittings, stereotyping and bookbinding equipment.

**Interpreted or new:** The outlines follow the complete printing equipment drawing and its proportions. Separate masks carry observed tonal levels in the SVG and PNG suite.

- [Pony Specimen Book and Price List, printed p. 457](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA457) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 458](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA458) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 460](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA460) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 461](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA461) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 463](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA463) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 464](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA464) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 466](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA466) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 471](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA471) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 472](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA472) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 478](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA478) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 479](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA479) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 480](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA480) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 481](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA481) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 482](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA482) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 483](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA483) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 484](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA484) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 485](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA485) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 486](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA486) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 487](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA487) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 488](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA488) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 489](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA489) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 490](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA490) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 491](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA491) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Latest and Standard Faces in Type, printed p. 392](https://archive.org/details/lateststandardfa00ryan/page/n298/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 427](https://archive.org/details/lateststandardfa00ryan/page/n333/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 433](https://archive.org/details/lateststandardfa00ryan/page/n339/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 434](https://archive.org/details/lateststandardfa00ryan/page/n340/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 435](https://archive.org/details/lateststandardfa00ryan/page/n341/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 436](https://archive.org/details/lateststandardfa00ryan/page/n342/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 454](https://archive.org/details/lateststandardfa00ryan/page/n360/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 455](https://archive.org/details/lateststandardfa00ryan/page/n361/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Pacific Coast Blue Book, 1896, p. 122](https://archive.org/details/pacificcoastblue00amerrich/page/n126/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n306](https://archive.org/details/thirdrevisedspec00palmrich/page/n306/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n331](https://archive.org/details/thirdrevisedspec00palmrich/page/n331/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 15, Google PDF page 16, image 142, printed page 9.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=15) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 102, printed page 96.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=102) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 117, printed page 111.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=117) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 159, printed page 153.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=159) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-pressroom-bindery-equipment-1893
python scripts/fontrevival.py sizecheck pony-pressroom-bindery-equipment-1893
python scripts/fontrevival.py check pony-pressroom-bindery-equipment-1893
python scripts/fontrevival.py glyph pony-pressroom-bindery-equipment-1893 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
