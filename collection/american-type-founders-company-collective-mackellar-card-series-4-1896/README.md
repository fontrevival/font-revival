# American Type Founders Company Collective MacKellar Card Series 4 1896

Card Ornaments Series 4 from MacKellar, Smiths & Jordan. Oak sprigs, birds, emblems and portraits first patented in 1883 appear together on page 632 of the American Type Founders Company specimen of 1896.

![Historical scan beside the vector revival](specimens/preview.png)

**21 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CollectiveMackellarCardSeries41896-Regular.otf) · [TTF](fonts/CollectiveMackellarCardSeries41896-Regular.ttf) · [WOFF2](web/CollectiveMackellarCardSeries41896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-mackellar-card-series-4-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-collective-mackellar-card-series-4-1896/svg/american-type-founders-company-collective-1896-p632-cards4-1.svg"
     alt="Small oak leaf with a recurved stem" height="96">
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
    width: 0.814453em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Small oak leaf with a recurved stem">
  <use href="collection/american-type-founders-company-collective-mackellar-card-series-4-1896/web/icons.svg#american-type-founders-company-collective-1896-p632-cards4-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-collective-mackellar-card-series-4-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-p632-cards4-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Small oak leaf with a recurved stem</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
104 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan Foundry, Philadelphia

**Designer:** Herman Ihlenburg

**Observed:** Herman Ihlenburg assigned the design for 21 type ornaments to MacKellar, Smiths & Jordan on the sheet of 29 May 1883. The 1885 and 1892 books print the individual pieces and composed examples. The later Philadelphia impression preserves the engraving of the faces, feathers, scrolls and names in the medallion.

**Interpreted or new:** The drawings follow the 1892 camera image after correction for the lean of the printed rules. Faint stems, smoke and hatching are interpreted from the impressions. The names, categories, scale, bearings and Private Use positions are editorial. The sheet does not identify the sitter in No. 20.

- [American Type Founders Company, Specimens of Type, 1896, part 28, PDF page 25, printed page 632](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=25) — United States specimen of 1896. Public domain by age. This page reproduces the original printing in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n351, printed page 423](https://archive.org/details/specimensofprint00mackrich/page/n351/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n689, printed page 605f](https://archive.org/details/cu31924032183760/page/n689/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [United States Design Patent D013951, drawing sheet, Herman Ihlenburg](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013951) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013951).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-mackellar-card-series-4-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-mackellar-card-series-4-1896
python scripts/fontrevival.py check american-type-founders-company-collective-mackellar-card-series-4-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-mackellar-card-series-4-1896 uniE001
```
