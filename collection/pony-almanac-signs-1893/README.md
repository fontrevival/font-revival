# Pony Pictorial Almanac Signs 1893

Pictorial zodiac signs, moon faces and miscellaneous jobbing symbols from the Pony specimen, with earlier MacKellar impressions of the full twelve-figure zodiac.

![Historical scan beside the vector revival](specimens/preview.png)

**19 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyAlmanacSigns1893-Regular.otf) · [TTF](fonts/PonyAlmanacSigns1893-Regular.ttf) · [WOFF2](web/PonyAlmanacSigns1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-almanac-signs-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/pony-almanac-signs-1893/svg/pony-1893-p359-no-misc-8pt-20.svg"
     alt="Eight-point small domed emblem" height="96">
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
    width: 0.802734em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Eight-point small domed emblem">
  <use href="collection/pony-almanac-signs-1893/web/icons.svg#pony-1893-p359-no-misc-8pt-20"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/pony-almanac-signs-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p359-no-misc-8pt-20" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Eight-point small domed emblem</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
64 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Great Western Type Foundry, Barnhart Brothers & Spindler

**Designer:** Unidentified in the historical specimen

**Observed:** The original Pony plate shows twelve zodiac figures and repeats four of the larger moon faces. The 1892 and 1896 cases give an independent clear impression of each figure, including Virgo and Scorpio. The first two animals change printed positions between the Pony and MacKellar lists.

**Interpreted or new:** The historical impressions supply the outlines and proportions. Digital tracing sets margins and smooths sampling edges.

- [Pony Specimen Book and Price List (1893–1894), printed p. 359, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA359) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types, Philadelphia, 1892, Astronomical and Planetary Signs, printed p. 473, archive leaf 385.](https://archive.org/details/specimensofprint00mackrich/page/n385/mode/1up) — United States publication of 1892, public domain by age. Original University of California library copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [American Type Founders Company, Philadelphia, Specimens of Type (1896), Almanac Signs, printed p. 593, historical part 26, PDF page 4.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-26-symbols-publicdomain.pdf#page=4) — United States publication of 1896, public domain by age. Historical page in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-almanac-signs-1893
python scripts/fontrevival.py sizecheck pony-almanac-signs-1893
python scripts/fontrevival.py check pony-almanac-signs-1893
python scripts/fontrevival.py glyph pony-almanac-signs-1893 uniE000
```
