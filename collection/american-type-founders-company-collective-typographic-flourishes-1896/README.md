# American Type Founders Company Collective Typographic Flourishes 1896

Cincinnati Type Foundry’s numbered Typographic Flourishes, printed in the 1896 American Type Founders Company collective specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**54 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CollectiveTypographicFlourishes1896-Regular.otf) · [TTF](fonts/CollectiveTypographicFlourishes1896-Regular.ttf) · [WOFF2](web/CollectiveTypographicFlourishes1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-typographic-flourishes-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-collective-typographic-flourishes-1896/svg/american-type-founders-company-collective-1896-p618-flourish-a-4.svg"
     alt="Small double hook with a solid knob" height="96">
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
    width: 0.799805em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Small double hook with a solid knob">
  <use href="collection/american-type-founders-company-collective-typographic-flourishes-1896/web/icons.svg#american-type-founders-company-collective-1896-p618-flourish-a-4"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-collective-typographic-flourishes-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-p618-flourish-a-4" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Small double hook with a solid knob</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
72 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Individual designers uncredited

**Observed:** The native page credits the Cincinnati Type Foundry and prints two series of individually numbered pen flourishes.

**Interpreted or new:** The two series are inventoried by the 1896 chart. Twenty-seven designs use sharper Cincinnati impressions of 1882. No. 93 uses a reflection of No. 92. Short joins between surviving stroke ends are recorded for Nos. 72, 98 and 101.

- [American Type Founders, Specimens of Type. Part 28, PDF p. 11, printed folio 618](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-28-ornaments-and-borders-publicdomain.pdf#page=11) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n118](https://archive.org/details/fifteenthbookofs00cincrich/page/n118/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n119](https://archive.org/details/fifteenthbookofs00cincrich/page/n119/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-typographic-flourishes-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-typographic-flourishes-1896
python scripts/fontrevival.py check american-type-founders-company-collective-typographic-flourishes-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-typographic-flourishes-1896 uniE001
```
