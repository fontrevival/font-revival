# Lindsay Brass Dashes 1890

Distinct cast brass dashes from the Lindsay Type Foundry’s 1890 specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**7 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/LindsayBrassDashes1890-Regular.otf) · [TTF](fonts/LindsayBrassDashes1890-Regular.ttf) · [WOFF2](web/LindsayBrassDashes1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/lindsay-brass-dashes-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/lindsay-brass-dashes-1890/svg/lindsay-1890-leaf7-dash-004.svg"
     alt="Outward-pointing double wedges and central bead" height="96">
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
    width: 0.927734em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Outward-pointing double wedges and central bead">
  <use href="collection/lindsay-brass-dashes-1890/web/icons.svg#lindsay-1890-leaf7-dash-004"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/lindsay-brass-dashes-1890/web/icons.css">
<span class="fr-icon fr-lindsay-1890-leaf7-dash-004" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Outward-pointing double wedges and central bead</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
256 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Lindsay Type Foundry

**Designer:** Lindsay Type Foundry

**Observed:** Seven independent motifs from the complete 42-impression brass dash plate. The inventory also identifies rule stock from the companion plate.

**Interpreted or new:** Slight scan angles are corrected using the outer rails. The recipes identify two detached paper flecks near the rule endpoints.

- [Lindsay Type Foundry specimen (1890), Brass Dashes, unnumbered PDF p. 7](https://archive.org/details/specimenofprinti00lind/page/n7/mode/1up) — 1890 United States publication, public domain by age. Library of Congress original scan. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay Type Foundry specimen (1890), Brass Rules, unnumbered PDF p. 5](https://archive.org/details/specimenofprinti00lind/page/n5/mode/1up) — 1890 United States publication, public domain by age. Library of Congress original scan. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build lindsay-brass-dashes-1890
python scripts/fontrevival.py sizecheck lindsay-brass-dashes-1890
python scripts/fontrevival.py check lindsay-brass-dashes-1890
python scripts/fontrevival.py glyph lindsay-brass-dashes-1890 uniE000
```
