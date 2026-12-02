# American Type Founders Company Electrotyped Newspaper Headings 1896

Thirty-nine newspaper masthead designs in roman, small-capital, ornamental and blackletter settings, each sold as an electrotype.

![Historical scan beside the vector revival](specimens/preview.png)

**39 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/ElectrotypedNewspaperHeadings1896-Regular.otf) · [TTF](fonts/ElectrotypedNewspaperHeadings1896-Regular.ttf) · [WOFF2](web/ElectrotypedNewspaperHeadings1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-electrotyped-newspaper-headings-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-electrotyped-newspaper-headings-1896/svg/american-type-founders-company-1896-p584-heading-31.svg"
     alt="Boston Globe" height="96">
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
<svg class="revival-cut" role="img" aria-label="Boston Globe">
  <use href="collection/american-type-founders-company-electrotyped-newspaper-headings-1896/web/icons.svg#american-type-founders-company-1896-p584-heading-31"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-electrotyped-newspaper-headings-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p584-heading-31" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Boston Globe</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
320 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company, Philadelphia collective specimen

**Designer:** Individual lettering artists uncredited in the catalogue

**Observed:** Printed pages 584–589 advertise styles 31–69 in separately numbered settings. Each digital character contains the complete historic title, including its cast spacing and flourishes.

**Interpreted or new:** Each electrotype receives digital margins. Source crops and measured rotations preserve the original proportions and lettering.

- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 584, historical part 25, PDF page 1.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=1) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 585, historical part 25, PDF page 2.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=2) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 586, historical part 25, PDF page 3.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=3) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 587, historical part 25, PDF page 4.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=4) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 588, historical part 25, PDF page 5.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=5) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Electrotyped Newspaper Headings, printed p. 589, historical part 25, PDF page 6.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-25-electrotyped-newspaper-headings-publicdomain.pdf#page=6) — United States foundry publication of 1896, public domain by age. Native historical page image of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-electrotyped-newspaper-headings-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-electrotyped-newspaper-headings-1896
python scripts/fontrevival.py check american-type-founders-company-electrotyped-newspaper-headings-1896
python scripts/fontrevival.py glyph american-type-founders-company-electrotyped-newspaper-headings-1896 uniE000
```
