# Barnhart Piece Accents 1893

Seven independently cast accent components from the Barnhart Pony.

![Historical scan beside the vector revival](specimens/preview.png)

**7 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BarnhartPieceAccents1893-Regular.otf) · [TTF](fonts/BarnhartPieceAccents1893-Regular.ttf) · [WOFF2](web/BarnhartPieceAccents1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/barnhart-piece-accents-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/barnhart-piece-accents-1893/svg/bbs-pony-1893-accent-grave.svg"
     alt="Broad grave wedge" height="96">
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
    width: 0.856445em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Broad grave wedge">
  <use href="collection/barnhart-piece-accents-1893/web/icons.svg#bbs-pony-1893-accent-grave"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/barnhart-piece-accents-1893/web/icons.css">
<span class="fr-icon fr-bbs-pony-1893-accent-grave" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Broad grave wedge</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
24 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Barnhart Brothers & Spindler

**Designer:** Unidentified in the historical specimen

**Observed:** The broad acute and grave wedges, paired round and square dots, waved tilde, upward circumflex and steep caron are all visible in the 1893–94 Pony. The later numbered proof preserves their cleaner impressions.

**Interpreted or new:** These reusable accent tools follow the cleaner matching casts with measured threshold cleanup. The two pairs of dots have even baselines and regularized round or square outlines. Separate scale variants share one drawing of each selected shape.

- [Pony Specimen Book and Price List (1893–4), printed p. 9, Piece Accents](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA9&focus=viewport) — Printed in the United States before 1931 and in the public domain. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Specimen Book No. 9** ([1907]), printed p. 742 / PDF page 784, Piece Accents](https://archive.org/details/bookoftypespecim00barnrich/page/742/mode/1up) — Printed in the United States before 1931 and in the public domain. [Rights basis](https://archive.org/metadata/bookoftypespecim00barnrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build barnhart-piece-accents-1893
python scripts/fontrevival.py sizecheck barnhart-piece-accents-1893
python scripts/fontrevival.py check barnhart-piece-accents-1893
python scripts/fontrevival.py glyph barnhart-piece-accents-1893 uniE000
```
