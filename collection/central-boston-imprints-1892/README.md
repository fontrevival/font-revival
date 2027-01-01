# Central/Boston Printer Imprints 1892

Cast printer imprints advertised in Popular Designs for Artistic Printers.

![Historical scan beside the vector revival](specimens/preview.png)

**14 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CentralBostonPrinterImprints1892-Regular.otf) · [TTF](fonts/CentralBostonPrinterImprints1892-Regular.ttf) · [WOFF2](web/CentralBostonPrinterImprints1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/central-boston-imprints-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/central-boston-imprints-1892/svg/central-boston-1892-imprint-1.svg"
     alt="Commercial Printing Co., St. Louis" height="96">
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
    width: 1.059570em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Commercial Printing Co., St. Louis">
  <use href="collection/central-boston-imprints-1892/web/icons.svg#central-boston-1892-imprint-1"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/central-boston-imprints-1892/web/icons.css">
<span class="fr-icon fr-central-boston-1892-imprint-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Commercial Printing Co., St. Louis</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
512 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Central and Boston Type Foundries

**Designer:** Central Type Foundry

**Observed:** Whole cast company names from the numbered samples and the imprints in use on PDF p. 171. The foundries advertised them as single pieces, with longer inscriptions divided into multiple pieces.

**Interpreted or new:** Native ink is locally normalized and traced at a threshold reviewed for each impression. The measured baselines are leveled where needed. Spacing and worn stroke contours follow the historical cast.

- [Popular Designs for Artistic Printers (1892), Copper Alloy Imprints, unnumbered PDF p. 171](https://babel.hathitrust.org/cgi/pt?id=mdp.39015063770823&seq=171) — 1892 United States publication in the public domain. University of Michigan copy digitized by Google via HathiTrust. [Rights basis](https://hdl.handle.net/2027/mdp.39015063770823).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build central-boston-imprints-1892
python scripts/fontrevival.py sizecheck central-boston-imprints-1892
python scripts/fontrevival.py check central-boston-imprints-1892
python scripts/fontrevival.py glyph central-boston-imprints-1892 uniE000
```
