# MacKellar Commercial Logotypes 1885

Individually engraved and numbered commercial logotype stock for nineteenth-century stationery.

![Historical scan beside the vector revival](specimens/preview.png)

**1 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCommercialLogotypes1885-Regular.otf) · [TTF](fonts/MacKellarCommercialLogotypes1885-Regular.ttf) · [WOFF2](web/MacKellarCommercialLogotypes1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-commercial-logotypes-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-commercial-logotypes-1885/svg/mackellar-1885-p727a-commercial-logotype-507.svg"
     alt="188 date prefix enclosed by the rising tail of the last figure" height="96">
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
    width: 0.872070em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="188 date prefix enclosed by the rising tail of the last figure">
  <use href="collection/mackellar-commercial-logotypes-1885/web/icons.svg#mackellar-1885-p727a-commercial-logotype-507"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-commercial-logotypes-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-p727a-commercial-logotype-507" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>188 date prefix enclosed by the rising tail of the last figure</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
100 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Original engravers uncredited

**Observed:** The original MacKellar catalogue preserves complete individual showings of the included stock. The source inventory records the later impressions and order sizes identified in the existing library.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock.

- [MacKellar, Smiths & Jordan, 1885, p. 727a, Commercial Logotypes.](https://archive.org/details/cu31924032183760/page/n811/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-commercial-logotypes-1885
python scripts/fontrevival.py sizecheck mackellar-commercial-logotypes-1885
python scripts/fontrevival.py check mackellar-commercial-logotypes-1885
python scripts/fontrevival.py glyph mackellar-commercial-logotypes-1885 uniE001
```
