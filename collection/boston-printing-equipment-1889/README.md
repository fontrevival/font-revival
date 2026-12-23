# Boston Printing Equipment 1889

Engraved composing equipment, pressroom tools, printing presses and bindery machinery from the Boston Type Foundry’s 1889 price list.

![Historical scan beside the vector revival](specimens/preview.png)

**207 icon(s) · Version 1.004 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonPrintingEquipment1889-Regular.otf) · [TTF](fonts/BostonPrintingEquipment1889-Regular.ttf) · [WOFF2](web/BostonPrintingEquipment1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download all web bundle parts](#web-bundle-parts), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-printing-equipment-1889/svg/multitone/boston-1889-p10-equipment-01.svg"
     alt="News upper type case" height="96">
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
    width: 1.380000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="News upper type case">
  <use href="collection/boston-printing-equipment-1889/web/icons-multitone.svg#boston-1889-p10-equipment-01"></use>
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
<link rel="stylesheet" href="collection/boston-printing-equipment-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p10-equipment-01" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>News upper type case</span>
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

**Foundry:** Boston Type Foundry

**Designer:** Historical illustrators and engravers credited where signed in the Boston specimen

**Observed:** 207 illustrations drawn from the printing equipment price list on printed pages 10–48, with complete native context, source labels and registered ink tones.

**Interpreted or new:** The artwork retains the historical drawings and original proportions. Paper tone, surrounding catalogue text and isolated scan debris are excluded. The solid and three-tone drawings interpret the recorded ink.

- [Specimen book from the Boston Type Foundry (1889), printed p. 10, archive leaf 16](https://archive.org/details/specimenbookfrom00unse/page/n16/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 11, archive leaf 17](https://archive.org/details/specimenbookfrom00unse/page/n17/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 12, archive leaf 18](https://archive.org/details/specimenbookfrom00unse/page/n18/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 13, archive leaf 19](https://archive.org/details/specimenbookfrom00unse/page/n19/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 14, archive leaf 20](https://archive.org/details/specimenbookfrom00unse/page/n20/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 15, archive leaf 21](https://archive.org/details/specimenbookfrom00unse/page/n21/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 16, archive leaf 22](https://archive.org/details/specimenbookfrom00unse/page/n22/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 17, archive leaf 23](https://archive.org/details/specimenbookfrom00unse/page/n23/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 18, archive leaf 24](https://archive.org/details/specimenbookfrom00unse/page/n24/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 19, archive leaf 25](https://archive.org/details/specimenbookfrom00unse/page/n25/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 20, archive leaf 26](https://archive.org/details/specimenbookfrom00unse/page/n26/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 21, archive leaf 27](https://archive.org/details/specimenbookfrom00unse/page/n27/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 22, archive leaf 28](https://archive.org/details/specimenbookfrom00unse/page/n28/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 23, archive leaf 29](https://archive.org/details/specimenbookfrom00unse/page/n29/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 24, archive leaf 30](https://archive.org/details/specimenbookfrom00unse/page/n30/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 25, archive leaf 31](https://archive.org/details/specimenbookfrom00unse/page/n31/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 26, archive leaf 32](https://archive.org/details/specimenbookfrom00unse/page/n32/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 27, archive leaf 33](https://archive.org/details/specimenbookfrom00unse/page/n33/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 28, archive leaf 34](https://archive.org/details/specimenbookfrom00unse/page/n34/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 29, archive leaf 35](https://archive.org/details/specimenbookfrom00unse/page/n35/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 30, archive leaf 36](https://archive.org/details/specimenbookfrom00unse/page/n36/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 31, archive leaf 37](https://archive.org/details/specimenbookfrom00unse/page/n37/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 32, archive leaf 38](https://archive.org/details/specimenbookfrom00unse/page/n38/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 33, archive leaf 39](https://archive.org/details/specimenbookfrom00unse/page/n39/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 34, archive leaf 40](https://archive.org/details/specimenbookfrom00unse/page/n40/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 35, archive leaf 41](https://archive.org/details/specimenbookfrom00unse/page/n41/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 36, archive leaf 42](https://archive.org/details/specimenbookfrom00unse/page/n42/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 37, archive leaf 43](https://archive.org/details/specimenbookfrom00unse/page/n43/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 38, archive leaf 44](https://archive.org/details/specimenbookfrom00unse/page/n44/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 39, archive leaf 45](https://archive.org/details/specimenbookfrom00unse/page/n45/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 40, archive leaf 46](https://archive.org/details/specimenbookfrom00unse/page/n46/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 41, archive leaf 47](https://archive.org/details/specimenbookfrom00unse/page/n47/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 42, archive leaf 48](https://archive.org/details/specimenbookfrom00unse/page/n48/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 43, archive leaf 49](https://archive.org/details/specimenbookfrom00unse/page/n49/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 44, archive leaf 50](https://archive.org/details/specimenbookfrom00unse/page/n50/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 45, archive leaf 51](https://archive.org/details/specimenbookfrom00unse/page/n51/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 46, archive leaf 52](https://archive.org/details/specimenbookfrom00unse/page/n52/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 47, archive leaf 53](https://archive.org/details/specimenbookfrom00unse/page/n53/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 48, archive leaf 54](https://archive.org/details/specimenbookfrom00unse/page/n54/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n29](https://archive.org/details/fifteenthbookofs00cincrich/page/n29/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n192](https://archive.org/details/fifteenthbookofs00cincrich/page/n192/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n193](https://archive.org/details/fifteenthbookofs00cincrich/page/n193/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n199](https://archive.org/details/fifteenthbookofs00cincrich/page/n199/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n200](https://archive.org/details/fifteenthbookofs00cincrich/page/n200/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n300](https://archive.org/details/thirdrevisedspec00palmrich/page/n300/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n302](https://archive.org/details/thirdrevisedspec00palmrich/page/n302/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n305](https://archive.org/details/thirdrevisedspec00palmrich/page/n305/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n313](https://archive.org/details/thirdrevisedspec00palmrich/page/n313/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n314](https://archive.org/details/thirdrevisedspec00palmrich/page/n314/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n319](https://archive.org/details/thirdrevisedspec00palmrich/page/n319/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n330](https://archive.org/details/thirdrevisedspec00palmrich/page/n330/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n334](https://archive.org/details/thirdrevisedspec00palmrich/page/n334/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n341](https://archive.org/details/thirdrevisedspec00palmrich/page/n341/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 28, Google PDF page 29, image 188, printed page xxii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=28) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 33, Google PDF page 34, image 235, printed page xxvii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=33) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 33, Google PDF page 34, image 236, printed page xxvii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=33) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 33, Google PDF page 34, image 239, printed page xxvii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=33) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 34, Google PDF page 35, image 246, printed page xxviii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=34) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 34, Google PDF page 35, image 247, printed page xxviii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=34) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 34, Google PDF page 35, image 253, printed page xxviii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=34) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 34, Google PDF page 35, image 254, printed page xxviii.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=34) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 37, Google PDF page 38, image 287, printed page xxxi.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=37) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 52, printed page 46.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=52) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 54, printed page 48.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=54) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 56, printed page 50.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=56) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 100, printed page 94.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=100) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 109, printed page 103.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=109) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 123, printed page 117.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=123) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 151, printed page 145.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=151) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 157, printed page 151.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=157) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-printing-equipment-1889
python scripts/fontrevival.py sizecheck boston-printing-equipment-1889
python scripts/fontrevival.py check boston-printing-equipment-1889
python scripts/fontrevival.py glyph boston-printing-equipment-1889 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.

## Web bundle parts

Download every part and extract them into the same folder.

- [ZIP part 1](downloads/boston-printing-equipment-1889-web.zip) — 86.6 MB
- [ZIP part 2](downloads/boston-printing-equipment-1889-web-2.zip) — 36.1 MB
