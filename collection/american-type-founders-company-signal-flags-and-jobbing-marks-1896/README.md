# American Type Founders Company Signal Flags and Jobbing Marks 1896

Wavy signal flags, lettered weather indicators, prescription signs, crosses, open-centred stars, ink spots and Slocum seals from the 1896 jobbing stock.

![Historical scan beside the vector revival](specimens/preview.png)

**49 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/SignalFlagsAndJobbingMarks1896-Regular.otf) · [TTF](fonts/SignalFlagsAndJobbingMarks1896-Regular.ttf) · [WOFF2](web/SignalFlagsAndJobbingMarks1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-signal-flags-and-jobbing-marks-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-signal-flags-and-jobbing-marks-1896/svg/american-type-founders-company-1896-p591-signal-36-1.svg"
     alt="Open rectangular signal flag" height="96">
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
    width: 0.653320em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Open rectangular signal flag">
  <use href="collection/american-type-founders-company-signal-flags-and-jobbing-marks-1896/web/icons.svg#american-type-founders-company-1896-p591-signal-36-1"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-signal-flags-and-jobbing-marks-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p591-signal-36-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Open rectangular signal flag</span>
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

**Foundry:** American Type Founders Company, Philadelphia collective specimen

**Designer:** Individual engravers uncredited in the catalogue

**Observed:** The plate lists signal and weather flags, numbered prescription signs, crosses, pin and screw heads, Twinklers, ink spots and Slocum seals. The Twinkle, Little Star and Co. advertisement demonstrates arrangements of the star sorts. The small rule bands and the composed advertisement are preserved as setting evidence.

**Interpreted or new:** Digital sidebearings and a common maximum dimension suit the individually sold cuts. Each drawing preserves its own source proportions. Restore the rings and unequal rays of Twinklers Nos. 1, 2 and 5. The pen drawings use measured tips and circular openings.

- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Signal Flags, Weather Indicators and Jobbing Marks, printed p. 591, historical part 26, PDF page 2.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-26-symbols-publicdomain.pdf#page=2) — United States publication of 1896, public domain by age. Native historical page in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types (Philadelphia, 1892), Recipe Marks, printed p. 491, archive leaf 397.](https://archive.org/details/specimensofprint00mackrich/page/n397/mode/1up) — United States publication of 1892, public domain by age. Native scan from the University of California Libraries copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 377, archive leaf 283](https://archive.org/details/lateststandardfa00ryan/page/n283/mode/1up) — 1894 United States foundry publication in the public domain. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens (Philadelphia, 1878), printed p. 717, Recipe Marks, archive leaf 619.](https://archive.org/details/eleventhbookofsp00mack/page/n619/mode/1up) — United States foundry book published in 1878, public domain by age. [Rights basis](https://archive.org/metadata/eleventhbookofsp00mack).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types (Philadelphia, 1892), printed p. 472, medical signs, archive leaf 384.](https://archive.org/details/specimensofprint00mackrich/page/n384/mode/1up) — United States foundry book published in 1892, public domain by age. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 77, printed page 71.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=77) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 415, printed page 407.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=415) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-signal-flags-and-jobbing-marks-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-signal-flags-and-jobbing-marks-1896
python scripts/fontrevival.py check american-type-founders-company-signal-flags-and-jobbing-marks-1896
python scripts/fontrevival.py glyph american-type-founders-company-signal-flags-and-jobbing-marks-1896 uniE000
```
