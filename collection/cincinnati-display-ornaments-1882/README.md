# Cincinnati Display Ornaments 1882

Four typographic flourishes, a card ornament and a wide brace from the Cincinnati Type Foundry.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiDisplayOrnaments1882-Regular.otf) · [TTF](fonts/CincinnatiDisplayOrnaments1882-Regular.ttf) · [WOFF2](web/CincinnatiDisplayOrnaments1882-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-display-ornaments-1882-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-display-ornaments-1882/svg/cincinnati-1882-n118-flourish-31.svg"
     alt="Crossed loops above two shallow curves" height="96">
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
<svg class="revival-cut" role="img" aria-label="Crossed loops above two shallow curves">
  <use href="collection/cincinnati-display-ornaments-1882/web/icons.svg#cincinnati-1882-n118-flourish-31"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-display-ornaments-1882/web/icons.css">
<span class="fr-icon fr-cincinnati-1882-n118-flourish-31" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Crossed loops above two shallow curves</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
124 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The two numbered series on pages 84 and 85 show the full loops and tapered lines. The card ornament on page 86 has a five-pointed star with rays above it. The brace appears in a table on page x.

**Interpreted or new:** A three-pixel stroke joins the two ends of a short interruption on the right loop of No. 75. The brace is levelled from its two horizontal stretches. The other contours follow the printing.

- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n16](https://archive.org/details/fifteenthbookofs00cincrich/page/n16/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n118](https://archive.org/details/fifteenthbookofs00cincrich/page/n118/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n119](https://archive.org/details/fifteenthbookofs00cincrich/page/n119/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n120](https://archive.org/details/fifteenthbookofs00cincrich/page/n120/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-display-ornaments-1882
python scripts/fontrevival.py sizecheck cincinnati-display-ornaments-1882
python scripts/fontrevival.py check cincinnati-display-ornaments-1882
python scripts/fontrevival.py glyph cincinnati-display-ornaments-1882 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
