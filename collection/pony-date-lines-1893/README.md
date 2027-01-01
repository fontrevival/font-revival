# Pony Date Lines 1893

Seventeen printed place-and-date electrotypes from the Pony Specimen Book.

![Historical scan beside the vector revival](specimens/preview.png)

**17 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyDateLines1893-Regular.otf) · [TTF](fonts/PonyDateLines1893-Regular.ttf) · [WOFF2](web/PonyDateLines1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-date-lines-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/pony-date-lines-1893/svg/pony-1893-p386-date-line-a.svg"
     alt="Cedar Rapids, Iowa date line" height="96">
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
    width: 1.660000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Cedar Rapids, Iowa date line">
  <use href="collection/pony-date-lines-1893/web/icons.svg#pony-1893-p386-date-line-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/pony-date-lines-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p386-date-line-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Cedar Rapids, Iowa date line</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
365 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Unrecorded

**Observed:** Two adjoining plates print nine named styles on p.386 and eight on p.387. Dates end in 189. Styles P, R and S omit the dotted leader printed elsewhere.

**Interpreted or new:** Each outline follows the complete printed composition. Thresholds retain the attenuated script hairlines and original leader dots where shown.

- [Pony Specimen Book and Price List, printed p. 386](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA386) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 387](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA387) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-date-lines-1893
python scripts/fontrevival.py sizecheck pony-date-lines-1893
python scripts/fontrevival.py check pony-date-lines-1893
python scripts/fontrevival.py glyph pony-date-lines-1893 uniE000
```
