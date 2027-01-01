# Central Eccentric Ornaments 1892

Numbered word separators and curls printed with Central Type Foundry’s Eccentric capitals.

![Historical scan beside the vector revival](specimens/preview.png)

**5 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CentralEccentricOrnaments1892-Regular.otf) · [TTF](fonts/CentralEccentricOrnaments1892-Regular.ttf) · [WOFF2](web/CentralEccentricOrnaments1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/central-eccentric-ornaments-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/central-eccentric-ornaments-1892/svg/central-boston-1892-leaf125-eccentric-1-ring.svg"
     alt="Eccentric ring separator" height="96">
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
    width: 0.902344em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Eccentric ring separator">
  <use href="collection/central-eccentric-ornaments-1892/web/icons.svg#central-boston-1892-leaf125-eccentric-1-ring"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/central-eccentric-ornaments-1892/web/icons.css">
<span class="fr-icon fr-central-boston-1892-leaf125-eccentric-1-ring" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Eccentric ring separator</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
60 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Central Type Foundry

**Designer:** Unidentified in the historical specimen

**Observed:** Five designs from the Eccentric captioned stock. The additional plate witnesses include a turned second impression and three opposing shapes.

**Interpreted or new:** Native impressions supply the outlines. Digital margins and tracing cleanup retain the photographed open passages.

- [Popular Designs for Artistic Printers (1892), Eccentric specimen, unnumbered archive leaf 125](https://archive.org/details/CentralBoston1892Specimen/page/n125/mode/1up) — 1892 United States publication, public domain by age. University of Michigan copy digitized through HathiTrust and hosted by Internet Archive. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build central-eccentric-ornaments-1892
python scripts/fontrevival.py sizecheck central-eccentric-ornaments-1892
python scripts/fontrevival.py check central-eccentric-ornaments-1892
python scripts/fontrevival.py glyph central-eccentric-ornaments-1892 uniE000
```
