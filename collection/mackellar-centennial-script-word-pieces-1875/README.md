# MacKellar Centennial Script Word Pieces 1875

A joined Wh, a compact & Co. and three abbreviations with raised endings in Peter A. Jordan’s Centennial Script.

![Historical scan beside the vector revival](specimens/preview.png)

**5 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCentennialScriptWordPieces1875-Regular.otf) · [TTF](fonts/MacKellarCentennialScriptWordPieces1875-Regular.ttf) · [WOFF2](web/MacKellarCentennialScriptWordPieces1875-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-centennial-script-word-pieces-1875-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-centennial-script-word-pieces-1875/svg/mackellar-1875-centennial-wh.svg"
     alt="Joined W and h in Centennial Script" height="96">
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
    width: 1.077500em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Joined W and h in Centennial Script">
  <use href="collection/mackellar-centennial-script-word-pieces-1875/web/icons.svg#mackellar-1875-centennial-wh"></use>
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
<link rel="stylesheet" href="collection/mackellar-centennial-script-word-pieces-1875/web/icons.css">
<span class="fr-icon fr-mackellar-1875-centennial-wh" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Joined W and h in Centennial Script</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
88 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Peter A. Jordan

**Observed:** Jordan’s design patent places the five groups between the capital and lowercase rows. The Handy Book identifies Centennial Script by its patent date on printed page 39.

**Interpreted or new:** Hairlines and terminals in the light parts of the plate are inferred from the surviving strokes. The size, alignment and clearances of the groups are digital.

- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n45, printed page 39](https://archive.org/details/printershandyboo00mack/page/n45/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Peter A. Jordan, Design for a Font of Printing-Type, United States design patent 8,420, June 22, 1875, first page](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420#page=1) — United States design patent published in 1875. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-centennial-script-word-pieces-1875
python scripts/fontrevival.py sizecheck mackellar-centennial-script-word-pieces-1875
python scripts/fontrevival.py check mackellar-centennial-script-word-pieces-1875
python scripts/fontrevival.py glyph mackellar-centennial-script-word-pieces-1875 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
