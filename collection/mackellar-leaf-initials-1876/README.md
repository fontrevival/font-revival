# MacKellar Leaf Initials 1876

Twelve slim, shaded initials with small diamonds in their uprights and a different trail of foliage around each letter.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarLeafInitials1876-Regular.otf) · [TTF](fonts/MacKellarLeafInitials1876-Regular.ttf) · [WOFF2](web/MacKellarLeafInitials1876-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-leaf-initials-1876-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-leaf-initials-1876/svg/mackellar-1876-series-20-initial-a.svg"
     alt="Leaf and diamond initial A" height="96">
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
    width: 0.656667em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Leaf and diamond initial A">
  <use href="collection/mackellar-leaf-initials-1876/web/icons.svg#mackellar-1876-series-20-initial-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-leaf-initials-1876/web/icons.css">
<span class="fr-icon fr-mackellar-1876-series-20-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Leaf and diamond initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
92 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** The Handy Book shows A to L on page 343. The Eleventh Books stop at H and the Compact Book shows A and B. I and J are distinct in the 1876 impression.

**Interpreted or new:** Each contour is redrawn by hand. Pale leaf tips, crossings and shadow joins are interpreted from the surviving marks. Margins are modern.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n387, printed page 479](https://archive.org/details/specimensofprint00mackrich/page/n387/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n829, printed page 745](https://archive.org/details/cu31924032183760/page/n829/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n519, printed page 343](https://archive.org/details/printershandyboo00mack/page/n519/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n649, printed page 745](https://archive.org/details/eleventhbookofsp00mack/page/n649/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-leaf-initials-1876
python scripts/fontrevival.py sizecheck mackellar-leaf-initials-1876
python scripts/fontrevival.py check mackellar-leaf-initials-1876
python scripts/fontrevival.py glyph mackellar-leaf-initials-1876 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
