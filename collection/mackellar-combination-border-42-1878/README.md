# MacKellar Combination Border Series 42 1878

Minionette Series 42 numbered foliage and rail border ornaments.

![Historical scan beside the vector revival](specimens/preview.png)

**31 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCombinationBorderSeries421878-Regular.otf) · [TTF](fonts/MacKellarCombinationBorderSeries421878-Regular.ttf) · [WOFF2](web/MacKellarCombinationBorderSeries421878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-combination-border-42-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-combination-border-42-1878/svg/mackellar-1878-border-42-no-2.svg"
     alt="Curved leaf with a square lower curl and fine upright stem" height="96">
```

### Monochrome sprite

Serve the HTML and the sprite from the same website. Set the CSS `color`
property to change the ink. For a local file, use the individual SVG above.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 0.769531em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Curved leaf with a square lower curl and fine upright stem">
  <use href="collection/mackellar-combination-border-42-1878/web/icons.svg#mackellar-1878-border-42-no-2"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-combination-border-42-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-border-42-no-2" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Curved leaf with a square lower curl and fine upright stem</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
40 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Original engravers uncredited

**Observed:** Printed p. 627 of both originals shows 46 numbered members. The native engravings are related by mirror turns and width variants, as noted in the inventory.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock.

- [MacKellar, Smiths & Jordan, 1878, p. 627, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n563/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 627, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n713/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-combination-border-42-1878
python scripts/fontrevival.py sizecheck mackellar-combination-border-42-1878
python scripts/fontrevival.py check mackellar-combination-border-42-1878
python scripts/fontrevival.py glyph mackellar-combination-border-42-1878 uniE001
```
