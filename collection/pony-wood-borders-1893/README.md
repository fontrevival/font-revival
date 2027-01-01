# Pony Wood Borders 1893

Nine wooden border motifs, two star rules and two plain wood rail layouts from the Pony specimen, with comparisons from Palmer & Rey and Marder, Luse & Co.

![Historical scan beside the vector revival](specimens/preview.png)

**13 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyWoodBorders1893-Regular.otf) · [TTF](fonts/PonyWoodBorders1893-Regular.ttf) · [WOFF2](web/PonyWoodBorders1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-wood-borders-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/pony-wood-borders-1893/svg/pony-1893-p397-star-rule-26.svg"
     alt="Two-rail large Star Rule, No. 26" height="96">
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
    width: 0.732000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Two-rail large Star Rule, No. 26">
  <use href="collection/pony-wood-borders-1893/web/icons.svg#pony-1893-p397-star-rule-26"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/pony-wood-borders-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p397-star-rule-26" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Two-rail large Star Rule, No. 26</span>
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

**Foundry:** Great Western Type Foundry, Kansas City

**Designer:** Unrecorded

**Observed:** The reader plates document numbered printed strips. Measurements identify one complete repeating period of each distinct motif. Three repeats also surround Holly Wood Type settings in the 1887 Palmer & Rey book. The 1890 Chicago guide on page 530 shows seven consecutive stars in each of Nos. 23 and 24. Its Border No. 47 shows a round dot between shouldered blocks.

**Interpreted or new:** The digital repeat cells use a shared height. The measured repeat spans the full advance. Straighten detached rails to the bands measured on the aligned scan. Recover the points of the two star rules from the longer runs. Use the intervals above and below each dot to estimate the shoulders of the block. The original angles of the stars and all three advances are retained.

- [Pony Specimen Book and Price List, printed p. 397](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA397) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List, printed p. 398](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA398) — United States publication, 1893–1894, public domain. NYPL Robinson-Pforzheimer copy 33433006348530, digitized by Google. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n292](https://archive.org/details/thirdrevisedspec00palmrich/page/n292/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n293](https://archive.org/details/thirdrevisedspec00palmrich/page/n293/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n294](https://archive.org/details/thirdrevisedspec00palmrich/page/n294/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 540, printed page 530.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=540) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-wood-borders-1893
python scripts/fontrevival.py sizecheck pony-wood-borders-1893
python scripts/fontrevival.py check pony-wood-borders-1893
python scripts/fontrevival.py glyph pony-wood-borders-1893 uniE000
```
