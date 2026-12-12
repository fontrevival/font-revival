# MacKellar Combination Borders 72-76 1878

Night-ground rosettes, hatched geometric corners and engraved foliage from MacKellar combination border Series 72 to 76.

![Historical scan beside the vector revival](specimens/preview.png)

**110 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarCombinationBorders72to761878-Regular.otf) · [TTF](fonts/MacKellarCombinationBorders72to761878-Regular.ttf) · [WOFF2](web/MacKellarCombinationBorders72to761878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-combination-borders-72-76-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-combination-borders-72-76-1878/svg/mackellar-1878-border-72-no-1.svg"
     alt="Small tapered oval" height="96">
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
    width: 0.721680em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Small tapered oval">
  <use href="collection/mackellar-combination-borders-72-76-1878/web/icons.svg#mackellar-1878-border-72-no-1"></use>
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
<link rel="stylesheet" href="collection/mackellar-combination-borders-72-76-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-border-72-no-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Small tapered oval</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
40 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Original engravers uncredited

**Observed:** Both early original impressions contain the numbered stock charts on pp. 647–650. The Series 72 letter tiles have a separate text inventory.

**Interpreted or new:** The inventory cross-references related sizes, reflected designs and repeated stock. In Series 76 the shading is taken from the separate impressions in the 1878, 1882 and 1885 books. The Cincinnati comparisons identify the selected sources by number.

- [MacKellar, Smiths & Jordan, 1878, p. 647, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n599/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 647, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n749/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 648, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n601/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 648, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n751/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 649, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n603/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 649, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n753/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1878, p. 650, numbered combination borders.](https://archive.org/details/eleventhbookofsp00mack/page/n605/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 650, numbered combination borders.](https://archive.org/details/cu31924032183760/page/n755/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n104](https://archive.org/details/fifteenthbookofs00cincrich/page/n104/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-combination-borders-72-76-1878
python scripts/fontrevival.py sizecheck mackellar-combination-borders-72-76-1878
python scripts/fontrevival.py check mackellar-combination-borders-72-76-1878
python scripts/fontrevival.py glyph mackellar-combination-borders-72-76-1878 uniE001
```
