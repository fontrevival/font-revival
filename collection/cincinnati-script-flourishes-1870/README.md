# Cincinnati Script Flourishes 1870

Two flourished stops in Hancock Script and a spiral ending in Madisonian Script.

![Historical scan beside the vector revival](specimens/preview.png)

**3 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiScriptFlourishes1870-Regular.otf) · [TTF](fonts/CincinnatiScriptFlourishes1870-Regular.ttf) · [WOFF2](web/CincinnatiScriptFlourishes1870-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-script-flourishes-1870-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/cincinnati-script-flourishes-1870/svg/cincinnati-1870-p75-hancock-single-curl.svg"
     alt="Hancock stop with a single curl" height="96">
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
    width: 1.420000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Hancock stop with a single curl">
  <use href="collection/cincinnati-script-flourishes-1870/web/icons.svg#cincinnati-1870-p75-hancock-single-curl"></use>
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
<link rel="stylesheet" href="collection/cincinnati-script-flourishes-1870/web/icons.css">
<span class="fr-icon fr-cincinnati-1870-p75-hancock-single-curl" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Hancock stop with a single curl</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
92 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The Cincinnati Type Foundry shows a short curl after National Assembly and paired loops after American Revolution and December Term. The Pica Madisonian setting has a separate ending after Cincinnati.

**Interpreted or new:** The very thin strokes follow the clearest surviving impressions. Their precise weights and the short gap in the lower return of the double loop are reconstructed from the accompanying settings.

- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 75](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=75) — United States publication of 1870. Public domain by age. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive n66, printed page 36](https://archive.org/details/fifteenthbookofs00cincrich/page/n66/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust PDF page 121, printed page 83](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=121) — United States publication of 1888. Public domain by age. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [Boston Type Foundry specimen, 1889. Library of Congress copy, archive n87, printed page 81](https://archive.org/details/specimenbookfrom00unse/page/n87/mode/1up) — United States publication of 1889. Public domain by age. [Rights basis](https://archive.org/details/specimenbookfrom00unse).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n43, printed page 38](https://archive.org/details/printershandyboo00mack/page/n43/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-script-flourishes-1870
python scripts/fontrevival.py sizecheck cincinnati-script-flourishes-1870
python scripts/fontrevival.py check cincinnati-script-flourishes-1870
python scripts/fontrevival.py glyph cincinnati-script-flourishes-1870 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
