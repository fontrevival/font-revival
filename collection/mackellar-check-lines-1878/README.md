# MacKellar Check Lines 1878

Individually engraved and numbered check line stock for nineteenth-century stationery.

![Historical scan beside the vector revival](specimens/preview.png)

**47 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCheckLines1878-Regular.otf) · [TTF](fonts/MacKellarCheckLines1878-Regular.ttf) · [WOFF2](web/MacKellarCheckLines1878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-check-lines-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-check-lines-1878/svg/mackellar-1878-p728-check-line-1.svg"
     alt="Script M with a slanted and unlooped lower exit" height="96">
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
<svg class="revival-cut" role="img" aria-label="Script M with a slanted and unlooped lower exit">
  <use href="collection/mackellar-check-lines-1878/web/icons.svg#mackellar-1878-p728-check-line-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-check-lines-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-p728-check-line-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Script M with a slanted and unlooped lower exit</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
86 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Excelsior Script by Alexander Kay. Original engravers uncredited.

**Observed:** The original MacKellar catalogue preserves complete individual showings of the included stock. The source inventory records the later impressions and order sizes identified in the existing library. The flourished initials of Excelsior Script appear in Nos. 74–76, 78, 80, 81, 83, 84 and 89. The Graphotype settings on page 52 show the designs of Check Lines Nos. 59, 60, 62 and 66. The Canon Dr also occurs on page 33 of the 1876 Handy Book.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock. The curves in the Excelsior lettering follow the 1878 impressions with faint crossings checked against the 1885 printing. Thin connections between surviving strokes are approximate. Fine strokes in four Graphotype signs follow the lighter impression on page 52 of the 1878 book, including the loop at the foot of Dr. The exact weight of faint segments is approximate.

- [MacKellar, Smiths & Jordan, 1878, p. 728, Check Lines.](https://archive.org/details/eleventhbookofsp00mack/page/n633/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 728, Check Lines.](https://archive.org/details/cu31924032183760/page/n813/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n49, printed page 52](https://archive.org/details/eleventhbookofsp00mack/page/n49/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n35, printed page 33](https://archive.org/details/printershandyboo00mack/page/n35/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n55, printed page 52](https://archive.org/details/cu31924032183760/page/n55/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-check-lines-1878
python scripts/fontrevival.py sizecheck mackellar-check-lines-1878
python scripts/fontrevival.py check mackellar-check-lines-1878
python scripts/fontrevival.py glyph mackellar-check-lines-1878 uniE001
```
