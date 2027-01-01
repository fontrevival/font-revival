# MacKellar Compact Script Signs 1892

Ten commercial signs, raised endings and abbreviations in the narrow Compact Script.

![Historical scan beside the vector revival](specimens/preview.png)

**10 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCompactScriptSigns1892-Regular.otf) · [TTF](fonts/MacKellarCompactScriptSigns1892-Regular.ttf) · [WOFF2](web/MacKellarCompactScriptSigns1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-compact-script-signs-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-compact-script-signs-1892/svg/mackellar-1892-compact-script-per.svg"
     alt="Looped per sign" height="96">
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
    width: 0.643000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Looped per sign">
  <use href="collection/mackellar-compact-script-signs-1892/web/icons.svg#mackellar-1892-compact-script-per"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-compact-script-signs-1892/web/icons.css">
<span class="fr-icon fr-mackellar-1892-compact-script-per" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Looped per sign</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
74 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** The 1892 English and Script No. 2 settings appear under Compact Script in the index. The signs and endings appear on printed page 48. The smaller complete Mr and Mrs are on page 61 of the 1885 specimen.

**Interpreted or new:** The thin lines and thicker strokes are drawn from the repeated settings. The complete Mc and separate raised endings supply missing strokes in the smaller Mr and Mrs. The right stroke of r continues across a gap in the later impression.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n50, printed page 48](https://archive.org/details/specimensofprint00mackrich/page/n50/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Scripts, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n85, printed page 61](https://archive.org/details/cu31924032183760/page/n85/mode/1up) — United States publication of 1885. Public domain by age. Cornell University copy. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-compact-script-signs-1892
python scripts/fontrevival.py sizecheck mackellar-compact-script-signs-1892
python scripts/fontrevival.py check mackellar-compact-script-signs-1892
python scripts/fontrevival.py glyph mackellar-compact-script-signs-1892 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
