# American Type Founders Company Collective MacKellar Card Series 2 1896

Numbered Card Ornaments Series 2 from the 1896 American Type Founders Company Collective specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**28 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CollectiveMackellarCardSeries21896-Regular.otf) · [TTF](fonts/CollectiveMackellarCardSeries21896-Regular.ttf) · [WOFF2](web/CollectiveMackellarCardSeries21896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-mackellar-card-series-2-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-collective-mackellar-card-series-2-1896/svg/american-type-founders-company-collective-1896-p630-cards2-1.svg"
     alt="Small square tile with four triangular bevels" height="96">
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
<svg class="revival-cut" role="img" aria-label="Small square tile with four triangular bevels">
  <use href="collection/american-type-founders-company-collective-mackellar-card-series-2-1896/web/icons.svg#american-type-founders-company-collective-1896-p630-cards2-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-collective-mackellar-card-series-2-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-p630-cards2-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Small square tile with four triangular bevels</span>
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

**Designer:** Individual designers uncredited

**Observed:** The plate attributes the original stock to the MacKellar, Smiths & Jordan Foundry, Philadelphia.

**Interpreted or new:** The strongest isolated impressions define the individual contours. Additional arrangements and the native comparison are documented in the plate inventory.

- [American Type Founders, Specimens of Type. Part 28, PDF p. 23, printed folio 630](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=23) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n97](https://archive.org/details/newspecimenbook00palmrich/page/n97/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n196](https://archive.org/details/thirdrevisedspec00palmrich/page/n196/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n14](https://archive.org/details/newspecimenbook00palmrich/page/n14/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n98](https://archive.org/details/newspecimenbook00palmrich/page/n98/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n197](https://archive.org/details/thirdrevisedspec00palmrich/page/n197/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n109](https://archive.org/details/newspecimenbook00palmrich/page/n109/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-mackellar-card-series-2-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-mackellar-card-series-2-1896
python scripts/fontrevival.py check american-type-founders-company-collective-mackellar-card-series-2-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-mackellar-card-series-2-1896 uniE001
```
