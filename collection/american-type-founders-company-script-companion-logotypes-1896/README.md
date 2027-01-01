# American Type Founders Company Script Companion Logotypes 1896

The separate nine-cast Spencerian Script accessory line and the swashed Italic Ornate conjunction.

![Historical scan beside the vector revival](specimens/preview.png)

**10 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyScriptCompanionLogotypes1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyScriptCompanionLogotypes1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyScriptCompanionLogotypes1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-script-companion-logotypes-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-script-companion-logotypes-1896/svg/american-type-founders-company-1896-p192-italic-ornate-and.svg"
     alt="Italic Ornate cast and" height="96">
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
    width: 0.812000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Italic Ornate cast and">
  <use href="collection/american-type-founders-company-script-companion-logotypes-1896/web/icons.svg#american-type-founders-company-1896-p192-italic-ornate-and"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-script-companion-logotypes-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p192-italic-ornate-and" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Italic Ornate cast and</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
56 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company

**Designer:** Uncredited in the specimen

**Observed:** The nine separate Spencerian Script logotypes on p. 211 recur in four rows of the MacKellar, Smiths & Jordan specimen of 1892. The swashed Italic Ornate word and occurs in several sizes on p. 192.

**Interpreted or new:** Clearer Philadelphia impressions preserve fine strokes, raised letters and punctuation. The open oval of Dr and low loop of Cr sold by John Ryan form a different pair.

- [American Type Founders Company Collective Specimen Book (1896), Italic Ornate, p. 192](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf#page=6) — Historical United States publication in the public domain by age. Native JPEG retained. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf).
- [American Type Founders Company Collective Specimen Book (1896), Spencerian Script, p. 211](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf#page=3) — Historical United States publication in the public domain by age. Native JPEG retained. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n43, printed page 41](https://archive.org/details/specimensofprint00mackrich/page/n43/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n42, printed page 40](https://archive.org/details/specimensofprint00mackrich/page/n42/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n44, printed page 42](https://archive.org/details/specimensofprint00mackrich/page/n44/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-script-companion-logotypes-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-script-companion-logotypes-1896
python scripts/fontrevival.py check american-type-founders-company-script-companion-logotypes-1896
python scripts/fontrevival.py glyph american-type-founders-company-script-companion-logotypes-1896 uniE000
```
