# Marder Luse Jobbing Ornaments 1890

A crescent, two small ornaments on stalks, two footprints and the ends, centre and extension of an angled brace.

![Historical scan beside the vector revival](specimens/preview.png)

**9 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseJobbingOrnaments1890-Regular.otf) · [TTF](fonts/MarderLuseJobbingOrnaments1890-Regular.ttf) · [WOFF2](web/MarderLuseJobbingOrnaments1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-jobbing-ornaments-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/marder-luse-jobbing-ornaments-1890/svg/marder-luse-1890-p413-crescent.svg"
     alt="Solid crescent opening to the upper right" height="96">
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
    width: 0.487793em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Solid crescent opening to the upper right">
  <use href="collection/marder-luse-jobbing-ornaments-1890/web/icons.svg#marder-luse-1890-p413-crescent"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/marder-luse-jobbing-ornaments-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-1890-p413-crescent" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Solid crescent opening to the upper right</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
62 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Historical engravers uncredited

**Observed:** The Chicago specimen shows paired crescents and two small stalked ornaments on page 405. The prints of bare feet occur in three sizes on page 408. The left and right prints have different engraved shading. The straight-sided braces on page 409 have a narrow peak and two angled ends.

**Interpreted or new:** Draw the solid ornaments and footprints in the coordinates of their individual crops. Combine the interrupted lines of shading into continuous strokes along each sole. Their number and spacing are approximate. Fit the four parts of the brace to a common rule.

- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 413, printed page 405.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=413) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 416, printed page 408.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=416) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 417, printed page 409.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=417) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-jobbing-ornaments-1890
python scripts/fontrevival.py sizecheck marder-luse-jobbing-ornaments-1890
python scripts/fontrevival.py check marder-luse-jobbing-ornaments-1890
python scripts/fontrevival.py glyph marder-luse-jobbing-ornaments-1890 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
