# MacKellar Foundry Engravings 1885

Two engravings from the opening of the Philadelphia foundry’s revised Eleventh Book of Specimens.

![Historical scan beside the vector revival](specimens/preview.png)

**2 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarFoundryEngravings1885-Regular.otf) · [TTF](fonts/MacKellarFoundryEngravings1885-Regular.ttf) · [WOFF2](web/MacKellarFoundryEngravings1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-foundry-engravings-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-foundry-engravings-1885/svg/mackellar-1885-first-foundry-vignette.svg"
     alt="First vignette of the foundry" height="96">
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
    width: 1.157000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="First vignette of the foundry">
  <use href="collection/mackellar-foundry-engravings-1885/web/icons.svg#mackellar-1885-first-foundry-vignette"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-foundry-engravings-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-first-foundry-vignette" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>First vignette of the foundry</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
100 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engraving artists uncredited

**Observed:** The title page identifies the emblem as the first vignette of the foundry. The frontispiece shows the Johnson Type Foundry building, tradespeople and horse-drawn vehicles.

**Interpreted or new:** The outlines follow the two printed engravings. The frontispiece has been turned upright and its linework traced separately from the pale surrounding frame.

- [Eleventh Book of Specimens, revised 1885. Emblem beneath the title, archive n12](https://archive.org/details/cu31924032183760/page/n12/mode/1up) — United States book published in 1885. Original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, revised 1885. Frontispiece, archive n9](https://archive.org/details/cu31924032183760/page/n9/mode/1up) — United States book published in 1885. Original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, revised 1885. Front binding, archive n0](https://archive.org/details/cu31924032183760/page/n0/mode/1up) — United States book published in 1885. Original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-foundry-engravings-1885
python scripts/fontrevival.py sizecheck mackellar-foundry-engravings-1885
python scripts/fontrevival.py check mackellar-foundry-engravings-1885
python scripts/fontrevival.py glyph mackellar-foundry-engravings-1885 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
