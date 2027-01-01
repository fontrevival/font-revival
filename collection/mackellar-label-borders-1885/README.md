# MacKellar Label Borders 1885

Mortised trade label frames, cartouches and outline engravings.

![Historical scan beside the vector revival](specimens/preview.png)

**31 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarLabelBorders1885-Regular.otf) · [TTF](fonts/MacKellarLabelBorders1885-Regular.ttf) · [WOFF2](web/MacKellarLabelBorders1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-label-borders-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-label-borders-1885/svg/mackellar-1885-p804-label-border-1.svg"
     alt="Shield frame with a pointed upper centre" height="96">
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
    width: 0.816000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Shield frame with a pointed upper centre">
  <use href="collection/mackellar-label-borders-1885/web/icons.svg#mackellar-1885-p804-label-border-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-label-borders-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-p804-label-border-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Shield frame with a pointed upper centre</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
112 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** The numbered mortised label borders occur on three printed plates in the 1878 and 1885 catalogues.

**Interpreted or new:** The masks isolate the separately numbered borders, including nested printing demonstrations. The 1878 impression of No. 40 preserves its thin inner frame.

- [MacKellar, Smiths & Jordan, Label Borders, 1885, printed p. 803](https://archive.org/details/cu31924032183760/page/n901/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Label Borders, 1878, printed p. 803](https://archive.org/details/eleventhbookofsp00mack/page/n715/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Label Borders, 1885, printed p. 804](https://archive.org/details/cu31924032183760/page/n903/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Label Borders, 1878, printed p. 804](https://archive.org/details/eleventhbookofsp00mack/page/n717/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Label Borders, 1885, printed p. 813](https://archive.org/details/cu31924032183760/page/n913/mode/1up) — Original United States printing, published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Label Borders, 1878, printed p. 813](https://archive.org/details/eleventhbookofsp00mack/page/n727/mode/1up) — Original United States printing, published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-label-borders-1885
python scripts/fontrevival.py sizecheck mackellar-label-borders-1885
python scripts/fontrevival.py check mackellar-label-borders-1885
python scripts/fontrevival.py glyph mackellar-label-borders-1885 uniE000
```
