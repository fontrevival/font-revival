# Cincinnati Frame Ornaments 1882

Small joints and terminals, two flourishes, an open lattice and a slotted stud from composed specimen frames.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiFrameOrnaments1882-Regular.otf) · [TTF](fonts/CincinnatiFrameOrnaments1882-Regular.ttf) · [WOFF2](web/CincinnatiFrameOrnaments1882-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-frame-ornaments-1882-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-frame-ornaments-1882/svg/cincinnati-1882-n109-display-diamond.svg"
     alt="Open hanging diamond at a crossed joint" height="96">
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
    width: 0.901500em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Open hanging diamond at a crossed joint">
  <use href="collection/cincinnati-frame-ornaments-1882/web/icons.svg#cincinnati-1882-n109-display-diamond"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-frame-ornaments-1882/web/icons.css">
<span class="fr-icon fr-cincinnati-1882-n109-display-diamond" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Open hanging diamond at a crossed joint</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
69 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** A diamond hangs in the middle of the scallops on page 79. On page 83b the two scrolls frame the lettering of Cincinnati, and the small open lattice surrounds Rules.

**Interpreted or new:** The contours follow the separate printed devices. Four short portions of a second impression complete the open lattice. No complete typeset frame has been duplicated.

- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n109](https://archive.org/details/fifteenthbookofs00cincrich/page/n109/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n115](https://archive.org/details/fifteenthbookofs00cincrich/page/n115/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-frame-ornaments-1882
python scripts/fontrevival.py sizecheck cincinnati-frame-ornaments-1882
python scripts/fontrevival.py check cincinnati-frame-ornaments-1882
python scripts/fontrevival.py glyph cincinnati-frame-ornaments-1882 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
