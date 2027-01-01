# American Type Founders Company Patterned Brass Rules 1896

Eight patterned brass-rule profiles from the Philadelphia stock in the 1896 Collective.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyPatternedBrassRules1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyPatternedBrassRules1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyPatternedBrassRules1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-patterned-brass-rules-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-collective-patterned-brass-rules-1896/svg/american-type-founders-company-collective-1896-p12-brass-rule-472.svg"
     alt="Inclined dashes in a waved rule" height="96">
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
<svg class="revival-cut" role="img" aria-label="Inclined dashes in a waved rule">
  <use href="collection/american-type-founders-company-collective-patterned-brass-rules-1896/web/icons.svg#american-type-founders-company-collective-1896-p12-brass-rule-472"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-collective-patterned-brass-rules-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-p12-brass-rule-472" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Inclined dashes in a waved rule</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
170 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan Foundry, Philadelphia

**Designer:** Individual designers uncredited

**Observed:** The stock numbers match the original 1892 Brass Rules printing and the 1896 reprint.

**Interpreted or new:** The runs retain the observed numbers of marks and the original advances. Repeated profiles are averaged to level the rails, restore the teeth and maintain clear spaces between the individual bars. The exact rounding of worn tips and the turns of the small waves are approximate.

- [MacKellar, Smiths & Jordan 1892, printed folio 19, Brass Rules](https://archive.org/details/specimensofprint00mackrich/page/n21/mode/1up) — Original 1892 printing in the United States public domain. Native Internet Archive JP2. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [American Type Founders, 1896, part 3 PDF 6, printed folio 12, Specimens of Brass Rules](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-03-furniture-rule-music-greek-hebrew-publicdomain.pdf#page=6) — Original 1896 American specimen in the US public domain. Native CircuitousRoot scan leaf. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 498, printed page 488.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=498) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-patterned-brass-rules-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-patterned-brass-rules-1896
python scripts/fontrevival.py check american-type-founders-company-collective-patterned-brass-rules-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-patterned-brass-rules-1896 uniE001
```
