# Ryan Printers Borders 1894

Central, Stellar, Ipsen, Nonpareil, Pica, Penstroke and other independently recoverable ornament stock.

![Historical scan beside the vector revival](specimens/preview.png)

**161 icon(s) · Version 1.008 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanPrintersBorders1894-Regular.otf) · [TTF](fonts/RyanPrintersBorders1894-Regular.ttf) · [WOFF2](web/RyanPrintersBorders1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-printers-borders-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-printers-borders-1894/svg/ryan-1894-p358-twelve-point-58-repeat.svg"
     alt="Star rosettes with diamond centres" height="96">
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
<svg class="revival-cut" role="img" aria-label="Star rosettes with diamond centres">
  <use href="collection/ryan-printers-borders-1894/web/icons.svg#ryan-1894-p358-twelve-point-58-repeat"></use>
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
<link rel="stylesheet" href="collection/ryan-printers-borders-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p358-twelve-point-58-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Star rosettes with diamond centres</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E240 and is recommended from
48 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore, Maryland

**Designer:** Historical designers uncredited

**Observed:** Native stock impressions and folio-level source decisions are retained with the family.

**Interpreted or new:** The original edges were traced in one ink plane. Repeat positions, alternate witnesses and the original stock numbers are recorded in the inventory. Redraw five repeating waves and three corners from the numbered Chicago borders. Make the five wave strips meet at their ends. Stroke widths follow the long runs of the same sorts. Restore the single piece, four-unit strip and corner of Nonpareil No. 29. Identify the short piece by its two leaves and round beads. Fine rules and small openings follow the clearer impressions. Stroke weights are approximate.

- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 358, archive leaf 264](https://archive.org/details/lateststandardfa00ryan/page/n264/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 359, archive leaf 265](https://archive.org/details/lateststandardfa00ryan/page/n265/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 365, archive leaf 271](https://archive.org/details/lateststandardfa00ryan/page/n271/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 366, archive leaf 272](https://archive.org/details/lateststandardfa00ryan/page/n272/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 367, archive leaf 273](https://archive.org/details/lateststandardfa00ryan/page/n273/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 368, archive leaf 274](https://archive.org/details/lateststandardfa00ryan/page/n274/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 369, archive leaf 275](https://archive.org/details/lateststandardfa00ryan/page/n275/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 370, archive leaf 276](https://archive.org/details/lateststandardfa00ryan/page/n276/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 371, archive leaf 277](https://archive.org/details/lateststandardfa00ryan/page/n277/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Boston Type Foundry Specimen Book (1889), Half-Nonpareil Borders. Printed p. 290, PDF p. 298, archive leaf 298.](https://archive.org/details/specimenbookfrom00unse/page/n298/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [American Type Founders, Specimens of Type. Part 28, PDF p. 3, printed folio 610](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=3) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, Specimens of Type. Part 28, PDF p. 4, printed folio 611](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=4) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Pacific Coast Blue Book, 1896, p. 621. Unique Borders.](https://archive.org/details/pacificcoastblue00amerrich/page/n625/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 5, printed folio 684](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=5) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n110](https://archive.org/details/fifteenthbookofs00cincrich/page/n110/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n111](https://archive.org/details/fifteenthbookofs00cincrich/page/n111/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n222](https://archive.org/details/thirdrevisedspec00palmrich/page/n222/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n225](https://archive.org/details/thirdrevisedspec00palmrich/page/n225/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n224](https://archive.org/details/thirdrevisedspec00palmrich/page/n224/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 79, printed page 73.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=79) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 80, printed page 74.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=80) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 432, printed page 424.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=432) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 434, printed page 424.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=434) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 433, printed page 425.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=433) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 435, printed page 425.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=435) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 438, printed page 428.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=438) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 439, printed page 429.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=439) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-printers-borders-1894
python scripts/fontrevival.py sizecheck ryan-printers-borders-1894
python scripts/fontrevival.py check ryan-printers-borders-1894
python scripts/fontrevival.py glyph ryan-printers-borders-1894 uniE240
```
