# American Type Founders Company Collective MacKellar Numbered Borders 2 1896

Border pieces from the 1896 American Type Founders Company Collective specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CollectiveMacKellarNumberedBorders21896-Regular.otf) · [TTF](fonts/CollectiveMacKellarNumberedBorders21896-Regular.ttf) · [WOFF2](web/CollectiveMacKellarNumberedBorders21896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-collective-mackellar-numbered-2-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-collective-mackellar-numbered-2-1896/svg/american-type-founders-company-collective-1896-p693-border-1221-repeat.svg"
     alt="White diamonds and smaller dark pearls between fine striped rails" height="96">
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
<svg class="revival-cut" role="img" aria-label="White diamonds and smaller dark pearls between fine striped rails">
  <use href="collection/american-type-founders-company-collective-mackellar-numbered-2-1896/web/icons.svg#american-type-founders-company-collective-1896-p693-border-1221-repeat"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-collective-mackellar-numbered-2-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-collective-1896-p693-border-1221-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>White diamonds and smaller dark pearls between fine striped rails</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E002 and is recommended from
90 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Individual designers uncredited

**Observed:** The chart numbers each frame or stripe and identifies the metal body of the original sorts.

**Interpreted or new:** The inventory records the measured print order, bound stock periods, existing counterparts, and exact source holds.

- [American Type Founders, Specimens of Type. Part 29, PDF p. 14, printed folio 693](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-29-ornaments-and-borders-publicdomain.pdf#page=14) — Historical American Type Founders publication in the US public domain. Native leaf from CircuitousRoot’s public-domain scan of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders 1896, original introduction, PDF page 5](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-02-originalfrontmatter-publicdomain.pdf#page=5) — American Type Founders specimen published in 1896 and in the US public domain. Lossless native region. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-collective-mackellar-numbered-2-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-collective-mackellar-numbered-2-1896
python scripts/fontrevival.py check american-type-founders-company-collective-mackellar-numbered-2-1896
python scripts/fontrevival.py glyph american-type-founders-company-collective-mackellar-numbered-2-1896 uniE002
```
