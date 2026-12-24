# Boston Display Ornaments 1889

Word pieces, setting dividers, floral terminals and joining ornaments printed alongside the display faces in the Boston Type Foundry specimen of 1889.

![Historical scan beside the vector revival](specimens/preview.png)

**61 icon(s) · Version 1.005 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonDisplayOrnaments1889-Regular.otf) · [TTF](fonts/BostonDisplayOrnaments1889-Regular.ttf) · [WOFF2](web/BostonDisplayOrnaments1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-display-ornaments-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-display-ornaments-1889/svg/boston-1889-leaf9-kismet-introduction-left-end.svg"
     alt="Crossed ring with paired curls and three dots" height="96">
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
    width: 0.859375em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Crossed ring with paired curls and three dots">
  <use href="collection/boston-display-ornaments-1889/web/icons.svg#boston-1889-leaf9-kismet-introduction-left-end"></use>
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
<link rel="stylesheet" href="collection/boston-display-ornaments-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-leaf9-kismet-introduction-left-end" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Crossed ring with paired curls and three dots</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
96 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry, with Dickinson, Union and Cleveland specimens

**Designer:** Ornament designers uncredited in the consulted specimen

**Observed:** 61 distinct source ornaments with native locators and identified foundries. The collection includes independent terminal and divider impressions from Boston’s type settings. The Madisonian setting on page 81 shows the hooked dash twice. The Philadelphia specimen of 1876 shows it in two sizes.

**Interpreted or new:** Source contours use reviewed ink thresholds, native crop areas and uniform scaling. Recorded speck cleanup excludes neighbouring sorts. Fitting the parts individually makes the collection usable as a set of display ornaments. The profile of the Madisonian dash follows the larger impression after Fourth of July Oration. The fine terminal is fitted to the curve shared by the Philadelphia and Boston examples.

- [Boston Type Foundry specimen (1889), Introduction set in the Kismet face sold by Boston Type Foundry; unnumbered introduction, PDF p. 9, archive leaf 9](https://archive.org/details/specimenbookfrom00unse/page/n9/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Our Type Bodies; printed p. 5, PDF p. 11, archive leaf 11](https://archive.org/details/specimenbookfrom00unse/page/n11/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Jupiter; printed p. 107, PDF p. 113, archive leaf 113](https://archive.org/details/specimenbookfrom00unse/page/n113/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Rococo; printed p. 110, PDF p. 116, archive leaf 116](https://archive.org/details/specimenbookfrom00unse/page/n116/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Epitaph; printed p. 172, PDF p. 178, archive leaf 178](https://archive.org/details/specimenbookfrom00unse/page/n178/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Rogers; printed p. 177, PDF p. 183, archive leaf 183](https://archive.org/details/specimenbookfrom00unse/page/n183/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Teniers and London; printed p. 179, PDF p. 185, archive leaf 185](https://archive.org/details/specimenbookfrom00unse/page/n185/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Hogarth; printed p. 183, PDF p. 189, archive leaf 189](https://archive.org/details/specimenbookfrom00unse/page/n189/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Victoria; printed p. 186, PDF p. 192, archive leaf 192](https://archive.org/details/specimenbookfrom00unse/page/n192/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Atlanta; printed p. 187, PDF p. 193, archive leaf 193](https://archive.org/details/specimenbookfrom00unse/page/n193/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Mystic and Magnet; printed p. 199, PDF p. 205, archive leaf 205](https://archive.org/details/specimenbookfrom00unse/page/n205/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Templar; printed p. 200, PDF p. 206, archive leaf 206](https://archive.org/details/specimenbookfrom00unse/page/n206/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Century and Kismet; printed p. 202, PDF p. 208, archive leaf 208](https://archive.org/details/specimenbookfrom00unse/page/n208/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Harper and Morning Glory; printed p. 203, PDF p. 209, archive leaf 209](https://archive.org/details/specimenbookfrom00unse/page/n209/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Scribner and Owl-Type; printed p. 206, PDF p. 212, archive leaf 212](https://archive.org/details/specimenbookfrom00unse/page/n212/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Sectional; printed p. 208, PDF p. 214, archive leaf 214](https://archive.org/details/specimenbookfrom00unse/page/n214/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Renaissant and Colonial; printed p. 278, PDF p. 286, archive leaf 286](https://archive.org/details/specimenbookfrom00unse/page/n286/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Aesthetic, Gladiate and Moxon; printed p. 279, PDF p. 287, archive leaf 287](https://archive.org/details/specimenbookfrom00unse/page/n287/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Mother Hubbard and Karnac; printed p. 280, PDF p. 288, archive leaf 288](https://archive.org/details/specimenbookfrom00unse/page/n288/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Crusader and Elzevir Italic; printed p. 281, PDF p. 289, archive leaf 289](https://archive.org/details/specimenbookfrom00unse/page/n289/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Artistic, Priory Text and Norman Italic; printed p. 282, PDF p. 290, archive leaf 290](https://archive.org/details/specimenbookfrom00unse/page/n290/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Outing, Jagged and Manuscript; printed p. 283, PDF p. 291, archive leaf 291](https://archive.org/details/specimenbookfrom00unse/page/n291/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Foster Gothic, Palisade and Typographic Combination; printed p. 285, PDF p. 293, archive leaf 293](https://archive.org/details/specimenbookfrom00unse/page/n293/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Quaint Open and Quaint; printed p. 286, PDF p. 294, archive leaf 294](https://archive.org/details/specimenbookfrom00unse/page/n294/mode/1up) — 1889 United States publication, public domain by age. Native image from the Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Condensed Geometric, printed p. 156, PDF p. 162, archive leaf 162](https://archive.org/details/specimenbookfrom00unse/page/n162/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Erebus, printed p. 174, PDF p. 180, archive leaf 180](https://archive.org/details/specimenbookfrom00unse/page/n180/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Hades, printed p. 175, PDF p. 181, archive leaf 181](https://archive.org/details/specimenbookfrom00unse/page/n181/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Mural, printed p. 190, PDF p. 196, archive leaf 196](https://archive.org/details/specimenbookfrom00unse/page/n196/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Minden, printed p. 225, PDF p. 229, archive leaf 229](https://archive.org/details/specimenbookfrom00unse/page/n229/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Madisonian, printed p. 81, PDF p. 87, archive leaf 87](https://archive.org/details/specimenbookfrom00unse/page/n87/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [American Type Founders Company Collective Specimen Book (1896), Artistic No. 2, printed p. 316](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-206-artistic-no-2-series-dickinson-type-foundery-publicdomain.pdf) — United States specimen published in 1896, public domain by age. Original historical leaf in the CircuitousRoot Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book (1896), Aesthetic No. 2, printed p. 331](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-221-aesthetic-no-2-dickinson-type-foundery-publicdomain.pdf) — United States specimen published in 1896, public domain by age. Original historical leaf in the CircuitousRoot Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book (1896), Moxon, printed p. 345](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-227-the-jagged-series-and-the-moxon-series-dickinson-type-foundery-publicdomain.pdf) — United States specimen published in 1896, public domain by age. Original historical leaf in the CircuitousRoot Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n140](https://archive.org/details/newspecimenbook00palmrich/page/n140/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n43, printed page 38](https://archive.org/details/printershandyboo00mack/page/n43/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n85, printed page 73](https://archive.org/details/eleventhbookofsp00mack/page/n85/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n121, printed page 73](https://archive.org/details/cu31924032183760/page/n121/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-display-ornaments-1889
python scripts/fontrevival.py sizecheck boston-display-ornaments-1889
python scripts/fontrevival.py check boston-display-ornaments-1889
python scripts/fontrevival.py glyph boston-display-ornaments-1889 uniE000
```
