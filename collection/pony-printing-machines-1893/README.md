# Pony Printing Machines 1893

Printing presses, paper handling machinery, engines and a stitcher engraved for the Pony Specimen Book.

![Historical scan beside the vector revival](specimens/preview.png)

**17 icon(s) · Version 1.004 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyPrintingMachines1893-Regular.otf) · [TTF](fonts/PonyPrintingMachines1893-Regular.ttf) · [WOFF2](web/PonyPrintingMachines1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-printing-machines-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/pony-printing-machines-1893/svg/multitone/pony-1893-p438-regan-engine.svg"
     alt="Regan Vapor Electric Engine" height="96">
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
    width: 1.196000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Regan Vapor Electric Engine">
  <use href="collection/pony-printing-machines-1893/web/icons-multitone.svg#pony-1893-p438-regan-engine"></use>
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
<link rel="stylesheet" href="collection/pony-printing-machines-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p438-regan-engine" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Regan Vapor Electric Engine</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
180 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Historical engravers credited where legible

**Observed:** The illustrations in the printing-equipment price list disclose machine forms, trade labels and maker names.

**Interpreted or new:** The line version uses a single ink mask. Three-tone SVGs and transparent PNGs interpret the native ink levels. Paper, unrelated text and catalogue borders remain in the references.

- [Pony Specimen Book and Price List, printed p. 438](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA438) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 440](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA440) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 462](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA462) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 465](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA465) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 467](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA467) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 468](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA468) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 469](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA469) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 473](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA473) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 492](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA492) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 459](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA459) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 474](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA474) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 476](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA476) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Latest and Standard Faces in Type, printed p. 426](https://archive.org/details/lateststandardfa00ryan/page/n332/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 449](https://archive.org/details/lateststandardfa00ryan/page/n355/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 455](https://archive.org/details/lateststandardfa00ryan/page/n361/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n329](https://archive.org/details/thirdrevisedspec00palmrich/page/n329/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 134, printed page 128.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=134) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-printing-machines-1893
python scripts/fontrevival.py sizecheck pony-printing-machines-1893
python scripts/fontrevival.py check pony-printing-machines-1893
python scripts/fontrevival.py glyph pony-printing-machines-1893 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
