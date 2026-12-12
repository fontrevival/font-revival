# MacKellar, Smiths & Jordan Historic Type Sorts

Individually witnessed letters, figures and signs from historical display type.

![Historical scan beside the vector revival](specimens/preview.png)

**7 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MackellarHistoricTypeSorts-Regular.otf) · [TTF](fonts/MackellarHistoricTypeSorts-Regular.ttf) · [WOFF2](web/MackellarHistoricTypeSorts-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-historic-type-sorts-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-historic-type-sorts/svg/historic-sort-filigree-1878-capital-c.svg"
     alt="Filigree Initials capital C" height="96">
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
    width: 0.688000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Filigree Initials capital C">
  <use href="collection/mackellar-historic-type-sorts/web/icons.svg#historic-sort-filigree-1878-capital-c"></use>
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
<link rel="stylesheet" href="collection/mackellar-historic-type-sorts/web/icons.css">
<span class="fr-icon fr-historic-sort-filigree-1878-capital-c" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Filigree Initials capital C</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
80 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Herman Ihlenburg

**Observed:** Each design retains a traceable native impression. Individual foundry styles remain visible in the icon catalogue.

**Interpreted or new:** The artwork retains the historical contours recovered from the documented witnesses. Uniform scaling and Private Use mapping prepare the isolated shapes for digital icon use.

- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, original Filigree specimen, printed page 420, archive leaf 547](https://archive.org/details/cu31924032183760/page/n547/mode/1up) — Public domain specimen published in the United States in 1885. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, index to cuts, archive leaf 15](https://archive.org/details/cu31924032183760/page/n15/mode/1up) — Public domain specimen published in the United States in 1885. [Rights basis](https://archive.org/details/cu31924032183760).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types (Philadelphia, 1892), Filigree, printed p. 337, archive leaf 285.](https://archive.org/details/specimensofprint00mackrich/page/n285/mode/1up) — United States publication of 1892, public domain by age. Native scan of the University of California library copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n85](https://archive.org/details/fifteenthbookofs00cincrich/page/n85/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-historic-type-sorts
python scripts/fontrevival.py sizecheck mackellar-historic-type-sorts
python scripts/fontrevival.py check mackellar-historic-type-sorts
python scripts/fontrevival.py glyph mackellar-historic-type-sorts uniE000
```
