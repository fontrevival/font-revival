# Boston Supplementary Ornaments 1889

Ornamental border components, Foster ornaments, typographic charms and decorated rules from the Boston Type Foundry specimen’s 1889 supplement.

![Historical scan beside the vector revival](specimens/preview.png)

**230 icon(s) · Version 1.009 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonSupplementaryOrnaments1889-Regular.otf) · [TTF](fonts/BostonSupplementaryOrnaments1889-Regular.ttf) · [WOFF2](web/BostonSupplementaryOrnaments1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-supplementary-ornaments-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-supplementary-ornaments-1889/svg/multitone/boston-1889-p287-pica-201-repeat.svg"
     alt="Interlaced band with comb edges" height="96">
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
    width: 0.934570em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Interlaced band with comb edges">
  <use href="collection/boston-supplementary-ornaments-1889/web/icons-multitone.svg#boston-1889-p287-pica-201-repeat"></use>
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
<link rel="stylesheet" href="collection/boston-supplementary-ornaments-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p287-pica-201-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Interlaced band with comb edges</span>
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

**Foundry:** Boston Type Foundry specimen, featuring the Cincinnati and Union type foundries

**Designer:** Individual engravers unidentified in the specimen

**Observed:** 230 distinct complete ornaments selected from printed pages 287–295. Independent pieces, repeat cells and arranged specimens carry precise source locators.

**Interpreted or new:** No new decorative content. Exact crops, local paper and contrast correction, Potrace outlines and measured rigid rotation preserve the historical proportions. Modern advances and Private Use codes provide digital delivery. Three-tone artwork uses separations of the observed ink strength. Distinguish open, half-shaded and solid lozenges, restore the fine ring links and locate the detached shaded piece in the Boston specimen. The widths of the hairlines and small counters are approximate. Join the broken scallop and the inner hairline of a cusp. Square the stepped and hooked frets and distinguish the open and solid centres of their corners. Fine rules and small openings follow the clearer impressions. Stroke weights are approximate.

- [Boston Type Foundry Specimen Book (1889), Ornamental Pica Borders. Printed p. 287, PDF p. 295, archive leaf 295.](https://archive.org/details/specimenbookfrom00unse/page/n295/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Fancy Nonpareil Borders, first plate. Printed p. 288, PDF p. 296, archive leaf 296.](https://archive.org/details/specimenbookfrom00unse/page/n296/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Fancy Nonpareil Borders, second plate. Printed p. 289, PDF p. 297, archive leaf 297.](https://archive.org/details/specimenbookfrom00unse/page/n297/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Half-Nonpareil Borders. Printed p. 290, PDF p. 298, archive leaf 298.](https://archive.org/details/specimenbookfrom00unse/page/n298/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), New Ornamental Borders. Printed p. 291, PDF p. 299, archive leaf 299.](https://archive.org/details/specimenbookfrom00unse/page/n299/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Foster Ornaments. Printed p. 292, PDF p. 300, archive leaf 300.](https://archive.org/details/specimenbookfrom00unse/page/n300/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Astral Border, Amhaggar Ornaments and Star Ornaments No. 2. Printed p. 293, PDF p. 301, archive leaf 301.](https://archive.org/details/specimenbookfrom00unse/page/n301/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Borders and Ornaments. Printed p. 294, PDF p. 302, archive leaf 302.](https://archive.org/details/specimenbookfrom00unse/page/n302/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Boston Type Foundry Specimen Book (1889), Necessary Card Ornaments and Useful Typographic Charms. Printed p. 295, PDF p. 303, archive leaf 303.](https://archive.org/details/specimenbookfrom00unse/page/n303/mode/1up) — 1889 United States publication. The historical page is public domain by age. Native scan from the Library of Congress copy in the Internet Archive. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [Pacific Coast Blue Book, 1896, p. 619. Astral, Amhaggar and Star Ornaments No. 2.](https://archive.org/details/pacificcoastblue00amerrich/page/n623/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 567. Borders and Ornaments title.](https://archive.org/details/pacificcoastblue00amerrich/page/n571/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 572. Numbered Borders No. 213.](https://archive.org/details/pacificcoastblue00amerrich/page/n576/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n30](https://archive.org/details/fifteenthbookofs00cincrich/page/n30/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n120](https://archive.org/details/fifteenthbookofs00cincrich/page/n120/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 3, printed folio 682](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=3) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 4, printed folio 683](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=4) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 5, printed folio 684](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=5) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 6, printed folio 685](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=6) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Specimens of Type, 1896. Part 29, PDF p. 9, printed folio 688](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=9) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n110](https://archive.org/details/fifteenthbookofs00cincrich/page/n110/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n111](https://archive.org/details/fifteenthbookofs00cincrich/page/n111/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n114](https://archive.org/details/fifteenthbookofs00cincrich/page/n114/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [American Type Founders Company, Specimens of Type, 1896. Part 28, PDF p. 12, printed folio 619](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=12) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n112](https://archive.org/details/fifteenthbookofs00cincrich/page/n112/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, New Specimen Book, 1884, archive leaf n105](https://archive.org/details/newspecimenbook00palmrich/page/n105/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n190](https://archive.org/details/thirdrevisedspec00palmrich/page/n190/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n160](https://archive.org/details/thirdrevisedspec00palmrich/page/n160/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n87](https://archive.org/details/thirdrevisedspec00palmrich/page/n87/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n117](https://archive.org/details/thirdrevisedspec00palmrich/page/n117/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n83](https://archive.org/details/thirdrevisedspec00palmrich/page/n83/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n166](https://archive.org/details/thirdrevisedspec00palmrich/page/n166/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n191](https://archive.org/details/thirdrevisedspec00palmrich/page/n191/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n187](https://archive.org/details/thirdrevisedspec00palmrich/page/n187/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n239](https://archive.org/details/thirdrevisedspec00palmrich/page/n239/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n235](https://archive.org/details/thirdrevisedspec00palmrich/page/n235/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n31](https://archive.org/details/thirdrevisedspec00palmrich/page/n31/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n35](https://archive.org/details/thirdrevisedspec00palmrich/page/n35/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n13](https://archive.org/details/thirdrevisedspec00palmrich/page/n13/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n240](https://archive.org/details/thirdrevisedspec00palmrich/page/n240/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n221](https://archive.org/details/thirdrevisedspec00palmrich/page/n221/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n219](https://archive.org/details/thirdrevisedspec00palmrich/page/n219/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n218](https://archive.org/details/thirdrevisedspec00palmrich/page/n218/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n216](https://archive.org/details/thirdrevisedspec00palmrich/page/n216/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n215](https://archive.org/details/thirdrevisedspec00palmrich/page/n215/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 174, printed page 136.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=174) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 436, printed page 426.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=436) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 432, printed page 424.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=432) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 437, printed page 427.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=437) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 440, printed page 430.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=440) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 441, printed page 431.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=441) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 442, printed page 432.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=442) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-supplementary-ornaments-1889
python scripts/fontrevival.py sizecheck boston-supplementary-ornaments-1889
python scripts/fontrevival.py check boston-supplementary-ornaments-1889
python scripts/fontrevival.py glyph boston-supplementary-ornaments-1889 uniE000
```
