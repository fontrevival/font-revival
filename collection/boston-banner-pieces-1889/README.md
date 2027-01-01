# Boston Banner Pieces 1889

Ribbon connectors, plate ends and rules from the Boston Type Foundry's Legend and Motto specimens.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonBannerPieces1889-Regular.otf) · [TTF](fonts/BostonBannerPieces1889-Regular.ttf) · [WOFF2](web/BostonBannerPieces1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-banner-pieces-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/boston-banner-pieces-1889/svg/boston-1889-p169-banner-piece-02.svg"
     alt="Left scalloped plate end with vertical slot" height="96">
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
    width: 0.225000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Left scalloped plate end with vertical slot">
  <use href="collection/boston-banner-pieces-1889/web/icons.svg#boston-1889-p169-banner-piece-02"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/boston-banner-pieces-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p169-banner-piece-02" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Left scalloped plate end with vertical slot</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
48 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry

**Designer:** Boston Type Foundry

**Observed:** Independently numbered plate, scroll and rule sorts on printed pages 168–169. Four matching standalone terminals remain in Boston Ornaments 1889.

**Interpreted or new:** The two ruled edges share a common height. The engravings and their line-weight differences follow the surviving impressions, with paper tone and neighbouring letters removed.

- [Specimen book from the Boston Type Foundry (1889), printed p. 168, archive leaf 174](https://archive.org/details/specimenbookfrom00unse/page/n174/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 169, archive leaf 175](https://archive.org/details/specimenbookfrom00unse/page/n175/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-banner-pieces-1889
python scripts/fontrevival.py sizecheck boston-banner-pieces-1889
python scripts/fontrevival.py check boston-banner-pieces-1889
python scripts/fontrevival.py glyph boston-banner-pieces-1889 uniE000
```
