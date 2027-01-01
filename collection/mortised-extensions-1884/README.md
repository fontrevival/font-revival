# Mortised Extensions 1884

Herman Ihlenburg’s individually numbered ornaments for Mortised, documented by US design patent D15,556 and the John Ryan Foundry’s 1894 specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**5 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MortisedExtensions1884-Regular.otf) · [TTF](fonts/MortisedExtensions1884-Regular.ttf) · [WOFF2](web/MortisedExtensions1884-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mortised-extensions-1884-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mortised-extensions-1884/svg/ryan-1894-p95-mortised-extension-2.svg"
     alt="Mortised extension No. 2. Fan with five rays and a centre bead" height="96">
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
    width: 1.281000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Mortised extension No. 2. Fan with five rays and a centre bead">
  <use href="collection/mortised-extensions-1884/web/icons.svg#ryan-1894-p95-mortised-extension-2"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mortised-extensions-1884/web/icons.css">
<span class="fr-icon fr-ryan-1894-p95-mortised-extension-2" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Mortised extension No. 2. Fan with five rays and a centre bead</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
128 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Herman Ihlenburg

**Observed:** Mortised extension pieces on page 179 of the 1892 Compact Book and page 95 of the 1894 Ryan specimen. The auxiliary row in U.S. design patent D15,556 confirms the designs.

**Interpreted or new:** Pen drawings follow the Philadelphia impressions. The rules are horizontal, the fan rays evenly spaced and the spiral centre solid. The original Ryan impressions and reflected companions identify the small terminals.

- [Latest and Standard Faces in Type, printed p. 95](https://archive.org/details/lateststandardfa00ryan/page/n101/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Herman Ihlenburg, Printing Type, US design patent D15,556 (1884)](https://patentimages.storage.googleapis.com/pdfs/USD15556.pdf) — United States design patent, issued November 18, 1884, public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015556).
- [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n165, printed page 179](https://archive.org/details/specimensofprint00mackrich/page/n165/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mortised-extensions-1884
python scripts/fontrevival.py sizecheck mortised-extensions-1884
python scripts/fontrevival.py check mortised-extensions-1884
python scripts/fontrevival.py glyph mortised-extensions-1884 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
