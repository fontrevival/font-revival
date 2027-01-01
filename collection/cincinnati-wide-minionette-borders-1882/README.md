# Cincinnati Wide Minionette Borders 1882

Broad ornamental bands, corners and square blocks with scrolls, engraved leaves, palmettes and interlocking angles.

![Historical scan beside the vector revival](specimens/preview.png)

**35 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiWideMinionetteBorders1882-Regular.otf) · [TTF](fonts/CincinnatiWideMinionetteBorders1882-Regular.ttf) · [WOFF2](web/CincinnatiWideMinionetteBorders1882-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-wide-minionette-borders-1882-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-wide-minionette-borders-1882/svg/cincinnati-1882-n107-border-tm-16-repeat.svg"
     alt="Open ring between two rounded bars" height="96">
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
<svg class="revival-cut" role="img" aria-label="Open ring between two rounded bars">
  <use href="collection/cincinnati-wide-minionette-borders-1882/web/icons.svg#cincinnati-1882-n107-border-tm-16-repeat"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-wide-minionette-borders-1882/web/icons.css">
<span class="fr-icon fr-cincinnati-1882-n107-border-tm-16-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Open ring between two rounded bars</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
88 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The Cincinnati Type Foundry printed Two-Line Minionette borders on pages 77 and 78, followed by the Three-Line and Four-Line series on page 78. The display on page 79 shows how several turns and contrasting bands were assembled.

**Interpreted or new:** The repeats are measured along the original inked rows. The corners come from the same sheets and the separate display. No. 15 retains both the outlined form and the tint. Light shading and local interruptions follow the source impression.

- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n107](https://archive.org/details/fifteenthbookofs00cincrich/page/n107/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n108](https://archive.org/details/fifteenthbookofs00cincrich/page/n108/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n109](https://archive.org/details/fifteenthbookofs00cincrich/page/n109/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-wide-minionette-borders-1882
python scripts/fontrevival.py sizecheck cincinnati-wide-minionette-borders-1882
python scripts/fontrevival.py check cincinnati-wide-minionette-borders-1882
python scripts/fontrevival.py glyph cincinnati-wide-minionette-borders-1882 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
