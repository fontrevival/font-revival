# Ryan Commercial Logotypes 1894

Foundry-cut script date prefixes and ledger marks alongside ornamental conjunctions and abbreviations for card printing.

![Historical scan beside the vector revival](specimens/preview.png)

**28 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanCommercialLogotypes1894-Regular.otf) · [TTF](fonts/RyanCommercialLogotypes1894-Regular.ttf) · [WOFF2](web/RyanCommercialLogotypes1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-commercial-logotypes-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/ryan-commercial-logotypes-1894/svg/ryan-1894-p383-commercial-901.svg"
     alt="189 date prefix, commercial logotype No. 901" height="96">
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
    width: 0.810547em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="189 date prefix, commercial logotype No. 901">
  <use href="collection/ryan-commercial-logotypes-1894/web/icons.svg#ryan-1894-p383-commercial-901"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/ryan-commercial-logotypes-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p383-commercial-901" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>189 date prefix, commercial logotype No. 901</span>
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

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Individual engravers unidentified

**Observed:** The single native plate numbers each cast logotype and demonstrates how a separate fine rule fits a script initial. Existing Boston designs and size repetitions have linked records.

**Interpreted or new:** Adaptive tracing preserves the fine hairlines, small terminal dots and original separate ornamental components. For Nos. 924 and 925, a lighter impression in the 1892 Philadelphia book supplies the full hairline loops.

- [John Ryan Foundry, Latest and Standard Faces in Type, Printers’ Tools and Machinery (September 1894), printed p. 383, archive leaf 289](https://archive.org/details/lateststandardfa00ryan/page/n289/mode/1up) — United States publication of 1894, in the public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n44, printed page 42](https://archive.org/details/specimensofprint00mackrich/page/n44/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-commercial-logotypes-1894
python scripts/fontrevival.py sizecheck ryan-commercial-logotypes-1894
python scripts/fontrevival.py check ryan-commercial-logotypes-1894
python scripts/fontrevival.py glyph ryan-commercial-logotypes-1894 uniE000
```
