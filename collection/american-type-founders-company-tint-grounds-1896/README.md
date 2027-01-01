# American Type Founders Company Tint Grounds 1896

Print tint fields from the numbered Patterns of Tint Grounds plate.

![Historical scan beside the vector revival](specimens/preview.png)

**18 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyTintGrounds1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyTintGrounds1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyTintGrounds1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-tint-grounds-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-tint-grounds-1896/svg/american-type-founders-company-1896-p733-tint-01.svg"
     alt="Nested optical contours" height="96">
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
    width: 1.420000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Nested optical contours">
  <use href="collection/american-type-founders-company-tint-grounds-1896/web/icons.svg#american-type-founders-company-1896-p733-tint-01"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-tint-grounds-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p733-tint-01" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Nested optical contours</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
200 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan Foundry, American Type Founders Company

**Designer:** Historical engravers where identified

**Observed:** Complete printed rectangles with distinct ruling, lattice, woven or foliage designs.

**Interpreted or new:** Four measured edges square each historical swatch. Monochrome vectors retain the visible line spacing and original proportions.

- [American Type Founders Company Collective Specimen Book, printed p. 733, part 31 PDF page 6](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-31-cuts-and-logotypes-publicdomain.pdf#page=6) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, printed p. 723](https://archive.org/details/eleventhbookofsp00mack/page/n625/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-tint-grounds-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-tint-grounds-1896
python scripts/fontrevival.py check american-type-founders-company-tint-grounds-1896
python scripts/fontrevival.py glyph american-type-founders-company-tint-grounds-1896 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
