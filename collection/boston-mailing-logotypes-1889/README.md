# Boston Mailing Logotypes 1889

Three-letter month logotypes for letterpress mailing and subscription lists.

![Historical scan beside the vector revival](specimens/preview.png)

**24 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonMailingLogotypes1889-Regular.otf) · [TTF](fonts/BostonMailingLogotypes1889-Regular.ttf) · [WOFF2](web/BostonMailingLogotypes1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-mailing-logotypes-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/boston-mailing-logotypes-1889/svg/boston-1889-p48-narrow-sans-em-jan.svg"
     alt="January (Jan), Narrow Sans Em" height="96">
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
    width: 0.961000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="January (Jan), Narrow Sans Em">
  <use href="collection/boston-mailing-logotypes-1889/web/icons.svg#boston-1889-p48-narrow-sans-em-jan"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/boston-mailing-logotypes-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p48-narrow-sans-em-jan" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>January (Jan), Narrow Sans Em</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
40 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry and Central Type Foundry

**Designer:** Central Type Foundry, credited on the 1892 specimen

**Observed:** 24 three-letter month abbreviations in complete sets. The Boston specimen records the early use, and the later Central and Boston impression confirms letter detail.

**Interpreted or new:** Common alignment within each set follows the capitals and baseline in the printed rows. Curve cleanup recovers the observed spacing. Faint registered hairlines in Mar, May, and Nov follow the paired display and dated impressions.

- [Specimen book from the Boston Type Foundry (1889), printing material price list, printed p. 48](https://archive.org/details/specimenbookfrom00unse/page/n54/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy digitized by the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Popular Designs for Artistic Printers (1892), Central and Boston Type Foundries, unnumbered leaf 149](https://archive.org/details/CentralBoston1892Specimen/page/n149/mode/1up) — 1892 United States publication in the public domain. University of Michigan copy digitized by Google, made available through HathiTrust and Circuitous Root. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-mailing-logotypes-1889
python scripts/fontrevival.py sizecheck boston-mailing-logotypes-1889
python scripts/fontrevival.py check boston-mailing-logotypes-1889
python scripts/fontrevival.py glyph boston-mailing-logotypes-1889 uniE000
```
