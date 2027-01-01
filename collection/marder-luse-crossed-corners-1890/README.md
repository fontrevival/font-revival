# Marder Luse Crossed Corners 1890

Metal corners with crossed rules, pierced caps, lilies, dots and a spray of three fan-shaped flowers.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseCrossedCorners1890-Regular.otf) · [TTF](fonts/MarderLuseCrossedCorners1890-Regular.ttf) · [WOFF2](web/MarderLuseCrossedCorners1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-crossed-corners-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/marder-luse-crossed-corners-1890/svg/marder-luse-1890-p470-metal-corner-285.svg"
     alt="Three pointed sprays with round stops" height="96">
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
    width: 0.917969em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Three pointed sprays with round stops">
  <use href="collection/marder-luse-crossed-corners-1890/web/icons.svg#marder-luse-1890-p470-metal-corner-285"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/marder-luse-crossed-corners-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-1890-p470-metal-corner-285" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Three pointed sprays with round stops</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
115 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Historical engravers uncredited

**Observed:** The Chicago type foundry shows these corners twice, facing each other. The fine strokes of No. 375 meet in a small cross. No. 434 appears with Rule 279 between its two impressions.

**Interpreted or new:** Use the two hands to recover openings where ink has spread. Set the straight rules at right angles and fit circles to the printed wheels. The narrow slots and tips of the sprays are approximate.

- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 470, printed page 460.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=470) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 471, printed page 461.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=471) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 472, printed page 462.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=472) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-crossed-corners-1890
python scripts/fontrevival.py sizecheck marder-luse-crossed-corners-1890
python scripts/fontrevival.py check marder-luse-crossed-corners-1890
python scripts/fontrevival.py glyph marder-luse-crossed-corners-1890 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
