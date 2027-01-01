# Boston Ornaments 1889

Word ornaments, floral details, border components and corners from the Boston Type Foundry specimen of 1889.

![Historical scan beside the vector revival](specimens/preview.png)

**715 icon(s) · Version 1.021 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonOrnaments1889-Regular.otf) · [TTF](fonts/BostonOrnaments1889-Regular.ttf) · [WOFF2](web/BostonOrnaments1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-ornaments-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-ornaments-1889/svg/multitone/boston-1889-p258-word-1-1.svg"
     alt="Solid triangular terminal, left, 12 point" height="96">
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
    width: 0.941406em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Solid triangular terminal, left, 12 point">
  <use href="collection/boston-ornaments-1889/web/icons-multitone.svg#boston-1889-p258-word-1-1"></use>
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
<link rel="stylesheet" href="collection/boston-ornaments-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p258-word-1-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Solid triangular terminal, left, 12 point</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
32 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry; Central Type Foundry credited on the ornament plates

**Designer:** Individual designers and engravers unidentified

**Observed:** Individually catalogued historical impressions from the 1889 Boston specimen; see each icon and source/inventory.json for subjects, pages, specimen numbers, crop evidence and review status. The Series G arrow terminals on page 259 also surround SPURNED and COMFORTS on page 379 of the American Type Founders Company Desk Book of 1898.

**Interpreted or new:** No new pictorial content. Thresholding, documented crop cleanup, cubic curve fitting and font-unit rounding interpret the scanned impressions. Names, search tags, Private Use assignments, scale and bearings are new project work. Paper, catalogue numbers and prices are excluded. Multi-tone companions separate observed ink strengths into three disjoint vector regions at default opacities 1, 0.55 and 0.25; these are modern interpretations, not evidence of separately printed inks. The monochrome fastener outlines use fitted circles and straight edges. Their fine gaps are approximate. The right corner of No. 78 reflects the stronger MacKellar impression of the left corner. The two Boston prints establish the orientation of each piece. Use both Boston impressions for the small flowers, coils, loops, striped leaves and crossed rules on pages 269 and 270. Single-ink outlines follow the original margins and turns. Very small hatching and the weights of hairlines are approximate. For four corner pairs on pages 269 and 270 the larger Chicago electrotypes clarify fine leaf openings and terminals. Retain the Boston arrangement of the dotted stems on No. 106. The original impressions supply all three tone layers. For the plain and dotted rules, level strokes of averaged weight replace broken edges. The little wave pieces follow a common pitch. The widths of faint strokes, small dots and the end of the quarter turn are approximate. The two dashes on Boston page 270 numbered 58 and 72 use measured curves from the 1892 MacKellar specimen. The three tone layers indicate areas of strong, medium and faint ink. Both hands share a square grid. The diagonal cuts reverse with the leaves. The monochrome silhouette combines the main strokes, fine curves and hatch lines. The three tones distinguish these elements in that order. Keep five decimal places at the shared edges before CFF conversion. The open areas between the strokes remain transparent. The two Series G pairs have level stems. The three dots and the gap beside the upright follow the opposing hands in the Boston and Victoria settings.

- [Specimen book from the Boston type foundry (1889), printed p. 258; PDF page 266, Internet Archive leaf 266](https://archive.org/details/specimenbookfrom00unse/page/258/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 259; PDF page 267, Internet Archive leaf 267](https://archive.org/details/specimenbookfrom00unse/page/259/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 260; PDF page 268, Internet Archive leaf 268](https://archive.org/details/specimenbookfrom00unse/page/260/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 261; PDF page 269, Internet Archive leaf 269](https://archive.org/details/specimenbookfrom00unse/page/261/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 262; PDF page 270, Internet Archive leaf 270](https://archive.org/details/specimenbookfrom00unse/page/262/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 263; PDF page 271, Internet Archive leaf 271](https://archive.org/details/specimenbookfrom00unse/page/263/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 269; PDF page 277, Internet Archive leaf 277](https://archive.org/details/specimenbookfrom00unse/page/269/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 270; PDF page 278, Internet Archive leaf 278](https://archive.org/details/specimenbookfrom00unse/page/270/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 264; PDF page 272, Internet Archive leaf 272](https://archive.org/details/specimenbookfrom00unse/page/264/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 265; PDF page 273, Internet Archive leaf 273](https://archive.org/details/specimenbookfrom00unse/page/265/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 266; PDF page 274, Internet Archive leaf 274](https://archive.org/details/specimenbookfrom00unse/page/266/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 267; PDF page 275, Internet Archive leaf 275](https://archive.org/details/specimenbookfrom00unse/page/267/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 268; PDF page 276, Internet Archive leaf 276](https://archive.org/details/specimenbookfrom00unse/page/268/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Boston Type Foundry specimen (1889), Santa Claus border, printed p. 205, PDF p. 211, archive leaf 211.](https://archive.org/details/specimenbookfrom00unse/page/n211/mode/1up) — 1889 United States publication, public domain by age. Original JP2 of the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Lindsay Type Foundry specimen (1890), Pica borders, unnumbered PDF p. 203, archive leaf 203](https://archive.org/details/specimenofprinti00lind/page/n203/mode/1up) — 1890 United States publication, public domain by age. Original Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Lindsay Type Foundry specimen (1890), ornamental corners, unnumbered PDF p. 205, archive leaf 205](https://archive.org/details/specimenofprinti00lind/page/n205/mode/1up) — 1890 United States publication, public domain by age. Original Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
- [Popular Designs for Artistic Printers (1892), Combination Ornaments Series K, unnumbered archive leaf 158](https://babel.hathitrust.org/cgi/pt?id=mdp.39015063770823&seq=159) — 1892 United States publication in the public domain. University of Michigan copy digitized by Google via HathiTrust. [Rights basis](https://hdl.handle.net/2027/mdp.39015063770823).
- [Latest and Standard Faces in Type, printed p. 15](https://archive.org/details/lateststandardfa00ryan/page/n21/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [American Type Founders, Specimens of Type. Part 28, PDF p. 2, printed folio 609](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=2) — Historical American Type Founders publication from 1896 in the US public domain. Native image preserved from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders, Central Floriated Border, 1896, printed folio 672](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=1) — Historical American Type Founders specimen in the U.S. public domain. Native CircuitousRoot scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Pacific Coast Blue Book, 1896, p. 549](https://archive.org/details/pacificcoastblue00amerrich/page/n553/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 145](https://archive.org/details/pacificcoastblue00amerrich/page/n149/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [MacKellar, Smiths & Jordan, 1892, Brass Braces and Ornamental Dashes, p. 21](https://archive.org/details/specimensofprint00mackrich/page/n23/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [MacKellar, Smiths & Jordan, 1885, Brass Braces and Ornamental Dashes, p. 34](https://archive.org/details/cu31924032183760/page/n39/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, Brass Braces and Ornamental Dashes, p. 34](https://archive.org/details/eleventhbookofsp00mack/page/n33/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, p. 593. Corners.](https://archive.org/details/cu31924032183760/page/n661/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, p. 593. Corners.](https://archive.org/details/eleventhbookofsp00mack/page/n531/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 195](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=195) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n116](https://archive.org/details/fifteenthbookofs00cincrich/page/n116/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n126](https://archive.org/details/newspecimenbook00palmrich/page/n126/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n155](https://archive.org/details/thirdrevisedspec00palmrich/page/n155/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n132](https://archive.org/details/newspecimenbook00palmrich/page/n132/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n189](https://archive.org/details/thirdrevisedspec00palmrich/page/n189/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n234](https://archive.org/details/thirdrevisedspec00palmrich/page/n234/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 419, printed page 411.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=419) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 471, printed page 461.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=471) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 470, printed page 460.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=470) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 474, printed page 464.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=474) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 497, printed page 487.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=497) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 499, printed page 489.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=499) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 498, printed page 488.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=498) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n93, printed page 78](https://archive.org/details/eleventhbookofsp00mack/page/n93/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [American Type Founders Company, Desk Book, New York Public Library copy, 1898, archive n392, printed page 379](https://archive.org/details/ATF1898DeskBook/page/n392/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/ATF1898DeskBook).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-ornaments-1889
python scripts/fontrevival.py sizecheck boston-ornaments-1889
python scripts/fontrevival.py check boston-ornaments-1889
python scripts/fontrevival.py glyph boston-ornaments-1889 uniE000
```
