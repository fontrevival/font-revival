# Ryan Advertisement Ornaments 1894

Detached ornamental rules, title pieces and trade devices from equipment advertisements and the index.

![Historical scan beside the vector revival](specimens/preview.png)

**9 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanAdvertisementOrnaments1894-Regular.otf) · [TTF](fonts/RyanAdvertisementOrnaments1894-Regular.ttf) · [WOFF2](web/RyanAdvertisementOrnaments1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-advertisement-ornaments-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/ryan-advertisement-ornaments-1894/svg/ryan-1894-p419-inkoleum-trademark-advertisement.svg"
     alt="Inkoleum Trademark Advertisement" height="96">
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
    width: 1.455000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Inkoleum Trademark Advertisement">
  <use href="collection/ryan-advertisement-ornaments-1894/web/icons.svg#ryan-1894-p419-inkoleum-trademark-advertisement"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/ryan-advertisement-ornaments-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p419-inkoleum-trademark-advertisement" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Inkoleum Trademark Advertisement</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
44 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Historical engraver or manufacturer where identified

**Observed:** Registered ink impressions from complete original Library of Congress leaves.

**Interpreted or new:** Original outlines and proportions are preserved with local crop cleanup and black ink separation.

- [Latest and Standard Faces in Type, printed p. 419](https://archive.org/details/lateststandardfa00ryan/page/n325/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 420](https://archive.org/details/lateststandardfa00ryan/page/n326/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 429](https://archive.org/details/lateststandardfa00ryan/page/n335/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 437](https://archive.org/details/lateststandardfa00ryan/page/n343/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 438](https://archive.org/details/lateststandardfa00ryan/page/n344/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 445](https://archive.org/details/lateststandardfa00ryan/page/n351/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 447](https://archive.org/details/lateststandardfa00ryan/page/n353/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 459](https://archive.org/details/lateststandardfa00ryan/page/n365/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-advertisement-ornaments-1894
python scripts/fontrevival.py sizecheck ryan-advertisement-ornaments-1894
python scripts/fontrevival.py check ryan-advertisement-ornaments-1894
python scripts/fontrevival.py glyph ryan-advertisement-ornaments-1894 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
