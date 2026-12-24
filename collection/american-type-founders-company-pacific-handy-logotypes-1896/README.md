# American Type Founders Company Pacific Handy Logotypes 1896

Engraved commercial words, abbreviations and script initials from the four Handy Logotypes groups in the Pacific Coast Blue Book.

![Historical scan beside the vector revival](specimens/preview.png)

**49 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyPacificHandyLogotypes1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyPacificHandyLogotypes1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyPacificHandyLogotypes1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-pacific-handy-logotypes-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-pacific-handy-logotypes-1896/svg/american-type-founders-company-pacific-1896-p552-logotype-500.svg"
     alt="Dr. with a spiral inside the capital D" height="96">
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
    width: 0.960000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Dr. with a spiral inside the capital D">
  <use href="collection/american-type-founders-company-pacific-handy-logotypes-1896/web/icons.svg#american-type-founders-company-pacific-1896-p552-logotype-500"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-pacific-handy-logotypes-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-pacific-1896-p552-logotype-500" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Dr. with a spiral inside the capital D</span>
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

**Foundry:** American Type Founders Company, San Francisco

**Designer:** Excelsior Script by Alexander Kay. Other lettering artists and engravers uncredited.

**Observed:** The two original plates show 68 numbered impressions in Groups A through D. The inventory links recurring impressions to their existing design IDs. No. 566 repeats the flourished M of Check Line No. 69 in the 1878 MacKellar book.

**Interpreted or new:** The single-color outlines follow the printed lettering, shadows, internal rules and hatching. Each crop isolates the stock from its number and price. Compare the 1890 Chicago logotypes. Use their continuous turns to follow the faint edges in the single-ink Bought of lettering. Short connections through the weak parts of the original impressions are approximate. The width of the fine strokes in No. 566 follows the larger 1896 impression. Thin connections between surviving strokes are approximate.

- [Handy Logotypes, Pacific Coast Blue Book, 1896, printed p. 552](https://archive.org/details/pacificcoastblue00amerrich/page/n556/mode/1up) — Original United States catalogue printed in 1896, public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Handy Logotypes, Pacific Coast Blue Book, 1896, printed p. 553](https://archive.org/details/pacificcoastblue00amerrich/page/n557/mode/1up) — Original United States catalogue printed in 1896, public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n250](https://archive.org/details/thirdrevisedspec00palmrich/page/n250/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 468, printed page 458.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=468) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 464, printed page 454.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=464) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-pacific-handy-logotypes-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-pacific-handy-logotypes-1896
python scripts/fontrevival.py check american-type-founders-company-pacific-handy-logotypes-1896
python scripts/fontrevival.py glyph american-type-founders-company-pacific-handy-logotypes-1896 uniE000
```
