# American Type Founders Company Collective Front Matter Ornaments 1896

Original American Type Founders frontispiece medals, foliate tailpieces and small dividers.

![Historical scan beside the vector revival](specimens/preview.png)

**11 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CollectiveFrontMatterOrnaments1896-Regular.otf) · [TTF](fonts/CollectiveFrontMatterOrnaments1896-Regular.ttf) · [WOFF2](web/CollectiveFrontMatterOrnaments1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-front-matter-ornaments-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-collective-front-matter-ornaments-1896/svg/multitone/american-type-founders-company-collective-1896-front-medal-obverse.svg"
     alt="World’s Columbian Exposition award medal, Columbus obverse" height="96">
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
    width: 0.814453em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="World’s Columbian Exposition award medal, Columbus obverse">
  <use href="collection/american-type-founders-company-collective-front-matter-ornaments-1896/web/icons-multitone.svg#american-type-founders-company-collective-1896-front-medal-obverse"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-collective-front-matter-ornaments-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-front-medal-obverse" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>World’s Columbian Exposition award medal, Columbus obverse</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
200 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company, Philadelphia

**Designer:** Individual designers uncredited

**Observed:** The specimen reproduces both medal faces in halftone and sets smaller ornaments beside the preliminary tables and type.

**Interpreted or new:** The relief artwork uses three native image tone bands. Exact native crop and PDF hashes accompany each drawing.

- [American Type Founders, 1896, original front matter PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=2) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=2) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=2) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=2) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=2) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 3](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=3) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 7, printed i](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=7) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 7, printed i](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=7) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 9, printed iii](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=9) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 11, printed v](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=11) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, 1896, original front matter PDF page 31, printed xxv](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=31) — Historical American Type Founders print published in 1896 and in the US public domain. Lossless crop of the public Garland facsimile scan. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 793, part 33 PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-33-head-and-tail-pieces-and-card-scrolls-publicdomain.pdf#page=2) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company Collective Specimen Book, printed p. 794, part 33 PDF page 3](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-33-head-and-tail-pieces-and-card-scrolls-publicdomain.pdf#page=3) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, p. 757](https://archive.org/details/cu31924032183760/page/n845/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, p. 754](https://archive.org/details/cu31924032183760/page/n839/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-front-matter-ornaments-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-front-matter-ornaments-1896
python scripts/fontrevival.py check american-type-founders-company-collective-front-matter-ornaments-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-front-matter-ornaments-1896 uniE001
```
