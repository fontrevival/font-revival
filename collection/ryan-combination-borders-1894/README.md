# Ryan Combination Borders 1894

Ihlenburg’s 1889 Series 97 and 1890 Series 98 combination type ornaments, sold by Ryan in 1894.

![Historical scan beside the vector revival](specimens/preview.png)

**68 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanCombinationBorders1894-Regular.otf) · [TTF](fonts/RyanCombinationBorders1894-Regular.ttf) · [WOFF2](web/RyanCombinationBorders1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-combination-borders-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-combination-borders-1894/svg/ryan-1894-p360-series97-1-whole.svg"
     alt="Three parallel wave strokes" height="96">
```

An `<img>` has its own colour context: page CSS cannot recolour its internal
regions. For a decorative image beside a text label, use `alt=""` instead.

### Three-tone sprite — customise every tone

Copy `web/icons-multitone.svg` and use the following complete example on an
HTTP(S) page served from the same origin as the sprite. It draws dark primary ink
and two strengths of red. Each colour and opacity can be changed independently.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 0.834961em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Three parallel wave strokes">
  <use href="collection/ryan-combination-borders-1894/web/icons.svg#ryan-1894-p360-series97-1-whole"></use>
</svg>
```

Use the same secondary and tertiary colour and opacity for a two-tone appearance.
The defaults are primary 100%, secondary 55% and tertiary 25%; these are separate
vector regions, not a gradient. The tone assignments interpret the historical
impression. A transparent PNG of the default tones is also provided.

External SVG sprites can be blocked on `file://` pages. To customise tones on a
page opened from disk, open the individual SVG in a text editor, copy its complete
`<svg>…</svg>` markup into your HTML, and add `class="revival-cut"` to that SVG.
The same CSS above then applies to its inline paths. Keep its `viewBox` and paths.
The gallery itself uses inline SVG so its previews work directly from disk.

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts. Standard icon fonts show
the solid artwork; use the SVG examples above for three-tone artwork.

```html
<link rel="stylesheet" href="collection/ryan-combination-borders-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p360-series97-1-whole" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Three parallel wave strokes</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E3C0 and is recommended from
32 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore, Maryland

**Designer:** Herman Ihlenburg

**Observed:** Native stock impressions and folio-level source decisions are retained with the family. The original design years are 1889 and 1890.

**Interpreted or new:** The original edges were traced in one ink plane. Repeat positions, alternate witnesses and the original stock numbers are recorded in the inventory.

- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 360, archive leaf 266](https://archive.org/details/lateststandardfa00ryan/page/n266/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 361, archive leaf 267](https://archive.org/details/lateststandardfa00ryan/page/n267/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 362, archive leaf 268](https://archive.org/details/lateststandardfa00ryan/page/n268/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 363, archive leaf 269](https://archive.org/details/lateststandardfa00ryan/page/n269/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 364, archive leaf 270](https://archive.org/details/lateststandardfa00ryan/page/n270/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Herman Ihlenburg, Font of Combination Type Ornaments, U.S. design patent 18,884, January 29, 1889](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018884) — United States patent drawing in the public domain. [Rights basis](https://www.uspto.gov/terms-use-uspto-websites).
- [Herman Ihlenburg, Combination Type Border, U.S. design patent 19,659, February 18, 1890](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D019659) — United States patent drawing in the public domain. [Rights basis](https://www.uspto.gov/terms-use-uspto-websites).
- [American Type Founders, Specimens of Type, 1896, printed folio 665](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=50) — Historical ATF specimen printed in 1896, U.S. public domain. CircuitousRoot scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Specimens of printing types, 1892, printed folio 446](https://archive.org/details/specimensofprint00mackrich/page/n374/mode/1up) — Historical MacKellar, Smiths & Jordan specimen, printed in 1892, U.S. public domain. Original native JP2 decoded losslessly to a chart crop. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [American Type Founders, Specimens of Type, 1896, printed folio 666](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=51) — Historical ATF specimen printed in 1896, U.S. public domain. CircuitousRoot scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Specimens of printing types, 1892, printed folio 451](https://archive.org/details/specimensofprint00mackrich/page/n379/mode/1up) — Historical MacKellar, Smiths & Jordan specimen, printed in 1892, U.S. public domain. Original native JP2 decoded losslessly to a chart crop. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [American Type Founders, Specimens of Type, 1896, printed folio 667](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=52) — Historical ATF specimen printed in 1896, U.S. public domain. CircuitousRoot scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Specimens of printing types, 1892, printed folio 452](https://archive.org/details/specimensofprint00mackrich/page/n380/mode/1up) — Historical MacKellar, Smiths & Jordan specimen, printed in 1892, U.S. public domain. Original native JP2 decoded losslessly to a chart crop. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [American Type Founders, Specimens of Type, 1896, printed folio 668](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=53) — Historical ATF specimen printed in 1896, U.S. public domain. CircuitousRoot scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Specimens of printing types, 1892, printed folio 453](https://archive.org/details/specimensofprint00mackrich/page/n381/mode/1up) — Historical MacKellar, Smiths & Jordan specimen, printed in 1892, U.S. public domain. Original native JP2 decoded losslessly to a chart crop. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-combination-borders-1894
python scripts/fontrevival.py sizecheck ryan-combination-borders-1894
python scripts/fontrevival.py check ryan-combination-borders-1894
python scripts/fontrevival.py glyph ryan-combination-borders-1894 uniE3C0
```
