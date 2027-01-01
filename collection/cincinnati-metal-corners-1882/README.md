# Cincinnati Metal Corners 1882

Metal corners and centre pieces with ruled arms, penwork, interlaced bands, leaves and scrolls.

![Historical scan beside the vector revival](specimens/preview.png)

**52 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiMetalCorners1882-Regular.otf) · [TTF](fonts/CincinnatiMetalCorners1882-Regular.ttf) · [WOFF2](web/CincinnatiMetalCorners1882-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-metal-corners-1882-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-metal-corners-1882/svg/cincinnati-1882-n116-metal-corner-112.svg"
     alt="Slender crossed diamonds with ringed curls" height="96">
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
    width: 0.901000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Slender crossed diamonds with ringed curls">
  <use href="collection/cincinnati-metal-corners-1882/web/icons.svg#cincinnati-1882-n116-metal-corner-112"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-metal-corners-1882/web/icons.css">
<span class="fr-icon fr-cincinnati-1882-n116-metal-corner-112" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Slender crossed diamonds with ringed curls</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
112 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The Cincinnati Type Foundry lists the paired impressions on pages 83c and 83d. Nos. 159, 161 and 103 include separate centre pieces. Each of Nos. 109 and 157 shows four turns of a small corner.

**Interpreted or new:** These outlines follow the printed corners. Fine rule weights, open ends and small interruptions in the impression are retained. The inventory identifies the measured turns and the supporting impressions. Recover the stem and right cap of No. 62 and clarify the curl at its centre. See capped-ring.json for the impressions and original measurements. For No. 12 the other hand on page 83c and the related Chicago prints clarify two faint stems and the small loops at each end. The fine lines in the knot are approximate.

- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n116](https://archive.org/details/fifteenthbookofs00cincrich/page/n116/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n117](https://archive.org/details/fifteenthbookofs00cincrich/page/n117/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n219](https://archive.org/details/thirdrevisedspec00palmrich/page/n219/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 470, printed page 460.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=470) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 473, printed page 463.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=473) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-metal-corners-1882
python scripts/fontrevival.py sizecheck cincinnati-metal-corners-1882
python scripts/fontrevival.py check cincinnati-metal-corners-1882
python scripts/fontrevival.py glyph cincinnati-metal-corners-1882 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
