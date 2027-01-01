# Pony Newspaper Headings 1893

Numbered newspaper-heading electrotypes in roman and blackletter from the Pony specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**11 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyNewspaperHeadings1893-Regular.otf) · [TTF](fonts/PonyNewspaperHeadings1893-Regular.ttf) · [WOFF2](web/PonyNewspaperHeadings1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-newspaper-headings-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/pony-newspaper-headings-1893/svg/pony-1893-p380-heading-87.svg"
     alt="Rainy Lake" height="96">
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
    width: 1.945000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Rainy Lake">
  <use href="collection/pony-newspaper-headings-1893/web/icons.svg#pony-1893-p380-heading-87"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/pony-newspaper-headings-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p380-heading-87" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Rainy Lake</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
160 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Unrecorded

**Observed:** The foundry advertised newspaper headings as electrotypes and offered custom headings by word count. Each complete lettered composition preserves a numbered design and its full setting.

**Interpreted or new:** Quarter-turn reading orientation, outline cleanup, scale and spacing are editorial. The original letterforms, composition, shading strokes and final marks remain visible.

- [Pony Specimen Book and Price List, printed p. 380](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA380) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy, barcode 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 381](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA381) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy, barcode 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 382](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA382) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy, barcode 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 383](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA383) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy, barcode 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 384](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA384) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy, barcode 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-newspaper-headings-1893
python scripts/fontrevival.py sizecheck pony-newspaper-headings-1893
python scripts/fontrevival.py check pony-newspaper-headings-1893
python scripts/fontrevival.py glyph pony-newspaper-headings-1893 uniE000
```
