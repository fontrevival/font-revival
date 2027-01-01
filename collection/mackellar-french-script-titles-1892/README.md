# MacKellar French Script Titles 1892

Two titles in French Script with the small letters raised alongside a looped capital M.

![Historical scan beside the vector revival](specimens/preview.png)

**2 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarFrenchScriptTitles1892-Regular.otf) · [TTF](fonts/MacKellarFrenchScriptTitles1892-Regular.ttf) · [WOFF2](web/MacKellarFrenchScriptTitles1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-french-script-titles-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-french-script-titles-1892/svg/mackellar-1892-p32-french-script-mrs.svg"
     alt="French Script Mrs" height="96">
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
    width: 1.420000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="French Script Mrs">
  <use href="collection/mackellar-french-script-titles-1892/web/icons.svg#mackellar-1892-p32-french-script-mrs"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-french-script-titles-1892/web/icons.css">
<span class="fr-icon fr-mackellar-1892-p32-french-script-mrs" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>French Script Mrs</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
83 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** Mrs precedes Legerdemain in the 14-point showing on printed page 32. Miss precedes Illaqueate in the 18-point setting on the next page. Neither title has a full stop.

**Interpreted or new:** The loops, rising hairlines and raised letters are redrawn from the title samples. Other impressions of M guide the connections. Both s forms in Miss share a curve fitted to the two printed sizes.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n34, printed page 32](https://archive.org/details/specimensofprint00mackrich/page/n34/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n35, printed page 33](https://archive.org/details/specimensofprint00mackrich/page/n35/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n36, printed page 34](https://archive.org/details/specimensofprint00mackrich/page/n36/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-french-script-titles-1892
python scripts/fontrevival.py sizecheck mackellar-french-script-titles-1892
python scripts/fontrevival.py check mackellar-french-script-titles-1892
python scripts/fontrevival.py glyph mackellar-french-script-titles-1892 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
