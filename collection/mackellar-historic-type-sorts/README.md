# MacKellar, Smiths & Jordan Historic Type Sorts

Individually witnessed letters, figures and signs from historical display type.

![Historical scan beside the vector revival](specimens/preview.png)

**7 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MackellarHistoricTypeSorts-Regular.otf) · [TTF](fonts/MackellarHistoricTypeSorts-Regular.ttf) · [WOFF2](web/MackellarHistoricTypeSorts-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-historic-type-sorts-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-historic-type-sorts/svg/historic-sort-filigree-1878-capital-c.svg"
     alt="Filigree Initials capital C" height="96">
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
    width: 0.688000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Filigree Initials capital C">
  <use href="collection/mackellar-historic-type-sorts/web/icons.svg#historic-sort-filigree-1878-capital-c"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-historic-type-sorts/web/icons.css">
<span class="fr-icon fr-historic-sort-filigree-1878-capital-c" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Filigree Initials capital C</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
80 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Herman Ihlenburg

**Observed:** Each design retains a traceable native impression. Individual foundry styles remain visible in the icon catalogue.

**Interpreted or new:** The artwork retains the historical contours recovered from the documented witnesses. Uniform scaling and Private Use mapping prepare the isolated shapes for digital icon use.

- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, original Filigree specimen, printed page 420, archive leaf 547](https://archive.org/details/cu31924032183760/page/n547/mode/1up) — Public domain specimen published in the United States in 1885. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, index to cuts, archive leaf 15](https://archive.org/details/cu31924032183760/page/n15/mode/1up) — Public domain specimen published in the United States in 1885. [Rights basis](https://archive.org/details/cu31924032183760).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types (Philadelphia, 1892), Filigree, printed p. 337, archive leaf 285.](https://archive.org/details/specimensofprint00mackrich/page/n285/mode/1up) — United States publication of 1892, public domain by age. Native scan of the University of California library copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n85](https://archive.org/details/fifteenthbookofs00cincrich/page/n85/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-historic-type-sorts
python scripts/fontrevival.py sizecheck mackellar-historic-type-sorts
python scripts/fontrevival.py check mackellar-historic-type-sorts
python scripts/fontrevival.py glyph mackellar-historic-type-sorts uniE000
```
