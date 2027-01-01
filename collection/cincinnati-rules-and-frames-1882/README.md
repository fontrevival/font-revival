# Cincinnati Rules and Frames 1882

Brass rules and clamped curves, oval and circular frames, and two wood-rule corners with white stars.

![Historical scan beside the vector revival](specimens/preview.png)

**9 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiRulesandFrames1882-Regular.otf) · [TTF](fonts/CincinnatiRulesandFrames1882-Regular.ttf) · [WOFF2](web/CincinnatiRulesandFrames1882-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-rules-and-frames-1882-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-rules-and-frames-1882/svg/cincinnati-1882-n123-brass-rule-12.svg"
     alt="Two broad rules with a fine line midway between" height="96">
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
<svg class="revival-cut" role="img" aria-label="Two broad rules with a fine line midway between">
  <use href="collection/cincinnati-rules-and-frames-1882/web/icons.svg#cincinnati-1882-n123-brass-rule-12"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-rules-and-frames-1882/web/icons.css">
<span class="fr-icon fr-cincinnati-1882-n123-brass-rule-12" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Two broad rules with a fine line midway between</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
182 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** Pages 88 and 89 compare the weights and arrangements of brass rules. Page 91 illustrates the curved pieces with their clamps. Page 92 shows ovals and circles. The corners on page 104 belong to Page’s Star Rule.

**Interpreted or new:** The ruled strips use uninterrupted spans of the original printing. Exclusions isolate the printed subjects from adjacent sizes and figures. The inventory gives the measured angles of the frames, corners, rules and bowed pair.

- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n122](https://archive.org/details/fifteenthbookofs00cincrich/page/n122/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n123](https://archive.org/details/fifteenthbookofs00cincrich/page/n123/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n125](https://archive.org/details/fifteenthbookofs00cincrich/page/n125/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n126](https://archive.org/details/fifteenthbookofs00cincrich/page/n126/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n138](https://archive.org/details/fifteenthbookofs00cincrich/page/n138/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-rules-and-frames-1882
python scripts/fontrevival.py sizecheck cincinnati-rules-and-frames-1882
python scripts/fontrevival.py check cincinnati-rules-and-frames-1882
python scripts/fontrevival.py glyph cincinnati-rules-and-frames-1882 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
